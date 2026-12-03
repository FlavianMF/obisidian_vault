"""Stdlib HTTP client for TypeSafe System One (`POST /v1/systemone`) with guardrails (Tickets 01, 04, 08)."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import tempfile
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from lib import log_rotate

DEFAULT_URL = "https://api.typesafe.ai/v1/systemone"
DEFAULT_MODEL = "jev-latest"
DEFAULT_TIMEOUT_S = 5.0
DEFAULT_BUDGET_USD = 3.00
BUDGET_CUTOFF_RATIO = 0.80
CIRCUIT_FAILURE_THRESHOLD = 3
CIRCUIT_OPEN_SECONDS = 300.0
CACHE_MAX_ENTRIES = 1000
OFF_VALUES = frozenset({"0", "false", "no", "off"})

# Conservative per-million-token fallback rates when TypeSafe does not include explicit USD cost.
DEFAULT_INPUT_PER_M = 1.00
DEFAULT_OUTPUT_PER_M = 2.00


@dataclass(frozen=True)
class JevResult:
    ok: bool
    answers: dict[str, Any]
    reason: str
    cache_hit: bool = False
    model: str = ""
    usage: dict[str, Any] | None = None
    cost_usd: float = 0.0


def _now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _month_key() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m")


def _write_json_0600(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    os.chmod(path.parent, 0o700)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)
        os.chmod(tmp, 0o600)
        os.replace(tmp, path)
    except BaseException:
        Path(tmp).unlink(missing_ok=True)
        raise


def _read_json(path: Path, default: dict[str, Any]) -> dict[str, Any]:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
        return raw if isinstance(raw, dict) else dict(default)
    except (OSError, ValueError):
        return dict(default)


def kill_switch_reason(state_dir: Path, env: dict[str, str] | None = None) -> str | None:
    env_map = os.environ if env is None else env
    for var in ("JEV_TOOLS", "SB_JEV"):
        if env_map.get(var, "").strip().lower() in OFF_VALUES:
            return f"kill-switch:{var}"
    if (state_dir / "DISABLED").exists():
        return "kill-switch:DISABLED"
    if not env_map.get("TYPESAFE_API_KEY", "").strip():
        return "missing-api-key"
    return None


def budget_status(state_dir: Path, env: dict[str, str] | None = None) -> dict[str, Any]:
    env_map = os.environ if env is None else env
    try:
        cap = float(env_map.get("SB_JEV_BUDGET_USD", DEFAULT_BUDGET_USD))
    except ValueError:
        cap = DEFAULT_BUDGET_USD
    month = _month_key()
    data = _read_json(state_dir / "jev_budget.json", {"month": month, "spent_usd": 0.0, "cap_usd": cap})
    if data.get("month") != month:
        data = {"month": month, "spent_usd": 0.0, "cap_usd": cap}
    spent = float(data.get("spent_usd") or 0.0)
    ratio = (spent / cap) if cap > 0 else 1.0
    return {
        "month": month,
        "spent_usd": round(spent, 6),
        "cap_usd": cap,
        "ratio": round(ratio, 4),
        "cutoff_reached": cap <= 0 or ratio >= BUDGET_CUTOFF_RATIO,
    }


def _record_spend(state_dir: Path, cost_usd: float, env: dict[str, str] | None = None) -> None:
    if cost_usd <= 0:
        return
    status = budget_status(state_dir, env)
    _write_json_0600(
        state_dir / "jev_budget.json",
        {
            "month": status["month"],
            "spent_usd": round(status["spent_usd"] + cost_usd, 6),
            "cap_usd": status["cap_usd"],
        },
    )


def circuit_status(state_dir: Path, now: float | None = None) -> dict[str, Any]:
    ts = time.time() if now is None else now
    data = _read_json(state_dir / "jev_circuit.json", {"failures": 0, "open_until": 0.0, "last_error": ""})
    open_until = float(data.get("open_until") or 0.0)
    return {
        "failures": int(data.get("failures") or 0),
        "open_until": open_until,
        "is_open": open_until > ts,
        "last_error": str(data.get("last_error") or ""),
    }


def _record_circuit_success(state_dir: Path) -> None:
    path = state_dir / "jev_circuit.json"
    if path.exists():
        _write_json_0600(path, {"failures": 0, "open_until": 0.0, "last_error": ""})


def _record_circuit_failure(state_dir: Path, err: str, env: dict[str, str] | None = None) -> None:
    env_map = os.environ if env is None else env
    try:
        ttl = float(env_map.get("SB_JEV_CIRCUIT_TTL", CIRCUIT_OPEN_SECONDS))
    except ValueError:
        ttl = CIRCUIT_OPEN_SECONDS
    st = circuit_status(state_dir)
    failures = st["failures"] + 1
    open_until = (time.time() + ttl) if failures >= CIRCUIT_FAILURE_THRESHOLD else 0.0
    _write_json_0600(
        state_dir / "jev_circuit.json",
        {"failures": failures, "open_until": open_until, "last_error": err[:200]},
    )


def _estimate_cost(usage: dict[str, Any] | None, env: dict[str, str]) -> float:
    if not isinstance(usage, dict):
        return 0.0
    if isinstance(usage.get("cost_usd"), (int, float)):
        return float(usage["cost_usd"])
    in_tok = float(usage.get("input_tokens") or 0.0)
    out_tok = float(usage.get("output_tokens") or 0.0)
    in_rate = float(env.get("SB_JEV_INPUT_PER_M", DEFAULT_INPUT_PER_M))
    out_rate = float(env.get("SB_JEV_OUTPUT_PER_M", DEFAULT_OUTPUT_PER_M))
    return round((in_tok * in_rate + out_tok * out_rate) / 1_000_000.0, 6)


def _cache_key(model: str, state: Any, questions: dict[str, Any]) -> str:
    blob = json.dumps({"model": model, "state": state, "questions": questions}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _cache_get(state_dir: Path, key: str) -> dict[str, Any] | None:
    cache = _read_json(state_dir / "jev_cache.json", {})
    entry = cache.get(key)
    if isinstance(entry, dict) and isinstance(entry.get("answers"), dict):
        return entry
    return None


def _cache_put(state_dir: Path, key: str, model: str, answers: dict[str, Any]) -> None:
    cache = _read_json(state_dir / "jev_cache.json", {})
    cache[key] = {"ts": _now_iso(), "model": model, "answers": answers}
    if len(cache) > CACHE_MAX_ENTRIES:
        excess = len(cache) - CACHE_MAX_ENTRIES
        for old_k in list(cache.keys())[:excess]:
            cache.pop(old_k, None)
    _write_json_0600(state_dir / "jev_cache.json", cache)


def _log_jev(
    state_dir: Path,
    *,
    stage: str,
    ref_id: str,
    model: str,
    cache_hit: bool,
    outcome: str,
    reason: str,
    usage: dict[str, Any] | None = None,
    cost_usd: float = 0.0,
    latency_ms: int = 0,
) -> None:
    entry = {
        "ts": _now_iso(),
        "stage": stage,
        "ref_id": ref_id,
        "model": model,
        "cache_hit": cache_hit,
        "outcome": outcome,
        "reason": reason,
        "usage": usage or {},
        "cost_usd": cost_usd,
        "latency_ms": latency_ms,
    }
    log_rotate.append_jsonl(state_dir / "jev.jsonl", json.dumps(entry, ensure_ascii=False))


def ask_systemone(
    *,
    state_dir: Path,
    state: Any,
    questions: dict[str, Any],
    stage: str = "consolidate",
    ref_id: str = "",
    env: dict[str, str] | None = None,
) -> JevResult:
    """Query `POST /v1/systemone` with cache, budget, kill-switch, retry, and circuit breaker."""
    env_map = dict(os.environ) if env is None else env
    model = env_map.get("SB_JEV_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL

    ks = kill_switch_reason(state_dir, env_map)
    if ks:
        _log_jev(state_dir, stage=stage, ref_id=ref_id, model=model, cache_hit=False, outcome="bypass", reason=ks)
        return JevResult(ok=False, answers={}, reason=ks, model=model)

    c_key = _cache_key(model, state, questions)
    cached = _cache_get(state_dir, c_key)
    if cached is not None:
        _log_jev(state_dir, stage=stage, ref_id=ref_id, model=cached.get("model", model), cache_hit=True, outcome="ok", reason="cache-hit")
        return JevResult(ok=True, answers=cached["answers"], reason="cache-hit", cache_hit=True, model=cached.get("model", model))

    b_stat = budget_status(state_dir, env_map)
    if b_stat["cutoff_reached"]:
        _log_jev(state_dir, stage=stage, ref_id=ref_id, model=model, cache_hit=False, outcome="bypass", reason="budget-cutoff")
        return JevResult(ok=False, answers={}, reason="budget-cutoff", model=model)

    c_stat = circuit_status(state_dir)
    if c_stat["is_open"]:
        _log_jev(state_dir, stage=stage, ref_id=ref_id, model=model, cache_hit=False, outcome="bypass", reason="circuit-open")
        return JevResult(ok=False, answers={}, reason="circuit-open", model=model)

    url = env_map.get("SB_JEV_URL", DEFAULT_URL).strip() or DEFAULT_URL
    try:
        timeout_s = float(env_map.get("SB_JEV_TIMEOUT", DEFAULT_TIMEOUT_S))
    except ValueError:
        timeout_s = DEFAULT_TIMEOUT_S
    try:
        retry_sleep = float(env_map.get("SB_JEV_RETRY_SLEEP", "0.5"))
    except ValueError:
        retry_sleep = 0.5

    api_key = env_map["TYPESAFE_API_KEY"].strip()
    body = json.dumps({"model": model, "state": state, "questions": questions}, ensure_ascii=False).encode("utf-8")

    started = time.monotonic()
    last_err = "unknown"
    for attempt in range(2):
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                raw_resp = resp.read().decode("utf-8")
            parsed = json.loads(raw_resp)
            answers = parsed.get("answers")
            if not isinstance(parsed, dict) or not isinstance(answers, dict):
                raise ValueError("missing-answers")
            resp_model = str(parsed.get("model") or model)
            usage = parsed.get("usage") if isinstance(parsed.get("usage"), dict) else {}
            cost = _estimate_cost(usage, env_map)
            _record_spend(state_dir, cost, env_map)
            _record_circuit_success(state_dir)
            _cache_put(state_dir, c_key, resp_model, answers)
            latency_ms = int((time.monotonic() - started) * 1000)
            _log_jev(
                state_dir,
                stage=stage,
                ref_id=ref_id,
                model=resp_model,
                cache_hit=False,
                outcome="ok",
                reason="ok",
                usage=usage,
                cost_usd=cost,
                latency_ms=latency_ms,
            )
            return JevResult(ok=True, answers=answers, reason="ok", cache_hit=False, model=resp_model, usage=usage, cost_usd=cost)
        except urllib.error.HTTPError as exc:
            last_err = f"http-{exc.code}"
            if attempt == 0 and (exc.code == 429 or exc.code >= 500):
                if retry_sleep > 0:
                    time.sleep(retry_sleep)
                continue
            break
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            last_err = f"{type(exc).__name__}"
            if attempt == 0:
                if retry_sleep > 0:
                    time.sleep(retry_sleep)
                continue
            break

    _record_circuit_failure(state_dir, last_err, env_map)
    latency_ms = int((time.monotonic() - started) * 1000)
    _log_jev(
        state_dir,
        stage=stage,
        ref_id=ref_id,
        model=model,
        cache_hit=False,
        outcome="error",
        reason=last_err,
        latency_ms=latency_ms,
    )
    return JevResult(ok=False, answers={}, reason=last_err, model=model)


def noul_prob(answers: dict[str, Any], qid: str) -> float | None:
    ans = answers.get(qid)
    if not isinstance(ans, dict):
        return None
    val = ans.get("noul")
    return float(val) if isinstance(val, (int, float)) else None


def choice_val(answers: dict[str, Any], qid: str) -> tuple[str | None, float, float]:
    """Return (top_choice, top_prob, confidence)."""
    ans = answers.get(qid)
    if not isinstance(ans, dict):
        return None, 0.0, 0.0
    choice = ans.get("choice")
    probs = ans.get("probabilities") if isinstance(ans.get("probabilities"), dict) else {}
    top_prob = float(probs.get(choice, 0.0)) if choice else 0.0
    conf = float(ans.get("confidence") or 0.0)
    return (str(choice) if choice is not None else None), top_prob, conf


def score_val(answers: dict[str, Any], qid: str) -> tuple[float | None, float]:
    """Return (score, confidence); tolerates dict or list probabilities defensively."""
    ans = answers.get(qid)
    if not isinstance(ans, dict):
        return None, 0.0
    val = ans.get("score")
    conf = float(ans.get("confidence") or 0.0)
    return (float(val) if isinstance(val, (int, float)) else None), conf

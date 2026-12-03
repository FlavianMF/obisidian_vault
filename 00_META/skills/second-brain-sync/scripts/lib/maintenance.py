"""Shared maintenance lock, telemetry summary, and local llm-batch runner (Tickets 05, 07, 08)."""
from __future__ import annotations

import datetime as dt
import fcntl
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from lib import log_rotate

LOCK_FILE = "maintenance.lock"
MAINTENANCE_LOG = "maintenance.jsonl"
DEFAULT_LOCK_TIMEOUT = 10.0
THINK_BLOCK_RE = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)
FENCE_WRAP_RE = re.compile(r"^\s*```(?:markdown|md|json)?\s*\n(.*?)\n```\s*$", re.DOTALL)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today_iso() -> str:
    return dt.date.today().isoformat()


class MaintenanceBusy(Exception):
    """Raised when maintenance.lock cannot be acquired within timeout."""


@contextmanager
def maintenance_lock(state_dir: Path, timeout: float | None = None) -> Iterator[None]:
    """Acquire exclusive flock on `<state_dir>/maintenance.lock` (mode 0600)."""
    if timeout is None:
        try:
            timeout = float(os.environ.get("SB_MAINTENANCE_LOCK_TIMEOUT", DEFAULT_LOCK_TIMEOUT))
        except ValueError:
            timeout = DEFAULT_LOCK_TIMEOUT
    state_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    os.chmod(state_dir, 0o700)
    lock_path = state_dir / LOCK_FILE
    fd = os.open(lock_path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    handle = os.fdopen(fd, "a", encoding="utf-8")
    os.chmod(lock_path, 0o600)
    deadline = time.monotonic() + max(0.0, timeout)
    try:
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise MaintenanceBusy(f"maintenance lock busy: {lock_path}")
                time.sleep(0.1)
        yield
    finally:
        try:
            fcntl.flock(handle, fcntl.LOCK_UN)
        except OSError:
            pass
        handle.close()


def log_maintenance(state_dir: Path, event: dict) -> None:
    """Append one rotated JSON summary line to `<state_dir>/maintenance.jsonl` (mode 0600)."""
    entry = {"ts": now_iso(), **event}
    log_rotate.append_jsonl(state_dir / MAINTENANCE_LOG, json.dumps(entry, ensure_ascii=False))


def resolve_llm_batch_bin(env: dict[str, str] | None = None) -> str | None:
    env_map = os.environ if env is None else env
    explicit = env_map.get("LLM_BATCH_BIN", "").strip()
    if explicit:
        return explicit if Path(explicit).is_file() else None
    dotfiles_bin = Path.home() / "dotfiles/bin/llm-batch"
    if dotfiles_bin.is_file():
        return str(dotfiles_bin)
    return shutil.which("llm-batch")


def strip_llm_wrappers(text: str) -> str:
    cleaned = THINK_BLOCK_RE.sub("", text).strip()
    m = FENCE_WRAP_RE.match(cleaned)
    if m:
        cleaned = m.group(1).strip()
    return cleaned


def run_llm_batch_one(
    *,
    job_id: str,
    system_prompt: str,
    user_prompt: str,
    profile: str = "coder7b",
    max_tokens: int = 1800,
    timeout_s: int = 1800,
    env: dict[str, str] | None = None,
) -> tuple[bool, str]:
    """Run a single-job local `llm-batch` invocation and return `(ok, text_or_error)`."""
    llm_bin = resolve_llm_batch_bin(env)
    if not llm_bin:
        return False, "llm-batch-not-found"

    with tempfile.TemporaryDirectory(prefix="sb-llm-") as tmp:
        root = Path(tmp)
        jobs_dir = root / "jobs"
        out_dir = root / "out"
        jobs_dir.mkdir(parents=True, exist_ok=True)
        out_dir.mkdir(parents=True, exist_ok=True)

        sys_file = root / "system.txt"
        prm_file = root / "prompt.txt"
        sys_file.write_text(system_prompt, encoding="utf-8")
        prm_file.write_text(user_prompt, encoding="utf-8")

        job = {
            "id": job_id,
            "profile": profile,
            "system_file": str(sys_file),
            "prompt_file": str(prm_file),
            "max_tokens": max_tokens,
            "timeout_s": timeout_s,
        }
        (jobs_dir / f"{job_id}.json").write_text(json.dumps(job), encoding="utf-8")

        proc = subprocess.run(
            [llm_bin, "run", "--queue-dir", str(jobs_dir), "--out-dir", str(out_dir), "--skip-power-check"],
            capture_output=True,
            text=True,
            env={**os.environ, **(env or {})},
            check=False,
        )
        # Real bin/llm-batch writes `<out_dir>/<job_id>/{SUCCESS|FAILED,raw_output.txt,output.txt}`.
        job_dir = out_dir / job_id
        if job_dir.is_dir():
            failed_file = job_dir / "FAILED"
            if failed_file.is_file():
                err = failed_file.read_text(encoding="utf-8", errors="replace").strip()
                return False, err or "llm-batch-failed"
            if (job_dir / "SUCCESS").is_file():
                for fname in ("raw_output.txt", "output.txt"):
                    fpath = job_dir / fname
                    if fpath.is_file():
                        cleaned = strip_llm_wrappers(fpath.read_text(encoding="utf-8", errors="replace"))
                        if cleaned:
                            return True, cleaned
                return False, "empty-llm-output"

        # Also accept flat test-stub outputs `<job_id>.json|md|txt`.
        for candidate_name in (f"{job_id}.json", f"{job_id}.md", f"{job_id}.txt"):
            cand_path = out_dir / candidate_name
            if not cand_path.is_file():
                continue
            raw = cand_path.read_text(encoding="utf-8", errors="replace")
            if candidate_name.endswith(".json"):
                try:
                    parsed = json.loads(raw)
                except ValueError:
                    return True, strip_llm_wrappers(raw)
                if isinstance(parsed, dict):
                    if parsed.get("error"):
                        return False, str(parsed["error"])
                    for key in ("text", "content", "output", "response"):
                        if isinstance(parsed.get(key), str) and parsed[key].strip():
                            return True, strip_llm_wrappers(parsed[key])
                    return False, "empty-llm-output"
            return True, strip_llm_wrappers(raw)

        if proc.returncode != 0:
            return False, (proc.stderr or proc.stdout or f"llm-batch-rc-{proc.returncode}").strip()[:200]
        return False, "missing-llm-output"

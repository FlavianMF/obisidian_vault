#!/usr/bin/env python3
"""Autonomous candidate consolidator (`sb consolidate`) using Jev + local `llm-batch` + `vault_sync.py`."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import candidates  # noqa: E402
import generate_manifests as gm  # noqa: E402
import review  # noqa: E402
import sb  # noqa: E402
import vault_index  # noqa: E402
import vault_sync  # noqa: E402
from lib import frontmatter, jev_client, jev_denylist, maintenance, secret_scan  # noqa: E402

CONSOLIDATE_LOG = "consolidate"
DEFAULT_LIMIT = 25
MAX_DRAFT_EXCERPT = 1500
MAX_MATCH_EXCERPT = 1200
MAX_MATCHES = 3
MAX_LINK_TARGETS = 3
CONEXAO_HEADING_RE = re.compile(r"(?im)^#{2,6}\s+.*conex[õo]es\b")
SAFE_FILENAME_RE = re.compile(r'[\\/:*?"<>|#^\[\]]+')


def _read_inbox_draft(vault: Path, cid: str) -> tuple[str | None, list[Path]]:
    inbox = vault / "00_Inbox"
    if not inbox.is_dir():
        return None, []
    found = sorted(inbox.glob(f"{cid}-*.md"))
    for path in found:
        try:
            return path.read_text(encoding="utf-8", errors="replace"), found
        except OSError:
            continue
    return None, found


def _cleanup_candidate_drafts(vault: Path, state_dir: Path, cid: str) -> None:
    candidates.remove_draft(state_dir, cid)
    inbox = vault / "00_Inbox"
    if inbox.is_dir():
        for path in inbox.glob(f"{cid}-*.md"):
            path.unlink(missing_ok=True)


def _strip_frontmatter(text: str) -> str:
    fm_lines, body = frontmatter.split_frontmatter(text)
    return body.lstrip("\n") if fm_lines is not None else text.strip()


def _safe_note_stem(title: str) -> str:
    cleaned = SAFE_FILENAME_RE.sub(" ", title).strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return (cleaned or "Nota")[:96].rstrip(" .")


def _unique_note_path(vault: Path, stem: str, *, dated_suffix: str | None = None) -> str:
    rel = Path("20_Permanent_Notes") / f"{stem}.md"
    if not (vault / rel).exists():
        return rel.as_posix()
    if dated_suffix:
        dated_rel = Path("20_Permanent_Notes") / f"{stem} ({dated_suffix}).md"
        if not (vault / dated_rel).exists():
            return dated_rel.as_posix()
    for n in range(2, 100):
        cand_rel = Path("20_Permanent_Notes") / f"{stem} ({n}).md"
        if not (vault / cand_rel).exists():
            return cand_rel.as_posix()
    raise RuntimeError(f"cannot allocate unique note filename for {stem}")


def _note_projects(data: dict[str, Any]) -> set[str]:
    projects: set[str] = set()
    prov = str(data.get("provenance") or "").strip().casefold()
    if prov and prov not in ("manual", "unknown"):
        projects.add(prov)
    seen = data.get("seen_in")
    if isinstance(seen, list):
        for item in seen:
            val = str(item).strip().casefold()
            if val:
                projects.add(val)
    elif isinstance(seen, str) and seen.strip():
        projects.add(seen.strip().casefold())
    return projects


def _active_matches(vault: Path, cand: candidates.Candidate, limit: int = MAX_MATCHES) -> list[dict[str, Any]]:
    raw_hits: list[dict[str, Any]] = []
    db_path = vault_index.default_db_path(vault)
    if vault_index.index_enabled() and db_path.is_file():
        try:
            raw_hits = vault_index.search_fts(cand.title, db_path, limit=limit + 3)
        except sqlite3.Error:
            raw_hits = []
    if not raw_hits:
        for m in review.matches_for(vault, cand, limit=limit + 3):
            raw_hits.append({
                "path": m.path,
                "title": m.title,
                "type": "",
                "summary": "",
                "coverage": m.coverage,
                "confidence": "",
                "score": 0.0,
                "terms": m.terms,
            })

    matches: list[dict[str, Any]] = []
    for hit in raw_hits:
        rel_path = str(hit.get("path") or "")
        note_path = vault / rel_path
        if not note_path.is_file():
            continue
        try:
            data, _, body = frontmatter.read_note(note_path)
        except OSError:
            continue
        status = vault_sync.clean_value(data.get("status")) or "active"
        if status in ("superseded", "archived"):
            continue
        matches.append({
            "path": rel_path,
            "stem": note_path.stem,
            "title": gm.clean_title(data.get("title"), note_path.stem),
            "type": str(data.get("type") or hit.get("type") or ""),
            "status": status,
            "confidence": str(data.get("confidence") or hit.get("confidence") or ""),
            "tags": data.get("tags") or [],
            "provenance": str(data.get("provenance") or ""),
            "seen_in": data.get("seen_in") if isinstance(data.get("seen_in"), list) else [],
            "projects": _note_projects(data),
            "coverage": float(hit.get("coverage") or 0.0),
            "terms": int(hit.get("terms") or 0),
            "summary": str(hit.get("summary") or gm.extract_summary(body)),
            "body_excerpt": body.strip()[:MAX_MATCH_EXCERPT],
        })
        if len(matches) >= limit:
            break
    return matches


def _strict_duplicate_hit(cand: candidates.Candidate, matches: list[dict[str, Any]]) -> dict[str, Any] | None:
    proj = cand.project.strip().casefold()
    for m in matches:
        if (
            m["coverage"] >= review.DROP_COVERAGE
            and m["terms"] >= review.MIN_COVERAGE_TERMS
            and m["type"] == cand.kind
            and (not proj or proj in m["projects"])
        ):
            return m
    return None


def _build_jev_bundle(cand: candidates.Candidate, draft_body: str, matches: list[dict[str, Any]]) -> tuple[dict[str, Any], dict[str, Any]]:
    state: dict[str, Any] = {
        "candidate": {
            "kind": cand.kind,
            "title": cand.title,
            "summary": cand.summary,
            "project": cand.project,
            "source": cand.source,
            "count": cand.count,
            "sessions": cand.sessions,
            "age_label": f"{cand.age_days}d",
            "draft_excerpt": draft_body[:MAX_DRAFT_EXCERPT],
        },
        "matches": [
            {
                "path": m["path"],
                "title": m["title"],
                "type": m["type"],
                "status": m["status"],
                "confidence": m["confidence"],
                "coverage": m["coverage"],
                "body_excerpt": m["body_excerpt"],
            }
            for m in matches
        ],
    }

    questions: dict[str, Any] = {
        "is_lasting_knowledge": {
            "type": "noul",
            "instructions": "Does this candidate express reusable engineering knowledge that remains useful across sessions?",
            "criteria": {
                "true": "Captures a concrete bug trap, architecture pattern, technical decision, or reusable concept.",
                "false": "Session log noise, transient status, empty stub, or non-reusable task chatter.",
            },
        },
        "has_concrete_substance": {
            "type": "noul",
            "instructions": "Does the candidate state concrete technical cause, condition, or actionable guidance?",
            "criteria": {
                "true": "Names specific mechanisms, commands, errors, constraints, or trade-offs.",
                "false": "Vague assertion with no verifiable mechanism or actionable detail.",
            },
        },
        "reusability_level": {
            "type": "score",
            "instructions": "Rate reusability from ephemeral session noise (0) to cross-project rule (3).",
            "criteria": [
                "Ephemeral session noise or unreadable artifact.",
                "Single-task detail with little future reuse.",
                "Reusable within one project or subsystem.",
                "Cross-project rule, pattern, or trap worth remembering globally.",
            ],
        },
    }

    if matches:
        for idx, m in enumerate(matches):
            questions[f"same_topic_as_match_{idx}"] = {
                "type": "noul",
                "instructions": f"Is the candidate about the same core topic as existing note '{m['title']}'?",
            }
        questions["relation_to_match"] = {
            "type": "choice",
            "instructions": "Compared to the closest matching existing note, how does the candidate relate?",
            "criteria": {
                "pure_duplicate": "Restates the same conclusion with no meaningful new guidance.",
                "extends_existing": "Adds a new nuance, edge case, project confirmation, or failure detail to the same topic.",
                "contradicts_or_replaces": "Invalidates, reverses, or replaces the core guidance of the existing note.",
                "distinct_topic": "Covers a separate technical topic that deserves its own note.",
            },
        }
        questions["contradicts_existing"] = {
            "type": "noul",
            "instructions": "Does the candidate contradict or invalidate an existing matching note so the old note should be superseded?",
        }

    return state, questions


def _evaluate_truth_table(
    cand: candidates.Candidate,
    matches: list[dict[str, Any]],
    answers: dict[str, Any],
) -> tuple[str, dict[str, Any] | None, str, list[float]]:
    v_last = jev_client.noul_prob(answers, "is_lasting_knowledge")
    v_sub = jev_client.noul_prob(answers, "has_concrete_substance")
    v_reuse, _ = jev_client.score_val(answers, "reusability_level")
    same_probs = [jev_client.noul_prob(answers, f"same_topic_as_match_{i}") or 0.0 for i in range(len(matches))]

    if v_last is None or v_sub is None or v_reuse is None:
        return "tiebreak", None, "incomplete-jev-value-answers", same_probs

    if v_last < 0.3 or v_sub < 0.3 or v_reuse < 0.8:
        if cand.sessions >= 2:
            return "tiebreak", None, "low-value-but-recurrent", same_probs
        return "drop", None, "jev-low-value", same_probs

    if not (v_last > 0.7 and v_sub > 0.7):
        return "tiebreak", None, "middle-band-value", same_probs

    if not matches or all(p < 0.3 for p in same_probs):
        return "create", None, "jev-distinct-new", same_probs

    ranked = sorted(enumerate(same_probs), key=lambda kv: kv[1], reverse=True)
    best_idx, best_same = ranked[0]
    if len(ranked) >= 2 and ranked[1][1] >= 0.7 and (best_same - ranked[1][1]) <= 0.10:
        return "tiebreak", matches[best_idx], "close-multi-match-tie", same_probs

    if best_same < 0.7:
        return "tiebreak", matches[best_idx], "middle-band-same-topic", same_probs

    target = matches[best_idx]
    contra = jev_client.noul_prob(answers, "contradicts_existing")
    rel, rel_prob, _ = jev_client.choice_val(answers, "relation_to_match")
    if contra is None or rel is None:
        return "tiebreak", target, "incomplete-jev-match-answers", same_probs

    if contra > 0.7 or (rel == "contradicts_or_replaces" and contra >= 0.3):
        return "supersede", target, "jev-contradicts", same_probs

    if rel == "extends_existing" and rel_prob >= 0.5 and contra < 0.3:
        return "absorb", target, "jev-extends", same_probs

    if rel == "pure_duplicate" and rel_prob >= 0.7 and contra < 0.3:
        proj = cand.project.strip().casefold()
        if proj and proj not in target["projects"]:
            return "absorb", target, "jev-cross-project-confirm", same_probs
        return "drop", target, "jev-pure-duplicate", same_probs

    if rel == "distinct_topic" and rel_prob >= 0.7 and contra < 0.3:
        return "create", None, "jev-distinct-topic", same_probs

    return "tiebreak", target, "jev-conflicting-match-signals", same_probs


def _coder7b_decide(
    cand: candidates.Candidate,
    draft_body: str,
    matches: list[dict[str, Any]],
    *,
    profile: str,
    reason_hint: str,
) -> tuple[str | None, dict[str, Any] | None, str]:
    sys_prompt = (
        "You are a deterministic memory consolidator. Output ONLY one JSON object on a single line:\n"
        '{"verdict":"drop|absorb|supersede|create","target_path":"relative/path.md or null","reason":"short reason"}\n'
        "Use target_path only from the provided matches when verdict is absorb or supersede."
    )
    match_desc = "\n".join(
        f"- path: {m['path']} | title: {m['title']} | type: {m['type']} | projects: {sorted(m['projects'])}\n  excerpt: {m['body_excerpt'][:600]}"
        for m in matches
    ) or "(none)"
    user_prompt = (
        f"Escalation reason: {reason_hint}\n"
        f"Candidate: kind={cand.kind}, project={cand.project}, sessions={cand.sessions}, title={cand.title}\n"
        f"Summary: {cand.summary}\n"
        f"Draft excerpt:\n{draft_body[:1000]}\n\n"
        f"Active matches:\n{match_desc}\n"
    )
    ok, raw = maintenance.run_llm_batch_one(
        job_id=f"decide-{cand.id}",
        system_prompt=sys_prompt,
        user_prompt=user_prompt,
        profile=profile,
        max_tokens=400,
    )
    if not ok:
        return None, None, raw
    m = re.search(r"\{.*\}", raw, re.DOTALL)
    if not m:
        return None, None, "invalid-coder7b-json"
    try:
        parsed = json.loads(m.group(0))
    except ValueError:
        return None, None, "invalid-coder7b-json"
    verdict = str(parsed.get("verdict") or "").strip().lower()
    if verdict not in ("drop", "absorb", "supersede", "create"):
        return None, None, "invalid-coder7b-verdict"
    target = None
    if verdict in ("absorb", "supersede"):
        tpath = str(parsed.get("target_path") or "").strip()
        target = next((item for item in matches if item["path"] == tpath), None)
        if target is None:
            return None, None, "missing-or-unknown-target-path"
    return verdict, target, str(parsed.get("reason") or reason_hint)[:200]


def _verified_link_targets(
    vault: Path,
    matches: list[dict[str, Any]],
    same_probs: list[float],
    exclude_path: str = "",
) -> list[str]:
    targets: list[str] = []
    seen: set[str] = set()

    def add_rel(rel_path: str) -> None:
        if not rel_path or rel_path == exclude_path:
            return
        stem = Path(rel_path).stem
        key = stem.casefold()
        if key not in seen:
            seen.add(key)
            targets.append(stem)

    for idx, m in enumerate(matches):
        prob = same_probs[idx] if idx < len(same_probs) else 1.0
        if not same_probs or prob >= 0.3:
            add_rel(m["path"])

    db_path = vault_index.default_db_path(vault)
    if db_path.is_file() and matches:
        try:
            conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
            try:
                for m in matches[:2]:
                    rows = conn.execute(
                        "SELECT target_path FROM note_edges WHERE source_path = ? AND weight >= 0.50 ORDER BY weight DESC LIMIT 3",
                        (m["path"],),
                    ).fetchall()
                    for (tpath,) in rows:
                        add_rel(str(tpath))
                        if len(targets) >= MAX_LINK_TARGETS:
                            break
                    if len(targets) >= MAX_LINK_TARGETS:
                        break
            finally:
                conn.close()
        except sqlite3.Error:
            pass

    return targets[:MAX_LINK_TARGETS]


def sanitize_wikilinks(body: str, link_index: sb.LinkIndex) -> str:
    """Strip `[[` / `]]` from unverified wikilinks outside code blocks."""
    out_lines: list[str] = []
    fence: str | None = None
    for line in body.splitlines(keepends=True):
        marker = line.lstrip()[:3]
        if fence is None and marker in ("```", "~~~"):
            fence = marker
            out_lines.append(line)
            continue
        if fence is not None:
            if marker == fence:
                fence = None
            out_lines.append(line)
            continue

        def _repl(match: re.Match[str]) -> str:
            raw_inner = match.group(1)
            alias = match.group(2)
            target = sb.clean_link_target(raw_inner)
            if target and sb.link_resolves(target, link_index):
                return match.group(0)
            return alias or raw_inner

        out_lines.append(gm.WIKILINK.sub(_repl, line))
    return "".join(out_lines)


def append_connections(body: str, stems: list[str]) -> str:
    """Deterministically ensure missing `- [[stem]]` entries exist under `## Conexões`."""
    if not stems:
        return body
    existing = {
        sb.clean_link_target(m.group(1)).casefold()
        for m in gm.WIKILINK.finditer(sb.strip_code(body))
        if "\n" not in m.group(1)
    }
    missing = [s for s in stems if s.casefold() not in existing]
    if not missing:
        return body
    lines_to_add = [f"- [[{s}]]" for s in missing]
    stripped = body.rstrip("\n")
    if CONEXAO_HEADING_RE.search(stripped):
        return stripped + "\n" + "\n".join(lines_to_add) + "\n"
    return stripped + "\n\n## Conexões\n\n" + "\n".join(lines_to_add) + "\n"


def _has_valid_draft_body(cand: candidates.Candidate, body: str) -> bool:
    if not body.strip():
        return False
    if secret_scan.scan_text(body):
        return False
    if cand.kind in vault_sync.SECTION_TYPES and not vault_sync.NEGATIVE_SECTION.search(body):
        return False
    return True


def _draft_new_body(
    cand: candidates.Candidate,
    existing_draft: str,
    *,
    profile: str,
) -> tuple[bool, str]:
    clean_existing = _strip_frontmatter(existing_draft) if existing_draft else ""
    if _has_valid_draft_body(cand, clean_existing):
        return True, clean_existing

    need_neg = cand.kind in vault_sync.SECTION_TYPES
    sys_prompt = (
        "Escreva o corpo Markdown (sem frontmatter YAML) de uma nota atômica em português para o Second Brain. "
        + (
            "Para notas `trap` ou `pattern`, inclua obrigatoriamente a seção `## O que NÃO funcionou`."
            if need_neg
            else ""
        )
    )
    user_prompt = (
        f"Tipo: {cand.kind}\nTítulo: {cand.title}\nProjeto: {cand.project}\nResumo: {cand.summary}\n"
        + (f"Rascunho base:\n{clean_existing[:2000]}\n" if clean_existing else "")
    )

    for attempt in range(2):
        extra = "\nObrigatório: inclua `## O que NÃO funcionou` explicando o que falhou ou como foi testado." if (attempt == 1 and need_neg) else ""
        ok, text = maintenance.run_llm_batch_one(
            job_id=f"draft-{cand.id}-{attempt}",
            system_prompt=sys_prompt,
            user_prompt=user_prompt + extra,
            profile=profile,
        )
        if not ok:
            return False, text
        body = _strip_frontmatter(text)
        if _has_valid_draft_body(cand, body):
            return True, body
    return False, "missing-negative-section-or-secret"


def _draft_delta_section(
    cand: candidates.Candidate,
    existing_draft: str,
    target: dict[str, Any],
    *,
    profile: str,
    today: str,
) -> tuple[bool, str]:
    sys_prompt = (
        "Você gera uma seção curta de atualização incremental em Markdown (sem frontmatter) para anexar ao fim de uma nota existente. "
        "Se o candidato não trouxer informação nova além da nota existente, responda exatamente `NO_DELTA`."
    )
    user_prompt = (
        f"Nota existente ({target['title']}):\n{target['body_excerpt'][:1500]}\n\n"
        f"Candidato ({cand.project}): {cand.title}\nResumo: {cand.summary}\n"
        + (f"Rascunho:\n{existing_draft[:1200]}\n" if existing_draft else "")
        + f"\nComece com o cabeçalho `## Atualização ({today} — {cand.project or 'global'})` quando houver detalhe novo."
    )
    ok, text = maintenance.run_llm_batch_one(
        job_id=f"delta-{cand.id}",
        system_prompt=sys_prompt,
        user_prompt=user_prompt,
        profile=profile,
        max_tokens=800,
    )
    if not ok:
        return False, text
    cleaned = _strip_frontmatter(text)
    if cleaned.strip() == "NO_DELTA" or not cleaned.strip():
        return True, ""
    if secret_scan.scan_text(cleaned):
        return False, "delta-secret-scan-failed"
    if not cleaned.lstrip().startswith("##"):
        cleaned = f"## Atualização ({today} — {cand.project or 'global'})\n\n{cleaned}"
    return True, cleaned


def _render_new_frontmatter(
    cand: candidates.Candidate,
    *,
    today: str,
    supersedes: str | None = None,
) -> tuple[dict[str, Any], list[str]]:
    data: dict[str, Any] = {
        "title": cand.title,
        "type": cand.kind,
        "tags": [cand.kind] + ([cand.project] if cand.project else []),
        "created": today,
        "provenance": cand.project or "agent",
        "confidence": "low",
        "scope": "global",
    }
    order = ["title", "type", "tags", "created", "provenance", "confidence", "scope"]
    if cand.project:
        data["seen_in"] = [cand.project]
        order.append("seen_in")
    data["verified"] = f"{today} via consolidate ({cand.project or 'agent'})"
    order.append("verified")
    if supersedes:
        data["supersedes"] = f"[[{supersedes}]]"
        order.append("supersedes")
    return data, order


def _apply_absorb_frontmatter(
    vault: Path,
    state_dir: Path,
    target_rel: str,
    cand: candidates.Candidate,
    today: str,
) -> tuple[dict[str, Any], list[str], str]:
    data, order, body = frontmatter.read_note(vault / target_rel)
    seen = data.get("seen_in")
    seen_list = list(seen) if isinstance(seen, list) else ([str(seen).strip()] if seen else [])
    proj = cand.project.strip()
    if proj and proj.casefold() not in {s.casefold() for s in seen_list}:
        seen_list.append(proj)
    if seen_list:
        data["seen_in"] = seen_list
        if "seen_in" not in order:
            order.append("seen_in")

    new_verified = f"{today} via consolidate ({proj or 'agent'})"
    data["verified"] = new_verified
    if "verified" not in order:
        order.append("verified")

    cur_conf = vault_sync.clean_value(data.get("confidence")) or "low"
    if cur_conf == "low" and (len(seen_list) >= 2 or cand.sessions >= 2):
        cur_conf = "medium"
    if cur_conf == "medium":
        reads = vault_sync.telemetry_reads(state_dir, target_rel)
        if reads >= 2 or len(seen_list) >= 3 or "test" in new_verified.lower():
            cur_conf = "high"
    data["confidence"] = cur_conf
    if "confidence" not in order:
        order.append("confidence")

    return data, order, body


def _call_vault_sync(
    vault: Path,
    *,
    notes: list[str],
    project: str,
    message: str,
    verdict: str,
    new_because: str | None = None,
    reason: str | None = None,
) -> tuple[bool, str]:
    cmd = [
        sys.executable,
        str(HERE / "vault_sync.py"),
        "--vault-path", str(vault),
        "--project-name", project or "consolidate",
        "--message", message,
        "--verdict", verdict,
    ]
    for n in notes:
        cmd.extend(["--note", n])
    if new_because:
        cmd.extend(["--new-because", new_because])
    if reason:
        cmd.extend(["--reason", reason])
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False, stdin=subprocess.DEVNULL)
    if proc.returncode != 0:
        return False, (proc.stderr or proc.stdout).strip()[:300]
    return True, proc.stdout.strip()


def consolidate(
    vault: Path,
    state_dir: Path,
    *,
    limit: int = DEFAULT_LIMIT,
    apply: bool = False,
    profile: str = "coder7b",
    unattended: bool = False,
) -> int:
    try:
        lock_ctx = maintenance.maintenance_lock(state_dir)
        lock_ctx.__enter__()
    except maintenance.MaintenanceBusy:
        maintenance.log_maintenance(state_dir, {
            "stage": CONSOLIDATE_LOG,
            "apply": apply,
            "unattended": unattended,
            "outcome": "skipped-locked",
        })
        sys.stdout.write("consolidate: skipped (maintenance lock busy)\n")
        return 0

    counts = {"processed": 0, "dropped": 0, "absorbed": 0, "superseded": 0, "created": 0, "skipped": 0, "errors": 0}
    today = maintenance.today_iso()
    try:
        items, _ = candidates.load(state_dir)
        pending = candidates.live(items)[: max(0, limit)]
        link_index = sb.build_index(vault)
        batch_started = review.now_iso()
        review_id = f"consolidate-{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S')}"

        for cand in pending:
            counts["processed"] += 1
            draft_body = candidates.read_draft(state_dir, cand.id) or ""
            if not draft_body:
                inbox_body, _ = _read_inbox_draft(vault, cand.id)
                draft_body = inbox_body or ""

            # 1. Pre-Jev deterministic short-circuits
            if not cand.title.strip() or (cand.source == "observer" and review.NOISE.search(cand.title)):
                verdict, target, decision_source, reason, same_probs = "drop", None, "deterministic", "observer-noise", []
            else:
                matches = _active_matches(vault, cand, limit=MAX_MATCHES)
                dup = _strict_duplicate_hit(cand, matches)
                if dup is not None:
                    verdict, target, decision_source, reason, same_probs = "drop", dup, "deterministic", "strict-duplicate", [1.0]
                else:
                    state, questions = _build_jev_bundle(cand, draft_body, matches)
                    deny = jev_denylist.check_payload(vault, candidate=state["candidate"], matches=matches)
                    if not deny.allowed:
                        verdict, target, reason = _coder7b_decide(
                            cand, draft_body, matches, profile=profile, reason_hint=deny.reason or "denylist"
                        )
                        decision_source = "fallback"
                        same_probs = []
                    else:
                        jev_res = jev_client.ask_systemone(
                            state_dir=state_dir, state=state, questions=questions, stage="consolidate", ref_id=cand.id
                        )
                        if not jev_res.ok:
                            verdict, target, reason = _coder7b_decide(
                                cand, draft_body, matches, profile=profile, reason_hint=jev_res.reason
                            )
                            decision_source = "fallback"
                            same_probs = []
                        else:
                            verdict, target, reason, same_probs = _evaluate_truth_table(cand, matches, jev_res.answers)
                            decision_source = "jev"
                            if verdict == "tiebreak":
                                verdict, target, reason = _coder7b_decide(
                                    cand, draft_body, matches, profile=profile, reason_hint=reason
                                )
                                decision_source = "jev+coder7b-tiebreak"

            if verdict is None:
                counts["skipped"] += 1
                sys.stdout.write(f"[skip] {cand.id} ({cand.title}): {reason}\n")
                continue

            if not apply:
                target_str = f" -> {target['path']}" if target else ""
                sys.stdout.write(f"[dry-run] {cand.id} {verdict}{target_str} ({decision_source}: {reason})\n")
                continue

            # Apply verdict
            if verdict == "drop":
                _call_vault_sync(vault, notes=[], project=cand.project or "consolidate", message=f"drop {cand.id}", verdict="drop", reason=reason)
                review.record(
                    state_dir,
                    cand,
                    outcome="rejected",
                    review_id=review_id,
                    batch_started=batch_started,
                    verdict="drop",
                    decision_source=decision_source,
                    reason=reason,
                )
                _cleanup_candidate_drafts(vault, state_dir, cand.id)
                counts["dropped"] += 1
                continue

            if verdict == "create":
                ok, body = _draft_new_body(cand, draft_body, profile=profile)
                if not ok:
                    counts["skipped"] += 1
                    sys.stdout.write(f"[skip] {cand.id}: {body}\n")
                    continue
                rel_path = _unique_note_path(vault, _safe_note_stem(cand.title))
                conn_targets = _verified_link_targets(vault, matches if "matches" in locals() else [], same_probs, exclude_path=rel_path)
                body = append_connections(sanitize_wikilinks(body, link_index), conn_targets)
                fm_data, fm_order = _render_new_frontmatter(cand, today=today)
                frontmatter.write_note(vault / rel_path, fm_data, fm_order, body)
                ok_sync, sync_msg = _call_vault_sync(
                    vault,
                    notes=[rel_path],
                    project=cand.project or "consolidate",
                    message=f"docs(vault): create {Path(rel_path).stem} via consolidate",
                    verdict="save",
                    new_because=f"consolidate ({decision_source}): {reason}",
                )
                if not ok_sync:
                    (vault / rel_path).unlink(missing_ok=True)
                    counts["errors"] += 1
                    sys.stderr.write(f"[error] {cand.id} sync create failed: {sync_msg}\n")
                    continue
                link_index = sb.build_index(vault)
                review.record(
                    state_dir, cand, outcome="applied", review_id=review_id, batch_started=batch_started,
                    verdict="create", note=rel_path, decision_source=decision_source, reason=reason,
                )
                _cleanup_candidate_drafts(vault, state_dir, cand.id)
                counts["created"] += 1
                continue

            if verdict == "absorb" and target is not None:
                target_rel = target["path"]
                ok, delta = _draft_delta_section(cand, draft_body, target, profile=profile, today=today)
                if not ok:
                    counts["skipped"] += 1
                    sys.stdout.write(f"[skip] {cand.id}: {delta}\n")
                    continue
                fm_data, fm_order, old_body = _apply_absorb_frontmatter(vault, state_dir, target_rel, cand, today)
                new_body = old_body
                if delta:
                    new_body = new_body.rstrip("\n") + "\n\n" + sanitize_wikilinks(delta, link_index).strip() + "\n"
                conn_targets = _verified_link_targets(vault, matches if "matches" in locals() else [], same_probs, exclude_path=target_rel)
                new_body = append_connections(new_body, conn_targets)
                orig_text = (vault / target_rel).read_text(encoding="utf-8")
                frontmatter.write_note(vault / target_rel, fm_data, fm_order, new_body)
                ok_sync, sync_msg = _call_vault_sync(
                    vault,
                    notes=[target_rel],
                    project=cand.project or "consolidate",
                    message=f"docs(vault): absorb {cand.id} into {Path(target_rel).stem}",
                    verdict="absorb",
                )
                if not ok_sync:
                    (vault / target_rel).write_text(orig_text, encoding="utf-8")
                    counts["errors"] += 1
                    sys.stderr.write(f"[error] {cand.id} sync absorb failed: {sync_msg}\n")
                    continue
                review.record(
                    state_dir, cand, outcome="applied", review_id=review_id, batch_started=batch_started,
                    verdict="absorb", note=target_rel, decision_source=decision_source, reason=reason,
                )
                _cleanup_candidate_drafts(vault, state_dir, cand.id)
                counts["absorbed"] += 1
                continue

            if verdict == "supersede" and target is not None:
                old_rel = target["path"]
                ok, new_body = _draft_new_body(cand, draft_body, profile=profile)
                if not ok:
                    counts["skipped"] += 1
                    sys.stdout.write(f"[skip] {cand.id}: {new_body}\n")
                    continue
                new_rel = _unique_note_path(vault, _safe_note_stem(cand.title), dated_suffix=today)
                conn_targets = _verified_link_targets(vault, matches if "matches" in locals() else [], same_probs, exclude_path=new_rel)
                new_body = append_connections(sanitize_wikilinks(new_body, link_index), conn_targets)
                new_fm, new_order = _render_new_frontmatter(cand, today=today, supersedes=Path(old_rel).stem)

                old_orig = (vault / old_rel).read_text(encoding="utf-8")
                old_fm, old_order, old_body = frontmatter.read_note(vault / old_rel)
                old_fm["status"] = "superseded"
                if "status" not in old_order:
                    old_order.append("status")

                frontmatter.write_note(vault / old_rel, old_fm, old_order, old_body)
                frontmatter.write_note(vault / new_rel, new_fm, new_order, new_body)
                ok_sync, sync_msg = _call_vault_sync(
                    vault,
                    notes=[new_rel, old_rel],
                    project=cand.project or "consolidate",
                    message=f"docs(vault): supersede {Path(old_rel).stem} with {Path(new_rel).stem}",
                    verdict="supersede",
                    new_because=f"supersedes {old_rel}: {reason}",
                )
                if not ok_sync:
                    (vault / old_rel).write_text(old_orig, encoding="utf-8")
                    (vault / new_rel).unlink(missing_ok=True)
                    counts["errors"] += 1
                    sys.stderr.write(f"[error] {cand.id} sync supersede failed: {sync_msg}\n")
                    continue
                link_index = sb.build_index(vault)
                review.record(
                    state_dir, cand, outcome="applied", review_id=review_id, batch_started=batch_started,
                    verdict="supersede", note=new_rel, superseded=old_rel, decision_source=decision_source, reason=reason,
                )
                _cleanup_candidate_drafts(vault, state_dir, cand.id)
                counts["superseded"] += 1

        b_stat = jev_client.budget_status(state_dir)
        outcome = "ok" if counts["errors"] == 0 else "partial-error"
        maintenance.log_maintenance(state_dir, {
            "stage": CONSOLIDATE_LOG,
            "apply": apply,
            "unattended": unattended,
            "outcome": outcome,
            "budget_ratio": b_stat["ratio"],
            **counts,
        })
        return 0 if counts["errors"] == 0 else 1
    finally:
        lock_ctx.__exit__(None, None, None)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault-path", type=Path, default=Path(os.environ.get("SECOND_BRAIN_VAULT") or sb.DEFAULT_VAULT_ROOT))
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--unattended", action="store_true")
    parser.add_argument("--profile", default=os.environ.get("SB_TRIAGE_PROFILE", "coder7b"))
    args = parser.parse_args(argv)
    state_dir = Path(os.environ.get("SECOND_BRAIN_STATE_DIR") or Path.home() / ".local/state/second-brain")
    return consolidate(
        args.vault_path.resolve(),
        state_dir,
        limit=args.limit,
        apply=args.apply,
        profile=args.profile,
        unattended=args.unattended,
    )


if __name__ == "__main__":
    raise SystemExit(main())

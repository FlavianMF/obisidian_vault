#!/usr/bin/env python3
"""Scheduled vault gardener (`sb garden`) for Onda 4 linking, telemetry promotion, and doctor warnings."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import os
import re
import sqlite3
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import candidates  # noqa: E402
import consolidate  # noqa: E402
import generate_manifests as gm  # noqa: E402
import review  # noqa: E402
import sb  # noqa: E402
import vault_index  # noqa: E402
import vault_sync  # noqa: E402
from lib import frontmatter, jev_client, jev_denylist, maintenance  # noqa: E402

DEFAULT_LIMIT = 20
COOLDOWN_DAYS = 180
HALF_LIFE_DAYS = 60.0
MAX_SESSION_NOTES = 15
EXPLICIT_FLOOR = 0.20
IMPLICIT_PRUNE = 0.05
CRYSTALLIZE_MIN_COACT = 3
CRYSTALLIZE_MIN_WEIGHT = 0.60


def _garden_cooldowns(state_dir: Path, today: dt.date) -> set[tuple[str, str]]:
    """Return `(note_rel, check)` pairs still inside their 180-day garden cooldown."""
    active: set[tuple[str, str]] = set()
    cutoff = today - dt.timedelta(days=COOLDOWN_DAYS)
    for line in candidates.read_lines(state_dir / candidates.REVIEW_LOG):
        try:
            raw = json.loads(line)
        except ValueError:
            continue
        if not isinstance(raw, dict) or raw.get("stage") != "garden":
            continue
        note = raw.get("note")
        check = raw.get("check")
        on = gm.parse_date(str(raw.get("on") or ""))
        if isinstance(note, str) and isinstance(check, str) and on and on >= cutoff:
            active.add((note, check))
    return active


def _record_garden_event(state_dir: Path, *, note: str, check: str, outcome: str, today: dt.date, **extra) -> None:
    review.log_event(state_dir, {
        "stage": "garden",
        "note": note,
        "check": check,
        "outcome": outcome,
        "on": today.isoformat(),
        **extra,
    })


def _session_reads(state_dir: Path, surviving: set[str]) -> list[tuple[str, int, list[str]]]:
    """Read `.opened` and `.used` (`read\\t<rel>`) files, returning `(sid, mtime_int, unique_notes)`."""
    if not state_dir.is_dir():
        return []
    by_sid: dict[str, tuple[int, list[str]]] = {}
    for path in sorted(state_dir.iterdir()):
        if not path.is_file():
            continue
        if path.name.endswith(".opened"):
            sid = path.name[:-7]
            is_used = False
        elif path.name.endswith(".used"):
            sid = path.name[:-5]
            is_used = True
        else:
            continue
        if not sid:
            continue
        try:
            mtime = int(path.stat().st_mtime)
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        prev_mtime, prev_notes = by_sid.get(sid, (0, []))
        seen = set(prev_notes)
        merged = list(prev_notes)
        for line in lines:
            s = line.strip()
            if is_used:
                if not s.startswith("read\t"):
                    continue
                rel = s.split("\t", 1)[1].strip()
            else:
                rel = s
            if rel in surviving and rel not in seen:
                seen.add(rel)
                merged.append(rel)
                if len(merged) >= MAX_SESSION_NOTES:
                    break
        by_sid[sid] = (max(prev_mtime, mtime), merged[:MAX_SESSION_NOTES])
    return [(sid, mt, notes) for sid, (mt, notes) in by_sid.items() if notes]


def update_note_edges(
    vault: Path,
    state_dir: Path,
    *,
    now_ts: int | None = None,
    apply: bool = False,
) -> list[tuple[str, str]]:
    """Reinforce co-used pairs, decay old edges, and return `(source_path, target_path)` crystallization pairs."""
    db_path = vault_index.default_db_path(vault)
    if not vault_index.index_enabled():
        return []
    if not db_path.is_file():
        if not apply:
            return []
        vault_index.build_index(vault, db_path)

    ts = int(time.time()) if now_ts is None else now_ts
    surviving = {rel.as_posix() for _, rel in gm.iter_notes(vault)}
    sessions = _session_reads(state_dir, surviving)

    conn = sqlite3.connect(db_path if apply else f"file:{db_path}?mode=ro", uri=not apply)
    try:
        tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        if "note_edges" not in tables or "edge_sessions" not in tables:
            if not apply:
                return []
            conn.executescript(vault_index.NOTE_EDGES_SCHEMA)

        edges: dict[tuple[str, str], list[Any]] = {}
        for src, dst, w, coact, is_exp, last_t, created in conn.execute(
            "SELECT source_path, target_path, weight, coactivations, is_explicit, last_traversed, created_at FROM note_edges"
        ):
            if src in surviving and dst in surviving:
                edges[(src, dst)] = [float(w), int(coact), int(is_exp), int(last_t), int(created)]

        processed_sessions = {
            sid: (int(mt), int(nc))
            for sid, mt, nc in conn.execute("SELECT session_id, last_mtime, note_count FROM edge_sessions")
        }

        updated_sessions: list[tuple[str, int, int]] = []
        for sid, mtime, notes in sessions:
            prev = processed_sessions.get(sid)
            if prev and prev[0] >= mtime and prev[1] >= len(notes):
                continue
            updated_sessions.append((sid, mtime, len(notes)))
            for i in range(len(notes)):
                for j in range(i + 1, len(notes)):
                    a, b = notes[i], notes[j]
                    for src, dst in ((a, b), (b, a)):
                        if (src, dst) in edges:
                            row = edges[(src, dst)]
                            row[0] = min(1.0, round(row[0] + 0.10, 4))
                            row[1] += 1
                            row[3] = ts
                        else:
                            edges[(src, dst)] = [0.20, 1, 0, ts, ts]

        # Decay and prune
        kept_edges: dict[tuple[str, str], list[Any]] = {}
        crystallize: list[tuple[str, str]] = []
        for pair, row in edges.items():
            w, coact, is_exp, last_t, created = row
            age_days = max(0.0, (ts - last_t) / 86400.0)
            decayed = w * math.pow(0.5, age_days / HALF_LIFE_DAYS)
            if is_exp == 1:
                decayed = max(EXPLICIT_FLOOR, decayed)
                kept_edges[pair] = [round(decayed, 4), coact, is_exp, last_t, created]
            else:
                if decayed < IMPLICIT_PRUNE:
                    continue
                decayed_r = round(decayed, 4)
                kept_edges[pair] = [decayed_r, coact, is_exp, last_t, created]
                if coact >= CRYSTALLIZE_MIN_COACT and decayed_r >= CRYSTALLIZE_MIN_WEIGHT:
                    crystallize.append(pair)

        if apply:
            conn.execute("DELETE FROM note_edges")
            conn.executemany(
                "INSERT INTO note_edges(source_path, target_path, weight, coactivations, is_explicit, last_traversed, created_at) "
                "VALUES (?,?,?,?,?,?,?)",
                [(s, d, r[0], r[1], r[2], r[3], r[4]) for (s, d), r in kept_edges.items()],
            )
            for sid, mtime, ncount in updated_sessions:
                conn.execute(
                    "INSERT OR REPLACE INTO edge_sessions(session_id, last_mtime, note_count) VALUES (?,?,?)",
                    (sid, mtime, ncount),
                )
            conn.commit()
    finally:
        conn.close()

    return crystallize


def _in_degree_map(vault: Path) -> dict[str, int]:
    db_path = vault_index.default_db_path(vault)
    counts: dict[str, int] = defaultdict(int)
    if not db_path.is_file():
        return counts
    try:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        try:
            for dst, cnt in conn.execute("SELECT target_path, COUNT(*) FROM note_edges GROUP BY target_path"):
                counts[str(dst)] = int(cnt)
        finally:
            conn.close()
    except sqlite3.Error:
        pass
    return counts


def _deterministic_link_target(
    raw_target: str,
    vault: Path,
    link_index: sb.LinkIndex,
    folded_titles: dict[str, list[str]],
    supersedes_map: dict[str, str],
) -> str | None:
    key = raw_target.strip().casefold()
    if key in supersedes_map:
        return supersedes_map[key]
    folded = vault_index.fold(raw_target.strip())
    cands = folded_titles.get(folded, [])
    if len(cands) == 1:
        return Path(cands[0]).stem
    # Also check folded stems
    stem_matches = [
        paths[0] for stem_cf, paths in link_index.stems.items()
        if len(paths) == 1 and vault_index.fold(stem_cf) == folded
    ]
    if len(stem_matches) == 1:
        return Path(stem_matches[0]).stem
    return None


def _rewrite_wikilink(body: str, raw_target: str, replacement_stem: str | None) -> str:
    """Replace `[[raw_target]]` with `[[replacement_stem|raw_target]]` or strip brackets when None."""
    pattern = re.compile(r"\[\[" + re.escape(raw_target) + r"(?:\|([^\]]*))?\]\]")

    def _repl(m: re.Match[str]) -> str:
        alias = m.group(1) or raw_target
        if replacement_stem is None:
            return alias
        return f"[[{replacement_stem}|{alias}]]"

    out: list[str] = []
    fence: str | None = None
    for line in body.splitlines(keepends=True):
        marker = line.lstrip()[:3]
        if fence is None and marker in ("```", "~~~"):
            fence = marker
            out.append(line)
            continue
        if fence is not None:
            if marker == fence:
                fence = None
            out.append(line)
            continue
        out.append(pattern.sub(_repl, line))
    return "".join(out)


def _coder7b_stale_fallback(note_rel: str, body: str, matches: list[dict[str, Any]], *, profile: str) -> str:
    sys_prompt = (
        "Output ONLY JSON: {\"action\":\"keep_timeless|needs_reverification|archive_obsolete\"}."
    )
    match_text = "\n".join(f"- {m['title']}: {m['body_excerpt'][:400]}" for m in matches) or "(none)"
    ok, raw = maintenance.run_llm_batch_one(
        job_id=f"garden-stale-{Path(note_rel).stem[:24]}",
        system_prompt=sys_prompt,
        user_prompt=f"Note: {note_rel}\n{body[:1200]}\nNewer notes:\n{match_text}\n",
        profile=profile,
        max_tokens=200,
    )
    if not ok:
        return "needs_reverification"
    m = re.search(r"\{.*\}", raw, re.DOTALL)
    if not m:
        return "needs_reverification"
    try:
        act = str(json.loads(m.group(0)).get("action") or "")
    except ValueError:
        return "needs_reverification"
    return act if act in ("keep_timeless", "needs_reverification", "archive_obsolete") else "needs_reverification"


def _coder7b_link_fallback(note_rel: str, broken: str, context: str, cands: list[dict[str, Any]], *, profile: str) -> tuple[str, str | None]:
    sys_prompt = (
        "Output ONLY JSON: {\"action\":\"match|strip|keep\",\"path\":\"matched/path.md or null\"}."
    )
    cand_text = "\n".join(f"- {c['path']} ({c['title']}): {c['body_excerpt'][:300]}" for c in cands) or "(none)"
    ok, raw = maintenance.run_llm_batch_one(
        job_id=f"garden-link-{Path(note_rel).stem[:24]}",
        system_prompt=sys_prompt,
        user_prompt=f"Broken link: [[{broken}]]\nContext: {context[:500]}\nCandidates:\n{cand_text}\n",
        profile=profile,
        max_tokens=200,
    )
    if not ok:
        return "keep", None
    m = re.search(r"\{.*\}", raw, re.DOTALL)
    if not m:
        return "keep", None
    try:
        parsed = json.loads(m.group(0))
    except ValueError:
        return "keep", None
    act = str(parsed.get("action") or "keep")
    if act == "match":
        tpath = str(parsed.get("path") or "")
        if any(c["path"] == tpath for c in cands):
            return "match", Path(tpath).stem
    if act == "strip":
        return "strip", None
    return "keep", None


def garden(
    vault: Path,
    state_dir: Path,
    *,
    limit: int = DEFAULT_LIMIT,
    apply: bool = False,
    profile: str = "coder7b",
    unattended: bool = False,
    stale_days: int = gm.DEFAULT_STALE_DAYS,
    today: dt.date | None = None,
) -> int:
    try:
        lock_ctx = maintenance.maintenance_lock(state_dir)
        lock_ctx.__enter__()
    except maintenance.MaintenanceBusy:
        maintenance.log_maintenance(state_dir, {
            "stage": "garden",
            "apply": apply,
            "unattended": unattended,
            "outcome": "skipped-locked",
        })
        sys.stdout.write("garden: skipped (maintenance lock busy)\n")
        return 0

    day = today or dt.date.today()
    counts = {"crystallized": 0, "promoted": 0, "links_fixed": 0, "stale_verified": 0, "archived": 0, "cooldowns": 0}
    try:
        issues = sb.run_doctor(vault, stale_days, day)
        errors = [i for i in issues if i.severity == sb.ERROR]
        if errors:
            maintenance.log_maintenance(state_dir, {
                "stage": "garden",
                "apply": apply,
                "unattended": unattended,
                "outcome": "aborted-errors",
                "error_count": len(errors),
            })
            sys.stderr.write(f"garden: aborted on {len(errors)} error-level doctor issue(s)\n")
            return 1

        mutated: set[str] = set()
        backups: dict[str, str] = {}

        def snapshot(rel: str) -> None:
            if rel not in backups:
                backups[rel] = (vault / rel).read_text(encoding="utf-8")

        def budget_left() -> bool:
            return len(mutated) < max(0, limit)

        # Lane 1: Onda 4 note_edges reinforcement, decay & crystallization
        crystallize_pairs = update_note_edges(vault, state_dir, apply=apply)
        for src_rel, dst_rel in crystallize_pairs:
            if not budget_left():
                break
            src_path = vault / src_rel
            if not src_path.is_file():
                continue
            data, order, body = frontmatter.read_note(src_path)
            if (vault_sync.clean_value(data.get("status")) or "active") != "active":
                continue
            updated_body = consolidate.append_connections(body, [Path(dst_rel).stem])
            if updated_body != body:
                if apply:
                    snapshot(src_rel)
                    frontmatter.write_note(src_path, data, order, updated_body)
                    mutated.add(src_rel)
                else:
                    sys.stdout.write(f"[dry-run] crystallize {src_rel} -> [[{Path(dst_rel).stem}]]\n")
                counts["crystallized"] += 1

        # Lane 2: Standalone medium -> high confidence promotion sweep
        for path, rel in gm.iter_notes(vault):
            if not budget_left():
                break
            rel_str = rel.as_posix()
            if rel.parts and rel.parts[0] == gm.INBOX_DIR_NAME:
                continue
            data, order, body = frontmatter.read_note(path)
            if (vault_sync.clean_value(data.get("status")) or "active") != "active":
                continue
            if vault_sync.clean_value(data.get("confidence")) != "medium":
                continue
            if vault_sync.clean_value(data.get("scope")) == "project":
                continue
            reads = vault_sync.telemetry_reads(state_dir, rel_str)
            if reads >= 2 or vault_sync.seen_count(data) >= 3:
                if apply:
                    snapshot(rel_str)
                    data["confidence"] = "high"
                    if "confidence" not in order:
                        order.append("confidence")
                    frontmatter.write_note(path, data, order, body)
                    mutated.add(rel_str)
                else:
                    sys.stdout.write(f"[dry-run] promote {rel_str} medium -> high (reads={reads})\n")
                counts["promoted"] += 1

        cooldowns = _garden_cooldowns(state_dir, day)
        link_index = sb.build_index(vault)
        folded_titles: dict[str, list[str]] = defaultdict(list)
        supersedes_map: dict[str, str] = {}
        for path, rel in gm.iter_notes(vault):
            data, _, _ = frontmatter.read_note(path)
            t = gm.clean_title(data.get("title"), path.stem)
            folded_titles[vault_index.fold(t)].append(rel.as_posix())
            for sup in sb.normalize_supersedes(data.get("supersedes", [])):
                supersedes_map[sup.casefold()] = path.stem

        # Lane 3: warn unresolved-link
        for issue in issues:
            if not budget_left():
                break
            if issue.check != "unresolved-link" or (issue.path, "unresolved-link") in cooldowns:
                continue
            note_path = vault / issue.path
            if not note_path.is_file():
                continue
            broken = issue.detail.strip("[]")
            data, order, body = frontmatter.read_note(note_path)
            if (vault_sync.clean_value(data.get("status")) or "active") != "active":
                continue

            det_stem = _deterministic_link_target(broken, vault, link_index, folded_titles, supersedes_map)
            if det_stem:
                new_body = _rewrite_wikilink(body, broken, det_stem)
                if new_body != body:
                    if apply:
                        snapshot(issue.path)
                        frontmatter.write_note(note_path, data, order, new_body)
                        mutated.add(issue.path)
                    else:
                        sys.stdout.write(f"[dry-run] fix-link {issue.path}: [[{broken}]] -> [[{det_stem}|{broken}]]\n")
                    counts["links_fixed"] += 1
                continue

            # Ambiguous link -> Jev / coder7b fallback
            pseudo_cand = candidates.Candidate(
                id="lnk", ts=dt.datetime.now(dt.timezone.utc), kind="concept", title=broken,
                summary="", project="", source="garden",
            )
            cands = consolidate._active_matches(vault, pseudo_cand, limit=3)
            if not cands:
                if apply:
                    _record_garden_event(state_dir, note=issue.path, check="unresolved-link", outcome="cooldown-pending", today=day)
                    counts["cooldowns"] += 1
                continue

            idx_pos = body.find(f"[[{broken}")
            ctx = body[max(0, idx_pos - 250): idx_pos + 350] if idx_pos >= 0 else body[:600]
            deny = jev_denylist.check_payload(
                vault,
                candidate={"title": broken, "summary": "", "project": "", "tags": data.get("tags") or [], "draft_excerpt": ctx},
                matches=cands,
            )
            action, matched_stem = "keep", None
            if deny.allowed:
                qs: dict[str, Any] = {
                    f"link_matches_candidate_{i}": {
                        "type": "noul",
                        "instructions": f"Does broken wikilink '[[{broken}]]' refer to existing note '{c['title']}'?",
                    }
                    for i, c in enumerate(cands)
                }
                qs["should_remove_broken_link"] = {
                    "type": "noul",
                    "instructions": "Is this broken wikilink accidental formatting/noise that should be turned into plain text?",
                }
                res = jev_client.ask_systemone(
                    state_dir=state_dir,
                    state={"broken_link": broken, "link_context": ctx[:600], "candidates": [
                        {"path": c["path"], "title": c["title"], "body_excerpt": c["body_excerpt"]} for c in cands
                    ]},
                    questions=qs,
                    stage="garden-link",
                    ref_id=issue.path,
                )
                if res.ok:
                    probs = [jev_client.noul_prob(res.answers, f"link_matches_candidate_{i}") or 0.0 for i in range(len(cands))]
                    best_i = max(range(len(probs)), key=lambda i: probs[i])
                    rm_prob = jev_client.noul_prob(res.answers, "should_remove_broken_link") or 0.0
                    if probs[best_i] > 0.7:
                        action, matched_stem = "match", Path(cands[best_i]["path"]).stem
                    elif rm_prob > 0.7 and all(p < 0.3 for p in probs):
                        action, matched_stem = "strip", None
                    else:
                        action, matched_stem = _coder7b_link_fallback(issue.path, broken, ctx, cands, profile=profile)
                else:
                    action, matched_stem = _coder7b_link_fallback(issue.path, broken, ctx, cands, profile=profile)
            else:
                action, matched_stem = _coder7b_link_fallback(issue.path, broken, ctx, cands, profile=profile)

            if action == "match" and matched_stem:
                new_body = _rewrite_wikilink(body, broken, matched_stem)
                if apply:
                    snapshot(issue.path)
                    frontmatter.write_note(note_path, data, order, new_body)
                    mutated.add(issue.path)
                counts["links_fixed"] += 1
            elif action == "strip":
                new_body = _rewrite_wikilink(body, broken, None)
                if apply:
                    snapshot(issue.path)
                    frontmatter.write_note(note_path, data, order, new_body)
                    mutated.add(issue.path)
                counts["links_fixed"] += 1
            else:
                if apply:
                    _record_garden_event(state_dir, note=issue.path, check="unresolved-link", outcome="cooldown-pending", today=day)
                    counts["cooldowns"] += 1

        # Lane 4: warn stale
        in_degrees = _in_degree_map(vault)
        for issue in issues:
            if not budget_left():
                break
            if issue.check != "stale" or (issue.path, "stale") in cooldowns:
                continue
            note_path = vault / issue.path
            if not note_path.is_file():
                continue
            data, order, body = frontmatter.read_note(note_path)
            if (vault_sync.clean_value(data.get("status")) or "active") != "active":
                continue
            reads = vault_sync.telemetry_reads(state_dir, issue.path)
            in_deg = in_degrees.get(issue.path, 0)
            title = gm.clean_title(data.get("title"), note_path.stem)
            pseudo_cand = candidates.Candidate(
                id="stl", ts=dt.datetime.now(dt.timezone.utc), kind=str(data.get("type") or "pattern"),
                title=title, summary="", project="", source="garden",
            )
            newer = [m for m in consolidate._active_matches(vault, pseudo_cand, limit=4) if m["path"] != issue.path][:3]
            deny = jev_denylist.check_payload(
                vault,
                candidate={"title": title, "summary": "", "project": str(data.get("provenance") or ""), "tags": data.get("tags") or [], "draft_excerpt": body[:1500]},
                matches=newer,
            )

            decision = "needs_reverification"
            if deny.allowed:
                qs = {
                    "references_versioned_system": {
                        "type": "noul",
                        "instructions": "Does this note assert state, flags, paths, or APIs of a specific versioned tool/repo rather than a timeless principle?",
                    },
                    "contradicted_by_newer_notes": {
                        "type": "noul",
                        "instructions": "Do the newer matching vault notes contradict or replace this note?",
                    },
                    "still_actionable": {
                        "type": "noul",
                        "instructions": "Is this note still clear and actionable today?",
                    },
                    "staleness_action": {
                        "type": "choice",
                        "instructions": "Which maintenance action fits this stale note?",
                        "criteria": {
                            "keep_timeless": "Timeless engineering principle, not contradicted, still actionable.",
                            "needs_reverification": "Versioned system claim or uncertain validity requiring human check.",
                            "archive_obsolete": "Obsolete or contradicted note with no remaining value.",
                        },
                    },
                }
                res = jev_client.ask_systemone(
                    state_dir=state_dir,
                    state={
                        "note": {"path": issue.path, "title": title, "body_excerpt": body[:1500], "telemetry_reads": reads, "in_degree": in_deg},
                        "newer_matches": [{"path": m["path"], "title": m["title"], "body_excerpt": m["body_excerpt"]} for m in newer],
                    },
                    questions=qs,
                    stage="garden-stale",
                    ref_id=issue.path,
                )
                if res.ok:
                    ref_sys = jev_client.noul_prob(res.answers, "references_versioned_system")
                    contra = jev_client.noul_prob(res.answers, "contradicted_by_newer_notes")
                    actionable = jev_client.noul_prob(res.answers, "still_actionable")
                    if ref_sys is not None and contra is not None and actionable is not None:
                        if ref_sys < 0.3 and contra < 0.3 and actionable > 0.7:
                            decision = "keep_timeless"
                        elif (contra > 0.7 and reads == 0) or (actionable < 0.3 and reads == 0 and vault_sync.seen_count(data) <= 1):
                            decision = "archive_obsolete"
                        elif ref_sys >= 0.3:
                            decision = "needs_reverification"
                        else:
                            decision = _coder7b_stale_fallback(issue.path, body, newer, profile=profile)
                    else:
                        decision = _coder7b_stale_fallback(issue.path, body, newer, profile=profile)
                else:
                    decision = _coder7b_stale_fallback(issue.path, body, newer, profile=profile)
            else:
                decision = _coder7b_stale_fallback(issue.path, body, newer, profile=profile)

            if decision == "keep_timeless":
                if apply:
                    snapshot(issue.path)
                    data["verified"] = f"{day.isoformat()} via garden-review (princípio atemporal)"
                    if "verified" not in order:
                        order.append("verified")
                    frontmatter.write_note(note_path, data, order, body)
                    mutated.add(issue.path)
                else:
                    sys.stdout.write(f"[dry-run] stale keep_timeless {issue.path}\n")
                counts["stale_verified"] += 1
            elif decision == "archive_obsolete":
                if apply:
                    snapshot(issue.path)
                    data["status"] = "archived"
                    if "status" not in order:
                        order.append("status")
                    frontmatter.write_note(note_path, data, order, body)
                    mutated.add(issue.path)
                else:
                    sys.stdout.write(f"[dry-run] stale archive {issue.path}\n")
                counts["archived"] += 1
            else:
                if apply:
                    _record_garden_event(state_dir, note=issue.path, check="stale", outcome="needs-reverification", today=day)
                else:
                    sys.stdout.write(f"[dry-run] stale needs_reverification {issue.path}\n")
                counts["cooldowns"] += 1

        sync_ok = True
        if apply and mutated:
            cmd = [
                sys.executable,
                str(HERE / "vault_sync.py"),
                "--vault-path", str(vault),
                "--project-name", "garden",
                "--message", f"docs(vault): scheduled garden ({len(mutated)} note(s))",
                "--verdict", "absorb",
            ]
            for rel in sorted(mutated):
                cmd.extend(["--note", rel])
            proc = subprocess.run(cmd, capture_output=True, text=True, check=False, stdin=subprocess.DEVNULL)
            if proc.returncode != 0:
                sync_ok = False
                for rel, orig in backups.items():
                    (vault / rel).write_text(orig, encoding="utf-8")
                sys.stderr.write(f"garden: vault_sync failed: {(proc.stderr or proc.stdout).strip()[:300]}\n")

        b_stat = jev_client.budget_status(state_dir)
        maintenance.log_maintenance(state_dir, {
            "stage": "garden",
            "apply": apply,
            "unattended": unattended,
            "outcome": "ok" if sync_ok else "sync-failed",
            "mutated": len(mutated),
            "budget_ratio": b_stat["ratio"],
            **counts,
        })
        return 0 if sync_ok else 1
    finally:
        lock_ctx.__exit__(None, None, None)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vault-path", type=Path, default=Path(os.environ.get("SECOND_BRAIN_VAULT") or sb.DEFAULT_VAULT_ROOT))
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--unattended", action="store_true")
    parser.add_argument("--profile", default=os.environ.get("SB_TRIAGE_PROFILE", "coder7b"))
    parser.add_argument("--stale-days", type=int, default=gm.DEFAULT_STALE_DAYS)
    parser.add_argument("--today", type=dt.date.fromisoformat, default=None)
    args = parser.parse_args(argv)
    state_dir = Path(os.environ.get("SECOND_BRAIN_STATE_DIR") or Path.home() / ".local/state/second-brain")
    return garden(
        args.vault_path.resolve(),
        state_dir,
        limit=args.limit,
        apply=args.apply,
        profile=args.profile,
        unattended=args.unattended,
        stale_days=args.stale_days,
        today=args.today,
    )


if __name__ == "__main__":
    raise SystemExit(main())

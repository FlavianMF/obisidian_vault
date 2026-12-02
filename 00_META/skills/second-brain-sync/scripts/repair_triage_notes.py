#!/usr/bin/env python3
"""Repair malformed triage notes in 20_Permanent_Notes/ and report duplicates.

Fixes notes written directly by external triage runs (e.g. jarvis-triage) that:
  - store `created` as `YYYY-MM-DDTHH:MM:SS` instead of `YYYY-MM-DD`,
  - set `type: permanent` instead of a specific Frontmatter-Schema type,
  - omit `confidence` / `provenance`, or
  - embed raw `sb-nightly-triage` YAML blocks and duplicate H1 headings in the body.

Dry run by default; pass `--apply` to write changes. Optional `--drop-duplicates`
and `--clean-inbox` also require `--apply` to delete duplicate `-N.md` notes or
already-promoted `00_Inbox/` drafts.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import frontmatter  # noqa: E402

DEFAULT_VAULT_ROOT = Path(__file__).resolve().parents[4]
DATETIME_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}(?::\d{2})?(?:\S*)?$")
DUP_STEM_RE = re.compile(r"^(.*)-(\d+)$")
SPECIFIC_TYPES = {"trap", "pattern", "decision", "concept", "project", "literature", "meta", "moc"}
YAML_KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_-]*:")


def _unquote(text: str) -> str:
    text = text.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("'", '"'):
        return text[1:-1].strip()
    return text


def _strip_leading_h1(lines: list[str]) -> tuple[str | None, list[str]]:
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith("# "):
        return lines[i], lines[i + 1 :]
    return None, lines


def _extract_embedded_yaml(lines: list[str]) -> tuple[dict[str, object], list[str]]:
    """Strip up to two embedded frontmatter blocks after the first H1 and return merged fields."""
    merged: dict[str, object] = {}
    idx = 0
    while idx < len(lines):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        if idx >= len(lines):
            break
        line = lines[idx].strip()
        if line == "---":
            end = None
            for j in range(idx + 1, len(lines)):
                if lines[j].strip() == "---":
                    end = j
                    break
            if end is None:
                # Unclosed block: only strip if it starts with YAML keys (`title:` / `type:`) before next heading.
                j = idx + 1
                block: list[str] = []
                while j < len(lines) and (not lines[j].strip() or YAML_KEY_RE.match(lines[j].strip()) or lines[j].lstrip().startswith("- ")):
                    block.append(lines[j])
                    j += 1
                if block and any(k in "".join(block) for k in ("title:", "type:", "confidence:")):
                    data, _ = frontmatter.parse_frontmatter(block)
                    merged.update({k: v for k, v in data.items() if v not in ("", [])})
                    idx = j
                    continue
                break
            data, _ = frontmatter.parse_frontmatter(lines[idx + 1 : end])
            merged.update({k: v for k, v in data.items() if v not in ("", [])})
            idx = end + 1
            continue
        if lines[idx].lstrip().startswith(("title:", "type:")) and idx + 1 < len(lines):
            j = idx
            block = []
            while j < len(lines) and lines[j].strip() != "---" and (
                not lines[j].strip() or YAML_KEY_RE.match(lines[j].strip()) or lines[j].lstrip().startswith("- ")
            ):
                block.append(lines[j])
                j += 1
            if block:
                data, _ = frontmatter.parse_frontmatter(block)
                if "type" in data or "confidence" in data or "summary" in data:
                    merged.update({k: v for k, v in data.items() if v not in ("", [])})
                    idx = j + 1 if j < len(lines) and lines[j].strip() == "---" else j
                    continue
        break
    return merged, lines[idx:]


def repair_note_text(text: str) -> tuple[str, list[str]]:
    """Return (updated_text, reasons). Empty reasons means no change needed."""
    fm_lines, body = frontmatter.split_frontmatter(text)
    if fm_lines is None:
        return text, []
    data, order = frontmatter.parse_frontmatter(fm_lines)
    reasons: list[str] = []

    raw_created = str(data.get("created") or "")
    m = DATETIME_RE.match(raw_created)
    if m:
        data["created"] = m.group(1)
        reasons.append("date")

    body_lines = body.splitlines()
    h1_line, after_h1 = _strip_leading_h1(body_lines)
    embedded, remaining = _extract_embedded_yaml(after_h1)
    if embedded:
        reasons.append("embedded-yaml")
        # Remove a duplicate H1 right after the stripped YAML block.
        h1_dup, after_dup = _strip_leading_h1(remaining)
        if h1_dup and h1_line and h1_dup.strip() == h1_line.strip():
            remaining = after_dup
        # If the note body has no prose yet (only headings/YAML was there), keep summary as lead paragraph.
        has_lead_prose = any(
            ln.strip() and not ln.lstrip().startswith(("#", "-", "*", ">", "|"))
            for ln in remaining[:4]
        )
        if not has_lead_prose and embedded.get("summary") and str(embedded["summary"]) not in "\n".join(remaining):
            remaining = [_unquote(str(embedded["summary"])), "", *remaining]

    # Also collapse two consecutive identical leading H1 headings (seen in L3 notes without YAML block).
    if not embedded and h1_line:
        h1_dup, after_dup = _strip_leading_h1(remaining)
        if h1_dup and h1_dup.strip() == h1_line.strip():
            remaining = after_dup
            reasons.append("duplicate-h1")

    if str(data.get("type") or "") == "permanent":
        inferred_type = _unquote(str(embedded.get("type") or ""))
        if inferred_type not in SPECIFIC_TYPES:
            tags = data.get("tags") if isinstance(data.get("tags"), list) else []
            inferred_type = next((t for t in tags if t in SPECIFIC_TYPES), "concept")
        data["type"] = inferred_type
        reasons.append(f"type->{inferred_type}")

    if not data.get("provenance"):
        prov = _unquote(str(embedded.get("provenance") or "")) or (
            "sb-nightly-triage" if data.get("source_inbox") or data.get("candidate_id") else "jarvis-triage"
        )
        data["provenance"] = prov
        if "provenance" not in order:
            order.append("provenance")
        reasons.append("provenance")

    if not data.get("confidence"):
        data["confidence"] = "low"
        if "confidence" not in order:
            order.append("confidence")
        reasons.append("confidence")

    if not reasons:
        return text, []

    if h1_line is not None:
        while remaining and not remaining[0].strip():
            remaining.pop(0)
        new_body = "\n".join([h1_line, "", *remaining]).rstrip() + "\n"
    else:
        new_body = "\n".join(remaining).rstrip() + "\n"

    new_text = frontmatter.serialize_frontmatter(data, order) + "\n" + new_body
    return new_text, reasons


def find_duplicate_notes(perm_dir: Path) -> list[tuple[Path, Path]]:
    """Return [(duplicate_path, canonical_path)] for `-N.md` files whose canonical sibling shares the title."""
    by_stem = {p.stem.casefold(): p for p in perm_dir.glob("*.md") if p.is_file()}
    dups: list[tuple[Path, Path]] = []
    for path in sorted(perm_dir.glob("*.md")):
        m = DUP_STEM_RE.match(path.stem)
        if not m:
            continue
        base_path = by_stem.get(m.group(1).casefold())
        if not base_path or base_path == path:
            continue
        d1, _, _ = frontmatter.read_note(path)
        d2, _, _ = frontmatter.read_note(base_path)
        t1 = _unquote(str(d1.get("title") or path.stem)).casefold()
        t2 = _unquote(str(d2.get("title") or base_path.stem)).casefold()
        if t1 == t2:
            dups.append((path, base_path))
    return dups


def find_promoted_inbox(vault: Path) -> list[tuple[Path, str]]:
    """Return [(inbox_path, permanent_rel)] for 00_Inbox drafts already promoted to 20_Permanent_Notes."""
    perm_dir = vault / "20_Permanent_Notes"
    inbox_dir = vault / "00_Inbox"
    if not perm_dir.is_dir() or not inbox_dir.is_dir():
        return []
    promoted_titles: dict[str, str] = {}
    for p in sorted(perm_dir.glob("*.md")):
        data, _, _ = frontmatter.read_note(p)
        title = _unquote(str(data.get("title") or "")).casefold()
        if title:
            promoted_titles[title] = str(p.relative_to(vault))
    matches: list[tuple[Path, str]] = []
    for p in sorted(inbox_dir.glob("*.md")):
        data, _, _ = frontmatter.read_note(p)
        title = _unquote(str(data.get("title") or "")).casefold()
        if title and title in promoted_titles:
            matches.append((p, promoted_titles[title]))
    return matches


def run(vault: Path, *, apply: bool, drop_duplicates: bool, clean_inbox: bool) -> dict[str, int]:
    perm_dir = vault / "20_Permanent_Notes"
    repaired = 0
    if perm_dir.is_dir():
        for path in sorted(perm_dir.glob("*.md")):
            text = path.read_text(encoding="utf-8", errors="replace")
            updated, reasons = repair_note_text(text)
            if not reasons:
                continue
            repaired += 1
            action = "REPAIRED" if apply else "WOULD REPAIR"
            print(f"{action}: {path.relative_to(vault)} ({', '.join(reasons)})")
            if apply:
                path.write_text(updated, encoding="utf-8")

    dups = find_duplicate_notes(perm_dir) if perm_dir.is_dir() else []
    for dup, base in dups:
        action = "REMOVED DUP" if (apply and drop_duplicates) else "DUPLICATE"
        print(f"{action}: {dup.relative_to(vault)} -> {base.relative_to(vault)}")
        if apply and drop_duplicates:
            dup.unlink()

    inbox_hits = find_promoted_inbox(vault)
    for inbox_path, perm_rel in inbox_hits:
        action = "REMOVED INBOX" if (apply and clean_inbox) else "PROMOTED INBOX"
        print(f"{action}: {inbox_path.relative_to(vault)} -> {perm_rel}")
        if apply and clean_inbox:
            inbox_path.unlink()

    return {"repaired": repaired, "duplicates": len(dups), "promoted_inbox": len(inbox_hits)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault-path", type=Path, default=Path(os.environ.get("SECOND_BRAIN_VAULT") or DEFAULT_VAULT_ROOT))
    parser.add_argument("--apply", action="store_true", help="write repairs (dry run without this flag)")
    parser.add_argument("--drop-duplicates", action="store_true", help="with --apply, unlink -N.md duplicates")
    parser.add_argument("--clean-inbox", action="store_true", help="with --apply, unlink already-promoted 00_Inbox drafts")
    args = parser.parse_args(argv)
    vault = args.vault_path.resolve()
    stats = run(vault, apply=args.apply, drop_duplicates=args.drop_duplicates, clean_inbox=args.clean_inbox)
    mode = "applied" if args.apply else "dry-run"
    print(f"{mode}: {stats['repaired']} note(s) to repair, {stats['duplicates']} duplicate(s), {stats['promoted_inbox']} promoted inbox draft(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

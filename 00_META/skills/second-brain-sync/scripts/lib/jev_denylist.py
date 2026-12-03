"""Fail-closed TypeSafe/Jev denylist loader and scanner (Ticket 04).

Reads `00_META/jev-denylist.md` and enforces:
- Missing, unreadable, or zero-rule denylist => fail-closed (blocked).
- Built-in blocked tags (`private`, `privado`, `pessoal`, `personal`, `sensitive`, `confidential`).
- `folder`, `tag`, `repo`, and `term` (word-boundary) rules from `jev-denylist.md`.
- `lib.secret_scan` over all candidate and match text before any external TypeSafe call.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from lib import secret_scan

DENYLIST_RELPATH = "00_META/jev-denylist.md"
RULE_RE = re.compile(r"^\s*-\s*(folder|tag|repo|term):\s*(.+?)\s*$")
BLOCKED_TAGS = frozenset({"private", "privado", "pessoal", "personal", "sensitive", "confidential"})


@dataclass(frozen=True)
class DenylistRule:
    kind: str
    value: str


@dataclass(frozen=True)
class DenylistCheck:
    allowed: bool
    reason: str | None = None


def parse_rules(text: str) -> list[DenylistRule]:
    """Parse `- folder|tag|repo|term: value` rules from markdown text."""
    rules: list[DenylistRule] = []
    for line in text.splitlines():
        match = RULE_RE.match(line)
        if match:
            rules.append(DenylistRule(kind=match.group(1), value=match.group(2).strip()))
    return rules


def load_denylist(vault: Path) -> tuple[list[DenylistRule] | None, str | None]:
    """Load rules from `00_META/jev-denylist.md`; fail closed on missing/unreadable/empty."""
    path = Path(vault) / DENYLIST_RELPATH
    if not path.is_file():
        return None, "denylist-missing"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None, "denylist-unreadable"
    rules = parse_rules(text)
    if not rules:
        return None, "denylist-empty"
    return rules, None


def _normalize_tags(tags: object) -> list[str]:
    if isinstance(tags, str):
        items = [t.strip() for t in tags.split(",")]
    elif isinstance(tags, Iterable):
        items = [str(t).strip() for t in tags]
    else:
        items = []
    return [t.lower() for t in items if t]


def check_item(
    rules: list[DenylistRule],
    *,
    path: str = "",
    project: str = "",
    tags: object = (),
    texts: Iterable[str] = (),
) -> DenylistCheck:
    """Check one candidate or note record against `rules`, `BLOCKED_TAGS`, and `secret_scan`."""
    norm_tags = _normalize_tags(tags)
    for tag in norm_tags:
        if tag in BLOCKED_TAGS:
            return DenylistCheck(False, f"blocked-tag:{tag}")

    joined_texts = [str(t) for t in texts if t]
    for blob in joined_texts:
        findings = secret_scan.scan_text(blob)
        if findings:
            return DenylistCheck(False, f"secret:{findings[0].label}")

    searchable = " ".join([path, project, " ".join(norm_tags), *joined_texts])
    proj_lower = project.lower()
    path_lower = path.lower()

    for rule in rules:
        val_lower = rule.value.lower()
        if rule.kind == "tag":
            if val_lower in norm_tags:
                return DenylistCheck(False, f"denylist-tag:{rule.value}")
        elif rule.kind == "folder":
            if path_lower.startswith(val_lower):
                return DenylistCheck(False, f"denylist-folder:{rule.value}")
        elif rule.kind == "repo":
            if val_lower and (val_lower in proj_lower or val_lower in path_lower):
                return DenylistCheck(False, f"denylist-repo:{rule.value}")
        elif rule.kind == "term":
            if val_lower and re.search(r"\b" + re.escape(val_lower) + r"\b", searchable, re.IGNORECASE):
                return DenylistCheck(False, f"denylist-term:{rule.value}")

    return DenylistCheck(True, None)


def check_payload(
    vault: Path,
    *,
    candidate: dict,
    matches: Iterable[dict] = (),
) -> DenylistCheck:
    """Fail-closed denylist + secret check across a candidate and all search matches."""
    rules, err = load_denylist(vault)
    if err or rules is None:
        return DenylistCheck(False, err or "denylist-error")

    cand_check = check_item(
        rules,
        project=str(candidate.get("project") or ""),
        tags=candidate.get("tags") or (),
        texts=[
            str(candidate.get("title") or ""),
            str(candidate.get("summary") or ""),
            str(candidate.get("draft_excerpt") or ""),
        ],
    )
    if not cand_check.allowed:
        return cand_check

    for match in matches:
        m_check = check_item(
            rules,
            path=str(match.get("path") or ""),
            project=str(match.get("project") or ""),
            tags=match.get("tags") or (),
            texts=[
                str(match.get("title") or ""),
                str(match.get("summary") or ""),
                str(match.get("body_excerpt") or ""),
            ],
        )
        if not m_check.allowed:
            return m_check

    return DenylistCheck(True, None)

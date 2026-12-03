#!/usr/bin/env python3
"""SQLite FTS5 index of the vault with BM25 ranking (stdlib only).

`generate_manifests.write_manifests` rebuilds `00_META/manifests/index.sqlite` (override the path with
SECOND_BRAIN_INDEX_PATH); `sb search` queries it and falls back to `vault_rank.sh` when it does not exist.
SECOND_BRAIN_INDEX=0|false|no|off disables both the build and the use of the index.

    python3 vault_index.py build  [--vault-path P] [--db PATH]
    python3 vault_index.py search [--vault-path P] [--db PATH] [-k N] <query...>

The index is a derived artifact, never a source of truth: it is rebuilt from the notes, written to a
temporary file and renamed into place, so a reader never sees a half-built database.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sqlite3
import sys
import time
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

INDEX_RELPATH = "00_META/manifests/index.sqlite"
SCHEMA = """
CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5(
    path UNINDEXED,
    title,
    type,
    tags,
    summary,
    content,
    confidence UNINDEXED,
    status UNINDEXED,
    tokenize='unicode61'
)
"""
NOTE_EDGES_SCHEMA = """
CREATE TABLE IF NOT EXISTS note_edges (
    source_path     TEXT NOT NULL,
    target_path     TEXT NOT NULL,
    weight          REAL NOT NULL DEFAULT 0.20 CHECK(weight >= 0.0 AND weight <= 1.0),
    coactivations   INTEGER NOT NULL DEFAULT 1,
    is_explicit     INTEGER NOT NULL DEFAULT 0,
    last_traversed  INTEGER NOT NULL,
    created_at      INTEGER NOT NULL,
    PRIMARY KEY (source_path, target_path)
) WITHOUT ROWID;

CREATE INDEX IF NOT EXISTS idx_edges_source_w ON note_edges (source_path, weight DESC);
CREATE INDEX IF NOT EXISTS idx_edges_target_w ON note_edges (target_path, weight DESC);
CREATE INDEX IF NOT EXISTS idx_edges_crystallize ON note_edges (is_explicit, weight DESC, coactivations DESC);

CREATE TABLE IF NOT EXISTS edge_sessions (
    session_id      TEXT PRIMARY KEY,
    last_mtime      INTEGER NOT NULL,
    note_count      INTEGER NOT NULL DEFAULT 0
) WITHOUT ROWID;
"""
# bm25() weights, one per column in declaration order (path, title, type, tags, summary, content, confidence, status).
BM25_WEIGHTS = (0.0, 10.0, 1.0, 5.0, 3.0, 1.0, 0.0, 0.0)
TERM = re.compile(r"\w+", re.UNICODE)
OPERATORS = {"AND", "OR"}
STOPWORDS = frozenset(
    "para como mais mas pelo pela pelos pelas seu sua seus suas ele ela eles elas isso esse essa esses essas este esta "
    "estes estas quando onde qual quais todo toda todos todas tudo ser ter foi sao tem sem sobre entre depois antes "
    "ainda tambem muito meu minha meus minhas fazer feito faco pode podem posso deve devo quero preciso usar uso vez "
    "uma uns umas nao nos nas dos das com por que the and for with that this from how what when where which into your "
    "have been does using use should would could".split()
)
MIN_PREFIX_LEN = 3  # "agente" also finds "agentes", as the substring match of vault_rank.sh does


def index_enabled(env=None) -> bool:
    value = (os.environ if env is None else env).get("SECOND_BRAIN_INDEX", "")
    return value.strip().lower() not in {"0", "false", "no", "off"}


def default_db_path(vault_root: Path, env=None) -> Path:
    override = (os.environ if env is None else env).get("SECOND_BRAIN_INDEX_PATH", "").strip()
    return Path(override).expanduser() if override else Path(vault_root) / INDEX_RELPATH


def fold(text: str) -> str:
    """Lower-case and strip accents, so 'Pão' and 'pao' are the same term."""
    decomposed = unicodedata.normalize("NFKD", text.lower())
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def query_terms(query: str) -> list[str]:
    """Distinct folded terms of the query, operators and stopwords removed (stopwords stay if nothing else is left)."""
    seen: dict[str, None] = {}
    for token in TERM.findall(query):
        if token in OPERATORS:
            continue
        seen.setdefault(fold(token), None)
    terms = list(seen)
    useful = [t for t in terms if t not in STOPWORDS and len(t) >= 2]
    return useful or terms


def _quote(term: str) -> str:
    quoted = '"' + term.replace('"', '""') + '"'
    return quoted + "*" if len(term) >= MIN_PREFIX_LEN else quoted


def build_match(query: str, mode: str = "and") -> str:
    """Safe FTS5 MATCH expression: every term quoted, so no raw FTS5 syntax can reach the parser.

    Explicit uppercase AND / OR between terms are honoured (mode "explicit"); otherwise the terms are joined
    with `mode` ("and" = all terms, "or" = any term).
    """
    tokens = TERM.findall(query)
    if any(t in OPERATORS for t in tokens) and mode == "and":
        parts: list[str] = []
        pending = None
        for token in tokens:
            if token in OPERATORS:
                pending = token if parts else None
                continue
            term = fold(token)
            if term in STOPWORDS and not parts and len(tokens) > 1:
                continue
            if parts:
                parts.append(pending or "AND")
            parts.append(_quote(term))
            pending = None
        return " ".join(parts)
    terms = query_terms(query)
    return f" {mode.upper()} ".join(_quote(t) for t in terms)


def _connect_new(path: Path) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA journal_mode=OFF")
    conn.execute("PRAGMA synchronous=OFF")
    return conn


def _resolve_wikilink(target: str, link_index) -> str | None:
    key = target.strip().casefold()
    if key.endswith(".md"):
        key = key[:-3]
    if not key:
        return None
    stem = key.rsplit("/", 1)[-1]
    if "/" not in key and stem in link_index.stems:
        cands = link_index.stems[stem]
        if len(cands) == 1:
            return cands[0]
    if key in link_index.paths:
        for cands in link_index.stems.values():
            for p in cands:
                if p[:-3].casefold() == key:
                    return p
    if "/" in key:
        matches = [
            p for cands in link_index.stems.values() for p in cands
            if p[:-3].casefold().endswith("/" + key)
        ]
        if len(matches) == 1:
            return matches[0]
    return None


def _preserve_graph_tables(old_db: Path, conn: sqlite3.Connection, surviving_paths: set[str]) -> dict[tuple[str, str], tuple[float, int, int, int, int]]:
    existing_edges: dict[tuple[str, str], tuple[float, int, int, int, int]] = {}
    if not old_db.is_file():
        return existing_edges
    try:
        old = sqlite3.connect(f"file:{old_db}?mode=ro", uri=True)
    except sqlite3.Error:
        return existing_edges
    try:
        tables = {r[0] for r in old.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        if "note_edges" in tables:
            for src, dst, weight, coact, is_exp, last_t, created in old.execute(
                "SELECT source_path, target_path, weight, coactivations, is_explicit, last_traversed, created_at FROM note_edges"
            ):
                if src in surviving_paths and dst in surviving_paths:
                    existing_edges[(src, dst)] = (float(weight), int(coact), int(is_exp), int(last_t), int(created))
        if "edge_sessions" in tables:
            for sid, mtime, ncount in old.execute("SELECT session_id, last_mtime, note_count FROM edge_sessions"):
                conn.execute(
                    "INSERT OR REPLACE INTO edge_sessions(session_id, last_mtime, note_count) VALUES (?,?,?)",
                    (sid, int(mtime), int(ncount)),
                )
    except sqlite3.Error:
        pass
    finally:
        old.close()
    return existing_edges


def build_index(vault_root: Path, db_path: Path | None = None) -> int:
    """Rebuild the FTS5 index from the vault notes; returns the number of notes indexed.

    Written to `<db>.tmp` and renamed over `db_path`, so the old index stays usable until the new one is whole.
    Preserves `note_edges` and `edge_sessions` for surviving notes and refreshes explicit `[[wikilinks]]`.
    """
    import generate_manifests as gm
    import sb

    vault_root = Path(vault_root)
    db_path = Path(db_path) if db_path else default_db_path(vault_root)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = db_path.with_name(db_path.name + ".tmp")
    tmp.unlink(missing_ok=True)
    count = 0
    now_ts = int(time.time())
    surviving_paths: set[str] = set()
    note_bodies: list[tuple[str, str]] = []
    conn = _connect_new(tmp)
    try:
        conn.execute(SCHEMA)
        conn.executescript(NOTE_EDGES_SCHEMA)
        for path, rel in gm.iter_notes(vault_root):
            if rel.parts and rel.parts[0] == gm.INBOX_DIR_NAME:
                continue
            try:
                if path.stat().st_size == 0:
                    continue
                data, _, body = gm.frontmatter.read_note(path)
            except OSError:
                continue
            rel_posix = rel.as_posix()
            surviving_paths.add(rel_posix)
            note_bodies.append((rel_posix, body))
            note_type = str(data.get("type") or "unclassified").strip() or "unclassified"
            status = str(data.get("status") or "active").strip().lower() or "active"
            conn.execute(
                "INSERT INTO notes_fts(path, title, type, tags, summary, content, confidence, status) VALUES (?,?,?,?,?,?,?,?)",
                (
                    rel_posix,
                    gm.clean_title(data.get("title"), path.stem),
                    note_type,
                    gm.as_list_str(data.get("tags")),
                    gm.extract_summary(body),
                    body,
                    str(data.get("confidence") or ""),
                    status,
                ),
            )
            count += 1

        existing_edges = _preserve_graph_tables(db_path, conn, surviving_paths)
        link_index = sb.build_index(vault_root)
        explicit_pairs: set[tuple[str, str]] = set()
        for src_rel, body in note_bodies:
            for match in gm.WIKILINK.finditer(sb.strip_code(body)):
                if "\n" in match.group(1):
                    continue
                target = sb.clean_link_target(match.group(1))
                if not target:
                    continue
                dst_rel = _resolve_wikilink(target, link_index)
                if dst_rel and dst_rel != src_rel and dst_rel in surviving_paths:
                    explicit_pairs.add((src_rel, dst_rel))

        merged_edges: dict[tuple[str, str], tuple[float, int, int, int, int]] = {}
        for pair, row in existing_edges.items():
            weight, coact, is_exp, last_t, created = row
            if pair in explicit_pairs:
                merged_edges[pair] = (max(weight, 0.50), coact, 1, now_ts, created)
            elif is_exp == 0:
                merged_edges[pair] = row
        for pair in explicit_pairs:
            if pair not in merged_edges:
                merged_edges[pair] = (0.50, 1, 1, now_ts, now_ts)

        conn.executemany(
            "INSERT INTO note_edges(source_path, target_path, weight, coactivations, is_explicit, last_traversed, created_at) "
            "VALUES (?,?,?,?,?,?,?)",
            [(s, d, w, c, e, lt, cr) for (s, d), (w, c, e, lt, cr) in merged_edges.items()],
        )

        conn.execute("INSERT INTO notes_fts(notes_fts) VALUES ('optimize')")
        conn.commit()
        conn.close()
        os.replace(tmp, db_path)
    except BaseException:
        conn.close()
        tmp.unlink(missing_ok=True)
        raise
    return count


def _run_query(conn: sqlite3.Connection, match: str, limit: int, *, include_inactive: bool = False) -> list[sqlite3.Row]:
    weights = ", ".join(str(w) for w in BM25_WEIGHTS)
    status_clause = "" if include_inactive else "AND status NOT IN ('archived', 'superseded') "
    sql = (
        f"SELECT path, title, type, tags, summary, content, confidence, status, bm25(notes_fts, {weights}) AS rank "
        f"FROM notes_fts WHERE notes_fts MATCH ? {status_clause}ORDER BY rank, path LIMIT ?"
    )
    try:
        return conn.execute(sql, (match, limit)).fetchall()
    except sqlite3.OperationalError as err:
        if "fts5" in str(err).lower() and "syntax" in str(err).lower():
            return []
        raise


def search_fts(query: str, db_path: Path, limit: int = 10, *, include_inactive: bool = False) -> list[dict]:
    """Best-first hits: {path, title, type, summary, coverage, confidence, score, terms}.

    All terms must match (AND); when nothing does, any term (OR) is tried and `coverage` tells how many did (terms found anywhere in the note).
    `score` is >= 0 and higher is better (-bm25). An unreadable/absent database raises sqlite3.Error.
    """
    terms = query_terms(query)
    if not terms or limit <= 0:
        return []
    db_path = Path(db_path)
    if not db_path.is_file():
        raise sqlite3.OperationalError(f"index not found: {db_path}")
    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        rows = _run_query(conn, build_match(query, "and"), limit, include_inactive=include_inactive)
        if not rows:
            rows = _run_query(conn, build_match(query, "or"), limit, include_inactive=include_inactive)
    finally:
        conn.close()
    hits = []
    for row in rows:
        haystack = fold(" ".join((row["path"], row["title"], row["type"], row["tags"], row["summary"], row["content"])))
        matched = sum(1 for t in terms if t in haystack)
        hits.append({
            "path": row["path"], "title": row["title"], "type": row["type"], "summary": row["summary"],
            "coverage": round(matched / len(terms), 3), "confidence": row["confidence"],
            "score": round(-row["rank"], 3), "terms": len(terms),
        })
    return hits


def search_neighbors(
    hits: list[dict],
    db_path: Path,
    limit: int = 2,
    min_weight: float = 0.50,
) -> list[dict]:
    """Return up to `limit` active 1-hop note_edges neighbors for `hits` (titles/paths only)."""
    hit_paths = list(dict.fromkeys(h["path"] for h in hits if h.get("path")))
    if not hit_paths or limit <= 0:
        return []
    db_path = Path(db_path)
    if not db_path.is_file():
        return []
    placeholders = ",".join("?" for _ in hit_paths)
    sql = (
        "SELECT e.source_path AS via, e.target_path AS path, e.weight, n.title, n.type, n.confidence "
        "FROM note_edges e "
        "JOIN notes_fts n ON n.path = e.target_path "
        f"WHERE e.source_path IN ({placeholders}) "
        f"AND e.target_path NOT IN ({placeholders}) "
        "AND e.weight >= ? "
        "AND n.status NOT IN ('archived', 'superseded') "
        "ORDER BY e.weight DESC, e.target_path ASC"
    )
    try:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        conn.row_factory = sqlite3.Row
    except sqlite3.Error:
        return []
    try:
        rows = conn.execute(sql, (*hit_paths, *hit_paths, float(min_weight))).fetchall()
    except sqlite3.Error:
        return []
    finally:
        conn.close()
    neighbors: list[dict] = []
    seen_targets: set[str] = set()
    for row in rows:
        path = row["path"]
        if path in seen_targets:
            continue
        seen_targets.add(path)
        neighbors.append({
            "path": path,
            "title": row["title"],
            "type": row["type"],
            "confidence": row["confidence"],
            "via": row["via"],
            "weight": round(float(row["weight"]), 3),
        })
        if len(neighbors) >= limit:
            break
    return neighbors


def format_tsv(hits: list[dict]) -> str:
    """Same columns as vault_rank.sh without -n: score, path, title, coverage, confidence."""
    return "".join(
        f"{h['score']:.3f}\t{h['path']}\t{h['title']}\t{h['coverage']:.3f}\t{h['confidence']}\n" for h in hits
    )


def format_neighbors_tsv(neighbors: list[dict]) -> str:
    """Comment-prefixed 1-hop neighbor hints for human/CLI search output."""
    return "".join(
        f"# 1-hop\t{n['weight']:.3f}\t{n['path']}\t{n['title']}\t{n['confidence']}\tvia {n['via']}\n"
        for n in neighbors
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("build", "search"):
        p = sub.add_parser(name)
        p.add_argument("--vault-path", type=Path, default=Path(os.environ.get("SECOND_BRAIN_VAULT") or Path(__file__).resolve().parents[4]))
        p.add_argument("--db", type=Path, default=None)
        if name == "search":
            p.add_argument("-k", type=int, default=5)
            p.add_argument("query", nargs="+")
    args = parser.parse_args(argv)
    vault = args.vault_path.resolve()
    db = args.db or default_db_path(vault)
    if args.command == "build":
        print(f"indexed {build_index(vault, db)} notes -> {db}")
        return 0
    sys.stdout.write(format_tsv(search_fts(" ".join(args.query), db, args.k)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

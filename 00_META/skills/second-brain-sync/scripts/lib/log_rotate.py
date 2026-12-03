"""Size-based rotation for append-only second-brain JSONL telemetry logs (Ticket 08)."""
from __future__ import annotations

import gzip
import os
import shutil
from pathlib import Path

DEFAULT_MAX_BYTES = 5 * 1024 * 1024  # 5 MB
DEFAULT_KEEP_ARCHIVES = 3


def rotate_if_needed(
    path: Path,
    *,
    max_bytes: int = DEFAULT_MAX_BYTES,
    keep: int = DEFAULT_KEEP_ARCHIVES,
) -> bool:
    """Rotate `path` to `<stem>.1.jsonl.gz`..`<stem>.<keep>.jsonl.gz` if over `max_bytes`.

    Returns True when a rotation occurred. Preserves 0o600 permissions on all files.
    """
    try:
        size = path.stat().st_size
    except OSError:
        return False
    if size <= max_bytes:
        return False

    stem = path.name[:-6] if path.name.endswith(".jsonl") else path.stem
    parent = path.parent

    # Shift existing archives upward (e.g. .2.jsonl.gz -> .3.jsonl.gz)
    for idx in range(keep, 1, -1):
        src = parent / f"{stem}.{idx - 1}.jsonl.gz"
        dst = parent / f"{stem}.{idx}.jsonl.gz"
        if src.exists():
            os.replace(src, dst)
            os.chmod(dst, 0o600)

    tmp_plain = parent / f".{path.name}.rotating"
    os.replace(path, tmp_plain)
    archive_1 = parent / f"{stem}.1.jsonl.gz"
    tmp_gz = parent / f".{stem}.1.jsonl.gz.tmp"
    try:
        with tmp_plain.open("rb") as src_f:
            fd = os.open(tmp_gz, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
            with os.fdopen(fd, "wb") as raw_out:
                with gzip.GzipFile(fileobj=raw_out, mode="wb") as gz_out:
                    shutil.copyfileobj(src_f, gz_out)
        os.chmod(tmp_gz, 0o600)
        os.replace(tmp_gz, archive_1)
    finally:
        tmp_plain.unlink(missing_ok=True)
        tmp_gz.unlink(missing_ok=True)
    return True


def append_jsonl(
    path: Path,
    record_line: str,
    *,
    max_bytes: int = DEFAULT_MAX_BYTES,
    keep: int = DEFAULT_KEEP_ARCHIVES,
) -> None:
    """Rotate `path` if over cap, then atomically append one JSONL line with 0o600 permissions."""
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    os.chmod(path.parent, 0o700)
    rotate_if_needed(path, max_bytes=max_bytes, keep=keep)
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    with os.fdopen(fd, "a", encoding="utf-8") as handle:
        handle.write(record_line if record_line.endswith("\n") else record_line + "\n")
    os.chmod(path, 0o600)

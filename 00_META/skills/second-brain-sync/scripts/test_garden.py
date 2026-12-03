"""Offline tests for vault_index graph/status filtering, sb garden, and sb status alerts."""
from __future__ import annotations

import datetime as dt
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import garden  # noqa: E402
import generate_manifests as gm  # noqa: E402
import sb  # noqa: E402
import vault_index  # noqa: E402
from lib import frontmatter  # noqa: E402


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout


def _init_vault(tmp: Path) -> Path:
    remote = tmp / "remote.git"
    subprocess.run(["git", "init", "--bare", str(remote)], check=True, capture_output=True)
    vault = tmp / "vault"
    subprocess.run(["git", "clone", str(remote), str(vault)], check=True, capture_output=True)
    _git(vault, "checkout", "-B", "master")
    _git(vault, "config", "user.name", "Test")
    _git(vault, "config", "user.email", "test@example.com")
    (vault / "00_META").mkdir(parents=True, exist_ok=True)
    (vault / "20_Permanent_Notes").mkdir(parents=True, exist_ok=True)
    (vault / "00_META/jev-denylist.md").write_text(
        "---\ntitle: Denylist\ntype: meta\ntags: []\ncreated: 2026-10-01\n---\n\n- term: privateproj\n",
        encoding="utf-8",
    )
    return vault


class GardenAndGraphTest(unittest.TestCase):
    def test_search_excludes_archived_and_superseded_and_preserves_edges(self):
        with tempfile.TemporaryDirectory() as tmp_raw:
            vault = _init_vault(Path(tmp_raw))
            (vault / "20_Permanent_Notes/Alpha.md").write_text(
                "---\ntitle: Alpha Note\ntype: concept\ntags: [a]\ncreated: 2026-10-01\nstatus: active\n---\n\nSee [[Beta]].\n",
                encoding="utf-8",
            )
            (vault / "20_Permanent_Notes/Beta.md").write_text(
                "---\ntitle: Beta Archived\ntype: concept\ntags: [a]\ncreated: 2026-10-01\nstatus: archived\n---\n\nArchived body.\n",
                encoding="utf-8",
            )
            (vault / "20_Permanent_Notes/Gamma.md").write_text(
                "---\ntitle: Gamma Superseded\ntype: concept\ntags: [a]\ncreated: 2026-10-01\nstatus: superseded\n---\n\nOld body.\n",
                encoding="utf-8",
            )
            vault_index.build_index(vault)
            db = vault_index.default_db_path(vault)
            hits = vault_index.search_fts("Note Archived Superseded", db)
            self.assertEqual([h["path"] for h in hits], ["20_Permanent_Notes/Alpha.md"])

            # Verify explicit edge Alpha -> Beta was populated and insert an implicit edge Beta -> Gamma to verify rebuild preserves it
            now_ts = int(time.time())
            with sqlite3.connect(db) as conn:
                exp_row = conn.execute(
                    "SELECT weight, is_explicit FROM note_edges WHERE source_path='20_Permanent_Notes/Alpha.md' AND target_path='20_Permanent_Notes/Beta.md'"
                ).fetchone()
                self.assertEqual(exp_row, (0.5, 1))
                conn.execute(
                    "INSERT INTO note_edges(source_path, target_path, weight, coactivations, is_explicit, last_traversed, created_at) "
                    "VALUES (?,?,?,?,?,?,?)",
                    ("20_Permanent_Notes/Beta.md", "20_Permanent_Notes/Gamma.md", 0.70, 3, 0, now_ts, now_ts),
                )
                conn.commit()
            vault_index.build_index(vault)
            with sqlite3.connect(db) as conn:
                row = conn.execute(
                    "SELECT weight, is_explicit FROM note_edges WHERE source_path='20_Permanent_Notes/Beta.md' AND target_path='20_Permanent_Notes/Gamma.md'"
                ).fetchone()
            self.assertIsNotNone(row)
            self.assertEqual(row[1], 0)
            self.assertGreaterEqual(row[0], 0.70)

    def test_garden_promotes_fixes_links_crystallizes_and_alerts_status(self):
        with tempfile.TemporaryDirectory() as tmp_raw:
            tmp = Path(tmp_raw)
            vault = _init_vault(tmp)
            state = tmp / "state"
            state.mkdir()

            (vault / "20_Permanent_Notes/Nota Acento.md").write_text(
                "---\ntitle: Padrão de Cache\ntype: pattern\ntags: [cache]\ncreated: 2026-11-01\nconfidence: medium\nverified: 2026-11-01 via test\n---\n\nVeja [[Padrao de Cache]].\n\n## O que NÃO funcionou\n\nNada falhou.\n",
                encoding="utf-8",
            )
            (vault / "20_Permanent_Notes/Alvo Futuro.md").write_text(
                "---\ntitle: Alvo Futuro\ntype: concept\ntags: [cache]\ncreated: 2026-11-01\nconfidence: low\n---\n\nTexto.\n",
                encoding="utf-8",
            )
            gm.write_manifests(vault)
            _git(vault, "add", "-A")
            _git(vault, "commit", "-m", "init")
            _git(vault, "push", "-u", "origin", "master")

            # Telemetry across 3 sessions reading Nota Acento and Alvo Futuro -> promotes Nota Acento to high + crystallizes edge
            for sid in ("s1", "s2", "s3"):
                (state / f"{sid}.opened").write_text("20_Permanent_Notes/Nota Acento.md\n", encoding="utf-8")
                (state / f"{sid}.used").write_text("read\t20_Permanent_Notes/Alvo Futuro.md\n", encoding="utf-8")

            # Seed implicit edge at threshold to test crystallization cleanly
            db = vault_index.default_db_path(vault)
            now_ts = int(time.time())
            with sqlite3.connect(db) as conn:
                conn.execute(
                    "INSERT INTO note_edges(source_path, target_path, weight, coactivations, is_explicit, last_traversed, created_at) "
                    "VALUES (?,?,?,?,?,?,?)",
                    ("20_Permanent_Notes/Nota Acento.md", "20_Permanent_Notes/Alvo Futuro.md", 0.65, 3, 0, now_ts, now_ts),
                )
                conn.commit()

            orig_env = dict(os.environ)
            os.environ["SECOND_BRAIN_STATE_DIR"] = str(state)
            os.environ["JEV_TOOLS"] = "0"
            try:
                rc = garden.garden(vault, state, limit=20, apply=True, today=dt.date(2026, 12, 3))
                self.assertEqual(rc, 0)
            finally:
                os.environ.clear()
                os.environ.update(orig_env)

            data, _, body = frontmatter.read_note(vault / "20_Permanent_Notes/Nota Acento.md")
            self.assertEqual(data.get("confidence"), "high")
            self.assertIn("[[Nota Acento|Padrao de Cache]]", body)
            self.assertIn("- [[Alvo Futuro]]", body)

            # Verify sb status alerts when circuit is open / budget >= 80% / power restore failed
            (state / "jev_circuit.json").write_text(json.dumps({"failures": 3, "open_until": time.time() + 200}), encoding="utf-8")
            (state / "jev_budget.json").write_text(json.dumps({"month": "2026-12", "spent_usd": 2.5, "cap_usd": 3.0}), encoding="utf-8")
            (state / "maintenance.jsonl").write_text(json.dumps({"ts": "2026-12-03T00:00:00Z", "stage": "consolidate", "outcome": "ok", "power_restore_ok": False}) + "\n", encoding="utf-8")
            alerts = sb.status_alerts(state)
            self.assertIn("power-restore-failed", alerts)
            self.assertIn("circuit-open", alerts)
            self.assertTrue(any(a.startswith("typesafe-budget-") for a in alerts))


if __name__ == "__main__":
    unittest.main()

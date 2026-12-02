"""Unit tests for repair_triage_notes.py."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import repair_triage_notes as rtn  # noqa: E402
from lib import frontmatter  # noqa: E402


SAMPLE_BROKEN = """---
title: "App config editável por admin"
type: permanent
created: 2026-11-21T16:57:07
moc: "Design"
tags: [trap, outlet_promo]
candidate_id: "c12bbfff"
---

# App config editável por admin

---
title: "App config editável por admin"
type: trap
tags: [second-brain, trap]
created: 2026-11-09
provenance: sb-nightly-triage
summary: "Resumo real."
confidence: low
---
---
title: App config editável por admin
type: trap
created: 2026-11-09
confidence: low

## Contexto
Texto do contexto.
"""


class RepairTriageNotesTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.vault = Path(self._tmp.name)
        (self.vault / "20_Permanent_Notes").mkdir()
        (self.vault / "00_Inbox").mkdir()

    def test_repairs_datetime_type_provenance_confidence_and_embedded_yaml(self):
        updated, reasons = rtn.repair_note_text(SAMPLE_BROKEN)
        self.assertIn("date", reasons)
        self.assertIn("embedded-yaml", reasons)
        self.assertIn("type->trap", reasons)
        fm_lines, body = frontmatter.split_frontmatter(updated)
        self.assertIsNotNone(fm_lines)
        data, _ = frontmatter.parse_frontmatter(fm_lines)
        self.assertEqual(data["created"], "2026-11-21")
        self.assertEqual(data["type"], "trap")
        self.assertEqual(data["provenance"], "sb-nightly-triage")
        self.assertEqual(data["confidence"], "low")
        self.assertNotIn("confidence: low", body)
        self.assertIn("## Contexto", body)

    def test_clean_note_is_unchanged(self):
        clean = "---\ntitle: Nota limpa\ntype: trap\ntags: [a]\ncreated: 2026-11-09\nprovenance: dotfiles\nconfidence: low\n---\n\n# Nota limpa\n\nTexto.\n"
        updated, reasons = rtn.repair_note_text(clean)
        self.assertEqual(reasons, [])
        self.assertEqual(updated, clean)

    def test_dry_run_leaves_files_untouched_and_finds_duplicates(self):
        base = self.vault / "20_Permanent_Notes" / "Nota X.md"
        dup = self.vault / "20_Permanent_Notes" / "Nota X-2.md"
        inbox = self.vault / "00_Inbox" / "abcd1234-nota-x.md"
        base.write_text(SAMPLE_BROKEN.replace("App config editável por admin", "Nota X"), encoding="utf-8")
        dup.write_text(SAMPLE_BROKEN.replace("App config editável por admin", "Nota X"), encoding="utf-8")
        inbox.write_text("---\ntitle: Nota X\ntype: trap\ntags: [a]\ncreated: 2026-11-09\n---\n\nCorpo.\n", encoding="utf-8")

        stats = rtn.run(self.vault, apply=False, drop_duplicates=True, clean_inbox=True)
        self.assertEqual(stats, {"repaired": 2, "duplicates": 1, "promoted_inbox": 1})
        self.assertTrue(dup.exists())
        self.assertTrue(inbox.exists())

        rtn.run(self.vault, apply=True, drop_duplicates=True, clean_inbox=True)
        self.assertFalse(dup.exists())
        self.assertFalse(inbox.exists())
        self.assertTrue(base.exists())


if __name__ == "__main__":
    unittest.main()

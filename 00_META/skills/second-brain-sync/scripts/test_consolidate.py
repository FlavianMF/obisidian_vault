"""Offline tests for jev_denylist, jev_client, log_rotate, vault_sync supersede, and sb consolidate."""
from __future__ import annotations

import datetime as dt
import http.server
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import candidates  # noqa: E402
import consolidate  # noqa: E402
import generate_manifests as gm  # noqa: E402
import sb  # noqa: E402
import vault_index  # noqa: E402
import vault_sync  # noqa: E402
from lib import frontmatter, jev_client, jev_denylist, log_rotate, maintenance  # noqa: E402


def _git(repo: Path, *args: str) -> str:
    proc = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True)
    return proc.stdout


def _init_vault_with_remote(tmp: Path) -> tuple[Path, Path]:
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
        "---\ntitle: Denylist\ntype: meta\ntags: []\ncreated: 2026-10-01\n---\n\n- term: secretproj\n- folder: 40_Projects/private/\n",
        encoding="utf-8",
    )
    (vault / "20_Permanent_Notes/Existing Trap.md").write_text(
        "---\ntitle: Existing Trap\ntype: trap\ntags: [python]\ncreated: 2026-10-01\nprovenance: proj_a\nconfidence: low\nseen_in: [proj_a]\nverified: 2026-10-01 via test\n---\n\nBody of existing trap.\n\n## O que NÃO funcionou\n\nOld detail.\n",
        encoding="utf-8",
    )
    gm.write_manifests(vault)
    _git(vault, "add", "-A")
    _git(vault, "commit", "-m", "init")
    _git(vault, "push", "-u", "origin", "master")
    return vault, remote


def _write_fake_llm_batch(path: Path) -> None:
    path.write_text(
        """#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
args = sys.argv[1:]
qdir = Path(args[args.index("--queue-dir") + 1])
odir = Path(args[args.index("--out-dir") + 1])
odir.mkdir(parents=True, exist_ok=True)
mode = os.environ.get("FAKE_LLM_MODE", "normal")
for jfile in sorted(qdir.glob("*.json")):
    job = json.loads(jfile.read_text(encoding="utf-8"))
    jid = job["id"]
    prompt = Path(job["prompt_file"]).read_text(encoding="utf-8")
    if jid.startswith("decide-"):
        verdict = os.environ.get("FAKE_DECIDE_VERDICT", "create")
        tpath = os.environ.get("FAKE_DECIDE_TARGET", "20_Permanent_Notes/Existing Trap.md")
        out = {"text": json.dumps({"verdict": verdict, "target_path": tpath if verdict in ("absorb", "supersede") else None, "reason": "fake-coder7b"})}
    elif jid.startswith("delta-"):
        out = {"text": "## Atualização (2026-12-03 — proj_b)\\n\\nConfirmação adicional em proj_b.\\n"}
    elif mode == "missing-neg":
        out = {"text": "Corpo sem seção negativa.\\n"}
    else:
        out = {"text": "Explicação clara com [[Existing Trap]] e [[Nota Inexistente]].\\n\\n## O que NÃO funcionou\\n\\nAbordagem anterior falhou.\\n"}
    (odir / f"{jid}.json").write_text(json.dumps(out), encoding="utf-8")
""",
        encoding="utf-8",
    )
    path.chmod(0o755)


class _StubHandler(http.server.BaseHTTPRequestHandler):
    responses: list[tuple[int, dict]] = []
    requests: list[dict] = []

    def log_message(self, format, *args):  # noqa: A002
        return

    def do_POST(self):  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8")
        self.__class__.requests.append({"auth": self.headers.get("Authorization"), "body": json.loads(raw)})
        status, payload = self.__class__.responses.pop(0) if self.__class__.responses else (200, {"model": "jev-1.14.0", "answers": {}, "usage": {"input_tokens": 10, "output_tokens": 5}})
        data = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


class DenylistAndRotateTest(unittest.TestCase):
    def test_denylist_fail_closed_and_rules(self):
        with tempfile.TemporaryDirectory() as tmp:
            vault = Path(tmp)
            res = jev_denylist.check_payload(vault, candidate={"title": "x", "summary": "", "project": "p", "tags": []})
            self.assertFalse(res.allowed)
            self.assertEqual(res.reason, "denylist-missing")

            (vault / "00_META").mkdir()
            (vault / "00_META/jev-denylist.md").write_text("# empty\n", encoding="utf-8")
            res2 = jev_denylist.check_payload(vault, candidate={"title": "x", "summary": "", "project": "p", "tags": []})
            self.assertFalse(res2.allowed)
            self.assertEqual(res2.reason, "denylist-empty")

            (vault / "00_META/jev-denylist.md").write_text("- term: pnaat\n- folder: 40_Projects/fit/\n", encoding="utf-8")
            self.assertFalse(jev_denylist.check_payload(vault, candidate={"title": "Projeto PNAAT", "summary": "", "project": "x", "tags": []}).allowed)
            self.assertFalse(jev_denylist.check_payload(vault, candidate={"title": "Ok", "summary": "", "project": "x", "tags": ["privado"]}).allowed)
            self.assertFalse(jev_denylist.check_payload(
                vault,
                candidate={"title": "Ok", "summary": "", "project": "x", "tags": []},
                matches=[{"path": "40_Projects/fit/a.md", "title": "A", "summary": "", "body_excerpt": ""}],
            ).allowed)
            self.assertTrue(jev_denylist.check_payload(vault, candidate={"title": "Git hooks", "summary": "safe", "project": "dotfiles", "tags": []}).allowed)

    def test_log_rotate_creates_gzip_archives(self):
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "maintenance.jsonl"
            for i in range(12):
                log_rotate.append_jsonl(log, json.dumps({"i": i, "pad": "x" * 120}), max_bytes=300, keep=3)
            self.assertTrue(log.is_file())
            self.assertTrue((Path(tmp) / "maintenance.1.jsonl.gz").is_file())
            self.assertEqual(log.stat().st_mode & 0o777, 0o600)

    def test_run_llm_batch_one_supports_subdir_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake_bin = Path(tmp) / "llm-batch"
            fake_bin.write_text(
                "#!/usr/bin/env python3\n"
                "import json, sys\nfrom pathlib import Path\n"
                "args = sys.argv[1:]\n"
                "qdir = Path(args[args.index('--queue-dir') + 1])\n"
                "odir = Path(args[args.index('--out-dir') + 1])\n"
                "for j in qdir.glob('*.json'):\n"
                "    jid = json.loads(j.read_text())['id']\n"
                "    d = odir / jid\n"
                "    d.mkdir(parents=True, exist_ok=True)\n"
                "    (d / 'raw_output.txt').write_text('<think>x</think>Real output\\n', encoding='utf-8')\n"
                "    (d / 'SUCCESS').write_text('OK\\n', encoding='utf-8')\n",
                encoding="utf-8",
            )
            fake_bin.chmod(0o755)
            ok, out = maintenance.run_llm_batch_one(
                job_id="j1",
                system_prompt="sys",
                user_prompt="usr",
                env={"LLM_BATCH_BIN": str(fake_bin)},
            )
            self.assertTrue(ok)
            self.assertEqual(out, "Real output")


class JevClientTest(unittest.TestCase):
    def setUp(self):
        _StubHandler.responses = []
        _StubHandler.requests = []
        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _StubHandler)
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def test_retry_cache_budget_and_circuit_breaker(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp)
            env = {
                "TYPESAFE_API_KEY": "ts_dummy_key_for_test",
                "SB_JEV_URL": f"http://127.0.0.1:{self.port}/v1/systemone",
                "SB_JEV_RETRY_SLEEP": "0",
            }
            _StubHandler.responses = [
                (500, {"detail": "transient"}),
                (200, {"model": "jev-1.14.0", "answers": {"q": {"type": "noul", "noul": 0.91}}, "usage": {"input_tokens": 100, "output_tokens": 10}}),
            ]
            r1 = jev_client.ask_systemone(state_dir=state, state={"a": 1}, questions={"q": {"type": "noul", "instructions": "x"}}, env=env)
            self.assertTrue(r1.ok)
            self.assertEqual(jev_client.noul_prob(r1.answers, "q"), 0.91)
            self.assertEqual(len(_StubHandler.requests), 2)

            # Second identical call hits content-hash cache
            r2 = jev_client.ask_systemone(state_dir=state, state={"a": 1}, questions={"q": {"type": "noul", "instructions": "x"}}, env=env)
            self.assertTrue(r2.ok)
            self.assertTrue(r2.cache_hit)
            self.assertEqual(len(_StubHandler.requests), 2)

            # Three consecutive failures open the circuit breaker
            _StubHandler.responses = [(502, {})] * 6
            for idx in range(3):
                res = jev_client.ask_systemone(state_dir=state, state={"k": idx}, questions={"q": {"type": "noul", "instructions": "x"}}, env=env)
                self.assertFalse(res.ok)
            blocked = jev_client.ask_systemone(state_dir=state, state={"k": 99}, questions={"q": {"type": "noul", "instructions": "x"}}, env=env)
            self.assertEqual(blocked.reason, "circuit-open")


class ConsolidateAndSupersedeTest(unittest.TestCase):
    def test_vault_sync_supersede_and_telemetry_promotion(self):
        with tempfile.TemporaryDirectory() as tmp_raw:
            tmp = Path(tmp_raw)
            vault, _ = _init_vault_with_remote(tmp)
            state = tmp / "state"
            state.mkdir()
            old_rel = "20_Permanent_Notes/Existing Trap.md"
            new_rel = "20_Permanent_Notes/Replacement Trap.md"

            # Telemetry promotion check (medium -> high via 2+ .opened/.used sessions)
            (state / "s1.opened").write_text(f"{old_rel}\n", encoding="utf-8")
            (state / "s2.used").write_text(f"read\t{old_rel}\n", encoding="utf-8")
            self.assertEqual(vault_sync.telemetry_reads(state, old_rel), 2)

            data, order, body = frontmatter.read_note(vault / old_rel)
            data["status"] = "superseded"
            order.append("status")
            frontmatter.write_note(vault / old_rel, data, order, body)
            (vault / new_rel).write_text(
                "---\ntitle: Replacement Trap\ntype: trap\ntags: [python]\ncreated: 2026-12-03\nconfidence: low\nsupersedes: [[Existing Trap]]\n---\n\nNew trap.\n\n## O que NÃO funcionou\n\nOld way.\n",
                encoding="utf-8",
            )
            env = {**os.environ, "SECOND_BRAIN_STATE_DIR": str(state)}
            proc = subprocess.run(
                [sys.executable, str(HERE / "vault_sync.py"), "--vault-path", str(vault), "--note", new_rel, "--note", old_rel,
                 "--project-name", "proj_b", "--message", "docs(vault): supersede", "--verdict", "supersede"],
                capture_output=True, text=True, env=env, check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr + proc.stdout)

    def test_consolidate_end_to_end_create_absorb_drop_and_lock(self):
        with tempfile.TemporaryDirectory() as tmp_raw:
            tmp = Path(tmp_raw)
            vault, _ = _init_vault_with_remote(tmp)
            state = tmp / "state"
            state.mkdir()
            fake_llm = tmp / "fake-llm-batch"
            _write_fake_llm_batch(fake_llm)

            # Queue 1 observer noise, 1 new trap, 1 cross-project absorb
            candidates.add(state, kind="pattern", title="Read grande de ecc-observer-analysis.jsonl", summary="noise", project="proj_a", source="observer")
            _, _ = candidates.add(state, kind="trap", title="Unique New Trap About Hooks", summary="Hooks fail silently when empty", project="proj_b", source="agent")
            _, _ = candidates.add(state, kind="trap", title="Existing Trap", summary="Same trap seen in proj_b", project="proj_b", source="agent")

            server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _StubHandler)
            port = server.server_address[1]
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                _StubHandler.responses = [
                    # For Unique New Trap About Hooks -> create
                    (200, {"model": "jev-1.14.0", "answers": {
                        "is_lasting_knowledge": {"type": "noul", "noul": 0.92},
                        "has_concrete_substance": {"type": "noul", "noul": 0.88},
                        "reusability_level": {"type": "score", "score": 2.4},
                        "same_topic_as_match_0": {"type": "noul", "noul": 0.1},
                    }, "usage": {"input_tokens": 50, "output_tokens": 10}}),
                    # For Existing Trap -> pure_duplicate from proj_b (absent from proj_a) -> absorb
                    (200, {"model": "jev-1.14.0", "answers": {
                        "is_lasting_knowledge": {"type": "noul", "noul": 0.90},
                        "has_concrete_substance": {"type": "noul", "noul": 0.85},
                        "reusability_level": {"type": "score", "score": 2.5},
                        "same_topic_as_match_0": {"type": "noul", "noul": 0.95},
                        "relation_to_match": {"type": "choice", "choice": "pure_duplicate", "confidence": 0.9, "probabilities": {"pure_duplicate": 0.9}},
                        "contradicts_existing": {"type": "noul", "noul": 0.05},
                    }, "usage": {"input_tokens": 50, "output_tokens": 10}}),
                ]
                orig_env = dict(os.environ)
                os.environ.update({
                    "SECOND_BRAIN_STATE_DIR": str(state),
                    "TYPESAFE_API_KEY": "ts_dummy_test",
                    "SB_JEV_URL": f"http://127.0.0.1:{port}/v1/systemone",
                    "LLM_BATCH_BIN": str(fake_llm),
                })
                try:
                    rc = consolidate.consolidate(vault, state, limit=10, apply=True)
                    self.assertEqual(rc, 0)
                finally:
                    os.environ.clear()
                    os.environ.update(orig_env)
            finally:
                server.shutdown()
                server.server_close()

            new_note = vault / "20_Permanent_Notes/Unique New Trap About Hooks.md"
            self.assertTrue(new_note.is_file())
            new_text = new_note.read_text(encoding="utf-8")
            self.assertIn("[[Existing Trap]]", new_text)
            self.assertNotIn("[[Nota Inexistente]]", new_text)
            self.assertIn("Nota Inexistente", new_text)

            old_data, _, old_body = frontmatter.read_note(vault / "20_Permanent_Notes/Existing Trap.md")
            self.assertEqual(old_data.get("confidence"), "medium")
            self.assertIn("proj_b", old_data.get("seen_in", []))
            self.assertIn("## Atualização", old_body)

            maint_lines = [json.loads(l) for l in (state / "maintenance.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(maint_lines[-1]["outcome"], "ok")
            self.assertEqual(maint_lines[-1]["created"], 1)
            self.assertEqual(maint_lines[-1]["absorbed"], 1)
            self.assertEqual(maint_lines[-1]["dropped"], 1)


if __name__ == "__main__":
    unittest.main()

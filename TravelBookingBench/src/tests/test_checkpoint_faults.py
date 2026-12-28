"""Offline checkpoint fault tests. No docker, credentials, benchmark data or model."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import time
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import codex_checkpoint as cp


def archive():
    records = [dict(type="session_meta", payload=dict(id="fake")),
               dict(type="turn_context", payload=dict(cwd="/work", current_date="2026-01-01")),
               dict(type="response_item", payload=dict(type="message", role="user",
                    content=[dict(text="<environment_context>timezone changed</environment_context>")])),
               dict(type="response_item", payload=dict(type="message", role="user", content=[dict(text="hello")]))]
    data = b"".join(json.dumps(r).encode() + b"\n" for r in records)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tar:
        item = tarfile.TarInfo("home/agent/.codex/sessions/rollout-fake.jsonl")
        item.size = len(data)
        tar.addfile(item, io.BytesIO(data))
    return buf.getvalue()


class CaptureFaults(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "events.jsonl").touch()
        self.run = r = SimpleNamespace(steps=0, main_messages=0, runs=[], unpriced_in_run=0,
            untokened_in_run=0, reason=None, stopping=False, reminder=None, opening="hello", planned={},
            own_calls={}, mark=time.perf_counter(), env=SimpleNamespace(), travellers=SimpleNamespace(),
            harness=SimpleNamespace(session=None, run_no=1, count=0),
            log=SimpleNamespace(run_dir=tmp.name, events=[dict(type="episode_start", t=0)],
                                event=Mock(), started_at="", meter=SimpleNamespace(totals={})))
        files = cp.Files("unused", "docker")
        with patch.object(cp, "identity", return_value="test"):
            self.c = cp.Checkpoint(r, files, root / "private")
        self.addCleanup(self.c.db.close)
        self.c.save("hello")
        self.c.begin([])
        r.steps = 1
        r.log.events.append(dict(type="agent_turn", t=1))
        r.harness.session = "fake"

    def test_failed_captures_block_stale_restore_then_recover(self):
        c = self.c
        for outcome in [subprocess.TimeoutExpired("tar", 10), OSError("unavailable"),
                        subprocess.CompletedProcess([], 1), subprocess.CompletedProcess([], 0, b"truncated")]:
            with patch.object(cp.subprocess, "run", side_effect=[outcome]):
                self.assertFalse(c.save_live())
            with self.assertRaisesRegex(cp.Review, "Incomplete"):
                c.load()
        with patch.object(cp.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, archive())):
            self.assertTrue(c.save_live())
        self.assertEqual(c.saved_step, 1)
        self.assertEqual(self.run.log.event.call_args.args[0], "checkpoint_current")

    def test_environment_messages_are_not_the_opening(self):
        cp.validate(archive(), "fake", "hello", [])
        with self.assertRaises(cp.Review):
            cp.validate(archive(), "wrong-thread", "hello", [])
        with self.assertRaises(cp.Review):
            cp.validate(archive(), "fake", "different opening", [])
        with self.assertRaises(cp.Review):
            cp.validate(archive(), "fake", "hello", [dict(name="book_flight", arguments={})])

    def test_failed_same_step_save_during_wait(self):
        with patch.object(cp.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, archive())):
            self.assertTrue(self.c.save_live())
        self.c.not_before = time.time() + 600
        with patch.object(cp.subprocess, "run", side_effect=OSError("container busy")):
            self.assertFalse(self.c.save_live("Continue.", 3.0))
        with self.assertRaisesRegex(cp.Review, "Incomplete"):
            self.c.load()

    def test_environment_variation(self):
        r = self.run
        r.task, r.tools, r.system_prompt = {}, [], "prompt"
        r.cfg, r.max_steps, r.max_cost, r.price = dict(model="astra"), 80, None, None
        src = Path(r.log.run_dir)
        code = src / "harness_agent.py"
        code.write_text("import clock\n")
        with patch.object(cp, "__file__", str(src / "codex_checkpoint.py")):
            original = cp.identity(r)
            code.write_text("# comment only\nimport clock\n")
            (src / "unrelated.py").write_text("pass")
            with patch.dict(os.environ, {"TZ": "Asia/Tokyo", "TMPDIR": str(src)}):
                self.assertEqual(cp.identity(r), original)
            (src / "clock.py").write_text("TICK = 2")
            self.assertNotEqual(cp.identity(r), original)
            original = cp.identity(r)
            r.max_steps = 81
            self.assertNotEqual(cp.identity(r), original)


if __name__ == "__main__":
    unittest.main()

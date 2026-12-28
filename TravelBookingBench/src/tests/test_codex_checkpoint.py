"""Real Codex CLI + local responses stub. Never mounts the subscription volume."""
import json
import os
from pathlib import Path
import sys
import sqlite3
import subprocess
import signal
import tempfile
from unittest.mock import patch

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import codex_checkpoint as cp
import harness_agent as ha
from episode_log import EpisodeLogger
from grade import grade
from knowledge_base import KnowledgeBase

TASK = HERE.parent / "manual_tasks/demo_001/demo_001.json"
kb = KnowledgeBase()


class Offline(ha.ChatGPTCodex):
    name = "offline-codex"
    volume = "tbb-codex-offline-test"
    allow_hosts = ()

    def files(self, url, key, prompt):
        files = ha.CodexHarness.files(self, url, key, prompt)
        config = next(iter(files))
        files[config] = 'model_provider="stub"\n' + files[config] + """
[model_providers.stub]
name="stub"
base_url="http://127.0.0.1:8345/v1"
wire_api="responses"
request_max_retries=0
stream_max_retries=0
"""
        files["/tmp/stub.py"] = Path(__file__).with_name("stub_responses.py").read_text()
        return files

    def prepare_login(self, box):
        ha._docker("exec", box, "sh", "-c", "test ! -e /login/auth.json && test ! -e /workspace")
        ha._docker("exec", "-d", box, "sh", "-c", "python3 /tmp/stub.py >/tmp/stub.log 2>&1")

    def args(self, url, key, prompt, session=None):
        return ["env", "no_proxy=127.0.0.1," + url.split("/")[2].split(":")[0],
                "NO_PROXY=127.0.0.1," + url.split("/")[2].split(":")[0], *super().args(url, key, prompt, session)]


ha.HARNESSES[Offline.name] = Offline
cfg = dict(name="offline", model="gpt-6-luna", harness=Offline.name, effort="medium")
save = cp.Checkpoint.save


def episode(folder, interrupt=None, reject=False):
    original = cp.Files.capture
    def capture(files, session, opening, tools):
        if reject and len(tools) == 3:
            raise cp.Review("Codex transcript missing opening or completed tool output")
        return original(files, session, opening, tools)

    def cut(checkpoint, *args, **kwargs):
        save(checkpoint, *args, **kwargs)
        if checkpoint.run.steps == interrupt:
            box = checkpoint.files.cmd[-2]
            assert box.startswith("tbb_agent_")
            (folder / "test-box").write_text(box)
            os.kill(os.getpid(), signal.SIGKILL)
    log = EpisodeLogger(str(folder), append=True)
    try:
        with patch.object(cp.Checkpoint, "save", cut), patch.object(cp.Files, "capture", capture):
            result = ha.run_harness_episode(json.loads(TASK.read_text()), cfg, kb=kb, logger=log,
                                            max_steps=8, thinking=lambda _: 2)
    finally:
        log.close()
    print(result["end_reason"], result["agent_steps"], result["error"], flush=True)
    assert result["end_reason"] == "finish", [e["type"] for e in log.events]
    assert len(result["bookings"]) == 1 and result["agent_steps"] == 5
    (folder / "result.json").write_text(json.dumps(result, default=str))
    if reject:
        trace = [(e["type"], e["step"]) for e in log.events if e["type"].startswith("checkpoint_")]
        assert trace == [("checkpoint_deferred", 1), ("checkpoint_deferred", 2), ("checkpoint_current", 3)], trace
        assert len([e for e in log.events if e["type"] == "harness_init"]) == 1
    return (result["bookings"], result["clock"], result["agent_steps"],
            [(e["tool"], e["result"]) for e in result["events"]], grade(str(folder), str(TASK), kb)["score"])


original_opening = ha.opening_message
if __name__ == "__main__":
    ha.opening_message = lambda task: original_opening(task) + "\n" + "synthetic " * 3500
    if len(sys.argv) == 3:
        episode(Path(sys.argv[1]), int(sys.argv[2]))
        raise AssertionError("Did not interrupt")
    with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR")) as tmp:
        root = Path(tmp)
        os.environ["TBB_CHECKPOINT_DIR"] = str(root / "private")
        expected = episode(root / "control")
        assert episode(root / "rejected", reject=True) == expected
        print("PASS: first two backups rejected, same live CLI finished, checkpoint caught up, identical results")
        for step in (1, 2, 3):
            folder = root / "recovered"
            env = dict(os.environ, PYTHONHASHSEED=str(500 + step), TZ="UTC" if step % 2 else "Asia/Tokyo")
            worker = subprocess.run([sys.executable, str(Path(__file__).resolve()), str(folder), str(step)],
                                    cwd=root, env=env, timeout=180)
            assert worker.returncode == -signal.SIGKILL, worker.returncode
            box = (folder / "test-box").read_text()
            tag = box.removeprefix("tbb_agent_")
            assert box == "tbb_agent_" + tag and len(tag) == 8 and tag.isalnum()
            ha._docker("rm", "-f", box, "tbb_gate_" + tag)
            ha._docker("network", "rm", "tbb_net_" + tag)
            print("PASS: killed test worker and removed its containers after step", step, flush=True)
        recovered = episode(root / "recovered")
        for name, left, right in zip(("bookings", "clock", "steps", "calls", "score"), expected, recovered):
            if left != right:
                a, b = str(left), str(right)
                i = next((i for i, pair in enumerate(zip(a, b)) if pair[0] != pair[1]), min(len(a), len(b)))
                raise AssertionError((name, i, a[i:i+120], b[i:i+120]))
        events = [json.loads(line) for line in (root / "recovered/events.jsonl").read_text().splitlines()]
        assert len({x["session_id"] for x in events if x["type"] == "harness_init"}) == 1
        assert [x["step"] for x in events if x["type"] == "harness_restored"] == [1, 2, 3]
        assert [x["step"] for x in events if x["type"] == "agent_turn"] == [1, 2, 3, 4, 5]
        folder = root / "recovered"
        log = EpisodeLogger(str(folder), append=True)
        runner = ha.HarnessRun(json.loads(TASK.read_text()), cfg, kb, log, None, False, False)
        runner.max_steps = 8
        check = cp.Checkpoint(runner, None, root / "private")
        for change in ["UPDATE snapshot SET dirty=1", "UPDATE snapshot SET dirty=0, checksum='bad'"]:
            check.db.execute(change)
            try:
                check.load()
            except cp.Review as e:
                assert "damaged" in str(e)
            else:
                raise AssertionError("Accepted damaged checkpoint")
            check.db.rollback()
        check.signature = "different"
        try:
            check.load()
        except cp.Review as e:
            assert "changed" in str(e)
        else:
            raise AssertionError("Accepted incompatible checkpoint")
        check.db.close()
        log.close()
        print("PASS: uncommitted, corrupted and mismatched states refused")
        print("PASS: fresh containers, same conversation, file, booking, calls, clock, step count and grade")

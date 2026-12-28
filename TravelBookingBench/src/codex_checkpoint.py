"""Private Codex checkpoints. No host path or Python state is mounted in the agent."""
from collections import Counter
import ast
import datetime
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import pickle
import sqlite3
import subprocess
import tarfile
import time


class Review(RuntimeError):
    pass


class _ReadState(pickle.Unpickler):
    # Only the runner serializes this object. Container bytes remain a separate, opaque archive.
    def find_class(self, module, name):
        if module == "datetime" and name in ("datetime", "date", "time", "timedelta", "timezone"):
            return getattr(datetime, name)
        raise Review("Unexpected object in runner state")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def _dependencies(src):
    """Hash benchmark dependencies, not incidental scripts, comments or Cloud paths."""
    pending = ["harness_agent", "run_batch", "grade"]
    seen = set()
    while pending:
        name = pending.pop()
        path = src / (name + ".py")
        if name in seen or not path.is_file():
            continue
        seen.add(name)
        tree = ast.parse(path.read_bytes())
        yield name, ast.dump(tree).encode()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                pending.extend(alias.name for alias in node.names)
            if isinstance(node, ast.ImportFrom) and node.module:
                pending.append(node.module)


def identity(run):
    src = Path(__file__).resolve().parent
    h = hashlib.sha256()
    for name, code in sorted(_dependencies(src)):
        h.update(name.encode())
        h.update(hashlib.sha256(code).digest())
    for p in sorted((src.parent / "data").rglob("*")):
        if p.is_file() and p.name not in (".DS_Store", "build_log.txt"):
            h.update(str(p.relative_to(src.parent)).encode())
            with p.open("rb") as f:
                h.update(hashlib.file_digest(f, "sha256").digest())
    return digest(json.dumps([h.hexdigest(), run.task, run.cfg, run.tools, run.system_prompt,
                              run.opening, run.max_steps, run.max_cost, run.price],
                             sort_keys=True).encode())


def validate(blob, session, opening, tools):
    """Never unpack agent-controlled files on the host. Verify the thread and closed calls."""
    found = False
    calls, outputs = set(), set()
    recorded = Counter()
    def key(name, args):
        return name, json.dumps(args, sort_keys=True, ensure_ascii=False)
    required = Counter(key(e["name"], e["arguments"]) for e in tools)
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:") as tar:
        for entry in tar:
            p = PurePosixPath(entry.name)
            if (".." in p.parts or not (p.is_relative_to("work") or
                    p.is_relative_to("home/agent/.codex/sessions")) or
                    not (entry.isfile() or entry.isdir())):
                raise Review("Unsupported agent file or link")
            if not (p.is_relative_to("home/agent/.codex/sessions") and p.name.endswith(f"-{session}.jsonl")):
                continue
            if found:
                raise Review("Multiple matching Codex sessions")
            lines = tar.extractfile(entry)
            if json.loads(next(lines))["payload"]["id"] != session:
                raise Review("Wrong thread")
            for line in lines:
                event = json.loads(line)
                if event["type"] != "response_item":
                    continue
                item = event["payload"]
                if item.get("role") == "user":
                    found |= any(x.get("text", "").strip() == opening.strip() for x in item.get("content", []))
                if item["type"] in ("function_call", "custom_tool_call"):
                    calls.add(item["call_id"])
                    name = item.get("name", "")
                    if item.get("namespace") == "mcp__tbb" or name.startswith("mcp__tbb__"):
                        recorded[key(name.removeprefix("mcp__tbb__"), json.loads(item["arguments"]))] += 1
                if item["type"] in ("function_call_output", "custom_tool_call_output"):
                    outputs.add(item["call_id"])
    if not found or calls != outputs or required - recorded:
        raise Review(f"Codex history check: opening={found}, calls={len(calls)}, outputs={len(outputs)}, "
                     f"missing MCP calls={sum((required - recorded).values())}")


class Files:
    def __init__(self, box, docker):
        self.cmd = [docker, "exec", "-i", box, "tar"]

    def capture(self, session, opening, tools):
        self.last = b""
        # Never sleep/retry under the tool server lock. The next completed boundary
        # gets another opportunity, including when the CLI exits for a quota wait.
        p = subprocess.run(self.cmd + ["-C", "/", "-cf", "-", "work", "home/agent/.codex/sessions"],
                           input=b"", capture_output=True, timeout=10)
        if p.returncode:
            raise Review("Container files changed or could not be read")
        self.last = p.stdout
        validate(p.stdout, session, opening, tools)
        return p.stdout

    def restore(self, blob):
        subprocess.run(self.cmd + ["-C", "/", "--no-same-owner", "--no-overwrite-dir", "-xf", "-"],
                       input=blob, capture_output=True, check=True, timeout=90)


class Checkpoint:
    fields = ("steps", "main_messages", "runs", "unpriced_in_run", "untokened_in_run",
              "reason", "stopping", "reminder")

    def __init__(self, run, files, root):
        self.run, self.files = run, files
        self.signature = identity(run)
        key = digest(str(Path(run.log.run_dir).resolve()).encode())
        directory = Path(root)
        directory.mkdir(exist_ok=True, mode=0o700, parents=True)
        if directory.stat().st_mode & 0o077:
            raise Review("Checkpoint directory must be private")
        self.path = directory / (key + ".db")
        self.db = sqlite3.connect(self.path, check_same_thread=False)
        self.db.execute("PRAGMA synchronous=FULL")
        self.db.execute("CREATE TABLE IF NOT EXISTS snapshot(id INTEGER PRIMARY KEY, dirty, state, files, checksum)")
        self.pending = set()
        self.dirty = False
        self.waited = 0
        self.not_before = 0
        self.saved_step = -1
        self.degraded = False

    def begin(self, blocks):
        with self.db:
            if self.db.execute("UPDATE snapshot SET dirty=1").rowcount != 1:
                raise Review("Missing base checkpoint")
        self.dirty = True
        self.pending.update(b["id"] for b in blocks if b["type"] == "tool_use")

    def save_live(self, prompt="Continue.", spent=None):
        """A rejected backup is never authority to abort, rewind, or restart a live turn."""
        if not self.dirty:
            # Also protect same-step saves (e.g. quota waits). Failure to invalidate
            # stale recovery state is a safety error, unlike failure to capture files.
            self.begin([])
        try:
            self.save(prompt, spent)
        except (Review, OSError, subprocess.SubprocessError, sqlite3.Error, ValueError,
                KeyError, StopIteration, tarfile.TarError, pickle.PickleError, TypeError) as exc:
            self.degraded = True
            reason = str(exc) if isinstance(exc, Review) else type(exc).__name__
            self.run.log.event("checkpoint_deferred", reason=reason, last_verified_step=self.saved_step)
            print(f"Step {self.run.steps}: checkpoint unavailable ({reason}). Live episode continues.", flush=True)
            return False
        if self.degraded:
            self.run.log.event("checkpoint_current", verified_step=self.saved_step)
            print(f"Step {self.saved_step}: checkpoint current again.", flush=True)
        self.degraded = False
        return True

    def save(self, prompt="Continue.", spent=None):
        r = self.run
        if self.pending or r.planned or r.own_calls:
            raise Review("Unacknowledged calls at checkpoint")
        session = r.harness.session
        if r.steps and not session:
            raise Review("No thread for completed steps")
        if spent is None:
            spent = time.perf_counter() - r.mark
        # Graceful terminal states never need another model invocation.
        state = dict(signature=self.signature, run={k: getattr(r, k) for k in self.fields},
                     env={k: v for k, v in vars(r.env).items() if k != "kb"},
                     travellers=vars(r.travellers), events=r.log.events, meter=r.log.meter.totals,
                     started=r.log.started_at, run_no=r.harness.run_no, count=r.harness.count,
                     session=session, prompt=prompt, spent=spent, waited=self.waited, not_before=self.not_before)
        tools = [e for e in r.log.events if e["type"] == "tool_call"]
        raw = pickle.dumps(state, protocol=5)
        _ReadState(io.BytesIO(raw)).load()
        try:
            blob = self.files.capture(session, r.opening, tools) if session and not r.stopping else b""
        except Exception:
            # Preserve evidence, including the candidate archive, but never auto-load an unsafe boundary.
            candidate = getattr(self.files, "last", b"")
            with self.db:
                self.db.execute("CREATE TABLE IF NOT EXISTS review(state, files, checksum)")
                self.db.execute("DELETE FROM review")
                self.db.execute("INSERT INTO review VALUES(?,?,?)", (raw, candidate, digest(raw + candidate)))
                self.db.execute("UPDATE snapshot SET dirty=1")
            raise
        with self.db:
            self.db.execute("REPLACE INTO snapshot VALUES(1,0,?,?,?)", (raw, blob, digest(raw + blob)))
        self.dirty = False
        self.saved_step = r.steps

    def load(self):
        r = self.run
        row = self.db.execute("SELECT dirty,state,files,checksum FROM snapshot").fetchone()
        if row is None:
            if any((Path(r.log.run_dir) / name).exists() and (Path(r.log.run_dir) / name).stat().st_size
                   for name in ("events.jsonl", "result.json", "harness_stream.jsonl")):
                raise Review("Existing episode has no snapshot")
            return None
        dirty, raw, blob, checksum = row
        if dirty or digest(raw + blob) != checksum:
            raise Review("Incomplete step or damaged snapshot")
        s = _ReadState(io.BytesIO(raw)).load()
        if s["signature"] != self.signature:
            raise Review("Task, runner, model or limits changed")
        if s["run"]["steps"] != sum(e["type"] == "agent_turn" for e in s["events"]):
            raise Review("Step count differs")
        if s["session"] and not s["run"]["stopping"]:
            validate(blob, s["session"], r.opening, [e for e in s["events"] if e["type"] == "tool_call"])
            self.files.restore(blob)
        vars(r.env).update(s["env"])
        vars(r.travellers).update(s["travellers"])
        for k in self.fields:
            setattr(r, k, s["run"][k])
        r.harness.run_no, r.harness.count, r.harness.session = s["run_no"], s["count"], s["session"]
        r.log.events, r.log.meter.totals, r.log.started_at = s["events"], s["meter"], s["started"]
        r.log.step = self.saved_step = r.steps
        r.log._t0 = time.perf_counter() - r.log.events[-1]["t"]
        self.waited, self.not_before = s["waited"], s["not_before"]
        r.log.event("harness_restored", session_id=s["session"], resume_prompt=s["prompt"],
                    recovered_at=datetime.datetime.now().isoformat())
        print(f"Restored {r.task['task_id']} at step {r.steps}", flush=True)
        return s["prompt"], s["session"], s["spent"]

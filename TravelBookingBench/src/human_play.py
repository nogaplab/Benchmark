"""
human_play.py — a local web page where a person plays the agent: they pick a tool, fill in its arguments, and
get exactly the answers the agent would get.

Run from TravelBookingBench/:  python src/human_play.py [task.json]   (then open http://127.0.0.1:8770)
Options: --port N, --no-browser, --joint-planner (also plan_trips_together, as run_episode.py), --out DIR,
--share (also serve other computers on the local network: it prints a link with an access key; requests from
this computer need no key; --key K fixes the key instead of a new random one each start; --tunnel
asks for it from this computer too, for a tunnel to other networks: see src/share.py).
Default task: manual_tasks/demo_001/demo_001.json, a small task made for trying the page.

How it stays exact: the person takes the model's place inside run_episode.run_episode, the same loop an agent
runs in. HumanLLM.chat() shows the conversation to the page and waits for the person's message (its text and
tool calls); the loop then runs the calls through the booking environment and the travellers as for a model,
and the next chat() shows the results. So the system prompt, the opening message, the tool definitions, every
result, the clock, offers, promo codes, provider cancellations and the episode's end are those of an agent
run, and the run is logged and graded like one: runs/<task>_<time>_human/ (events.jsonl, log.md,
result.json, grade.md). src/tests/test_human_play.py checks that a session gives the same conversation as
ScriptedLLM making the same calls.

What the page shows is only what the agent sees: the messages of its conversation and the tool definitions.
Two conveniences come from the task's public part or the code, and add nothing the agent is not told: the
group members' names (in the opening message) for the name fields, and plan_trip's fields and operators (in
its description) for the row builder.

Thinking time (clock.py): a model's reply takes its real seconds on the benchmark clock. The person chooses
at the start: "real time" (the seconds from when the results are shown until the message is sent count, as
for a model) or "paused" (0 s per message, as ScriptedLLM).
"""

import argparse
import json
import os
import shutil
import sys
import threading
import time
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import clock
import plan_tool
import run_episode as R
import share
from episode_log import EpisodeLogger
from knowledge_base import KnowledgeBase

PAGE = os.path.join(HERE, "human_play.html")
DEFAULT_TASK = os.path.join(ROOT, "manual_tasks", "demo_001", "demo_001.json")
MAX_STEPS = 1000        # a safety stop only; a person costs no API money


class Aborted(Exception):
    """The person started a new episode before this one ended."""


class HumanLLM:
    """Stands in for the model. chat() publishes the conversation and waits for the person's message."""

    model = "human"

    def __init__(self, real_time=True):
        self.real_time = real_time
        self.cv = threading.Condition()
        self.messages = None        # the agent's conversation: the same list SimpleAgent keeps adding to
        self.turn = 0               # how many times chat() was called
        self.waiting = False
        self.waiting_since = None
        self.reply = None
        self.aborted = False

    def chat(self, messages, tools=None):
        with self.cv:
            self.messages = messages
            self.turn += 1
            self.waiting, self.reply, self.waiting_since = True, None, time.perf_counter()
            self.cv.notify_all()
            while self.reply is None and not self.aborted:
                self.cv.wait()
            self.waiting = False
            if self.aborted:
                raise Aborted("the person started a new episode")
            reply, self.reply = self.reply, None
            seconds = time.perf_counter() - self.waiting_since if self.real_time else 0
        calls = [{"id": f"call_{self.turn}_{i}", "name": c["name"], "arguments": c["arguments"]}
                 for i, c in enumerate(reply["tool_calls"])]
        return {"content": reply.get("content") or None, "tool_calls": calls, "reasoning": None,
                "usage": None, "retries": [], "seconds": seconds}


def check_reply(body):
    """The person's message as {"content", "tool_calls": [{"name", "arguments"}]}, or ValueError."""
    if not isinstance(body, dict):
        raise ValueError("the message must be a JSON object")
    calls = body.get("tool_calls") or []
    if not isinstance(calls, list):
        raise ValueError("tool_calls must be a list")
    out = []
    for c in calls:
        if not isinstance(c, dict) or not isinstance(c.get("name"), str) or not c["name"].strip():
            raise ValueError("every tool call needs a name")
        args = c.get("arguments") if c.get("arguments") is not None else {}
        if not isinstance(args, dict):
            raise ValueError(f"the arguments of {c['name']} must be a JSON object")
        out.append({"name": c["name"].strip(), "arguments": args})
    content = body.get("content") or ""
    if not isinstance(content, str):
        raise ValueError("content must be text")
    return {"content": content, "tool_calls": out}


class Session:
    """One episode, run in a thread of its own."""

    def __init__(self, task, task_path, kb, out_dir, real_time=True, joint_planner=False, write=True):
        self.task, self.task_path, self.kb = task, task_path, kb
        self.llm = HumanLLM(real_time)
        self.joint_planner = joint_planner
        self.tools = R.tools_for(task, joint_planner)
        self.id = R.run_dir_name(task["task_id"], "human")
        self.run_dir = os.path.join(out_dir, self.id) if write else None
        self.log = EpisodeLogger(self.run_dir)
        self.ended = False
        self.result = self.report = self.grade_md = self.grade_error = None
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()
        with self.llm.cv:           # until the first chat(): the conversation is then there to show
            while self.llm.turn == 0 and not self.ended:
                self.llm.cv.wait()

    def _run(self):
        result = None
        try:
            result = R.run_episode(self.task, self.llm, kb=self.kb, max_steps=MAX_STEPS, logger=self.log,
                                   joint_planner=self.joint_planner)
        finally:
            self.log.close()
            aborted = self.llm.aborted
            if self.run_dir and result is not None:
                if aborted and result["agent_steps"] == 0:     # abandoned before the first message: nothing to keep
                    shutil.rmtree(self.run_dir, ignore_errors=True)
                    self.run_dir = None
                else:
                    self._save(result)
            with self.llm.cv:
                self.result, self.ended = result, True
                self.llm.cv.notify_all()

    def _save(self, result):
        """result.json as run_episode.main writes it, then the grade (unless the episode was abandoned)."""
        with open(os.path.join(self.run_dir, "result.json"), "w", encoding="utf-8") as f:
            json.dump({k: v for k, v in result.items() if k != "log"}, f, ensure_ascii=False, indent=1, default=str)
        if self.llm.aborted:
            return
        try:
            from grade import grade
            self.report = grade(self.run_dir, self.task_path, self.kb)
            with open(os.path.join(self.run_dir, "grade.md"), encoding="utf-8") as f:
                self.grade_md = f.read()
        except Exception as e:      # a task without a reference plan cannot be graded; the run is still kept
            self.grade_error = f"{type(e).__name__}: {e}"
            traceback.print_exc()

    def abort(self):
        with self.llm.cv:
            self.llm.aborted = True
            self.llm.cv.notify_all()
        self.thread.join(timeout=30)

    def send(self, body):
        """Give the waiting loop the person's message, and return once it waits for the next one or has ended."""
        reply = check_reply(body)
        with self.llm.cv:
            if self.ended or not self.llm.waiting:
                raise ValueError("it is not your turn: the episode has ended or is still running")
            turn = self.llm.turn
            self.llm.reply = reply
            self.llm.cv.notify_all()
            while not self.ended and not (self.llm.turn > turn and self.llm.waiting):
                self.llm.cv.wait()

    def state(self):
        with self.llm.cv:
            messages = self.result["agent_messages"] if self.result else (self.llm.messages or [])
            st = {"status": "ended" if self.ended else ("your_turn" if self.llm.waiting else "running"),
                  "episode": self.id, "turn": self.llm.turn, "real_time": self.llm.real_time, "messages": messages,
                  "waiting_for": round(time.perf_counter() - self.llm.waiting_since, 1)
                  if self.llm.waiting and self.llm.waiting_since else None}
        if self.ended:
            r = self.result or {}
            st["end"] = {"reason": r.get("end_reason"), "error": r.get("error"), "steps": r.get("agent_steps"),
                         "run_dir": shown_path(self.run_dir) if self.run_dir else None,
                         "grade_md": self.grade_md, "grade_error": self.grade_error,
                         "groups": [summary_row(g) for g in (self.report or {}).get("groups", [])],
                         "failed_by_cross_group": (self.report or {}).get("failed_by_cross_group")}
        return st


def shown_path(path):
    """A path as the page shows it: from TravelBookingBench/ when it is inside it."""
    try:
        rel = os.path.relpath(path, ROOT)
    except ValueError:          # another drive
        return path
    return path if rel.startswith("..") else rel


def summary_row(g):
    s = g.get("summary") or {}
    return {"group": g["group"], "complete": g["complete"], "constraints": s.get("constraints"), "met": s.get("met"),
            "unmet": s.get("unmet"), "given_up": s.get("given_up"), "hard_broken": s.get("hard_broken"),
            "unneeded": s.get("unneeded_bookings"), "spent": g["spent"]["total"], "fees": g["spent"]["fees"],
            "reference_cost": g.get("reference_cost")}


class App:
    def __init__(self, task_path, out_dir, joint_planner=False, kb=None):
        self.task_path = os.path.abspath(task_path)
        with open(self.task_path, encoding="utf-8") as f:
            self.task = json.load(f)
        self.kb = (kb or KnowledgeBase()).for_task(self.task)
        self.out_dir, self.joint_planner = out_dir, joint_planner
        self.session = None
        self.lock = threading.Lock()

    def meta(self):
        """What the page needs besides the conversation: all of it is in the agent's prompt or tool descriptions."""
        return {"task_id": self.task["task_id"],
                "groups": {g["group_id"]: [u["name"] for u in g["users"]] for g in self.task["groups"]},
                "tools": R.tools_for(self.task, self.joint_planner),
                "one_at_a_time": sorted(clock.ONE_AT_A_TIME),
                "plan_fields": {f: sorted(ops) for f, (ops, _) in plan_tool.FIELDS.items()},
                "out_dir": shown_path(self.out_dir)}

    def start(self, real_time):
        with self.lock:
            if self.session and not self.session.ended:
                self.session.abort()
            self.session = Session(self.task, self.task_path, self.kb, self.out_dir, real_time, self.joint_planner)

    def state(self):
        st = self.session.state() if self.session else {"status": "none", "messages": []}
        return dict(st, task_id=self.task["task_id"])


def make_handler(app, gate=None):
    """gate: share.Gate, the access rule with --share (none: this computer only)."""
    gate = gate or share.Gate(None)
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype="application/json"):
            data = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def _json(self, obj, code=200):
            self._send(code, json.dumps(obj, ensure_ascii=False, default=str))

        def do_GET(self):
            path = urlparse(self.path).path
            if gate.gate_get(self):
                return
            if path in ("/", "/index.html"):
                with open(PAGE, encoding="utf-8") as f:
                    return self._send(200, f.read(), "text/html; charset=utf-8")
            if path == "/api/meta":
                return self._json(app.meta())
            if path == "/api/state":
                return self._json(app.state())
            self._send(404, "not found", "text/plain")

        def do_POST(self):
            path = urlparse(self.path).path
            if not gate.allowed(self):
                return self._json({"error": "no access: open the full link with the key"}, 403)
            try:
                n = int(self.headers.get("Content-Length") or 0)
                body = json.loads(self.rfile.read(n) or b"{}")
            except ValueError:
                return self._json({"error": "the request is not JSON"}, 400)
            try:
                if path == "/api/start":
                    app.start(bool(body.get("real_time", True)))
                elif path == "/api/send":
                    if not app.session:
                        raise ValueError("no episode is running: start one first")
                    app.session.send(body)
                else:
                    return self._send(404, "not found", "text/plain")
            except ValueError as e:
                return self._json({"error": str(e)}, 400)
            self._json(app.state())
    return Handler


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("task", nargs="?", default=DEFAULT_TASK)
    ap.add_argument("--port", type=int, default=8770)
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--joint-planner", action="store_true", help="also give plan_trips_together (2026-11-26)")
    ap.add_argument("--out", default=os.path.join(ROOT, "runs"))
    share.add_arguments(ap)
    a = ap.parse_args()
    print("Loading the data ...", flush=True)
    app = App(a.task, a.out, a.joint_planner)
    gate = share.Gate.from_args(a)
    server = ThreadingHTTPServer((gate.host, a.port), make_handler(app, gate))
    url = f"http://127.0.0.1:{a.port}"
    print(f"Task {app.task['task_id']}: play it at {url}  (Ctrl+C to stop)", flush=True)
    gate.print_links(a.port, "the page")
    if gate.key:
        print("Everyone who opens it plays the same episode.", flush=True)
    if not a.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()

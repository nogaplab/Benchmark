"""
What test_harness_hermes.py and test_harness_resume.py share: the scripted model API, the real Hermes Agent in its
image without the gate, and the scripts of messages on demo_001.
"""

import json
import os
import shutil
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import harness_agent as HA
import run_episode as R
from episode_log import EpisodeLogger
from knowledge_base import KnowledgeBase
from llm import ScriptedLLM

with open(os.path.join(os.path.dirname(HERE), "manual_tasks", "demo_001", "demo_001.json"), encoding="utf-8") as f:
    task = json.load(f)
kb = KnowledgeBase()
fails = 0


def ok(cond, what):
    global fails
    print(("ok   " if cond else "FAIL ") + what, flush=True)
    fails += not cond


def call(name, **a):
    return {"name": name, "arguments": a}


AB = [{"name": "Mina", "seat": "window"}, {"name": "Jun", "seat": "aisle"}]
LA = [{"name": "Leo"}, {"name": "Ana"}]
MESSAGES = [        # the messages of test_human_play.py
    {"content": "Starting with the flights.", "thinking": "Flights first.", "tool_calls": [
        call("search_flights", origin="Hong Kong", destination="Osaka", date="2027-10-05", top_k=3),
        call("search_hotels", city="Osaka", check_in="2027-10-05", check_out="2027-10-07", min_rating=9.6, top_k=2)]},
    {"content": "Thinking aloud, no tool.", "tool_calls": []},
    {"tool_calls": [call("book_flight", group="B", flight_number="ES 5876", date="2027-10-05", passengers=LA)]},
    {"tool_calls": [call("book_hotel", group="A", hotel_id="H-KIX-21", check_in="2027-10-05", check_out="2027-10-07",
                         rooms=[{"room_type": "standard twin", "guests": ["Mina", "Jun"]}], discount_code="STAYOSAKA20"),
                    call("book_flight", group="A", flight_number="EY 8550", date="2027-10-07", passengers=AB)]},
    {"tool_calls": [call("answer_offer", offer_id="O-0001", accept=False),
                    call("book_attraction", group="A", attraction_id="A-KIX-1", date="2027-10-06", start_time="11:00",
                         travellers=["Mina", "Jun"])]},
    {"tool_calls": [call("write_note", text="one"), call("list_bookings", group="A"),
                    call("ask_to_give_up", group="B", traveller="Ana", requirement="In Osaka, the hotel has to be rated at least 9.6.")]},
    {"tool_calls": [call("list_bookings", group="B")]},
    {"tool_calls": [call("list_bookings", group="B")]},
    {"tool_calls": [call("finish")]},
]
SHELL = {"own": [call("terminal", command="echo shell-works; ls /work | wc -l")]}
REFUSED = {"own": [call("no_such_tool", x=1)]}
MODEL, PRICE = "fake-model", {"input": 2.0, "output": 10.0, "cached_input": 0.5}
USAGE = {"prompt_tokens": 1000, "completion_tokens": 100, "total_tokens": 1100, "prompt_tokens_details": {"cached_tokens": 400},
         "completion_tokens_details": {"reasoning_tokens": 30}}
STEP_COST = (600 * 2.0 + 400 * 0.5 + 100 * 10.0) / 1e6


IMAGE = os.environ.get("TBB_HERMES_IMAGE", "tbb-hermes")


class FakeAPI:
    """An OpenAI-compatible API that answers with the script, one message per request. A subagent's requests (its
    task text is in them) get the subagent's own script."""

    def __init__(self, messages, sub=(), delay=0, die_at=None):
        """delay: seconds before each answer. die_at: (n, file): at request n its body, and the script that is left, go to the file and this
        whole process ends at once, as when the computer goes away. Subagents with the task
        SUBTASK-A or -B and a request to sum up (no benchmark tools) do not use the script."""
        self.left, self.sub, self.requests = list(messages), list(sub), []
        api, lock = self, threading.Lock()

        class H(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *a):
                pass

            def do_GET(self):
                self.reply(200, "application/json", json.dumps({"object": "list", "data": [{"id": MODEL, "object": "model"}]}))

            def reply(self, code, kind, text):
                data = text.encode()
                self.send_response(code)
                self.send_header("Content-Type", kind)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                if "messages" not in body:      # Hermes asking what kind of server this is
                    return self.reply(404, "application/json", "{}")
                with lock:
                    api.requests.append(body)
                    n = len(api.requests)
                    if die_at and n == die_at[0]:
                        with open(die_at[1], "w", encoding="utf-8") as f:
                            json.dump({"request": body, "left": api.left}, f)
                        os._exit(9)
                    sub = "SUBTASK-1" in json.dumps([m for m in body["messages"] if m["role"] == "user"])
                    script = api.sub if sub else api.left
                    limited = script and script[0].get("limited", 0) > 0
                    if limited:
                        script[0] = {**script[0], "limited": script[0]["limited"] - 1}
                if limited:
                    return self.reply(429, "application/json", json.dumps({"error": {
                        "code": "insufficient_quota", "message": "Your token-plan quota has been exhausted."}}))
                time.sleep(delay)
                users = " ".join(str(x.get("content")) for x in body["messages"] if x["role"] == "user")
                own = next((k for k in ("SUBTASK-A", "SUBTASK-B") if k in users), None)
                with lock:
                    if "mcp__tbb__finish" not in json.dumps(body.get("tools") or []) and not sub and not own:
                        m = {"content": "SUMMARY of the work so far."}
                    elif own:           # two subagents at the same time: each has its own two replies
                        done = any(x["role"] == "assistant" for x in body["messages"])
                        m = {"content": f"{own} done."} if done else {"tool_calls": [call("list_bookings", group=own[-1])]}
                    else:
                        m = script.pop(0) if script else {"content": "Nothing left to say."}
                calls = [{"index": i, "id": f"call_{n}_{i}", "type": "function", "function": {
                    "name": ("" if c in m.get("own", []) else "mcp__tbb__") + c["name"], "arguments": json.dumps(c["arguments"])}}
                    for i, c in enumerate(m.get("tool_calls", []) + m.get("own", []))]
                msg = {"role": "assistant", "content": m.get("content") or None, "reasoning_content": m.get("thinking")}
                if calls:
                    msg["tool_calls"] = calls
                stop = "tool_calls" if calls else "stop"
                base = {"id": f"c{n}", "created": 1, "model": body["model"]}
                if not body.get("stream"):
                    for c in calls:
                        c.pop("index")
                    return self.reply(200, "application/json", json.dumps(
                        {**base, "object": "chat.completion", "choices": [{"index": 0, "message": msg, "finish_reason": stop}], "usage": m.get("usage", USAGE)}))
                chunks = [{"choices": [{"index": 0, "delta": msg, "finish_reason": None}]},
                          {"choices": [{"index": 0, "delta": {}, "finish_reason": stop}]}, {"choices": [], "usage": m.get("usage", USAGE)}]
                self.reply(200, "text/event-stream", "".join(
                    "data: " + json.dumps({**base, "object": "chat.completion.chunk", **c}) + "\n\n" for c in chunks) + "data: [DONE]\n\n")

        self.httpd = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.httpd.daemon_threads = True
        self.port = self.httpd.server_address[1]
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()


LINUX = sys.platform.startswith("linux")
here = lambda url: url if LINUX else url.replace("127.0.0.1", "host.docker.internal")   # this computer, from a container


class HermesNoGate(HA.HermesHarness):
    """The real harness and image, on this computer's network instead of behind the gate, which lets through only
    https: the script's API is on this computer. The gate is checked by: harness_agent.py smoke hermes."""
    container_only = False
    folder = None

    def put(self, name, text, sandbox):
        path = os.path.join(self.folder, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(path, 0o666)

    def args(self, mcp_url, key, prompt_extra, session=None):
        if not session:
            for path, text in self.files(here(mcp_url), key, prompt_extra).items():
                with open(os.path.join(self.folder, os.path.basename(path)), "w", encoding="utf-8") as f:
                    f.write(text)
            for d, _, names in os.walk(self.folder):       # the agent in the container is another user
                for p in [d] + [os.path.join(d, n) for n in names]:
                    os.chmod(p, 0o777)
        return [HA._docker_exe(), "run", "--rm", "-i", *(["--network", "host"] if LINUX else []), "-e", "FAKE_KEY=k",
                "-v", f"{self.folder}:{self.home}", self.image, *super().args(mcp_url, key, prompt_extra, session)]


HA.HARNESSES["hermes-no-gate"] = HermesNoGate


def harness_run(messages, sub=(), max_steps=60, thinking=lambda s: 0, run_dir=None, delay=0, die_at=None):
    api = FakeAPI(messages, sub, delay, die_at)
    HermesNoGate.folder = tempfile.mkdtemp(prefix="tbb_hermes_")
    log = EpisodeLogger(run_dir)
    cfg = {"name": "hermes-test", "harness": "hermes-no-gate", "model": MODEL, "hermes_provider": "alibaba", "auth_env": "FAKE_KEY",
           "base_url": here(f"http://127.0.0.1:{api.port}/v1"), "context_length": 1000000, "max_tokens": 32768, "limit_waits": [3, 4],
           "tape_wait": float(os.environ.get("TBB_TAPE_WAIT", 20)), "image": IMAGE}
    try:
        result = HA.run_harness_episode(task, cfg, kb=kb, max_steps=max_steps, logger=log, agent_price=PRICE, local=True,
                                        thinking=thinking)
    finally:
        log.close()
        api.httpd.shutdown()
        shutil.rmtree(HermesNoGate.folder, ignore_errors=True)
    return result, api


turns_of = lambda r: [e for e in r["log"] if e["type"] == "agent_turn"]
pairs = lambda r: [(e["tool"], e["result"]) for e in r["events"]]
brief = lambda r: [(b["id"], b["group"], b["status"], b["price"]) for b in r["bookings"]]
reminders = lambda r: [e["text"] for e in r["log"] if e["type"] == "reminder"]

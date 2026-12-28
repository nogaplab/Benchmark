"""
Checks the Hermes harness of harness_agent.py (user, 2026-12-27) without a model: the real Hermes Agent runs in its
image (tbb-hermes, so Docker is needed: python src/harness_agent.py build hermes), and a small server here plays the
model's API with scripted replies. On demo_001 (manual_tasks/):
1. The messages of test_human_play.py give the same tool results, clock, reminder and bookings as run_episode with
   ScriptedLLM; each reply of the model is one step, with its text, thinking, calls, tokens and price.
2. Hermes's own shell runs and its result is logged; a call Hermes refuses is a step and does not reach the benchmark;
   a subagent's replies are logged as a subagent's, and its benchmark call runs.
3. The reminder goes on in the same session: the second run sends the whole conversation again.
4. finish next to another call is rejected.
5. max_steps ends the run, and Hermes makes no more than one model call after it.
6. What the model is sent: our prompt after Hermes's own, all the benchmark's tools, none of the tools switched off.
7. At the usage limit (429) the run waits and goes on, and the wait is not counted.
8. Every call is to the model chosen; the real harness refuses to run without its container.
Run: python src/tests/test_harness_hermes.py
"""

import json
import os
import shutil
import sys
import tempfile
import threading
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


class FakeAPI:
    """An OpenAI-compatible API that answers with the script, one message per request. A subagent's requests (its
    task text is in them) get the subagent's own script."""

    def __init__(self, messages, sub=()):
        self.left, self.sub, self.requests, self.agents = list(messages), list(sub), [], set()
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
                    api.agents.add(self.headers.get("User-Agent"))
                    n = len(api.requests)
                    sub = "SUBTASK-1" in json.dumps([m for m in body["messages"] if m["role"] == "user"])
                    script = api.sub if sub else api.left
                    limited = script and script[0].get("limited", 0) > 0
                    if limited:
                        script[0] = {**script[0], "limited": script[0]["limited"] - 1}
                if limited:
                    return self.reply(429, "application/json", json.dumps({"error": {
                        "code": "insufficient_quota", "message": "Your token-plan quota has been exhausted."}}))
                with lock:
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
                        {**base, "object": "chat.completion", "choices": [{"index": 0, "message": msg, "finish_reason": stop}], "usage": USAGE}))
                chunks = [{"choices": [{"index": 0, "delta": msg, "finish_reason": None}]},
                          {"choices": [{"index": 0, "delta": {}, "finish_reason": stop}]}, {"choices": [], "usage": USAGE}]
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


def harness_run(messages, sub=(), max_steps=60, thinking=lambda s: 0):
    api = FakeAPI(messages, sub)
    HermesNoGate.folder = tempfile.mkdtemp(prefix="tbb_hermes_")
    log = EpisodeLogger()
    cfg = {"name": "hermes-test", "harness": "hermes-no-gate", "model": MODEL, "hermes_provider": "alibaba", "auth_env": "FAKE_KEY",
           "base_url": here(f"http://127.0.0.1:{api.port}/v1"), "context_length": 1000000, "max_tokens": 32768, "limit_waits": [3, 4],
           "user_agent": "hermes-agent/1.0"}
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

it = iter(MESSAGES)
s = R.run_episode(task, ScriptedLLM(lambda m, t: next(it)), kb=kb)

script = MESSAGES[:1] + [SHELL, REFUSED] + MESSAGES[1:]
h, api = harness_run(script)
ok(h["end_reason"] == "finish" and not h["error"], f"the run ends with finish (got {h['end_reason']}, {h['error']})")
ok(pairs(h) == pairs(s), f"the same tool results in the same order ({len(pairs(h))} and {len(pairs(s))} calls)")
ok(h["clock"] == s["clock"], f"the same clock ({h['clock']['end']} and {s['clock']['end']})")
ok(brief(h) == brief(s), f"the same bookings ({len(brief(h))})")
ok(reminders(h) == reminders(s) and len(reminders(h)) == 1, "the same reminder after the message with no tool call")
t = turns_of(h)
ok(len(t) == len(script) and not any(x.get("unmatched") for x in t), f"every message is one step, no call ran on its own ({len(t)} of {len(script)})")
ok([len(x["tool_calls"]) for x in t] == [len(m.get("tool_calls", [])) for m in script], "each step has the calls of its message")
ok(t[0]["content"] == "Starting with the flights." and t[0]["reasoning"] == "Flights first.", "the text and the thinking are saved")
hc = [e for e in h["log"] if e["type"] == "harness_call"]
ok(any(e["name"] == "terminal" and "shell-works" in e["result"] for e in hc), "Hermes's own shell runs, and its result is logged")
ok(any(e["name"] == "hermes_rejected_call" for e in hc), "a call Hermes refuses is logged and does not reach the benchmark")
a = h["log"][-1]["meter"]["agent"]
n = len(script)
ok((a["input"], a["output"], a["cached"], a["reasoning"], a["calls"]) == (1000 * n, 100 * n, 400 * n, 30 * n, n) and not a["unpriced_calls"],
   f"the tokens of every message are counted ({a['input']} in, {a['output']} out, {a['calls']} calls)")
ok(abs(h["metrics"]["cost_usd"]["agent"] - n * STEP_COST) < 1e-9, f"and priced (${h['metrics']['cost_usd']['agent']:.6f})")

req = api.requests
ok(api.agents == {"hermes-agent/1.0"}, f"every model call names the tool as user_agent says ({api.agents})")
system = req[0]["messages"][0]["content"]
system = system if isinstance(system, str) else json.dumps(system)
prompt = R.system_prompt_for(task).strip()
ok(prompt in system and system.index(prompt) > 200, "our prompt is there, after Hermes's own")
ok(req[0]["messages"][-1]["content"] == R.opening_message(task), "the opening message is the first prompt, unchanged")
names = {x["function"]["name"] for x in req[0]["tools"]}
bench = {f"mcp__tbb__{x['function']['name']}" for x in R.tools_for(task)}
ok(bench <= names, f"all {len(bench)} benchmark tools are shown to the model")
def free_objects(node):
    if isinstance(node, dict):
        yield from [node] if node.get("type") == "object" and node.get("properties") == {} else []
        node = list(node.values())
    for x in node if isinstance(node, list) else []:
        yield from free_objects(x)


plan = next(x["function"]["parameters"] for x in req[0]["tools"] if x["function"]["name"] == "mcp__tbb__plan_trip")
free = list(free_objects(plan))
ok(free and all(x.get("additionalProperties") is True for x in free), f"the rows of plan_trip take any field ({len(free)} kinds of row)")
print("     Hermes's own tools:", ", ".join(sorted(names - bench)))
ok(names - bench == {"terminal", "process", "read_file", "write_file", "patch", "search_files", "execute_code", "todo", "delegate_task"},
   "and of its own only the shell, files, code, to-do list and subagents")
after = next(r for r in req if any(reminders(h)[0] in str(m.get("content")) for m in r["messages"]))
ok(any("Starting with the flights." in str(m.get("content")) for m in after["messages"]), "after the reminder the same session goes on")
ok({r["model"] for r in req} == {MODEL}, f"every call is to the model chosen ({len(req)} calls for {n} steps)")

h, _ = harness_run([{"tool_calls": [call("finish")], "own": SHELL["own"]}, {"tool_calls": [call("finish")]}])
outs = [(e["tool"], e["outcome"]) for e in h["events"]]
ok(outs == [("finish", "invalid"), ("finish", "finished")], f"finish next to a harness tool is rejected, then accepted alone ({outs})")

h, api = harness_run(MESSAGES, max_steps=3)
ok(h["end_reason"] == "max_steps" and h["agent_steps"] == 3 and len(api.requests) <= 4,
   f"max_steps stops Hermes ({h['end_reason']}, {h['agent_steps']} steps, {len(api.requests)} model calls)")

h, api = harness_run([{"own": [call("delegate_task", goal="SUBTASK-1: list the bookings of group A")]}, {"tool_calls": [call("finish")]}],
                     sub=[{"tool_calls": [call("list_bookings", group="A")]}, {"content": "Subagent done."}])
t = turns_of(h)
ok(h["end_reason"] == "finish" and [e["tool"] for e in h["events"]] == ["list_bookings", "finish"], "a subagent's benchmark call runs")
ok([bool(x["parent_tool_use_id"]) for x in t] == [False, True, True, False] and t[2]["content"] == "Subagent done.",
   f"a subagent's messages are logged as its own ({[bool(x['parent_tool_use_id']) for x in t]})")

times = []
h, api = harness_run([{"tool_calls": [call("list_bookings", group="A")]}, {"limited": 2, "tool_calls": [call("list_bookings", group="B")]},
                      {"tool_calls": [call("finish")]}], thinking=lambda s: times.append(s) or 0)
w = [e["seconds"] for e in h["log"] if e["type"] == "harness_waiting"]
ok(h["end_reason"] == "finish" and h["agent_steps"] == 3 and not h["error"] and len(w) == 2,
   f"at the usage limit Hermes waits, tries again and goes on with the same task ({h['end_reason']}, waited {w} s)")
ok(sum(w) >= 7 and times[1] < 3, f"the wait is not the agent's time ({times[1]:.1f} s counted)")

try:
    HA.run_harness_episode(task, {"name": "hermes", "harness": "hermes", "model": "x"}, kb=kb, local=True)
    refused = False
except SystemExit:
    refused = True
ok(refused, "the real harness refuses to run without its container")

print("all ok" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)

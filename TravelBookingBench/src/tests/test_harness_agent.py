"""
Checks harness_agent.py (a whole harness as the agent, user 2026-12-03) without Docker and without a model: a fake
command line (fake_harness_cli.py) writes Claude Code's stream-json and calls the MCP server as Claude Code does.
On demo_001 (manual_tasks/), the task built for playing a task through the agent's code path:
1. The messages of test_human_play.py, played through the harness and through run_episode with ScriptedLLM, give
   the same tool results, in the same order, with the same times (thinking counted as 0 s in both), the same
   reminder, and the same bookings. The harness run adds a message with only a harness tool (logged, not a
   benchmark call), a subagent's message (no stream events) and a call sent without its tool-use id.
2. The reminder after a message with no tool call is the prompt of the resumed run.
3. finish sent in a message together with a harness tool call is rejected, as with other calls.
4. max_steps stops the harness.
5. The MCP server refuses a request without the key.
Run: python src/tests/test_harness_agent.py
"""

import json
import os
import sys
import tempfile
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import harness_agent as HA
import run_episode as R
from episode_log import EpisodeLogger
from knowledge_base import KnowledgeBase
from llm import ScriptedLLM
from mcp_http import ToolServer

TASK = os.path.join(os.path.dirname(HERE), "manual_tasks", "demo_001", "demo_001.json")
FAKE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fake_harness_cli.py")
with open(TASK, encoding="utf-8") as f:
    task = json.load(f)
kb = KnowledgeBase()
fails = 0


def ok(cond, what):
    global fails
    print(("ok   " if cond else "FAIL ") + what)
    fails += not cond


def call(name, **a):
    return {"name": name, "arguments": a}


AB = [{"name": "Mina", "seat": "window"}, {"name": "Jun", "seat": "aisle"}]
LA = [{"name": "Leo"}, {"name": "Ana"}]
# the messages of test_human_play.py
MESSAGES = [
    {"content": "Starting with the flights.", "tool_calls": [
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
    {"tool_calls": [call("finish")]},
]
TODO = {"name": "TodoWrite", "input": {"todos": [{"content": "book group B's hotel", "status": "pending"}]}}
SUB = call("list_bookings", group="B")
NO_META = call("list_room_types", hotel_id="H-KIX-21")
# the harness's messages: the same, plus a message with only a harness tool, a subagent's and one without ids
HARNESS_MESSAGES = MESSAGES[:1] + [{"own": [TODO]}] + MESSAGES[1:6] + [
    {"parent": "toolu_task_1", "tool_calls": [SUB]},
    {"tool_calls": [NO_META], "no_meta": True},
] + MESSAGES[6:]
SCRIPTED_MESSAGES = MESSAGES[:6] + [{"tool_calls": [SUB]}, {"tool_calls": [NO_META]}] + MESSAGES[6:]


class FakeHarness(HA.ClaudeCodeHarness):
    name = "fake"
    state_file = None

    def args(self, mcp_url, key, prompt_extra, session=None):
        return [sys.executable, FAKE, mcp_url, key, self.state_file]

    def local_env(self):
        return dict(os.environ)

    def version(self):
        return "fake"


HA.HARNESSES["fake"] = FakeHarness
CFG = {"name": "fake-harness", "harness": "fake", "model": "fake-model"}


def harness_run(messages, max_steps=60, run_dir=None):
    fd, FakeHarness.state_file = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"messages": messages, "pos": 0, "prompts": []}, f)
    log = EpisodeLogger(run_dir)
    result = HA.run_harness_episode(task, CFG, kb=kb, max_steps=max_steps, logger=log, local=True, thinking=lambda s: 0)
    log.close()
    with open(FakeHarness.state_file, encoding="utf-8") as f:
        state = json.load(f)
    os.remove(FakeHarness.state_file)
    return result, state


def scripted_run(messages):
    it = iter(messages)
    return R.run_episode(task, ScriptedLLM(lambda m, t: next(it)), kb=kb)


# 1 and 2: the same results as the model's code path
run_dir = tempfile.mkdtemp(prefix="tbb_harness_test_")
h, state = harness_run(HARNESS_MESSAGES, run_dir=run_dir)
s = scripted_run(SCRIPTED_MESSAGES)
ok(h["end_reason"] == "finish" and not h["error"], f"the harness run ends with finish (got {h['end_reason']}, {h['error']})")
pairs = lambda r: [(e["tool"], e["result"]) for e in r["events"]]
ok(pairs(h) == pairs(s), f"the same tool results in the same order ({len(pairs(h))} and {len(pairs(s))} calls)")
if pairs(h) != pairs(s):
    for a, b in zip(pairs(h), pairs(s)):
        if a != b:
            print("   harness:", a[0], a[1][:300].replace("\n", " | "))
            print("   scripted:", b[0], b[1][:300].replace("\n", " | "))
            break
ok(h["clock"] == s["clock"], f"the same clock ({h['clock']['end']} and {s['clock']['end']})")
brief = lambda r: [(b["id"], b["group"], b["status"], b["price"]) for b in r["bookings"]]
ok(brief(h) == brief(s), f"the same bookings ({len(brief(h))})")
reminders = lambda r: [e["text"] for e in r["log"] if e["type"] == "reminder"]
ok(reminders(h) == reminders(s) and len(reminders(h)) == 1, "the same reminder after the message with no tool call")
ok(len(state["prompts"]) == 2 and state["prompts"][1] == reminders(h)[0],
   "the reminder is the prompt of the resumed run, the opening message the first")
ok(state["prompts"][0] == R.opening_message(task), "the first prompt is the opening message")
turns = [e for e in h["log"] if e["type"] == "agent_turn"]
ok(len(turns) == len(HARNESS_MESSAGES), f"every message is a step ({len(turns)})")
own = [t for t in turns if t.get("harness_calls")]
ok(len(own) == 1 and own[0]["harness_calls"][0]["name"] == "TodoWrite" and "clock" not in own[0],
   "the message with only a harness tool is logged, with no clock of its own")
hc = [e for e in h["log"] if e["type"] == "harness_call"]
ok(len(hc) == 1 and hc[0]["name"] == "TodoWrite" and "fake output" in hc[0]["result"], "the harness tool's result is logged")
sub = [t for t in turns if t.get("parent_tool_use_id")]
ok(len(sub) == 1 and sub[0]["tool_calls"][0]["name"] == "list_bookings", "the subagent's message is a step with its call")
ok(not any(t.get("unmatched") for t in turns), "every call was matched to its message, also the one without an id")
ok(h["metrics"]["agent_turns"]["harness_calls_only"] == 1 and h["metrics"]["agent_turns"]["text_only"] == 1,
   "the summary counts the harness-only message apart from the text-only one")
ok(h["metrics"]["cost_usd"]["complete"] and abs(h["metrics"]["cost_usd"]["agent"] - 0.02) < 1e-9,
   f"with no price, the cost is the CLI's own total of its two runs (${h['metrics']['cost_usd']['agent']})")
ok(os.path.exists(os.path.join(run_dir, "harness_stream.jsonl")) and os.path.exists(os.path.join(run_dir, "log.md")),
   "the run folder has the CLI's stream and the readable log")

# 3: finish with a harness tool in the same message is rejected
h, _ = harness_run([{"tool_calls": [call("finish")], "own": [TODO]}, {"tool_calls": [call("finish")]}])
outs = [(e["tool"], e["outcome"]) for e in h["events"]]
ok(outs == [("finish", "invalid"), ("finish", "finished")] and h["end_reason"] == "finish",
   f"finish next to a harness tool call is rejected, then accepted alone ({outs})")

# 4: max_steps
h, state = harness_run(MESSAGES, max_steps=3)
ok(h["end_reason"] == "max_steps" and h["agent_steps"] == 3, f"max_steps stops the harness ({h['end_reason']}, {h['agent_steps']})")

# 5: the key
srv = ToolServer(R.tools_for(task), lambda n, a, m: ("x", False), "secret").start()
req = urllib.request.Request(f"http://127.0.0.1:{srv.port}/mcp", b'{"jsonrpc":"2.0","id":1,"method":"tools/list"}',
                             {"Content-Type": "application/json", "Authorization": "Bearer wrong"})
try:
    urllib.request.urlopen(req, timeout=10)
    refused = False
except urllib.error.HTTPError as e:
    refused = e.code == 401
req.headers["Authorization"] = "Bearer secret"
listed = json.loads(urllib.request.urlopen(req, timeout=10).read())["result"]["tools"]
srv.stop()
ok(refused, "a request with the wrong key is refused")
ok([t["name"] for t in listed] == [t["function"]["name"] for t in R.tools_for(task)], "tools/list gives the benchmark's tools")

print("all ok" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)

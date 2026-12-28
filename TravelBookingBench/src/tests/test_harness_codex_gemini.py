"""
Checks the Codex and Gemini harnesses of harness_agent.py (user, 2026-12-13) without Docker and without a model: a
fake command line (fake_segment_cli.py) writes each CLI's events and calls the MCP server with no ids, as they do.
On demo_001 (manual_tasks/), for each of the two:
1. The messages of test_human_play.py give the same tool results, clock, reminder and bookings as run_episode with
   ScriptedLLM; the calls of one message run as one message (matched by tool and arguments, none on its own).
2. A message with only one of the harness's own tools is logged with its result; thinking (Codex) is saved.
3. finish next to another call is rejected.
4. The tokens come with each run's total and are priced then.
5. A call sent with other arguments than the stream shows still runs once.
6. Without a container the real harnesses refuse to run.
Run: python src/tests/test_harness_codex_gemini.py
"""

import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import harness_agent as HA
import run_episode as R
from episode_log import EpisodeLogger
from knowledge_base import KnowledgeBase
from llm import ScriptedLLM

HA.SIBLING_WAIT, HA.STREAM_WAIT = 0.15, 0.6
TASK = os.path.join(os.path.dirname(HERE), "manual_tasks", "demo_001", "demo_001.json")
FAKE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fake_segment_cli.py")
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
    {"tool_calls": [call("list_bookings", group="B")]},        # the same call again: a new message, not the old result
    {"tool_calls": [call("finish")]},
]
SHELL = {"name": "shell", "input": {"command": "ls"}}
HARNESS_MESSAGES = MESSAGES[:1] + [{"own": [SHELL]}] + MESSAGES[1:]
PRICE = {"input": 2.0, "output": 10.0, "cached_input": 0.5}
RUN_COST = (600 * 2.0 + 400 * 0.5 + 100 * 10.0) / 1e6


def fake(base, kind):
    class Fake(base):
        name = "fake-" + kind
        container_only = False
        state_file = None

        def args(self, mcp_url, key, prompt_extra, session=None):
            return [sys.executable, FAKE, mcp_url, key, self.state_file, kind, session or ""]
    HA.HARNESSES[Fake.name] = Fake
    return Fake


def harness_run(cls, messages, max_steps=60, thinking=lambda s: 0):
    fd, cls.state_file = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"messages": messages, "pos": 0, "prompts": []}, f)
    log = EpisodeLogger()
    result = HA.run_harness_episode(task, {"name": cls.name, "harness": cls.name, "model": "fake-model", "limit_wait_seconds": 1}, kb=kb,
                                    max_steps=max_steps, logger=log, agent_price=PRICE, local=True, thinking=thinking)
    log.close()
    with open(cls.state_file, encoding="utf-8") as f:
        state = json.load(f)
    os.remove(cls.state_file)
    return result, state


it = iter(MESSAGES)
s = R.run_episode(task, ScriptedLLM(lambda m, t: next(it)), kb=kb)
pairs = lambda r: [(e["tool"], e["result"]) for e in r["events"]]
brief = lambda r: [(b["id"], b["group"], b["status"], b["price"]) for b in r["bookings"]]
reminders = lambda r: [e["text"] for e in r["log"] if e["type"] == "reminder"]

for base, kind in ((HA.CodexHarness, "codex"), (HA.GeminiHarness, "gemini")):
    print(f"--- {kind}")
    cls = fake(base, kind)
    h, state = harness_run(cls, HARNESS_MESSAGES)
    ok(h["end_reason"] == "finish" and not h["error"], f"the run ends with finish (got {h['end_reason']}, {h['error']})")
    ok(pairs(h) == pairs(s), f"the same tool results in the same order ({len(pairs(h))} and {len(pairs(s))} calls)")
    if pairs(h) != pairs(s):
        for a, b in zip(pairs(h), pairs(s)):
            if a != b:
                print("   harness:", a[0], a[1][:300].replace("\n", " | "))
                print("   scripted:", b[0], b[1][:300].replace("\n", " | "))
                break
    ok(h["clock"] == s["clock"], f"the same clock ({h['clock']['end']} and {s['clock']['end']})")
    ok(brief(h) == brief(s), f"the same bookings ({len(brief(h))})")
    ok(reminders(h) == reminders(s) and len(reminders(h)) == 1, "the same reminder after the message with no tool call")
    ok(len(state["prompts"]) == 2 and state["prompts"][0] == R.opening_message(task) and state["prompts"][1] == reminders(h)[0],
       "the opening message is the first prompt, the reminder the prompt of the resumed run")
    turns = [e for e in h["log"] if e["type"] == "agent_turn"]
    ok(len(turns) == len(HARNESS_MESSAGES) and not any(t.get("unmatched") for t in turns),
       f"every message is one step, no call ran on its own ({len(turns)} steps)")
    ok([len(t["tool_calls"]) for t in turns] == [len(m.get("tool_calls", [])) for m in HARNESS_MESSAGES],
       "each step has the calls of its message")
    ok(turns[0]["content"] == "Starting with the flights." and turns[2]["content"] == "Thinking aloud, no tool.",
       "the model's text is saved whole")
    if kind == "codex":
        ok(turns[0]["reasoning"] == "Flights first.", "Codex's reasoning is saved")
    hc = [e for e in h["log"] if e["type"] == "harness_call"]
    ok(len(hc) == 1 and "fake output" in hc[0]["result"] and turns[1]["harness_calls"] and "clock" not in turns[1],
       "the message with only a harness tool is logged with its result, with no clock of its own")
    a = h["metrics"]
    t = h["log"][-1]["meter"]["agent"]
    ok(t["input"] == 2000 and t["output"] == 200 and t["cached"] == 800 and t["untokened_calls"] == 0,
       f"the tokens of the two runs are counted ({t['input']} in, {t['output']} out)")
    ok(a["cost_usd"]["complete"] and abs(a["cost_usd"]["agent"] - 2 * RUN_COST) < 1e-9,
       f"and priced when each run ends (${a['cost_usd']['agent']:.6f})")

    h, _ = harness_run(cls, [{"tool_calls": [call("finish")], "own": [SHELL]}, {"tool_calls": [call("finish")]}])
    outs = [(e["tool"], e["outcome"]) for e in h["events"]]
    ok(outs == [("finish", "invalid"), ("finish", "finished")], f"finish next to a harness tool is rejected, then accepted alone ({outs})")

    h, _ = harness_run(cls, [dict(MESSAGES[0], changed=True), {"tool_calls": [call("finish")]}])
    outs = [e["tool"] for e in h["events"]]
    ok(outs == ["search_flights", "search_hotels", "finish"] and h["end_reason"] == "finish",
       f"calls sent with other arguments than the stream showed run once each ({outs})")

    h, _ = harness_run(cls, MESSAGES, max_steps=3)
    ok(h["end_reason"] == "max_steps" and h["agent_steps"] == 3, f"max_steps stops the harness ({h['end_reason']}, {h['agent_steps']})")

# A completed booking, an interrupted block, another failed retry and a final finish.
cls = fake(HA.ChatGPTCodex, "codex")
book, finish = MESSAGES[2], MESSAGES[-1]
baseline, _ = harness_run(cls, [book, finish])
durations = []
limited, state = harness_run(cls, [book, {"content": "partial", "failure": "usage limit"},
                                   dict(book, thinking="partial", failure="rate limit"), finish],
                             max_steps=2, thinking=lambda s: durations.append(s) or 0)
waits = [e for e in limited["log"] if e["type"] == "harness_waiting"]
ok(state["sessions"] == [None, "thread-1", "thread-1"] and
   state["prompts"] == [R.opening_message(task), "Continue.", "Continue."], "same thread, neutral resumes")
ok([e["seconds"] for e in waits] == [1, 1] and [e["step"] for e in waits] == [1, 1] and
   [e["total_wait_seconds"] for e in waits] == [0, 1], "both waits logged at the booking step")
ok(limited["end_reason"] == "finish" and limited["agent_steps"] == 2 and not reminders(limited),
   "failed fragments use no steps and trigger no reminders")
ok(len(brief(limited)) == 1 and brief(limited) == brief(baseline) and pairs(limited) == pairs(baseline),
   "one booking, no duplicate call or lost result")
ok(limited["clock"] == baseline["clock"] and len(durations) == 2 and
   durations[-1] < 1, "thinking excludes both waits")
early, state = harness_run(cls, [{"before_thread": True}, finish])
ok(early["end_reason"] == "finish" and state["sessions"] == [None, None] and
   state["prompts"] == [R.opening_message(task)] * 2, "retry original opening before thread.started")
failed, state = harness_run(cls, [{"failure": "invalid model"}])
ok(failed["end_reason"] == "error" and "invalid model" in failed["error"] and state["runs"] == 1,
   "ordinary Codex error still ends the episode")

for name in ("codex", "gemini"):
    try:
        HA.run_harness_episode(task, {"name": name, "harness": name, "model": "x"}, kb=kb, local=True)
        refused = False
    except SystemExit:
        refused = True
    ok(refused, f"{name} refuses to run without a container")

print("all ok" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)

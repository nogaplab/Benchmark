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
import sys

from hermes_fake import (HA, MESSAGES, MODEL, R, REFUSED, SHELL, STEP_COST, ScriptedLLM, brief, call, harness_run, kb, ok, pairs,
                         reminders, task, turns_of)
import hermes_fake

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

print("all ok" if not hermes_fake.fails else f"{hermes_fake.fails} FAILED")
sys.exit(1 if hermes_fake.fails else 0)

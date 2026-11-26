"""
Test of the episode loop (run_episode.py + agent.py + travellers.py) and its log (episode_log.py,
llm_costs.py) with a scripted agent, so it runs without an API. The travellers are scripted anyway
(no user model since 2026-11-19). The scripted agent reports made-up token counts, priced with a
made-up price, to test the cost accounting.
Run: python src/tests/test_episode.py   (add --keep to keep the run folder and print its path)
"""

import json
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")

from knowledge_base import KnowledgeBase
from episode_log import EpisodeLogger, read_events, render_markdown
from llm import ScriptedLLM
from run_episode import run_episode
from travellers import Travellers, match_requirement

kb = KnowledgeBase()
flight = min(kb.routes[("Prague", "Lisbon")], key=lambda f: f["departure_time"])


def user(name, *constraints, chats=True):
    out = {"name": name, "role": "traveller", "chats": chats, "constraints": []}
    for i, (f, o, v, k, w, ir) in enumerate(constraints):
        c = {"id": f"{name}-{i + 1}", "field": f, "operator": o, "value": v, "kind": k, "reveal": "opening", "wording": w}
        if ir:
            c["in_return"] = ir
        out["constraints"].append(c)
    return out


CAP = {"field": "budget", "operator": "at most", "value": 480, "type": "cap", "wording": "I can spend at most $480 myself."}
task = {
    "task_id": "test_episode",
    "groups": [
        {"group_id": "A", "request": "Two friends from Prague to Lisbon, 3 days, 1-7 June 2027.",
         "date_windows": [["2027-06-01", "2027-06-07"]],
         "users": [user("Jana", ("seat", "window", "window", "negotiable", "I need a window seat.", CAP),
                        ("hotel stars", "at least", 4, "hard", "I need a hotel with at least 4 stars.", None)),
                   user("Petr", ("budget", "at most", 600, "hard", "I can spend at most $600 myself.", None))],
         "opening_messages": [{"user": "Jana", "text": "Hi! We'd like to go to Lisbon in early June. I need a window seat. "
                                                       "I need a hotel with at least 4 stars."},
                              {"user": "Petr", "text": "I can spend at most $600 myself."}]},
        {"group_id": "B", "request": "A parent and child.", "users": [user("Noa"), user("Ema", chats=False)], "opening_messages": []},
        {"group_id": "C", "request": "Two colleagues.", "users": [user("Lena"), user("Omar")], "opening_messages": []},
    ],
    "hidden": {"price_change_rate": 0.0},
}

# --- matching a quoted requirement to the traveller's own
jana = task["groups"][0]["users"][0]["constraints"]
assert match_requirement("I need a window seat.", jana)["id"] == "Jana-1"
assert match_requirement("the window seat", jana)["id"] == "Jana-1"            # most of its words
assert match_requirement("Hotel with at least 4 stars", jana)["id"] == "Jana-2"
assert match_requirement("a car in Lisbon", jana) is None
assert match_requirement("Hi! We'd like to go to Lisbon. I need a window seat. I need a hotel with at least 4 stars.", jana) is None  # two at once

# --- scripted agent
script = [
    {"content": "thinking out loud", "reasoning": "I should ask Jana about the seat."},     # text outside tool calls: reaches nobody
    {"tool_calls": [{"name": "ask_to_give_up", "arguments": {"group": "A", "traveller": "Jana", "requirement": "I need a window seat."}}]},
    {"tool_calls": [{"name": "ask_to_give_up", "arguments": {"group": "A", "traveller": "Jana", "requirement": "at least 4 stars hotel"}},
                    {"name": "ask_to_give_up", "arguments": {"group": "A", "traveller": "Petr", "requirement": "a car in Lisbon"}}]},
    {"tool_calls": [{"name": "search_flights", "arguments": {"origin": "Prague", "destination": "Lisbon", "date": "2027-06-02", "top_k": 1}},
                    {"name": "book_flight", "arguments": {"group": "A", "flight_number": flight["flight_number"], "date": "2027-06-02",
                                                          "passengers": [{"name": "Jana"}, {"name": "Petr"}]}}]},
    {"tool_calls": [{"name": "ask_to_give_up", "arguments": {"group": "A", "traveller": "jana", "requirement": "window seat"}},
                    {"name": "ask_to_give_up", "arguments": {"group": "D", "traveller": "Jana", "requirement": "x"}},
                    {"name": "ask_to_give_up", "arguments": {"group": "B", "traveller": "Ema", "requirement": "x"}}]},
    {"tool_calls": [{"name": "finish", "arguments": {}}]},
]
agent_inputs = []


def agent_policy(messages, tools):
    agent_inputs.append(json.loads(json.dumps(messages)))
    n = len(agent_inputs)
    usage = {"prompt_tokens": 1000 * n, "completion_tokens": 50, "prompt_tokens_details": {"cached_tokens": 500},
             "completion_tokens_details": {"reasoning_tokens": 10}}
    return dict(script[n - 1], usage=usage)


run_dir = tempfile.mkdtemp(prefix="tbb_run_")
log = EpisodeLogger(run_dir)
result = run_episode(task, ScriptedLLM(agent_policy, model="scripted-agent"), kb=kb, logger=log,
                     agent_price={"input": 2.0, "output": 10.0, "cached_input": 0.5})
log.close()
with open(os.path.join(run_dir, "log.md"), encoding="utf-8") as f:
    md = f.read()
print(md)

assert result["end_reason"] == "finish", result["end_reason"]
assert len(result["booked_plan"]["A"]) == 1
# the opening message has every traveller's statement; the second input has the reminder about text outside tools
assert 'Jana: "Hi! We\'d like to go to Lisbon in early June. I need a window seat.' in agent_inputs[0][1]["content"]
assert 'Petr: "I can spend at most $600 myself."' in agent_inputs[0][1]["content"]
assert "reaches nobody" in agent_inputs[1][-1]["content"]
# the give-up requests: a negotiable one agreed, with the demand in return; a hard one refused; no match; asked again
reqs = result["give_up_requests"]
assert [(r["traveller"], r["matched"], r["outcome"]) for r in reqs] == [
    ("Jana", "Jana-1", "agreed"), ("Jana", "Jana-2", "refused"), ("Petr", None, "no_match"), ("jana", "Jana-1", "already_agreed")], reqs
assert result["agreements"]["A"] == [{"user": "Jana", "constraint_id": "Jana-1", "step": 2, "in_return": CAP}], result["agreements"]
assert result["agreements"]["B"] == [] and result["agreements"]["C"] == []
answers = [m["content"] for m in agent_inputs[2] if m["role"] == "tool"]
assert answers[-1] == 'Jana answers: "OK, I can give that up, but in return: I can spend at most $480 myself."', answers
seen = json.dumps(agent_inputs[-1])
assert "Unknown group" in seen and "is a child" in seen and "already agreed" in seen

# --- the log
assert result["error"] is None, result["error"]
assert sorted(os.listdir(run_dir)) == ["events.jsonl", "log.md", "timeline.csv"], os.listdir(run_dir)
m = result["metrics"]
assert m["agent_steps"] == 6 and m["tool_calls"]["total"] == 9, (m["agent_steps"], m["tool_calls"]["total"])
assert m["tool_calls"]["by_outcome"] == {"agreed": 1, "refused": 1, "no_match": 1, "ok": 1, "booked": 1, "already_agreed": 1,
                                         "invalid": 2, "finished": 1}, m["tool_calls"]["by_outcome"]
assert m["agent_turns"]["text_only"] == 1 and m["agent_turns"]["with_thinking"] == 1
assert m["give_ups"]["A"]["requests"] == 4 and m["give_ups"]["A"]["agreed"] == 1 and m["give_ups"]["A"]["refused"] == 1
assert [a["constraint_id"] for a in m["give_ups"]["A"]["agreements"]] == ["Jana-1"]
assert m["bookings"]["made"] == 1 and m["first_step"] == {"give_up_request": 2, "search": 4, "booking": 4, "finish": 6}, m["first_step"]
# agent: call n has 1000n tokens in (500 cached) and 50 out, at $2 / $0.5 cached / $10 per million
assert abs(m["cost_usd"]["agent"] - sum(2000 * n - 250 for n in range(1, 7)) / 1e6) < 1e-9, m["cost_usd"]
assert m["cost_usd"]["total"] == m["cost_usd"]["agent"] and m["cost_usd"]["complete"]
assert m["llm"]["agent"]["input"] == 21000 and m["llm"]["agent"]["reasoning"] == 60 and "users" not in m["llm"]
assert m["spent"]["A"]["total"] == round(result["booked_plan"]["A"][0]["price"], 2)
for text in ("I should ask Jana about the seat.", "thinking out loud", "`ask_to_give_up`** group A, Jana", "matched **Jana-1** (negotiable)",
             "**AGREED**", "**REFUSED**", "**NO_MATCH**", "**BOOKED**", "Jana gave up Jana-1 (step 2)", "Bookings at the end",
             "### Give-up requests"):
    assert text in md, text
assert md.count("_Booked so far:_") == 1
with open(os.path.join(run_dir, "timeline.csv"), encoding="utf-8") as f:
    rows = f.read().splitlines()
assert len(rows) == 7 and rows[0].startswith("step,elapsed_s,cost_agent"), rows[0]
# the readable log can be rebuilt from events.jsonl alone
assert render_markdown(read_events(os.path.join(run_dir, "events.jsonl"))) == md
if "--keep" in sys.argv:
    print("run folder:", run_dir)
else:
    shutil.rmtree(run_dir)

# --- the cost stop: after step 2 the agent has cost $0.00175 + $0.00375 = $0.0055
agent_inputs.clear()
r = run_episode(task, ScriptedLLM(agent_policy), kb=kb, max_cost=0.005, agent_price={"input": 2.0, "output": 10.0, "cached_input": 0.5})
assert r["end_reason"] == "max_cost" and r["agent_steps"] == 2, (r["end_reason"], r["agent_steps"])

# --- finish must be the only tool call of its message (user 2026-11-17): sent with others it is rejected
#     and the other calls still run; the next finish, alone, ends the episode
fin_script = [
    {"tool_calls": [{"name": "ask_to_give_up", "arguments": {"group": "A", "traveller": "Jana", "requirement": "I need a window seat."}},
                    {"name": "finish", "arguments": {}}]},
    {"tool_calls": [{"name": "finish", "arguments": {}}]},
]
fin_inputs = []


def fin_policy(messages, tools):
    fin_inputs.append(json.loads(json.dumps(messages)))
    return fin_script[len(fin_inputs) - 1]


r = run_episode(task, ScriptedLLM(fin_policy), kb=kb)
assert r["end_reason"] == "finish" and r["agent_steps"] == 2, (r["end_reason"], r["agent_steps"])
assert [(e["tool"], e["outcome"]) for e in r["events"]] == [("finish", "invalid"), ("finish", "finished")], r["events"]
assert r["agreements"]["A"][0]["constraint_id"] == "Jana-1"
seen = json.dumps(fin_inputs[1])
assert "finish was rejected" in seen and "Jana answers" in seen   # the agent saw the rejection and the answer

# --- a model error mid-episode is recorded, and the log is still written
def failing_policy(messages, tools):
    if len(agent_inputs) == 2:
        raise RuntimeError("API down")
    return agent_policy(messages, tools)


agent_inputs.clear()
err_dir = tempfile.mkdtemp(prefix="tbb_run_")
err_log = EpisodeLogger(err_dir)
r = run_episode(task, ScriptedLLM(failing_policy), kb=kb, logger=err_log)
err_log.close()
assert r["end_reason"] == "error" and r["error"] == "RuntimeError: API down" and r["agent_steps"] == 2, (r["end_reason"], r["error"])
with open(os.path.join(err_dir, "log.md"), encoding="utf-8") as f:
    err_md = f.read()
assert "## Error" in err_md and "API down" in err_md and "**error** after 2 agent steps" in err_md, err_md[:600]
shutil.rmtree(err_dir)

# --- a budget given up: the traveller names the old cap and the new one
t = Travellers({"groups": [{"group_id": "A", "users": [user("Ana", ("budget", "at most", 500, "negotiable", "I can spend at most $500 myself.",
                                                                    {"field": "budget", "operator": "at most", "value": 600, "type": "higher cap",
                                                                     "wording": "I can spend at most $600 myself."}))]}]})
text, outcome, _ = t.ask({"group": "A", "traveller": "Ana", "requirement": "I can spend at most $500 myself."})
assert outcome == "agreed" and text == 'Ana answers: "OK, I can go over $500, but no further: I can spend at most $600 myself."', text
print("\nAll checks passed.")

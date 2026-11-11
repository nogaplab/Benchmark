"""
Test of the episode loop (run_episode.py + agent.py + group_chat.py) and its log (episode_log.py,
llm_costs.py) with scripted stand-ins for the agent and the users, so it runs without an API.
The scripted agent reports made-up token counts, priced with a made-up price, to test the cost
accounting; the scripted users report none, to test calls without a price.
Run: python tests/test_episode.py   (add --keep to keep the run folder and print its path)
"""

import json
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.stdout.reconfigure(encoding="utf-8")

from group_chat import build_user_messages
from knowledge_base import KnowledgeBase
from episode_log import EpisodeLogger, read_events, render_markdown
from llm import ScriptedLLM
from run_episode import run_episode

kb = KnowledgeBase()
flight = min(kb.routes[("Prague", "Lisbon")], key=lambda f: f["departure_time"])


def user(name, *constraints):
    return {"name": name, "role": "traveller", "constraints": [
        {"id": f"{name}-{i + 1}", "field": f, "operator": o, "value": v, "kind": k, "reveal": r, "wording": w}
        for i, (f, o, v, k, r, w) in enumerate(constraints)]}


task = {
    "task_id": "test_episode",
    "groups": [
        {"group_id": "A", "request": "Three friends from Prague to Lisbon, 3 days, 1-7 June 2027.",
         "date_windows": [["2027-06-01", "2027-06-07"]],
         "users": [user("Jana", ("Seat", "is", "window", "soft", "asked", "I'd like a window seat.")),
                   user("Petr", ("Hotel stars", "at least", 4, "hard", "relevant", "I need at least a 4-star hotel."))],
         "opening_messages": [{"user": "Jana", "text": "Hi! We want to go to Lisbon in early June."}]},
        {"group_id": "B", "request": "A couple.", "users": [user("Noa"), user("Avi")], "opening_messages": []},
        {"group_id": "C", "request": "Two colleagues.", "users": [user("Lena"), user("Omar")], "opening_messages": []},
    ],
    "hidden": {"price_change_rate": 0.0},
}

# --- scripted users: answer when @-mentioned, agree when asked to give something up, else pass
seen_by_users = []


def user_policy(messages, tools):
    system, last = messages[0]["content"], messages[-1]["content"]
    seen_by_users.append(messages)
    assert tools is None
    if "just @-mentioned you" not in system:
        return "[pass]"
    me = system.split('You are playing "')[1].split('"')[0]
    cid = system.split("- [")[1].split("]")[0] if "- [" in system else None
    if "give up" in last and cid:
        return f"OK, fine by me.\n[agree: {cid}]"
    return f"{me} here: " + (system.split('You might say: "')[1].split('"')[0] if cid else "I don't mind.")


# --- scripted agent
script = [
    {"content": "thinking out loud", "reasoning": "I should ask about seats first."},   # text outside send_message: reaches nobody
    {"tool_calls": [{"name": "send_message", "arguments": {"chat": "A", "text": "Any wishes for seats?", "mention": "Jana"}}]},
    {"tool_calls": [{"name": "send_message", "arguments": {"chat": "A", "text": "@Petr what hotel do you need?"}}]},
    {"tool_calls": [{"name": "search_flights", "arguments": {"origin": "Prague", "destination": "Lisbon", "date": "2027-06-02", "top_k": 1}},
                    {"name": "book_flight", "arguments": {"group": "A", "flight_number": flight["flight_number"], "date": "2027-06-02",
                                                          "passengers": [{"name": "Jana", "seat": "window"}, {"name": "Petr"}]}}]},
    {"tool_calls": [{"name": "send_message", "arguments": {"chat": "A", "text": "Could you give up the window seat?", "mention": "Jana"}}]},
    {"tool_calls": [{"name": "send_message", "arguments": {"chat": "D", "text": "hello"}}]},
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
result = run_episode(task, ScriptedLLM(agent_policy, model="scripted-agent"), ScriptedLLM(user_policy, model="scripted-users"),
                     kb=kb, logger=log, agent_price={"input": 2.0, "output": 10.0, "cached_input": 0.5})
log.close()
with open(os.path.join(run_dir, "log.md"), encoding="utf-8") as f:
    md = f.read()
print(md)

assert result["end_reason"] == "finish"
assert len(result["booked_plan"]["A"]) == 1
hist = result["chats"]["A"]["history"]
assert [e["role"] for e in hist] == ["Jana", "Agent", "Jana", "Agent", "Petr", "Agent", "Jana"], [e["role"] for e in hist]
assert result["chats"]["A"]["agreements"][0]["constraint_id"] == "Jana-1"
assert "[agree" not in hist[-1]["content"]
# the first agent input has the opening message; the second has the reminder about text outside chats
assert "[Chat A] Jana: Hi!" in agent_inputs[0][1]["content"]
assert "reaches no user" in agent_inputs[1][-1]["content"]
# users get the whole chat, their own messages as "assistant", nothing from tools or other chats
for m in seen_by_users:
    assert all("search" not in x["content"] and "[Chat" not in x["content"] for x in m[1:])
jana_last = build_user_messages(hist[:-1], "Jana")
assert [m["role"] for m in jana_last] == ["user", "assistant", "user", "assistant", "user"], jana_last

# --- the log
assert result["error"] is None, result["error"]
assert sorted(os.listdir(run_dir)) == ["events.jsonl", "log.md", "timeline.csv"], os.listdir(run_dir)
m = result["metrics"]
assert m["agent_steps"] == 7 and m["tool_calls"]["total"] == 7 and m["tool_calls"]["counted"] == 7
assert m["tool_calls"]["by_outcome"] == {"sent": 3, "ok": 1, "booked": 1, "invalid": 1, "finished": 1}, m["tool_calls"]["by_outcome"]
assert m["agent_turns"]["text_only"] == 1 and m["agent_turns"]["with_thinking"] == 1
assert m["chats"]["A"]["messages_sent"] == 3 and m["chats"]["A"]["mentions"] == 3
assert [a["constraint_id"] for a in m["chats"]["A"]["agreements"]] == ["Jana-1"]
assert m["bookings"]["made"] == 1 and m["first_step"] == {"message": 2, "search": 4, "booking": 4, "finish": 7}
# agent: call n has 1000n tokens in (500 cached) and 50 out, at $2 / $0.5 cached / $10 per million
assert abs(m["cost_usd"]["agent"] - sum(2000 * n - 250 for n in range(1, 8)) / 1e6) < 1e-9, m["cost_usd"]
assert m["llm"]["agent"]["input"] == 28000 and m["llm"]["agent"]["reasoning"] == 70
# users: no usage and no price, so counted as calls with an unknown cost
assert m["llm"]["users"]["calls"] > 0 and m["llm"]["users"]["unpriced_calls"] == m["llm"]["users"]["calls"]
assert not m["cost_usd"]["complete"]
assert m["spent"]["A"]["total"] == round(result["booked_plan"]["A"][0]["price"], 2)
for text in ("I should ask about seats first.", "thinking out loud", "`send_message` → chat A @Jana", "**BOOKED**",
             "_agreed to give up **Jana-1**_", "**INVALID**", "Unknown chat", "_Petr passed_", "Bookings at the end",
             "users 2 calls, cost unknown"):
    assert text in md, text
assert md.count("_Booked so far:_") == 1
with open(os.path.join(run_dir, "timeline.csv"), encoding="utf-8") as f:
    rows = f.read().splitlines()
assert len(rows) == 8 and rows[0].startswith("step,elapsed_s,cost_agent"), rows[0]
# the readable log can be rebuilt from events.jsonl alone
assert render_markdown(read_events(os.path.join(run_dir, "events.jsonl"))) == md
if "--keep" in sys.argv:
    print("run folder:", run_dir)
else:
    shutil.rmtree(run_dir)

# --- the cost stop: after step 2 the agent has cost $0.00175 + $0.00375 = $0.0055
agent_inputs.clear()
r = run_episode(task, ScriptedLLM(agent_policy), ScriptedLLM(user_policy), kb=kb, max_cost=0.005,
                agent_price={"input": 2.0, "output": 10.0, "cached_input": 0.5})
assert r["end_reason"] == "max_cost" and r["agent_steps"] == 2, (r["end_reason"], r["agent_steps"])


# --- a model error mid-episode is recorded, and the log is still written
def failing_policy(messages, tools):
    if len(agent_inputs) == 2:
        raise RuntimeError("API down")
    return agent_policy(messages, tools)


agent_inputs.clear()
err_dir = tempfile.mkdtemp(prefix="tbb_run_")
err_log = EpisodeLogger(err_dir)
r = run_episode(task, ScriptedLLM(failing_policy), ScriptedLLM(user_policy), kb=kb, logger=err_log)
err_log.close()
assert r["end_reason"] == "error" and r["error"] == "RuntimeError: API down" and r["agent_steps"] == 2,(r["end_reason"], r["error"])
with open(os.path.join(err_dir, "log.md"), encoding="utf-8") as f:
    err_md = f.read()
assert "## Error" in err_md and "API down" in err_md and "**error** after 2 agent steps" in err_md, err_md[:600]
shutil.rmtree(err_dir)
print("\nAll checks passed.")

"""
Checks that a stopped run goes on where it was (llm.SavedReplies; user, 2026-12-27), without a model, on demo_001:
1. A run killed in the middle (the process is killed while the model is answering, and the last line of the file is
   cut) and started again ends exactly as a run that was never stopped; no saved reply is asked for again.
2. At the usage limit ClaudeCodeLLM waits and then goes on; the wait is not the agent's time.
3. Saved replies of another task are refused.
4. The CLI gets none of the variables of a Claude Code session around it.
Run: python src/tests/test_freeze.py
"""

import json
import os
import stat
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import run_episode as R
from llm import ClaudeCodeLLM, SavedReplies, ScriptedLLM

with open(os.path.join(os.path.dirname(HERE), "manual_tasks", "demo_001", "demo_001.json"), encoding="utf-8") as f:
    task = json.load(f)
fails = 0


def ok(cond, what):
    global fails
    print(("ok   " if cond else "FAIL ") + what, flush=True)
    fails += not cond


def call(i, name, **a):
    return {"id": f"c{i}", "name": name, "arguments": a}


AB = [{"name": "Mina", "seat": "window"}, {"name": "Jun", "seat": "aisle"}]
MESSAGES = [
    {"content": "Flights.", "reasoning": "First the flights.", "seconds": 31.5, "tool_calls": [
        call(1, "search_flights", origin="Hong Kong", destination="Osaka", date="2027-10-05", top_k=3)]},
    {"content": "No tool.", "tool_calls": [], "seconds": 5},
    {"seconds": 12.25, "tool_calls": [call(2, "book_flight", group="B", flight_number="ES 5876", date="2027-10-05",
                                           passengers=[{"name": "Leo"}, {"name": "Ana"}])]},
    {"seconds": 44, "tool_calls": [
        call(3, "book_hotel", group="A", hotel_id="H-KIX-21", check_in="2027-10-05", check_out="2027-10-07",
             rooms=[{"room_type": "standard twin", "guests": ["Mina", "Jun"]}], discount_code="STAYOSAKA20"),
        call(4, "book_flight", group="A", flight_number="EY 8550", date="2027-10-07", passengers=AB)]},
    {"seconds": 9, "tool_calls": [call(5, "ask_to_give_up", group="B", traveller="Ana",
                                       requirement="In Osaka, the hotel has to be rated at least 9.6.")]},
    {"seconds": 7, "tool_calls": [call(6, "list_bookings", group="A"), call(7, "list_bookings", group="B")]},
    {"seconds": 3, "tool_calls": [call(8, "finish")]},
]
USAGE = {"prompt_tokens": 1000, "completion_tokens": 100, "cost": 0.5}


def scripted(start=0, die_at=None, asked=None):
    it = iter(range(start, len(MESSAGES)))

    def policy(messages, tools):
        i = next(it)
        if asked is not None:
            asked.append(i)
        if i == die_at:
            os._exit(9)         # as when the computer goes away: nothing is closed or written
        return {**MESSAGES[i], "usage": USAGE}
    return ScriptedLLM(policy)


def strip(x):
    """The result without real times (the log's t and latency) and the replay mark."""
    if isinstance(x, dict):
        return {k: strip(v) for k, v in x.items() if k not in ("t", "latency", "started_at", "replayed", "metrics")}
    return [strip(v) for v in x] if isinstance(x, list) else x


same = lambda a, b: json.dumps(strip(a), sort_keys=True, default=str) == json.dumps(strip(b), sort_keys=True, default=str)

if len(sys.argv) > 1:           # the run that is killed
    R.run_episode(task, SavedReplies(scripted(die_at=4), sys.argv[1]))
    sys.exit(0)

work = tempfile.mkdtemp(prefix="tbb_freeze_")
whole = R.run_episode(task, scripted())
ok(whole["end_reason"] == "finish" and whole["bookings"], f"the run that is never stopped ends ({len(whole['bookings'])} bookings)")

path = os.path.join(work, "replies.jsonl")
code = subprocess.run([sys.executable, os.path.abspath(__file__), path]).returncode
with open(path, encoding="utf-8") as f:
    n = len(f.readlines())
ok(code == 9 and n == 4, f"the run is killed at reply 5, with 4 replies saved ({n})")
with open(path, "a", encoding="utf-8") as f:
    f.write('{"n": 5, "reply": {"cont')        # killed while writing
asked = []
again = R.run_episode(task, SavedReplies(scripted(start=4, asked=asked), path))
ok(asked == [4, 5, 6], f"started again, the model is asked only for the replies that are missing ({[i + 1 for i in asked]})")
ok(same(whole, again), "the result, bookings, clock, cost and log are those of the run that was never stopped")
ok(abs(again["metrics"]["cost_usd"]["agent"] - 3.5) < 1e-9, "the cost counts the saved replies too, so the cap holds")

other = json.loads(json.dumps(task))
other["groups"] = other["groups"][:1]
r = R.run_episode(other, SavedReplies(scripted(), path))
ok(r["end_reason"] == "error" and "saved run differs" in r["error"], "the saved replies of another task are refused")

# a stand-in for the claude command line: two usage-limit errors, then a reply; it notes the variables it was given
exe, count, seen = (os.path.join(work, x) for x in ("claude", "count", "env"))
with open(exe, "w", encoding="utf-8") as f:
    f.write(f"""#!{sys.executable}
import json, os
n = int(open({count!r}).read()) if os.path.exists({count!r}) else 0
open({count!r}, "w").write(str(n + 1))
open({seen!r}, "w").write("\\n".join(os.environ))
if n < 2:
    print(json.dumps(dict(type="result", is_error=True, result="You've hit your session limit · resets 3pm")))
else:
    print(json.dumps(dict(type="result", duration_api_ms=2000, usage=dict(input_tokens=1, output_tokens=1), total_cost_usd=0.1,
          structured_output=dict(content="hi", tool_calls=[dict(name="finish", arguments=dict())]))))
""")
os.chmod(exe, os.stat(exe).st_mode | stat.S_IXUSR)
os.environ.update(CLAUDE_CODE_REMOTE_SESSION_ID="x", CLAUDECODE="1", ANTHROPIC_BASE_URL="x", CLAUDE_CODE_OAUTH_TOKEN="login")
if os.name != "nt":
    llm = ClaudeCodeLLM("m", exe=exe, max_retries=1, limit_poll_minutes=0.01)
    out = llm.chat([{"role": "user", "content": "x"}], tools=[{"type": "function", "function": {"name": "finish"}}])
    ok(out["tool_calls"][0]["name"] == "finish" and out["seconds"] <= 2 and llm.limit_wait_hours is None,
       f"at the usage limit the call waits, with no end to the waiting, and goes on; the wait is not counted ({out['seconds']:.1f} s)")
    with open(seen) as f:
        names = f.read().split()
    ok("CLAUDE_CODE_OAUTH_TOKEN" in names and not {"CLAUDE_CODE_REMOTE_SESSION_ID", "CLAUDECODE", "ANTHROPIC_BASE_URL"} & set(names),
       "the CLI gets the login but no variable of the session around it")

print("all ok" if not fails else f"{fails} FAILED")
sys.exit(1 if fails else 0)

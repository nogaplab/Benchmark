"""
Checks that a stopped Hermes run goes on where it was (harness_agent.RunTape; user, 2027-01-02), without a model: the
real Hermes runs in its image and a scripted API plays the model (hermes_fake.py), on demo_001. One run is never
stopped. Others are killed at a request of Hermes (the whole process ends at once) and started again in the same folder:
1. The first request after the restart is exactly the one that was open at the stop: same system prompt, same
   conversation, same tools. So the model cannot tell that the run was stopped.
2. The steps before the stop come back with the same clock, and no saved reply is asked for again.
3. The run ends as the run that was never stopped: same calls, bookings, steps, tokens and cost.
The stops: after a reminder and a tool of Hermes's own; while two subagents run together; after Hermes summed up its
conversation; twice in one run.
4. A saved run of another conversation is refused.
Run: python src/tests/test_harness_resume.py      (the cases run at the same time)
"""

import json
import os
import subprocess
import sys
import tempfile

from hermes_fake import MESSAGES, SHELL, USAGE, brief, call, harness_run, ok
import hermes_fake

LONG = "A long thought. " * 4000
SCRIPT = (MESSAGES[:3] + [SHELL, {"own": [call("terminal", command="date +%s%N; echo kept > /work/f")]}]
          + [{"own": [call("delegate_task", tasks=[{"goal": "SUBTASK-A: list the bookings"}, {"goal": "SUBTASK-B: list the bookings"}])]}]
          + [{"content": LONG, "tool_calls": [call("list_bookings", group=g)]} for g in "ABABAB"]
          + [{"content": LONG, "tool_calls": [call("list_bookings", group="A")],
              "usage": {**USAGE, "prompt_tokens": 600000, "total_tokens": 600100}}]
          + [{"own": [call("terminal", command="cat /work/f")]}] + MESSAGES[3:])


def start(folder, script, die_at=None):
    r, api = harness_run(script, thinking=None, run_dir=folder, delay=0.6, die_at=die_at)
    return r, api.requests


OPEN = "open_request.json"
if len(sys.argv) > 2:           # a process of its own, which is killed at its request n; the script is the one left
    folder, n = sys.argv[1], int(sys.argv[2])
    path = os.path.join(folder, OPEN)
    left = json.load(open(path, encoding="utf-8"))["left"] if os.path.exists(path) else SCRIPT
    r, requests = start(folder, left, die_at=(n, path) if n else None)
    with open(os.path.join(folder, "end.json"), "w", encoding="utf-8") as f:
        json.dump({"result": {k: v for k, v in r.items() if k != "log"}, "log": r["log"], "requests": requests}, f, default=str)
    sys.exit(0)

read = lambda *p: json.load(open(os.path.join(*p), encoding="utf-8"))
chat = lambda q: json.dumps([q["messages"], q.get("tools"), q["model"]], sort_keys=True)
steps = lambda log: [(e["content"], e["reasoning"], [[c["name"], c["arguments"]] for c in e["tool_calls"]], [c["name"] for c in e["harness_calls"]],
                      bool(e["parent_tool_use_id"])) for e in log if e["type"] == "agent_turn"]
clocks = lambda log: [(e["type"], e.get("clock")) for e in log if e["type"] in ("agent_turn", "step_end")]


def once(folder, n):
    p = subprocess.run([sys.executable, os.path.abspath(__file__), folder, str(n)], capture_output=True, text=True)
    return p.returncode, (p.stdout + p.stderr)[-1500:]


def killed(name, *stops):
    """A run killed at each of the stops (requests to the model since it was last started), then run to its end."""
    folder, notes = tempfile.mkdtemp(prefix="tbb_resume_"), []
    for i, n in enumerate([*stops, 0]):
        opened = read(folder, OPEN)["request"] if i else None
        before = [json.loads(x) for x in open(os.path.join(folder, "events.jsonl"), encoding="utf-8")] if i else []
        code, text = once(folder, n)
        if code != (9 if n else 0):
            return name, [(False, f"start {i + 1} ended with {code}: {text}")], None
        if i:
            log = [json.loads(x) for x in open(os.path.join(folder, "events.jsonl"), encoding="utf-8")]
            k = len(clocks(before))
            notes.append((k > 2 and clocks(log)[:k] == clocks(before), f"stop {i}: the {k // 2} steps before it come back with the same clock"))
            first = read(folder, OPEN)["request"] if n == 1 else read(folder, "end.json")["requests"][0] if not n else None
            if first:
                same = chat(first) == chat(opened)
                if not same:
                    for a, b in zip(opened["messages"], first["messages"]):
                        if a != b:
                            text = f"{str(a)[:700]}\n  NOW {str(b)[:700]}"
                            break
                notes.append((same, f"stop {i}: the first new request is exactly the one that was open ({len(opened['messages'])} messages)"
                              + ("" if same else "\n" + text)))
    return name, notes, read(folder, "end.json")


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    cases = [("not stopped",), ("after a reminder", 5), ("after own tools", 6), ("among two subagents", 8),
             ("after the summing up", 19), ("twice", 4, 9)]
    with ThreadPoolExecutor(4) as pool:
        out = list(pool.map(lambda c: killed(*c), cases))
    whole = out[0][2]
    w = whole["result"]
    ok(w["end_reason"] == "finish" and any(e["type"] == "harness_side_call" for e in whole["log"]),
       f"the run that is never stopped ends, and Hermes summed up in it ({w['end_reason']}, {w['agent_steps']} steps, {w['error']})")
    for name, notes, end in out[1:]:
        for good, what in notes:
            ok(good, f"{name}: {what}")
        if end:
            r = end["result"]
            ok(sorted(steps(end["log"]), key=str) == sorted(steps(whole["log"]), key=str) and r["end_reason"] == "finish",
               f"{name}: the same {len(steps(end['log']))} steps as the run never stopped ({r['end_reason']}, {r['error']})")
            ok(brief(r) == brief(w) and abs(r["metrics"]["cost_usd"]["agent"] - w["metrics"]["cost_usd"]["agent"]) < 1e-9,
               f"{name}: the same bookings and cost (${r['metrics']['cost_usd']['agent']:.4f})")
            ok(sum(e["type"] == "harness_resumed" for e in end["log"]) == 1, f"{name}: the log says that it was resumed")

    folder = tempfile.mkdtemp(prefix="tbb_resume_")
    once(folder, 4)
    path = os.path.join(folder, "saved_run.jsonl")
    lines = [json.loads(x) for x in open(path, encoding="utf-8")]
    at = next(i for i, d in enumerate(lines) if d["type"] == "tape_reply")
    lines[at + 0]["digest"] = "another"
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(d) + "\n" for d in lines)
    os.environ["TBB_TAPE_WAIT"] = "3"
    code, text = once(folder, 0)
    r = read(folder, "end.json")["result"] if code == 0 else {"end_reason": text, "error": ""}
    ok(r["end_reason"] == "error" and "saved run differs" in r["error"], f"the saved run of another conversation is refused ({r['error'] or r['end_reason']})")
    print("all ok" if not hermes_fake.fails else f"{hermes_fake.fails} FAILED")
    sys.exit(1 if hermes_fake.fails else 0)

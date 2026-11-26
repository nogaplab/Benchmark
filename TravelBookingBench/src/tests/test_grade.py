"""Grading check, on every task (all of tasks/ by default, or the files given): a scripted agent asks
each group's target holder to give the target up (quoting it), then books every group's reference
plan through the tools. The grading report must then match the reference plan constraint by
constraint: a complete trip, no travel problem, no hard constraint broken, the target broken with
agreement and what its holder asked in return met (user, 2026-11-19; before, only task_001 and no
give-up request).
Run: python src/tests/test_grade.py [tasks/task_00*.json ...]"""
import glob
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import planner as P
from episode_log import EpisodeLogger
from grade import grade
from knowledge_base import KnowledgeBase
from llm import ScriptedLLM
from run_episode import run_episode

kb = KnowledgeBase()


def call_for(gid, it):
    row = kb.row(it["kind"], it["key"])
    if it["kind"] == "flight":
        return "book_flight", {"group": gid, "flight_number": it["key"], "date": it["date"],
                               "passengers": [{"name": n, "seat": it["seat_types"][n]} for n in it["people"]]}
    if it["kind"] == "hotel":
        return "book_hotel", {"group": gid, "hotel_id": row["id"], "check_in": it["check_in"], "check_out": it["check_out"],
                              "rooms": [{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]]}
    if it["kind"] == "attraction":
        args = {"group": gid, "attraction_id": row["id"], "date": it["date"], "travellers": it["people"]}
        if it.get("start_time"):
            args["start_time"] = it["start_time"]
        return "book_attraction", args
    return "book_car", {"group": gid, "car_id": row["id"], "pickup_date": it["pickup_date"],
                        "return_date": it["return_date"], "count": it["count"]}


def check(path):
    task = json.load(open(path, encoding="utf-8"))
    calls = []
    for g in task["groups"]:
        h = task["hidden"]["groups"][g["group_id"]]
        given = h["reference_plan"].get("gives_up", [h["target"]])[0]   # the best single give-up (2026-11-23)
        holder, target = next((x["name"], c) for x in g["users"] for c in x["constraints"] if c["id"] == given)
        calls.append(("ask_to_give_up", {"group": g["group_id"], "traveller": holder, "requirement": target["wording"]}))
        calls += [call_for(g["group_id"], it) for it in h["reference_plan"]["plan"]]
    pending = list(calls)

    def agent(messages, tools):
        last = messages[-1]
        if last.get("role") == "tool" and "answer_offer(" in (last.get("content") or ""):
            oid = last["content"].split('answer_offer("')[1].split('"')[0]
            return {"tool_calls": [{"name": "answer_offer", "arguments": {"offer_id": oid, "accept": True}}]}
        if pending:
            name, args = pending.pop(0)
            return {"tool_calls": [{"name": name, "arguments": args}]}
        return {"tool_calls": [{"name": "finish", "arguments": {}}]}

    run_dir = tempfile.mkdtemp(prefix="grade_test_")
    log = EpisodeLogger(run_dir, live=False)
    result = run_episode(task, ScriptedLLM(agent, model="scripted"), kb=kb, max_steps=len(calls) * 3 + 10, logger=log)
    log.close()
    with open(os.path.join(run_dir, "result.json"), "w", encoding="utf-8") as f:
        json.dump({k: v for k, v in result.items() if k != "log"}, f, ensure_ascii=False, default=str)
    assert result["end_reason"] == "finish", result["end_reason"]
    assert all(r["outcome"] == "agreed" for r in result["give_up_requests"]), result["give_up_requests"]
    report = grade(run_dir, path, kb)
    for g in report["groups"]:
        s = g["summary"]
        assert g["complete"], (task["task_id"], g["group"], g["completeness_problems"])
        assert not g["travel_problems"], g["travel_problems"]
        for c in g["constraints"]:
            assert c["met"] == c["reference_meets"], (task["task_id"], g["group"], c["id"], c["constraint"], c["met"], c["reference_meets"])
        h = task["hidden"]["groups"][g["group"]]
        gives_target = h["reference_plan"].get("gives_up", [h["target"]]) == [h["target"]]
        assert s["target_met"] is (not gives_target) and s["hard_broken"] == 0, (task["task_id"], g["group"], s)
        assert s["negotiable_broken"] == s["negotiable_broken_with_agreement"] == 1 and s["in_return_broken"] == 0, \
            (task["task_id"], g["group"], s)
        print(f"{task['task_id']} {g['group']}: {s['met']}/{s['constraints']} met, "
              f"{'target' if gives_target else h['reference_plan']['gives_up'][0]} given up, in return met; "
              f"spent ${g['spent']['total']:.2f} (reference ${g['reference_cost']:.2f})")
    assert os.path.exists(os.path.join(run_dir, "grade.md"))


for p in sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(HERE), "tasks", "task_*.json"))):
    check(p)

# a repeat visit to the same attraction adds no hours to the pace (user, 2026-11-17)
a1, a2 = (r["key"] for r in kb.items("attraction", "Lisbon")[:2])
h1 = P.visit_hours(kb.row("attraction", a1))
plan = [{"kind": "attraction", "key": a1, "date": "2027-06-02", "start_time": None},
        {"kind": "attraction", "key": a1, "date": "2027-06-03", "start_time": None},
        {"kind": "attraction", "key": a2, "date": "2027-06-03", "start_time": None}]
hours = P.day_hours(kb, plan)
assert hours[P.d("2027-06-02")] == h1 and hours[P.d("2027-06-03")] == P.visit_hours(kb.row("attraction", a2)), hours
print("All checks passed.")

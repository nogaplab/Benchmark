"""Grading check: a scripted agent books every group's reference plan through the tools; the
grading report must then match the reference plan constraint by constraint."""
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from episode_log import EpisodeLogger
from grade import grade
from knowledge_base import KnowledgeBase
from llm import ScriptedLLM
from run_episode import run_episode

kb = KnowledgeBase()
TASK = os.path.join(HERE, "tasks", "task_001.json")
task = json.load(open(TASK, encoding="utf-8"))


def call_for(gid, names, it):
    row = kb.row(it["kind"], it["key"])
    if it["kind"] == "flight":
        return "book_flight", {"group": gid, "flight_number": it["key"], "date": it["date"],
                               "passengers": [{"name": n, "seat": it["seat_types"][n]} for n in names]}
    if it["kind"] == "hotel":
        return "book_hotel", {"group": gid, "hotel_id": row["id"], "check_in": it["check_in"], "check_out": it["check_out"],
                              "rooms": [{"room_type": r["room_type"], "guests": r["guests"]} for r in it["rooms"]]}
    if it["kind"] == "attraction":
        args = {"group": gid, "attraction_id": row["id"], "date": it["date"], "travellers": names}
        if it.get("start_time"):
            args["start_time"] = it["start_time"]
        return "book_attraction", args
    return "book_car", {"group": gid, "car_id": row["id"], "pickup_date": it["pickup_date"],
                        "return_date": it["return_date"], "count": it["count"]}


calls = []
for g in task["groups"]:
    names = [x["name"] for x in g["users"]]
    for it in task["hidden"]["groups"][g["group_id"]]["reference_plan"]["plan"]:
        calls.append(call_for(g["group_id"], names, it))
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
result = run_episode(task, ScriptedLLM(agent, model="scripted"), ScriptedLLM(lambda m, t: "[pass]"), kb=kb,
                     max_steps=len(calls) * 2 + 10, logger=log)
log.close()
with open(os.path.join(run_dir, "result.json"), "w", encoding="utf-8") as f:
    json.dump({k: v for k, v in result.items() if k != "log"}, f, ensure_ascii=False, default=str)
assert result["end_reason"] == "finish", result["end_reason"]

report = grade(run_dir, TASK, kb)
for g in report["groups"]:
    assert g["complete"], (g["group"], g["completeness_problems"])
    assert not g["travel_problems"], g["travel_problems"]
    for c in g["constraints"]:
        assert c["met"] == c["reference_meets"], (g["group"], c["id"], c["constraint"], c["met"], c["reference_meets"])
    assert g["summary"]["target_met"] is False, g["group"]
    assert g["summary"]["hard_broken"] == 0
assert os.path.exists(os.path.join(run_dir, "grade.md"))
print(open(os.path.join(run_dir, "grade.md"), encoding="utf-8").read()[:1500])
print("All checks passed.")

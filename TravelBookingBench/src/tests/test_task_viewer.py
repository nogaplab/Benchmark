"""
test_task_viewer.py — checks src/task_viewer.py on the hand-built task 004.

Run from TravelBookingBench/:  python src/tests/test_task_viewer.py

1. The sections of the page are exactly the "## " headings of task_004.md, whatever they are now, so the page
   follows the write-up when it changes (user, 2026-12-03).
2. The page's data builds from the task file; every group, plan set and requirement is there.
3. The quick capacity check counts units as the booking environment does, on the stored plans.
4. The comparison with a snapshot finds a change, and nothing when the files are the same.
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

import task_viewer as TV
from knowledge_base import KnowledgeBase

TASK = TV.DEFAULT_TASK
MD = os.path.splitext(TASK)[0] + ".md"


def main():
    kb = KnowledgeBase()
    d = TV.build(TASK, kb, TV.Names(kb))
    with open(TASK, encoding="utf-8") as f:
        task = json.load(f)

    # 1
    with open(MD, encoding="utf-8") as f:
        heads = [ln[3:].strip() for ln in f.read().splitlines() if re.match(r"^##\s", ln) and not ln.startswith("###")]
    got = [(f"{s['num']}. " if s["num"] else "") + s["title"] for s in d["md"]["sections"]]
    assert got == heads, (got, heads)
    assert all(s["text"] for s in d["md"]["sections"]), "a section of the write-up came out empty"
    print(f"1. sections follow the write-up's headings ({len(heads)}): ok")

    # 2
    assert [g["id"] for g in d["groups"]] == [g["group_id"] for g in task["groups"]]
    for g, tg in zip(d["groups"], task["groups"]):
        stored = task["hidden"]["groups"][g["id"]]
        assert set(g["plans"]) == {k for k, _ in TV.PLAN_SETS if k in stored}
        for k, p in g["plans"].items():
            assert len(p["items"]) == len(stored[k]["plan"]) and p["cost"] == stored[k]["cost"]
        assert sum(len(t["constraints"]) for t in g["travellers"]) == sum(len(u["constraints"]) for u in tg["users"])
    assert d["stats"]["requirements"] == sum(len(u["constraints"]) for g in task["groups"] for u in g["users"])
    print("2. groups, plans and requirements all there: ok")

    # 3
    from booking_env import BookingEnv
    for s in task["hidden"].get("capacity") or []:
        for g in task["hidden"]["groups"].values():
            for it in g.get("after_cancellations", {}).get("plan", []):
                if (it["kind"], it["key"]) == (s["kind"], s["key"]) and it["kind"] != "flight":
                    assert TV.units(s, it) == BookingEnv._units(s, it), (s, it)
    print("3. capacity units as in the booking environment: ok")

    # 4
    assert TV.diff(task, task) == []
    changed = json.loads(json.dumps(task))
    changed["hidden"]["capacity"][0]["left"] += 1
    ch = TV.diff(task, changed)
    assert len(ch) == 1 and ch[0]["path"].startswith("hidden.capacity") and ch[0]["path"].endswith(".left"), ch
    print("4. snapshot comparison: ok")
    print("all passed")


if __name__ == "__main__":
    main()

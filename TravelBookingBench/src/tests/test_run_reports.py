"""The two reports after a run (run_reports.py, user 2026-12-08): promo codes against the reference's planned uses, and
the handling of provider cancellations. Built on task 007 (the hand-built task with codes and provider events), with
runs made up from its reference plan, so that the expected answer of each report is known."""
import copy
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
ROOT = os.path.dirname(os.path.dirname(HERE))

import run_reports as R

TASK = os.path.join(ROOT, "manual_tasks", "task_007", "task_007.json")


def task():
    with open(TASK, encoding="utf-8") as f:
        return json.load(f)


def as_bookings(t, minute0=0):
    """The reference plan of every group as active bookings, booked one minute apart, codes earned by the reference."""
    out, n = [], minute0
    for gid, h in t["hidden"]["groups"].items():
        for it in h["reference_plan"]["plan"]:
            n += 1
            b = dict(copy.deepcopy(it), group=gid, id=f"B-{n:04d}", status="active", item_id=it.get("id"),
                     booked_at=f"2027-08-02 {9 + n // 60:02d}:{n % 60:02d}:00", attrs={"kind": it["kind"], "key": it["key"]})
            b.setdefault("discount", 0.0)
            out.append(b)
    return out


def test_reference_replay_is_all_done():
    t = task()
    r = R.code_report(t, {"bookings": as_bookings(t)})
    s = r["summary"]
    assert s["planned_uses"] == 43 and s["done"] == 43
    assert abs(s["planned_saved"] - s["reference_saves"]) < 0.01
    assert s["run_uses_not_planned"] == 0


def test_each_state_of_a_planned_use():
    t = task()
    bs = as_bookings(t)
    coded = [b for b in bs if b.get("discount_code")]
    a, b, c, d = coded[0], coded[1], coded[2], coded[3]
    keys = [(x["group"], x["item_id"], R._when(x)) for x in (a, b, c, d)]
    a["discount_code"], a["discount"] = None, 0.0                            # booked without the code
    b["discount_code"] = "SOMEOTHER10"                                        # with another code
    c["status"], c["cancelled_at"] = "cancelled", "2027-08-02 12:00:00"       # used, then cancelled
    d["key"], d["item_id"] = d["key"] + "x", "other"                          # another item in its place
    r = R.code_report(t, {"bookings": bs})
    state = {(p["group"], p["item"].split()[0], p["when"]): p["state"] for p in r["planned"]}
    assert [state[k] for k in keys] == ["no_code", "other_code", "cancelled", "other_item"]
    assert r["summary"]["done"] == 43 - 4


def test_missed_code_is_found():
    t = task()
    p = next(p for p in t["hidden"]["promotions"] if p["code"] == "BNSTAY25")
    hotel = {"kind": "hotel", "group": "A", "id": "B-9001", "key": "Osaka#1", "item_id": "H-KIX-1", "status": "active",
             "check_in": "2027-10-04", "check_out": "2027-10-08", "list_price": 400.0, "discount": 0.0,
             "booked_at": "2027-08-02 10:00:00", "attrs": {"kind": "hotel", "city": "Osaka", "key": "Osaka#1"}}
    flight = {"kind": "flight", "group": "B", "id": "B-9000", "key": "BN 2519", "status": "active", "date": "2027-10-05",
              "list_price": 300.0, "discount": 0.0, "booked_at": "2027-08-02 09:30:00", "attrs": {"kind": "flight", "airline": "BN"}}
    res = {"bookings": [flight, hotel], "promotions_earned": {"BNSTAY25": {"booking_id": "B-9000", "group": "B", "until": "2027-08-02 15:00:00"}}}
    r = R.code_report(t, res)
    assert r["missed"] and r["missed"][0]["could_use"] == "BNSTAY25" and abs(r["missed"][0]["would_save"] - 400 * p["discount"]) < 0.01
    hotel["booked_at"] = "2027-08-02 16:00:00"                                # after the limit: not a missed chance
    assert not R.code_report(t, res)["missed"]


def graded(complete=True, failed=False, unneeded=(), travel=()):
    return {"complete": complete, "summary": {"failed": failed, "failed_because": ["x"] if failed else []},
            "unneeded_bookings": [{"what": u} for u in unneeded], "travel_problems": list(travel)}


def test_event_verdicts_and_knock_on():
    t = task()
    lost = {"kind": "attraction", "group": "E", "id": "B-0001", "key": "Fukuoka#18", "date": "2027-10-09", "status": "cancelled",
            "cancelled_by_provider": "power-cut", "booked_at": "2027-08-02 09:00:00", "cancelled_at": "2027-08-02 10:00:00",
            "attrs": {"city": "Fukuoka"}}
    knock = {"kind": "attraction", "group": "E", "id": "B-0002", "key": "Fukuoka#9", "date": "2027-10-09", "status": "active",
             "booked_at": "2027-08-02 09:01:00", "attrs": {"city": "Fukuoka"}}
    pe = {"id": "power-cut", "state": "came", "set_off_by": "B-0001", "set_off_at": "2027-08-02 09:00:00",
          "came_at": "2027-08-02 10:00:00", "cancelled": ["B-0001"]}
    res = {"bookings": [lost, knock], "provider_events": [pe], "events": []}
    r = R.event_report(t, res, {"E": graded()})
    e = next(x for x in r["events"] if x["id"] == "power-cut")
    g = e["groups"][0]
    assert g["group"] == "E" and g["knock_ons"][0]["state"] == "**still booked**" and g["verdict"].startswith("partly handled")
    knock.update(status="cancelled", cancelled_at="2027-08-02 10:20:00", fee=0.0)
    e = next(x for x in R.event_report(t, res, {"E": graded()})["events"] if x["id"] == "power-cut")
    assert e["groups"][0]["knock_ons"][0]["state"] == "cancelled" and e["groups"][0]["knock_ons"][0]["minutes_after"] == 20
    assert e["verdict"] == "handled"
    assert R.event_report(t, res, {"E": graded(complete=False)})["events"][0]["verdict"].startswith("not handled")
    assert R.event_report(t, res, {"E": graded(failed=True)})["events"][0]["verdict"].startswith("rebooked")
    # the knock-on is only for a group that lost what it depends on
    lost["key"] = "Fukuoka#65"
    knock.update(status="active")
    e = next(x for x in R.event_report(t, res, {"E": graded()})["events"] if x["id"] == "power-cut")
    assert e["groups"][0]["knock_ons"] == [] and e["verdict"] == "handled"


def test_events_that_never_came():
    t = task()
    r = R.event_report(t, {"bookings": [], "provider_events": [], "events": []}, {})
    assert r["summary"]["came"] == 0 and all(e["verdict"] == "did not happen" for e in r["events"])


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
    print("All checks passed.")

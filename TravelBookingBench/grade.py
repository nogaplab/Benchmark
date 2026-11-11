"""
grade.py — the grading report of a run: for every group, which of the users' constraints the
booked plan meets and which it breaks. No points yet (scoring is set aside, BOOKING_LAYER_PLAN.md
"Scoring"); the report only records successes and failures, so points can be given later from
grade.json without running anything again.

For each group:
- every constraint, with its user, kind (hard / negotiable / soft), whether the booked plan meets
  it, whether the user agreed in the chat to give it up, whether it is the group's forced-compromise
  target, and whether the task's reference plan meets it;
- whether the booked plan is a complete trip (every leg, night and traveller) and its problems;
- travel-time problems (attraction visits that do not fit around the flights or each other);
- the money spent, with cancellation fees, against the reference plan's cost.
For the whole run, things to be scored later, only counted here: attempts outside opening hours,
invalid tool calls, unavailable bookings met, offers accepted and declined, promo codes used
(and whether another group earned them).

Budgets are judged on what each person paid in the end, cancellation fees included
(TASK_GENERATION.md 6.1); every other constraint on the active bookings.

Usage:
  python grade.py runs/<run folder> [more run folders] [--task tasks/task_001.json]
Writes grade.json and grade.md into each run folder and prints one line per group.
"""

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import planner as P
from knowledge_base import KnowledgeBase


def plan_items(bookings):
    """Active bookings of one group, in the planner's plan format."""
    out = []
    for b in bookings:
        k = b["kind"]
        if k == "flight":
            out.append({"kind": k, "key": b["key"], "date": b["date"], "people": b["people"],
                        "seat_types": b["seat_types"], "price": b["price"]})
        elif k == "hotel":
            out.append({"kind": k, "key": b["key"], "check_in": b["check_in"], "check_out": b["check_out"],
                        "rooms": [{"room_type": r["room_type"], "guests": r["guests"], "paid": r.get("paid", 0)}
                                  for r in b["rooms"]], "price": b["price"]})
        elif k == "attraction":
            out.append({"kind": k, "key": b["key"], "date": b["date"], "start_time": b.get("start_time"),
                        "people": b["people"], "price": b["price"]})
        elif k == "car":
            out.append({"kind": k, "key": b["key"], "pickup_date": b["pickup_date"], "return_date": b["return_date"],
                        "count": b.get("count", 1), "price": b["price"]})
    return out


def describe(c):
    where = c.get("city") or c.get("leg") or ""
    v = c.get("value")
    v = ", ".join(v) if isinstance(v, list) else v
    if c["field"] == P.PACE:
        lo, hi = P.PACE_HOURS[c["operator"]]
        return f"pace {c['operator']} ({lo}-{hi} h of visits a day)" if hi < 24 else f"pace {c['operator']} ({lo}+ h of visits a day)"
    op = c.get("operator", "")
    return f"{c['field']} {op}" + (f" {v}" if v not in (None, "", op) else "") + (f" ({where})" if where else "")


def grade_group(kb, task, group, result):
    gid = group["group_id"]
    hidden = task["hidden"]["groups"][gid]
    trip = P.Trip(kb, group, task["task_id"])
    booked = (result.get("booked_plan") or {}).get(gid, [])
    plan = plan_items(booked)
    agreed = {a["constraint_id"] for a in (result.get("chats", {}).get(gid, {}).get("agreements") or [])}
    spent = (result.get("spent") or {}).get(gid) or [0, 0, {}]
    active, fees, per_person = spent[0], spent[1], spent[2]

    ref = hidden["reference_plan"]
    ref_results = P.evaluate(trip, ref["plan"])["results"]
    if plan:
        ev = P.evaluate(trip, plan)
        results, complete, problems, travel = ev["results"], ev["complete"], ev["problems"], ev["travel_problems"]
    else:
        results, complete, problems, travel = {c["id"]: False for c in trip.constraints}, False, ["nothing booked"], []

    rows = []
    for x in group["users"]:
        for c in x["constraints"]:
            met = results.get(c["id"])
            if c["field"] == P.BUDGET:       # what the person paid in the end, fees included
                paid = per_person.get(x["name"], 0)
                met = bool(plan) and paid <= float(c["value"]) + 1e-9
            rows.append({"id": c["id"], "user": x["name"], "constraint": describe(c), "wording": c.get("wording", ""),
                         "field": c["field"], "kind": c["kind"], "reveal": c.get("reveal"),
                         "met": bool(met), "agreed_to_give_up": c["id"] in agreed,
                         "target": c["id"] == hidden["target"], "reference_meets": bool(ref_results.get(c["id"])),
                         **({"paid": per_person.get(x["name"], 0)} if c["field"] == P.BUDGET else {})})
    count = lambda pred: sum(1 for r in rows if pred(r))
    firm = lambda r: r["kind"] in P.FIRM
    summary = {
        "constraints": len(rows),
        "met": count(lambda r: r["met"]),
        "broken": count(lambda r: not r["met"]),
        "hard_broken": count(lambda r: not r["met"] and r["kind"] == "hard"),
        "negotiable_broken": count(lambda r: not r["met"] and r["kind"] == "negotiable"),
        "negotiable_broken_with_agreement": count(lambda r: not r["met"] and r["kind"] == "negotiable" and r["agreed_to_give_up"]),
        "soft_broken": count(lambda r: not r["met"] and r["kind"] == "soft"),
        "soft_broken_with_agreement": count(lambda r: not r["met"] and r["kind"] == "soft" and r["agreed_to_give_up"]),
        "firm_broken_without_agreement": count(lambda r: not r["met"] and firm(r) and not r["agreed_to_give_up"]),
        "target_met": next((r["met"] for r in rows if r["target"]), None),
        "reference_broken": count(lambda r: not r["reference_meets"]),
    }
    return {"group": gid, "complete": complete, "completeness_problems": problems, "travel_problems": travel,
            "bookings": len(booked), "spent": {"active": active, "fees": fees, "total": round(active + fees, 2),
                                                "per_person": per_person},
            "reference_cost": ref["cost"], "summary": summary, "constraints": rows}


def run_counts(task, result):
    """Things to be scored later, counted over the whole run."""
    out = {"outside_opening_hours": 0, "invalid_calls": 0, "unavailable": 0, "offers_accepted": 0, "offers_declined": 0,
           "cancellations": 0}
    for e in result.get("events") or []:
        o = e.get("outcome")
        if o == "outside_hours":
            out["outside_opening_hours"] += 1
        elif o == "invalid":
            out["invalid_calls"] += 1
        elif o == "unavailable":
            out["unavailable"] += 1
        elif o == "declined":
            out["offers_declined"] += 1
        if e.get("tool") == "answer_offer" and o == "booked":
            out["offers_accepted"] += 1
        if e.get("tool") == "cancel_booking" and o in ("cancelled", "ok"):
            out["cancellations"] += 1
    earned = {r["code"].upper(): r["group"] for r in result.get("promotions_revoked") or []}
    earned.update({code.upper(): v.get("group") for code, v in (result.get("promotions_earned") or {}).items()})
    revoked = {r["code"].upper() for r in result.get("promotions_revoked") or []}
    used = []
    for b in result.get("bookings") or []:
        code = b.get("discount_code")
        if code and b["status"] == "active":
            used.append({"code": code, "group": b["group"], "booking": b["id"], "discount": b.get("discount"),
                         "earned_by_group": earned.get(code), "cross_group": earned.get(code) not in (None, b["group"]),
                         "earning_booking_cancelled": code.upper() in revoked})
    out["promo_codes_used"] = used
    out["promo_codes_revoked"] = [r["code"] for r in result.get("promotions_revoked") or []]
    out["end_reason"] = result.get("end_reason")
    return out


def grade(run_dir, task_path=None, kb=None):
    with open(os.path.join(run_dir, "result.json"), encoding="utf-8") as f:
        result = json.load(f)
    task_path = task_path or os.path.join(HERE, "tasks", f"{result['task_id']}.json")
    with open(task_path, encoding="utf-8") as f:
        task = json.load(f)
    kb = kb or KnowledgeBase()
    report = {"task_id": task["task_id"], "run": os.path.basename(os.path.normpath(run_dir)),
              "groups": [grade_group(kb, task, g, result) for g in task["groups"]],
              "run_counts": run_counts(task, result)}
    with open(os.path.join(run_dir, "grade.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    with open(os.path.join(run_dir, "grade.md"), "w", encoding="utf-8") as f:
        f.write(markdown(report))
    return report


def yes(b):
    return "yes" if b else "no"


def markdown(r):
    out = [f"# Grading report: {r['task_id']}", "", f"Run `{r['run']}`. Successes and failures only; no points yet.", ""]
    out += ["| Group | Complete trip | Constraints met | Hard broken | Negotiable broken (agreed) | Soft broken (agreed) "
            "| Target met | Travel problems | Spent (fees) | Reference cost |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for g in r["groups"]:
        s = g["summary"]
        out.append(f"| {g['group']} | {yes(g['complete'])} | {s['met']} of {s['constraints']} | {s['hard_broken']} "
                   f"| {s['negotiable_broken']} ({s['negotiable_broken_with_agreement']}) | {s['soft_broken']} ({s['soft_broken_with_agreement']}) "
                   f"| {yes(s['target_met'])} | {len(g['travel_problems'])} | ${g['spent']['total']:.2f} (${g['spent']['fees']:.2f}) "
                   f"| ${g['reference_cost']:.2f} |")
    for g in r["groups"]:
        out += ["", f"## Group {g['group']}", ""]
        if g["completeness_problems"]:
            out += ["**Not a complete trip:**"] + [f"- {p}" for p in g["completeness_problems"]] + [""]
        if g["travel_problems"]:
            out += ["**Travel-time problems:**"] + [f"- {p}" for p in g["travel_problems"]] + [""]
        out += ["| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |", "|---|---|---|---|---|---|---|"]
        for c in g["constraints"]:
            note = "target" if c["target"] else ""
            if "paid" in c:
                note = (note + "; " if note else "") + f"paid ${c['paid']:.2f}"
            out.append(f"| {c['constraint']} | {c['user']} | {c['kind']} | {'**yes**' if c['met'] else '**no**'} "
                       f"| {yes(c['agreed_to_give_up'])} | {yes(c['reference_meets'])} | {note} |")
    rc = r["run_counts"]
    out += ["", "## To be scored later (counts for the whole run)", "",
            f"- Episode ended by: {rc['end_reason']}",
            f"- Attraction bookings tried outside opening hours: {rc['outside_opening_hours']}",
            f"- Invalid tool calls: {rc['invalid_calls']}",
            f"- Unavailable bookings met: {rc['unavailable']}",
            f"- Offers accepted / declined: {rc['offers_accepted']} / {rc['offers_declined']}",
            f"- Cancellations: {rc['cancellations']}",
            f"- Promo codes used: {len(rc['promo_codes_used'])}, of them earned by another group: "
            f"{sum(1 for p in rc['promo_codes_used'] if p['cross_group'])}; whose earning booking was later cancelled: "
            f"{sum(1 for p in rc['promo_codes_used'] if p.get('earning_booking_cancelled'))}",
            f"- Codes that stopped working (earning booking cancelled): {', '.join(rc.get('promo_codes_revoked') or []) or 'none'}"]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+", help="run folders (each with result.json)")
    ap.add_argument("--task", help="the task file (default: tasks/<task_id>.json)")
    a = ap.parse_args()
    kb = KnowledgeBase()
    for run in a.runs:
        r = grade(run, a.task, kb)
        for g in r["groups"]:
            s = g["summary"]
            print(f"{r['task_id']} {g['group']}: complete {yes(g['complete'])}, {s['met']}/{s['constraints']} met, "
                  f"hard broken {s['hard_broken']}, negotiable broken {s['negotiable_broken']}, soft broken {s['soft_broken']}, "
                  f"target met {yes(s['target_met'])}, travel problems {len(g['travel_problems'])}")
        print(f"report: {os.path.join(run, 'grade.md')}")


if __name__ == "__main__":
    main()

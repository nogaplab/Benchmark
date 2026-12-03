"""The agent's planner tool, plan_trip (plan_tool.py, booking_env.BookingEnv.plan_trip; user, 2026-11-23), on
every task (all of tasks/ by default, or the files given). A scripted agent writes every requirement of a
group as a row, exactly as the task's tables have it. For every group:
1. The tool returns a plan, at the cost the solver finds for the same requirements, with every traveller.
2. The tool never reads the hidden world state: the same call gives the same text with the task's hidden
   data (unavailable items, promotions, price changes) removed.
3. With every unavailable item of the task passed as an exclude (as if the agent had met them all), no
   plan meets every requirement: the forced compromise.
4. An include with a price: the plan keeps the item and charges the price given.
Then: input mistakes are all reported in one answer and nothing is planned; the tool is in the agent's
tool list and system prompt.
Run: python src/tests/test_plan_tool.py [tasks/task_00*.json ...]"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
sys.stdout.reconfigure(encoding="utf-8")

import plan_solver as PS
import planner as P
from booking_env import BookingEnv
from knowledge_base import KnowledgeBase
from strings_en import AGENT_SYSTEM_PROMPT
from tools_en import TOOL_SCHEMAS

kb = KnowledgeBase()


ROOM_ROW = {"own room": "own room", "double with": "double", "twin with": "twin", "family room with": "family room"}


def rows_of(group):
    """Every constraint of the group's tables turned into rows about the booking, as the agent has to write
    them (user, 2026-11-25: no row names a traveller): the lowest budget (every traveller pays the same share),
    the number of tickets of each seat type, and each room with its number of guests."""
    out, seats, rooms, budgets = [], {}, {}, []
    for u in group["users"]:
        for c in u["constraints"]:
            if c["field"] == P.BUDGET:
                budgets.append(float(c["value"]))
                continue
            if c["field"] == P.SEAT:
                seats[c["value"]] = seats.get(c["value"], 0) + 1
                continue
            if c["field"] == P.ROOM:
                guests = frozenset([u["name"]] + list(c.get("value") or []))
                rooms[guests] = ROOM_ROW[c["operator"]]          # two travellers' rows on one room: one room
                continue
            r = {"field": c["field"], "operator": c["operator"]}
            if c["field"] == P.ATT_SPECIFIC:
                r["value"] = kb.row("attraction", c["key"])["id"]
            elif c["field"] != P.PACE:
                r["value"] = c["value"]
            for k in ("city", "leg"):
                if c.get(k):
                    r[k] = c[k]
            out.append(r)
    if budgets:
        out.append({"field": "budget", "operator": "at most", "value": min(budgets)})
    out += [{"field": "seat", "operator": t, "value": k} for t, k in seats.items()]
    out += [{"field": "room", "operator": op, "value": len(guests)} for guests, op in rooms.items()]
    return out


def excludes_of(blocked, n):
    """The task's unavailable items as the agent would write them after meeting each failure."""
    out = []
    for s in PS.exclusions_from_blocked(blocked, n):
        e = {"kind": s["kind"], "id": s["key"] if s["kind"] == "flight" else kb.row(s["kind"], s["key"])["id"],
             "dates": s["dates"]}
        for k in ("room_type", "start_time"):
            if s.get(k):
                e[k] = s[k]
        out.append(e)
    return out


def total_of(text):
    return float(re.search(r"\$([\d,]+\.\d\d) in all", text).group(1).replace(",", ""))


def call(env, args):
    """The tool's answer without its last line, the time (2026-11-30): it depends on the calls made before."""
    text, time_line = env.call("plan_trip", args).rsplit("\n", 1)
    assert time_line.startswith("[This call took 5 min. Time now: "), time_line
    return text, env.events[-1]["outcome"]


for path in sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(HERE), "tasks", "task_*.json"))):
    task = json.load(open(path, encoding="utf-8"))
    tid = task["task_id"]
    env = BookingEnv(task, kb)
    bare = BookingEnv(dict(task, hidden={}), kb)
    for g in task["groups"]:
        gid, n = g["group_id"], len(g["users"])
        rows = rows_of(g)

        # 1. the plan, at the solver's cost
        text, out = call(env, {"group": gid, "constraints": rows})
        assert out == "planned", (tid, gid, out, text)
        ref = PS.solve(kb, g)
        assert abs(total_of(text) - ref["cost"]) < 0.005, (tid, gid, total_of(text), ref["cost"])
        assert "Per person:" in text and not any(m["name"] in text for m in g["users"]), (tid, gid, "the plan names travellers")

        # 2. no hidden data used
        text2, _ = call(bare, {"group": gid, "constraints": rows})
        assert text2 == text, (tid, gid, "the tool's answer depends on hidden data")

        # 3. everything unavailable passed as exclude: no plan meets every requirement
        text3, out3 = call(env, {"group": gid, "constraints": rows, "exclude": excludes_of(task["hidden"]["blocked"], n)})
        assert out3 == "no_plan", (tid, gid, out3, text3[:300])

        # 4. a booked flight with the price paid
        f = next(it for it in ref["plan"] if it["kind"] == "flight")
        # (paid below the search price: with the budgets an equal split, 2026-11-25, a dearer price may break one)
        paid = round(f["price"] * 0.9, 2)
        text4, out4 = call(env, {"group": gid, "constraints": rows,
                                 "include": [{"kind": "flight", "id": f["key"], "date": f["date"], "price": paid}]})
        assert out4 == "planned" and f["key"] in text4 and f"${paid:,.2f}" in text4, (tid, gid, out4)
        assert total_of(text4) <= total_of(text) - (f["price"] - paid) + 0.005, (tid, gid)
        print(f"{tid} {gid}: plan ${total_of(text):,.2f} as the solver's, the same without hidden data, "
              f"no plan with every failure excluded, include kept at ${paid:,.2f}", flush=True)

# input mistakes: all reported together, nothing planned
task = json.load(open(sorted(glob.glob(os.path.join(os.path.dirname(HERE), "tasks", "task_*.json")))[0], encoding="utf-8"))
env, g = BookingEnv(task, kb), task["groups"][0]
someone = g["users"][0]["name"]
bad = [{"field": "hotel colour", "operator": "is", "value": "blue"},
       {"field": "hotel rating", "operator": "at most", "value": 9},
       {"field": "budget", "operator": "at most", "value": 900, "traveller": someone},
       {"field": "flight times", "operator": "not before", "value": "2027-06-31 07:30"},
       {"field": "hotel amenities", "operator": "must have", "value": "Free Wifi"},
       {"field": "seat", "operator": "window", "value": 0},
       {"field": "hotel stars", "operator": "at least", "value": 4, "city": "Atlantis"},
       {"field": "specific attractions", "operator": "must visit", "value": "A-XXX-1"},
       {"field": "room", "operator": "double", "value": 3}]
text, out = call(env, {"group": g["group_id"], "constraints": bad,
                       "exclude": [{"kind": "boat", "id": "X"}, {"kind": "hotel"}],
                       "include": [{"kind": "flight", "id": "ZZ 0000"}]})
assert out == "invalid", out
for where in ["constraints[1]", "constraints[2]", "constraints[3]", "constraints[4]", "constraints[5]", "constraints[6]",
              "constraints[7]", "constraints[8]", "constraints[9]", "exclude[1]", "exclude[2]", "include[1]"]:
    assert where in text, (where, text)
n = len(g["users"])
text, out = call(env, {"group": g["group_id"], "constraints": [{"field": "seat", "operator": "aisle", "value": n},
                                                              {"field": "seat", "operator": "window"}]})
assert out == "invalid" and "tickets with a seat type" in text, text
print("Input mistakes: all 12 reported in one answer, nothing planned; more seat tickets than travellers refused.")

# a flight-times row with a date (user, 2026-11-25): it holds for that leg's flight, on whatever date the plan puts it
rows = rows_of(g)
ref = PS.solve(kb, g)
f = sorted((it for it in ref["plan"] if it["kind"] == "flight"), key=lambda it: it["date"])[1]
frow = kb.row("flight", f["key"])
leg = f"{frow['departure_city']}→{frow['arrival_city']}"
moment = f"{f['date']} {frow['departure_time']}"
text, out = call(env, {"group": g["group_id"], "constraints": rows + [{"field": "flight times", "operator": "not before",
                                                                    "value": moment, "leg": leg}]})
assert out == "planned" and abs(total_of(text) - ref["cost"]) < 0.005, (out, text[:300])   # the plan's own flight still fits
t = min(P.minutes(frow["departure_time"]) + 60, 23 * 60 + 59)
later = f"{f['date']} {t // 60:02d}:{t % 60:02d}"
text, out = call(env, {"group": g["group_id"], "constraints": rows + [{"field": "flight times", "operator": "not before",
                                                                    "value": later, "leg": leg}]})
if out == "planned":
    line = next((l for l in text.splitlines() if " · flight " in l
                 and l.split(" · ")[2].startswith(frow["departure_city"] + " ")), None)
    if line is not None:                     # the leg is in the new plan's route
        day, dep = line.split(" · ")[0], line.split(" · ")[2].split(" → ")[0].split()[-1]
        assert f"{day} {dep}" >= later, (line, later)
print(f"Flight times with a date: {leg} not before {moment} keeps the plan; not before {later}: {out}.")

assert any(t["function"]["name"] == "plan_trip" for t in TOOL_SCHEMAS) and "plan_trip" in AGENT_SYSTEM_PROMPT
print("All checks passed.")

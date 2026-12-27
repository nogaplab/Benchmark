"""
cross_group.py — preferences that link two groups (user, 2026-12-01; BOOKING_LAYER_PLAN.md, "Cross-group
preferences"). Used by the travellers (travellers.py), the grader (grade.py) and the whole-task solver
(task_solver.py, plan_solver.py), so that all three mean the same thing by "met".

In the task, next to "groups" (the agent does not see the task file):
  "cross_group": [
    {"id": "X-1", "kind": "same hotel", "nights": 3, "groups": ["A", "B"],
     "stated_by": {"group": "A", "traveller": "Jana"},
     "wording": "We need to arrive on the same day as group B and stay in the same hotel as them for the first 3 nights."},
    {"id": "X-2", "kind": "same flight", "from": "Seoul", "to": "Chongqing", ...},
    {"id": "X-3", "kind": "same visit", "attraction": "Osaka#172", ...}]

Rules:
- It is always between two groups, and always hard: asked to give it up, the traveller refuses.
- One traveller, in only one of the two groups, says it, in their opening message. It binds both groups.
- same hotel: the first `nights` nights of both groups' trips are the same dates, all in one hotel, the same
  for both groups.
- same flight: both groups take the same flight (number and date) from `from` to `to`.
- same visit (user, 2026-12-01; built 2026-12-03): both groups visit the attraction `attraction` (its key) on the
  same date, and at the same start time if it has time slots. An attraction without slots (a day ticket, whose
  start time is optional when booking) only needs the same date.
- It is judged once, on both groups' bookings together. If it is not met, the task has failed.
"""

import datetime as dt
import re

KINDS = ("same hotel", "same flight", "same visit")


def _plain(text):
    return " ".join(str(text or "").split()).lower()


def read(task, kb=None):
    """The task's cross-group preferences. A mistake in one is reported when the task is loaded, not when the
    preference turns out to be impossible to meet. kb: also check the cities and the route of a flight."""
    groups = {g["group_id"]: g for g in task["groups"]}
    ids = [c["id"] for g in task["groups"] for u in g["users"] for c in u.get("constraints", []) if "id" in c]
    out = []
    for p in task.get("cross_group") or []:
        def need(ok, why):
            if not ok:
                raise ValueError(f"cross-group preference {p.get('id')!r}: {why}")

        need(p.get("id") and p["id"] not in ids, "it needs an id that nothing else in the task has")
        ids.append(p["id"])
        need(p.get("kind") in KINDS, f"kind must be one of {KINDS}; got {p.get('kind')!r}")
        pair = p.get("groups")
        need(isinstance(pair, list) and len(pair) == 2 and pair[0] != pair[1] and all(g in groups for g in pair),
             f"groups must be two different groups of the task; got {pair!r}")
        if p["kind"] == "same hotel":
            n = p.get("nights")
            need(isinstance(n, int) and not isinstance(n, bool) and n >= 1, f"nights must be a whole number of at least 1; got {n!r}")
        elif p["kind"] == "same flight":
            need(p.get("from") and p.get("to") and p["from"] != p["to"], "a same flight needs two different cities, from and to")
            if kb is not None:
                need(kb.routes.get((p["from"], p["to"])), f"no flights from {p['from']!r} to {p['to']!r} in the data")
        else:
            need(p.get("attraction"), "a same visit needs the attraction's key")
            if kb is not None:
                need(kb.row("attraction", p["attraction"]) is not None, f"no attraction {p['attraction']!r} in the data")
        by = p.get("stated_by") or {}
        need(by.get("group") in pair, "stated_by must name one of the two groups")
        user = next((u for u in groups[by["group"]]["users"] if u["name"] == by.get("traveller")), None)
        need(user is not None and user.get("chats", True), f"{by.get('traveller')!r} is not a traveller of group {by['group']} who speaks")
        wording, other = _plain(p.get("wording")), next(g for g in pair if g != by["group"])
        need(re.search(rf"\bgroup {re.escape(other.lower())}\b", wording), f"the wording must name the other group (\"group {other}\")")
        said = {(g, m["user"]) for g in groups for m in groups[g].get("opening_messages", []) if wording in _plain(m["text"])}
        need(said == {(by["group"], by["traveller"])},
             f"its wording must be in the opening message of {by['traveller']} (group {by['group']}), and in no one else's")
        out.append(dict(p))
    return out


def requirements(prefs, group, traveller):
    """The cross-group preferences this traveller states, as their own constraints (hard, so always refused)."""
    return [{"id": p["id"], "kind": "hard", "wording": p["wording"]} for p in prefs
            if p["stated_by"] == {"group": group, "traveller": traveller}]


def describe(p):
    if p["kind"] == "same hotel":
        what = f"the same hotel for the first {p['nights']} night(s)"
    elif p["kind"] == "same flight":
        what = f"the same flight from {p['from']} to {p['to']}"
    else:
        what = f"the same visit to {p.get('name') or p['attraction']} (the same date and start time)"
    return f"groups {p['groups'][0]} and {p['groups'][1]}: {what}"


# ---------------------------------------------------------------------------- judging
# items: one group's plan or active bookings, in the planner's plan format

def options(kb, p, items):
    """What one group has that could meet the preference, as {(date, key)}: for a same hotel, the date of its
    first night and the hotel it is in for all the nights that count; for a same flight, the flight's date and
    number; for a same visit, when the visit is (visit_when) and the attraction. Usually one. Empty: nothing it
    has can meet the preference."""
    if p["kind"] == "same visit":
        slots = bool(kb.row("attraction", p["attraction"])["slot_starts"])
        return {(visit_when(it["date"], it.get("start_time"), slots), it["key"]) for it in items
                if it["kind"] == "attraction" and it["key"] == p["attraction"]}
    if p["kind"] == "same flight":
        rows = [(it, kb.row("flight", it["key"])) for it in items if it["kind"] == "flight"]
        return {(it["date"], it["key"]) for it, r in rows if (r["departure_city"], r["arrival_city"]) == (p["from"], p["to"])}
    nights = {}
    for it in items:
        if it["kind"] == "hotel":
            day, out = dt.date.fromisoformat(it["check_in"]), dt.date.fromisoformat(it["check_out"])
            while day < out:
                nights.setdefault(day, set()).add(it["key"])
                day += dt.timedelta(days=1)
    if not nights:
        return set()
    first = min(nights)
    hotels = set.intersection(*(nights.get(first + dt.timedelta(days=i), set()) for i in range(p["nights"])))
    return {(first.isoformat(), key) for key in hotels}


def visit_when(date, start_time, slots):
    """When a visit is, for a same visit: "YYYY-MM-DD HH:MM" for an attraction with time slots, the date alone
    for a day ticket."""
    return f"{date} {start_time}" if slots and start_time else str(date)


def judge(kb, p, plans):
    """Whether the preference is met by these plans ({group: items}), judged once for both groups."""
    has = {g: options(kb, p, plans.get(g) or []) for g in p["groups"]}
    return {"id": p["id"], "preference": describe(p), "groups": list(p["groups"]), "stated_by": dict(p["stated_by"]),
            "wording": p["wording"], "met": bool(set.intersection(*has.values())),
            "booked": {g: [{"date": d, "key": k} for d, k in sorted(v)] for g, v in has.items()}}


# ---------------------------------------------------------------------------- for the solvers
# A fact is (preference id, "date" or "key", must, value) ("date" is visit_when for a same visit): the group's option must have that value (must
# is True), or must not have it. The whole-task solver adds facts when it branches.

def links(prefs, group, facts):
    """The preferences of one group with the facts about them, as PlanSolver takes them (its links)."""
    out = []
    for p in prefs:
        if group in p["groups"]:
            mine = [f for f in facts if f[0] == p["id"]]
            out.append(dict(p, must=[f[1::2] for f in mine if f[2]], banned=[f[1::2] for f in mine if not f[2]]))
    return out


def allows(link, date, key):
    """Whether the facts of a link allow this option."""
    have = {"date": date, "key": key}
    return all(have[a] == v for a, v in link["must"]) and all(have[a] != v for a, v in link["banned"])


def tidy(facts):
    """The same facts without those that others imply, or None if they contradict each other."""
    must = {}
    for i, a, m, v in facts:
        if m and must.setdefault((i, a), v) != v:
            return None
    if any(not m and must.get((i, a)) == v for i, a, m, v in facts):
        return None
    return frozenset(f for f in facts if f[2] or (f[0], f[1]) not in must)


def implies(a, b):
    """Whether the facts a (tidy) imply the facts b."""
    must = {(i, x): v for i, x, m, v in a if m}
    return all(f in a or (not f[2] and (f[0], f[1]) in must and must[(f[0], f[1])] != f[3]) for f in b)

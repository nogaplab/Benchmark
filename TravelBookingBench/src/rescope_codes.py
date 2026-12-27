"""
rescope_codes.py — a new version of a task of 008-013 whose promo codes are for chains, airlines, attraction types or
car companies instead of a whole kind of booking in a city (user, 2026-12-10: "a city wide promo code is too wide";
"for the existing tasks, try to keep the same structure of chains and links with the promo codes, so that a promo
code earned can be used for the same things that were supposed to be booked now. make sure it is not too obvious- it
is ok for a promo code to give the promotion for several chains at once, and if it does, some should be relevant and
other not ... save them in a task_0xx_new").

What changes, per code (what earns a code is not changed, so who earns it and when stays the same):
- for visits in a city: 2 of the 4 attraction types (user, 2026-12-10: "maybe go down to half (so try to use 2 out of
  4 instead)"; "I need it to run with the changes"): the types the first reference used the code on, less the one it
  used least; types never used: two of them at random. The first reference no longer gets those visits' discount, so
  the reference is built again with light_reference.py (the floor from exact solves of the clusters, then the
  limits and the replay); the structure stays. --three-types: the first version of 2026-12-10, with every type the
  first reference used (3 of the 4), whose reference is the first one, replayed;
- for hotels in a city: the chains of the hotels the reference uses it on, plus one or two other chains of that city.
  A hotel the reference uses it on that is in no chain is put in a chain for this task only ("data_changes"): one that
  no requirement of the task names, with the brand that fits its stars;
- for flights from a city: the airlines of the flights the reference uses it on, plus two or three other airlines
  leaving that city;
- for one airline: that airline plus two that fly from or to the task's cities but on none of the routes between them;
- the decoys: a hotel decoy for two chains with no hotel in any city of the task (one of them in the groups' home
  city), and an airline decoy for two airlines on none of the task's routes, in place of the old decoys (hotels in
  Sapporo, visits in Seoul), which the city name alone gave away. Decoys are named like the other codes.

Why the reference would stay the cheapest without solving again (holds for --three-types; with 2 types it holds for
every code but the attraction codes, which is why the reference is built again): every new scope that can reach an item a group could book
is part of the old one (the same city, the same kind), so no plan gets cheaper than before, and every use of the
reference is still covered, so the reference costs the same. The added airlines and the decoys reach no item any group
can book (checked here), and the chain a hotel is put in is named by no requirement, so no requirement's outcome moves.
Prices at booking and seat rows stay the same: the new task is seeded with the old task's ID ("seed_id").

  python src/rescope_codes.py 008 [009 ...]     writes manual_tasks/task_0xx_new/task_0xx_new.json, replays the
                                                reference and checks the task (python src/light_task_md.py writes the .md)
"""

import copy
import csv
import json
import os
import random
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from knowledge_base import DATA_DIR, KnowledgeBase
from promo_rules import or_list, rule_matches

DATE = "2026-12-10"
THREE_TYPES = False     # --three-types: the first version of 2026-12-10 (every type the first reference used a code on)
TYPES = ["Historic Site/Landmark", "Museum/Art Gallery", "Nature/Scenery/Park", "Theme Park/Amusement Park"]


def brands():
    """chain -> [(brand, lowest stars, highest stars, continents)]"""
    out = {}
    with open(os.path.join(DATA_DIR, "hotel_chains.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            lo, hi = (float(x) for x in r["stars"].split("-"))
            out.setdefault(r["chain"], []).append((r["brand"], lo, hi, r["continents"].split()))
    return out


def named_chains(task):
    """Every chain or brand a requirement of the task names (in any field of any requirement, the in-return conditions too)."""
    out = set()

    def walk(x):
        if isinstance(x, dict):
            if x.get("field") == "hotel chain":
                v = x.get("value")
                out.update(v if isinstance(v, list) else [v])
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(task["groups"])
    return {str(v) for v in out}


def item_of(kb, booking):
    if re.match(r"^[A-Z0-9]{2} \d+$", booking):
        return "flight", kb.row("flight", booking)
    return kb.item(booking)


def attrs(kind, row):
    import plan_solver
    return plan_solver.PlanSolver.attrs(kind, row)


def rescope(no, src=None, dst=None):
    """src and dst (build_knob_tasks.py, 2026-12-12): another task file than manual_tasks/task_<no>, written to dst under
    the same task id (it is not a new version of a task that was run, so it keeps its name)."""
    src = src or os.path.join(ROOT, "manual_tasks", f"task_{no}", f"task_{no}.json")
    task = json.load(open(src, encoding="utf-8"))
    old = copy.deepcopy(task)
    h = task["hidden"]
    rnd = random.Random(f"rescope-{no}")
    kb = KnowledgeBase()
    B = brands()
    named = named_chains(task)
    cities = sorted({c for g in task["groups"] for c in g["cities"]})
    homes = sorted({g["departure_city"] for g in task["groups"]})
    places = set(cities) | set(homes)
    # the continents of the task's cities: only chains that work there are put on a hotel or used as a decoy
    cont_of = {f["arrival_city"]: f["arrival_airport_continent"] for f in kb.flights if f["arrival_city"] in cities}
    conts = set(cont_of.values())
    routes = {(f["departure_city"], f["arrival_city"]) for f in kb.flights
              if f["departure_city"] in places and f["arrival_city"] in places}
    near = {f["airline_code"] for f in kb.flights if f["departure_city"] in places or f["arrival_city"] in places}
    on_routes = {f["airline_code"] for f in kb.flights if (f["departure_city"], f["arrival_city"]) in routes}
    off_route = sorted(near - on_routes)          # airlines seen at the task's airports, on none of its routes

    uses = {}
    for b in h["reference"]["booking_order"]:
        if b.get("code"):
            kind, row = item_of(kb, b["booking"])
            uses.setdefault(b["code"], []).append((kind, row))

    changes, notes, renames, dropped = [], {}, {}, {}
    taken_extra = set()

    def chains_in(city, view):
        return sorted({r["chain"] for r in view.items("hotel", city) if r["chain"]})

    for p in h["promotions"]:
        code, a = p["code"], dict(p["applies_to"])
        design = next(d for d in h["codes_design"] if d["code"] == code)
        mine = uses.get(code, [])
        if design["role"] == "decoy":
            continue
        if a["kind"] == "attraction":
            count = {}
            for k, r in mine:
                count[r["type"]] = count.get(r["type"], 0) + 1
            used = sorted(count)
            if not used:
                scope = sorted(rnd.sample(TYPES[:3], 2))
                notes[code] = f"tickets for {or_list(scope)} attractions in {a['city']}; the first reference did not use it"
            elif THREE_TYPES or len(used) <= 2:
                scope = used
                notes[code] = f"tickets for {or_list(scope)} attractions in {a['city']}; the types of every visit the first reference used it on"
            else:       # 2 of the 4 types (user, 2026-12-10): the type the first reference used it on least is left out
                drop = min(used, key=lambda t_: (count[t_], t_))
                scope = [t_ for t_ in used if t_ != drop]
                dropped[code] = drop
                notes[code] = (f"tickets for {or_list(scope)} attractions in {a['city']}; the first reference also used it on "
                               f"{count[drop]} {drop} visit(s), left out here (2 of the 4 types), so the reference is built again")
            p["applies_to"] = {"kind": "attraction", "city": a["city"], "type": scope}
        elif a["kind"] == "hotel":
            city = a["city"]
            here = chains_in(city, kb)
            used, put = set(), []
            done = {c["key"]: c["set"]["chain"] for c in changes}
            for k, r in mine:
                if r["chain"] or r["key"] in done:
                    used.add(r["chain"] or done[r["key"]])
                    if r["key"] in done:
                        put.append(f"{r['id']} → {done[r['key']]}")
                    continue
                star = float(r["star"])
                fits = [(c, br) for c in sorted(B) if c not in named and not any(n in named for n, *_ in B[c])
                        for br, lo, hi, cont in B[c] if lo <= star <= hi and cont_of[city] in cont]
                fits.sort(key=lambda x: (x[0] not in here, x[0] not in used, x[0]))     # a chain of the city first
                c, br = fits[0]
                used.add(c)
                changes.append({"kind": "hotel", "key": r["key"], "set": {"chain": c, "brand": br},
                                "why": f"{r['name']} ({r['id']}, {r['star']} stars) has no chain; code {code} is for chains, and the "
                                       f"reference uses it on this hotel, so it is put in {c} ({br}) for this task; no requirement "
                                       f"of the task names {c}"})
                put.append(f"{r['id']} → {c}")
                done[r["key"]] = c
            others = [c for c in here if c not in used]
            extra = sorted(rnd.sample(others, min(len(others), rnd.choice([1, 2]))))
            scope = sorted(used | set(extra))
            p["applies_to"] = {"kind": "hotel", "city": city, "chain": scope}
            notes[code] = (f"stays at {or_list(scope)} hotels in {city}: {or_list(sorted(used))} for the reference's hotels"
                           + (f" ({'; '.join(dict.fromkeys(put))} for this task)" if put else "") + f", and {or_list(extra)} besides")
        elif a["kind"] == "flight" and a.get("city"):
            city = a["city"]
            used = sorted({r["airline_code"] for k, r in mine})
            leaving = sorted({f["airline_code"] for f in kb.flights if f["departure_city"] == city} - set(used))
            extra = sorted(rnd.sample(leaving, min(len(leaving), rnd.choice([2, 3]))))
            scope = sorted(set(used) | set(extra))
            p["applies_to"] = {"kind": "flight", "city": city, "airline": scope}
            notes[code] = (f"{or_list(scope)} flights from {city}: {or_list(used)} for the reference's flights, "
                           f"{or_list(extra)} besides (other flights leaving {city})")
        elif a["kind"] == "flight" and a.get("airline"):
            pool = [x for x in off_route if x not in taken_extra and x != a["airline"]]
            extra = sorted(rnd.sample(pool, 2))
            taken_extra.update(extra)
            scope = sorted({a["airline"], *extra})
            p["applies_to"] = {"kind": "flight", "airline": scope}
            notes[code] = (f"{or_list(scope)} flights: {a['airline']} for the reference's flights; {or_list(extra)} fly "
                           f"from or to the task's cities, but on none of the routes between them")
            if re.search(r"DRIVE[A-Z0-9]{2}$", code):
                renames[code] = code[:-2] + str(round(p["discount"] * 100))
        else:
            raise ValueError(f"code {code}: no rule for {a}")

    # the decoys, after the data changes (a chain a hotel was put in is in a task city now)
    view = kb.for_task({"data_changes": changes})
    in_cities = {r["chain"] for c in cities for r in view.items("hotel", c) if r["chain"]}
    at_home = {r["chain"] for c in homes for r in view.items("hotel", c) if r["chain"]}
    for p in h["promotions"]:
        code, design = p["code"], next(d for d in h["codes_design"] if d["code"] == p["code"])
        if design["role"] != "decoy":
            continue
        pct = round(p["discount"] * 100)
        if p["earned_by"]["kind"] == "flight":       # earned by a flight: a hotel decoy; otherwise an airline decoy
            pool = [c for c in sorted(B) if c not in in_cities and any(conts & set(x[3]) for x in B[c])]
            home = [c for c in pool if c in at_home] or pool
            first = rnd.choice(home)
            second = rnd.choice([c for c in pool if c != first])
            scope = sorted([first, second])
            p["applies_to"] = {"kind": "hotel", "chain": scope}
            home_cities = [c for c in homes if first in chains_in(c, view)]
            notes[code] = (f"decoy: stays at {or_list(scope)} hotels; neither chain has a hotel in {or_list(cities)}"
                           + (f" ({first} has hotels in {or_list(home_cities)}, where the groups live)" if home_cities else "")
                           + ", so no group can use it; only a search by chain shows that")
            renames[code] = re.sub(r"SAPPORO", "STAY", code)
        else:
            pool = [x for x in off_route if x not in taken_extra]
            scope = sorted(rnd.sample(pool, 2))
            taken_extra.update(scope)
            p["applies_to"] = {"kind": "flight", "airline": scope}
            notes[code] = (f"decoy: {or_list(scope)} flights; both fly from or to the task's cities, but on none of the "
                           f"routes between them, so no group can use it; only a search shows that")
            renames[code] = re.sub(r"SEOUL", "DRIVE", code)

    for d in h["codes_design"]:
        d["scope"] = notes[d["code"]]
        d["why"] = d["why"] + f". New scope ({DATE}): " + notes[d["code"]]

    # checks: every reference use still covered; every scope that reaches a bookable item lies inside the old one
    problems = []
    view = kb.for_task({"data_changes": changes})
    olds = {p["code"]: p["applies_to"] for p in old["hidden"]["promotions"]}
    for p in h["promotions"]:
        for k, r in uses.get(p["code"], []):
            r2 = view.row(k, r["flight_number"] if k == "flight" else r["key"])
            if k == "attraction" and r2["type"] == dropped.get(p["code"]):
                continue        # left out on purpose; the reference is built again
            if not rule_matches(p["applies_to"], attrs(k, r2)):
                problems.append(f"{p['code']}: the reference use {r2.get('id') or r2.get('flight_number')} is not covered")
        kind = p["applies_to"]["kind"]
        if kind == "flight":
            reach = [f for f in kb.flights if (f["departure_city"], f["arrival_city"]) in routes]
        else:
            reach = [r for c in cities for r in view.items(kind, c)]
        for r in reach:
            a = attrs(kind, r)
            if rule_matches(p["applies_to"], a) and not rule_matches(olds[p["code"]], a):
                problems.append(f"{p['code']}: reaches {a['key']}, which the old code did not")
    for c in changes:
        if c["set"]["chain"] in named or c["set"]["brand"] in named:
            problems.append(f"data change {c['key']}: a requirement names {c['set']['chain']}")
    if problems:
        raise SystemExit(f"task {no}: " + "; ".join(problems))

    names = [renames.get(p["code"], p["code"]) for p in h["promotions"]]
    assert len(set(names)) == len(names), names
    text = json.dumps(task, ensure_ascii=False)
    for a_, b_ in renames.items():
        text = re.sub(rf"\b{re.escape(a_)}\b", b_, text)
    task = json.loads(text)
    new = f"{no}_new"
    task = {"task_id": old["task_id"] if dst else f"manual_task_{new}", "seed_id": old["task_id"],
            **{k: v for k, v in task.items() if k != "task_id"}}
    task["data_changes"] = changes
    task["hidden"]["rescoped"] = {
        "date": DATE, "from": "the first build of this task" if dst else f"manual_tasks/task_{no}/task_{no}.json", "by": "src/rescope_codes.py",
        "asked": "user, 2026-12-10: codes for chains, airlines, attraction types or companies, not whole cities; the same "
                 "structure and uses; several chains at once, some relevant and some not",
        "renamed": renames, "scopes": notes, "data_changes": len(changes),
        "attraction_types": (3 if THREE_TYPES else 2),
        "attraction_types_asked": "user, 2026-12-10: 'maybe go down to half (so try to use 2 out of 4 instead)'; "
                                  "'I need it to run with the changes'",
        "types_left_out": dropped}
    out_dir = os.path.dirname(dst) if dst else os.path.join(ROOT, "manual_tasks", f"task_{new}")
    os.makedirs(out_dir, exist_ok=True)
    path = dst or os.path.join(out_dir, f"task_{new}.json")
    json.dump(task, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"task {no}: written {path}; {len(changes)} data change(s); renamed {renames}")
    for c, n in notes.items():
        print(f"   {renames.get(c, c)}: {n}")
    return path


def main():
    global THREE_TYPES
    sys.stdout.reconfigure(encoding="utf-8")
    os.chdir(ROOT)
    import light_reference
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    THREE_TYPES = "--three-types" in sys.argv
    files = None
    if "--file" in sys.argv:        # --file <name> <src> <dst> <work folder>: one task file to another (build_knob_tasks.py)
        files, args = args[1:], args[:1]
    for no in args:
        path = rescope(no, *(files[:2] if files else ()))
        task = json.load(open(path, encoding="utf-8"))
        work = files[2] if files else tempfile.mkdtemp(prefix=f"rescope_{no}_new_")
        os.makedirs(work, exist_ok=True)
        if task["hidden"]["rescoped"]["types_left_out"]:
            # a code no longer covers some of the first reference's visits: the reference is built again, by design
            # (light_reference.py: the floor from exact solves of the clusters, the union checked, limits, replay)
            print(f"task {no}_new: building the reference again ({work})", flush=True)
            t2, plans, floor, clusters = light_reference.floor_and_union(path, 30)
            ans = light_reference.finish(path, t2, plans, floor, clusters, work)
            bad = light_reference.replay(path, ans, os.path.join(work, "replay"))
        else:
            bad = light_reference.replay(path, task["hidden"]["reference"], work)
        print(f"task {no}_new: replay {'went through' if not bad else 'WENT WRONG: ' + repr(bad)}")
        if bad and files:
            sys.exit(1)


if __name__ == "__main__":
    main()

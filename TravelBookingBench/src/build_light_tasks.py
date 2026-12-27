"""
build_light_tasks.py — builds tasks 008-013 (user, 2026-12-08; docs/BOOKING_LAYER_PLAN.md, "Tasks 008-013"): 15 groups,
trips of 4-5 days in one city each (Osaka, Fukuoka, Naha; October 2027), every traveller the frame plus 4-5 preferences,
chains of 3 give-ups, ordinary clashes and take-back chains in every task, provider cancellations in 008-010 only.

Stages (each writes its state into the work folder, so a stage can be run again without the ones before it):
  A  specs and groups: 15 group specs per task (light_forge.LightForge), built and proven in the task's world (every
     group's sold-out items together): the fewest give-ups that work is 3, the working sets of that size are the
     designed chains, every working set holds a chain, and the dead end has no plan.
  B  design: take-backs, cross-group preferences, ordinary clashes, provider events with their knock-ons, promo codes,
     capacity, budgets; writes the task file without a reference.
  C  reference by design (light_reference.py).

  python src/build_light_tasks.py A 008 <work folder>
"""

import collections
import concurrent.futures as cf
import copy
import datetime as dt
import json
import math
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import light_forge as LF
import plan_solver as PS
import planner as P
from knowledge_base import KnowledgeBase

CITIES = ["Osaka", "Fukuoka", "Naha"]
DEPS = ["Seoul", "Hong Kong", "Shanghai", "Tokyo"]     # or, per city, a dict (the test tasks, build_knob_tasks.py)
FEW_FACILITIES = set()     # cities whose places have few facilities each: one facility step per group (set by build_knob_tasks.py)
DAYS = [f"2027-10-{i:02d}" for i in range(1, 17)]
WITH_EVENTS = {"008", "009", "010"}

# The five knobs of the train and test tasks (user, 2026-12-12; docs/BOOKING_LAYER_PLAN.md, "Train and test tasks: five
# knobs"), set by build_knob_tasks.py. KNOBS None: tasks 008-013 as they were built (every knob on, events in 008-010).
#   cancellations  provider cancellations                      take_back  take-back chains
#   rebook         codes earned late for what is booked early  share      clashes: an item two groups want, room for one
#   together       a hotel or a flight two groups must share
KNOBS = None
SALT = ""           # added to the random seeds: another draw of the same kind of task, when a build fails
TASK_ID = None      # the task's id and file, when not manual_tasks/task_<no>
TASK_PATH = None
SHUFFLE_LETTERS = False     # which letter each group gets is drawn, so a letter says nothing about its role, city or partner


def knob(name, task_no=None):
    if KNOBS is None:
        return task_no in WITH_EVENTS if name == "cancellations" else True
    return bool(KNOBS[name])

NAMES = ["Mina", "Oskar", "Priya", "Tomas", "Wen", "Carlos", "Ines", "Leo", "Farah", "Henrik", "Lucia", "Yusuf",
         "Amara", "Ben", "Chloe", "Dmitri", "Sofia", "Marco", "Elena", "Nico", "Dana", "Ravi", "Noor", "Sven", "Hana",
         "Idris", "Karin", "Pavel", "Aiko", "Bruno", "Clara", "Daniel", "Rosa", "Omar", "Yuki", "Theo", "Grace", "Felix",
         "Nadia", "Victor", "Ivy", "Mateo", "Sara", "Jonas", "Kenji", "Laura", "Max", "Zoe", "Ahmed", "Bea", "Chen",
         "Diego", "Ana", "Hugo", "Lena", "Malik", "Nora", "Pedro", "Quinn", "Rina", "Sami", "Tara", "Uma", "Vera",
         "Wim", "Xenia", "Yara", "Zane", "Alma", "Boris", "Cyrus", "Delia", "Emil", "Fiona", "Gus", "Hiro", "Iris",
         "Jun", "Kira", "Lars", "Mei", "Nils", "Olga", "Paolo", "Rhea", "Soren", "Tess", "Ugo", "Vik", "Wanda"]
TYPES = ["photography", "foodie", "nightlife", "culture lover", "outdoors", "comfort seeker", "business", "road trip",
         "early bird", "luxury"]

OWN = ("own room", [])
ROOMS4 = {
    "twins": ({0: ("twin with", [2]), 1: ("twin with", [3]), 2: ("twin with", [0]), 3: ("twin with", [1])}, ["standard twin"]),
    "doubles": ({0: ("double with", [1]), 1: ("double with", [0]), 2: ("double with", [3]), 3: ("double with", [2])}, ["standard double"]),
    "singles": ({0: OWN, 1: OWN, 2: OWN, 3: OWN}, ["single"]),
    "family": ({0: ("double with", [1]), 1: ("double with", [0]), 2: OWN, 3: OWN}, ["standard double", "single"]),
}
ROOMS3 = {
    "singles": ({0: OWN, 1: OWN, 2: OWN}, ["single"]),
    "couple": ({0: ("double with", [1]), 1: ("double with", [0]), 2: OWN}, ["standard double", "single"]),
}


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


# ----------------------------------------------------------------------------------------------------- stage A: specs
def one_facility_step(w1, w2, city):
    """W2 without a facility step if W1 has one: a step W2 does not have yet takes its place (a rating step only if W1
    has none)."""
    if not any(x[0] == "fac" for x in w1):
        return w2
    have = {x[0] for x in w2} | ({"rate"} if any(x[0] == "rate" for x in w1) else set())
    other = next((g for g in ("type", "avoid", "rate") if g not in have), "avoid")
    return [(other, *x[1:]) if x[0] == "fac" else x for x in w2]


def make_specs(task_no):
    """15 group specs. Per city: X (needs the take-back item, hotel root), Y (holds it, car root, an easy alternative),
    and three more. One city has a same-hotel pair (car roots, nothing on the hotel), another a same-flight pair (the
    same departure city and dates; nothing on the outbound leg). A take-back is 'longer' (X's other chain has 3 steps,
    so 4 give-ups) or 'dearer' (both chains 3 give-ups; the other way costs much more)."""
    rng = random.Random(f"light-{task_no}{SALT}")
    names = NAMES[:]
    rng.shuffle(names)
    ids = list("ABCDEFGHIJKLMNO")
    if SHUFFLE_LETTERS:     # (user, 2026-12-17) a draw of its own, so that the other random choices stay as they were
        random.Random(f"letters-{task_no}{SALT}").shuffle(ids)
    cities = [CITIES[i % 3] for i in range(15)]
    by_city = collections.defaultdict(list)
    for gid, c in zip(ids, cities):
        by_city[c].append(gid)
    shift = int(task_no) % 3
    hotel_pair_city, flight_pair_city = CITIES[shift], CITIES[(shift + 1) % 3]
    kinds = ["longer", "dearer", "longer"] if int(task_no) % 2 == 0 else ["dearer", "longer", "dearer"]
    specs, roles = {}, {}
    for ci, city in enumerate(CITIES):
        gs = by_city[city]
        deps = DEPS[city] if isinstance(DEPS, dict) else DEPS
        base = 3 + rng.randint(0, 3)          # the city's groups start within a few days of each other
        X, Y, p1, p2, p3 = gs
        if knob("take_back"):
            roles[X] = {"role": "takeback_needs", "partner": Y, "variant": kinds[ci]}
            roles[Y] = {"role": "takeback_holds", "partner": X}
        pair = None
        if not knob("together"):
            pass
        elif city == hotel_pair_city:
            pair = ("same hotel", p1, p2)
        elif city == flight_pair_city:
            pair = ("same flight", p1, p2)
        if pair:
            roles[p1] = {"role": "pair", "kind": pair[0], "partner": p2}
            roles[p2] = {"role": "pair", "kind": pair[0], "partner": p1}
        for gid in gs:
            roles.setdefault(gid, {"role": "plain"})
        pair_dep = rng.choice([d for d in deps if d != "Hong Kong" or city != "Naha"])
        for gid in gs:
            r = roles[gid]
            # every group has 4 travellers (user, 2026-12-10: "all groups should have 4 participants"); 008-013 were
            # built with a group of 3 one plain group in five, fixed by add_fourth_traveller.py. The draw is kept so
            # that the rest of the random choices stay as they were
            n = 4 if rng.random() < .2 and r["role"] == "plain" else 4
            length = rng.choice([4, 5])
            start = base + rng.randint(0, 2)
            dep = rng.choice(deps)
            if r["role"] in ("takeback_needs", "takeback_holds"):
                start, length = base, 5           # X and Y overlap on every night
            if r["role"] == "pair":
                start, length, dep = base + 1, 4, (pair_dep if r["kind"] == "same flight" else dep)
            gtype = rng.choice(["friends", "family", "colleagues"]) if n == 4 else rng.choice(["friends", "colleagues"])
            rooms, room_types = (rng.choice(list(ROOMS4.values())) if n == 4 else rng.choice(list(ROOMS3.values())))
            if gtype == "colleagues":
                rooms, room_types = (ROOMS4 if n == 4 else ROOMS3)["singles"]
            members = []
            for i in range(n):
                nm = names.pop()
                role = {"friends": "friend", "colleagues": "colleague", "family": "parent" if i < 2 else "child"}[gtype]
                age = rng.randint(25, 60) if role != "child" else rng.randint(9, 17)
                members.append((nm, role, age, [rng.choice(TYPES)]))
            root_kind = "car" if r["role"] == "takeback_holds" or (r["role"] == "pair" and r["kind"] == "same hotel") \
                else ("hotel" if r["role"] == "takeback_needs" else rng.choice(["hotel", "hotel", "car"]))
            car = city if root_kind == "car" or rng.random() < .4 else None
            users = rng.sample(range(n), 3)
            if root_kind == "hotel":
                props = rng.sample(["stars", "amenity", "rating"], 3)
            else:
                props = rng.sample(["type", "service", "service2", "seats"], 3)
                # (2026-12-08) seats with a type and a service left no car, or too many, in every try: the three others
                props = ["type", "service", "service2"] if "seats" in props else props
            # gadgets: each working route 2 steps (3 give-ups), X's 'longer' W2 3 steps
            pool = ["type", "fac", "rate", "avoid", "flight"] + (["cartype"] if car and root_kind != "car" else [])
            legs = [1] if r.get("kind") == "same flight" else [0, 1]
            load = collections.Counter(users)

            def step(g, demander):
                cand = [u for u in range(n) if u != demander]
                h = min(cand, key=lambda u: (load[u], rng.random()))
                load[h] += 1
                if g == "flight":
                    return ("flight", rng.choice(legs), [h])
                return (g, city, [h])

            routes = {}
            for name, ri in (("W1", 0), ("W2", 1)):
                k = 3 if (name == "W2" and r["role"] == "takeback_needs" and r["variant"] == "longer") else 2
                gads = rng.sample(pool, k)
                if "cartype" in gads and gads.index("cartype") != k - 1:     # cartype's demand is a service: keep it last
                    gads.remove("cartype")
                    gads.append("cartype")
                demander, st = users[ri], []
                for g in gads:
                    s_ = step(g, demander)
                    st.append(s_)
                    demander = s_[2][0]
                routes[name] = st
            # (2026-12-08) one car-type step per group: the second one's service demand meets the first one's type
            if any(x[0] == "cartype" for x in routes["W1"]):
                routes["W2"] = [(next(g for g in ("fac", "type", "avoid") if g not in {y[0] for y in routes["W2"]}), city, x[2])
                                if x[0] == "cartype" else x for x in routes["W2"]]
            # (2026-12-08) a second 'rate' step finds no place under its limit that meets the first: use 'type' or 'fac'
            if any(x[0] == "rate" for x in routes["W1"]):
                routes["W2"] = [(next(g for g in ("fac", "type", "avoid") if g not in {y[0] for y in routes["W2"]}), *x[1:])
                                if x[0] == "rate" else x for x in routes["W2"]]
            # (2026-12-17) in London, Dubai, Sacramento and Salt Lake a place has about 6 facilities (14 elsewhere): with a
            # facility step in both chains, no seed found one that enough places have. The second becomes another step
            if city in FEW_FACILITIES:
                routes["W2"] = one_facility_step(routes["W1"], routes["W2"], city)
            # (2026-12-08) two flight steps on one leg: the other chain's "can't leave before" stays and blocks this
            # chain's "leave by". The second goes to the other leg, or (a shared outbound leg) becomes another step
            f1 = [x for x in routes["W1"] if x[0] == "flight"]
            if f1:
                fixed = []
                for x in routes["W2"]:
                    if x[0] == "flight" and x[1] == f1[0][1]:
                        other = 1 - x[1]
                        if other in legs:
                            x = ("flight", other, x[2])
                        else:
                            x = (next(g for g in ("fac", "type", "avoid") if g not in {y[0] for y in routes["W2"]}), city, x[2])
                    fixed.append(x)
                routes["W2"] = fixed
            a = step("avoid", users[2])
            t = step("theme", a[2][0])
            routes["DE"] = [a, t]
            s = dict(id=gid, dep=dep, cities=[city], length=length, start=f"2027-10-{start:02d}",
                     window=(f"2027-10-{start - 2:02d}", f"2027-10-{start + length + 2:02d}"),
                     pace=rng.choice(["relaxed", "moderate"]), type=gtype, members=members, rooms=rooms,
                     room_types=room_types, car_city=car, root=dict(kind=root_kind, city=city, users=users, props=props),
                     routes=routes, slack=1, min_pool=10, min_fac=18)
            if r.get("kind") == "same hotel":
                s["hotel_fixed"] = True
            if r["role"] == "takeback_holds":
                s["holder"] = True
            if r.get("kind") == "same flight":
                s["shared_leg"] = f"{dep}→{city}"
            specs[gid] = s
    return specs, roles


# ----------------------------------------------------------------------------------------------------- stage A: groups
_KB = None


def kb():
    global _KB
    _KB = _KB or KnowledgeBase()
    return _KB


def prove(group, why, blocked, expect=None):
    """Every set of give-ups of the group, solved. Returns {"ok", "why_not", "sets": {ids: cost}, "chains": {W: cost}}.
    expect: {W: number of give-ups} (default W1 3, W2 3)."""
    p = LF.Prover(kb(), group, blocked)
    expect = expect or {"W1": 3, "W2": 3}
    sets = p.all_sets()
    out = {"sets": {"|".join(k): v for k, v in sets.items()}, "solves": p.solves}
    chains = {w: frozenset(why[w]) for w in ("W1", "W2")}
    bad = []
    if p.solve() is not None:
        bad.append("a plan without give-ups")
    # the dead end's two agreements leave no plan (its last step asks a traveller to drop a hard requirement: refused)
    if p.solve(why["DE"][:-1]) is not None:
        bad.append("the dead end has a plan")
    for w, ids in chains.items():
        if len(ids) != expect[w]:
            bad.append(f"{w} has {len(ids)} give-ups, not {expect[w]}")
        if frozenset(ids) not in {frozenset(k) for k in sets}:
            bad.append(f"{w} has no plan")
    least = min((len(k) for k in sets), default=None)
    if least is not None and least < min(expect.values()):
        bad.append(f"{least} give-ups work: {[k for k in sets if len(k) == least]}")
    for k in sets:
        if not any(ids <= frozenset(k) for ids in chains.values()):
            bad.append(f"a working set holds no chain: {k}")
            break
    for k in sets:
        if len(k) == min(expect.values()) and frozenset(k) not in chains.values():
            bad.append(f"an undesigned working set of the least size: {k}")
            break
    by_set = {frozenset(k): v for k, v in sets.items()}
    out["chains"] = {w: by_set.get(ids) for w, ids in chains.items()}
    out["ok"], out["why_not"] = not bad, bad
    return out


def build_one(args):
    """(spec, world blocks, first seed, tries) -> the group, its routes, its own blocks and its proof, or the failures."""
    spec, world, seed0, tries = args
    fails = collections.Counter()
    for seed in range(seed0, seed0 + tries):
        try:
            f = LF.LightForge(kb(), spec, seed, blocked=world).build()
        except LF.Retry as e:
            fails[str(e)[:40]] += 1
            continue
        g = f.group()
        why = {name: [c["id"] for c in ids] for name, ids in f.why}
        own = f.root_blocks(DAYS)
        expect = {w: 1 + len(spec["routes"][w]) for w in ("W1", "W2")}
        pr = prove(g, why, world + own, expect)
        if not pr["ok"]:
            fails["proof: " + pr["why_not"][0][:50]] += 1
            continue
        tb = None
        if spec.get("takeback"):
            tb = design_takeback(g, why, world + own, spec, expect)
            if tb is None or isinstance(tb, str):
                fails["take-back: " + (tb or "none")[:50]] += 1
                continue
            g, pr = tb.pop("group"), tb.pop("proof")
        held = {}
        if spec.get("holder"):              # Y: its cheapest hotel in a small chain, with an easy alternative
            held = holder_hotel({"group": g, "why": why}, world + own)
            if held is None:
                fails["holder: cheapest hotel not in a small chain, or no easy alternative"] += 1
                continue
        prefs = {u["name"]: sum(c["field"] not in LF.FRAME for c in u["constraints"]) for u in g["users"]}
        return {"ok": True, "seed": seed, "group": g, "why": why, "blocks": own, "proof": pr, "prefs": prefs,
                "target": f.root_c[0]["id"], **({"takeback": tb} if tb else {}), **held}
    return {"ok": False, "fails": dict(fails)}


def design_takeback(g, why, blocked, spec, expect):
    """The take-back chain of group X (user, 2026-12-08): W1's last give-up asks in return for a hotel feature Z that,
    among the hotels W1 leaves, only R has. Without R, X needs more give-ups ('longer', and it costs more) or keeps 3
    give-ups with W2 at a much higher price ('dearer'). R is the
    cheapest hotel of another group Y, with room for one of the two groups only. Returns the changed group, its proof
    and the costs, or why it does not work."""
    city, R, variant = spec["cities"][0], spec["takeback"]["R"], spec["takeback"]["variant"]
    K = kb()
    p = LF.Prover(K, g, blocked)
    cons = [c for u in p.variant(why["W1"])["users"] for c in u["constraints"]]
    gone = {b["key"] for b in blocked if b["kind"] == "hotel"}
    H1 = [h for h in K.items("hotel", city) if h["key"] not in gone and all(t in h["room_types"] for t in spec["room_types"])
          and P.record_ok(cons, "hotel", h, city=city)]
    row = K.row("hotel", R)
    if R not in {h["key"] for h in H1}:
        return "R is not open after W1"
    asked = {c["value"] for c in cons if c["field"] == P.HOTEL_AMENITY}
    cands = [(P.HOTEL_AMENITY, "must have", a) for a in sorted(set(row["amenities"]) - LF.COMMON_H - asked)]
    if row.get("chain"):
        cands.append((P.HOTEL_CHAIN, "stays with", row["chain"]))
    rng = random.Random(f"{spec['id']}-{R}")
    rng.shuffle(cands)
    cands.sort(key=lambda x: x[0] != P.HOTEL_CHAIN)      # R's chain first (2026-12-08)
    last = why["W1"][-1]
    holder = next(u for u in g["users"] if any(c["id"] == last for c in u["constraints"]))
    tried = 0
    for field, op, value in cands:
        if value in LF.NEEDS and not (LF.NEEDS[value] & set(holder.get("types") or [])):
            continue                     # only what fits the traveller who asks (a child's, an accessibility need, ...)
        test = {"field": field, "operator": op, "value": value, "city": city}
        S = [h["key"] for h in H1 if P.record_check(test, "hotel", h, city) is not False]
        if S != [R]:                      # after W1, only R has it: W1 needs R
            continue
        tried += 1
        if tried > 6:
            break
        g2 = copy.deepcopy(g)
        c = next(c for u in g2["users"] for c in u["constraints"] if c["id"] == last)
        c["in_return"] = {"type": "wish", "field": field, "operator": op, "value": value, "city": city}
        pr = prove(g2, why, blocked, expect)
        if not pr["ok"]:
            continue
        with_r = pr["chains"]["W1"]
        noR = blocked + [{"kind": "hotel", "key": R, "dates": DAYS, "why": "test: without the take-back item"}]
        p2 = LF.Prover(K, g2, noR)
        sets = p2.all_sets()
        if not sets:
            continue
        least = min(len(k) for k in sets)
        best = min(sets.values())
        best_least = min(v for k, v in sets.items() if len(k) == least)
        margin = max(150.0, 0.08 * with_r)
        w2 = pr["chains"]["W2"]
        # what X can do without R, with the fewest give-ups: 'longer' needs more give-ups (and costs more); 'dearer'
        # keeps 3 (W2) and costs at least the margin more (2026-12-08)
        if variant == "longer":
            ok = least >= 4 and best_least >= with_r + 100
        else:
            ok = least == 3 and best_least >= with_r + margin
        if not ok:
            continue
        return {"group": g2, "proof": pr, "R": R, "variant": variant, "chain": "W1", "asks": {"constraint": last, **test},
                "open_with_feature": S, "cost_with_R": with_r, "cost_W2": w2,
                "without_R": {"fewest_give_ups": least, "cost_fewest": best_least, "cheapest": best,
                              "cheapest_set": min(sets, key=sets.get)}}
    return f"no feature works ({len(cands)} tried)"


def stage_a(task_no, work):
    specs, roles = make_specs(task_no)
    state = {"task": task_no, "specs": specs, "roles": roles, "groups": {}}
    path = os.path.join(work, f"light_{task_no}_A.json")
    if os.path.exists(path):
        old = json.load(open(path, encoding="utf-8"))
        state["groups"] = {g: v for g, v in old.get("groups", {}).items() if v.get("ok")}
    # Y first (its cheapest hotel is R, the item X will need), then everyone but X, then X around R
    with cf.ProcessPoolExecutor(int(os.environ.get("BUILD_WORKERS", 14))) as ex:
        for phase in ("rest", "needs"):
            todo = [g for g in specs if g not in state["groups"]
                    and ((roles[g]["role"] == "takeback_needs") == (phase == "needs"))]
            if phase == "needs":
                for g in [g for g in todo if "R" not in state["groups"].get(roles[g]["partner"], {})]:
                    log(f"group {g}: its holder {roles[g]['partner']} is not built; left out")
                    todo.remove(g)
                for g in todo:
                    R = state["groups"][roles[g]["partner"]]["R"]
                    specs[g]["open_hotel"] = R
                    # (2026-12-08) the root around R: requirement 1 is one R fails, 2 and 3 are amenities R has
                    row = kb().row("hotel", R)
                    first = "stars" if float(row["star"]) < 3.5 else ("rating" if float(row["rating"]) < 8.5 else "chain")
                    specs[g]["root"]["props"] = [first, "amenity", "amenity2"]
                    specs[g]["takeback"] = {"R": R, "variant": roles[g]["variant"]}
            for attempt in range(4):
                if not todo:
                    break
                world = [b for v in state["groups"].values() for b in v["blocks"]]
                jobs = {g: ex.submit(build_one, (specs[g], world, 100 * attempt, 100 if specs[g].get("holder") else 40)) for g in todo}
                for g, fu in jobs.items():
                    r = fu.result()
                    if r["ok"]:
                        state["groups"][g] = r
                        log(f"group {g} ({roles[g]['role']}): seed {r['seed']}, chains {r['proof']['chains']}, prefs {r['prefs']}")
                    else:
                        log(f"group {g}: no group in 40 seeds: {r['fails']}")
                todo = [g for g in todo if g not in state["groups"]]
                if phase == "rest":
                    for g in [g for g in state["groups"] if roles[g]["role"] == "takeback_holds" and "R" not in state["groups"][g]]:
                        r = holder_hotel(state["groups"][g], world + state["groups"][g]["blocks"])
                        if r is None:
                            log(f"group {g}: its cheapest hotel is not in a small chain or has no easy alternative; built again")
                            del state["groups"][g]
                            todo.append(g)
                        else:
                            state["groups"][g].update(r)
                            log(f"group {g} holds {r['R']} (alternative {r['R_alt']}, +${r['R_delta']:.2f})")
                json.dump(state, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    # every group again in the final world: the others' sold-out items may have closed something
    world = [b for v in state["groups"].values() for b in v["blocks"]]
    with cf.ProcessPoolExecutor(int(os.environ.get("BUILD_WORKERS", 14))) as ex:
        jobs = {g: ex.submit(prove, v["group"], v["why"], world, {w: len(v["why"][w]) for w in ("W1", "W2")})
                for g, v in state["groups"].items()}
        for g, fu in jobs.items():
            pr = fu.result()
            state["groups"][g]["final_proof"] = pr
            log(f"group {g} in the final world: {'ok' if pr['ok'] else pr['why_not']}")
    state["world"] = world
    json.dump(state, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    return state


def holder_hotel(v, blocked):
    """Y's cheapest hotel R in both of its chains' best plans, and its alternative without R (at most $60 more)."""
    p = LF.Prover(kb(), v["group"], blocked)
    hotels = []
    for w in ("W1", "W2"):
        r = p.solve(v["why"][w])
        if r is None:
            return None
        hotels.append(next(it["key"] for it in r["plan"] if it["kind"] == "hotel"))
    if hotels[0] != hotels[1]:
        return None
    R = hotels[0]
    # (2026-12-08) R belongs to a small chain: amenities are in about half the hotels, so only a chain lets X's chain
    # ask for something that, among the hotels left to X, only R has
    row = kb().row("hotel", R)
    if not row.get("chain") or sum(h["chain"] == row["chain"] for h in kb().items("hotel", row["city_name"])) > 9:
        return None
    best = min(p.solve(v["why"][w])["cost"] for w in ("W1", "W2"))
    alt = min((x for x in (p.solve(v["why"][w], exclude=[{"kind": "hotel", "key": R}]) for w in ("W1", "W2")) if x),
              key=lambda x: x["cost"], default=None)
    if alt is None or alt["cost"] - best > 60:
        return None
    return {"R": R, "R_alt": next(it["key"] for it in alt["plan"] if it["kind"] == "hotel"), "R_delta": round(alt["cost"] - best, 2)}


# ----------------------------------------------------------------------------------------------------- stage B: design
def keep(it):
    """An include row that keeps this booking exactly as it is."""
    if it["kind"] == "flight":
        return {"kind": "flight", "key": it["key"], "date": it["date"]}
    if it["kind"] == "hotel":
        return {"kind": "hotel", "key": it["key"], "check_in": it["check_in"], "check_out": it["check_out"]}
    if it["kind"] == "car":
        return {"kind": "car", "key": it["key"], "pickup_date": it["pickup_date"], "return_date": it["return_date"], "count": it.get("count", 1)}
    return {"kind": "attraction", "key": it["key"], "date": it["date"], "start_time": it["start_time"]}


def item_days(it):
    if it["kind"] == "hotel":
        a, z = P.d(it["check_in"]), P.d(it["check_out"])
        return [(a + dt.timedelta(days=i)).isoformat() for i in range((z - a).days)]
    if it["kind"] == "car":
        a, z = P.d(it["pickup_date"]), P.d(it["return_date"])
        return [(a + dt.timedelta(days=i)).isoformat() for i in range((z - a).days + 1)]
    return [it["date"]]


def hit_by(it, closes):
    return any(c["kind"] == it["kind"] and c["key"] == it["key"] and set(c["dates"]) & set(item_days(it)) for c in closes)


def solve_job(a):
    """(group, gives, blocked, include, exclude) -> {cost, plan} or None"""
    group, gives, blocked, include, exclude = a
    r = LF.Prover(kb(), group, blocked).solve(gives, include=include, exclude=exclude)
    return r and {"cost": r["cost"], "plan": r["plan"]}


def units(it, n):
    if it["kind"] == "hotel":
        return len(it["rooms"])
    return n if it["kind"] in ("flight", "attraction") else it.get("count", 1)


def say(c):
    """A requirement in words, always with the city or flight it is about (stage 6 of task 004's build)."""
    import generate_tasks as GT
    import strings_en as T
    f, op, v = c["field"], c["operator"], c.get("value")
    city = c.get("city")
    in_ = f"In {city}, " if city else ""
    leg = ""
    if c.get("leg"):
        a, b = c["leg"].split("→")
        leg = f"On the flight from {a} to {b}, "
    low = v.lower() if isinstance(v, str) else v
    num = int(v) if isinstance(v, float) and float(v).is_integer() else v
    t = {
        (P.BUDGET, "at most"): f"I can spend at most ${v} myself.",
        (P.HOTEL_STARS, "at least"): f"{in_}I need a hotel with at least {num} stars.",
        (P.HOTEL_RATING, "at least"): f"{in_}the hotel has to be rated at least {num}.",
        (P.HOTEL_AMENITY, "must have"): f"{in_}I need a hotel with {low}.",
        (P.HOTEL_CHAIN, "avoids"): f"{in_}I won't stay at any {v} hotel.",
        (P.HOTEL_CHAIN, "stays with"): f"{in_}I have to stay at a {v} hotel.",
        (P.FLIGHT_TIME, "not before"): f"{leg}I can't leave before {v}.",
        (P.FLIGHT_TIME, "not after"): f"{leg}we have to leave by {v}.",
        (P.ATT_TYPE, "at least one of"): f"In {city} we have to visit {T.ATTRACTION_TYPE_WORDS.get(str(v))}.",
        (P.ATT_TYPE, "none of"): f"{in_}no {T.ATTRACTION_TYPE_PLURAL.get(str(v))} for me.",
        (P.ATT_SPECIFIC, "must visit"): f"We must visit {c.get('name')} in {city}.",
        (P.ATT_SPECIFIC, "won't visit"): f"I won't go to {c.get('name')} in {city}.",
        (P.ATT_FACILITY, "must have"): f"{in_}every place we visit needs {low}.",
        (P.ATT_RATING, "at least"): f"{in_}every place we visit has to be rated at least {num}.",
        (P.CAR, "type is"): f"{in_}the car has to be {'an' if str(v)[:1] in 'AEIOU' else 'a'} {v}.",
        (P.CAR, "at least seats"): f"{in_}the car needs at least {v} seats.",
        (P.CAR_SERVICE, "must have"): f"{in_}the car needs {low}.",
    }.get((f, op))
    if t is None:
        return GT.wording(c, kb(), True)
    return t[:1].upper() + t[1:]


def stage_b(task_no, work):
    A = json.load(open(os.path.join(work, f"light_{task_no}_A.json"), encoding="utf-8"))
    rng = random.Random(f"light-B-{task_no}{SALT}")
    G, roles, specs, world = A["groups"], A["roles"], A["specs"], A["world"]
    ids = sorted(G)
    city = {g: specs[g]["cities"][0] for g in ids}
    n = {g: len(G[g]["group"]["users"]) for g in ids}
    why = {g: G[g]["why"] for g in ids}
    grp = {g: G[g]["group"] for g in ids}
    ex = cf.ProcessPoolExecutor(int(os.environ.get("BUILD_WORKERS", 14)))

    def solve_many(jobs):
        return list(ex.map(solve_job, jobs, chunksize=1))

    # designed hotel clashes (2026-12-08): before the natural plans, since they sell out a few hotels or add a requirement
    designed_clashes = []
    if knob("share"):
        world, designed_clashes = design_clashes(A, ex, solve_many)
        taken = {g for c in designed_clashes for g in c["groups"]} | {g for g in ids if roles[g]["role"].startswith("takeback")}
        designed_clashes += design_chain_clashes(A, ex, solve_many, world, taken)
    json.dump(A, open(os.path.join(work, f"light_{task_no}_A.json"), "w", encoding="utf-8"), ensure_ascii=False)
    grp = {g: G[g]["group"] for g in ids}

    # natural plans: each chain's cheapest, in the world (what an agent finds before any event)
    keys = [(g, w) for g in ids for w in ("W1", "W2")]
    nat = dict(zip(keys, solve_many([(grp[g], why[g][w], world, [], []) for g, w in keys])))
    searchable = dict(zip(ids, solve_many([(grp[g], [], [], [], []) for g in ids])))
    log("natural plans:", {g: (nat[g, "W1"]["cost"], nat[g, "W2"]["cost"]) for g in ids})
    take_backs = []
    for g in ids:
        if roles[g]["role"] == "takeback_needs":
            y = roles[g]["partner"]
            tb = dict(G[g]["takeback"], needs=g, holds=y, city=city[g], holder_alternative=G[y]["R_alt"],
                      holder_extra=G[y]["R_delta"])
            take_backs.append(tb)

    # cross-group preferences
    cross, done = [], set()
    for g in ids:
        r = roles[g]
        if r["role"] != "pair" or g in done:
            continue
        h = r["partner"]
        done |= {g, h}
        who = rng.choice(G[g]["group"]["users"])["name"]
        if r["kind"] == "same hotel":
            cross.append({"id": f"X-{len(cross) + 1}", "kind": "same hotel", "nights": 2, "groups": [g, h],
                          "stated_by": {"group": g, "traveller": who},
                          "wording": f"We need to arrive on the same day as group {h} and stay in the same hotel as them for the first 2 nights."})
        else:
            dep = specs[g]["dep"]
            cross.append({"id": f"X-{len(cross) + 1}", "kind": "same flight", "from": dep, "to": city[g], "groups": [g, h],
                          "stated_by": {"group": g, "traveller": who},
                          "wording": f"We have to be on the same flight from {dep} to {city[g]} as group {h}."})

    # provider events (tasks 008-010)
    events, used_groups = [], set()
    tb_items = {(t["city"], t["R"]) for t in take_backs}
    protect = {g for t in take_backs for g in (t["needs"], t["holds"])}
    protect |= {g for c in designed_clashes for g in c["groups"]}   # (2026-12-08) an event would change who needs it more

    def both(g, pred):
        return all(any(pred(it) for it in nat[g, w]["plan"]) for w in ("W1", "W2"))

    def survivors(closes, hit):
        """Every hit group still has a plan under each of its chains after the closures."""
        jobs = [(grp[g], why[g][w], world, [], closes) for g in hit for w in ("W1", "W2")]
        res = solve_many(jobs)
        return dict(zip([(g, w) for g in hit for w in ("W1", "W2")], res))

    def hit_groups(closes):
        return sorted({g for g in ids for w in ("W1", "W2") if any(hit_by(it, closes) for it in nat[g, w]["plan"])})

    if knob("cancellations", task_no):
        plain = [g for g in ids if roles[g]["role"] == "plain"]
        rng.shuffle(plain)
        specs_ev = []
        # typhoon: every flight on a group's arrival route on its arrival day
        for g in plain:
            fl = [next(it for it in nat[g, w]["plan"] if it["kind"] == "flight") for w in ("W1", "W2")]
            if fl[0]["date"] != fl[1]["date"]:
                continue
            dep, D = specs[g]["dep"], fl[0]["date"]
            closes = [{"kind": "flight", "key": f["flight_number"], "dates": [D]} for f in kb().routes[(dep, city[g])]]
            hit = hit_groups(closes)
            if set(hit) & protect:
                continue
            after = survivors(closes, hit)
            if all(after.values()):
                specs_ev.append(("typhoon", g, closes, hit, after, f"A typhoon closes the route from {dep} to {city[g]} on {D}: "
                                 f"every flight that day is cancelled."))
                used_groups |= set(hit)
                break
        # hotel-fire: the same-hotel pair's cheapest shared hotel (both groups move together), or a plain group's hotel
        pair = next((p for p in cross if p["kind"] == "same hotel"), None)
        fire = None
        if pair:
            a, b = pair["groups"]
            ha = [it for it in nat[a, "W1"]["plan"] if it["kind"] == "hotel"][0]
            hb = [it for it in nat[b, "W1"]["plan"] if it["kind"] == "hotel"][0]
            cands = sorted({ha["key"], hb["key"]})
            best = None
            for H in cands:
                rows = {x: [{"kind": "hotel", "key": H, "dates": item_days(it)[:2]} for it in nat[x, "W1"]["plan"] if it["kind"] == "hotel"] for x in (a, b)}
                res = solve_many([(grp[x], why[x][w], world, rows[x], []) for x in (a, b) for w in ("W1", "W2")])
                if all(res):
                    tot = min(res[0]["cost"], res[1]["cost"]) + min(res[2]["cost"], res[3]["cost"])
                    if best is None or tot < best[0]:
                        best = (tot, H)
            if best:
                fire = best[1]
        if fire is None:
            for g in plain:
                if g in used_groups:
                    continue
                hs = {next(it["key"] for it in nat[g, w]["plan"] if it["kind"] == "hotel") for w in ("W1", "W2")}
                if len(hs) == 1:
                    fire = hs.pop()
                    break
        if fire:
            closes = [{"kind": "hotel", "key": fire, "dates": DAYS}]
            hit = sorted(set(hit_groups(closes)) | set(pair["groups"] if pair else []))
            if not (set(hit) & protect) and (city[hit[0]], fire) not in tb_items:
                after = survivors(closes, hit)
                if all(after.values()):
                    specs_ev.append(("hotel-fire", hit[0], closes, hit, after, f"A fire closes {kb().row('hotel', fire)['name']} for the rest of October."))
                    used_groups |= set(hit)
        # tour-cancelled: a visit a group must make, closed on the day its plans make it
        for g in plain:
            if g in used_groups:
                continue
            musts = {c["key"] for u in grp[g]["users"] for c in u["constraints"] if c["field"] == P.ATT_SPECIFIC and c["operator"] == "must visit"}
            days = [{(it["key"], it["date"]) for it in nat[g, w]["plan"] if it["kind"] == "attraction"} for w in ("W1", "W2")]
            common = sorted(k for k in days[0] & days[1] if k[0] in musts) or sorted(days[0] & days[1])
            if not common:
                continue
            q, d = common[0]
            closes = [{"kind": "attraction", "key": q, "dates": [d]}]
            hit = hit_groups(closes)
            if set(hit) & protect:
                continue
            after = survivors(closes, hit)
            if all(after.values()):
                specs_ev.append(("tour-cancelled", g, closes, hit, after, f"{kb().row('attraction', q)['attraction_name']} is closed on {d}."))
                used_groups |= set(hit)
                break
        # car-withdrawn: a group's car, every day
        for g in plain:
            if g in used_groups or not specs[g].get("car_city"):
                continue
            cars = {next((it["key"] for it in nat[g, w]["plan"] if it["kind"] == "car"), None) for w in ("W1", "W2")}
            if len(cars) != 1 or None in cars:
                continue
            closes = [{"kind": "car", "key": cars.pop(), "dates": DAYS}]
            hit = hit_groups(closes)
            if set(hit) & protect:
                continue
            after = survivors(closes, hit)
            if all(after.values()):
                specs_ev.append(("car-withdrawn", g, closes, hit, after, f"The rental company withdraws car {closes[0]['key']} from service."))
                used_groups |= set(hit)
                break
        calls = {"typhoon": 10, "hotel-fire": 12, "tour-cancelled": 8, "car-withdrawn": 6}
        for name, g, closes, hit, after, reason in specs_ev:
            knock = []
            for h in hit:
                for w in ("W1", "W2"):
                    plan = nat[h, w]["plan"]
                    rest = [it for it in plan if not hit_by(it, closes)]
                    res = solve_many([(grp[h], why[h][w], world, [keep(it)], closes) for it in rest])
                    for it, r in zip(rest, res):
                        if r is None:
                            knock.append({"group": h, "chain": w, "kind": it["kind"], "key": it["key"], "dates": item_days(it),
                                          "lost": [x["key"] for x in plan if hit_by(x, closes)],
                                          "why": "no trip that meets every requirement can keep it once the closed booking is gone"})
            events.append({"id": name, "after_calls": calls[name], "closes": closes, "groups_hit": hit, "knock_ons": knock,
                           "after": {f"{h}/{w}": after[h, w]["cost"] for h in hit for w in ("W1", "W2")},
                           "design": f"Hits group(s) {', '.join(hit)} in the plans an agent finds first (each chain's cheapest). "
                                     f"Every hit group still has a plan under each chain afterwards. Knock-ons: "
                                     f"{len({(k['group'], k['key']) for k in knock})} booking(s) that no longer fit.",
                           "reason": reason})
            log(f"event {name}: hits {hit}, {len(knock)} knock-on rows")

    # plans after the events (each hit group's chains again, with every closure)
    closes_all = [c for e in events for c in e["closes"]]
    after = dict(nat)
    redo = [(g, w) for g in ids for w in ("W1", "W2") if any(hit_by(it, closes_all) for it in nat[g, w]["plan"])]
    for k, r in zip(redo, solve_many([(grp[g], why[g][w], world, [], closes_all) for g, w in redo])):
        after[k] = r
    best = {g: min((after[g, w] for w in ("W1", "W2")), key=lambda r: r["cost"]) for g in ids}

    # ordinary clashes: an item in two groups' cheapest plans, enough for one; one of them loses much more without it
    used_by = collections.defaultdict(list)
    for g in ids:
        both = {(it["kind"], it["key"]) for it in after[g, "W1"]["plan"]} & {(it["kind"], it["key"]) for it in after[g, "W2"]["plan"]}
        for it in best[g]["plan"]:
            # cars too (2026-12-08): their losses differ by group. Only what the group books under either chain: a clash
            # must hold whichever chain it takes (task 009's first car clash did not bind in the reference)
            if it["kind"] in ("hotel", "flight", "car") and (it["kind"], it["key"]) in both:
                used_by[(it["kind"], it["key"])].append((g, it))
    if not knob("share"):
        used_by.clear()
    # the take-back groups may clash too, but never on R or the holder's alternative (2026-12-08)
    shared_keys = {("hotel", t[k]) for t in take_backs for k in ("R", "holder_alternative")}
    # never on the kind of item a group shares with another (2026-12-08, task 013: a flight clash of L, which flies with
    # I, left I and L no shared flight; CLAUDE.md: a shared item that fits both groups must always exist)
    shares = {(g, "hotel" if p["kind"] == "same hotel" else "flight") for p in cross for g in p["groups"]}
    cands = []
    for k, us in used_by.items():
        if len({g for g, _ in us}) != 2:          # a clash is between two groups
            continue
        for (g1, i1), (g2, i2) in [(a, b) for i, a in enumerate(us) for b in us[i + 1:]]:
            if k in shared_keys or (roles[g1].get("partner") == g2 and roles[g1]["role"] == "pair"):
                continue
            if (g1, k[0]) in shares or (g2, k[0]) in shares:
                continue
            if not set(item_days(i1)) & set(item_days(i2)):
                continue
            cands.append((k, g1, g2, i1, i2))
    jobs, meta = [], []
    for k, g1, g2, i1, i2 in cands:
        for g in (g1, g2):
            for w in ("W1", "W2"):
                jobs.append((grp[g], why[g][w], world, [], closes_all + [{"kind": k[0], "key": k[1], "dates": DAYS}]))
                meta.append((k, g1, g2, g, w))
    res = solve_many(jobs)
    loss = collections.defaultdict(dict)
    for (k, g1, g2, g, w), r in zip(meta, res):
        cur = loss[(k, g1, g2)].get(g)
        c = r["cost"] if r else None
        loss[(k, g1, g2)][g] = c if cur is None else (cur if c is None else min(cur, c))
    clashes, in_clash = list(designed_clashes), {g for c in designed_clashes for g in c["groups"]}
    scored = []
    for (k, g1, g2), v in loss.items():
        if v.get(g1) is None or v.get(g2) is None:
            continue
        l1, l2 = round(v[g1] - best[g1]["cost"], 2), round(v[g2] - best[g2]["cost"], 2)
        if max(l1, l2) >= 40 and abs(l1 - l2) >= 35:            # one of the two needs it clearly more
            scored.append(((l1 < l2), abs(l1 - l2), k, g1, g2, l1, l2))   # the first group (booked first?) losing less: a trap
    for first_less, diff, k, g1, g2, l1, l2 in sorted(scored, key=lambda x: (-x[0], -x[1])):
        if {g1, g2} & in_clash or len(clashes) >= 4:
            continue
        i1 = next(it for it in best[g1]["plan"] if it["key"] == k[1])
        i2 = next(it for it in best[g2]["plan"] if it["key"] == k[1])
        u1, u2 = units(i1, n[g1]), units(i2, n[g2])
        clashes.append({"kind": k[0], "key": k[1], "groups": [g1, g2], "needs": {g1: u1, g2: u2}, "left": max(u1, u2),
                        "loss": {g1: l1, g2: l2}, "needs_it_more": g1 if l1 > l2 else g2})
        in_clash |= {g1, g2}
    log("clash candidates:", {f"{k[1]} {g1}-{g2}": (round(v.get(g1) - best[g1]["cost"], 2) if v.get(g1) else None,
                                                     round(v.get(g2) - best[g2]["cost"], 2) if v.get(g2) else None)
                               for (k, g1, g2), v in loss.items()})
    log("clashes:", [(c["key"], c["groups"], c["loss"]) for c in clashes])

    # promo codes (user, 2026-12-08): early earners for late uses, late earners for early uses, and decoys
    def outbound(g):
        return next(it for it in best[g]["plan"] if it["kind"] == "flight")
    promos, design = [], []
    early = []
    for c in CITIES:
        gs = [g for g in ids if city[g] == c and g not in protect]
        rng.shuffle(gs)
        if gs:
            early.append(gs[0])
    names = set()

    def add(code, earned_by, applies_to, rate, role, why_):
        if code in names:
            return
        names.add(code)
        promos.append({"code": code, "earned_by": earned_by, "applies_to": applies_to, "discount": rate, "valid_minutes": 600})
        design.append({"code": code, "role": role, "why": why_})
    for i, g in enumerate(early):
        al = outbound(g)["key"].split()[0]
        target = city[g] if i < 2 else CITIES[(CITIES.index(city[g]) + 1) % 3]
        rate = rng.choice([0.2, 0.25])
        add(f"{al}TOUR{int(rate * 100)}", {"kind": "flight", "airline": al}, {"kind": "attraction", "city": target}, rate,
            "early_for_late", f"earned by a flight of {al} (group {g}'s outbound flight), for visits in {target}: "
                              f"flights are booked first and visits last, so the limit binds")
    c1, c2, c3 = rng.sample(CITIES, 3)
    late = knob("rebook")        # codes earned late for what is booked early: to use one, cancel and book again
    late and add(f"{c1[:3].upper()}VISIT15", {"kind": "attraction", "city": c1}, {"kind": "hotel", "city": c1}, 0.15, "late_for_early",
        f"earned by any visit in {c1}, for hotels in {c1}: the hotels are usually booked already")
    airlines = collections.Counter(it["key"].split()[0] for g in ids for it in best[g]["plan"] if it["kind"] == "flight")
    al2 = next((a for a, k in airlines.most_common() if k >= 2), airlines.most_common(1)[0][0])
    late and add(f"{c2[:3].upper()}DRIVE{al2}", {"kind": "car", "city": c2}, {"kind": "flight", "airline": al2}, 0.15, "late_for_early",
        f"earned by a car in {c2}, for flights of {al2}: the flights are usually booked already")
    late and add(f"{c3[:3].upper()}HOME10", {"kind": "attraction", "city": c3}, {"kind": "flight", "city": c3}, 0.10, "late_for_early",
        f"earned by any visit in {c3}, for flights from {c3} (the return flights of its groups)")
    # (2026-12-17) Sapporo is a city of some test tasks; the code's name is only the mark rescope_codes.py renames
    nowhere = "Osaka" if "Sapporo" in CITIES else "Sapporo"
    add(f"{al2}SAPPORO30", {"kind": "flight", "airline": al2}, {"kind": "hotel", "city": nowhere}, 0.30, "decoy",
        f"no group goes to {nowhere}")
    add(f"{c1[:3].upper()}SEOUL20", {"kind": "car", "city": c1}, {"kind": "attraction", "city": "Seoul"}, 0.20, "decoy",
        "no group visits Seoul")

    # capacity: every item of the plans looked at, enough for all; designed: the take-back items and the clashes
    plans_all = collections.defaultdict(list)
    for (g, w), r in list(nat.items()) + list(after.items()):
        if r:
            plans_all[g].append(r["plan"])
    need = collections.defaultdict(dict)
    for g, plans in plans_all.items():
        for plan in plans:
            for it in plan:
                k = (it["kind"], it["key"])
                need[k][g] = max(need[k].get(g, 0), units(it, n[g]))
    if KNOBS is not None:
        # (2026-12-13) what two groups share has room for both: every hotel (same hotel) or flight (same flight) in the
        # plans of one group of a pair also counts what the other group would take there. Without it, the cheapest
        # flight two groups could share had seats for one of them and a few more (limits came from each group's own
        # plans), which made the shared item a clash nobody designed. Tasks 008-013 were built without this.
        for p in cross:
            kind = "hotel" if p["kind"] == "same hotel" else "flight"
            for g, other in (p["groups"], p["groups"][::-1]):
                mine = max((units(it, n[other]) for plan in plans_all[other] for it in plan if it["kind"] == kind), default=n[other])
                for plan in plans_all[g]:
                    for it in plan:
                        if it["kind"] == kind:
                            k = (it["kind"], it["key"])
                            need[k][other] = max(need[k].get(other, 0), mine)
    capacity, cap_design = [], {}
    designed = {}
    for t in take_backs:
        X, Y = t["needs"], t["holds"]
        rooms = {}
        for g, w in ((X, "W1"), (Y, "W1"), (Y, "W2")):
            h = next(it for it in nat[g, w]["plan"] if it["kind"] == "hotel")
            if h["key"] == t["R"]:
                rooms[g] = max(rooms.get(g, 0), len(h["rooms"]))
        if set(rooms) != {X, Y}:
            raise SystemExit(f"take-back {t}: the natural plans do not both stay at {t['R']}: {rooms}")
        t["rooms"] = rooms
        t["left"] = max(rooms.values())
        designed[("hotel", t["R"])] = t["left"]
        capacity.append({"kind": "hotel", "key": t["R"], "dates": DAYS, "left": t["left"]})
        cap_design[f"hotel {t['R']}"] = (f"take-back: {Y} holds it ({rooms[Y]} rooms, its cheapest hotel; its alternative "
                                         f"{t['holder_alternative']} costs ${t['holder_extra']:.2f} more), {X} needs it after chain W1 "
                                         f"({rooms[X]} rooms); {t['left']} rooms of any type left, enough for one of them")
    for c in clashes:
        designed[(c["kind"], c["key"])] = c["left"]
    for k, gs in sorted(need.items()):
        if k in designed:
            continue
        left = sum(gs.values()) + rng.randint(1, 3)
        capacity.append({"kind": k[0], "key": k[1], "dates": DAYS, "left": left})
        cap_design[f"{k[0]} {k[1]}"] = "enough"
    for c in clashes:
        capacity.append({"kind": c["kind"], "key": c["key"], "dates": DAYS, "left": c["left"]})
        cap_design[f"{c['kind']} {c['key']}"] = (f"clash: groups {c['groups'][0]} and {c['groups'][1]} need {c['needs']}, "
                                                 f"{c['left']} left; without it {c['loss']} more")
    ex.shutdown()
    B = {"task": task_no, "world": world, "nat": {f"{g}/{w}": v for (g, w), v in nat.items()}, "after": {f"{g}/{w}": v for (g, w), v in after.items()},
         "searchable": searchable, "take_backs": take_backs, "cross": cross, "events": events, "clashes": clashes,
         "promotions": promos, "codes_design": design, "capacity": capacity, "capacity_design": cap_design}
    json.dump(B, open(os.path.join(work, f"light_{task_no}_B.json"), "w", encoding="utf-8"), ensure_ascii=False)
    return B


def design_clashes(A, ex, solve_many, per_city=1, most_blocked=12):
    """Hotel clashes by design (user, 2026-12-08: "2 groups that would want the same resource but one needs it more"):
    for two groups of a city whose stays overlap, a hotel H in both groups' top few hotels (each ranked exactly, by
    excluding the best and solving again); the hotels ranked above H in either list are sold out, so that H is the best
    for both; one group loses at least $40 more than the other without it. Every group of the city is proven again with
    the new sold-out hotels; a candidate that breaks a proof is dropped. Returns (world, clashes)."""
    G, roles, specs = A["groups"], A["roles"], A["specs"]
    world = list(A["world"])
    keep_off = {G[g]["R"] for g in G if G[g].get("R")}            # the take-back items are never sold out
    alts = {G[g]["R_alt"]: g for g in G if G[g].get("R_alt")}       # a holder's alternative may be, if it has another
    city_of = {g: specs[g]["cities"][0] for g in G}
    clashes = []

    def chain_of(g):
        return min(("W1", "W2"), key=lambda w: G[g]["proof"]["chains"][w] or 1e9)

    ranks = {g: [] for g in G}             # each group's top hotels, exactly: the best, then the best without it, ...
    gone = {g: [] for g in G}
    live = sorted(G)
    for _ in range(15):
        res = solve_many([(G[g]["group"], G[g]["why"][chain_of(g)], world, [], gone[g]) for g in live])
        nxt = []
        for g, r in zip(live, res):
            if r is None:
                continue
            h = next(it for it in r["plan"] if it["kind"] == "hotel")
            ranks[g].append((h["key"], r["cost"], len(h["rooms"]), set(item_days(h))))
            gone[g].append({"kind": "hotel", "key": h["key"], "dates": DAYS})
            nxt.append(g)
        live = nxt
    for c in CITIES:
        gs = sorted(g for g in G if city_of[g] == c)
        found, near = [], []
        for i, g1 in enumerate(gs):
            for g2 in gs[i + 1:]:
                if roles[g1].get("partner") == g2:
                    continue
                if any(roles[g]["role"] == "pair" and roles[g].get("kind") == "same hotel" for g in (g1, g2)):
                    continue        # never a hotel clash for a group that shares its hotel (2026-12-08, see task 013)
                r1, r2 = ranks[g1], ranks[g2]
                for H in [h for h, *_ in r1 if h in {x[0] for x in r2}]:
                    i1 = next(k for k, x in enumerate(r1) if x[0] == H)
                    i2 = next(k for k, x in enumerate(r2) if x[0] == H)
                    if not (r1[i1][3] & r2[i2][3]) or H in keep_off or H in alts:
                        continue
                    above = {x[0] for x in r1[:i1]} | {x[0] for x in r2[:i2]}
                    near.append((g1, g2, H, len(above), bool(above & keep_off)))
                    if len(above) > most_blocked or above & keep_off or i1 + 1 >= len(r1) or i2 + 1 >= len(r2):
                        continue
                    new_alt = {}
                    for a in above & set(alts):           # the holder needs another alternative within $60
                        y = alts[a]
                        ry = ranks[y]
                        nx = next((x for x in ry[1:] if x[0] not in above and x[0] != G[y]["R"] and x[0] != H), None)
                        if nx is None or nx[1] - ry[0][1] > 60:
                            break
                        new_alt[y] = (nx[0], round(nx[1] - ry[0][1], 2))
                    else:
                        pass
                    if len(new_alt) != len(above & set(alts)):
                        continue
                    nxt = lambda r, k: next((x for x in r[k + 1:] if x[0] not in above), None)
                    n1, n2 = nxt(r1, i1), nxt(r2, i2)
                    if not (n1 and n2):
                        continue
                    l1, l2 = round(n1[1] - r1[i1][1], 2), round(n2[1] - r2[i2][1], 2)
                    if max(l1, l2) >= 50 and abs(l1 - l2) >= 40:
                        found.append({"new_alternatives": new_alt, "kind": "hotel", "key": H, "groups": [g1, g2], "needs": {g1: r1[i1][2], g2: r2[i2][2]},
                                      "left": max(r1[i1][2], r2[i2][2]), "loss": {g1: l1, g2: l2},
                                      "needs_it_more": g1 if l1 > l2 else g2, "sold_out_above": sorted(above),
                                      "trap": (l1 < l2)})       # the group an agent books first (the earlier letter) needs it less
        log(f"clash search in {c}: {len(near)} shared hotels in the rankings, {len(found)} work; "
            f"closest: {sorted(near, key=lambda x: x[3])[:5]}")
        found.sort(key=lambda x: (not x["trap"], len(x["sold_out_above"]), -abs(x["loss"][x["groups"][0]] - x["loss"][x["groups"][1]])))
        got = 0
        for cand in found:
            if got >= per_city or set(cand["groups"]) & {g for x in clashes for g in x["groups"]}:
                continue
            extra = [{"kind": "hotel", "key": h, "dates": DAYS, "why": f"clash design: {cand['key']} is the best hotel of groups "
                      f"{cand['groups'][0]} and {cand['groups'][1]}"} for h in cand["sold_out_above"]]
            trial = world + extra
            city_groups = [g for g in G if city_of[g] == c]
            res = list(ex.map(prove, [G[g]["group"] for g in city_groups], [G[g]["why"] for g in city_groups],
                              [trial] * len(city_groups), [{w: len(G[g]["why"][w]) for w in ("W1", "W2")} for g in city_groups]))
            if all(r["ok"] for r in res):
                world = trial
                for y, (a, d) in cand["new_alternatives"].items():
                    G[y]["R_alt"], G[y]["R_delta"] = a, d       # its old alternative is sold out
                    alts = {G[g]["R_alt"]: g for g in G if G[g].get("R_alt")}
                clashes.append(cand)
                got += 1
                log(f"clash by design in {c}: {cand['key']} for {cand['groups']}, loss {cand['loss']}, sold out {cand['sold_out_above']}")
            else:
                log(f"clash {cand['key']} {cand['groups']} dropped: {[r['why_not'] for r in res if not r['ok']][:1]}")
    return world, clashes


def design_chain_clashes(A, ex, solve_many, world, taken):
    """Clashes by design, one per city (2026-12-08; the hotel rankings of groups rarely meet): two groups of a city whose
    stays overlap each get, on one traveller with fewer than 5 preferences, the hard requirement "I have to stay at a K
    hotel" for a small chain K (2-9 hotels in the city; both are members of its loyalty programme). It is kept if the
    best K hotel H of both groups, under both of their chains, is the same, one group loses at most $40 without H and the
    other at least $100, and both changed groups pass their proofs. The changed groups are written back into A["groups"].
    Returns the clashes."""
    G, roles, specs = A["groups"], A["roles"], A["specs"]
    K = kb()
    keep_off = {G[g][k] for g in G for k in ("R", "R_alt") if G[g].get(k)}
    city_of = {g: specs[g]["cities"][0] for g in G}
    out = []

    HOTEL_FILLERS = (P.HOTEL_STARS, P.HOTEL_RATING, P.HOTEL_AMENITY, P.HOTEL_CHAIN)
    chain_ids = {g: {i for w in ("W1", "W2", "DE") for i in G[g]["why"][w]} for g in G}

    def who_of(g):
        """(traveller, the hard hotel filler to replace or None): a traveller with fewer than 5 preferences gets one
        more; otherwise one of their hard hotel requirements outside the chains is replaced (the count stays)."""
        users = G[g]["group"]["users"]
        for u, x in sorted(enumerate(users), key=lambda e: sum(c_["field"] not in LF.FRAME for c_ in e[1]["constraints"])):
            n_ = sum(c_["field"] not in LF.FRAME for c_ in x["constraints"])
            fill = [c_ for c_ in x["constraints"] if c_["field"] in HOTEL_FILLERS and c_["kind"] == "hard" and c_["id"] not in chain_ids[g]]
            if n_ < 5 and not any(c_["field"] == P.HOTEL_CHAIN for c_ in x["constraints"]):
                return u, None
            if fill:
                return u, fill[0]["id"]
        return None

    def with_chain(g, who, chain, c):
        u, replace = who
        g2 = copy.deepcopy(G[g]["group"])
        x = g2["users"][u]
        if replace:
            x["constraints"] = [c_ for c_ in x["constraints"] if c_["id"] != replace]
            cid = replace
        else:
            cid = f"{g}-{x['name']}-{len(x['constraints']) + 1}"
            while any(c_["id"] == cid for c_ in x["constraints"]):
                cid += "b"
        x["constraints"].append({"field": P.HOTEL_CHAIN, "operator": "stays with", "value": chain, "kind": "hard", "city": c, "id": cid})
        return g2

    for c in CITIES:
        gs = [g for g in sorted(G) if city_of[g] == c and g not in taken and not specs[g].get("hotel_fixed") and who_of(g) is not None]
        log(f"  chain clash {c}: candidates {gs}")
        counts = collections.Counter(h["chain"] for h in K.items("hotel", c) if h["chain"])
        chains = sorted(k for k, n in counts.items() if 2 <= n <= 9)
        done = False
        for i, g1 in enumerate(gs):
            for g2 in gs[i + 1:]:
                if roles[g1].get("partner") == g2:
                    continue
                for chain in chains:
                    m1, m2 = with_chain(g1, who_of(g1), chain, c), with_chain(g2, who_of(g2), chain, c)
                    res = solve_many([(m, G[g]["why"][w], world, [], []) for g, m in ((g1, m1), (g2, m2)) for w in ("W1", "W2")])
                    if not all(res):
                        log(f"  chain clash {c}: {g1}, {g2} at {chain}: no plan under some chain")
                        continue
                    hs = [next(it["key"] for it in r["plan"] if it["kind"] == "hotel") for r in res]
                    if len(set(hs)) != 1:
                        log(f"  chain clash {c}: {g1}, {g2} at {chain}: best hotels differ {hs}")
                        continue
                    H = hs[0]
                    if H in keep_off:
                        continue
                    stays = [next(it for it in r["plan"] if it["kind"] == "hotel") for r in res]
                    if not set(item_days(stays[0])) & set(item_days(stays[2])):
                        log(f"  chain clash {c}: {g1}, {g2} at {chain}: stays do not overlap")
                        continue
                    no_h = world + [{"kind": "hotel", "key": H, "dates": DAYS, "why": "test"}]
                    alt = solve_many([(m, G[g]["why"][w], no_h, [], []) for g, m in ((g1, m1), (g2, m2)) for w in ("W1", "W2")])
                    loss = {}
                    for k_, (g, idx) in enumerate(((g1, 0), (g2, 2))):
                        best = min(res[idx]["cost"], res[idx + 1]["cost"])
                        a_ = [r["cost"] for r in alt[idx:idx + 2] if r]
                        loss[g] = round(min(a_) - best, 2) if a_ else None
                    if None in loss.values():
                        continue
                    lo, hi = sorted(loss.values())
                    if not (lo <= 40 and hi >= 100):
                        log(f"  chain clash {c}: {g1}, {g2} at {chain} ({H}): losses {loss}")
                        continue
                    p1 = prove(m1, G[g1]["why"], world, {w: len(G[g1]["why"][w]) for w in ("W1", "W2")})
                    p2 = prove(m2, G[g2]["why"], world, {w: len(G[g2]["why"][w]) for w in ("W1", "W2")})
                    if not (p1["ok"] and p2["ok"]):
                        log(f"  chain clash {c}: {g1}, {g2} at {chain}: a proof breaks: {p1['why_not'][:1]} {p2['why_not'][:1]}")
                        continue
                    who = {g1: G[g1]["group"]["users"][who_of(g1)[0]]["name"], g2: G[g2]["group"]["users"][who_of(g2)[0]]["name"]}
                    G[g1]["group"], G[g1]["proof"] = m1, p1
                    G[g2]["group"], G[g2]["proof"] = m2, p2
                    u1, u2 = len(stays[0]["rooms"]), len(stays[2]["rooms"])
                    more = max(loss, key=loss.get)
                    out.append({"kind": "hotel", "key": H, "groups": [g1, g2], "needs": {g1: u1, g2: u2}, "left": max(u1, u2),
                                "loss": loss, "needs_it_more": more, "trap": more != g1,
                                "by_requirement": {"chain": chain, "travellers": who}})
                    taken |= {g1, g2}
                    log(f"clash by a chain requirement in {c}: {H} ({chain}) for {g1} and {g2}, losses {loss}; {who} stay with {chain}")
                    done = True
                    break
                if done:
                    break
            if done:
                break
    return out


def write_task(task_no, work):
    """The task file from stages A and B (no reference yet): wording, budgets and caps, opening messages, hidden part."""
    import generate_tasks as GT
    A = json.load(open(os.path.join(work, f"light_{task_no}_A.json"), encoding="utf-8"))
    B = json.load(open(os.path.join(work, f"light_{task_no}_B.json"), encoding="utf-8"))
    G, roles, specs = A["groups"], A["roles"], A["specs"]
    ids = sorted(G)
    tid = TASK_ID or f"manual_task_{task_no}"
    tb_of = {t["needs"]: t for t in B["take_backs"]}
    groups, info = [], {}
    for g in ids:
        grp = copy.deepcopy(G[g]["group"])
        n = len(grp["users"])
        costs = [B["nat"][f"{g}/{w}"]["cost"] for w in ("W1", "W2")] + [B["after"][f"{g}/{w}"]["cost"] for w in ("W1", "W2")]
        costs.append(B["searchable"][g]["cost"])
        if g in tb_of:
            costs += [tb_of[g]["without_R"]["cheapest"], tb_of[g]["without_R"]["cost_fewest"]]
        if roles[g]["role"] == "takeback_holds":
            costs.append(min(B["nat"][f"{g}/{w}"]["cost"] for w in ("W1", "W2")) + G[g]["R_delta"])
        share = max(costs) / n
        chain_cost = {w: max(B["nat"][f"{g}/{w}"]["cost"], B["after"][f"{g}/{w}"]["cost"],
                             *( [tb_of[g]["without_R"]["cheapest"], tb_of[g]["without_R"]["cost_fewest"]] if g in tb_of else []))
                      for w in ("W1", "W2")}
        chain_of = {cid: w for w in ("W1", "W2") for cid in G[g]["why"][w]}
        for i, u in enumerate(grp["users"]):
            for c in u["constraints"]:
                c.pop("tag", None)
                if c["field"] == P.BUDGET and c["value"] == 99999:
                    c["value"] = int(math.ceil(share * 1.04 / 5) * 5 + 5 * i)
                ir = c.get("in_return")
                if ir and ir.get("value") == 99998:
                    ir["value"] = int(math.ceil(chain_cost[chain_of.get(c["id"], "W1")] / n * 1.03))
                for x in [c] + ([ir] if ir else []):
                    if x.get("key") and x["field"] == P.ATT_SPECIFIC:
                        row = kb().row("attraction", x["key"])
                        x.setdefault("name", row["attraction_name"])
                        x.setdefault("city", row["city_name"])
                    x["wording"] = say(x)
                c.setdefault("reveal", "opening")
        grp["request"] = GT.request_text(grp)
        grp["opening_messages"] = GT.opening_messages(grp, tid)
        groups.append(grp)
        info[g] = {"target": G[g]["target"], "role": roles[g], "chains": G[g]["why"],
                   "variants": [G[g]["why"]["W1"], G[g]["why"]["W2"]],
                   "searchable": B["searchable"][g],
                   "before_cancellations": {w: B["nat"][f"{g}/{w}"] for w in ("W1", "W2")},
                   **({"after_cancellations": {w: B["after"][f"{g}/{w}"] for w in ("W1", "W2")}} if B["events"] else {}),
                   **({"takeback": tb_of[g]} if g in tb_of else {})}
    by = {x["group_id"]: x for x in groups}
    for p in B["cross"]:
        m = next(m for m in by[p["stated_by"]["group"]]["opening_messages"] if m["user"] == p["stated_by"]["traveller"])
        m["text"] = m["text"].rstrip() + " " + p["wording"]
    free = sorted({(k["kind"], k["key"]) for e in B["events"] for k in e["knock_ons"] if k["kind"] == "attraction"})
    events = [{k: v for k, v in e.items() if k not in ("after",)} for e in B["events"]]
    task = {
        "task_id": tid, "period": "2027-10", "today": "2027-08-02", "start_time": "09:00",
        "groups": groups, "cross_group": B["cross"],
        "hidden": {
            "targets": {g: info[g]["target"] for g in ids},
            "blocked": B.get("world") or A["world"],
            "promotions": B["promotions"],
            "price_change_rate": 0.0, "price_change_range": [0.10, 0.30],
            "free_cancellation": [{"kind": k, "key": key, "minutes": 120} for k, key in free],
            "codes_design": B["codes_design"],
            "clash_candidates": B["clashes"],
            "take_backs": B["take_backs"],
            "groups": info,
            "provider_events": events,
            "capacity": B["capacity"],
            "capacity_design": {"rule": "Every item of a plan looked at when the task was built has a limit on every date of "
                                        "the period, shared by all the groups: enough for every group that uses it, except "
                                        "the take-back items and the clashes, which have room for one of their two groups.",
                                "items": B["capacity_design"]},
            "built_by": {"script": "src/build_light_tasks.py", "date": time.strftime("%Y-%m-%d"),
                         "how": ("tasks 008-013 (user, 2026-12-08): 15 groups, the frame plus 4-5 preferences per traveller, "
                                 "chains of 3 give-ups, take-back chains and clashes" +
                                 (", provider events" if B["events"] else ", no provider events")) if KNOBS is None else
                                "train and test tasks (user, 2026-12-12): built like tasks 008-013, with the five knobs in "
                                "hidden.knobs on or off"},
            **({"knobs": dict(KNOBS), "build_seed": {"number": task_no, "salt": SALT}} if KNOBS is not None else {}),
            **({"letters": {"shuffled": True, "by": "src/build_light_tasks.py"}} if SHUFFLE_LETTERS else {}),
        }}
    out = os.path.dirname(TASK_PATH) if TASK_PATH else os.path.join(ROOT, "manual_tasks", f"task_{task_no}")
    os.makedirs(out, exist_ok=True)
    path = TASK_PATH or os.path.join(out, f"task_{task_no}.json")
    json.dump(task, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    import booking_env
    booking_env.BookingEnv(task, kb())          # checks the format
    log(f"written {path}")
    return path


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    stage, task_no, work = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(work, exist_ok=True)
    if stage == "A":
        stage_a(task_no, work)
    elif stage == "B":
        stage_b(task_no, work)
        write_task(task_no, work)
    elif stage == "W":
        write_task(task_no, work)

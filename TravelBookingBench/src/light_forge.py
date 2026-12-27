"""
light_forge.py — builds one group of a hand-built task around designed compromise chains, and proves them.

Forge and Prover come from the builder of tasks 004-007 (2026-12-01 and 2026-12-03, kept in the build scripts until
2026-12-08, when they were moved here); LightForge (at the end) is the builder of tasks 008-013 (user, 2026-12-08:
"4-5 constraints for each person", trips of 4-5 days, chains of 3 give-ups; BOOKING_LAYER_PLAN.md, "Tasks 008-013").

A group spec: id, dep, cities (one city for 008-013), length, start, window, pace, type, members [(name, role, age,
types)], rooms {traveller index: (operator, [other indexes])}, room_types, car_city (or None), root {kind: hotel or
car, city, users (3 indexes), props (3 kinds of requirement)}, routes {W1, W2, DE: [steps]}; a step is (gadget, city
or leg number, [holders]). W1 starts by giving up root requirement 1, W2 root requirement 2, DE root requirement 3.
"""
import os, sys, random, itertools, math, json, datetime as dt, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_solver as PS, planner as P
from knowledge_base import KnowledgeBase, minutes

TH, MU, HI, NA = ('Theme Park/Amusement Park', 'Museum/Art Gallery', 'Historic Site/Landmark', 'Nature/Scenery/Park')
COMMON_H = {'Free Wi-Fi', 'Luggage storage', 'Air conditioning', 'Room cleaning service', 'Safety deposit box', 'Television', 'Restaurant'}
COMMON_A = {'Restrooms', 'Information desk', 'Restaurant', 'Souvenir shop', 'First aid station', 'Luggage storage'}
COMMON_C = {'GPS navigation', 'Unlimited mileage', 'Insurance included', 'Free cancellation', 'Air conditioning', '24/7 customer support'}


# values that only make sense for travellers of a type (TASK_GENERATION.md section 5)
NEEDS = {}
for _t, _v in {
    'with children': ['Child-friendly rooms', 'Baby cots', 'Stroller storage', 'Diaper changing tables', 'Nursing rooms',
                      'Family restrooms', 'Child seats', 'Child locks'],
    'with pets': ['Pet-friendly', 'Pet rest area', 'Pet beds', 'Durable floors', 'Pet water stations', 'Pet seat belts'],
    'accessibility needs': ['Accessible entrances', 'Ramps', 'Accessible rooms/bathrooms', 'Braille/raised signage',
                            'Accessible restrooms', 'Wheelchair space', 'Hand controls', 'Accessible car'],
    'elderly': ['Bathroom grab bars', 'Medical contacts', 'Wheelchair rental'],
    'safety-conscious woman': ['Women-only floors/rooms', 'Women-only car'],
    'couples trip': ['Special couples experiences'],
}.items():
    for _x in _v:
        NEEDS.setdefault(_x, set()).add(_t)
NEEDS['Wheelchair rental'].add('accessibility needs')
NEEDS['Bathroom grab bars'].add('accessibility needs')


class Retry(Exception):
    pass


def star_limits(pool):
    """The stars a traveller may ask for at least. Where most hotels have 4 or more (Bangkok, Singapore; 2026-12-17), 4
    rules out too little to leave a few hotels that meet everything, so 4.5 and 5 are possible too."""
    return (3.5, 4.0) + ((4.5, 5.0) if sum(float(h['star']) >= 4 for h in pool) > len(pool) / 2 else ())


def need(x, why):
    if not x:
        raise Retry(why)
    return x


class Forge:
    """spec: id, dep, cities (in route order), length, start, window, pace, members [(name, role, age, types)],
    rooms {user index: (operator, [other indexes])}, car_city, root {kind, city, users (3)}, routes
    {name: [step, ...]}; a step is (gadget, city or leg, [holders]) and the last may be ('theme', city, [holder])."""

    def __init__(self, kb, spec, seed, blocked=(), avoid_items=()):
        self.kb, self.s, self.rng = kb, spec, random.Random(f"{spec['id']}-{seed}")
        self.blocked_world = list(blocked)
        self.keep = set(avoid_items)                    # items other groups rely on: never blocked here
        self.names = [m[0] for m in spec['members']]
        self.cons = []
        self.n = len(self.names)
        self.legs = list(zip([spec['dep']] + spec['cities'], spec['cities'] + [spec['dep']]))
        self.qs = collections.defaultdict(list)         # city -> attractions some constraint names
        self.why = []

    def fits(self, u, value):
        """Whether this traveller would ask for this (a child's, a pet's, an accessibility need only fits its type)."""
        return value not in NEEDS or bool(NEEDS[value] & set(self.s['members'][u][3]))

    # -- rows ------------------------------------------------------------------------------------
    def add(self, u, field, op, value=None, kind='hard', tag=None, **k):
        c = {'user': u, 'field': field, 'operator': op, 'value': value, 'kind': kind, **k}
        if tag:
            c['tag'] = tag
        self.cons.append(c)
        return c

    def of(self, field, city=None):
        return [c for c in self.cons if c['field'] == field and (city is None or c.get('city') in (None, city))]

    def has(self, u, field):
        return any(c['user'] == u and c['field'] == field for c in self.cons)

    def ok(self, kind, row, city=None, leg=None, skip=()):
        return all(P.record_check(c, kind, row, city, leg) is not False for c in self.cons if not any(c is x for x in skip))

    def hotels(self, city):
        gone = {b['key'] for b in self.blocked_world if b['kind'] == 'hotel'}
        return [h for h in self.kb.items('hotel', city) if h['key'] not in gone
                and all(t in h['room_types'] for t in self.s['room_types'])]

    def atts(self, city, theme=False):
        return [a for a in self.kb.items('attraction', city) if (a['type'] == TH) == theme]

    def pick(self, xs, why):
        return self.rng.choice(need(list(xs), why))

    # -- the construction ---------------------------------------------------------------------------
    def build(self):
        s, rng = self.s, self.rng
        # what each traveller will need filled in, per city (round robin, so the two cities share the load)
        self.city_of = lambda u, shift=0: s['cities'][(u + shift) % len(s['cities'])]
        self.root()
        self.base_facilities()
        for name, steps in s['routes'].items():
            self.route(name, steps)
        self.fill()
        return self

    def root(self):
        """Three requirements of three travellers on one hotel or car: everything that meets all three is
        sold out; dropping any one of them opens something else."""
        s, rng = self.s, self.rng
        r = s['root']
        city, us = r['city'], r['users']
        if r['kind'] == 'hotel':
            pool = self.hotels(city)
            opts = {'amenity': [], 'stars': [], 'rating': [], 'chain': []}
            for a in sorted({x for h in pool for x in h['amenities']} - COMMON_H):
                opts['amenity'].append((P.HOTEL_AMENITY, 'must have', a))
            opts['stars'] = [(P.HOTEL_STARS, 'at least', v) for v in star_limits(pool)]
            opts['rating'] = [(P.HOTEL_RATING, 'at least', v) for v in (8.5, 8.8, 9.0, 9.2, 9.4)]
            opts['amenity2'] = opts['amenity']      # two amenities (the take-back root of tasks 008-013, 2026-12-08)
            opts['chain'] = [(P.HOTEL_CHAIN, 'stays with', k) for k, c in
                             collections.Counter(h['chain'] for h in pool if h['chain']).items() if c >= 6]
            kind = 'hotel'
        else:
            pool = self.kb.items('car', city)
            opts = {'type': [(P.CAR, 'type is', t) for t in sorted({c['car_type'] for c in pool if int(c['capacity']) >= self.n})],
                    'service': [(P.CAR_SERVICE, 'must have', x) for x in sorted({x for c in pool for x in c['extra_services']} - COMMON_C)],
                    'service2': []}
            opts['service2'] = opts['service']
            opts['seats'] = [(P.CAR, 'at least seats', 5), (P.CAR, 'at least seats', 7)]
            kind = 'car'
        for _ in range(400):
            trio = [rng.choice(opts[k]) for k in r['props']]
            if len(set(trio)) < 3 or not all(self.fits(u, v) for u, (_, _, v) in zip(us, trio)):
                continue
            tests = [dict(field=f, operator=o, value=v) for f, o, v in trio]
            met = lambda row, i: P.record_check(tests[i], kind, row, city) is not False
            allrows = [x for x in pool if all(met(x, i) for i in range(3))]
            opened = [[x for x in pool if not met(x, i) and all(met(x, j) for j in range(3) if j != i)] for i in range(3)]
            lo, hi = (1, 4) if kind == 'hotel' else (1, 2)
            if lo <= len(allrows) and all(len(o) >= (4 if kind == 'hotel' else 1) for o in opened) and len(allrows) <= (14 if kind == 'hotel' else 3)                     and self.root_extra(tests, kind, city, met, opened):
                break
        else:
            raise Retry('root')
        self.root_c = [self.add(u, f, o, v, 'negotiable', tag=f'root{i + 1}', city=city) for i, (u, (f, o, v)) in enumerate(zip(us, trio))]
        self.root_kind, self.root_city = kind, city
        self.root_opened = opened

    def root_extra(self, tests, kind, city, met, opened=None):
        """A further condition on the root (LightForge: the hotel a take-back chain needs is ruled out by requirement 1 only)."""
        return True

    def base_facilities(self):
        """One facility per traveller and city (hard), chosen together so that enough places have them all."""
        s, rng = self.s, self.rng
        held = {u for st in s['routes'].values() for g, where, hs in st if g in ('fac', 'facrate') for u in hs[:1]}
        per = collections.defaultdict(list)
        for u in range(self.n):
            if u not in held:
                per[self.city_of(u)].append(u)
        for city, us in per.items():
            pool = self.atts(city)
            every = collections.Counter(f for a in pool for f in a['facilities'] if f not in COMMON_A)
            for _ in range(60):
                got, chosen = pool, []
                for _u in us:
                    c = [f for f in every if f not in chosen and self.fits(_u, f) and sum(f in a['facilities'] for a in got) >= s.get('min_fac', 26)]
                    if not c:
                        break
                    f = rng.choice(c)
                    chosen.append(f)
                    got = [a for a in got if f in a['facilities']]
                if len(chosen) == len(us):
                    break
            else:
                raise Retry('facilities')
            for u, f in zip(us, chosen):
                self.add(u, P.ATT_FACILITY, 'must have', f, city=city)

    def demand(self, c, field, op, value=None, **k):
        c['in_return'] = {'type': 'wish', 'field': field, 'operator': op, 'value': value, **k}

    def visit_demand(self, froms, q, city):
        for c in froms:
            self.demand(c, P.ATT_SPECIFIC, 'must visit', q['key'], key=q['key'], city=city, name=q['attraction_name'])
        self.qs[city].append(q)

    def used(self, city):
        return {q['key'] for q in self.qs[city]}

    def route(self, name, steps):
        """Wire one route: each step's demand comes from the holder before it."""
        idx = {'W1': 0, 'W2': 1, 'DE': 2}[name]
        prev = self.root_c[idx]
        ids = [prev]
        for k, (g, where, hs) in enumerate(steps):
            ns = getattr(self, 'g_' + g)(prev, where, hs, f'{name}.{k + 1}')
            ids += ns
            prev = ns[0]
            for extra in ns[1:]:                        # the other side of a fork: a wish the trip can meet
                self.easy(extra)
        if steps[-1][0] != 'theme':
            self.easy(prev)
        self.why.append((name, ids))

    def easy(self, c):
        c['easy'] = True                                # its in_return is filled in once the rest is known

    # -- gadgets: (the demander's constraint, place, holders, tag) -> the constraints the demand breaks ------------
    def g_type(self, prev, city, hs, tag):
        T = self.s.get('none_type', {}).get(city) or self.rng.choice([MU, HI])
        q = self.pick([a for a in self.atts(city) if a['type'] == T and a['key'] not in self.used(city)
                       and self.ok('attraction', a, city)], 'type')
        n = self.add(hs[0], P.ATT_TYPE, 'none of', T, 'negotiable', tag, city=city)
        self.visit_demand([prev], q, city)
        self.breaks = getattr(self, 'breaks', [])
        self.breaks.append((q['key'], [n]))
        return [n]

    def g_fac(self, prev, city, hs, tag):
        pool = [a for a in self.atts(city) if self.ok('attraction', a, city)]
        every = collections.Counter(f for a in pool for f in a['facilities'] if f not in COMMON_A)
        have = {c['value'] for c in self.of(P.ATT_FACILITY, city)}
        fs = [f for f, k in every.items() if f not in have and self.fits(hs[0], f) and k >= self.s.get('min_pool', 12)]
        f = self.pick(fs, 'fac')
        q = self.pick([a for a in pool if f not in a['facilities'] and a['key'] not in self.used(city)], 'fac q')
        n = self.add(hs[0], P.ATT_FACILITY, 'must have', f, 'negotiable', tag, city=city)
        self.visit_demand([prev], q, city)
        return [n]

    def g_rate(self, prev, city, hs, tag):
        pool = [a for a in self.atts(city) if self.ok('attraction', a, city)]
        r = self.rng.choice([4.0, 4.1, 4.2, 4.3])
        need(sum(float(a['rating']) >= r for a in pool) >= self.s.get('min_pool', 12), 'rate pool')
        q = self.pick([a for a in pool if float(a['rating']) < r and a['key'] not in self.used(city)], 'rate q')
        n = self.add(hs[0], P.ATT_RATING, 'at least', r, 'negotiable', tag, city=city)
        self.visit_demand([prev], q, city)
        return [n]

    def g_facrate(self, prev, city, hs, tag):
        """A fork: one place that breaks two travellers' requirements at once."""
        pool = [a for a in self.atts(city) if self.ok('attraction', a, city)]
        have = {c['value'] for c in self.of(P.ATT_FACILITY, city)}
        every = collections.Counter(f for a in pool for f in a['facilities'] if f not in COMMON_A and f not in have)
        r = self.rng.choice([4.1, 4.2, 4.3, 4.4])
        fs = [f for f in every if self.fits(hs[0], f) and sum(f in a['facilities'] and float(a['rating']) >= r for a in pool) >= self.s.get('min_pool', 12)]
        f = self.pick(fs, 'facrate')
        q = self.pick([a for a in pool if f not in a['facilities'] and float(a['rating']) < r
                       and a['key'] not in self.used(city)], 'facrate q')
        n1 = self.add(hs[0], P.ATT_FACILITY, 'must have', f, 'negotiable', tag + 'a', city=city)
        n2 = self.add(hs[1], P.ATT_RATING, 'at least', r, 'negotiable', tag + 'b', city=city)
        self.visit_demand([prev], q, city)
        return [n1, n2]

    def g_avoid(self, prev, city, hs, tag):
        q = self.pick([a for a in self.atts(city) if self.ok('attraction', a, city) and a['key'] not in self.used(city)], 'avoid')
        n = self.add(hs[0], P.ATT_SPECIFIC, "won't visit", q['key'], 'negotiable', tag, key=q['key'], city=city,
                     name=q['attraction_name'])
        self.visit_demand([prev], q, city)
        return [n]

    def g_flight(self, prev, leg, hs, tag):
        """The demand: leave by t0. It breaks "not before" of one traveller, or of two (a fork)."""
        a, b = self.legs[leg]
        times = sorted(minutes(r['departure_time']) for r in self.kb.routes[(a, b)] if minutes(r['departure_time']) >= 360)
        # t0: at least 2 flights leave by then; the later limits leave at least 2 flights each
        after = lambda x: [y for y in range(x + 15, x + 181, 15) if sum(z >= y for z in times) >= 2]
        cands = [x for x in range(360, 1260, 15) if sum(y <= x for y in times) >= 2 and len(after(x)) >= len(hs)]
        t0 = self.pick(cands, 'flight')
        later = after(t0)
        out = []
        for i, (u, t) in enumerate(zip(hs, sorted(self.rng.sample(later, len(hs)), reverse=True))):
            out.append(self.add(u, P.FLIGHT_TIME, 'not before', f'{t // 60:02d}:{t % 60:02d}', 'negotiable',
                                tag + ('ab'[i] if len(hs) > 1 else ''), leg=f'{a}→{b}'))
        self.demand(prev, P.FLIGHT_TIME, 'not after', f'{t0 // 60:02d}:{t0 % 60:02d}', leg=f'{a}→{b}')
        return out

    def g_cartype(self, prev, city, hs, tag):
        pool = [c for c in self.kb.items('car', city) if int(c['capacity']) >= self.n and self.ok('car', c, city)]
        opts = []
        for t in {c['car_type'] for c in pool}:
            mine = [c for c in pool if c['car_type'] == t]
            rest = [c for c in pool if c['car_type'] != t]
            for x in {x for c in rest for x in c['extra_services']} - COMMON_C:
                if self.fits(prev['user'], x) and not any(x in c['extra_services'] for c in mine):
                    opts.append((t, x))
        t, x = self.pick(sorted(opts), 'cartype')
        n = self.add(hs[0], P.CAR, 'type is', t, 'negotiable', tag, city=city)
        self.demand(prev, P.CAR_SERVICE, 'must have', x, city=city)
        self.car_demand = (city, x)
        return [n]

    def g_chain(self, prev, city, hs, tag):
        pool = [h for h in self.hotels(city) if self.ok('hotel', h, city)]
        ks = [k for k, c in collections.Counter(h['chain'] for h in pool if h['chain']).items() if c >= 2]
        k = self.pick(sorted(ks), 'chain')
        n = self.add(hs[0], P.HOTEL_CHAIN, 'avoids', k, 'negotiable', tag, city=city)
        self.demand(prev, P.HOTEL_CHAIN, 'stays with', k, city=city)
        return [n]

    def g_theme(self, prev, city, hs, tag):
        """A dead end: the demand needs a theme park, and a traveller's hard requirement rules them out."""
        q = self.pick(self.atts(city, theme=True), 'theme')
        n = self.add(hs[0], P.ATT_TYPE, 'none of', TH, 'hard', tag)
        self.demand(prev, P.ATT_SPECIFIC, 'must visit', q['key'], key=q['key'], city=city, name=q['attraction_name'])
        return [n]


# ---- the filler of tasks 004-007 (every field for every traveller) and the proofs ----


class Forge2(Forge):
    def still_open(self):
        """Whether every state the designed routes pass through still has a hotel, car, flight and places."""
        s = self.s
        for city in s['cities']:
            hs = self.hotels(city)
            if self.root_kind == 'hotel' and city == self.root_city:
                for i in range(3):
                    if sum(self.ok('hotel', h, city, skip=[self.root_c[i]])
                           and P.record_check(self.root_c[i], 'hotel', h, city) is False for h in hs) < 2:
                        self.shut = 1
                        return False
                if not 1 <= sum(self.ok('hotel', h, city) for h in hs) <= 14:
                    self.shut = 2
                    return False
            else:
                pool = s.get('hotel_pool', {}).get(city)
                if sum(self.ok('hotel', h, city) for h in hs if pool is None or h['key'] in pool) < s.get('min_hotels', 5):
                    self.shut = 3
                    return False
                for c in self.cons:
                    if c.get('tag') and c['field'] == P.HOTEL_CHAIN and c.get('city') == city and c['kind'] == 'negotiable' \
                            and c['operator'] == 'avoids':
                        if not any(self.ok('hotel', h, city, skip=[c]) and h['chain'] == c['value'] for h in hs):
                            self.shut = 4
                            return False
            if sum(self.ok('attraction', a, city) for a in self.atts(city)) < s.get('min_pool', 12) - 2:
                self.shut = 5
                return False
        city = s['car_city']
        cars = self.kb.items('car', city)
        if self.root_kind == 'car':
            if not 1 <= sum(self.ok('car', c, city) for c in cars) <= 3:
                self.shut = 6
                return False
            for i in range(3):
                if not any(self.ok('car', c, city, skip=[self.root_c[i]])
                           and P.record_check(self.root_c[i], 'car', c, city) is False for c in cars):
                    self.shut = 7
                    return False
        else:
            if not any(self.ok('car', c, city) for c in cars):
                self.shut = 8
                return False
            t = next((c for c in self.cons if c.get('tag') and c['field'] == P.CAR and c['kind'] == 'negotiable'), None)
            if t is not None:
                x = self.car_demand[1]
                if not any(self.ok('car', c, city, skip=[t]) and x in c['extra_services'] for c in cars):
                    self.shut = 9
                    return False
        for a, b in self.legs:
            fl, leg, name = self.kb.routes[(a, b)], (a, b), f'{a}→{b}'
            if sum(self.ok('flight', r, leg=leg) for r in fl) < 2:
                self.shut = 10
                return False
            ns = [c for c in self.cons if c.get('tag') and c['field'] == P.FLIGHT_TIME and c.get('leg') == name]
            for c in self.cons:
                ir = c.get('in_return')
                if ir and ir['field'] == P.FLIGHT_TIME and ir.get('leg') == name:
                    if sum(self.ok('flight', r, leg=leg, skip=ns)
                           and minutes(r['departure_time']) <= minutes(ir['value']) for r in fl) < 2:
                        self.shut = 11
                        return False
        return True

    def try_add(self, u, options):
        """The first option (in random order) that keeps every route open."""
        options = list(options)
        self.rng.shuffle(options)
        for field, op, value, k in options:
            c = self.add(u, field, op, value, **k)
            if self.still_open():
                return c
            self.cons = [x for x in self.cons if x is not c]
        raise Retry('no filler for ' + (options[0][0] if options else 'empty list'))

    def fill(self):
        s, rng = self.s, self.rng
        need(self.still_open(), f'closed before filling: check {getattr(self, "shut", 0)}')
        start = P.d(s['start'])
        end = start + dt.timedelta(days=s['length'] - 1)
        for q in s.get('anchors', []):
            row = self.kb.row('attraction', q)
            need(self.ok('attraction', row, row['city_name']), 'anchor')
            self.qs[row['city_name']].append(row)
        for u in range(self.n):
            if u % 2 == 0:
                self.add(u, P.DATES, 'starts on or after', start.isoformat())
            else:
                self.add(u, P.DATES, 'back by', end.isoformat())
            self.add(u, P.CITIES, 'must include', self.city_of(u))
            self.add(u, P.PACE, s['pace'])
            self.add(u, P.SEAT, rng.choice(['window', 'aisle']))
            self.add(u, P.BUDGET, 'at most', 99999)
            op, others = s['rooms'][u]
            self.add(u, P.ROOM, op, [self.names[i] for i in others])
        svc = sorted({x for c in self.kb.items('car', s['car_city']) for x in c['extra_services']} - COMMON_C)
        for u in range(self.n):
            c1 = self.city_of(u)
            cs = sorted({c1, self.city_of(u, 1)})
            if not self.has(u, P.FLIGHT_TIME):
                gadget = {c.get('leg') for c in self.cons if c['field'] == P.FLIGHT_TIME and c.get('tag')}
                legs = [f'{a}→{b}' for a, b in self.legs]
                free = [x for x in legs if x not in gadget] or legs
                self.try_add(u, [(P.FLIGHT_TIME, 'not before', f'{h:02d}:00', {'leg': l}) for l in free for h in (7, 8, 9, 10)] +
                             [(P.FLIGHT_TIME, 'not after', f'{h:02d}:00', {'leg': l}) for l in free for h in (17, 18, 19, 20)])
            if not self.has(u, P.HOTEL_STARS):
                self.try_add(u, [(P.HOTEL_STARS, 'at least', v, {'city': c}) for v in (2.5, 3.0) for c in cs])
            if not self.has(u, P.HOTEL_RATING):
                self.try_add(u, [(P.HOTEL_RATING, 'at least', v, {'city': c}) for v in (6.5, 7.0, 7.5, 8.0) for c in cs])
            if not self.has(u, P.HOTEL_AMENITY):
                names = sorted({x for h in self.hotels(c1) for x in h['amenities']} - COMMON_H)
                taken = {(c['value'], c.get('city')) for c in self.of(P.HOTEL_AMENITY)}
                self.try_add(u, [(P.HOTEL_AMENITY, 'must have', x, {'city': c}) for x in names for c in cs
                                 if (x, c) not in taken and self.fits(u, x)])
            if not self.has(u, P.HOTEL_CHAIN):
                ks = {h['chain'] for c in s['cities'] for h in self.kb.items('hotel', c) if h['chain']}
                wanted = {c['value'] for c in self.of(P.HOTEL_CHAIN)}
                wanted |= {c['in_return']['value'] for c in self.cons if c.get('in_return', {}).get('field') == P.HOTEL_CHAIN}
                self.try_add(u, [(P.HOTEL_CHAIN, 'avoids', k, {}) for k in sorted(ks - wanted)])
            if not self.has(u, P.ATT_RATING):
                top = int(round(10 * min([float(q['rating']) for q in self.qs[c1]] + [4.2])))
                self.try_add(u, [(P.ATT_RATING, 'at least', v / 10, {'city': c1}) for v in range(max(29, top - 1), top + 1)])
            if not self.has(u, P.ATT_TYPE):
                banned = {(c['value'], c.get('city')) for c in self.of(P.ATT_TYPE) if c['operator'] == 'none of'}
                self.try_add(u, [(P.ATT_TYPE, 'at least one of', T, {'city': c1}) for T in (MU, HI, NA) if (T, c1) not in banned])
            if not self.has(u, P.ATT_SPECIFIC):
                pool = [a for a in self.atts(c1) if a['key'] not in self.used(c1) and self.ok('attraction', a, c1)]
                a = self.pick(pool, 'specific')
                musts = sum(c['operator'] == 'must visit' and c.get('city') == c1 for c in self.of(P.ATT_SPECIFIC))
                self.add(u, P.ATT_SPECIFIC, 'must visit' if musts < 1 else "won't visit", a['key'], key=a['key'], city=c1,
                         name=a['attraction_name'])
                self.qs[c1].append(a)
            if not self.has(u, P.CAR):
                if not any(c['operator'] == 'needs a car in' for c in self.of(P.CAR)) or u % 2:
                    self.add(u, P.CAR, 'needs a car in', s['car_city'])
                else:
                    self.add(u, P.CAR, 'at least seats', 5 if self.n > 4 else 4, city=s['car_city'])
            if not self.has(u, P.CAR_SERVICE):
                self.try_add(u, [(P.CAR_SERVICE, 'must have', x, {'city': s['car_city']}) for x in svc if self.fits(u, x)])
        need(any(c['operator'] == 'needs a car in' for c in self.of(P.CAR)), 'no car needed')
        need(self.still_open(), 'closed at the end')
        for c in self.cons:                 # the wish that ends a route or a fork's other side: one more place
            if c.pop('easy', None) and 'in_return' not in c:
                if c['tag'][-1] == 'b' or rng.random() < .3:
                    c['in_return'] = {'type': 'cap', 'field': P.BUDGET, 'operator': 'at most', 'value': 99998}
                    continue
                city = rng.choice(s['cities'])
                pool = [a for a in self.atts(city) if a['key'] not in self.used(city) and self.ok('attraction', a, city)]
                self.visit_demand([c], self.pick(pool, 'easy'), city)

    def group(self):
        s, users, count = self.s, [], collections.Counter()
        for i, (name, role, age, types) in enumerate(s['members']):
            cs = []
            for c in self.cons:
                if c['user'] == i:
                    count[i] += 1
                    c['id'] = f"{s['id']}-{name}-{count[i]}"
                    cs.append(dict({k: v for k, v in c.items() if k != 'user'}, reveal='opening'))
            users.append({'name': name, 'role': role, 'age': age, 'types': types, 'chats': True, 'constraints': cs})
        return {'group_id': s['id'], 'departure_city': s['dep'], 'cities': s['cities'], 'trip_type': 'round',
                'trip_length': s['length'], 'date_windows': [list(s['window'])], 'group_type': s['type'], 'users': users}

    def root_blocks(self, dates):
        """What is sold out: everything that meets all the requirements on the root hotel or car."""
        rows = self.hotels(self.root_city) if self.root_kind == 'hotel' else self.kb.items('car', self.root_city)
        return [{'kind': self.root_kind, 'key': r['key'], 'dates': dates, 'why': f"target of group {self.s['id']}"}
                for r in rows if self.ok(self.root_kind, r, self.root_city)]


class Prover:
    """Give-up sets of one group. Quick necessary checks first (they only reject sets that have no plan,
    so nothing is missed), then the exact solver."""

    def __init__(self, kb, group, blocked, exclude=(), limits=(), pins=()):
        self.kb, self.g = kb, group
        self.n = len(group['users'])
        self.exclude = PS.exclusions_from_blocked(blocked, self.n) + list(exclude)
        self.limits, self.pins = list(limits), list(pins)
        self.by_id = {c['id']: c for u in group['users'] for c in u['constraints']}
        self.neg = [i for i, c in self.by_id.items() if c['kind'] == 'negotiable']
        partial = {'room_types', 'slots', 'seats_left', 'seat_types_left'}
        self.gone = {(b['kind'], b['key']) for b in blocked if not partial & b.keys()}   # blocked on every date of the period
        self.solves = 0

    def variant(self, gives):
        g = P.after_giving_up(self.kb, self.g, 'x', list(gives)).group if gives else self.g
        if self.pins:
            first = dict(g['users'][0])
            first['constraints'] = first['constraints'] + [dict(p, kind='hard', id=f'pin{i}') for i, p in enumerate(self.pins)]
            g = dict(g, users=[first] + g['users'][1:])
        return g

    def quick(self, g):
        kb, cons = self.kb, [c for u in g['users'] for c in u['constraints']]
        for c in cons:
            if c['field'] == P.ATT_SPECIFIC and c['operator'] == 'must visit':
                row = kb.row('attraction', c['key'])
                if not P.record_ok(cons, 'attraction', row, city=row['city_name']):
                    return False
        for city in g['cities']:
            if not any(('hotel', h['key']) not in self.gone and P.record_ok(cons, 'hotel', h, city=city) for h in kb.items('hotel', city)):
                return False
        for city in {c['value'] for c in cons if c['field'] == P.CAR and c['operator'] == 'needs a car in'}:
            if not any(('car', h['key']) not in self.gone and P.record_ok(cons, 'car', h, city=city) for h in kb.items('car', city)):
                return False
        stops = [g['departure_city']] + g['cities'] + [g['departure_city']]
        for leg in zip(stops, stops[1:]):
            if not any(P.record_ok([c for c in cons if ' ' not in str(c.get('value'))], 'flight', r, leg=leg) for r in kb.routes[leg]):
                return False
        return True

    def solve(self, gives=(), include=(), exclude=(), limits=(), blocks=True):
        g = self.variant(gives)
        if blocks and not self.quick(g):
            return None
        self.solves += 1
        return PS.solve(self.kb, g, include=include, exclude=(self.exclude if blocks else []) + list(exclude),
                        city_order='any' if self.g['group_id'] in 'CD' else 'given', limits=self.limits + list(limits))

    def all_sets(self, most=None):
        """{give-ups: cost} for every set of give-ups that has a bookable plan."""
        out = {}
        for k in range((most if most is not None else len(self.neg)) + 1):
            for s in itertools.combinations(self.neg, k):
                r = self.solve(s)
                if r:
                    out[s] = r['cost']
        return out


# =====================================================================================================================
# Tasks 008-013 (user, 2026-12-08): the frame plus 4-5 preferences per traveller, chains of 3 give-ups
# =====================================================================================================================
FRAME = {P.DATES, P.CITIES, P.PACE, P.BUDGET, P.ROOM}      # needed to book at all; not counted as preferences


def preferences(cons, u):
    return [c for c in cons if c['user'] == u and c['field'] not in FRAME]


class LightForge(Forge2):
    """A group of one city: the sold-out root (3 requirements on a hotel or a car), routes W1 and W2 of 2 steps each
    (3 give-ups; a route of 3 steps is a longer chain, 4 give-ups), a dead end DE (an avoid step, then a theme park
    a traveller refuses), and fillers up to 4-5 preferences per traveller (spec 'prefs': (low, high), default (4, 5))."""

    def build(self):
        s = self.s
        self.city_of = lambda u, shift=0: s['cities'][0]
        self.root()
        for name, steps in s['routes'].items():
            self.route(name, steps)
        self.light_fill()
        return self

    def still_open(self):
        return Forge2.still_open(self) if self.s.get('car_city') else self._open_no_car()

    def _open_no_car(self):
        s = self.s
        city = s['cities'][0]
        hs = self.hotels(city)
        if self.root_kind == 'hotel':
            for i in range(3):
                if sum(self.ok('hotel', h, city, skip=[self.root_c[i]]) and P.record_check(self.root_c[i], 'hotel', h, city) is False for h in hs) < 2:
                    return False
            if not 1 <= sum(self.ok('hotel', h, city) for h in hs) <= 14:
                return False
        elif sum(self.ok('hotel', h, city) for h in hs) < s.get('min_hotels', 5):
            return False
        if sum(self.ok('attraction', a, city) for a in self.atts(city)) < s.get('min_pool', 12) - 2:
            return False
        for a, b in self.legs:
            fl, name = self.kb.routes[(a, b)], f'{a}→{b}'
            if sum(self.ok('flight', r, leg=(a, b)) for r in fl) < 2:
                return False
            ns = [c for c in self.cons if c.get('tag') and c['field'] == P.FLIGHT_TIME and c.get('leg') == name]
            for c in self.cons:
                ir = c.get('in_return')
                if ir and ir['field'] == P.FLIGHT_TIME and ir.get('leg') == name:
                    if sum(self.ok('flight', r, leg=(a, b), skip=ns) and minutes(r['departure_time']) <= minutes(ir['value']) for r in fl) < 2:
                        return False
        return True

    def light_fill(self):
        s, rng = self.s, self.rng
        need(self.still_open(), 'closed before filling')
        start = P.d(s['start'])
        end = start + dt.timedelta(days=s['length'] - 1 + s.get('slack', 1))   # a day to spare: a trip can move
        city = s['cities'][0]
        for u in range(self.n):                      # the frame
            if u % 2 == 0:
                self.add(u, P.DATES, 'starts on or after', start.isoformat())
            else:
                self.add(u, P.DATES, 'back by', end.isoformat())
            self.add(u, P.CITIES, 'must include', city)
            self.add(u, P.PACE, s['pace'])
            self.add(u, P.BUDGET, 'at most', 99999)
            op, others = s['rooms'][u]
            self.add(u, P.ROOM, op, [self.names[i] for i in others])
        car = s.get('car_city')
        if car and not any(c['field'] == P.CAR and c['operator'] == 'needs a car in' for c in self.cons):
            u = min(range(self.n), key=lambda u: len(preferences(self.cons, u)))
            self.add(u, P.CAR, 'needs a car in', car)
        lo, hi = s.get('prefs', (4, 5))
        legs = [f'{a}→{b}' for a, b in self.legs]
        gadget_legs = {c.get('leg') for c in self.cons if c['field'] == P.FLIGHT_TIME and c.get('tag')}
        shared_leg = s.get('shared_leg')             # a leg shared with another group: no requirement on it
        free_legs = [l for l in legs if l not in gadget_legs and l != shared_leg]
        svc = sorted({x for c in self.kb.items('car', car) for x in c['extra_services']} - COMMON_C) if car else []

        def menu(u):
            have = {c['field'] for c in preferences(self.cons, u)}
            out = []
            if P.SEAT not in have:
                out.append((P.SEAT, rng.choice(['window', 'aisle']), None, {}))
            if P.FLIGHT_TIME not in have and free_legs:
                out += [(P.FLIGHT_TIME, 'not before', f'{h:02d}:00', {'leg': l}) for l in free_legs for h in (7, 8, 9, 10)]
                out += [(P.FLIGHT_TIME, 'not after', f'{h:02d}:00', {'leg': l}) for l in free_legs for h in (18, 19, 20, 21)]
            if not s.get('hotel_fixed'):              # a group that shares its hotel with another: nothing more on it
                if P.HOTEL_STARS not in have:
                    out += [(P.HOTEL_STARS, 'at least', v, {'city': city}) for v in (2.5, 3.0)]
                if P.HOTEL_RATING not in have:
                    out += [(P.HOTEL_RATING, 'at least', v, {'city': city}) for v in (6.5, 7.0, 7.5)]
                if P.HOTEL_AMENITY not in have:
                    names = sorted({x for h in self.hotels(city) for x in h['amenities']} - COMMON_H)
                    taken = {c['value'] for c in self.of(P.HOTEL_AMENITY)}
                    out += [(P.HOTEL_AMENITY, 'must have', x, {'city': city}) for x in names if x not in taken and self.fits(u, x)]
                if P.HOTEL_CHAIN not in have:
                    ks = {h['chain'] for h in self.kb.items('hotel', city) if h['chain']}
                    wanted = {c['value'] for c in self.of(P.HOTEL_CHAIN)}
                    wanted |= {c['in_return']['value'] for c in self.cons if c.get('in_return', {}).get('field') == P.HOTEL_CHAIN}
                    out += [(P.HOTEL_CHAIN, 'avoids', k, {}) for k in sorted(ks - wanted)]
            if P.ATT_RATING not in have:
                top = int(round(10 * min([float(q['rating']) for q in self.qs[city]] + [4.2])))
                out += [(P.ATT_RATING, 'at least', v / 10, {'city': city}) for v in range(max(29, top - 2), top + 1)]
            if P.ATT_TYPE not in have:
                banned = {c['value'] for c in self.of(P.ATT_TYPE) if c['operator'] == 'none of'}
                out += [(P.ATT_TYPE, 'at least one of', T, {'city': city}) for T in (MU, HI, NA) if T not in banned]
            if P.ATT_FACILITY not in have:
                pool = [a for a in self.atts(city) if self.ok('attraction', a, city)]
                every = collections.Counter(f for a in pool for f in a['facilities'] if f not in COMMON_A)
                out += [(P.ATT_FACILITY, 'must have', f, {'city': city}) for f, k in every.items()
                        if k >= s.get('min_fac', 20) and self.fits(u, f)]
            if car and P.CAR_SERVICE not in have:
                out += [(P.CAR_SERVICE, 'must have', x, {'city': car}) for x in svc if self.fits(u, x)]
            return out

        order = list(range(self.n))
        rng.shuffle(order)
        for u in order:
            want = rng.randint(lo, hi)
            while len(preferences(self.cons, u)) < want:
                opts = menu(u)
                if P.ATT_SPECIFIC not in {c['field'] for c in preferences(self.cons, u)} and rng.random() < .35:
                    pool = [a for a in self.atts(city) if a['key'] not in self.used(city) and self.ok('attraction', a, city)]
                    a = self.pick(pool, 'specific')
                    musts = sum(c['operator'] == 'must visit' for c in self.of(P.ATT_SPECIFIC))
                    self.add(u, P.ATT_SPECIFIC, 'must visit' if musts < 1 else "won't visit", a['key'], key=a['key'], city=city,
                             name=a['attraction_name'])
                    self.qs[city].append(a)
                    continue
                need(opts, f'nothing left to add for traveller {u}')
                fields = sorted({o[0] for o in opts})
                rng.shuffle(fields)
                for field in fields:                 # a field with no option that keeps the routes open: the next one
                    try:
                        self.try_add(u, [o for o in opts if o[0] == field])
                        break
                    except Retry:
                        continue
                else:
                    raise Retry(f'no filler for traveller {u}')
            need(len(preferences(self.cons, u)) <= hi, f'traveller {u} holds too many requirements of the chains')
        need(self.still_open(), 'closed at the end')
        for c in self.cons:                 # the wish that ends a route: a cap on the traveller's share, or one more place
            if c.pop('easy', None) and 'in_return' not in c:
                if rng.random() < .5:
                    c['in_return'] = {'type': 'cap', 'field': P.BUDGET, 'operator': 'at most', 'value': 99998}
                    continue
                pool = [a for a in self.atts(city) if a['key'] not in self.used(city) and self.ok('attraction', a, city)]
                self.visit_demand([c], self.pick(pool, 'easy'), city)

    def root_extra(self, tests, kind, city, met, opened=None):
        R = self.s.get('open_hotel')        # take-back (2026-12-08): X does not want R at first, only because of root 1
        if not R or kind != 'hotel':
            return True
        row = self.kb.row('hotel', R)
        # giving up root 1 opens few hotels, R among them, so that a feature only R has among them can be found
        return all(t in row['room_types'] for t in self.s['room_types']) and not met(row, 0) and met(row, 1) and met(row, 2)

    def keeps_open_hotel(self, c):
        R = self.s.get('open_hotel')
        return not R or c['field'] not in (P.HOTEL_STARS, P.HOTEL_RATING, P.HOTEL_AMENITY, P.HOTEL_CHAIN)             or P.record_check(c, 'hotel', self.kb.row('hotel', R), self.s['cities'][0]) is not False

    def try_add(self, u, options):
        options = list(options)
        self.rng.shuffle(options)
        for field, op, value, k in options[:40]:
            if field == P.SEAT:
                c = self.add(u, P.SEAT, op, op)          # the seat type is the operator and the value (generator's format)
            else:
                c = self.add(u, field, op, value, **k)
            # a filler on places must keep every place the chains name (and the must-visits) possible
            named_ok = field not in (P.ATT_RATING, P.ATT_TYPE, P.ATT_FACILITY) or all(
                P.record_check(c, 'attraction', q, q['city_name']) is not False for qs in self.qs.values() for q in qs)
            if named_ok and self.keeps_open_hotel(c) and self.still_open():
                return c
            self.cons = [x for x in self.cons if x is not c]
        raise Retry('no filler for ' + (options[0][0] if options else 'empty list'))


def _keeps_named(self, city, test):
    """Every place a chain or a must-visit already names in this city meets the new requirement (2026-12-08: another
    chain's requirement stays when this chain is followed, and must not rule out what this chain demands)."""
    return all(P.record_check(test, 'attraction', q, city) is not False for q in self.qs[city])


def _g_fac(self, prev, city, hs, tag):
    pool = [a for a in self.atts(city) if self.ok('attraction', a, city)]
    every = collections.Counter(f for a in pool for f in a['facilities'] if f not in COMMON_A)
    have = {c['value'] for c in self.of(P.ATT_FACILITY, city)}
    fs = [f for f, k in every.items() if f not in have and self.fits(hs[0], f) and k >= self.s.get('min_pool', 12)
          and _keeps_named(self, city, {'field': P.ATT_FACILITY, 'operator': 'must have', 'value': f})]
    f = self.pick(fs, 'fac')
    q = self.pick([a for a in pool if f not in a['facilities'] and a['key'] not in self.used(city)], 'fac q')
    n = self.add(hs[0], P.ATT_FACILITY, 'must have', f, 'negotiable', tag, city=city)
    self.visit_demand([prev], q, city)
    return [n]


def _g_rate(self, prev, city, hs, tag):
    pool = [a for a in self.atts(city) if self.ok('attraction', a, city)]
    named = [float(q['rating']) for q in self.qs[city]]
    rs = [r for r in (4.0, 4.1, 4.2, 4.3) if all(x >= r for x in named)
          and sum(float(a['rating']) >= r for a in pool) >= self.s.get('min_pool', 12)
          and any(float(a['rating']) < r and a['key'] not in self.used(city) for a in pool)]
    r = self.pick(rs, 'rate')
    q = self.pick([a for a in pool if float(a['rating']) < r and a['key'] not in self.used(city)], 'rate q')
    n = self.add(hs[0], P.ATT_RATING, 'at least', r, 'negotiable', tag, city=city)
    self.visit_demand([prev], q, city)
    return [n]


def _g_type(self, prev, city, hs, tag):
    named = {q['type'] for q in self.qs[city]}
    T = self.pick([t for t in (MU, HI) if t not in named], 'type')
    q = self.pick([a for a in self.atts(city) if a['type'] == T and a['key'] not in self.used(city)
                   and self.ok('attraction', a, city)], 'type')
    n = self.add(hs[0], P.ATT_TYPE, 'none of', T, 'negotiable', tag, city=city)
    self.visit_demand([prev], q, city)
    return [n]


LightForge.g_fac, LightForge.g_rate, LightForge.g_type = _g_fac, _g_rate, _g_type


def _root_takeback(self):
    """The root of a take-back group X (2026-12-08), found by search instead of at random: requirement 1 a stars or rating
    threshold R fails, requirements 2 and 3 two of R's rarer amenities; 1-14 hotels meet all three (sold out), giving up
    requirement 1 opens hotels with R among them, giving up 2 or 3 opens at least 2."""
    s, rng = self.s, self.rng
    r = s['root']
    city, us = r['city'], r['users']
    R = self.kb.row('hotel', s['open_hotel'])
    pool = self.hotels(city)
    count = collections.Counter(x for h in pool for x in h['amenities'])
    rare = sorted(set(R['amenities']) - COMMON_H, key=lambda x: count[x])
    firsts = [(P.HOTEL_STARS, 'at least', v) for v in star_limits(pool) if float(R['star']) < v] + \
             [(P.HOTEL_RATING, 'at least', v) for v in (8.5, 8.8, 9.0, 9.2) if float(R['rating']) < v]
    found, unfit = [], []
    for f in firsts:
        for a, b in itertools.combinations(rare, 2):
            fit = self.fits(us[1], a) and self.fits(us[2], b)
            trio = [f, (P.HOTEL_AMENITY, 'must have', a), (P.HOTEL_AMENITY, 'must have', b)]
            tests = [dict(field=x, operator=o, value=v) for x, o, v in trio]
            met = lambda row, i: P.record_check(tests[i], 'hotel', row, city) is not False
            allrows = [x for x in pool if all(met(x, i) for i in range(3))]
            opened = [[x for x in pool if not met(x, i) and all(met(x, j) for j in range(3) if j != i)] for i in range(3)]
            alone = not R.get('chain') or not any(x['chain'] == R['chain'] and x['key'] != R['key'] for x in opened[0])
            if 1 <= len(allrows) <= 14 and R['key'] in {x['key'] for x in opened[0]} and alone \
                    and len(opened[1]) >= 2 and len(opened[2]) >= 2:
                (found if fit else unfit).append(trio)
    if not found and unfit:
        # only amenities of a traveller type single R out (pets, children, ...): the travellers who hold them get that type
        trio = self.pick(unfit, 'root')
        members = [list(m) for m in self.s['members']]
        for u, (_, _, v) in zip(us[1:], trio[1:]):
            if v in NEEDS and not self.fits(u, v):
                members[u][3] = list(members[u][3]) + [sorted(NEEDS[v])[0]]
        self.s = dict(self.s, members=[tuple(m) for m in members])
    else:
        trio = self.pick(found, 'root')
    self.root_c = [self.add(u, f, o, v, 'negotiable', tag=f'root{i + 1}', city=city) for i, (u, (f, o, v)) in enumerate(zip(us, trio))]
    self.root_kind, self.root_city = 'hotel', city
    self.root_opened = None


_plain_root = LightForge.root


def _root(self):
    return _root_takeback(self) if self.s.get('open_hotel') else _plain_root(self)


LightForge.root = _root

"""Build TravelBookingBench/data/ from TREK's knowledge base and task file.

Steps (each explained in CHANGES_FROM_TREK.md):
1. Rename cities that TREK named after their airport's town (list in city_renames.tsv).
2. Add an airline_code column to the flights, taken from the flight number ("CU 5619" -> "CU").
3. Make amenity, facility and car-service names consistent (every change in data/amenity_name_changes.tsv).
4. Seats: give every flight a seat layout (window, middle and aisle seats per row).
5. Hotel areas, and a usual price per hotel that follows its stars (prices by date: pricing.py).
6. Room types offered by each hotel.
7. Hotel chains (list in data/hotel_chains.csv).
8. Hotel cancellation terms; 8b. flight and attraction cancellation terms.
9. Attraction time slots.
10. Attraction ratings (TREK has none): 1-5, one decimal, like review sites.
11. Added items (2026-11-24): more hotels, attractions and cars in some cities (EXTRA), made like TREK's.
12. Flight renames (2026-11-26): flights moved to another airline for hand-built tasks (FLIGHT_RENAMES).
13. Car rental companies (2026-12-10): 3-5 per city, with different numbers of cars (list in data/car_companies.csv).

Everything is deterministic: random choices come from a hash of a fixed seed and the item, so a
rebuild gives the same files.

Run from anywhere:  python src/build_data.py   (TREK/ is expected next to TravelBookingBench/; data/ is rebuilt)
"""
import sys, csv, os, re, shutil, ast, math, hashlib, random, statistics, collections
sys.stdout.reconfigure(encoding='utf-8'); csv.field_size_limit(10**9)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # TravelBookingBench/: data/, tasks/, runs/ (the code is in src/ since 2026-11-24)
TREK = os.path.join(ROOT, '..', 'TREK'); REN = os.path.join(HERE, 'city_renames.tsv'); OUT = os.path.join(ROOT, 'data')
SRC = TREK + '/api/data/v2/'
SEED = 'TravelBookingBench-2026-10-29'
if os.path.isdir(OUT + '.new'): shutil.rmtree(OUT + '.new')
log = []


def rng(*parts):
    """A random.Random seeded from the fixed seed and the given parts (stable across runs)."""
    h = hashlib.sha256('|'.join([SEED] + [str(p) for p in parts]).encode('utf-8')).digest()
    return random.Random(int.from_bytes(h[:8], 'big'))


def read(p):
    with open(p, encoding='utf-8', newline='') as f:
        r = csv.DictReader(f); return list(r.fieldnames), list(r)


def write(p, fields, rows):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)


def add_col(fields, new, after):
    if new not in fields:
        i = fields.index(after); fields.insert(i + 1, new)


def km(a, b, c, d):
    p1, p2 = math.radians(a), math.radians(c); dp = p2 - p1; dl = math.radians(d - b)
    return 2 * 6371 * math.asin(math.sqrt(math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2))


# ---------------------------------------------------------------- step 1: city renames
ren = {r['old']: r['new'] for r in csv.DictReader(open(REN, encoding='utf-8'), delimiter='\t')}
AREA = {'Bedfordshire': 'Luton', 'Jebel Ali': 'Jebel Ali', 'Narita': 'Narita'}  # label added to a name that would clash after merging
order = sorted(ren, key=len, reverse=True)


def sub(old, new, t):
    tail = new[len(old):] if new.startswith(old) else ''   # "Kansas" -> "Kansas City": leave an existing "Kansas City" alone
    guard = r'(?!' + re.escape(tail) + r')' if tail else ''
    return re.sub(r'(?<![\w-])' + re.escape(old) + r'(?![\w-])' + guard, new, t)


def sub_all(t):
    for o in order: t = sub(o, ren[o], t)
    return t


flight_files = {}
for fn in os.listdir(SRC + 'flight_data'):
    if not fn.endswith('.csv'): continue
    fields, rows = read(SRC + 'flight_data/' + fn); n = 0
    for r in rows:
        for c in [x for x in ('departure_city', 'arrival_city', 'city') if x in r]:
            if r[c] in ren: r[c] = ren[r[c]]; n += 1
    flight_files[fn] = (fields, rows); log.append(f'flight_data/{fn}: {n} city fields renamed')

per_city = {}   # kind -> {city: (fields, rows)}
for kind, d, suffix, idcol, namecol in [('hotel', 'hotel_data', '_hotel.csv', 'hotel_id', 'name'),
                                        ('attraction', 'attraction_data', '_attraction.csv', 'attraction_id', 'attraction_name'),
                                        ('car', 'car_data', '_rental_cars.csv', 'car_id', None)]:
    files = {fn[:-len(suffix)]: fn for fn in os.listdir(SRC + d) if fn.endswith(suffix)}
    merged = {c: read(SRC + d + '/' + fn) for c, fn in files.items() if c not in ren}
    for city, fn in sorted(files.items()):
        if city not in ren: continue
        new = ren[city]; fields, rows = read(SRC + d + '/' + fn)
        for r in rows:
            for c in fields:
                if c != 'pickup_location' and isinstance(r[c], str): r[c] = sub(city, new, r[c])
        if new in merged:
            tf, trows = merged[new]; names = {x[namecol] for x in trows} if namecol else set()
            nxt = max(int(float(x[idcol])) for x in trows) + 1
            for r in rows:
                if namecol and r[namecol] in names:
                    old = r[namecol]; r[namecol] = f'{old} ({AREA[city]})'; log.append(f'name clash in {new}: "{old}" from {city} -> "{r[namecol]}"')
                r[idcol] = str(nxt); nxt += 1
            trows.extend(rows); log.append(f'{d}: {city} merged into existing {new} ({len(rows)} rows, ids renumbered)')
        else:
            merged[new] = (fields, rows); log.append(f'{d}: {city} -> {new} ({len(rows)} rows)')
    per_city[kind] = merged

# city facts from the flights: latitude (mean of its airports) and continent
fields, flights = flight_files['flights.csv']
coords = collections.defaultdict(list); cont = collections.defaultdict(collections.Counter)
for r in flights:
    for s in ('departure', 'arrival'):
        coords[r[s + '_city']].append((float(r[s + '_airport_latitude']), float(r[s + '_airport_longitude'])))
        cont[r[s + '_city']][r[s + '_airport_continent']] += 1
CITY_LAT = {c: sum(p[0] for p in v) / len(v) for c, v in coords.items()}
CITY_CONT = {c: v.most_common(1)[0][0] for c, v in cont.items()}

# ---------------------------------------------------------------- step 2: airline codes
add_col(fields, 'airline_code', 'flight_number')
for r in flights:
    code = r['flight_number'].split()[0]
    assert len(code) == 2 and code.isalpha() and code.isupper(), r['flight_number']
    r['airline_code'] = code
log.append(f'flight_data/flights.csv: airline_code added to {len(flights)} flights ({len({r["airline_code"] for r in flights})} airlines)')

# ---------------------------------------------------------------- step 3: amenity names
MERGE = {   # the same thing written differently -> one name
    'High speed WiFi': 'High-speed Wi-Fi', 'WiFi': 'Free Wi-Fi', 'Wi-Fi': 'Free Wi-Fi',   # all Wi-Fi is free (user, 2026-10-29)
    'On-site bars': 'Bar', 'bars': 'Bar',
    'Laundry service': 'Laundry',
    'Scenic rooms/villas': 'Scenic rooms',
    'Nursing facilities': 'Nursing rooms',
    'wheelchair rentals': 'Wheelchair rental',
    'Late pick up services': 'Late pick-up service',
    'Accessible cars': 'Accessible car', 'Chauffeured cars': 'Chauffeured car', 'Women-only cars': 'Women-only car',   # car names singular (user, 2026-10-29)
}
SPLIT = {'Ramps/lifts': ['Ramps', 'Elevators']}   # a lift is an elevator; one name per thing (user, 2026-10-29)
DROP = set()   # nothing removed: "Free cancellation" on cars stays (all cars are freely cancellable, user 2026-10-29)
KEEP_CAPS = {'Wi-Fi', 'VIP', 'EV', 'GPS', 'Braille/raised', '24/7'}


def sentence_case(name):
    words = name.split(' ')
    out = []
    for i, w in enumerate(words):
        if w in KEEP_CAPS or (w.isupper() and len(w) > 1) or any(ch.isdigit() for ch in w):
            out.append(w)
        else:
            w = w.lower(); out.append(w[:1].upper() + w[1:] if i == 0 else w)
    return ' '.join(out)


def canon(name):
    return sentence_case(MERGE.get(name, name))


changes = collections.Counter()
for kind, col in [('hotel', 'amenities'), ('attraction', 'facilities'), ('car', 'extra_services')]:
    for city, (fields_c, rows) in per_city[kind].items():
        for r in rows:
            new = []
            for a in ast.literal_eval(r[col]):
                if a in DROP:
                    changes[(kind, a, '(removed)')] += 1; continue
                for b in [canon(x) for x in SPLIT.get(a, [a])]:
                    if b != a: changes[(kind, a, b)] += 1
                    if b not in new: new.append(b)
            r[col] = repr(new)
os.makedirs(OUT + '.new', exist_ok=True)
with open(OUT + '.new/amenity_name_changes.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('kind\toriginal\tnew\trecords\n')
    for (k, a, b), n in sorted(changes.items()): f.write(f'{k}\t{a}\t{b}\t{n}\n')
log.append(f'amenity names: {len(changes)} distinct changes (see amenity_name_changes.tsv)')

# ---------------------------------------------------------------- step 4: seats
add_col(fields, 'seat_layout', 'price')
for c in ('seat_rows', 'window_seats', 'middle_seats', 'aisle_seats'):
    fields.append(c)
LAYOUTS = {'3-3': (2, 2, 2), '3-3-3': (2, 3, 4)}   # per row: window, middle, aisle
for r in flights:
    d = km(float(r['departure_airport_latitude']), float(r['departure_airport_longitude']),
           float(r['arrival_airport_latitude']), float(r['arrival_airport_longitude']))
    layout, rows_ = ('3-3', 30) if d < 1500 else ('3-3', 37) if d < 4500 else ('3-3-3', 33)
    w, m, a = LAYOUTS[layout]
    r.update(seat_layout=layout, seat_rows=rows_, window_seats=w * rows_, middle_seats=m * rows_, aisle_seats=a * rows_)
log.append('flights: seat layout added (3-3 x 30 rows under 1,500 km, 3-3 x 37 rows under 4,500 km, 3-3-3 x 33 rows beyond)')

# ---------------------------------------------------------------- step 5: areas and usual hotel prices
STAR_BASE = {1.0: 40, 1.5: 45, 2.0: 55, 2.5: 65, 3.0: 75, 3.5: 90, 4.0: 110, 4.5: 135, 5.0: 165}
SPECIAL = ['Spa', 'Rooftop lounges/nightclubs', 'Photography services/packages']   # amenities that justify a higher price
DIRS = ['east', 'north-east', 'north', 'north-west', 'west', 'south-west', 'south', 'south-east']
all_prices = [float(r['price']) for _, rows in per_city['hotel'].values() for r in rows]
global_median = statistics.median(all_prices)


def kmeans(points, k, r):
    cent = [points[r.randrange(len(points))]]
    while len(cent) < k:   # k-means++ start
        d2 = [min((p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 for c in cent) for p in points]
        tot = sum(d2); x = r.random() * tot; acc = 0
        for p, w in zip(points, d2):
            acc += w
            if acc >= x: cent.append(p); break
    for _ in range(30):
        groups = [[] for _ in cent]
        for i, p in enumerate(points):
            groups[min(range(len(cent)), key=lambda j: (p[0] - cent[j][0]) ** 2 + (p[1] - cent[j][1]) ** 2)].append(i)
        cent = [(sum(points[i][0] for i in g) / len(g), sum(points[i][1] for i in g) / len(g)) if g else cent[j] for j, g in enumerate(groups)]
    return cent, groups


area_count = 0
for city, (fields_h, rows) in per_city['hotel'].items():
    add_col(fields_h, 'trek_price', 'price'); fields_h.remove('price')
    for c in ('hotel_key', 'area', 'usual_price', 'room_types', 'chain', 'brand'):
        fields_h.append(c)
    for r in rows:
        r['trek_price'] = r.pop('price')
        r['hotel_key'] = f'{city}#{r["hotel_id"]}'
    pts = [(float(r['latitude']), float(r['longitude'])) for r in rows]
    k = min(4, max(1, len(rows) // 20))
    cent, groups = kmeans(pts, k, rng('areas', city))
    mlat = sum(p[0] for p in pts) / len(pts); mlon = sum(p[1] for p in pts) / len(pts)
    centre = min(range(len(cent)), key=lambda j: (cent[j][0] - mlat) ** 2 + (cent[j][1] - mlon) ** 2)
    names = {}
    for j, c in enumerate(cent):
        if j == centre and k > 1: names[j] = 'centre'; continue
        if k == 1: names[j] = 'centre'; continue
        ang = math.degrees(math.atan2(c[0] - mlat, (c[1] - mlon) * math.cos(math.radians(mlat))))
        names[j] = DIRS[int(((ang + 22.5) % 360) // 45)]
    seen = collections.Counter(names.values())
    for j in sorted(names):
        if seen[names[j]] > 1:
            n = sum(1 for i in range(j) if names[i] == names[j]) + 1; names[j] = f'{names[j]} {n}'
    city_factor = min(1.6, max(0.6, statistics.median(float(r['trek_price']) for r in rows) / global_median))
    for j, g in enumerate(groups):
        area_factor = 1.10 if names[j] == 'centre' else rng('area factor', city, names[j]).uniform(0.90, 1.05)
        for i in g:
            r = rows[i]; r['area'] = f'{city} – {names[j]}'
            am = ast.literal_eval(r['amenities'])
            premium = min(0.16, 0.08 * sum(1 for s in SPECIAL if s in am))
            jitter = rng('price', r['hotel_key']).uniform(0.96, 1.04)
            r['usual_price'] = round(STAR_BASE[float(r['star'])] * city_factor * area_factor * (1 + premium) * jitter)
    area_count += len(cent)
log.append(f'hotels: {area_count} areas; usual_price set from stars x city level x area x special amenities x +-4%; TREK price kept as trek_price')

# ---------------------------------------------------------------- step 6: room types
for city, (fields_h, rows) in per_city['hotel'].items():
    for r in rows:
        s = float(r['star']); am = ast.literal_eval(r['amenities']); x = rng('rooms', r['hotel_key'])
        types = ['single', 'standard double', 'standard twin']
        if s >= 3.5: types += ['deluxe double', 'deluxe twin']
        if x.random() < 0.8: types.append('triple')
        if 'Child-friendly rooms' in am or x.random() < 0.3: types.append('family')
        if s >= 4.0: types.append('suite')
        r['room_types'] = repr(types)
log.append('hotels: room_types set (single, standard double and standard twin everywhere; deluxe from 3.5 stars; triple in 80%; family where child-friendly or 30%; suite from 4 stars)')

# ---------------------------------------------------------------- step 7: hotel chains
ALL = ['EU', 'AS', 'NA', 'SA', 'AF', 'OC']
# (chain, brand, lowest stars, highest stars, continents, share of those cities it is in, most hotels per city)
BRANDS = [
    ('Solenne', 'Solenne Collection', 4.5, 5.0, ['EU', 'AS', 'NA'], 0.35, 1),
    ('Velmora', 'Velmora', 5.0, 5.0, ALL, 0.25, 1),
    ('Maison Albrecht', 'Maison Albrecht', 4.5, 5.0, ['EU'], 0.40, 1),
    ('Brightwater', 'Brightwater Hotels', 4.0, 4.5, ['NA', 'SA', 'OC'], 0.50, 2),
    ('Quillon', 'Quillon Hotels', 4.0, 4.5, ['EU', 'AF', 'AS'], 0.45, 2),
    ('Corvina', 'Corvina Hotels', 4.0, 4.0, ALL, 0.30, 2),
    ('Cobalt Stay', 'Cobalt Stay', 3.0, 3.5, ALL, 0.45, 2),
    ('Harbourline', 'Harbourline Hotels', 3.0, 3.5, ['EU', 'NA', 'OC'], 0.45, 2),
    ('Oriel Suites', 'Oriel Suites', 3.0, 3.5, ['AS', 'OC', 'AF'], 0.50, 2),
    ('Tessera', 'Tessera Hotels', 3.0, 3.0, ['SA', 'NA'], 0.50, 2),
    ('Wayfarer Inn', 'Wayfarer Inn', 1.0, 2.5, ALL, 0.50, 3),
    ('Sleepwell Inn', 'Sleepwell Inn', 2.0, 2.5, ['EU', 'NA'], 0.50, 2),
    ('Copper Kettle Inn', 'Copper Kettle Inn', 2.0, 3.0, ['EU', 'OC', 'NA'], 0.40, 2),
    ('Roadnest Inn', 'Roadnest Inn', 1.5, 2.5, ['AS', 'AF', 'SA'], 0.50, 3),
    ('Aurelia', 'Aurelia Grand', 5.0, 5.0, ALL, 0.30, 1),
    ('Aurelia', 'Aurelia Hotels', 4.0, 4.5, ALL, 0.40, 2),
    ('Aurelia', 'Aurelia Express', 2.5, 3.0, ALL, 0.40, 2),
    ('Northstar', 'Northstar Reserve', 4.5, 5.0, ['NA', 'EU'], 0.35, 1),
    ('Northstar', 'Northstar Hotels', 3.5, 4.0, ['NA', 'EU'], 0.45, 2),
    ('Northstar', 'Northstar Lite', 2.0, 3.0, ['NA', 'EU'], 0.45, 2),
    ('Palmera', 'Palmera Resorts', 4.0, 5.0, ['SA', 'NA', 'AS', 'OC', 'AF'], 0.40, 2),
    ('Palmera', 'Palmera Inn', 2.5, 3.5, ['SA', 'NA', 'AS', 'OC', 'AF'], 0.45, 2),
    ('Kestrel', 'Kestrel Collection', 4.5, 5.0, ['AS', 'EU', 'AF'], 0.30, 1),
    ('Kestrel', 'Kestrel Hotels', 3.5, 4.0, ['AS', 'EU', 'AF'], 0.40, 2),
    ('Kestrel', 'Kestrel Basics', 1.5, 2.5, ['AS', 'EU', 'AF'], 0.40, 2),
    ('Celestine', 'Celestine Palace', 4.5, 5.0, ALL, 0.30, 1),
    ('Amaranth', 'Amaranth Residences', 5.0, 5.0, ['AS', 'OC', 'AF'], 0.40, 1),
    ('Sable Bay', 'Sable Bay Hotels', 4.0, 4.5, ['SA', 'AF', 'OC'], 0.50, 2),
    ('Linden & Vale', 'Linden & Vale', 4.0, 4.5, ['EU', 'NA'], 0.45, 2),
    ('Pinegate', 'Pinegate Hotels', 3.0, 4.0, ALL, 0.50, 3),
    ('Saltmarsh Suites', 'Saltmarsh Suites', 3.0, 3.5, ['EU', 'NA', 'OC'], 0.45, 2),
    ('Lotus Lane', 'Lotus Lane Hotels', 3.0, 3.5, ['AS'], 0.60, 3),
    ('Mirador', 'Mirador Hotels', 3.0, 4.0, ['SA', 'NA'], 0.55, 3),
    ('Bunkhouse', 'Bunkhouse', 1.0, 2.0, ALL, 0.45, 2),
    ('Easyrest Inn', 'Easyrest Inn', 1.5, 2.5, ALL, 0.50, 3),
    ('Caravel Inn', 'Caravel Inn', 2.0, 3.0, ['SA', 'AF', 'EU'], 0.45, 2),
    ('Halden', 'Halden Signature', 4.5, 5.0, ALL, 0.35, 1),
    ('Halden', 'Halden Hotels', 3.5, 4.0, ALL, 0.45, 2),
    ('Halden', 'Halden Stay', 2.0, 3.0, ALL, 0.45, 2),
    ('Saffron', 'Saffron Palace', 4.5, 5.0, ['AS', 'AF'], 0.40, 1),
    ('Saffron', 'Saffron Suites', 3.0, 4.0, ['AS', 'AF'], 0.50, 2),
]
CHAIN_SIZE = 1.4   # scales how many hotels a brand takes in a city where it is present (tuned for about half of all hotels in a chain)
brand_count = collections.Counter(); brand_cities = collections.defaultdict(set)
for city, (fields_h, rows) in sorted(per_city['hotel'].items()):
    for r in rows: r['chain'] = ''; r['brand'] = ''
    for chain, brand, lo, hi, conts, share, most in BRANDS:
        if CITY_CONT.get(city) not in conts: continue
        x = rng('chain', brand, city)
        if x.random() >= share: continue
        cand = [r for r in rows if not r['chain'] and lo <= float(r['star']) <= hi]
        x.shuffle(cand)
        for r in cand[:max(1, round(x.randint(1, 3 * most) * CHAIN_SIZE))]:
            r['chain'] = chain; r['brand'] = brand; brand_count[brand] += 1; brand_cities[brand].add(city)
n_hotels = sum(len(rows) for _, rows in per_city['hotel'].values())
with open(OUT + '.new/hotel_chains.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['chain', 'brand', 'stars', 'continents', 'cities', 'hotels'])
    for chain, brand, lo, hi, conts, share, most in BRANDS:
        w.writerow([chain, brand, f'{lo:g}-{hi:g}', ' '.join(conts), len(brand_cities[brand]), brand_count[brand]])
log.append(f'hotels: {sum(brand_count.values())} of {n_hotels} hotels in {len({b[0] for b in BRANDS})} chains ({len(BRANDS)} brands); the rest standalone')

# ---------------------------------------------------------------- step 8: hotel cancellation terms
FEE_CHAINS = {'Solenne', 'Velmora', 'Maison Albrecht', 'Corvina', 'Pinegate', 'Northstar', 'Sleepwell Inn', 'Bunkhouse'}
fee_count = collections.Counter()
for city, (fields_h, rows) in per_city['hotel'].items():
    fields_h.append('cancellation')
    prices = sorted(int(r['usual_price']) for r in rows)
    top = prices[int(0.8 * (len(prices) - 1))]          # the most expensive 20% of the city's hotels
    for r in rows:
        why = ('chain' if r['chain'] in FEE_CHAINS else
               'expensive' if int(r['usual_price']) >= top else
               '2 stars' if float(r['star']) == 2.0 else '')
        r['cancellation'] = 'fee: 10% of the price or the first night, whichever is cheaper, at most $100' if why else 'free'
        fee_count[why or 'free'] += 1
log.append(f'hotels: cancellation terms set: {dict(fee_count)} (fee = 10% of the stay or the first night, whichever is cheaper, at most $100)')

# ---------------------------------------------------------------- step 8b: flight and attraction cancellation terms
fields.append('cancellation')
fc = collections.Counter()
for r in flights:
    u = rng('flight cancellation', r['flight_number']).random()
    r['cancellation'] = 'free' if u < 0.30 else 'fee: 10% of the price' if u < 0.70 else 'non-refundable'
    fc[r['cancellation']] += 1
log.append(f'flights: cancellation terms set at random: {dict(fc)}')
for city, (fields_a, rows) in per_city['attraction'].items():
    fields_a.append('cancellation')
    for r in rows: r['cancellation'] = 'fee: 20% of the ticket price'
log.append('attractions: cancellation fee of 20% of the ticket price everywhere')

# ---------------------------------------------------------------- step 9: attraction time slots
no_slot = 0; day_tickets = 0
for city, (fields_a, rows) in per_city['attraction'].items():
    fields_a += ['slot_hours', 'slot_starts']
    for r in rows:
        if r['type'] == 'Theme Park/Amusement Park':   # booked as a day ticket, no slot (user, 2026-10-29)
            r['slot_hours'] = ''; r['slot_starts'] = '[]'; day_tickets += 1; continue
        hours = round(float(r['duration_of_visit'].split()[0]))
        o, c = r['open_hours'].split('-')
        t, end = int(o[:2]) * 60 + int(o[3:]), int(c[:2]) * 60 + int(c[3:])
        starts = []
        while t + hours * 60 <= end:
            starts.append(f'{t // 60:02d}:{t % 60:02d}'); t += hours * 60
        if not starts: no_slot += 1
        r['slot_hours'] = hours; r['slot_starts'] = repr(starts)
log.append(f'attractions: theme parks ({day_tickets}) are day tickets without a slot; the rest have time slots every visit length (whole hours) from opening; {no_slot} of them are open for less than one visit and have no slot')

# ---------------------------------------------------------------- step 10: attraction ratings
# TREK's attractions have no rating (its only one, rate_of_restaurant, is fixed by type). Invented
# here (user, 2026-11-10) on the 1-5 scale of review sites: centred near 4.3, a little higher for
# attractions with more facilities, between 2.5 and 5.0.
BASIC = 6   # facilities every attraction has (Restrooms, Information desk, ...)
ratings = []
for city, (fields_a, rows) in per_city['attraction'].items():
    add_col(fields_a, 'rating', 'type')
    for r in rows:
        extra = len(ast.literal_eval(r['facilities'])) - BASIC
        x = rng('attraction rating', city, r['attraction_id']).gauss(4.2, 0.3) + 0.03 * extra
        r['rating'] = f'{min(5.0, max(2.5, x)):.1f}'
        ratings.append(float(r['rating']))
q_ = statistics.quantiles(ratings, n=10)
log.append(f'attractions: rating invented, 1-5: min {min(ratings)}, deciles {q_}, max {max(ratings)}')

# ---------------------------------------------------------------- step 11: added items
# TREK's items come in fixed bundles of amenities (3 of 12 per hotel), facilities (1-3 of 13 per
# attraction) and car services (3 of 10 per car), with only 27 cars per city. A group where every
# traveller has a wish on every field (user, 2026-11-24) is left with almost nothing, so some cities
# get more items (user, 2026-11-24: "it is possible to add attractions/hotels to cities"). They are
# appended after TREK's (numbers above TREK's, which keep theirs) and made like TREK's: a random
# existing item of the city as the template (type, stars, hours, visit length, pickup place), new
# bundles drawn at random, and every derived field by the rules of steps 5-10. TREK's own items are
# not changed. Their trek_price is empty (TREK never priced them).
EXTRA = {'Sacramento': {'hotel': 100, 'attraction': 150, 'car': 54},
         'Salt Lake': {'hotel': 100, 'attraction': 150, 'car': 54}}
BUNDLE_COLS = {'hotel': ('amenities_group', 'amenities'), 'attraction': ('facilities_group', 'facilities'),
               'car': ('extra_services_group', 'extra_services')}
HOTEL_WORDS = ['Sunrise', 'Palace', 'Royal', 'Sky', 'Plaza', 'Garden', 'Boutique', 'Central', 'Grand', 'Harbor', 'Park', 'Summit']
HOTEL_KINDS = ['Hotel', 'Suites', 'Inn', 'Resort']


def bundle_map(rows, gcol, acol):
    """(base list, {bundle: its own items}) as found in TREK's rows: every item has the base, plus its bundles' items."""
    base = [a for a in rows[0][acol] if all(a in r[acol] for r in rows)]
    m = {}
    for t in sorted({t for r in rows for t in r[gcol]}):
        has = [r for r in rows if t in r[gcol]]
        m[t] = [a for a in has[0][acol] if a not in base and all(a in r[acol] for r in has)]
    return base, m


def with_bundles(base, m, groups):
    out = list(base)
    for t in groups:
        out += [a for a in m[t] if a not in out]
    return out


added = collections.Counter()
for city, counts in EXTRA.items():
    for kind, n_new in counts.items():
        fields_c, rows = per_city[kind][city]
        gcol, acol = BUNDLE_COLS[kind]
        trek_rows = [dict(r, **{gcol: ast.literal_eval(r[gcol]), acol: ast.literal_eval(r[acol])}) for r in rows]
        base, m = bundle_map(trek_rows, gcol, acol)
        assert all(set(r[acol]) == set(with_bundles(base, m, r[gcol])) for r in trek_rows), (city, kind)
        bundles = sorted(m)
        idcol = kind + '_id'
        nxt = max(int(r[idcol]) for r in rows) + 1
        new_rows = []
        for i in range(n_new):
            x = rng('added', kind, city, i)
            t = dict(x.choice(rows))
            k = len(ast.literal_eval(x.choice(rows)[gcol]))   # how many bundles: as in a random TREK item
            groups = x.sample(bundles, k)
            t[gcol] = repr(groups); t[acol] = repr(with_bundles(base, m, groups))
            t[idcol] = str(nxt + i)
            if kind != 'car':   # cars have no position: they are picked up where the template's is
                a_, b_ = x.choice(rows), x.choice(rows)   # a position between two TREK items of the city
                w_ = x.random()
                lat = float(a_['latitude']) * w_ + float(b_['latitude']) * (1 - w_) + x.uniform(-0.005, 0.005)
                lon = float(a_['longitude']) * w_ + float(b_['longitude']) * (1 - w_) + x.uniform(-0.005, 0.005)
                street = x.choice(rows)['address'].split(',')[0].split(' ', 1)[-1]
            if kind == 'hotel':
                key = f'{city}#{t[idcol]}'
                t.update(latitude=repr(lat), longitude=repr(lon), address=f'{x.randint(1, 9999)} {street}, {city}',
                         hotel_key=key, trek_price='', rating=f'{min(10.0, max(1.0, float(x.choice(rows)["rating"]) + x.uniform(-0.3, 0.3))):.1f}')
                t['name'] = f'{city} {x.choice(HOTEL_WORDS)} {x.choice(HOTEL_KINDS)} {t[idcol]}'
                near = min(rows, key=lambda r: (float(r['latitude']) - lat) ** 2 + (float(r['longitude']) - lon) ** 2)
                t['area'] = near['area']
                label = near['area'].split(' – ', 1)[1]
                city_factor = min(1.6, max(0.6, statistics.median(float(r['trek_price']) for r in rows if r['trek_price']) / global_median))
                area_factor = 1.10 if label == 'centre' else rng('area factor', city, label).uniform(0.90, 1.05)
                am = ast.literal_eval(t['amenities'])
                premium = min(0.16, 0.08 * sum(1 for s in SPECIAL if s in am))
                jitter = rng('price', key).uniform(0.96, 1.04)
                t['usual_price'] = str(round(STAR_BASE[float(t['star'])] * city_factor * area_factor * (1 + premium) * jitter))
                s = float(t['star']); xr = rng('rooms', key)          # step 6
                types = ['single', 'standard double', 'standard twin']
                if s >= 3.5: types += ['deluxe double', 'deluxe twin']
                if xr.random() < 0.8: types.append('triple')
                if 'Child-friendly rooms' in am or xr.random() < 0.3: types.append('family')
                if s >= 4.0: types.append('suite')
                t['room_types'] = repr(types)
                here = [b for b in BRANDS if city in brand_cities[b[1]] and b[2] <= s <= b[3]]   # step 7: a chain present in the city
                t['chain'], t['brand'] = (x.choice(here)[:2] if here and x.random() < 0.6 else ('', ''))
                prices = sorted(int(r['usual_price']) for r in rows)                            # step 8
                top = prices[int(0.8 * (len(prices) - 1))]
                fee = t['chain'] in FEE_CHAINS or int(t['usual_price']) >= top or s == 2.0
                t['cancellation'] = 'fee: 10% of the price or the first night, whichever is cheaper, at most $100' if fee else 'free'
                t['about'] = (f"{t['name']} is a {s:g}-star hotel in {city}, {t['country']}, offering {', '.join(am)}. "
                              f"Average price is {t['usual_price']} USD per night. Enjoy comfortable stays with a rating of "
                              f"{t['rating']}/10. The on-site restaurant is rated {t['rate_of_restaurant']}/5.")
            elif kind == 'attraction':
                same = [r for r in rows if r['type'] == t['type']]
                for _ in range(50):
                    nm = f"{x.choice(same)['attraction_name'].split(' ')[0]} {x.choice(same)['attraction_name'].split(' ', 1)[-1]}"
                    if nm not in {r['attraction_name'] for r in rows + new_rows}: break
                price = f"{float(t['ticket_price']) * x.uniform(0.85, 1.15):.2f}"
                t['overview'] = t['overview'].replace(t['attraction_name'], nm).replace(t['ticket_price'], price)
                t.update(attraction_name=nm, ticket_price=price, latitude=repr(lat), longitude=repr(lon),
                         address=f'{x.randint(1, 9999)} {street}, {city}')
                extra = len(ast.literal_eval(t['facilities'])) - BASIC                         # step 10
                xa = rng('attraction rating', city, t['attraction_id']).gauss(4.2, 0.3) + 0.03 * extra
                t['rating'] = f'{min(5.0, max(2.5, xa)):.1f}'
                # slots (step 9) and cancellation (step 8b) follow the template's type, hours and visit length
            else:
                t['price_per_day'] = f"{float(t['price_per_day']) * x.uniform(0.9, 1.1):.2f}"
            new_rows.append(t)
        rows.extend(new_rows); added[(city, kind)] = len(new_rows)
log.append('added items (step 11): ' + ', '.join(f'{c} {k} +{n}' for (c, k), n in sorted(added.items())))

# ---------------------------------------------------------------- step 12: flight renames
# Flights moved to another airline for hand-built tasks (old number -> new number). Done last, after the
# cancellation terms (step 8b), which are drawn from the flight number: the flight keeps its terms.
# pricing.py hashes the flight number, so its price on each date moves within +-10% of the base price.
FLIGHT_RENAMES = {
    'FL 6857': 'DA 6857',   # Chongqing -> Xi'an 21:51, to airline DA, for manual task 003 (user, 2026-11-26)
}
numbers = {r['flight_number'] for r in flights}
for r in flights:
    new = FLIGHT_RENAMES.get(r['flight_number'])
    if new:
        assert new not in numbers, new
        r['flight_number'], r['airline_code'] = new, new.split()[0]
        log.append(f'flight renamed (step 12): {[k for k, v in FLIGHT_RENAMES.items() if v == new][0]} -> {new}')
assert sum(r['flight_number'] in FLIGHT_RENAMES.values() for r in flights) == len(FLIGHT_RENAMES)

# ---------------------------------------------------------------- step 13: car rental companies
# TREK's cars have no company (user, 2026-12-10: "I want each city to have 3-5 car rental companies to rent
# from, each with different amounts of cars available"). Every city gets 3-5 companies from one invented list
# (so a company, like a hotel chain, is in many cities), and each of the city's cars goes to one of them, in
# shares that differ: no two companies of a city have the same number of cars, and each has at least 2. The
# cars themselves (rows, IDs, prices, pick-up places) are not changed, so no task's reference moves.
CAR_COMPANIES = ['Asterway Rent', 'Bluefield Car Hire', 'Corvane Rentals', 'Driftwood Auto', 'Elmhurst Cars',
                 'Fairlane Hire', 'Granite Road Rentals', 'Harbor Lane Cars', 'Ivory Wheels', 'Juniper Drive']


def company_sizes(n, k, x):
    """k different numbers, each at least 2, that add up to n (a city's cars split among its k companies)."""
    for _ in range(1000):
        w = [x.uniform(1, 6) for _ in range(k)]
        sizes = [max(2, round(n * v / sum(w))) for v in w]
        sizes[sizes.index(max(sizes))] += n - sum(sizes)
        if min(sizes) >= 2 and len(set(sizes)) == k:
            return sizes
    raise ValueError(f'no split of {n} cars into {k} different shares')


company_count = collections.Counter(); company_cities = collections.defaultdict(set)
for city, (fields_c, rows) in sorted(per_city['car'].items()):
    add_col(fields_c, 'company', 'pickup_location')
    cx = rng('car companies', city)
    n_comp = min(cx.randint(3, 5), len(rows) // 3)
    if n_comp < 1:
        for r in rows: r['company'] = ''
        continue
    comp_names = cx.sample(CAR_COMPANIES, n_comp)
    shuffled = sorted(rows, key=lambda r: int(r['car_id'])); cx.shuffle(shuffled)
    at = 0
    for comp, size in zip(comp_names, company_sizes(len(rows), n_comp, cx)):
        for r in shuffled[at:at + size]:
            r['company'] = comp
        at += size; company_count[comp] += size; company_cities[comp].add(city)
with open(OUT + '.new/car_companies.csv', 'w', encoding='utf-8', newline='') as f:
    cw = csv.writer(f); cw.writerow(['company', 'cities', 'cars'])
    for comp in CAR_COMPANIES:
        cw.writerow([comp, len(company_cities[comp]), company_count[comp]])
log.append(f'cars (step 13): {sum(company_count.values())} cars in {len(CAR_COMPANIES)} rental companies, 3-5 per city')

# ---------------------------------------------------------------- keys for pricing.py, then write
for kind, key in (('attraction', 'attraction_key'), ('car', 'car_key')):
    idcol = kind + '_id'
    for city, (fields_c, rows) in per_city[kind].items():
        fields_c.append(key)
        for r in rows: r[key] = f'{city}#{r[idcol]}'

for d in ('flight_data', 'hotel_data', 'attraction_data', 'car_data'):
    os.makedirs(OUT + '.new/' + d, exist_ok=True)
for fn, (f_, rows) in flight_files.items():
    write(OUT + '.new/flight_data/' + fn, f_, rows)
for kind, d, suffix in [('hotel', 'hotel_data', '_hotel.csv'), ('attraction', 'attraction_data', '_attraction.csv'), ('car', 'car_data', '_rental_cars.csv')]:
    for city, (f_, rows) in per_city[kind].items():
        write(OUT + '.new/' + d + '/' + city + suffix, f_, rows)
with open(OUT + '.new/city_facts.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(['city', 'latitude', 'continent'])
    for c in sorted(CITY_LAT): w.writerow([c, round(CITY_LAT[c], 4), CITY_CONT[c]])
q = open(TREK + '/trek_queries.csv', encoding='utf-8').read()
open(OUT + '.new/trek_queries.csv', 'w', encoding='utf-8', newline='').write(sub_all(q))
open(OUT + '.new/build_log.txt', 'w', encoding='utf-8').write('\n'.join(log) + '\n')
# replace the contents of data/ (not the folder itself, which an editor may be holding open)
os.makedirs(OUT, exist_ok=True)
for name in os.listdir(OUT):
    p_ = os.path.join(OUT, name)
    shutil.rmtree(p_) if os.path.isdir(p_) else os.remove(p_)
for name in os.listdir(OUT + '.new'):
    shutil.move(os.path.join(OUT + '.new', name), os.path.join(OUT, name))
os.rmdir(OUT + '.new')
print('\n'.join(l for l in log if not l.startswith('name clash')))

"""Build the inventory database for the booking layer (step 1 of BOOKING_LAYER_PLAN.md).

Reads the recorded tool results and writes one SQLite file, inventory/inventory.db,
holding every flight, train and hotel that the recordings ever listed. Search and
booking will both read from this file, so nothing bookable is invented.

It also holds what the hotel search (step 2, booking/search.py) needs besides the hotels
themselves: the district and the search keywords each hotel was listed under, the coordinates
of every named place (to search "near" a place), and the official list of city and district names.

All names stay exactly as recorded (Chinese). Nothing is translated here.

Usage (from anywhere):
    python TravelBookingBench/inventory/build_inventory.py

The build is repeatable: the same recordings always give the same database.
It exits with an error if any listed item fails to parse or a task has no outbound leg.
"""
import json
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent                                   # TravelBookingBench/
CACHE = ROOT / "sandbox_cache"
ORIGINAL = ROOT.parent / "GroupTravelBench"          # read only
ADCODE = ORIGINAL / "group_travelbench" / "tools" / "adcode.txt"
DATASET = ORIGINAL / "datas" / "test.jsonl"
OUT = HERE / "inventory.db"

ITEM = re.compile(r"^\d+\. ")
FLIGHT = re.compile(
    r"^\d+\. (\S+?)\((.+?)\), (\d\d:\d\d)出发-(\d\d:\d\d)到达, (.+?)→(.+?), "
    r"约(?:(\d+)小时)?(?:(\d+)分钟)?\. (.+?)\((.)\), ¥(\d+(?:\.\d+)?)起\((.+)\)$")
TRAIN = re.compile(
    r"^\d+\. (\S+?)（(.+?)），(\d\d:\d\d) (.+?) → (\d\d:\d\d) (.+?)，"
    r"约(?:(\d+)时)?(?:(\d+)分)?。（(.+)）$")
SEAT = re.compile(r"^(.+?)(\d+(?:\.\d+)?)元$")
TOTAL = re.compile(r"共\s*(\d+)\s*(?:个航班|趟车次)")
PLACE = re.compile(r"^\d+\. (.+)\n((?:(?!^\d+\. ).*\n?)*)", re.M)
PLACE_ID = re.compile(r"POI ID: (\w+)")
COORD = re.compile(r"坐标: (-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)")
RATING = re.compile(r"^评分(\d+(?:\.\d+)?)(?:\((\d+)条评论\))?$")
LOWEST = re.compile(r"^最低¥(\d+(?:\.\d+)?)$")
AVERAGE = re.compile(r"^均价¥(\d+(?:\.\d+)?)$")
# The original train and place searches refused some short city names ("长沙") as ambiguous.
AMBIGUOUS = re.compile(r'名称 "(.+?)" 存在歧义')
GEOCODE = re.compile(r"坐标:(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)")
# Characters that only show up when a recorded name was saved with a broken encoding.
ODD = re.compile(r"[\u0080-\u00b6\u00b8-\u024f\u0370-\u052f\u2500-\u25ff]")

SCHEMA = """
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE city_aliases (alias TEXT PRIMARY KEY, city TEXT NOT NULL);
CREATE TABLE city_stations (
    city TEXT NOT NULL, kind TEXT NOT NULL CHECK (kind IN ('airport', 'station')), station TEXT NOT NULL,
    times_as_origin INTEGER NOT NULL, times_as_destination INTEGER NOT NULL,
    PRIMARY KEY (city, kind, station));
CREATE TABLE searches (
    mode TEXT NOT NULL CHECK (mode IN ('flight', 'train')),
    origin_city TEXT NOT NULL, dest_city TEXT NOT NULL, date TEXT NOT NULL,
    recordings INTEGER NOT NULL, stated_total INTEGER NOT NULL, items INTEGER NOT NULL,
    PRIMARY KEY (mode, origin_city, dest_city, date));
CREATE TABLE flights (
    flight_id INTEGER PRIMARY KEY,
    flight_no TEXT NOT NULL, date TEXT NOT NULL, origin_city TEXT NOT NULL, dest_city TEXT NOT NULL,
    origin_airport TEXT NOT NULL, dest_airport TEXT NOT NULL, airline TEXT NOT NULL,
    dep_time TEXT NOT NULL, arr_time TEXT NOT NULL, arr_day_offset INTEGER NOT NULL, duration_min INTEGER NOT NULL,
    aircraft TEXT NOT NULL, aircraft_size TEXT NOT NULL,
    price REAL NOT NULL, fare_label TEXT NOT NULL, highest_price_seen REAL NOT NULL,
    recordings INTEGER NOT NULL, variants INTEGER NOT NULL,
    UNIQUE (flight_no, date, origin_city, dest_city, origin_airport, dest_airport));
CREATE INDEX flights_route ON flights (origin_city, dest_city, date);
CREATE INDEX flights_no ON flights (flight_no, date);
CREATE TABLE trains (
    train_id INTEGER PRIMARY KEY,
    train_no TEXT NOT NULL, date TEXT NOT NULL, origin_city TEXT NOT NULL, dest_city TEXT NOT NULL,
    origin_station TEXT NOT NULL, dest_station TEXT NOT NULL, train_type TEXT NOT NULL,
    dep_time TEXT NOT NULL, arr_time TEXT NOT NULL, arr_day_offset INTEGER NOT NULL, duration_min INTEGER NOT NULL,
    lowest_price REAL NOT NULL, recordings INTEGER NOT NULL, variants INTEGER NOT NULL,
    UNIQUE (train_no, date, origin_city, dest_city, origin_station, dest_station));
CREATE INDEX trains_route ON trains (origin_city, dest_city, date);
CREATE INDEX trains_no ON trains (train_no, date);
CREATE TABLE train_seats (
    train_id INTEGER NOT NULL REFERENCES trains (train_id), seat_class TEXT NOT NULL, price REAL NOT NULL,
    PRIMARY KEY (train_id, seat_class));
CREATE TABLE hotels (
    place_id TEXT PRIMARY KEY, name TEXT NOT NULL, city TEXT NOT NULL, category TEXT NOT NULL,
    lowest_price REAL NOT NULL, avg_price REAL NOT NULL, avg_price_recorded INTEGER NOT NULL,
    rating REAL, reviews INTEGER, address TEXT, area TEXT, lon REAL, lat REAL,
    recordings INTEGER NOT NULL, prices_seen INTEGER NOT NULL,
    features TEXT, snippets TEXT);
CREATE INDEX hotels_city ON hotels (city, category);
CREATE TABLE hotel_cities (
    place_id TEXT NOT NULL REFERENCES hotels (place_id), city TEXT NOT NULL, recordings INTEGER NOT NULL,
    PRIMARY KEY (place_id, city));
CREATE INDEX hotel_cities_city ON hotel_cities (city);
CREATE TABLE hotel_regions (
    place_id TEXT NOT NULL REFERENCES hotels (place_id), city TEXT NOT NULL, region TEXT NOT NULL,
    recordings INTEGER NOT NULL, PRIMARY KEY (city, region, place_id));
CREATE TABLE hotel_keywords (
    place_id TEXT NOT NULL REFERENCES hotels (place_id), keywords TEXT NOT NULL, recordings INTEGER NOT NULL,
    PRIMARY KEY (place_id, keywords));
CREATE TABLE landmarks (
    city TEXT NOT NULL, name TEXT NOT NULL, lon REAL NOT NULL, lat REAL NOT NULL, recordings INTEGER NOT NULL,
    PRIMARY KEY (city, name));
CREATE TABLE admin_names (name TEXT PRIMARY KEY);
CREATE TABLE rejected_cities (alias TEXT PRIMARY KEY, city TEXT NOT NULL, recordings INTEGER NOT NULL);
"""


def load(name):
    with open(CACHE / f"{name}_cache.json", encoding="utf-8") as f:
        return json.load(f)


def squeeze(text):
    """Station names are sometimes recorded with padding spaces inside ("厦 门")."""
    return re.sub(r"\s+", "", text)


def garbled(text):
    return len(ODD.findall(text)) >= 3


def minutes(hhmm):
    return int(hhmm[:2]) * 60 + int(hhmm[3:])


def clock(dep, duration):
    """Arrival clock time and day offset, from departure time and duration."""
    total = minutes(dep) + duration
    return "%02d:%02d" % (total // 60 % 24, total % 60), total // 1440


def most_common(counter):
    """Most frequent value; ties broken by the value itself so the build is repeatable."""
    return min(counter, key=lambda v: (-counter[v], v))


def resolve_city(name, known):
    """The official name for a city as typed, given the set of official names. Also used by the search."""
    if name + "市" in known:                          # before the exact match: the table also lists "芜湖"
        return name + "市"
    if name in known:
        return name
    for suffix in ("县", "区"):
        if name + suffix in known:
            return name + suffix
    tails = [n for n in known if len(n) >= 2 and name.endswith(n)]            # "上饶市婺源县"
    if tails:
        return max(tails, key=lambda n: (len(n), n))
    heads = sorted(n for n in known if n.startswith(name))
    return heads[0] if len(heads) == 1 else name


class Cities:
    """Maps a city as typed in a recorded query to one official name ("上海" -> "上海市")."""

    def __init__(self):
        with open(ADCODE, encoding="utf-8") as f:
            self.official = [line.split("\t")[0] for line in f][1:]
        self.known = set(self.official)
        self.seen = {}

    def __call__(self, name):
        if name not in self.seen:
            self.seen[name] = self._resolve(name.strip())
        return self.seen[name]

    def _resolve(self, name):
        return resolve_city(name, self.known)


def read_transport(cache_name, pattern, parse, city_of, rejected):
    """Collect every listed item of one transport mode.

    Returns (items, searches, unparsed):
      items     key -> Counter of the variants recorded for that item
      searches  (origin city, dest city, date) -> [recordings, stated total, set of item keys]
    """
    items = defaultdict(Counter)
    searches = {}
    unparsed = []
    for key, text in load(cache_name).items():
        args = dict(json.loads(key))
        lines = text.split("\n")
        if not lines[0].startswith(args["date"]):
            refused = AMBIGUOUS.search(lines[0])      # the query itself was rejected (ambiguous city name)
            if refused:
                rejected[refused.group(1)] += 1
            continue
        route = (city_of(args["origin"]), city_of(args["destination"]), args["date"])
        search = searches.setdefault(route, [0, 0, set()])
        search[0] += 1
        total = TOTAL.search(lines[0])
        if total:
            search[1] = max(search[1], int(total.group(1)))
        for line in lines[1:]:
            if not ITEM.match(line):
                continue
            m = pattern.match(line)
            parsed = parse(m.groups()) if m else None
            if parsed is None:
                unparsed.append(line)
                continue
            item_key, variant = parsed
            item_key = (item_key[0], route[2], route[0], route[1]) + item_key[1:]
            items[item_key][variant] += 1
            search[2].add(item_key)
    return items, searches, unparsed


def parse_flight(g):
    number, airline, dep, arr, origin, dest, hours, mins, aircraft, size, price, fare = g
    duration = int(hours or 0) * 60 + int(mins or 0)
    return (number, origin, dest), (airline, dep, arr, duration, aircraft, size, float(price), fare)


def parse_train(g):
    number, kind, dep, origin, arr, dest, hours, mins, seats = g
    prices = {}
    for part in seats.split("／"):
        m = SEAT.match(part)
        if not m:
            return None
        seat, price = m.group(1), float(m.group(2))
        prices[seat] = min(price, prices.get(seat, price))    # a class listed twice keeps its lower price
    duration = int(hours or 0) * 60 + int(mins or 0)
    return (number, squeeze(origin), squeeze(dest)), (kind, dep, arr, duration, tuple(sorted(prices.items())))


def read_hotels(city_of, rejected):
    """Collect every place that a place search listed with a lowest price.

    Also returns the landmarks: (city, name) -> Counter of coordinates, for every listed place,
    hotel or not. The hotel search uses them to turn a place name into a centre point.
    """
    places = {}
    landmarks = defaultdict(Counter)
    skipped_garbled = set()
    for key, text in load("search_poi").items():
        args = dict(json.loads(key))
        refused = AMBIGUOUS.search(text[:80])
        if refused:
            rejected[refused.group(1)] += 1
        city = city_of(args["city"])
        region = (args.get("region") or "").strip()
        keywords = args["keywords"].strip()
        if region in (city, args["city"].strip()):
            region = ""                               # the "district" typed was the city itself
        for name, body in PLACE.findall(text):
            lines = [line.strip() for line in body.split("\n") if line.strip()]
            info = next((line for line in lines if line.startswith("类别：")), None)
            place_id = PLACE_ID.search(body)
            coord = COORD.search(body)
            if coord and not garbled(name):
                landmarks[(city, name.strip())][(float(coord.group(1)), float(coord.group(2)))] += 1
            if info is None or place_id is None:
                continue
            fields = [part.strip() for part in info.split("|")]
            lowest = next((float(m.group(1)) for m in map(LOWEST.match, fields) if m), None)
            average = next((float(m.group(1)) for m in map(AVERAGE.match, fields) if m), None)
            if lowest is None:
                continue
            name, category = name.strip(), fields[0][len("类别："):].strip()
            if garbled(name) or garbled(category):
                skipped_garbled.add(place_id.group(1))
                continue
            p = places.setdefault(place_id.group(1), {
                "name": Counter(), "city": Counter(), "category": Counter(), "prices": Counter(),
                "rating": Counter(), "where": Counter(), "coord": Counter(), "recordings": 0,
                "features": Counter(), "snippets": Counter(), "region": Counter(), "keywords": Counter()})
            p["recordings"] += 1
            p["name"][name] += 1
            p["city"][city] += 1
            p["category"][category] += 1
            p["prices"][(lowest, average)] += 1
            rating = next((m for m in map(RATING.match, fields) if m), None)
            if rating:
                p["rating"][(float(rating.group(1)), int(rating.group(2) or 0))] += 1
            if not lines[0].startswith("类别："):
                address, _, area = lines[0].partition("|")
                p["where"][(address.strip(), area.strip())] += 1
            if coord:
                p["coord"][(float(coord.group(1)), float(coord.group(2)))] += 1
            for prefix, field in (("特色: ", "features"), ("短评: ", "snippets")):
                line = next((line for line in lines if line.startswith(prefix)), None)
                if line:
                    p[field][line[len(prefix):]] += 1
            if region:
                p["region"][(city, region)] += 1
            p["keywords"][keywords] += 1
    return places, len(skipped_garbled - set(places)), landmarks


def read_geocodes(city_of, landmarks):
    """Add the recorded address lookups (maps_geo) to the landmarks. City "" means no city was given."""
    for key, text in load("maps_geo").items():
        args = dict(json.loads(key))
        coord = GEOCODE.search(text)
        address = (args.get("address") or "").strip()
        if not coord or not address or garbled(address):
            continue
        typed_city = (args.get("city") or "").strip()
        city = city_of(typed_city) if typed_city else ""
        point = (float(coord.group(1)), float(coord.group(2)))
        landmarks[(city, address)][point] += 1
        if typed_city and address.startswith(typed_city) and len(address) > len(typed_city):
            landmarks[(city, address[len(typed_city):])][point] += 1      # "泰安市岱庙" is also "岱庙"


def build():
    city_of = Cities()
    rejected = Counter()                              # short city name the original tools refused -> times
    flights, flight_searches, bad_flights = read_transport(
        "travel_search_flights", FLIGHT, parse_flight, city_of, rejected)
    trains, train_searches, bad_trains = read_transport("travel_search_trains", TRAIN, parse_train, city_of, rejected)
    hotels, garbled_hotels, landmarks = read_hotels(city_of, rejected)
    read_geocodes(city_of, landmarks)

    if OUT.exists():
        OUT.unlink()
    db = sqlite3.connect(OUT)
    db.executescript(SCHEMA)
    stations = defaultdict(lambda: [0, 0])            # (city, kind, station) -> [as origin, as destination]
    clock_mismatch = 0

    for fid, key in enumerate(sorted(flights), 1):
        number, date, origin_city, dest_city, origin, dest = key
        variants = flights[key]
        # Price: the lowest ever recorded. Everything else: the most often recorded version.
        price, fare = min((v[6], v[7]) for v in variants)
        airline, dep, arr, duration, aircraft, size = most_common(Counter({v[:6]: n for v, n in variants.items()}))
        arr_time, offset = clock(dep, duration)
        clock_mismatch += arr_time != arr
        db.execute("INSERT INTO flights VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            fid, number, date, origin_city, dest_city, origin, dest, airline, dep, arr_time, offset, duration,
            aircraft, size, price, fare, max(v[6] for v in variants), sum(variants.values()), len(variants)))
        stations[(origin_city, "airport", origin)][0] += 1
        stations[(dest_city, "airport", dest)][1] += 1

    for tid, key in enumerate(sorted(trains), 1):
        number, date, origin_city, dest_city, origin, dest = key
        variants = trains[key]
        seats = {}
        for v in variants:
            for seat, price in v[4]:
                seats[seat] = min(price, seats.get(seat, price))
        kind, dep, arr, duration = most_common(Counter({v[:4]: n for v, n in variants.items()}))
        arr_time, offset = clock(dep, duration)
        clock_mismatch += arr_time != "%02d:%s" % (int(arr[:2]) % 24, arr[3:])
        db.execute("INSERT INTO trains VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            tid, number, date, origin_city, dest_city, origin, dest, kind, dep, arr_time, offset, duration,
            min(seats.values()), sum(variants.values()), len(variants)))
        db.executemany("INSERT INTO train_seats VALUES (?,?,?)", [(tid, s, p) for s, p in sorted(seats.items())])
        stations[(origin_city, "station", origin)][0] += 1
        stations[(dest_city, "station", dest)][1] += 1

    for pid in sorted(hotels):
        p = hotels[pid]
        with_average = [(low, avg) for low, avg in p["prices"] if avg is not None]
        lowest = min(low for low, _ in p["prices"])
        # Average price: from the recording that showed the lowest price, when that one had an average.
        average = min((avg for low, avg in with_average if low == lowest), default=None)
        if average is None:
            # Never listed with an average price: the lowest price stands in for it.
            average = min((avg for _, avg in with_average), default=lowest)
        rating, reviews = most_common(p["rating"]) if p["rating"] else (None, None)
        address, area = most_common(p["where"]) if p["where"] else (None, None)
        lon, lat = most_common(p["coord"]) if p["coord"] else (None, None)
        db.execute("INSERT INTO hotels VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            pid, most_common(p["name"]), most_common(p["city"]), most_common(p["category"]), lowest, average,
            int(bool(with_average)), rating, reviews, address or None, area or None, lon, lat, p["recordings"], len(p["prices"]),
            most_common(p["features"]) if p["features"] else None, most_common(p["snippets"]) if p["snippets"] else None))
        db.executemany("INSERT INTO hotel_cities VALUES (?,?,?)", [(pid, c, n) for c, n in sorted(p["city"].items())])
        db.executemany("INSERT INTO hotel_regions VALUES (?,?,?,?)", [
            (pid, c, r, n) for (c, r), n in sorted(p["region"].items())])
        db.executemany("INSERT INTO hotel_keywords VALUES (?,?,?)", [
            (pid, k, n) for k, n in sorted(p["keywords"].items())])

    db.executemany("INSERT INTO landmarks VALUES (?,?,?,?,?)", [
        key + most_common(points) + (sum(points.values()),) for key, points in sorted(landmarks.items())])
    db.executemany("INSERT INTO admin_names VALUES (?)", [(n,) for n in sorted(city_of.known)])
    # Only the names that have a fuller official form; a name that is itself official stays refused.
    db.executemany("INSERT INTO rejected_cities VALUES (?,?,?)", [
        (alias, city_of(alias), n) for alias, n in sorted(rejected.items()) if city_of(alias) != alias])

    for mode, searches in (("flight", flight_searches), ("train", train_searches)):
        db.executemany("INSERT INTO searches VALUES (?,?,?,?,?,?,?)", [
            (mode, o, d, date, s[0], s[1], len(s[2])) for (o, d, date), s in sorted(searches.items())])
    db.executemany("INSERT INTO city_stations VALUES (?,?,?,?,?)", [k + tuple(v) for k, v in sorted(stations.items())])
    db.executemany("INSERT INTO city_aliases VALUES (?,?)", sorted(city_of.seen.items()))

    # Every task must be able to leave home: transport from its departure city to one of its
    # destination cities on its start date.
    tasks = [json.loads(line) for line in open(DATASET, encoding="utf-8")]
    listed = {route for searches in (flight_searches, train_searches) for route, s in searches.items() if s[2]}
    no_outbound = [t["task_id"] for t in tasks if not any(
        (city_of(t["metadata"]["departure_city"]), city_of(c), t["time"]) in listed for c in t["metadata"]["cities"])]
    to_first = sum((city_of(t["metadata"]["departure_city"]), city_of(t["metadata"]["cities"][0]), t["time"]) in listed
                   for t in tasks)

    report = {
        "flights": len(flights), "trains": len(trains), "hotels": len(hotels),
        "flight_lines_read": sum(sum(v.values()) for v in flights.values()),
        "train_lines_read": sum(sum(v.values()) for v in trains.values()),
        "unparsed_flight_lines": len(bad_flights), "unparsed_train_lines": len(bad_trains),
        "flights_with_several_recorded_versions": sum(len(v) > 1 for v in flights.values()),
        "trains_with_several_recorded_versions": sum(len(v) > 1 for v in trains.values()),
        "arrival_time_differs_from_departure_plus_duration": clock_mismatch,
        "hotels_with_no_recorded_average_price": sum(
            all(avg is None for _, avg in p["prices"]) for p in hotels.values()),
        "hotels_left_out_for_broken_encoding": garbled_hotels,
        "hotels_with_a_recorded_district": sum(bool(p["region"]) for p in hotels.values()),
        "hotels_with_recorded_features": sum(bool(p["features"]) for p in hotels.values()),
        "landmarks": len(landmarks),
        "city_names_the_original_tools_refused": len(rejected),
        "flight_routes_and_dates_searched": len(flight_searches),
        "train_routes_and_dates_searched": len(train_searches),
        "airports": sum(k[1] == "airport" for k in stations), "stations": sum(k[1] == "station" for k in stations),
        "tasks": len(tasks), "tasks_with_outbound_leg": len(tasks) - len(no_outbound),
        "tasks_with_outbound_leg_to_first_listed_city": to_first,
    }
    db.executemany("INSERT INTO meta VALUES (?,?)", [(k, str(v)) for k, v in report.items()])
    db.commit()
    db.execute("VACUUM")
    db.close()

    for k, v in report.items():
        print(f"{k}: {v}")
    problems = bad_flights[:5] + bad_trains[:5] + no_outbound[:5]
    if problems:
        print("BUILD FAILED. Examples:", *problems, sep="\n  ")
        sys.exit(1)
    print("OK:", OUT)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    build()

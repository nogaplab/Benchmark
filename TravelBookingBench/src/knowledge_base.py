"""
knowledge_base.py — read-only access to the data in data/ (built by build_data.py).

Flights and airports are loaded at once; hotels, attractions and cars are loaded per city
when first needed. Items get the IDs the agent sees:
  hotels H-<code>-<n>, attractions A-<code>-<n>, cars C-<code>-<n>,
where <code> is the IATA code of the city's busiest airport and <n> the item's number in
its city (the number after "#" in hotel_key, attraction_key, car_key).
"""

import ast
import collections
import copy
import csv
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")   # TravelBookingBench/data (code in src/ since 2026-11-24)

LIST_COLUMNS = {"amenities", "amenities_group", "room_types", "facilities", "facilities_group",
                "slot_starts", "extra_services", "extra_services_group"}
FILES = {"hotel": ("hotel_data", "{city}_hotel.csv", "hotel_key"),
         "attraction": ("attraction_data", "{city}_attraction.csv", "attraction_key"),
         "car": ("car_data", "{city}_rental_cars.csv", "car_key")}
PREFIX = {"hotel": "H", "attraction": "A", "car": "C"}
KIND_OF_PREFIX = {v: k for k, v in PREFIX.items()}


def _read(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for c in LIST_COLUMNS & r.keys():
            r[c] = ast.literal_eval(r[c]) if r[c] else []
    return rows


def minutes(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


class KnowledgeBase:
    def __init__(self, data_dir=DATA_DIR):
        self.data_dir = data_dir
        self.flights = _read(os.path.join(data_dir, "flight_data", "flights.csv"))
        self.flight_by_number = {f["flight_number"]: f for f in self.flights}
        self.routes = collections.defaultdict(list)
        for f in self.flights:
            self.routes[(f["departure_city"], f["arrival_city"])].append(f)

        self.city_facts = {r["city"]: r for r in _read(os.path.join(data_dir, "city_facts.csv"))}
        self._city_lower = {c.lower(): c for c in self.city_facts}

        # airports: by IATA code, with their city and position
        self.airports = {}
        for f in self.flights:
            for side in ("departure", "arrival"):
                code = f[f"{side}_airport_iata_code"]
                if code not in self.airports:
                    self.airports[code] = {
                        "code": code, "name": f[f"{side}_airport_name"], "city": f[f"{side}_city"],
                        "latitude": float(f[f"{side}_airport_latitude"]),
                        "longitude": float(f[f"{side}_airport_longitude"])}
        self._airport_by_name = {a["name"].lower(): a for a in self.airports.values()}

        # city code: the IATA code of the city's busiest airport
        busy = collections.defaultdict(collections.Counter)
        for f in self.flights:
            busy[f["departure_city"]][f["departure_airport_iata_code"]] += 1
        self.city_code = {}
        for city in self.city_facts:
            self.city_code[city] = busy[city].most_common(1)[0][0] if busy[city] else city[:3].upper()
        self.code_city = {v: k for k, v in self.city_code.items()}

        self._items = {}        # (kind, city) -> list of rows
        self._by_number = {}    # (kind, city) -> {n: row}
        self._base = None       # for_task: the shared data this view changes
        self._changes = {}      # for_task: (kind, key) -> {column: new value}

    def for_task(self, task):
        """This data as one task sees it: the shared data with the task's own changes on top (user, 2026-12-08:
        data is changed only per task, so no other task's references move). task["data_changes"]:
        [{"kind": "hotel" | "attraction" | "car", "key": "<city>#<n>", "set": {column: value}, "why": text}].
        The shared rows are not touched; changed rows are copies. Without changes, the shared data itself."""
        changes = {}
        for c in (task or {}).get("data_changes") or []:
            if c.get("kind") not in FILES or "#" not in str(c.get("key")) or not isinstance(c.get("set"), dict):
                raise ValueError(f"a data change needs kind (hotel, attraction or car), key and set; got {c!r}")
            changes[(c["kind"], c["key"])] = dict(changes.get((c["kind"], c["key"]), {}), **c["set"])
        base = self._base or self
        if changes == self._changes:
            return self
        if not changes:
            return base
        view = copy.copy(base)
        view._base, view._changes, view._items, view._by_number = base, changes, {}, {}
        for kind, key in changes:
            if view.row(kind, key) is None:
                raise ValueError(f"data change for an item that does not exist: {kind} {key}")
        return view

    # -- cities -------------------------------------------------------------
    def city(self, name):
        """The canonical city name, or None."""
        return self._city_lower.get(str(name).strip().lower())

    def latitude(self, city):
        return float(self.city_facts[city]["latitude"])

    # -- hotels, attractions, cars ---------------------------------------------
    def items(self, kind, city):
        if (kind, city) not in self._items and self._base is not None:
            rows = [dict(r, **self._changes[(kind, r["key"])]) if (kind, r["key"]) in self._changes else r
                    for r in self._base.items(kind, city)]
            self._items[(kind, city)] = rows
            self._by_number[(kind, city)] = {r["key"].split("#")[-1]: r for r in rows}
        if (kind, city) not in self._items:
            folder, pattern, key = FILES[kind]
            path = os.path.join(self.data_dir, folder, pattern.format(city=city))
            rows = _read(path) if os.path.exists(path) else []
            for r in rows:
                n = r[key].split("#")[-1]
                r["id"] = f"{PREFIX[kind]}-{self.city_code[city]}-{n}"
                r["key"] = r[key]
            self._items[(kind, city)] = rows
            self._by_number[(kind, city)] = {r["key"].split("#")[-1]: r for r in rows}
        return self._items[(kind, city)]

    def item(self, item_id):
        """(kind, row) for an ID like H-LIS-23, or (None, None)."""
        parts = str(item_id).strip().split("-")
        if len(parts) != 3 or parts[0] not in KIND_OF_PREFIX or parts[1] not in self.code_city:
            return None, None
        kind, city = KIND_OF_PREFIX[parts[0]], self.code_city[parts[1]]
        self.items(kind, city)
        return kind, self._by_number[(kind, city)].get(parts[2])

    def row(self, kind, key):
        """The record for a key: a flight number, or "<city>#<n>" for the other kinds."""
        if kind == "flight":
            return self.flight_by_number.get(key)
        city, n = key.rsplit("#", 1)
        self.items(kind, city)
        return self._by_number[(kind, city)].get(n)

    def all_items(self, kind):
        for city in self.city_facts:
            yield from self.items(kind, city)

    # -- places for travel time ----------------------------------------------
    def airport(self, text):
        t = str(text).strip()
        return self.airports.get(t.upper()) or self._airport_by_name.get(t.lower())

"""Search flights, trains and hotels in the inventory database (step 2 of BOOKING_LAYER_PLAN.md).

When the booking level is on, these three searches answer from inventory/inventory.db instead
of replaying a recorded answer or asking a language model to make one up:

    travel_search_flights   every call
    travel_search_trains    every call
    search_poi              only when the keywords ask for lodging (see is_hotel_search)

The words the search understands (what makes a hotel search, the kinds of hotel, train types,
seat order) are in vocabulary.py, in Chinese and English.

The answers have the same layout as the original tools. A route and date that the database
does not hold gives "no results"; nothing is invented.

Usage:
    search = InventorySearch()                       # Chinese text; lang="en" for English
    text = search.handle("travel_search_flights", {"origin": "北京市", "destination": "上海市", "date": "2025-10-01"})
    # handle() returns None for a call it does not answer (a place search that is not about lodging).
"""
import math
import os
import re
import sqlite3
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent        # TravelBookingBench/
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))       # at the end: never ahead of the benchmark package itself

from booking.strings import language, text           # noqa: E402
from booking.vocabulary import (                     # noqa: E402
    BRAND_NAMES, KIND_IN_TEXT, KINDS, TRAIN_KINDS, is_hotel_search, keyword_terms, seat_rank, short_region)
from inventory.build_inventory import resolve_city   # noqa: E402

DEFAULT_DB = ROOT / "inventory" / "inventory.db"
DISPLAY_LIMIT = 20          # flights or trains shown per search, as in the original tools
DEFAULT_PAGE_SIZE = 10      # hotels per page
DEFAULT_RADIUS_KM = 5.0

COORDINATES = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*[,，]\s*(-?\d+(?:\.\d+)?)\s*$")


def number(value):
    """A price the way the recordings write it: no decimals when it is a whole number."""
    return "%g" % value


def distance_km(lon1, lat1, lon2, lat2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(a))


class InventorySearch:
    """Answers the three searches from the inventory database. Safe to share between threads."""

    def __init__(self, db_path=None, lang=None):
        self.db_path = Path(db_path or os.environ.get("INVENTORY_DB") or DEFAULT_DB)
        if not self.db_path.exists():
            raise FileNotFoundError(
                f"Inventory database not found: {self.db_path}. Build it with inventory/build_inventory.py.")
        self.lang = language(lang)
        self._local = threading.local()
        self._lock = threading.Lock()
        self._cities = {}             # city as typed -> official name
        self._admin_names = None
        self._refused = None          # short city name the original tools refused -> official name
        self._city_hotels = {}        # official city -> list of hotel rows
        self._city_regions = {}       # official city -> {short district name: set of place ids}
        self._city_tags = {}          # official city -> {place id: kinds of hotel the recordings listed it under}
        self._city_texts = {}         # official city -> {place id: (name, features, address and area), lower case}

    # ---- plumbing ----------------------------------------------------------------------

    def _db(self):
        if not hasattr(self._local, "db"):
            self._local.db = sqlite3.connect(f"{self.db_path.as_uri()}?mode=ro", uri=True)
            self._local.db.row_factory = sqlite3.Row
        return self._local.db

    def _text(self, key, **values):
        return text(key, self.lang, **values)

    def city(self, typed):
        """The official city name for a city as the agent typed it ("上海" -> "上海市")."""
        typed = (typed or "").strip()
        if typed not in self._cities:
            row = self._db().execute("SELECT city FROM city_aliases WHERE alias = ?", (typed,)).fetchone()
            if row:
                official = row[0]
            else:
                if self._admin_names is None:
                    self._admin_names = frozenset(r[0] for r in self._db().execute("SELECT name FROM admin_names"))
                official = resolve_city(typed, self._admin_names)
            self._cities[typed] = official
        return self._cities[typed]

    def handle(self, tool_name, args):
        """Deal with one tool call.

        Returns the answer text when the call is answered from the database, None when it is
        not ours, or a dict of corrected arguments when the original lookup should be done with
        those instead (a short city name the original refused, see _refused_city).
        """
        if tool_name == "travel_search_flights":
            return self.flights(args)
        if tool_name == "travel_search_trains":
            return self.trains(args)
        if tool_name == "search_poi":
            if is_hotel_search(args.get("keywords")):
                return self.hotels(args)
            city = self._refused_city(args.get("city"))
            if city:
                return dict(args, city=city)
        return None

    def _refused_city(self, typed):
        """The full name for a short city name the original place search refused as ambiguous.

        The original answered "长沙" with an error because 长沙市 contains a county 长沙县. Nobody
        means the county, so the search is done for "长沙市" instead. None for any other name.
        """
        if self._refused is None:
            self._refused = dict(self._db().execute("SELECT alias, city FROM rejected_cities"))
        return self._refused.get((typed or "").strip())

    # ---- flights -----------------------------------------------------------------------

    def select_flights(self, args):
        """(every flight of the route and date, the ones passing the filters in display order, filter texts)."""
        rows = self._db().execute(
            "SELECT * FROM flights WHERE origin_city = ? AND dest_city = ? AND date = ?",
            (self.city(args["origin"]), self.city(args["destination"]), args["date"])).fetchall()
        kept, filters = rows, []
        airport, start, end = args.get("airport"), args.get("depart_time_start"), args.get("depart_time_end")
        if airport:
            kept = [r for r in kept if airport in r["origin_airport"] or airport in r["dest_airport"]]
            filters.append(self._text("flight.filter.airport", value=airport))
        if start:
            kept = [r for r in kept if r["dep_time"] >= start]
            filters.append(self._text("flight.filter.earliest", value=start))
        if end:
            kept = [r for r in kept if r["dep_time"] <= end]
            filters.append(self._text("flight.filter.latest", value=end))
        order = {
            "depart_time": lambda r: (r["dep_time"], r["price"], r["flight_no"], r["flight_id"]),
            "price": lambda r: (r["price"], r["dep_time"], r["flight_no"], r["flight_id"]),
            "duration": lambda r: (r["duration_min"], r["dep_time"], r["price"], r["flight_no"], r["flight_id"]),
        }[args.get("sort_by") or "depart_time"]
        return rows, sorted(kept, key=order), filters

    def flights(self, args):
        echo = dict(date=args["date"], origin=args["origin"], dest=args["destination"])
        rows, kept, filters = self.select_flights(args)
        if not rows:
            return self._text("flight.none", **echo)
        if not kept:
            return self._text("flight.no_match", m=len(rows),
                              filters=self._text("flight.filter.join").join(filters), **echo)
        shown = kept[:DISPLAY_LIMIT]
        before = self._text("flight.before_filter", m=len(rows)) if len(kept) != len(rows) else ""
        lines = [self._text("flight.header", n=len(kept), before=before,
                            sort=self._text("flight.sort.%s" % (args.get("sort_by") or "depart_time")), **echo)]
        for i, r in enumerate(shown, 1):
            lines.append(self._text(
                "flight.item", i=i, number=r["flight_no"], airline=r["airline"], dep=r["dep_time"], arr=r["arr_time"],
                origin=r["origin_airport"], dest=r["dest_airport"], hours=r["duration_min"] // 60,
                minutes=r["duration_min"] % 60, aircraft=r["aircraft"], size=r["aircraft_size"],
                price=number(r["price"]), fare=r["fare_label"]))
        if len(kept) > len(shown):
            lines += ["", self._text("flight.more", shown=len(shown), n=len(kept))]
        return "\n".join(lines)

    # ---- trains ------------------------------------------------------------------------

    def select_trains(self, args):
        """(every train of the route and date, the ones passing the filters in display order, filter text)."""
        rows = self._db().execute(
            "SELECT * FROM trains WHERE origin_city = ? AND dest_city = ? AND date = ?",
            (self.city(args["origin"]), self.city(args["destination"]), args["date"])).fetchall()
        kept, filters = rows, []
        kind, start, end = args.get("train_type_filter"), args.get("depart_time_start"), args.get("depart_time_end")
        if kind:
            kept = [r for r in kept if r["train_type"] in TRAIN_KINDS[kind]]
            filters.append(self._text(f"train.filter.{kind}"))
        if start:
            kept = [r for r in kept if r["dep_time"] >= start]
            filters.append(self._text("train.filter.earliest", value=start))
        if end:
            kept = [r for r in kept if r["dep_time"] <= end]
            filters.append(self._text("train.filter.latest", value=end))
        sort_by = args.get("sort_by") or "depart_time"
        tie = lambda r: (r["train_no"], r["origin_station"], r["dest_station"])       # noqa: E731
        order = {
            "depart_time": lambda r: (r["dep_time"],) + tie(r),
            "depart_time_desc": lambda r: (r["dep_time"],) + tie(r),
            "price": lambda r: (r["lowest_price"], r["dep_time"]) + tie(r),
            "duration": lambda r: (r["duration_min"], r["dep_time"]) + tie(r),
        }[sort_by]
        kept = sorted(kept, key=order)
        if sort_by == "depart_time_desc":
            kept.sort(key=lambda r: r["dep_time"], reverse=True)       # stable: ties keep the order above
        return rows, kept, self._text("train.filter.join").join(filters)

    def trains(self, args):
        echo = dict(date=args["date"], origin=args["origin"], dest=args["destination"])
        rows, kept, filters = self.select_trains(args)
        if not rows:
            return self._text("train.none", **echo)
        if not kept:
            return self._text("train.no_match", m=len(rows), filters=filters, **echo)
        shown = kept[:DISPLAY_LIMIT]

        marks = ",".join("?" * len(shown))
        seats = {}
        for s in self._db().execute(
                f"SELECT train_id, seat_class, price FROM train_seats WHERE train_id IN ({marks})",
                [r["train_id"] for r in shown]):
            seats.setdefault(s["train_id"], []).append((s["seat_class"], s["price"]))

        after = self._text("train.after_filter", n=len(kept)) if len(kept) != len(rows) else ""
        lines = [self._text("train.header", m=len(rows), after=after,
                            sort=self._text("train.sort.%s" % (args.get("sort_by") or "depart_time")), **echo)]
        for i, r in enumerate(shown, 1):
            hours, minutes = divmod(r["duration_min"], 60)
            duration = (self._text("train.duration.long", hours=hours, minutes=minutes) if hours
                        else self._text("train.duration.short", minutes=minutes))
            lines.append(self._text(
                "train.item", i=i, number=r["train_no"], kind=r["train_type"], dep=r["dep_time"],
                origin=r["origin_station"], arr=r["arr_time"], dest=r["dest_station"], duration=duration,
                seats=self._text("train.seat.join").join(
                    self._text("train.seat", seat_class=c, price="%.1f" % p)
                    for c, p in sorted(seats.get(r["train_id"], []), key=lambda s: seat_rank(s[0]) + (s[1], s[0])))))
        if len(kept) > len(shown):
            lines += ["", self._text("train.more", shown=len(shown))]
        if filters:
            lines += ["", self._text("train.filters", filters=filters)]
        return "\n".join(lines)

    # ---- hotels ------------------------------------------------------------------------

    def _hotels_in(self, city):
        with self._lock:
            if city not in self._city_hotels:
                self._city_hotels[city] = self._db().execute(
                    "SELECT h.* FROM hotels h JOIN hotel_cities c ON c.place_id = h.place_id "
                    "WHERE c.city = ? ORDER BY h.place_id", (city,)).fetchall()
                regions = {}
                for row in self._db().execute("SELECT region, place_id FROM hotel_regions WHERE city = ?", (city,)):
                    regions.setdefault(short_region(row[0]), set()).add(row[1])
                self._city_regions[city] = regions
                # A hotel that a recording listed for a keyword asking for one kind of hotel only
                # ("电竞酒店") counts as that kind, whatever its own category says.
                names = self._place_names(city, city)
                tags, parsed = {}, {}
                for place_id, keywords in self._db().execute(
                        "SELECT k.place_id, k.keywords FROM hotel_keywords k JOIN hotel_cities c "
                        "ON c.place_id = k.place_id WHERE c.city = ?", (city,)):
                    if keywords not in parsed:
                        terms = keyword_terms(keywords, names)
                        parsed[keywords] = terms[0][1] if len(terms) == 1 and terms[0][0] == "kind" else None
                    if parsed[keywords]:
                        tags.setdefault(place_id, set()).add(parsed[keywords])
                self._city_tags[city] = tags
                self._city_texts[city] = {
                    h["place_id"]: (h["name"].lower(), (h["features"] or "").lower(),
                                    ((h["address"] or "") + " " + (h["area"] or "")).lower())
                    for h in self._city_hotels[city]}
            return self._city_hotels[city], self._city_regions[city], self._city_tags[city], self._city_texts[city]

    @staticmethod
    def _place_names(typed_city, city):
        """The names of the searched city, removed from the keywords before they are read."""
        return {typed_city, city, short_region(typed_city), short_region(city)}

    @staticmethod
    def _matches(hotel, term, tags, texts):
        """Whether a hotel fits one term of the keywords (see vocabulary.keyword_terms)."""
        what, value = term
        name, features, where = texts[hotel["place_id"]]
        if what == "name":
            return value in name or value in features or value in where
        if what == "brand":
            return any(spelling in name for spelling in BRAND_NAMES[value])
        if hotel["category"] in KINDS[value].categories or value in tags.get(hotel["place_id"], ()):
            return True
        in_text = KIND_IN_TEXT.get(value)
        return bool(in_text and (in_text.search(name) or in_text.search(features)))

    def _centre(self, location, typed_city, city):
        """Coordinates for a location given as "lon,lat" or as a place name. None when unknown."""
        m = COORDINATES.match(location)
        if m:
            return float(m.group(1)), float(m.group(2))
        db = self._db()
        names = [location]
        for prefix in (typed_city, city):
            if prefix and location.startswith(prefix) and len(location) > len(prefix):
                names.append(location[len(prefix):])
        for name in names:
            row = db.execute(
                "SELECT lon, lat FROM landmarks WHERE name = ? AND city IN (?, '') ORDER BY city DESC",
                (name, city)).fetchone()
            if row:
                return row[0], row[1]
        for name in names:                           # a recorded place whose name contains what was typed
            row = db.execute(
                "SELECT lon, lat FROM landmarks WHERE city = ? AND instr(name, ?) > 0 "
                "ORDER BY recordings DESC, length(name), name LIMIT 1", (city, name)).fetchone()
            if row:
                return row[0], row[1]
        row = db.execute(                            # what was typed contains a recorded place name
            "SELECT lon, lat FROM landmarks WHERE city = ? AND length(name) >= 3 AND instr(?, name) > 0 "
            "ORDER BY length(name) DESC, recordings DESC, name LIMIT 1", (city, location)).fetchone()
        return (row[0], row[1]) if row else None

    def select_hotels(self, args):
        """The hotels answering a search, in display order, before paging.

        Returns (status, hotels). Status is "ok", "none" (nothing matches), "none_in_price" (hotels
        match, but none in the price range) or "location_unknown".
        """
        keywords, typed_city = args["keywords"].strip(), args["city"].strip()
        city = self.city(typed_city)
        region = (args.get("region") or "").strip()
        location = (args.get("location") or "").strip()
        radius = args.get("radius_km")
        low, high = args.get("price_min"), args.get("price_max")

        hotels, regions, tags, texts = self._hotels_in(city)
        terms = keyword_terms(keywords, self._place_names(typed_city, city))
        found = [(h, sum(self._matches(h, t, tags, texts) for t in terms)) for h in hotels]
        if terms:
            found = [(h, score) for h, score in found if score]

        if region and region not in (typed_city, city):
            key = short_region(region)
            if key in regions:                       # the district was recorded: use the hotels listed under it
                found = [(h, s) for h, s in found if h["place_id"] in regions[key]]
            else:                                    # never recorded: look for its name in the address
                found = [(h, s) for h, s in found
                         if any(key in (h[f] or "") for f in ("area", "address", "name"))]

        away = {}
        if location:
            centre = self._centre(location, typed_city, city)
            if centre is None:
                return "location_unknown", []
            limit = float(radius) if radius is not None else DEFAULT_RADIUS_KM
            away = {h["place_id"]: distance_km(centre[0], centre[1], h["lon"], h["lat"]) for h, _ in found}
            found = [(h, s) for h, s in found if away[h["place_id"]] <= limit]

        if not found:
            return "none", []
        found = [(h, s) for h, s in found
                 if (low is None or h["lowest_price"] >= low) and (high is None or h["lowest_price"] <= high)]
        if not found:
            return "none_in_price", []

        relevance = lambda x: (-x[1], -x[0]["recordings"], -(x[0]["rating"] or 0), x[0]["place_id"])   # noqa: E731
        order = {
            None: relevance,
            "relevance": relevance,
            "distance": (lambda x: (away[x[0]["place_id"]],) + relevance(x)) if away else relevance,
            "rating": lambda x: (-(x[0]["rating"] or 0), -(x[0]["reviews"] or 0)) + relevance(x),
            "price_low": lambda x: (x[0]["lowest_price"],) + relevance(x),
            "price_high": lambda x: (-x[0]["lowest_price"],) + relevance(x),
        }[args.get("sort_by")]
        found.sort(key=order)
        return "ok", [h for h, _ in found]

    def hotels(self, args):
        region = (args.get("region") or "").strip()
        location = (args.get("location") or "").strip()
        radius = args.get("radius_km")
        low, high = args.get("price_min"), args.get("price_max")
        page, page_size = args.get("page") or 1, args.get("page_size") or DEFAULT_PAGE_SIZE

        head = self._text("hotel.head", keywords=args["keywords"].strip(), city=args["city"].strip())
        if region:
            head += self._text("hotel.head.region", region=region)
        if location:
            head += self._text("hotel.head.location", location=location)
            if radius is not None:
                head += self._text("hotel.head.radius", radius=float(radius))
        if args.get("sort_by"):
            head += self._text("hotel.head.sort", sort=self._text("hotel.sort.%s" % args["sort_by"]))
        if low is not None and high is not None:
            price = self._text("hotel.head.price_range", low=float(low), high=float(high))
        elif high is not None:
            price = self._text("hotel.head.price_max", high=float(high))
        elif low is not None:
            price = self._text("hotel.head.price_min", low=float(low))
        else:
            price = ""

        status, found = self.select_hotels(args)
        first = (page - 1) * page_size
        shown = found[first:first + page_size]
        if status == "location_unknown":
            return self._text("hotel.location_unknown", location=location)
        if status == "none_in_price":
            return self._text("hotel.none_in_price", head=head, price=price)
        if not shown:
            return self._text("hotel.none", head=head)

        lines = [self._text("hotel.header", head=head, n=len(found), price=price, page=page)]
        for i, h in enumerate(shown, 1):
            lines += self._hotel_lines(i, h)
        if first + len(shown) < len(found):
            lines += ["", self._text("hotel.more", shown=len(shown))]
        lines += ["", self._text("hotel.hint")]
        return "\n".join(lines)

    def _hotel_lines(self, i, h):
        indent = "   "
        lines = [self._text("hotel.item.name", i=i, name=h["name"])]
        where = [part for part in (h["address"], h["area"]) if part]
        if where:
            lines.append(indent + self._text("hotel.item.where.join").join(where))
        fields = [self._text("hotel.item.category", category=h["category"])]
        if h["rating"] is not None:
            rating = self._text("hotel.item.rating", rating="%.1f" % h["rating"])
            if h["reviews"]:
                rating += self._text("hotel.item.reviews", reviews=h["reviews"])
            fields.append(rating)
        fields.append(self._text("hotel.item.lowest", price=number(h["lowest_price"])))
        if h["avg_price_recorded"]:
            fields.append(self._text("hotel.item.average", price=number(h["avg_price"])))
        lines.append(indent + self._text("hotel.item.field.join").join(fields))
        if h["features"]:
            lines.append(indent + self._text("hotel.item.features", features=h["features"]))
        if h["snippets"]:
            lines.append(indent + self._text("hotel.item.snippets", snippets=h["snippets"]))
        lines.append(indent + self._text(
            "hotel.item.coordinates", lon="%.6f" % h["lon"], lat="%.6f" % h["lat"], place_id=h["place_id"]))
        return lines

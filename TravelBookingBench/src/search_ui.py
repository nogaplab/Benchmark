"""
search_ui.py — a local web page for searching the data by hand: flights, hotels, attractions
and cars, with the same filters, sorting and date prices as the agent's search tools.

Run from TravelBookingBench/:  python src/search_ui.py   (then open http://127.0.0.1:8765)
Options: --port N, --no-browser.

For people building tasks; the agent never sees this. It reads data/ only and books nothing.
Results are worked out here in the same way as BookingEnv.search_* (same filters, sort order and
prices from pricing.py), and each search also shows the exact text the agent would get from that
search; src/tests/test_search_ui.py checks the two agree. Unlike the agent's tools, the page also
shows the fields the agent never sees (description, address, traveller-type tags, restaurant score).
"""

import argparse
import datetime as dt
import json
import os
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pricing
from booking_env import (ATTRACTION_FEE_RATE, ATTRACTION_TYPES, FLIGHT_FEE_RATE, BookingEnv, Invalid,
                         _airlines, _chains, _companies, _date, _days, _duration, _hours, _in_chains, _list, _time,
                         attraction_type)
from knowledge_base import KnowledgeBase, minutes

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "search_ui.html")

# fields shown in the details of a result, besides those shown in the result itself
HIDDEN = {"hotel": ["about", "address", "amenities_group", "rate_of_restaurant", "latitude", "longitude", "hotel_key", "trek_price"],
          "attraction": ["overview", "address", "facilities_group", "rate_of_restaurant", "latitude", "longitude", "attraction_key"],
          "car": ["extra_services_group", "car_key"],
          "flight": ["airline_code", "seat_layout", "seat_rows", "window_seats", "middle_seats", "aisle_seats",
                     "departure_airport_iata_code", "arrival_airport_iata_code", "price"]}


def _f(x):
    return None if x in (None, "") else float(x)


class Searcher:
    def __init__(self, kb=None):
        self.kb = kb or KnowledgeBase()
        self.env = BookingEnv({"task_id": "search_ui", "groups": []}, kb=self.kb)
        self.meta = self._meta()

    # ------------------------------------------------------------------ vocabularies
    def _meta(self):
        kb = self.kb
        cities = sorted(kb.city_facts)
        dests = {}
        for o, d in kb.routes:
            dests.setdefault(o, []).append(d)
        vocab = {"amenities": set(), "facilities": set(), "extra_services": set(), "car_type": set()}
        everywhere = {"amenities": None, "facilities": None, "extra_services": None}   # items every row has
        for c in cities:
            for kind, col in (("hotel", "amenities"), ("attraction", "facilities"), ("car", "extra_services")):
                for r in kb.items(kind, c):
                    vocab[col].update(r[col])
                    everywhere[col] = set(r[col]) if everywhere[col] is None else everywhere[col] & set(r[col])
                    if kind == "car":
                        vocab["car_type"].add(r["car_type"])
        return {"cities": [{"name": c, "code": kb.city_code[c]} for c in cities],
                "destinations": {o: sorted(ds) for o, ds in dests.items()},
                "origins": sorted(dests),
                "attraction_types": sorted(set(ATTRACTION_TYPES.values())),
                "everywhere": {k: sorted(v or ()) for k, v in everywhere.items()},
                **{k: sorted(v) for k, v in vocab.items()}}

    def _cities(self, value):
        return self.env._cities(value)

    # ------------------------------------------------------------------ searches
    def search(self, kind, p):
        """p: the search tool's arguments. Returns {"groups": [{"city", "total", "rows"}], "agent_text"}."""
        fn = {"flight": self.flights, "hotel": self.hotels, "attraction": self.attractions, "car": self.cars}[kind]
        groups = fn(**p)
        top_k = int(p.get("top_k") or 0)              # 0: all results
        args = {k: v for k, v in p.items() if v not in (None, "", [])}
        args["top_k"] = top_k or 10                   # the agent's default when the page shows all
        agent_text = self.env.call("search_" + kind + "s", args)
        for g in groups:
            g["total"] = len(g["rows"])
            if top_k:
                g["rows"] = g["rows"][:top_k]
        return {"groups": groups, "agent_text": agent_text, "agent_top_k": args["top_k"]}

    def _extra(self, kind, r):
        return {k: r.get(k) for k in HIDDEN[kind] if k in r}

    def flights(self, origin, destination, date, depart_after=None, depart_before=None, max_price=None,
                airline=None, sort_by="price", top_k=None):
        o, d, day = self.env._city(origin), self.env._city(destination), _date(date)
        lat = self.kb.latitude(o)
        after = minutes(_time(depart_after)) if depart_after else None
        before = minutes(_time(depart_before)) if depart_before else None
        airlines = _airlines(airline)
        res = []
        for f in self.kb.routes.get((o, d), []):
            if airlines and f["airline_code"].upper() not in airlines:
                continue
            if after is not None and minutes(f["departure_time"]) < after:
                continue
            if before is not None and minutes(f["departure_time"]) > before:
                continue
            price = pricing.flight_ticket(f, day, lat)
            if _f(max_price) is not None and price > _f(max_price):
                continue
            res.append((f, price))
        if sort_by == "departure_time":
            res.sort(key=lambda x: (minutes(x[0]["departure_time"]), x[1]))
        else:
            res.sort(key=lambda x: (x[1], x[0]["departure_time"]))
        rows = []
        for f, price in res:
            c = f["cancellation"]
            rows.append({
                "id": f["flight_number"], "airline": f["airline_code"],
                "from": o, "from_airport": f["departure_airport_name"], "dep": f["departure_time"],
                "to": d, "to_airport": f["arrival_airport_name"], "arr": f["arrival_time"],
                "next_day": f["arrival_time"] < f["departure_time"],
                "duration": _duration(f["departure_time"], f["arrival_time"]),
                "price": price, "cancellation": c,
                "cancel_fee": round(FLIGHT_FEE_RATE * price, 2) if c.startswith("fee") else (0.0 if c == "free" else None),
                "extra": self._extra("flight", f)})
        return [{"city": f"{o} → {d}", "rows": rows}]

    def hotels(self, city, check_in, check_out, name=None, min_stars=None, min_rating=None,
               max_price_per_night=None, amenities=None, chain=None, sort_by="rating", top_k=None):
        ci, co = _date(check_in, "check_in"), _date(check_out, "check_out")
        if co <= ci:
            raise Invalid("check_out must be after check_in.")
        nights = (co - ci).days
        wanted = {a.lower() for a in _list(amenities)}
        chains = _chains(chain)
        out = []
        for c in self._cities(city):
            lat, res = self.kb.latitude(c), []
            for h in self.kb.items("hotel", c):
                if name and str(name).lower() not in h["name"].lower():
                    continue
                if not _in_chains(h, chains):
                    continue
                if _f(min_stars) is not None and float(h["star"]) < _f(min_stars):
                    continue
                if _f(min_rating) is not None and float(h["rating"]) < _f(min_rating):
                    continue
                if not wanted <= {a.lower() for a in h["amenities"]}:
                    continue
                base = pricing.hotel_stay(h, "standard double", ci, co, lat)
                if _f(max_price_per_night) is not None and base / nights > _f(max_price_per_night):
                    continue
                res.append((h, base))
            if sort_by == "price":
                res.sort(key=lambda x: (x[1], -float(x[0]["rating"])))
            elif sort_by == "stars":
                res.sort(key=lambda x: (-float(x[0]["star"]), -float(x[0]["rating"]), x[1]))
            else:
                res.sort(key=lambda x: (-float(x[0]["rating"]), x[1]))
            rows = []
            for h, base in res:
                fee = h["cancellation"].startswith("fee")
                rows.append({
                    "id": h["id"], "name": h["name"], "stars": float(h["star"]), "rating": float(h["rating"]),
                    "area": h["area"], "chain": h["chain"], "brand": h["brand"], "usual_price": float(h["usual_price"]),
                    "nights": nights, "per_night": round(base / nights, 2),
                    "rooms": [{"type": rt, "total": pricing.hotel_stay(h, rt, ci, co, lat),
                               "cancel_fee": pricing.hotel_cancellation_fee(h, rt, ci, co, lat) if fee else 0.0}
                              for rt in h["room_types"]],
                    "cancellation": "fee" if fee else "free",
                    "amenities": h["amenities"],
                    "extra": self._extra("hotel", h)})
            out.append({"city": c, "rows": rows})
        return out

    def attractions(self, city, date, name=None, type=None, facilities=None, max_ticket_price=None,
                    min_rating=None, sort_by="rating", top_k=None):
        day = _date(date)
        wanted = {a.lower() for a in _list(facilities)}
        type_name = attraction_type(type) if type else None
        out = []
        for c in self._cities(city):
            lat, res = self.kb.latitude(c), []
            for a in self.kb.items("attraction", c):
                if name and str(name).lower() not in a["attraction_name"].lower():
                    continue
                if type_name and a["type"] != type_name:
                    continue
                if not wanted <= {f.lower() for f in a["facilities"]}:
                    continue
                if _f(min_rating) is not None and float(a["rating"]) < _f(min_rating):
                    continue
                price = pricing.attraction_ticket(a, day, lat)
                if _f(max_ticket_price) is not None and price > _f(max_ticket_price):
                    continue
                res.append((a, price))
            if sort_by == "duration":
                res.sort(key=lambda x: (_hours(x[0]), x[1]))
            elif sort_by == "price":
                res.sort(key=lambda x: (x[1], -float(x[0]["rating"]), x[0]["attraction_name"]))
            else:
                res.sort(key=lambda x: (-float(x[0]["rating"]), x[1], x[0]["attraction_name"]))
            rows = [{"id": a["id"], "name": a["attraction_name"], "type": a["type"], "rating": float(a["rating"]),
                     "open_hours": a["open_hours"], "visit": a["duration_of_visit"],
                     "slot_hours": a["slot_hours"], "slots": a["slot_starts"], "price": p,
                     "cancel_fee": round(ATTRACTION_FEE_RATE * p, 2),
                     "facilities": a["facilities"],
                     "extra": self._extra("attraction", a)} for a, p in res]
            out.append({"city": c, "rows": rows})
        return out

    def cars(self, city, pickup_date, return_date, car_type=None, min_seats=None, extra_services=None,
             max_price_per_day=None, company=None, sort_by="price", top_k=None):
        start, end = _date(pickup_date, "pickup_date"), _date(return_date, "return_date")
        if end <= start:
            raise Invalid("return_date must be after pickup_date.")
        days = _days(start, end)
        wanted = {a.lower() for a in _list(extra_services)}
        companies = _companies(company)
        out = []
        for c in self._cities(city):
            lat, res = self.kb.latitude(c), []
            for car in self.kb.items("car", c):
                if car_type and car["car_type"].lower() != str(car_type).lower():
                    continue
                if companies and car.get("company", "").lower() not in companies:
                    continue
                if min_seats not in (None, "") and int(car["capacity"]) < int(min_seats):
                    continue
                if not wanted <= {e.lower() for e in car["extra_services"]}:
                    continue
                total = round(sum(pricing.car_day(car, d, lat) for d in days), 2)
                if _f(max_price_per_day) is not None and total / len(days) > _f(max_price_per_day):
                    continue
                res.append((car, total))
            if sort_by == "seats":
                res.sort(key=lambda x: (-int(x[0]["capacity"]), x[1]))
            else:
                res.sort(key=lambda x: x[1])
            rows = [{"id": car["id"], "car_type": car["car_type"], "seats": int(car["capacity"]), "company": car.get("company", ""),
                     "pickup": car["pickup_location"], "days": len(days), "total": t,
                     "per_day": round(t / len(days), 2), "extras": car["extra_services"],
                     "extra": self._extra("car", car)} for car, t in res]
            out.append({"city": c, "rows": rows})
        return out


# ---------------------------------------------------------------------- web server
LIST_ARGS = {"amenities", "facilities", "extra_services", "city"}


def make_handler(searcher):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype):
            data = body.encode("utf-8") if isinstance(body, str) else body
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            u = urlparse(self.path)
            if u.path in ("/", "/index.html"):
                with open(PAGE, encoding="utf-8") as f:
                    return self._send(200, f.read(), "text/html; charset=utf-8")
            if u.path == "/api/meta":
                return self._send(200, json.dumps(searcher.meta), "application/json")
            if u.path == "/api/search":
                q = {k: v[-1] for k, v in parse_qs(u.query).items()}
                kind = q.pop("kind", "")
                p = {k: ([x for x in v.split("|") if x] if k in LIST_ARGS else v) for k, v in q.items() if v != ""}
                try:
                    if kind not in ("flight", "hotel", "attraction", "car"):
                        raise Invalid(f"Unknown search: {kind}")
                    res = searcher.search(kind, p)
                except (Invalid, ValueError, TypeError) as e:
                    return self._send(400, json.dumps({"error": str(e)}), "application/json")
                return self._send(200, json.dumps(res), "application/json")
            self._send(404, "not found", "text/plain")
    return Handler


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    print("Loading the data ...", flush=True)
    searcher = Searcher()
    server = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(searcher))
    url = f"http://127.0.0.1:{a.port}"
    print(f"Search page at {url}  (Ctrl+C to stop)", flush=True)
    if not a.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()

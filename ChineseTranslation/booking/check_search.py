"""Check the database search against the recordings (the "done when" of step 2).

Replays every recorded flight, train and place search through booking/search.py and compares
what comes back with what was recorded. Nothing here needs a language model.

Usage (from anywhere):
    python TravelBookingBench/booking/check_search.py            # everything, a few minutes
    python TravelBookingBench/booking/check_search.py --sample 20   # every 20th recorded search

What is compared, and why it is not simply "identical text":
  * The database keeps one version of each item (lowest price seen, most often recorded times),
    so prices and a few times differ from any single recording.
  * A recording shows at most 20 items; the database holds every item any recording showed for
    that route and date, so it can know more items than one recording did.
So the check is about items: is every item the recording listed also returned by the database
search for the same query, and does the answer have the same layout.

Exits with an error if a line written by the search cannot be read back by the parser that
built the database (that would mean the layout is not the recorded layout).
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from booking.search import InventorySearch, is_hotel_search                    # noqa: E402
from inventory.build_inventory import (                                        # noqa: E402
    FLIGHT, ITEM, LOWEST, PLACE, PLACE_ID, TRAIN, load, squeeze)

DIGITS = re.compile(r"\d+(?:\.\d+)?")


def shape(line, args):
    """A line with its numbers and typed names blanked, so two answers can be compared for layout."""
    for field in ("origin", "destination", "city", "keywords", "region", "location", "airport"):
        if args.get(field):
            line = line.replace(str(args[field]), "_")
    return DIGITS.sub("N", line)


def skeleton(text, args):
    """The layout of a whole answer: header shape, number of items, shapes of the lines after them."""
    lines = text.split("\n")
    items = sum(bool(ITEM.match(line)) for line in lines[1:])
    rest = [shape(line, args) for line in lines[1:] if line and not ITEM.match(line) and not line.startswith("   ")]
    return shape(lines[0], args), items, tuple(rest)


def percent(part, whole):
    return "%.1f%%" % (100.0 * part / whole) if whole else "n/a"


class Report:
    def __init__(self):
        self.lines = []
        self.failures = []

    def add(self, text=""):
        self.lines.append(text)
        print(text, flush=True)

    def fail(self, text):
        self.failures.append(text)


def check_transport(search, report, mode, step):
    flights = mode == "flight"
    cache = load("travel_search_flights" if flights else "travel_search_trains")
    pattern = FLIGHT if flights else TRAIN
    select = search.select_flights if flights else search.select_trains
    render = search.flights if flights else search.trains

    def recorded_key(line):
        g = pattern.match(line).groups()
        return (g[0], g[4], g[5]) if flights else (g[0], squeeze(g[3]), squeeze(g[5]))

    def stored_key(row):
        if flights:
            return (row["flight_no"], row["origin_airport"], row["dest_airport"])
        return (row["train_no"], row["origin_station"], row["dest_station"])

    n = Counter()
    outcomes = Counter()
    examples = {}
    for index, (key, recorded) in enumerate(cache.items()):
        if index % step:
            continue
        args = dict(json.loads(key))
        lines = recorded.split("\n")
        if not lines[0].startswith(args["date"]):
            n["recorded as an error, skipped"] += 1          # ambiguous city name, connection failure
            continue
        n["searches replayed"] += 1
        recorded_items = [recorded_key(line) for line in lines[1:] if ITEM.match(line)]
        was = "list" if recorded_items else "no match for the filters" if "筛选条件" in lines[0] else "nothing on the route"
        rows, kept, _ = select(args)
        now = "list" if kept else "no match for the filters" if rows else "nothing on the route"
        outcomes[(was, now)] += 1
        if was != now:
            examples.setdefault((was, now), key)

        answer = render(args)
        for line in answer.split("\n")[1:]:
            if ITEM.match(line) and not pattern.match(line):
                report.fail(f"{mode}: a line written by the search does not parse: {line}")

        if was != "list":
            continue
        n["searches that listed items"] += 1
        stored = [stored_key(r) for r in kept]
        stored_set, recorded_set = set(stored), set(recorded_items)
        n["items listed in the recordings"] += len(recorded_set)
        n["of these, returned by the database search"] += len(recorded_set & stored_set)
        if recorded_set <= stored_set:
            n["searches with every recorded item returned"] += 1
        else:
            examples.setdefault("missing", key)
        complete = "仅展示" not in recorded
        if complete:
            n["recordings that were not cut at 20"] += 1
            if recorded_set == stored_set:
                n["  database returns exactly the same items"] += 1
                if recorded_items == stored:
                    n["    and in the same order"] += 1
            elif recorded_set < stored_set:
                n["  database returns these and more"] += 1
        if now == "list":
            a, b = skeleton(recorded, args), skeleton(answer, args)
            n["layout compared"] += 1
            if a[0] == b[0]:
                n["  same header line"] += 1
            else:
                examples.setdefault("header", (key, a[0], b[0]))
            if a[2] == b[2]:
                n["  same closing lines"] += 1
            elif a[1] == b[1]:
                examples.setdefault("closing", (key, a[2], b[2]))

    report.add(f"== {mode} search ==")
    for label in ("searches replayed", "recorded as an error, skipped", "searches that listed items",
                  "items listed in the recordings", "of these, returned by the database search",
                  "searches with every recorded item returned", "recordings that were not cut at 20",
                  "  database returns exactly the same items", "    and in the same order",
                  "  database returns these and more", "layout compared", "  same header line",
                  "  same closing lines"):
        report.add(f"{label}: {n[label]}")
    report.add("share of recorded items returned: " + percent(
        n["of these, returned by the database search"], n["items listed in the recordings"]))
    report.add("outcome in the recording -> outcome from the database:")
    for (was, now), count in sorted(outcomes.items(), key=lambda x: -x[1]):
        report.add(f"  {was} -> {now}: {count}" + ("" if was == now else f"   e.g. {examples[(was, now)]}"))
    for name in ("missing", "header", "closing"):
        if name in examples:
            report.add(f"example ({name}): {examples[name]}")
    report.add()


def check_hotels(search, report, step):
    cache = load("search_poi")
    known = {row[0] for row in search._db().execute("SELECT place_id FROM hotels")}
    n = Counter()
    by_filter = {}
    outcomes = Counter()
    examples = {}
    for index, (key, recorded) in enumerate(cache.items()):
        if index % step:
            continue
        args = dict(json.loads(key))
        if not recorded.startswith("搜索「"):
            n["recorded as an error, skipped"] += 1
            continue
        places = PLACE.findall(recorded)
        priced = set()
        for _, body in places:
            info = next((line.strip() for line in body.split("\n") if line.strip().startswith("类别：")), "")
            place_id = PLACE_ID.search(body)
            if place_id and any(LOWEST.match(part.strip()) for part in info.split("|")):
                priced.add(place_id.group(1))
        routed = is_hotel_search(args["keywords"])
        n["place searches read"] += 1
        n["places listed"] += len(places)
        n["places listed with a room price"] += len(priced)
        if not routed:
            n["searches left to the original lookup"] += 1
            n["  places with a room price in those"] += len(priced)
            continue
        n["searches answered from the database"] += 1
        n["  places listed in those"] += len(places)
        n["  of which with a room price (bookable)"] += len(priced)
        priced &= known
        was = "list" if places else "no results in the price range" if "价格条件" in recorded else "no results"
        status, found = search.select_hotels(args)
        now = {"ok": "list", "none": "no results", "none_in_price": "no results in the price range",
               "location_unknown": "location not recognised"}[status]
        outcomes[(was, now)] += 1
        if was != now:
            examples.setdefault((was, now), key)
        found_ids = {h["place_id"] for h in found}
        kind = ("near a location" if args.get("location") else "in a district" if args.get("region") else "whole city") \
            + (", price range" if args.get("price_min") is not None or args.get("price_max") is not None else "")
        tally = by_filter.setdefault(kind, [0, 0, 0])
        tally[0] += 1
        tally[1] += len(priced)
        tally[2] += len(priced & found_ids)
        if priced and not priced <= found_ids:
            examples.setdefault("missing " + kind, key)

        if index % (step * 25) == 0:                  # write the answer out for a sample and read it back
            answer = search.hotels(args)
            written = [PLACE_ID.search(body).group(1) for _, body in PLACE.findall(answer)]
            page, size = args.get("page") or 1, args.get("page_size") or 10
            expected = [h["place_id"] for h in found[(page - 1) * size:page * size]]
            n["answers written out and read back"] += 1
            if written != expected:
                report.fail(f"hotel: the written answer does not read back: {key}")
            if was == "list" and now == "list" and written:
                n["layout compared"] += 1
                if shape(recorded.split("\n")[0], args) == shape(answer.split("\n")[0], args):
                    n["  same header line"] += 1
                else:
                    examples.setdefault("header", (key, recorded.split("\n")[0], answer.split("\n")[0]))

    report.add("== hotel search (place search with a lodging keyword) ==")
    for label, value in n.items():
        report.add(f"{label}: {value}")
    report.add("share of all recorded room-priced places that fall in searches answered from the database: " + percent(
        n["  of which with a room price (bookable)"], n["places listed with a room price"]))
    report.add("recorded hotels returned by the database search for the same query:")
    total = [0, 0, 0]
    for kind, tally in sorted(by_filter.items(), key=lambda x: -x[1][0]):
        report.add(f"  {kind}: {tally[2]} of {tally[1]} ({percent(tally[2], tally[1])}) in {tally[0]} searches")
        total = [a + b for a, b in zip(total, tally)]
    report.add(f"  all: {total[2]} of {total[1]} ({percent(total[2], total[1])}) in {total[0]} searches")
    report.add("outcome in the recording -> outcome from the database:")
    for (was, now), count in sorted(outcomes.items(), key=lambda x: -x[1]):
        report.add(f"  {was} -> {now}: {count}" + ("" if was == now else f"   e.g. {examples[(was, now)]}"))
    for name, example in examples.items():
        if isinstance(name, str):
            report.add(f"example ({name}): {example}")
    report.add()


# The same hotel search typed in Chinese and in English (see vocabulary.py).
KEYWORD_PAIRS = [
    ("酒店", "hotel"), ("经济型酒店", "economy hotel"), ("经济型酒店", "Budget Hotels"), ("舒适型酒店", "comfort hotel"),
    ("高档型酒店", "upscale hotel"), ("豪华酒店", "luxury hotel"), ("五星级酒店", "5-star hotel"),
    ("商务酒店", "business hotel"), ("民宿", "guesthouse"), ("民宿", "B&B"), ("电竞酒店", "esports hotel"),
    ("公寓式酒店", "serviced apartment"), ("快捷酒店", "express hotel"), ("青年旅舍", "youth hostel"),
    ("度假酒店", "resort hotel"), ("客栈", "traditional inn"), ("主题酒店", "themed hotel"), ("旅馆", "inn"),
    ("经济型酒店 民宿", "budget hotel, homestay"), ("商务酒店 舒适型", "comfortable business hotel"),
    ("汉庭酒店", "Hanting hotel"), ("全季酒店", "Ji Hotel"),
]


def check_english_keywords(search, report):
    """English keywords must find the same hotels, in the same order, as their Chinese equivalents."""
    cities = [row[0] for row in search._db().execute(
        "SELECT city FROM hotel_cities GROUP BY city ORDER BY count(*) DESC, city LIMIT 10")]
    same = total = 0
    for city in cities:
        for chinese, english in KEYWORD_PAIRS:
            for extra in ({}, {"price_max": 400, "sort_by": "price_low"}):
                if not (is_hotel_search(chinese) and is_hotel_search(english)):
                    report.fail(f"not recognised as a hotel search: {chinese} / {english}")
                a = [h["place_id"] for h in search.select_hotels({"keywords": chinese, "city": city, **extra})[1]]
                b = [h["place_id"] for h in search.select_hotels({"keywords": english, "city": city, **extra})[1]]
                total += 1
                same += a == b
                if a != b:
                    report.fail(f"English and Chinese keywords differ: {city} {chinese} / {english}")
    report.add("== English keywords ==")
    report.add(f"searches where the English keyword finds the same hotels as the Chinese one: {same} of {total}")
    report.add()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--sample", type=int, default=1, help="replay every Nth recorded search (default: all)")
    parser.add_argument("--only", choices=["flight", "train", "hotel"], help="check one kind of search only")
    parser.add_argument("--out", help="also write the report to this file")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    search = InventorySearch(lang="zh")               # the recordings are Chinese
    report = Report()
    for mode in ("flight", "train"):
        if args.only in (None, mode):
            check_transport(search, report, mode, args.sample)
    if args.only in (None, "hotel"):
        check_hotels(search, report, args.sample)
        check_english_keywords(search, report)
    if args.out:
        Path(args.out).write_text("\n".join(report.lines) + "\n", encoding="utf-8")
    if report.failures:
        print(f"CHECK FAILED: {len(report.failures)} problems. First ones:", *report.failures[:5], sep="\n  ")
        sys.exit(1)
    print("OK: every line written by the search reads back.")


if __name__ == "__main__":
    main()

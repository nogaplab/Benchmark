"""Collect every keyword / category value that appears in the benchmark, once each.

A keyword here is a value from a fixed vocabulary (a category, a type, a class, a tag of the
group), as opposed to a place name or a free sentence. Each value is listed once with the
groups it belongs to and how often it occurs in each.

Sources and groups:
  task dataset (GroupTravelBench/datas/test.jsonl)
      transport_mode, hotel_type, attraction_category, food_category,
      group_name, group_tag, role, trip_length
  place metadata (poi2category/all_poi_by_city.json)
      meta_big, meta_mid, meta_sub, meta_small, meta_mini, meta_custom
      (a field holding several values joined by "," is split into its values)
  recorded place searches and details (sandbox_cache/)
      search_category, route_search_category, detail_category, detail_ranking,
      detail_label, rating_word
  recorded trains, flights, weather, geocoding, routes (sandbox_cache/)
      train_type, seat_class, airline, aircraft, aircraft_size, fare_class,
      weather, wind, geocode_level, route_mode, road_type, traffic
  code
      judge_rating (the five-step scale the LLM judge answers with)
      intracity_mode (the in-city transport values the agent prompt asks for)

Damaged values (Chinese read with the wrong character set, see repair_names.py) are repaired
with the same exact byte reversal before they are counted; each repair is logged.

Outputs:
  translation/keywords.tsv                      one row per unique value
  translation/work/keyword_repair_log.tsv       damaged value -> repaired value
  translation/work/keyword_dropped.tsv          values left out, with the reason
Usage (from TravelBookingBench/):  python translation/build_keyword_inventory.py
"""
import codecs
import csv
import encodings.aliases
import json
import re
from collections import Counter, defaultdict

HAN = re.compile(r"[一-鿿]")
ODD_LETTER = re.compile(r"[\u0080-¶¸-˿Ͱ-ԯ─-▟֐-ۿ฀-๿]")
SKIP = {"utf_8", "utf_16", "utf_32", "utf_7", "ascii", "idna", "punycode", "raw_unicode_escape",
        "unicode_escape", "undefined", "mbcs", "oem", "charmap", "palmos", "rot_13"}
CACHE = "sandbox_cache/"

# Order in which groups are listed in the output.
GROUPS = ["transport_mode", "hotel_type", "attraction_category", "food_category",
          "group_name", "group_tag", "role", "trip_length",
          "meta_custom", "meta_mini", "meta_small", "meta_sub", "meta_mid", "meta_big",
          "search_category", "route_search_category", "detail_category", "detail_ranking",
          "detail_label", "rating_word",
          "train_type", "seat_class", "airline", "aircraft", "aircraft_size", "fare_class",
          "weather", "wind", "geocode_level", "route_mode", "road_type", "traffic",
          "judge_rating", "intracity_mode"]


# ---- repair of damaged text (same method as repair_names.py) -------------------------------
def single_byte_codecs():
    names = set(encodings.aliases.aliases.values()) | {"kz1048", "ptcp154", "cp737", "cp869", "cp1125", "koi8_t", "mac_latin2", "mac_greek", "mac_turkish", "mac_iceland", "cp720", "cp856", "cp858"}
    out = []
    for n in sorted(names):
        if n in SKIP or n.startswith(("utf", "base64", "bz2", "hex", "quopri", "uu", "zlib")):
            continue
        try:
            info = codecs.lookup(n)
            if len("é".encode(n, errors="replace")) == 1 and len(bytes(range(0x80, 0x100)).decode(n, errors="replace")) == 128:
                out.append(info.name)
        except Exception:
            pass
    return sorted(set(out))


CODECS = single_byte_codecs()


def exact(text):
    """Every distinct valid Chinese reading of a damaged text."""
    results = set()
    for c in CODECS:
        out = bytearray()
        for ch in text:
            try:
                out += ch.encode(c)
            except UnicodeEncodeError:
                if 0x80 <= ord(ch) <= 0x9F:
                    out.append(ord(ch))
                else:
                    out = None
                    break
        if out is None:
            continue
        try:
            d = bytes(out).decode("utf-8")
        except UnicodeDecodeError:
            continue
        if d != text and HAN.search(d) and not ODD_LETTER.search(d):
            results.add(d)
    return results


# ---- collecting ----------------------------------------------------------------------------
counts = defaultdict(Counter)   # group -> value -> occurrences


def add(group, value, n=1):
    value = value.strip()
    if value:
        counts[group][value] += n


def load(name):
    with open(CACHE + name, encoding="utf-8") as f:
        return json.load(f)


# Task dataset
with open("../GroupTravelBench/datas/test.jsonl", encoding="utf-8") as f:
    for line in f:
        task = json.loads(line)
        meta = task["metadata"]
        add("trip_length", meta["date"])
        add("group_name", meta["group_name"])
        for tag in meta["group_tags"]:
            add("group_tag", tag)
        for child in meta["child_members"]:
            add("role", child["role"])
        for user in task["user_preferences"].values():
            add("role", user["role"])
            glob = user["preference"]["global_constraints"]
            for values in glob.get("transport", {}).values():
                for v in values:
                    add("transport_mode", v)
            for values in glob.get("hotel_preference", {}).values():
                for v in values:
                    add("hotel_type", v)
            for city in user["preference"]["city_specific_preferences"].values():
                for values in city.get("attractions", {}).get("category_pref", {}).values():
                    for v in values:
                        add("attraction_category", v)
                for values in city.get("food", {}).values():
                    for v in values:
                        add("food_category", v)

# Place metadata
with open("poi2category/all_poi_by_city.json", encoding="utf-8") as f:
    for places in json.load(f).values():
        for p in places:
            for field in ("big", "mid", "sub", "small", "mini", "custom"):
                for v in (p.get(field + "_category") or "").split(","):
                    add("meta_" + field, v)

# Recorded place searches
for text in load("search_poi_cache.json").values():
    for m in re.finditer(r"^   类别：([^|\n]*)", text, re.M):
        add("search_category", m.group(1))
for text in load("search_along_route_cache.json").values():
    for m in re.finditer(r"^   (\S+?)\(typecode:", text, re.M):
        add("route_search_category", m.group(1))
for text in load("get_poi_detail_cache.json").values():
    for line in text.split("\n"):
        if line.startswith("  分类: "):
            for part in line[6:].split(" | "):
                if part.startswith("榜单:"):
                    add("detail_ranking", part[3:])
                else:
                    add("detail_category", part)
        elif line.startswith("  标签: "):
            for part in re.split(r"[、,;|]", line[6:]):
                add("detail_label", part)
        elif line.startswith("  评分: "):
            m = re.search(r"（(.+?)）", line)
            if m:
                add("rating_word", m.group(1))

# Recorded trains and flights
for text in load("travel_search_trains_cache.json").values():
    for m in re.finditer(r"^\d+\. \S+?（(.+?)），.*?。（(.*)）$", text, re.M):
        add("train_type", m.group(1))
        for seat in m.group(2).split("／"):
            add("seat_class", re.sub(r"[\d.]+元$", "", seat))
for text in load("travel_search_flights_cache.json").values():
    for m in re.finditer(r"^\d+\. \S+?\((.+?)\), .*?\. (.+?)\((.)\), ¥\d+起\((?:[\d.]+折)?(.*?)\)$", text, re.M):
        add("airline", m.group(1))
        add("aircraft", m.group(2))
        add("aircraft_size", m.group(3))
        add("fare_class", m.group(4))

# Recorded weather, geocoding, routes
for text in load("maps_weather_cache.json").values():
    for m in re.finditer(r"天气：(.+?)，气温-?\d+℃，(.+?)[\d<]", text):
        add("weather", m.group(1))
        add("wind", m.group(2))
for text in load("maps_geo_cache.json").values():
    for m in re.finditer(r"级别:(\S+)", text):
        add("geocode_level", m.group(1))
for text in load("compare_routes_cache.json").values():
    for m in re.finditer(r"^\S (\S+?): ", text, re.M):
        add("route_mode", m.group(1))
for text in load("plan_route_cache.json").values():
    m = re.match(r"从 .*（(.+?)）：", text)
    if m:
        add("route_mode", m.group(1))
    for kind, group in (("路况分布", "traffic"), ("道路组成", "road_type")):
        for m in re.finditer(r"^  %s: (.*)$" % kind, text, re.M):
            for part in m.group(1).split(" | "):
                add(group, part.split(":")[0])

# Code: the LLM judge's rating scale (utils/eval_util.py)
for v in ("极差", "较差", "一般", "较好", "优秀"):
    add("judge_rating", v, 0)
# Code: the in-city transport values the agent prompt asks for (agents/multi_prompt.py)
for v in ("公共交通", "骑车", "步行", "自驾", "打车", "地铁"):
    add("intracity_mode", v, 0)

# ---- cleaning: junk values and damaged text ------------------------------------------------
def pick(readings):
    """The one reading to use, or None: the only one, or the only one that exists in clean form."""
    known = readings & all_clean
    if len(readings) == 1:
        return next(iter(readings))
    if len(known) == 1:
        return next(iter(known))
    return None


all_clean = {v for c in counts.values() for v in c if not ODD_LETTER.search(v)}
repair_log, dropped = [], []
cleaned = defaultdict(Counter)
for group, c in counts.items():
    for value, n in c.items():
        fixed, notes = value, []
        # A whole result line stored as the category: keep only the category word.
        cut = re.sub(r"\(?typecode:[\d|]+\)?$", "", re.sub(r"^类别：", "", fixed)).strip()
        if cut != fixed:
            if not cut:
                dropped.append((group, value, n, "a type code with no category word"))
                continue
            notes.append("category line cut down to its category")
            fixed = cut
        if re.match(r"评分[\d.]", fixed):
            dropped.append((group, value, n, "a rating, not a category"))
            continue
        if ODD_LETTER.search(fixed):
            choice = pick(exact(fixed))
            if choice is None:
                # Damaged text followed by a stray clean character from the next line of the record.
                head = re.sub(r"[一-鿿]+$", "", fixed)
                choice = pick(exact(head) & all_clean) if head != fixed else None
                if choice is None:
                    dropped.append((group, value, n, "damaged text that could not be repaired exactly"))
                    continue
                notes.append("stray trailing character dropped")
            notes.append("damaged text repaired")
            fixed = choice
        if notes:
            repair_log.append((group, value, fixed, "; ".join(notes)))
        cleaned[group][fixed] += n

# ---- output --------------------------------------------------------------------------------
terms = defaultdict(dict)
for group, c in cleaned.items():
    for value, n in c.items():
        terms[value][group] = n


def sort_key(item):
    value, groups = item
    first = min(GROUPS.index(g) for g in groups)
    return (first, -sum(groups.values()), value)


with open("translation/keywords.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["zh", "groups", "occurrences"])
    for value, groups in sorted(terms.items(), key=sort_key):
        ordered = sorted(groups, key=GROUPS.index)
        w.writerow([value, ",".join(ordered), ",".join("%s:%d" % (g, groups[g]) for g in ordered)])
with open("translation/work/keyword_repair_log.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["group", "value_in_data", "value_used", "what_was_done"])
    w.writerows(sorted(set(repair_log)))
with open("translation/work/keyword_dropped.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["group", "value_in_data", "occurrences", "reason"])
    w.writerows(sorted(dropped))

print("unique values:", len(terms))
for g in GROUPS:
    print("  %-24s %5d" % (g, len(cleaned[g])))
print("repairs logged:", len(set(repair_log)), "| dropped:", len(dropped))

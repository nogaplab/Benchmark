"""Build the inventory of unique place names that need an English name.

Collects every place name from the recorded tool results, the place metadata
used by the evaluation, and the task dataset, and writes one row per unique
name to translation/place_names.tsv.

Usage (from TravelBookingBench/):
    python translation/build_place_inventory.py [path/to/test.jsonl]
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict

CACHE = "sandbox_cache"
POI_META = "poi2category/all_poi_by_city.json"
DATASET = sys.argv[1] if len(sys.argv) > 1 else "../GroupTravelBench/datas/test.jsonl"
OUT = "translation/place_names.tsv"

HAN = re.compile(r"[\u4e00-\u9fff]")
# One listed place in a search result: "N. <name>" ... "POI ID: <id>"
LISTED = re.compile(r"^\d+\. (.+)\n((?:(?!^\d+\. ).*\n?)*)", re.M)
POI_ID = re.compile(r"POI ID: (\w+)")
DETAIL = re.compile(r"^POI 详情: (.+)\n\s+POI ID: (\w+)", re.M)

sources = defaultdict(Counter)   # name -> {source: count}
ids = defaultdict(set)           # name -> {poi ids}


def add(name, source, poi_id=None):
    name = name.strip()
    if not name:
        return
    sources[name][source] += 1
    if poi_id:
        ids[name].add(poi_id)


for tool in ("search_poi", "search_along_route"):
    cache = json.load(open(f"{CACHE}/{tool}_cache.json", encoding="utf-8"))
    for text in cache.values():
        for name, body in LISTED.findall(text):
            m = POI_ID.search(body)
            add(name, tool, m.group(1) if m else None)
    del cache

cache = json.load(open(f"{CACHE}/get_poi_detail_cache.json", encoding="utf-8"))
for text in cache.values():
    for name, pid in DETAIL.findall(text):
        add(name, "get_poi_detail", pid)
del cache

meta = json.load(open(POI_META, encoding="utf-8"))
for pois in meta.values():
    for poi in pois:
        add(poi.get("name", ""), "poi_metadata", poi.get("poi_id"))
del meta

for line in open(DATASET, encoding="utf-8"):
    task = json.loads(line)
    for user in task["user_preferences"].values():
        for city in user["preference"].get("city_specific_preferences", {}).values():
            att = city.get("attractions", {})
            for field in ("must_visit", "reject_visit"):
                for name in att.get(field, []):
                    add(name, "dataset_" + field)

rows = sorted(sources, key=lambda n: (-sum(sources[n].values()), n))
with open(OUT, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["name", "occurrences", "sources", "poi_ids", "has_chinese"])
    for n in rows:
        w.writerow([n, sum(sources[n].values()), ",".join(sorted(sources[n])),
                    ",".join(sorted(ids[n])), int(bool(HAN.search(n)))])

han = [n for n in rows if HAN.search(n)]
print("unique names:", len(rows), "| containing Chinese:", len(han))
per = Counter()
for n in rows:
    for s in sources[n]:
        per[s] += 1
print("unique names per source:", dict(per))
print("names with no POI ID:", sum(1 for n in rows if not ids[n]))
print("names mapping to more than one POI ID:", sum(1 for n in rows if len(ids[n]) > 1))
ds = [n for n in rows if any(s.startswith("dataset") for s in sources[n])]
print("dataset preference names:", len(ds), "| also found in recorded/metadata names:",
      sum(1 for n in ds if len([s for s in sources[n] if not s.startswith("dataset")]) > 0))
lens = sorted(len(n) for n in han)
print("name length (chars): median", lens[len(lens)//2], "p95", lens[int(len(lens)*.95)], "max", lens[-1],
      "| total Chinese-name chars", sum(lens))
print("short names (<=2 chars):", sum(1 for n in han if len(n) <= 2), [n for n in han if len(n) <= 2][:25])
import random; random.seed(3)
print("random sample:", random.sample(han, 30))

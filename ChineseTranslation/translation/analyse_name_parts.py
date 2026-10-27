"""Find the recurring parts of place names, as input for the hand-made glossary.

Writes to translation/work/:
  known_places_input.tsv  numbered list of well-known places to translate by hand
                          (all names in the task preferences + the most frequent attractions)
  brand_candidates.tsv    name stems shared by many branches (chains and brands)
  suffix_candidates.tsv   most common endings of names (type words such as hotel, museum)
  label_candidates.tsv    most common bracketed labels and label endings (branch, status)

Usage (from TravelBookingBench/):
    python translation/analyse_name_parts.py
"""
import csv
import json
import re
from collections import Counter, defaultdict

TOP_ATTRACTIONS = 1000
ODD = re.compile(r"[\u0080-\u00b6\u00b8-\u024f\u0370-\u052f\u2500-\u25ff]")
HAN = re.compile(r"[\u4e00-\u9fff]")
PAREN = re.compile(r"[(（]([^()（）]*)[)）]")


def garbled(name):
    k = len(ODD.findall(name))
    return k >= 3 and k >= len(name) // 4


rows = list(csv.reader(open("translation/place_names.tsv", encoding="utf-8", newline=""), delimiter="\t"))[1:]
rows = [r for r in rows if HAN.search(r[0]) and not garbled(r[0])]
occ = {r[0]: int(r[1]) for r in rows}

attraction_names = set()
meta = json.load(open("poi2category/all_poi_by_city.json", encoding="utf-8"))
for pois in meta.values():
    for p in pois:
        if p.get("poi_type") == "attractions":
            attraction_names.add(p.get("name", "").strip())
del meta

dataset = [r[0] for r in rows if "dataset" in r[2]]
chosen = set(dataset)
top = [r[0] for r in rows if r[0] in attraction_names and r[0] not in chosen][:TOP_ATTRACTIONS]
known = sorted(dataset, key=lambda n: -occ[n]) + top
with open("translation/work/known_places_input.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    for i, n in enumerate(known, 1):
        w.writerow([i, n])

stems = defaultdict(set)
suffix = Counter()
labels = Counter()
label_end = Counter()
for name in occ:
    stem = PAREN.sub("", name).strip()
    for lab in PAREN.findall(name):
        labels[lab] += 1
        for k in (1, 2, 3, 4):
            if len(lab) > k:
                label_end[lab[-k:]] += 1
    if stem != name:
        stems[stem].add(name)
    for k in (2, 3, 4):
        if len(stem) > k:
            suffix[stem[-k:]] += 1


def dump(path, items):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        for a, b in items:
            w.writerow([a, b])


brands = sorted(((s, len(v)) for s, v in stems.items() if len(v) >= 10), key=lambda x: -x[1])
dump("translation/work/brand_candidates.tsv", brands)
dump("translation/work/suffix_candidates.tsv", suffix.most_common(1500))
dump("translation/work/label_candidates.tsv",
     [("FULL:" + a, b) for a, b in labels.most_common(300)] + [("END:" + a, b) for a, b in label_end.most_common(400)])
print("clean Chinese names:", len(occ))
print("known places:", len(known), "(dataset", len(dataset), "+ top attractions", len(top), ")")
print("brand stems with >=10 branches:", len(brands), "covering", sum(b for _, b in brands), "names")
print("names with a bracketed label:", sum(1 for n in occ if PAREN.search(n)))

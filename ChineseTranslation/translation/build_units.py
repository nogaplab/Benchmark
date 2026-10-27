"""Prepare the names that the glossary does not fully cover for translation by hand.

A name is cut only at its round brackets, which are explicit separators, into
its main part(s) and its bracketed labels. Each distinct main part and each
distinct label is a "unit" and is translated once, so that a business and all
its branches share one English name and the same label always reads the same.
No cutting is done inside a main part or inside a label.

Writes to translation/work/units/:
  units.tsv            every unit: id, kind (main/label), chinese, names_using_it,
                       place_type (food / hotels / attractions / unknown, from the
                       metadata, main parts only), example (one full name)
  batches/NNNN.tsv     the units still to translate, 1,500 per file, sorted so
                       similar text sits together: id, kind, chinese, place_type, example
Units that the glossary already covers completely are translated here and
written to units_from_glossary.tsv instead of a batch.

Usage (from TravelBookingBench/):  python translation/build_units.py
"""
import csv
import json
import os
import re
import shutil
import sys
from collections import Counter, defaultdict

BATCH = 1500
HAN = re.compile(r"[\u4e00-\u9fff]")
BRACKET = re.compile(r"[(（]([^()（）]*)[)）]")
OUT = "translation/work/units/"

sys.argv = [sys.argv[0]]
src = open("translation/translate_names_with_glossary.py", encoding="utf-8").read().split("rows = read(")[0]
exec(src)  # glossary tables, stem_to_english, label_to_english

rows = list(csv.reader(open("translation/names_glossary_pass.tsv", encoding="utf-8", newline=""), delimiter="\t"))[1:]
todo = sorted({r[1] for r in rows if r[3] == "not_translated"})

kinds = defaultdict(set)
for pois in json.load(open("poi2category/all_poi_by_city.json", encoding="utf-8")).values():
    for p in pois:
        kinds[p.get("name", "").strip()].add(p.get("poi_type") or "unknown")

count, example, unit_kind = Counter(), {}, defaultdict(Counter)
for name in todo:
    pos = 0
    parts = []
    for m in BRACKET.finditer(name):
        parts.append(("main", name[pos:m.start()].strip()))
        parts.append(("label", m.group(1).strip()))
        pos = m.end()
    parts.append(("main", name[pos:].strip()))
    for kind, text in parts:
        if not HAN.search(text):
            continue
        key = (kind, text)
        count[key] += 1
        example.setdefault(key, name)
        if kind == "main":
            for k in kinds.get(name, ()):
                unit_kind[key][k] += 1

units, done = [], []
for i, key in enumerate(sorted(count, key=lambda k: (k[0], k[1])), 1):
    kind, text = key
    used = set()
    en = stem_to_english(text, used) if kind == "main" else label_to_english(text, used)
    ptype = unit_kind[key].most_common(1)[0][0] if unit_kind[key] else ""
    row = [f"{'M' if kind == 'main' else 'L'}{i:06d}", kind, text, count[key], ptype, example[key]]
    units.append(row)
    if not HAN.search(en):
        done.append([row[0], kind, text, en])

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT + "batches")
w = lambda path, header, data: csv.writer(open(path, "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n").writerows([header] + data)
w(OUT + "units.tsv", ["id", "kind", "chinese", "names_using_it", "place_type", "example"], units)
w(OUT + "units_from_glossary.tsv", ["id", "kind", "chinese", "english"], done)
done_ids = {d[0] for d in done}
left = [u for u in units if u[0] not in done_ids]
for b in range(0, len(left), BATCH):
    w(OUT + f"batches/{b // BATCH + 1:04d}.tsv", ["id", "kind", "chinese", "place_type", "example"],
      [[u[0], u[1], u[2], u[4], u[5]] for u in left[b:b + BATCH]])
print("names to translate:", len(todo))
print("units:", len(units), dict(Counter(u[1] for u in units)))
print("already covered by the glossary:", len(done), dict(Counter(d[1] for d in done)))
print("left for translation by hand:", len(left), dict(Counter(u[1] for u in left)), "| characters:", sum(len(u[2]) for u in left))
print("batch files:", (len(left) + BATCH - 1) // BATCH)

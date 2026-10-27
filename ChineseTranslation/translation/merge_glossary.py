"""Join the hand-written English names (keyed by row number) with their
Chinese names and write the final glossary files, then run consistency checks.

Inputs  (translation/work/): known_places_input.tsv, known_places_en_*.tsv,
                             brand_candidates.tsv, brands_en.tsv
Outputs (translation/glossary/): known_places.tsv, brands.tsv

Usage (from TravelBookingBench/):
    python translation/merge_glossary.py
"""
import csv
import glob
import re
from collections import defaultdict

W = "translation/work/"
G = "translation/glossary/"
HAN = re.compile(r"[\u4e00-\u9fff]")


def read(path):
    return list(csv.reader(open(path, encoding="utf-8", newline=""), delimiter="\t"))


def numbered(paths):
    out = {}
    for p in paths:
        for row in read(p):
            idx = int(row[0])
            assert idx not in out, f"row number {idx} appears twice"
            out[idx] = row[1].strip()
    return out


def merge(zh_rows, en, out_path):
    missing = [i for i in range(1, len(zh_rows) + 1) if i not in en]
    extra = [i for i in en if i > len(zh_rows)]
    assert not missing and not extra, (missing[:10], extra[:10])
    pairs = [(zh_rows[i - 1], en[i]) for i in range(1, len(zh_rows) + 1)]
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["zh", "en"])
        w.writerows(pairs)
    return pairs


known_zh = [r[1] for r in read(W + "known_places_input.tsv")]
brand_zh = [r[0] for r in read(W + "brand_candidates.tsv")]
known = merge(known_zh, numbered(sorted(glob.glob(W + "known_places_en_*.tsv"))), G + "known_places.tsv")
brands = merge(brand_zh, numbered([W + "brands_en.tsv"]), G + "brands.tsv")
print("known places:", len(known), "| brands:", len(brands))

problems = 0
for label, pairs in (("known", known), ("brand", brands)):
    for zh, en in pairs:
        if not en or HAN.search(en):
            problems += 1
            print("EMPTY/CHINESE LEFT:", label, zh, "->", en)
    by_en = defaultdict(list)
    for zh, en in pairs:
        by_en[en].append(zh)
    clash = {e: z for e, z in by_en.items() if len(z) > 1}
    print(f"{label}: English names shared by more than one Chinese name: {len(clash)}")
    for e, z in list(clash.items()):
        print("   ", e, "<-", z)

kd, bd = dict(known), dict(brands)
both = [(z, kd[z], bd[z]) for z in kd if z in bd and kd[z] != bd[z]]
print("same Chinese name translated differently in the two files:", len(both))
for row in both:
    print("   ", row)

# A known place whose name starts with another known place should start with that place's English.
names = sorted(kd, key=len)
nested = mism = 0
examples = []
for long in names:
    for short in names:
        if len(short) >= len(long):
            break
        if len(short) >= 4 and long.startswith(short):
            nested += 1
            if not kd[long].startswith(kd[short].split(" (")[0]):
                mism += 1
                examples.append((short, kd[short], long, kd[long]))
print(f"nested names checked: {nested} | English does not extend the shorter name: {mism}")
for e in examples:
    print("   ", e)
print("problems:", problems)

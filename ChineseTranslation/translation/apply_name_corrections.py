"""Apply the corrections computed by resolve_sound_alikes.py to the merged translations.

Order of the three scripts (run from TravelBookingBench/):
    python translation/merge_units.py            merges all layers; writes unit_translations.tsv and names_translated.tsv
    python translation/resolve_sound_alikes.py   reads the *_before_sound_alikes copies; writes the two fix files
    python translation/apply_name_corrections.py this script

This script keeps the merged state as work/units/unit_translations_before_sound_alikes.tsv and
names_translated_before_sound_alikes.tsv (taken from the merge output, once per merge), then
applies fix_dropped_city.tsv and fix_sound_alikes.tsv to the units and rebuilds
names_translated.tsv. A correction is applied only if the unit still has the English the
correction was computed from.
"""
import csv
import re
import shutil
import sys
from collections import Counter

U = "translation/work/units/"
HAN = re.compile(r"[一-鿿]")
BR = re.compile(r"[(（]([^()（）]*)[)）]")
rq = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t"))[1:]
wr = lambda p, h, d: csv.writer(open(p, "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n").writerows([h] + d)

if "--from-merge" in sys.argv:   # take a fresh copy of the merge output as the "before" state
    shutil.copy(U + "unit_translations.tsv", U + "unit_translations_before_sound_alikes.tsv")
    shutil.copy("translation/names_translated.tsv", "translation/names_translated_before_sound_alikes.tsv")
    print("saved the merge output as the before-state")
    sys.exit(0)

units = rq(U + "unit_translations_before_sound_alikes.tsv")
en = {r[0]: r[3] for r in units}
applied = Counter()
for fname in ("fix_dropped_city.tsv", "fix_sound_alikes.tsv"):
    for r in rq(U + fname):
        if en.get(r[0]) == r[2]:
            en[r[0]] = r[3]
            applied[fname] += 1
print("corrections applied:", dict(applied))
wr(U + "unit_translations.tsv", ["id", "kind", "chinese", "english", "source"], [[r[0], r[1], r[2], en[r[0]], r[4]] for r in units])

by_key = {(r[1], r[2]): en[r[0]] for r in units}
out, st = [], Counter()
for r in rq("translation/names_glossary_pass.tsv"):
    name, zh, gl, status = r[0], r[1], r[2], r[3]
    if status == "translated":
        out.append([name, zh, gl, "glossary"])
        st["glossary"] += 1
        continue
    if status == "no_chinese":
        out.append([name, zh, zh, "no Chinese"])
        st["no Chinese"] += 1
        continue
    parts, pos, ok = [], 0, True
    pieces = []
    for m in BR.finditer(zh):
        pieces.append(("main", zh[pos:m.start()].strip()))
        pieces.append(("label", m.group(1).strip()))
        pos = m.end()
    pieces.append(("main", zh[pos:].strip()))
    for kind, text in pieces:
        if not text:
            e = ""
        elif not HAN.search(text):
            e = text
        else:
            e = by_key.get((kind, text))
            if e is None:
                ok = False
                break
        if kind == "label":
            parts.append("(" + e + ")")
        elif e:
            parts.append(e)
    full = " ".join(parts)
    if ok and not HAN.search(full):
        out.append([name, zh, full, "by hand"])
        st["by hand"] += 1
    else:
        out.append([name, zh, "", "incomplete"])
        st["incomplete"] += 1
wr("translation/names_translated.tsv", ["name", "chinese", "english", "status"], out)
print("names:", len(out), dict(st))

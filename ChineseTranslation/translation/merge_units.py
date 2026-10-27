"""Merge every layer of unit translations into one English per unit, put the units back
together into full names, and list the names that ended up sharing an English spelling.

Layers, strongest first (a later layer is used only where the earlier ones have nothing):
  1 hand_resolved.tsv            Claude's hand review of skipped units
  2 redo/out/R*.tsv              units redone by the stronger model
  3 split/out/S*.tsv             the 17 batches Haiku finished only in 500-unit files
  4 fix_copied_labels.tsv        Haiku output with a copied branch label removed
  5 out/NNNN.tsv                 the original batch outputs
  6 units_from_glossary.tsv      units the glossary covered completely
Outputs in translation/work/units/:
  unit_translations.tsv   id, kind, chinese, english, source
  unit_untranslated.tsv   units with no English yet, with the latest note
  shared_english_units.tsv  English spellings shared by 2+ different Chinese units
and in translation/:
  names_translated.tsv    name (as in the data), chinese, english, status
Usage (from TravelBookingBench/):  python translation/merge_units.py
"""
import csv, glob, os, re
from collections import Counter, defaultdict

U = "translation/work/units/"
HAN = re.compile(r"[\u4e00-\u9fff]")
BR = re.compile(r"[(（]([^()（）]*)[)）]")
rd = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
# Files written by the translating agents are plain tab-separated text (no quoting), read with rd;
# files written by our own scripts use standard CSV quoting, read with rdq.
rdq = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t"))[1:]
units = {r[0]: r for r in rdq(U + "units.tsv")}
en, src, note = {}, {}, {}


def put(uid, text, source):
    text = re.sub(r"\s+", " ", text).strip()
    if text and not HAN.search(text) and uid not in en:
        en[uid], src[uid] = text, source


for r in rdq(U + "hand_resolved.tsv"):
    put(r[0], r[2], "1 hand review")
for d, s in (("redo", "2 redone by the stronger model"), ("split", "3 Haiku, 500-unit files")):
    for f in sorted(glob.glob(U + d + "/out/*.tsv")):
        for r in rd(f):
            if len(r) > 1:
                put(r[0], r[1], s)
                if not r[1].strip() and len(r) > 2:
                    note[r[0]] = r[2]
for r in rdq(U + "fix_copied_labels.tsv"):
    put(r[0], r[4], "4 Haiku, copied label removed")
before = set(__import__("json").load(open(U + "batches_done_before_haiku_run.json")))
for f in sorted(glob.glob(U + "out/*.tsv")):
    b = os.path.basename(f)[:4]
    for r in rd(f):
        if len(r) > 1:
            put(r[0], r[1], "5 first model" if b in before else "5 Haiku")
            if not r[1].strip() and len(r) > 2:
                note.setdefault(r[0], r[2])
for r in rdq(U + "units_from_glossary.tsv"):
    put(r[0], r[3], "6 glossary")

wr = lambda p, h, d: csv.writer(open(p, "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n").writerows([h] + d)
wr(U + "unit_translations.tsv", ["id", "kind", "chinese", "english", "source"],
   [[u, units[u][1], units[u][2], en[u], src[u]] for u in sorted(en)])
missing = [u for u in units if u not in en]
wr(U + "unit_untranslated.tsv", ["id", "kind", "chinese", "names_using_it", "example", "note"],
   [[u, units[u][1], units[u][2], units[u][3], units[u][5], note.get(u, "")] for u in sorted(missing)])
print("units:", len(units), "| with English:", len(en), "| without:", len(missing))
for k, v in sorted(Counter(src.values()).items()):
    print(f"   {v:7d}  {k}")

by_key = {(units[u][1], units[u][2]): en[u] for u in en}
names = rdq("translation/names_glossary_pass.tsv")
out, st = [], Counter()
for r in names:
    name, zh, gl, status = r[0], r[1], r[2], r[3]
    if status == "translated":
        out.append([name, zh, gl, "glossary"]); st["glossary"] += 1; continue
    if status == "no_chinese":
        out.append([name, zh, zh, "no Chinese"]); st["no Chinese"] += 1; continue
    parts, pos, ok = [], 0, True
    def piece(kind, text):
        global ok
        text = text.strip()
        if not text:
            return ""
        if not HAN.search(text):
            return text
        e = by_key.get((kind, text))
        if e is None:
            ok = False
            return text
        return e
    for m in BR.finditer(zh):
        parts.append(piece("main", zh[pos:m.start()]))
        parts.append("(" + piece("label", m.group(1)) + ")")
        pos = m.end()
    parts.append(piece("main", zh[pos:]))
    full = " ".join(p for p in parts if p)
    if ok and not HAN.search(full):
        out.append([name, zh, full, "by hand"]); st["by hand"] += 1
    else:
        out.append([name, zh, "", "incomplete"]); st["incomplete"] += 1
wr("translation/names_translated.tsv", ["name", "chinese", "english", "status"], out)
print("names:", len(out), dict(st))

groups = defaultdict(set)
for u in en:
    groups[(units[u][1], en[u].lower())].add(units[u][2])
shared = {k: v for k, v in groups.items() if len(v) > 1}
rows = sorted(([k[0], k[1], len(v), " | ".join(sorted(v))] for k, v in shared.items()), key=lambda x: -x[2])
wr(U + "shared_english_units.tsv", ["kind", "english_lowercase", "different_chinese", "chinese"], rows)
print("unit spellings shared by different Chinese:", len(shared), "| units involved:", sum(len(v) for v in shared.values()),
      "| main:", sum(1 for k in shared if k[0] == "main"), "label:", sum(1 for k in shared if k[0] == "label"))
print("sizes:", Counter(min(len(v), 6) for v in shared.values()))
ng = defaultdict(set)
for r in out:
    if r[2] and r[3] != "no Chinese":
        ng[r[2].lower()].add(r[1])
ns = {k: v for k, v in ng.items() if len(v) > 1}
print("full names sharing an English name with a different Chinese name:", len(ns), "| names involved:", sum(len(v) for v in ns.values()))
import random
random.seed(4)
for k in random.sample(sorted(ns), 25):
    print("   ", k, "<-", " | ".join(sorted(ns[k])[:4]))

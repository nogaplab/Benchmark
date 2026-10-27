"""Audit the translated batches for signs of careless work, batch by batch.

For every translated unit it tests:
  glossary   the unit is, or begins with, a well-known place or brand of 4+ characters,
             but the English does not begin with that entry's English
  typeword   the Chinese ends with a common type word but the English does not contain its
             English (the type word was left in pinyin or dropped)
  pinyin_tw  the English contains a type word written by sound (Jiudian, Huoguo, Kaorou ...)
  bracket    the English has a round bracket although the Chinese unit has none
             (the translator used the example column instead of the unit)
  long_word  an English word of 22+ letters (syllables run together without sense)
Writes translation/work/units/audit_flags.tsv and prints the rate per batch.
Usage (from TravelBookingBench/):  python translation/audit_unit_outputs.py
"""
import csv, glob, json, os, re
from collections import Counter, defaultdict

U, G = "translation/work/units/", "translation/glossary/"
rd = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
known = {r[0]: r[1] for r in rd(G + "known_places.tsv")}
brands = {r[0]: r[1] for r in rd(G + "brands.tsv")}
whole = dict(brands); whole.update(known)
by_first = defaultdict(list)
for k in sorted((k for k in whole if len(k) >= 4), key=len, reverse=True):
    by_first[k[0]].append(k)
TYPE = {"酒店": "Hotel", "宾馆": "Hotel", "民宿": "Guesthouse", "客栈": "Inn", "公寓": "Apartment", "火锅": "Hot Pot",
        "烧烤": "Barbecue", "烤肉": "Grilled Meat", "餐厅": "Restaurant", "公园": "Park", "博物馆": "Museum",
        "广场": ("Square", "Plaza"), "停车场": "Parking Lot", "面馆": "Noodle", "景区": "Scenic Area", "寺": ("Temple", "Monastery", "Mosque")}
TW = sorted(TYPE, key=len, reverse=True)
PINYIN_TW = re.compile(r"\b(Jiudian|Binguan|Minsu|Kezhan|Gongyu|Huoguo|Shaokao|Kaorou|Canting|Gongyuan|Bowuguan|Guangchang|Tingchechang|Mianguan|Jingqu|Fandian|Lüguan|Luguan)\b", re.I)
units = {r[0]: r for r in rd(U + "units.tsv")}
before = set(json.load(open(U + "batches_done_before_haiku_run.json")))

flags, per = [], defaultdict(Counter)
for f in sorted(glob.glob(U + "out/*.tsv")):
    b = os.path.basename(f)[:4]
    for r in rd(f):
        en = r[1].strip() if len(r) > 1 else ""
        if not en:
            continue
        zh = units[r[0]][2]
        per[b]["n"] += 1
        hit = []
        for k in by_first.get(zh[0], ()):
            if zh.startswith(k):
                if not en.lower().startswith(whole[k].split(" (")[0].lower()):
                    hit.append("glossary")
                break
        for w in TW:
            if zh.endswith(w):
                want = TYPE[w] if isinstance(TYPE[w], tuple) else (TYPE[w],)
                if not any(x.lower() in en.lower() for x in want):
                    hit.append("typeword")
                break
        if PINYIN_TW.search(en):
            hit.append("pinyin_tw")
        if "(" in en and not re.search(r"[(（]", zh):
            hit.append("bracket")
        if re.search(r"[A-Za-z]{22,}", en):
            hit.append("long_word")
        for h in hit:
            per[b][h] += 1
            flags.append([r[0], b, "first" if b in before else "haiku", h, zh, en])
w = csv.writer(open(U + "audit_flags.tsv", "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n")
w.writerow(["id", "batch", "model", "flag", "chinese", "english"]); w.writerows(flags)
KS = ["glossary", "typeword", "pinyin_tw", "bracket", "long_word"]
for m in ("first", "haiku"):
    bs = [b for b in per if (b in before) == (m == "first")]
    n = sum(per[b]["n"] for b in bs)
    print(m, "batches", len(bs), "units", n, {k: f"{sum(per[b][k] for b in bs)} ({sum(per[b][k] for b in bs)/n:.2%})" for k in KS})
tot = {b: sum(per[b][k] for k in KS) / per[b]["n"] for b in per}
print("worst batches (share of units flagged):")
for b, v in sorted(tot.items(), key=lambda x: -x[1])[:25]:
    print(f"  {b} {'first' if b in before else 'haiku'} {v:.1%}", {k: per[b][k] for k in KS if per[b][k]})
import statistics
for m in ("first", "haiku"):
    vs = [v for b, v in tot.items() if (b in before) == (m == "first")]
    print(m, "median", f"{statistics.median(vs):.2%}", "| batches above 5%:", sum(v > 0.05 for v in vs))

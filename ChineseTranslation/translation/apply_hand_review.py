"""Apply the hand review of skipped units (done by Claude in the main session).

Inputs, all in translation/work/units/review/ (written by hand, one decision per line,
fields separated by "|"):
  fandian_hand.txt    H|id|name  -> "<name> Hotel"      (place records say lodging)
                      R|id|name  -> "<name> Restaurant" (place records say eating place)
                      =|id|english  full English written out
                      S|id|reason   still stuck
  doubt_hand_*.txt    T|id|english            translated with confidence
                      I|id|english|what       translated after an obvious repair of the text
                      F|id|name               a 饭店 name: Hotel or Restaurant is taken from the place records
                      P|id|                   really a sound-alike skip: goes back to the retranslation pool
Outputs in translation/work/units/:
  hand_resolved.tsv   id, chinese, english, how, repair_note
  still_stuck.tsv     the skipped units with a real doubt that are still unresolved, with a group label
Usage (from TravelBookingBench/):  python translation/apply_hand_review.py
"""
import csv, glob, json, re
from collections import Counter, defaultdict

U = "translation/work/units/"
HAN = re.compile(r"[\u4e00-\u9fff]")
rd = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
skipped = {r[0]: r for r in rd(U + "skipped_units.tsv")}

lines = []
for f in [U + "review/fandian_hand.txt"] + sorted(glob.glob(U + "review/doubt_hand_*.txt")):
    for line in open(f, encoding="utf-8"):
        if line.strip():
            lines.append(line.rstrip("\n").split("|"))

# Hotel or restaurant for the F lines, from the place records (same test as for fandian_hand.txt).
need = {p[1] for p in lines if p[0] == "F"}
kind = {}
if need:
    BR = re.compile(r"[(（]([^()（）]*)[)）]")
    want = {skipped[i][5]: i for i in need}
    inv = {r[0]: r[3].split(",") for r in rd("translation/place_names.tsv")}
    pois = defaultdict(set)
    for r in rd("translation/names_glossary_pass.tsv"):
        stem = BR.sub("\x00", r[1]).split("\x00")
        for part in stem:
            if part.strip() in want:
                pois[want[part.strip()]].update(inv.get(r[0], []))
    info = defaultdict(list)
    for ps in json.load(open("poi2category/all_poi_by_city.json", encoding="utf-8")).values():
        for p in ps:
            info[p["poi_id"]].append((p.get("poi_type") or "", p.get("brief_info") or ""))
    text = None
    for i in need:
        l = f = 0
        for pid in pois[i]:
            for pt, bi in info.get(pid, []):
                if pt == "hotels" or re.search(r"typecode:10|最低¥", bi):
                    l += 1
                elif pt == "food" or re.search(r"typecode:05|推荐:", bi):
                    f += 1
        if l == f:
            if text is None:
                text = "\n".join("\n".join(json.load(open(f"sandbox_cache/{t}_cache.json", encoding="utf-8")).values())
                                 for t in ("search_poi", "get_poi_detail", "search_along_route"))
            for m in list(re.finditer(re.escape(skipped[i][5]), text))[:6]:
                seg = text[m.end():m.end() + 260].split("POI ID")[0]
                if re.search(r"typecode:10|最低¥", seg):
                    l += 1
                elif re.search(r"typecode:05|类别：|推荐:|均价¥", seg):
                    f += 1
        kind[i] = "H" if l > f else "R" if f > l else "?"

resolved, pool, stuck_reason = {}, set(), {}
for p in lines:
    code, uid = p[0], p[1]
    assert uid in skipped, uid
    assert uid not in resolved and uid not in pool, uid
    if code == "H":
        resolved[uid] = (p[2] + " Hotel", "fandian: lodging in the place records", "")
    elif code == "R":
        resolved[uid] = (p[2] + " Restaurant", "fandian: eating place in the place records", "")
    elif code == "F":
        if kind[uid] == "?":
            stuck_reason[uid] = "cannot tell hotel from restaurant: the place records do not say"
        else:
            resolved[uid] = (p[2] + (" Hotel" if kind[uid] == "H" else " Restaurant"),
                             "fandian: " + ("lodging" if kind[uid] == "H" else "eating place") + " in the place records", "")
    elif code in ("=", "T"):
        resolved[uid] = (p[2], "by hand", "")
    elif code == "I":
        resolved[uid] = (p[2], "by hand, after repairing the text", p[3])
    elif code == "S":
        stuck_reason[uid] = p[2]
    elif code == "P":
        pool.add(uid)
bad = [u for u, v in resolved.items() if HAN.search(v[0])]
assert not bad, bad

w = csv.writer(open(U + "hand_resolved.tsv", "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n")
w.writerow(["id", "chinese", "english", "how", "repair_note"])
for u, v in sorted(resolved.items()):
    w.writerow([u, skipped[u][5], v[0], v[1], v[2]])


def group(r, note):
    l = note.lower()
    if len(r[5]) <= 1 or re.search(r"fragment|single[- ]character|single character", l):
        return "1 fragment left by a bracket inside a name"
    if re.search(r"damag|cut off|truncat|garbl|scrambl|typo|unclosed|bracket", l):
        return "2 damaged or cut-off text"
    if re.search(r"hotel or restaurant|fandian|饭店", l):
        return "3 hotel or restaurant"
    if re.search(r"rare|not recogni|unrecogni|unknown|not known|cannot confirm|no settled|japanese|korean", l):
        return "4 rare character"
    if re.search(r"read|pronounc|pronunc|polyphon", l):
        return "5 common character with two readings"
    if re.search(r"split|divide|where the|whether|or a |either|ambiguous", l):
        return "6 two possible ways to split or understand the name"
    return "7 unclear meaning, or may have an established English name"


rows = []
for u, r in skipped.items():
    if r[3] in ("A_not_attempted", "B_sound_alike") or u in resolved or u in pool:
        continue
    note = stuck_reason.get(u, r[9])
    rows.append([u, group(r, note), r[4], r[5], r[6], r[8], note])
rows.sort(key=lambda x: (x[1], x[3]))
w = csv.writer(open(U + "still_stuck.tsv", "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n")
w.writerow(["id", "group", "kind", "chinese", "names_using_it", "example", "why"])
w.writerows(rows)

real = [r for r in skipped.values() if r[3] not in ("A_not_attempted", "B_sound_alike")]
print("skipped with a real doubt:", len(real), dict(sorted(Counter(r[3] for r in real).items())))
print("resolved by hand:", len(resolved), dict(Counter(v[1] for v in resolved.values())))
print("moved to the retranslation pool (were sound-alike skips):", len(pool))
print("still stuck:", len(rows))
for k, v in sorted(Counter(r[1] for r in rows).items()):
    print(f"   {v:4d}  {k}")
print("F lines:", {skipped[i][5]: kind[i] for i in need})

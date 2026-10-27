"""Repair damaged text in the place metadata (poi2category/all_poi_by_city.json).

Same damage and same exact method as translation/repair_names.py: Chinese text
that was read with the wrong character set is turned back into its original
bytes and read as Chinese again.

In the metadata, a damaged field is often a mix: some stretches are damaged
and some are clean Chinese (for example a damaged address followed by a clean
rating). So each text field is cut into stretches at every clean Chinese or
full-width character, and each stretch is repaired on its own.

  name          taken from translation/glossary/repaired_names.tsv, so the
                metadata gets exactly the same repaired name as everything else
  other fields  each damaged stretch is decoded with the character set that
                repaired the record's name, or, failing that, with any
                character set that gives a single valid result. A stretch
                that cannot be decoded exactly is left as it is and counted.

The file is rewritten in place. Every change is logged to
translation/work/metadata_repair_log.tsv.

Usage (from TravelBookingBench/):  python translation/repair_metadata.py
"""
import csv
import json
import re
from collections import Counter

src = open("translation/repair_names.py", encoding="utf-8").read().split("rows = list(csv.reader")[0]
exec(src)  # CODECS, to_bytes, HAN, ODD_LETTER

PATH = "poi2category/all_poi_by_city.json"
TEXT_FIELDS = ("big_category", "mid_category", "sub_category", "small_category", "mini_category",
               "custom_category", "brief_info", "detail")
# A stretch ends at any clean Chinese character, CJK punctuation, full-width form or line break.
STRETCH = re.compile(r"[^\u4e00-\u9fff\u3000-\u303f\uff00-\uffef\n]+")

rep = list(csv.reader(open("translation/glossary/repaired_names.tsv", encoding="utf-8", newline=""), delimiter="\t"))[1:]
name_fix = {r[0]: r[1] for r in rep}
name_codec = {r[0]: r[3] for r in rep}
stats = Counter()


def decode(text, codec):
    b, _ = to_bytes(text, codec, lenient=False)
    if b is None:
        return None
    try:
        d = b.decode("utf-8")
    except UnicodeDecodeError:
        return None
    return d if d != text and HAN.search(d) and not ODD_LETTER.search(d) else None


# Pieces that decode to two different valid results and were settled by hand.
# жё©жіү is 温泉 ("hot spring"): it is the category of the two records named
# 安宁温泉 and 温泉山谷, whose names were settled by hand the same way.
BY_HAND = {"жё©жіү": "温泉"}


def fix_piece(piece, codec):
    if piece in BY_HAND:
        return BY_HAND[piece]
    if len(ODD_LETTER.findall(piece)) < 2:
        return piece
    if codec:
        d = decode(piece, codec)
        if d:
            return d
    results = {d for d in (decode(piece, c) for c in CODECS) if d}
    if len(results) == 1:
        return results.pop()
    return None


def fix_stretch(m, codec):
    piece = m.group(0)
    if len(ODD_LETTER.findall(piece)) < 2:
        return piece
    whole = fix_piece(piece, codec)
    if whole is not None:
        stats["stretches repaired"] += 1
        return whole
    # Mixed stretch: repair it token by token, keeping the separators.
    out, failed = [], False
    for tok in re.split(r"(\s+|\|)", piece):
        fixed = fix_piece(tok, codec)
        if fixed is None:
            failed = True
            out.append(tok)
        else:
            out.append(fixed)
    stats["stretches left damaged (bytes lost)" if failed else "stretches repaired"] += 1
    return "".join(out)


meta = json.load(open(PATH, encoding="utf-8"))
before_count = sum(len(v) for v in meta.values())
log = []
for city, pois in meta.items():
    for poi in pois:
        changed = False
        name = poi.get("name", "")
        codec = name_codec.get(name, "")
        if name in name_fix:
            log.append([poi.get("poi_id"), city, "name", name, name_fix[name]])
            poi["name"] = name_fix[name]
            stats["names repaired"] += 1
            changed = True
        for field in TEXT_FIELDS:
            val = poi.get(field)
            if not isinstance(val, str) or len(ODD_LETTER.findall(val)) < 2:
                continue
            # The description repeats the name; give it the same repaired name
            # (this also covers names that lost bytes and were repaired by ID or by hand).
            start = val.replace(name, name_fix[name]) if name in name_fix else val
            new = STRETCH.sub(lambda m: fix_stretch(m, codec), start)
            if new != val:
                log.append([poi.get("poi_id"), city, field, val, new])
                poi[field] = new
                stats[f"field repaired: {field}"] += 1
                changed = True
        stats["records changed"] += changed

assert sum(len(v) for v in meta.values()) == before_count
with open(PATH, "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)
with open("translation/work/metadata_repair_log.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["poi_id", "city", "field", "before", "after"])
    w.writerows([[str(c).replace("\n", "\n") for c in row] for row in log])

print("records:", before_count)
for k, v in sorted(stats.items()):
    print(f"  {k}: {v}")
left = Counter()
examples = []
for pois in meta.values():
    for poi in pois:
        for field in ("name",) + TEXT_FIELDS:
            val = poi.get(field)
            if isinstance(val, str) and len(ODD_LETTER.findall(val)) >= 2:
                left[field] += 1
                if len(examples) < 12:
                    examples.append((field, val[:90].replace("\n", " / ")))
print("fields still containing 2+ foreign letters after repair:", dict(left))
for e in examples:
    print("   ", e)

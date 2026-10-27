"""Repair place names whose text encoding was damaged in the original data.

A damaged name is Chinese text (stored as UTF-8 bytes) that was at some point
read using the wrong single-byte character set, which turns every Chinese
character into two or three unrelated letters. If no bytes were lost, the
damage is exactly reversible: turn the letters back into bytes using the same
character set and read the bytes as UTF-8.

Method, per name:
  1. exact      try every candidate character set; accept when the result is
                valid UTF-8 containing Chinese (all candidates must agree).
  2. by_id      if some bytes were lost, decode what is left (lost characters
                become a wildcard) and accept a clean name carried by the same
                place ID that fits the pattern.
  3. by_pattern otherwise accept the pattern's match among all clean names in
                the inventory, only if exactly one name fits.
  4. by_hand    the few names left over were repaired by hand; they are read
                from translation/glossary/repaired_names_by_hand.tsv.
  Names that only contain legitimate foreign letters (Thai, accented Latin)
  are not damaged and are left out of the output.

Output: translation/glossary/repaired_names.tsv
Usage (from TravelBookingBench/):  python translation/repair_names.py
"""
import codecs
import csv
import encodings.aliases
import re
from collections import Counter, defaultdict

HAN = re.compile(r"[\u4e00-\u9fff]")
# Letters from scripts that do not belong in a Chinese place name, plus box-drawing characters.
ODD_LETTER = re.compile(r"[\u0080-\u00b6\u00b8-\u02ff\u0370-\u052f\u2500-\u259f\u0590-\u06ff\u0e00-\u0e7f]")
SKIP = {"utf_8", "utf_16", "utf_32", "utf_7", "ascii", "idna", "punycode", "raw_unicode_escape",
        "unicode_escape", "undefined", "mbcs", "oem", "charmap", "palmos", "rot_13"}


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


def to_bytes(text, codec, lenient):
    """Letters back to bytes. Characters U+0080-U+009F stand for the byte of the same value."""
    out = bytearray()
    lost = 0
    for ch in text:
        try:
            out += ch.encode(codec)
        except UnicodeEncodeError:
            if 0x80 <= ord(ch) <= 0x9F:
                out.append(ord(ch))
            elif lenient:
                out.append(0xFF)  # never valid in UTF-8: becomes a wildcard
                lost += 1
            else:
                return None, 0
    return bytes(out), lost


def exact(text):
    results = defaultdict(list)
    for c in CODECS:
        b, _ = to_bytes(text, c, lenient=False)
        if b is None:
            continue
        try:
            d = b.decode("utf-8")
        except UnicodeDecodeError:
            continue
        if d != text and HAN.search(d) and not ODD_LETTER.search(d):
            results[d].append(c)
    return results


def patterns(text):
    """Lenient decodes: (regex, number of wildcards, codec), best first."""
    out = []
    for c in CODECS:
        b, _ = to_bytes(text, c, lenient=True)
        d = b.decode("utf-8", errors="replace")
        han = len(HAN.findall(d))
        bad = d.count("\ufffd")
        if han >= 2 and han > bad and not ODD_LETTER.search(d):
            rx = "".join(".{0,2}" if ch == "\ufffd" else re.escape(ch) for ch in d)
            rx = re.sub(r"(\.\{0,2\})+", lambda m: ".{0,%d}" % (2 * m.group(0).count("{")), rx)
            out.append((bad, -han, rx, c, d))
    out.sort()
    seen, uniq = set(), []
    for bad, _, rx, c, d in out:
        if rx not in seen:
            seen.add(rx)
            uniq.append((rx, bad, c, d))
    return uniq[:6]


rows = list(csv.reader(open("translation/place_names.tsv", encoding="utf-8", newline=""), delimiter="\t"))[1:]
damaged = [r for r in rows if len(ODD_LETTER.findall(r[0])) >= 2]
clean = [r for r in rows if not ODD_LETTER.search(r[0]) and HAN.search(r[0])]
clean_set = {r[0] for r in clean}
names_by_id = defaultdict(set)
for r in clean:
    for pid in r[3].split(","):
        names_by_id[pid].add(r[0])
by_len = defaultdict(list)
for n in clean_set:
    by_len[len(n)].append(n)

by_hand = {r[0]: r[1] for r in list(csv.reader(open("translation/glossary/repaired_names_by_hand.tsv", encoding="utf-8", newline=""), delimiter="	"))[1:]}

out_rows, stats = [], Counter()
not_damaged = []
agree = disagree = 0
for r in damaged:
    name, pids = r[0], r[3].split(",")
    if name in by_hand:
        out_rows.append([name, by_hand[name], "by_hand", "", r[1], r[3]])
        stats["by_hand"] += 1
        continue
    id_names = set().union(*(names_by_id.get(p, set()) for p in pids))
    res = exact(name)
    if len(res) == 1:
        fixed, cs = next(iter(res.items()))
        if id_names:
            if fixed in id_names:
                agree += 1
            else:
                disagree += 1
        out_rows.append([name, fixed, "exact", cs[0], r[1], r[3]])
        stats["exact"] += 1
        continue
    if len(res) > 1:
        hit = [d for d in res if d in id_names] or [d for d in res if d in clean_set]
        if len(hit) == 1:
            out_rows.append([name, hit[0], "exact", res[hit[0]][0], r[1], r[3]])
            stats["exact"] += 1
            continue
    done = False
    pats = patterns(name)
    for rx, bad, c, d in pats:
        cre = re.compile(rx)
        hit = [n for n in id_names if cre.fullmatch(n)]
        if len(hit) == 1:
            out_rows.append([name, hit[0], "by_id", c, r[1], r[3]])
            stats["by_id"] += 1
            done = True
            break
    if not done:
        for rx, bad, c, d in pats:
            cre = re.compile(rx)
            lo, hi = len(d) - 2 * bad, len(d) + 2 * bad
            hit = [n for L in range(max(1, lo), hi + 1) for n in by_len.get(L, ()) if cre.fullmatch(n)]
            if len(hit) == 1:
                out_rows.append([name, hit[0], "by_pattern", c, r[1], r[3]])
                stats["by_pattern"] += 1
                done = True
                break
    if not done:
        stats["not_damaged"] += 1
        not_damaged.append(name)

with open("translation/glossary/repaired_names.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["damaged", "repaired", "method", "character_set", "occurrences", "poi_ids"])
    w.writerows(out_rows)
print("candidate character sets tried:", len(CODECS))
print("names examined (2+ foreign letters):", len(damaged))
print(dict(stats))
print("exact repairs that could be checked against the same place ID's clean name: agree", agree, "| differ", disagree)
print("judged not damaged (legitimate foreign letters):", not_damaged)
only_damaged = set()
clean_ids = set(names_by_id)
for r in out_rows:
    only_damaged.update(p for p in r[5].split(",") if p not in clean_ids)
print("place IDs that had only a damaged name and now have a repaired one:", len(only_damaged))

"""Resolve names that share an English spelling, by the user's doubled-letter rule.

Step A (mechanical repair found while reading the collisions): one Haiku batch dropped the
city at the start of a name (昆明锦江大酒店 -> "Jinjiang Grand Hotel"). For Haiku batch units
that begin with 昆明, 厦门, 杭州 or 贵阳 and whose English lacks the city, the city is put
back in front. -> work/units/fix_dropped_city.tsv

Step B. Work on units (a main part or a bracketed label), so that a business keeps one
spelling across all its branches. For every group of full names that share an English name,
the units that differ between the names are compared:
  * "core" of a unit = its Chinese with punctuation, a city-level 市, traditional forms of
    common characters, and the type words at its end removed (酒店, 宾馆, 寺, 庙, 公园 ...).
    Units with the same core differ only in words of the same meaning: allowed, untouched.
  * the "name word" = the first English word of the unit that is not ordinary English
    vocabulary (the glossary's type words and a list of common words). If there is none,
    the name is generic ("Central Park", "Catholic Church"): allowed, untouched.
  * if one core contains another (飞来峰 / 飞来峰顶), a word was probably lost in translation:
    not respelled, listed in work/units/sound_alike_needs_hand.tsv.
  * everything else is a sound-alike. For each name word, all the cores that produce it are
    ranked by how many names in the data use them. The first keeps the normal spelling; the
    k-th gets the k-th respelling, made by doubling vowels of the name word (first vowel,
    then the second, ... then two at once). The same core gets the same respelling in
    every unit of the whole list that has that core and that name word.
Outputs:
  glossary/sound_alikes.tsv            every core, its spelling, and whether it was respelled
  work/units/fix_sound_alikes.tsv      id, chinese, english_before, english_after
  work/units/sound_alike_needs_hand.tsv
Usage (from TravelBookingBench/), after merge_units.py; then run merge_units.py again:
    python translation/resolve_sound_alikes.py
"""
import csv
import itertools
import re
from collections import Counter, defaultdict

U, G = "translation/work/units/", "translation/glossary/"
rq = lambda p: list(csv.reader(open(p, encoding="utf-8-sig", newline=""), delimiter="\t"))[1:]
wr = lambda p, h, d: csv.writer(open(p, "w", encoding="utf-8", newline=""), delimiter="\t", lineterminator="\n").writerows([h] + d)
BR = re.compile(r"[(（]([^()（）]*)[)）]")

ut = rq(U + "unit_translations_before_sound_alikes.tsv")   # id, kind, chinese, english, source
uses = {r[0]: int(r[3]) for r in rq(U + "units.tsv")}

# ---- Step A
CITY = {"昆明": "Kunming", "厦门": "Xiamen", "杭州": "Hangzhou", "贵阳": "Guiyang"}
cityfix = []
for r in ut:
    if r[1] == "main" and r[4].startswith(("5 Haiku", "4 Haiku")):
        for z, e in CITY.items():
            if r[2].startswith(z) and len(r[2]) > len(z) + 1 and e.lower() not in r[3].lower():
                cityfix.append([r[0], r[2], r[3], e + " " + r[3]])
                r[3] = e + " " + r[3]
wr(U + "fix_dropped_city.tsv", ["id", "chinese", "english_before", "english_after"], cityfix)
print("city put back at the start:", len(cityfix))

# ---- Step B
TRAD = dict(zip("東靈號紀鄉聖寳寶峯迴嬢莊漄樂雲門風龍鳳華國園義興豐廣萬長發業會記館飯麵麺雞魚馬湯燒鍋樓閣灣島來寧緣處廟觀齋軒鮮無與為",
                "东灵号纪乡圣宝宝峰回娘庄涯乐云门风龙凤华国园义兴丰广万长发业会记馆饭面面鸡鱼马汤烧锅楼阁湾岛来宁缘处庙观斋轩鲜无与为"))
type_zh = [r[0] for r in rq(G + "type_words.tsv")] + [r[1] for r in rq(G + "labels.tsv") if r[0] in ("end", "place", "full")]
type_zh += list("寺庙堂殿亭阁园苑祠馆楼店山湖塘池城村路街巷桥站宫塔岛湾河江峰洞泉")
type_zh += ["祠堂", "宗祠", "公祠", "旧居", "故居", "一条街", "先生", "旅游", "风景名胜区", "食馆", "食府", "酒家", "饭馆", "餐馆",
            "游园", "乐园", "泳场", "寺庙", "禅院", "禅寺", "古庙", "古寺", "招待所", "美宿", "客栈", "旅店"]
TYPE = sorted(set(w for w in type_zh if w), key=len, reverse=True)
PUNCT = re.compile(r"[\s·•・.\-—_,，。|丨｜()（）【】\[\]'\"“”:：]+")
WORD = re.compile(r"[A-Za-zü']+")
vocab = set()
for r in rq(G + "type_words.tsv"):
    vocab.update(w.lower() for w in WORD.findall(r[1]))
for r in rq(G + "labels.tsv"):
    vocab.update(w.lower() for w in WORD.findall(r[2]))
vocab.update("""the of and in at by for to a an old new small big great grand little central center centre east west south north middle upper lower
first second third no main temple hall pavilion garden mountain lake pond pool city village road street alley bridge station palace pagoda tower island bay
river peak cave spring family ancestral clan shrine park square plaza hotel inn restaurant cuisine food snack snacks kitchen house home shop store market mall
church catholic christian mosque monastery nunnery buddhist taoist zen ancient scenic area tourist resort museum memorial monument former residence site ruins
youth people's peoples love lotus peony cherry blossom golden beach ice snow world dinosaur triangle charcoal beef bone hot pot noodle noodles halal chinese
western seaside waterfall wetland forest national cultural culture sports amusement water sea ocean international business holiday boutique apartment guesthouse
hostel lodge villa courtyard farmhouse private barbecue grilled fish chicken lamb mutton rice dumplings buffet seafood sichuan hunan xinjiang chongqing shanxi
railway bus metro airport wharf port gate entrance exit branch flagship parking lot surface underground ticket office visitor service god wealth emperor jade
confucius mazu guanyin guandi martyrs' martyrs cemetery revolutionary lovers' rooftop sunshine happy fortune""".split())


TYPESET = set(TYPE)
MAXLEN = max(map(len, TYPE))


def core(zh, soft=False):
    """soft=True removes only type words of two or more characters (used to test whether one
    name contains another); the default also removes single-character ones (寺, 庙, 园 ...)."""
    s = PUNCT.sub("", "".join(TRAD.get(c, c) for c in zh)).replace("市", "")
    changed = True
    while changed:
        changed = False
        for n in range(min(MAXLEN, len(s) - 1), 1 if soft else 0, -1):
            if s[-n:] in TYPESET:
                s, changed = s[:-n], True
                break
    return s


# A name word must be readable as pinyin, so that an ordinary English word is never respelled.
_INIT = "zh|ch|sh|b|p|m|f|d|t|n|l|g|k|h|j|q|x|r|z|c|s|y|w|"
_FIN = "iang|iong|uang|ueng|ang|eng|ong|iao|ian|ing|uai|uan|üan|ai|ei|ao|ou|an|en|er|ia|ie|iu|in|ua|uo|ui|un|ue|üe|ün|ve|a|o|e|i|u|ü"
_SYL = re.compile(r"(?:(?:%s)(?:%s))+" % (_INIT, _FIN))


def is_pinyin(w):
    w = w.lower().replace("'", "")
    return len(w) > 1 and _SYL.fullmatch(w) is not None


def name_words(en):
    return [w for w in WORD.findall(en) if w.lower() not in vocab and is_pinyin(w)]


def parts(n):
    out, pos = [], 0
    for m in BR.finditer(n):
        out.append(("main", n[pos:m.start()].strip()))
        out.append(("label", m.group(1).strip()))
        pos = m.end()
    out.append(("main", n[pos:].strip()))
    return [p for p in out if p[1]]


unit = {(r[1], r[2]): r for r in ut}
names = [r for r in rq("translation/names_translated_before_sound_alikes.tsv") if r[2] and r[3] != "no Chinese"]
groups = defaultdict(set)
for r in names:
    groups[r[2].lower()].add(r[1])

collide = set()   # sets of units that must not share a spelling
odd = 0
for e, zs in groups.items():
    if len(zs) < 2:
        continue
    ps = [parts(z) for z in zs]
    if len({len(p) for p in ps}) != 1:
        odd += 1
        continue
    for k in range(len(ps[0])):
        ks = {p[k] for p in ps}
        if len(ks) > 1 and any(x in unit for x in ks):
            collide.add(frozenset(ks))

registry = defaultdict(Counter)   # name word (lower case) -> core -> names using it
need_hand, generic, same = [], 0, 0
for ks in collide:
    # A member that is not a unit is a name the glossary translated whole: it keeps its spelling.
    fixed = {k for k in ks if k not in unit}
    ens = {unit[k][3].lower() for k in ks if k in unit}
    cores = defaultdict(list)
    for k in ks:
        cores[core(k[1])].append(k)
    if len(cores) == 1:
        same += 1
        continue
    if len(ens) != 1:
        continue   # these units differ in English; the collision comes from another part
    en = unit[next(k for k in ks if k in unit)][3]
    nw = name_words(en)
    if not nw:
        generic += 1
        continue
    cs = sorted(cores)
    soft = sorted({core(k[1], soft=True) for k in ks})
    if len(soft) > 1 and any(a != b and (a in b) for a in soft for b in soft):
        need_hand.append([en, " | ".join(k[1] for k in sorted(ks))])
        continue
    # Which English word carries the difference: the cores' common beginning tells how far in.
    pre = 0
    while all(len(c) > pre for c in cs) and len({c[pre] for c in cs}) == 1:
        pre += 1
    word = nw[min(int(pre / max(map(len, cs)) * len(nw)), len(nw) - 1)].lower()
    for c, kk in cores.items():
        registry[word][c] += 10 ** 9 if any(k in fixed for k in kk) else 0

# Rank the cores of each name word by how many names use them in the whole list;
# a core that is a glossary place or brand always keeps the normal spelling.
gloss_cores = {core(r[0]) for f in ("known_places.tsv", "brands.tsv") for r in rq(G + f)}
core_of = {}
for r in ut:
    c = core(r[2])
    core_of[r[0]] = c
    # Popularity of a core: every unit whose own core contains it and whose English has the
    # name word counts (so 华山医院店 counts for 华山), not only units with exactly that core.
    for w in {x.lower() for x in name_words(r[3])}:
        if w in registry:
            for rc in registry[w]:
                if rc in c:
                    registry[w][rc] += uses.get(r[0], 1)
for w in registry:
    for rc in registry[w]:
        if len(rc) >= 2 and rc in gloss_cores:
            registry[w][rc] += 10 ** 7

VOW = "aeiouü"


def variants(word):
    letters = [i for i, ch in enumerate(word) if ch.isalpha()]
    pos = [i for i in letters if word[i].lower() in VOW] + [i for i in letters if word[i].lower() not in VOW]
    yield word
    for total in itertools.count(1):
        for combo in itertools.combinations_with_replacement(range(len(pos)), total):
            add = Counter(combo)
            yield "".join(ch * (1 + add[pos.index(i)]) if i in pos else ch for i, ch in enumerate(word))


spelling, sa_rows = {}, []
for word, cs in registry.items():
    order = [c for c, _ in sorted(cs.items(), key=lambda x: (-x[1], x[0]))]
    gen = variants(word)
    for i, c in enumerate(order):
        v = next(gen)
        spelling[(word, c)] = v
        sa_rows.append([c, v[0].upper() + v[1:], "normal spelling" if i == 0 else f"respelled to tell it apart from {order[0]}", cs[c] % 10 ** 7, word])

fixes = []
for r in ut:
    after = r[3]
    for orig in name_words(r[3]):
        v = spelling.get((orig.lower(), core_of[r[0]]))
        if v and v != orig.lower():
            new = v[0].upper() + v[1:] if orig[0].isupper() else v
            after = re.sub(r"(?<![A-Za-zü'])" + re.escape(orig) + r"(?![A-Za-zü'])", new, after, count=1)
    if after != r[3]:
        fixes.append([r[0], r[2], r[3], after])
wr(U + "fix_sound_alikes.tsv", ["id", "chinese", "english_before", "english_after"], fixes)
wr(U + "sound_alike_needs_hand.tsv", ["english", "chinese_units"], sorted(need_hand))
decided = [["怡致", "Yizhi", "keeps the normal spelling (decided by the user, 2026-10-11)", "", "yizhi"],
           ["宜致", "Yiizhi", "respelled with a doubled letter to tell it apart from 怡致 (decided by the user, 2026-10-11)", "", "yizhi"]]
rows = sorted((r for r in sa_rows if r[0] not in ("怡致", "宜致")), key=lambda x: (x[4], -x[3]))
wr(G + "sound_alikes.tsv", ["zh_part", "en_part", "note", "names_using_it", "normal_spelling"], decided + rows)
print("unit sets compared:", len(collide), "| same meaning:", same, "| generic name:", generic,
      "| left for hand (one contains the other):", len(need_hand), "| name groups of unequal structure:", odd)
print("name words with sound-alikes:", len(registry), "| cores:", sum(len(v) for v in registry.values()),
      "| respelled cores:", sum(len(v) - 1 for v in registry.values()))
print("units changed:", len(fixes))
for w, cs in sorted(registry.items(), key=lambda x: -len(x[1]))[:6]:
    print("  ", w, [(c, spelling[(w, c)]) for c, _ in cs.most_common(8)])
import random
random.seed(8)
for f in random.sample(fixes, min(30, len(fixes))):
    print("   ", f[1], "|", f[2], "=>", f[3])

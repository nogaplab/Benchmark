# How the place-name translation was done

This document records every step taken so far in translating place names from Chinese to English, in the order they were done. It is updated whenever a new step is completed.

Status on 2026-10-11: the name inventory, the hand-made glossary, the repair table for damaged names, and the glossary pass over all names are finished. Partial translation was tried and reverted (step 9), so only the 10,208 names that the glossary covers completely are translated. Damaged text in the place metadata file has been repaired (step 10). Translation of the remaining names by hand is running (step 11). A separate glossary of 1,654 keywords and categories was written on 2026-10-13 (step 12) and has not been applied. **No name has been translated in any data file yet**, and the recorded search results still contain the damaged text. The benchmark data is still entirely in Chinese.

## Who did the translating

All English names in the glossary were written by Claude (the AI assistant) in one working session, directly from its own knowledge of Chinese and of these places. Specifically:

- No translation service or dictionary software was used.
- Nothing was looked up online. Official English names were recalled from memory, not checked against the places' own websites.
- No Chinese speaker has reviewed the result.

From step 11 onward, the bulk of the names is translated by many separate AI agents (further instances of Claude), each working on one batch under the same conditions: own knowledge only, no translation service, no lookups, no review by a Chinese speaker.

This means the glossary can contain mistakes: a wrong official name, a mispronounced character in a transliteration, or an awkward rendering. See "Known weaknesses" at the end.

## Step 1. Set up the working folder

1. Created the folder `TravelBookingBench/`. By rule, all translation work happens here and `GroupTravelBench/` is not edited for it.
2. Unpacked the recorded tool results and the place metadata from `GroupTravelBench/data_archive/` into `TravelBookingBench/sandbox_cache/` and `TravelBookingBench/poi2category/` (about 1.1 GB).
3. Verified every unpacked file against the checksums in `GroupTravelBench/data_archive/manifest.sha256`. All matched.
4. Added `TravelBookingBench/.gitignore` so the unpacked data is not committed.

## Step 2. Build the inventory of place names

Script: `translation/build_place_inventory.py`. Output: `translation/place_names.tsv`.

The script collects every place name from five sources:

| Source | How a name is recognised |
|---|---|
| Recorded place searches (`search_poi_cache.json`) | Each numbered result line, paired with the place ID printed below it |
| Recorded along-route searches (`search_along_route_cache.json`) | Same as above |
| Recorded place details (`get_poi_detail_cache.json`) | The name on the first line of each detail record, with its place ID |
| Place metadata used by the evaluation (`all_poi_by_city.json`) | The `name` field of each entry, with its `poi_id` |
| Task dataset (`GroupTravelBench/datas/test.jsonl`) | Every entry in the users' must-visit and reject-visit lists |

For each unique name it writes one row: the name, how many times it occurs, which sources it came from, its place IDs, and whether it contains Chinese characters.

Result:

- 381,416 unique names, of which 373,648 contain Chinese characters.
- All 2,130 place names used in the task preferences also appear in the recorded data or metadata.
- Every name has at least one place ID.

## Step 3. Check the inventory

These checks were run on `place_names.tsv`. Nothing was changed as a result; the findings are recorded here because they affect later steps.

- **Exact duplicates:** none. Every row is a distinct string.
- **Corrupted names:** about 7,587 names are Chinese text whose encoding was damaged in the original data (they appear as strings of Cyrillic or accented Latin letters). The count comes from a pattern rule, so it is approximate. About 1,531 place IDs have only a corrupted name. None of these appear in the task preferences. They have not been repaired.
- **One place, several names:** 2,550 place IDs carry two or more different proper names, mostly a name with and without a status label such as "temporarily closed", or with and without a branch label.
- **One name, several places:** 4,905 names are shared by more than one place ID (hotel chains, common names such as "Mosque").
- **Near-duplicates:** 13 pairs of names differ only in spacing or capital letters.

## Step 4. Find the recurring parts of names

Script: `translation/analyse_name_parts.py`. Outputs are in `translation/work/`.

The script works on the 373,648 names that contain Chinese, leaving out the corrupted ones. It produces four lists:

1. **Well-known places** (`known_places_input.tsv`, 3,130 names):
   - all 2,130 names from the task preferences, and
   - the 1,000 most frequently occurring names that the place metadata tags as attractions and that are not already in the first group.
2. **Brand and chain candidates** (`brand_candidates.tsv`, 835 names): a name with its bracketed part removed is called its stem. A stem is a candidate if at least 10 different full names share it, for example one hotel chain with many branches.
3. **Common endings** (`suffix_candidates.tsv`): the 1,500 most frequent last 2, 3 and 4 characters of name stems.
4. **Common bracketed labels** (`label_candidates.tsv`): the 300 most frequent complete bracketed labels and the 400 most frequent label endings.

## Step 5. Write the glossary by hand

All four files are in `translation/glossary/`. Each has the Chinese on the left and the English on the right.

### 5a. Type words (`type_words.tsv`, 342 entries at this step; 452 after step 9)

Claude read the 700 most frequent endings from step 4, discarded fragments that are not real words (for example the tail end of a brand name), and wrote an English equivalent for each real type word. Examples: hotel, guesthouse, hot pot, museum, scenic area, parking lot. Related words that were obviously missing from the top 700 were added by hand.

### 5b. Labels (`labels.tsv`, 151 entries)

Claude read the most frequent bracketed labels and label endings and wrote three groups:

- **Complete labels** (34): status labels such as "Temporarily Closed" and "Under Renovation", gates such as "South Gate", and a few very common branch labels.
- **Label endings** (16): how a label ends, such as "Branch", "Main Branch", "Flagship Branch", "Gate".
- **Place words inside labels** (101): words that branch labels are built from, such as Plaza, Road, Railway Station, University, and the names of large mall chains.

### 5c. Brands and chains (`brands.tsv`, 835 entries)

Claude read all 835 candidates and wrote an English name for each one, in a file keyed by row number (`work/brands_en.tsv`). The rule for each:

- If the brand has an English name Claude knew, that name was used (for example KFC, Hanting Hotel, Haidilao Hot Pot, Luckin Coffee).
- Otherwise the proper part was written by pronunciation and the descriptive part was translated, using the same words as the type-word glossary.
- A handful of candidates are not brands but generic or specific places that happened to pass the threshold (for example "Mosque", "Public Toilet", "Chengdu East Railway Station"). These were simply translated.

### 5d. Well-known places (`known_places.tsv`, 3,130 entries)

Claude read all 3,130 names in three batches and wrote an English name for each, in files keyed by row number (`work/known_places_en_1.tsv` to `_3.tsv`). The rule for each:

- If the place has an established English name Claude knew, that name was used (for example Humble Administrator's Garden, The Bund, Potala Palace, Yellow Crane Tower).
- Otherwise the proper part was written by pronunciation and the type word was translated (for example "Fahua Temple").
- Fixed wording was used for recurring terms throughout: "Scenic Area", "Ancient Town", "Ancient City", "Pedestrian Street", "Historical and Cultural Block", "Former Residence", "Memorial Hall", "National Forest Park", "Viewing Platform", "Ticket Office", "Temporarily Closed".

### Conventions used everywhere

- Pronunciation is written in standard pinyin without tone marks, with an apostrophe where needed (Xi'an).
- Each word starts with a capital letter.
- Brackets and separators in the Chinese name are kept in the same positions in the English name.
- Latin letters and digits already in a name are kept as they are.

## Step 6. Merge and check the glossary

Script: `translation/merge_glossary.py`.

The script joins each row-numbered English file with its Chinese list and writes `brands.tsv` and `known_places.tsv`. It then checks:

| Check | Result |
|---|---|
| Every Chinese name has exactly one English name, none missing or numbered twice | Passed |
| No English name is empty or still contains Chinese characters | Passed |
| Two different Chinese names given the same English name | 10 found, all fixed (see below and step 6a) |
| A name that is in both files has the same English in both | Passed |
| When one well-known name begins with another, its English begins with the other's English | 143 pairs checked, 2 differed; 1 fixed, 1 left on purpose |

Fixes made after the first run:

- Punctuation and capital-letter variants of the same brand were given English names that differ in the same way, so that each Chinese name keeps its own English name.
- Two beach names that had both become "Golden Beach" were separated.
- One brand whose English had lost a word was corrected.
- One pair of nested names was made consistent. The other pair, "Suzhou Gardens" and "Suzhou Garden Museum", was left as it is because the second is the museum's actual name.

The tenth collision was two different hotel brands whose Chinese names are pronounced identically, so both came out as "Yizhi Hotel". It was resolved in step 6a.

## Step 6a. Rule for names that sound the same

Decided by the user on 2026-10-11: when two different Chinese names would get the same English spelling by pronunciation, one keeps the normal spelling and the other is respelled with a doubled letter. Each such pair is recorded in `translation/glossary/sound_alikes.tsv`, which lists the Chinese part, its English spelling, and which of the two was respelled.

First entry:

| Chinese | English | Appears in |
|---|---|---|
| 怡致 | Yizhi (normal spelling) | 62 names in the inventory, including the brand 怡致酒店 "Yizhi Hotel" and 美豪怡致酒店 "Mehood Yizhi Hotel" |
| 宜致 | Yiizhi (respelled) | 27 names in the inventory, including the brand 宜致酒店 "Yiizhi Hotel" |

The brand glossary was updated and the checks re-run: no two Chinese names now share an English name in either glossary file.

When the remaining names are processed, this file must be consulted first, so that every name containing 宜致 gets "Yiizhi" and every name containing 怡致 gets "Yizhi".

Updated by the user later the same day: new sound-alike cases are not to be resolved automatically. Each is to be raised with the user and discussed before a spelling is chosen, and then recorded in this file.

## Step 7. Measure what the glossary covers

Of the 373,648 Chinese names:

- 3,130 (0.8%) are in the well-known places list. These account for 5.9% of all name occurrences in the data.
- 44,404 (11.9%) have a stem that is a glossary brand.
- 265,699 (71.1%) have a stem ending in a glossary type word.
- 177,556 of the 185,835 names with brackets have every bracketed label recognised by the label glossary.
- 278,348 (74.5%) are covered by at least one of: well-known place, brand, or type-word ending.

"Covered" here means the glossary supplies the translatable part. The proper-name part of most names still has to be written by pronunciation, which has not been done.

## Step 8. Repair the damaged names

Script: `translation/repair_names.py`. Outputs: `translation/glossary/repaired_names.tsv` (every damaged name with its repaired form, the method, and the character set used) and `translation/glossary/repaired_names_by_hand.tsv` (the hand repairs, each with its reason).

### What the damage is

A damaged name is ordinary Chinese text that was, at some point before the data was published, read using the wrong character set. Chinese characters are stored as two or three bytes each; read with a Western, Cyrillic, Greek or Arabic character set, each byte turns into an unrelated letter. As long as no byte was dropped, this is exactly reversible: turn each letter back into its byte using the same character set, then read the bytes as Chinese.

Because the reversal is exact, it was done by script and not by reading each name by eye. A person or an AI guessing at a garbled string would be less reliable than recovering the original bytes.

### How each name was repaired

The script examined the 7,603 names that contain two or more letters from scripts that do not belong in a Chinese place name. For each name it used the first method that worked:

| Method | What it does | Names |
|---|---|---|
| Exact | Tries 63 candidate character sets. Accepts the result when it is valid Chinese text. If several character sets give different valid results, accepts the one that already exists as a clean name. | 7,574 |
| By place ID | For names where bytes were lost: decodes what is left, treats the lost characters as unknown, and accepts the clean name carried by the same place ID if it fits. | 8 |
| By hand | The remaining names were resolved by Claude one at a time, using the candidate decodings, the place ID's other names, and the rest of the record (city, category). The reason for each is written in the by-hand file. | 9 |
| Not damaged | Names that only contain legitimate foreign letters (Thai script, accented Latin letters). Left unchanged and not listed. | 12 |

### Checks

- For 6,019 of the exact repairs, the same place ID also carries a clean name, which gives an independent check. In 6,005 cases the repaired name is identical to that clean name. In the other 14 the place simply has two different names (for example a longer and a shorter form of the same hotel), and the repaired text is well-formed Chinese.
- After repair, no repaired name contains leftover letters from the wrong character set. (One contains the legitimate symbol "²".)
- All 1,535 place IDs that had only a damaged name now have a repaired name.

### Result

- 7,591 damaged names repaired.
- 6,112 of them turn out to be names that already existed in clean form in the inventory.
- 1,478 are names that did not exist in clean form before.

### What this step did not do

- **The repairs were not applied to the data files in this step.** `repaired_names.tsv` is a lookup table. The place metadata was repaired later, in step 10; the recorded search results still contain the damaged text.
- **The damage is wider than names.** In the place metadata, 2,377 records had damaged text in other fields too (address, category, description). These were repaired in step 10.
- The damage inside the recorded search results has not been measured reliably yet.
- `place_names.tsv` has not been rebuilt, so it still lists the damaged names as separate entries.

## Step 9. Glossary pass over all names

Script: `translation/translate_names_with_glossary.py`. Output: `translation/names_glossary_pass.tsv`.

This step translates every part of every name that the glossary covers and leaves every other part in Chinese. Nothing is written by pronunciation in this step, and no data file is changed. The output is a table with one row per name:

| Column | Meaning |
|---|---|
| `name` | The name exactly as it appears in the data |
| `chinese` | The name after repair (step 8); identical to `name` unless it was damaged |
| `english_so_far` | Glossary parts in English, uncovered parts still in Chinese |
| `status` | `full` (no Chinese left), `partial`, `none`, or `no_chinese` (nothing to translate) |
| `rules` | Which rules below were used |

### The rules, in the order they are applied

1. **Whole name is a well-known place.** If the full name is in `known_places.tsv`, its English name is used and nothing else is done.
2. **Split into stem and bracketed labels.** Anything inside round brackets is a label; the rest is the stem. Brackets stay where they were.
3. **Stem:**
   1. If the whole stem is a well-known place or a brand, use that English name. A well-known place wins if a name is in both lists.
   2. If the whole stem is a type word, use it.
   3. If the stem begins with a well-known place or brand of at least 4 characters, translate that beginning (longest match first) and apply these stem rules again to what follows. The 4-character minimum avoids false matches on short names.
   4. Otherwise, if the stem ends with a type word (longest match first), translate that ending. Then keep translating further words off the end of what is left (rule 4 below).
   5. Otherwise, if the stem ends with a single-character geographic word (for example mountain, lake, bridge, hall, shop), translate it, and again keep translating further words off the end.
   6. Otherwise the stem is left in Chinese.
4. **Translating further words off the end** (added on 2026-10-11, see "Second version" below). After the last word of a stem has been translated, the script looks at what now sits directly in front of it and repeats, in this order of preference:
   1. another type word of two or more characters,
   2. a describing word from `stem_words.tsv` (small, new, old, riverside, coastal, lakeside, national, international),
   3. a single-character geographic word from `stem_words.tsv`.

   It stops at the first position where none of these fits. Safeguards:
   - At least 2 Chinese characters must remain in front of the word being translated, so a short proper name is never broken up.
   - Two single-character geographic words are never translated in a row.
   - Nothing further is translated in front of a business word (hotel, guesthouse, restaurant, hot pot, shop and similar), because what precedes those is normally the business's own name.
   - Single-character geographic words and describing words are used only for names that the place metadata knows and does not tag as food or hotels. The one exception is "shop" (店) at the very end of a name, which is used for any name.
5. **Each bracketed label:**
   1. If the whole label is a complete label in `labels.tsv` (for example "Temporarily Closed", "South Gate"), use it.
   2. Numbered branches and gates ("No. 2 Branch", "East Gate 1") are recognised by pattern.
   3. If the label ends with a label ending (for example "Branch", "Main Branch"), translate the ending, then translate the part before it: as a well-known place or brand if it is one exactly, as a place word if it is one exactly, or by translating a place word at its end (for example "… Road", "… Plaza") and leaving the part before that in Chinese.
   4. If the whole label is a well-known place or brand, use that.
   5. Otherwise the label is left in Chinese.
6. Translated and untranslated parts are joined with single spaces.

### First version and its result

The first run used the rules above without rules 3.5 and 4. Result: 10,114 names fully translated, 314,311 partly, 56,814 not at all; 37.1% of the Chinese characters in names translated.

It exposed this weakness: the script translated only the last glossary word of a stem. In 廖厝村小公园 ("Liaocuo Village Small Park") it translated 公园 ("Park") and left 廖厝村小, so the words for "village" and "small" stayed on the Chinese side and would later have been written by sound. The cut was in the right place; the glossary simply had no entry for the words in front.

### Second version (requested by the user on 2026-10-11)

Three additions were made, all written by Claude by hand:

- **110 more type words** appended to `type_words.tsv` (now 452 entries): for example Grand Canyon, Bridge, Theater, Art Museum, Library, Stadium, Aquarium, Pedestrian Street, National Forest Park, Geopark, Lighthouse, Hospital, University, Tea Garden, Terraced Fields, Glacier.
- **A new file `stem_words.tsv`** (51 entries):
  - 42 single-character geographic words: mountain, lake, river (two Chinese words), creek, sea, bay, island, peak, ridge, valley, gorge, cave, spring, pool, pond, beach, village (two Chinese words), town, county, road, street, alley, bridge, port, pagoda, tower, pavilion (two Chinese words), palace, hall (two Chinese words), shrine, Taoist temple, nunnery, city, garden, mausoleum, tomb, station, shop.
  - 9 describing words: small, new, old, riverside (two Chinese words), coastal, lakeside, national, international.
- Rules 3.5 and 4 above were added to the script to use them.

The safeguards in rule 4 were not there at first. They were added after checking samples of the output of two intermediate runs:

| Run | What was wrong in the sample | What was changed |
|---|---|---|
| Words allowed at the end of any name | Business names were broken up: 银海 in a hotel name became "银 Sea"; 酒店 ("hotel") inside a longer name was read as "…酒 Shop"; 花海 ("flower field") became "花 Sea" | Longer glossary words are tried before single characters; single-character words limited to names the metadata does not tag as food or hotels |
| With those limits | Still wrong where the metadata type is unknown: "兰州聚 City Hotel", "熊大酒 Shop Boutique Apartment"; 海岛 ("island") became "Sea Island" | Nothing translated in front of a business word; never two single-character words in a row |

### Result of the second version

| Status | Names | Share of names | Share of all name occurrences |
|---|---|---|---|
| Fully translated | 10,208 | 2.7% | 9.7% |
| Partly translated | 334,413 | 87.7% | 83.8% |
| Nothing translated | 36,618 | 9.6% | 6.4% |
| No Chinese to translate | 177 | 0.0% | 0.0% |

Compared with the first version: 37,425 names changed; 20,169 names went from nothing translated to partly translated, and 94 more became fully translated. Counted by characters, 2,267,166 of 3,689,686 Chinese characters are left, so 38.6% of the Chinese text in names is translated.

How many names each rule touched: type word 236,681; label ending 170,252; place word inside a label 102,858; brand 45,868; single-character geographic word 29,904; complete label 11,655; well-known place at the start of a longer name 8,466; well-known place inside a label 7,356; well-known place 7,158; numbered label 954; brand at the start of a longer name 929; describing word 578; brand inside a label 89.

Examples:

| Chinese | First version | Second version |
|---|---|---|
| 廖厝村小公园 | 廖厝村小 Park | 廖厝 Village Small Park |
| 法华寺塔 | (nothing translated) | 法华 Temple Pagoda |
| 天明山国家森林公园 | 天明山国家 Forest Park | 天明 Mountain National Forest Park |
| 浦口滨江湿地公园 | 浦口滨江 Wetland Park | 浦口 Riverside Wetland Park |
| 桂林花海景区 | 桂林花海 Scenic Area | 桂林 Flower Field Scenic Area |
| 李婆婆蹄花店 | (nothing translated) | 李婆婆蹄花 Shop |
| 桑植银海大酒店 | 桑植银海 Grand Hotel | 桑植银海 Grand Hotel (deliberately unchanged) |

### Problems that remain

- **Several Chinese type words share one English word.** 酒店, 宾馆 and 饭店 are all "Hotel". Among the fully translated names this produces 13 cases where different Chinese names have the same English name (27 names in all, mostly names that consist of nothing but a type word). It will produce many more once the remaining parts are written by pronunciation, because "X宾馆" and "X酒店" would both become "X Hotel". **Decided by the user on 2026-10-11: this is fine.** Different Chinese words with the same meaning are translated to the same English word, and names that differed only in such a word may share an English name.
- **Single-character words are sometimes still wrong.** A random sample of the second version showed mostly correct results, but also errors such as 由义岭凉亭 becoming "由义岭凉 Pavilion" (凉亭 is one word, "pavilion"), 普陀区海岛公园 becoming "普陀区海 Island Park", and 方特家园 becoming "方特家 Garden". No error rate has been measured.
- **Proper names that contain a geographic word are now split.** 天明山 becomes "天明 Mountain". For famous places the glossary has its own form (for example "Mount Wutai", "Huangshan"), so a lesser-known name built the same way can end up in a different style from a famous one.
- **Short well-known names are not used inside longer names**, because of the 4-character minimum in rule 3.3.

### Third run: one word added, then a sample reviewed (2026-10-11)

At the user's request, 海岛 ("island", literally "sea island") was added to `type_words.tsv` (now 453 entries) and the pass was rerun.

- 10 names changed. For example 普陀区海岛公园 went from "普陀区海 Island Park" to "普陀区 Island Park", and 平潭海岛国家森林公园 from "平潭海 Island National Forest Park" to "平潭 Island National Forest Park".
- The totals did not change: 10,208 fully translated, 334,413 partly, 36,618 not at all.

Claude then read a fresh random sample of 150 results and noted every mistake. Nothing was fixed after this review; the mistakes are listed here for a decision.

| Sample | Size | Clearly wrong | Questionable |
|---|---|---|---|
| Names that used a single-character or describing word | 70 | 7 | 3 |
| Other partly translated names | 50 | 3 | 2 |
| Names fully translated by rules | 30 | 0 | 1 |

The sample is small, so these counts are only a rough indication.

Clearly wrong:

| Chinese | Result | What it should be | Cause |
|---|---|---|---|
| 青岛中心假日酒店地下停车场 | 青岛中心假日酒 Shop Underground Parking Lot | … Holiday Hotel Underground Parking Lot | A fault in the script: a business word in the middle of a name (酒店, "hotel") is skipped by the safeguard, and its last character is then read as "shop" |
| 宜宾高新体育公园 | 宜宾高 New Sports Park | Yibin High-Tech Sports Park | 高新 ("high-tech") is one word; missing from the glossary |
| 济南市环城公园 | 济南市环 City Park | Jinan Huancheng (ring-the-city) Park | 环城 is one word; missing |
| 基督教三峡堂 | 基督教三 Gorge Hall | Three Gorges Christian Church | 三峡 ("Three Gorges") is a name; "church" is split across the name |
| 龙脊古壮寨梯田观景区 | … Village Terraced Fields Taoist Temple Scenic Area | … Terraced Fields Viewing Area | 观景区 ("viewing area") is one word; its first character was read as "Taoist temple" |
| 栖贤阁迎宾馆4号楼 | 栖贤阁迎宾馆4号 Tower | … Guesthouse Building 4 | Numbered buildings are not recognised |
| 嘉兴站(南出站口) | 嘉兴 Station (南出 Station Entrance) | Jiaxing Station (South Exit) | The label ending for "station entrance" also matches inside "station exit" |
| 中国丹霞山世界地质公园(中山门) | … (中 Mountain Gate) | … (Zhongshan Gate) | 中山 is a name; split inside a label |
| 三角街一家文昌鸡饭店 | 三角街一家文昌鸡 Hotel | … Wenchang Chicken Restaurant | 饭店 can mean "hotel" or "restaurant"; the glossary always says "Hotel" |
| 豪食间中西餐厅 | 豪食间中 Western Restaurant | … Chinese and Western Restaurant | 中西餐厅 is one phrase; missing |

Questionable: 民族团结盟誓塔 as "Pagoda" (it is probably a monument tower); 臻正老顺城 as "City" (a restaurant name); 绣河沿小游园 as "小游 Garden" (小游园 is a small park); 金雨烧烤(北苑小区东区店) as "… 东 District Branch" (it means east zone); the bare name 饭店 as "Hotel".

Several results were incomplete but not wrong, for example 南门 ("South Gate") left untranslated in the main part of a name, and 直营店 ("directly operated shop") giving "直营 Shop".

### Outcome: partial translation reverted (decided by the user on 2026-10-11)

After the sample review above, the user decided that translating names in part would cause too many mistakes. Everything that was not fully translated by the glossary was reverted:

- `translate_names_with_glossary.py` was rewritten. It now translates a name only if the glossary covers all of it, so that no Chinese is left. Any other name is kept exactly as it is, with no English at all.
- Rules 3.5 and 4 above (single-character geographic words, describing words, and translating further words off the end) were removed from the script, and the file `stem_words.tsv` was deleted.
- The 111 type words added during step 9 were kept in `type_words.tsv` (453 entries). They are ordinary correct translations and only take effect when a whole name is covered.
- `names_glossary_pass.tsv` now has the columns `name`, `chinese`, `english`, `status`, `rules`, with status `translated`, `not_translated` or `no_chinese`.

Result after the revert:

| Status | Names |
|---|---|
| Translated (whole name covered by the glossary) | 10,208 |
| Not translated (left in Chinese) | 371,031 |
| No Chinese to translate | 177 |

Checks: no row marked `not_translated` has any English text, and no translated row contains Chinese. None of the 10,208 translated names had used the removed rules, so their translations are the same as before the revert.

One thing to know about the 10,208: 326 of them are names that consist of little more than a type word (for example a place listed simply as 酒店, "Hotel"), which is where the 13 shared English names come from. The bare name 饭店 is translated "Hotel" although the word can also mean "restaurant".

No data file was changed by any run of this step, so nothing had to be undone outside this table.

## Step 10. Repair the place metadata

Requested by the user on 2026-10-11. Script: `translation/repair_metadata.py`. File changed: `TravelBookingBench/poi2category/all_poi_by_city.json` (the working copy; the original is still in `GroupTravelBench/data_archive/`). Log of every change: `translation/work/metadata_repair_log.tsv`, with the place ID, city, field, and the text before and after.

### What was repaired

The metadata has 378,643 records. In 2,377 of them, text was damaged in the same way as the names in step 8.

| Field | Records repaired | Used by the scoring |
|---|---|---|
| `name` | 2,375 | Yes, to recognise a place named in a plan |
| `custom_category` | 2,101 | Yes, for category, cuisine and hotel-type preferences |
| `mini_category` | 1,735 | Not found in use |
| `brief_info` (address, category, reviews as text) | 2,377 | Not found in use |

### How

- **Name:** replaced with the repaired name from `repaired_names.tsv` (step 8), so the metadata has exactly the same repaired name as every other file will.
- **Other fields:** a damaged field is often a mix of damaged stretches and clean Chinese, for example a damaged address followed by a clean rating. Each field was therefore cut into stretches at every clean Chinese or full-width character and at line breaks, and each stretch was repaired separately with the exact method of step 8: turn the letters back into bytes with the character set that repaired the record's name, and read the bytes as Chinese. If that failed, any character set that gave a single valid result was accepted. A stretch that still failed was retried piece by piece, split at spaces.
- **Name repeated inside the description:** where the description still contained the damaged form of the name (names that had lost bytes), it was replaced with the repaired name. 7 descriptions.
- **By hand:** one category value decoded to two different valid results. It is the category of the two hot-spring records whose names were settled by hand in step 8, and was set to 温泉 ("hot spring") to match. 6 fields in 2 records.

In total 25,632 stretches were repaired by exact decoding.

### Checks

- The number of records is unchanged (378,643), and only the logged fields were modified.
- No `name`, `custom_category` or `mini_category` still contains damaged text.
- 45 stretches inside descriptions had lost bytes and could not be decoded exactly. After the name replacement above, a scan for remaining foreign letters finds 24 descriptions, and in each of them the letters are deeper in the text (for example accented letters or foreign words in a review), not in the name line. These were not examined one by one, so some damaged fragments may remain inside review or address text.

### What this step did not do

- The recorded search results and place details (`sandbox_cache/`) still contain the damaged text.
- `place_names.tsv` was not rebuilt, so it still lists the damaged metadata names as entries, although they no longer appear in the metadata file.
- 65 metadata records share a place ID with another record in the same city. These duplicates existed before and were not merged.

## Step 11. Translating the remaining names by hand

Requested by the user on 2026-10-11: go over the entire list of names by hand and translate each as well as possible; where unsure, make a note, skip it, and discuss it later.

### 11a. Cutting names into units

Script: `translation/build_units.py`. Outputs in `translation/work/units/`.

The 371,031 untranslated names are 365,308 distinct names once the damaged ones are replaced by their repaired forms. Each name is cut **only at its round brackets**, which are explicit separators, into its main part(s) and its bracketed labels. Nothing is cut inside a main part or inside a label, so the mistakes of step 9 cannot recur.

Each distinct main part and each distinct label is a "unit" and is translated once. This means:

- a business and all its branches get the same English for the business name;
- the same label, for example a branch at a particular railway station, reads the same wherever it appears.

| | Count |
|---|---|
| Distinct main parts | 295,109 |
| Distinct labels | 97,440 |
| Units the glossary already covers completely (translated by the script) | 3,239 |
| Units left for translation by hand | 389,310 (293,178 main parts and 96,132 labels; 2,792,832 characters) |

The units left were sorted so that similar text sits together and written to 260 batch files of 1,500 units each (`work/units/batches/0001.tsv` to `0260.tsv`). Each row carries the unit's id, whether it is a main part or a label, the Chinese text, a place-type hint from the metadata (food, hotels, attractions, unknown), and one full name as an example.

### 11b. The translator's guide

File: `translation/TRANSLATION_GUIDE.md`, written by Claude. Every translating agent is told to read it in full, together with all glossary files, before starting. It sets out:

- the input and output format (one output row per input row: id, English, note);
- how to translate: established English name if known; otherwise meaningful words translated and the proper-name part written in pinyin without tone marks; every glossary word used exactly as the glossary has it;
- the sound-alike rule: only the decided pairs are applied; translators do not resolve new ones;
- when to skip: unknown or rare characters, unclear where a proper name ends, damaged text, a famous place whose English name is not known, an undecidable two-meaning word. A skipped unit has an empty English cell and a short note;
- a list of fixed choices, so that different translators produce the same English (see 11c).

### 11c. Pilot

Two batches were translated first as a test of the guide, each by a separate AI agent (a fresh instance of Claude given only the guide, the glossary and its batch): batch 0010 (labels) and batch 0150 (main parts).

- Both finished in about 12 minutes and used roughly 250,000 to 300,000 tokens each.
- 2,989 of 3,000 units were translated and 11 were skipped with a note (rare or uncertain characters, damaged or cut-off text, one undecidable 饭店).
- Both agents reported places where the guide was silent or the glossary disagreed with itself. In response, twelve "fixed choices" were added to the guide before the full run:
  1. Business names are always written by pronunciation, even when made of ordinary words.
  2. International and well-known brands use their real English name when the translator is sure of it.
  3. Roads, streets, alleys and housing estates keep their name in pinyin; only the last word is translated.
  4. Institutions (universities, hospitals, schools) are translated by meaning.
  5. A number followed by 号 after a road name is an address ("No. 522"); on its own it is a branch number.
  6. 市 ("city") directly after a city name is dropped; county, district, town, township and village are kept.
  7. 广场 is "Plaza" in a label and for shopping centres, "Square" for a public square.
  8. 总店 and 旗舰店 are "Main Branch" and "Flagship Branch" everywhere.
  9. Tibetan, Mongolian, Uyghur and other non-Han place names use an established English form only for well-known places; otherwise pinyin.
  10. Latin text already in a name is kept as it is, and any Chinese beside it is still written in pinyin.
  11. Unusual separator characters are written as "|" and "·".
  12. Attractions and natural features: feature word translated, name in pinyin, unless an established form exists.
- Both agents also reported many sound-alike collisions within their own batch (for example 全州 and 泉州 both giving "Quanzhou"). They left these unresolved, as instructed.

The two pilot outputs were deleted so that those batches are redone under the final guide.

### 11d. Full run

Launched on 2026-10-11 as one automated job: 260 AI agents, one per batch, up to about 14 running at the same time. Each agent reads the guide and the glossary, translates its batch by hand (it is told not to use a script, a pinyin library, a translation service or the internet for the translating itself), writes `work/units/out/NNNN.tsv`, and checks its own file: same rows and ids as the batch, no Chinese left in the English, and every row either translated or noted.

Expected cost, from the pilot: about 12 minutes and 280,000 tokens per batch, so on the order of 70 million tokens in total.

**Status: running. Results, checks and the list of skipped units and sound-alikes will be added here when it finishes.**

What actually happened during the run:

- The account's usage allowance, not the number of agents, sets the pace. An attempt to run about 84 agents at once (2026-10-11) used up the allowance in about 12 minutes and most of those agents were cut off and their work lost. After that the job was run 8 agents at a time, stopping itself when the allowance ran out, and restarted after each reset. About 35 to 45 batches were completed per allowance period.
- **Change of model on 2026-10-13, at the user's request.** By that morning 112 of the 260 batches were finished and checked (167,584 units translated, 416 skipped with a note). These are listed in `work/units/batches_done_before_haiku_run.json`. Nearly all of them were translated by Claude Opus; the last few may have been done while the session was briefly set to another Claude model, and this was not recorded per batch. The remaining 148 batches are translated by Claude Haiku 4.5, a smaller and cheaper model, with the same guide, glossary and instructions. The translations therefore come from two models of different strength, and the Haiku batches should be sampled separately when quality is checked.

### 11e. Review of the skipped units (2026-10-13, run still in progress)

Scripts: `translation/classify_skipped.py` and `translation/apply_hand_review.py`. Files in `translation/work/units/`: `skipped_units.tsv`, `hand_resolved.tsv`, `still_stuck.tsv`, and the hand-written decisions in `review/`.

With 224 of 260 batches finished, 14,049 units had been skipped. `classify_skipped.py` sorts them by the note the translator left:

| Reason | Units | What is done with them |
|---|---|---|
| Never attempted: two Haiku agents stopped early (batches 0132 and 0137) but reported success | 2,442 | To be translated by the stronger model; only these units, not the whole batch (user's decision) |
| Skipped only because the name sounds like another name | 10,488 | Same. The guide says to translate these anyway; the first model did, Haiku did not. Sound-alikes are to be found centrally afterwards |
| 饭店: hotel or restaurant | 334 | Decided from the place records (below) |
| Unsure how a character is read | 441 | Reviewed by Claude by hand |
| Damaged text, or not a place name | 103 | Reviewed by Claude by hand |
| Other doubt | 241 | Reviewed by Claude by hand |

The two early-stopping agents exposed a gap in the automatic check: a row with an empty English cell passes as long as it has a note, and they wrote "not translated yet" as the note.

**饭店 (user approved the rule).** For each unit, the script looked up the places that use it and read their records: a lodging type code or a "lowest price" line means hotel; a food type code or a "recommended dishes" line means restaurant. Where the place metadata had nothing, the same test was run on the recorded search results. Of the 348 such units (334 plus 14 found among the "other doubt" group), 343 were settled this way and 5 could not be. Roughly one in six is a hotel and the rest are restaurants; each decision is in `hand_resolved.tsv`. The name in front of the word was then written by Claude by hand.

**Hand review by Claude (main session, Claude Opus).** Claude read all 1,119 real-doubt units and wrote a decision for each one it could settle:

| Outcome | Units |
|---|---|
| 饭店 settled from the place records, name written by hand | 307 |
| Translated by hand with confidence | 246 |
| Translated by hand after an obvious repair of the text (a missing character, a bracket left open, a clear typing slip); the repair is written next to each one | 32 |
| Found to be sound-alike skips and moved to the retranslation pool | 29 |
| Still stuck | 505 |

Readings Claude was confident of and applied include: 陂 as "pi" in southern village names, 氿 as "jiu", 圪 as "ge", 垟 as "yang", 孖 as "ma", 奓山 as "Zhashan", 猇 as "xiao", 汫洲 as "Jingzhou", 澛港 as "Lugang", 舥艚 as "Bacao", and 吓 as "xia". Text that is not a place name at all (an advertising phrase, a list of products) was translated by its meaning, since every unit needs some English.

The 505 still stuck are in `still_stuck.tsv`, grouped: 166 rare characters, 152 common characters with two possible readings, 69 damaged or cut-off text, 61 unclear meaning or possible established English name, 48 names that can be split two ways, 9 single-character fragments left where a name has a bracket in its middle.

None of this has been merged into the batch outputs yet, and the last 36 batches will add more skipped units of every kind.

### 11f. Audit of the Haiku batches and the repairs (2026-10-13)

Requested by the user after several Haiku agents reported weak work. Scripts: `translation/audit_unit_outputs.py`, `translation/build_redo_pool.py`. Files in `translation/work/units/`: `audit_flags.tsv`, `haiku_self_reports.json`, `fix_copied_labels.tsv`, `redo/`, `split/`.

**State when both Haiku jobs ended.** 243 of 260 batches had a valid output file (112 from the first model, 131 from Haiku). Haiku agents did not finish the other 17 batches and wrote no file for them (listed in `batches_not_finished_by_haiku.json`).

**Automatic audit of all 243 batches.** Each translated unit was tested for five signs of careless work:

| Test | First model (167,584 units) | Haiku (180,204 units) |
|---|---|---|
| English carries a bracketed label although the Chinese unit has none (the agent translated the example column, which includes a branch label, instead of the unit) | 32 (0.02%, all legitimate glossary names) | 6,303 (3.50%) |
| Unit begins with a glossary place or brand, but the English does not use the glossary's English | 59 (0.04%) | 647 (0.36%) |
| A common type word at the end of the Chinese is missing from the English | 220 (0.13%) | 527 (0.29%) |
| A type word written by sound ("Shaokao" for barbecue) | 186 (0.11%) | 105 (0.06%) |
| A run-together word of 22 or more letters | 3 | 7 |

No batch of the first model had more than 5% of its units flagged; 15 Haiku batches did, almost entirely because of copied branch labels. These tests catch only mechanical faults, not a wrong reading of a character.

**Reading of samples by Claude.** Claude read 110 random Haiku translations and 45 random first-model translations. In the Haiku sample roughly 6 to 8 had a real fault (a wrong split of the name, a dropped word, a brand not recognised, pinyin split into syllables); in the first-model sample, none clearly did. Samples from the ranges the agents had called weak showed more serious faults, for example 烤肉季饭庄 written "Kaoroudoulu Restaurant" (it should begin "Kaorouji"), 巴扎 (bazaar) written "Bazha", and glossary places not recognised. These samples are small; no error rate was measured.

**What the Haiku agents reported themselves.** 101 of 147 Haiku reports mention a concern. The common ones: the two large glossary files were searched with a lookup script, or not consulted at all, instead of being read; work was done fast towards the end of a batch; a batch of 1,500 units was too large to finish. All reported concerns are saved in `haiku_self_reports.json`.

**Repairs.**

1. *Copied branch labels: fixed by script.* Where a Haiku unit has no bracket in Chinese, its English ends in "(...)", the example shows the unit followed by a bracket, and the bracket text is not part of a glossary name, the trailing "(...)" is removed. 5,940 units; before and after are in `fix_copied_labels.tsv`. The part in front of the bracket is kept as Haiku wrote it.
2. *Redo by the stronger model (Claude Opus).* 23,744 units were put in a redo pool (`redo/pool.tsv`, with the reason and the previous English for each) and cut into 48 files of 500:

   | Reason | Units |
   |---|---|
   | Skipped only because of a sound-alike | 12,393 |
   | Inside a range the Haiku agent itself reported as rushed or weak (the whole of batches 0111, 0124 and 0176, and parts of 0112, 0137, 0191 and 0254) | 7,624 |
   | Never attempted (batches 0132 and 0137) | 2,442 |
   | Glossary place or brand not used | 647 |
   | Type word missing | 526 |
   | Type word written by sound | 105 |
   | Run-together word | 7 |

3. *The 17 unfinished batches: back to Haiku, in smaller files.* They were cut into 51 files of 500 units (`split/`), on the reasoning that 1,500 was too many for one Haiku agent.
4. *Instructions tightened for both jobs.* A section "Mistakes made in earlier batches" was added to the guide: translate only the unit and never copy the example's branch label; never skip for a sound-alike; look every unit up in the two large glossary files (searching is allowed); type words are never written by sound; pinyin of a name is joined into one word; finish the file. Each agent also keeps its helper files in a folder of its own, because some earlier agents reported that another agent had overwritten their helper script in a shared scratch folder.

Both jobs were launched on 2026-10-13 and are running. The scheduled hourly check was cancelled, since it would have restarted the unfinished batches at full size.

**Not fixed by any of this:** ordinary Haiku translations outside the flagged units and weak ranges, about 165,000 units, are kept as they are. From the sample, a few per cent of them probably contain a fault of the kinds listed above.

### 11g. Results of the two repair jobs, the merge, and the shared-name check (2026-10-13)

**Repair jobs.** Both finished and every output file passed the checks.

| Job | Files | Units translated | Units skipped with a note |
|---|---|---|---|
| Redo by the stronger model | 48 | 23,673 | 71 |
| The 17 unfinished batches, by Haiku in 500-unit files | 51 | 25,388 | 112 |

With the smaller files and the tightened instructions, Haiku finished every file, its skip rate fell from about 7% to 0.4%, and copied branch labels fell from 3.5% of units to 8 units in all. The accuracy of these 25,388 translations has not been sampled.

**Merge.** Script: `translation/merge_units.py`. For each unit it takes the first English found in this order: Claude's hand review; the stronger model's redo; Haiku's 500-unit files; Haiku output with the copied label removed; the original batch output; the glossary.

| Source of the unit's English | Units |
|---|---|
| First model, original batches | 167,584 |
| Haiku, original batches, unchanged | 165,862 |
| Haiku, 500-unit files | 25,388 |
| Redone by the stronger model | 23,673 |
| Haiku, copied branch label removed | 5,461 |
| Glossary | 3,239 |
| Claude's hand review | 585 |
| **No English yet** | **757** |

Of 392,549 units, 391,792 now have English (`work/units/unit_translations.tsv`). The 757 without are in `work/units/unit_untranslated.tsv`; 602 of them are the stuck units of 11e and 155 are later skips that have not been reviewed yet.

The script then puts each name back together from its units (main part, then each label in round brackets) and writes `translation/names_translated.tsv`:

| Status | Names |
|---|---|
| English assembled from hand-translated units | 370,211 |
| English from the glossary alone (step 9) | 10,208 |
| No Chinese in the name | 177 |
| Incomplete: at least one unit has no English | 820 |

**Names that share an English name.** Script: `translation/classify_shared_names.py`, output `translation/shared_english_names.tsv`. 1,974 English names are each shared by two or more different Chinese names (4,269 names in all). The script sorts them:

- *Same meaning* (allowed by the user's rule): 359 groups, 730 names. The Chinese names differ only in words the glossary gives the same English, or in punctuation.
- *Everything else*: 1,615 groups, 3,539 names. Most are sound-alikes, for example 灵隐寺 and 灵音寺 both "Lingyin Temple", 中山宾馆 and 钟山宾馆 both "Zhongshan Hotel". This group also contains same-meaning cases the script's simple test does not recognise (花园宾馆 and 花园酒店, both "Garden Hotel") and some plain translation errors that the collision exposed (昆明锦江大酒店 came out as "Jinjiang Grand Hotel", without "Kunming", and so collides with 锦江大酒店). The 1,615 is therefore an upper limit for true sound-alikes. None has been resolved.

At the level of single units, 7,987 English spellings are shared by different Chinese units (`work/units/shared_english_units.tsv`). That number is larger because a shared unit only matters when the full names built from it also coincide.

A reading fault was found and fixed while doing this: several scripts read our own quoted files as plain text, which garbled the few names that contain a quotation mark. The merge script now reads each kind of file the right way; the earlier scripts' results are not affected in any count that was reported, except that 5 names moved from "incomplete" to translated.

### 11h. Sound-alikes resolved by the doubled-letter rule (2026-10-13)

Approved by the user: take out translation errors and same-meaning cases, then apply the doubled-letter rule by script, the most frequent name keeping the normal spelling. Scripts: `translation/resolve_sound_alikes.py`, then `translation/apply_name_corrections.py`. The state before this step is kept in `work/units/unit_translations_before_sound_alikes.tsv` and `names_translated_before_sound_alikes.tsv`.

**A translation error found while reading the collisions, fixed by script.** One Haiku batch had dropped the city at the start of names (昆明锦江大酒店 written "Jinjiang Grand Hotel"). For Haiku batch units that begin with 昆明, 厦门, 杭州 or 贵阳 and whose English lacked the city, the city was put back in front: 200 units (`work/units/fix_dropped_city.tsv`).

**How a collision is judged.** The work is done on units, so that a business keeps one spelling in all its branches. For every group of full names sharing an English name, the units that differ between them are compared:

1. The *core* of a unit is its Chinese without punctuation, without a city-level 市, with traditional forms of common characters replaced by simplified ones, and with the type words at its end removed (酒店, 宾馆, 寺, 庙, 公园, 路, 店 and so on).
2. Same core: the units differ only in words of the same meaning (关帝寺 and 关帝庙) or in the written form of a character. **Allowed, left alone.** 515 sets.
3. No name word: if the English has no word that reads as pinyin, the name is generic ("Central Park", "Catholic Church", "Garden Hotel"). **Allowed, left alone.** 75 sets. A word counts as a name word only if it can be read as a sequence of pinyin syllables and is not ordinary English vocabulary, so an English word is never respelled.
4. One name contains the other (飞来峰 and 飞来峰顶, or 舒家大院老火锅 and the same with a branch name attached): a word was probably lost in translation, so respelling would hide an error. **Not respelled; listed for hand correction** in `work/units/sound_alike_needs_hand.tsv`. 63 sets, not yet done.
5. Everything else is a sound-alike and is respelled.

**How the respelling is chosen.** For each name word (for example "Zhongshan"), all the cores that produce it are collected across the whole list and ranked:

- a core that belongs to a name the glossary translates (a well-known place or brand) comes first;
- otherwise the core used by more names in the data comes first. Every unit whose own core contains it counts, so 华山医院店 counts for 华山.

The first keeps the normal spelling. Each following one gets the next respelling in a fixed series: one letter doubled, vowels first from left to right, then consonants; then two letters doubled. Which English word carries the difference is taken from where in the Chinese the names start to differ.

The same core always gets the same spelling: the respelling is applied to every unit in the list that has that core and that name word, not only to the units that collided.

Examples from the result:

| Normal spelling | Respelled |
|---|---|
| 中山 Zhongshan (used by 1,716 names) | 钟山 Zhoongshan, 忠山 Zhongshaan |
| 灵隐 Lingyin | 灵音 Liingyin |
| 潮州 Chaozhou | 巢州 Chaaozhou |
| 寒山 Hanshan | 韩山 Haanshan, 憨山 Hanshaan, 含山 Hhanshan |
| 大理 Dali | 大沥 Daali |

**Result.**

| | Count |
|---|---|
| Name words that had sound-alikes | 998 |
| Chinese cores recorded in `glossary/sound_alikes.tsv` | 2,495, of which 998 keep the normal spelling and 1,497 are respelled |
| Respellings with one extra letter / two / three | 1,428 / 56 / 14 |
| Units whose English changed | 3,968 |
| Full names whose English changed (including the 200 city repairs) | 5,108 |

`glossary/sound_alikes.tsv` lists every core with its spelling, whether it is the normal one, how many names use it, and the normal spelling it belongs to. The pair decided earlier by the user (怡致 "Yizhi", 宜致 "Yiizhi") stays at the top.

**What remains shared after this step.** 736 English names are still shared by different Chinese names. 409 are recognised by the simple test as same meaning. The other 327 were read through by Claude in the list: they are same-meaning cases the simple test does not recognise (堂 and 殿 both "Hall", 故居 and 旧居 both "Former Residence", 市 dropped, traditional and simplified forms of one name), generic names, and the 63 sets held back for hand correction. No count was made of each kind.

**Limits of this step.**

- Only names that collided as full names were treated. Two different Chinese spellings that share an English word but never produce the same full name are not in the table. One kind matters: a small business whose pinyin happens to equal a famous place, for example 北境民宿, which is "Beijing Guesthouse". Nothing collides with it, so it was not respelled.
- A core is found by removing type words from the end only. A sound-alike in the middle of a longer name (南京钟山宾馆) has a different core from 钟山宾馆 and keeps the normal spelling unless it collides itself.
- The removal of single-character type words makes some cores very short (华山 becomes 华 under the name word "Huashan"). The table is still correct, because the name word is recorded next to each core, but a core must always be read together with its name word.
- The 63 sets held back still collide.

What has to happen after the run:

- check every output file again centrally, and redo any batch that failed;
- put the units back together into full names;
- collect the skipped units and their notes for discussion;
- find every case where two different Chinese units received the same English spelling, separate the same-meaning cases (allowed) from the sound-alike cases, and bring the sound-alikes to the user;
- spot-check quality by sampling.

## Step 12. Glossary of keywords and categories

Requested by the user on 2026-10-13: list every keyword and category that appears in the benchmark, once each, translate each one, and keep the result as a glossary for replacing them later. This step is separate from the place names of steps 2 to 11.

### 12a. Collecting the keywords

Script: `translation/build_keyword_inventory.py`. Output: `translation/keywords.tsv` (one row per keyword: the Chinese, the groups it belongs to, and how often it occurs in each).

A keyword here is a value from a fixed vocabulary: a category, a type, a class, a tag. Place names and free sentences are not keywords. The script reads these sources:

| Source | Groups collected |
|---|---|
| Task dataset (`GroupTravelBench/datas/test.jsonl`) | transport modes (4), hotel types (13), attraction categories (71), food categories (155), group names (22), group tags (44), roles (49), trip lengths (6) |
| Place metadata (`all_poi_by_city.json`) | the six category fields: `custom_category` (1,165), `mini_category` (715), `small_category` (38), `sub_category` (318), `mid_category` (120), `big_category` (22). A field holding several values joined by a comma is split into its values |
| Recorded place searches | the category on each result line (1,044), the category in along-route results (30) |
| Recorded place details | the category line (560), the ranking list a place is on (115), the short labels (13), the word after the rating (2) |
| Recorded trains and flights | train types (4), seat classes (9), airlines (40), aircraft (46), aircraft sizes (3), fare classes (31) |
| Recorded weather, geocoding, routes | weather conditions (15), wind directions (9), geocoding levels (14), route modes (6), road types (11), traffic condition (1) |
| Code | the five-step scale the LLM judge answers with (5) |

Most keywords belong to several groups, so the counts overlap. In total there were **1,654 unique keywords** at this step (1,657 after step 14).

Cleaning done by the script, each case logged in `translation/work/keyword_repair_log.tsv`:

- **Damaged text.** 951 damaged spellings (the same kind of damage as in step 8) were repaired with the same exact byte reversal and counted under the repaired keyword. Almost all are in the recorded search results and place details. **Three are in the task dataset itself**: the food preferences 中餐, 徽菜 and 湘菜 each appear in damaged form (5 occurrences in all). The dataset file has not been changed.
- **Damaged category followed by a stray character.** 7 damaged values in the place details end with one clean character that belongs to the next line of the record. The stray character was dropped.
- **A whole result line stored as the category** (for example "类别：快餐(typecode:050302)"). 8 values were cut down to the category word.

Left out, listed in `translation/work/keyword_dropped.tsv`: 3 metadata values that are a rating and not a category, and 5 values that are a bare type code with no category word.

### 12b. Translating

Files: `translation/work/keywords_en_1.txt` to `_4.txt`, one line per keyword in the form `Chinese = English ## optional note`. Claude (main session, Claude Opus) read all 1,654 keywords and wrote the English for each one by hand, under the same conditions as before: own knowledge only, no translation service, nothing looked up, no review by a Chinese speaker.

Rules followed:

- **One English per keyword, and a different English for every keyword.** This differs from the place names, where different Chinese words with the same meaning may share an English word. The scoring compares category words by exact match (`evaluation/group_utility.py` compares a user's preferred category with the place's `custom_category`), so two categories that shared an English word would be merged and scores could change. Where two keywords mean nearly the same thing, the less common one was given a slightly different wording, and the pair is named in the note column (39 notes). Examples: 旅馆 "Inn" and 客栈 "Traditional Inn"; 游乐园 "Amusement Park" and 游乐场 "Fairground"; 浙菜 "Zhejiang Cuisine" and 浙江菜 "Zhejiang Local Cuisine"; 公务舱 "Business Class" and 商务舱 "Executive Class". **Confirmed by the user on 2026-10-13:** category words that are different in Chinese must be different and distinguishable in English.
- **Same word as the place-name glossary wherever possible.** 197 keywords are also in the place-name glossary; 186 have the same English. The 11 that differ are listed in `translation/work/keyword_vs_name_glossary.tsv`: 9 because the place-name glossary gives two keywords the same English, and 2 by choice (餐饮 "Dining" where names have "Catering", 滨江公园 "Riverside Park" where the name is "Binjiang Park").
- Cuisines are "X Cuisine", snacks "X Snacks", dishes with no English name keep their pinyin with a describing word ("Luosifen Noodles", "Hulatang Soup").
- Airlines and brands use their English name as far as Claude knew it. Aircraft keep their model code; only 空客, 波音 and 商飞 are translated (Airbus, Boeing, COMAC).
- Keywords that are already Latin letters or codes (KTV, SPA, ATM, aircraft codes such as 73F) are kept as they are.
- Full-width brackets and separators are written as their plain English forms.

### 12c. Merging and checking

Script: `translation/merge_keyword_glossary.py`. Output: `translation/glossary/keywords.tsv` with the columns `zh`, `en`, `groups`, `note`.

| Check | Result |
|---|---|
| Every keyword has exactly one English, and no English is given for an unknown keyword | Passed |
| No English is empty or still contains Chinese | Passed |
| No two keywords have the same English (capital letters ignored) | Passed |

### What this step did not do

- **Nothing has been replaced.** The glossary is a lookup table; no data file or code file was changed.
- **Not collected:** the free-form tags on places (about 2,000 different hotel feature tags in the search results and about 10,000 different tags in the place details, such as "family room" or "near the metro"), the lists of hotel facilities and discount groups in the place details, the "user impression" phrases, the keywords that agents typed into the search tool, and all sentence-like text in the code (tool descriptions, error messages, prompts, field labels such as "category:" and "rating:").
- City, station and airport names are place names and are still untranslated.

### Things to know before replacing

- A keyword must be replaced only where it stands as a whole value. Many keywords are contained in others (川菜 inside 四川菜(川菜)), and three are a single character (the aircraft sizes 中, 小, 大).
- The hotel types, the excluded categories and the fallback categories are also written in the code (`utils/eval_util.py`), and the transport modes are named in the agent prompts. They must change together with the data.
- Three notes mark a point Claude was not sure of: the meaning of 门类 and of 车企站专用站, and the English name of 湖南航空. The user decided on 2026-10-13 that either reading is fine as long as it is used consistently, so the three stay as written: "Gate Types", "Automaker Dedicated Station", "Hunan Airlines".

## Step 13. Place tags: hotel features, facility lists, detail tags

Requested by the user on 2026-10-13, after step 12. The "user impression" phrases were deferred (see `TODO.md`).

### 13a. Collecting the tags

Script: `translation/build_tag_inventory.py`. Output: `translation/tags.tsv` (one row per tag: the Chinese, its groups, how often it occurs, and the English if the keyword glossary already has it).

| Group | Where it comes from | Unique tags |
|---|---|---|
| `search_feature` | the feature line of a hotel in the recorded search results | 740 |
| `detail_tag` | the tag line of a place detail | 9,942 |
| `hotel_feature` | the hotel-feature line of a place detail | 455 |
| `hotel_facility`, `hotel_service`, `special_policy` | the three short hotel lines of a place detail | 19, 180, 9 |
| `facility_group`, `facility` | the facility list of a place detail: group headings and items | 27, 313 |
| `discount_group`, `discount_value` | the ticket-discount list of a place detail: who it is for and what it is | 1,112, 251 |

Many tags are in several groups. In total there are **12,329 unique tags**; 228 of them are already in the keyword glossary and keep that English. About two thirds of the tags occur only once: most detail tags are free phrases (a signature dish, a praise phrase), not a fixed vocabulary.

Cleaning, logged in `translation/work/tag_repair_log.tsv` and `tag_dropped.tsv`:

- 2,071 damaged spellings were repaired by the exact byte reversal of step 8 and counted under the repaired tag. For a few, the last byte of the text had been lost; these were accepted only when exactly one existing clean tag completes them.
- A shortened list ends with "and others (N items)"; that ending is not a tag and is cut off.
- 17 values in the hotel-service line are bare numbers and were left out.

### 13b. Translating

Script: `translation/build_tag_batches.py` sorts the 12,101 tags that still need English by their text, so that similar tags sit together, and cuts them into 13 files of 1,000 (`translation/work/tags/batches/01.tsv` to `13.tsv`).

Guide: `translation/TAG_TRANSLATION_GUIDE.md`, written by Claude. Main points: translate the meaning briefly, as a tag; use the keyword glossary for any word it contains; keep different Chinese tags different in English where a small faithful difference exists; dishes by ingredients and method unless they have a known name; place names inside a tag in pinyin; a Chinese discount such as 8折 is written the plain English way (20% off); leave a tag empty with a note when unsure.

Each batch is translated by a separate AI agent (Claude Opus, the same model as the main session), by hand, under the same conditions as before: own knowledge only, no translation service, nothing looked up, no review by a Chinese speaker. Each agent writes `translation/work/tags/out/NN.tsv`. `translation/check_tag_outputs.py` checks every output file: same ids in the same order, no Chinese left, every row translated or noted.

### 13c. Result (2026-10-13)

All 13 batches came back and pass `check_tag_outputs.py`. Each agent reported which rows it was less sure of; those rows carry a note in its output file.

Script: `translation/merge_tag_glossary.py`. Output: `translation/glossary/tags.tsv` (columns `zh`, `en`, `groups`, `source`, `note`).

| | Tags |
|---|---|
| In the tag glossary | 12,267 |
| of which taken from the keyword glossary | 228 |
| of which translated in the batches | 12,039 |
| Left empty by the translator, with the reason | 62 |
| Translated, with a note flagging a doubt or a choice | 417 |

**The 62 left empty** are in `translation/work/tags/untranslated.tsv`: 58 detail tags and 4 discount groups. Typical reasons: a regional dish the translator did not recognise, text cut off in the data, a probable typing slip in the Chinese, or a word with two meanings and no context (小米: millet or the Xiaomi brand).

**Same English for different Chinese.** `translation/work/tags/same_english.tsv` lists every English text that more than one Chinese text has, tags and keywords together. There are 157 such English texts (141 shared by two Chinese texts, 13 by three, 3 by four):

- 7 differ only in punctuation (a different kind of comma or bracket in the Chinese).
- 149 are different wordings of the same thing, most often the same words in a different order (招牌烤鱼 and 烤鱼招牌, both "Signature Grilled Fish"; 停车方便 and 方便停车, both "Convenient Parking").
- 1 is the same word in different capital letters (SPA, Spa, spa).

These were left as they are. The rule that different Chinese must have different English was set by the user for categories; whether it should also be enforced for these tags is an open question for the user.

**Tags that had the same English as a keyword** were corrected by hand by Claude, so that no tag shares its English with a category: 13 tags were given a different wording (`translation/work/tags/overrides.tsv`, for example 豫菜 "Yu Cuisine" next to the keyword 河南菜 "Henan Cuisine"), and one keyword was changed (直梯 from "Elevator" to "Vertical Elevator", so that the very common tag 电梯 keeps "Elevator").

**Weak spots the agents reported themselves:**

- Long runs of near-synonym praise tags (about the environment, the service, the taste, the portions). To keep them apart the agents chose between English adjectives somewhat arbitrarily, and different batches did not always choose the same adjective for the same Chinese word. The meaning is right; the exact word is a judgement call.
- Word choices were fixed across batches only for the batches started later (地道 "Authentic", 正宗 "Genuine", 口味 "Flavor", 口感 "Texture", 味道 "Taste", 鲜 "Savory", 麻辣 "Numbing-Spicy", 门票 "Admission Ticket" and a few more). The first seven batches each chose on their own; five of them reported the same choice for 地道 and 正宗.
- 龙虾 is written "Lobster" where it stands alone, although in many of these restaurants it means crayfish. The glossary keeps "Crayfish" for 小龙虾.
- Regional dishes with no English name are written in pinyin with a describing word, from the agent's own knowledge.
- Long discount groups with military and administrative wording are faithful but heavy.
- A glossary word sometimes does not fit inside a tag (中餐晚餐 means "lunch and dinner" there, not "Chinese Food"). The agents departed from the glossary in such cases and noted each one.

No sample of the tag translations has been read by Claude in the main session beyond a random 40, in which no mistake was seen. No error rate was measured.

### 13d. Review of the shared English texts (2026-10-13)

The user asked whether the Chinese tags that share an English text are the same thing written differently, or really different things. Claude read all 157 groups.

- **None of them is a category value.** Every category keyword (cuisine, hotel type, attraction category and so on) has its own English in the keyword glossary; the shared texts are all descriptive tags.
- **About 150 are the same thing written differently:** the same words in another order (招牌烤鱼, 烤鱼招牌), a different comma or bracket, a typing slip in the data (消费救援人员 for 消防救援人员), a variant character (炭烤, 碳烤), a digit or its word (8折, 八折), or two everyday words with one meaning (景色优美, 风景优美; 地方菜, 本地菜; 爬山, 登山).
- **6 were really different things** and were separated by hand: 卫生间 "Toilet" from 浴室 "Bathroom"; 酒水 (alcoholic drinks) from 饮料 (soft drinks); 河景 from 江景; 肉质新鲜 from 鲜肉; 非常干净 from 很干净; 民警 from 警官.
- **8 contained a category-like word that had lost its own English** and were corrected: 豫菜地道 had become "Authentic Henan Cuisine" although 豫菜 is "Yu Cuisine", and seven tags with 正宗 had been given "Authentic" (the word for 地道) and now have "Genuine".

All 14 corrections are in `translation/work/tags/overrides.tsv` with the reason. After them, 150 English texts are still shared by more than one Chinese tag; all are same-thing cases of the kinds listed above.

Nothing has been replaced in any data file.

## Step 14. Text in the code: prompts, tool descriptions, error messages

Requested by the user on 2026-10-13. Every Python file of `GroupTravelBench/group_travelbench/` (46 files) was copied to the same path under `TravelBookingBench/group_travelbench/`, and the Chinese text in the copies was translated. The original folder was not touched. The copies were taken from the current state of `GroupTravelBench/`, which already contains the booking-layer changes, not from the `baseline-original` tag.

### Who translated what

Four AI agents (Claude Opus, the same model as the main session), each given a group of files, the keyword glossary, and the same rules. 22 files contained Chinese and were translated; the other 24 had none and were copied unchanged.

| Agent | Files translated |
|---|---|
| Planning agent | `agents/multi_prompt.py` (five prompts), `agents/group_agent.py`, `__main__.py` |
| Tools | the ten tool files in `tools/`, `core/tools.py`, `simulators/tool_prompt.py` |
| Simulated users and core | `simulators/multi_prompt.py`, `simulators/multi_user_simulator.py`, `utils/multi_util.py`, `core/compromise_handler.py`, `core/multi_interaction.py` |
| Evaluation | `evaluation/llm_judge_prompt.py`, `evaluation/llm_judge.py`, `evaluation/plan_validity.py`, `evaluation/multi_eval.py`, `utils/eval_util.py` |

### Rules given to every agent

- Translate every Chinese string, docstring and comment faithfully. In prompts, keep every instruction, example and emphasis; add, drop or reorder nothing. Keep placeholders, JSON keys, field names and identifiers unchanged. Do not change program logic.
- Use the keyword glossary's English, exactly, for every keyword (transport modes, hotel types, cuisines, categories, the judge's rating scale).
- Example cities are written in pinyin with 市 dropped ("Beijing", "Xi'an"); well-known attractions use their English name.
- Where code reads text that another part produces, translate both sides the same way. Where the other side is the data, keep the matching logic working and report it.
- Compile every file and list any Chinese left.

### Result

Script: `translation/check_code_translation.py`. All 46 copies compile. The original has 943 lines containing Chinese; the copies have 23, all left on purpose (listed below).

Wording fixed across files:

- Section headers written 【…】 in Chinese are written in square brackets, for example "[Important Reminder]".
- The judge's scale is "Very Poor", "Poor", "Average", "Good", "Excellent", and the answer prefix 评级： is "Rating:".
- 强档 / 弱档 are "strong tier" / "weak tier"; 偏好表 is "preference table"; 妥协 is "compromise"; 分团 is "group split".
- Each repeated tool error message has one English wording used in every tool file, for example "Missing required parameter: 'X'" and "Parameter 'X' must not be empty".
- At this step keywords kept a capital on each word even inside a sentence. This was changed in step 15: keywords are lower case except names, in the glossary and in the code alike.

### Changes that go beyond translation

These were made by the agents so that English text can work; each is small and can be removed.

| File | Change | Why |
|---|---|---|
| `core/compromise_handler.py` | The pattern that reads a simulated user's "I give up this preference" marker also accepts an apostrophe, a space and a hyphen in the path | English city names such as "Xi'an" would not have been read. Chinese names still work. A translated city name must never contain a full stop, because the path is split on full stops |
| `utils/eval_util.py` | The rating parser matches whole words, ignoring capital letters, longest rating first | "Poor" is contained in "Very Poor"; a plain substring test would have misread it |
| `utils/eval_util.py` | The five Chinese rating words and the Chinese prefix are still accepted | So that an answer in Chinese, or an old result, is scored the same |
| `evaluation/plan_validity.py` | City names are compared after also removing " City", " District", " County", " Prefecture", " Autonomous Prefecture" | The Chinese rule removes 市, 区, 县 and so on before comparing; this is the English counterpart |
| `utils/eval_util.py` | The hotel types, the excluded categories and the fallback categories are now the glossary's English words | They are compared with the place data by exact match |

### Chinese left on purpose (23 lines)

- `tools/get_adcode.py`: the Chinese endings of place names (省, 市, 区, 县 and others) and comment examples. This file checks a city name against `tools/adcode.txt`, a list of Chinese place names that has not been translated.
- `evaluation/plan_validity.py`: the Chinese endings removed from city names before comparing.
- `utils/eval_util.py`: the Chinese rating words and prefix kept for old results.

### What does not work yet

The translated code matches the data only once the data is translated too. Until then the original in `GroupTravelBench/` is the runnable version.

- City names: the tools reject a city that is not in `tools/adcode.txt`, which is Chinese and was not copied. City names are still untranslated.
- Recorded tool results are looked up by the exact arguments of the call, so an English city or keyword finds nothing until the recorded arguments are translated the same way.
- Categories: the place metadata still has Chinese categories, so the English category constants match nothing yet.
- The field labels of the recorded results ("category:", "rating:", "coordinates:") are not in the code at all. They exist only in the recorded data and have not been translated.

### Three keywords added to the glossary

The agent prompt names the in-city transport values 公共交通, 骑车 and 地铁, which were not in the keyword glossary. They were added as "Public Transport", "Bike Riding" and "Metro" (the first two kept apart from 公交 "Public Transit" and 骑行 "Cycling"), and the prompt uses these words. The keyword glossary now has 1,657 entries.

### Points noticed in the original text

- Item 3 of the final-plan prompt breaks off in the middle of a sentence in the original. The translation breaks off at the same place.
- The simulated-user prompt named a preference field `category_pref.positiver`. It is a typing slip for `category_pref.positive`: that is the field's name in the dataset, and the next line of the prompt has `category_pref.negative`. At the user's request (2026-10-13) it was corrected in the translated copy. The original in `GroupTravelBench/` still has the slip.
- The judge prompt calls the same table "original preferences" in one place and "true preferences" in another, as the original does.

## Step 15. Capital letters

Decided by the user on 2026-10-13: only names and the first word of a sentence are capitalised; running text is lower case. Until then every glossary entry had a capital on each word ("High-Speed Rail"), and the translated prompts used that form inside sentences.

### 15a. The keyword and tag glossaries

A keyword or a tag is not a sentence, so it is now written entirely in lower case except for the names inside it: "high-speed rail", "Sichuan cuisine", "girlfriend A", "near Erhai Lake". A value therefore reads the same inside a sentence as on its own, and the exact comparison the scoring makes cannot fail on a capital letter.

Script: `translation/sentence_case.py`, used by both `merge_keyword_glossary.py` and `merge_tag_glossary.py` when they write the glossary. The hand-written English files and the agents' batch outputs keep the capitals they were written with; the change is made when the glossary is built.

Which words keep a capital is decided by `translation/glossary/proper_words.txt`, written by Claude by hand after reading the list of all 5,377 different capitalised words in the two glossaries:

| Section | Rule | Examples |
|---|---|---|
| names | always capitalised | Sichuan, Erhai, Boeing, Starbucks |
| adjectives | always capitalised; a place word after them is not | Tibetan, Cantonese, Buddhist, Ming |
| place words | capitalised only directly after a name | "Erhai Lake", but "lake view room" |
| direction words | capitalised only between a name and a place word | "Xi'an North Railway Station" |
| phrases | names made of ordinary words, written exactly | Forbidden City, West Lake, Hong Kong, Pizza Hut |

Not changed: words entirely in capitals (KTV, SPA, VIP, the A in "5A scenic area" and "girlfriend A"), and the airline and aircraft entries, which are names as a whole.

Dish names written in pinyin are treated as ordinary words and are lower case ("malatang", "luosifen noodles"). Pinyin names of places, brands and people keep their capital.

Weak spots: a place name that Claude did not recognise in the word list is now lower case, and a tag that begins with a name-like ordinary word may keep a capital it should not have. A random 120 of the tags that still contain a capital were read; the faults seen were corrected in the word list. No error rate was measured.

The checks of steps 12c and 13c ignore capital letters and still pass.

### 15b. The translated code

**Status on 2026-10-13: three agents are revising the capital letters in the translated code. Results will be added here.**

## What has not been done

- No full translation of all names exists yet. After the glossary pass (step 9), 10,208 names are in English. The rest are being translated by hand (step 11), which is still running.
- No name has been replaced in the recorded data, the place metadata, or the task dataset.
- The repaired forms of the damaged names (step 8) have been written into the place metadata (step 10) but not into the recorded search results and place details.
- City, station and airport names are not part of any inventory and have not been translated. Airline names are in the keyword glossary (step 12).
- The keyword glossary (step 12) has not been applied to any file.

## Known weaknesses

- **Unverified official names.** English names recalled from memory may differ from the name the place itself uses.
- **Pronunciation errors.** Some Chinese characters have more than one reading. A transliteration can pick the wrong one, especially for small local places.
- **Same pronunciation, different names.** Two different Chinese names can produce the same English spelling. One case has been handled with the doubled-letter rule in step 6a; more will appear when all names are processed and must be handled the same way.
- **Judgement calls.** Whether a name is translated by meaning ("Phoenix Mountain") or by sound ("Fenghuang Ancient City") was decided case by case, following common usage where Claude knew it. Related names may therefore not always match in this respect.
- **No independent review.** Nobody other than Claude has checked the glossary.

## How to reproduce

Run from `TravelBookingBench/`, after unpacking the data as in step 1:

```
python translation/build_place_inventory.py
python translation/analyse_name_parts.py
python translation/merge_glossary.py
python translation/repair_names.py
python translation/repair_metadata.py
python translation/translate_names_with_glossary.py
python translation/build_units.py
python translation/build_keyword_inventory.py
python translation/merge_keyword_glossary.py
```

The last two rebuild the keyword list and the keyword glossary of step 12 from the hand-written files `translation/work/keywords_en_*.txt`. The first two rebuild the inventory and the candidate lists. The third rebuilds the brand and well-known-place glossaries from the hand-written English files in `translation/work/` and re-runs the checks. The English names themselves are not regenerated by any script; they exist only as the hand-written files.

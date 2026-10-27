# Guide for translating place-name units by hand

You are translating Chinese place names (hotels, restaurants, attractions, shops, parks, streets and so on, all in mainland China) into English for a research benchmark. The person who owns the benchmark does not read Chinese, and the same English must be produced for the same Chinese everywhere, so follow these rules exactly.

## What you are given

A batch file, tab-separated, with a header row and these columns:

| Column | Meaning |
|---|---|
| `id` | The unit's identifier. Copy it unchanged. |
| `kind` | `main` = the main part of a name. `label` = text that sits inside round brackets after a main part (usually a branch, a gate, or a status). |
| `chinese` | The text to translate. |
| `place_type` | A hint for main parts: `food`, `hotels`, `attractions`, `unknown`, or empty. |
| `example` | One full name that contains this unit, for context only. Translate only the `chinese` column. |

Each unit is translated as a whole. Do not skip rows and do not merge rows.

## What you write

One output file, tab-separated, with this header row and exactly one row per input row, in the same order:

```
id	english	note
```

- `english`: your translation. Leave it empty if you skip the unit.
- `note`: empty when you are confident. If you are not sure, leave `english` empty and say in a few words why (see "When to skip").

The English must contain no Chinese characters.

## How to translate

1. **Use an established English name if you know one.** For example 肯德基 is "KFC", 外滩 is "The Bund", 布达拉宫 is "Potala Palace". Only use a name you are confident is the real one; do not invent an "official" name.
2. **Otherwise, translate the words that have a meaning and write the proper-name part by pronunciation.**
   - Type words are translated: 酒店 Hotel, 民宿 Guesthouse, 火锅 Hot Pot, 博物馆 Museum, 公园 Park, 路 Road, 店 Branch (in a label) or Shop (in a main part).
   - Describing words are translated when they are clearly describing: 小 Small, 新 New, 老 Old, 国家 National, 滨江 Riverside.
   - The proper-name part is written in pinyin without tone marks, joined into one word per name and capitalised: 悦庭居 → "Yuetingju", 廖厝 → "Liaocuo". Use an apostrophe where pinyin needs one (Xi'an, Chang'an).
   - Place names of cities, districts, counties and towns are pinyin: 常州 Changzhou, 浏阳 Liuyang. Add the type word when the Chinese has it: 明溪县 Mingxi County, 礼纪镇 Liji Town.
   - Example: 西羌阁民宿 → "Xiqiangge Guesthouse". 廖厝村小公园 → "Liaocuo Village Small Park". 长沙麓野酒店 → "Changsha Luye Hotel".
3. **Use the glossary for every word it contains.** The glossary files are listed below. A word in the glossary must be translated exactly as the glossary has it, every time. Different Chinese words with the same meaning may share one English word (酒店, 宾馆 are both "Hotel"); that is intended.
4. **Geographic features in names:** translate the feature word and keep the name in pinyin: 天明山 → "Tianming Mountain", 龙泉湖 → "Longquan Lake", 大渡河 → "Dadu River". Exception: if a famous place has an established form in the glossary or in common English use (Huangshan, Mount Wutai, West Lake), use that form.
5. **饭店** means "Hotel" for a lodging and "Restaurant" for an eating place. Use `place_type` and the rest of the name to decide; if you cannot tell, skip it.
6. **Brackets, dots and dashes** inside a unit stay where they are. Latin letters and digits already in the text are kept as they are.
7. **Capitalise each word**, except short joining words (of, and, the, by, in).
8. **Labels:** a branch label reads "… Branch": 火车站店 → "Railway Station Branch", 中山路店 → "Zhongshan Road Branch", 万达广场店 → "Wanda Plaza Branch". Gates: 东门 → "East Gate", 2号门 → "Gate 2". Status: 暂停营业 → "Temporarily Closed".

## Fixed choices (so that every translator produces the same English)

These settle the cases where two reasonable translators would differ. Follow them even where another choice would read slightly better.

1. **Business names are always written by pronunciation.** For a hotel, guesthouse, restaurant or shop, the proper-name part is pinyin even when it is made of ordinary words: 香樟树民宿 → "Xiangzhangshu Guesthouse", 紫月亮酒店 → "Ziyueliang Hotel", 四季 in a small lodging → "Siji". Only the type word and clearly describing words are translated. Exception: brands in the glossary and international brands you are sure of.
2. **International and well-known brands not in the glossary** use their real English name when you are sure of it (Hilton, Marriott, Crowne Plaza, InterContinental, Kempinski, Ramada, Novotel, Vanke, Poly, Country Garden and the like). Keep the Chinese word order and still translate the type word as the glossary has it (大酒店 → "Grand Hotel").
3. **Roads, streets, alleys and housing estates** keep their name in pinyin and translate only the last word: 农业路 → "Nongye Road", 公园路 → "Gongyuan Road", 人民路 → "Renmin Road", 中山路 → "Zhongshan Road". Compass words inside road names are translated as the glossary has them (中山东路 → "Zhongshan East Road").
4. **Institutions are translated by meaning:** 农业大学 → "Agricultural University", 人民医院 → "People's Hospital", 第六中学 and 六中 → "No. 6 Middle School". Expand an abbreviation only if you are sure what it stands for; otherwise write it in pinyin.
5. **Address numbers:** a number followed by 号 after a road or estate name is an address: 农中路522号店 → "Nongzhong Road No. 522 Branch". A number followed by 号店 with nothing before it is a branch number: 2号店 → "No. 2 Branch".
6. **市 directly after a city name is dropped:** 兰州市博物馆 → "Lanzhou Museum". 县, 区, 镇, 乡, 村 are kept: County, District, Town, Township, Village.
7. **广场** is "Plaza" inside a label and for shopping centres, and "Square" for a public square or in the main part of an attraction name, except where a glossary file gives the whole name.
8. **总店 and 旗舰店** are "Main Branch" and "Flagship Branch" wherever they appear.
9. **Tibetan, Mongolian, Uyghur and other non-Han place names** use the established English form only for well-known places you are sure of (Lhasa, Shigatse, Hohhot, Urumqi, Kashgar, Barkhor Street, Labrang). Everything else is pinyin of the Chinese characters.
10. **Latin text already in the name is kept exactly as it is.** If the Chinese next to it is only the same word written in Chinese, still write the Chinese part in pinyin and keep both: 披萨妈妈PIZZA MAMA → "Pisamama PIZZA MAMA".
11. **Separators:** write 丨, ｜ and │ as "|", and ・ and • as "·". Other punctuation stays as it is.
12. **Attractions and natural features** follow rule 4 of "How to translate": feature word translated, name in pinyin, unless the glossary or common English use has an established form.

## Mistakes made in earlier batches (do not repeat them)

1. **Translate only the `chinese` column.** The `example` column is a full name that usually carries a bracketed branch label, such as "(Zhongshan Road Branch)". That label is a different unit. If the `chinese` text has no round bracket, your English must have none either (unless a glossary name itself contains one).
2. **Never skip a unit because it sounds like another name.** Write it in plain pinyin like any other name and leave the `note` empty. Sound-alikes are found later by a check over the whole list. The only exception is the decided pairs in `sound_alikes.tsv`.
3. **Check every unit against `known_places.tsv` and `brands.tsv`.** These files are large. You may search them (for example with a grep or a small lookup script that only lists matches) instead of reading them line by line, but you must look up every unit: if the unit is one of the entries, or begins with one, use that entry's English exactly. Example: 清明上河园3号停车场 begins with 清明上河园, which the glossary gives as "Millennium City Park", so the unit is "Millennium City Park No. 3 Parking Lot".
4. **Type words are always translated, never written by sound:** 烧烤 is "Barbecue", not "Shaokao"; 宾馆 is "Hotel", not "Inn" or "Guesthouse".
5. **Pinyin of a name is joined into one word** ("Maji", "Yanpindao"), not split into syllables ("Ma Ji", "Yanpin Dao"). A surname plus given name of a person is written as two words ("Wei Zhengmin").
6. **Finish the whole file.** Do not stop partway and do not write placeholder notes such as "not translated yet". If you truly cannot finish, say so in your summary and report that the check did not pass.

## Sound-alike rule

Two different Chinese names must not be given the same English spelling just because they are pronounced the same. You cannot check this across the whole list, so do not try to resolve it yourself. Only apply the pairs already decided in `glossary/sound_alikes.tsv`:

- 怡致 is always "Yizhi".
- 宜致 is always "Yiizhi".

## When to skip

Leave `english` empty and write a short note when:

- you cannot tell how a character is pronounced in this name, or it is a rare character you do not recognise;
- you cannot tell where the proper name ends and the meaningful words begin, and the two readings would give clearly different English;
- the text looks damaged, cut off, or is not a place name;
- you suspect there is an established English name but do not know it, and a wrong guess would matter (for example a famous attraction);
- 饭店 or another two-meaning word cannot be decided.

Do not skip merely because a name is obscure. A small local restaurant with no English name should simply be written by pronunciation plus its type word. Skipping is for real doubt.

## Glossary files (read all of them before you start)

All are in `translation/glossary/`, Chinese on the left and English on the right:

- `type_words.tsv`: type words such as hotel, hot pot, museum, park.
- `labels.tsv`: bracketed labels and the words they are built from.
- `brands.tsv`: chains and brands. If a unit begins with one of these, use its English.
- `known_places.tsv`: well-known places. If a unit is or begins with one of these, use its English.
- `sound_alikes.tsv`: the decided sound-alike pairs.

## Before you finish

Check that your output file has exactly as many data rows as the batch file, with the same ids in the same order, and that no `english` cell contains Chinese characters.

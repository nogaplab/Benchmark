# Guide for translating place tags by hand

You are translating short Chinese tags into English for a research benchmark about travel planning in mainland China. The tags come from recorded search results and place-detail pages for hotels, restaurants and attractions. The person who owns the benchmark does not read Chinese, and each tag will later be replaced by your English everywhere it occurs, so follow these rules exactly.

## What you are given

A batch file, tab-separated, with a header row and these columns:

| Column | Meaning |
|---|---|
| `id` | The tag's identifier. Copy it unchanged. |
| `zh` | The tag to translate. |
| `groups` | Where the tag occurs (see below). A hint for the meaning; do not translate it. |

The groups:

| Group | What it is |
|---|---|
| `search_feature`, `hotel_feature` | A feature of a hotel ("family room", "near the airport") |
| `detail_tag` | A short tag on a place: a feature, a praise phrase, a signature dish, an activity |
| `hotel_facility`, `hotel_service`, `facility` | A facility or service of a hotel or place |
| `facility_group` | The heading of a group of facilities ("Front Desk Services") |
| `special_policy` | A policy of a hotel |
| `discount_group` | Who a ticket discount is for ("Active-Duty Military") |
| `discount_value` | What the discount is ("Free", "Half Price", "Ticket Free, Cable Car Not Included") |

## What you write

One output file, tab-separated, with this header row and exactly one row per input row, in the same order:

```
id	en	note
```

- `en`: your translation. It must contain no Chinese characters.
- `note`: empty when you are confident. If you are not sure of the meaning, leave `en` empty and say in a few words why. Do not guess.

## How to translate

1. **Translate the meaning, briefly.** A tag stays a tag: 位置超好 → "Great Location", 近地铁 → "Near Metro", 可订包间 → "Private Rooms Bookable", 免费停车 → "Free Parking", 分量足 → "Generous Portions". Do not turn a tag into a full sentence unless the Chinese is one.
2. **Capitalise each word**, except short joining words (of, and, the, by, in, for, with, to). (Note added later: since 2026-10-13 the finished glossary is written in lower case except names; `translation/sentence_case.py` makes that change when the glossary is built, so a translator's capitals do not matter.)
3. **Use the keyword glossary** (`translation/glossary/keywords.tsv`, columns `zh` and `en`). Read it in full before you start. When a tag contains a word from it (a cuisine, a category, a seat class, a hotel type), use the glossary's English for that word: 杭帮菜 is "Hangzhou Cuisine", 火锅 is "Hot Pot", 民宿 is "Guesthouse".
4. **Different Chinese, different English, where it comes naturally.** Do not flatten two different tags into the same English when a small, faithful difference exists: 干净卫生 → "Clean and Hygienic", 卫生干净 → "Hygienic and Clean"; 服务好 → "Good Service", 服务很好 → "Very Good Service", 服务超好 → "Excellent Service". Do not invent a difference in meaning that is not there.
5. **Dishes.** Translate a dish by its ingredients and cooking method: 清炖羊肉 → "Clear-Stewed Mutton", 泡椒牛蛙 → "Pickled Pepper Bullfrog". A dish with a well-known English or pinyin name keeps it: 锅包肉 → "Guobaorou", 小笼包 → "Xiaolongbao", 麻婆豆腐 → "Mapo Tofu".
6. **Place names and brand names inside a tag** are written in pinyin without tone marks, one word per name (洛阳本地老字号 → "Luoyang Local Time-Honored Brand"), unless you are sure of an established English name (West Lake, The Bund, Disney).
7. **Lines of poetry, slogans and slang** are translated by their meaning: 山路十八弯 → "Winding Mountain Road with Eighteen Bends".
8. **Digits, Latin letters and symbols** already in the tag are kept as they are, and amounts keep their number: 30元 → "30 Yuan", 24小时热水 → "24-Hour Hot Water". The one exception is a Chinese discount, which counts the share that is paid: 8折 means 20% off, 5折 means 50% off. Write it the plain English way: 门市价8折 → "20% Off Listed Price".
9. **Separators** inside a tag (`/`, `、`, `，`, `;`) stay in the same places, written as `/`, `,`, `,`, `;`.
10. **The ending `_套餐`** marks a package deal and is written `_Package`, whatever stands before it: 游船_套餐 → "Boat Tour_Package".
11. **A note next to a translation is allowed.** If you translated a tag but want to flag a doubt or a deliberate departure from the glossary, fill both `en` and `note`.
12. **Discount groups** are kinds of people: 现役军人 → "Active-Duty Military", 退役军人 → "Veterans", 残疾人 → "People with Disabilities", 离休干部 → "Retired Senior Cadres", 三属 → "Families of Martyrs and Fallen Soldiers", 导游 → "Tour Guides", 记者 → "Journalists".

## How to work

- Translate by hand, yourself, one tag at a time. Do not use a translation service, a dictionary library, a script that generates the English, or the internet. A script may be used only to read the batch and to check your finished file.
- Work through the whole file. Do not stop early; a row left empty without a note is a failure.
- Keep any helper files in the scratch folder you are given, not in the project.
- When you are done, check your file: the same ids in the same order as the batch, no Chinese in `en`, and every row either translated or noted.
- In your final message, say how many tags you translated, how many you left empty with a note, and anything in the guide that was unclear. Be frank about any part of the batch you did less carefully.

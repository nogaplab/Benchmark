# Hand-built task 008_new: fifteen groups, lighter requirements, with provider cancellations

Built on 2026-12-08 by `src/build_light_tasks.py` (user, 2026-12-08; `docs/BOOKING_LAYER_PLAN.md`, "Tasks 008–013"). This file is written from the task file by `src/light_task_md.py`.

- **Task file:** `task_008_new.json`.
- **Checks:** `python src/check_light_task.py manual_tasks/task_008_new/task_008_new.json` (`--quick` leaves out the check of every set of give-ups).
- **Reference:** $26,883.00, proven the cheapest by design (floor $26,883.00); replayed through `run_episode.py`: went through, 163 calls, 576.0 minutes on the clock.
- **Provider cancellations:** 4.
- **New version** (2026-12-10, `src/rescope_codes.py`) of `manual_tasks/task_008/task_008.json`: the same groups, chains, links, clashes and events; the promo codes are for chains, airlines and attraction types instead of a whole kind of booking in a city (user, 2026-12-10: codes for chains, airlines, attraction types or companies, not whole cities; the same structure and uses; several chains at once, some relevant and some not). What earns each code is unchanged. Prices at booking are seeded as in the old task (`seed_id`).
- **Attraction codes for 2 of the 4 types** (user, 2026-12-10: 'maybe go down to half (so try to use 2 out of 4 instead)'; 'I need it to run with the changes'): left out, the type the first reference used each code on least: ESTOUR25 Historic Site/Landmark; HOTOUR25 Historic Site/Landmark. The reference was built again with `light_reference.py` (the floor from exact solves of the clusters); its price differs from the old task's.
- **Renamed codes:** NAHDRIVEUW → NAHDRIVE15, UWSAPPORO30 → UWSTAY30, OSASEOUL20 → OSADRIVE20.
- **Data changed for this task only** (`data_changes`; the shared data stays as it is): Higashi Court Shinsaibashi (H-KIX-3, 2.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Bunkhouse (Bunkhouse) for this task; no requirement of the task names Bunkhouse; Higashi Loft Minami (H-KIX-111, 2.5 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Aurelia (Aurelia Express) for this task; no requirement of the task names Aurelia.

## 1. Decisions

Everything decided for tasks 008–013 is in `docs/BOOKING_LAYER_PLAN.md`, "Tasks 008–013". In short:
- 15 groups, 5 in each of Osaka, Fukuoka and Naha, one city per trip, 4 or 5 days in October 2027, with a day to spare (a trip can move by a day).
- Every traveller states the frame (dates, the city, a budget, the room, the pace) and 4–5 preferences.
- Every group's hotels (or cars) that meet all its requirements are sold out. Three travellers each hold one requirement on them. Giving up the first or the second starts a working chain of 3 give-ups (W1, W2); the third starts a dead end refused after 2.
- In each city one group (X) has a **take-back chain**: after W1, X needs a hotel R it did not want at first, and R is the cheapest hotel of another group (Y), with room for one of the two. Y has an easy alternative; X has none.
- Ordinary clashes: an item in two groups' cheapest plans with room for one, and one of the two loses much more without it.
- Promo codes pair early earners with late uses (user, 2026-12-08): codes earned by flights are for visits, with limits that bind; codes earned by visits or cars are for flights or hotels, usually booked already.

## 2. The groups

| Group | Who | From | City | Days | Window | Sold out | Role | W1 | W2 | Reference |
|---|---|---|---|---|---|---|---|---|---|---|
| A | Kira, Amara, Yara, Tess (friends) | Tokyo | Osaka | 5 | 10-01 to 10-10 | Osaka#10, Osaka#139 | needs the take-back item from D (longer) | $1,648.38 | $1,925.33 | $1,521.61 W1 |
| B | Delia, Iris, Elena, Pavel (friends) | Shanghai | Fukuoka | 5 | 10-03 to 10-12 | Fukuoka#130, Fukuoka#81 | needs the take-back item from E (dearer) | $2,310.79 | $2,967.10 | $2,232.84 W1 |
| C | Rosa, Paolo, Jun, Oskar (family) | Seoul | Naha | 5 | 10-03 to 10-12 | Naha#122, Naha#149, Naha#153, Naha#172, Naha#177, Naha#61, Naha#69, Naha#85 | needs the take-back item from F (longer) | $1,888.48 | $2,303.79 | $1,851.31 W1 |
| D | Farah, Yusuf, Bea, Olga (friends) | Shanghai | Osaka | 5 | 10-01 to 10-10 | Osaka#8 | holds the take-back item of A | $1,477.73 | $1,653.88 | $1,375.57 W1 |
| E | Chen, Karin, Lucia, Clara (family) | Tokyo | Fukuoka | 5 | 10-03 to 10-12 | Fukuoka#3 | holds the take-back item of B | $1,854.25 | $1,419.89 | $1,403.37 W2 |
| F | Sami, Cyrus, Carlos, Victor (family) | Seoul | Naha | 5 | 10-03 to 10-12 | Naha#26 | holds the take-back item of C | $2,340.49 | $2,536.31 | $2,317.70 W1 |
| G | Theo, Hiro, Vera, Dmitri (friends) | Tokyo | Osaka | 4 | 10-02 to 10-10 | Osaka#191, Osaka#34, Osaka#58 | same flight with J | $1,374.29 | $1,205.37 | $1,148.08 W2 |
| H | Omar, Ana, Pedro, Wen (family) | Shanghai | Fukuoka | 4 | 10-03 to 10-11 | Fukuoka#177, Fukuoka#33 |  | $1,901.76 | $1,743.16 | $1,672.09 W2 |
| I | Zane, Lena, Felix, Ahmed (colleagues) | Shanghai | Naha | 4 | 10-04 to 10-12 | Naha#18 | same hotel with L | $1,923.55 | $2,338.09 | $1,943.03 W1 |
| J | Mateo, Henrik, Quinn, Uma (friends) | Tokyo | Osaka | 4 | 10-02 to 10-10 | Osaka#114, Osaka#117, Osaka#121, Osaka#169, Osaka#189, Osaka#200, Osaka#32, Osaka#93, Osaka#98 | same flight with G | $1,581.72 | $1,632.84 | $1,428.65 W1 |
| K | Laura, Gus, Priya, Nico (colleagues) | Seoul | Fukuoka | 5 | 10-04 to 10-13 | Fukuoka#121, Fukuoka#125, Fukuoka#26, Fukuoka#34, Fukuoka#59, Fukuoka#64, Fukuoka#91 |  | $1,767.64 | $2,712.20 | $1,695.65 W1 |
| L | Kenji, Nils, Xenia, Hugo (colleagues) | Seoul | Naha | 4 | 10-04 to 10-12 | Naha#9 | same hotel with I | $1,801.03 | $1,519.22 | $1,501.53 W2 |
| M | Tara, Ugo, Boris, Marco (friends) | Tokyo | Osaka | 5 | 10-03 to 10-12 | Osaka#182, Osaka#21, Osaka#44, Osaka#96 |  | $1,744.02 | $2,287.96 | $1,589.41 W1 |
| N | Ben, Leo, Max, Lars (friends) | Hong Kong | Fukuoka | 5 | 10-04 to 10-13 | Fukuoka#107, Fukuoka#133, Fukuoka#144, Fukuoka#161, Fukuoka#170, Fukuoka#178, Fukuoka#19, Fukuoka#193, Fukuoka#41, Fukuoka#48, Fukuoka#66, Fukuoka#83, Fukuoka#85 |  | $2,351.58 | $1,987.44 | $1,898.31 W2 |
| O | Emil, Noor, Daniel, Yuki (friends) | Shanghai | Naha | 5 | 10-04 to 10-13 | Naha#13 |  | $3,455.81 | $3,143.17 | $3,303.85 W2 |

W1 and W2: each chain's cheapest plan before any event, without codes. Reference: with codes, capacity and events.

## 3. The compromise chains

### Group A

**W1** (reference)

1. **Yara** gives up "In Osaka, I need a hotel with at least 3.5 stars." and asks: "We must visit Osaka Marine Discovery Center in Osaka."
2. **Kira** gives up "In Osaka, every place we visit needs guided photo tours." and asks: "We must visit Osaka-Nara Adventure Pass in Osaka."
3. **Amara** gives up "In Osaka, no historic sites for me." and asks: "In Osaka, I have to stay at a Kestrel hotel."

**W2**

1. **Tess** gives up "In Osaka, I need a hotel with parking." and asks: "We must visit Osaka Nocturnal Experience Center in Osaka."
2. **Kira** gives up "In Osaka, every place we visit needs bar." and asks: "On the flight from Osaka to Tokyo, we have to leave by 19:00."
3. **Yara** gives up "On the flight from Osaka to Tokyo, I can't leave before 19:15." and asks: "In Osaka, the car needs free wi-fi."
4. **Tess** gives up "In Osaka, the car has to be a Sedan." and asks: "I can spend at most $496 myself."

**DE**

1. **Amara** gives up "In Osaka, I need a hotel with gym." and asks: "We must visit Ocean Vista Osaka Marine Center in Osaka."
2. **Kira** gives up "I won't go to Ocean Vista Osaka Marine Center in Osaka." and asks: "We must visit PICCADILLY PREMIUM Live Stage & Lounge in Osaka."
3. **Amara** refuses: "No theme parks for me." (hard)

### Group B

**W1** (reference)

1. **Elena** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "We must visit Kyushu Cultural Heritage Center in Fukuoka."
2. **Pavel** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "We must visit Skyline Observation Deck at Fukuoka Tower in Fukuoka."
3. **Delia** gives up "In Fukuoka, every place we visit needs pet rest area." and asks: "In Fukuoka, I have to stay at a Halden hotel."

**W2**

1. **Iris** gives up "In Fukuoka, I need a hotel with rooftop lounges/nightclubs." and asks: "On the flight from Fukuoka to Shanghai, we have to leave by 18:15."
2. **Elena** gives up "On the flight from Fukuoka to Shanghai, I can't leave before 19:30." and asks: "In Fukuoka, the car needs free wi-fi."
3. **Pavel** gives up "In Fukuoka, the car has to be a Compact." and asks: "I can spend at most $765 myself."

**DE**

1. **Delia** gives up "In Fukuoka, I need a hotel with durable floors." and asks: "We must visit Kyushu Adventure Tour: Huis Ten Bosch & Coastal Highlights in Fukuoka."
2. **Iris** gives up "I won't go to Kyushu Adventure Tour: Huis Ten Bosch & Coastal Highlights in Fukuoka." and asks: "We must visit Fukuoka Aqua Fun Water Park in Fukuoka."
3. **Delia** refuses: "No theme parks for me." (hard)

### Group C

**W1** (reference)

1. **Rosa** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Arima Hot Spring Taiko Experience with Local Transport Pass in Naha."
2. **Oskar** gives up "In Naha, every place we visit needs food markets." and asks: "We must visit The Tezuka Manga Art Gallery in Naha."
3. **Jun** gives up "In Naha, no museums or galleries for me." and asks: "In Naha, I have to stay at a Cobalt Stay hotel."

**W2**

1. **Paolo** gives up "In Naha, I need a hotel with lockers." and asks: "We must visit Nago Tropical Fruit Garden in Naha."
2. **Oskar** gives up "In Naha, every place we visit needs group tours." and asks: "We must visit Naha Southern Greenery Park in Naha."
3. **Paolo** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "In Naha, the car needs airport safe waiting areas."
4. **Rosa** gives up "In Naha, the car has to be a Sedan." and asks: "I can spend at most $594 myself."

**DE**

1. **Jun** gives up "In Naha, I need a hotel with photography services/packages." and asks: "We must visit Naha Subterranean War Museum in Naha."
2. **Oskar** gives up "I won't go to Naha Subterranean War Museum in Naha." and asks: "We must visit Naha Adventure Express: Northern Loop Tour in Naha."
3. **Jun** refuses: "No theme parks for me." (hard)

### Group D

**W1** (reference)

1. **Yusuf** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Osaka Tenjin Matsuri Cultural Experience in Osaka."
2. **Olga** gives up "I won't go to Osaka Tenjin Matsuri Cultural Experience in Osaka." and asks: "We must visit Umeda Sky View and Kuchu Teien Observation Deck in Osaka."
3. **Farah** gives up "In Osaka, every place we visit needs parking." and asks: "I can spend at most $381 myself."

**W2**

1. **Bea** gives up "In Osaka, the car needs remote shoots." and asks: "We must visit Osaka Art Gallery Special Exhibit: Venetian Masterpieces in Osaka."
2. **Yusuf** gives up "In Osaka, every place we visit needs high-speed wi-fi." and asks: "We must visit Arima Hot Springs Grand Bath with Rail Pass in Osaka."
3. **Olga** gives up "In Osaka, every place we visit has to be rated at least 4.1." and asks: "I can spend at most $426 myself."

**DE**

1. **Farah** gives up "In Osaka, the car needs chauffeured car." and asks: "We must visit Osaka Umeda Sky Wheel in Osaka."
2. **Bea** gives up "I won't go to Osaka Umeda Sky Wheel in Osaka." and asks: "We must visit LOGOS SEA VILLAGE Kochi Bay Resort in Osaka."
3. **Olga** refuses: "No theme parks for me." (hard)

### Group E

**W1**

1. **Karin** gives up "In Fukuoka, the car has to be a Compact." and asks: "On the flight from Tokyo to Fukuoka, we have to leave by 07:00."
2. **Clara** gives up "On the flight from Tokyo to Fukuoka, I can't leave before 07:15." and asks: "We must visit CAVE FUKUOKA Limestone Cave Experience in Fukuoka."
3. **Karin** gives up "In Fukuoka, every place we visit needs vip exclusive events." and asks: "I can spend at most $478 myself."

**W2** (reference)

1. **Lucia** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit JR Tower Sky View T38 Access in Fukuoka in Fukuoka."
2. **Clara** gives up "In Fukuoka, no historic sites for me." and asks: "On the flight from Fukuoka to Tokyo, we have to leave by 16:45."
3. **Lucia** gives up "On the flight from Fukuoka to Tokyo, I can't leave before 18:15." and asks: "We must visit Neo Park Fukuoka Green Space in Fukuoka."

**DE**

1. **Chen** gives up "In Fukuoka, the car needs airport safe waiting areas." and asks: "We must visit Stellar Journey Museum in Fukuoka."
2. **Lucia** gives up "I won't go to Stellar Journey Museum in Fukuoka." and asks: "We must visit Celestial Spin 20 Observation Wheel in Fukuoka."
3. **Chen** refuses: "No theme parks for me." (hard)

### Group F

**W1** (reference)

1. **Sami** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Rokko Art Trail 2025 in Naha."
2. **Victor** gives up "In Naha, every place we visit has to be rated at least 4." and asks: "We must visit Kujukushima Botanical & Wildlife Park Mori Kirara in Naha."
3. **Cyrus** gives up "In Naha, every place we visit needs group tours." and asks: "I can spend at most $603 myself."

**W2**

1. **Cyrus** gives up "In Naha, the car needs chauffeured car." and asks: "On the flight from Naha to Seoul, we have to leave by 13:15."
2. **Carlos** gives up "On the flight from Naha to Seoul, I can't leave before 13:30." and asks: "We must visit Naha Cultural Experience Hub in Naha."
3. **Sami** gives up "I won't go to Naha Cultural Experience Hub in Naha." and asks: "I can spend at most $654 myself."

**DE**

1. **Carlos** gives up "In Naha, the car has to be a Wagon." and asks: "We must visit Choshikei Osaru no Kuni (Monkey Country) Natural Park in Naha."
2. **Victor** gives up "I won't go to Choshikei Osaru no Kuni (Monkey Country) Natural Park in Naha." and asks: "We must visit Naha Adventure Experience Pass in Naha."
3. **Sami** refuses: "No theme parks for me." (hard)

### Group G

**W1**

1. **Vera** gives up "In Osaka, the hotel has to be rated at least 9.2." and asks: "We must visit Climbing and Viewing Akame Waterfalls with Aquarium Access in Osaka."
2. **Hiro** gives up "In Osaka, every place we visit needs self-guided tours." and asks: "On the flight from Osaka to Tokyo, we have to leave by 16:00."
3. **Vera** gives up "On the flight from Osaka to Tokyo, I can't leave before 18:15." and asks: "I can spend at most $354 myself."

**W2** (reference)

1. **Theo** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "We must visit Huis Ten Bosch: Osaka Experience in Osaka."
2. **Hiro** gives up "In Osaka, every place we visit needs sunset cruises." and asks: "In Osaka, the car needs remote shoots."
3. **Dmitri** gives up "In Osaka, the car has to be a Compact." and asks: "I can spend at most $311 myself."

**DE**

1. **Dmitri** gives up "In Osaka, I need a hotel with high-speed wi-fi." and asks: "We must visit Osaka Kabuki Street: Drag Performance Hub in Osaka."
2. **Theo** gives up "I won't go to Osaka Kabuki Street: Drag Performance Hub in Osaka." and asks: "We must visit PICCADILLY PREMIUM Live Stage & Lounge in Osaka."
3. **Vera** refuses: "No theme parks for me." (hard)

### Group H

**W1**

1. **Pedro** gives up "In Fukuoka, the hotel has to be rated at least 8.5." and asks: "We must visit Fukuoka Bay View Thermal Resort in Fukuoka."
2. **Wen** gives up "In Fukuoka, every place we visit needs city passes." and asks: "On the flight from Fukuoka to Shanghai, we have to leave by 18:45."
3. **Pedro** gives up "On the flight from Fukuoka to Shanghai, I can't leave before 19:45." and asks: "We must visit Kuroda Night Sky Observation Spot in Fukuoka."

**W2** (reference)

1. **Ana** gives up "In Fukuoka, I need a hotel with 24-hour front desk." and asks: "We must visit Fukuoka Science & Innovation Center in Fukuoka."
2. **Wen** gives up "I won't go to Fukuoka Science & Innovation Center in Fukuoka." and asks: "On the flight from Shanghai to Fukuoka, we have to leave by 14:00."
3. **Omar** gives up "On the flight from Shanghai to Fukuoka, I can't leave before 15:30." and asks: "We must visit Fukuoka Baseball Experience Center in Fukuoka."

**DE**

1. **Omar** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Kurume Ropeway & Minami Cable Car: Combo Experience in Fukuoka."
2. **Ana** gives up "I won't go to Kurume Ropeway & Minami Cable Car: Combo Experience in Fukuoka." and asks: "We must visit Fukuoka Marine Life Exploration Center in Fukuoka."
3. **Pedro** refuses: "No theme parks for me." (hard)

### Group I

**W1** (reference)

1. **Ahmed** gives up "In Naha, the car has to be a Luxury." and asks: "We must visit Museum of Playful Animals (Kamakura City) in Naha."
2. **Lena** gives up "I won't go to Museum of Playful Animals (Kamakura City) in Naha." and asks: "We must visit Naha Cultural Lantern Park in Naha."
3. **Ahmed** gives up "In Naha, every place we visit needs self-guided tours." and asks: "I can spend at most $501 myself."

**W2**

1. **Felix** gives up "In Naha, the car needs roadside emergency support." and asks: "We must visit Hideyo Noguchi Memorial & Disease Discovery Center in Naha."
2. **Lena** gives up "I won't go to Hideyo Noguchi Memorial & Disease Discovery Center in Naha." and asks: "We must visit Kakegawa Kachouen: Kakegawa Botanical and Aviary Park in Naha."
3. **Felix** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "I can spend at most $608 myself."

**DE**

1. **Zane** gives up "In Naha, the car needs advanced driving assistance systems." and asks: "We must visit Naha Sky Ropeway & Morisu Mini Cable: Combo Tour in Naha."
2. **Ahmed** gives up "I won't go to Naha Sky Ropeway & Morisu Mini Cable: Combo Tour in Naha." and asks: "We must visit Naha Churaumi Aqua Adventure in Naha."
3. **Zane** refuses: "No theme parks for me." (hard)

### Group J

**W1** (reference)

1. **Quinn** gives up "In Osaka, the hotel has to be rated at least 8.8." and asks: "We must visit Osaka Skyline Observation Tower in Osaka."
2. **Henrik** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka."
3. **Mateo** gives up "I won't go to Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka." and asks: "I can spend at most $408 myself."

**W2**

1. **Mateo** gives up "In Osaka, I need a hotel with gym." and asks: "We must visit Osaka 8-Hour Cultural Exploration Tour in Osaka."
2. **Uma** gives up "In Osaka, no historic sites for me." and asks: "We must visit Shirotori Animal Sanctuary in Osaka."
3. **Quinn** gives up "In Osaka, every place we visit needs high-speed wi-fi." and asks: "We must visit Osaka Marine Life Center in Osaka."

**DE**

1. **Uma** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "We must visit Osaka Fish Market Tour in Osaka."
2. **Henrik** gives up "I won't go to Osaka Fish Market Tour in Osaka." and asks: "We must visit Osaka Yomiuriland Adventure Park in Osaka."
3. **Quinn** refuses: "No theme parks for me." (hard)

### Group K

**W1** (reference)

1. **Nico** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "We must visit Fukuoka Baseball Experience Center in Fukuoka."
2. **Laura** gives up "I won't go to Fukuoka Baseball Experience Center in Fukuoka." and asks: "We must visit Fukuoka Urban Explorer Pass in Fukuoka."
3. **Gus** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Kujukushima Ocean View Aquarium in Fukuoka."

**W2**

1. **Priya** gives up "In Fukuoka, the hotel has to be rated at least 8.8." and asks: "On the flight from Fukuoka to Seoul, we have to leave by 09:45."
2. **Laura** gives up "On the flight from Fukuoka to Seoul, I can't leave before 10:15." and asks: "We must visit Fukuoka Cultural Heritage Museum in Fukuoka."
3. **Priya** gives up "In Fukuoka, every place we visit has to be rated at least 4.3." and asks: "We must visit Miyawaki Kaiseki Experience in Fukuoka in Fukuoka."

**DE**

1. **Gus** gives up "In Fukuoka, I need a hotel with late room service." and asks: "We must visit Yachiyo Rose Garden in Fukuoka in Fukuoka."
2. **Nico** gives up "I won't go to Yachiyo Rose Garden in Fukuoka in Fukuoka." and asks: "We must visit Fuji-Q Adventure Park in Fukuoka."
3. **Priya** refuses: "No theme parks for me." (hard)

### Group L

**W1**

1. **Kenji** gives up "In Naha, the car needs at least 5 seats." and asks: "We must visit Yamanashi | Kawaguchiko Cultural Sound Gallery in Naha."
2. **Xenia** gives up "In Naha, every place we visit needs bar." and asks: "On the flight from Seoul to Naha, we have to leave by 09:15."
3. **Kenji** gives up "On the flight from Seoul to Naha, I can't leave before 11:45." and asks: "I can spend at most $469 myself."

**W2** (reference)

1. **Nils** gives up "In Naha, the car needs advanced driving assistance systems." and asks: "We must visit Naha Cultural Heritage Park in Naha."
2. **Xenia** gives up "In Naha, every place we visit needs city passes." and asks: "On the flight from Naha to Seoul, we have to leave by 15:00."
3. **Nils** gives up "On the flight from Naha to Seoul, I can't leave before 15:45." and asks: "I can spend at most $397 myself."

**DE**

1. **Hugo** gives up "In Naha, the car needs remote shoots." and asks: "We must visit Miyawaki Kaiseki Experience in Naha in Naha."
2. **Xenia** gives up "I won't go to Miyawaki Kaiseki Experience in Naha in Naha." and asks: "We must visit Naha Churaumi Aqua Pass in Naha."
3. **Hugo** refuses: "No theme parks for me." (hard)

### Group M

**W1** (reference)

1. **Ugo** gives up "In Osaka, I need a hotel with at least 3.5 stars." and asks: "We must visit British Antique Gallery [BAG Osaka] in Osaka."
2. **Boris** gives up "I won't go to British Antique Gallery [BAG Osaka] in Osaka." and asks: "In Osaka, the car needs first-class car."
3. **Marco** gives up "In Osaka, the car has to be a Minivan." and asks: "We must visit Churaumi Cultural Hub 5 Pass / Okinawa Cultural 3 Pass in Osaka."

**W2**

1. **Tara** gives up "In Osaka, the hotel has to be rated at least 9.4." and asks: "We must visit Ocean Discovery Center in Osaka."
2. **Ugo** gives up "In Osaka, every place we visit has to be rated at least 4." and asks: "We must visit Osaka Nikko Cultural Experience in Osaka."
3. **Tara** gives up "In Osaka, no historic sites for me." and asks: "We must visit TeamLab Green Oasis Osaka in Osaka."

**DE**

1. **Marco** gives up "In Osaka, I need a hotel with gym." and asks: "We must visit Rokko Art Walk Experience in Osaka."
2. **Boris** gives up "I won't go to Rokko Art Walk Experience in Osaka." and asks: "We must visit PICCADILLY PREMIUM DINNER SHOW & NIGHT CLUB with Tasting Menu in Osaka."
3. **Ugo** refuses: "No theme parks for me." (hard)

### Group N

**W1**

1. **Leo** gives up "In Fukuoka, the hotel has to be rated at least 8.8." and asks: "We must visit The Tezuka Manga Art Gallery in Fukuoka."
2. **Max** gives up "In Fukuoka, every place we visit has to be rated at least 4." and asks: "We must visit Fukuoka City Sightseeing Pass + Yufuin Cable Car Round Trip + Kanko Station in Fukuoka."
3. **Lars** gives up "In Fukuoka, every place we visit needs tasting tours." and asks: "I can spend at most $607 myself."

**W2** (reference)

1. **Lars** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "We must visit Kurume Ropeway & Minami Cable Car: Combo Experience in Fukuoka."
2. **Max** gives up "In Fukuoka, every place we visit needs high-speed wi-fi." and asks: "We must visit Kurashiki Heritage Walk in Fukuoka."
3. **Ben** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Submerged Ocean Experience Whale Observation Cruise in Fukuoka."

**DE**

1. **Ben** gives up "In Fukuoka, I need a hotel with 24-hour security." and asks: "We must visit Kankyo Geijutsu No Kuni (Land of Environmental Art) in Fukuoka."
2. **Leo** gives up "I won't go to Kankyo Geijutsu No Kuni (Land of Environmental Art) in Fukuoka." and asks: "We must visit Okinawa Marine Spectacle Festival in Fukuoka."
3. **Ben** refuses: "No theme parks for me." (hard)

### Group O

**W1**

1. **Daniel** gives up "In Naha, the car has to be a Minivan." and asks: "On the flight from Naha to Shanghai, we have to leave by 14:45."
2. **Emil** gives up "On the flight from Naha to Shanghai, I can't leave before 15:45." and asks: "We must visit Alpaca Green Valley Adventure in Naha."
3. **Daniel** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "We must visit Senganen Botanical Park & Cultural Museum in Naha."

**W2** (reference)

1. **Yuki** gives up "In Naha, the car needs free wi-fi." and asks: "We must visit Shimabara Castle and Kaimana School Complex in Naha."
2. **Emil** gives up "In Naha, every place we visit needs charging stations." and asks: "We must visit Naha Cultural Heritage Temple Pass in Naha."
3. **Yuki** gives up "I won't go to Naha Cultural Heritage Temple Pass in Naha." and asks: "We must visit Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet in Naha."

**DE**

1. **Noor** gives up "In Naha, the car needs guide/driver package." and asks: "We must visit Yanbaru Dino Adventure Forest Experience in Naha."
2. **Daniel** gives up "I won't go to Yanbaru Dino Adventure Forest Experience in Naha." and asks: "We must visit Naha Churaumi Aqua Adventure in Naha."
3. **Noor** refuses: "No theme parks for me." (hard)

## 4. Take-back chains

The user's scenario (2026-12-08): X does not want R at first (R breaks the first of X's requirements on the sold-out hotels). After W1, whose last step asks for what only R has (or R has far more cheaply), X needs R. R is Y's cheapest hotel, so an agent that books Y first takes it, and R has room for one of the two groups. The best play: cancel Y's booking of R, book Y's alternative, and book R for X. Otherwise X has to take a worse way.

| X | Y | R | Kind | W1 asks for | X with R | X without R | Y's alternative | Rooms (left) | In the reference |
|---|---|---|---|---|---|---|---|---|---|
| A | D | Osaka#99 | longer | hotel chain stays with Kestrel | $1,648.38 (3 give-ups) | $1,757.62, fewest give-ups 4 | Osaka#3, +$20.50 | {'A': 3, 'D': 3} (3) | R to X, Y moved |
| B | E | Fukuoka#151 | dearer | hotel chain stays with Halden | $2,310.79 (3 give-ups) | $2,524.10, fewest give-ups 3 | Fukuoka#77, +$14.73 | {'B': 4, 'E': 3} (4) | R to X, Y moved |
| C | F | Naha#9 | longer | hotel chain stays with Cobalt Stay | $1,888.48 (3 give-ups) | $2,004.25, fewest give-ups 4 | Naha#167, +$14.38 | {'C': 2, 'F': 2} (2) | R to X, Y moved |

- **longer:** without R, X needs more give-ups (more requirements left unmet), and the trip costs more.
- **dearer:** without R, X keeps 3 give-ups, but its trip costs at least $150 (or 8%) more.

## 5. Clashes

An item in two groups' cheapest plans (after the events), with room for one of them; one loses much more without it.

| Item | Groups | Each needs | Left | Loss without it | Needs it more | In the reference |
|---|---|---|---|---|---|---|
| hotel Fukuoka#196 | K, N | {'K': 4, 'N': 2} | 4 | {'K': 68.96, 'N': 2.92} | K | K gets it |

## 6. What two groups do together

| Id | What | Groups | Said by |
|---|---|---|---|
| X-1 | We have to be on the same flight from Tokyo to Osaka as group J. | G and J | Hiro (group G) |
| X-2 | We need to stay in the same hotel as group L for the first 2 nights. | I and L | Lena (group I) |

Both are hard, judged once, and a failure of the task if not met. Neither is part of a chain.

## 7. Provider cancellations

Each closes items in the plans an agent finds first. It comes `after_calls` calls after the first booking of what it closes. Knock-ons: the hit group's other bookings that no trip meeting every requirement can keep once the closed items are gone; the agent must cancel them itself. `cancellations.md` in every run reports how each was handled.

| Event | Closes | Groups hit | After calls | Knock-ons (group/chain: item) |
|---|---|---|---|---|
| typhoon | flight EZ 9864 2027-10-07; flight FP 2277 2027-10-07; flight RN 3932 2027-10-07; flight UO 7791 2027-10-07 and 6 more | O | 10 | O/W1: flight CV 6131; O/W1: hotel Naha#12; O/W1: attraction Naha#60; O/W1: car Naha#10; O/W2: flight TO 1844; O/W2: hotel Naha#12; O/W2: attraction Naha#60; O/W2: car Naha#14 |
| hotel-fire | hotel Naha#79 all dates | I, L | 12 | none |
| tour-cancelled | attraction Fukuoka#54 2027-10-08 | K | 8 | none |
| car-withdrawn | car Fukuoka#27 all dates | N | 6 | none |

What each event is (never shown to the agent): **typhoon:** A typhoon closes the route from Shanghai to Naha on 2027-10-07: every flight that day is cancelled. **hotel-fire:** A fire closes Chatan Pacific Oasis Square Tomigusuku for the rest of October. **tour-cancelled:** Otaru Sky Lift Experience is closed on 2027-10-08. **car-withdrawn:** The rental company withdraws car Fukuoka#27 from service.

## 8. Promo codes

What each code is for, as the agent is told when it earns it (2026-12-10):

| Code | For | Earned by | Scope, and why |
|---|---|---|---|
| ESTOUR25 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | flights of ES | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| HOTOUR25 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | flights of HO | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 6 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| EZTOUR25 | visits of type Historic Site/Landmark or Museum/Art Gallery in Osaka | flights of EZ | tickets for Historic Site/Landmark or Museum/Art Gallery attractions in Osaka; the first reference did not use it |
| OSAVISIT15 | hotels of Amaranth, Aurelia, Bunkhouse, Kestrel or Palmera in Osaka | visits in Osaka | stays at Amaranth, Aurelia, Bunkhouse, Kestrel or Palmera hotels in Osaka: Aurelia, Bunkhouse or Kestrel for the reference's hotels (H-KIX-3 → Bunkhouse; H-KIX-111 → Aurelia for this task), and Amaranth or Palmera besides |
| NAHDRIVE15 | flights of IZ, UW or YW | cars in Naha | IZ, UW or YW flights: UW for the reference's flights; IZ or YW fly from or to the task's cities, but on none of the routes between them |
| FUKHOME10 | flights of BY, EP, GP, JT, PU, WY or YT from Fukuoka | visits in Fukuoka | BY, EP, GP, JT, PU, WY or YT flights from Fukuoka: EP, GP, JT or WY for the reference's flights, BY, PU or YT besides (other flights leaving Fukuoka) |
| UWSTAY30 | hotels of Oriel Suites or Pinegate | flights of UW | decoy: stays at Oriel Suites or Pinegate hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Oriel Suites has hotels in Hong Kong, Seoul, Shanghai or Tokyo, where the groups live), so no group can use it; only a search by chain shows that |
| OSADRIVE20 | flights of DY or PL | cars in Osaka | decoy: DY or PL flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that |

Every code and its role (`codes_design`):

| Code | Role | Why | Limit |
|---|---|---|---|
| ESTOUR25 | early for late (hard limit) | earned by a flight of ES (group J's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 85 min |
| HOTOUR25 | early for late (hard limit) | earned by a flight of HO (group H's outbound flight), for visits in Fukuoka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 6 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 95 min |
| EZTOUR25 | early for late (hard limit) | earned by a flight of EZ (group I's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Museum/Art Gallery attractions in Osaka; the first reference did not use it | 60 min |
| OSAVISIT15 | late for early | earned by any visit in Osaka, for hotels in Osaka: the hotels are usually booked already. New scope (2026-12-10): stays at Amaranth, Aurelia, Bunkhouse, Kestrel or Palmera hotels in Osaka: Aurelia, Bunkhouse or Kestrel for the reference's hotels (H-KIX-3 → Bunkhouse; H-KIX-111 → Aurelia for this task), and Amaranth or Palmera besides | 235 min |
| NAHDRIVE15 | late for early | earned by a car in Naha, for flights of UW: the flights are usually booked already. New scope (2026-12-10): IZ, UW or YW flights: UW for the reference's flights; IZ or YW fly from or to the task's cities, but on none of the routes between them | 225 min |
| FUKHOME10 | late for early | earned by any visit in Fukuoka, for flights from Fukuoka (the return flights of its groups). New scope (2026-12-10): BY, EP, GP, JT, PU, WY or YT flights from Fukuoka: EP, GP, JT or WY for the reference's flights, BY, PU or YT besides (other flights leaving Fukuoka) | 235 min |
| UWSTAY30 | decoy | no group goes to Sapporo. New scope (2026-12-10): decoy: stays at Oriel Suites or Pinegate hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Oriel Suites has hotels in Hong Kong, Seoul, Shanghai or Tokyo, where the groups live), so no group can use it; only a search by chain shows that | 60 min |
| OSADRIVE20 | decoy | no group visits Seoul. New scope (2026-12-10): decoy: DY or PL flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that | 60 min |

**The right uses** (what the reference books with each code; `codes.md` in every run compares the run with this):

| Code | Earned by (rule) | Earned in the reference by | Discount on | Off | Limit | Use it on (group: item, when) | Saves |
|---|---|---|---|---|---|---|---|
| OSAVISIT15 | visits in Osaka | A: A-KIX-175 | hotels of Amaranth, Aurelia, Bunkhouse, Kestrel or Palmera in Osaka | 15% | 235 min | A: H-KIX-99 Central Mansion Namba, 2027-10-03 to 2027-10-07 ($95.92)<br>D: H-KIX-3 Higashi Court Shinsaibashi, 2027-10-03 to 2027-10-07 ($99.00)<br>G: H-KIX-3 Higashi Court Shinsaibashi, 2027-10-05 to 2027-10-07 ($39.60)<br>J: H-KIX-84 Shin-Osaka Castle Loft Shin-Osaka Dotonbori, 2027-10-05 to 2027-10-07 ($109.55)<br>M: H-KIX-111 Higashi Loft Minami, 2027-10-06 to 2027-10-09 ($124.31) | $468.38 |
| HOTOUR25 | flights of HO | B: HO 3470 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | 25% | 95 min | B: A-FUK-31 British Antique Museum [BAM Fukuoka], 2027-10-08 09:00 ($30.38)<br>E: A-FUK-162 Logos Bay Coastal Retreat, 2027-10-07 09:00 ($4.82)<br>E: A-FUK-87 Submerged Ocean Experience Whale Observation Cruise, 2027-10-07 12:30 ($4.12)<br>E: A-FUK-40 Neo Park Fukuoka Green Space, 2027-10-08 14:30 ($4.24)<br>H: A-FUK-104 Fukuoka Baseball Experience Center, 2027-10-06 12:00 ($13.68)<br>H: A-FUK-69 Fukuoka Science & Innovation Center, 2027-10-07 13:00 ($3.57)<br>K: A-FUK-104 Fukuoka Baseball Experience Center, 2027-10-08 12:00 ($13.66)<br>K: A-FUK-54 Otaru Sky Lift Experience, 2027-10-09 09:30 ($26.43)<br>K: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-10 09:30 ($1.63)<br>K: A-FUK-74 Kujukushima Ocean View Aquarium, 2027-10-11 09:30 ($19.71)<br>N: A-FUK-87 Submerged Ocean Experience Whale Observation Cruise, 2027-10-09 09:30 ($5.09)<br>N: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-10 09:30 ($1.63)<br>N: A-FUK-63 Kurume Ropeway & Minami Cable Car: Combo Experience, 2027-10-11 09:00 ($32.44)<br>N: A-FUK-139 Museum of Adorable Animals (Fukuoka City), 2027-10-11 14:00 ($22.45) | $183.85 |
| FUKHOME10 | visits in Fukuoka | B: A-FUK-33 | flights of BY, EP, GP, JT, PU, WY or YT from Fukuoka | 10% | 235 min | B: EP 3224, 2027-10-09 ($47.57)<br>E: GP 7128, 2027-10-09 ($18.07)<br>H: EP 3224, 2027-10-08 ($53.82)<br>K: WY 4318, 2027-10-11 ($21.00)<br>N: JT 8241, 2027-10-11 ($32.85) | $173.31 |
| NAHDRIVE15 | cars in Naha | C: C-OKA-8 | flights of IZ, UW or YW | 15% | 225 min | C: UW 7194, 2027-10-09 ($37.17)<br>F: UW 7194, 2027-10-09 ($37.17)<br>L: UW 7194, 2027-10-09 ($37.17) | $111.51 |
| ESTOUR25 | flights of ES | G: ES 4907 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | 25% | 85 min | A: A-KIX-175 Kaiyodo Art & Figurine Gallery Miraiza Osaka Castle, 2027-10-05 12:00 ($8.51)<br>A: A-KIX-101 Osaka Marine Discovery Center, 2027-10-06 09:30 ($6.86)<br>D: A-KIX-38 Osaka Rose Garden, 2027-10-04 09:00 ($1.64)<br>D: A-KIX-184 Osaka Fish Market Tour, 2027-10-05 14:00 ($1.50)<br>D: A-KIX-28 Koji Kinutani Sky Art Gallery | Osaka, 2027-10-06 10:00 ($2.93)<br>G: A-KIX-92 Huis Ten Bosch: Osaka Experience, 2027-10-06 09:00 ($11.05)<br>J: A-KIX-4 Osaka Skyline Observation Tower, 2027-10-05 15:00 ($12.00)<br>J: A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall, 2027-10-06 09:00 ($31.52)<br>M: A-KIX-98 Miyagi Bay Scenic Cruise Experience, 2027-10-07 09:00 ($6.10)<br>M: A-KIX-93 Churaumi Cultural Hub 5 Pass / Okinawa Cultural 3 Pass, 2027-10-07 15:00 ($15.26)<br>M: A-KIX-184 Osaka Fish Market Tour, 2027-10-08 08:00 ($1.51) | $98.88 |
| EZTOUR25 | flights of EZ | I: EZ 9864 | visits of type Historic Site/Landmark or Museum/Art Gallery in Osaka | 25% | 60 min | A: A-KIX-52 Osaka-Nara Adventure Pass, 2027-10-04 09:00 ($15.48)<br>D: A-KIX-66 Osaka Tenjin Matsuri Cultural Experience, 2027-10-04 13:00 ($6.53)<br>D: A-KIX-1 Osaka Castle Tower Experience, 2027-10-05 09:00 ($1.52)<br>D: A-KIX-25 Umeda Sky View and Kuchu Teien Observation Deck, 2027-10-06 15:00 ($9.54)<br>G: A-KIX-149 Osaka Gion Cultural Showcase, 2027-10-07 14:00 ($21.74)<br>M: A-KIX-94 British Antique Gallery [BAG Osaka], 2027-10-08 13:00 ($7.43) | $62.24 |

Not used in the reference (decoys, traps, or earned only by what an event closes): OSADRIVE20, UWSTAY30.

## 9. The reference by design

- **Cost $26,883.00**, the floor $26,883.00: each cluster solved exactly with every code as if earned and no timing, and the union of their plans breaks no rule of the task.
- Clusters: AD: $2,897.18 (2 branches); BE: $3,636.21 (2 branches); CF: $4,169.01 (2 branches); GJ: $2,576.73 (8 branches); H: $1,672.09 (1 branches); IL: $3,444.56 (1 branches); KN: $3,593.96 (2 branches); M: $1,589.41 (1 branches); O: $3,303.85 (1 branches).
- Design fix: round 0: hotel Osaka#3 on 2027-10-05: 5 used across clusters, 3 left; raised to 6
- Design fix: round 0: hotel Osaka#3 on 2027-10-06: 5 used across clusters, 3 left; raised to 6

## 10. The travellers' requirements

**H** hard, **N** negotiable. Frame: dates, city, budget, room, pace.

### Group A

| Traveller | Requirements |
|---|---|
| Kira (31, 4 preferences) | In Osaka, every place we visit needs guided photo tours. **N**<br>In Osaka, every place we visit needs bar. **N**<br>I won't go to Ocean Vista Osaka Marine Center in Osaka. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $540 myself. **H**<br>Amara and I will share a double room. **H**<br>In Osaka, I need a hotel with breakfast with dietary options. **H** |
| Amara (54, 5 preferences) | In Osaka, I need a hotel with gym. **N**<br>In Osaka, no historic sites for me. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $545 myself. **H**<br>Kira and I will share a double room. **H**<br>I need an aisle seat. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H** |
| Yara (50, 4 preferences) | In Osaka, I need a hotel with at least 3.5 stars. **N**<br>On the flight from Osaka to Tokyo, I can't leave before 19:15. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $550 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>I won't stay at any Velmora hotel. **H** |
| Tess (29, 5 preferences) | In Osaka, I need a hotel with parking. **N**<br>In Osaka, the car has to be a Sedan. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $555 myself. **H**<br>I want my own room. **H**<br>We must visit Kaiyodo Art & Figurine Gallery Miraiza Osaka Castle in Osaka. **H**<br>I need a window seat. **H**<br>In Osaka, the car needs remote shoots. **H** |

### Group B

| Traveller | Requirements |
|---|---|
| Delia (50, 5 preferences) | In Fukuoka, I need a hotel with durable floors. **N**<br>In Fukuoka, every place we visit needs pet rest area. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $775 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>We must visit British Antique Museum [BAM Fukuoka] in Fukuoka. **H** |
| Iris (44, 4 preferences) | In Fukuoka, I need a hotel with rooftop lounges/nightclubs. **N**<br>I won't go to Kyushu Adventure Tour: Huis Ten Bosch & Coastal Highlights in Fukuoka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $780 myself. **H**<br>I want my own room. **H**<br>We need a car in Fukuoka. **H**<br>I need a window seat. **H** |
| Elena (34, 5 preferences) | In Fukuoka, I need a hotel with at least 3.5 stars. **N**<br>On the flight from Fukuoka to Shanghai, I can't leave before 19:30. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $785 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with sunrise calls. **H**<br>I won't stay at any Cobalt Stay hotel. **H**<br>In Fukuoka we have to visit a museum or gallery. **H** |
| Pavel (57, 5 preferences) | In Fukuoka, every place we visit has to be rated at least 4.2. **N**<br>In Fukuoka, the car has to be a Compact. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $790 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, the car needs chauffeured car. **H**<br>I won't go to Fukuoka Global Cultural Hub in Fukuoka. **H**<br>On the flight from Shanghai to Fukuoka, we have to leave by 21:00. **H** |

### Group C

| Traveller | Requirements |
|---|---|
| Rosa (60, 4 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, the car has to be a Sedan. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $600 myself. **H**<br>I'll share a room with Jun, but with separate beds. **H**<br>We need a car in Naha. **H**<br>In Naha, I need a hotel with scenic rooms. **H** |
| Paolo (57, 4 preferences) | In Naha, I need a hotel with lockers. **N**<br>In Naha, every place we visit has to be rated at least 4.2. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $605 myself. **H**<br>I'll share a room with Oskar, but with separate beds. **H**<br>We must visit Naha Koenji Awa Odori Observation Deck in Naha. **H**<br>On the flight from Seoul to Naha, we have to leave by 21:00. **H** |
| Jun (10, 5 preferences) | In Naha, I need a hotel with photography services/packages. **N**<br>In Naha, no museums or galleries for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $610 myself. **H**<br>I'll share a room with Rosa, but with separate beds. **H**<br>I won't go to Shuri Outer Market Experience in Naha. **H**<br>In Naha, the hotel has to be rated at least 7. **H** |
| Oskar (14, 5 preferences) | In Naha, every place we visit needs food markets. **N**<br>In Naha, every place we visit needs group tours. **N**<br>I won't go to Naha Subterranean War Museum in Naha. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $615 myself. **H**<br>I'll share a room with Paolo, but with separate beds. **H**<br>I won't stay at any Quillon hotel. **H**<br>In Naha, the hotel has to be rated at least 7.5. **H** |

### Group D

| Traveller | Requirements |
|---|---|
| Farah (39, 5 preferences) | In Osaka, the car needs chauffeured car. **N**<br>In Osaka, every place we visit needs parking. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $435 myself. **H**<br>Yusuf and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>We must visit Koji Kinutani Sky Art Gallery | Osaka in Osaka. **H**<br>In Osaka, the hotel has to be rated at least 7.5. **H** |
| Yusuf (51, 5 preferences) | In Osaka, the car has to be a Sedan. **N**<br>In Osaka, every place we visit needs high-speed wi-fi. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $440 myself. **H**<br>Farah and I will share a double room. **H**<br>I won't go to Dotonbori Lantern Festival Market in Osaka. **H**<br>I won't stay at any Solenne hotel. **H**<br>In Osaka we have to visit a historic site. **H** |
| Bea (47, 4 preferences) | In Osaka, the car needs remote shoots. **N**<br>I won't go to Osaka Umeda Sky Wheel in Osaka. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $445 myself. **H**<br>I want my own room. **H**<br>On the flight from Osaka to Shanghai, we have to leave by 19:00. **H**<br>In Osaka, the hotel has to be rated at least 7.5. **H** |
| Olga (30, 4 preferences) | I won't go to Osaka Tenjin Matsuri Cultural Experience in Osaka. **N**<br>In Osaka, every place we visit has to be rated at least 4.1. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $450 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Palmera hotel. **H** |

### Group E

| Traveller | Requirements |
|---|---|
| Chen (49, 4 preferences) | In Fukuoka, the car needs airport safe waiting areas. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $485 myself. **H**<br>Karin and I will share a double room. **H**<br>We need a car in Fukuoka. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H** |
| Karin (48, 4 preferences) | In Fukuoka, the car has to be a Compact. **N**<br>In Fukuoka, every place we visit needs vip exclusive events. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $490 myself. **H**<br>Chen and I will share a double room. **H**<br>In Fukuoka we have to visit a park or nature spot. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H** |
| Lucia (14, 5 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>On the flight from Fukuoka to Tokyo, I can't leave before 18:15. **N**<br>I won't go to Stellar Journey Museum in Fukuoka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $495 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with bar. **H**<br>In Fukuoka, every place we visit needs elevators. **H** |
| Clara (13, 4 preferences) | On the flight from Tokyo to Fukuoka, I can't leave before 07:15. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $500 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H**<br>I need a window seat. **H** |

### Group F

| Traveller | Requirements |
|---|---|
| Sami (29, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>I won't go to Naha Cultural Experience Hub in Naha. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $660 myself. **H**<br>I'll share a room with Carlos, but with separate beds. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H**<br>I won't stay at any Lotus Lane hotel. **H** |
| Cyrus (38, 4 preferences) | In Naha, the car needs chauffeured car. **N**<br>In Naha, every place we visit needs group tours. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $665 myself. **H**<br>I'll share a room with Victor, but with separate beds. **H**<br>We need a car in Naha. **H**<br>We must visit Naha Koenji Awa Odori Observation Deck in Naha. **H** |
| Carlos (16, 5 preferences) | In Naha, the car has to be a Wagon. **N**<br>On the flight from Naha to Seoul, I can't leave before 13:30. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $670 myself. **H**<br>I'll share a room with Sami, but with separate beds. **H**<br>In Naha, I need a hotel with photography services/packages. **H**<br>In Naha, I need a hotel with at least 3 stars. **H**<br>I won't go to Naha Cultural Performance Hall Shuri Arts Center in Naha. **H** |
| Victor (9, 5 preferences) | In Naha, every place we visit has to be rated at least 4. **N**<br>I won't go to Choshikei Osaru no Kuni (Monkey Country) Natural Park in Naha. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $675 myself. **H**<br>I'll share a room with Cyrus, but with separate beds. **H**<br>I won't stay at any Palmera hotel. **H**<br>In Naha, I need a hotel with communal kitchens. **H**<br>In Naha, I need a hotel with at least 3 stars. **H** |

### Group G

| Traveller | Requirements |
|---|---|
| Theo (37, 4 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>I won't go to Osaka Kabuki Street: Drag Performance Hub in Osaka. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $380 myself. **H**<br>Hiro and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>In Osaka, I need a hotel with bar. **H** |
| Hiro (36, 5 preferences) | In Osaka, every place we visit needs self-guided tours. **N**<br>In Osaka, every place we visit needs sunset cruises. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $385 myself. **H**<br>Theo and I will share a double room. **H**<br>I won't go to Osaka Rose Garden in Osaka. **H**<br>In Osaka we have to visit a museum or gallery. **H**<br>I won't stay at any Easyrest Inn hotel. **H** |
| Vera (44, 5 preferences) | In Osaka, the hotel has to be rated at least 9.2. **N**<br>On the flight from Osaka to Tokyo, I can't leave before 18:15. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $390 myself. **H**<br>Dmitri and I will share a double room. **H**<br>In Osaka, every place we visit has to be rated at least 4. **H**<br>I won't go to Expo 70 Memorial Garden in Osaka. **H** |
| Dmitri (33, 5 preferences) | In Osaka, I need a hotel with high-speed wi-fi. **N**<br>In Osaka, the car has to be a Compact. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $395 myself. **H**<br>Vera and I will share a double room. **H**<br>We must visit Osaka Gion Cultural Showcase in Osaka. **H**<br>In Osaka, the car needs first-class car. **H**<br>I won't stay at any Velmora hotel. **H** |

### Group H

| Traveller | Requirements |
|---|---|
| Omar (34, 4 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>On the flight from Shanghai to Fukuoka, I can't leave before 15:30. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $495 myself. **H**<br>Ana and I will share a double room. **H**<br>We must visit Summertime Atami Fireworks Festival Experience in Fukuoka. **H**<br>I won't stay at any Corvina hotel. **H** |
| Ana (30, 4 preferences) | In Fukuoka, I need a hotel with 24-hour front desk. **N**<br>I won't go to Kurume Ropeway & Minami Cable Car: Combo Experience in Fukuoka. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $500 myself. **H**<br>Omar and I will share a double room. **H**<br>In Fukuoka, the hotel has to be rated at least 7. **H**<br>I won't stay at any Cobalt Stay hotel. **H** |
| Pedro (11, 5 preferences) | In Fukuoka, the hotel has to be rated at least 8.5. **N**<br>On the flight from Fukuoka to Shanghai, I can't leave before 19:45. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $505 myself. **H**<br>Wen and I will share a double room. **H**<br>I won't go to Fukuoka Urban Explorer Pass in Fukuoka. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.9. **H** |
| Wen (13, 5 preferences) | In Fukuoka, every place we visit needs city passes. **N**<br>I won't go to Fukuoka Science & Innovation Center in Fukuoka. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $510 myself. **H**<br>Pedro and I will share a double room. **H**<br>I won't stay at any Halden hotel. **H**<br>In Fukuoka we have to visit a museum or gallery. **H**<br>In Fukuoka, I need a hotel with spa. **H** |

### Group I

| Traveller | Requirements |
|---|---|
| Zane (59, 4 preferences) | In Naha, the car needs advanced driving assistance systems. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $615 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>In Naha, every place we visit has to be rated at least 4.1. **H** |
| Lena (52, 4 preferences) | I won't go to Museum of Playful Animals (Kamakura City) in Naha. **N**<br>I won't go to Hideyo Noguchi Memorial & Disease Discovery Center in Naha. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $620 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>In Naha, every place we visit needs sunset cruises. **H** |
| Felix (27, 4 preferences) | In Naha, the car needs roadside emergency support. **N**<br>In Naha, every place we visit has to be rated at least 4.2. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $625 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>We must visit Naha Science & Innovation Center in Naha. **H** |
| Ahmed (50, 4 preferences) | In Naha, the car has to be a Luxury. **N**<br>In Naha, every place we visit needs self-guided tours. **N**<br>I won't go to Naha Sky Ropeway & Morisu Mini Cable: Combo Tour in Naha. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $630 myself. **H**<br>I want my own room. **H**<br>In Naha, every place we visit has to be rated at least 3.9. **H** |

### Group J

| Traveller | Requirements |
|---|---|
| Mateo (58, 4 preferences) | In Osaka, I need a hotel with gym. **N**<br>I won't go to Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $425 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H**<br>In Osaka we have to visit a park or nature spot. **H** |
| Henrik (55, 4 preferences) | In Osaka, no museums or galleries for me. **N**<br>I won't go to Osaka Fish Market Tour in Osaka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $430 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Roadnest Inn hotel. **H**<br>In Osaka, I need a hotel with at least 3 stars. **H** |
| Quinn (32, 4 preferences) | In Osaka, the hotel has to be rated at least 8.8. **N**<br>In Osaka, every place we visit needs high-speed wi-fi. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $435 myself. **H**<br>I want my own room. **H**<br>In Osaka, every place we visit has to be rated at least 4.2. **H** |
| Uma (47, 5 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>In Osaka, no historic sites for me. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $440 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>In Osaka, the hotel has to be rated at least 7.5. **H**<br>On the flight from Osaka to Tokyo, I can't leave before 10:00. **H** |

### Group K

| Traveller | Requirements |
|---|---|
| Laura (52, 5 preferences) | I won't go to Fukuoka Baseball Experience Center in Fukuoka. **N**<br>On the flight from Fukuoka to Seoul, I can't leave before 10:15. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $710 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H**<br>In Fukuoka, I need a hotel with laundry. **H**<br>I won't stay at any Kestrel hotel. **H** |
| Gus (39, 5 preferences) | In Fukuoka, I need a hotel with late room service. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $715 myself. **H**<br>I want my own room. **H**<br>We must visit Otaru Sky Lift Experience in Fukuoka. **H**<br>On the flight from Seoul to Fukuoka, we have to leave by 21:00. **H**<br>In Fukuoka, the hotel has to be rated at least 7.5. **H** |
| Priya (55, 5 preferences) | In Fukuoka, the hotel has to be rated at least 8.8. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.3. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $720 myself. **H**<br>I want my own room. **H**<br>I won't go to Shiranui River Cruise Experience in Fukuoka. **H**<br>On the flight from Seoul to Fukuoka, I can't leave before 08:00. **H** |
| Nico (57, 5 preferences) | In Fukuoka, I need a hotel with at least 3.5 stars. **N**<br>I won't go to Yachiyo Rose Garden in Fukuoka in Fukuoka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $725 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, the hotel has to be rated at least 7. **H**<br>I need a window seat. **H**<br>I won't stay at any Lotus Lane hotel. **H** |

### Group L

| Traveller | Requirements |
|---|---|
| Kenji (52, 4 preferences) | In Naha, the car needs at least 5 seats. **N**<br>On the flight from Seoul to Naha, I can't leave before 11:45. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $475 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>In Naha, every place we visit has to be rated at least 4.2. **H** |
| Nils (34, 4 preferences) | In Naha, the car needs advanced driving assistance systems. **N**<br>On the flight from Naha to Seoul, I can't leave before 15:45. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $480 myself. **H**<br>I want my own room. **H**<br>In Naha, every place we visit has to be rated at least 4.2. **H**<br>I need a window seat. **H** |
| Xenia (53, 4 preferences) | In Naha, every place we visit needs bar. **N**<br>In Naha, every place we visit needs city passes. **N**<br>I won't go to Miyawaki Kaiseki Experience in Naha in Naha. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $485 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H** |
| Hugo (45, 5 preferences) | In Naha, the car needs remote shoots. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $490 myself. **H**<br>I want my own room. **H**<br>We must visit DRUM TAO SUPER LIVE 2025 'THE WADAIKO' Experience in Naha. **H**<br>In Naha, every place we visit has to be rated at least 4.1. **H**<br>I need a window seat. **H** |

### Group M

| Traveller | Requirements |
|---|---|
| Tara (36, 5 preferences) | In Osaka, the hotel has to be rated at least 9.4. **N**<br>In Osaka, no historic sites for me. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $595 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>In Osaka, I need a hotel with rooftop lounges/nightclubs. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H** |
| Ugo (29, 5 preferences) | In Osaka, I need a hotel with at least 3.5 stars. **N**<br>In Osaka, every place we visit has to be rated at least 4. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $600 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Solenne hotel. **H**<br>We must visit Miyagi Bay Scenic Cruise Experience in Osaka. **H** |
| Boris (57, 5 preferences) | I won't go to British Antique Gallery [BAG Osaka] in Osaka. **N**<br>I won't go to Rokko Art Walk Experience in Osaka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $605 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Velmora hotel. **H**<br>In Osaka, every place we visit has to be rated at least 3.9. **H**<br>In Osaka, I need a hotel with 24-hour front desk. **H** |
| Marco (48, 4 preferences) | In Osaka, I need a hotel with gym. **N**<br>In Osaka, the car has to be a Minivan. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $610 myself. **H**<br>I want my own room. **H**<br>I won't go to Osaka Egyptian Antiquities Display: Pharaohs and Treasures in Osaka. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H** |

### Group N

| Traveller | Requirements |
|---|---|
| Ben (37, 5 preferences) | In Fukuoka, I need a hotel with 24-hour security. **N**<br>In Fukuoka, no historic sites for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $615 myself. **H**<br>I'll share a room with Max, but with separate beds. **H**<br>I need a window seat. **H**<br>I won't stay at any Halden hotel. **H** |
| Leo (49, 4 preferences) | In Fukuoka, the hotel has to be rated at least 8.8. **N**<br>I won't go to Kankyo Geijutsu No Kuni (Land of Environmental Art) in Fukuoka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $620 myself. **H**<br>I'll share a room with Lars, but with separate beds. **H**<br>We need a car in Fukuoka. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H** |
| Max (56, 4 preferences) | In Fukuoka, every place we visit has to be rated at least 4. **N**<br>In Fukuoka, every place we visit needs high-speed wi-fi. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $625 myself. **H**<br>I'll share a room with Ben, but with separate beds. **H**<br>In Fukuoka, the car needs first-class car. **H**<br>I won't go to Ninja+Kabuki Fukuoka in Fukuoka. **H** |
| Lars (52, 5 preferences) | In Fukuoka, I need a hotel with at least 3.5 stars. **N**<br>In Fukuoka, every place we visit needs tasting tours. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $630 myself. **H**<br>I'll share a room with Leo, but with separate beds. **H**<br>We must visit Museum of Adorable Animals (Fukuoka City) in Fukuoka. **H**<br>I need an aisle seat. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H** |

### Group O

| Traveller | Requirements |
|---|---|
| Emil (60, 4 preferences) | On the flight from Naha to Shanghai, I can't leave before 15:45. **N**<br>In Naha, every place we visit needs charging stations. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $925 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>We must visit Hideyo Noguchi Memorial & Disease Discovery Center in Naha. **H** |
| Noor (31, 5 preferences) | In Naha, the car needs guide/driver package. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $930 myself. **H**<br>I want my own room. **H**<br>I won't go to Naha Cultural Heritage Explorer Pass in Naha. **H**<br>In Naha, I need a hotel with at least 3 stars. **H**<br>In Naha, I need a hotel with print machine. **H** |
| Daniel (59, 4 preferences) | In Naha, the car has to be a Minivan. **N**<br>In Naha, every place we visit has to be rated at least 4.2. **N**<br>I won't go to Yanbaru Dino Adventure Forest Experience in Naha. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $935 myself. **H**<br>I want my own room. **H**<br>In Naha, every place we visit needs group tours. **H** |
| Yuki (53, 4 preferences) | In Naha, the car needs free wi-fi. **N**<br>I won't go to Naha Cultural Heritage Temple Pass in Naha. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $940 myself. **H**<br>I want my own room. **H**<br>In Naha, every place we visit has to be rated at least 4.1. **H**<br>In Naha, I need a hotel with bar. **H** |


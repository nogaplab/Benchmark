# Hand-built task 013_new: fifteen groups, lighter requirements, no provider cancellations

Built on 2026-12-08 by `src/build_light_tasks.py` (user, 2026-12-08; `docs/BOOKING_LAYER_PLAN.md`, "Tasks 008–013"). This file is written from the task file by `src/light_task_md.py`.

- **Task file:** `task_013_new.json`.
- **Checks:** `python src/check_light_task.py manual_tasks/task_013_new/task_013_new.json` (`--quick` leaves out the check of every set of give-ups).
- **Reference:** $24,753.83, proven the cheapest by design (floor $24,753.83); replayed through `run_episode.py`: went through, 168 calls, 591.0 minutes on the clock.
- **Provider cancellations:** none (tasks 011–013 have none).
- **New version** (2026-12-10, `src/rescope_codes.py`) of `manual_tasks/task_013/task_013.json`: the same groups, chains, links, clashes and events; the promo codes are for chains, airlines and attraction types instead of a whole kind of booking in a city (user, 2026-12-10: codes for chains, airlines, attraction types or companies, not whole cities; the same structure and uses; several chains at once, some relevant and some not). What earns each code is unchanged. Prices at booking are seeded as in the old task (`seed_id`).
- **Attraction codes for 2 of the 4 types** (user, 2026-12-10: 'maybe go down to half (so try to use 2 out of 4 instead)'; 'I need it to run with the changes'): left out, the type the first reference used each code on least: VCTOUR20 Historic Site/Landmark; MZTOUR25 Historic Site/Landmark. The reference was built again with `light_reference.py` (the floor from exact solves of the clusters); its price differs from the old task's.
- **Renamed codes:** OSADRIVEMC → OSADRIVE15, MCSAPPORO30 → MCSTAY30, FUKSEOUL20 → FUKDRIVE20.
- **Data changed for this task only** (`data_changes`; the shared data stays as it is): Island House Tenjin (H-FUK-158, 2.5 stars) has no chain; code FUKVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Aurelia (Aurelia Express) for this task; no requirement of the task names Aurelia; Blue Court Bay (H-FUK-36, 1.0 stars) has no chain; code FUKVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Bunkhouse (Bunkhouse) for this task; no requirement of the task names Bunkhouse; Island Tower Fukuoka (H-FUK-39, 2.0 stars) has no chain; code FUKVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Bunkhouse (Bunkhouse) for this task; no requirement of the task names Bunkhouse.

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
| A | Grace, Bea, Cyrus, Priya (family) | Shanghai | Osaka | 5 | 10-03 to 10-12 | Osaka#101, Osaka#117, Osaka#127, Osaka#129 | needs the take-back item from D (dearer) | $1,708.72 | $2,087.96 | $1,657.41 W1 |
| B | Mina, Ines, Ben, Lars (friends) | Hong Kong | Fukuoka | 5 | 10-02 to 10-11 | Fukuoka#107, Fukuoka#161, Fukuoka#170, Fukuoka#192, Fukuoka#34, Fukuoka#41, Fukuoka#8 | needs the take-back item from E (longer) | $1,716.40 | $2,617.00 | $1,541.22 W1 |
| C | Vera, Lucia, Karin, Kenji (family) | Seoul | Naha | 5 | 10-01 to 10-10 | Naha#123, Naha#132, Naha#158, Naha#176, Naha#179, Naha#185, Naha#195, Naha#196, Naha#34, Naha#49, Naha#64, Naha#83 | needs the take-back item from F (dearer) | $2,136.25 | $2,438.36 | $2,087.07 W1 |
| D | Elena, Soren, Hiro, Ravi (family) | Hong Kong | Osaka | 5 | 10-03 to 10-12 | Osaka#17 | holds the take-back item of A | $1,978.18 | $2,135.83 | $1,946.75 W1 |
| E | Clara, Tess, Jun, Emil (family) | Hong Kong | Fukuoka | 5 | 10-02 to 10-11 | Fukuoka#27 | holds the take-back item of B | $2,137.37 | $2,279.93 | $1,913.08 W1 |
| F | Sven, Pavel, Boris, Chen (family) | Tokyo | Naha | 5 | 10-01 to 10-10 | Naha#26 | holds the take-back item of C | $1,965.59 | $2,527.97 | $1,909.89 W1 |
| G | Quinn, Jonas, Chloe, Henrik (family) | Seoul | Osaka | 5 | 10-05 to 10-14 | Osaka#17 |  | $1,981.55 | $1,781.61 | $1,734.24 W2 |
| H | Ahmed, Yusuf, Tara, Oskar (friends) | Seoul | Fukuoka | 4 | 10-03 to 10-11 | Fukuoka#27 | same hotel with K | $1,079.11 | $1,209.64 | $987.54 W1 |
| I | Max, Sofia, Rina, Vik (colleagues) | Seoul | Naha | 4 | 10-02 to 10-10 | Naha#122, Naha#156 | same flight with L | $2,114.24 | $2,116.16 | $2,099.39 W2 |
| J | Yuki, Farah, Nadia, Leo (colleagues) | Seoul | Osaka | 4 | 10-05 to 10-13 | Osaka#121, Osaka#145, Osaka#2, Osaka#25, Osaka#34, Osaka#4, Osaka#44, Osaka#93, Osaka#98 |  | $1,473.88 | $2,503.58 | $1,438.42 W1 |
| K | Mateo, Sara, Carlos, Paolo (family) | Seoul | Fukuoka | 4 | 10-03 to 10-11 | Fukuoka#12 | same hotel with H | $1,080.39 | $1,579.99 | $1,004.13 W1 |
| L | Ana, Lena, Malik, Yara (family) | Seoul | Naha | 4 | 10-02 to 10-10 | Naha#109, Naha#153, Naha#172, Naha#190, Naha#35, Naha#85 | same flight with I | $1,532.96 | $1,814.28 | $1,507.19 W1 |
| M | Rhea, Fiona, Mei, Wanda (family) | Shanghai | Osaka | 5 | 10-04 to 10-13 | Osaka#121, Osaka#145, Osaka#25, Osaka#41, Osaka#56, Osaka#7, Osaka#71, Osaka#80 |  | $1,608.11 | $2,164.15 | $1,569.93 W1 |
| N | Olga, Iris, Felix, Amara (family) | Tokyo | Fukuoka | 5 | 10-04 to 10-13 | Fukuoka#12 |  | $1,552.00 | $1,217.09 | $1,131.93 W2 |
| O | Kira, Theo, Noor, Hana (colleagues) | Hong Kong | Naha | 4 | 10-02 to 10-10 | Naha#102, Naha#119, Naha#134, Naha#150, Naha#153, Naha#157, Naha#162, Naha#172, Naha#189, Naha#197, Naha#35, Naha#69, Naha#85, Naha#96 |  | $2,376.22 | $2,245.91 | $2,225.64 W2 |

W1 and W2: each chain's cheapest plan before any event, without codes. Reference: with codes, capacity and events.

## 3. The compromise chains

### Group A

**W1** (reference)

1. **Bea** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "We must visit Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka."
2. **Cyrus** gives up "I won't go to Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka." and asks: "In Osaka, the car needs remote shoots."
3. **Grace** gives up "In Osaka, the car has to be a Compact." and asks: "In Osaka, I have to stay at a Easyrest Inn hotel."

**W2**

1. **Grace** gives up "In Osaka, I need a hotel with surveillance cameras." and asks: "On the flight from Shanghai to Osaka, we have to leave by 17:00."
2. **Cyrus** gives up "On the flight from Shanghai to Osaka, I can't leave before 18:30." and asks: "We must visit Arima Spa Grand View with Rail Access in Osaka."
3. **Bea** gives up "In Osaka, every place we visit needs self-guided tours." and asks: "I can spend at most $538 myself."

**DE**

1. **Priya** gives up "In Osaka, I need a hotel with communal kitchens." and asks: "We must visit Yufuin Showakan Cultural Experience Center in Osaka."
2. **Bea** gives up "I won't go to Yufuin Showakan Cultural Experience Center in Osaka." and asks: "We must visit Japan・Kyoto｜Toei Kyoto Studio Park｜Entrance in Osaka."
3. **Priya** refuses: "No theme parks for me." (hard)

### Group B

**W1** (reference)

1. **Ben** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "On the flight from Fukuoka to Hong Kong, we have to leave by 15:45."
2. **Ines** gives up "On the flight from Fukuoka to Hong Kong, I can't leave before 16:15." and asks: "We must visit Fukuoka Skyview Hub in Fukuoka."
3. **Mina** gives up "In Fukuoka, every place we visit has to be rated at least 4.3." and asks: "In Fukuoka, I have to stay at a Lotus Lane hotel."

**W2**

1. **Lars** gives up "In Fukuoka, I need a hotel with double locks on doors." and asks: "We must visit Fukuoka Cultural Heritage Temple Pass (Saidaiji Temple, Kikoji Temple, Toshodaiji Temple, Yakushiji Temple) in Fukuoka."
2. **Ben** gives up "I won't go to Fukuoka Cultural Heritage Temple Pass (Saidaiji Temple, Kikoji Temple, Toshodaiji Temple, Yakushiji Temple) in Fukuoka." and asks: "We must visit Fukuoka Cultural Performance Hall in Fukuoka."
3. **Ines** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Kankyo Geijutsu No Kuni (Land of Environmental Art) in Fukuoka."
4. **Lars** gives up "In Fukuoka, every place we visit needs benches/rest areas." and asks: "I can spend at most $674 myself."

**DE**

1. **Mina** gives up "In Fukuoka, I need a hotel with ev charging for electric vehicles." and asks: "We must visit Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka."
2. **Ben** gives up "I won't go to Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka." and asks: "We must visit Showa Shinzan Bear Park in Fukuoka."
3. **Ines** refuses: "No theme parks for me." (hard)

### Group C

**W1** (reference)

1. **Kenji** gives up "In Naha, I need a hotel with at least 3.5 stars." and asks: "We must visit Rokko Art Trail 2025 in Naha."
2. **Lucia** gives up "In Naha, every place we visit has to be rated at least 4.1." and asks: "In Naha, the car needs advanced driving assistance systems."
3. **Vera** gives up "In Naha, the car has to be a SUV." and asks: "In Naha, I have to stay at a Roadnest Inn hotel."

**W2**

1. **Vera** gives up "In Naha, I need a hotel with surveillance cameras." and asks: "On the flight from Naha to Seoul, we have to leave by 14:30."
2. **Karin** gives up "On the flight from Naha to Seoul, I can't leave before 16:45." and asks: "We must visit Naha Heritage Cultural Walk in Naha."
3. **Lucia** gives up "In Naha, no historic sites for me." and asks: "We must visit Kobun-tei Viewing Spot (Naha) in Naha."

**DE**

1. **Karin** gives up "In Naha, I need a hotel with breakfast with dietary options." and asks: "We must visit Kodo Art Experience in Naha 2025 “Timeless” June 25th (Wed) - 29th (Sun), 2025 Viewing Passes Available (Naha, Naha, Show) in Naha."
2. **Kenji** gives up "I won't go to Kodo Art Experience in Naha 2025 “Timeless” June 25th (Wed) - 29th (Sun), 2025 Viewing Passes Available (Naha, Naha, Show) in Naha." and asks: "We must visit Arima Onsen Taiko No Yu Spa and Theme Park in Naha."
3. **Karin** refuses: "No theme parks for me." (hard)

### Group D

**W1** (reference)

1. **Ravi** gives up "In Osaka, the car has to be a Luxury." and asks: "We must visit Osaka Sky Ropeway & Morisu Mini Cable: Combo Tour in Osaka."
2. **Elena** gives up "In Osaka, every place we visit needs benches/rest areas." and asks: "We must visit Osaka Marine Life Observation Center in Osaka."
3. **Ravi** gives up "I won't go to Osaka Marine Life Observation Center in Osaka." and asks: "I can spend at most $510 myself."

**W2**

1. **Soren** gives up "In Osaka, the car needs advanced driving assistance systems." and asks: "We must visit Osaka Dinosaur Discovery Center in Osaka."
2. **Hiro** gives up "I won't go to Osaka Dinosaur Discovery Center in Osaka." and asks: "We must visit Haruka Tower Skydeck in Osaka."
3. **Soren** gives up "In Osaka, every place we visit needs tasting tours." and asks: "We must visit Osaka Castle Museum in Osaka."

**DE**

1. **Hiro** gives up "In Osaka, the car needs late pick-up service." and asks: "We must visit PICCADILLY LUXURY DINNER THEATRE with Tasting Menu in Osaka."
2. **Elena** gives up "I won't go to PICCADILLY LUXURY DINNER THEATRE with Tasting Menu in Osaka." and asks: "We must visit Kyushu Japan | Explore Kyushu Pass 2: Fukuoka, Saga, Nagasaki, Kumamoto, Oita, Miyazaki & Kagoshima in Osaka."
3. **Soren** refuses: "No theme parks for me." (hard)

### Group E

**W1** (reference)

1. **Jun** gives up "In Fukuoka, the car needs remote shoots." and asks: "On the flight from Fukuoka to Hong Kong, we have to leave by 14:30."
2. **Tess** gives up "On the flight from Fukuoka to Hong Kong, I can't leave before 16:30." and asks: "We must visit Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka."
3. **Jun** gives up "I won't go to Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka." and asks: "We must visit Esashi-Fujii Cultural Garden in Fukuoka."

**W2**

1. **Clara** gives up "In Fukuoka, the car needs chauffeured car." and asks: "We must visit Fukuoka Sky View Tower: Observation Deck Access in Fukuoka."
2. **Tess** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit The Tezuka Manga Art Gallery in Fukuoka."
3. **Clara** gives up "In Fukuoka, every place we visit has to be rated at least 4." and asks: "We must visit Fukuoka Koenji Awa Odori Observation Deck in Fukuoka."

**DE**

1. **Emil** gives up "In Fukuoka, the car has to be a Wagon." and asks: "We must visit Oceanic Adventure Uminonakamichi in Fukuoka."
2. **Jun** gives up "I won't go to Oceanic Adventure Uminonakamichi in Fukuoka." and asks: "We must visit Japan LEGO Adventure Hub in Fukuoka."
3. **Emil** refuses: "No theme parks for me." (hard)

### Group F

**W1** (reference)

1. **Sven** gives up "In Naha, the car has to be a Wagon." and asks: "We must visit Naha Sky View Tower Observation Deck in Naha."
2. **Boris** gives up "In Naha, every place we visit needs private tours." and asks: "We must visit Naha Cultural Heritage Park in Naha."
3. **Pavel** gives up "In Naha, no historic sites for me." and asks: "We must visit Naha Dinosaur Discovery Center in Naha."

**W2**

1. **Pavel** gives up "In Naha, the car needs first-class car." and asks: "On the flight from Tokyo to Naha, we have to leave by 14:00."
2. **Boris** gives up "On the flight from Tokyo to Naha, I can't leave before 16:45." and asks: "We must visit The Tezuka Manga Art Gallery in Naha."
3. **Sven** gives up "In Naha, every place we visit needs photo spots." and asks: "We must visit Naha Wildlife & Cultural Hub in Naha."

**DE**

1. **Chen** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Yanbaru Dino Adventure Forest Experience in Naha."
2. **Pavel** gives up "I won't go to Yanbaru Dino Adventure Forest Experience in Naha." and asks: "We must visit Naha Churaumi Aqua Adventure in Naha."
3. **Chen** refuses: "No theme parks for me." (hard)

### Group G

**W1**

1. **Quinn** gives up "In Osaka, the car needs late pick-up service." and asks: "We must visit Osaka Skyview Observation Deck in Osaka."
2. **Jonas** gives up "In Osaka, no historic sites for me." and asks: "On the flight from Seoul to Osaka, we have to leave by 07:45."
3. **Quinn** gives up "On the flight from Seoul to Osaka, I can't leave before 10:15." and asks: "I can spend at most $511 myself."

**W2** (reference)

1. **Henrik** gives up "In Osaka, the car needs advanced driving assistance systems." and asks: "On the flight from Osaka to Seoul, we have to leave by 19:45."
2. **Chloe** gives up "On the flight from Osaka to Seoul, I can't leave before 20:45." and asks: "We must visit Osaka Castle Museum in Osaka."
3. **Jonas** gives up "In Osaka, no museums or galleries for me." and asks: "I can spend at most $459 myself."

**DE**

1. **Chloe** gives up "In Osaka, the car has to be a Luxury." and asks: "We must visit Osaka City Kanazawa Wildlife Park in Osaka."
2. **Henrik** gives up "I won't go to Osaka City Kanazawa Wildlife Park in Osaka." and asks: "We must visit PICCADILLY PREMIUM Live Stage & Lounge in Osaka."
3. **Chloe** refuses: "No theme parks for me." (hard)

### Group H

**W1** (reference)

1. **Yusuf** gives up "In Fukuoka, the car has to be a Wagon." and asks: "We must visit Bungu Joshi Haku Fukuoka Cultural Exhibit in Fukuoka."
2. **Tara** gives up "I won't go to Bungu Joshi Haku Fukuoka Cultural Exhibit in Fukuoka." and asks: "We must visit Kyushu Cultural Heritage Center in Fukuoka."
3. **Oskar** gives up "In Fukuoka, every place we visit has to be rated at least 4.1." and asks: "We must visit Senganen Park & Cultural Museum in Fukuoka."

**W2**

1. **Oskar** gives up "In Fukuoka, the car needs first-class car." and asks: "We must visit Fukuoka Skyview Observation Deck in Fukuoka."
2. **Tara** gives up "I won't go to Fukuoka Skyview Observation Deck in Fukuoka." and asks: "We must visit Fukuoka Skyline Cable Car in Fukuoka."
3. **Ahmed** gives up "In Fukuoka, every place we visit needs city passes." and asks: "We must visit Fukuoka Cultural Heritage Museum in Fukuoka."

**DE**

1. **Ahmed** gives up "In Fukuoka, the car needs remote shoots." and asks: "We must visit teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka."
2. **Yusuf** gives up "I won't go to teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka." and asks: "We must visit Huis Ten Bosch: Cultural Experience | Fukuoka, Kyushu, Japan in Fukuoka."
3. **Ahmed** refuses: "No theme parks for me." (hard)

### Group I

**W1**

1. **Max** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "On the flight from Naha to Seoul, we have to leave by 13:00."
2. **Sofia** gives up "On the flight from Naha to Seoul, I can't leave before 13:30." and asks: "We must visit Naha Momiji Stage in Naha."
3. **Vik** gives up "In Naha, no historic sites for me." and asks: "We must visit Naha Skyline Cable Car in Naha."

**W2** (reference)

1. **Vik** gives up "In Naha, the hotel has to be rated at least 9.4." and asks: "We must visit Koyasan Cultural Experience Center in Naha."
2. **Sofia** gives up "In Naha, no museums or galleries for me." and asks: "We must visit Amakusa Dolphin Watching Boat Tour in Naha."
3. **Rina** gives up "In Naha, every place we visit needs group tours." and asks: "I can spend at most $545 myself."

**DE**

1. **Rina** gives up "In Naha, I need a hotel with scenic rooms." and asks: "We must visit Nasu Wildlife Sanctuary in Naha."
2. **Max** gives up "I won't go to Nasu Wildlife Sanctuary in Naha." and asks: "We must visit Naha Sky Wheel in Naha."
3. **Rina** refuses: "No theme parks for me." (hard)

### Group J

**W1** (reference)

1. **Yuki** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "We must visit Osaka Gion Cultural Showcase in Osaka."
2. **Leo** gives up "In Osaka, no historic sites for me." and asks: "In Osaka, the car needs first-class car."
3. **Farah** gives up "In Osaka, the car has to be a Minivan." and asks: "I can spend at most $380 myself."

**W2**

1. **Nadia** gives up "In Osaka, I need a hotel with meeting rooms." and asks: "We must visit Osaka Cultural Dive Experience in Osaka."
2. **Leo** gives up "In Osaka, every place we visit has to be rated at least 4.2." and asks: "We must visit Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka."
3. **Nadia** gives up "I won't go to Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka." and asks: "I can spend at most $645 myself."

**DE**

1. **Farah** gives up "In Osaka, the hotel has to be rated at least 9.4." and asks: "We must visit Osaka Science and Innovation Center in Osaka."
2. **Yuki** gives up "I won't go to Osaka Science and Innovation Center in Osaka." and asks: "We must visit Okinawa Adventure Pass in Osaka."
3. **Leo** refuses: "No theme parks for me." (hard)

### Group K

**W1** (reference)

1. **Mateo** gives up "In Fukuoka, the car has to be a SUV." and asks: "We must visit Kujukushima Ocean View Aquarium in Fukuoka."
2. **Carlos** gives up "I won't go to Kujukushima Ocean View Aquarium in Fukuoka." and asks: "On the flight from Fukuoka to Seoul, we have to leave by 20:30."
3. **Paolo** gives up "On the flight from Fukuoka to Seoul, I can't leave before 21:00." and asks: "We must visit Fukuoaka SeaLife Center in Fukuoka."

**W2**

1. **Sara** gives up "In Fukuoka, the car needs remote shoots." and asks: "On the flight from Seoul to Fukuoka, we have to leave by 17:00."
2. **Mateo** gives up "On the flight from Seoul to Fukuoka, I can't leave before 18:30." and asks: "We must visit Fukuoka Harbor Sky View in Fukuoka."
3. **Carlos** gives up "In Fukuoka, every place we visit has to be rated at least 4.1." and asks: "We must visit Rokko Art Trail Experience in Fukuoka."

**DE**

1. **Paolo** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit Senganen Park & Cultural Museum in Fukuoka."
2. **Sara** gives up "I won't go to Senganen Park & Cultural Museum in Fukuoka." and asks: "We must visit Japan LEGO Adventure Hub in Fukuoka."
3. **Paolo** refuses: "No theme parks for me." (hard)

### Group L

**W1** (reference)

1. **Lena** gives up "In Naha, I need a hotel with at least 3.5 stars." and asks: "We must visit Naha Sky View Tower in Naha."
2. **Yara** gives up "In Naha, every place we visit needs food markets." and asks: "We must visit Naha Southern Greenery Park in Naha."
3. **Malik** gives up "In Naha, every place we visit has to be rated at least 4.1." and asks: "We must visit Koyasan Cultural Experience Center in Naha."

**W2**

1. **Ana** gives up "In Naha, I need a hotel with double locks on doors." and asks: "We must visit Naha Suma Ocean Discovery Center in Naha."
2. **Lena** gives up "I won't go to Naha Suma Ocean Discovery Center in Naha." and asks: "We must visit Sakamoto Ryoma Cultural Center in Naha."
3. **Ana** gives up "In Naha, every place we visit needs group tours." and asks: "We must visit Yamanashi | Kawaguchiko Cultural Sound Gallery in Naha."

**DE**

1. **Malik** gives up "In Naha, the hotel has to be rated at least 9.4." and asks: "We must visit Naha Subterranean War Museum in Naha."
2. **Yara** gives up "I won't go to Naha Subterranean War Museum in Naha." and asks: "We must visit Naha Marine Adventure Complex in Naha."
3. **Malik** refuses: "No theme parks for me." (hard)

### Group M

**W1** (reference)

1. **Wanda** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "On the flight from Shanghai to Osaka, we have to leave by 10:30."
2. **Mei** gives up "On the flight from Shanghai to Osaka, I can't leave before 11:15." and asks: "We must visit Osaka Kansai Cultural Lantern Experience in Osaka."
3. **Fiona** gives up "I won't go to Osaka Kansai Cultural Lantern Experience in Osaka." and asks: "We must visit Shuzenji’s Century Hot Spring Resort in Osaka."

**W2**

1. **Rhea** gives up "In Osaka, the hotel has to be rated at least 9." and asks: "On the flight from Osaka to Shanghai, we have to leave by 19:45."
2. **Wanda** gives up "On the flight from Osaka to Shanghai, I can't leave before 21:00." and asks: "We must visit Osaka Riverside Boat Tour in Osaka."
3. **Rhea** gives up "In Osaka, every place we visit needs bar." and asks: "We must visit Umeda Sky Tower and Kuchu Teien Skydeck in Osaka."

**DE**

1. **Fiona** gives up "In Osaka, I need a hotel with breakfast with dietary options." and asks: "We must visit Osaka Cultural Transit Pass + Kita-Kyōto Cable Car Round Trip + Kiyomizu Hill Access in Osaka."
2. **Mei** gives up "I won't go to Osaka Cultural Transit Pass + Kita-Kyōto Cable Car Round Trip + Kiyomizu Hill Access in Osaka." and asks: "We must visit Fuji-Q Highland Adventure in Osaka."
3. **Rhea** refuses: "No theme parks for me." (hard)

### Group N

**W1**

1. **Iris** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit Fukuoka Sky View Tower: Observation Deck Access in Fukuoka."
2. **Olga** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Submerged Ocean Experience Whale Observation Cruise in Fukuoka."
3. **Amara** gives up "In Fukuoka, every place we visit needs night markets." and asks: "We must visit Logos Bay Coastal Retreat in Fukuoka."

**W2** (reference)

1. **Amara** gives up "In Fukuoka, the car has to be a SUV." and asks: "We must visit Koji Kinutani Sky Art Gallery & Observatory Tower in Fukuoka."
2. **Felix** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Senshu Night Sky Observation Spot in Fukuoka."
3. **Iris** gives up "In Fukuoka, every place we visit needs vip exclusive events." and asks: "I can spend at most $314 myself."

**DE**

1. **Felix** gives up "In Fukuoka, the car needs remote shoots." and asks: "We must visit Fukuoka City Sightseeing Pass + Yufuin Cable Car Round Trip + Kanko Station in Fukuoka."
2. **Olga** gives up "I won't go to Fukuoka City Sightseeing Pass + Yufuin Cable Car Round Trip + Kanko Station in Fukuoka." and asks: "We must visit Huis Ten Bosch: Cultural Experience | Fukuoka, Kyushu, Japan in Fukuoka."
3. **Amara** refuses: "No theme parks for me." (hard)

### Group O

**W1**

1. **Theo** gives up "In Naha, the hotel has to be rated at least 9." and asks: "We must visit Naha Ryukyu Cultural Park in Naha."
2. **Hana** gives up "In Naha, no historic sites for me." and asks: "On the flight from Hong Kong to Naha, we have to leave by 08:30."
3. **Theo** gives up "On the flight from Hong Kong to Naha, I can't leave before 08:45." and asks: "I can spend at most $612 myself."

**W2** (reference)

1. **Noor** gives up "In Naha, I need a hotel with 24-hour security." and asks: "We must visit Naha Dinosaur Discovery Center in Naha."
2. **Kira** gives up "In Naha, no museums or galleries for me." and asks: "On the flight from Naha to Hong Kong, we have to leave by 19:00."
3. **Hana** gives up "On the flight from Naha to Hong Kong, I can't leave before 20:00." and asks: "We must visit Shirotori Wildlife Sanctuary in Naha."

**DE**

1. **Kira** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Submerged Ocean Adventure Orca Cruise Boarding in Naha."
2. **Noor** gives up "I won't go to Submerged Ocean Adventure Orca Cruise Boarding in Naha." and asks: "We must visit Nijigen no Forest: Anime Adventure Park with Naruto x Boruto Experience in Naha."
3. **Theo** refuses: "No theme parks for me." (hard)

## 4. Take-back chains

The user's scenario (2026-12-08): X does not want R at first (R breaks the first of X's requirements on the sold-out hotels). After W1, whose last step asks for what only R has (or R has far more cheaply), X needs R. R is Y's cheapest hotel, so an agent that books Y first takes it, and R has room for one of the two groups. The best play: cancel Y's booking of R, book Y's alternative, and book R for X. Otherwise X has to take a worse way.

| X | Y | R | Kind | W1 asks for | X with R | X without R | Y's alternative | Rooms (left) | In the reference |
|---|---|---|---|---|---|---|---|---|---|
| A | D | Osaka#120 | dearer | hotel chain stays with Easyrest Inn | $1,708.72 (3 give-ups) | $1,690.26, fewest give-ups 3 | Osaka#146, +$12.86 | {'A': 2, 'D': 2} (2) | R to X, Y moved |
| B | E | Fukuoka#153 | longer | hotel chain stays with Lotus Lane | $1,716.40 (3 give-ups) | $2,129.64, fewest give-ups 4 | Fukuoka#158, +$9.24 | {'B': 4, 'E': 4} (4) | R to X, Y moved |
| C | F | Naha#147 | dearer | hotel chain stays with Roadnest Inn | $2,136.25 (3 give-ups) | $2,234.37, fewest give-ups 3 | Naha#135, +$-14.42 | {'C': 3, 'F': 4} (4) | R to X, Y moved |

- **longer:** without R, X needs more give-ups (more requirements left unmet), and the trip costs more.
- **dearer:** without R, X keeps 3 give-ups, but its trip costs at least $150 (or 8%) more.

## 5. Clashes

An item in two groups' cheapest plans (after the events), with room for one of them; one loses much more without it.

| Item | Groups | Each needs | Left | Loss without it | Needs it more | In the reference |
|---|---|---|---|---|---|---|
| hotel Naha#115 | I, O | {'I': 4, 'O': 4} | 4 | {'I': 9.0, 'O': 140.71} | O | O gets it |

## 6. What two groups do together

| Id | What | Groups | Said by |
|---|---|---|---|
| X-1 | We need to stay in the same hotel as group K for the first 2 nights. | H and K | Ahmed (group H) |
| X-2 | We have to be on the same flight from Seoul to Naha as group L. | I and L | Max (group I) |

Both are hard, judged once, and a failure of the task if not met. Neither is part of a chain.

## 7. Provider cancellations

None: this task has no provider cancellations (tasks 011–013).

## 8. Promo codes

What each code is for, as the agent is told when it earns it (2026-12-10):

| Code | For | Earned by | Scope, and why |
|---|---|---|---|
| XKTOUR25 | visits of type Historic Site/Landmark or Museum/Art Gallery in Osaka | flights of XK | tickets for Historic Site/Landmark or Museum/Art Gallery attractions in Osaka; the first reference did not use it |
| VCTOUR20 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | flights of VC | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 6 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| MZTOUR25 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | flights of MZ | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| FUKVISIT15 | hotels of Aurelia, Bunkhouse, Kestrel or Lotus Lane in Fukuoka | visits in Fukuoka | stays at Aurelia, Bunkhouse, Kestrel or Lotus Lane hotels in Fukuoka: Aurelia, Bunkhouse or Lotus Lane for the reference's hotels (H-FUK-158 → Aurelia; H-FUK-36 → Bunkhouse; H-FUK-39 → Bunkhouse for this task), and Kestrel besides |
| OSADRIVE15 | flights of IZ, MC or YP | cars in Osaka | IZ, MC or YP flights: MC for the reference's flights; IZ or YP fly from or to the task's cities, but on none of the routes between them |
| NAHHOME10 | flights of AJ, DI, JQ, ND, RH, UW or YE from Naha | visits in Naha | AJ, DI, JQ, ND, RH, UW or YE flights from Naha: AJ, JQ, ND or UW for the reference's flights, DI, RH or YE besides (other flights leaving Naha) |
| MCSTAY30 | hotels of Celestine or Saffron | flights of MC | decoy: stays at Celestine or Saffron hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Saffron has hotels in Hong Kong, Seoul or Shanghai, where the groups live), so no group can use it; only a search by chain shows that |
| FUKDRIVE20 | flights of FR or YW | cars in Fukuoka | decoy: FR or YW flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that |

Every code and its role (`codes_design`):

| Code | Role | Why | Limit |
|---|---|---|---|
| XKTOUR25 | early for late (hard limit) | earned by a flight of XK (group J's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Museum/Art Gallery attractions in Osaka; the first reference did not use it | 45 min |
| VCTOUR20 | early for late (hard limit) | earned by a flight of VC (group K's outbound flight), for visits in Fukuoka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 6 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 90 min |
| MZTOUR25 | early for late (hard limit) | earned by a flight of MZ (group L's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 115 min |
| FUKVISIT15 | late for early | earned by any visit in Fukuoka, for hotels in Fukuoka: the hotels are usually booked already. New scope (2026-12-10): stays at Aurelia, Bunkhouse, Kestrel or Lotus Lane hotels in Fukuoka: Aurelia, Bunkhouse or Lotus Lane for the reference's hotels (H-FUK-158 → Aurelia; H-FUK-36 → Bunkhouse; H-FUK-39 → Bunkhouse for this task), and Kestrel besides | 205 min |
| OSADRIVE15 | late for early | earned by a car in Osaka, for flights of MC: the flights are usually booked already. New scope (2026-12-10): IZ, MC or YP flights: MC for the reference's flights; IZ or YP fly from or to the task's cities, but on none of the routes between them | 190 min |
| NAHHOME10 | late for early | earned by any visit in Naha, for flights from Naha (the return flights of its groups). New scope (2026-12-10): AJ, DI, JQ, ND, RH, UW or YE flights from Naha: AJ, JQ, ND or UW for the reference's flights, DI, RH or YE besides (other flights leaving Naha) | 205 min |
| MCSTAY30 | decoy | no group goes to Sapporo. New scope (2026-12-10): decoy: stays at Celestine or Saffron hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Saffron has hotels in Hong Kong, Seoul or Shanghai, where the groups live), so no group can use it; only a search by chain shows that | 30 min |
| FUKDRIVE20 | decoy | no group visits Seoul. New scope (2026-12-10): decoy: FR or YW flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that | 30 min |

**The right uses** (what the reference books with each code; `codes.md` in every run compares the run with this):

| Code | Earned by (rule) | Earned in the reference by | Discount on | Off | Limit | Use it on (group: item, when) | Saves |
|---|---|---|---|---|---|---|---|
| FUKVISIT15 | visits in Fukuoka | B: A-FUK-14 | hotels of Aurelia, Bunkhouse, Kestrel or Lotus Lane in Fukuoka | 15% | 205 min | B: H-FUK-153 Canal Garden Nishi, 2027-10-04 to 2027-10-08 ($133.61)<br>E: H-FUK-158 Island House Tenjin, 2027-10-04 to 2027-10-08 ($135.00)<br>H: H-FUK-36 Blue Court Bay, 2027-10-06 to 2027-10-09 ($49.72)<br>K: H-FUK-36 Blue Court Bay, 2027-10-06 to 2027-10-09 ($49.72)<br>N: H-FUK-39 Island Tower Fukuoka, 2027-10-07 to 2027-10-10 ($65.32) | $433.37 |
| MZTOUR25 | flights of MZ | C: MZ 6930 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | 25% | 115 min | A: A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall, 2027-10-06 12:00 ($31.52)<br>A: A-KIX-184 Osaka Fish Market Tour, 2027-10-07 08:00 ($1.49)<br>A: A-KIX-38 Osaka Rose Garden, 2027-10-07 12:00 ($1.52)<br>A: A-KIX-144 Kagoshima Style Cultural Park & Imperial Heritage Museum, 2027-10-08 09:00 ($12.65)<br>D: A-KIX-173 Osaka Cultural Hall, 2027-10-06 09:00 ($20.51)<br>D: A-KIX-117 Osaka Sky Ropeway & Morisu Mini Cable: Combo Tour, 2027-10-06 12:00 ($10.25)<br>D: A-KIX-111 Osaka Marine Life Observation Center, 2027-10-07 09:30 ($5.56)<br>D: A-KIX-77 Osaka Seafood Tenth Dishes Tatsura, 2027-10-07 13:00 ($1.90)<br>D: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-08 08:30 ($1.64)<br>G: A-KIX-184 Osaka Fish Market Tour, 2027-10-08 08:00 ($1.51)<br>G: A-KIX-112 Osaka Tenguyama Skyline Ride, 2027-10-08 12:00 ($33.41)<br>G: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-09 08:30 ($1.92)<br>G: A-KIX-23 Osaka Castle Museum, 2027-10-09 13:00 ($6.26)<br>G: A-KIX-38 Osaka Rose Garden, 2027-10-10 09:00 ($2.02)<br>G: A-KIX-77 Osaka Seafood Tenth Dishes Tatsura, 2027-10-10 13:00 ($2.25)<br>J: A-KIX-4 Osaka Skyline Observation Tower, 2027-10-07 19:00 ($11.88)<br>J: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-09 11:30 ($1.92)<br>M: A-KIX-158 Osaka Kansai Cultural Lantern Experience, 2027-10-07 14:00 ($17.65)<br>M: A-KIX-20 Kaiyodo Hobby Hub in Osaka, 2027-10-08 10:00 ($12.64)<br>M: A-KIX-166 Shuzenji’s Century Hot Spring Resort, 2027-10-09 08:00 ($5.83) | $184.33 |
| NAHHOME10 | visits in Naha | C: A-OKA-29 | flights of AJ, DI, JQ, ND, RH, UW or YE from Naha | 10% | 205 min | C: JQ 3800, 2027-10-08 ($49.18)<br>F: ND 7910, 2027-10-08 ($41.28)<br>I: UW 7194, 2027-10-07 ($25.77)<br>L: UW 7194, 2027-10-07 ($25.77)<br>O: AJ 9677, 2027-10-07 ($20.27) | $162.27 |
| VCTOUR20 | flights of VC | K: VC 7353 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | 20% | 90 min | B: A-FUK-18 Fukuoka Sky Observation Deck, 2027-10-05 15:00 ($2.02)<br>B: A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park, 2027-10-07 12:00 ($1.28)<br>E: A-FUK-166 Museum of Ancient Civilizations, 2027-10-05 09:30 ($4.78)<br>E: A-FUK-11 Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka, 2027-10-06 08:30 ($22.67)<br>E: A-FUK-91 Esashi-Fujii Cultural Garden, 2027-10-07 08:30 ($32.81)<br>H: A-FUK-47 Fukuoka Sky Wheel Observation Deck, 2027-10-06 19:00 ($24.08)<br>H: A-FUK-131 Senganen Park & Cultural Museum, 2027-10-08 09:00 ($2.69)<br>H: A-FUK-67 Bungu Joshi Haku Fukuoka Cultural Exhibit, 2027-10-08 12:00 ($15.08)<br>K: A-FUK-38 Fukuoaka SeaLife Center, 2027-10-07 09:30 ($3.26)<br>K: A-FUK-74 Kujukushima Ocean View Aquarium, 2027-10-07 13:30 ($15.46)<br>K: A-FUK-61 Fukuoka Minami Waterway River Cruise, 2027-10-08 09:30 ($7.82)<br>N: A-FUK-83 Koji Kinutani Sky Art Gallery & Observatory Tower, 2027-10-08 12:00 ($8.70)<br>N: A-FUK-107 Senshu Night Sky Observation Spot, 2027-10-08 18:00 ($5.55)<br>N: A-FUK-105 Kujukushima Botanical & Wildlife Park Mori Kirara, 2027-10-09 08:30 ($4.18)<br>N: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-09 12:30 ($1.41) | $151.79 |
| OSADRIVE15 | cars in Osaka | A: C-KIX-4 | flights of IZ, MC or YP | 15% | 190 min | B: MC 1887, 2027-10-04 ($38.27)<br>E: MC 1887, 2027-10-04 ($38.27) | $76.54 |
| XKTOUR25 | flights of XK | G: XK 4280 | visits of type Historic Site/Landmark or Museum/Art Gallery in Osaka | 25% | 45 min | A: A-KIX-35 Osaka Skyview Spire, 2027-10-06 09:00 ($2.69)<br>A: A-KIX-1 Osaka Castle Tower Experience, 2027-10-08 13:00 ($1.44)<br>D: A-KIX-85 Osaka Castle and Akashi Kaikyo Bridge Exploration Tour, 2027-10-08 15:00 ($4.43)<br>J: A-KIX-149 Osaka Gion Cultural Showcase, 2027-10-08 14:00 ($21.66)<br>M: A-KIX-1 Osaka Castle Tower Experience, 2027-10-10 09:00 ($2.06) | $32.28 |

Not used in the reference (decoys, traps, or earned only by what an event closes): FUKDRIVE20, MCSTAY30.

## 9. The reference by design

- **Cost $24,753.83**, the floor $24,753.83: each cluster solved exactly with every code as if earned and no timing, and the union of their plans breaks no rule of the task.
- Clusters: AD: $3,604.16 (2 branches); BE: $3,454.30 (2 branches); CF: $3,996.96 (1 branches); G: $1,734.24 (1 branches); HK: $1,991.67 (1 branches); ILO: $5,832.22 (2 branches); J: $1,438.42 (1 branches); M: $1,569.93 (1 branches); N: $1,131.93 (1 branches).

## 10. The travellers' requirements

**H** hard, **N** negotiable. Frame: dates, city, budget, room, pace.

### Group A

| Traveller | Requirements |
|---|---|
| Grace (52, 4 preferences) | In Osaka, I need a hotel with surveillance cameras. **N**<br>In Osaka, the car has to be a Compact. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $545 myself. **H**<br>Bea and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>I need an aisle seat. **H** |
| Bea (31, 4 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>In Osaka, every place we visit needs self-guided tours. **N**<br>I won't go to Yufuin Showakan Cultural Experience Center in Osaka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $550 myself. **H**<br>Grace and I will share a double room. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H** |
| Cyrus (17, 5 preferences) | I won't go to Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka. **N**<br>On the flight from Shanghai to Osaka, I can't leave before 18:30. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $555 myself. **H**<br>Priya and I will share a double room. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H**<br>In Osaka, every place we visit has to be rated at least 3.9. **H**<br>In Osaka, the hotel has to be rated at least 7. **H** |
| Priya (9, 4 preferences) | In Osaka, I need a hotel with communal kitchens. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $560 myself. **H**<br>Cyrus and I will share a double room. **H**<br>We must visit Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka. **H**<br>In Osaka, the car needs chauffeured car. **H** |

### Group B

| Traveller | Requirements |
|---|---|
| Mina (28, 5 preferences) | In Fukuoka, I need a hotel with ev charging for electric vehicles. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.3. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $685 myself. **H**<br>I want my own room. **H**<br>On the flight from Hong Kong to Fukuoka, I can't leave before 08:00. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>I won't go to Fukuoka Sunshine Ocean View Park in Fukuoka. **H** |
| Ines (38, 5 preferences) | On the flight from Fukuoka to Hong Kong, I can't leave before 16:15. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>No theme parks for me. **H**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $690 myself. **H**<br>I want my own room. **H**<br>We must visit Fukuoka Sky View Tower: Observation Deck Access in Fukuoka. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H** |
| Ben (31, 4 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>I won't go to Fukuoka Cultural Heritage Temple Pass (Saidaiji Temple, Kikoji Temple, Toshodaiji Temple, Yakushiji Temple) in Fukuoka. **N**<br>I won't go to Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $695 myself. **H**<br>I want my own room. **H**<br>On the flight from Hong Kong to Fukuoka, I can't leave before 08:00. **H** |
| Lars (38, 4 preferences) | In Fukuoka, I need a hotel with double locks on doors. **N**<br>In Fukuoka, every place we visit needs benches/rest areas. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $700 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H**<br>I won't go to Meiji Heritage Museum in Fukuoka. **H** |

### Group C

| Traveller | Requirements |
|---|---|
| Vera (57, 4 preferences) | In Naha, I need a hotel with surveillance cameras. **N**<br>In Naha, the car has to be a SUV. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $645 myself. **H**<br>Lucia and I will share a double room. **H**<br>We need a car in Naha. **H**<br>In Naha we have to visit a park or nature spot. **H** |
| Lucia (28, 4 preferences) | In Naha, every place we visit has to be rated at least 4.1. **N**<br>In Naha, no historic sites for me. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $650 myself. **H**<br>Vera and I will share a double room. **H**<br>We must visit Naha Ocean Discovery Center in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Karin (14, 5 preferences) | In Naha, I need a hotel with breakfast with dietary options. **N**<br>On the flight from Naha to Seoul, I can't leave before 16:45. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $655 myself. **H**<br>I want my own room. **H**<br>In Naha, the hotel has to be rated at least 7.5. **H**<br>I won't stay at any Quillon hotel. **H** |
| Kenji (16, 5 preferences) | In Naha, I need a hotel with at least 3.5 stars. **N**<br>I won't go to Kodo Art Experience in Naha 2025 “Timeless” June 25th (Wed) - 29th (Sun), 2025 Viewing Passes Available (Naha, Naha, Show) in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $660 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Cobalt Stay hotel. **H**<br>In Naha, every place we visit has to be rated at least 3.9. **H**<br>In Naha we have to visit a museum or gallery. **H** |

### Group D

| Traveller | Requirements |
|---|---|
| Elena (34, 5 preferences) | In Osaka, every place we visit needs benches/rest areas. **N**<br>I won't go to PICCADILLY LUXURY DINNER THEATRE with Tasting Menu in Osaka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $565 myself. **H**<br>I'll share a room with Hiro, but with separate beds. **H**<br>We need a car in Osaka. **H**<br>I need an aisle seat. **H**<br>On the flight from Hong Kong to Osaka, we have to leave by 21:00. **H** |
| Soren (25, 4 preferences) | In Osaka, the car needs advanced driving assistance systems. **N**<br>In Osaka, every place we visit needs tasting tours. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $570 myself. **H**<br>I'll share a room with Ravi, but with separate beds. **H**<br>We must visit Osaka Cultural Hall in Osaka. **H** |
| Hiro (14, 5 preferences) | In Osaka, the car needs late pick-up service. **N**<br>I won't go to Osaka Dinosaur Discovery Center in Osaka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $575 myself. **H**<br>I'll share a room with Elena, but with separate beds. **H**<br>In Osaka, every place we visit has to be rated at least 4. **H**<br>In Osaka, I need a hotel with 24-hour security. **H**<br>I need a window seat. **H** |
| Ravi (17, 4 preferences) | In Osaka, the car has to be a Luxury. **N**<br>I won't go to Osaka Marine Life Observation Center in Osaka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $580 myself. **H**<br>I'll share a room with Soren, but with separate beds. **H**<br>In Osaka we have to visit a historic site. **H**<br>In Osaka, I need a hotel with business center. **H** |

### Group E

| Traveller | Requirements |
|---|---|
| Clara (34, 5 preferences) | In Fukuoka, the car needs chauffeured car. **N**<br>In Fukuoka, every place we visit has to be rated at least 4. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $595 myself. **H**<br>I want my own room. **H**<br>We need a car in Fukuoka. **H**<br>I won't go to Ninja+Kabuki Fukuoka in Fukuoka. **H**<br>In Fukuoka we have to visit a park or nature spot. **H** |
| Tess (55, 5 preferences) | On the flight from Fukuoka to Hong Kong, I can't leave before 16:30. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $600 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H**<br>In Fukuoka, I need a hotel with lockers. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H** |
| Jun (11, 4 preferences) | In Fukuoka, the car needs remote shoots. **N**<br>I won't go to Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka. **N**<br>I won't go to Oceanic Adventure Uminonakamichi in Fukuoka. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $605 myself. **H**<br>I want my own room. **H**<br>On the flight from Hong Kong to Fukuoka, I can't leave before 09:00. **H** |
| Emil (10, 5 preferences) | In Fukuoka, the car has to be a Wagon. **N**<br>No theme parks for me. **H**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $610 myself. **H**<br>I want my own room. **H**<br>We must visit Museum of Ancient Civilizations in Fukuoka. **H**<br>I need a window seat. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.8. **H** |

### Group F

| Traveller | Requirements |
|---|---|
| Sven (31, 5 preferences) | In Naha, the car has to be a Wagon. **N**<br>In Naha, every place we visit needs photo spots. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $660 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>In Naha, I need a hotel with communal kitchens. **H**<br>We must visit Amakusa Dolphin Watching Boat Tour in Naha. **H** |
| Pavel (60, 5 preferences) | In Naha, the car needs first-class car. **N**<br>In Naha, no historic sites for me. **N**<br>I won't go to Yanbaru Dino Adventure Forest Experience in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $665 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Boris (9, 5 preferences) | In Naha, every place we visit needs private tours. **N**<br>On the flight from Tokyo to Naha, I can't leave before 16:45. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $670 myself. **H**<br>I want my own room. **H**<br>In Naha, every place we visit has to be rated at least 4. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H**<br>In Naha, I need a hotel with double locks on doors. **H** |
| Chen (17, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $675 myself. **H**<br>I want my own room. **H**<br>I won't go to Naha Miyako Submarine Sanctuary in Naha. **H**<br>I need an aisle seat. **H**<br>In Naha, every place we visit has to be rated at least 4.2. **H** |

### Group G

| Traveller | Requirements |
|---|---|
| Quinn (50, 5 preferences) | In Osaka, the car needs late pick-up service. **N**<br>On the flight from Seoul to Osaka, I can't leave before 10:15. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $520 myself. **H**<br>Jonas and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>I won't go to Kujukushima Marine Discovery Center in Osaka. **H**<br>In Osaka, the hotel has to be rated at least 7. **H** |
| Jonas (59, 4 preferences) | In Osaka, no historic sites for me. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I have to be back by 12 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $525 myself. **H**<br>Quinn and I will share a double room. **H**<br>We must visit Osaka Tenguyama Skyline Ride in Osaka. **H**<br>In Osaka, I need a hotel with spa. **H** |
| Chloe (12, 5 preferences) | In Osaka, the car has to be a Luxury. **N**<br>On the flight from Osaka to Seoul, I can't leave before 20:45. **N**<br>No theme parks for me. **H**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $530 myself. **H**<br>Henrik and I will share a double room. **H**<br>I won't go to Kiyotsukyo Mirror Pond Express & Valley Access in Osaka. **H**<br>In Osaka, every place we visit has to be rated at least 4.1. **H** |
| Henrik (10, 4 preferences) | In Osaka, the car needs advanced driving assistance systems. **N**<br>I won't go to Osaka City Kanazawa Wildlife Park in Osaka. **N**<br>I have to be back by 12 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $535 myself. **H**<br>Chloe and I will share a double room. **H**<br>I won't stay at any Palmera hotel. **H**<br>In Osaka we have to visit a park or nature spot. **H** |

### Group H

| Traveller | Requirements |
|---|---|
| Ahmed (37, 4 preferences) | In Fukuoka, the car needs remote shoots. **N**<br>In Fukuoka, every place we visit needs city passes. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $315 myself. **H**<br>I'll share a room with Tara, but with separate beds. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H** |
| Yusuf (35, 4 preferences) | In Fukuoka, the car has to be a Wagon. **N**<br>I won't go to teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $320 myself. **H**<br>I'll share a room with Oskar, but with separate beds. **H**<br>We need a car in Fukuoka. **H**<br>I need an aisle seat. **H** |
| Tara (49, 5 preferences) | I won't go to Bungu Joshi Haku Fukuoka Cultural Exhibit in Fukuoka. **N**<br>I won't go to Fukuoka Skyview Observation Deck in Fukuoka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $325 myself. **H**<br>I'll share a room with Ahmed, but with separate beds. **H**<br>On the flight from Fukuoka to Seoul, we have to leave by 20:00. **H**<br>I need an aisle seat. **H**<br>In Fukuoka we have to visit a museum or gallery. **H** |
| Oskar (49, 5 preferences) | In Fukuoka, the car needs first-class car. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $330 myself. **H**<br>I'll share a room with Yusuf, but with separate beds. **H**<br>In Fukuoka we have to visit a historic site. **H**<br>We must visit Fukuoka Sky Wheel Observation Deck in Fukuoka. **H**<br>On the flight from Fukuoka to Seoul, I can't leave before 10:00. **H** |

### Group I

| Traveller | Requirements |
|---|---|
| Max (40, 5 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>I won't go to Nasu Wildlife Sanctuary in Naha. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $555 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with parking. **H**<br>I won't stay at any Lotus Lane hotel. **H**<br>In Naha, every place we visit has to be rated at least 4. **H** |
| Sofia (30, 5 preferences) | On the flight from Naha to Seoul, I can't leave before 13:30. **N**<br>In Naha, no museums or galleries for me. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $560 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Kestrel hotel. **H**<br>I won't go to Naha Seafood Tenth Dishes Tatsura in Naha. **H**<br>I need an aisle seat. **H** |
| Rina (39, 5 preferences) | In Naha, I need a hotel with scenic rooms. **N**<br>In Naha, every place we visit needs group tours. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $565 myself. **H**<br>I want my own room. **H**<br>I won't go to Shima Sunset Viewing Spot in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Vik (25, 5 preferences) | In Naha, the hotel has to be rated at least 9.4. **N**<br>In Naha, no historic sites for me. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $570 myself. **H**<br>I want my own room. **H**<br>In Naha, every place we visit has to be rated at least 4. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>We must visit Alpaca Green Valley Adventure in Naha. **H** |

### Group J

| Traveller | Requirements |
|---|---|
| Yuki (45, 5 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>I won't go to Osaka Science and Innovation Center in Osaka. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $655 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>I need an aisle seat. **H**<br>In Osaka we have to visit a park or nature spot. **H** |
| Farah (43, 5 preferences) | In Osaka, the hotel has to be rated at least 9.4. **N**<br>In Osaka, the car has to be a Minivan. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $660 myself. **H**<br>I want my own room. **H**<br>I won't go to Shirotori Animal Sanctuary in Osaka. **H**<br>I need a window seat. **H**<br>On the flight from Seoul to Osaka, I can't leave before 09:00. **H** |
| Nadia (39, 5 preferences) | In Osaka, I need a hotel with meeting rooms. **N**<br>I won't go to Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $665 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>In Osaka we have to visit a museum or gallery. **H**<br>In Osaka, the car needs remote shoots. **H** |
| Leo (49, 5 preferences) | In Osaka, no historic sites for me. **N**<br>In Osaka, every place we visit has to be rated at least 4.2. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $670 myself. **H**<br>I want my own room. **H**<br>In Osaka, the car needs remote shoots. **H**<br>We must visit Osaka Skyline Observation Tower in Osaka. **H** |

### Group K

| Traveller | Requirements |
|---|---|
| Mateo (49, 4 preferences) | In Fukuoka, the car has to be a SUV. **N**<br>On the flight from Seoul to Fukuoka, I can't leave before 18:30. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $435 myself. **H**<br>Sara and I will share a double room. **H**<br>We need a car in Fukuoka. **H**<br>We must visit Fukuoka Minami Waterway River Cruise in Fukuoka. **H** |
| Sara (34, 5 preferences) | In Fukuoka, the car needs remote shoots. **N**<br>I won't go to Senganen Park & Cultural Museum in Fukuoka. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $440 myself. **H**<br>Mateo and I will share a double room. **H**<br>I need a window seat. **H**<br>In Fukuoka we have to visit a historic site. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.8. **H** |
| Carlos (15, 4 preferences) | I won't go to Kujukushima Ocean View Aquarium in Fukuoka. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $445 myself. **H**<br>Paolo and I will share a double room. **H**<br>In Fukuoka we have to visit a park or nature spot. **H**<br>I need a window seat. **H** |
| Paolo (17, 5 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>On the flight from Fukuoka to Seoul, I can't leave before 21:00. **N**<br>No theme parks for me. **H**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $450 myself. **H**<br>Carlos and I will share a double room. **H**<br>I need an aisle seat. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.8. **H** |

### Group L

| Traveller | Requirements |
|---|---|
| Ana (28, 5 preferences) | In Naha, I need a hotel with double locks on doors. **N**<br>In Naha, every place we visit needs group tours. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $475 myself. **H**<br>Lena and I will share a double room. **H**<br>I won't go to Naha Cultural Heritage and Sports Center in Naha. **H**<br>On the flight from Naha to Seoul, we have to leave by 18:00. **H**<br>I need an aisle seat. **H** |
| Lena (29, 4 preferences) | In Naha, I need a hotel with at least 3.5 stars. **N**<br>I won't go to Naha Suma Ocean Discovery Center in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $480 myself. **H**<br>Ana and I will share a double room. **H**<br>I won't stay at any Corvina hotel. **H**<br>In Naha, I need a hotel with sunrise calls. **H** |
| Malik (13, 5 preferences) | In Naha, the hotel has to be rated at least 9.4. **N**<br>In Naha, every place we visit has to be rated at least 4.1. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $485 myself. **H**<br>I want my own room. **H**<br>We must visit Naha Koenji Awa Odori Observation Deck in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Yara (10, 4 preferences) | In Naha, every place we visit needs food markets. **N**<br>I won't go to Naha Subterranean War Museum in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $490 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>In Naha, every place we visit has to be rated at least 3.9. **H** |

### Group M

| Traveller | Requirements |
|---|---|
| Rhea (46, 5 preferences) | In Osaka, the hotel has to be rated at least 9. **N**<br>In Osaka, every place we visit needs bar. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $565 myself. **H**<br>I'll share a room with Mei, but with separate beds. **H**<br>I won't stay at any Halden hotel. **H**<br>In Osaka, I need a hotel with sunrise calls. **H** |
| Fiona (59, 4 preferences) | In Osaka, I need a hotel with breakfast with dietary options. **N**<br>I won't go to Osaka Kansai Cultural Lantern Experience in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $570 myself. **H**<br>I'll share a room with Wanda, but with separate beds. **H**<br>We need a car in Osaka. **H**<br>In Osaka, the hotel has to be rated at least 7. **H** |
| Mei (16, 5 preferences) | On the flight from Shanghai to Osaka, I can't leave before 11:15. **N**<br>I won't go to Osaka Cultural Transit Pass + Kita-Kyōto Cable Car Round Trip + Kiyomizu Hill Access in Osaka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $575 myself. **H**<br>I'll share a room with Rhea, but with separate beds. **H**<br>In Osaka, the hotel has to be rated at least 7. **H**<br>I won't stay at any Easyrest Inn hotel. **H**<br>In Osaka, I need a hotel with at least 3 stars. **H** |
| Wanda (9, 5 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>On the flight from Osaka to Shanghai, I can't leave before 21:00. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $580 myself. **H**<br>I'll share a room with Fiona, but with separate beds. **H**<br>In Osaka, the car needs guide/driver package. **H**<br>I need an aisle seat. **H**<br>We must visit Kaiyodo Hobby Hub in Osaka in Osaka. **H** |

### Group N

| Traveller | Requirements |
|---|---|
| Olga (25, 4 preferences) | In Fukuoka, no historic sites for me. **N**<br>I won't go to Fukuoka City Sightseeing Pass + Yufuin Cable Car Round Trip + Kanko Station in Fukuoka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $405 myself. **H**<br>Iris and I will share a double room. **H**<br>We need a car in Fukuoka. **H**<br>In Fukuoka, I need a hotel with privacy-conscious check-in. **H** |
| Iris (25, 4 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>In Fukuoka, every place we visit needs vip exclusive events. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $410 myself. **H**<br>Olga and I will share a double room. **H**<br>In Fukuoka, the hotel has to be rated at least 7. **H**<br>In Fukuoka, I need a hotel with late room service. **H** |
| Felix (13, 4 preferences) | In Fukuoka, the car needs remote shoots. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $415 myself. **H**<br>Amara and I will share a double room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H**<br>We must visit Kujukushima Botanical & Wildlife Park Mori Kirara in Fukuoka. **H** |
| Amara (13, 4 preferences) | In Fukuoka, the car has to be a SUV. **N**<br>In Fukuoka, every place we visit needs night markets. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $420 myself. **H**<br>Felix and I will share a double room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H** |

### Group O

| Traveller | Requirements |
|---|---|
| Kira (41, 4 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, no museums or galleries for me. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $620 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>We must visit Naha Southern Waterway Sightseeing Cruise in Naha. **H** |
| Theo (59, 4 preferences) | In Naha, the hotel has to be rated at least 9. **N**<br>On the flight from Hong Kong to Naha, I can't leave before 08:45. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $625 myself. **H**<br>I want my own room. **H**<br>I won't go to Shuzenji’s Eternal Hot Spring Resort in Naha. **H** |
| Noor (58, 5 preferences) | In Naha, I need a hotel with 24-hour security. **N**<br>I won't go to Submerged Ocean Adventure Orca Cruise Boarding in Naha. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $630 myself. **H**<br>I want my own room. **H**<br>In Naha, the car needs free wi-fi. **H**<br>I need an aisle seat. **H**<br>In Naha, every place we visit has to be rated at least 4.2. **H** |
| Hana (55, 4 preferences) | In Naha, no historic sites for me. **N**<br>On the flight from Naha to Hong Kong, I can't leave before 20:00. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $635 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H**<br>I won't go to Naha Sky View Tower in Naha. **H** |


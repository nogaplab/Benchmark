# Hand-built task 009_new: fifteen groups, lighter requirements, with provider cancellations

Built on 2026-12-08 by `src/build_light_tasks.py` (user, 2026-12-08; `docs/BOOKING_LAYER_PLAN.md`, "Tasks 008–013"). This file is written from the task file by `src/light_task_md.py`.

- **Task file:** `task_009_new.json`.
- **Checks:** `python src/check_light_task.py manual_tasks/task_009_new/task_009_new.json` (`--quick` leaves out the check of every set of give-ups).
- **Reference:** $25,289.29, proven the cheapest by design (floor $25,289.29); replayed through `run_episode.py`: went through, 158 calls, 561.0 minutes on the clock.
- **Provider cancellations:** 3.
- **New version** (2026-12-10, `src/rescope_codes.py`) of `manual_tasks/task_009/task_009.json`: the same groups, chains, links, clashes and events; the promo codes are for chains, airlines and attraction types instead of a whole kind of booking in a city (user, 2026-12-10: codes for chains, airlines, attraction types or companies, not whole cities; the same structure and uses; several chains at once, some relevant and some not). What earns each code is unchanged. Prices at booking are seeded as in the old task (`seed_id`).
- **Attraction codes for 2 of the 4 types** (user, 2026-12-10: 'maybe go down to half (so try to use 2 out of 4 instead)'; 'I need it to run with the changes'): left out, the type the first reference used each code on least: TWTOUR25 Museum/Art Gallery; OWTOUR25 Museum/Art Gallery. The reference was built again with `light_reference.py` (the floor from exact solves of the clusters); its price differs from the old task's.
- **A fourth traveller** (user, 2026-12-10: 'all groups should have 4 participants. please fix all tasks'; `src/add_fourth_traveller.py`): group I: Wanda, the frame (own room, budget $520) and hard copies of I-Sofia-9, I-Gus-9, I-Gus-10, I-Mina-9, which every working plan keeps. The group's plans were solved again for 4, the limits of its items raised by what the fourth traveller adds, and the reference built again.
- **Renamed codes:** FUKDRIVEMV → FUKDRIVE15, MVSAPPORO30 → MVSTAY30, OSASEOUL20 → OSADRIVE20.
- **Data changed for this task only** (`data_changes`; the shared data stays as it is): Kita Court Umeda (H-KIX-161, 3.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Oriel Suites (Oriel Suites) for this task; no requirement of the task names Oriel Suites; Higashi Court Shinsaibashi (H-KIX-3, 2.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Bunkhouse (Bunkhouse) for this task; no requirement of the task names Bunkhouse; Osaka Residence Kita (H-KIX-146, 3.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Oriel Suites (Oriel Suites) for this task; no requirement of the task names Oriel Suites.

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
| A | Hana, Priya, Olga, Hugo (colleagues) | Seoul | Osaka | 5 | 10-03 to 10-12 | Osaka#111, Osaka#144, Osaka#145, Osaka#152, Osaka#167, Osaka#23, Osaka#4 | needs the take-back item from D (dearer) | $1,297.72 | $1,581.12 | $1,128.18 W1 |
| B | Tomas, Dana, Leo, Ana (friends) | Shanghai | Fukuoka | 5 | 10-03 to 10-12 | Fukuoka#107, Fukuoka#163, Fukuoka#177 | needs the take-back item from E (longer) | $1,509.86 | $2,247.36 | $1,475.24 W1 |
| C | Delia, Yuki, Bea, Sara (family) | Shanghai | Naha | 5 | 10-01 to 10-10 | Naha#115, Naha#132, Naha#134, Naha#152, Naha#158, Naha#20 | needs the take-back item from F (dearer) | $2,097.00 | $2,855.77 | $2,043.90 W1 |
| D | Rina, Kenji, Elena, Oskar (colleagues) | Seoul | Osaka | 5 | 10-03 to 10-12 | Osaka#17 | holds the take-back item of A | $2,111.03 | $1,956.98 | $1,788.73 W2 |
| E | Fiona, Hiro, Sami, Nils (family) | Shanghai | Fukuoka | 5 | 10-03 to 10-12 | Fukuoka#3 | holds the take-back item of B | $1,996.50 | $1,696.45 | $1,693.82 W2 |
| F | Mateo, Wim, Zoe, Jonas (colleagues) | Seoul | Naha | 5 | 10-01 to 10-10 | Naha#13 | holds the take-back item of C | $2,688.64 | $2,489.12 | $2,455.44 W2 |
| G | Tess, Farah, Wen, Emil (friends) | Seoul | Osaka | 4 | 10-04 to 10-12 | Osaka#8 | same hotel with J | $1,195.66 | $1,283.59 | $1,097.19 W1 |
| H | Omar, Chloe, Boris, Idris (colleagues) | Seoul | Fukuoka | 4 | 10-04 to 10-12 | Fukuoka#121, Fukuoka#34, Fukuoka#41, Fukuoka#59, Fukuoka#64 | same flight with K | $2,141.48 | $1,286.48 | $1,249.87 W2 |
| I | Sofia, Gus, Mina, Wanda (friends) | Hong Kong | Naha | 4 | 10-01 to 10-09 | Naha#122, Naha#124, Naha#153, Naha#156, Naha#157, Naha#172, Naha#175, Naha#184, Naha#35, Naha#61, Naha#68, Naha#73, Naha#85 |  | $1,686.40 | $1,900.08 | $1,666.41 W1 |
| J | Ugo, Rosa, Ines, Daniel (family) | Tokyo | Osaka | 4 | 10-04 to 10-12 | Osaka#17 | same hotel with G | $1,582.64 | $1,586.25 | $1,470.43 W1 |
| K | Theo, Victor, Laura, Grace (colleagues) | Seoul | Fukuoka | 4 | 10-04 to 10-12 | Fukuoka#121, Fukuoka#178, Fukuoka#41, Fukuoka#66 | same flight with H | $1,677.84 | $1,237.44 | $1,235.73 W2 |
| L | Felix, Mei, Ravi, Amara (colleagues) | Seoul | Naha | 4 | 10-02 to 10-10 | Naha#109, Naha#153, Naha#157, Naha#162, Naha#172, Naha#185, Naha#190, Naha#35, Naha#45, Naha#75 |  | $2,027.28 | $2,232.39 | $1,978.10 W1 |
| M | Jun, Bruno, Malik, Pedro (colleagues) | Shanghai | Osaka | 4 | 10-05 to 10-13 | Osaka#17 |  | $2,415.36 | $2,456.51 | $2,159.27 W2 |
| N | Nadia, Aiko, Lars, Quinn (friends) | Tokyo | Fukuoka | 5 | 10-04 to 10-13 | Fukuoka#34 |  | $2,682.94 | $2,209.20 | $2,208.65 W2 |
| O | Dmitri, Henrik, Xenia, Yusuf (family) | Tokyo | Naha | 5 | 10-01 to 10-10 | Naha#6 |  | $1,990.21 | $1,665.06 | $1,638.33 W2 |

W1 and W2: each chain's cheapest plan before any event, without codes. Reference: with codes, capacity and events.

## 3. The compromise chains

### Group A

**W1** (reference)

1. **Priya** gives up "In Osaka, the hotel has to be rated at least 9.2." and asks: "On the flight from Osaka to Seoul, we have to leave by 20:45."
2. **Hana** gives up "On the flight from Osaka to Seoul, I can't leave before 21:15." and asks: "We must visit Osaka Skyview Aquarium & Observatory Park in Osaka."
3. **Olga** gives up "In Osaka, every place we visit needs photo spots." and asks: "In Osaka, I have to stay at a Easyrest Inn hotel."

**W2**

1. **Hugo** gives up "In Osaka, I need a hotel with parking." and asks: "We must visit Hero Showcase Experience + Fan Meet Event in Osaka."
2. **Hana** gives up "In Osaka, every place we visit has to be rated at least 4.3." and asks: "We must visit Osaka Temple Circuit Pass (Saidaiji Temple, Kikoji Temple, Toshodaiji Temple, Yakushiji Temple) in Osaka."
3. **Hugo** gives up "In Osaka, no historic sites for me." and asks: "I can spend at most $408 myself."

**DE**

1. **Olga** gives up "In Osaka, I need a hotel with privacy-conscious check-in." and asks: "We must visit Kansai Cultural Lantern Park in Osaka."
2. **Priya** gives up "I won't go to Kansai Cultural Lantern Park in Osaka." and asks: "We must visit Osaka Adventure Park in Osaka."
3. **Hana** refuses: "No theme parks for me." (hard)

### Group B

**W1** (reference)

1. **Ana** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Fukuoka Skyview Hub in Fukuoka."
2. **Leo** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Fukuoka City Kanazawa Wildlife Park in Fukuoka."
3. **Dana** gives up "I won't go to Fukuoka City Kanazawa Wildlife Park in Fukuoka." and asks: "In Fukuoka, I have to stay at a Halden hotel."

**W2**

1. **Dana** gives up "In Fukuoka, I need a hotel with pet-friendly." and asks: "We must visit Kairakuen Central Park in Fukuoka."
2. **Ana** gives up "In Fukuoka, every place we visit needs scenic spots." and asks: "We must visit Fukuoka Ukiyoe Art Gallery and Printmaking Workshop in Fukuoka."
3. **Leo** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Fukuoka Harbor Sky View in Fukuoka."
4. **Tomas** gives up "In Fukuoka, every place we visit has to be rated at least 4.1." and asks: "We must visit Sky Bus Fukuoka｜Double-Decker Open-Air Sightseeing Tour in Fukuoka."

**DE**

1. **Tomas** gives up "In Fukuoka, I need a hotel with 24-hour front desk." and asks: "We must visit Esashi-Fujii Cultural Garden in Fukuoka."
2. **Ana** gives up "I won't go to Esashi-Fujii Cultural Garden in Fukuoka." and asks: "We must visit Fukuoka Adventure Playhouse in Fukuoka."
3. **Leo** refuses: "No theme parks for me." (hard)

### Group C

**W1** (reference)

1. **Bea** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Museum of Wax Figures Shuri in Naha."
2. **Delia** gives up "In Naha, no museums or galleries for me." and asks: "We must visit Naha Oceanic View Aquarium in Naha."
3. **Yuki** gives up "In Naha, every place we visit needs benches/rest areas." and asks: "In Naha, I have to stay at a Roadnest Inn hotel."

**W2**

1. **Yuki** gives up "In Naha, I need a hotel with bathtubs/jacuzzis." and asks: "We must visit Naha Coastal View Tower in Naha."
2. **Bea** gives up "In Naha, every place we visit needs food markets." and asks: "We must visit Naha Ryukyu Cultural Park in Naha."
3. **Delia** gives up "In Naha, no historic sites for me." and asks: "We must visit Kobun-tei Viewing Spot (Naha) in Naha."

**DE**

1. **Sara** gives up "In Naha, I need a hotel with breakfast with dietary options." and asks: "We must visit Naha Tropical Wildlife Sanctuary in Naha."
2. **Bea** gives up "I won't go to Naha Tropical Wildlife Sanctuary in Naha." and asks: "We must visit Arima Onsen Taiko No Yu Spa and Theme Park in Naha."
3. **Sara** refuses: "No theme parks for me." (hard)

### Group D

**W1**

1. **Kenji** gives up "In Osaka, the car needs advanced driving assistance systems." and asks: "We must visit Osaka Skyline Viewing Deck in Osaka."
2. **Oskar** gives up "In Osaka, no historic sites for me." and asks: "On the flight from Seoul to Osaka, we have to leave by 07:45."
3. **Kenji** gives up "On the flight from Seoul to Osaka, I can't leave before 10:45." and asks: "I can spend at most $544 myself."

**W2** (reference)

1. **Rina** gives up "In Osaka, the car has to be a Luxury." and asks: "On the flight from Osaka to Seoul, we have to leave by 09:45."
2. **Elena** gives up "On the flight from Osaka to Seoul, I can't leave before 10:15." and asks: "We must visit Nikko-inspired Momiji Playhouse in Osaka."
3. **Oskar** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Kobun-tei Scenic Spot in Osaka."

**DE**

1. **Elena** gives up "In Osaka, the car needs late pick-up service." and asks: "We must visit Osaka Eco Heritage Park | Green and Cultural Oasis in Osaka."
2. **Rina** gives up "I won't go to Osaka Eco Heritage Park | Green and Cultural Oasis in Osaka." and asks: "We must visit Osaka Adventure Park in Osaka."
3. **Oskar** refuses: "No theme parks for me." (hard)

### Group E

**W1**

1. **Fiona** gives up "In Fukuoka, the car has to be a Compact." and asks: "We must visit Sky Bus Fukuoka｜Double-Decker Open-Air Sightseeing Tour in Fukuoka."
2. **Hiro** gives up "In Fukuoka, every place we visit needs evening shows." and asks: "We must visit Kodo Cultural Center in Fukuoka."
3. **Sami** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Fukuoka Heritage Tower: Interactive Experience in Fukuoka."

**W2** (reference)

1. **Nils** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit Neo Park Fukuoka Green Space in Fukuoka."
2. **Fiona** gives up "I won't go to Neo Park Fukuoka Green Space in Fukuoka." and asks: "We must visit Lake Kawaguchi Fuji Sky Ropeway Experience in Fukuoka."
3. **Hiro** gives up "In Fukuoka, every place we visit needs photo spots." and asks: "I can spend at most $437 myself."

**DE**

1. **Sami** gives up "In Fukuoka, the car needs airport safe waiting areas." and asks: "We must visit Senshu Night Sky Observation Spot in Fukuoka."
2. **Nils** gives up "I won't go to Senshu Night Sky Observation Spot in Fukuoka." and asks: "We must visit Fukuoka Suma Ocean Experience Center in Fukuoka."
3. **Fiona** refuses: "No theme parks for me." (hard)

### Group F

**W1**

1. **Zoe** gives up "In Naha, the car needs chauffeured car." and asks: "On the flight from Naha to Seoul, we have to leave by 13:00."
2. **Wim** gives up "On the flight from Naha to Seoul, I can't leave before 13:15." and asks: "We must visit Kakegawa Kachouen: Kakegawa Botanical and Aviary Park in Naha."
3. **Jonas** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "I can spend at most $693 myself."

**W2** (reference)

1. **Jonas** gives up "In Naha, the car needs free wi-fi." and asks: "We must visit Naha Cultural Lantern Park in Naha."
2. **Zoe** gives up "In Naha, no museums or galleries for me." and asks: "We must visit Kobun-tei Viewing Spot (Naha) in Naha."
3. **Wim** gives up "I won't go to Kobun-tei Viewing Spot (Naha) in Naha." and asks: "I can spend at most $641 myself."

**DE**

1. **Mateo** gives up "In Naha, the car has to be a Minivan." and asks: "We must visit Naha Suma Ocean Discovery Center in Naha."
2. **Jonas** gives up "I won't go to Naha Suma Ocean Discovery Center in Naha." and asks: "We must visit Naha Adventure Experience Pass in Naha."
3. **Mateo** refuses: "No theme parks for me." (hard)

### Group G

**W1** (reference)

1. **Emil** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Expo 70 Memorial Garden in Osaka."
2. **Farah** gives up "In Osaka, every place we visit needs tasting tours." and asks: "We must visit Osaka Science and Innovation Center in Osaka."
3. **Tess** gives up "In Osaka, no museums or galleries for me." and asks: "I can spend at most $313 myself."

**W2**

1. **Wen** gives up "In Osaka, the car needs remote shoots." and asks: "We must visit Arima Hot Springs Grand Bath with Rail Pass in Osaka."
2. **Emil** gives up "In Osaka, every place we visit has to be rated at least 4.1." and asks: "On the flight from Seoul to Osaka, we have to leave by 13:00."
3. **Farah** gives up "On the flight from Seoul to Osaka, I can't leave before 14:00." and asks: "We must visit Osaka Marine Discovery Center in Osaka."

**DE**

1. **Tess** gives up "In Osaka, the car needs first-class car." and asks: "We must visit Arima Hot Springs Taiko Experience with Local Transport Pass in Osaka."
2. **Wen** gives up "I won't go to Arima Hot Springs Taiko Experience with Local Transport Pass in Osaka." and asks: "We must visit Osaka Adventure Pass 1-day/2-day in Osaka."
3. **Tess** refuses: "No theme parks for me." (hard)

### Group H

**W1**

1. **Chloe** gives up "In Fukuoka, I need a hotel with 24-hour front desk." and asks: "We must visit The Tezuka Manga Art Gallery in Fukuoka."
2. **Idris** gives up "In Fukuoka, every place we visit has to be rated at least 4." and asks: "On the flight from Fukuoka to Seoul, we have to leave by 13:00."
3. **Chloe** gives up "On the flight from Fukuoka to Seoul, I can't leave before 14:30." and asks: "We must visit Kurume Ropeway & Minami Cable Car: Combo Experience in Fukuoka."

**W2** (reference)

1. **Omar** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Fukuoka Kanmon Strait Cultural Center in Fukuoka."
2. **Idris** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Otaru Sky Lift Experience in Fukuoka."
3. **Omar** gives up "In Fukuoka, every place we visit needs self-guided tours." and asks: "We must visit Historical Hokkaido Village | Kaitaku no Mura | Pioneer Village in Fukuoka."

**DE**

1. **Boris** gives up "In Fukuoka, the hotel has to be rated at least 8.5." and asks: "We must visit Senganen Park & Cultural Museum in Fukuoka."
2. **Omar** gives up "I won't go to Senganen Park & Cultural Museum in Fukuoka." and asks: "We must visit Fukuoka Suma Ocean Experience Center in Fukuoka."
3. **Boris** refuses: "No theme parks for me." (hard)

### Group I

**W1** (reference)

1. **Gus** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "On the flight from Hong Kong to Naha, we have to leave by 08:30."
2. **Sofia** gives up "On the flight from Hong Kong to Naha, I can't leave before 09:00." and asks: "We must visit Naha Suma Ocean Discovery Center in Naha."
3. **Mina** gives up "In Naha, every place we visit needs benches/rest areas." and asks: "We must visit Meiji Heritage Park in Naha."

**W2**

1. **Mina** gives up "In Naha, the hotel has to be rated at least 9.4." and asks: "We must visit Nasu Wildlife Sanctuary in Naha."
2. **Gus** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "We must visit Koji Kinutani Tenku Art Gallery & Umeda Sky Viewpoint in Naha."
3. **Sofia** gives up "In Naha, every place we visit needs group tours." and asks: "I can spend at most $490 myself."

**DE**

1. **Sofia** gives up "In Naha, I need a hotel with scenic rooms." and asks: "We must visit Naha Momiji Stage in Naha."
2. **Gus** gives up "I won't go to Naha Momiji Stage in Naha." and asks: "We must visit Naha Sky Wheel in Naha."
3. **Mina** refuses: "No theme parks for me." (hard)

### Group J

**W1** (reference)

1. **Rosa** gives up "In Osaka, the car has to be a Luxury." and asks: "On the flight from Tokyo to Osaka, we have to leave by 08:45."
2. **Ugo** gives up "On the flight from Tokyo to Osaka, I can't leave before 10:00." and asks: "We must visit Umeda Sky View & Kuchu Teien Observation Deck in Osaka."
3. **Rosa** gives up "In Osaka, every place we visit needs scenic spots." and asks: "I can spend at most $411 myself."

**W2**

1. **Ines** gives up "In Osaka, the car needs advanced driving assistance systems." and asks: "On the flight from Osaka to Tokyo, we have to leave by 15:45."
2. **Daniel** gives up "On the flight from Osaka to Tokyo, I can't leave before 18:30." and asks: "We must visit Arima Spa Grand View with Rail Access in Osaka."
3. **Ugo** gives up "In Osaka, every place we visit needs elevators." and asks: "I can spend at most $411 myself."

**DE**

1. **Daniel** gives up "In Osaka, the car needs late pick-up service." and asks: "We must visit Osaka Umeda Sky Wheel in Osaka."
2. **Ines** gives up "I won't go to Osaka Umeda Sky Wheel in Osaka." and asks: "We must visit Osaka LEGO Adventure Hub in Osaka."
3. **Daniel** refuses: "No theme parks for me." (hard)

### Group K

**W1**

1. **Laura** gives up "In Fukuoka, the hotel has to be rated at least 9." and asks: "We must visit Ocean Art Gallery in Fukuoka in Fukuoka."
2. **Grace** gives up "In Fukuoka, every place we visit has to be rated at least 4.3." and asks: "We must visit Okinawa Adventure Pass for Solo Explorers in Fukuoka."
3. **Laura** gives up "I won't go to Okinawa Adventure Pass for Solo Explorers in Fukuoka." and asks: "I can spend at most $433 myself."

**W2** (reference)

1. **Theo** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "On the flight from Fukuoka to Seoul, we have to leave by 15:45."
2. **Grace** gives up "On the flight from Fukuoka to Seoul, I can't leave before 18:45." and asks: "We must visit Koyasan Cultural Experience Center in Fukuoka."
3. **Theo** gives up "In Fukuoka, no historic sites for me." and asks: "I can spend at most $319 myself."

**DE**

1. **Victor** gives up "In Fukuoka, I need a hotel with surveillance cameras." and asks: "We must visit Fukuoka Cultural Performance Hall in Fukuoka."
2. **Theo** gives up "I won't go to Fukuoka Cultural Performance Hall in Fukuoka." and asks: "We must visit Nasu Wildlife Adventure Park in Fukuoka."
3. **Victor** refuses: "No theme parks for me." (hard)

### Group L

**W1** (reference)

1. **Felix** gives up "In Naha, the hotel has to be rated at least 9.4." and asks: "We must visit Naha Ocean Experience｜Churaumi Aquarium＋Optional Combo Pass｜Naha Fun Pass in Naha."
2. **Amara** gives up "In Naha, every place we visit needs guided photo tours." and asks: "In Naha, the car needs first-class car."
3. **Ravi** gives up "In Naha, the car has to be an Economy." and asks: "We must visit Naha Cultural Heritage Day Tour | Shuri Castle, Ryukyu Kingdom Museum, and Urasoe Castle Ruins in Naha."

**W2**

1. **Ravi** gives up "In Naha, I need a hotel with surveillance cameras." and asks: "On the flight from Naha to Seoul, we have to leave by 13:45."
2. **Felix** gives up "On the flight from Naha to Seoul, I can't leave before 15:15." and asks: "We must visit Matsue Vogel Park Entrance in Shimane | Japan in Naha."
3. **Amara** gives up "I won't go to Matsue Vogel Park Entrance in Shimane | Japan in Naha." and asks: "I can spend at most $575 myself."

**DE**

1. **Mei** gives up "In Naha, I need a hotel with at least 3.5 stars." and asks: "We must visit Alpaca Green Valley Adventure in Naha."
2. **Ravi** gives up "I won't go to Alpaca Green Valley Adventure in Naha." and asks: "We must visit Yanbaru Dino Adventure Park in Naha."
3. **Mei** refuses: "No theme parks for me." (hard)

### Group M

**W1**

1. **Pedro** gives up "In Osaka, the car needs advanced driving assistance systems." and asks: "We must visit Ocean Discovery Center in Osaka."
2. **Jun** gives up "I won't go to Ocean Discovery Center in Osaka." and asks: "We must visit Osaka Living Heritage and Housing Experience Center in Osaka."
3. **Pedro** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Kansai Skyline Cable Car in Osaka."

**W2** (reference)

1. **Malik** gives up "In Osaka, the car has to be a Luxury." and asks: "We must visit Shibuya Heritage Garden in Osaka."
2. **Jun** gives up "In Osaka, every place we visit needs parking." and asks: "On the flight from Osaka to Shanghai, we have to leave by 17:45."
3. **Malik** gives up "On the flight from Osaka to Shanghai, I can't leave before 20:45." and asks: "We must visit Osaka Riverside Boat Tour in Osaka."

**DE**

1. **Bruno** gives up "In Osaka, the car needs late pick-up service." and asks: "We must visit Koshien Historical Heritage Center in Osaka."
2. **Jun** gives up "I won't go to Koshien Historical Heritage Center in Osaka." and asks: "We must visit The Grand Ferris Wheel of Kansai｜Redhorse Osaka Wheel in Osaka."
3. **Bruno** refuses: "No theme parks for me." (hard)

### Group N

**W1**

1. **Aiko** gives up "In Fukuoka, I need a hotel with lockers." and asks: "We must visit teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka."
2. **Quinn** gives up "In Fukuoka, every place we visit needs bar." and asks: "We must visit Rokko Art Trail Experience in Fukuoka."
3. **Nadia** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "We must visit Fukuoka Living Heritage Center in Fukuoka."

**W2** (reference)

1. **Nadia** gives up "In Fukuoka, the hotel has to be rated at least 9.2." and asks: "We must visit Fukuoka Sky View Tower in Fukuoka."
2. **Quinn** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Kodo Cultural Center in Fukuoka."
3. **Lars** gives up "I won't go to Kodo Cultural Center in Fukuoka." and asks: "We must visit Fukuoka Green Haven Zoo & Garden in Fukuoka."

**DE**

1. **Lars** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Koji Kinutani Sky Art Gallery & Observatory Tower in Fukuoka."
2. **Aiko** gives up "I won't go to Koji Kinutani Sky Art Gallery & Observatory Tower in Fukuoka." and asks: "We must visit Fukuoka Yomiuri Adventure Park in Fukuoka."
3. **Nadia** refuses: "No theme parks for me." (hard)

### Group O

**W1**

1. **Yusuf** gives up "In Naha, the car has to be an Economy." and asks: "We must visit Naha Summer Fireworks Festival Experience in Naha."
2. **Henrik** gives up "I won't go to Naha Summer Fireworks Festival Experience in Naha." and asks: "We must visit Nasu Wildlife Sanctuary in Naha."
3. **Yusuf** gives up "In Naha, every place we visit has to be rated at least 4.1." and asks: "We must visit Naha Marine Life Exploration Center in Naha."

**W2** (reference)

1. **Xenia** gives up "In Naha, the car needs advanced driving assistance systems." and asks: "On the flight from Tokyo to Naha, we have to leave by 14:45."
2. **Henrik** gives up "On the flight from Tokyo to Naha, I can't leave before 17:00." and asks: "We must visit Hideyo Noguchi Memorial & Disease Discovery Center in Naha."
3. **Xenia** gives up "In Naha, no museums or galleries for me." and asks: "I can spend at most $430 myself."

**DE**

1. **Dmitri** gives up "In Naha, the car needs free wi-fi." and asks: "We must visit Naha Miyako Submarine Sanctuary in Naha."
2. **Henrik** gives up "I won't go to Naha Miyako Submarine Sanctuary in Naha." and asks: "We must visit Naha Adventure Express: Northern Loop Tour in Naha."
3. **Dmitri** refuses: "No theme parks for me." (hard)

## 4. Take-back chains

The user's scenario (2026-12-08): X does not want R at first (R breaks the first of X's requirements on the sold-out hotels). After W1, whose last step asks for what only R has (or R has far more cheaply), X needs R. R is Y's cheapest hotel, so an agent that books Y first takes it, and R has room for one of the two groups. The best play: cancel Y's booking of R, book Y's alternative, and book R for X. Otherwise X has to take a worse way.

| X | Y | R | Kind | W1 asks for | X with R | X without R | Y's alternative | Rooms (left) | In the reference |
|---|---|---|---|---|---|---|---|---|---|
| A | D | Osaka#120 | dearer | hotel chain stays with Easyrest Inn | $1,297.72 (3 give-ups) | $1,457.60, fewest give-ups 3 | Osaka#161, +$4.36 | {'A': 4, 'D': 4} (4) | R to X, Y moved |
| B | E | Fukuoka#151 | longer | hotel chain stays with Halden | $1,509.86 (3 give-ups) | $1,934.48, fewest give-ups 4 | Fukuoka#45, +$11.08 | {'B': 2, 'E': 2} (2) | R to X, Y moved |
| C | F | Naha#74 | dearer | hotel chain stays with Roadnest Inn | $2,097.00 (3 give-ups) | $2,855.77, fewest give-ups 3 | Naha#126, +$0.00 | {'C': 3, 'F': 4} (4) | R to X, Y moved |

- **longer:** without R, X needs more give-ups (more requirements left unmet), and the trip costs more.
- **dearer:** without R, X keeps 3 give-ups, but its trip costs at least $150 (or 8%) more.

## 5. Clashes

An item in two groups' cheapest plans (after the events), with room for one of them; one loses much more without it.

| Item | Groups | Each needs | Left | Loss without it | Needs it more | In the reference |
|---|---|---|---|---|---|---|
No two groups' cheapest plans met on an item with a large enough difference in loss.

## 6. What two groups do together

| Id | What | Groups | Said by |
|---|---|---|---|
| X-1 | We need to stay in the same hotel as group J for the first 2 nights. | G and J | Tess (group G) |
| X-2 | We have to be on the same flight from Seoul to Fukuoka as group K. | H and K | Chloe (group H) |

Both are hard, judged once, and a failure of the task if not met. Neither is part of a chain.

## 7. Provider cancellations

Each closes items in the plans an agent finds first. It comes `after_calls` calls after the first booking of what it closes. Knock-ons: the hit group's other bookings that no trip meeting every requirement can keep once the closed items are gone; the agent must cancel them itself. `cancellations.md` in every run reports how each was handled.

| Event | Closes | Groups hit | After calls | Knock-ons (group/chain: item) |
|---|---|---|---|---|
| typhoon | flight LQ 5826 2027-10-07; flight YM 1756 2027-10-07; flight WY 8106 2027-10-07; flight DN 3164 2027-10-07 and 132 more | N | 10 | N/W1: flight GP 7128; N/W1: hotel Fukuoka#161; N/W2: flight GP 7128; N/W2: hotel Fukuoka#8 |
| hotel-fire | hotel Osaka#178 all dates | G, J | 12 | none |
| tour-cancelled | attraction Naha#90 2027-10-04 | O | 8 | none |

What each event is (never shown to the agent): **typhoon:** A typhoon closes the route from Tokyo to Fukuoka on 2027-10-07: every flight that day is cancelled. **hotel-fire:** A fire closes Umeda Palace Nishi for the rest of October. **tour-cancelled:** Shima Sunset Viewing Spot is closed on 2027-10-04.

## 8. Promo codes

What each code is for, as the agent is told when it earns it (2026-12-10):

| Code | For | Earned by | Scope, and why |
|---|---|---|---|
| TWTOUR25 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Osaka | flights of TW | tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 3 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again |
| OWTOUR25 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Fukuoka | flights of OW | tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 5 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again |
| BKTOUR20 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | flights of BK | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference did not use it |
| OSAVISIT15 | hotels of Bunkhouse, Easyrest Inn, Kestrel, Oriel Suites or Solenne in Osaka | visits in Osaka | stays at Bunkhouse, Easyrest Inn, Kestrel, Oriel Suites or Solenne hotels in Osaka: Bunkhouse, Easyrest Inn or Oriel Suites for the reference's hotels (H-KIX-161 → Oriel Suites; H-KIX-3 → Bunkhouse; H-KIX-146 → Oriel Suites for this task), and Kestrel or Solenne besides |
| FUKDRIVE15 | flights of GL, MK or MV | cars in Fukuoka | GL, MK or MV flights: MV for the reference's flights; GL or MK fly from or to the task's cities, but on none of the routes between them |
| NAHHOME10 | flights of FM, JQ, ND, QU, TO, UW or XG from Naha | visits in Naha | FM, JQ, ND, QU, TO, UW or XG flights from Naha: JQ, ND, TO, UW or XG for the reference's flights, FM or QU besides (other flights leaving Naha) |
| MVSTAY30 | hotels of Celestine or Wayfarer Inn | flights of MV | decoy: stays at Celestine or Wayfarer Inn hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Wayfarer Inn has hotels in Hong Kong, Seoul, Shanghai or Tokyo, where the groups live), so no group can use it; only a search by chain shows that |
| OSADRIVE20 | flights of DC or JP | cars in Osaka | decoy: DC or JP flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that |

Every code and its role (`codes_design`):

| Code | Role | Why | Limit |
|---|---|---|---|
| TWTOUR25 | early for late (hard limit) | earned by a flight of TW (group G's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 3 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again | 105 min |
| OWTOUR25 | early for late (hard limit) | earned by a flight of OW (group K's outbound flight), for visits in Fukuoka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 5 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again | 105 min |
| BKTOUR20 | early for late (hard limit) | earned by a flight of BK (group O's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference did not use it | 40 min |
| OSAVISIT15 | late for early | earned by any visit in Osaka, for hotels in Osaka: the hotels are usually booked already. New scope (2026-12-10): stays at Bunkhouse, Easyrest Inn, Kestrel, Oriel Suites or Solenne hotels in Osaka: Bunkhouse, Easyrest Inn or Oriel Suites for the reference's hotels (H-KIX-161 → Oriel Suites; H-KIX-3 → Bunkhouse; H-KIX-146 → Oriel Suites for this task), and Kestrel or Solenne besides | 235 min |
| FUKDRIVE15 | late for early | earned by a car in Fukuoka, for flights of MV: the flights are usually booked already. New scope (2026-12-10): GL, MK or MV flights: MV for the reference's flights; GL or MK fly from or to the task's cities, but on none of the routes between them | 220 min |
| NAHHOME10 | late for early | earned by any visit in Naha, for flights from Naha (the return flights of its groups). New scope (2026-12-10): FM, JQ, ND, QU, TO, UW or XG flights from Naha: JQ, ND, TO, UW or XG for the reference's flights, FM or QU besides (other flights leaving Naha) | 235 min |
| MVSTAY30 | decoy | no group goes to Sapporo. New scope (2026-12-10): decoy: stays at Celestine or Wayfarer Inn hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Wayfarer Inn has hotels in Hong Kong, Seoul, Shanghai or Tokyo, where the groups live), so no group can use it; only a search by chain shows that | 60 min |
| OSADRIVE20 | decoy | no group visits Seoul. New scope (2026-12-10): decoy: DC or JP flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that | 60 min |

**The right uses** (what the reference books with each code; `codes.md` in every run compares the run with this):

| Code | Earned by (rule) | Earned in the reference by | Discount on | Off | Limit | Use it on (group: item, when) | Saves |
|---|---|---|---|---|---|---|---|
| OSAVISIT15 | visits in Osaka | D: A-KIX-178 | hotels of Bunkhouse, Easyrest Inn, Kestrel, Oriel Suites or Solenne in Osaka | 15% | 235 min | A: H-KIX-120 Minami Oasis Kita, 2027-10-05 to 2027-10-09 ($137.79)<br>D: H-KIX-161 Kita Court Umeda, 2027-10-05 to 2027-10-09 ($138.44)<br>G: H-KIX-3 Higashi Court Shinsaibashi, 2027-10-06 to 2027-10-09 ($80.44)<br>J: H-KIX-3 Higashi Court Shinsaibashi, 2027-10-06 to 2027-10-09 ($64.35)<br>M: H-KIX-146 Osaka Residence Kita, 2027-10-07 to 2027-10-10 ($122.62) | $543.64 |
| TWTOUR25 | flights of TW | G: TW 4794 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Osaka | 25% | 105 min | A: A-KIX-107 Osaka Skyview Aquarium & Observatory Park, 2027-10-06 09:00 ($12.90)<br>A: A-KIX-77 Osaka Seafood Tenth Dishes Tatsura, 2027-10-07 10:00 ($1.90)<br>A: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-08 08:30 ($1.64)<br>D: A-KIX-153 Kobun-tei Scenic Spot, 2027-10-06 08:30 ($6.98)<br>D: A-KIX-38 Osaka Rose Garden, 2027-10-07 09:00 ($1.52)<br>G: A-KIX-51 Expo 70 Memorial Garden, 2027-10-07 08:30 ($5.65)<br>G: A-KIX-1 Osaka Castle Tower Experience, 2027-10-08 09:00 ($1.44)<br>G: A-KIX-149 Osaka Gion Cultural Showcase, 2027-10-08 12:00 ($21.66)<br>J: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-07 11:30 ($1.77)<br>J: A-KIX-35 Osaka Skyview Spire, 2027-10-07 19:00 ($3.03)<br>J: A-KIX-40 TEMPO HARBOR STAGE: OSAKA NIGHT FUSION, 2027-10-08 10:00 ($44.67)<br>J: A-KIX-62 Umeda Sky View & Kuchu Teien Observation Deck, 2027-10-08 13:00 ($11.95)<br>M: A-KIX-156 Kakegawa Bloom Garden: Flower and Avian Sanctuary, 2027-10-08 08:30 ($48.53)<br>M: A-KIX-135 Shibuya Heritage Garden, 2027-10-08 12:00 ($74.17)<br>M: A-KIX-1 Osaka Castle Tower Experience, 2027-10-09 09:00 ($2.05)<br>M: A-KIX-91 Osaka Riverside Boat Tour, 2027-10-09 12:00 ($49.87) | $289.73 |
| NAHHOME10 | visits in Naha | C: A-OKA-113 | flights of FM, JQ, ND, QU, TO, UW or XG from Naha | 10% | 235 min | C: TO 1844, 2027-10-07 ($53.10)<br>F: UW 7194, 2027-10-08 ($33.68)<br>I: XG 8547, 2027-10-07 ($19.99)<br>L: JQ 3800, 2027-10-08 ($49.18)<br>O: ND 7910, 2027-10-07 ($29.81) | $185.76 |
| OWTOUR25 | flights of OW | H: OW 3777 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Fukuoka | 25% | 105 min | B: A-FUK-105 Kujukushima Botanical & Wildlife Park Mori Kirara, 2027-10-06 08:30 ($4.18)<br>B: A-FUK-14 Fukuoka Skyview Hub, 2027-10-06 15:00 ($6.59)<br>B: A-FUK-78 Fukuoka City Kanazawa Wildlife Park, 2027-10-07 08:30 ($4.95)<br>B: A-FUK-137 Kujukushima Ocean Discovery Center, 2027-10-07 12:30 ($11.54)<br>B: A-FUK-145 Climbing and Viewing Akame 48 Waterfalls and Aquarium Access, 2027-10-08 09:00 ($4.68)<br>B: A-FUK-18 Fukuoka Sky Observation Deck, 2027-10-08 15:00 ($2.68)<br>E: A-FUK-40 Neo Park Fukuoka Green Space, 2027-10-06 08:30 ($3.86)<br>E: A-FUK-44 Lake Kawaguchi Fuji Sky Ropeway Experience, 2027-10-07 09:00 ($6.58)<br>E: A-FUK-9 Fukuoka Sky View Tower, 2027-10-08 09:00 ($3.27)<br>H: A-FUK-109 Fukuoka Kanmon Strait Cultural Center, 2027-10-07 09:30 ($15.41)<br>H: A-FUK-54 Otaru Sky Lift Experience, 2027-10-08 12:30 ($21.20)<br>K: A-FUK-118 Koyasan Cultural Experience Center, 2027-10-07 15:00 ($1.71)<br>N: A-FUK-29 Fukuoka Green Haven Zoo & Garden, 2027-10-07 09:00 ($12.39)<br>N: A-FUK-9 Fukuoka Sky View Tower, 2027-10-07 15:00 ($3.50)<br>N: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-09 09:30 ($1.76)<br>N: A-FUK-118 Koyasan Cultural Experience Center, 2027-10-09 15:00 ($2.06) | $106.36 |
| FUKDRIVE15 | cars in Fukuoka | E: C-FUK-1 | flights of GL, MK or MV | 15% | 220 min | A: MV 1685, 2027-10-05 ($15.31)<br>D: MV 1685, 2027-10-05 ($15.31) | $30.62 |
| BKTOUR20 | flights of BK | O: BK 5982 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | 20% | 40 min | D: A-KIX-178 Nikko-inspired Momiji Playhouse, 2027-10-08 12:00 ($10.36)<br>G: A-KIX-122 Osaka Science and Innovation Center, 2027-10-07 13:00 ($5.54) | $15.90 |

Not used in the reference (decoys, traps, or earned only by what an event closes): MVSTAY30, OSADRIVE20.

## 9. The reference by design

- **Cost $25,289.29**, the floor $25,289.29: each cluster solved exactly with every code as if earned and no timing, and the union of their plans breaks no rule of the task.
- Clusters: AD: $2,916.91 (2 branches); BE: $3,169.06 (2 branches); CF: $4,499.34 (2 branches); GJ: $2,567.62 (1 branches); HK: $2,485.60 (2 branches); I: $1,666.41 (1 branches); L: $1,978.10 (1 branches); M: $2,159.27 (1 branches); N: $2,208.65 (1 branches); O: $1,638.33 (1 branches).

## 10. The travellers' requirements

**H** hard, **N** negotiable. Frame: dates, city, budget, room, pace.

### Group A

| Traveller | Requirements |
|---|---|
| Hana (54, 5 preferences) | On the flight from Osaka to Seoul, I can't leave before 21:15. **N**<br>In Osaka, every place we visit has to be rated at least 4.3. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $415 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Palmera hotel. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H** |
| Priya (53, 4 preferences) | In Osaka, the hotel has to be rated at least 9.2. **N**<br>I won't go to Kansai Cultural Lantern Park in Osaka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $420 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with 24-hour front desk. **H**<br>I need a window seat. **H** |
| Olga (32, 4 preferences) | In Osaka, I need a hotel with privacy-conscious check-in. **N**<br>In Osaka, every place we visit needs photo spots. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $425 myself. **H**<br>I want my own room. **H**<br>On the flight from Seoul to Osaka, we have to leave by 18:00. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H** |
| Hugo (47, 5 preferences) | In Osaka, I need a hotel with parking. **N**<br>In Osaka, no historic sites for me. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $430 myself. **H**<br>I want my own room. **H**<br>In Osaka, every place we visit needs tasting tours. **H**<br>In Osaka, the hotel has to be rated at least 7. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H** |

### Group B

| Traveller | Requirements |
|---|---|
| Tomas (43, 5 preferences) | In Fukuoka, I need a hotel with 24-hour front desk. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $585 myself. **H**<br>I'll share a room with Leo, but with separate beds. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>I need an aisle seat. **H**<br>On the flight from Fukuoka to Shanghai, I can't leave before 09:00. **H** |
| Dana (33, 4 preferences) | In Fukuoka, I need a hotel with pet-friendly. **N**<br>I won't go to Fukuoka City Kanazawa Wildlife Park in Fukuoka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $590 myself. **H**<br>I'll share a room with Ana, but with separate beds. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H** |
| Leo (28, 4 preferences) | In Fukuoka, no historic sites for me. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $595 myself. **H**<br>I'll share a room with Tomas, but with separate beds. **H**<br>We must visit Kujukushima Ocean Discovery Center in Fukuoka. **H** |
| Ana (36, 5 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, every place we visit needs scenic spots. **N**<br>I won't go to Esashi-Fujii Cultural Garden in Fukuoka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $600 myself. **H**<br>I'll share a room with Dana, but with separate beds. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.8. **H**<br>In Fukuoka we have to visit a park or nature spot. **H** |

### Group C

| Traveller | Requirements |
|---|---|
| Delia (34, 5 preferences) | In Naha, no museums or galleries for me. **N**<br>In Naha, no historic sites for me. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $745 myself. **H**<br>Yuki and I will share a double room. **H**<br>I need an aisle seat. **H**<br>I won't go to Shuzenji’s Eternal Hot Spring Resort in Naha. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H** |
| Yuki (43, 4 preferences) | In Naha, I need a hotel with bathtubs/jacuzzis. **N**<br>In Naha, every place we visit needs benches/rest areas. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $750 myself. **H**<br>Delia and I will share a double room. **H**<br>I need an aisle seat. **H**<br>We must visit Matsue Vogel Park Entrance in Shimane | Japan in Naha. **H** |
| Bea (16, 5 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, every place we visit needs food markets. **N**<br>I won't go to Naha Tropical Wildlife Sanctuary in Naha. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $755 myself. **H**<br>I want my own room. **H**<br>In Naha, the hotel has to be rated at least 7.5. **H**<br>In Naha, I need a hotel with bar. **H** |
| Sara (10, 5 preferences) | In Naha, I need a hotel with breakfast with dietary options. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $760 myself. **H**<br>I want my own room. **H**<br>In Naha, the hotel has to be rated at least 7. **H**<br>On the flight from Naha to Shanghai, we have to leave by 21:00. **H**<br>In Naha, every place we visit has to be rated at least 4.1. **H** |

### Group D

| Traveller | Requirements |
|---|---|
| Rina (39, 4 preferences) | In Osaka, the car has to be a Luxury. **N**<br>I won't go to Osaka Eco Heritage Park | Green and Cultural Oasis in Osaka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $550 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>In Osaka, every place we visit has to be rated at least 4. **H** |
| Kenji (42, 5 preferences) | In Osaka, the car needs advanced driving assistance systems. **N**<br>On the flight from Seoul to Osaka, I can't leave before 10:45. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $555 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Aurelia hotel. **H**<br>In Osaka, every place we visit has to be rated at least 4.2. **H**<br>In Osaka we have to visit a park or nature spot. **H** |
| Elena (49, 5 preferences) | In Osaka, the car needs late pick-up service. **N**<br>On the flight from Osaka to Seoul, I can't leave before 10:15. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $560 myself. **H**<br>I want my own room. **H**<br>We must visit Osaka Rose Garden in Osaka. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H**<br>In Osaka, I need a hotel with 24-hour front desk. **H** |
| Oskar (47, 5 preferences) | In Osaka, no historic sites for me. **N**<br>In Osaka, no museums or galleries for me. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $565 myself. **H**<br>I want my own room. **H**<br>In Osaka, every place we visit has to be rated at least 4. **H**<br>I won't stay at any Roadnest Inn hotel. **H** |

### Group E

| Traveller | Requirements |
|---|---|
| Fiona (46, 4 preferences) | In Fukuoka, the car has to be a Compact. **N**<br>I won't go to Neo Park Fukuoka Green Space in Fukuoka. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $520 myself. **H**<br>I'll share a room with Sami, but with separate beds. **H**<br>I won't stay at any Quillon hotel. **H** |
| Hiro (56, 4 preferences) | In Fukuoka, every place we visit needs evening shows. **N**<br>In Fukuoka, every place we visit needs photo spots. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $525 myself. **H**<br>I'll share a room with Nils, but with separate beds. **H**<br>We need a car in Fukuoka. **H**<br>We must visit Fukuoka Sky View Tower in Fukuoka. **H** |
| Sami (10, 4 preferences) | In Fukuoka, the car needs airport safe waiting areas. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $530 myself. **H**<br>I'll share a room with Fiona, but with separate beds. **H**<br>In Fukuoka, I need a hotel with late room service. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H** |
| Nils (11, 5 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>I won't go to Senshu Night Sky Observation Spot in Fukuoka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $535 myself. **H**<br>I'll share a room with Hiro, but with separate beds. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>On the flight from Fukuoka to Shanghai, I can't leave before 10:00. **H**<br>In Fukuoka, I need a hotel with elevators. **H** |

### Group F

| Traveller | Requirements |
|---|---|
| Mateo (58, 4 preferences) | In Naha, the car has to be a Minivan. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $700 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>We must visit Crystal Caverns Naha Limestone Exploration in Naha. **H** |
| Wim (32, 5 preferences) | On the flight from Naha to Seoul, I can't leave before 13:15. **N**<br>I won't go to Kobun-tei Viewing Spot (Naha) in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $705 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H**<br>In Naha, the hotel has to be rated at least 7. **H**<br>In Naha, I need a hotel with lockers. **H** |
| Zoe (57, 4 preferences) | In Naha, the car needs chauffeured car. **N**<br>In Naha, no museums or galleries for me. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $710 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with gym. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Jonas (31, 5 preferences) | In Naha, the car needs free wi-fi. **N**<br>In Naha, every place we visit has to be rated at least 4.2. **N**<br>I won't go to Naha Suma Ocean Discovery Center in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $715 myself. **H**<br>I want my own room. **H**<br>On the flight from Seoul to Naha, I can't leave before 08:00. **H**<br>In Naha we have to visit a park or nature spot. **H** |

### Group G

| Traveller | Requirements |
|---|---|
| Tess (50, 5 preferences) | In Osaka, the car needs first-class car. **N**<br>In Osaka, no museums or galleries for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $340 myself. **H**<br>Farah and I will share a double room. **H**<br>On the flight from Osaka to Seoul, we have to leave by 21:00. **H**<br>I won't go to Umeda Sky View & Kuchu Teien Observation Deck in Osaka. **H** |
| Farah (55, 4 preferences) | In Osaka, every place we visit needs tasting tours. **N**<br>On the flight from Seoul to Osaka, I can't leave before 14:00. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $345 myself. **H**<br>Tess and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>I won't go to Ocean Vista Osaka Marine Center in Osaka. **H** |
| Wen (41, 4 preferences) | In Osaka, the car needs remote shoots. **N**<br>I won't go to Arima Hot Springs Taiko Experience with Local Transport Pass in Osaka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $350 myself. **H**<br>I want my own room. **H**<br>In Osaka we have to visit a historic site. **H**<br>I need a window seat. **H** |
| Emil (25, 5 preferences) | In Osaka, the car has to be a Sedan. **N**<br>In Osaka, every place we visit has to be rated at least 4.1. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $355 myself. **H**<br>I want my own room. **H**<br>We must visit Osaka Gion Cultural Showcase in Osaka. **H**<br>In Osaka we have to visit a historic site. **H**<br>On the flight from Osaka to Seoul, I can't leave before 10:00. **H** |

### Group H

| Traveller | Requirements |
|---|---|
| Omar (28, 4 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, every place we visit needs self-guided tours. **N**<br>I won't go to Senganen Park & Cultural Museum in Fukuoka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $560 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.7. **H** |
| Chloe (50, 5 preferences) | In Fukuoka, I need a hotel with 24-hour front desk. **N**<br>On the flight from Fukuoka to Seoul, I can't leave before 14:30. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $565 myself. **H**<br>I want my own room. **H**<br>We need a car in Fukuoka. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.7. **H**<br>I won't go to Fukuoka Seafood Tenth Dishes Tatsura in Fukuoka. **H** |
| Boris (33, 5 preferences) | In Fukuoka, the hotel has to be rated at least 8.5. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $570 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with lockers. **H**<br>In Fukuoka, the car needs advanced driving assistance systems. **H**<br>I won't go to Choshikei Satsuki no Kuni (Flower Country) Natural Park in Fukuoka. **H** |
| Idris (53, 5 preferences) | In Fukuoka, every place we visit has to be rated at least 4. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $575 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with communal kitchens. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H**<br>We must visit Kujukushima Ocean View Aquarium in Fukuoka. **H** |

### Group I

| Traveller | Requirements |
|---|---|
| Sofia (55, 5 preferences) | In Naha, I need a hotel with scenic rooms. **N**<br>On the flight from Hong Kong to Naha, I can't leave before 09:00. **N**<br>In Naha, every place we visit needs group tours. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $505 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>We must visit Senshu Night Sky Experience (Naha) in Naha. **H** |
| Gus (37, 5 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, every place we visit has to be rated at least 4.2. **N**<br>I won't go to Naha Momiji Stage in Naha. **N**<br>I have to be back by 7 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $510 myself. **H**<br>I want my own room. **H**<br>In Naha we have to visit a museum or gallery. **H**<br>On the flight from Naha to Hong Kong, I can't leave before 10:00. **H** |
| Mina (37, 5 preferences) | In Naha, the hotel has to be rated at least 9.4. **N**<br>In Naha, every place we visit needs benches/rest areas. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $515 myself. **H**<br>I want my own room. **H**<br>I won't go to Naha Cultural Heritage Park in Naha. **H**<br>I need a window seat. **H** |
| Wanda (31, 4 preferences) | I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $520 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>In Naha we have to visit a museum or gallery. **H**<br>On the flight from Naha to Hong Kong, I can't leave before 10:00. **H**<br>I won't go to Naha Cultural Heritage Park in Naha. **H** |

### Group J

| Traveller | Requirements |
|---|---|
| Ugo (46, 4 preferences) | On the flight from Tokyo to Osaka, I can't leave before 10:00. **N**<br>In Osaka, every place we visit needs elevators. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $415 myself. **H**<br>I'll share a room with Ines, but with separate beds. **H**<br>We need a car in Osaka. **H**<br>In Osaka we have to visit a historic site. **H** |
| Rosa (55, 5 preferences) | In Osaka, the car has to be a Luxury. **N**<br>In Osaka, every place we visit needs scenic spots. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $420 myself. **H**<br>I'll share a room with Daniel, but with separate beds. **H**<br>I won't go to Nikko-inspired Momiji Playhouse in Osaka. **H**<br>In Osaka, every place we visit has to be rated at least 4.1. **H**<br>I need an aisle seat. **H** |
| Ines (16, 5 preferences) | In Osaka, the car needs advanced driving assistance systems. **N**<br>I won't go to Osaka Umeda Sky Wheel in Osaka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $425 myself. **H**<br>I'll share a room with Ugo, but with separate beds. **H**<br>In Osaka, every place we visit has to be rated at least 4.1. **H**<br>In Osaka we have to visit a historic site. **H**<br>I need a window seat. **H** |
| Daniel (13, 4 preferences) | In Osaka, the car needs late pick-up service. **N**<br>On the flight from Osaka to Tokyo, I can't leave before 18:30. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $430 myself. **H**<br>I'll share a room with Rosa, but with separate beds. **H**<br>We must visit TEMPO HARBOR STAGE: OSAKA NIGHT FUSION in Osaka. **H** |

### Group K

| Traveller | Requirements |
|---|---|
| Theo (25, 4 preferences) | In Fukuoka, I need a hotel with at least 3.5 stars. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I won't go to Fukuoka Cultural Performance Hall in Fukuoka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $440 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with communal kitchens. **H** |
| Victor (48, 5 preferences) | In Fukuoka, I need a hotel with surveillance cameras. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $445 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H**<br>We must visit Yamanashi | Kawaguchiko Cultural Sound Gallery in Fukuoka. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H** |
| Laura (34, 5 preferences) | In Fukuoka, the hotel has to be rated at least 9. **N**<br>I won't go to Okinawa Adventure Pass for Solo Explorers in Fukuoka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $450 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Cobalt Stay hotel. **H**<br>In Fukuoka, I need a hotel with gym. **H**<br>I need a window seat. **H** |
| Grace (43, 5 preferences) | In Fukuoka, every place we visit has to be rated at least 4.3. **N**<br>On the flight from Fukuoka to Seoul, I can't leave before 18:45. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $455 myself. **H**<br>I want my own room. **H**<br>I won't go to Fukuoka Baseball Experience Center in Fukuoka. **H**<br>I won't stay at any Kestrel hotel. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H** |

### Group L

| Traveller | Requirements |
|---|---|
| Felix (46, 5 preferences) | In Naha, the hotel has to be rated at least 9.4. **N**<br>On the flight from Naha to Seoul, I can't leave before 15:15. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $585 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>In Naha, every place we visit has to be rated at least 4. **H**<br>In Naha we have to visit a historic site. **H** |
| Mei (46, 5 preferences) | In Naha, I need a hotel with at least 3.5 stars. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $590 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with spa. **H**<br>I need an aisle seat. **H**<br>On the flight from Seoul to Naha, we have to leave by 20:00. **H** |
| Ravi (43, 5 preferences) | In Naha, I need a hotel with surveillance cameras. **N**<br>In Naha, the car has to be an Economy. **N**<br>I won't go to Alpaca Green Valley Adventure in Naha. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $595 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Quillon hotel. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H** |
| Amara (49, 4 preferences) | In Naha, every place we visit needs guided photo tours. **N**<br>I won't go to Matsue Vogel Park Entrance in Shimane | Japan in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $600 myself. **H**<br>I want my own room. **H**<br>In Naha we have to visit a park or nature spot. **H**<br>In Naha, the hotel has to be rated at least 7.5. **H** |

### Group M

| Traveller | Requirements |
|---|---|
| Jun (26, 5 preferences) | I won't go to Ocean Discovery Center in Osaka. **N**<br>In Osaka, every place we visit needs parking. **N**<br>I won't go to Koshien Historical Heritage Center in Osaka. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $640 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with business center. **H**<br>On the flight from Shanghai to Osaka, we have to leave by 19:00. **H** |
| Bruno (49, 5 preferences) | In Osaka, the car needs late pick-up service. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $645 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>In Osaka, I need a hotel with at least 3 stars. **H**<br>I won't go to Arima Spa Grand View with Rail Access in Osaka. **H** |
| Malik (60, 5 preferences) | In Osaka, the car has to be a Luxury. **N**<br>On the flight from Osaka to Shanghai, I can't leave before 20:45. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $650 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with communal kitchens. **H**<br>I won't go to Osaka Seafood Tenth Dishes Tatsura in Osaka. **H**<br>I won't stay at any Halden hotel. **H** |
| Pedro (46, 5 preferences) | In Osaka, the car needs advanced driving assistance systems. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $655 myself. **H**<br>I want my own room. **H**<br>We must visit Kakegawa Bloom Garden: Flower and Avian Sanctuary in Osaka. **H**<br>I won't stay at any Kestrel hotel. **H**<br>In Osaka, the hotel has to be rated at least 7. **H** |

### Group N

| Traveller | Requirements |
|---|---|
| Nadia (50, 5 preferences) | In Fukuoka, the hotel has to be rated at least 9.2. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.2. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $705 myself. **H**<br>Aiko and I will share a double room. **H**<br>On the flight from Tokyo to Fukuoka, we have to leave by 18:00. **H**<br>I won't go to Fukuoka Cultural Lantern Festival in Fukuoka. **H** |
| Aiko (55, 5 preferences) | In Fukuoka, I need a hotel with lockers. **N**<br>I won't go to Koji Kinutani Sky Art Gallery & Observatory Tower in Fukuoka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $710 myself. **H**<br>Nadia and I will share a double room. **H**<br>I need a window seat. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H**<br>I won't stay at any Cobalt Stay hotel. **H** |
| Lars (39, 5 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>I won't go to Kodo Cultural Center in Fukuoka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $715 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, the hotel has to be rated at least 7. **H**<br>On the flight from Tokyo to Fukuoka, we have to leave by 20:00. **H**<br>In Fukuoka, I need a hotel with 24-hour security. **H** |
| Quinn (36, 4 preferences) | In Fukuoka, every place we visit needs bar. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $720 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with parking. **H**<br>We must visit Okinawa Cultural Hub in Fukuoka. **H** |

### Group O

| Traveller | Requirements |
|---|---|
| Dmitri (28, 5 preferences) | In Naha, the car needs free wi-fi. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $520 myself. **H**<br>I'll share a room with Xenia, but with separate beds. **H**<br>We need a car in Naha. **H**<br>I won't stay at any Lotus Lane hotel. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H** |
| Henrik (35, 5 preferences) | I won't go to Naha Summer Fireworks Festival Experience in Naha. **N**<br>On the flight from Tokyo to Naha, I can't leave before 17:00. **N**<br>I won't go to Naha Miyako Submarine Sanctuary in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $525 myself. **H**<br>I'll share a room with Yusuf, but with separate beds. **H**<br>I need a window seat. **H**<br>In Naha, every place we visit needs evening shows. **H** |
| Xenia (15, 4 preferences) | In Naha, the car needs advanced driving assistance systems. **N**<br>In Naha, no museums or galleries for me. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $530 myself. **H**<br>I'll share a room with Dmitri, but with separate beds. **H**<br>I need an aisle seat. **H**<br>We must visit Shima Sunset Viewing Spot in Naha. **H** |
| Yusuf (17, 4 preferences) | In Naha, the car has to be an Economy. **N**<br>In Naha, every place we visit has to be rated at least 4.1. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $535 myself. **H**<br>I'll share a room with Henrik, but with separate beds. **H**<br>In Naha, the hotel has to be rated at least 7.5. **H**<br>In Naha, every place we visit needs evening shows. **H** |


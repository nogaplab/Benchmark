# Hand-built task 010_new: fifteen groups, lighter requirements, with provider cancellations

Built on 2026-12-08 by `src/build_light_tasks.py` (user, 2026-12-08; `docs/BOOKING_LAYER_PLAN.md`, "Tasks 008–013"). This file is written from the task file by `src/light_task_md.py`.

- **Task file:** `task_010_new.json`.
- **Checks:** `python src/check_light_task.py manual_tasks/task_010_new/task_010_new.json` (`--quick` leaves out the check of every set of give-ups).
- **Reference:** $26,077.83, proven the cheapest by design (floor $26,077.83); replayed through `run_episode.py`: went through, 159 calls, 564.0 minutes on the clock.
- **Provider cancellations:** 3.
- **New version** (2026-12-10, `src/rescope_codes.py`) of `manual_tasks/task_010/task_010.json`: the same groups, chains, links, clashes and events; the promo codes are for chains, airlines and attraction types instead of a whole kind of booking in a city (user, 2026-12-10: codes for chains, airlines, attraction types or companies, not whole cities; the same structure and uses; several chains at once, some relevant and some not). What earns each code is unchanged. Prices at booking are seeded as in the old task (`seed_id`).
- **Attraction codes for 2 of the 4 types** (user, 2026-12-10: 'maybe go down to half (so try to use 2 out of 4 instead)'; 'I need it to run with the changes'): left out, the type the first reference used each code on least: ESTOUR25 Museum/Art Gallery; XMTOUR25 Historic Site/Landmark. The reference was built again with `light_reference.py` (the floor from exact solves of the clusters); its price differs from the old task's.
- **A fourth traveller** (user, 2026-12-10: 'all groups should have 4 participants. please fix all tasks'; `src/add_fourth_traveller.py`): group G: Jonas, the frame (own room, budget $440) and hard copies of G-Elena-9, G-Nils-10, G-Nils-9, G-Ravi-1, which every working plan keeps. The group's plans were solved again for 4, the limits of its items raised by what the fourth traveller adds, and the reference built again.
- **Renamed codes:** FUKDRIVEEY → FUKDRIVE15, EYSAPPORO30 → EYSTAY30, OSASEOUL20 → OSADRIVE20.
- **Data changed for this task only** (`data_changes`; the shared data stays as it is): Higashi Court Shinsaibashi (H-KIX-3, 2.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Bunkhouse (Bunkhouse) for this task; no requirement of the task names Bunkhouse; Minami Residence Higashi (H-KIX-157, 3.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Lotus Lane (Lotus Lane Hotels) for this task; no requirement of the task names Lotus Lane; Castle Court Kita (H-KIX-144, 3.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Lotus Lane (Lotus Lane Hotels) for this task; no requirement of the task names Lotus Lane; Castle House Center (H-KIX-23, 3.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Lotus Lane (Lotus Lane Hotels) for this task; no requirement of the task names Lotus Lane.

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
| A | Oskar, Paolo, Yuki, Xenia (family) | Seoul | Osaka | 5 | 10-04 to 10-13 | Osaka#117, Osaka#139, Osaka#98 | needs the take-back item from D (longer) | $1,701.62 | $2,546.04 | $1,531.17 W1 |
| B | Hana, Karin, Noor, Sara (friends) | Hong Kong | Fukuoka | 5 | 10-04 to 10-13 | Fukuoka#106, Fukuoka#41, Fukuoka#59, Fukuoka#8 | needs the take-back item from E (dearer) | $1,523.04 | $1,854.14 | $1,478.33 W1 |
| C | Malik, Theo, Tess, Henrik (colleagues) | Tokyo | Naha | 5 | 10-01 to 10-10 | Naha#106, Naha#111, Naha#132, Naha#158, Naha#175, Naha#191, Naha#60 | needs the take-back item from F (longer) | $2,346.16 | $2,772.92 | $2,308.36 W1 |
| D | Hiro, Lucia, Sven, Carlos (family) | Shanghai | Osaka | 5 | 10-04 to 10-13 | Osaka#8 | holds the take-back item of A | $1,478.50 | $1,664.10 | $1,360.33 W1 |
| E | Farah, Aiko, Ines, Sami (colleagues) | Hong Kong | Fukuoka | 5 | 10-04 to 10-13 | Fukuoka#24 | holds the take-back item of B | $2,488.23 | $2,605.88 | $2,439.34 W1 |
| F | Dmitri, Boris, Mei, Marco (family) | Hong Kong | Naha | 5 | 10-01 to 10-10 | Naha#26 | holds the take-back item of C | $2,156.72 | $2,305.03 | $2,131.07 W1 |
| G | Nils, Elena, Ravi, Jonas (colleagues) | Tokyo | Osaka | 4 | 10-05 to 10-13 | Osaka#8 |  | $1,583.65 | $1,555.23 | $1,457.08 W1 |
| H | Daniel, Wim, Amara, Pedro (colleagues) | Hong Kong | Fukuoka | 4 | 10-05 to 10-13 | Fukuoka#24 | same hotel with K | $1,965.72 | $1,826.29 | $1,890.19 W2 |
| I | Max, Sofia, Cyrus, Diego (family) | Shanghai | Naha | 4 | 10-02 to 10-10 | Naha#2 | same flight with L | $1,889.30 | $2,123.42 | $1,866.56 W1 |
| J | Chen, Ahmed, Mina, Nadia (friends) | Tokyo | Osaka | 4 | 10-06 to 10-14 | Osaka#115, Osaka#138, Osaka#145, Osaka#4, Osaka#41, Osaka#95 |  | $1,834.32 | $1,266.72 | $1,184.35 W2 |
| K | Jun, Yara, Bruno, Fiona (colleagues) | Tokyo | Fukuoka | 4 | 10-05 to 10-13 | Fukuoka#12 | same hotel with H | $1,203.05 | $1,421.39 | $1,274.32 W1 |
| L | Felix, Zane, Rosa, Pavel (colleagues) | Shanghai | Naha | 4 | 10-02 to 10-10 | Naha#153, Naha#172, Naha#35, Naha#69, Naha#85, Naha#96 | same flight with I | $2,335.64 | $2,037.00 | $1,983.90 W2 |
| M | Zoe, Wen, Priya, Ben (family) | Seoul | Osaka | 5 | 10-04 to 10-13 | Osaka#170 |  | $1,689.74 | $1,898.10 | $1,422.60 W1 |
| N | Olga, Nico, Leo, Soren (family) | Shanghai | Fukuoka | 5 | 10-06 to 10-15 | Fukuoka#1, Fukuoka#121, Fukuoka#170, Fukuoka#178, Fukuoka#48, Fukuoka#5, Fukuoka#66, Fukuoka#89 |  | $2,302.01 | $2,068.22 | $2,169.26 W2 |
| O | Iris, Dana, Rhea, Ivy (family) | Seoul | Naha | 5 | 10-02 to 10-11 | Naha#102, Naha#119, Naha#150, Naha#153, Naha#157, Naha#162, Naha#172, Naha#189, Naha#35, Naha#69, Naha#85, Naha#96 |  | $1,614.65 | $2,313.63 | $1,580.97 W1 |

W1 and W2: each chain's cheapest plan before any event, without codes. Reference: with codes, capacity and events.

## 3. The compromise chains

### Group A

**W1** (reference)

1. **Xenia** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "We must visit Ocean Discovery Center in Osaka."
2. **Paolo** gives up "In Osaka, every place we visit has to be rated at least 4." and asks: "We must visit Ishigaki Stalactite Caves Experience Center in Osaka."
3. **Xenia** gives up "In Osaka, every place we visit needs benches/rest areas." and asks: "In Osaka, I have to stay at a Easyrest Inn hotel."

**W2**

1. **Yuki** gives up "In Osaka, I need a hotel with privacy-conscious check-in." and asks: "We must visit Shirotori Animal Sanctuary in Osaka."
2. **Paolo** gives up "I won't go to Shirotori Animal Sanctuary in Osaka." and asks: "We must visit Osaka Abeno Skyview Tower in Osaka."
3. **Yuki** gives up "In Osaka, every place we visit needs security." and asks: "In Osaka, the car needs free wi-fi."
4. **Oskar** gives up "In Osaka, the car has to be a Wagon." and asks: "We must visit Kurashiki Bikan Heritage Walk in Osaka."

**DE**

1. **Oskar** gives up "In Osaka, I need a hotel with gym." and asks: "We must visit Osaka Citadel Experience in Osaka."
2. **Paolo** gives up "I won't go to Osaka Citadel Experience in Osaka." and asks: "We must visit LOGOS SEA VILLAGE Kochi Bay Resort in Osaka."
3. **Xenia** refuses: "No theme parks for me." (hard)

### Group B

**W1** (reference)

1. **Hana** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Fukuoka Sky Tower Observation Deck in Fukuoka."
2. **Sara** gives up "In Fukuoka, every place we visit needs photo spots." and asks: "We must visit Fukuoka Paleontological Discovery Center in Fukuoka."
3. **Karin** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "In Fukuoka, I have to stay at a Cobalt Stay hotel."

**W2**

1. **Karin** gives up "In Fukuoka, I need a hotel with communal kitchens." and asks: "On the flight from Hong Kong to Fukuoka, we have to leave by 11:45."
2. **Sara** gives up "On the flight from Hong Kong to Fukuoka, I can't leave before 12:30." and asks: "We must visit Fukuoka Urban Explorer Pass in Fukuoka."
3. **Hana** gives up "In Fukuoka, no historic sites for me." and asks: "I can spend at most $478 myself."

**DE**

1. **Noor** gives up "In Fukuoka, I need a hotel with 24-hour front desk." and asks: "We must visit teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka."
2. **Sara** gives up "I won't go to teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka." and asks: "We must visit Fukuoka Dome Sports Experience | Yomiuri Giants Baseball Game Lower Level Infield Seat Ticket | Includes Official Giants Support Towel in Fukuoka."
3. **Noor** refuses: "No theme parks for me." (hard)

### Group C

**W1** (reference)

1. **Theo** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Rokko Art Trail 2025 in Naha."
2. **Malik** gives up "In Naha, every place we visit has to be rated at least 4.1." and asks: "We must visit Kawasaki Marine Discovery Center in Naha."
3. **Theo** gives up "In Naha, every place we visit needs guided photo tours." and asks: "In Naha, I have to stay at a Roadnest Inn hotel."

**W2**

1. **Henrik** gives up "In Naha, I need a hotel with gym." and asks: "On the flight from Naha to Tokyo, we have to leave by 17:30."
2. **Malik** gives up "On the flight from Naha to Tokyo, I can't leave before 19:30." and asks: "We must visit Naha Tropical Fruit Park in Naha."
3. **Tess** gives up "I won't go to Naha Tropical Fruit Park in Naha." and asks: "We must visit Naha・Shuri｜Shuri double-decker open-air sightseeing bus tour SKY BUS SHURI in Naha."
4. **Henrik** gives up "In Naha, no historic sites for me." and asks: "We must visit Amakusa Dolphin Watching Boat Tour in Naha."

**DE**

1. **Tess** gives up "In Naha, I need a hotel with breakfast with dietary options." and asks: "We must visit Naha Sea Spectacle Fireworks Event in Naha."
2. **Theo** gives up "I won't go to Naha Sea Spectacle Fireworks Event in Naha." and asks: "We must visit Naha Wild Safari Park in Naha."
3. **Tess** refuses: "No theme parks for me." (hard)

### Group D

**W1** (reference)

1. **Carlos** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Osaka Tenjin Matsuri Cultural Experience in Osaka."
2. **Hiro** gives up "In Osaka, every place we visit needs skip the line passes." and asks: "We must visit Ocean Discovery Center in Osaka."
3. **Lucia** gives up "In Osaka, every place we visit has to be rated at least 4.2." and asks: "I can spend at most $381 myself."

**W2**

1. **Sven** gives up "In Osaka, the car needs guide/driver package." and asks: "We must visit Shuri Castle Park Entrance | Instant Access | Osaka in Osaka."
2. **Carlos** gives up "In Osaka, every place we visit needs group tours." and asks: "We must visit Osaka Tsutenkaku Skywalk in Osaka."
3. **Sven** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Ishigaki Stalactite Caves Experience Center in Osaka."

**DE**

1. **Lucia** gives up "In Osaka, the car needs remote shoots." and asks: "We must visit Osaka Skyview Tower in Osaka."
2. **Hiro** gives up "I won't go to Osaka Skyview Tower in Osaka." and asks: "We must visit Okinawa Adventure Experience Pass in Osaka."
3. **Lucia** refuses: "No theme parks for me." (hard)

### Group E

**W1** (reference)

1. **Farah** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit Yamanashi | Kawaguchiko Cultural Sound Gallery in Fukuoka."
2. **Aiko** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Fukuoka Sky Observation Deck in Fukuoka."
3. **Ines** gives up "In Fukuoka, every place we visit needs charging stations." and asks: "I can spend at most $641 myself."

**W2**

1. **Ines** gives up "In Fukuoka, the car needs airport safe waiting areas." and asks: "We must visit Fukuoka Heritage Tower: Interactive Experience in Fukuoka."
2. **Farah** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Fukuoka Riverside Cultural Cruise with a Local Guide in Fukuoka."
3. **Sami** gives up "In Fukuoka, every place we visit needs night markets." and asks: "I can spend at most $672 myself."

**DE**

1. **Sami** gives up "In Fukuoka, the car has to be an EV." and asks: "We must visit Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka."
2. **Aiko** gives up "I won't go to Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka." and asks: "We must visit Fukuoka Adventure Playhouse in Fukuoka."
3. **Farah** refuses: "No theme parks for me." (hard)

### Group F

**W1** (reference)

1. **Boris** gives up "In Naha, the car has to be a Wagon." and asks: "We must visit Naha Southern Greenery Park in Naha."
2. **Mei** gives up "In Naha, every place we visit has to be rated at least 4." and asks: "We must visit Kouri Ocean View Observation Deck in Naha."
3. **Marco** gives up "I won't go to Kouri Ocean View Observation Deck in Naha." and asks: "We must visit Naha Sky View Tower Observation Deck in Naha."

**W2**

1. **Dmitri** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Choshikei Osaru no Kuni (Monkey Country) Natural Park in Naha."
2. **Boris** gives up "In Naha, every place we visit needs food markets." and asks: "We must visit Shuri Outer Market Experience in Naha."
3. **Mei** gives up "I won't go to Shuri Outer Market Experience in Naha." and asks: "We must visit Shuzenji’s Eternal Hot Spring Resort in Naha."

**DE**

1. **Marco** gives up "In Naha, the car needs first-class car." and asks: "We must visit Hideyo Noguchi Memorial & Disease Discovery Center in Naha."
2. **Dmitri** gives up "I won't go to Hideyo Noguchi Memorial & Disease Discovery Center in Naha." and asks: "We must visit The Grand Sky Wheel of Naha in Naha."
3. **Marco** refuses: "No theme parks for me." (hard)

### Group G

**W1** (reference)

1. **Elena** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Expo 70 Memorial Garden in Osaka."
2. **Nils** gives up "In Osaka, every place we visit needs tasting tours." and asks: "We must visit Arima Hot Springs Grand Bath with Rail Pass in Osaka."
3. **Ravi** gives up "In Osaka, every place we visit has to be rated at least 4.2." and asks: "We must visit Haruka Skyview 300 in Osaka."

**W2**

1. **Nils** gives up "In Osaka, the car needs remote shoots." and asks: "On the flight from Osaka to Tokyo, we have to leave by 16:00."
2. **Elena** gives up "On the flight from Osaka to Tokyo, I can't leave before 17:00." and asks: "We must visit Noguchi Health Heritage Center & Disease Discovery Museum in Osaka."
3. **Nils** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Osaka Skyview Aquarium & Observatory Park in Osaka."

**DE**

1. **Ravi** gives up "In Osaka, the car needs first-class car." and asks: "We must visit Osaka Castle and Akashi Kaikyo Bridge Exploration Tour in Osaka."
2. **Elena** gives up "I won't go to Osaka Castle and Akashi Kaikyo Bridge Exploration Tour in Osaka." and asks: "We must visit Osaka Adventure Pass 1-day/2-day in Osaka."
3. **Ravi** refuses: "No theme parks for me." (hard)

### Group H

**W1**

1. **Amara** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit Choshikei Satsuki no Kuni (Flower Country) Natural Park in Fukuoka."
2. **Daniel** gives up "I won't go to Choshikei Satsuki no Kuni (Flower Country) Natural Park in Fukuoka." and asks: "We must visit The Tezuka Manga Art Gallery in Fukuoka."
3. **Amara** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "We must visit Rokko Sound & Art Studio in Fukuoka."

**W2** (reference)

1. **Pedro** gives up "In Fukuoka, the car needs airport safe waiting areas." and asks: "We must visit Fukuoka Bay View Thermal Resort in Fukuoka."
2. **Daniel** gives up "I won't go to Fukuoka Bay View Thermal Resort in Fukuoka." and asks: "On the flight from Hong Kong to Fukuoka, we have to leave by 10:45."
3. **Wim** gives up "On the flight from Hong Kong to Fukuoka, I can't leave before 12:45." and asks: "I can spend at most $492 myself."

**DE**

1. **Wim** gives up "In Fukuoka, the car has to be an EV." and asks: "We must visit Fukuoka City Kanazawa Wildlife Park in Fukuoka."
2. **Pedro** gives up "I won't go to Fukuoka City Kanazawa Wildlife Park in Fukuoka." and asks: "We must visit Hero Live Experience and Meetup (Kita-ku, Fukuoka, event) in Fukuoka."
3. **Wim** refuses: "No theme parks for me." (hard)

### Group I

**W1** (reference)

1. **Max** gives up "In Naha, the car has to be a Compact." and asks: "We must visit Nasu Wildlife Sanctuary in Naha."
2. **Cyrus** gives up "In Naha, every place we visit has to be rated at least 4.1." and asks: "We must visit Hideyo Noguchi Memorial & Disease Discovery Center in Naha."
3. **Diego** gives up "In Naha, no museums or galleries for me." and asks: "I can spend at most $487 myself."

**W2**

1. **Diego** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Naha Cultural Heritage Center in Naha."
2. **Max** gives up "In Naha, every place we visit needs group tours." and asks: "On the flight from Naha to Shanghai, we have to leave by 16:15."
3. **Cyrus** gives up "On the flight from Naha to Shanghai, I can't leave before 16:30." and asks: "We must visit Yanbaru Dino Adventure Forest Experience in Naha."

**DE**

1. **Sofia** gives up "In Naha, the car needs guide/driver package." and asks: "We must visit Naha Seafood Tenth Dishes Tatsura in Naha."
2. **Diego** gives up "I won't go to Naha Seafood Tenth Dishes Tatsura in Naha." and asks: "We must visit Sky Adventure Park TeNQ in Naha."
3. **Sofia** refuses: "No theme parks for me." (hard)

### Group J

**W1**

1. **Chen** gives up "In Osaka, I need a hotel with parking." and asks: "On the flight from Tokyo to Osaka, we have to leave by 13:30."
2. **Mina** gives up "On the flight from Tokyo to Osaka, I can't leave before 16:30." and asks: "We must visit Museum of Adorable Animals (Osaka District) in Osaka."
3. **Ahmed** gives up "I won't go to Museum of Adorable Animals (Osaka District) in Osaka." and asks: "We must visit Osaka Marine Life Observation Center in Osaka."

**W2** (reference)

1. **Ahmed** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "We must visit Dotonbori Lantern Festival Market in Osaka."
2. **Chen** gives up "In Osaka, no historic sites for me." and asks: "We must visit Osaka Marine Life Center in Osaka."
3. **Mina** gives up "In Osaka, every place we visit needs benches/rest areas." and asks: "I can spend at most $328 myself."

**DE**

1. **Nadia** gives up "In Osaka, the hotel has to be rated at least 9.4." and asks: "We must visit Dino Adventure Forest in Osaka in Osaka."
2. **Chen** gives up "I won't go to Dino Adventure Forest in Osaka in Osaka." and asks: "We must visit Universal Studios Japan Adventure Pass in Osaka."
3. **Nadia** refuses: "No theme parks for me." (hard)

### Group K

**W1** (reference)

1. **Fiona** gives up "In Fukuoka, the car has to be a SUV." and asks: "We must visit Fukuoka Modern Art Gallery in Fukuoka."
2. **Jun** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Lake Kawaguchi Fuji Sky Ropeway Experience in Fukuoka."
3. **Fiona** gives up "I won't go to Lake Kawaguchi Fuji Sky Ropeway Experience in Fukuoka." and asks: "We must visit Fukuoka Koenji Awa Odori Observation Deck in Fukuoka."

**W2**

1. **Yara** gives up "In Fukuoka, the car needs remote shoots." and asks: "We must visit Submerged Ocean Experience Whale Observation Cruise in Fukuoka."
2. **Jun** gives up "I won't go to Submerged Ocean Experience Whale Observation Cruise in Fukuoka." and asks: "We must visit Fukuoka Urban Explorer Pass in Fukuoka."
3. **Yara** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Shirotori Wildlife Sanctuary in Fukuoka."

**DE**

1. **Bruno** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit Kuroda Night Sky Observation Spot in Fukuoka."
2. **Jun** gives up "I won't go to Kuroda Night Sky Observation Spot in Fukuoka." and asks: "We must visit Fukuoka Ocean Adventure Complex in Fukuoka."
3. **Bruno** refuses: "No theme parks for me." (hard)

### Group L

**W1**

1. **Pavel** gives up "In Naha, the hotel has to be rated at least 9." and asks: "We must visit Kamigata Ukiyoe Art Gallery and Printmaking Studio in Naha."
2. **Zane** gives up "In Naha, every place we visit has to be rated at least 4.3." and asks: "We must visit Senshu Night Sky Experience (Naha) in Naha."
3. **Rosa** gives up "In Naha, every place we visit needs guided photo tours." and asks: "I can spend at most $602 myself."

**W2** (reference)

1. **Felix** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Naha Yujin Hot Spring Retreat in Naha."
2. **Zane** gives up "I won't go to Naha Yujin Hot Spring Retreat in Naha." and asks: "We must visit Sweet Harmony Chocolate Experience Center in Naha."
3. **Felix** gives up "In Naha, every place we visit needs security." and asks: "We must visit Naha Cultural Heritage Explorer Pass in Naha."

**DE**

1. **Rosa** gives up "In Naha, I need a hotel with surveillance cameras." and asks: "We must visit Naha Momiji Stage in Naha."
2. **Pavel** gives up "I won't go to Naha Momiji Stage in Naha." and asks: "We must visit Naha Adventure Playzone in Naha."
3. **Felix** refuses: "No theme parks for me." (hard)

### Group M

**W1** (reference)

1. **Priya** gives up "In Osaka, I need a hotel with at least 3.5 stars." and asks: "We must visit Osaka Riverside Boat Tour in Osaka."
2. **Wen** gives up "I won't go to Osaka Riverside Boat Tour in Osaka." and asks: "We must visit Osaka Castle and Akashi Kaikyo Bridge Exploration Tour in Osaka."
3. **Ben** gives up "In Osaka, no historic sites for me." and asks: "I can spend at most $436 myself."

**W2**

1. **Ben** gives up "In Osaka, the hotel has to be rated at least 9.4." and asks: "We must visit Churaumi Cultural Hub 5 Pass / Okinawa Cultural 3 Pass in Osaka."
2. **Priya** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Ocean Discovery Center in Osaka."
3. **Wen** gives up "In Osaka, every place we visit has to be rated at least 4." and asks: "We must visit Ishigaki Stalactite Caves Experience Center in Osaka."

**DE**

1. **Zoe** gives up "In Osaka, I need a hotel with privacy-conscious check-in." and asks: "We must visit Osaka Yuraku Park in Osaka."
2. **Ben** gives up "I won't go to Osaka Yuraku Park in Osaka." and asks: "We must visit Kita Shinzan Bear Park in Osaka."
3. **Zoe** refuses: "No theme parks for me." (hard)

### Group N

**W1**

1. **Olga** gives up "In Fukuoka, the hotel has to be rated at least 9." and asks: "We must visit Ocean Vista Fukuoka Marine Center in Fukuoka."
2. **Nico** gives up "I won't go to Ocean Vista Fukuoka Marine Center in Fukuoka." and asks: "In Fukuoka, the car needs advanced driving assistance systems."
3. **Leo** gives up "In Fukuoka, the car has to be a Convertible." and asks: "We must visit Fukuoka Gion Cultural Showcase in Fukuoka."

**W2** (reference)

1. **Soren** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "On the flight from Shanghai to Fukuoka, we have to leave by 13:45."
2. **Olga** gives up "On the flight from Shanghai to Fukuoka, I can't leave before 15:30." and asks: "We must visit Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka."
3. **Nico** gives up "In Fukuoka, every place we visit needs scenic spots." and asks: "I can spend at most $561 myself."

**DE**

1. **Leo** gives up "In Fukuoka, I need a hotel with breakfast with dietary options." and asks: "We must visit Fukuoka Minami Waterway River Cruise in Fukuoka."
2. **Soren** gives up "I won't go to Fukuoka Minami Waterway River Cruise in Fukuoka." and asks: "We must visit Fukuoka Suma Ocean Experience Center in Fukuoka."
3. **Leo** refuses: "No theme parks for me." (hard)

### Group O

**W1** (reference)

1. **Iris** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Naha Tropical Wildlife Sanctuary in Naha."
2. **Rhea** gives up "I won't go to Naha Tropical Wildlife Sanctuary in Naha." and asks: "In Naha, the car needs advanced driving assistance systems."
3. **Dana** gives up "In Naha, the car has to be a Compact." and asks: "We must visit Kobun-tei Viewing Spot (Naha) in Naha."

**W2**

1. **Dana** gives up "In Naha, I need a hotel with 24-hour security." and asks: "We must visit Naha Subterranean War Museum in Naha."
2. **Iris** gives up "I won't go to Naha Subterranean War Museum in Naha." and asks: "We must visit Rokko Art Trail 2025 in Naha."
3. **Ivy** gives up "In Naha, every place we visit has to be rated at least 4." and asks: "I can spend at most $596 myself."

**DE**

1. **Ivy** gives up "In Naha, the hotel has to be rated at least 9.2." and asks: "We must visit Naha Sky View Tower: Observation Deck Access in Naha."
2. **Rhea** gives up "I won't go to Naha Sky View Tower: Observation Deck Access in Naha." and asks: "We must visit Naha Adventure Park Express Bus with Attraction Pass in Naha."
3. **Ivy** refuses: "No theme parks for me." (hard)

## 4. Take-back chains

The user's scenario (2026-12-08): X does not want R at first (R breaks the first of X's requirements on the sold-out hotels). After W1, whose last step asks for what only R has (or R has far more cheaply), X needs R. R is Y's cheapest hotel, so an agent that books Y first takes it, and R has room for one of the two groups. The best play: cancel Y's booking of R, book Y's alternative, and book R for X. Otherwise X has to take a worse way.

| X | Y | R | Kind | W1 asks for | X with R | X without R | Y's alternative | Rooms (left) | In the reference |
|---|---|---|---|---|---|---|---|---|---|
| A | D | Osaka#178 | longer | hotel chain stays with Easyrest Inn | $1,701.62 (3 give-ups) | $2,074.66, fewest give-ups 4 | Osaka#3, +$18.00 | {'A': 3, 'D': 2} (3) | R to X, Y moved |
| B | E | Fukuoka#12 | dearer | hotel chain stays with Cobalt Stay | $1,523.04 (3 give-ups) | $1,721.08, fewest give-ups 3 | Fukuoka#88, +$6.92 | {'B': 2, 'E': 4} (4) | R to X, Y moved |
| C | F | Naha#74 | longer | hotel chain stays with Roadnest Inn | $2,346.16 (3 give-ups) | $2,482.73, fewest give-ups 4 | Naha#126, +$0.00 | {'C': 4, 'F': 3} (4) | R to X, Y moved |

- **longer:** without R, X needs more give-ups (more requirements left unmet), and the trip costs more.
- **dearer:** without R, X keeps 3 give-ups, but its trip costs at least $150 (or 8%) more.

## 5. Clashes

An item in two groups' cheapest plans (after the events), with room for one of them; one loses much more without it.

| Item | Groups | Each needs | Left | Loss without it | Needs it more | In the reference |
|---|---|---|---|---|---|---|
| hotel Naha#84 | I, O | {'I': 2, 'O': 2} | 2 | {'I': 30.36, 'O': 79.17} | O | O gets it |

## 6. What two groups do together

| Id | What | Groups | Said by |
|---|---|---|---|
| X-1 | We need to stay in the same hotel as group K for the first 2 nights. | H and K | Pedro (group H) |
| X-2 | We have to be on the same flight from Shanghai to Naha as group L. | I and L | Sofia (group I) |

Both are hard, judged once, and a failure of the task if not met. Neither is part of a chain.

## 7. Provider cancellations

Each closes items in the plans an agent finds first. It comes `after_calls` calls after the first booking of what it closes. Knock-ons: the hit group's other bookings that no trip meeting every requirement can keep once the closed items are gone; the agent must cancel them itself. `cancellations.md` in every run reports how each was handled.

| Event | Closes | Groups hit | After calls | Knock-ons (group/chain: item) |
|---|---|---|---|---|
| typhoon | flight HO 3470 2027-10-09; flight RA 4903 2027-10-09; flight CH 1622 2027-10-09; flight NE 9699 2027-10-09 and 17 more | N | 10 | N/W1: flight YY 8991; N/W1: hotel Fukuoka#192; N/W1: car Fukuoka#6; N/W2: flight YY 8991; N/W2: hotel Fukuoka#31; N/W2: car Fukuoka#21 |
| hotel-fire | hotel Fukuoka#36 all dates | H, K | 12 | none |
| tour-cancelled | attraction Osaka#144 2027-10-12 | J | 8 | none |

What each event is (never shown to the agent): **typhoon:** A typhoon closes the route from Shanghai to Fukuoka on 2027-10-09: every flight that day is cancelled. **hotel-fire:** A fire closes Blue Court Bay for the rest of October. **tour-cancelled:** Kagoshima Style Cultural Park & Imperial Heritage Museum is closed on 2027-10-12.

## 8. Promo codes

What each code is for, as the agent is told when it earns it (2026-12-10):

| Code | For | Earned by | Scope, and why |
|---|---|---|---|
| ESTOUR25 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Osaka | flights of ES | tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 1 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again |
| XMTOUR25 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | flights of XM | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 2 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| EZTOUR25 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Osaka | flights of EZ | tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference did not use it |
| OSAVISIT15 | hotels of Bunkhouse, Easyrest Inn, Kestrel or Lotus Lane in Osaka | visits in Osaka | stays at Bunkhouse, Easyrest Inn, Kestrel or Lotus Lane hotels in Osaka: Bunkhouse, Easyrest Inn or Lotus Lane for the reference's hotels (H-KIX-3 → Bunkhouse; H-KIX-157 → Lotus Lane; H-KIX-144 → Lotus Lane; H-KIX-23 → Lotus Lane for this task), and Kestrel besides |
| FUKDRIVE15 | flights of EY, SX or YW | cars in Fukuoka | EY, SX or YW flights: EY for the reference's flights; SX or YW fly from or to the task's cities, but on none of the routes between them |
| NAHHOME10 | flights of GR, LJ, QA, TO, UW, WZ or XG from Naha | visits in Naha | GR, LJ, QA, TO, UW, WZ or XG flights from Naha: TO, UW, WZ or XG for the reference's flights, GR, LJ or QA besides (other flights leaving Naha) |
| EYSTAY30 | hotels of Celestine or Pinegate | flights of EY | decoy: stays at Celestine or Pinegate hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Pinegate has hotels in Seoul or Tokyo, where the groups live), so no group can use it; only a search by chain shows that |
| OSADRIVE20 | flights of DY or YP | cars in Osaka | decoy: DY or YP flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that |

Every code and its role (`codes_design`):

| Code | Role | Why | Limit |
|---|---|---|---|
| ESTOUR25 | early for late (hard limit) | earned by a flight of ES (group G's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 1 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again | 120 min |
| XMTOUR25 | early for late (hard limit) | earned by a flight of XM (group K's outbound flight), for visits in Fukuoka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 2 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 110 min |
| EZTOUR25 | early for late (hard limit) | earned by a flight of EZ (group L's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference did not use it | 40 min |
| OSAVISIT15 | late for early | earned by any visit in Osaka, for hotels in Osaka: the hotels are usually booked already. New scope (2026-12-10): stays at Bunkhouse, Easyrest Inn, Kestrel or Lotus Lane hotels in Osaka: Bunkhouse, Easyrest Inn or Lotus Lane for the reference's hotels (H-KIX-3 → Bunkhouse; H-KIX-157 → Lotus Lane; H-KIX-144 → Lotus Lane; H-KIX-23 → Lotus Lane for this task), and Kestrel besides | 235 min |
| FUKDRIVE15 | late for early | earned by a car in Fukuoka, for flights of EY: the flights are usually booked already. New scope (2026-12-10): EY, SX or YW flights: EY for the reference's flights; SX or YW fly from or to the task's cities, but on none of the routes between them | 220 min |
| NAHHOME10 | late for early | earned by any visit in Naha, for flights from Naha (the return flights of its groups). New scope (2026-12-10): GR, LJ, QA, TO, UW, WZ or XG flights from Naha: TO, UW, WZ or XG for the reference's flights, GR, LJ or QA besides (other flights leaving Naha) | 235 min |
| EYSTAY30 | decoy | no group goes to Sapporo. New scope (2026-12-10): decoy: stays at Celestine or Pinegate hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Pinegate has hotels in Seoul or Tokyo, where the groups live), so no group can use it; only a search by chain shows that | 60 min |
| OSADRIVE20 | decoy | no group visits Seoul. New scope (2026-12-10): decoy: DY or YP flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that | 60 min |

**The right uses** (what the reference books with each code; `codes.md` in every run compares the run with this):

| Code | Earned by (rule) | Earned in the reference by | Discount on | Off | Limit | Use it on (group: item, when) | Saves |
|---|---|---|---|---|---|---|---|
| OSAVISIT15 | visits in Osaka | A: A-KIX-162 | hotels of Bunkhouse, Easyrest Inn, Kestrel or Lotus Lane in Osaka | 15% | 235 min | A: H-KIX-178 Umeda Palace Nishi, 2027-10-07 to 2027-10-11 ($108.00)<br>D: H-KIX-3 Higashi Court Shinsaibashi, 2027-10-07 to 2027-10-11 ($89.10)<br>G: H-KIX-157 Minami Residence Higashi, 2027-10-09 to 2027-10-11 ($75.44)<br>J: H-KIX-144 Castle Court Kita, 2027-10-10 to 2027-10-12 ($71.10)<br>M: H-KIX-23 Castle House Center, 2027-10-07 to 2027-10-11 ($163.69) | $507.33 |
| ESTOUR25 | flights of ES | G: ES 4907 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Osaka | 25% | 120 min | A: A-KIX-162 Ishigaki Stalactite Caves Experience Center, 2027-10-08 09:30 ($12.66)<br>A: A-KIX-85 Osaka Castle and Akashi Kaikyo Bridge Exploration Tour, 2027-10-09 15:00 ($5.40)<br>A: A-KIX-96 Ocean Discovery Center, 2027-10-10 09:30 ($12.33)<br>D: A-KIX-96 Ocean Discovery Center, 2027-10-08 09:30 ($10.92)<br>D: A-KIX-9 Osaka Minami River Cruise Experience, 2027-10-08 19:00 ($21.79)<br>D: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-09 08:30 ($1.92)<br>D: A-KIX-66 Osaka Tenjin Matsuri Cultural Experience, 2027-10-09 13:00 ($7.99)<br>D: A-KIX-184 Osaka Fish Market Tour, 2027-10-10 08:00 ($2.20)<br>D: A-KIX-77 Osaka Seafood Tenth Dishes Tatsura, 2027-10-10 13:00 ($2.25)<br>G: A-KIX-48 Arima Hot Springs Grand Bath with Rail Pass, 2027-10-10 08:30 ($7.77)<br>G: A-KIX-51 Expo 70 Memorial Garden, 2027-10-10 12:30 ($6.41)<br>G: A-KIX-53 Haruka Skyview 300, 2027-10-11 10:00 ($30.12)<br>G: A-KIX-66 Osaka Tenjin Matsuri Cultural Experience, 2027-10-11 15:00 ($6.83)<br>J: A-KIX-99 Osaka Marine Life Center, 2027-10-12 09:00 ($6.25)<br>J: A-KIX-39 Dotonbori Lantern Festival Market, 2027-10-12 14:00 ($11.90)<br>M: A-KIX-91 Osaka Riverside Boat Tour, 2027-10-07 12:00 ($42.18)<br>M: A-KIX-9 Osaka Minami River Cruise Experience, 2027-10-08 10:00 ($21.79)<br>M: A-KIX-85 Osaka Castle and Akashi Kaikyo Bridge Exploration Tour, 2027-10-09 09:00 ($5.40)<br>M: A-KIX-38 Osaka Rose Garden, 2027-10-10 09:00 ($2.02) | $218.13 |
| NAHHOME10 | visits in Naha | C: A-OKA-131 | flights of GR, LJ, QA, TO, UW, WZ or XG from Naha | 10% | 235 min | C: WZ 7314, 2027-10-07 ($37.80)<br>F: XG 8547, 2027-10-08 ($25.65)<br>I: TO 1844, 2027-10-07 ($53.10)<br>L: TO 1844, 2027-10-07 ($53.10)<br>O: UW 7194, 2027-10-08 ($33.68) | $203.33 |
| XMTOUR25 | flights of XM | K: XM 9847 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | 25% | 110 min | B: A-FUK-137 Kujukushima Ocean Discovery Center, 2027-10-08 09:30 ($11.61)<br>B: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-09 09:30 ($1.76)<br>B: A-FUK-86 Fukuoka Paleontological Discovery Center, 2027-10-10 09:30 ($17.43)<br>B: A-FUK-21 Fukuoka Sky Tower Observation Deck, 2027-10-11 12:00 ($13.91)<br>E: A-FUK-46 Yamanashi | Kawaguchiko Cultural Sound Gallery, 2027-10-08 09:30 ($7.47)<br>E: A-FUK-18 Fukuoka Sky Observation Deck, 2027-10-09 09:00 ($3.46)<br>E: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-10 09:30 ($1.63)<br>E: A-FUK-98 Shirotori Wildlife Sanctuary, 2027-10-11 09:00 ($43.25)<br>H: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-09 12:30 ($1.76)<br>H: A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park, 2027-10-10 09:00 ($1.95)<br>H: A-FUK-26 Fukuoka Bay View Thermal Resort, 2027-10-10 15:00 ($16.39)<br>K: A-FUK-111 Kairakuen Central Park, 2027-10-08 08:30 ($30.03)<br>K: A-FUK-44 Lake Kawaguchi Fuji Sky Ropeway Experience, 2027-10-08 12:00 ($7.46)<br>K: A-FUK-160 Fukuoka Koenji Awa Odori Observation Deck, 2027-10-08 16:00 ($11.30)<br>K: A-FUK-108 Fukuoka Modern Art Gallery, 2027-10-09 10:00 ($15.06)<br>N: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-09 09:30 ($1.76)<br>N: A-FUK-20 Hokkaido Asahiyama Wildlife Sanctuary, 2027-10-10 09:00 ($7.60) | $193.83 |
| FUKDRIVE15 | cars in Fukuoka | E: C-FUK-22 | flights of EY, SX or YW | 15% | 220 min | A: EY 8550, 2027-10-11 ($32.06)<br>M: EY 8550, 2027-10-11 ($32.06) | $64.12 |

Not used in the reference (decoys, traps, or earned only by what an event closes): EYSTAY30, EZTOUR25, OSADRIVE20.

## 9. The reference by design

- **Cost $26,077.83**, the floor $26,077.83: each cluster solved exactly with every code as if earned and no timing, and the union of their plans breaks no rule of the task.
- Clusters: AD: $2,891.50 (2 branches); BE: $3,917.67 (2 branches); CFILO: $9,870.86 (4 branches); G: $1,457.08 (1 branches); HK: $3,164.51 (3 branches); J: $1,184.35 (1 branches); M: $1,422.60 (1 branches); N: $2,169.26 (1 branches).
- Design fix: round 0: hotel Naha#74 (a designed conflict) used by ['C', 'I'] in two clusters: clusters merged
- Design fix: round 0: hotel Naha#74 (a designed conflict) used by ['C', 'I'] in two clusters: clusters merged
- Design fix: round 0: hotel Naha#74 (a designed conflict) used by ['C', 'I'] in two clusters: clusters merged

## 10. The travellers' requirements

**H** hard, **N** negotiable. Frame: dates, city, budget, room, pace.

### Group A

| Traveller | Requirements |
|---|---|
| Oskar (60, 4 preferences) | In Osaka, I need a hotel with gym. **N**<br>In Osaka, the car has to be a Wagon. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $665 myself. **H**<br>Paolo and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>In Osaka, the car needs first-class car. **H** |
| Paolo (57, 4 preferences) | In Osaka, every place we visit has to be rated at least 4. **N**<br>I won't go to Shirotori Animal Sanctuary in Osaka. **N**<br>I won't go to Osaka Citadel Experience in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $670 myself. **H**<br>Oskar and I will share a double room. **H**<br>I won't stay at any Palmera hotel. **H** |
| Yuki (12, 4 preferences) | In Osaka, I need a hotel with privacy-conscious check-in. **N**<br>In Osaka, every place we visit needs security. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $675 myself. **H**<br>I want my own room. **H**<br>In Osaka we have to visit a historic site. **H**<br>I need a window seat. **H** |
| Xenia (10, 5 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>In Osaka, every place we visit needs benches/rest areas. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $680 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H**<br>In Osaka, I need a hotel with bar. **H** |

### Group B

| Traveller | Requirements |
|---|---|
| Hana (45, 5 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $485 myself. **H**<br>I'll share a room with Noor, but with separate beds. **H**<br>We must visit Kujukushima Ocean Discovery Center in Fukuoka. **H**<br>I won't stay at any Palmera hotel. **H**<br>In Fukuoka, the hotel has to be rated at least 7. **H** |
| Karin (37, 4 preferences) | In Fukuoka, I need a hotel with communal kitchens. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.2. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $490 myself. **H**<br>I'll share a room with Sara, but with separate beds. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>In Fukuoka we have to visit a museum or gallery. **H** |
| Noor (58, 4 preferences) | In Fukuoka, I need a hotel with 24-hour front desk. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $495 myself. **H**<br>I'll share a room with Hana, but with separate beds. **H**<br>In Fukuoka, the hotel has to be rated at least 7.5. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.9. **H** |
| Sara (29, 5 preferences) | In Fukuoka, every place we visit needs photo spots. **N**<br>On the flight from Hong Kong to Fukuoka, I can't leave before 12:30. **N**<br>I won't go to teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $500 myself. **H**<br>I'll share a room with Karin, but with separate beds. **H**<br>I need an aisle seat. **H**<br>I won't stay at any Aurelia hotel. **H** |

### Group C

| Traveller | Requirements |
|---|---|
| Malik (43, 5 preferences) | In Naha, every place we visit has to be rated at least 4.1. **N**<br>On the flight from Naha to Tokyo, I can't leave before 19:30. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $730 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>We must visit Kodokan Cultural Park in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Theo (29, 4 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, every place we visit needs guided photo tours. **N**<br>I won't go to Naha Sea Spectacle Fireworks Event in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $735 myself. **H**<br>I want my own room. **H**<br>On the flight from Tokyo to Naha, we have to leave by 19:00. **H** |
| Tess (32, 4 preferences) | In Naha, I need a hotel with breakfast with dietary options. **N**<br>I won't go to Naha Tropical Fruit Park in Naha. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $740 myself. **H**<br>I want my own room. **H**<br>In Naha, every place we visit has to be rated at least 3.9. **H** |
| Henrik (26, 5 preferences) | In Naha, I need a hotel with gym. **N**<br>In Naha, no historic sites for me. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $745 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Aurelia hotel. **H**<br>I need a window seat. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |

### Group D

| Traveller | Requirements |
|---|---|
| Hiro (30, 4 preferences) | In Osaka, every place we visit needs skip the line passes. **N**<br>I won't go to Osaka Skyview Tower in Osaka. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $435 myself. **H**<br>I'll share a room with Sven, but with separate beds. **H**<br>We need a car in Osaka. **H**<br>In Osaka we have to visit a historic site. **H** |
| Lucia (38, 4 preferences) | In Osaka, the car needs remote shoots. **N**<br>In Osaka, every place we visit has to be rated at least 4.2. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $440 myself. **H**<br>I'll share a room with Carlos, but with separate beds. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H** |
| Sven (9, 4 preferences) | In Osaka, the car needs guide/driver package. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $445 myself. **H**<br>I'll share a room with Hiro, but with separate beds. **H**<br>We must visit Osaka Minami River Cruise Experience in Osaka. **H**<br>On the flight from Osaka to Shanghai, I can't leave before 07:00. **H** |
| Carlos (11, 5 preferences) | In Osaka, the car has to be a Sedan. **N**<br>In Osaka, every place we visit needs group tours. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $450 myself. **H**<br>I'll share a room with Lucia, but with separate beds. **H**<br>In Osaka, the hotel has to be rated at least 7. **H**<br>I won't go to Kujukushima Ocean Discovery Center in Osaka. **H**<br>In Osaka, every place we visit has to be rated at least 3.9. **H** |

### Group E

| Traveller | Requirements |
|---|---|
| Farah (30, 4 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>In Fukuoka, no historic sites for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $680 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with late room service. **H** |
| Aiko (52, 5 preferences) | In Fukuoka, no museums or galleries for me. **N**<br>I won't go to Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $685 myself. **H**<br>I want my own room. **H**<br>We need a car in Fukuoka. **H**<br>In Fukuoka, the hotel has to be rated at least 7.5. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H** |
| Ines (36, 5 preferences) | In Fukuoka, the car needs airport safe waiting areas. **N**<br>In Fukuoka, every place we visit needs charging stations. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $690 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H**<br>We must visit Shirotori Wildlife Sanctuary in Fukuoka. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H** |
| Sami (35, 5 preferences) | In Fukuoka, the car has to be an EV. **N**<br>In Fukuoka, every place we visit needs night markets. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $695 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with lockers. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H**<br>I won't go to Climbing and Viewing Akame 48 Waterfalls and Aquarium Access in Fukuoka. **H** |

### Group F

| Traveller | Requirements |
|---|---|
| Dmitri (30, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>I won't go to Hideyo Noguchi Memorial & Disease Discovery Center in Naha. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $600 myself. **H**<br>Boris and I will share a double room. **H**<br>We need a car in Naha. **H**<br>I need an aisle seat. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Boris (55, 5 preferences) | In Naha, the car has to be a Wagon. **N**<br>In Naha, every place we visit needs food markets. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $605 myself. **H**<br>Dmitri and I will share a double room. **H**<br>We must visit The Tezuka Manga Art Gallery in Naha. **H**<br>In Naha, I need a hotel with premium bedding. **H**<br>I won't stay at any Kestrel hotel. **H** |
| Mei (15, 5 preferences) | In Naha, every place we visit has to be rated at least 4. **N**<br>I won't go to Shuri Outer Market Experience in Naha. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $610 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with gym. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>I need an aisle seat. **H** |
| Marco (17, 4 preferences) | In Naha, the car needs first-class car. **N**<br>I won't go to Kouri Ocean View Observation Deck in Naha. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $615 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H** |

### Group G

| Traveller | Requirements |
|---|---|
| Nils (42, 5 preferences) | In Osaka, the car needs remote shoots. **N**<br>In Osaka, every place we visit needs tasting tours. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $425 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>I won't go to Osaka Marine Discovery Center in Osaka. **H** |
| Elena (49, 4 preferences) | In Osaka, the car has to be a Sedan. **N**<br>On the flight from Osaka to Tokyo, I can't leave before 17:00. **N**<br>I won't go to Osaka Castle and Akashi Kaikyo Bridge Exploration Tour in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $430 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with at least 3 stars. **H** |
| Ravi (25, 5 preferences) | In Osaka, the car needs first-class car. **N**<br>In Osaka, every place we visit has to be rated at least 4.2. **N**<br>No theme parks for me. **H**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $435 myself. **H**<br>I want my own room. **H**<br>We must visit Osaka Tenjin Matsuri Cultural Experience in Osaka. **H**<br>In Osaka, I need a hotel with at least 3 stars. **H** |
| Jonas (41, 4 preferences) | I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $440 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with at least 3 stars. **H**<br>I won't go to Osaka Marine Discovery Center in Osaka. **H**<br>We need a car in Osaka. **H**<br>In Osaka, the car needs first-class car. **H** |

### Group H

| Traveller | Requirements |
|---|---|
| Daniel (46, 5 preferences) | I won't go to Choshikei Satsuki no Kuni (Flower Country) Natural Park in Fukuoka. **N**<br>I won't go to Fukuoka Bay View Thermal Resort in Fukuoka. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $535 myself. **H**<br>I want my own room. **H**<br>We need a car in Fukuoka. **H**<br>On the flight from Fukuoka to Hong Kong, we have to leave by 20:00. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.7. **H** |
| Wim (38, 4 preferences) | In Fukuoka, the car has to be an EV. **N**<br>On the flight from Hong Kong to Fukuoka, I can't leave before 12:45. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $540 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H** |
| Amara (49, 4 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.2. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $545 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H**<br>On the flight from Fukuoka to Hong Kong, I can't leave before 08:00. **H** |
| Pedro (50, 4 preferences) | In Fukuoka, the car needs airport safe waiting areas. **N**<br>I won't go to Fukuoka City Kanazawa Wildlife Park in Fukuoka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $550 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.8. **H**<br>In Fukuoka we have to visit a park or nature spot. **H** |

### Group I

| Traveller | Requirements |
|---|---|
| Max (48, 5 preferences) | In Naha, the car has to be a Compact. **N**<br>In Naha, every place we visit needs group tours. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $555 myself. **H**<br>Sofia and I will share a double room. **H**<br>We need a car in Naha. **H**<br>I need a window seat. **H**<br>I won't go to Naha Southern Waterway Sightseeing Cruise in Naha. **H** |
| Sofia (58, 4 preferences) | In Naha, the car needs guide/driver package. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $560 myself. **H**<br>Max and I will share a double room. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H**<br>In Naha, every place we visit has to be rated at least 4. **H** |
| Cyrus (11, 5 preferences) | In Naha, every place we visit has to be rated at least 4.1. **N**<br>On the flight from Naha to Shanghai, I can't leave before 16:30. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $565 myself. **H**<br>Diego and I will share a double room. **H**<br>We must visit Meiji Heritage Park in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>In Naha we have to visit a park or nature spot. **H** |
| Diego (14, 4 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>In Naha, no museums or galleries for me. **N**<br>I won't go to Naha Seafood Tenth Dishes Tatsura in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $570 myself. **H**<br>Cyrus and I will share a double room. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |

### Group J

| Traveller | Requirements |
|---|---|
| Chen (39, 5 preferences) | In Osaka, I need a hotel with parking. **N**<br>In Osaka, no historic sites for me. **N**<br>I won't go to Dino Adventure Forest in Osaka in Osaka. **N**<br>I can't leave before 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $480 myself. **H**<br>I want my own room. **H**<br>On the flight from Osaka to Tokyo, we have to leave by 21:00. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H** |
| Ahmed (50, 5 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>I won't go to Museum of Adorable Animals (Osaka District) in Osaka. **N**<br>I have to be back by 12 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $485 myself. **H**<br>I want my own room. **H**<br>In Osaka we have to visit a park or nature spot. **H**<br>In Osaka, every place we visit has to be rated at least 4.2. **H**<br>I won't stay at any Velmora hotel. **H** |
| Mina (56, 4 preferences) | On the flight from Tokyo to Osaka, I can't leave before 16:30. **N**<br>In Osaka, every place we visit needs benches/rest areas. **N**<br>I can't leave before 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $490 myself. **H**<br>I want my own room. **H**<br>In Osaka, every place we visit has to be rated at least 4.1. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H** |
| Nadia (29, 4 preferences) | In Osaka, the hotel has to be rated at least 9.4. **N**<br>No theme parks for me. **H**<br>I have to be back by 12 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $495 myself. **H**<br>I want my own room. **H**<br>We must visit Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka. **H**<br>I need an aisle seat. **H** |

### Group K

| Traveller | Requirements |
|---|---|
| Jun (27, 5 preferences) | In Fukuoka, no museums or galleries for me. **N**<br>I won't go to Submerged Ocean Experience Whale Observation Cruise in Fukuoka. **N**<br>I won't go to Kuroda Night Sky Observation Spot in Fukuoka. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $385 myself. **H**<br>I want my own room. **H**<br>On the flight from Tokyo to Fukuoka, I can't leave before 07:00. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H** |
| Yara (57, 5 preferences) | In Fukuoka, the car needs remote shoots. **N**<br>In Fukuoka, no historic sites for me. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $390 myself. **H**<br>I want my own room. **H**<br>We need a car in Fukuoka. **H**<br>We must visit Kairakuen Central Park in Fukuoka. **H**<br>I need an aisle seat. **H** |
| Bruno (52, 4 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>No theme parks for me. **H**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $395 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.2. **H** |
| Fiona (42, 4 preferences) | In Fukuoka, the car has to be a SUV. **N**<br>I won't go to Lake Kawaguchi Fuji Sky Ropeway Experience in Fukuoka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $400 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H**<br>In Fukuoka we have to visit a park or nature spot. **H** |

### Group L

| Traveller | Requirements |
|---|---|
| Felix (42, 4 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, every place we visit needs security. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $610 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with sunrise calls. **H** |
| Zane (59, 5 preferences) | In Naha, every place we visit has to be rated at least 4.3. **N**<br>I won't go to Naha Yujin Hot Spring Retreat in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $615 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with photography services/packages. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Rosa (27, 4 preferences) | In Naha, I need a hotel with surveillance cameras. **N**<br>In Naha, every place we visit needs guided photo tours. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $620 myself. **H**<br>I want my own room. **H**<br>In Naha we have to visit a park or nature spot. **H**<br>In Naha, every place we visit has to be rated at least 4.2. **H** |
| Pavel (58, 4 preferences) | In Naha, the hotel has to be rated at least 9. **N**<br>I won't go to Naha Momiji Stage in Naha. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $625 myself. **H**<br>I want my own room. **H**<br>In Naha we have to visit a historic site. **H**<br>On the flight from Naha to Shanghai, we have to leave by 20:00. **H** |

### Group M

| Traveller | Requirements |
|---|---|
| Zoe (33, 4 preferences) | In Osaka, I need a hotel with privacy-conscious check-in. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $495 myself. **H**<br>Wen and I will share a double room. **H**<br>In Osaka, I need a hotel with at least 3 stars. **H**<br>In Osaka, the hotel has to be rated at least 7. **H** |
| Wen (32, 5 preferences) | I won't go to Osaka Riverside Boat Tour in Osaka. **N**<br>In Osaka, every place we visit has to be rated at least 4. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $500 myself. **H**<br>Zoe and I will share a double room. **H**<br>On the flight from Osaka to Seoul, I can't leave before 08:00. **H**<br>I won't stay at any Roadnest Inn hotel. **H**<br>In Osaka, I need a hotel with sunrise calls. **H** |
| Priya (12, 4 preferences) | In Osaka, I need a hotel with at least 3.5 stars. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $505 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with bar. **H**<br>We must visit Osaka Minami River Cruise Experience in Osaka. **H** |
| Ben (13, 4 preferences) | In Osaka, the hotel has to be rated at least 9.4. **N**<br>In Osaka, no historic sites for me. **N**<br>I won't go to Osaka Yuraku Park in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $510 myself. **H**<br>I want my own room. **H**<br>On the flight from Osaka to Seoul, we have to leave by 21:00. **H** |

### Group N

| Traveller | Requirements |
|---|---|
| Olga (38, 4 preferences) | In Fukuoka, the hotel has to be rated at least 9. **N**<br>On the flight from Shanghai to Fukuoka, I can't leave before 15:30. **N**<br>I can't leave before 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $660 myself. **H**<br>Nico and I will share a double room. **H**<br>We need a car in Fukuoka. **H**<br>We must visit Fukuoka Skyview Observation Tower in Fukuoka. **H** |
| Nico (58, 4 preferences) | I won't go to Ocean Vista Fukuoka Marine Center in Fukuoka. **N**<br>In Fukuoka, every place we visit needs scenic spots. **N**<br>I have to be back by 13 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $665 myself. **H**<br>Olga and I will share a double room. **H**<br>I won't stay at any Halden hotel. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H** |
| Leo (13, 4 preferences) | In Fukuoka, I need a hotel with breakfast with dietary options. **N**<br>In Fukuoka, the car has to be a Convertible. **N**<br>No theme parks for me. **H**<br>I can't leave before 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $670 myself. **H**<br>Soren and I will share a double room. **H**<br>I need a window seat. **H** |
| Soren (13, 4 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>I won't go to Fukuoka Minami Waterway River Cruise in Fukuoka. **N**<br>I have to be back by 13 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $675 myself. **H**<br>Leo and I will share a double room. **H**<br>In Fukuoka, the car needs roadside emergency support. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H** |

### Group O

| Traveller | Requirements |
|---|---|
| Iris (56, 4 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>I won't go to Naha Subterranean War Museum in Naha. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $605 myself. **H**<br>Dana and I will share a double room. **H**<br>We need a car in Naha. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H** |
| Dana (58, 4 preferences) | In Naha, I need a hotel with 24-hour security. **N**<br>In Naha, the car has to be a Compact. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $610 myself. **H**<br>Iris and I will share a double room. **H**<br>We must visit Naha Shisa Cultural Center in Naha. **H**<br>On the flight from Naha to Seoul, we have to leave by 18:00. **H** |
| Rhea (17, 4 preferences) | I won't go to Naha Tropical Wildlife Sanctuary in Naha. **N**<br>I won't go to Naha Sky View Tower: Observation Deck Access in Naha. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $615 myself. **H**<br>Ivy and I will share a double room. **H**<br>In Naha, the hotel has to be rated at least 7. **H**<br>On the flight from Seoul to Naha, I can't leave before 08:00. **H** |
| Ivy (14, 4 preferences) | In Naha, the hotel has to be rated at least 9.2. **N**<br>In Naha, every place we visit has to be rated at least 4. **N**<br>No theme parks for me. **H**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $620 myself. **H**<br>Rhea and I will share a double room. **H**<br>In Naha, the car needs roadside emergency support. **H** |


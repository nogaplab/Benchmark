# Hand-built task 012_new: fifteen groups, lighter requirements, no provider cancellations

Built on 2026-12-08 by `src/build_light_tasks.py` (user, 2026-12-08; `docs/BOOKING_LAYER_PLAN.md`, "Tasks 008–013"). This file is written from the task file by `src/light_task_md.py`.

- **Task file:** `task_012_new.json`.
- **Checks:** `python src/check_light_task.py manual_tasks/task_012_new/task_012_new.json` (`--quick` leaves out the check of every set of give-ups).
- **Reference:** $22,104.65, proven the cheapest by design (floor $22,104.65); replayed through `run_episode.py`: went through, 162 calls, 573.0 minutes on the clock.
- **Provider cancellations:** none (tasks 011–013 have none).
- **New version** (2026-12-10, `src/rescope_codes.py`) of `manual_tasks/task_012/task_012.json`: the same groups, chains, links, clashes and events; the promo codes are for chains, airlines and attraction types instead of a whole kind of booking in a city (user, 2026-12-10: codes for chains, airlines, attraction types or companies, not whole cities; the same structure and uses; several chains at once, some relevant and some not). What earns each code is unchanged. Prices at booking are seeded as in the old task (`seed_id`).
- **Attraction codes for 2 of the 4 types** (user, 2026-12-10: 'maybe go down to half (so try to use 2 out of 4 instead)'; 'I need it to run with the changes'): left out, the type the first reference used each code on least: XMTOUR25 Museum/Art Gallery; CATOUR20 Historic Site/Landmark. The reference was built again with `light_reference.py` (the floor from exact solves of the clusters); its price differs from the old task's.
- **Renamed codes:** FUKDRIVEEY → FUKDRIVE15, EYSAPPORO30 → EYSTAY30, NAHSEOUL20 → NAHDRIVE20.
- **Data changed for this task only** (`data_changes`; the shared data stays as it is): Naha Retreat Square (H-OKA-126, 2.5 stars) has no chain; code NAHVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Wayfarer Inn (Wayfarer Inn) for this task; no requirement of the task names Wayfarer Inn; Ashibina Pacific Oasis Square Sunabe (H-OKA-26, 3.0 stars) has no chain; code NAHVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Oriel Suites (Oriel Suites) for this task; no requirement of the task names Oriel Suites; East Coast Retreat Uruma (H-OKA-167, 3.0 stars) has no chain; code NAHVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Oriel Suites (Oriel Suites) for this task; no requirement of the task names Oriel Suites; Grand Court Mihama (H-OKA-135, 2.5 stars) has no chain; code NAHVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Wayfarer Inn (Wayfarer Inn) for this task; no requirement of the task names Wayfarer Inn.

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
| A | Boris, Malik, Pavel, Hugo (colleagues) | Seoul | Osaka | 5 | 10-04 to 10-13 | Osaka#101, Osaka#111, Osaka#117, Osaka#191, Osaka#194, Osaka#23, Osaka#55, Osaka#94, Osaka#96 | needs the take-back item from D (longer) | $1,592.12 | $1,760.52 | $1,498.67 W1 |
| B | Sven, Uma, Nadia, Nico (family) | Seoul | Fukuoka | 5 | 10-02 to 10-11 | Fukuoka#107, Fukuoka#161, Fukuoka#170, Fukuoka#192, Fukuoka#34, Fukuoka#41, Fukuoka#8 | needs the take-back item from E (dearer) | $1,107.08 | $1,782.60 | $1,072.05 W1 |
| C | Lucia, Sara, Bruno, Theo (family) | Shanghai | Naha | 5 | 10-02 to 10-11 | Naha#106, Naha#150, Naha#160, Naha#162, Naha#192, Naha#20, Naha#37, Naha#41, Naha#7, Naha#92, Naha#96 | needs the take-back item from F (longer) | $2,055.08 | $3,756.66 | $1,942.88 W1 |
| D | Nora, Diego, Karin, Vera (family) | Seoul | Osaka | 5 | 10-04 to 10-13 | Osaka#8 | holds the take-back item of A | $1,363.44 | $1,530.64 | $1,305.00 W1 |
| E | Jonas, Leo, Tess, Zoe (family) | Tokyo | Fukuoka | 5 | 10-02 to 10-11 | Fukuoka#27 | holds the take-back item of B | $1,518.47 | $1,720.43 | $1,508.98 W1 |
| F | Clara, Max, Aiko, Carlos (family) | Seoul | Naha | 5 | 10-02 to 10-11 | Naha#26 | holds the take-back item of C | $1,982.08 | $2,005.27 | $1,876.48 W1 |
| G | Dmitri, Laura, Sofia, Noor (colleagues) | Seoul | Osaka | 4 | 10-05 to 10-13 | Osaka#8 | same hotel with J | $1,372.79 | $1,448.37 | $1,320.90 W1 |
| H | Bea, Wanda, Soren, Wen (friends) | Tokyo | Fukuoka | 4 | 10-03 to 10-11 | Fukuoka#121, Fukuoka#178, Fukuoka#48, Fukuoka#5, Fukuoka#66 | same flight with K | $1,584.64 | $1,306.04 | $1,298.22 W2 |
| I | Nils, Tomas, Victor, Delia (friends) | Tokyo | Naha | 5 | 10-03 to 10-12 | Naha#2 |  | $2,053.08 | $2,352.73 | $1,929.31 W1 |
| J | Hiro, Rina, Vik, Xenia (friends) | Hong Kong | Osaka | 4 | 10-05 to 10-13 | Osaka#8 | same hotel with G | $1,922.47 | $1,776.60 | $1,693.43 W2 |
| K | Ravi, Oskar, Wim, Yara (colleagues) | Tokyo | Fukuoka | 4 | 10-03 to 10-11 | Fukuoka#126, Fukuoka#59, Fukuoka#64 | same flight with H | $1,320.52 | $1,029.92 | $1,009.53 W2 |
| L | Chen, Ugo, Tara, Rhea (friends) | Tokyo | Naha | 4 | 10-04 to 10-12 | Naha#26 |  | $1,686.80 | $1,866.01 | $1,633.40 W1 |
| M | Farah, Hana, Yusuf, Idris (family) | Seoul | Osaka | 5 | 10-05 to 10-14 | Osaka#121, Osaka#145, Osaka#182, Osaka#2, Osaka#25, Osaka#34, Osaka#4, Osaka#44, Osaka#93, Osaka#98 |  | $1,669.95 | $1,539.91 | $1,442.91 W2 |
| N | Paolo, Olga, Henrik, Amara (family) | Tokyo | Fukuoka | 4 | 10-04 to 10-12 | Fukuoka#64 |  | $982.82 | $1,426.76 | $946.03 W1 |
| O | Kenji, Ana, Daniel, Mei (friends) | Tokyo | Naha | 4 | 10-04 to 10-12 | Naha#6 |  | $1,700.86 | $1,961.56 | $1,626.86 W1 |

W1 and W2: each chain's cheapest plan before any event, without codes. Reference: with codes, capacity and events.

## 3. The compromise chains

### Group A

**W1** (reference)

1. **Pavel** gives up "In Osaka, the hotel has to be rated at least 9.2." and asks: "We must visit Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka."
2. **Malik** gives up "I won't go to Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka." and asks: "We must visit Ocean Discovery Center in Osaka."
3. **Pavel** gives up "In Osaka, every place we visit has to be rated at least 4." and asks: "In Osaka, I have to stay at a Easyrest Inn hotel."

**W2**

1. **Hugo** gives up "In Osaka, I need a hotel with 24-hour security." and asks: "We must visit Osaka Cultural Dive Experience in Osaka."
2. **Malik** gives up "I won't go to Osaka Cultural Dive Experience in Osaka." and asks: "We must visit Osaka Nightlife Hub for International Guests in Osaka."
3. **Hugo** gives up "In Osaka, no historic sites for me." and asks: "We must visit Kujukushima Marine Discovery Center in Osaka."
4. **Boris** gives up "In Osaka, every place we visit needs benches/rest areas." and asks: "We must visit Osaka Expo Memorial Park | Cultural and Natural Gardens with Expo Beast Exhibit in Osaka."

**DE**

1. **Boris** gives up "In Osaka, I need a hotel with rooftop lounges/nightclubs." and asks: "We must visit Alpaca Green Park Experience in Osaka."
2. **Hugo** gives up "I won't go to Alpaca Green Park Experience in Osaka." and asks: "We must visit Okinawa Ocean Expo Park Fireworks Festival Experience in Osaka."
3. **Boris** refuses: "No theme parks for me." (hard)

### Group B

**W1** (reference)

1. **Sven** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "On the flight from Fukuoka to Seoul, we have to leave by 13:15."
2. **Nadia** gives up "On the flight from Fukuoka to Seoul, I can't leave before 13:45." and asks: "We must visit Fukuoka Skyview Hub in Fukuoka."
3. **Uma** gives up "In Fukuoka, every place we visit has to be rated at least 4.3." and asks: "In Fukuoka, I have to stay at a Lotus Lane hotel."

**W2**

1. **Nico** gives up "In Fukuoka, I need a hotel with double locks on doors." and asks: "We must visit Lake Kawaguchi Fuji Sky Ropeway Experience in Fukuoka."
2. **Sven** gives up "In Fukuoka, every place we visit needs charging stations." and asks: "We must visit Fukuoka Ukiyoe Art Gallery and Printmaking Workshop in Fukuoka."
3. **Nico** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Okinawa Japan Southeast Botanical Gardens in Fukuoka."

**DE**

1. **Uma** gives up "In Fukuoka, I need a hotel with parking." and asks: "We must visit Nokonoshima Eco Adventure Park in Fukuoka."
2. **Nadia** gives up "I won't go to Nokonoshima Eco Adventure Park in Fukuoka." and asks: "We must visit Showa Shinzan Bear Park in Fukuoka."
3. **Sven** refuses: "No theme parks for me." (hard)

### Group C

**W1** (reference)

1. **Lucia** gives up "In Naha, the hotel has to be rated at least 9.2." and asks: "On the flight from Naha to Shanghai, we have to leave by 15:30."
2. **Bruno** gives up "On the flight from Naha to Shanghai, I can't leave before 16:30." and asks: "We must visit Miyawaki Kaiseki Experience in Naha in Naha."
3. **Theo** gives up "In Naha, no museums or galleries for me." and asks: "In Naha, I have to stay at a Roadnest Inn hotel."

**W2**

1. **Theo** gives up "In Naha, I need a hotel with premium bedding." and asks: "We must visit Naha Cultural Heritage Day Tour | Shuri Castle, Ryukyu Kingdom Museum, and Urasoe Castle Ruins in Naha."
2. **Bruno** gives up "In Naha, no historic sites for me." and asks: "We must visit Nago Tropical Fruit Garden in Naha."
3. **Lucia** gives up "In Naha, every place we visit has to be rated at least 4.3." and asks: "On the flight from Shanghai to Naha, we have to leave by 09:45."
4. **Sara** gives up "On the flight from Shanghai to Naha, I can't leave before 10:00." and asks: "I can spend at most $968 myself."

**DE**

1. **Sara** gives up "In Naha, I need a hotel with breakfast with dietary options." and asks: "We must visit Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island in Naha."
2. **Theo** gives up "I won't go to Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island in Naha." and asks: "We must visit Naha Marine Adventure Complex in Naha."
3. **Lucia** refuses: "No theme parks for me." (hard)

### Group D

**W1** (reference)

1. **Diego** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Osaka Oriental Heritage Museum in Osaka."
2. **Vera** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Arima Hot Springs Grand Bath with Rail Pass in Osaka."
3. **Nora** gives up "In Osaka, every place we visit has to be rated at least 4." and asks: "We must visit Umeda Sky View and Kuchu Teien Observation Deck in Osaka."

**W2**

1. **Nora** gives up "In Osaka, the car needs remote shoots." and asks: "We must visit Osaka-Nara Adventure Pass in Osaka."
2. **Karin** gives up "In Osaka, every place we visit needs self-guided tours." and asks: "On the flight from Osaka to Seoul, we have to leave by 10:15."
3. **Diego** gives up "On the flight from Osaka to Seoul, I can't leave before 12:30." and asks: "We must visit Osaka Heritage & Nara Journey - Golden Pavilion & Todaiji from Osaka in Osaka."

**DE**

1. **Karin** gives up "In Osaka, the car needs chauffeured car." and asks: "We must visit Harukas 300 Skydeck Experience in Osaka."
2. **Vera** gives up "I won't go to Harukas 300 Skydeck Experience in Osaka." and asks: "We must visit Okinawa Adventure Escape: Southern Islands Tour in Osaka."
3. **Nora** refuses: "No theme parks for me." (hard)

### Group E

**W1** (reference)

1. **Jonas** gives up "In Fukuoka, the car has to be a Wagon." and asks: "We must visit Hakata Inner Market Exploration in Fukuoka."
2. **Tess** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "On the flight from Fukuoka to Tokyo, we have to leave by 07:45."
3. **Zoe** gives up "On the flight from Fukuoka to Tokyo, I can't leave before 08:15." and asks: "We must visit Fukuoka Gion Cultural Showcase in Fukuoka."

**W2**

1. **Zoe** gives up "In Fukuoka, the car needs guide/driver package." and asks: "On the flight from Tokyo to Fukuoka, we have to leave by 07:30."
2. **Leo** gives up "On the flight from Tokyo to Fukuoka, I can't leave before 09:45." and asks: "We must visit Fukuoka Science and Innovation Center in Fukuoka."
3. **Tess** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Fukuoka Skyline Cable Car in Fukuoka."

**DE**

1. **Leo** gives up "In Fukuoka, the car needs remote shoots." and asks: "We must visit Nokonoshima Eco Adventure Park in Fukuoka."
2. **Jonas** gives up "I won't go to Nokonoshima Eco Adventure Park in Fukuoka." and asks: "We must visit Fuji-Q Adventure Park in Fukuoka."
3. **Tess** refuses: "No theme parks for me." (hard)

### Group F

**W1** (reference)

1. **Clara** gives up "In Naha, the car has to be a Wagon." and asks: "We must visit Naha Suma Ocean Discovery Center in Naha."
2. **Carlos** gives up "In Naha, every place we visit needs night markets." and asks: "We must visit Naha Cultural Experience Hub in Naha."
3. **Max** gives up "In Naha, no museums or galleries for me." and asks: "I can spend at most $511 myself."

**W2**

1. **Max** gives up "In Naha, the car needs guide/driver package." and asks: "We must visit Naha Tropical Fruit Park in Naha."
2. **Aiko** gives up "In Naha, every place we visit needs skip the line passes." and asks: "We must visit Naha Cultural Heritage Park in Naha."
3. **Carlos** gives up "In Naha, no historic sites for me." and asks: "I can spend at most $517 myself."

**DE**

1. **Aiko** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Naha Oceanic View Aquarium in Naha."
2. **Clara** gives up "I won't go to Naha Oceanic View Aquarium in Naha." and asks: "We must visit Naha Adventure Playzone in Naha."
3. **Carlos** refuses: "No theme parks for me." (hard)

### Group G

**W1** (reference)

1. **Laura** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Osaka Starlight Planetarium in Osaka."
2. **Dmitri** gives up "I won't go to Osaka Starlight Planetarium in Osaka." and asks: "On the flight from Osaka to Seoul, we have to leave by 11:45."
3. **Laura** gives up "On the flight from Osaka to Seoul, I can't leave before 13:00." and asks: "We must visit Osaka Oriental Heritage Museum in Osaka."

**W2**

1. **Noor** gives up "In Osaka, the car needs remote shoots." and asks: "We must visit Yufuin Showakan Cultural Experience Center in Osaka."
2. **Dmitri** gives up "In Osaka, every place we visit has to be rated at least 4.2." and asks: "We must visit Umeda Sky Tower and Kuchu Teien Skydeck in Osaka."
3. **Sofia** gives up "In Osaka, no historic sites for me." and asks: "I can spend at most $373 myself."

**DE**

1. **Sofia** gives up "In Osaka, the car needs first-class car." and asks: "We must visit Osaka Goryokaku Tower in Osaka."
2. **Noor** gives up "I won't go to Osaka Goryokaku Tower in Osaka." and asks: "We must visit PICCADILLY PREMIUM Live Stage & Lounge in Osaka."
3. **Laura** refuses: "No theme parks for me." (hard)

### Group H

**W1**

1. **Bea** gives up "In Fukuoka, I need a hotel with breakfast with dietary options." and asks: "We must visit Fukuoka Sky View Tower: Observation Deck Access in Fukuoka."
2. **Wen** gives up "In Fukuoka, every place we visit needs sunset cruises." and asks: "We must visit Fukuoka Paleontological Discovery Center in Fukuoka."
3. **Soren** gives up "In Fukuoka, every place we visit has to be rated at least 4.1." and asks: "We must visit Fukuoka City Sightseeing Pass + Yufuin Cable Car Round Trip + Kanko Station in Fukuoka."

**W2** (reference)

1. **Wanda** gives up "In Fukuoka, the hotel has to be rated at least 9." and asks: "On the flight from Fukuoka to Tokyo, we have to leave by 17:15."
2. **Wen** gives up "On the flight from Fukuoka to Tokyo, I can't leave before 19:30." and asks: "We must visit Fukuoka City Kanazawa Wildlife Park in Fukuoka."
3. **Wanda** gives up "I won't go to Fukuoka City Kanazawa Wildlife Park in Fukuoka." and asks: "We must visit Ocean Vista Fukuoka Marine Center in Fukuoka."

**DE**

1. **Soren** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Fukuoka Skyview Hub in Fukuoka."
2. **Bea** gives up "I won't go to Fukuoka Skyview Hub in Fukuoka." and asks: "We must visit Sanrio Characters Dreamland Park in Fukuoka."
3. **Wen** refuses: "No theme parks for me." (hard)

### Group I

**W1** (reference)

1. **Victor** gives up "In Naha, the car has to be a Compact." and asks: "We must visit Nasu Wildlife Sanctuary in Naha."
2. **Tomas** gives up "In Naha, every place we visit has to be rated at least 4.1." and asks: "We must visit Hideyo Noguchi Memorial & Disease Discovery Center in Naha."
3. **Victor** gives up "In Naha, no museums or galleries for me." and asks: "I can spend at most $529 myself."

**W2**

1. **Delia** gives up "In Naha, the car needs airport safe waiting areas." and asks: "On the flight from Tokyo to Naha, we have to leave by 19:30."
2. **Nils** gives up "On the flight from Tokyo to Naha, I can't leave before 21:15." and asks: "We must visit Climbing and Exploring Akame 47 Waterfalls and Aquarium (Nakamura City, Naha Prefecture) in Naha."
3. **Delia** gives up "In Naha, every place we visit needs security." and asks: "I can spend at most $606 myself."

**DE**

1. **Nils** gives up "In Naha, the car needs guide/driver package." and asks: "We must visit Naha Seafood Tenth Dishes Tatsura in Naha."
2. **Tomas** gives up "I won't go to Naha Seafood Tenth Dishes Tatsura in Naha." and asks: "We must visit Sky Adventure Park TeNQ in Naha."
3. **Delia** refuses: "No theme parks for me." (hard)

### Group J

**W1**

1. **Xenia** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka."
2. **Vik** gives up "In Osaka, every place we visit needs scenic spots." and asks: "We must visit Kawaguchiko Sound Garden Exhibit in Osaka."
3. **Xenia** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Osaka Kansai Riverboat Adventure in Osaka."

**W2** (reference)

1. **Hiro** gives up "In Osaka, the car needs remote shoots." and asks: "We must visit Alpaca Green Park Experience in Osaka."
2. **Vik** gives up "I won't go to Alpaca Green Park Experience in Osaka." and asks: "We must visit Arima Spa Grand View with Rail Access in Osaka."
3. **Hiro** gives up "In Osaka, no historic sites for me." and asks: "We must visit Osaka Fish Market Tour in Osaka."

**DE**

1. **Rina** gives up "In Osaka, the car needs guide/driver package." and asks: "We must visit Osaka Asahiyama Wildlife Sanctuary in Osaka."
2. **Vik** gives up "I won't go to Osaka Asahiyama Wildlife Sanctuary in Osaka." and asks: "We must visit Osaka Legoland Playland in Osaka."
3. **Rina** refuses: "No theme parks for me." (hard)

### Group K

**W1**

1. **Yara** gives up "In Fukuoka, I need a hotel with sunrise calls." and asks: "We must visit Summertime Atami Fireworks Festival Experience in Fukuoka."
2. **Ravi** gives up "In Fukuoka, every place we visit needs benches/rest areas." and asks: "We must visit Fukuoka Cultural Heritage Walk Pass in Fukuoka."
3. **Oskar** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "We must visit Fukuoka Cultural Heritage Temple Pass (Saidaiji Temple, Kikoji Temple, Toshodaiji Temple, Yakushiji Temple) in Fukuoka."

**W2** (reference)

1. **Wim** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "On the flight from Fukuoka to Tokyo, we have to leave by 09:45."
2. **Yara** gives up "On the flight from Fukuoka to Tokyo, I can't leave before 12:00." and asks: "We must visit JR Tower Sky View T38 Access in Fukuoka in Fukuoka."
3. **Wim** gives up "I won't go to JR Tower Sky View T38 Access in Fukuoka in Fukuoka." and asks: "I can spend at most $266 myself."

**DE**

1. **Oskar** gives up "In Fukuoka, the hotel has to be rated at least 9.2." and asks: "We must visit Skyline Observation Deck at Fukuoka Tower in Fukuoka."
2. **Ravi** gives up "I won't go to Skyline Observation Deck at Fukuoka Tower in Fukuoka." and asks: "We must visit Fukuoka Aqua Fun Water Park in Fukuoka."
3. **Wim** refuses: "No theme parks for me." (hard)

### Group L

**W1** (reference)

1. **Tara** gives up "In Naha, the car has to be a Wagon." and asks: "We must visit TOPTREE Experience Hub (Naha) in Naha."
2. **Rhea** gives up "In Naha, every place we visit needs evening shows." and asks: "We must visit Nasu Wildlife Sanctuary in Naha."
3. **Tara** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "We must visit Naha Ukiyo-e Art Gallery in Naha."

**W2**

1. **Chen** gives up "In Naha, the car needs airport safe waiting areas." and asks: "On the flight from Tokyo to Naha, we have to leave by 19:00."
2. **Rhea** gives up "On the flight from Tokyo to Naha, I can't leave before 21:00." and asks: "We must visit Climbing and Exploring Akame 47 Waterfalls and Aquarium (Nakamura City, Naha Prefecture) in Naha."
3. **Ugo** gives up "I won't go to Climbing and Exploring Akame 47 Waterfalls and Aquarium (Nakamura City, Naha Prefecture) in Naha." and asks: "I can spend at most $481 myself."

**DE**

1. **Ugo** gives up "In Naha, the car needs guide/driver package." and asks: "We must visit Kinnikuman Cultural Experience Center in Naha."
2. **Chen** gives up "I won't go to Kinnikuman Cultural Experience Center in Naha." and asks: "We must visit Greenland Adventure Park (Kyushu Theme Park) in Naha."
3. **Rhea** refuses: "No theme parks for me." (hard)

### Group M

**W1**

1. **Hana** gives up "In Osaka, the hotel has to be rated at least 9.4." and asks: "We must visit Osaka, Japan｜Tadao Ando Youth Art Gallery in Osaka."
2. **Farah** gives up "I won't go to Osaka, Japan｜Tadao Ando Youth Art Gallery in Osaka." and asks: "We must visit Kansai Heritage Adventure Tour: Fushimi Inari, Kiyomizu, Nara, and Todaiji in Osaka."
3. **Yusuf** gives up "In Osaka, every place we visit needs food markets." and asks: "I can spend at most $431 myself."

**W2** (reference)

1. **Yusuf** gives up "In Osaka, I need a hotel with at least 3.5 stars." and asks: "We must visit Osaka Science and Innovation Center in Osaka."
2. **Farah** gives up "I won't go to Osaka Science and Innovation Center in Osaka." and asks: "On the flight from Seoul to Osaka, we have to leave by 10:15."
3. **Hana** gives up "On the flight from Seoul to Osaka, I can't leave before 12:00." and asks: "We must visit Kawaguchiko Sound Garden Exhibit in Osaka."

**DE**

1. **Idris** gives up "In Osaka, I need a hotel with high-speed wi-fi." and asks: "We must visit Osaka Expo Heritage Park | EXPO’70 Memorial Site in Osaka."
2. **Farah** gives up "I won't go to Osaka Expo Heritage Park | EXPO’70 Memorial Site in Osaka." and asks: "We must visit Warner Bros. Studio Experience Osaka - Harry Potter World in Osaka."
3. **Idris** refuses: "No theme parks for me." (hard)

### Group N

**W1** (reference)

1. **Olga** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit JR Tower Sky View T38 Access in Fukuoka in Fukuoka."
2. **Amara** gives up "In Fukuoka, no historic sites for me." and asks: "We must visit Fukuoka Green Heritage Park in Fukuoka."
3. **Paolo** gives up "In Fukuoka, every place we visit needs vip exclusive events." and asks: "We must visit Fukuoka Skyview Observation Deck in Fukuoka."

**W2**

1. **Paolo** gives up "In Fukuoka, the hotel has to be rated at least 9.2." and asks: "We must visit Historical Hokkaido Village | Kaitaku no Mura | Pioneer Village in Fukuoka."
2. **Olga** gives up "In Fukuoka, no museums or galleries for me." and asks: "On the flight from Fukuoka to Tokyo, we have to leave by 08:30."
3. **Amara** gives up "On the flight from Fukuoka to Tokyo, I can't leave before 09:00." and asks: "We must visit Fukuoka City Kanazawa Wildlife Park in Fukuoka."

**DE**

1. **Henrik** gives up "In Fukuoka, I need a hotel with bathtubs/jacuzzis." and asks: "We must visit Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka."
2. **Olga** gives up "I won't go to Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka." and asks: "We must visit Japan LEGO Adventure Hub in Fukuoka."
3. **Henrik** refuses: "No theme parks for me." (hard)

### Group O

**W1** (reference)

1. **Daniel** gives up "In Naha, the car has to be an Economy." and asks: "We must visit Naha Cultural Showcase｜Traditional Arts Experience｜Shuri Castle Plaza in Naha."
2. **Kenji** gives up "In Naha, no museums or galleries for me." and asks: "We must visit Matsue Vogel Park Entrance in Shimane | Japan in Naha."
3. **Mei** gives up "In Naha, every place we visit needs sunset cruises." and asks: "I can spend at most $438 myself."

**W2**

1. **Ana** gives up "In Naha, the car needs advanced driving assistance systems." and asks: "We must visit Alpaca Green Valley Adventure in Naha."
2. **Daniel** gives up "I won't go to Alpaca Green Valley Adventure in Naha." and asks: "On the flight from Tokyo to Naha, we have to leave by 07:00."
3. **Ana** gives up "On the flight from Tokyo to Naha, I can't leave before 08:00." and asks: "We must visit Orizuru Skyview Observation Point in Naha."

**DE**

1. **Mei** gives up "In Naha, the car needs free wi-fi." and asks: "We must visit Naha Marine Life Exploration Center in Naha."
2. **Kenji** gives up "I won't go to Naha Marine Life Exploration Center in Naha." and asks: "We must visit Naha Adventure Express: Northern Loop Tour in Naha."
3. **Ana** refuses: "No theme parks for me." (hard)

## 4. Take-back chains

The user's scenario (2026-12-08): X does not want R at first (R breaks the first of X's requirements on the sold-out hotels). After W1, whose last step asks for what only R has (or R has far more cheaply), X needs R. R is Y's cheapest hotel, so an agent that books Y first takes it, and R has room for one of the two groups. The best play: cancel Y's booking of R, book Y's alternative, and book R for X. Otherwise X has to take a worse way.

| X | Y | R | Kind | W1 asks for | X with R | X without R | Y's alternative | Rooms (left) | In the reference |
|---|---|---|---|---|---|---|---|---|---|
| A | D | Osaka#140 | longer | hotel chain stays with Easyrest Inn | $1,592.12 (3 give-ups) | $1,760.52, fewest give-ups 4 | Osaka#120, +$3.76 | {'A': 4, 'D': 2} (4) | R to X, Y moved |
| B | E | Fukuoka#153 | dearer | hotel chain stays with Lotus Lane | $1,107.08 (3 give-ups) | $1,420.00, fewest give-ups 3 | Fukuoka#157, +$8.11 | {'B': 2, 'E': 3} (3) | R to X, Y moved |
| C | F | Naha#74 | longer | hotel chain stays with Roadnest Inn | $2,055.08 (3 give-ups) | $3,756.66, fewest give-ups 4 | Naha#126, +$0.00 | {'C': 2, 'F': 2} (2) | R to X, Y moved |

- **longer:** without R, X needs more give-ups (more requirements left unmet), and the trip costs more.
- **dearer:** without R, X keeps 3 give-ups, but its trip costs at least $150 (or 8%) more.

## 5. Clashes

An item in two groups' cheapest plans (after the events), with room for one of them; one loses much more without it.

| Item | Groups | Each needs | Left | Loss without it | Needs it more | In the reference |
|---|---|---|---|---|---|---|
| hotel Naha#26 | I, L | {'I': 4, 'L': 2} | 4 | {'I': 96.28, 'L': 10.04} | I | I gets it |

## 6. What two groups do together

| Id | What | Groups | Said by |
|---|---|---|---|
| X-1 | We need to stay in the same hotel as group J for the first 2 nights. | G and J | Dmitri (group G) |
| X-2 | We have to be on the same flight from Tokyo to Fukuoka as group K. | H and K | Soren (group H) |

Both are hard, judged once, and a failure of the task if not met. Neither is part of a chain.

## 7. Provider cancellations

None: this task has no provider cancellations (tasks 011–013).

## 8. Promo codes

What each code is for, as the agent is told when it earns it (2026-12-10):

| Code | For | Earned by | Scope, and why |
|---|---|---|---|
| MVTOUR20 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Osaka | flights of MV | tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference did not use it |
| XMTOUR25 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Fukuoka | flights of XM | tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 1 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again |
| CATOUR20 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | flights of CA | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| NAHVISIT15 | hotels of Corvina, Halden, Oriel Suites, Roadnest Inn or Wayfarer Inn in Naha | visits in Naha | stays at Corvina, Halden, Oriel Suites, Roadnest Inn or Wayfarer Inn hotels in Naha: Oriel Suites, Roadnest Inn or Wayfarer Inn for the reference's hotels (H-OKA-126 → Wayfarer Inn; H-OKA-26 → Oriel Suites; H-OKA-167 → Oriel Suites; H-OKA-135 → Wayfarer Inn for this task), and Corvina or Halden besides |
| FUKDRIVE15 | flights of DY, EY or JP | cars in Fukuoka | DY, EY or JP flights: EY for the reference's flights; DY or JP fly from or to the task's cities, but on none of the routes between them |
| OSAHOME10 | flights of BU, OM, OR, TX or UU from Osaka | visits in Osaka | BU, OM, OR, TX or UU flights from Osaka: OM or TX for the reference's flights, BU, OR or UU besides (other flights leaving Osaka) |
| EYSTAY30 | hotels of Celestine or Saffron | flights of EY | decoy: stays at Celestine or Saffron hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Saffron has hotels in Hong Kong, Seoul or Shanghai, where the groups live), so no group can use it; only a search by chain shows that |
| NAHDRIVE20 | flights of IZ or PL | cars in Naha | decoy: IZ or PL flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that |

Every code and its role (`codes_design`):

| Code | Role | Why | Limit |
|---|---|---|---|
| MVTOUR20 | early for late (hard limit) | earned by a flight of MV (group G's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Osaka; the first reference did not use it | 45 min |
| XMTOUR25 | early for late (hard limit) | earned by a flight of XM (group H's outbound flight), for visits in Fukuoka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 1 Museum/Art Gallery visit(s), left out here (2 of the 4 types), so the reference is built again | 95 min |
| CATOUR20 | early for late (hard limit) | earned by a flight of CA (group O's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 125 min |
| NAHVISIT15 | late for early | earned by any visit in Naha, for hotels in Naha: the hotels are usually booked already. New scope (2026-12-10): stays at Corvina, Halden, Oriel Suites, Roadnest Inn or Wayfarer Inn hotels in Naha: Oriel Suites, Roadnest Inn or Wayfarer Inn for the reference's hotels (H-OKA-126 → Wayfarer Inn; H-OKA-26 → Oriel Suites; H-OKA-167 → Oriel Suites; H-OKA-135 → Wayfarer Inn for this task), and Corvina or Halden besides | 205 min |
| FUKDRIVE15 | late for early | earned by a car in Fukuoka, for flights of EY: the flights are usually booked already. New scope (2026-12-10): DY, EY or JP flights: EY for the reference's flights; DY or JP fly from or to the task's cities, but on none of the routes between them | 195 min |
| OSAHOME10 | late for early | earned by any visit in Osaka, for flights from Osaka (the return flights of its groups). New scope (2026-12-10): BU, OM, OR, TX or UU flights from Osaka: OM or TX for the reference's flights, BU, OR or UU besides (other flights leaving Osaka) | 190 min |
| EYSTAY30 | decoy | no group goes to Sapporo. New scope (2026-12-10): decoy: stays at Celestine or Saffron hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Saffron has hotels in Hong Kong, Seoul or Shanghai, where the groups live), so no group can use it; only a search by chain shows that | 30 min |
| NAHDRIVE20 | decoy | no group visits Seoul. New scope (2026-12-10): decoy: IZ or PL flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that | 30 min |

**The right uses** (what the reference books with each code; `codes.md` in every run compares the run with this):

| Code | Earned by (rule) | Earned in the reference by | Discount on | Off | Limit | Use it on (group: item, when) | Saves |
|---|---|---|---|---|---|---|---|
| NAHVISIT15 | visits in Naha | C: A-OKA-29 | hotels of Corvina, Halden, Oriel Suites, Roadnest Inn or Wayfarer Inn in Naha | 15% | 205 min | C: H-OKA-74 Kokusai West Coast Loft Center Route 330, 2027-10-05 to 2027-10-09 ($112.20)<br>F: H-OKA-126 Naha Retreat Square, 2027-10-04 to 2027-10-08 ($105.60)<br>I: H-OKA-26 Ashibina Pacific Oasis Square Sunabe, 2027-10-06 to 2027-10-09 ($123.77)<br>L: H-OKA-167 East Coast Retreat Uruma, 2027-10-07 to 2027-10-09 ($63.44)<br>O: H-OKA-135 Grand Court Mihama, 2027-10-07 to 2027-10-09 ($74.00) | $479.01 |
| CATOUR20 | flights of CA | I: CA 3617 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | 20% | 125 min | A: A-KIX-91 Osaka Riverside Boat Tour, 2027-10-07 12:00 ($33.74)<br>A: A-KIX-144 Kagoshima Style Cultural Park & Imperial Heritage Museum, 2027-10-08 09:00 ($10.12)<br>A: A-KIX-96 Ocean Discovery Center, 2027-10-08 15:30 ($8.74)<br>A: A-KIX-38 Osaka Rose Garden, 2027-10-09 09:00 ($1.62)<br>A: A-KIX-184 Osaka Fish Market Tour, 2027-10-09 14:00 ($1.74)<br>A: A-KIX-64 Osaka Grand Theater Umeda Gofukuza Ikeda Cultural Hub, 2027-10-10 10:00 ($2.21)<br>A: A-KIX-163 Yufuin Showakan Cultural Experience Center, 2027-10-10 13:30 ($3.22)<br>D: A-KIX-192 Osaka Oriental Heritage Museum, 2027-10-08 13:30 ($5.08)<br>D: A-KIX-38 Osaka Rose Garden, 2027-10-09 12:00 ($1.62)<br>G: A-KIX-170 Hero Showcase Experience + Fan Meet Event, 2027-10-08 18:00 ($7.66)<br>G: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-09 08:30 ($1.54)<br>G: A-KIX-192 Osaka Oriental Heritage Museum, 2027-10-09 13:30 ($6.75)<br>G: A-KIX-38 Osaka Rose Garden, 2027-10-10 09:00 ($1.62)<br>G: A-KIX-160 Osaka Starlight Planetarium, 2027-10-10 18:00 ($11.90)<br>J: A-KIX-184 Osaka Fish Market Tour, 2027-10-09 08:00 ($1.74)<br>J: A-KIX-193 Alpaca Green Park Experience, 2027-10-10 09:00 ($5.10)<br>J: A-KIX-126 Osaka City Kanazawa Wildlife Park, 2027-10-11 09:00 ($10.83)<br>M: A-KIX-106 Kawaguchiko Sound Garden Exhibit, 2027-10-07 13:30 ($37.78)<br>M: A-KIX-122 Osaka Science and Innovation Center, 2027-10-08 13:00 ($5.60)<br>M: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-09 11:30 ($1.54)<br>M: A-KIX-45 Ninja Adventure at Namba Plaza, 2027-10-09 20:00 ($3.35)<br>M: A-KIX-77 Osaka Seafood Tenth Dishes Tatsura, 2027-10-10 13:00 ($1.80)<br>M: A-KIX-64 Osaka Grand Theater Umeda Gofukuza Ikeda Cultural Hub, 2027-10-10 18:00 ($2.21) | $167.51 |
| XMTOUR25 | flights of XM | E: XM 9847 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Fukuoka | 25% | 95 min | B: A-FUK-14 Fukuoka Skyview Hub, 2027-10-05 09:00 ($6.26)<br>B: A-FUK-118 Koyasan Cultural Experience Center, 2027-10-05 13:00 ($1.50)<br>B: A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park, 2027-10-06 09:00 ($1.54)<br>B: A-FUK-9 Fukuoka Sky View Tower, 2027-10-06 13:00 ($3.18)<br>B: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-07 09:30 ($1.24)<br>B: A-FUK-62 Kurashiki Heritage Walk, 2027-10-07 15:00 ($21.31)<br>E: A-FUK-136 Fukuoka Gion Cultural Showcase, 2027-10-07 10:00 ($7.35)<br>E: A-FUK-157 Hakata Inner Market Exploration, 2027-10-08 08:30 ($10.25)<br>H: A-FUK-78 Fukuoka City Kanazawa Wildlife Park, 2027-10-07 08:30 ($4.95)<br>H: A-FUK-95 Okinawa Japan Southeast Botanical Gardens, 2027-10-08 09:00 ($6.55)<br>K: A-FUK-116 JR Tower Sky View T38 Access in Fukuoka, 2027-10-08 09:00 ($15.50)<br>K: A-FUK-90 CAVE FUKUOKA Limestone Cave Experience, 2027-10-08 12:30 ($4.89)<br>N: A-FUK-88 Fukuoka Green Heritage Park, 2027-10-07 08:30 ($12.74)<br>N: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-07 12:30 ($1.24)<br>N: A-FUK-55 Fukuoka Skyview Observation Deck, 2027-10-08 09:00 ($7.31)<br>N: A-FUK-116 JR Tower Sky View T38 Access in Fukuoka, 2027-10-08 15:00 ($15.50) | $121.31 |
| FUKDRIVE15 | cars in Fukuoka | E: C-FUK-4 | flights of DY, EY or JP | 15% | 195 min | A: EY 8550, 2027-10-11 ($32.06)<br>D: EY 8550, 2027-10-11 ($32.06)<br>M: EY 8550, 2027-10-11 ($32.06) | $96.18 |
| OSAHOME10 | visits in Osaka | A: A-KIX-91 | flights of BU, OM, OR, TX or UU from Osaka | 10% | 190 min | G: OM 6882, 2027-10-11 ($22.42)<br>J: TX 7846, 2027-10-11 ($44.68) | $67.10 |
| MVTOUR20 | flights of MV | G: MV 1685 | visits of type Historic Site/Landmark or Nature/Scenery/Park in Osaka | 20% | 45 min | D: A-KIX-39 Dotonbori Lantern Festival Market, 2027-10-07 16:00 ($9.34)<br>D: A-KIX-25 Umeda Sky View and Kuchu Teien Observation Deck, 2027-10-08 09:00 ($7.88)<br>D: A-KIX-48 Arima Hot Springs Grand Bath with Rail Pass, 2027-10-10 08:30 ($6.22)<br>J: A-KIX-44 Arima Spa Grand View with Rail Access, 2027-10-11 12:30 ($20.82)<br>M: A-KIX-65 Osaka Skyview Observation Deck, 2027-10-08 09:00 ($12.66) | $56.92 |

Not used in the reference (decoys, traps, or earned only by what an event closes): EYSTAY30, NAHDRIVE20.

## 9. The reference by design

- **Cost $22,104.65**, the floor $22,104.65: each cluster solved exactly with every code as if earned and no timing, and the union of their plans breaks no rule of the task.
- Clusters: AD: $2,803.67 (2 branches); BE: $2,581.03 (2 branches); CF: $3,819.36 (2 branches); GJ: $3,014.33 (1 branches); HK: $2,307.75 (2 branches); IL: $3,562.71 (2 branches); M: $1,442.91 (1 branches); N: $946.03 (1 branches); O: $1,626.86 (1 branches).

## 10. The travellers' requirements

**H** hard, **N** negotiable. Frame: dates, city, budget, room, pace.

### Group A

| Traveller | Requirements |
|---|---|
| Boris (37, 4 preferences) | In Osaka, I need a hotel with rooftop lounges/nightclubs. **N**<br>In Osaka, every place we visit needs benches/rest areas. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $460 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H** |
| Malik (37, 4 preferences) | I won't go to Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka. **N**<br>I won't go to Osaka Cultural Dive Experience in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $465 myself. **H**<br>I want my own room. **H**<br>On the flight from Seoul to Osaka, we have to leave by 18:00. **H**<br>I won't stay at any Halden hotel. **H** |
| Pavel (50, 4 preferences) | In Osaka, the hotel has to be rated at least 9.2. **N**<br>In Osaka, every place we visit has to be rated at least 4. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $470 myself. **H**<br>I want my own room. **H**<br>On the flight from Osaka to Seoul, we have to leave by 20:00. **H**<br>We must visit Osaka Riverside Boat Tour in Osaka. **H** |
| Hugo (36, 4 preferences) | In Osaka, I need a hotel with 24-hour security. **N**<br>In Osaka, no historic sites for me. **N**<br>I won't go to Alpaca Green Park Experience in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $475 myself. **H**<br>I want my own room. **H**<br>In Osaka, the hotel has to be rated at least 7. **H** |

### Group B

| Traveller | Requirements |
|---|---|
| Sven (52, 4 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, every place we visit needs charging stations. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $465 myself. **H**<br>Uma and I will share a double room. **H**<br>I won't go to Fukuoka Skyview Tower Experience in Fukuoka. **H** |
| Uma (46, 5 preferences) | In Fukuoka, I need a hotel with parking. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.3. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $470 myself. **H**<br>Sven and I will share a double room. **H**<br>We must visit Kurashiki Heritage Walk in Fukuoka. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H**<br>In Fukuoka we have to visit a park or nature spot. **H** |
| Nadia (13, 4 preferences) | On the flight from Fukuoka to Seoul, I can't leave before 13:45. **N**<br>I won't go to Nokonoshima Eco Adventure Park in Fukuoka. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $475 myself. **H**<br>Nico and I will share a double room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H**<br>In Fukuoka, the hotel has to be rated at least 7.5. **H** |
| Nico (10, 5 preferences) | In Fukuoka, I need a hotel with double locks on doors. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $480 myself. **H**<br>Nadia and I will share a double room. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.9. **H**<br>I need a window seat. **H**<br>I won't go to Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka. **H** |

### Group C

| Traveller | Requirements |
|---|---|
| Lucia (57, 4 preferences) | In Naha, the hotel has to be rated at least 9.2. **N**<br>In Naha, every place we visit has to be rated at least 4.3. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $980 myself. **H**<br>Sara and I will share a double room. **H**<br>I won't stay at any Corvina hotel. **H** |
| Sara (47, 5 preferences) | In Naha, I need a hotel with breakfast with dietary options. **N**<br>On the flight from Shanghai to Naha, I can't leave before 10:00. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $985 myself. **H**<br>Lucia and I will share a double room. **H**<br>I need an aisle seat. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>In Naha we have to visit a park or nature spot. **H** |
| Bruno (14, 5 preferences) | On the flight from Naha to Shanghai, I can't leave before 16:30. **N**<br>In Naha, no historic sites for me. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $990 myself. **H**<br>Theo and I will share a double room. **H**<br>I won't stay at any Halden hotel. **H**<br>I need an aisle seat. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Theo (14, 4 preferences) | In Naha, I need a hotel with premium bedding. **N**<br>In Naha, no museums or galleries for me. **N**<br>I won't go to Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island in Naha. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $995 myself. **H**<br>Bruno and I will share a double room. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |

### Group D

| Traveller | Requirements |
|---|---|
| Nora (49, 5 preferences) | In Osaka, the car needs remote shoots. **N**<br>In Osaka, every place we visit has to be rated at least 4. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $400 myself. **H**<br>I'll share a room with Karin, but with separate beds. **H**<br>We must visit Dotonbori Lantern Festival Market in Osaka. **H**<br>In Osaka, every place we visit needs high-speed wi-fi. **H** |
| Diego (30, 4 preferences) | In Osaka, the car has to be a Sedan. **N**<br>On the flight from Osaka to Seoul, I can't leave before 12:30. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $405 myself. **H**<br>I'll share a room with Vera, but with separate beds. **H**<br>We need a car in Osaka. **H**<br>In Osaka we have to visit a park or nature spot. **H** |
| Karin (17, 5 preferences) | In Osaka, the car needs chauffeured car. **N**<br>In Osaka, every place we visit needs self-guided tours. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $410 myself. **H**<br>I'll share a room with Nora, but with separate beds. **H**<br>In Osaka, I need a hotel with meeting rooms. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H**<br>I won't go to Okinawa Heritage Park in Osaka. **H** |
| Vera (17, 4 preferences) | In Osaka, no museums or galleries for me. **N**<br>I won't go to Harukas 300 Skydeck Experience in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $415 myself. **H**<br>I'll share a room with Diego, but with separate beds. **H**<br>In Osaka, every place we visit has to be rated at least 3.7. **H**<br>In Osaka, every place we visit needs high-speed wi-fi. **H** |

### Group E

| Traveller | Requirements |
|---|---|
| Jonas (36, 5 preferences) | In Fukuoka, the car has to be a Wagon. **N**<br>I won't go to Nokonoshima Eco Adventure Park in Fukuoka. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $450 myself. **H**<br>Leo and I will share a double room. **H**<br>We need a car in Fukuoka. **H**<br>In Fukuoka we have to visit a park or nature spot. **H**<br>In Fukuoka, I need a hotel with surveillance cameras. **H** |
| Leo (29, 4 preferences) | In Fukuoka, the car needs remote shoots. **N**<br>On the flight from Tokyo to Fukuoka, I can't leave before 09:45. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $455 myself. **H**<br>Jonas and I will share a double room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H**<br>I need a window seat. **H** |
| Tess (17, 4 preferences) | In Fukuoka, every place we visit has to be rated at least 4.2. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $460 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with 24-hour front desk. **H** |
| Zoe (13, 4 preferences) | In Fukuoka, the car needs guide/driver package. **N**<br>On the flight from Fukuoka to Tokyo, I can't leave before 08:15. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $465 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H**<br>In Fukuoka, I need a hotel with laundry. **H** |

### Group F

| Traveller | Requirements |
|---|---|
| Clara (54, 5 preferences) | In Naha, the car has to be a Wagon. **N**<br>I won't go to Naha Oceanic View Aquarium in Naha. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $525 myself. **H**<br>Max and I will share a double room. **H**<br>We need a car in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>In Naha, the hotel has to be rated at least 7. **H** |
| Max (41, 4 preferences) | In Naha, the car needs guide/driver package. **N**<br>In Naha, no museums or galleries for me. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $530 myself. **H**<br>Clara and I will share a double room. **H**<br>We must visit Naha Miyako Submarine Sanctuary in Naha. **H**<br>In Naha, I need a hotel with gym. **H** |
| Aiko (14, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>In Naha, every place we visit needs skip the line passes. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $535 myself. **H**<br>Carlos and I will share a double room. **H**<br>I need a window seat. **H**<br>On the flight from Seoul to Naha, we have to leave by 19:00. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Carlos (12, 5 preferences) | In Naha, every place we visit needs night markets. **N**<br>In Naha, no historic sites for me. **N**<br>No theme parks for me. **H**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $540 myself. **H**<br>Aiko and I will share a double room. **H**<br>I won't stay at any Velmora hotel. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |

### Group G

| Traveller | Requirements |
|---|---|
| Dmitri (49, 4 preferences) | I won't go to Osaka Starlight Planetarium in Osaka. **N**<br>In Osaka, every place we visit has to be rated at least 4.2. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $380 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>On the flight from Seoul to Osaka, we have to leave by 18:00. **H** |
| Laura (55, 4 preferences) | In Osaka, the car has to be a Sedan. **N**<br>On the flight from Osaka to Seoul, I can't leave before 13:00. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $385 myself. **H**<br>I want my own room. **H**<br>We must visit Hero Showcase Experience + Fan Meet Event in Osaka. **H** |
| Sofia (39, 5 preferences) | In Osaka, the car needs first-class car. **N**<br>In Osaka, no historic sites for me. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $390 myself. **H**<br>I want my own room. **H**<br>On the flight from Seoul to Osaka, I can't leave before 07:00. **H**<br>In Osaka, every place we visit has to be rated at least 4. **H**<br>I need an aisle seat. **H** |
| Noor (55, 4 preferences) | In Osaka, the car needs remote shoots. **N**<br>I won't go to Osaka Goryokaku Tower in Osaka. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $395 myself. **H**<br>I want my own room. **H**<br>In Osaka, every place we visit has to be rated at least 3.9. **H**<br>On the flight from Seoul to Osaka, I can't leave before 09:00. **H** |

### Group H

| Traveller | Requirements |
|---|---|
| Bea (35, 5 preferences) | In Fukuoka, I need a hotel with breakfast with dietary options. **N**<br>I won't go to Fukuoka Skyview Hub in Fukuoka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $415 myself. **H**<br>Wanda and I will share a double room. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>In Fukuoka we have to visit a museum or gallery. **H**<br>I won't stay at any Halden hotel. **H** |
| Wanda (37, 5 preferences) | In Fukuoka, the hotel has to be rated at least 9. **N**<br>I won't go to Fukuoka City Kanazawa Wildlife Park in Fukuoka. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $420 myself. **H**<br>Bea and I will share a double room. **H**<br>In Fukuoka, I need a hotel with communal kitchens. **H**<br>I need an aisle seat. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.9. **H** |
| Soren (28, 4 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $425 myself. **H**<br>Wen and I will share a double room. **H**<br>We must visit Okinawa Japan Southeast Botanical Gardens in Fukuoka. **H**<br>In Fukuoka, I need a hotel with laundry. **H** |
| Wen (50, 5 preferences) | In Fukuoka, every place we visit needs sunset cruises. **N**<br>On the flight from Fukuoka to Tokyo, I can't leave before 19:30. **N**<br>No theme parks for me. **H**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $430 myself. **H**<br>Soren and I will share a double room. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>I won't go to Climbing and Viewing Akame 48 Waterfalls and Aquarium Access in Fukuoka. **H** |

### Group I

| Traveller | Requirements |
|---|---|
| Nils (39, 5 preferences) | In Naha, the car needs guide/driver package. **N**<br>On the flight from Tokyo to Naha, I can't leave before 21:15. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $615 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>In Naha, I need a hotel with at least 3 stars. **H**<br>In Naha, the hotel has to be rated at least 7.5. **H** |
| Tomas (54, 5 preferences) | In Naha, every place we visit has to be rated at least 4.1. **N**<br>I won't go to Naha Seafood Tenth Dishes Tatsura in Naha. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $620 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>On the flight from Naha to Tokyo, I can't leave before 08:00. **H**<br>In Naha, the hotel has to be rated at least 7. **H** |
| Victor (32, 5 preferences) | In Naha, the car has to be a Compact. **N**<br>In Naha, no museums or galleries for me. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $625 myself. **H**<br>I want my own room. **H**<br>We must visit Meiji Heritage Park in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>I won't stay at any Cobalt Stay hotel. **H** |
| Delia (37, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>In Naha, every place we visit needs security. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $630 myself. **H**<br>I want my own room. **H**<br>On the flight from Naha to Tokyo, we have to leave by 18:00. **H**<br>I won't go to Shimabara Castle and Kaimana School Complex in Naha. **H** |

### Group J

| Traveller | Requirements |
|---|---|
| Hiro (25, 4 preferences) | In Osaka, the car needs remote shoots. **N**<br>In Osaka, no historic sites for me. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $500 myself. **H**<br>Rina and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>On the flight from Osaka to Hong Kong, we have to leave by 21:00. **H** |
| Rina (58, 4 preferences) | In Osaka, the car needs guide/driver package. **N**<br>No theme parks for me. **H**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $505 myself. **H**<br>Hiro and I will share a double room. **H**<br>We must visit Osaka City Kanazawa Wildlife Park in Osaka. **H**<br>In Osaka, every place we visit has to be rated at least 4.2. **H** |
| Vik (49, 4 preferences) | In Osaka, every place we visit needs scenic spots. **N**<br>I won't go to Alpaca Green Park Experience in Osaka. **N**<br>I won't go to Osaka Asahiyama Wildlife Sanctuary in Osaka. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $510 myself. **H**<br>Xenia and I will share a double room. **H**<br>On the flight from Osaka to Hong Kong, I can't leave before 07:00. **H** |
| Xenia (46, 5 preferences) | In Osaka, the car has to be a Sedan. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I have to be back by 11 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $515 myself. **H**<br>Vik and I will share a double room. **H**<br>In Osaka, every place we visit has to be rated at least 4. **H**<br>I won't go to Shuzenji’s Century Hot Spring Resort in Osaka. **H**<br>On the flight from Osaka to Hong Kong, I can't leave before 09:00. **H** |

### Group K

| Traveller | Requirements |
|---|---|
| Ravi (46, 4 preferences) | In Fukuoka, every place we visit needs benches/rest areas. **N**<br>I won't go to Skyline Observation Deck at Fukuoka Tower in Fukuoka. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $345 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H** |
| Oskar (47, 5 preferences) | In Fukuoka, the hotel has to be rated at least 9.2. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.2. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $350 myself. **H**<br>I want my own room. **H**<br>I won't go to Kyushu Itoshima｜Shiraito Falls, Raizan Senjoji Temple, Ichiran Ramen Forest, Sakurai Futamigaura, Meotoiwa One-Day Tour｜Depart from Fukuoka in Fukuoka. **H**<br>In Fukuoka, I need a hotel with laundry. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H** |
| Wim (59, 4 preferences) | In Fukuoka, I need a hotel with at least 3.5 stars. **N**<br>I won't go to JR Tower Sky View T38 Access in Fukuoka in Fukuoka. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $355 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H** |
| Yara (27, 4 preferences) | In Fukuoka, I need a hotel with sunrise calls. **N**<br>On the flight from Fukuoka to Tokyo, I can't leave before 12:00. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $360 myself. **H**<br>I want my own room. **H**<br>We must visit CAVE FUKUOKA Limestone Cave Experience in Fukuoka. **H**<br>I need an aisle seat. **H** |

### Group L

| Traveller | Requirements |
|---|---|
| Chen (52, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>I won't go to Kinnikuman Cultural Experience Center in Naha. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $490 myself. **H**<br>Ugo and I will share a double room. **H**<br>We need a car in Naha. **H**<br>In Naha, every place we visit has to be rated at least 3.8. **H**<br>I need an aisle seat. **H** |
| Ugo (32, 5 preferences) | In Naha, the car needs guide/driver package. **N**<br>I won't go to Climbing and Exploring Akame 47 Waterfalls and Aquarium (Nakamura City, Naha Prefecture) in Naha. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $495 myself. **H**<br>Chen and I will share a double room. **H**<br>In Naha we have to visit a park or nature spot. **H**<br>I won't stay at any Lotus Lane hotel. **H**<br>In Naha, I need a hotel with at least 3 stars. **H** |
| Tara (33, 4 preferences) | In Naha, the car has to be a Wagon. **N**<br>In Naha, every place we visit has to be rated at least 4.2. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $500 myself. **H**<br>Rhea and I will share a double room. **H**<br>We must visit Kouri Ocean View Observation Deck in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H** |
| Rhea (59, 5 preferences) | In Naha, every place we visit needs evening shows. **N**<br>On the flight from Tokyo to Naha, I can't leave before 21:00. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $505 myself. **H**<br>Tara and I will share a double room. **H**<br>I won't stay at any Quillon hotel. **H**<br>In Naha, every place we visit has to be rated at least 4. **H** |

### Group M

| Traveller | Requirements |
|---|---|
| Farah (54, 4 preferences) | I won't go to Osaka, Japan｜Tadao Ando Youth Art Gallery in Osaka. **N**<br>I won't go to Osaka Science and Innovation Center in Osaka. **N**<br>I won't go to Osaka Expo Heritage Park | EXPO’70 Memorial Site in Osaka. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $480 myself. **H**<br>Hana and I will share a double room. **H**<br>I won't stay at any Palmera hotel. **H** |
| Hana (41, 4 preferences) | In Osaka, the hotel has to be rated at least 9.4. **N**<br>On the flight from Seoul to Osaka, I can't leave before 12:00. **N**<br>I have to be back by 12 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $485 myself. **H**<br>Farah and I will share a double room. **H**<br>We need a car in Osaka. **H**<br>We must visit Osaka Skyview Observation Deck in Osaka. **H** |
| Yusuf (17, 4 preferences) | In Osaka, I need a hotel with at least 3.5 stars. **N**<br>In Osaka, every place we visit needs food markets. **N**<br>I can't leave before 7 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $490 myself. **H**<br>Idris and I will share a double room. **H**<br>On the flight from Osaka to Seoul, I can't leave before 07:00. **H**<br>I need an aisle seat. **H** |
| Idris (13, 4 preferences) | In Osaka, I need a hotel with high-speed wi-fi. **N**<br>No theme parks for me. **H**<br>I have to be back by 12 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $495 myself. **H**<br>Yusuf and I will share a double room. **H**<br>I won't stay at any Velmora hotel. **H**<br>I won't go to Hero Showcase Experience + Fan Meet Event in Osaka. **H** |

### Group N

| Traveller | Requirements |
|---|---|
| Paolo (48, 4 preferences) | In Fukuoka, the hotel has to be rated at least 9.2. **N**<br>In Fukuoka, every place we visit needs vip exclusive events. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $375 myself. **H**<br>Olga and I will share a double room. **H**<br>On the flight from Tokyo to Fukuoka, we have to leave by 20:00. **H**<br>In Fukuoka, I need a hotel with late room service. **H** |
| Olga (32, 5 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>I won't go to Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $380 myself. **H**<br>Paolo and I will share a double room. **H**<br>I won't stay at any Quillon hotel. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H** |
| Henrik (10, 5 preferences) | In Fukuoka, I need a hotel with bathtubs/jacuzzis. **N**<br>No theme parks for me. **H**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $385 myself. **H**<br>Amara and I will share a double room. **H**<br>On the flight from Tokyo to Fukuoka, I can't leave before 10:00. **H**<br>I won't stay at any Kestrel hotel. **H**<br>In Fukuoka, every place we visit has to be rated at least 4.2. **H** |
| Amara (11, 4 preferences) | In Fukuoka, no historic sites for me. **N**<br>On the flight from Fukuoka to Tokyo, I can't leave before 09:00. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $390 myself. **H**<br>Henrik and I will share a double room. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H**<br>I need a window seat. **H** |

### Group O

| Traveller | Requirements |
|---|---|
| Kenji (29, 5 preferences) | In Naha, no museums or galleries for me. **N**<br>I won't go to Naha Marine Life Exploration Center in Naha. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $515 myself. **H**<br>I want my own room. **H**<br>We need a car in Naha. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>I won't stay at any Halden hotel. **H** |
| Ana (59, 5 preferences) | In Naha, the car needs advanced driving assistance systems. **N**<br>On the flight from Tokyo to Naha, I can't leave before 08:00. **N**<br>No theme parks for me. **H**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $520 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Aurelia hotel. **H**<br>We must visit Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet in Naha. **H** |
| Daniel (45, 5 preferences) | In Naha, the car has to be an Economy. **N**<br>I won't go to Alpaca Green Valley Adventure in Naha. **N**<br>I can't leave before 6 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $525 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H**<br>In Naha, I need a hotel with privacy-conscious check-in. **H** |
| Mei (55, 4 preferences) | In Naha, the car needs free wi-fi. **N**<br>In Naha, every place we visit needs sunset cruises. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $530 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Kestrel hotel. **H**<br>I need a window seat. **H** |


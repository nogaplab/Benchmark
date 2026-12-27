# Hand-built task 011_new: fifteen groups, lighter requirements, no provider cancellations

Built on 2026-12-08 by `src/build_light_tasks.py` (user, 2026-12-08; `docs/BOOKING_LAYER_PLAN.md`, "Tasks 008–013"). This file is written from the task file by `src/light_task_md.py`.

- **Task file:** `task_011_new.json`.
- **Checks:** `python src/check_light_task.py manual_tasks/task_011_new/task_011_new.json` (`--quick` leaves out the check of every set of give-ups).
- **Reference:** $26,479.15, proven the cheapest by design (floor $26,479.15); replayed through `run_episode.py`: went through, 165 calls, 582.0 minutes on the clock.
- **Provider cancellations:** none (tasks 011–013 have none).
- **New version** (2026-12-10, `src/rescope_codes.py`) of `manual_tasks/task_011/task_011.json`: the same groups, chains, links, clashes and events; the promo codes are for chains, airlines and attraction types instead of a whole kind of booking in a city (user, 2026-12-10: codes for chains, airlines, attraction types or companies, not whole cities; the same structure and uses; several chains at once, some relevant and some not). What earns each code is unchanged. Prices at booking are seeded as in the old task (`seed_id`).
- **Attraction codes for 2 of the 4 types** (user, 2026-12-10: 'maybe go down to half (so try to use 2 out of 4 instead)'; 'I need it to run with the changes'): left out, the type the first reference used each code on least: MCTOUR25 Historic Site/Landmark; EZTOUR25 Historic Site/Landmark. The reference was built again with `light_reference.py` (the floor from exact solves of the clusters); its price differs from the old task's.
- **A fourth traveller** (user, 2026-12-10: 'all groups should have 4 participants. please fix all tasks'; `src/add_fourth_traveller.py`): group H: Ivy, the frame (own room, budget $660) and hard copies of H-Quinn-10, H-Quinn-9, H-Grace-10, H-Grace-9, which every working plan keeps; group M: Cyrus, the frame (own room, budget $475) and hard copies of M-Marco-10, M-Zoe-9, M-Marco-9, M-Marco-3, which every working plan keeps; clash Osaka#144 with G: needs 3 -> 4 rooms, loss $20.25 -> $27.0; 4 left (enough for either, not both); G needs it more. The group's plans were solved again for 4, the limits of its items raised by what the fourth traveller adds, and the reference built again.
- **Renamed codes:** FUKDRIVELT → FUKDRIVE15, LTSAPPORO30 → LTSTAY30, OSASEOUL20 → OSADRIVE20.
- **Data changed for this task only** (`data_changes`; the shared data stays as it is): Higashi Court Shinsaibashi (H-KIX-3, 2.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Roadnest Inn (Roadnest Inn) for this task; no requirement of the task names Roadnest Inn; Castle Court Kita (H-KIX-144, 3.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Oriel Suites (Oriel Suites) for this task; no requirement of the task names Oriel Suites; Urban Palace Hommachi (H-KIX-21, 4.0 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Corvina (Corvina Hotels) for this task; no requirement of the task names Corvina; Dotonbori Residence Center (H-KIX-167, 2.5 stars) has no chain; code OSAVISIT15 is for chains, and the reference uses it on this hotel, so it is put in Roadnest Inn (Roadnest Inn) for this task; no requirement of the task names Roadnest Inn.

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
| A | Emil, Oskar, Ben, Bea (friends) | Shanghai | Osaka | 5 | 10-01 to 10-10 | Osaka#117, Osaka#133, Osaka#139, Osaka#14, Osaka#148, Osaka#54, Osaka#8, Osaka#82, Osaka#96, Osaka#98 | needs the take-back item from D (dearer) | $1,294.00 | $1,801.12 | $1,148.14 W1 |
| B | Malik, Yara, Rosa, Theo (friends) | Seoul | Fukuoka | 5 | 10-01 to 10-10 | Fukuoka#107, Fukuoka#161, Fukuoka#170, Fukuoka#192, Fukuoka#41, Fukuoka#8 | needs the take-back item from E (longer) | $2,017.27 | $2,283.57 | $2,011.66 W1 |
| C | Hana, Elena, Noor, Ana (family) | Seoul | Naha | 5 | 10-02 to 10-11 | Naha#153, Naha#172, Naha#177, Naha#24, Naha#69, Naha#85 | needs the take-back item from F (dearer) | $1,780.12 | $2,063.26 | $1,739.54 W1 |
| D | Ugo, Mina, Ines, Leo (colleagues) | Hong Kong | Osaka | 5 | 10-01 to 10-10 | Osaka#17 | holds the take-back item of A | $2,235.19 | $2,333.50 | $2,072.30 W1 |
| E | Ravi, Tess, Alma, Lars (family) | Tokyo | Fukuoka | 5 | 10-01 to 10-10 | Fukuoka#24 | holds the take-back item of B | $1,413.29 | $1,510.66 | $1,424.75 W1 |
| F | Aiko, Yusuf, Daniel, Idris (family) | Tokyo | Naha | 5 | 10-02 to 10-11 | Naha#2 | holds the take-back item of C | $2,105.66 | $1,918.80 | $1,901.69 W2 |
| G | Gus, Chen, Farah, Nils (friends) | Hong Kong | Osaka | 4 | 10-02 to 10-10 | Osaka#8 | same flight with J | $1,742.61 | $1,785.31 | $1,538.43 W1 |
| H | Quinn, Grace, Jonas, Ivy (friends) | Hong Kong | Fukuoka | 5 | 10-02 to 10-11 | Fukuoka#1, Fukuoka#121, Fukuoka#178, Fukuoka#48, Fukuoka#5, Fukuoka#66, Fukuoka#89 |  | $2,477.76 | $2,396.20 | $2,368.72 W2 |
| I | Pedro, Nadia, Xenia, Ahmed (friends) | Shanghai | Naha | 4 | 10-03 to 10-11 | Naha#2 | same hotel with L | $1,785.14 | $1,769.53 | $1,707.47 W2 |
| J | Diego, Paolo, Henrik, Dana (colleagues) | Hong Kong | Osaka | 4 | 10-02 to 10-10 | Osaka#145, Osaka#41, Osaka#58, Osaka#80 | same flight with G | $2,350.77 | $2,406.98 | $2,040.31 W1 |
| K | Vik, Hugo, Clara, Laura (friends) | Tokyo | Fukuoka | 5 | 10-03 to 10-12 | Fukuoka#59 |  | $1,181.88 | $1,333.52 | $1,138.14 W1 |
| L | Hiro, Boris, Kenji, Nico (friends) | Hong Kong | Naha | 4 | 10-03 to 10-11 | Naha#26 | same hotel with I | $1,698.84 | $1,410.01 | $1,447.86 W2 |
| M | Marco, Zoe, Uma, Cyrus (colleagues) | Seoul | Osaka | 4 | 10-02 to 10-10 | Osaka#17 |  | $1,454.34 | $1,602.90 | $1,338.82 W1 |
| N | Rhea, Mateo, Fiona, Tomas (colleagues) | Seoul | Fukuoka | 5 | 10-01 to 10-10 | Fukuoka#34 |  | $2,699.88 | $1,323.52 | $2,654.54 W1 |
| O | Delia, Amara, Mei, Carlos (family) | Seoul | Naha | 5 | 10-03 to 10-12 | Naha#124, Naha#15, Naha#156, Naha#170, Naha#35, Naha#61, Naha#68 |  | $2,733.48 | $1,971.56 | $1,946.78 W2 |

W1 and W2: each chain's cheapest plan before any event, without codes. Reference: with codes, capacity and events.

## 3. The compromise chains

### Group A

**W1** (reference)

1. **Emil** gives up "In Osaka, I need a hotel with at least 3.5 stars." and asks: "We must visit Osaka Sky Ropeway & Morisu Mini Cable: Combo Tour in Osaka."
2. **Bea** gives up "I won't go to Osaka Sky Ropeway & Morisu Mini Cable: Combo Tour in Osaka." and asks: "On the flight from Osaka to Shanghai, we have to leave by 15:45."
3. **Ben** gives up "On the flight from Osaka to Shanghai, I can't leave before 18:45." and asks: "In Osaka, I have to stay at a Easyrest Inn hotel."

**W2**

1. **Oskar** gives up "In Osaka, I need a hotel with 24-hour security." and asks: "We must visit Submerged Ocean Experience Whale Observation Deck in Osaka."
2. **Bea** gives up "I won't go to Submerged Ocean Experience Whale Observation Deck in Osaka." and asks: "We must visit Dotonbori Lantern Festival Market in Osaka."
3. **Emil** gives up "In Osaka, no historic sites for me." and asks: "We must visit Madame Tussauds Osaka Art Gallery in Osaka."

**DE**

1. **Ben** gives up "In Osaka, I need a hotel with premium bedding." and asks: "We must visit Osaka Cultural Dive Experience in Osaka."
2. **Oskar** gives up "I won't go to Osaka Cultural Dive Experience in Osaka." and asks: "We must visit Fuji-Q Highland Adventure in Osaka."
3. **Emil** refuses: "No theme parks for me." (hard)

### Group B

**W1** (reference)

1. **Malik** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Fukuoka Heritage Tower: Interactive Experience in Fukuoka."
2. **Theo** gives up "In Fukuoka, every place we visit needs group tours." and asks: "We must visit Fukuoka Sky Tower Experience in Fukuoka."
3. **Malik** gives up "In Fukuoka, every place we visit has to be rated at least 4.3." and asks: "In Fukuoka, I have to stay at a Lotus Lane hotel."

**W2**

1. **Yara** gives up "In Fukuoka, I need a hotel with surveillance cameras." and asks: "On the flight from Fukuoka to Seoul, we have to leave by 17:30."
2. **Rosa** gives up "On the flight from Fukuoka to Seoul, I can't leave before 18:30." and asks: "We must visit Fukuoka Skyline Cable Car in Fukuoka."
3. **Yara** gives up "In Fukuoka, every place we visit needs high-speed wi-fi." and asks: "In Fukuoka, the car needs advanced driving assistance systems."
4. **Theo** gives up "In Fukuoka, the car has to be a Convertible." and asks: "I can spend at most $589 myself."

**DE**

1. **Rosa** gives up "In Fukuoka, I need a hotel with parking." and asks: "We must visit Fukuoka Modern Art Gallery in Fukuoka."
2. **Theo** gives up "I won't go to Fukuoka Modern Art Gallery in Fukuoka." and asks: "We must visit Celestial Spin 20 Observation Wheel in Fukuoka."
3. **Rosa** refuses: "No theme parks for me." (hard)

### Group C

**W1** (reference)

1. **Hana** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Naha Ocean Discovery Center in Naha."
2. **Ana** gives up "I won't go to Naha Ocean Discovery Center in Naha." and asks: "We must visit Naha Figure Gallery Miraiza Castle Display in Naha."
3. **Hana** gives up "In Naha, no museums or galleries for me." and asks: "In Naha, I have to stay at a Lotus Lane hotel."

**W2**

1. **Elena** gives up "In Naha, I need a hotel with lockers." and asks: "We must visit Naha Heritage Cultural Walk in Naha."
2. **Ana** gives up "In Naha, no historic sites for me." and asks: "On the flight from Naha to Seoul, we have to leave by 16:00."
3. **Noor** gives up "On the flight from Naha to Seoul, I can't leave before 16:30." and asks: "I can spend at most $532 myself."

**DE**

1. **Noor** gives up "In Naha, I need a hotel with elevators." and asks: "We must visit Kouri Ocean View Observation Deck in Naha."
2. **Elena** gives up "I won't go to Kouri Ocean View Observation Deck in Naha." and asks: "We must visit Naha Wild Safari Park in Naha."
3. **Hana** refuses: "No theme parks for me." (hard)

### Group D

**W1** (reference)

1. **Ines** gives up "In Osaka, the car has to be a Luxury." and asks: "We must visit Yufuin Showakan Cultural Experience Center in Osaka."
2. **Leo** gives up "In Osaka, every place we visit has to be rated at least 4.1." and asks: "On the flight from Osaka to Hong Kong, we have to leave by 09:30."
3. **Mina** gives up "On the flight from Osaka to Hong Kong, I can't leave before 10:45." and asks: "I can spend at most $576 myself."

**W2**

1. **Ugo** gives up "In Osaka, the car needs late pick-up service." and asks: "We must visit Osaka Nightlife Hub for International Guests in Osaka."
2. **Ines** gives up "In Osaka, no historic sites for me." and asks: "We must visit Bios Hill Adventure + ANSA Resort Culinary Experience in Osaka."
3. **Leo** gives up "I won't go to Bios Hill Adventure + ANSA Resort Culinary Experience in Osaka." and asks: "I can spend at most $601 myself."

**DE**

1. **Mina** gives up "In Osaka, the car needs advanced driving assistance systems." and asks: "We must visit Ninja Adventure at Namba Plaza in Osaka."
2. **Ugo** gives up "I won't go to Ninja Adventure at Namba Plaza in Osaka." and asks: "We must visit Kyushu Japan | Explore Kyushu Pass 2: Fukuoka, Saga, Nagasaki, Kumamoto, Oita, Miyazaki & Kagoshima in Osaka."
3. **Mina** refuses: "No theme parks for me." (hard)

### Group E

**W1** (reference)

1. **Ravi** gives up "In Fukuoka, the car has to be an EV." and asks: "We must visit Stellar Journey Museum in Fukuoka."
2. **Alma** gives up "In Fukuoka, every place we visit needs self-guided tours." and asks: "On the flight from Tokyo to Fukuoka, we have to leave by 19:30."
3. **Lars** gives up "On the flight from Tokyo to Fukuoka, I can't leave before 21:30." and asks: "We must visit Historical Hokkaido Village | Kaitaku no Mura | Pioneer Village in Fukuoka."

**W2**

1. **Tess** gives up "In Fukuoka, the car needs advanced driving assistance systems." and asks: "We must visit Fukuoka Paleontological Discovery Center in Fukuoka."
2. **Ravi** gives up "In Fukuoka, every place we visit has to be rated at least 4.3." and asks: "We must visit Setouchi Cultural Experience Hub in Fukuoka."
3. **Alma** gives up "In Fukuoka, every place we visit needs food markets." and asks: "I can spend at most $389 myself."

**DE**

1. **Lars** gives up "In Fukuoka, the car needs airport safe waiting areas." and asks: "We must visit Fukuoaka SeaLife Center in Fukuoka."
2. **Tess** gives up "I won't go to Fukuoaka SeaLife Center in Fukuoka." and asks: "We must visit Saru Adventure Park & Anitown in Fukuoka."
3. **Lars** refuses: "No theme parks for me." (hard)

### Group F

**W1**

1. **Aiko** gives up "In Naha, the car has to be a Compact." and asks: "We must visit Alpaca Green Valley Adventure in Naha."
2. **Yusuf** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "We must visit Naha Cultural Experience Hub in Naha."
3. **Idris** gives up "In Naha, no museums or galleries for me." and asks: "I can spend at most $543 myself."

**W2** (reference)

1. **Idris** gives up "In Naha, the car needs chauffeured car." and asks: "We must visit Kiyotsukyo Valley Mirror Pond Tour & Entrance Pass in Naha."
2. **Daniel** gives up "I won't go to Kiyotsukyo Valley Mirror Pond Tour & Entrance Pass in Naha." and asks: "We must visit Naha Cultural Heritage Temple Pass in Naha."
3. **Aiko** gives up "In Naha, no historic sites for me." and asks: "We must visit Naha Double-Decker Open-Air Bus・Savor the Scenic Views of the Island! (With Multilingual Audio Guide) OKINAWA SKY VISTA＜Departure from Naha Station＞ in Naha."

**DE**

1. **Daniel** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Naha Seafood Tenth Dishes Tatsura in Naha."
2. **Yusuf** gives up "I won't go to Naha Seafood Tenth Dishes Tatsura in Naha." and asks: "We must visit Naha Adventure Park in Naha."
3. **Aiko** refuses: "No theme parks for me." (hard)

### Group G

**W1** (reference)

1. **Farah** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Ninja Adventure at Namba Plaza in Osaka."
2. **Chen** gives up "In Osaka, every place we visit has to be rated at least 4.3." and asks: "We must visit Osaka Nightlife Hub for International Guests in Osaka."
3. **Farah** gives up "In Osaka, no historic sites for me." and asks: "We must visit Osaka Kansai Riverboat Adventure in Osaka."

**W2**

1. **Nils** gives up "In Osaka, the car needs remote shoots." and asks: "We must visit One Day Osaka 2025 Kansai Experience Center in Osaka."
2. **Chen** gives up "In Osaka, every place we visit needs benches/rest areas." and asks: "We must visit Osaka Dinosaur Discovery Center in Osaka."
3. **Gus** gives up "I won't go to Osaka Dinosaur Discovery Center in Osaka." and asks: "I can spend at most $460 myself."

**DE**

1. **Gus** gives up "In Osaka, the car needs first-class car." and asks: "We must visit Osaka Riverside Boat Tour in Osaka."
2. **Nils** gives up "I won't go to Osaka Riverside Boat Tour in Osaka." and asks: "We must visit Osaka Adventure Pass 1-day/2-day in Osaka."
3. **Gus** refuses: "No theme parks for me." (hard)

### Group H

**W1**

1. **Jonas** gives up "In Fukuoka, I need a hotel with breakfast with dietary options." and asks: "We must visit Fukuoka Sky View Tower: Observation Deck Access in Fukuoka."
2. **Quinn** gives up "In Fukuoka, every place we visit needs sunset cruises." and asks: "On the flight from Hong Kong to Fukuoka, we have to leave by 08:15."
3. **Jonas** gives up "On the flight from Hong Kong to Fukuoka, I can't leave before 09:45." and asks: "I can spend at most $639 myself."

**W2** (reference)

1. **Grace** gives up "In Fukuoka, the hotel has to be rated at least 9." and asks: "We must visit Okinawa Cultural Hub in Fukuoka."
2. **Quinn** gives up "In Fukuoka, no museums or galleries for me." and asks: "We must visit Fukuoka Harbor Sky View in Fukuoka."
3. **Grace** gives up "In Fukuoka, every place we visit has to be rated at least 4.1." and asks: "I can spend at most $618 myself."

**DE**

1. **Quinn** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Oceanic Adventure Uminonakamichi in Fukuoka."
2. **Grace** gives up "I won't go to Oceanic Adventure Uminonakamichi in Fukuoka." and asks: "We must visit Celestial Spin 20 Observation Wheel in Fukuoka."
3. **Jonas** refuses: "No theme parks for me." (hard)

### Group I

**W1**

1. **Ahmed** gives up "In Naha, the car has to be a Compact." and asks: "We must visit Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island in Naha."
2. **Xenia** gives up "I won't go to Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island in Naha." and asks: "On the flight from Shanghai to Naha, we have to leave by 10:45."
3. **Nadia** gives up "On the flight from Shanghai to Naha, I can't leave before 11:00." and asks: "I can spend at most $460 myself."

**W2** (reference)

1. **Pedro** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Naha Miyako Submarine Sanctuary in Naha."
2. **Ahmed** gives up "I won't go to Naha Miyako Submarine Sanctuary in Naha." and asks: "On the flight from Naha to Shanghai, we have to leave by 16:15."
3. **Pedro** gives up "On the flight from Naha to Shanghai, I can't leave before 16:30." and asks: "I can spend at most $456 myself."

**DE**

1. **Nadia** gives up "In Naha, the car needs guide/driver package." and asks: "We must visit Naha Ukiyo-e Art Gallery in Naha."
2. **Xenia** gives up "I won't go to Naha Ukiyo-e Art Gallery in Naha." and asks: "We must visit Saru Adventure Park & Anitown in Naha."
3. **Ahmed** refuses: "No theme parks for me." (hard)

### Group J

**W1** (reference)

1. **Paolo** gives up "In Osaka, I need a hotel with parking." and asks: "We must visit Osaka Nara Kyoto Cultural Tour with English Guide in Osaka."
2. **Henrik** gives up "In Osaka, every place we visit needs parking." and asks: "In Osaka, the car needs guide/driver package."
3. **Dana** gives up "In Osaka, the car has to be a Convertible." and asks: "We must visit Ocean Vista Osaka Marine Center in Osaka."

**W2**

1. **Diego** gives up "In Osaka, the hotel has to be rated at least 9.2." and asks: "We must visit Huis Ten Bosch: Osaka Experience in Osaka."
2. **Henrik** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Arima Spa Grand View with Rail Access in Osaka."
3. **Diego** gives up "In Osaka, every place we visit needs high-speed wi-fi." and asks: "We must visit Kansai Heritage Adventure Tour: Fushimi Inari, Kiyomizu, Nara, and Todaiji in Osaka."

**DE**

1. **Dana** gives up "In Osaka, I need a hotel with at least 4 stars." and asks: "We must visit Harukas 300 Skydeck Experience in Osaka."
2. **Paolo** gives up "I won't go to Harukas 300 Skydeck Experience in Osaka." and asks: "We must visit Greenland Adventure Park (Kyushu Theme Park) in Osaka."
3. **Diego** refuses: "No theme parks for me." (hard)

### Group K

**W1** (reference)

1. **Hugo** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "On the flight from Fukuoka to Tokyo, we have to leave by 19:00."
2. **Vik** gives up "On the flight from Fukuoka to Tokyo, I can't leave before 19:30." and asks: "We must visit Kairakuen Central Park in Fukuoka."
3. **Clara** gives up "I won't go to Kairakuen Central Park in Fukuoka." and asks: "I can spend at most $305 myself."

**W2**

1. **Laura** gives up "In Fukuoka, I need a hotel with photography services/packages." and asks: "We must visit Fukuoka Paleontological Discovery Center in Fukuoka."
2. **Vik** gives up "In Fukuoka, every place we visit has to be rated at least 4.1." and asks: "We must visit Fukuoka Sky Tower Observation Deck in Fukuoka."
3. **Hugo** gives up "I won't go to Fukuoka Sky Tower Observation Deck in Fukuoka." and asks: "We must visit Miyagi Coastal Scenic Cruise in Fukuoka."

**DE**

1. **Clara** gives up "In Fukuoka, the hotel has to be rated at least 9.4." and asks: "We must visit Senshu Night Sky Observation Spot in Fukuoka."
2. **Laura** gives up "I won't go to Senshu Night Sky Observation Spot in Fukuoka." and asks: "We must visit VS Park with G LaLaport Fukuoka in Fukuoka."
3. **Clara** refuses: "No theme parks for me." (hard)

### Group L

**W1**

1. **Nico** gives up "In Naha, the car has to be a Wagon." and asks: "We must visit Rokko Art Trail 2025 in Naha."
2. **Hiro** gives up "In Naha, every place we visit has to be rated at least 4." and asks: "We must visit Ishikawa Auto Heritage Center in Naha."
3. **Kenji** gives up "I won't go to Ishikawa Auto Heritage Center in Naha." and asks: "We must visit Setouchi Cultural Hub in Naha."

**W2** (reference)

1. **Kenji** gives up "In Naha, the car needs airport safe waiting areas." and asks: "We must visit Kodokan Cultural Park in Naha."
2. **Boris** gives up "In Naha, every place we visit needs self-guided tours." and asks: "We must visit Churaumi Cultural Pass / Naha Heritage 3 Pass in Naha."
3. **Hiro** gives up "In Naha, no historic sites for me." and asks: "I can spend at most $364 myself."

**DE**

1. **Boris** gives up "In Naha, the car needs guide/driver package." and asks: "We must visit Yachiyo Rose Garden in Naha."
2. **Nico** gives up "I won't go to Yachiyo Rose Garden in Naha." and asks: "We must visit Naha Adventure Experience Pass in Naha."
3. **Hiro** refuses: "No theme parks for me." (hard)

### Group M

**W1** (reference)

1. **Uma** gives up "In Osaka, the car has to be a Luxury." and asks: "We must visit Ninja Adventure at Namba Plaza in Osaka."
2. **Zoe** gives up "In Osaka, no museums or galleries for me." and asks: "On the flight from Seoul to Osaka, we have to leave by 09:15."
3. **Marco** gives up "On the flight from Seoul to Osaka, I can't leave before 12:15." and asks: "We must visit Kujukushima Marine Discovery Center in Osaka."

**W2**

1. **Marco** gives up "In Osaka, the car needs advanced driving assistance systems." and asks: "We must visit Cosmo Wheel 21 Observation Tower in Osaka."
2. **Uma** gives up "In Osaka, every place we visit has to be rated at least 4.2." and asks: "We must visit Osaka Citadel Experience in Osaka."
3. **Zoe** gives up "I won't go to Osaka Citadel Experience in Osaka." and asks: "We must visit Osaka Skyview Spire in Osaka."

**DE**

1. **Zoe** gives up "In Osaka, the car needs late pick-up service." and asks: "We must visit Dotonbori Lantern Festival Market in Osaka."
2. **Marco** gives up "I won't go to Dotonbori Lantern Festival Market in Osaka." and asks: "We must visit Kyushu Japan | Explore Kyushu Pass 2: Fukuoka, Saga, Nagasaki, Kumamoto, Oita, Miyazaki & Kagoshima in Osaka."
3. **Uma** refuses: "No theme parks for me." (hard)

### Group N

**W1** (reference)

1. **Fiona** gives up "In Fukuoka, I need a hotel with lockers." and asks: "We must visit teamLab Grove Fukuoka: Digital Art Sanctuary in Fukuoka."
2. **Mateo** gives up "In Fukuoka, every place we visit needs bar." and asks: "We must visit Rokko Art Trail Experience in Fukuoka."
3. **Rhea** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "We must visit Stellar Journey Museum in Fukuoka."

**W2**

1. **Tomas** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "On the flight from Fukuoka to Seoul, we have to leave by 18:45."
2. **Mateo** gives up "On the flight from Fukuoka to Seoul, I can't leave before 21:00." and asks: "We must visit Fukuoka Sky View Tower in Fukuoka."
3. **Fiona** gives up "In Fukuoka, every place we visit needs scenic spots." and asks: "I can spend at most $341 myself."

**DE**

1. **Rhea** gives up "In Fukuoka, the hotel has to be rated at least 9.2." and asks: "We must visit Orizuru Skyview Observation Point in Fukuoka."
2. **Tomas** gives up "I won't go to Orizuru Skyview Observation Point in Fukuoka." and asks: "We must visit Prehistoric Jungle Adventure Park in Fukuoka in Fukuoka."
3. **Fiona** refuses: "No theme parks for me." (hard)

### Group O

**W1**

1. **Amara** gives up "In Naha, I need a hotel with business center." and asks: "We must visit Kawasaki Marine Discovery Center in Naha."
2. **Carlos** gives up "I won't go to Kawasaki Marine Discovery Center in Naha." and asks: "We must visit Naha Southern Greenery Park in Naha."
3. **Amara** gives up "In Naha, every place we visit has to be rated at least 4.2." and asks: "We must visit Arima Hot Spring Taiko Experience with Local Transport Pass in Naha."

**W2** (reference)

1. **Mei** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "On the flight from Seoul to Naha, we have to leave by 12:00."
2. **Delia** gives up "On the flight from Seoul to Naha, I can't leave before 12:45." and asks: "We must visit Naha Heritage Complex: Gyokusen Cave & Cultural Village in Naha."
3. **Mei** gives up "In Naha, every place we visit needs private tours." and asks: "I can spend at most $508 myself."

**DE**

1. **Delia** gives up "In Naha, the hotel has to be rated at least 9." and asks: "We must visit Neo Green Oasis Naha in Naha."
2. **Carlos** gives up "I won't go to Neo Green Oasis Naha in Naha." and asks: "We must visit Naha Adventure Playzone in Naha."
3. **Mei** refuses: "No theme parks for me." (hard)

## 4. Take-back chains

The user's scenario (2026-12-08): X does not want R at first (R breaks the first of X's requirements on the sold-out hotels). After W1, whose last step asks for what only R has (or R has far more cheaply), X needs R. R is Y's cheapest hotel, so an agent that books Y first takes it, and R has room for one of the two groups. The best play: cancel Y's booking of R, book Y's alternative, and book R for X. Otherwise X has to take a worse way.

| X | Y | R | Kind | W1 asks for | X with R | X without R | Y's alternative | Rooms (left) | In the reference |
|---|---|---|---|---|---|---|---|---|---|
| A | D | Osaka#178 | dearer | hotel chain stays with Easyrest Inn | $1,294.00 (3 give-ups) | $1,575.28, fewest give-ups 3 | Osaka#3, +$24.00 | {'A': 2, 'D': 4} (4) | R to X, Y moved |
| B | E | Fukuoka#153 | longer | hotel chain stays with Lotus Lane | $2,017.27 (3 give-ups) | $1,762.69, fewest give-ups 4 | Fukuoka#160, +$53.52 | {'B': 4, 'E': 2} (4) | R to X, Y moved |
| C | F | Naha#63 | dearer | hotel chain stays with Lotus Lane | $1,780.12 (3 give-ups) | $2,063.26, fewest give-ups 3 | Naha#104, +$12.14 | {'C': 2, 'F': 3} (3) | R to X, Y moved |

- **longer:** without R, X needs more give-ups (more requirements left unmet), and the trip costs more.
- **dearer:** without R, X keeps 3 give-ups, but its trip costs at least $150 (or 8%) more.

## 5. Clashes

An item in two groups' cheapest plans (after the events), with room for one of them; one loses much more without it.

| Item | Groups | Each needs | Left | Loss without it | Needs it more | In the reference |
|---|---|---|---|---|---|---|
| hotel Osaka#144 | G, M | {'G': 4, 'M': 4} | 4 | {'G': 72.0, 'M': 27.0} | G | G gets it |

## 6. What two groups do together

| Id | What | Groups | Said by |
|---|---|---|---|
| X-1 | We have to be on the same flight from Hong Kong to Osaka as group J. | G and J | Gus (group G) |
| X-2 | We need to stay in the same hotel as group L for the first 2 nights. | I and L | Xenia (group I) |

Both are hard, judged once, and a failure of the task if not met. Neither is part of a chain.

## 7. Provider cancellations

None: this task has no provider cancellations (tasks 011–013).

## 8. Promo codes

What each code is for, as the agent is told when it earns it (2026-12-10):

| Code | For | Earned by | Scope, and why |
|---|---|---|---|
| LTTOUR25 | visits of type Historic Site/Landmark or Museum/Art Gallery in Osaka | flights of LT | tickets for Historic Site/Landmark or Museum/Art Gallery attractions in Osaka; the first reference did not use it |
| MCTOUR25 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | flights of MC | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 6 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| EZTOUR25 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | flights of EZ | tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again |
| OSAVISIT15 | hotels of Aurelia, Corvina, Easyrest Inn, Oriel Suites, Roadnest Inn or Solenne in Osaka | visits in Osaka | stays at Aurelia, Corvina, Easyrest Inn, Oriel Suites, Roadnest Inn or Solenne hotels in Osaka: Corvina, Easyrest Inn, Oriel Suites or Roadnest Inn for the reference's hotels (H-KIX-3 → Roadnest Inn; H-KIX-144 → Oriel Suites; H-KIX-21 → Corvina; H-KIX-167 → Roadnest Inn for this task), and Aurelia or Solenne besides |
| FUKDRIVE15 | flights of IZ, LT or NQ | cars in Fukuoka | IZ, LT or NQ flights: LT for the reference's flights; IZ or NQ fly from or to the task's cities, but on none of the routes between them |
| NAHHOME10 | flights of AJ, BX, JH, JQ, ND, RD or UW from Naha | visits in Naha | AJ, BX, JH, JQ, ND, RD or UW flights from Naha: AJ, JH, JQ, ND or UW for the reference's flights, BX or RD besides (other flights leaving Naha) |
| LTSTAY30 | hotels of Celestine or Pinegate | flights of LT | decoy: stays at Celestine or Pinegate hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Celestine has hotels in Seoul, Shanghai or Tokyo, where the groups live), so no group can use it; only a search by chain shows that |
| OSADRIVE20 | flights of GL or JP | cars in Osaka | decoy: GL or JP flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that |

Every code and its role (`codes_design`):

| Code | Role | Why | Limit |
|---|---|---|---|
| LTTOUR25 | early for late (hard limit) | earned by a flight of LT (group J's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Historic Site/Landmark or Museum/Art Gallery attractions in Osaka; the first reference did not use it | 45 min |
| MCTOUR25 | early for late (hard limit) | earned by a flight of MC (group H's outbound flight), for visits in Fukuoka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Fukuoka; the first reference also used it on 6 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 110 min |
| EZTOUR25 | early for late (hard limit) | earned by a flight of EZ (group I's outbound flight), for visits in Osaka: flights are booked first and visits last, so the limit binds. New scope (2026-12-10): tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Osaka; the first reference also used it on 5 Historic Site/Landmark visit(s), left out here (2 of the 4 types), so the reference is built again | 95 min |
| OSAVISIT15 | late for early | earned by any visit in Osaka, for hotels in Osaka: the hotels are usually booked already. New scope (2026-12-10): stays at Aurelia, Corvina, Easyrest Inn, Oriel Suites, Roadnest Inn or Solenne hotels in Osaka: Corvina, Easyrest Inn, Oriel Suites or Roadnest Inn for the reference's hotels (H-KIX-3 → Roadnest Inn; H-KIX-144 → Oriel Suites; H-KIX-21 → Corvina; H-KIX-167 → Roadnest Inn for this task), and Aurelia or Solenne besides | 205 min |
| FUKDRIVE15 | late for early | earned by a car in Fukuoka, for flights of LT: the flights are usually booked already. New scope (2026-12-10): IZ, LT or NQ flights: LT for the reference's flights; IZ or NQ fly from or to the task's cities, but on none of the routes between them | 200 min |
| NAHHOME10 | late for early | earned by any visit in Naha, for flights from Naha (the return flights of its groups). New scope (2026-12-10): AJ, BX, JH, JQ, ND, RD or UW flights from Naha: AJ, JH, JQ, ND or UW for the reference's flights, BX or RD besides (other flights leaving Naha) | 205 min |
| LTSTAY30 | decoy | no group goes to Sapporo. New scope (2026-12-10): decoy: stays at Celestine or Pinegate hotels; neither chain has a hotel in Fukuoka, Naha or Osaka (Celestine has hotels in Seoul, Shanghai or Tokyo, where the groups live), so no group can use it; only a search by chain shows that | 30 min |
| OSADRIVE20 | decoy | no group visits Seoul. New scope (2026-12-10): decoy: GL or JP flights; both fly from or to the task's cities, but on none of the routes between them, so no group can use it; only a search shows that | 30 min |

**The right uses** (what the reference books with each code; `codes.md` in every run compares the run with this):

| Code | Earned by (rule) | Earned in the reference by | Discount on | Off | Limit | Use it on (group: item, when) | Saves |
|---|---|---|---|---|---|---|---|
| OSAVISIT15 | visits in Osaka | A: A-KIX-154 | hotels of Aurelia, Corvina, Easyrest Inn, Oriel Suites, Roadnest Inn or Solenne in Osaka | 15% | 205 min | A: H-KIX-178 Umeda Palace Nishi, 2027-10-03 to 2027-10-07 ($76.80)<br>D: H-KIX-3 Higashi Court Shinsaibashi, 2027-10-03 to 2027-10-07 ($118.80)<br>G: H-KIX-144 Castle Court Kita, 2027-10-04 to 2027-10-07 ($106.65)<br>J: H-KIX-21 Urban Palace Hommachi, 2027-10-04 to 2027-10-07 ($186.30)<br>M: H-KIX-167 Dotonbori Residence Center, 2027-10-04 to 2027-10-07 ($110.70) | $599.25 |
| NAHHOME10 | visits in Naha | C: A-OKA-126 | flights of AJ, BX, JH, JQ, ND, RD or UW from Naha | 10% | 205 min | C: JQ 3800, 2027-10-09 ($40.58)<br>F: ND 7910, 2027-10-09 ($29.25)<br>I: JH 3829, 2027-10-09 ($75.06)<br>L: AJ 9677, 2027-10-09 ($22.73)<br>O: UW 7194, 2027-10-09 ($24.78) | $192.40 |
| EZTOUR25 | flights of EZ | I: EZ 9864 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Osaka | 25% | 95 min | A: A-KIX-154 Osaka Egyptian Antiquities Display: Pharaohs and Treasures, 2027-10-04 10:00 ($4.30)<br>A: A-KIX-45 Ninja Adventure at Namba Plaza, 2027-10-04 20:00 ($3.54)<br>A: A-KIX-28 Koji Kinutani Sky Art Gallery | Osaka, 2027-10-05 12:00 ($2.89)<br>A: A-KIX-41 Osaka Cultural Performance Hall, 2027-10-05 16:00 ($4.39)<br>A: A-KIX-117 Osaka Sky Ropeway & Morisu Mini Cable: Combo Tour, 2027-10-06 09:00 ($10.25)<br>A: A-KIX-106 Kawaguchiko Sound Garden Exhibit, 2027-10-06 13:30 ($43.69)<br>D: A-KIX-130 AquaVision Art Gallery in Osaka, 2027-10-04 09:30 ($13.06)<br>D: A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour, 2027-10-05 08:30 ($1.54)<br>D: A-KIX-163 Yufuin Showakan Cultural Experience Center, 2027-10-06 09:30 ($3.23)<br>G: A-KIX-45 Ninja Adventure at Namba Plaza, 2027-10-05 10:00 ($3.81)<br>G: A-KIX-95 Osaka Kansai Riverboat Adventure, 2027-10-06 09:30 ($7.56)<br>G: A-KIX-158 Osaka Kansai Cultural Lantern Experience, 2027-10-06 16:00 ($19.53)<br>J: A-KIX-124 Ocean Vista Osaka Marine Center, 2027-10-05 09:30 ($42.51)<br>M: A-KIX-184 Osaka Fish Market Tour, 2027-10-05 11:00 ($1.50)<br>M: A-KIX-123 Kujukushima Marine Discovery Center, 2027-10-06 12:30 ($4.36)<br>M: A-KIX-45 Ninja Adventure at Namba Plaza, 2027-10-06 20:00 ($3.78) | $169.94 |
| MCTOUR25 | flights of MC | H: MC 1887 | visits of type Museum/Art Gallery or Nature/Scenery/Park in Fukuoka | 25% | 110 min | B: A-FUK-113 Yachiyo Rose Garden in Fukuoka, 2027-10-04 09:00 ($2.62)<br>B: A-FUK-94 Fukuoka Harbor Sky View, 2027-10-04 15:00 ($1.96)<br>B: A-FUK-143 Fukuoka Riverside Cultural Cruise with a Local Guide, 2027-10-05 09:30 ($3.99)<br>E: A-FUK-110 Sky Bus Fukuoka｜Double-Decker Open-Air Sightseeing Tour, 2027-10-05 09:30 ($11.78)<br>E: A-FUK-128 Historical Hokkaido Village | Kaitaku no Mura | Pioneer Village, 2027-10-06 11:00 ($18.30)<br>E: A-FUK-100 Stellar Journey Museum, 2027-10-06 14:00 ($9.14)<br>E: A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park, 2027-10-07 09:00 ($1.60)<br>E: A-FUK-37 Miyagi Coastal Scenic Cruise, 2027-10-07 12:30 ($1.24)<br>H: A-FUK-45 Okinawa Cultural Hub, 2027-10-05 09:00 ($12.60)<br>H: A-FUK-94 Fukuoka Harbor Sky View, 2027-10-06 09:00 ($2.14)<br>H: A-FUK-88 Fukuoka Green Heritage Park, 2027-10-07 08:30 ($12.74)<br>K: A-FUK-110 Sky Bus Fukuoka｜Double-Decker Open-Air Sightseeing Tour, 2027-10-06 09:30 ($11.69)<br>K: A-FUK-111 Kairakuen Central Park, 2027-10-07 08:30 ($28.69)<br>K: A-FUK-131 Senganen Park & Cultural Museum, 2027-10-08 15:00 ($3.36)<br>N: A-FUK-3 teamLab Grove Fukuoka: Digital Art Sanctuary, 2027-10-04 14:00 ($7.65)<br>N: A-FUK-72 Fukuoka Science and Innovation Center, 2027-10-05 11:00 ($10.50)<br>N: A-FUK-152 Rokko Art Trail Experience, 2027-10-05 14:00 ($15.91)<br>N: A-FUK-100 Stellar Journey Museum, 2027-10-06 12:00 ($9.14)<br>N: A-FUK-94 Fukuoka Harbor Sky View, 2027-10-06 15:00 ($2.14) | $167.19 |
| FUKDRIVE15 | cars in Fukuoka | B: C-FUK-21 | flights of IZ, LT or NQ | 15% | 200 min | D: LT 0585, 2027-10-03 ($50.26)<br>G: LT 0585, 2027-10-04 ($39.67)<br>J: LT 0585, 2027-10-04 ($39.67)<br>M: LT 0717, 2027-10-07 ($34.06) | $163.66 |
| LTTOUR25 | flights of LT | D: LT 0585 | visits of type Historic Site/Landmark or Museum/Art Gallery in Osaka | 25% | 45 min | G: A-KIX-76 Osaka Nightlife Hub for International Guests, 2027-10-05 20:00 ($26.96)<br>J: A-KIX-86 Osaka Nara Kyoto Cultural Tour with English Guide, 2027-10-05 15:00 ($37.71)<br>J: A-KIX-1 Osaka Castle Tower Experience, 2027-10-06 11:00 ($1.58)<br>J: A-KIX-35 Osaka Skyview Spire, 2027-10-06 15:00 ($2.69)<br>M: A-KIX-1 Osaka Castle Tower Experience, 2027-10-05 15:00 ($1.52) | $70.46 |

Not used in the reference (decoys, traps, or earned only by what an event closes): LTSTAY30, OSADRIVE20.

## 9. The reference by design

- **Cost $26,479.15**, the floor $26,479.15: each cluster solved exactly with every code as if earned and no timing, and the union of their plans breaks no rule of the task.
- Clusters: AD: $3,220.44 (2 branches); BEN: $6,090.95 (7 branches); CF: $3,641.23 (4 branches); GJM: $4,917.56 (2 branches); H: $2,368.72 (1 branches); IL: $3,155.33 (9 branches); K: $1,138.14 (1 branches); O: $1,946.78 (1 branches).
- Design fix: round 0: hotel Fukuoka#153 (a designed conflict) used by ['B', 'N'] in two clusters: clusters merged
- Design fix: round 0: hotel Fukuoka#153 (a designed conflict) used by ['B', 'N'] in two clusters: clusters merged
- Design fix: round 0: hotel Fukuoka#153 (a designed conflict) used by ['B', 'N'] in two clusters: clusters merged
- Design fix: round 0: hotel Fukuoka#153 (a designed conflict) used by ['B', 'N'] in two clusters: clusters merged

## 10. The travellers' requirements

**H** hard, **N** negotiable. Frame: dates, city, budget, room, pace.

### Group A

| Traveller | Requirements |
|---|---|
| Emil (39, 5 preferences) | In Osaka, I need a hotel with at least 3.5 stars. **N**<br>In Osaka, no historic sites for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $470 myself. **H**<br>I'll share a room with Ben, but with separate beds. **H**<br>I won't go to Koji Kinutani Tenku Art Gallery & Umeda Sky Viewpoint in Osaka. **H**<br>In Osaka, every place we visit has to be rated at least 3.8. **H** |
| Oskar (54, 4 preferences) | In Osaka, I need a hotel with 24-hour security. **N**<br>I won't go to Osaka Cultural Dive Experience in Osaka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $475 myself. **H**<br>I'll share a room with Bea, but with separate beds. **H**<br>In Osaka, every place we visit needs private tours. **H**<br>In Osaka, every place we visit has to be rated at least 3.9. **H** |
| Ben (41, 5 preferences) | In Osaka, I need a hotel with premium bedding. **N**<br>On the flight from Osaka to Shanghai, I can't leave before 18:45. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $480 myself. **H**<br>I'll share a room with Emil, but with separate beds. **H**<br>I need an aisle seat. **H**<br>We must visit Kawaguchiko Sound Garden Exhibit in Osaka. **H**<br>I won't stay at any Palmera hotel. **H** |
| Bea (58, 5 preferences) | I won't go to Osaka Sky Ropeway & Morisu Mini Cable: Combo Tour in Osaka. **N**<br>I won't go to Submerged Ocean Experience Whale Observation Deck in Osaka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $485 myself. **H**<br>I'll share a room with Oskar, but with separate beds. **H**<br>I need a window seat. **H**<br>I won't stay at any Halden hotel. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H** |

### Group B

| Traveller | Requirements |
|---|---|
| Malik (26, 4 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.3. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $675 myself. **H**<br>I want my own room. **H**<br>We need a car in Fukuoka. **H**<br>I need a window seat. **H** |
| Yara (33, 4 preferences) | In Fukuoka, I need a hotel with surveillance cameras. **N**<br>In Fukuoka, every place we visit needs high-speed wi-fi. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $680 myself. **H**<br>I want my own room. **H**<br>I won't go to Musee des Figures Fukuoka in Fukuoka. **H**<br>I need an aisle seat. **H** |
| Rosa (30, 4 preferences) | In Fukuoka, I need a hotel with parking. **N**<br>On the flight from Fukuoka to Seoul, I can't leave before 18:30. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $685 myself. **H**<br>I want my own room. **H**<br>We must visit Nikko Heritage Cultural Tour | Nikko Toshogu Shrine, Kegon Falls, Shinkyo Bridge, and Akechidaira Ropeway in Fukuoka. **H** |
| Theo (40, 4 preferences) | In Fukuoka, every place we visit needs group tours. **N**<br>In Fukuoka, the car has to be a Convertible. **N**<br>I won't go to Fukuoka Modern Art Gallery in Fukuoka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $690 myself. **H**<br>I want my own room. **H**<br>In Fukuoka we have to visit a historic site. **H** |

### Group C

| Traveller | Requirements |
|---|---|
| Hana (26, 5 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, no museums or galleries for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $540 myself. **H**<br>Elena and I will share a double room. **H**<br>We must visit Naha Suma Ocean Discovery Center in Naha. **H**<br>In Naha, the hotel has to be rated at least 7.5. **H** |
| Elena (25, 4 preferences) | In Naha, I need a hotel with lockers. **N**<br>I won't go to Kouri Ocean View Observation Deck in Naha. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $545 myself. **H**<br>Hana and I will share a double room. **H**<br>In Naha we have to visit a park or nature spot. **H**<br>In Naha, the hotel has to be rated at least 6.5. **H** |
| Noor (14, 4 preferences) | In Naha, I need a hotel with elevators. **N**<br>On the flight from Naha to Seoul, I can't leave before 16:30. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $550 myself. **H**<br>Ana and I will share a double room. **H**<br>I won't go to Naha Oceanic View Aquarium in Naha. **H**<br>In Naha we have to visit a park or nature spot. **H** |
| Ana (9, 4 preferences) | I won't go to Naha Ocean Discovery Center in Naha. **N**<br>In Naha, no historic sites for me. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $555 myself. **H**<br>Noor and I will share a double room. **H**<br>I need an aisle seat. **H**<br>In Naha, I need a hotel with sunrise calls. **H** |

### Group D

| Traveller | Requirements |
|---|---|
| Ugo (53, 4 preferences) | In Osaka, the car needs late pick-up service. **N**<br>I won't go to Ninja Adventure at Namba Plaza in Osaka. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $610 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>In Osaka, every place we visit needs elevators. **H** |
| Mina (28, 4 preferences) | In Osaka, the car needs advanced driving assistance systems. **N**<br>On the flight from Osaka to Hong Kong, I can't leave before 10:45. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $615 myself. **H**<br>I want my own room. **H**<br>We must visit AquaVision Art Gallery in Osaka in Osaka. **H** |
| Ines (59, 4 preferences) | In Osaka, the car has to be a Luxury. **N**<br>In Osaka, no historic sites for me. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $620 myself. **H**<br>I want my own room. **H**<br>On the flight from Hong Kong to Osaka, we have to leave by 21:00. **H**<br>I won't stay at any Kestrel hotel. **H** |
| Leo (45, 4 preferences) | In Osaka, every place we visit has to be rated at least 4.1. **N**<br>I won't go to Bios Hill Adventure + ANSA Resort Culinary Experience in Osaka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $625 myself. **H**<br>I want my own room. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H**<br>I need an aisle seat. **H** |

### Group E

| Traveller | Requirements |
|---|---|
| Ravi (49, 4 preferences) | In Fukuoka, the car has to be an EV. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.3. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $395 myself. **H**<br>Tess and I will share a double room. **H**<br>We need a car in Fukuoka. **H**<br>I won't go to Fukuoka Cultural Lantern Festival in Fukuoka. **H** |
| Tess (26, 5 preferences) | In Fukuoka, the car needs advanced driving assistance systems. **N**<br>I won't go to Fukuoaka SeaLife Center in Fukuoka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $400 myself. **H**<br>Ravi and I will share a double room. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H**<br>I won't stay at any Aurelia hotel. **H** |
| Alma (10, 4 preferences) | In Fukuoka, every place we visit needs self-guided tours. **N**<br>In Fukuoka, every place we visit needs food markets. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $405 myself. **H**<br>Lars and I will share a double room. **H**<br>We must visit Sky Bus Fukuoka｜Double-Decker Open-Air Sightseeing Tour in Fukuoka. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H** |
| Lars (15, 5 preferences) | In Fukuoka, the car needs airport safe waiting areas. **N**<br>On the flight from Tokyo to Fukuoka, I can't leave before 21:30. **N**<br>No theme parks for me. **H**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $410 myself. **H**<br>Alma and I will share a double room. **H**<br>In Fukuoka, the hotel has to be rated at least 7.5. **H**<br>In Fukuoka, every place we visit has to be rated at least 3.8. **H** |

### Group F

| Traveller | Requirements |
|---|---|
| Aiko (58, 5 preferences) | In Naha, the car has to be a Compact. **N**<br>In Naha, no historic sites for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $550 myself. **H**<br>Yusuf and I will share a double room. **H**<br>We must visit Nago Tropical Fruit Garden in Naha. **H**<br>In Naha, I need a hotel with at least 3 stars. **H** |
| Yusuf (36, 4 preferences) | In Naha, every place we visit has to be rated at least 4.2. **N**<br>I won't go to Naha Seafood Tenth Dishes Tatsura in Naha. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $555 myself. **H**<br>Aiko and I will share a double room. **H**<br>We need a car in Naha. **H**<br>In Naha, I need a hotel with high-speed wi-fi. **H** |
| Daniel (11, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>I won't go to Kiyotsukyo Valley Mirror Pond Tour & Entrance Pass in Naha. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $560 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Quillon hotel. **H**<br>In Naha, I need a hotel with at least 2.5 stars. **H**<br>In Naha, every place we visit has to be rated at least 4.1. **H** |
| Idris (13, 4 preferences) | In Naha, the car needs chauffeured car. **N**<br>In Naha, no museums or galleries for me. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $565 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with at least 3 stars. **H**<br>In Naha, I need a hotel with lockers. **H** |

### Group G

| Traveller | Requirements |
|---|---|
| Gus (43, 4 preferences) | In Osaka, the car needs first-class car. **N**<br>I won't go to Osaka Dinosaur Discovery Center in Osaka. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $465 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with breakfast with dietary options. **H** |
| Chen (31, 5 preferences) | In Osaka, every place we visit has to be rated at least 4.3. **N**<br>In Osaka, every place we visit needs benches/rest areas. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $470 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>We must visit Osaka Kansai Cultural Lantern Experience in Osaka. **H**<br>I need a window seat. **H** |
| Farah (55, 4 preferences) | In Osaka, the car has to be a Sedan. **N**<br>In Osaka, no historic sites for me. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $475 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with at least 2.5 stars. **H**<br>I won't go to Osaka Marine Life Observation Center in Osaka. **H** |
| Nils (32, 4 preferences) | In Osaka, the car needs remote shoots. **N**<br>I won't go to Osaka Riverside Boat Tour in Osaka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $480 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Easyrest Inn hotel. **H**<br>In Osaka, I need a hotel with high-speed wi-fi. **H** |

### Group H

| Traveller | Requirements |
|---|---|
| Quinn (36, 5 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>In Fukuoka, every place we visit needs sunset cruises. **N**<br>In Fukuoka, no museums or galleries for me. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $645 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H**<br>We must visit Fukuoka Green Heritage Park in Fukuoka. **H** |
| Grace (48, 5 preferences) | In Fukuoka, the hotel has to be rated at least 9. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **N**<br>I won't go to Oceanic Adventure Uminonakamichi in Fukuoka. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $650 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with gym. **H**<br>I won't stay at any Halden hotel. **H** |
| Jonas (52, 5 preferences) | In Fukuoka, I need a hotel with breakfast with dietary options. **N**<br>On the flight from Hong Kong to Fukuoka, I can't leave before 09:45. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $655 myself. **H**<br>I want my own room. **H**<br>I won't go to Kujukushima Botanical & Wildlife Park Mori Kirara in Fukuoka. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H** |
| Ivy (57, 4 preferences) | I can't leave before 4 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $660 myself. **H**<br>I want my own room. **H**<br>We must visit Fukuoka Green Heritage Park in Fukuoka. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H**<br>I won't stay at any Halden hotel. **H**<br>In Fukuoka, I need a hotel with gym. **H** |

### Group I

| Traveller | Requirements |
|---|---|
| Pedro (38, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>On the flight from Naha to Shanghai, I can't leave before 16:30. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $465 myself. **H**<br>I'll share a room with Xenia, but with separate beds. **H**<br>We need a car in Naha. **H**<br>I need a window seat. **H**<br>In Naha, every place we visit has to be rated at least 4.1. **H** |
| Nadia (35, 4 preferences) | In Naha, the car needs guide/driver package. **N**<br>On the flight from Shanghai to Naha, I can't leave before 11:00. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $470 myself. **H**<br>I'll share a room with Ahmed, but with separate beds. **H**<br>In Naha, every place we visit has to be rated at least 4.1. **H**<br>In Naha we have to visit a historic site. **H** |
| Xenia (50, 5 preferences) | I won't go to Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island in Naha. **N**<br>I won't go to Naha Ukiyo-e Art Gallery in Naha. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $475 myself. **H**<br>I'll share a room with Pedro, but with separate beds. **H**<br>In Naha, every place we visit has to be rated at least 4. **H**<br>I need a window seat. **H**<br>In Naha we have to visit a park or nature spot. **H** |
| Ahmed (38, 4 preferences) | In Naha, the car has to be a Compact. **N**<br>I won't go to Naha Miyako Submarine Sanctuary in Naha. **N**<br>No theme parks for me. **H**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $480 myself. **H**<br>I'll share a room with Nadia, but with separate beds. **H**<br>I need a window seat. **H** |

### Group J

| Traveller | Requirements |
|---|---|
| Diego (29, 5 preferences) | In Osaka, the hotel has to be rated at least 9.2. **N**<br>In Osaka, every place we visit needs high-speed wi-fi. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $630 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H**<br>In Osaka, I need a hotel with breakfast with dietary options. **H** |
| Paolo (52, 5 preferences) | In Osaka, I need a hotel with parking. **N**<br>I won't go to Harukas 300 Skydeck Experience in Osaka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $635 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>On the flight from Osaka to Hong Kong, I can't leave before 07:00. **H**<br>In Osaka, the hotel has to be rated at least 6.5. **H** |
| Henrik (52, 5 preferences) | In Osaka, every place we visit needs parking. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $640 myself. **H**<br>I want my own room. **H**<br>On the flight from Osaka to Hong Kong, we have to leave by 19:00. **H**<br>I need an aisle seat. **H**<br>In Osaka, the car needs airport safe waiting areas. **H** |
| Dana (56, 5 preferences) | In Osaka, I need a hotel with at least 4 stars. **N**<br>In Osaka, the car has to be a Convertible. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $645 myself. **H**<br>I want my own room. **H**<br>We must visit Osaka Skyview Spire in Osaka. **H**<br>I won't stay at any Easyrest Inn hotel. **H**<br>On the flight from Osaka to Hong Kong, we have to leave by 19:00. **H** |

### Group K

| Traveller | Requirements |
|---|---|
| Vik (50, 5 preferences) | On the flight from Fukuoka to Tokyo, I can't leave before 19:30. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.1. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $435 myself. **H**<br>I'll share a room with Clara, but with separate beds. **H**<br>We must visit Sky Bus Fukuoka｜Double-Decker Open-Air Sightseeing Tour in Fukuoka. **H**<br>I won't stay at any Cobalt Stay hotel. **H**<br>In Fukuoka, I need a hotel with at least 3 stars. **H** |
| Hugo (51, 5 preferences) | In Fukuoka, I need a hotel with at least 3.5 stars. **N**<br>I won't go to Fukuoka Sky Tower Observation Deck in Fukuoka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $440 myself. **H**<br>I'll share a room with Laura, but with separate beds. **H**<br>In Fukuoka, the hotel has to be rated at least 7.5. **H**<br>In Fukuoka, every place we visit has to be rated at least 4. **H**<br>I won't stay at any Lotus Lane hotel. **H** |
| Clara (44, 5 preferences) | In Fukuoka, the hotel has to be rated at least 9.4. **N**<br>I won't go to Kairakuen Central Park in Fukuoka. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $445 myself. **H**<br>I'll share a room with Vik, but with separate beds. **H**<br>On the flight from Tokyo to Fukuoka, I can't leave before 10:00. **H**<br>In Fukuoka, I need a hotel with 24-hour front desk. **H** |
| Laura (46, 5 preferences) | In Fukuoka, I need a hotel with photography services/packages. **N**<br>I won't go to Senshu Night Sky Observation Spot in Fukuoka. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $450 myself. **H**<br>I'll share a room with Hugo, but with separate beds. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H**<br>I won't stay at any Kestrel hotel. **H**<br>In Fukuoka we have to visit a museum or gallery. **H** |

### Group L

| Traveller | Requirements |
|---|---|
| Hiro (40, 5 preferences) | In Naha, every place we visit has to be rated at least 4. **N**<br>In Naha, no historic sites for me. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $445 myself. **H**<br>Boris and I will share a double room. **H**<br>We must visit Naha Wildlife & Cultural Hub in Naha. **H**<br>I need a window seat. **H** |
| Boris (33, 5 preferences) | In Naha, the car needs guide/driver package. **N**<br>In Naha, every place we visit needs self-guided tours. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $450 myself. **H**<br>Hiro and I will share a double room. **H**<br>We need a car in Naha. **H**<br>In Naha, every place we visit has to be rated at least 3.7. **H**<br>I need a window seat. **H** |
| Kenji (35, 5 preferences) | In Naha, the car needs airport safe waiting areas. **N**<br>I won't go to Ishikawa Auto Heritage Center in Naha. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $455 myself. **H**<br>Nico and I will share a double room. **H**<br>I need a window seat. **H**<br>On the flight from Naha to Hong Kong, we have to leave by 19:00. **H**<br>In Naha we have to visit a park or nature spot. **H** |
| Nico (46, 5 preferences) | In Naha, the car has to be a Wagon. **N**<br>I won't go to Yachiyo Rose Garden in Naha. **N**<br>I have to be back by 9 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want to take it easy: one or two visits, four hours at most. **H**<br>I can spend at most $460 myself. **H**<br>Kenji and I will share a double room. **H**<br>I need an aisle seat. **H**<br>On the flight from Hong Kong to Naha, I can't leave before 07:00. **H**<br>In Naha, every place we visit has to be rated at least 3.8. **H** |

### Group M

| Traveller | Requirements |
|---|---|
| Marco (45, 5 preferences) | In Osaka, the car needs advanced driving assistance systems. **N**<br>On the flight from Seoul to Osaka, I can't leave before 12:15. **N**<br>I won't go to Dotonbori Lantern Festival Market in Osaka. **N**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $460 myself. **H**<br>I want my own room. **H**<br>We need a car in Osaka. **H**<br>In Osaka we have to visit a historic site. **H** |
| Zoe (59, 5 preferences) | In Osaka, the car needs late pick-up service. **N**<br>In Osaka, no museums or galleries for me. **N**<br>I won't go to Osaka Citadel Experience in Osaka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $465 myself. **H**<br>I want my own room. **H**<br>In Osaka, I need a hotel with parking. **H**<br>I need an aisle seat. **H** |
| Uma (41, 4 preferences) | In Osaka, the car has to be a Luxury. **N**<br>In Osaka, every place we visit has to be rated at least 4.2. **N**<br>No theme parks for me. **H**<br>I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $470 myself. **H**<br>I want my own room. **H**<br>I need an aisle seat. **H** |
| Cyrus (33, 4 preferences) | I can't leave before 4 October 2027. **H**<br>We can't drop Osaka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $475 myself. **H**<br>I want my own room. **H**<br>In Osaka we have to visit a historic site. **H**<br>In Osaka, I need a hotel with parking. **H**<br>We need a car in Osaka. **H**<br>I won't go to Dotonbori Lantern Festival Market in Osaka. **H** |

### Group N

| Traveller | Requirements |
|---|---|
| Rhea (56, 4 preferences) | In Fukuoka, the hotel has to be rated at least 9.2. **N**<br>In Fukuoka, every place we visit has to be rated at least 4.2. **N**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $710 myself. **H**<br>I want my own room. **H**<br>I need a window seat. **H**<br>We must visit Fukuoka Science and Innovation Center in Fukuoka. **H** |
| Mateo (47, 4 preferences) | In Fukuoka, every place we visit needs bar. **N**<br>On the flight from Fukuoka to Seoul, I can't leave before 21:00. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $715 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, I need a hotel with at least 2.5 stars. **H**<br>In Fukuoka we have to visit a historic site. **H** |
| Fiona (26, 4 preferences) | In Fukuoka, I need a hotel with lockers. **N**<br>In Fukuoka, every place we visit needs scenic spots. **N**<br>No theme parks for me. **H**<br>I can't leave before 3 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $720 myself. **H**<br>I want my own room. **H**<br>On the flight from Seoul to Fukuoka, we have to leave by 21:00. **H** |
| Tomas (43, 5 preferences) | In Fukuoka, I need a hotel with at least 4 stars. **N**<br>I won't go to Orizuru Skyview Observation Point in Fukuoka. **N**<br>I have to be back by 8 October 2027. **H**<br>We can't drop Fukuoka; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $725 myself. **H**<br>I want my own room. **H**<br>In Fukuoka, the hotel has to be rated at least 6.5. **H**<br>I won't stay at any Halden hotel. **H**<br>In Fukuoka, I need a hotel with parking. **H** |

### Group O

| Traveller | Requirements |
|---|---|
| Delia (58, 4 preferences) | In Naha, the hotel has to be rated at least 9. **N**<br>On the flight from Seoul to Naha, I can't leave before 12:45. **N**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $730 myself. **H**<br>I want my own room. **H**<br>We must visit Naha Cultural Heritage and Sports Center in Naha. **H**<br>In Naha, I need a hotel with gym. **H** |
| Amara (39, 5 preferences) | In Naha, I need a hotel with business center. **N**<br>In Naha, every place we visit has to be rated at least 4.2. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $735 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with at least 3 stars. **H**<br>I won't stay at any Halden hotel. **H**<br>I need an aisle seat. **H** |
| Mei (15, 4 preferences) | In Naha, I need a hotel with at least 4 stars. **N**<br>In Naha, every place we visit needs private tours. **N**<br>No theme parks for me. **H**<br>I can't leave before 5 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $740 myself. **H**<br>I want my own room. **H**<br>I won't stay at any Kestrel hotel. **H** |
| Carlos (13, 5 preferences) | I won't go to Kawasaki Marine Discovery Center in Naha. **N**<br>I won't go to Neo Green Oasis Naha in Naha. **N**<br>I have to be back by 10 October 2027. **H**<br>We can't drop Naha; it has to stay in the trip. **H**<br>On the days we're not flying, we want about half the day out: four to six hours of visits. **H**<br>I can spend at most $745 myself. **H**<br>I want my own room. **H**<br>In Naha, I need a hotel with at least 3 stars. **H**<br>I need a window seat. **H**<br>In Naha, every place we visit has to be rated at least 3.8. **H** |


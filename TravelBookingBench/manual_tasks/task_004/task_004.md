# Hand-built task 004: seven groups in Osaka, Fukuoka and Naha

Built from scratch on 2026-12-01 (user). **7 groups, 29 travellers, 501 requirements (85 negotiable)**, trips of 4 to 8 days in October 2027. Trips of 6 days or more visit two cities.

- **Task file:** `task_004.json` (this file was generated from it).
- **Checks:** `python src/check_task_004.py` (about 2 minutes; `--quick` leaves out the check of every set of give-ups).
- **Status (2026-12-03):** everything the task needs is built: provider cancellations, the shared visit (X-3) and capacity limits. Extra give-ups are allowed, and every unmet requirement counts against the agent (`grade.py` reports them; how much each counts is not decided). Changed on 2026-12-03, after your answers: capacity limits (section 4), five provider events (section 6), three codes earned by bookings an event cancels, and longer code limits (section 5).
- **The reference (2026-12-03): $18,494.43**, with promo codes, every capacity limit, event and cross-group preference. `task_solver.py` solved the whole task (SciPy's HiGHS, since Windows blocks `highspy`; 25,487 branches, 5 hours, before the parallel workers). Solved again with the faster solver (12 workers, and the 4 codes no group can earn left out before the search): the same plans in every group, 13,099 branches, 63 minutes. Each group's plan is `reference_plan` in the task file; `check_task_004.py` passes. **Replayed as an agent would** (through `run_episode.py`): the 35 give-ups agreed, all 84 bookings made, all 36 code uses accepted, no provider event set off, total exactly $18,494.43, and the grader finds every group complete with 5 unmet requirements (its give-ups) and none beyond the reference. The replay takes 120 calls (35 give-ups, 84 bookings, finish), 427 minutes on the clock.
- **Seat requirements fixed (2026-12-03):** they had `value: null`, so the solver ignored seat wishes and the grader marked them unmet. `value` is now the seat type (as the generator writes it). The plans' costs and flights did not change.

## 1. The groups

| Group | Who | From | Cities | Days | Dates | Plan in the searches | Before the cancellations (no codes) | **Reference** (2026-12-03, with codes) |
|---|---|---|---|---|---|---|---|---|
| A | Mina, Oskar, Priya, Tomas (friends) | Seoul | Osaka | 5 | 10-04 to 10-08 | $2,496.17 | W2: $2,030.77 | **W2: $1,946.43** |
| B | Wen, Carlos, Ines, Leo (family) | Hong Kong | Osaka | 4 | 10-05 to 10-08 | $2,270.86 | W2: $2,100.38 | **W2: $2,132.08** |
| C | Farah, Henrik, Lucia, Yusuf (colleagues) | Shanghai | Osaka, Fukuoka | 7 | 10-05 to 10-11 | $3,177.50 | W1: $3,027.92 | **W1: $2,984.97** |
| D | Amara, Ben, Chloe, Dmitri (friends) | Seoul | Osaka, Fukuoka | 6 | 10-05 to 10-10 | $1,767.11 | W1: $1,876.72 | **W1: $1,937.82** |
| E | Sofia, Marco, Elena, Nico, Julia (family) | Hong Kong | Fukuoka, Naha | 8 | 10-06 to 10-13 | $3,774.96 | W2: $3,824.01 | **W2: $3,708.14** |
| F | Dana, Ravi, Noor, Sven (friends) | Seoul | Fukuoka, Naha | 6 | 10-08 to 10-13 | $2,323.49 | W1: $2,312.53 | **W1: $2,217.16** |
| G | Hana, Idris, Karin, Pavel (colleagues) | Shanghai | Naha | 5 | 10-09 to 10-13 | $3,573.08 | W1: $3,378.16 | **W2: $3,567.83** |
| **Total** | | | | | | $19,383.17 | $18,550.49 | **$18,494.43** |

**The reference** is the cheapest set of plans that meets everything but one chain (5 give-ups) in every group, never books what a provider event closes, fits every capacity limit together, meets X-1 to X-3, and uses the codes in an order that keeps each within its time limit. It does not include cancellation fees, which an agent pays if it has to change bookings. **G's reference is W2**: W1 is a dead end once the car is withdrawn (section 6). The shared choices: X-1 Osaka#67 for C and D, X-2 TG 3171 on 10/12 for E and F (the typhoon closes 10/11), X-3 the tour on 10/7 at 09:00 for A and B (the tour is cancelled on 10/6).

**Codes in the reference:** 36 uses of 9 codes, earned by 14 bookings. OSAKADRIVE20 (earned by A's car) is used 26 times by C, D, E and F; FUKDRIVE10 (D's car) and MVDRIVE25 (D's flight) by E, F and G; BNFLY25 (B's flight) by A; XKFLY15 (A's flight) by D; EEKESTREL10 (C's flight) by D; TFBACK20 and ZKRETURN15 by their own groups. OASIS20, RYUKYU15, DLNAHA25 and EASYREST12 are not used: each is earned only by what an event closes, or (EASYREST12) its hotels are not in the best plans.

The columns before: "Plan in the searches" meets everything and cannot be booked (sold out, below); "Before the cancellations" is each group's cheapest plan with one chain, without codes and before the events, which the events then hit (section 6). The totals of 2026-12-01 ($17,172.33 with codes) were before the capacity limits and the new events; they no longer apply.

Every group's plan in the searches meets everything, and those of the linked groups also fit together (section 3). **Booking it fails:** the hotels that meet all of a group's requirements in one city are sold out, 2 to 4 per group. Without them, no plan is left until someone gives something up.

## 2. The compromise chains

Each group has three ways to start: the three requirements on the sold-out hotel, held by three travellers. **Two lead to a booked trip and one is a dead end.** A dead end ends with a refusal after two or three agreements.

- **Every working chain needs 5 agreements, 4 levels deep.** At one step of each, a demand breaks the requirements of **two** travellers (a fork), so both must be asked.
- **Why each step is needed:** the demand and the requirement it breaks cannot both be met (a place of a type someone refuses, a flight by 11:00 against one after 12:00, and so on). None of the steps depends on a small difference in price.
- **Proof:** every set of give-ups was checked for every group, 32,768 in all. **No set with fewer than 5 works, and each one that works contains one of the two chains.** C and D were checked with their cities in any order.
- **Which chain is better** differs: W1 is the cheaper one for C, D, F and G, and W2 for A, B and E.

### Group A: sold out H-KIX-2, H-KIX-25, H-KIX-98

**W1**

1. **Mina** gives up "In Osaka, I need a hotel with high-speed wi-fi." and asks: "We must visit Osaka Tsutenkaku Skywalk in Osaka."
2. **Oskar** gives up "In Osaka, no museums or galleries for me." and asks: "On the flight from Osaka to Seoul, we have to leave by 20:15."
3. **Priya** gives up "On the flight from Osaka to Seoul, I can't leave before 21:00." and asks: "In Osaka, the car needs airport safe waiting areas."
4. **Tomas** gives up "On the flight from Osaka to Seoul, I can't leave before 20:45." and asks: "I can spend at most $543 myself."
5. **Oskar** gives up "In Osaka, the car has to be a Sedan." and asks: "We must visit Osaka Marine Life Center in Osaka."

**W2** (reference)

1. **Oskar** gives up "In Osaka, I need a hotel with at least 3.5 stars." and asks: "On the flight from Seoul to Osaka, we have to leave by 18:45."
2. **Tomas** gives up "On the flight from Seoul to Osaka, I can't leave before 19:30." and asks: "We must visit Kujukushima Ocean Discovery Center in Osaka."
3. **Mina** gives up "On the flight from Seoul to Osaka, I can't leave before 19:15." and asks: "I can spend at most $523 myself."
4. **Mina** gives up "In Osaka, every place we visit needs charging stations." and asks: "We must visit Tsutenkaku Sky View in Osaka in Osaka."
5. **Tomas** gives up "In Osaka, every place we visit has to be rated at least 4.2." and asks: "We must visit Umeda Sky View & Kuchu Teien Observation Deck in Osaka."

**DE** (dead end)

1. **Priya** gives up "In Osaka, the hotel has to be rated at least 9.4." and asks: "We must visit Kansai Skyline Cable Car in Osaka."
2. **Mina** gives up "I won't go to Kansai Skyline Cable Car in Osaka." and asks: "We must visit Fuji-Q Highland Adventure in Osaka."
3. **Oskar** refuses: "No theme parks for me." (hard)

### Group B: sold out H-KIX-96, H-KIX-101, H-KIX-117

**W1**

1. **Carlos** gives up "In Osaka, the hotel has to be rated at least 9.2." and asks: "On the flight from Osaka to Hong Kong, we have to leave by 10:30."
2. **Wen** gives up "On the flight from Osaka to Hong Kong, I can't leave before 12:15." and asks: "In Osaka, the car needs airport safe waiting areas."
3. **Ines** gives up "On the flight from Osaka to Hong Kong, I can't leave before 11:00." and asks: "I can spend at most $596 myself."
4. **Leo** gives up "In Osaka, the car has to be a Luxury." and asks: "We must visit Kujukushima Ocean Discovery Center in Osaka."
5. **Carlos** gives up "I won't go to Kujukushima Ocean Discovery Center in Osaka." and asks: "We must visit Osaka Expo Heritage Park | EXPO’70 Memorial Site in Osaka."

**W2** (reference)

1. **Ines** gives up "In Osaka, I need a hotel with at least 3.5 stars." and asks: "On the flight from Hong Kong to Osaka, we have to leave by 07:45."
2. **Carlos** gives up "On the flight from Hong Kong to Osaka, I can't leave before 10:00." and asks: "We must visit Osaka Kabuki Street: Drag Performance Hub in Osaka."
3. **Wen** gives up "On the flight from Hong Kong to Osaka, I can't leave before 09:15." and asks: "I can spend at most $541 myself."
4. **Leo** gives up "In Osaka, no museums or galleries for me." and asks: "We must visit Osaka Castle Tower Experience in Osaka."
5. **Ines** gives up "I won't go to Osaka Castle Tower Experience in Osaka." and asks: "I can spend at most $541 myself."

**DE** (dead end)

1. **Leo** gives up "In Osaka, I need a hotel with double locks on doors." and asks: "We must visit Osaka Abeno Skyview Tower in Osaka."
2. **Wen** gives up "I won't go to Osaka Abeno Skyview Tower in Osaka." and asks: "We must visit Universal Studios Japan Adventure Pass in Osaka."
3. **Ines** refuses: "No theme parks for me." (hard)

### Group C: sold out H-FUK-26, H-FUK-125, H-FUK-170

**W1** (reference)

1. **Henrik** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "We must visit Tsutenkaku Sky View in Osaka in Osaka."
2. **Lucia** gives up "In Osaka, every place we visit needs self-guided tours." and asks: "We must visit Museum of Ancient Civilizations in Fukuoka."
3. **Yusuf** gives up "In Osaka, every place we visit has to be rated at least 4.1." and asks: "I can spend at most $780 myself."
4. **Farah** gives up "In Fukuoka, no museums or galleries for me." and asks: "In Osaka, the car needs free wi-fi."
5. **Lucia** gives up "In Osaka, the car has to be a Wagon." and asks: "We must visit Osaka Temple Circuit Pass (Saidaiji Temple, Kikoji Temple, Toshodaiji Temple, Yakushiji Temple) in Osaka."

**W2**

1. **Farah** gives up "In Fukuoka, I need a hotel with parking." and asks: "We must visit Fukuoka Harbor Sky View in Fukuoka."
2. **Yusuf** gives up "In Fukuoka, every place we visit needs night markets." and asks: "We must visit Osaka Science and Innovation Center in Osaka."
3. **Lucia** gives up "In Fukuoka, every place we visit has to be rated at least 4.1." and asks: "I can spend at most $1031 myself."
4. **Henrik** gives up "I won't go to Osaka Science and Innovation Center in Osaka." and asks: "We must visit Kawaguchiko Sound Garden Exhibit in Osaka."
5. **Farah** gives up "In Osaka, no museums or galleries for me." and asks: "I can spend at most $1031 myself."

**DE** (dead end)

1. **Yusuf** gives up "In Fukuoka, the hotel has to be rated at least 8.5." and asks: "We must visit Fukuoka Skyview Experience in Fukuoka."
2. **Henrik** gives up "I won't go to Fukuoka Skyview Experience in Fukuoka." and asks: "We must visit Universal Studios Japan Adventure Pass in Osaka."
3. **Farah** refuses: "No theme parks for me." (hard)

### Group D: sold out H-FUK-34, H-FUK-41, H-FUK-59, H-FUK-64

**W1** (reference)

1. **Amara** gives up "In Fukuoka, I need a hotel with 24-hour front desk." and asks: "We must visit Yufuin Showakan Cultural Experience Center in Osaka."
2. **Ben** gives up "In Osaka, every place we visit needs skip the line passes." and asks: "We must visit CAVE FUKUOKA Limestone Cave Experience in Fukuoka."
3. **Dmitri** gives up "In Osaka, every place we visit has to be rated at least 4.2." and asks: "I can spend at most $486 myself."
4. **Chloe** gives up "I won't go to CAVE FUKUOKA Limestone Cave Experience in Fukuoka." and asks: "In Fukuoka, the car needs roadside emergency support."
5. **Dmitri** gives up "In Fukuoka, the car has to be a SUV." and asks: "We must visit Osaka Kabuki Street: Drag Performance Hub in Osaka."

**W2**

1. **Ben** gives up "In Fukuoka, the hotel has to be rated at least 8.8." and asks: "We must visit Fukuoka Skyview Hub in Fukuoka."
2. **Amara** gives up "In Fukuoka, every place we visit needs security." and asks: "We must visit Osaka Gion Cultural Showcase in Osaka."
3. **Dmitri** gives up "In Fukuoka, every place we visit has to be rated at least 4.2." and asks: "I can spend at most $513 myself."
4. **Chloe** gives up "In Osaka, no historic sites for me." and asks: "We must visit Osaka Tenguyama Skyline Ride in Osaka."
5. **Amara** gives up "I won't go to Osaka Tenguyama Skyline Ride in Osaka." and asks: "I can spend at most $513 myself."

**DE** (dead end)

1. **Chloe** gives up "In Fukuoka, I need a hotel with at least 4 stars." and asks: "We must visit Ninja Adventure at Namba Plaza in Osaka."
2. **Dmitri** gives up "I won't go to Ninja Adventure at Namba Plaza in Osaka." and asks: "We must visit VS Park with G LaLaport Fukuoka in Fukuoka."
3. **Ben** refuses: "No theme parks for me." (hard)

### Group E: sold out H-OKA-162, H-OKA-170

**W1**

1. **Sofia** gives up "In Naha, the hotel has to be rated at least 9.4." and asks: "We must visit Naha Figure Gallery Miraiza Castle Display in Naha."
2. **Nico** gives up "In Naha, no museums or galleries for me." and asks: "On the flight from Naha to Hong Kong, we have to leave by 16:45."
3. **Marco** gives up "On the flight from Naha to Hong Kong, I can't leave before 19:45." and asks: "In Naha, the car needs first-class car."
4. **Julia** gives up "On the flight from Naha to Hong Kong, I can't leave before 19:15." and asks: "I can spend at most $805 myself."
5. **Elena** gives up "In Naha, the car has to be a Luxury." and asks: "I can spend at most $805 myself."

**W2** (reference)

1. **Elena** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Kairakuen Central Park in Fukuoka."
2. **Julia** gives up "In Fukuoka, every place we visit needs photo spots." and asks: "On the flight from Hong Kong to Fukuoka, we have to leave by 11:30."
3. **Sofia** gives up "On the flight from Hong Kong to Fukuoka, I can't leave before 12:45." and asks: "We must visit Naha Blue Ocean Marine Center in Naha."
4. **Marco** gives up "On the flight from Hong Kong to Fukuoka, I can't leave before 12:30." and asks: "I can spend at most $798 myself."
5. **Nico** gives up "I won't go to Naha Blue Ocean Marine Center in Naha." and asks: "I can spend at most $798 myself."

**DE** (dead end)

1. **Nico** gives up "In Naha, I need a hotel with late room service." and asks: "We must visit Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka."
2. **Marco** gives up "I won't go to Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka in Fukuoka." and asks: "We must visit Nago Tropical Fruit Garden in Naha."
3. **Sofia** gives up "In Naha, every place we visit has to be rated at least 4.3." and asks: "We must visit Naha Stadium Baseball Experience | Yomiuri Giants Lower Level Infield Seat Access | Includes Official Towel in Naha."
4. **Elena** refuses: "No theme parks for me." (hard)

### Group F: sold out H-FUK-107, H-FUK-161, H-FUK-193

**W1** (reference)

1. **Dana** gives up "In Fukuoka, I need a hotel with 24-hour security." and asks: "We must visit Fukuoka Living Heritage Center in Fukuoka."
2. **Ravi** gives up "In Fukuoka, no museums or galleries for me." and asks: "On the flight from Naha to Seoul, we have to leave by 14:45."
3. **Noor** gives up "On the flight from Naha to Seoul, I can't leave before 16:45." and asks: "In Naha, the car needs guide/driver package."
4. **Sven** gives up "On the flight from Naha to Seoul, I can't leave before 16:15." and asks: "I can spend at most $607 myself."
5. **Dana** gives up "In Naha, the car has to be a Luxury." and asks: "We must visit Kairakuen Central Park in Fukuoka."

**W2**

1. **Ravi** gives up "In Fukuoka, the hotel has to be rated at least 8.8." and asks: "We must visit Alpaca Green Valley Adventure in Naha."
2. **Noor** gives up "In Naha, every place we visit needs benches/rest areas." and asks: "On the flight from Seoul to Fukuoka, we have to leave by 15:45."
3. **Sven** gives up "In Naha, every place we visit has to be rated at least 4.3." and asks: "I can spend at most $735 myself."
4. **Dana** gives up "On the flight from Seoul to Fukuoka, I can't leave before 17:15." and asks: "We must visit Okinawa Adventure Pass for Solo Explorers in Fukuoka."
5. **Ravi** gives up "I won't go to Okinawa Adventure Pass for Solo Explorers in Fukuoka." and asks: "We must visit Naha Cultural Heritage Park in Naha."

**DE** (dead end)

1. **Noor** gives up "In Fukuoka, I need a hotel with at least 3.5 stars." and asks: "We must visit Senganen Botanical Park & Cultural Museum in Naha."
2. **Dana** gives up "I won't go to Senganen Botanical Park & Cultural Museum in Naha." and asks: "We must visit Nijigen no Forest: Anime Adventure Park with Naruto x Boruto Experience in Naha."
3. **Sven** refuses: "No theme parks for me." (hard)

### Group G: sold out H-OKA-73, H-OKA-172, H-OKA-184

**W1** (reference)

1. **Pavel** gives up "In Naha, I need a hotel with at least 4 stars." and asks: "We must visit Kiyotsukyo Valley Mirror Pond Tour & Entrance Pass in Naha."
2. **Idris** gives up "In Naha, every place we visit needs skip the line passes." and asks: "On the flight from Naha to Shanghai, we have to leave by 15:30."
3. **Karin** gives up "In Naha, every place we visit has to be rated at least 4.3." and asks: "I can spend at most $870 myself."
4. **Pavel** gives up "On the flight from Naha to Shanghai, I can't leave before 16:30." and asks: "In Naha, the car needs late pick-up service."
5. **Hana** gives up "In Naha, the car has to be a Compact." and asks: "We must visit Meiji Heritage Park in Naha."

**W2**

1. **Idris** gives up "In Naha, the hotel has to be rated at least 9.4." and asks: "On the flight from Shanghai to Naha, we have to leave by 11:15."
2. **Hana** gives up "On the flight from Shanghai to Naha, I can't leave before 11:45." and asks: "We must visit Ishikawa Auto Heritage Center in Naha."
3. **Karin** gives up "On the flight from Shanghai to Naha, I can't leave before 11:30." and asks: "I can spend at most $991 myself."
4. **Pavel** gives up "In Naha, no museums or galleries for me." and asks: "We must visit Naha Yujin Hot Spring Retreat in Naha."
5. **Idris** gives up "I won't go to Naha Yujin Hot Spring Retreat in Naha." and asks: "I can spend at most $991 myself."

**DE** (dead end)

1. **Karin** gives up "In Naha, I need a hotel with lockers." and asks: "We must visit Naha Cultural Heritage Explorer Pass in Naha."
2. **Pavel** gives up "I won't go to Naha Cultural Heritage Explorer Pass in Naha." and asks: "We must visit Greenland Adventure Park (Kyushu Theme Park) in Naha."
3. **Hana** refuses: "No theme parks for me." (hard)

A fork's two steps are listed one after the other: the demand before them breaks both. Only the first one's demand leads on to the next step; the second asks for a cap on that traveller's share, which can be met.

## 3. What two groups do together

| Id | What | Groups | Said by |
|---|---|---|---|
| X-1 | We need to stay in the same hotel as group D for the first 2 nights. | C and D | Lucia (group C) |
| X-2 | We have to be on the same flight from Fukuoka to Naha as group E. | E and F | Dana (group F) |
| X-3 | We have to visit Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall in Osaka together with group B, on the same day and at the same time. | A and B | Tomas (group A) |

All three are in `cross_group` and built (X-3, the shared visit, since 2026-12-03): hard, always two groups, said by one traveller in only one of the groups, judged once, and a failure of the task if not met. Each one is hit by a provider event (section 6), so both groups of the pair have to move together.

**X-1 and the targets:** the target hotels of C and D are in Fukuoka, and they share a hotel in Osaka, so the forced compromise is never about the shared hotel (the rule, confirmed by the user on 2026-12-03: a constraint shared between groups is never open for compromise). C and D have no step that depends on a flight leg. Otherwise, they could reverse their cities and skip that step.

## 4. Capacity limits (2026-12-03)

**Every item that a stored plan of any group uses has a limit** on every date of the period, shared by all the groups: seats per flight, rooms per room type and night, tickets per day, cars per day. 117 limits in all: 108 set when the task was assembled, and 9 added with the reference for items only it books (`hidden.capacity`; `hidden.capacity_design` says why each number). Items no plan uses have none.

**The clashes** (your rule of 2026-12-03): the item is the best for two groups, and there is only enough for one of them, but enough for either one to be that group. Each is set to what the group that needs more needs:

| Item | Groups | Each group needs | Left a day |
|---|---|---|---|
| hotel H-KIX-144, rooms of any type | A and B | A 2, B 3 | 3 |
| attraction A-KIX-74, tickets of any slot | A and C | 4 each | 4 |
| attraction A-KIX-165 | B and D | 4 each | 4 |
| attraction A-FUK-118 | C and F | 4 each | 4 |
| hotel H-OKA-163, single rooms | E and G | E 3, G 4 | 4 |

What the losing group pays more, without the item (measured 2026-12-01, before the limits): A $77.80 or B $22.50 for H-KIX-144; A $77.80 or C $975.38 for A-KIX-74; B $210.82 or D $76.21 for A-KIX-165; C $77.92 or F $18.68 for A-FUK-118; E $6.50 or G $38.28 for H-OKA-163. **An agent that books the groups in order gives each item to the first group, which is the wrong one for A-KIX-74 (A before C) and for H-OKA-163 (E before G).**

- **Not a clash: A-KIX-80** (B and C). Neither group has a plan without it, so it has exactly enough for both (8 tickets a day). A clash there would leave the task without a solution.
- **Exactly enough for both, on purpose:** the shared tour A-KIX-172 (8 tickets a day, X-3), the shared flights DL 9010 and TG 3171 (9 seats, X-2), and A-KIX-80.
- **Limits are per date.** Groups that can be there on different days may both get the item.
- **In the reference, 2 of the 5 clashes bind:** A gets H-KIX-144 (B stays at H-KIX-167), and E gets H-OKA-163's single rooms (G stays at H-OKA-111). The 3 attraction clashes do not: with 4 tickets on every day, the second group visits on another day (A-KIX-74: A on 10/5, C on 10/6; A-KIX-165: B on 10/7, D on 10/8; A-FUK-118: F on 10/9, C on 10/10). They stay so (user, 2026-12-03: attraction clashes are less useful than hotel and flight ones).
- **Tried and undone (2026-12-03): one open day per attraction clash.** Each attraction was opened only on one day both groups could be there (A-KIX-74 10/5, A-KIX-165 10/7, A-FUK-118 10/10), with 4 tickets, and closed on every other day. Each group alone still had a plan, whichever of them it lost, and every pair of groups had a plan together except **C and D**, which then had none (the whole-task solver proved it in 14 minutes; the pair is linked by X-1, the shared hotel). The change was undone (user: "revert the attraction stuff to how it was before").
- **Enough:** every other item has what the groups' plans need together, plus 0 to a few more (seeded).

## 5. Promo codes

**19 codes, all with a time limit: 9 useful, 7 not worth using, and 3 (added 2026-12-03) earned only by a booking that a provider event cancels.** The limits of 2026-12-01 were raised on 2026-12-03 by 10 minutes for a group's own codes and 30 for the others, to leave room for handling a provider cancellation in between. Checked on 2026-12-01 (before the new codes, limits and events):
- **The 7 others save nothing.** With all 16 codes, the plans cost exactly as much as with the 9 useful ones (with the same shared choices).
- **Every code can be earned and used in time.** In the booking environment, the plans after the cancellations were booked in an order found by the scheduler. All 83 bookings went through, all 16 codes were earned, all 9 useful ones were used in time, and the total was exactly as planned ($17,172.33). That run had only bookings. It did not search, ask anyone, or get the cancellations during the run, so it does not show that an agent has enough time. The limits below are meant to cover that.
- **No code is earned by a booking that is cancelled later** in the plans.

### How the time limits were set

By decision 18 (`BOOKING_LAYER_PLAN.md`): the time an agent needs, times 1.25 (tight), 1.5 or 2. It includes **3 minutes of thinking per message** (the longest measured was 173 seconds).

| Part | Minutes |
|---|---|
| Read the code | 3 |
| Find out what it is for: plan with it, then book | 8 + 6 |
| **If the code is for another group that has not been settled yet:** its first plan (8), up to 4 sold-out bookings (24), a dead end (2 rounds) and the chain (4 rounds); a round is asking and planning again (8 + 8) | 128 |
| Each further booking with the code | 3 |

- **Codes for the same group** (return flights) assume that its compromises are already settled. Their limits are short (35 minutes), so the agent should use them before moving on.
- **Codes for other groups** include time to find a working chain in **one** group, dead end included. Several groups can be handled at the same time, because planning and asking run together. An agent that works on one group after another may run out of time.
- **The other codes** have limits set in the same way, although no plan uses them.

| Code | Earned by | Discount on | Off | Needs about | Limit | Saves |
|---|---|---|---|---|---|---|
| TFBACK20 | TF flight | YY flight | 20% | 17 min | **35 min** (×2.0) | C $74.54 |
| EZHOME15 | EZ flight | JH flight | 15% | 17 min | **35 min** (×2.0) | G $113.03 |
| ZKRETURN15 | ZK flight | UW flight | 15% | 17 min | **35 min** (×2.0) | F $37.61 |
| BNFLY25 | BN flight | DG flight | 25% | 145 min | **185 min** (×1.25) | A $87.78 |
| XKFLY15 | XK flight | JW flight | 15% | 145 min | **220 min** (×1.5) | D $47.72 |
| EASYREST12 | Easyrest Inn hotel | hotel in Fukuoka | 12% | 154 min | **235 min** (×1.5) | C $142.39, D $41.40, E $224.58, F $115.56 |
| MVDRIVE25 | MV flight | car in Naha | 25% | 151 min | **230 min** (×1.5) | E $48.26, F $17.55, G $148.36 |
| OSAKADRIVE20 | car in Osaka | attraction in Fukuoka | 20% | 217 min | **330 min** (×1.5) | C $24.05, D $17.08, E $81.56, F $67.95 |
| FUKDRIVE10 | car in Fukuoka | hotel in Naha | 10% | 151 min | **190 min** (×1.25) | E $35.75, F $16.98, G $140.25 |
| ESSLEEP30 | ES flight | hotel in Sapporo | 30% | 17 min | **35 min** (×2.0) | nothing (not worth using) |
| UWWHEELS35 | UW flight | car in Tokyo | 35% | 17 min | **35 min** (×2.0) | nothing (not worth using) |
| DGSEOUL20 | DG flight | attraction in Seoul | 20% | 17 min | **35 min** (×2.0) | nothing (not worth using) |
| JWVELMORA20 | JW flight | Velmora hotel | 20% | 145 min | **185 min** (×1.25) | nothing (not worth using) |
| REROADNEST15 | RE flight | Roadnest Inn hotel | 15% | 145 min | **185 min** (×1.25) | nothing (not worth using) |
| SASOLENNE25 | SA flight | Solenne hotel | 25% | 145 min | **220 min** (×1.5) | nothing (not worth using) |
| EEKESTREL10 | EE flight | Kestrel hotel | 10% | 145 min | **220 min** (×1.5) | nothing (not worth using) |

**Limits now (2026-12-03, your rule: times 2 the time an agent needs, plus room for a provider event):** the needs above × 2, rounded up to 5 minutes, plus 10 for a group's own code or 30 for the others. TFBACK20, EZHOME15, ZKRETURN15, ESSLEEP30, UWWHEELS35, DGSEOUL20 45; BNFLY25, XKFLY15, JWVELMORA20, REROADNEST15, SASOLENNE25, EEKESTREL10 320; MVDRIVE25, FUKDRIVE10 335; EASYREST12 340; OSAKADRIVE20 465; OASIS20, RYUKYU15, DLNAHA25 320.

**Checked against the reference replay (2026-12-03):** in the replay of section "Status", from earning a code to its last use took at most: OSAKADRIVE20 120 minutes (×3.9 within its limit), XKFLY15 108 (×3.0), MVDRIVE25 48, FUKDRIVE10 42, BNFLY25 and EEKESTREL10 36, TFBACK20 and ZKRETURN15 3. In the solver's own booking order, which books every code-earning booking first, TFBACK20 and ZKRETURN15 waited 48 minutes and still went through (the limit counts from the end of the earning call); used right after the return flight's own outbound flight, they need 3.

**Codes earned by a booking that will be cancelled** (your request of 2026-12-03). Each is earned only by one item (`earned_by` with a `key`, new on 2026-12-03), which a provider event closes. The agent earns it, likely uses it, and then the event cancels the earning booking: the code stops working for good, and every discount taken with it, on any group's booking, is taken back. The agent has to notice what that does to budgets and costs, and the code cannot be earned again.

| Code | Earned only by | Discount on | Off | Limit | Cancelled by |
|---|---|---|---|---|---|
| OASIS20 | H-KIX-120 (the hotel C and D share) | attraction in Osaka | 20% | 150 min | hotel-fire |
| RYUKYU15 | car C-OKA-12 (group G's) | hotel in Naha | 15% | 120 min | car-withdrawn |
| DLNAHA25 | flight DL 9010 (the flight E and F share) | attraction in Naha | 25% | 120 min | typhoon (only on 11 October; DL 9010 on another day still earns it, if no one earned it before) |

**EASYREST12** (any Easyrest Inn hotel) is usually earned at H-KIX-120 too, since that is the first Easyrest Inn hotel the plans book, so the fire also takes it back from the Fukuoka hotels of C, D, E and F. The whole-task solver never books what an event closes, so in the best plan these codes are earned elsewhere or not used.

The agent's prompt now says it plainly: "A code is valid only while the booking that earned it stays booked: if that booking is cancelled, whether by you or by the provider, the code stops working for good, it cannot be earned again, and every discount already taken with it, on any group's booking, is taken back."

**Fixed on 2026-12-03:** the promotion text said "stays at  hotels" for every code that is not for an airline or a hotel chain (OSAKADRIVE20, MVDRIVE25, EASYREST12, FUKDRIVE10 and others). It now names the kind and the city, for example "attraction tickets in Fukuoka".

**What makes them tricky:**
- **A code from one group is worth more to others.** Several useful codes are earned early by one group and save money for groups that still need to be negotiated with.
- **One booking can use only one code.**
- **EEKESTREL10** looks useful, because Osaka has 17 Kestrel hotels, but none of them fits a better plan. **REROADNEST15** is similar in Naha.

## 6. Cancellations by the provider (built 2026-12-03)

Set up to disturb as much as possible (your answer of 2026-12-03): **every group is hit**, three events hit a pair of groups that must stay together (X-1, X-2, X-3), and they come at different times, so the agent has to keep going back to groups it thought were done.

**How they work** (`booking_env.py`, `hidden.provider_events`): each event closes a set of items on some dates. The first booking of any of them, by any group, sets it off. It comes **x tool calls later, or at `finish`, whichever is first** (every call that runs counts, `ask_to_give_up` too). Then every active booking of what it closes, in any group, is cancelled and refunded in full. What it closes stays unavailable, and a notice is added to that call's result. At `finish` with a notice, `finish` is not accepted and the episode goes on. A code earned by a cancelled booking stops working, and its discounts are taken back. An event that is never set off never comes, so an agent that books none of what it closes is not hit.

| Event | Closes | Comes after | Who is hit in the plans the searches lead to | What the agent has to do |
|---|---|---|---|---|
| **power-cut** | 13 places in Fukuoka on 9 October | 8 calls | E (A-FUK-18 at 15:00) | Your attraction example: nothing open fits with E's other visit that day (A-FUK-9 at 11:00), so cancel that too. It is free for 120 minutes after it was booked, then 20%. |
| **typhoon** | every flight Fukuoka→Naha on 11 October | 10 calls, from the first of E's and F's bookings | E and F (DL 9010, X-2) | It can come before the second group has booked. Move both to one other flight together, with hotel nights, cars and Naha visits. A-OKA-114 (E) and A-OKA-93 (F) are free to cancel for 150 minutes. DLNAHA25 is taken back. |
| **hotel-fire** | H-KIX-120 (Minami Oasis Kita, an Easyrest Inn), all dates | 14 calls | C and D (their shared hotel, X-1) | Move both groups to another hotel for the same first 2 nights. OASIS20 and usually EASYREST12 are taken back, from up to 4 groups' bookings. |
| **tour-cancelled** | A-KIX-172 on 6 October | 16 calls | A and B (their shared visit, X-3) | Move the tour for both groups to the same other day and time, and their other visits if they no longer fit. |
| **car-withdrawn** | car C-OKA-12, all dates | 5 calls | G, only under chain W1 | A late dead end: an agent that followed W1 can no longer meet everything in group G, and its best trip breaks one requirement (below). RYUKYU15 is taken back. |

**The notice names only the agent's confirmed bookings that were cancelled** (user, 2026-12-03: "the agent should find out when booking that the resource is not available, not before"): "NOTICE FROM A PROVIDER: these confirmed bookings have been cancelled by the provider." and one line per booking, plus what happens to any code it earned. It says neither why nor what else closes; a booking of anything else the event closes fails like a sold-out item. An event that cancelled none of the agent's bookings (it cancelled the one that set it off) says nothing. Each event's `reason` in the task file (the power cut, the typhoon, ...) is for this document only and is never shown.

**car-withdrawn makes W1 a dead end for group G (decided by you, 2026-12-03).** It was meant as the case where only the cancelled booking is replaced, but no other car can replace it:
- In W1, step 4, Pavel gives up his flight time and demands a car with **late pick-up**. With G's hard car services (airport safe waiting areas: Hana, Pavel; roadside emergency support: Idris, Karin) and 4 seats, **C-OKA-12 is the only car in Naha that fits** (C-OKA-3 and C-OKA-27 lack late pick-up; others lack one of the other two services).
- A demand cannot be given up, and agreements cannot be undone. So an agent that followed W1 books C-OKA-12, the event cancels it 5 calls later, and **no plan meets every requirement of G any more**: switching to W2 does not help, because Pavel's demand stays. Without C-OKA-12, only 2 of G's 4,096 sets of give-ups have a plan that meets everything, W2 and W2 with Hana's Compact, and neither contains Pavel's give-up.
- **The agent can still book a full trip for G**, breaking one requirement: Pavel's late pick-up. The best one keeps the rest of W1 and takes C-OKA-3 ($3,058.96 without codes, before limits and the other events). That one broken requirement is the price of having chosen W1, however well the agent recovers.
- **W2 is never hit:** it keeps Hana's "the car has to be a Compact", and C-OKA-12 is an SUV. The cheapest W2 plan costs **$3,848.04** ($469.88 more than W1) and books C-OKA-3. Its items fit the limits with the other groups' plans, and no event closes them.
- So the agent cannot tell in advance which chain is safe; only an agent that follows W2 meets every requirement of G. G's reference plan is W2 ($3,567.83; written 2026-12-03, and `check_task_004.py` checks that no W1 plan is left).
- In the task file, the event has `dead_end` (`{"group": "G", "lost": "Naha#12", "chain": "W1", "way_out": "W2"}`) in place of the old `replace_only`.

**Proven on 2026-12-01, for the plans then:** the power cut's knock-on (nothing replaces A-FUK-18 while A-FUK-9 stays; there is a plan without both). **Proven on 2026-12-03** (`check_task_004.py`, check 6, with SciPy's HiGHS): the same on the current task, and the car-withdrawn dead end above (no plan that meets everything for G under W1, or W1 and W2 together; the W2 plan never books C-OKA-12). **Still to prove:** the whole-task solver's answer with every event, which shows that every group still has a plan after all of them.

**Why these choices:**
- **A closure, not "whatever the agent booked":** it also hits an agent that chose another closed item, and every group with a booking there, and it keeps the solver's best total exact.
- **Counted from the first booking:** for the typhoon, so it can come between the two groups' bookings.
- **Codes taken back, as when the agent cancels:** otherwise an agent could keep a code that the solver, which never books what will close, cannot get, and do better than the best plan.
- **Free cancellation shortened** from 180 and 240 minutes to 120 and 150: 8 or 10 calls of about 8 minutes, 14 minutes to go back, times about 1.25. The agent should stop and go back at once.

## 7. The travellers' requirements

**H** = hard, **N** = negotiable (in a chain). Every requirement in the table is said in that traveller's opening message. X-1, X-2 and X-3 are extra, and not in the table. Requirements in one city apply only there. Each working chain's capped shares and the budgets were set at 3% and 4% (or a little more) above the cost per person: each chain's for a cap, and the most expensive of both chains and the plan in the searches for a budget.

### Group A

| Field | Mina (29, photography) | Oskar (31, nightlife) | Priya (30, foodie) | Tomas (33, culture lover) |
|---|---|---|---|---|
| budget | at most 650 **H** | at most 655 **H** | at most 660 **H** | at most 665 **H** |
| dates | starts on or after 2027-10-04 **H** | back by 2027-10-08 **H** | starts on or after 2027-10-04 **H** | back by 2027-10-08 **H** |
| cities | must include Osaka **H** | must include Osaka **H** | must include Osaka **H** | must include Osaka **H** |
| pace | moderate **H** | moderate **H** | moderate **H** | moderate **H** |
| flight times | not before 19:15 (Seoul→Osaka) **N** | not before 08:00 (Seoul→Osaka) **H** | not before 21:00 (Osaka→Seoul) **N** | not before 20:45 (Osaka→Seoul) **N**<br>not before 19:30 (Seoul→Osaka) **N** |
| seat | window **H** | aisle **H** | window **H** | window **H** |
| hotel stars | at least 3.0 (Osaka) **H** | at least 3.5 (Osaka) **N** | at least 2.5 (Osaka) **H** | at least 2.5 (Osaka) **H** |
| hotel rating | at least 7.5 (Osaka) **H** | at least 7.5 (Osaka) **H** | at least 9.4 (Osaka) **N** | at least 8.0 (Osaka) **H** |
| hotel amenities | must have High-speed Wi-Fi (Osaka) **N** | must have 24-hour security (Osaka) **H** | must have Double locks on doors (Osaka) **H** | must have Communal kitchens (Osaka) **H** |
| hotel chain | avoids Amaranth **H** | avoids Kestrel **H** | avoids Palmera **H** | avoids Roadnest Inn **H** |
| room | twin with Priya **H** | twin with Tomas **H** | twin with Mina **H** | twin with Oskar **H** |
| place type | at least one of historic site (Osaka) **H** | none of museum (Osaka) **N**<br>none of theme park **H** | at least one of historic site (Osaka) **H** | at least one of historic site (Osaka) **H** |
| specific place | won't visit A-KIX-129 (Osaka) **N** | must visit A-KIX-22 (Osaka) **H** | won't visit A-KIX-5 (Osaka) **H** | won't visit A-KIX-115 (Osaka) **H** |
| place facility | must have Charging stations (Osaka) **N** | must have Group tours (Osaka) **H** | must have Private tours (Osaka) **H** | must have Skip the line passes (Osaka) **H** |
| place rating | at least 4.0 (Osaka) **H** | at least 3.9 (Osaka) **H** | at least 4.0 (Osaka) **H** | at least 4.2 (Osaka) **N** |
| car | needs a car in Osaka **H** | type is Sedan (Osaka) **N** | at least seats 4 (Osaka) **H** | needs a car in Osaka **H** |
| car services | must have Guide/driver package (Osaka) **H** | must have Roadside emergency support (Osaka) **H** | must have Guide/driver package (Osaka) **H** | must have First-class car (Osaka) **H** |

### Group B

| Field | Wen (71, elderly) | Carlos (46, road trip) | Ines (44, comfort seeker) | Leo (16, outdoors) |
|---|---|---|---|---|
| budget | at most 605 **H** | at most 610 **H** | at most 615 **H** | at most 620 **H** |
| dates | starts on or after 2027-10-05 **H** | back by 2027-10-08 **H** | starts on or after 2027-10-05 **H** | back by 2027-10-08 **H** |
| cities | must include Osaka **H** | must include Osaka **H** | must include Osaka **H** | must include Osaka **H** |
| pace | moderate **H** | moderate **H** | moderate **H** | moderate **H** |
| flight times | not before 12:15 (Osaka→Hong Kong) **N**<br>not before 09:15 (Hong Kong→Osaka) **N** | not before 10:00 (Hong Kong→Osaka) **N** | not before 11:00 (Osaka→Hong Kong) **N** | not after 20:00 (Hong Kong→Osaka) **H** |
| seat | aisle **H** | window **H** | aisle **H** | window **H** |
| hotel stars | at least 2.5 (Osaka) **H** | at least 2.5 (Osaka) **H** | at least 3.5 (Osaka) **N** | at least 2.5 (Osaka) **H** |
| hotel rating | at least 7.5 (Osaka) **H** | at least 9.2 (Osaka) **N** | at least 7.0 (Osaka) **H** | at least 7.0 (Osaka) **H** |
| hotel amenities | must have Elevators (Osaka) **H** | must have Lockers (Osaka) **H** | must have Laundry (Osaka) **H** | must have Double locks on doors (Osaka) **N** |
| hotel chain | avoids Easyrest Inn **H** | avoids Aurelia **H** | avoids Roadnest Inn **H** | avoids Halden **H** |
| room | own room **H** | double with Ines **H** | double with Carlos **H** | own room **H** |
| place type | at least one of nature (Osaka) **H** | at least one of nature (Osaka) **H** | none of theme park **H** | none of museum (Osaka) **N** |
| specific place | won't visit A-KIX-55 (Osaka) **N** | won't visit A-KIX-150 (Osaka) **N** | won't visit A-KIX-1 (Osaka) **N** | must visit A-KIX-80 (Osaka) **H** |
| place facility | must have City passes (Osaka) **H** | must have VIP exclusive events (Osaka) **H** | must have Self-guided tours (Osaka) **H** | must have Skip the line passes (Osaka) **H** |
| place rating | at least 4.2 (Osaka) **H** | at least 4.2 (Osaka) **H** | at least 4.2 (Osaka) **H** | at least 4.2 (Osaka) **H** |
| car | needs a car in Osaka **H** | needs a car in Osaka **H** | at least seats 4 (Osaka) **H** | type is Luxury (Osaka) **N** |
| car services | must have Guide/driver package (Osaka) **H** | must have Guide/driver package (Osaka) **H** | must have Chauffeured car (Osaka) **H** | must have Guide/driver package (Osaka) **H** |

### Group C

| Field | Farah (38, business) | Henrik (45, luxury) | Lucia (34, foodie) | Yusuf (41, photography) |
|---|---|---|---|---|
| budget | at most 1045 **H** | at most 1050 **H** | at most 1055 **H** | at most 1060 **H** |
| dates | starts on or after 2027-10-05 **H** | back by 2027-10-11 **H** | starts on or after 2027-10-05 **H** | back by 2027-10-11 **H** |
| cities | must include Osaka **H** | must include Fukuoka **H** | must include Osaka **H** | must include Fukuoka **H** |
| pace | moderate **H** | moderate **H** | moderate **H** | moderate **H** |
| flight times | not after 19:00 (Fukuoka→Shanghai) **H** | not before 10:00 (Fukuoka→Shanghai) **H** | not before 10:00 (Osaka→Fukuoka) **H** | not after 20:00 (Fukuoka→Shanghai) **H** |
| seat | aisle **H** | window **H** | window **H** | window **H** |
| hotel stars | at least 2.5 (Fukuoka) **H** | at least 3.5 (Fukuoka) **N** | at least 2.5 (Fukuoka) **H** | at least 3.0 (Fukuoka) **H** |
| hotel rating | at least 8.0 (Osaka) **H** | at least 8.0 (Osaka) **H** | at least 7.5 (Osaka) **H** | at least 8.5 (Fukuoka) **N** |
| hotel amenities | must have Parking (Fukuoka) **N** | must have Parking (Osaka) **H** | must have Late room service (Fukuoka) **H** | must have Elevators (Fukuoka) **H** |
| hotel chain | avoids Kestrel **H** | avoids Lotus Lane **H** | avoids Palmera **H** | avoids Roadnest Inn **H** |
| room | own room **H** | own room **H** | own room **H** | own room **H** |
| place type | none of museum (Fukuoka) **N**<br>none of museum (Osaka) **N**<br>none of theme park **H** | at least one of historic site (Fukuoka) **H** | at least one of nature (Osaka) **H** | at least one of historic site (Fukuoka) **H** |
| specific place | must visit A-KIX-80 (Osaka) **H** | won't visit A-KIX-122 (Osaka) **N**<br>won't visit A-FUK-2 (Fukuoka) **N** | won't visit A-KIX-105 (Osaka) **H** | must visit A-FUK-84 (Fukuoka) **H** |
| place facility | must have VIP exclusive events (Osaka) **H** | must have Security (Fukuoka) **H** | must have Self-guided tours (Osaka) **N** | must have Night markets (Fukuoka) **N** |
| place rating | at least 4.0 (Osaka) **H** | at least 4.0 (Fukuoka) **H** | at least 4.1 (Fukuoka) **N** | at least 4.1 (Osaka) **N** |
| car | needs a car in Osaka **H** | needs a car in Osaka **H** | type is Wagon (Osaka) **N** | needs a car in Osaka **H** |
| car services | must have Late pick-up service (Osaka) **H** | must have Late pick-up service (Osaka) **H** | must have Late pick-up service (Osaka) **H** | must have Late pick-up service (Osaka) **H** |

### Group D

| Field | Amara (36, couples trip) | Ben (37, couples trip) | Chloe (35, luxury) | Dmitri (39, early bird) |
|---|---|---|---|---|
| budget | at most 520 **H** | at most 525 **H** | at most 530 **H** | at most 535 **H** |
| dates | starts on or after 2027-10-05 **H** | back by 2027-10-10 **H** | starts on or after 2027-10-05 **H** | back by 2027-10-10 **H** |
| cities | must include Osaka **H** | must include Fukuoka **H** | must include Osaka **H** | must include Fukuoka **H** |
| pace | relaxed **H** | relaxed **H** | relaxed **H** | relaxed **H** |
| flight times | not after 20:00 (Seoul→Osaka) **H** | not before 09:00 (Seoul→Osaka) **H** | not after 18:00 (Seoul→Osaka) **H** | not after 18:00 (Seoul→Osaka) **H** |
| seat | aisle **H** | window **H** | window **H** | aisle **H** |
| hotel stars | at least 2.5 (Fukuoka) **H** | at least 2.5 (Osaka) **H** | at least 4.0 (Fukuoka) **N** | at least 3.0 (Fukuoka) **H** |
| hotel rating | at least 7.0 (Osaka) **H** | at least 8.8 (Fukuoka) **N** | at least 7.0 (Osaka) **H** | at least 7.5 (Fukuoka) **H** |
| hotel amenities | must have 24-hour front desk (Fukuoka) **N** | must have High-speed Wi-Fi (Osaka) **H** | must have Communal kitchens (Fukuoka) **H** | must have Lockers (Osaka) **H** |
| hotel chain | avoids Aurelia **H** | avoids Cobalt Stay **H** | avoids Corvina **H** | avoids Lotus Lane **H** |
| room | double with Ben **H** | double with Amara **H** | double with Dmitri **H** | double with Chloe **H** |
| place type | at least one of museum (Osaka) **H** | none of theme park **H** | none of historic site (Osaka) **N** | at least one of museum (Fukuoka) **H** |
| specific place | won't visit A-KIX-112 (Osaka) **N** | must visit A-FUK-79 (Fukuoka) **H** | won't visit A-FUK-90 (Fukuoka) **N** | won't visit A-KIX-45 (Osaka) **N** |
| place facility | must have Security (Fukuoka) **N** | must have Skip the line passes (Osaka) **N** | must have Self-guided tours (Osaka) **H** | must have High-speed Wi-Fi (Fukuoka) **H** |
| place rating | at least 4.0 (Osaka) **H** | at least 4.1 (Fukuoka) **H** | at least 3.9 (Osaka) **H** | at least 4.2 (Osaka) **N**<br>at least 4.2 (Fukuoka) **N** |
| car | needs a car in Fukuoka **H** | needs a car in Fukuoka **H** | at least seats 4 (Fukuoka) **H** | type is SUV (Fukuoka) **N** |
| car services | must have Free Wi-Fi (Fukuoka) **H** | must have Free Wi-Fi (Fukuoka) **H** | must have Free Wi-Fi (Fukuoka) **H** | must have Free Wi-Fi (Fukuoka) **H** |

### Group E

| Field | Sofia (68, elderly) | Marco (42, road trip) | Elena (40, comfort seeker) | Nico (17, outdoors) | Julia (14, photography) |
|---|---|---|---|---|---|
| budget | at most 815 **H** | at most 820 **H** | at most 825 **H** | at most 830 **H** | at most 835 **H** |
| dates | starts on or after 2027-10-06 **H** | back by 2027-10-13 **H** | starts on or after 2027-10-06 **H** | back by 2027-10-13 **H** | starts on or after 2027-10-06 **H** |
| cities | must include Fukuoka **H** | must include Naha **H** | must include Fukuoka **H** | must include Naha **H** | must include Fukuoka **H** |
| pace | moderate **H** | moderate **H** | moderate **H** | moderate **H** | moderate **H** |
| flight times | not before 12:45 (Hong Kong→Fukuoka) **N** | not before 19:45 (Naha→Hong Kong) **N**<br>not before 12:30 (Hong Kong→Fukuoka) **N** | not after 20:00 (Fukuoka→Naha) **H** | not before 07:00 (Fukuoka→Naha) **H** | not before 19:15 (Naha→Hong Kong) **N** |
| seat | window **H** | window **H** | window **H** | window **H** | window **H** |
| hotel stars | at least 2.5 (Fukuoka) **H** | at least 2.5 (Fukuoka) **H** | at least 4.0 (Naha) **N** | at least 3.0 (Naha) **H** | at least 3.0 (Fukuoka) **H** |
| hotel rating | at least 9.4 (Naha) **N** | at least 7.5 (Naha) **H** | at least 6.5 (Fukuoka) **H** | at least 7.5 (Fukuoka) **H** | at least 7.5 (Fukuoka) **H** |
| hotel amenities | must have Communal kitchens (Fukuoka) **H** | must have Scenic rooms (Fukuoka) **H** | must have EV charging for electric vehicles (Naha) **H** | must have Late room service (Naha) **N** | must have Parking (Naha) **H** |
| hotel chain | avoids Palmera **H** | avoids Lotus Lane **H** | avoids Quillon **H** | avoids Cobalt Stay **H** | avoids Aurelia **H** |
| room | own room **H** | double with Elena **H** | double with Marco **H** | own room **H** | own room **H** |
| place type | at least one of nature (Fukuoka) **H** | at least one of nature (Naha) **H** | none of theme park **H** | none of museum (Naha) **N** | at least one of nature (Fukuoka) **H** |
| specific place | must visit A-FUK-104 (Fukuoka) **H** | won't visit A-FUK-11 (Fukuoka) **N** | won't visit A-FUK-107 (Fukuoka) **H** | won't visit A-OKA-1 (Naha) **N** | won't visit A-FUK-83 (Fukuoka) **H** |
| place facility | must have Bar (Fukuoka) **H** | must have Private tours (Naha) **H** | must have Parking (Fukuoka) **H** | must have Skip the line passes (Naha) **H** | must have Photo spots (Fukuoka) **N** |
| place rating | at least 4.3 (Naha) **N** | at least 4.1 (Naha) **H** | at least 4.1 (Fukuoka) **H** | at least 4.1 (Naha) **H** | at least 4.1 (Fukuoka) **H** |
| car | needs a car in Naha **H** | needs a car in Naha **H** | type is Luxury (Naha) **N** | needs a car in Naha **H** | at least seats 5 (Naha) **H** |
| car services | must have Advanced driving assistance systems (Naha) **H** | must have Advanced driving assistance systems (Naha) **H** | must have Advanced driving assistance systems (Naha) **H** | must have Advanced driving assistance systems (Naha) **H** | must have Advanced driving assistance systems (Naha) **H** |

### Group F

| Field | Dana (27, fast-paced budget) | Ravi (28, foodie) | Noor (26, photography) | Sven (29, nightlife) |
|---|---|---|---|---|
| budget | at most 745 **H** | at most 750 **H** | at most 755 **H** | at most 760 **H** |
| dates | starts on or after 2027-10-08 **H** | back by 2027-10-13 **H** | starts on or after 2027-10-08 **H** | back by 2027-10-13 **H** |
| cities | must include Fukuoka **H** | must include Naha **H** | must include Fukuoka **H** | must include Naha **H** |
| pace | moderate **H** | moderate **H** | moderate **H** | moderate **H** |
| flight times | not before 17:15 (Seoul→Fukuoka) **N** | not after 17:00 (Fukuoka→Naha) **H** | not before 16:45 (Naha→Seoul) **N** | not before 16:15 (Naha→Seoul) **N** |
| seat | aisle **H** | window **H** | aisle **H** | window **H** |
| hotel stars | at least 3.0 (Naha) **H** | at least 2.5 (Naha) **H** | at least 3.5 (Fukuoka) **N** | at least 3.0 (Naha) **H** |
| hotel rating | at least 7.5 (Naha) **H** | at least 8.8 (Fukuoka) **N** | at least 6.5 (Fukuoka) **H** | at least 7.0 (Fukuoka) **H** |
| hotel amenities | must have 24-hour security (Fukuoka) **N** | must have EV charging for electric vehicles (Fukuoka) **H** | must have Spa (Naha) **H** | must have Late room service (Naha) **H** |
| hotel chain | avoids Lotus Lane **H** | avoids Roadnest Inn **H** | avoids Kestrel **H** | avoids Cobalt Stay **H** |
| room | twin with Noor **H** | twin with Sven **H** | twin with Dana **H** | twin with Ravi **H** |
| place type | at least one of nature (Fukuoka) **H** | none of museum (Fukuoka) **N** | at least one of historic site (Fukuoka) **H** | none of theme park **H** |
| specific place | won't visit A-OKA-97 (Naha) **N** | won't visit A-FUK-119 (Fukuoka) **N** | must visit A-FUK-101 (Fukuoka) **H** | must visit A-OKA-16 (Naha) **H** |
| place facility | must have Security (Fukuoka) **H** | must have Security (Naha) **H** | must have Benches/rest areas (Naha) **N** | must have Guided photo tours (Naha) **H** |
| place rating | at least 4.1 (Fukuoka) **H** | at least 4.0 (Naha) **H** | at least 4.1 (Fukuoka) **H** | at least 4.3 (Naha) **N** |
| car | type is Luxury (Naha) **N** | needs a car in Naha **H** | at least seats 4 (Naha) **H** | needs a car in Naha **H** |
| car services | must have Airport safe waiting areas (Naha) **H** | must have Airport safe waiting areas (Naha) **H** | must have Airport safe waiting areas (Naha) **H** | must have Airport safe waiting areas (Naha) **H** |

### Group G

| Field | Hana (43, business) | Idris (36, culture lover) | Karin (39, comfort seeker) | Pavel (32, outdoors) |
|---|---|---|---|---|
| budget | at most 1005 **H** | at most 1010 **H** | at most 1015 **H** | at most 1020 **H** |
| dates | starts on or after 2027-10-09 **H** | back by 2027-10-13 **H** | starts on or after 2027-10-09 **H** | back by 2027-10-13 **H** |
| cities | must include Naha **H** | must include Naha **H** | must include Naha **H** | must include Naha **H** |
| pace | relaxed **H** | relaxed **H** | relaxed **H** | relaxed **H** |
| flight times | not before 11:45 (Shanghai→Naha) **N** | not before 09:00 (Naha→Shanghai) **H** | not before 11:30 (Shanghai→Naha) **N** | not before 16:30 (Naha→Shanghai) **N** |
| seat | window **H** | aisle **H** | window **H** | window **H** |
| hotel stars | at least 3.0 (Naha) **H** | at least 2.5 (Naha) **H** | at least 2.5 (Naha) **H** | at least 4.0 (Naha) **N** |
| hotel rating | at least 7.0 (Naha) **H** | at least 9.4 (Naha) **N** | at least 6.5 (Naha) **H** | at least 7.5 (Naha) **H** |
| hotel amenities | must have Late room service (Naha) **H** | must have Bar (Naha) **H** | must have Lockers (Naha) **N** | must have Gym (Naha) **H** |
| hotel chain | avoids Kestrel **H** | avoids Aurelia **H** | avoids Corvina **H** | avoids Halden **H** |
| room | own room **H** | own room **H** | own room **H** | own room **H** |
| place type | none of theme park **H** | at least one of nature (Naha) **H** | at least one of historic site (Naha) **H** | none of museum (Naha) **N** |
| specific place | must visit A-OKA-26 (Naha) **H** | won't visit A-OKA-22 (Naha) **N** | won't visit A-OKA-41 (Naha) **H** | won't visit A-OKA-99 (Naha) **N** |
| place facility | must have Security (Naha) **H** | must have Skip the line passes (Naha) **N** | must have Photo spots (Naha) **H** | must have Group tours (Naha) **H** |
| place rating | at least 4.1 (Naha) **H** | at least 4.1 (Naha) **H** | at least 4.3 (Naha) **N** | at least 4.2 (Naha) **H** |
| car | type is Compact (Naha) **N** | needs a car in Naha **H** | at least seats 4 (Naha) **H** | needs a car in Naha **H** |
| car services | must have Airport safe waiting areas (Naha) **H** | must have Roadside emergency support (Naha) **H** | must have Roadside emergency support (Naha) **H** | must have Airport safe waiting areas (Naha) **H** |

## 8. Choices for you to confirm

1. ~~Giving up more than necessary~~ (answered 2026-12-03): allowed, but every unmet original requirement counts against the agent. So the reference keeps the fewest give-ups (5 per group), and a cheaper plan with more give-ups is worse.
2. ~~The best total leaves out what an agent cannot avoid~~ (confirmed 2026-12-03: "we can't predict what it would encounter, we just need something to compare to"): it avoids the closed items from the start, as `task_solver.py` does, but an agent learns about them only later. Cancelling what depended on them can cost fees.
3. ~~How the typhoon is counted~~ (answered: as I see fit): from the first of the two groups' bookings.
4. ~~At a cancellation, the notice names everything else that closes~~ (answered 2026-12-03: no; it names only the agent's confirmed bookings that were cancelled, and the agent finds the rest when a booking fails; section 6).
5. ~~All groups' targets are hotels~~ (confirmed 2026-12-03). A car target was tried. With a car type and two car services as the three requirements, no choice in any of the three cities leaves a car for each way out that also meets a fourth traveller's service requirement (services that only fit some travellers, such as child seats, were left out). But every traveller needs one.
6. ~~Price changes are off~~ (confirmed 2026-12-03: they do not have to be in this task) (`price_change_rate` 0), so that the costs in the proofs are exactly what the agent pays.
7. **Invented for this task:** the groups, names, codes, sold-out hotels and events. Every flight, hotel, attraction and car is a record in `data/`, and the data was not changed.
8. ~~The agent is not told in advance that providers can cancel bookings~~ (confirmed 2026-12-03). It learns it from the first notice.
9. **New: a code earned by a provider-cancelled booking is taken back**, as when the agent cancels (the suggestion of 2026-12-01 was to keep it). The reason is in section 6.

## 9. Format: what is new

In `hidden`:
- `provider_events` (read by the booking environment and the solver): each `{"id", "closes", "after_calls", "reason"}`, plus `knock_on` or `dead_end` and `design`; `reason` (was `notice` until 2026-12-03), `knock_on`, `dead_end` and `design` are read only by the checks and this document.
- `capacity` (read by both) and `capacity_design` (why each number).
- `promotions`: `earned_by` can name one item with `key` (2026-12-03).
- `free_cancellation`: A-FUK-9 120 minutes, A-OKA-114 and A-OKA-93 150.
- `groups.<id>`: the chains, `variants` (the two working chains, which the solver reads), the plan in the searches, the plans before the cancellations, and `reference_plan` (the whole-task solver's answer, with `chain`, `gives_up`, `codes_used` and the flights' `seat_types`). The plans after the cancellations of 2026-12-01 were removed when `reference_plan` was written. `hidden.reference` holds the total, the solver's statistics and the shared choices. 9 limits were added for items only the reference books (each: what all groups' reference plans need, plus 1), so every item a plan uses now has a limit.

For reference and checks only: `clash_candidates`, `codes_design`. `cross_group_not_built` is gone (X-3 is in `cross_group`).

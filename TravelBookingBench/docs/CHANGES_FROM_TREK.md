# Changes from TREK

Every change TravelBookingBench makes to the data, functions and tasks it takes from TREK. TREK's own files stay untouched in `TREK/` (the clone of the paper's repository); changed copies live in `TravelBookingBench/`.

Each change is marked **done** (already in a file here) or **decided** (agreed, not yet applied). Decisions and their reasons are in `BOOKING_LAYER_PLAN.md`; open items are in `TODO.md`.

## Functions

| What | TREK | TravelBookingBench | Status | File |
|---|---|---|---|---|
| Travel time on the road | 15 min + 1 min per km, at least 45 min | 15 min + 1 min per km, at least 15 min | done 2026-10-27 | `travel_time.py` |
| Time at the airport after landing | none | 1 hour before the group can travel on (`min_gap_after_landing`) | done 2026-10-27 | `travel_time.py` |
| Time at the airport before a flight | none | the group must be there 2 hours before departure (`min_gap_before_departure`) | done 2026-10-27 | `travel_time.py` |
| Amenity, facility and car-service search | semantic search (embeddings) | exact match on amenity names, like the filters on booking sites | done 2026-11-03 | `booking_env.py` |
| Search tools | no dates | every search takes dates; results show the price on those dates and the cancellation terms, but not availability or promotions | done 2026-11-03 | `booking_env.py` |
| Order of search results | the order asked for; if none, the first rows of the data file, which is arbitrary; an amenity search orders by language-model similarity | the order asked for (`sort_by`); if none, a fixed default: flights by price on the date searched, hotels by rating then price, attractions by rating then price (using the invented rating of step 10, 2026-11-10), cars by price | done 2026-11-03 | `booking_env.py` |
| Booking | none: the agent submits a written plan (`submit_plan`) | booking tools per kind (`book_flight`, `book_hotel`, `book_attraction`, `book_car`), plus `answer_offer` (yes or no to a changed price, room type or seats at booking), `cancel_booking`, `list_bookings` and `finish`; the booked plan is graded, not a written one | done 2026-11-03 | `booking_env.py`, `tools_en.py` |
| Airline and chain filters | TREK's flight search has no airline filter, and TREK's hotels have no chains | `search_flights` takes `airline` (airline codes) and `search_hotels` takes `chain` (chain or brand names), one or a list, any case, so that codes for an airline or a chain can be checked with a search (user, 2026-12-10) | done 2026-12-10 | `booking_env.py`, `tools_en.py`, `search_ui.py`, `search_ui.html` |
| What a promo code is for | none (TREK has no codes) | a code's rule may give a list for a field (several chains, airlines, attraction types or car companies at once; any one matches), and attraction bookings carry their type and car bookings their company, so a code can be for them; the agent is told the list when it earns the code ("stays at Kestrel, Aurelia or Halden hotels in Osaka") (user, 2026-12-10) | done 2026-12-10 (`promo_rules.py`, `booking_env.py`, `plan_solver.py`, `task_solver.py`, `run_reports.py`, `strings_en.py`) |
| `compute_travel_time`, `write_note` | free helper tools | kept; `compute_travel_time` takes item IDs, airport codes or names, flight numbers, hotel or attraction names, or coordinates, and adds the airport times | done 2026-11-03 | `booking_env.py` |
| `list_room_types` | none (TREK has no room types) | new free helper tool: each room type's guests and beds, optionally for one hotel (user) | done 2026-11-17 | `booking_env.py`, `tools_en.py`, `strings_en.py` |
| Time | none | every second of thinking and writing counts, and every tool call also takes a set time (`ask_to_give_up` and `plan_trip` 5 minutes, a booking 3, a search 2 or more, and so on); in one message, searches, plans and questions next to each other run together, and bookings, cancellations and answers to offers one at a time (the mix); every response says how long things took and what time it is, but the costs are not given; promo codes and offers can expire, and free cancellation can end (user, 2026-11-30 and 2026-12-01; `BOOKING_LAYER_PLAN.md`, "Time in the benchmark") | done 2026-12-01: the time of calls, thinking and writing time in real seconds, and the time in every response (also with no tool call); the mix, its explanation in the prompt, and the new time of a search in several cities: also done 2026-12-01; not yet run in an episode, which waits for tasks to test it on. What is left: `BOOKING_LAYER_PLAN.md`, "The code so far" | `clock.py`, `booking_env.py`, `run_episode.py`, `llm.py`, `llm_costs.py`, `code_schedule.py`, `task_solver.py` |
| Item IDs | a number per item within its city file | IDs the agent sees: `H-LIS-23` (hotel), `A-MAD-31` (attraction), `C-LIS-5` (car), where the code is the IATA code of the city's busiest airport and the number the item's number in TREK's city file; flights by flight number | done 2026-11-03 | `knowledge_base.py` |

## Data

The changed copy of TREK's data is in `TravelBookingBench/data/` (flights, hotels, attractions, cars, and TREK's task file `trek_queries.csv`). It is rebuilt from `TREK/` by `build_data.py` (`python src/build_data.py`), which logs every change it makes in `data/build_log.txt`.


| What | TREK | TravelBookingBench | Status |
|---|---|---|---|
| City names | 38 cities named after the town or region of their airport instead of the city it serves ("Zaventem" for Brussels, "Spata-Artemida" for Athens, "Bedfordshire" for London Luton) | renamed to the real city; three merged into a city that already existed (Bedfordshire into London, Jebel Ali into Dubai, Narita into Tokyo), so there are 372 cities instead of 375 | done 2026-10-27 |
| Dates | flights have times but no dates; nothing else has dates | everything has dates: flights, hotel nights, cars, attraction visits | decided |
| Hotel prices | one price per hotel, unrelated to stars (in a city, 30% of hotel pairs with different stars have the better hotel cheaper) | a usual price that follows the stars within the same city and area (unless special amenities explain otherwise), then varied by date: weekends, Christmas–New Year, Easter week and the summer peak cost more, off-season less; deals shown only as a lower price | done 2026-10-29 (usual price: `build_data.py` step 5; by date: `pricing.py`) |
| Hotel areas | none | a few areas per city, made from the hotels' coordinates; used only for pricing | done 2026-10-29 (`build_data.py` step 5) |
| Flight prices | one price per flight | varied by date like hotel prices, plus a small variation per flight; busiest days Friday and Sunday | done 2026-10-29 (`pricing.py`) |
| Attraction ticket and car prices | one price each | varied by date like hotel and flight prices | done 2026-10-29 (`pricing.py`) |
| Room types | one price for a room for two | single, standard double, standard twin, deluxe, triple, family, suite, each with a price factor | done 2026-10-29 (`build_data.py` step 6; factors in `pricing.py`) |
| Seats | none | window, middle or aisle; every flight has a seat layout | done 2026-10-29 (`build_data.py` step 4) |
| Availability | none | set per task: some items unavailable, and in each group every item that meets a target constraint together with everything else fails when booked, so the agent has to give something up | booking layer done 2026-11-03 (`booking_env.py` applies the task's list of unavailable items); choosing them per task: done 2026-11-10 (`generate_tasks.py`: the target's golden items on every date of the group's range, plus 5% of item-dates sprinkled by hash, never on a golden plan or a best available plan) |
| Cancellation terms | none | free cancellation, a fee, or non-refundable, shown in the search results; cars always free | done 2026-10-29 (`build_data.py` steps 8 and 8b) |
| Free cancellation periods | none | set per task, in the booking environment; no item has one in advance, and they do not show up in searches or in `list_bookings`; after the period, the item's usual terms apply (user, 2026-12-01) | done 2026-12-01: none set in advance (the first version's periods by a hash are gone), none in searches, plans, the search page or `list_bookings` |
| Attraction time slots | opening hours and a visit length only | bookable time slots inside the opening hours, one every visit length (rounded to whole hours) from opening; the booking layer decides which dates and times are available, per task | slots done 2026-10-29 (`build_data.py` step 9); availability per task not built |
| Hotel chains | none | invented chains, so chain discounts are possible. Many hotels stay standalone. Chains differ: some always luxurious, some always cheap (like "Inn" chains), some with several levels of hotels, luxurious and cheaper (task 001 used hotels named "<City> Pearl …" as a stand-in) | done 2026-10-29 (`build_data.py` step 7; list in `data/hotel_chains.csv`) |
| Airlines | every flight number starts with a two-letter airline code (676 codes, about 160 flights each, scattered worldwide) | every flight belongs to an airline (its code); the scattered routes are fine (user, 2026-10-27) | done 2026-10-29: every flight has the two-letter code (checked: all 107,195); an `airline_code` column, taken from the flight number, is added next to it by `build_data.py`; no airline names |
| Promotions | none | some bookings earn a promo code, shown only in the booking confirmation ("you now have 40% off further CU flights with promo code CU40"), for the same business or a different one (an airline, a hotel chain); never shown in searches | booking layer done 2026-11-03 (`booking_env.py`); choosing them per task: done 2026-11-10 (`generate_tasks.py`: two per task, an airline earning a hotel-chain discount usable every time, and a hotel chain earning an airline discount usable once (until 2026-12-01; now every code can be used any number of times in its time); at least one per task applies to an item another group's best plan books, so that cancelling and rebooking with the code saves money, fee included: "switching pays off", done 2026-11-10) |
| Promo codes: time limits, given once, discounts taken back | none | every code is limited in time (`valid_minutes`) and can be used any number of times in that time; there are no single-use codes (user, 2026-11-30 and 2026-12-01); a code is given once, by the first booking that earns it, and ends for good when that booking is cancelled: it does not move to another booking, is never given again, and its discounts are taken back (user, 2026-12-01) | done 2026-12-01 (`booking_env.py`, the solvers and the generator, with `--code-minutes`); choosing the time limits per task: not decided |
| Offers hold nothing | none | an offer on other terms (`answer_offer`) holds nothing; what it offers may be gone when it is accepted, and then nothing is booked and the agent is told that it was taken (user, 2026-12-01) | holding no seats, and booking nothing when an offered seat is gone: done 2026-12-01 (`booking_env.py`), and the same for rooms, tickets and cars, with limited capacity |
| Amenity names | the same thing written differently ("wheelchair rental" / "wheelchair rentals", "Wi-Fi" / "WiFi", and others) | one name per thing, written the same way everywhere; every change listed in `data/amenity_name_changes.tsv` | done 2026-10-29 (`build_data.py` step 3) |
| Amenity bundles | amenities come in fixed bundles per traveller type, never split | kept as they are: they make sense (user, 2026-10-27) | not changed |
| Bookings cancelled after they were made | none (TREK has no bookings) | a booking that went through can be cancelled by the provider some tool calls later, with a reason and a full refund; the agent must replan (`BOOKING_LAYER_PLAN.md`) | decided 2026-11-25 (user); done 2026-12-03 (`booking_env.py`, `hidden.provider_events`: a closure, set off by the first booking of what it closes, comes x tool calls later or at `finish`) |
| Capacity | none (TREK has no availability at all) | every item has a limit, set separately for each task when it is assembled (user, 2026-12-01 and 2026-12-03): a set number left on each date (seats by seat type, rooms by type and night, tickets by slot, cars by day), shared by the groups of a task, with deliberate clashes over the last unit (`BOOKING_LAYER_PLAN.md`) | decided 2026-11-25 and 2026-12-01 (user). Limits in the task (`hidden.capacity`), shared by all the groups, seats too: done 2026-12-01 (`booking_env.py`, `task_solver.py`). The numbers: set per task (user, 2026-12-03); task 004 has them; the generator does not set them yet |
| Preferences that link two groups | none: one party per task | two groups want the same hotel for their first nights, on the same dates, or the same flight; always hard, said by one traveller in one of the groups, judged once; if it is not met, the task has failed (user, 2026-12-01; `BOOKING_LAYER_PLAN.md`, "Cross-group preferences") | task format, travellers, grading and whole-task solver: done 2026-12-01 (`cross_group.py`); generator and planning tools: not built |
| More items in some cities | 100 hotels, about 150 attractions and 27 cars per city (3 of each car type); every hotel has 3 of 12 amenity bundles, every car 3 of 10 service bundles | Sacramento and Salt Lake get 100 more hotels, 150 more attractions and 54 more cars each (200, 300 and 81), made like TREK's items (`build_data.py` step 11), so a group where every traveller has a wish on every field still has a few plans (user, 2026-11-24). TREK's own items are unchanged; the added ones have numbers above TREK's and an empty `trek_price` | done 2026-11-24 (`build_data.py` step 11, `EXTRA`), for the hand-built task 002; other cities when needed |
| Car rental companies | none: a car has a type, seats, extras and a pick-up place, but no company | every city's cars are split among 3 to 5 rental companies, from one invented list of 10 (`Asterway Rent`, `Bluefield Car Hire`, ...), so a company is in many cities, like a hotel chain. The companies of a city have different numbers of cars (none the same, each at least 2; Osaka: 9, 7, 5, 4, 2 of its 27). New column `company`; the cars themselves (IDs, prices, pick-up places) are unchanged, so no task's reference moves. `search_cars` shows the company and takes a `company` filter; a booking's confirmation names it; a promo code can be for one company ("car rentals from Fairlane Hire"). How many cars of each are left on a day is still set per task (capacity) (user, 2026-12-10: "I want each city to have 3-5 car rental companies to rent from, each with different amounts of cars available") | done 2026-12-10 (`build_data.py` step 13, `CAR_COMPANIES`; list in `data/car_companies.csv`; `booking_env.py`, `plan_solver.py`, `search_ui.py`, `tools_en.py`, `strings_en.py`) |
| Flight renames | flight FL 6857, Chongqing → Xi'an 21:51 | DA 6857 (airline DA): moved to another airline for the hand-built task 003 (user, 2026-11-26). Everything else about the flight is unchanged, including its non-refundable terms (kept non-refundable, with no free cancellation period: user, 2026-12-01); its price on each date changes within ±10% of the same base price, since `pricing.py` hashes the flight number | done 2026-11-26 (`build_data.py` step 12, `FLIGHT_RENAMES`) |
| Items added or changed for one task | none | a task may add items (for example a hotel built for a clash) or change items in its own task file, read only for that task; the shared `data/` is not changed (user, 2026-12-08) | changing items: done 2026-12-10 (`data_changes` in the task file, `KnowledgeBase.for_task`, used by the environment, the solvers, the grader, the viewer and the checks; the list is under "Items changed for one task" below). Adding items: not built yet |
| Where a hotel is | coordinates only | a hotel preference "within N km of <place>" (and possibly "in <area>"), for clashes over the few hotels near a place (user, 2026-12-08) | decided, to build after the runs on tasks 008–013 |

## Tasks

| What | TREK | TravelBookingBench | Status |
|---|---|---|---|
| Task structure | one party, one request | three groups per task, each with its own users, hidden preference tables and chat | first version built 2026-11-10 (`generate_tasks.py`, test batch in `tasks/`) |
| Groups per task, test sets | one party per task | 10, 20 or 30 groups per task, from that many related TREK starting points (5 tasks each), to find the right number of groups; with more booking surprises: failures and offers planted on the agent's path, price changes on 25% of bookings, one promotion per two groups (`TASK_GENERATION.md` section 13) | done 2026-11-23 (user), `generate_tasks.py --group-counts`, in `tasks_group_count/` |
| Starting points | 800 tasks | the 625 tasks with 2 to 5 travellers are starting points (departure city, cities, trip length, number of travellers, round trip or one way, traveller types and car seats kept) | done 2026-11-10 (`generate_tasks.py`) |
| Group size | 1 to 5 travellers (2 to 5 used) | one traveller more than TREK: 3 to 6 (a family of 6 adds a second grandparent) | done 2026-11-12 (user), in `generate_tasks.py`; tasks regenerated the same day |
| Trip length | 3, 6 or 9 days (1, 2 or 3 cities) | at least 6 days for every group | done 2026-11-12 (user): TREK's one-city 3-day trips are stretched to 6 days; 2- and 3-city trips keep 6 and 9 |
| Single-traveller tasks | 175 tasks | dropped, replaced by new starting points | decided (`TODO.md`) |
| Tasks with no direct flight on a leg | 69 group tasks | cities reordered so every leg has a flight; replaced if no order works | done 2026-11-10 (`generate_tasks.py`) |
| Impossible tasks | a third of the tasks; the agent must refuse and name the cause | none; every task is solvable once some soft constraints are given up | decided |
| Dates | trip length only | a date window per group, and for half the groups a hard date constraint inside it ("starts on or after", "back by", "only window 1/2") | window decided; date constraints done 2026-11-10 (`generate_tasks.py`) |
| Cities | every city of the task is visited | half the groups with 2-3 cities get a user constraint "skip" (a city other than the first) or "must include"; the route may then drop a city | done 2026-11-10 (`generate_tasks.py`, `planner.py`) |
| Order of the cities | the cities are visited in the order the query lists them; a one-way trip ends in the last | any order: the order is built from the constraints, not given by the task (user, 2026-11-19). The request lists the cities "in any order", a one-way trip says only "no flight back", and the grader accepts any order that visits each allowed city once (`planner.completeness`) | done 2026-11-19 (`planner.py`, `generate_tasks.py`, `strings_en.py`); tasks regenerated |
| Attractions per day | TREK's plans list attractions per day with no rule on how many | every group has a pace (relaxed 2–4 h, moderate 4–6 h, busy 7 h or more of visits on each day without a flight), checked like a constraint; the planner fills the days to match | done 2026-11-10 (`generate_tasks.py`, `planner.py`) |
| Travel time | `compute_travel_time` is a helper; nothing checks the plan's timing | every attraction visit must fit around the group's flights and the visits before and after it (`planner.travel_problems`) | done 2026-11-10; its cost in scoring still open |
| Budgets | one total per task | per person, in each user's table; a person's share is the group total divided by the number of travellers, whatever their rooms (built 2026-11-25, user; before, a room's price was split among its guests) | decided; equal split done 2026-11-25, tasks not regenerated |
| Constraints per traveller | a few constraints per task, for the whole party | every traveller who speaks has a constraint on every field (budget, dates, cities, pace, flights, seat, hotel, room, attractions, car); hard but solvable (`TASK_GENERATION.md` 6.3) | decided 2026-11-24 (user); not built, tasks not regenerated |
| Traveller types | shared by the whole party ("elderly travelers", "foodie") | used as a source of constraints for individual users (for example elevators for an elderly user) | done 2026-11-10 (`generate_tasks.py`) |
| Task text | 24 fixed sentence patterns | a short request per group; the users explain the rest in the chat, starting with 1-3 opening messages from a template (`strings_en.OPENING`) | decided; opening template done 2026-11-10 |

## Problems found in TREK's data, not yet decided

Found while building task 001 (`manual_tasks/task_001.md`):

- Accented letters and typographic dashes in names (for example "São Paulo", "Düsseldorf", "Madrid–Barajas", "Schönbrunn"): correctly stored, 627 distinct words. (Listed earlier by mistake as "broken characters": they only looked broken in the Windows terminal.) Kept as they are (user, 2026-10-27).
- Hotel names borrowed from other places: "Lobster Bay Garden Retreat" and "Herald Square Garden Resort" in Vienna.
- Visit lengths are fixed by type: every nature site 3 hours, every historic site 2 hours. Will change when the tasks are reworked (user, 2026-10-27).

Not a concern (user, 2026-10-27): some attraction types are wrong ("Azulejo Legacy Museum" is typed "Historic Site/Landmark"), and cars are picked up only at airports.

## How the city renames were done (2026-10-27)

1. For every city, TREK's airport names were compared with a public list of world cities (GeoNames, cities with more than 15,000 people). A city was flagged when its airport's name contains a different large city within 60 km ("Brussels Airport" for "Zaventem"), or when a city at least three times larger lies within 45 km.
2. The flagged list was checked by hand. Real cities were left alone even when flagged (Newark, Taoyuan, Macau, Sarasota, Santa Ana, Kampala, Köln, Sapporo, Seoul, São Paulo, Ciudad de México). Some names are local forms of real cities (Firenze, Genova, Napoli, Venezia); they are not airport towns and were not changed, and the user decided to keep them (2026-10-27).
3. The final list of 38 renames, with how each was found, is `city_renames.tsv`; every change the script made is in `data/build_log.txt`.
4. The script replaces the city everywhere in that city's records: the city field, hotel and attraction names that start with the city ("Zaventem Pearl Inn 3" → "Brussels Pearl Inn 3"), addresses and descriptions; and in the city fields of flights and the text of TREK's tasks. Airport names and car pickup places are not changed ("Narita International Airport" stays).
5. Where the real city already existed, the records were merged and given new ids. Names that then appeared twice got the old place in brackets: "London Resort Hotel 25 (Luton)", and 2 hotels and 15 attractions "(Jebel Ali)" in Dubai.
6. Checked afterwards: the same 372 cities in flights, hotels, attractions and cars; the same number of records as TREK (107,195 flights, 39,396 hotels, 55,814 attractions, 10,125 cars); no flight from a city to itself.

## How the data changes of 2026-10-29 were done

All are steps of `build_data.py`, which rebuilds `data/` from TREK and is deterministic: every random choice comes from a hash of a fixed seed and the item, so a rebuild gives identical files. Every hotel, attraction and car also got a key (`hotel_key`, `attraction_key`, `car_key`, for example "Lisbon#39"), which `pricing.py` uses.


### Items changed for one task (2026-12-10)

Each hotel below has no chain in the shared data. The task's own data puts it in a chain (`data_changes` in the task file, read with `KnowledgeBase.for_task`), because the task's hotel code is now for chains and the reference uses it on that hotel. The chain is one no requirement of the task names, with the brand that fits the hotel's stars. Nothing else about the hotel changes, and the shared data stays as it is. Built by `src/rescope_codes.py` (user, 2026-12-10).

The train and test tasks (user, 2026-12-12; `train_tasks/`, `test_tasks/`) change hotels in the same way and for the same reason, each in its own task file. Their list is written from the task files by `python src/build_knob_tasks.py report`: `docs/KNOB_TASKS_BUILD.md`, "Data changed per task".

| Task | Hotels put in a chain |
|---|---|
| task_008_new | H-KIX-3 Higashi Court Shinsaibashi (2.0★) → Bunkhouse (Bunkhouse); H-KIX-111 Higashi Loft Minami (2.5★) → Aurelia (Aurelia Express) |
| task_009_new | H-KIX-161 Kita Court Umeda (3.0★) → Oriel Suites (Oriel Suites); H-KIX-3 Higashi Court Shinsaibashi (2.0★) → Bunkhouse (Bunkhouse); H-KIX-146 Osaka Residence Kita (3.0★) → Oriel Suites (Oriel Suites) |
| task_010_new | H-KIX-3 Higashi Court Shinsaibashi (2.0★) → Bunkhouse (Bunkhouse); H-KIX-157 Minami Residence Higashi (3.0★) → Lotus Lane (Lotus Lane Hotels); H-KIX-144 Castle Court Kita (3.0★) → Lotus Lane (Lotus Lane Hotels); H-KIX-23 Castle House Center (3.0★) → Lotus Lane (Lotus Lane Hotels) |
| task_011_new | H-KIX-3 Higashi Court Shinsaibashi (2.0★) → Roadnest Inn (Roadnest Inn); H-KIX-144 Castle Court Kita (3.0★) → Oriel Suites (Oriel Suites); H-KIX-21 Urban Palace Hommachi (4.0★) → Corvina (Corvina Hotels); H-KIX-167 Dotonbori Residence Center (2.5★) → Roadnest Inn (Roadnest Inn) |
| task_012_new | H-OKA-126 Naha Retreat Square (2.5★) → Wayfarer Inn (Wayfarer Inn); H-OKA-26 Ashibina Pacific Oasis Square Sunabe (3.0★) → Oriel Suites (Oriel Suites); H-OKA-167 East Coast Retreat Uruma (3.0★) → Oriel Suites (Oriel Suites); H-OKA-135 Grand Court Mihama (2.5★) → Wayfarer Inn (Wayfarer Inn) |
| task_013_new | H-FUK-158 Island House Tenjin (2.5★) → Aurelia (Aurelia Express); H-FUK-36 Blue Court Bay (1.0★) → Bunkhouse (Bunkhouse); H-FUK-39 Island Tower Fukuoka (2.0★) → Bunkhouse (Bunkhouse) |

### Airline codes (step 2)

TREK never had an airline field; the airline exists only as the first two letters of the flight number. TREK's generator gave every flight one of 676 two-letter codes, about 160 flights each, spread over the world with no pattern (TREK's repository does not include the code that made them). We did not choose or change any airline: the script copies the first two letters of each flight number into a new `airline_code` column ("CU 5619" → "CU") and stops if any code is not exactly two capital letters. All 107,195 flights passed.

### Amenity names (step 3)

What changed, in hotel amenities, attraction facilities and car services:

- The same thing written differently now has one name: "High speed WiFi" → "High-speed Wi-Fi"; "On-site bars" and "bars" → "Bar"; "Laundry service" → "Laundry"; "Scenic rooms/villas" → "Scenic rooms"; "Nursing facilities" → "Nursing rooms"; "wheelchair rentals" → "Wheelchair rental"; "Late pick up services" → "Late pick-up service".
- All Wi-Fi is free (user, 2026-10-29): "Wi-Fi" (every hotel), the cars' "WiFi" and "Free Wi-Fi" are all "Free Wi-Fi". "High-speed Wi-Fi" stays a separate amenity (the one business travellers need); it is also free.
- "Ramps/lifts" (hotels) is split into "Ramps" and "Elevators", since a lift is an elevator (user, 2026-10-29). A search for elevators now finds these hotels too.
- Car services are singular (user, 2026-10-29): "Accessible cars", "Chauffeured cars", "Women-only cars" → "Accessible car", "Chauffeured car", "Women-only car".
- Capital letters are the same everywhere: the first letter is a capital, the rest lower case, except abbreviations and names (VIP, EV, GPS, Wi-Fi, Braille). So "First Aid Station" → "First aid station", "parking" → "Parking", "Luggage Storage" → "Luggage storage".
- Kept: the car service "Free cancellation", which every car has. All car bookings are freely cancellable, as in the real world (user, 2026-10-29); the booking layer's other cancellation terms (a fee, non-refundable) apply to flights, hotels and attraction tickets.
- A place that ended up with the same name twice keeps it once.

How: a fixed list of merges and one split in the script, then the capital-letter rule. Every change, with how many records it touched, is in `data/amenity_name_changes.tsv` (44 changes). Checked afterwards: no two of the remaining names are the same thing written differently (by capitals, spelling, plural or punctuation).

### Seats (step 4)

TREK's flights have no seats. Every flight now has a seat layout, by the distance between its airports: under 1,500 km "3-3" with 30 rows (180 seats), under 4,500 km "3-3" with 37 rows (222 seats), beyond that "3-3-3" with 33 rows (297 seats). New columns: `seat_layout`, `seat_rows`, and the number of `window_seats`, `middle_seats` and `aisle_seats` (per row: 2, 2, 2 for "3-3"; 2, 3, 4 for "3-3-3"). How many are still free on a date is set per task by the booking layer, not here.

### Hotel areas and usual prices (step 5)

- **Areas:** each city's hotels are split into up to 4 areas by their coordinates (k-means, about one area per 20 hotels), named by direction from the city's middle: "Lisbon – centre", "Lisbon – north-west". 1,488 areas in all. Areas are used only for pricing.
- **Usual price** (`usual_price`, for a standard double room per night) = star price × city level × area factor × special amenities × a small variation:
  - Star price: 1★ $40, 1.5★ $45, 2★ $55, 2.5★ $65, 3★ $75, 3.5★ $90, 4★ $110, 4.5★ $135, 5★ $165.
  - City level: the city's median TREK hotel price compared with the median over all cities, kept between 0.6 and 1.6, so cities that were expensive in TREK stay expensive.
  - Area factor: 1.10 for the centre, 0.90–1.05 for other areas.
  - Special amenities: +8% for each of Spa, Rooftop lounges/nightclubs, Photography services/packages (at most +16%). This is the "unless special amenities explain it" exception.
  - Variation: ±4% per hotel. The steps between star levels are larger than that, so it can never reverse the order.
- TREK's own price is kept as `trek_price` for reference.
- Check: among all 191,850 pairs of hotels in the same area with the same special amenities and different stars, the better hotel is never cheaper (in TREK, 30% of such pairs in a city were reversed).

### Prices by date (`pricing.py`)

`pricing.py` gives the price of any hotel night, flight ticket, attraction ticket or car day on a given date, so searches, bookings and grading always agree.

- Hotels: usual price × room type factor × date factor, and on about 5% of nights (chosen by a hash of hotel and date) a deal of 20–40% off, shown only as a lower price.
- Flights, attraction tickets and cars: TREK's price × date factor × ±10% per item and date.
- Date factor: weekend ×1.25 (hotels: Friday and Saturday nights; flights: Friday and Sunday; attractions: Saturday and Sunday; cars: Friday and Saturday); Christmas to New Year and the Easter week ×1.30; otherwise the summer peak ×1.20 and the off-season ×0.90. Summer is June–August north of the equator and December–February south of it; the off-season is November, January and February in the north and May–July in the south; within 15° of the equator there is no summer peak or off-season. Each city's latitude (from its airports) and continent are in `data/city_facts.csv`.
- Example, Lisbon Pearl Inn 23 (2★, usual price $51), standard double: Monday 7 June 2027 $61.20 (summer); Friday 11 June $76.50 (summer, weekend); Wednesday 10 November $45.90 (off-season); Tuesday 28 December $66.30 (holiday); Saturday 27 March $60.87 (Easter week and weekend would be $82.88, with a 27% deal that night).

### Room types (step 6)

Each hotel lists the room types it offers (`room_types`): single, standard double and standard twin everywhere; deluxe double and deluxe twin from 3.5★; triple in 80% of hotels; family where the hotel has child-friendly rooms, otherwise in 30%; suite from 4★. Guests, beds and price factor per type are in `pricing.py` (single 0.75, standard 1.0, deluxe 1.4, triple 1.3, family 1.6, suite 2.5, times the usual price).

### Hotel chains (step 7)

31 invented chains with 41 brands (`data/hotel_chains.csv`), of the three kinds the user asked for:

- Always luxurious: Solenne Collection, Velmora, Maison Albrecht, Celestine Palace, Amaranth Residences (4.5–5★).
- Always cheap: Wayfarer Inn, Sleepwell Inn, Copper Kettle Inn, Roadnest Inn, Bunkhouse, Easyrest Inn, Caravel Inn (1–3★). In between, single-level chains: Brightwater, Quillon, Corvina, Sable Bay, Linden & Vale (4–4.5★); Cobalt Stay, Harbourline, Oriel Suites, Tessera, Saltmarsh Suites, Lotus Lane, Pinegate, Mirador (3–4★).
- Several levels in one chain: Aurelia (Aurelia Grand 5★, Aurelia Hotels 4–4.5★, Aurelia Express 2.5–3★), Northstar (Reserve, Hotels, Lite), Palmera (Resorts, Inn), Kestrel (Collection, Hotels, Basics), Halden (Signature, Hotels, Stay), Saffron (Palace, Suites).

Each brand has home continents and is present in a share of those cities. In each city where it is present, it takes a seeded number of the not-yet-chained hotels whose stars fit its level (between 1 and three times its per-city size, times `CHAIN_SIZE` = 1.4, tuned so that about half of all hotels are in a chain, as the user asked on 2026-10-29). Result: 19,119 of 39,396 hotels (49%) belong to a chain; the rest are standalone. Hotels keep their TREK names; new columns `chain` (used for chain discounts) and `brand`. The names are invented; any likeness to a real brand is accidental.

### Hotel cancellation terms (step 8)

Decided with the user on 2026-10-29: some chains, the more expensive hotels and 2-star hotels have a cancellation fee; all other hotels have free cancellation. New column `cancellation`: "fee: 10% of the price or the first night, whichever is cheaper, at most $100" or "free".

- Chains with a fee: Solenne, Velmora, Maison Albrecht, Corvina, Pinegate, Northstar, Sleepwell Inn, Bunkhouse (a mix of luxury, mid-range and cheap chains).
- More expensive: the most expensive 20% of each city's hotels by usual price.
- 2 stars: hotels with exactly 2★.
- The fee is 10% of the price of the stay or the price of the first night, whichever is cheaper, and never more than $100 per room (user, 2026-11-03; before: 20% of the stay). The cap is for hotels only; flight and attraction fees have none (user, 2026-11-10). `pricing.py` computes it (`hotel_cancellation_fee`).
- Result: 13,993 hotels (36%) with a fee (4,370 because of the chain, 7,356 because of the price, 2,267 because of 2 stars), 25,403 (64%) free.

### Attraction time slots (step 9)

Decided with the user on 2026-10-29: a slot starts every visit length, rounded to whole hours, from opening time, as long as the visit ends by closing time. TREK's visit lengths are already whole hours (2, 3, 6, 7 or 8). New columns `slot_hours` and `slot_starts`, for example open 08:30–17:30 with a 2-hour visit gives 08:30, 10:30, 12:30, 14:30. Which slots are still free on a date is set per task by the booking layer. Theme parks (15,253) have no slots: they are booked as a day ticket for a date (user, 2026-10-29). This also settles 384 evening theme parks that are open for less time than their visit length. Every other attraction has at least one slot.

### Flight and attraction cancellation terms (step 8b)

Decided with the user on 2026-10-29. New column `cancellation` in the flights and attractions.

- Flights, chosen at random per flight (seeded by the flight number): 30% free cancellation, 40% a fee of 10% of the price, 30% non-refundable. Result: 32,050 free, 42,852 with a fee, 32,293 non-refundable.
- Attraction tickets: a fee of 20% of the ticket price, for every attraction.

### Attraction ratings (step 10)

Decided with the user on 2026-11-10: TREK's attractions have no rating (their only score, `rate_of_restaurant`, is for the restaurant and fixed by type), and TREK's data is fully synthetic, so a rating is invented. New column `rating`, 1 to 5 with one decimal, like review sites: drawn per attraction from a hash (normal, mean 4.2, spread 0.3), plus 0.03 for each facility beyond the six every attraction has, kept between 2.5 and 5.0. Result: 2.9 to 5.0, deciles 4.0 to 4.8. `search_attractions` shows it, sorts by it by default (then price), and has a `min_rating` filter. Done 2026-11-10. Users can also ask for it: the "attraction rating" constraint (`TASK_GENERATION.md` 6.1), added the same day.

### Added items (step 11, 2026-11-24)

Asked by the user on 2026-11-24 ("it is possible to add attractions/hotels to cities if that is what is limiting us"). With every traveller wanting an amenity, a facility and a car service (`TASK_GENERATION.md` 6.3), the bundles leave almost nothing: in Sacramento and Salt Lake, only 7 and 5 hotels, 4 and 4 attractions and 2 and 2 cars had both the accessibility and the elderly bundle. `EXTRA` in `build_data.py` lists the cities and how many items each gets; for now Sacramento and Salt Lake, +100 hotels, +150 attractions, +54 cars each. Each added item:

- copies a random TREK item of the same city as its template: stars, restaurant rating and rate (hotels); type, opening hours, visit length, time slots and cancellation (attractions); car type, seats and pickup place (cars);
- gets new bundles, drawn at random (as many as a random TREK item of the city has), and the amenities, facilities or services those bundles hold in TREK's items (base items every record has, then each bundle's own);
- hotels: a name like TREK's ("Sacramento Garden Inn 151"), a position between two TREK hotels, the area of the nearest one, a rating near a random TREK hotel's, and every derived field by the rules of steps 5-8 (usual price from stars, city, area and special amenities; room types; a chain present in the city 60% of the time, among the brands that fit its stars; cancellation terms); `trek_price` is empty;
- attractions: a name put together from two names of the same type in the city, a ticket price within 15% of the template's, a position as for hotels, and a rating by step 10;
- cars: a price per day within 10% of the template's.

Result: 11 hotels in each city with both the accessibility and the elderly bundle (before 7 and 5), 6 and 8 attractions (4 and 4), 4 and 5 cars (2 and 2). Checked with git: the rebuild only adds rows (609 lines: 600 items and one line of `build_log.txt`); no TREK row changed.

### Flight renames (step 12, 2026-11-26)

Asked by the user on 2026-11-26 for the hand-built task 003 (Seoul → Chongqing → Xi'an → Seoul): flight FL 6857 (Chongqing → Xi'an, 21:51 → 23:00, base price $149.40) becomes DA 6857, so it belongs to airline DA, which also flies Seoul → Chongqing (DA 6646). `FLIGHT_RENAMES` in `build_data.py` lists the renames (old number → new number); step 12 applies them last, after the cancellation terms (step 8b), which are drawn from the flight number, so the flight keeps its terms (non-refundable). The new number must not be taken (the build checks this).

What changes with the number: `airline_code` (FL → DA; FL keeps 148 flights, DA now has 153), and the price on each date, because `pricing.py` draws each flight's ±10% variation per date from its number (for example, 2027-06-04: $221.99 → $234.01). The base price, times, seats and terms are the same.

Applied to `data/flight_data/flights.csv` directly (one row) with a line added to `build_log.txt`, as a rebuild would; also in `manual_tasks/task_003/` (`flights.csv`, `data_seoul_chongqing_xian.md`). Nothing in `tasks/` used the flight.

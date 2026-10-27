# Changes from TREK

Every change TravelBookingBench makes to the data, functions and tasks it takes from TREK. TREK's own files stay untouched in `TREK/` (the clone of the paper's repository); changed copies live in `TravelBookingBench/`.

Each change is marked **done** (already in a file here) or **decided** (agreed, not yet applied). Decisions and their reasons are in `BOOKING_LAYER_PLAN.md`; open items are in `TODO.md`.

## Functions

| What | TREK | TravelBookingBench | Status | File |
|---|---|---|---|---|
| Travel time on the road | 15 min + 1 min per km, at least 45 min | 15 min + 1 min per km, at least 15 min | done 2026-10-27 | `travel_time.py` |
| Time at the airport after landing | none | 1 hour before the group can travel on (`min_gap_after_landing`) | done 2026-10-27 | `travel_time.py` |
| Time at the airport before a flight | none | the group must be there 2 hours before departure (`min_gap_before_departure`) | done 2026-10-27 | `travel_time.py` |
| Amenity, facility and car-service search | semantic search (embeddings) | exact match on amenity names, like the filters on booking sites | decided | |
| Search tools | no dates | every search takes dates; results show the price on those dates, the cancellation terms and any special offer, but not availability | decided | |
| Booking | none: the agent submits a written plan (`submit_plan`) | booking tools per kind (`book_flight`, `book_hotel`, `book_attraction`, `book_car`), plus `cancel_booking`, `list_bookings` and `finish`; the booked plan is graded, not a written one | decided | |
| `compute_travel_time`, `write_note` | free helper tools | kept | decided | |

## Data

| What | TREK | TravelBookingBench | Status |
|---|---|---|---|
| Dates | flights have times but no dates; nothing else has dates | everything has dates: flights, hotel nights, cars, attraction visits | decided |
| Hotel prices | one price per hotel, unrelated to stars (in a city, 30% of hotel pairs with different stars have the better hotel cheaper) | a usual price that follows the stars within the same city and area (unless special amenities explain otherwise), then varied by date: weekends, Christmas–New Year, Easter week and the summer peak cost more, off-season less; deals shown only as a lower price | decided |
| Hotel areas | none | a few areas per city, made from the hotels' coordinates; used only for pricing | decided |
| Flight prices | one price per flight | varied by date like hotel prices, plus a small variation per flight; busiest days Friday and Sunday | decided |
| Room types | one price for a room for two | single, standard double, standard twin, deluxe, triple, family, suite, each with a price factor | decided |
| Seats | none | window, middle or aisle | decided |
| Availability | none | set per task: some items unavailable, plus 2 interruptions at booking time per group | decided |
| Cancellation terms | none | free cancellation, a fee, or non-refundable, shown in the search results | decided |
| Attraction time slots | opening hours and a visit length only | bookable time slots | decided (2-hour slots used by hand in task 001) |
| Hotel chains | none | some hotels in different cities share a brand, so chain discounts are possible; task 001 treats hotels named "<City> Pearl …" as one chain | decided, method not fixed |
| Special offers | none | a "special offer" field on hotels and flights, with a code (for example "after your first CU booking, further CU bookings are 40% off, code CU40"); the airline is the code at the start of TREK's flight numbers | decided |
| Amenity names | the same thing written differently ("wheelchair rental" / "wheelchair rentals", "Wi-Fi" / "WiFi", and others) | one name per thing, every change listed in a mapping file | decided (`TODO.md`) |
| Amenity bundles | amenities come in fixed bundles per traveller type, never split | possibly split up with a seed, place by place | open question (`TODO.md`) |

## Tasks

| What | TREK | TravelBookingBench | Status |
|---|---|---|---|
| Task structure | one party, one request | three groups per task, each with its own users, hidden preference tables and chat | decided |
| Starting points | 800 tasks | the 625 tasks with 2 to 5 travellers are starting points (departure city, cities, trip length, number of travellers kept) | decided |
| Single-traveller tasks | 175 tasks | dropped, replaced by new starting points | decided (`TODO.md`) |
| Tasks with no direct flight on a leg | 69 group tasks | cities reordered so every leg has a flight; replaced if no order works | decided |
| Impossible tasks | a third of the tasks; the agent must refuse and name the cause | none; every task is solvable once some soft constraints are given up | decided |
| Dates | trip length only | a date window per group | decided |
| Budgets | one total per task | per person, in each user's table | decided |
| Traveller types | shared by the whole party ("elderly travelers", "foodie") | used as a source of constraints for individual users (for example elevators for an elderly user) | decided |
| Task text | 24 fixed sentence patterns | a short request per group; the users explain the rest in the chat | decided |

## Problems found in TREK's data, not yet decided

Found while building task 001 (`manual_tasks/task_001.md`):

- Broken characters in names: "Sch�nbrunn", "Madrid�Barajas", "�" in place of "—".
- Some city names are airport towns: "Schkeuditz" (Leipzig), "Zaventem" (Brussels), "Balice" (Kraków), "Spata-Artemida" (Athens).
- Hotel names borrowed from other places: "Lobster Bay Garden Retreat" and "Herald Square Garden Resort" in Vienna.
- Some attraction types are wrong: "Azulejo Legacy Museum" and "Eternal Echoes Museum" are typed "Historic Site/Landmark".
- Visit lengths are fixed by type: every nature site 3 hours, every historic site 2 hours.
- Airlines fly scattered routes with no home region.
- Cars are picked up only at airports: 27 per city, 9 types, 3 of each.

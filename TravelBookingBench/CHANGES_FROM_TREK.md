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

The changed copy of TREK's data is in `TravelBookingBench/data/` (flights, hotels, attractions, cars, and TREK's task file `trek_queries.csv`). It is rebuilt from `TREK/` by `data/rename_airport_towns.py`.


| What | TREK | TravelBookingBench | Status |
|---|---|---|---|
| City names | 38 cities named after the town or region of their airport instead of the city it serves ("Zaventem" for Brussels, "Spata-Artemida" for Athens, "Bedfordshire" for London Luton) | renamed to the real city; three merged into a city that already existed (Bedfordshire into London, Jebel Ali into Dubai, Narita into Tokyo), so there are 372 cities instead of 375 | done 2026-10-27 |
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

- Accented letters and typographic dashes in names (for example "São Paulo", "Düsseldorf", "Madrid–Barajas", "Schönbrunn"): correctly stored, 627 distinct words. (Listed earlier by mistake as "broken characters": they only looked broken in the Windows terminal.) Kept as they are (user, 2026-10-27).
- Hotel names borrowed from other places: "Lobster Bay Garden Retreat" and "Herald Square Garden Resort" in Vienna.
- Visit lengths are fixed by type: every nature site 3 hours, every historic site 2 hours. Will change when the tasks are reworked (user, 2026-10-27).
- Airlines fly scattered routes with no home region.

Not a concern (user, 2026-10-27): some attraction types are wrong ("Azulejo Legacy Museum" is typed "Historic Site/Landmark"), and cars are picked up only at airports.

## How the city renames were done (2026-10-27)

1. For every city, TREK's airport names were compared with a public list of world cities (GeoNames, cities with more than 15,000 people). A city was flagged when its airport's name contains a different large city within 60 km ("Brussels Airport" for "Zaventem"), or when a city at least three times larger lies within 45 km.
2. The flagged list was checked by hand. Real cities were left alone even when flagged (Newark, Taoyuan, Macau, Sarasota, Santa Ana, Kampala, Köln, Sapporo, Seoul, São Paulo, Ciudad de México). Some names are local forms of real cities (Firenze, Genova, Napoli, Venezia); they are not airport towns and were not changed, and the user decided to keep them (2026-10-27).
3. The final list of 38 renames, with how each was found, is `data/city_renames.tsv`; every change the script made is in `data/city_renames_log.txt`.
4. The script replaces the city everywhere in that city's records: the city field, hotel and attraction names that start with the city ("Zaventem Pearl Inn 3" → "Brussels Pearl Inn 3"), addresses and descriptions; and in the city fields of flights and the text of TREK's tasks. Airport names and car pickup places are not changed ("Narita International Airport" stays).
5. Where the real city already existed, the records were merged and given new ids. Names that then appeared twice got the old place in brackets: "London Resort Hotel 25 (Luton)", and 2 hotels and 15 attractions "(Jebel Ali)" in Dubai.
6. Checked afterwards: the same 372 cities in flights, hotels, attractions and cars; the same number of records as TREK (107,195 flights, 39,396 hotels, 55,814 attractions, 10,125 cars); no flight from a city to itself.

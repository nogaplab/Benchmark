# The data: what we have for each bookable thing

Written 2026-11-05 from the files in `data/` (built from TREK by `build_data.py`). Counts and examples were read from the data by a script. How each changed or added column was made is in `CHANGES_FROM_TREK.md`.

Columns:
- **Source:** "TREK" means kept from TREK, possibly cleaned (city renames, amenity names); "new" means added by `build_data.py`, with its step number.
- **In search:** whether the agent sees the column in search results (`booking_env.py`). "Used" means it shapes what the agent sees without being shown itself.

| Kind | Records | Files |
|---|---|---|
| Flights | 107,195 on 10,944 routes (1 to 203 flights per route, median 5) | `data/flight_data/flights.csv` |
| Hotels | 39,396 in 372 cities | `data/hotel_data/<city>_hotel.csv` |
| Attractions | 55,814 in 372 cities | `data/attraction_data/<city>_attraction.csv` |
| Cars | 10,125 in 372 cities | `data/car_data/<city>_rental_cars.csv` |

Other files:
- `city_facts.csv`: latitude and continent per city, used for seasons in pricing.
- `hotel_chains.csv`: the 31 chains and 41 brands.
- `flight_data/VALID_airports_id.csv`: TREK's airport list.
- `amenity_name_changes.tsv`
- `trek_queries.csv`: TREK's tasks.
- `build_log.txt`

Since 2026-11-24, Sacramento and Salt Lake have more items than TREK gave them (200 hotels, 300 attractions, 81 cars each; `build_data.py` step 11, `CHANGES_FROM_TREK.md`); the counts above are from 2026-11-05.

Nothing in the data has dates. Prices by date are computed by `pricing.py`. Availability, failures and promotions are set per task, in the task file, and applied by `booking_env.py`.

## Flights

### Columns

| Column | Meaning | Source | In search | Example |
|---|---|---|---|---|
| `flight_id` | row number | TREK | no | 1 |
| `flight_number` | unique flight number; the agent books by it | TREK | yes | CW 2271 |
| `airline_code` | the two letters of the flight number (676 airlines) | new, step 2 | inside the flight number | CW |
| `departure_city`, `arrival_city` | cities (372) | TREK, renamed (step 1) | yes | Prague → Lisbon |
| `departure_airport_name`, `arrival_airport_name` | airport names (392 airports) | TREK | yes | Václav Havel Airport Prague |
| `departure_airport_iata_code`, `arrival_airport_iata_code` | airport codes | TREK | no (`compute_travel_time` accepts them) | PRG, LIS |
| `departure_time`, `arrival_time` | local times, the same every day; 9,671 flights land the next day | TREK | yes, with "+1 day" and the duration | 11:25, 14:20 |
| `price` | TREK's price per ticket; $9 to $12,800, median $190 | TREK | used: the date's price comes from `pricing.flight_ticket` | 138.42 |
| `cancellation` | `free` 30%, `fee: 10% of the price` 40%, `non-refundable` 30% | new, step 8b | yes, the fee in dollars | non-refundable |
| `seat_layout` | `3-3` or `3-3-3` (by distance) | new, step 4 | no | 3-3 |
| `seat_rows` | 30, 37 (3-3) or 33 (3-3-3) | new, step 4 | no | 30 |
| `window_seats`, `middle_seats`, `aisle_seats` | seats of each type | new, step 4 | no; seats are assigned at booking | 60, 60, 60 |
| `departure_airport_latitude`, `_longitude` and `arrival_…` | airport positions | TREK | no (used by `compute_travel_time`) | 50.1008, 14.26 |
| `departure_airport_continent`, `_country` and `arrival_…` | continent and country codes | TREK | no | EU, CZ |

### What a flight search shows

`search_flights(origin, destination, date)` lists the direct flights on that route, sorted by price on that date by default:

```
NM 2040 · Prague (Václav Havel Airport Prague) 11:25 → Lisbon (Lisbon Humberto Delgado Airport) 14:20 · 2h 55m
$138.42 per ticket · Non-refundable
```

It shows:
- the flight number, which includes the airline code;
- the cities and airport names;
- the departure and arrival times, with "+1 day" when the flight lands the next day;
- the duration;
- the price per ticket on that date;
- the cancellation terms.

It does not show seats, availability or promotions. Seats appear only in the booking confirmation; availability is found out only by booking.

The duration is arrival minus departure, as TREK gives them, with no time zones.

## Hotels

### Columns

| Column | Meaning | Source | In search | Example |
|---|---|---|---|---|
| `hotel_id` | number within the city | TREK | inside the ID | 23 |
| `hotel_key` | `<city>#<number>`, used by pricing and task files | new | no; the agent sees the ID `H-LIS-23` | Lisbon#23 |
| `name` | hotel name; chain hotels keep their own names | TREK, renamed (step 1) | yes | Lisbon Sunrise Inn 3 |
| `city_name`, `country` | | TREK, renamed (step 1) | city as a heading when several cities are searched | Lisbon, Portugal |
| `star` | 1 to 5 in half stars; median 3.5 | TREK | yes | 4.0 |
| `rating` | guest rating 1 to 10; median 8.8 | TREK | yes | 8.4 |
| `area` | part of the city (up to 4 per city, by direction from the centre) | new, step 5 | yes | Lisbon – centre |
| `usual_price` | price of a standard double room on an ordinary night, set from the stars, the city's price level, the area and special amenities; $33 to $347, median $96 | new, step 5 | used: room prices by date come from `pricing.hotel_night` | 117 |
| `trek_price` | TREK's original price (unrelated to stars), kept for reference | TREK (renamed from `price`) | no | 41.0 |
| `room_types` | room types offered; every hotel has single, standard double and standard twin; triple 80%, deluxe double and twin 53%, family 49%, suite 39% | new, step 6 | yes, with the total for the stay of each | ['single', 'standard double', …] |
| `chain`, `brand` | chain and brand; 49% of hotels are in one of 31 chains (41 brands) | new, step 7 | yes | Pinegate, Pinegate Hotels |
| `cancellation` | `free`, or the fee "10% of the price or the first night, whichever is cheaper, at most $100" (some chains, the most expensive 20% in each city, and 2-star hotels) | new, step 8 | yes | free |
| `amenities` | list of amenities (vocabulary below) | TREK, names made consistent (step 3) | yes | ['Free Wi-Fi', 'Elevators', …] |
| `amenities_group` | the traveller types the amenities were drawn for | TREK | no | ['disabled traveler', 'photography'] |
| `rate_of_restaurant` | the hotel restaurant's score, 1 to 5 | TREK | no | 4 |
| `about` | a sentence describing the hotel (still has TREK's original price and amenity names) | TREK, renamed (step 1) | no | Lisbon Pearl Inn 1 is a 4-star hotel … |
| `address`, `latitude`, `longitude` | | TREK | no (position used by `compute_travel_time`) | Avenida Beira-Mar, 6903, Lisbon |

**Amenity vocabulary:**
- Every hotel has: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant.
- 49% of hotels have: Bar, 24-hour front desk, Scenic rooms, Elevators, Spa, Laundry.
- 28% of hotels each have: Late room service, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, EV charging for electric vehicles, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Sunrise calls, Photography services/packages, Communal kitchens, Lockers, Gym, Premium bedding, Pet-friendly, Pet rest area, Pet beds, Durable floors.

### What a hotel search shows

`search_hotels(city, check_in, check_out)` is sorted by rating, then price, by default:

```
H-LIS-5 · Alfama Riverside Retreat · 4★ · rating 10.0 · Lisbon – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, …, Ramps, Elevators, Accessible rooms/bathrooms
2027-06-02–2027-06-05 (3 night(s)), total per room: single $339.31 · standard double $452.41 · … · suite $1,131.02
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
```

It shows:
- the ID and name;
- the stars and rating;
- the area;
- the chain and brand, if any;
- all amenities;
- every room type, with its total price for those nights;
- the cancellation terms.

It does not show availability, the restaurant score, the description, the address or promotions. Filters: name, minimum stars, minimum rating, maximum price per night (standard double), and amenities (exact names).

## Attractions

### Columns

| Column | Meaning | Source | In search | Example |
|---|---|---|---|---|
| `attraction_id` | number within the city | TREK | inside the ID | 31 |
| `attraction_key` | `<city>#<number>` | new | no; the agent sees the ID `A-MAD-31` | Madrid#31 |
| `attraction_name` | | TREK | yes | Alfama Green Haven |
| `city_name`, `country` | | TREK, renamed (step 1) | city as a heading when several cities are searched | Lisbon |
| `type` | Nature/Scenery/Park 18,200 · Theme Park/Amusement Park 15,253 · Historic Site/Landmark 11,544 · Museum/Art Gallery 10,817 | TREK | yes | Museum/Art Gallery |
| `rating` | visitor rating 1 to 5, one decimal; invented, since TREK has none: centred near 4.4, a little higher with more facilities; from 2.9 to 5.0, deciles 4.0 to 4.8 | new, step 10 | yes; default sort, and a minimum-rating filter | 4.5 |
| `open_hours` | one range, the same every day (74 different ranges) | TREK | yes | 09:00-17:30 |
| `duration_of_visit` | 2, 3 hours (most); 6, 7 or 8 hours (theme parks) | TREK | yes | 2 hours |
| `slot_hours`, `slot_starts` | bookable slots: one every visit length from opening; empty for theme parks (day tickets) | new, step 9 | yes, as "every N hours from X (last start Y)" or "Day ticket" | 2, ['09:00', '11:00', …] |
| `ticket_price` | TREK's ticket price; $0 to $149, median $14 | TREK | used: the date's price comes from `pricing.attraction_ticket` | 15.4 |
| `cancellation` | always "fee: 20% of the ticket price" | new, step 8b | yes, with the fee in dollars | |
| `facilities` | list of facilities (vocabulary below) | TREK, names made consistent (step 3) | yes | ['Restrooms', 'Wheelchair rental', …] |
| `facilities_group` | the traveller types the facilities were drawn for | TREK | no | ['with children'] |
| `rate_of_restaurant` | fixed by type, not per attraction: historic sites 3.5, nature 3.7, theme parks 3.75, museums 4.0 | TREK | no | 3.7 |
| `overview` | a sentence describing it | TREK | no | |
| `address`, `latitude`, `longitude` | | TREK | no (position used by `compute_travel_time`) | |

TREK's data is fully synthetic (names, descriptions, prices, hours, addresses), so the attraction rating is invented too (user, 2026-11-10).

**Facility vocabulary:**
- Every attraction has: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage.
- 40% have: Wheelchair rental.
- 22% each have: Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Accessible restrooms, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Benches/rest areas, City passes, Self-guided tours, Night markets, Bar, Evening shows, Private tours, Skip the line passes, VIP exclusive events, Pet-friendly, Pet water stations, Pet rest area, High-speed Wi-Fi, Food markets, Tasting tours, Group tours, Security, Parking.

### What an attraction search shows

`search_attractions(city, date)` is sorted by rating, then price, by default:

```
A-LIS-134 · Echoes of the Atlantic · Museum/Art Gallery · rating 4.5 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $3.26 per ticket · Cancellation fee 20% of the ticket price ($0.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, …
```

It shows:
- the ID, name and type;
- the rating;
- the opening hours;
- the visit length;
- the slots, or "Day ticket" for theme parks;
- the ticket price on that date;
- the cancellation fee;
- all facilities.

It does not show availability, the description or the address. Filters: name, type, facilities (exact names), minimum rating, and maximum ticket price.

## Cars

### Columns

| Column | Meaning | Source | In search | Example |
|---|---|---|---|---|
| `car_id` | number within the city | TREK | inside the ID | 7 |
| `car_key` | `<city>#<number>` | new | no; the agent sees the ID `C-LIS-7` | Lisbon#7 |
| `city_name` | | TREK, renamed (step 1) | city as a heading when several cities are searched | Lisbon |
| `car_type` | Compact, Economy, Sedan, SUV, Minivan, Luxury, Convertible, EV, Wagon (1,125 each) | TREK | yes | Sedan |
| `capacity` | seats: 4, 5 or 7 | TREK | yes | 5 |
| `price_per_day` | TREK's price; $22 to $267, median $87 | TREK | used: each day's price comes from `pricing.car_day` | 64.44 |
| `pickup_location` | the city's airport; cars are only picked up there | TREK (not renamed) | yes | Lisbon Humberto Delgado Airport |
| `extra_services` | list of services (vocabulary below) | TREK, names made consistent (step 3) | yes | ['GPS navigation', …] |
| `extra_services_group` | the traveller types the services were drawn for | TREK | no | ['road trip', 'with children'] |

Cancellation is always free (decided 2026-10-29), so there is no column.

**Service vocabulary:**
- Every car has: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support.
- 33% each have: Child seats, Child locks.
- About 30% each have: Women-only car, Airport safe waiting areas, Wheelchair space, Hand controls, Accessible car, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service, Free Wi-Fi, Pet seat belts, Pet-friendly, Roadside emergency support, Advanced driving assistance systems.

### What a car search shows

`search_cars(city, pickup_date, return_date)` is sorted by total price by default:

```
C-LIS-7 · Sedan · 5 seats · pick-up at Lisbon Humberto Delgado Airport
$77.06 per day on average, $231.19 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, …, Wheelchair space, Hand controls, Accessible car
```

It shows:
- the ID and type;
- the seats;
- the pick-up airport;
- the average price per day and the total for those dates;
- free cancellation;
- all extras.

It does not show availability. Filters: car type, minimum seats, extras (exact names), and maximum price per day.

## What the agent never sees in a search

Also never in a search: free cancellation periods, which a task sets for its own bookings. They are not part of the data (user, 2026-12-01). Built on 2026-12-01: the periods that the first version of the time code gave to many items are gone.

- **Availability:** what is sold out, which room types, seats or slots are gone. The agent finds out only by booking.
- **Price changes at booking:** they come as an offer.
- **Promotions:** a promo code appears only in the confirmation of a booking that earns it.
- **The traveller-type tags** (`*_group` columns), the descriptions, addresses and restaurant scores.

Positions are not shown either, but `compute_travel_time` uses them.

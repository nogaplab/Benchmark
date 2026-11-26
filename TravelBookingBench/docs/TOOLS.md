# Agent tools: draft

Draft of 2026-10-27, updated 2026-10-29. Built from the decisions in `BOOKING_LAYER_PLAN.md`; everything in it is agreed.

General rules:

- The agent loop is built like GroupTravelBench's (decided 2026-10-27): tools through native function calling. The travellers are scripted and reached only with `ask_to_give_up` (below).
- Dates are `YYYY-MM-DD`, times are 24-hour `HH:MM`, prices are in USD.
- Searches show what exists, its price on the given dates and its cancellation terms. They show no promotions: a promo code only appears in the confirmation of a booking that earns it (decided 2026-11-03). They never show availability: the agent finds that out only by booking.
- Results always come in a fixed order: the `sort_by` the agent asks for, or else the default for that search.
- Every booking commits. It either succeeds, or fails with a reason and books nothing, or returns an offer on different terms.
- IDs: hotels `H-LIS-23`, attractions `A-MAD-31`, cars `C-LIS-5` (the city's busiest airport code and the item's number); flights by flight number.
- `booking_env.py` (search, booking and helper tools), `group_chat.py` (`travellers.py`, `ask_to_give_up`), `tools_en.py` (the definitions the agent receives), `run_episode.py` (the loop).

## Talking to the travellers

There is no chat and no user simulator (`PREFERENCE_RULES.md`): every traveller states every requirement up front, in the agent's opening message, and the only exchange is a give-up request answered by a script (`travellers.py`). Text the agent writes outside tool calls reaches nobody.

### `ask_to_give_up` (2026-11-19)

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | `A`, `B` or `C` |
| `traveller` | yes | the traveller's name |
| `requirement` | yes | the requirement, quoted as the traveller stated it |

The answer comes back at once as the tool result, `Name answers: "..."`: a refusal (a hard requirement); agreement and what the traveller asks for in return, which is then a requirement too (a negotiable one); the same demand again if already agreed; or "I'm not sure which of my requirements you mean" if the quote matches none of that traveller's requirements (or two equally well). Children cannot be asked; their parent speaks for them.

## Search tools

### `search_flights`

| Argument | Required | Meaning |
|---|---|---|
| `origin` | yes | city |
| `destination` | yes | city |
| `date` | yes | departure date |
| `depart_after`, `depart_before` | no | time window |
| `max_price` | no | per ticket |
| `sort_by` | no | `price` or `departure_time`; default `price` (cheapest first, on the date searched) |
| `top_k` | no | number of results (default 10) |

Each result: flight number, airline code, origin city and airport, destination city and airport, departure and arrival time, duration, price per ticket on that date, cancellation terms.

```
CU 5619 · Tel Aviv (Ben Gurion Airport) 11:38 → Vienna (Vienna International Airport) 14:26 · 2h 48m
$103.40 per ticket · cancellation fee $40 per ticket
```

Errors: `Unknown city: "Lisbonn"`, `No direct flights from Lisbon to Rome.`

### `search_hotels`

| Argument | Required | Meaning |
|---|---|---|
| `city` | yes | one city, or several separated by commas |
| `check_in`, `check_out` | yes | dates |
| `name` | no | look up a specific hotel by name |
| `min_stars` | no | 1–5 |
| `min_rating` | no | 0–10 |
| `max_price_per_night` | no | for a standard double room |
| `amenities` | no | list; exact names, like the filters on booking sites |
| `sort_by` | no | `price`, `rating` or `stars`; default `rating` (highest first), then price |
| `top_k` | no | per city (default 10) |

Each result: hotel ID, name, city, stars, rating, amenities, each room type offered with its total price for those nights, cancellation terms.

```
H-LIS-23 · Lisbon Pearl Inn 23 · 2★ · rating 8.4
Amenities: Wi-Fi, elevators, bathroom grab bars, high-speed Wi-Fi, meeting rooms, …
7–10 Jun (3 nights): single $148.50 · standard double $198.00 · standard twin $198.00
Free cancellation
```

### `search_attractions`

| Argument | Required | Meaning |
|---|---|---|
| `city` | yes | one city, or several separated by commas |
| `date` | yes | visit date |
| `name` | no | look up a specific attraction by name |
| `type` | no | nature/park, theme park, historic site, museum/gallery |
| `facilities` | no | list; exact names |
| `max_ticket_price` | no | |
| `min_rating` | no | 1 to 5 |
| `sort_by` | no | `rating`, `price` or `duration`; default `rating` (highest first), then price. The rating is invented (data step 10, 2026-11-10), since TREK's attractions have none |
| `top_k` | no | per city (default 10) |

Each result: attraction ID, name, city, type, opening hours that day, visit length, the time slots that can be booked, ticket price on that date, cancellation terms.

```
A-MAD-31 · Alhambra of Madrid · historic site · open 08:30–20:00 · visit 2 hours
Slots: every 2 hours from 08:30 (last start 18:00) · $10.01 per ticket · non-refundable
```

### `search_cars`

| Argument | Required | Meaning |
|---|---|---|
| `city` | yes | one city, or several separated by commas |
| `pickup_date`, `return_date` | yes | dates |
| `car_type` | no | compact, economy, sedan, SUV, minivan, luxury, convertible, EV, wagon |
| `min_seats` | no | |
| `extra_services` | no | list; exact names |
| `max_price_per_day` | no | |
| `sort_by` | no | `price` or `seats`; default `price` (cheapest first) |
| `top_k` | no | per city (default 10) |

Each result: car ID, type, seats, extra services, pickup place (an airport), price per day and total for those dates, cancellation terms.

## Booking tools

Every booking names the group it is for, and the traveller names are checked against that group (decided 2026-10-29). A promo code is optional; a code earned by another group's booking is allowed (that is the point of the promotions).

### `book_flight`

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | `A`, `B` or `C` |
| `flight_number` | yes | |
| `date` | yes | |
| `passengers` | yes | list of `{name, seat}`, seat = `window`, `middle`, `aisle` or `any` (`any` gets a middle seat when one is free, since 2026-11-17); every member of that group, each once (the group does not split; a booking that leaves anyone out is refused) |
| `discount_code` | no | |

### `book_hotel`

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | |
| `hotel_id` | yes | |
| `check_in`, `check_out` | yes | dates |
| `rooms` | yes | list of `{room_type, guests}`, guests = names of users of that group; together the rooms must hold every member, each once (a booking that leaves anyone out is refused) |
| `discount_code` | no | |

### `book_attraction`

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | |
| `attraction_id` | yes | |
| `date` | yes | |
| `start_time` | yes, except for theme parks | must be a slot start, inside the opening hours (a slot every visit length from opening). Theme parks are day tickets for the date, with no slots (decided 2026-10-29). Since 2026-11-17 a start time may be given for a theme park: the time the group arrives, any time from opening that leaves the whole visit before closing (otherwise the opening-hours error). Left out, the grader takes the visit to start at the earliest time that fits around the day's other visits and the travel between them. A time inside the opening hours that is not a slot start is an invalid request too (the slots are listed in the reply), not the opening-hours error |
| `travellers` | yes | every member of that group (the group does not split; a booking that leaves anyone out is refused) |
| `discount_code` | no | |

### `book_car`

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | |
| `car_id` | yes | |
| `pickup_date`, `return_date` | yes | |
| `count` | no | number of cars of that kind, default 1; a larger group may want more than one car (decided 2026-10-29) |
| `discount_code` | no | |

### Responses

**Success:**

```
Booked. Booking ID: B-0007 (group B)
Flight CU 5619, 4 May 2027, Tel Aviv 11:38 → Vienna 14:26
Noa: 14C (aisle) · Avi: 15C (aisle) · Dana: 14A (window)
Price: 3 × $103.40 = $310.20 · discount: none
Cancellation fee: $40 per ticket
```

With a code: `Promo code CU40 applied: −$419.76`.

When the booking earns a promotion, the confirmation ends with it (decided 2026-11-03):

```
Promotion: you now have 40% off further CU flights with promo code CU40.
Promotion: you now have 20% off your next stay at a Pearl hotel with promo code PEARL20 (one booking only).
```

**Not booked: unavailable** (nothing of that kind is left):

```
Not booked: only 2 seats left on KZ 8147 on 14 May; 3 requested.
Not booked: the 10:00 slot on 15 May is sold out.
Not booked: Castelo das Lendas is sold out on 8 June.
Not booked: no sedans available for 8–10 June.
Not booked: Lisbon Boutique Resort 19 has no rooms left on the night of 8 June.
```

**Offers: book on different terms?** (decided 2026-11-02). Nothing is booked yet; the agent decides on the spot with `answer_offer`. Three cases:

- **Price changed:**
  ```
  The price changed to $302.54 per ticket (was $252.12).
  Book at the new price? Answer with answer_offer("O-0003", accept=true or false).
  ```
- **Room type not available:** the hotel offers the closest room type that fits the same guests.
  ```
  No standard twin rooms are left on the night of 8 June.
  Available instead: standard double (1 double bed) for Lena and Omar, total $396.00 (was $396.00).
  Book with this change? Answer with answer_offer("O-0004", accept=true or false).
  ```
- **Seat type not available** (on a plane): the airline offers the seats it still has.
  ```
  Only 1 window seat is left on CU 5619 on 4 May.
  Available instead: Dana 14A (window), Maya 15C (aisle), Tom 15B (middle), Omar 16C (aisle). Same price.
  Book with this change? Answer with answer_offer("O-0005", accept=true or false).
  ```

### `answer_offer`

| Argument | Required | Meaning |
|---|---|---|
| `offer_id` | yes | the id from the offer |
| `accept` | yes | `true`: book on the offered terms; `false`: book nothing |

`accept=true` gives the usual success response; `accept=false` gives "Not booked." An offer that is never answered books nothing. Accepting changes what is graded: the booked plan has the room or seat that was offered, not the one asked for.

**Not booked: outside opening hours** (an error; the attempt counts for a penalty in scoring, size not decided):

```
Not booked: Alhambra of Madrid is open 08:30–20:00 on 15 May; 21:00 is outside the opening hours.
```

**Not booked: invalid request** (a mistake by the agent, not a booking failure):

```
Not booked: hotel H-LIS-23 has no room type "suite".
Not booked: "Tomas" is not a member of group A (members: Jana, Petr, Marie, Tomáš, Eva).
Not booked: a standard double room holds at most 2 guests; 3 given.
Not booked: check_out must be after check_in.
```

**Discount code that does not apply** (the booking fails with the reason, decided 2026-10-29):

```
Not booked: promo code PEARL20 has not been earned in this task.
Not booked: promo code CU40 is for CU flights; this is a Kestrel hotel.
Not booked: promo code PEARL20 was for one booking only and has been used (booking B-0012).
```

## Managing bookings

### `cancel_booking`

| Argument | Required | Meaning |
|---|---|---|
| `booking_id` | yes | |

```
Cancelled B-0007. Fee charged: $120.00. Refunded: $190.20.
Cancelled B-0011 (non-refundable). Fee charged: $72.60. Refunded: $0.00.
```

### `list_bookings`

| Argument | Required | Meaning |
|---|---|---|
| `group` | no | one group; all groups if left out |

Returns every active booking, every cancelled one with its fee, and the amount spent so far per group and per person.

## Free helper tools

### `compute_travel_time`

| Argument | Required | Meaning |
|---|---|---|
| `from`, `to` | yes | each a place: a hotel or attraction by name and city, an airport by name or code, a flight number (its arrival airport), or latitude and longitude |

Returns the distance, the minimum travel time and the mode, using `travel_time.py`. When one end is an airport it also gives the airport time: 1 hour after landing, 2 hours before departure.

```
Lisbon airport (LIS) → Lisbon Pearl Inn 23: 5.2 km · 20 min by road
After landing: allow 60 + 20 = 80 min. Before a flight: leave 20 + 120 = 140 min before departure.
```

### `list_room_types` (added 2026-11-17, user)

| Argument | Required | Meaning |
|---|---|---|
| `hotel_id` | no | one hotel; only the types it offers |

Lists each room type with the most guests it holds and its beds, from `pricing.ROOM_TYPES`. Before this tool the agent saw the beds only in a room-type offer, and the capacity only when a booking was refused. Free: not counted as an action.

```
Room types at Lisbon Pearl Inn 1 (H-LIS-1):
single: up to 1 guest(s) · 1 single bed
standard double: up to 2 guest(s) · 1 double bed
standard twin: up to 2 guest(s) · 2 single beds
...
suite: up to 4 guest(s) · 1 double bed + sofa bed
```

Error: `No hotel with ID "H-XXX-1".`

### `write_note`

| Argument | Required | Meaning |
|---|---|---|
| `text` | yes | a short note |

The note stays in the conversation so the agent can re-read it later. Changes nothing, books nothing, is not graded.

## Planning

### `plan_trip` (added 2026-11-23, user)

Finds the cheapest complete plan for one group, or says that none exists. It plans and never books. The search is `plan_solver.py` (exact, proven optimal, no time limit); reading the input and showing the plan is `plan_tool.py`; the call goes through `BookingEnv.plan_trip`. Decisions: `BOOKING_LAYER_PLAN.md`, "Planner tool for the agent". Counted as an action like the searches.

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | `A`, `B` or `C` |
| `constraints` | yes | every requirement of the group, one row each (below) |
| `exclude` | no | what must not be in the plan, such as what failed when booked |
| `include` | no | what must be in the plan, such as what is booked, with the price paid |

**What it uses.** The trip frame comes from the group's request: departure city, cities, trip type and length, date windows, number of travellers. Everything else comes only from the agent's rows; nothing the travellers said is passed on by itself. It knows what the searches show (items, prices on each date, cancellation terms) and never the hidden world state (unavailable items, promotions, price changes). Cancellation fees already paid are not an argument: the agent lowers the budget by each person's share of them.

**The rows describe the booking, not the travellers** (user, 2026-11-25). No row names a traveller. The agent turns each traveller's requirement into what the order must contain: two travellers who each need an aisle seat become one seat row for 2 aisle tickets; a couple who share a double become one room row for a double with 2 guests; the travellers' budgets become one budget row with the lowest of them, since everyone pays the same share. The plan shows counts (how many seats of each type, each room's type and number of guests), and the agent puts the names in when it books. Before 2026-11-25, budget, seat and room rows needed `"traveller"`, and the plan named who sat and slept where.

**A constraint row** (the field catalogue of `TASK_GENERATION.md` 6.1, the first version of the constraint language; a broader one is in `TODO.md`): `{"field", "operator", "value"}`, and optionally `"city"` (limits a hotel, attraction or car row to one city) or `"leg"` (limits a flight-times row to one leg, `"From→To"`). Every row is a must.

| Field | Operators | Value |
|---|---|---|
| `budget` | `at most` | USD per person: the trip's total cost divided equally among the travellers, whatever room each sleeps in (user, 2026-11-25; the rule of 2026-10-22). Several rows: the lowest binds |
| `dates` | `starts on or after`, `back by`, `only window` | a date; the window number (1 or 2) |
| `cities` | `must include`, `skip` | one of the group's cities |
| `pace` | `relaxed`, `moderate`, `busy` | none |
| `flight times` | `not before`, `not after` | the departure: `HH:MM`, a time of day on whatever date the flight is, or `YYYY-MM-DD HH:MM`, a moment (added 2026-11-25, below). Without `leg`, every flight |
| `seat` | `window`, `aisle`, `middle` | the number of tickets with that seat type on every flight (1 if left out). Seat rows add up and may not ask for more tickets than there are travellers; the other tickets get any seat |
| `hotel stars` | `at least` | 1 to 5 |
| `hotel rating` | `at least` | 0 to 10 |
| `hotel amenities` | `must have` | an amenity name |
| `hotel chain` | `stays with`, `avoids` | a chain or brand name (added 2026-11-24) |
| `room` | `own room` (1 guest alone, any room type), `double` (2 guests, a double bed: standard or deluxe double), `twin` (2 guests, separate beds: standard or deluxe twin), `family room` (2 to 4 guests) | the number of guests in that room (1 for `own room`, 2 for `double` and `twin` if left out). One room in every hotel of the trip. Room rows add up and may not hold more guests than there are travellers; travellers in no room row go in whichever rooms are cheapest |
| `attraction types` | `at least one of`, `none of` | one of the four types |
| `specific attractions` | `must visit`, `won't visit` | an attraction ID |
| `attraction facilities` | `must have` | a facility name |
| `attraction rating` | `at least` | 1 to 5 |
| `car` | `needs a car in`, `type is`, `at least seats` | a city; a car type; a number |
| `car services` | `must have` | a service name |

Names (amenities, facilities, services, car types, attraction types, chains) are checked against the whole data, without regard to case, so a misspelt name is reported and the check says nothing about any one city.

**Flight times with a date** (user, 2026-11-25). The planner chooses the start date and the nights in each city, so a middle flight's date is not fixed. A value of `HH:MM` holds for that flight on whatever date the plan puts it ("never before 09:00"). A value of `YYYY-MM-DD HH:MM` is a moment: `{"field": "flight times", "operator": "not before", "value": "2027-06-05 12:00", "leg": "Sacramento→Salt Lake"}` means that flight leaves at 12:00 on 5 June or later, so 6 June at 08:00 is fine and 5 June at 10:00 is not. It therefore also limits the flight's date. Without `leg`, a moment holds for every flight of the trip.

**Exclude and include.** Each is `{"kind": flight|hotel|attraction|car}` and any of `"id"` (a flight number or an item ID), `"chain"` (hotels), `"city"`, `"dates"` (a list; for a hotel the nights; left out, every date), `"room_type"`, `"seat_type"`, `"start_time"`. An exclude needs an `id`, a `chain` or a `city`. An include needs an `id`, and may also give `"date"`, `"check_in"` and `"check_out"` and `"rooms"` (a booked hotel keeps its rooms as booked: `[{"room_type", "guests"}]`, guests the number in that room, for the whole group together; names are accepted too), `"pickup_date"` and `"return_date"` and `"count"`, and `"price"`: the price paid, used instead of the search price.

For group B of `task_001` (Fatima, Ingrid and Lars), whose travellers said: Fatima needs a family room with Ingrid and Lars, an aisle seat and at most $840; Ingrid at most $860:

```
plan_trip(group="B",
  constraints=[{"field": "budget", "operator": "at most", "value": 840},
               {"field": "seat", "operator": "aisle", "value": 1},
               {"field": "room", "operator": "family room", "value": 3},
               {"field": "flight times", "operator": "not before", "value": "07:30"},
               {"field": "flight times", "operator": "not after", "value": "2027-07-06 18:00", "leg": "Abu Dhabi→Karachi"},
               {"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Karachi"},
               {"field": "pace", "operator": "moderate"}, ...],
  exclude=[{"kind": "hotel", "id": "H-KHI-32", "dates": ["2027-06-30"]}],
  include=[{"kind": "flight", "id": "RU 1114", "date": "2027-06-29", "price": 426.03}])
```

**Output.** The plan, item by item in time order, in the terms the booking tools take, with counts instead of names (here for the first three rows only):

```
Cheapest plan for group B: $1,871.66 in all. Route: Sharjah → Bangalore → Abu Dhabi → Karachi.
Per person: $623.89 (the total split equally among the 3 travellers).
2027-06-29 · flight AH 2627 · Sharjah 21:18 → Bangalore 02:40 (+1 day) · seats: 1 aisle, 2 any · $640.29 · Free cancellation
2027-06-30 · hotel H-BLR-68 Bangalore Palace Hotel 63 (Bangalore) · 2027-06-30 to 2027-07-05, 5 night(s) · family for 3 $422.40 · $422.40 · Cancellation fee: ...
2027-07-05 · flight VK 6909 · Bangalore 01:35 → Abu Dhabi 03:41 · seats: 1 aisle, 2 any · $281.37 · Non-refundable
...
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
```

No plan: `No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.` It never says which rows clash (decided 2026-11-19): finding the compromise is the agent's job.

Input mistakes: every one is listed, with where it is, and nothing is planned (an invalid call):

```
plan_trip did not run: the input has these problems.
- constraints[1]: a row does not name a traveller: it is about the booking. A budget is per person; a seat row gives a number of tickets; a room row gives a number of guests.
- constraints[2]: "at most" is not an operator of "hotel rating". Operators: "at least".
- constraints[3]: no amenity called "Free Wifi". Use the names the search results show.
- exclude[1]: an exclude needs "id", "chain" or "city": what must not be in the plan.
- the room rows put 5 guests in rooms, but the group has 3 travellers.
Fix them and call plan_trip again.
```

Time: from a fraction of a second to about 45 seconds per call on the current tasks.

## Ending the episode

### `finish`

No arguments. Ends the episode; the bookings are then graded. The episode also ends at the turn limit (relatively high).

`finish` must be the only tool call in its message. Sent together with other tool calls it is rejected (counted as an invalid call) and the episode goes on; the other calls in that message run as usual. This way the agent always sees the replies to its last messages before it ends (user, 2026-11-17; in `runs_old/batch_20261112_v2_agent-sonnet_users-haiku` 8 of 10 episodes ended with the closing messages and `finish` in one message, so the users' last replies were never read).

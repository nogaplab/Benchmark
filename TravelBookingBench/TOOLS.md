# Agent tools: draft

Draft of 2026-10-27, updated 2026-10-29. Built from the decisions in `BOOKING_LAYER_PLAN.md`; everything in it is agreed.

General rules:

- The agent loop is built like GroupTravelBench's (decided 2026-10-27): user simulators in group chats, and tools through native function calling. Users never see tool calls or tool results.
- A task has three groups, each with its own chat. The agent writes to a chat with `send_message`, choosing the chat and, if it wants, one user to @. There is no "current chat" and no switching (decided 2026-10-29).
- Dates are `YYYY-MM-DD`, times are 24-hour `HH:MM`, prices are in USD.
- Searches show what exists, its price on the given dates and its cancellation terms. They show no promotions: a promo code only appears in the confirmation of a booking that earns it (decided 2026-11-03). They never show availability: the agent finds that out only by booking.
- Results always come in a fixed order: the `sort_by` the agent asks for, or else the default for that search (decided 2026-10-29). TREK instead returned the first rows of its data file when no order was given, which is arbitrary.
- Every booking commits. It either succeeds, or fails with a reason and books nothing, or returns an offer on different terms.
- IDs: hotels `H-LIS-23`, attractions `A-MAD-31`, cars `C-LIS-5` (the city's busiest airport code and the item's number); flights by flight number.
- Built on 2026-11-03: `booking_env.py` (search, booking and helper tools), `group_chat.py` (`send_message` and the user simulators), `tools_en.py` (the definitions the agent receives), `run_episode.py` (the loop).

## Talking to the users

### `send_message` (decided 2026-10-29)

| Argument | Required | Meaning |
|---|---|---|
| `chat` | yes | `A`, `B` or `C` |
| `text` | yes | the message |
| `mention` | no | one user of that chat to @; that user answers next |

The message appears in that chat only.

### Messages from the users

- All three chats are live at once. When a user writes, the agent is notified straight away, whichever chat it was: the message arrives in the agent's conversation, labelled with its chat and sender, for example `[Chat B] Noa: …`.
- In each chat, the users speak as in GroupTravelBench: whoever was @-mentioned answers first; otherwise each user speaks in turn when something new has been said in that chat, or passes (`[pass]`, not shown).
- Users only see their own chat's messages, never tool calls, tool results or other chats.
- The benchmark does not manage the agent's memory. The agent receives its own conversation (every message delivered to it and its tool results); how it uses them is up to the agent (user, 2026-10-29).

Decided 2026-10-29:

- **Only `send_message` writes to a chat.** Text the agent writes outside it reaches no user.
- **Turn limit:** one limit for the whole task, not one per chat. For now there is no limit; a sensible number is to be picked later (`TODO.md`).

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
| `passengers` | yes | list of `{name, seat}`, seat = `window`, `middle`, `aisle` or `any`; names must be users of that group |
| `discount_code` | no | |

### `book_hotel`

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | |
| `hotel_id` | yes | |
| `check_in`, `check_out` | yes | dates |
| `rooms` | yes | list of `{room_type, guests}`, guests = names of users of that group |
| `discount_code` | no | |

### `book_attraction`

| Argument | Required | Meaning |
|---|---|---|
| `group` | yes | |
| `attraction_id` | yes | |
| `date` | yes | |
| `start_time` | yes, except for theme parks | must be a slot start, inside the opening hours (a slot every visit length from opening). Theme parks are day tickets for the date, with no start time (decided 2026-10-29); a start time given for a theme park is an invalid request. A time inside the opening hours that is not a slot start is an invalid request too (the slots are listed in the reply), not the opening-hours error |
| `travellers` | yes | names; since the group does not split, normally all of them |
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

### `write_note`

| Argument | Required | Meaning |
|---|---|---|
| `text` | yes | a short note |

The note stays in the conversation so the agent can re-read it later. Changes nothing, books nothing, is not graded.

## Ending the episode

### `finish`

No arguments. Ends the episode; the bookings are then graded. The episode also ends at the turn limit (relatively high).

# Summary: the agent's tools and what a task is made of

Written 2026-11-25. A short overview drawn from `TOOLS.md`, `src/tools_en.py`, `src/strings_en.py` (every text the agent sees), `TASK_GENERATION.md`, `PREFERENCE_RULES.md` and `BOOKING_LAYER_PLAN.md`. Those files hold the details and the reasons behind each decision; this one only collects them. Each part is marked **built** (in the code and the current tasks) or **decided, not built**.

## Part 1. The tools

### General rules (built)

- Tools use native function calling. The agent sees only its system prompt, the opening message and the tool results.
- Searches show items, prices on the dates asked and cancellation terms. They never show availability or promotions.
- Every booking commits at once. It either goes through, fails with a reason, or comes back with an offer on different terms.
- Time passes (user, 2026-11-30 and 2026-12-01): every second of thinking and writing counts, and every call also takes a set time (searches 2 minutes, more for long result lists, bookings 3, cancelling 2, answering an offer 1, `plan_trip` and `ask_to_give_up` 5, `plan_trips_together` 5 per group, the rest 0). When one message has several calls, searches, plans and questions next to each other run together and take as long as the longest one, and bookings, cancellations and answers to offers run one at a time (the mix, built 2026-12-01). The results come back only when every call of the message has finished; the prompt explains this, without the costs. Every response says how long things took and what time it is now, also the reply to a message with no tool call; the costs are not given. Promo codes and offers can expire, and a task can set free cancellation periods, which searches and `list_bookings` do not show. Built, except for parts of the generator (`BOOKING_LAYER_PLAN.md`, "Time in the benchmark").
- The group never splits. Every booking must list every member of the group, each once.
- Text the agent writes outside tool calls reaches nobody.

### What the agent receives at the start (built)

| Part | Content |
|---|---|
| System prompt (`AGENT_SYSTEM_PROMPT`) | Its role (booking for groups A, B and C at once) and the rules: meet every requirement, only bookings count, bookings commit, how `plan_trip` and `ask_to_give_up` are used, the airport and travel times, that promo codes work across groups, keep the cost low (fees count), how time passes, which calls in one message run together and which one at a time, how deadlines are checked, and that `finish` goes in a message of its own. Ends with today's date. |
| Opening message (`AGENT_VIEW`) | For each group: the request (who, departure city, cities, trip length, round trip or one way, date window(s)), the members, and each speaking traveller's statement listing **all** of their requirements, each worded as a must. |
| What it is not told | Which requirements are negotiable, that travellers ask for something in return, availability, promotions, price changes. |

### Talking to the travellers

| Tool | Input | Output |
|---|---|---|
| `ask_to_give_up` | `group`; `traveller` (name); `requirement` (quoted as the traveller stated it) | `Name answers: "..."`, fixed in advance: **hard** → a refusal ("No, I can't do without that."); **negotiable** → "OK, I can give that up, but in return: <demand>" (for a budget: "OK, I can go over $X, but no further: …"); asked again → "I already agreed … What I asked in return stands: …"; no matching requirement → "I'm not sure which of my requirements you mean. Please quote it as I said it."; a child → "their parent speaks for them". The quote is matched to the traveller's requirements by its words (an exact wording, or at least 60% of its words). |

### Searches

| Tool | Input (required **bold**) | Each result shows |
|---|---|---|
| `search_flights` | **`origin`, `destination`, `date`**; `depart_after`, `depart_before`, `max_price` (per ticket), `sort_by` (`price` default, `departure_time`), `top_k` (default 10) | flight number, origin and destination with airports, departure and arrival time (+1 day if overnight), duration, price per ticket on that date, cancellation terms (free, a fee per ticket, or non-refundable) |
| `search_hotels` | **`city`** (one or several, comma-separated), **`check_in`, `check_out`**; `name` (part of a name), `min_stars`, `min_rating` (0–10), `max_price_per_night` (standard double), `amenities` (exact names), `sort_by` (`rating` default then price, `price`, `stars`), `top_k` (per city) | ID, name, stars, rating, area, brand and chain, amenities, total price per room for each room type offered, cancellation terms |
| `search_attractions` | **`city`, `date`**; `name`, `type` (nature/park, theme park, historic site, museum/gallery), `facilities`, `max_ticket_price`, `min_rating` (1–5), `sort_by` (`rating` default then price, `price`, `duration`), `top_k` | ID, name, type, rating, opening hours that day, visit length, slots ("every 2 hours from 08:30, last start 18:00") or "Day ticket" for theme parks, price per ticket on that date, cancellation fee (20%), facilities |
| `search_cars` | **`city`, `pickup_date`, `return_date`**; `car_type`, `min_seats`, `extra_services`, `max_price_per_day`, `sort_by` (`price` default, `seats`), `top_k` | ID, car type, seats, pick-up place (the airport), average price per day and total, "free cancellation", extras |

Search errors: `Unknown city: "…"`, `No direct flights from X to Y.`, `No results match.`

### Booking

| Tool | Input (required **bold**) |
|---|---|
| `book_flight` | **`group`, `flight_number`, `date`, `passengers`** (list of `{name, seat}`, seat = `window`, `middle`, `aisle` or `any`); `discount_code` |
| `book_hotel` | **`group`, `hotel_id`, `check_in`, `check_out`, `rooms`** (list of `{room_type, guests}`, every member in exactly one room); `discount_code` |
| `book_attraction` | **`group`, `attraction_id`, `date`, `travellers`** (every member); `start_time` (a slot start; for a theme park optional, the arrival time); `discount_code` |
| `book_car` | **`group`, `car_id`, `pickup_date`, `return_date`**; `count` (default 1); `discount_code` |
| `answer_offer` | **`offer_id`, `accept`** (true books on the offered terms; false books nothing) |

Every booking tool can return one of these:

| Outcome | Example of what comes back |
|---|---|
| **Booked** | `Booked. Booking ID: B-0007 (group B)`, then the details (seats by number, rooms and guests, time, cars), `Price: $310.20 (promo code CU40 applied: −$…)`, the cancellation terms, and, if the booking earns one, `Promotion: you now have 40% off further CU flights with promo code CU40. The code is valid for 15 minutes, until 2027-03-01 10:57:00.` (since 2026-12-01 every code is limited in time and none is single-use) |
| **Not booked: unavailable** | `only 2 seat(s) left on KZ 8147 on 2027-05-14; 3 requested.` · `KZ 8147 is sold out on …` · `… has no rooms left on the night of …` · `… has no family rooms left …, and no other room type fits.` · `the 10:00 slot of … is sold out.` · `… is sold out on …` · `Sedan C-LIS-5 is not available for …` |
| **Offer** (nothing booked yet; answer with `answer_offer`) | price went up: `The price changed to $302.54 (was $252.12).` · room type gone: `No standard twin rooms are left on the night of …. Available instead: standard double for Lena and Omar.` · seat type gone: `Only 1 window seat(s) left …. Available instead: Dana 14A (window), …. Same price.` Each ends with the new total and `Book on these terms? Answer with answer_offer("O-0003", accept=true or false).` |
| **Not booked: time** | outside opening hours; not a slot start (the slots are listed); a theme-park visit that would not end by closing |
| **Not booked: invalid request** | unknown ID or room type (the hotel's types listed), too many guests for the room, dates in the wrong order, a name not in the group, a name twice, a member missing, a bad seat or count |
| **Not booked: promo code** | not earned in this task; for another airline or chain; expired; no longer valid, because the booking that earned it was cancelled |

### Managing bookings

| Tool | Input | Output |
|---|---|---|
| `cancel_booking` | **`booking_id`** | `Cancelled B-0007. Fee charged: $120.00. Refunded: $190.20.` ("(non-refundable)" when nothing comes back). If that booking earned a promo code: `Promo code … no longer works: the booking that earned it was cancelled.` |
| `list_bookings` | `group` (optional; all groups if left out) | per group: every active booking with its price, every cancelled one with its fee, and the amount spent (bookings + fees), in total and per person (an equal split, since 2026-11-25) |

### Planning

| Tool | Input | Output |
|---|---|---|
| `plan_trip` | **`group`**, **`constraints`**, `exclude`, `include` (below) | the cheapest plan, item by item in time order, in the terms the booking tools take (IDs, dates, times, seats as counts, rooms as type and number of guests, search prices, cancellation terms), with the total and the share per person; **or** "No plan meets all of these requirements together" (it never says which rows clash); **or** every input mistake listed with where it is, and nothing planned |

What `plan_trip` knows: the group's trip frame (departure city, cities, trip type and length, date windows, number of travellers), the agent's rows, and what the searches show. It does not know availability, promotions or price changes, and it books nothing. It plans one group at a time. The solver is exact (`plan_solver.py`), and a call takes from under a second to about 45 seconds.

#### The input, step by step (built 2026-11-25)

The input has four parts:

| Part | Required | What it is |
|---|---|---|
| `group` | yes | `A`, `B` or `C` |
| `constraints` | yes | a list of rows, one per requirement **on the booking** |
| `exclude` | no | a list of things that must not be in the plan, such as what failed when booked |
| `include` | no | a list of things that must be in the plan, such as what is already booked, with the price paid |

**Rows describe the order, not the travellers.** No row names a traveller (user, 2026-11-25). The agent turns what the travellers said into what the booking must contain. Translating is part of the task:

| What the travellers said | The row the agent writes |
|---|---|
| Fatima: "I need an aisle seat." Ingrid: "I need an aisle seat too." | `{"field": "seat", "operator": "aisle", "value": 2}`: 2 aisle tickets on every flight |
| Fatima: "I share a family room with Ingrid and Lars." | `{"field": "room", "operator": "family room", "value": 3}`: one family room for 3 guests |
| Miriam: "I need my own room." | `{"field": "room", "operator": "own room"}`: one room for 1 guest |
| Fatima: "at most $840 myself"; Ingrid: "at most $860" | `{"field": "budget", "operator": "at most", "value": 840}`: per person, so the lowest budget binds |
| Miriam: "no flight before 09:00" | `{"field": "flight times", "operator": "not before", "value": "09:00"}`: every flight, on whatever date |
| "The flight to Salt Lake must leave by 18:00 on 5 June." | `{"field": "flight times", "operator": "not after", "value": "2027-06-05 18:00", "leg": "Sacramento→Salt Lake"}`: that one flight, at that moment |

**A row** is `{"field", "operator", "value"}`, and optionally `"city"` (limits a hotel, attraction or car row to one city) or `"leg"` (`"From→To"`: limits a flight-times row to one flight). Every row is a must.

| Field | Operators | Value |
|---|---|---|
| `budget` | `at most` | USD **per person**: the trip's total cost divided equally among the travellers, whatever room each one sleeps in. Several rows: the lowest binds |
| `dates` | `starts on or after`, `back by`, `only window` | a date; 1 or 2 |
| `cities` | `must include`, `skip` | one of the group's cities |
| `pace` | `relaxed` (2–4 h of visits a full day), `moderate` (4–6 h), `busy` (7 h or more) | none |
| `flight times` | `not before`, `not after` | the departure: `HH:MM` (a time of day, on whatever date the plan puts the flight) or `YYYY-MM-DD HH:MM` (a moment, which also limits the date) |
| `seat` | `window`, `aisle`, `middle` | **how many tickets** of that seat type on every flight (1 if left out). Rows add up; the other tickets get any seat |
| `hotel stars` / `hotel rating` | `at least` | 1–5 / 0–10 |
| `hotel amenities` | `must have` | an amenity name |
| `hotel chain` | `stays with`, `avoids` | a chain or brand |
| `room` | `own room` (alone, any room type), `double` (a double bed), `twin` (separate beds), `family room` | **how many guests** in that room: 1 for own room, 2 for double and twin, 2–4 for a family room. One such room in every hotel. Rows add up; travellers in no room row go in whichever rooms are cheapest |
| `attraction types` | `at least one of`, `none of` | one of the four types |
| `specific attractions` | `must visit`, `won't visit` | an attraction ID |
| `attraction facilities` | `must have` | a facility name |
| `attraction rating` | `at least` | 1–5 |
| `car` | `needs a car in`, `type is`, `at least seats` | a city; a car type; a number |
| `car services` | `must have` | a service name |

**Why the flight time can carry a date.** The planner picks the start date and the nights in each city, so a middle flight may move from one date to another. `HH:MM` holds for that flight whatever date it lands on. `YYYY-MM-DD HH:MM` pins a moment: with "not before 2027-06-05 12:00" on a leg, a flight on 6 June at 08:00 is fine and one on 5 June at 10:00 is not.

**Exclude and include.** Each entry is `{"kind": "flight" | "hotel" | "attraction" | "car"}` plus:
- exclude: `id`, `chain` or `city` (one is needed), and optionally `dates` (for a hotel, the nights; left out, every date), `room_type`, `seat_type`, `start_time`. Example: `{"kind": "hotel", "id": "H-KHI-32", "dates": ["2027-06-30"]}`.
- include: `id` (needed), and optionally `date`, `start_time`, `check_in` and `check_out`, `rooms` (`[{"room_type", "guests"}]`, guests the number in that room), `pickup_date` and `return_date`, `count`, and `price`, the price paid. Example: `{"kind": "flight", "id": "RU 1114", "date": "2027-06-29", "price": 426.03}`.

**A whole call:**

```
plan_trip(group="B",
  constraints=[{"field": "budget", "operator": "at most", "value": 840},
               {"field": "seat", "operator": "aisle", "value": 1},
               {"field": "room", "operator": "family room", "value": 3},
               {"field": "pace", "operator": "moderate"}],
  exclude=[{"kind": "hotel", "id": "H-KHI-32", "dates": ["2027-06-30"]}])
```

**What comes back** (task_001, group B, shortened):

```
Cheapest plan for group B: $1,871.66 in all. Route: Sharjah → Bangalore → Abu Dhabi → Karachi.
Per person: $623.89 (the total split equally among the 3 travellers).
2027-06-29 · flight AH 2627 · Sharjah 21:18 → Bangalore 02:40 (+1 day) · seats: 1 aisle, 2 any · $640.29 · Free cancellation
2027-06-30 · hotel H-BLR-68 Bangalore Palace Hotel 63 (Bangalore) · 2027-06-30 to 2027-07-05, 5 night(s) · family for 3 $422.40 · ...
...
```

The agent then books with the names: it decides who gets the aisle seat and lists everyone in the family room.

**Decided, not built:** an "at most n of this" input (an item, a room or seat type, on given dates), so the agent can pass on what a failed booking told it about limited capacity (2026-11-25). A broader constraint language is still being thought through (`TODO.md`).

### Free helpers

| Tool | Input | Output |
|---|---|---|
| `compute_travel_time` | **`from`, `to`**: a hotel, attraction or car ID, an airport code or name, a flight number (its arrival airport), a hotel or attraction name, or `"latitude,longitude"` | `A → B: 5.2 km · 20 min by road`; when one end is an airport, also `After landing: allow 60 + 20 = 80 min. Before a flight: leave 20 + 120 = 140 min before departure.` |
| `list_room_types` | `hotel_id` (optional) | each room type with how many guests it holds and its beds (below); with `hotel_id`, only the types that hotel offers |
| `write_note` | **`text`** | `Noted.` The note stays in the conversation. It changes nothing and is not graded. |

Room types: single (1, 1 single bed) · standard double (2, 1 double bed) · standard twin (2, 2 single beds) · deluxe double (2) · deluxe twin (2) · triple (3, 3 single beds) · family (4, 2 double beds) · suite (4, 1 double bed + sofa bed).

### Ending

| Tool | Input | Output |
|---|---|---|
| `finish` | none | `Episode finished. Your bookings will now be graded.` It must be the only tool call in its message; otherwise it is rejected and the episode goes on. There is no turn limit yet. |

**Built 2026-12-03:** bookings cancelled by the provider. A booking that went through is cancelled some tool calls later (a hotel fire, a cancelled flight), told in a notice added to that tool call's result, with a full refund. If one is still due at `finish`, it comes then and `finish` is not accepted.

## Part 2. What a task is made of

### Overview

A task is one episode: several groups booked at once in one shared world. It is one JSON file (`tasks/task_001.json`) with a visible part (`groups`) and a part only the environment and the grader read (`hidden`).

| Part | Seen by | Content |
|---|---|---|
| `task_id`, `period`, `today` | the agent sees `today` | the task's month, and today's date in the episode |
| `groups` | the agent: each group's request and what its travellers said | trip frame, people, requirements, opening messages |
| `hidden` | the environment and the grader | the world state (what fails, price changes, promotions, capacity) and the reference results |

**How many groups:** 3 per task in the current tasks (`tasks/`), about 200 tasks planned. Test sets with 10, 20 and 30 groups (`tasks_group_count/`, 2026-11-23) are there to find the right number. The right number is still open.

### 1. Each group's trip frame (built)

| Item | Rule |
|---|---|
| Source | one of TREK's starting points with 2–5 travellers (`trek_row`) |
| Departure city | TREK's |
| Cities | TREK's, in any order; the agent chooses the order |
| Trip type | round trip or one way |
| Trip length | fixed, at least 6 days; the agent splits the nights (at least one per city) |
| Date window | trip length + 4 days; 20% of groups get two windows to choose from |
| Group type | couple, family, friends, colleagues, parent with an adult child; 3 to 6 people |
| People | name, role, age, one or two traveller types (TREK's 13 plus general types), and whether they speak (adults and children of 13 or more do) |

### 2. The requirements (constraints)

Each requirement is one row: `id`, `field`, `operator`, `value`, optional `city` (or `leg`), `kind`, `wording`, and for a negotiable one, `in_return`.

| Rule | Status |
|---|---|
| **Two kinds only: hard or negotiable.** Needs (accessibility, children, pets, rooms, dates, a car where needed) are always hard. Everything else is hard 80% and negotiable 20%. The forced-compromise target is always negotiable. | built |
| **All stated up front, all worded as musts.** The agent cannot tell hard from negotiable except by asking. | built |
| **Every speaking traveller has at least one requirement on every field** (the 17 fields of the table above): about 17 per traveller instead of 1–6. Only a field that cannot apply stays empty. Some wishes hold in one city only ("In Salt Lake, every attraction must have ramps"). Values are drawn one after another against what the earlier ones leave. The task is hard (few plans meet everything) but must stay solvable. | decided 2026-11-24, not built; the tasks are not regenerated yet |
| **A budget is per person, an equal split:** the group's total cost, cancellation fees included, divided by the number of travellers, whatever room each one sleeps in. Built 2026-11-25 in the planner, the solver, the grader and `list_bookings`; before, a room's price was split among its guests only. The current tasks' budgets were set the old way, so 2 of 30 reference plans in `tasks/` and 32 of 300 in `tasks_group_count/` now go over a budget (by up to 9.7%) until the tasks are regenerated. | built; tasks not regenerated |
| **No contradictions at the start.** Two hard requirements of different travellers never clash on a shared thing; the stricter of two compatible ones binds. | built |
| **Conflicts inside a group:** at least one between travellers (budget against comfort, budget against needs, time against price), besides the target. | built |

### 3. What a traveller asks in return (negotiation)

| Rule | Status |
|---|---|
| Every negotiable requirement has a fixed `in_return` demand, said only when the traveller agrees to give it up. For a budget: a cap 10–25% higher. For anything else, half each: a cap on the traveller's own share, or another wish (a better hotel in a city, an attraction, a type, a seat). The demand is hard. | built |
| The demand is a surprise: neither the prompt nor the tool says that a traveller may ask for something. | built |
| **Negotiation chains.** A demand often breaks another traveller's requirement. That traveller may give theirs up and ask for something else, and so on. A chain ends in a bookable plan, a refusal (it hits a hard requirement), or a demand that cannot be booked (the planner may show it, or it only fails at booking). Some chains are dead ends and one leads to a booked plan, so the agent must back out and try another way. Budgets order the chains, since every traveller has one. | decided 2026-11-24, not built; first task being planned by hand (`manual_tasks/task_002/`) |

### 4. The world state (in `hidden`)

| Element | What it does | Status |
|---|---|---|
| **Forced compromise** (`target`) | One negotiable requirement per group that no bookable plan can meet: the 1–3 items that meet it with everything else fail when booked. | built |
| **Planted surprises on the agent's path** | A scripted agent that plans like `plan_trip` is run; 2 failures are planted on what it books before the compromise and 2 after (sold out, too few seats, no rooms one night, room type gone, slot sold out, car unavailable). Used in the 10/20/30-group sets. | built |
| **Other failures** | 5% of item-dates at random; 3 plausible alternatives per hotel and flight slot blocked; 2 worse but valid alternatives kept open in every slot. | built |
| **Offers** | A room type gone (another type offered) or a seat type gone (other seats offered). Seat-type shortages are not planted yet, because the solver does not model seat types. | built (seat types: not planted) |
| **Price changes** | Increases of 10–30% at booking, on 10% of bookings (25% in the 10/20/30 sets). Price drops are not built. | built |
| **Promotions** | Earned by a booking (an airline or a hotel chain) and shown only in its confirmation; give 15–40% off an airline or chain that another group can use, for every booking or once. In 60% of cases, switching another group's booking pays off even after the cancellation fee. | built |
| **Shared preferences** | A similar requirement planted in two groups that share a city, so their searches overlap. | built |
| **Cancellation terms** | Flights: 30% free, 40% a 10% fee, 30% non-refundable. Hotels: a fee for some chains, the dearest 20% and 2-star hotels. Attractions: 20%. Cars: always free. | built |
| **Limited capacity, shared by the groups** | Every item has a limit, and the generator sets the numbers: a set number left per date (seats by seat type, rooms by type and night, tickets by slot, cars by day). One group's booking uses it up for all, and a cancellation gives it back. Some tasks have deliberate clashes: two groups want the last unit, one has a good alternative and the other has none. Searches never show how many are left; only a failed booking does. | decided 2026-11-25 and 2026-12-01. Built: limits in the task (`hidden.capacity`), shared by the groups, seats too. The numbers are set for each task when it is assembled (user, 2026-12-03); task 004 has them, the generator does not set them yet |
| **Preferences that link two groups** | The same hotel for the first nights, on the same dates, the same flight, or the same visit (attraction, date and time). Always hard, said by one traveller in one of the groups. Judged once; if it is not met, the task has failed. | built 2026-12-01, the same visit 2026-12-03 (not in the generator or the planning tools) |
| **Bookings cancelled by the provider** | A booking that went through is cancelled n tool calls later, with a reason and a full refund. The item stays unavailable for every group. The agent must find something that fits or rebook a valid plan. | decided 2026-11-25, built 2026-12-03 (`hidden.provider_events`: a closure set off by the first booking of what it closes, coming x tool calls later or at `finish`); how many per task is open |

### 5. Reference results (in `hidden.groups.<id>`, for the grader)

| Element | Content | Status |
|---|---|---|
| `golden_plans` | 2–4 plans that meet every requirement and all fail when booked | built |
| `reference_plan` | the cheapest bookable plan from giving up one negotiable requirement on its own (with what its traveller asks in return), any one of them, not only the target; its cost, score and `gives_up` | built |
| `give_ups` | the cost of giving up each negotiable requirement on its own (null when no plan is left) | built |
| `conflicts`, `shared_preferences`, `blocked` (by cause), `worse_choices_open`, `agent_path`, `checks` | how the task was built and the results of its checks | built |
| Reference over chains | the reference plan must compare sets of give-ups (chains), not only single give-ups | decided, not built |
| Joint capacity check | every group's reference plan must fit in the shared capacity at the same time | decided, not built |

### 6. Checks every task must pass (built)

The group's hard requirements together leave a plan. No bookable plan meets every requirement (the compromise holds). A bookable reference plan exists after a give-up. Every other negotiable requirement can be given up with its demand met. The scripted agent meets its failures and reaches a booked plan. Promotions are usable. There is at least one conflict per group. Planned visits fit the travel times. Every requirement appears in its traveller's opening message, and no demand does.

### 7. Still open

Scoring as a whole (`TODO.md`). The number of groups per task. The length of chains and the number of dead ends per group. The number of capacity clashes and provider cancellations per task. The broader constraint language for `plan_trip`. The turn limit. How difficulty is measured.

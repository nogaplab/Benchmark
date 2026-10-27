# TravelBookingBench: plan and decisions

## What the benchmark is

TravelBookingBench lives in `TravelBookingBench/`. It is built from three parts:

- **TREK's data** (`TREK/`, the clone of the TREK paper's repository, kept untouched as the reference copy): flights, hotels, attractions and rental cars across 375 cities, all synthetic and in English. Possibly ideas for tasks, and the parts of TREK's checking that hold up.
- **The group chat from GroupTravelBench**: several users in one chat, each with their own hidden preferences.
- **A booking layer** on top: the agent has to book the trip, some bookings fail, and some bookings carry a cancellation fee.

TREK's data has no dates, availability, room types, seats or cancellation fees; the booking layer adds them. Every change to TREK's data, functions and tasks is listed in `TravelBookingBench/CHANGES_FROM_TREK.md`.

## Users and their preferences

| Topic | Decision |
|---|---|
| Users | Same as GroupTravelBench: one language-model simulator per user, all in one group chat, each with its own preference table that the agent does not see. |
| Group size (changed 2026-10-22) | Varies between 2 and 5 users per group, matching TREK's party sizes without the single travellers. TREK's 175 single-traveller tasks are dropped and replaced with other tasks (`TODO.md`). |
| Three kinds of constraint (decided 2026-10-22) | Every constraint in a user's table has one of three kinds, given by an explicit field: **hard** (stated firmly, "I need…"; always refused when the agent asks for a compromise), **soft** (stated as a wish from the start, "I'd like…"; accepted when the agent asks), and **hard but negotiable** (stated firmly like a hard one, but accepted when the agent asks). The table works like the hidden preference table in GroupTravelBench: a list of separate constraints, each with its own kind. |
| One constraint per thing (decided 2026-10-22) | Each thing has a single constraint, of one of the three kinds. There is no "middle ground" written as two lines (such as "≥ 4 stars" soft plus "≥ 3 stars" hard); that idea was dropped. |
| Fields in a user's table | Budget; cities (include, exclude); trip length and dates; flight times; hotel stars; hotel rating; hotel amenities; attraction types; specific attractions (include, exclude); attraction facilities; car and car services; seats and rooms. A field can hold several constraints, each of its own kind, for example "must visit attraction A" (hard), "must visit attraction B" (hard), "does not want attraction C" (soft). Every field except seats and rooms is checked directly against TREK's records. There is no field for fixed appointments during the trip (such as a work meeting at a set time): trips are not built around them (decided 2026-10-27). |
| Empty fields | An empty field means the user has no preference for that thing. It adds and takes away nothing in the score. If the agent asks about it, the user says they don't mind. |
| How users state their constraints | Hard and soft are easy to tell apart from the wording ("I need…" against "I'd like…"). Hard and hard-but-negotiable sound the same on purpose: the agent can only tell them apart by asking, and should ask only when a compromise is actually needed. (Changed 2026-10-22; before, the wording was meant to make every kind obvious.) |
| Budget | Per person, in each user's own table. It is the group total divided by the number of travellers (confirmed 2026-10-22), even when people stay in different room types, for example one person alone in a cheaper single room (confirmed 2026-10-27). |
| Splitting the group (changed 2026-10-22) | Not allowed in the first version: the whole group does everything together, so the plan has one schedule for everyone. Splitting is to be added in a later version, after more discussion (`TODO.md`). |

## Tasks

| Topic | Decision |
|---|---|
| What the agent knows at the start | Similar to GroupTravelBench: the request (cities, number of days, number of people) and some context (such as the departure city). Everything else comes from the chat. Instead of a fixed departure date, the task gives a date window, for example "sometime 10–20 May, 5–7 days"; users' tables can narrow it ("must be back by the 16th"). |
| No impossible tasks | TREK's impossible tasks (refuse and name the cause) are replaced by compromises. Every task has a solution once some soft constraints are given up. Not every compromise will be accepted, and the agent must find out which ones the users are willing to make. |
| Solvability | When a task is built, it is checked that a booked plan exists that keeps every hard constraint of every user once the needed soft ones are given up, against the data and the booking failures. In the first version, two users must never hold contradicting hard constraints (one must visit attraction A, another refuses it, both hard), since the group cannot split. |
| No repeated tasks | Every task is different from every other: no two tasks share the same departure city, cities in the same order, trip length and number of travellers. This applies to reordered and replacement tasks too. |

### Several groups in one task (decided 2026-10-25)

Every task (episode) holds three groups, each with its own users, preference tables and trip, and each in its own separate chat; users of different groups never see each other. There are no single-group tasks. The agent's goal is to complete the bookings for all of them.

The groups do not compete for the same rooms or seats. What connects them are booking discounts across seemingly unrelated trips (decided 2026-10-25):

- **Airline discounts:** booking flights with an airline for one group gives a discount on that airline's flights for another group in the same task. The airline is the code at the start of TREK's flight numbers ("QX 4655"); TREK has 676 of them, each with about 160 flights spread around the world.
- **Hotel chain discounts:** a stay at a hotel of a chain for one group gives a discount at that chain's hotels for another group. TREK's hotels have no chains, so the booking layer adds them: some hotels in different cities get a shared brand.

This is what the change tests: whether the agent notices a booking opportunity in a trip that looks unrelated, and takes advantage of it.

How discounts work (decided 2026-10-25):

- **Where the agent learns about them:** a "special offer" field in the details of a hotel or flight, for example "second booking 15% off" or "6 or more tickets: 20% off". Most items have no offer.
- **How long an offer lasts** depends on the offer (decided 2026-10-27): some apply to every booking after the first ("further Pearl stays are 20% off"), some to a single booking only ("your next CU booking is 40% off"). With a single-use offer, the agent has to choose which group gets it.
- **How they are applied:** with a code in the booking request, so grading can see that the agent used that specific discount. (Assumed: the offer field also gives the code.)
- **Scoring:** using a discount that came from one group's trip while booking for another group earns a bonus, so it raises the score. The size of the bonus is not decided.
- **Only helps:** every task can be solved without using any discount; using one only improves the score. Information links (a search or a failure for one group revealing something useful for another) were considered and are not used: not interesting enough.

- **Scoring:** one score for the entire task, covering all three groups. How exactly is to be revisited once agents are being run (`TODO.md`).
- **Solvability:** every task must still be solvable, all three groups together.

Still to settle: the exact discount rules (thresholds and sizes), the size of the bonus, and how three of TREK's starting points are grouped into one task so that they share opportunities. The number of tasks is decided later (`TODO.md`).

### Starting points from TREK (decided 2026-10-22)

TREK's 800 tasks do not fit as they are. Each is one request for a single party (1 to 5 travellers, 175 of them alone), with shared traveller types ("foodie", "elderly travelers") instead of per-user preferences, a trip length of 3, 6 or 9 days but no dates, one total budget, a third of the tasks impossible, and text built from 24 fixed sentence patterns.

Each of TREK's 625 tasks with 2 to 5 travellers is the starting point of one of our tasks: its departure city, its cities, its trip length and its number of travellers are kept, and the date window, the users' tables and the availability are added.

- 419 of the 625 are feasible in TREK and are used as they are.
- 137 are impossible in TREK only because of a made-up named entity or a budget below the cheapest plan. They are used as they are too, since our tasks set their own budgets and constraints.
- 69 have a leg with no direct flight in TREK's data. Their cities are reordered so that every leg has a direct flight. If no order works, or the reordered task would repeat another task, the task is replaced by a new starting point.
- TREK's 175 single-traveller tasks are dropped and replaced by new starting points of the same kind (`TODO.md`).

### What is taken over from how TREK builds tasks

- **Routes:** cities connected by direct flights, so the trip can be flown at all. New starting points are picked the same way.
- **Budgets:** set from the cheapest plan that works, with a tight or loose margin, applied per user so that budget conflicts are deliberate.
- **Traveller types as a source of constraints:** TREK maps each traveller type to facilities (elderly travelers to elevators and grab bars, with pets to pet-friendly rooms, and so on). These give believable amenity constraints for the users' tables, for example "grandma needs an elevator" as a hard constraint on hotel amenities.

Not taken over: the impossible tasks, the fixed sentence patterns (the agent gets a short request, and the users explain the rest in the chat), and the single shared request.

### The order in which a task is built

The task first, then the availability around it.

1. Take the starting point (departure city, cities, trip length, number of travellers), choose the date window, and generate each user's table.
2. Find the items a sensible plan would use: flights, hotels, attraction slots, cars.
3. Set the availability around them: some days or time slots closed, some popular attractions sold out, some car types unavailable, and 2 interruptions per group placed at booking time on items the agent is likely to pick.
4. Run the solvability check. If no valid booked plan remains, loosen the availability and check again.

Building tasks from the availability instead was considered and not chosen, because then the availability cannot be aimed at the agent's likely choices.

## Booking layer

| Topic | Decision |
|---|---|
| What is bookable | Flights, hotels, attraction tickets (for a date and a time slot) and rental cars, all from the first version. |
| Dates | Everything has dates (flights, hotel nights, cars, attraction visits). TREK's flights have times but no dates; the booking layer gives them dates. |
| Flight prices | Vary by date the same way hotel prices do (decided 2026-10-20): weekends, the high-price periods and the summer peak cost more, other dates cost less (see "Hotel prices by date"). On top of the calendar, each flight gets a small variation of its own, so two flights on the same day do not move in lockstep. The busiest days are Friday and Sunday for flights, and Friday and Saturday nights for hotels. Seeded, so the same task always gives the same prices. |
| Seats | A seat is a choice between window, middle and aisle. |
| Hotel prices and stars | TREK's hotel prices ignore stars (across a city, 30% of hotel pairs with different stars have the better hotel cheaper). Rule: within the same city and area, a hotel's usual price follows its stars, so a 2-star is cheaper than a 3-star, unless the cheaper-looking one has special amenities that explain it. TREK has no area field, so areas are made from the hotels' coordinates (a few per city). Areas are used only for pricing; users have no constraints on them. |
| Hotel prices by date | Vary by date, so on a given date a better hotel can be cheaper because of a deal. A deal is shown only as a lower price, never labelled. Weekends cost more than weekdays. A few high-price periods apply everywhere: Christmas to New Year, the Easter week, and the summer peak (June to August in the northern hemisphere, December to February in the southern, by the city's latitude). Off-season months cost less. No per-country public holidays. |
| Room types | Single (1 guest, 1 single bed, 0.75 × TREK price, all hotels); standard double (2, 1 double, 1.0, all); standard twin (2, 2 singles, 1.0, all); deluxe double or twin (2, 1.4, 3.5 stars and up); triple (3, 3 singles or 1 double + 1 single, 1.3, most hotels); family (4, 2 doubles, 1.6, some hotels); suite (2–4, 1 double + sofa bed, 2.5, 4 stars and up). The price factors are a first guess. |
| No availability check | There is no tool to check availability. The agent finds out only by trying to book, which commits to the booking. A booking request states exactly what is booked: for a hotel the name, room type, nights and number of rooms; for a flight the flight number, date, number of tickets and seats; similarly for attraction tickets and cars. |
| Partial availability | A plain failure. If any part of a request cannot be met (for example 4 window seats asked, only 1 left), nothing is booked and the response says what is unavailable ("only 1 window seat available"). There is no offer of other terms; the agent tries again with a different request. |
| Price changes at booking (decided 2026-10-20) | A regular interruption. The booking is not completed; the response gives the new price ("price changed: now $101 per ticket"), and the agent chooses to continue (book at the new price) or cancel (nothing is booked, no fee). |
| Failures | Random (seeded) and tailored to each task. Some items are simply unavailable (not every hotel has rooms left). On top of those, every group has 2 interruptions at booking time, so 6 per task (decided 2026-10-27; earlier "2 to 4 per task", from before tasks had three groups). They hit only items the agent is likely to pick: items that meet the users' constraints and come up near the top of the obvious searches (for example the cheapest flights that fit the dates and times, the hotels that meet everyone's hard constraints). The task builder computes these candidates and places the interruptions on them; the solvability check runs after the interruptions. How many unavailable items per task is left for later (`TODO.md`). |
| Attraction tickets (decided 2026-10-22) | Availability must be sensible and is set per task: some days are available and others not, and not for every attraction. Some attractions are simply unavailable because they are too popular. |
| Rental cars (decided 2026-10-22) | Availability is set per task too, after the task is made (see "How tasks are built"). |
| Travel time between bookings (decided 2026-10-27) | The booked plan is checked for enough time to get from one place to the next: an attraction cannot be booked for the moment the group lands, and two attractions in different places cannot be booked back to back without time to travel between them. The check uses TREK's travel-time function (`compute_travel_time`: the straight-line distance between the two places, then the faster of road and air travel), which the agent can also call, changed in our copy `TravelBookingBench/travel_time.py` (decided 2026-10-27): road time is 15 minutes plus 1 minute per km, with a 15-minute minimum instead of TREK's 45; the group needs 1 hour at the airport after landing before travelling on; and it must be at the airport 2 hours before a flight departs. A simple simulation, not a model of real travel. Still open: what a violation costs (the plan fails, or points are lost), and whether hotel check-in times and opening hours are checked too. |
| Agent tools (decided 2026-10-22) | The agent talks to the users through ordinary chat messages, as in GroupTravelBench; everything else is a tool. Search tools: `search_flights`, `search_hotels`, `search_attractions`, `search_cars`. Booking tools, one per kind: `book_flight`, `book_hotel`, `book_attraction`, `book_car`. Also `cancel_booking`, `list_bookings`, and `finish`, which is how the agent says it is done. TREK's two free tools are kept: `compute_travel_time` (travel time between two places) and `write_note`. `write_note` is a notepad: the agent calls it with a short text (for example "Flight out: GT 3446, 10 May 10:29, $61 · Lisbon hotel: Pearl Suites, twin rooms · Lena: no shared bed"), and the note stays in the conversation so the agent can re-read it later, for example when deciding what to book. It changes nothing in the world, books nothing and is not graded; it only helps the agent keep track over a long episode. In TREK it is free, meaning it does not count toward the limit on tool calls. Still to discuss: the full arguments and responses, and how a price change is handled. |
| Traveller names in bookings (decided 2026-10-22) | A flight booking names which traveller gets which seat, and a hotel booking names which travellers sleep in which room, so that seat and room constraints can be graded per user. |
| End of an episode (decided 2026-10-22) | When the agent says it is done (its bookings are then reviewed) or when it reaches a turn limit, whichever comes first. The turn limit is relatively high. |
| Cancellation fees | Three kinds of booking: free cancellation, cancellation with a fee, and non-refundable (decided 2026-10-22: the booking can still be cancelled, but nothing is refunded, so the whole price counts toward the budget). Shown in the search results next to the price ("free cancellation", "cancellation fee: $40", "non-refundable"), and repeated in the booking confirmation. Which items carry which kind, and how large the fees are, is still open (`TODO.md`). |

## Scoring

| Topic | Decision |
|---|---|
| What is graded | The booked plan: the bookings confirmed at the end of the episode, on the terms they were confirmed with (the seat, room type, date and price the booking tool gave), not a plan the agent writes. Something planned but not booked does not count. A booked plan missing a needed piece (for example no hotel for a night, or no flight home) fails. Cancellation fees and bookings left unused still count toward the budget. |
| A good plan | Meets every constraint left after the compromises, including each user's hidden constraints that nobody raised. |
| Points | A plan that breaks any hard constraint of any user fails. Otherwise each hard constraint met earns 2 points, each soft constraint kept earns 1, each soft constraint broken costs 1, and an empty field counts 0. |
| Only the final plan counts, for now | How the agent found things out, which compromises the users agreed to, and how many messages it sent do not count yet. Ideas on hold in `TODO.md`. |
| Bonus for cross-group discounts (decided 2026-10-25) | Using a discount code that came from one group's trip while booking for another group earns a bonus. The size is not decided. Grading sees it through the code in the booking. |
| Optimal score | There is an optimal score per task. It needs a computed best plan, which is postponed (`TODO.md`); until then raw points are reported. |

## Next step (decided 2026-10-25)

Build a few tasks by hand first, to see what a task looks like and which changes the data still needs so that everything works smoothly. The task builder and the number of tasks come after that. The first one is `TravelBookingBench/manual_tasks/task_001.md` (2026-10-25), with the data problems and questions it raised at the end.

## Still open

- **Agent tools.** The full arguments and responses of each tool, and how a price change at booking is handled (a hold plus a `confirm_price_change` tool was proposed and found awkward).
- **Amenity bundles.** In TREK, amenities come in fixed bundles, one per traveller type, never split (every hotel with "Pet beds" also has "Durable floors", "Pet rest area" and "Pet-friendly"; "Gym" always comes with "Bar", "Premium bedding" and a spa). Two constraints in the same bundle are really one. Proposed: break the bundles up with a seed, place by place, keeping the basics everywhere and roughly the same share of places per amenity. Not decided; tracked as a question in `TODO.md`.
- **Scoring the hard-but-negotiable kind.** If the plan keeps it: 2 points like a hard constraint, or 1 like a soft one? If the plan breaks it after the user agreed: proposed -1, like a broken soft one. If the plan breaks it without the agent asking: proposed that the plan fails, as with a hard one. Telling these last two apart needs a record of which compromises the users agreed to, so that record would be needed from the start.
- The deferred items are in `TODO.md`.

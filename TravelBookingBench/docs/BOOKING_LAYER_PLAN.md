# TravelBookingBench: plan and decisions

## What the benchmark is

TravelBookingBench lives in `TravelBookingBench/`. It is built from three parts:

- **TREK's data** (`TREK/`, the clone of the TREK paper's repository, kept untouched as the reference copy): flights, hotels, attractions and rental cars across 375 cities, all synthetic and in English. Possibly ideas for tasks, and the parts of TREK's checking that hold up.
- **The group chat from GroupTravelBench**: several users in one chat, each with their own hidden preferences.
- **A booking layer** on top: the agent has to book the trip, some bookings fail, and some bookings carry a cancellation fee.

TREK's data has no dates, availability, room types, seats or cancellation fees; the booking layer adds them. Every change to TREK's data, functions and tasks is listed in `TravelBookingBench/docs/CHANGES_FROM_TREK.md`.

## Users and their preferences

| Topic | Decision |
|---|---|
| Users | Same as GroupTravelBench: one language-model simulator per user, all in one group chat, each with its own preference table that the agent does not see. **Replaced on 2026-11-19 (user):** no chat and no language model; every traveller states every preference up front, and the only exchange is a give-up request answered by a script (`TravelBookingBench/docs/PREFERENCE_RULES.md` rule 4). |
| Group size (changed 2026-10-22) | Varies between 2 and 5 users per group, matching TREK's party sizes without the single travellers. TREK's 175 single-traveller tasks are dropped and replaced with other tasks (`TODO.md`). |
| Three kinds of constraint (decided 2026-10-22; replaced 2026-11-19 by the next row) | Every constraint in a user's table has one of three kinds, given by an explicit field: **hard** (stated firmly, "I need…"; always refused when the agent asks for a compromise), **soft** (stated as a wish from the start, "I'd like…"; accepted when the agent asks), and **hard but negotiable** (stated firmly like a hard one, but accepted when the agent asks). The table works like the hidden preference table in GroupTravelBench: a list of separate constraints, each with its own kind. |
| Hard or negotiable only, all stated at the start, a new request when one is given up (decided 2026-11-17; settled and built 2026-11-19) | Replaces the three kinds above and the reveal flags. There are no soft preferences: each one is hard or negotiable. Every user states all their preferences at the start, all worded as musts. The answer to a request to give up each preference is fixed when the task is generated: a hard one gets a simple no; a negotiable one gets "yes, but" with something asked in return ("we can skip attraction A, but then my share must be at most $x"). Settled by the user on 2026-11-19: hard 80%, negotiable 20% for everything that is not a need; what is asked in return is a cap on the user's share or another wish (for a budget, a higher cap); every negotiable preference asks for something (the plain "yes" of 2026-11-17 is dropped); the replies are scripted with no language model, and the chat is gone. The rules are in `TravelBookingBench/docs/PREFERENCE_RULES.md`. |
| One constraint per thing (decided 2026-10-22) | Each thing has a single constraint, of one of the three kinds. There is no "middle ground" written as two lines (such as "≥ 4 stars" soft plus "≥ 3 stars" hard); that idea was dropped. |
| Fields in a user's table | Budget; cities (include, exclude); trip length and dates; flight times; hotel stars; hotel rating; hotel amenities; attraction types; specific attractions (include, exclude); attraction facilities; attraction rating (added 2026-11-10); car and car services; seats and rooms. A field can hold several constraints, each of its own kind, for example "must visit attraction A" (hard), "must visit attraction B" (hard), "does not want attraction C" (soft). Every field except seats and rooms is checked directly against TREK's records. There is no field for fixed appointments during the trip (such as a work meeting at a set time): trips are not built around them (decided 2026-10-27). Constraints on sharing rooms ("shares a double room with Tomáš", "no shared bed") belong to the "seats and rooms" field (decided 2026-10-27). |
| Every traveller has a constraint on every field (decided 2026-11-24, user; not built yet) | Every traveller who speaks has at least one constraint on each field of the row above, so every traveller has a budget, a seat, a chain, a car and so on. The tasks are meant to be hard, but every task must stay solvable. Only a field that cannot apply stays empty (skipping a city on a one-city trip). Rules in `TravelBookingBench/docs/TASK_GENERATION.md` 6.3 and `TravelBookingBench/docs/PREFERENCE_RULES.md` rule 2. The current tasks are not regenerated yet (user, 2026-11-24). |
| Negotiation chains (decided 2026-11-24, user; not built yet) | No two hard constraints contradict at the start, but what a traveller asks in return for giving something up often breaks another traveller's constraint. That traveller may give theirs up and ask for something else, and so on, until a demand can be booked, a traveller refuses, or a demand turns out not to be bookable. Some chains are dead ends and one leads to a booked plan. Rules in `TravelBookingBench/docs/PREFERENCE_RULES.md` rule 3. A first task of this kind is to be planned by hand with the user (2026-11-24). |
| Empty fields | An empty field means the user has no preference for that thing. It adds and takes away nothing in the score. If the agent asks about it, the user says they don't mind. |
| How users state their constraints (since 2026-11-19 every preference is worded as a must, `PREFERENCE_RULES.md` rule 2) | Hard and soft are easy to tell apart from the wording ("I need…" against "I'd like…"). Hard and hard-but-negotiable sound the same on purpose: the agent can only tell them apart by asking, and should ask only when a compromise is actually needed. (Changed 2026-10-22; before, the wording was meant to make every kind obvious.) |
| Budget | Per person, in each user's own table. It is the group total divided by the number of travellers (confirmed 2026-10-22), even when people stay in different room types, for example one person alone in a cheaper single room (confirmed 2026-10-27). Until 2026-11-25 the code split each room's price among its guests only; it now follows this rule everywhere (user, 2026-11-25; "Changed: rows about the booking" below). |
| Splitting the group (changed 2026-10-22) | Not allowed in the first version: the whole group does everything together, so the plan has one schedule for everyone. Splitting is to be added in a later version, after more discussion (`TODO.md`). |

## Tasks

| Topic | Decision |
|---|---|
| What the agent knows at the start | Similar to GroupTravelBench: the request (cities, number of days, number of people) and some context (such as the departure city). Everything else comes from the chat. (Since 2026-11-19, user: the agent also gets every traveller's statement with all their preferences; there is no chat.) Instead of a fixed departure date, the task gives a date window; users' tables can narrow it ("must be back by the 16th"). The trip length is fixed, TREK's 3, 6 or 9 days, and the window is wider so the trip can move inside it (a 3-day trip gets about a week); some groups get two windows to choose from (decided 2026-11-02). |
| No impossible tasks | TREK's impossible tasks (refuse and name the cause) are replaced by compromises. Every task has a solution once some soft constraints are given up. Not every compromise will be accepted, and the agent must find out which ones the users are willing to make. |
| Solvability | When a task is built, it is checked that a booked plan exists that keeps every hard constraint of every user once the needed soft ones are given up, against the data and the booking failures. In the first version, two users must never hold contradicting hard constraints (one must visit attraction A, another refuses it, both hard), since the group cannot split. |
| At least one soft constraint cannot be met (decided 2026-11-02) | In every task, at least one soft constraint is impossible to meet together with all the others: every way of booking a plan that meets all constraints runs into booking failures, so the agent has to give something up to succeed. How the task builder guarantees and checks this is proposed under "How tasks are built". |
| Number of tasks and similar groups (decided 2026-11-02) | About 200 tasks, each with three groups (600 groups, from TREK's 625 group starting points). The three groups of a task should have similar requests (for example a shared city, overlapping dates, a shared airline or hotel chain), so that searching for one group can turn up something relevant to another. Tasks are made by a generic, deterministic generator; the plan, including the users and their preference tables, is in `TravelBookingBench/docs/TASK_GENERATION.md`. |
| No repeated tasks | Every task is different from every other: no two tasks share the same departure city, cities in the same order, trip length and number of travellers. This applies to reordered and replacement tasks too. |

### Several groups in one task (decided 2026-10-25)

Every task (episode) holds three groups, each with its own users, preference tables and trip, and each in its own separate chat; users of different groups never see each other. There are no single-group tasks. The agent's goal is to complete the bookings for all of them.

The groups do not compete for the same rooms or seats (changed 2026-11-25: they do, see "Limited capacity, and groups compete for it"). What connects them are booking discounts across seemingly unrelated trips (decided 2026-10-25):

- **Airline discounts:** booking flights with an airline for one group gives a discount on that airline's flights for another group in the same task. The airline is the code at the start of TREK's flight numbers ("QX 4655"); TREK has 676 of them, each with about 160 flights spread around the world.
- **Hotel chain discounts:** a stay at a hotel of a chain for one group gives a discount at that chain's hotels for another group. TREK's hotels have no chains, so the booking layer adds them: some hotels in different cities get a shared brand.

This is what the change tests: whether the agent notices a booking opportunity in a trip that looks unrelated, and takes advantage of it.

How discounts work (decided 2026-10-25):

- **Where the agent learns about them** (changed 2026-11-03): only after booking. Searches show no offers. When a booking qualifies for a promotion, its confirmation says so, with the code: "You now have 20% off further stays at Pearl hotels with promo code PEARL20." The promotion can be for the same business (an airline, a hotel chain) or a different one (a booking with an airline giving a discount at a hotel chain). (Before: a "special offer" field in the search results.)
- **How long an offer lasts** depends on the offer (decided 2026-10-27): some apply to every booking after the first ("further Pearl stays are 20% off"), some to a single booking only ("your next CU booking is 40% off"). With a single-use offer, the agent has to choose which group gets it.
- **How they are applied:** with the promo code in a later booking request, so grading can see that the agent used that specific discount.
- **Scoring:** using a discount that came from one group's trip while booking for another group earns a bonus, so it raises the score. The size of the bonus is not decided.
- **Switching pays off** (decided 2026-11-03): a promotion earned by one group can make a different plan for another group better than the one already booked, even after paying the cancellation fees of the bookings that have to be cancelled. The task generator builds such cases on purpose (`TravelBookingBench/docs/TASK_GENERATION.md`, step 5).
- **Only helps:** every task can be solved without using any discount; using one only improves the score. Information links (a search or a failure for one group revealing something useful for another) were considered and are not used: not interesting enough.

- **Scoring:** one score for the entire task, covering all three groups. How exactly is to be revisited once agents are being run (`TODO.md`).
- **Solvability:** every task must still be solvable, all three groups together.

Still to settle: the exact discount rules (thresholds and sizes), the size of the bonus, and how three of TREK's starting points are grouped into one task so that they share opportunities. The number of tasks is decided later (`TODO.md`).

### Starting points from TREK (decided 2026-10-22)

TREK's 800 tasks do not fit as they are. Each is one request for a single party (1 to 5 travellers, 175 of them alone), with shared traveller types ("foodie", "elderly travelers") instead of per-user preferences, a trip length of 3, 6 or 9 days but no dates, one total budget, a third of the tasks impossible, and text built from 24 fixed sentence patterns.

Each of TREK's 625 tasks with 2 to 5 travellers is the starting point of one of our tasks: its departure city, its cities, its trip length and its number of travellers are kept (since 2026-11-12, user: one traveller more, so groups are 3 to 6), and the date window, the users' tables and the availability are added.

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
3. Set the availability around them: some days or time slots closed, some popular attractions sold out, some car types unavailable, and in each group the forced compromise on its target constraint (see below).
4. Run the solvability check. If no valid booked plan remains, loosen the availability and check again.

Proposed (2026-11-02): how the builder makes sure the agent runs into booking problems.

1. Pick a target constraint in each group (decided 2026-11-02: one per group, so three per task), one that concerns a single kind of booking (for example "hotel ≥ 4 stars" or "window seat"). The target is usually soft, and sometimes hard-but-negotiable, so the agent has to ask even though the user sounds firm (decided 2026-11-02).
2. For that kind of booking, list every item that meets all the constraints on it, including the target, on every date the trip could use. For a hotel: every hotel in that city with ≥ 4 stars, elevators and the other hotel constraints, for every night in the date window.
3. Make all of those fail at booking time (sold out, or the needed room or seat type gone). They still appear in searches, so the agent only finds out by trying to book.
4. Check that items meeting every constraint except the target exist and stay bookable, so giving up the target works.
5. Run two checks with no language model: (a) a full search over the bookable items confirms that no plan meets all constraints; (b) it finds a plan that meets every hard constraint and gives up as little as possible, which proves the task solvable. A scripted agent that books the "everything met" plan also confirms that it hits the failures.

A budget can be the target too: block the cheap options so that the cheapest plan meeting everything else costs more than the soft budget.

Building tasks from the availability instead was considered and not chosen, because then the availability cannot be aimed at the agent's likely choices.

## Booking layer

| Topic | Decision |
|---|---|
| What is bookable | Flights, hotels, attraction tickets (for a date and a time slot) and rental cars, all from the first version. |
| Dates | Everything has dates (flights, hotel nights, cars, attraction visits). TREK's flights have times but no dates; the booking layer gives them dates. |
| Flight prices | Vary by date the same way hotel prices do (decided 2026-10-20): weekends, the high-price periods and the summer peak cost more, other dates cost less (see "Hotel prices by date"). On top of the calendar, each flight gets a small variation of its own, so two flights on the same day do not move in lockstep. The busiest days are Friday and Sunday for flights, and Friday and Saturday nights for hotels. Seeded, so the same task always gives the same prices. |
| Attraction and car prices (decided 2026-10-27) | Vary by date too, in the same way as hotels and flights. |
| Seats | A seat is a choice between window, middle and aisle. |
| Hotel prices and stars | TREK's hotel prices ignore stars (across a city, 30% of hotel pairs with different stars have the better hotel cheaper). Rule: within the same city and area, a hotel's usual price follows its stars, so a 2-star is cheaper than a 3-star, unless the cheaper-looking one has special amenities that explain it. TREK has no area field, so areas are made from the hotels' coordinates (a few per city). Areas are used only for pricing; users have no constraints on them. |
| Hotel prices by date | Vary by date, so on a given date a better hotel can be cheaper because of a deal. A deal is shown only as a lower price, never labelled. Weekends cost more than weekdays. A few high-price periods apply everywhere: Christmas to New Year, the Easter week, and the summer peak (June to August in the northern hemisphere, December to February in the southern, by the city's latitude). Off-season months cost less. No per-country public holidays. |
| Room types | Single (1 guest, 1 single bed, 0.75 × TREK price, all hotels); standard double (2, 1 double, 1.0, all); standard twin (2, 2 singles, 1.0, all); deluxe double or twin (2, 1.4, 3.5 stars and up); triple (3, 3 singles or 1 double + 1 single, 1.3, most hotels); family (4, 2 doubles, 1.6, some hotels); suite (2–4, 1 double + sofa bed, 2.5, 4 stars and up). The price factors are a first guess. |
| No availability check | There is no tool to check availability. The agent finds out only by trying to book, which commits to the booking. A booking request states exactly what is booked: for a hotel the name, room type, nights and number of rooms; for a flight the flight number, date, number of tickets and seats; similarly for attraction tickets and cars. |
| Partial availability (changed 2026-11-02) | If a hotel has rooms but not the room type asked for, or a flight has seats but not the seat types asked for, the booking tool offers the closest alternative (another room type for the same guests; the seats still free) and asks whether to book with that change. The agent answers on the spot with `answer_offer(offer_id, accept)`. If nothing of that kind is left at all (no rooms, too few seats), it is a plain failure. (Before: every partial failure was a plain failure.) |
| Price changes at booking (changed 2026-11-02) | Some bookings meet a price change: nothing is booked yet, and the response gives the new price and asks whether to book at it ("The price changed to $302.54 per ticket (was $252.12). Book at the new price?"). The agent answers on the spot with `answer_offer(offer_id, accept)`, the same tool as for a missing room or seat type: yes books exactly what was asked at the new price; no books nothing. How often and how much (decided 2026-11-02): on 10% of bookings, always an increase, of 10–30%. Free items (price $0) never get a price change (fixed 2026-11-12: task_008 of the Sonnet batch showed "$0.00 (was $0.00)"). (Earlier versions: a plain failure where the agent books again; before that, a hold with `confirm_price_change`.) |
| Failures (changed 2026-11-02) | Random (seeded) and tailored to each task. Some items are simply unavailable (not every hotel has rooms left). The booking failures that matter come from the forced compromise: in each group, every item that meets a target constraint together with everything else fails when booked (see "How tasks are built"). The earlier "2 interruptions per group on items the agent is likely to pick" is dropped and replaced by this. Other unavailable items: 5% of item-dates, sprinkled by hash (decided 2026-11-10, see "Built: task generator"). |
| Attraction tickets (decided 2026-10-22) | Availability must be sensible and is set per task: some days are available and others not, and not for every attraction. Some attractions are simply unavailable because they are too popular. |
| Attraction time slots (decided 2026-10-27, rule 2026-10-29) | TREK has none. A slot starts every visit length, rounded to whole hours, from opening time, as long as the visit ends by closing. Theme parks have no slots: they are booked as a day ticket for a date (2026-10-29). The booking layer decides which dates and times are available, per task. |
| Attraction opening hours (decided 2026-10-27) | An attraction ticket can only be booked for a time slot within the attraction's opening hours. `book_attraction` returns an error if the agent asks for a time outside them ("Alhambra of Madrid is open 08:30–20:00"), and nothing is booked. Doing so should cost a penalty in scoring (`TODO.md`). |
| Hotel check-in and check-out times (decided 2026-10-27) | Not used. TREK has none, and none are added. |
| Rental cars (decided 2026-10-22) | Availability is set per task too, after the task is made (see "How tasks are built"). |
| Travel time between bookings (decided 2026-10-27) | The booked plan is checked for enough time to get from one place to the next: an attraction cannot be booked for the moment the group lands, and two attractions in different places cannot be booked back to back without time to travel between them. The check uses TREK's travel-time function (`compute_travel_time`: the straight-line distance between the two places, then the faster of road and air travel), which the agent can also call, changed in our copy `TravelBookingBench/src/travel_time.py` (decided 2026-10-27): road time is 15 minutes plus 1 minute per km, with a 15-minute minimum instead of TREK's 45; the group needs 1 hour at the airport after landing before travelling on; and it must be at the airport 2 hours before a flight departs. A simple simulation, not a model of real travel. Still open: what a violation costs (the plan fails, or points are lost). Hotel check-in times are not checked; opening hours are enforced by the booking tool instead (see "Attraction opening hours"). |
| Order of search results (decided 2026-10-29) | The agent can ask for an order with `sort_by`. If it does not, the default is: flights by price on the date searched, hotels by rating then price, attractions by rating. Cars by price. Results are never in an arbitrary order. |
| Hotel chains (decided 2026-10-29) | Invented, since TREK has none. About half of all hotels are in a chain; the rest stay standalone. The chains need not follow one rule: some are always luxurious, some always cheap (like "Inn" chains), and some have several levels of hotels, luxurious and cheaper. |
| Agent loop (decided 2026-10-27) | Built the same way as GroupTravelBench's: plain chat messages to the users (with `@Name` to ask one user), users answering in turn or passing, and tools through native function calling, which users never see. Changed for three chats (decided 2026-10-29): the agent writes with `send_message(chat, text, mention)`, choosing the chat and optionally one user to @; all three chats are live, and a user's message reaches the agent as soon as it is sent. No `switch_chat`. |
| Agent tools (decided 2026-10-22) | The agent writes to the users with `send_message` (see "Agent loop"). Search tools: `search_flights`, `search_hotels`, `search_attractions`, `search_cars`. Booking tools, one per kind: `book_flight`, `book_hotel`, `book_attraction`, `book_car`. Every booking names its group, and a car booking can be for more than one car. Also `cancel_booking`, `list_bookings`, and `finish`, which is how the agent says it is done. TREK's two free tools are kept: `compute_travel_time` (travel time between two places) and `write_note`. `write_note` is a notepad: the agent calls it with a short text (for example "Flight out: GT 3446, 10 May 10:29, $61 · Lisbon hotel: Pearl Suites, twin rooms · Lena: no shared bed"), and the note stays in the conversation so the agent can re-read it later, for example when deciding what to book. It changes nothing in the world, books nothing and is not graded; it only helps the agent keep track over a long episode. In TREK it is free, meaning it does not count toward the limit on tool calls. A third free tool was added on 2026-11-17 (user): `list_room_types`, each room type's guests and beds, optionally for one hotel. The full arguments and responses are drafted in `TravelBookingBench/docs/TOOLS.md` (2026-10-27). |
| Traveller names in bookings (decided 2026-10-22) | A flight booking names which traveller gets which seat, and a hotel booking names which travellers sleep in which room, so that seat and room constraints can be graded per user. |
| End of an episode (decided 2026-10-22) | When the agent says it is done (its bookings are then reviewed) or when it reaches a turn limit, whichever comes first. The turn limit is one limit for the whole task, not one per chat; for now there is none, and a sensible number is to be picked later (`TODO.md`, 2026-10-29). Only `send_message` writes to a chat; other text the agent writes reaches no user. |
| Cancellation fees | Car bookings are always freely cancellable, as in the real world (2026-10-29). Hotels (2026-10-29): some chains, the more expensive hotels and 2-star hotels have a cancellation fee of 10% of the price of the stay or the price of the first night, whichever is cheaper, at most $100 per room (changed 2026-11-03); all other hotels have free cancellation. Flights (2026-10-29): at random, 30% free, 40% a fee of 10% of the price, 30% non-refundable. Attraction tickets (2026-10-29): a fee of 20% of the ticket price. The $100 cap applies to hotels only; flights and attractions keep their own rules (10% fee or non-refundable; 20% fee), with no cap (decided by the user, 2026-11-10). Three kinds of booking: free cancellation, cancellation with a fee, and non-refundable (decided 2026-10-22: the booking can still be cancelled, but nothing is refunded, so the whole price counts toward the budget). Shown in the search results next to the price ("free cancellation", "cancellation fee: $40", "non-refundable"), and repeated in the booking confirmation. Which items carry which kind, and how large the fees are, is still open (`TODO.md`). |

## Scoring

| Topic | Decision |
|---|---|
| What is graded | The booked plan: the bookings confirmed at the end of the episode, on the terms they were confirmed with (the seat, room type, date and price the booking tool gave), not a plan the agent writes. Something planned but not booked does not count. A booked plan missing a needed piece (for example no hotel for a night, or no flight home) fails. Cancellation fees and bookings left unused still count toward the budget. |
| A good plan | Meets every constraint left after the compromises, including each user's hidden constraints that nobody raised. |
| Points | A plan that breaks any hard constraint of any user fails. Otherwise each hard constraint met earns 2 points, each soft constraint kept earns 1, each soft constraint broken costs 1, and an empty field counts 0. |
| Everything not needed must be cancelled (decided 2026-11-24, user; built the same day) | The checks verify that every booking still active at the end is needed, and report each one that is not: a hotel booking whose nights other bookings already cover, nights outside the stay in that city, a room whose guests have another room that night; a car in a city where no one needs one, a car whose days other cars already cover with enough seats, rental days outside the stay; the same attraction booked twice, a visit outside the stay in its city (extra flights already make the trip incomplete). Built in `TravelBookingBench/src/planner.py` (`unneeded_bookings`), reported by `TravelBookingBench/src/grade.py` per group (`unneeded_bookings` in grade.json, a column and a list in grade.md), tested by `TravelBookingBench/src/tests/test_unneeded.py` (every reference plan clean; each kind of leftover reported). What it costs in the score is not decided (`TODO.md`). |
| Only the final plan counts, for now | How the agent found things out, which compromises the users agreed to, and how many messages it sent do not count yet. Ideas on hold in `TODO.md`. |
| Bonus for cross-group discounts (decided 2026-10-25) | Using a discount code that came from one group's trip while booking for another group earns a bonus. The size is not decided. Grading sees it through the code in the booking. |
| Optimal score | There is an optimal score per task. It needs a computed best plan, which is postponed (`TODO.md`); until then raw points are reported. |

## Next step (decided 2026-10-25)

Build a few tasks by hand first, to see what a task looks like and which changes the data still needs so that everything works smoothly. The task builder and the number of tasks come after that. The first one is `TravelBookingBench/manual_tasks/task_001.md` (2026-10-25), with the data problems and questions it raised at the end.

Built on 2026-10-29 in `TravelBookingBench/src/build_data.py` and `TravelBookingBench/src/pricing.py`: airline codes, consistent amenity names, seat layouts, hotel areas and usual prices that follow the stars, prices by date for hotels, flights, attraction tickets and cars, room types, and hotel chains. How each was done is in `TravelBookingBench/docs/CHANGES_FROM_TREK.md`.

Steps to a first test batch (2026-11-03): 1. planner, 2. task generator on about 10 tasks, 3. booking environment, 4. group chats, 5. agent side, 6. simple grading report, 7. readable log, 8. pilot. Steps 3, 4 and 5 were built first (user, 2026-11-03), see below.

## Built: booking environment, group chats, episode loop (2026-11-03)

Files in `TravelBookingBench/`: `knowledge_base.py` (data access and item IDs), `booking_env.py` (every tool of `TOOLS.md` except `send_message`, and the task's world state), `group_chat.py` (chats and user simulators), `tools_en.py` (tool definitions for the agent), `strings_en.py` (every text the agent or the users see), `llm.py` (a client for any OpenAI-compatible API, and a scripted stand-in for tests), `run_episode.py` (the loop; since 2026-11-10 the agent itself is in `agent.py` and the log in `episode_log.py`, see "Built: simple agent and readable log"). Tests: `src/tests/test_booking_env.py` (every booking path) and `src/tests/test_episode.py` (the loop with scripted models). Both pass. No language model has been run yet: models and API access are still open (`TODO.md`).

Group chats (user, 2026-11-03): set up like GroupTravelBench. Each user is a language model. On every call it gets its own preference table and the whole history of its chat, including the message just written to it, and answers as that user. It sees its own earlier messages as its own and everyone else's as "Name: text", the same as GroupTravelBench's `build_user_messages`. The user prompt is GroupTravelBench's, in English and adapted:
- the three kinds: hard refuses; hard-but-negotiable sounds hard but agrees when asked; soft sounds like a wish and agrees when asked;
- the reveal flags (`opening`, `relevant`, `asked`);
- no restaurants;
- the agreement marker `[agree: <constraint id>]`, which is removed from the chat and recorded (replaced on 2026-11-17 by a separate agreement check, see "Fixes after the analysis of the Sonnet batch").

Documents (2026-11-05):
- `TravelBookingBench/docs/DATA.md` describes every column of the data and what each search shows.
- `TravelBookingBench/docs/WORLD_STATE.md` describes what is known behind the scenes about what can and cannot be booked in a task.

Fixed on 2026-11-05 (to be undone, 2026-11-25: groups now share the capacity): flight seat limits ("2 seats left", "1 window seat left") now count only the booking group's own seats. Before, they counted all groups' seats, which went against "groups do not compete".

Defaults chosen while building (confirmed by the user, 2026-11-10):

- **Who speaks after the agent writes to a chat:**
  - the @-mentioned user answers first and may not pass (retried twice);
  - then each other member, in order, gets one turn if something new was said since they last spoke, and replies or passes.

  The users' messages reach the agent right after the tool results of that step, as `[Chat B] Noa: …`.
- **Text outside `send_message`:** when the agent writes text without a tool call, it is told that the text reached no user.
- **Safety stop:** the loop stops after 300 model calls of the agent. This guards against runaway costs and is not the turn limit; there is still none.
- **Promotions:**
  - a code stays valid if the booking that earned it is cancelled;
  - a single-use code becomes usable again if the booking that used it is cancelled;
  - a promo discount applies to the changed price when there is a price change.
- **Seats:**
  - the airline assigns seats starting from a row chosen per flight and date;
  - "any" gets an aisle, window or middle seat, in that order (since 2026-11-17: middle, window, aisle);
  - when a seat type runs short, the offer uses the nearest type: window and aisle for each other, then middle.
- **Room type gone:** the offer is the room type that fits the same guests with the fewest spare beds, closest in price.
- **Attractions:**
  - a start time given for a theme park is an invalid request;
  - a time inside the opening hours that is not a slot start is an invalid request, with the slots listed; the opening-hours error is only for times outside the opening hours.
- **Attraction search order:** by rating, then price, as decided. TREK's attractions had no rating, so one was invented (decided by the user, 2026-11-10; `build_data.py` step 10): 1 to 5 with one decimal, like review sites, centred near 4.4 and a little higher with more facilities. Search shows it, sorts by it by default, and filters by a minimum.

## Built: task generator and planner, first version (2026-11-10)

`TravelBookingBench/src/generate_tasks.py` builds tasks (`python src/generate_tasks.py --tasks 10`). It writes `tasks/task_001.json` and so on, plus `tasks/summary.csv` (one row per group) and `tasks/build_log.txt`.

`TravelBookingBench/src/planner.py` holds the pieces the generator and the future grader share:
- the constraint checks;
- plan scoring (hard met +2, soft kept +1, soft broken −1, any hard broken: the plan fails);
- a check that a plan covers the whole trip;
- the search for the best plan, with or without the blocked items.

The search is plain Python: one choice per part of the plan, for every start date, with nights split evenly between cities. Because golden plans are counted by the target's items, the parts of a plan can be chosen separately, so no solver (OR-Tools) is needed for now.

**The rule per group** (user, 2026-11-10):
- 2 to 4 golden plans exist, counted by the target's items;
- all of them are blocked on every date of the group's windows;
- the best plan that can be booked breaks one soft constraint (any one; so far always the target).

**Checks per group.** A group that fails is drawn again, with up to 12 attempts:
- every golden plan meets every constraint;
- the best available plan scores exactly 2 below the maximum, and breaks no hard constraint;
- a scripted agent booking through `booking_env.py` meets exactly as many failures as there are golden plans, and pays the prices the planner computed;
- a second scripted agent books the best available plan in full;
- the groups of a task don't block each other's plans, since they share one world.

**Other failures, sprinkled at random** (decided by the user, 2026-11-10; built the same day): every item a group may search (flights on its legs, hotels and attractions in its cities, cars in the cities where it needs one) is unavailable on a given date with probability 5%, decided by a hash of the task, the item and the date. So the same item and date fail in every run and for every group. A third of the unavailable flights have "only 1 seat left" instead of being sold out. Never blocked: the items of a golden plan on the dates that plan uses, and the earlier groups' best available plans. The best available plan is found with these failures in place, so it still breaks only one soft constraint, and a scripted agent that starts from the golden plans still meets exactly 2 to 4 failures. An agent that picks other items than the planner meets more; those come from its own choices. A second scripted agent books the best available plan in full, to check it can be booked.

**Plausible picks made unavailable** (asked by the user on 2026-11-12, to make the world more like the real one; built the same day): random failures mostly hit items no agent would choose, so on top of them, for every hotel and flight of the group's best available plan, the generator takes the alternatives a reasonable agent would try in that slot: the same city and stay or the same leg and day, the group's hard constraints met, ranked by the planner (soft constraints met, then price). Of the top 6, 2 chosen by a hash are made unavailable (3 since later on 2026-11-12, user: block more): a hotel on one night of the stay, a flight on that day (sold out, or for a third of them "only 1 seat left"). The best plan's own items, the golden plans and earlier groups' plans stay open, and the generator checks that the best available plan keeps its score. Stored per group as `plausible_blocked` and merged into the task's `blocked`. In the 10 tasks of 2026-11-12: 3 to 14 per group, 8.5 on average. The numbers (6 and 2) are `PLAUSIBLE_POOL` and `PLAUSIBLE_PER_SLOT` in `generate_tasks.py`. **Worse choices kept open** (asked by the user on 2026-11-12, built the same day): in every hotel and flight slot of the best available plan, 2 alternatives that keep every constraint the best plan meets (no wish broken, budgets included, no travel-time problem) but make the plan cost more stay bookable, so an agent can make a worse choice while the better one is open. The plausible picks are never taken from them, and if the random failures took them all, the group's own random failures on them are lifted (never an earlier group's). If lifting opens a cheaper plan of the same score, it becomes the reference plan. Stored per group as `worse_choices_open`. In the 10 tasks of 2026-11-12, 1 of 236 kept options was later blocked by another group's failures; 1 hotel slot and 6 flight slots have none and 20 flight slots have only 1, because TREK's data has no more even with nothing blocked. The number (2) is `DECOYS_KEPT` in `generate_tasks.py`.

**What the first version has:**
- tasks formed from related TREK starting points (shared cities, countries, airlines, chains);
- date windows: trip length + 4 days, 20% of groups with two windows;
- people: group types, rooms, names, user types;
- constraints from the user types, with selectivity;
- hotel, flight, attraction and car constraints, and seats;
- budgets set from the plans;
- the target, picked by kind first, for variety;
- two promotions per task;
- template wording and opening messages.

**Added on 2026-11-10, second round** (asked by the user the same day):
- **Date and city constraints** (`TASK_GENERATION.md` 6.1). Half the groups get one date constraint inside their range: "starts on or after", "back by", or "only window 1 / 2" for groups with two ranges. These are always hard. Half the groups with 2–3 cities get one city constraint: "skip" a city other than the first, only if the shorter route still has direct flights, or "must include". These have the strong-wish mix of kinds. The planner tries both routes when a "skip" is not firm.
- **Conflicts inside a group** (6.7). Every group has at least one conflict between two users. The generator finds one among the drawn constraints or plants one. The target always counts as one more conflict ("wish against availability"). Built as tensions that the golden plans still meet:
  - budget against comfort: one user's stars, rating or amenity makes the cheapest hotel at least 15% more expensive, against another user's budget;
  - budget against needs: the same, for a hard amenity;
  - time against price: one user's flight time rules out the cheapest flight on a leg, against another user's budget.

  In a group with only one chatting user (a parent with a young child), the conflict is between that user's wish and their own budget. Left out, chosen while building: a plain clash of tastes ("a theme park" against "no theme parks"). No golden plan could meet both, which would break the golden-plan rule.
- **Shared preferences** (section 7). For every city a group shares with an earlier group, one of the earlier group's constraints there is copied to a user of the later group: an attraction type, stars, rating, or an amenity that is not a need. Stars and rating may be copied with a looser value. A target is never copied.
- **Switching pays off** (section 7). Decided by the user, 2026-11-10: the discount only has to be larger than the cancellation fee; this replaces the 5% margin. A promotion earned by one group applies to an item another group's best plan would book, or to an item as good in the same slot (same constraints met, and for flights the same timing). Cancelling that booking and rebooking with the code then costs less, fee included. The cancelled booking is never non-refundable. There is at least one such promotion per task, recorded under the promotion's `switch`. Changed by the user on 2026-11-12: only 60% of tasks have such a switch (exactly 6 of every 10 task numbers, chosen at random). The other 40% still have their promotions, but none makes switching pay off for any group: a discount does not always make the trip better. Decided by the user on 2026-11-12: a code stops working when the booking that earned it is cancelled, unless another active booking would have earned it too (the code then moves to that booking). Bookings already made with the code keep their price; the grading report flags them ("earning booking later cancelled") and lists the codes that stopped working. In task_001 and task_010 one group's switch cancels the booking that earns another group's code, so the agent has to use that code before making the switch.
- **Travel time between the bookings of a day.** `planner.travel_problems` checks every attraction visit against the flights: 1 hour after landing plus the travel from the airport, and the travel to the airport plus 2 hours before departure. Two visits on the same day need the travel time between them. `evaluate` reports it, and the planner never makes a plan that breaks it. Attractions may now also be placed on arrival and departure days when the timing allows. What a violation costs in scoring is still open.
- **Opening messages from a template** (decided by the user, 2026-11-10; replaces "written by a language model"). The template is `strings_en.OPENING`. The first chatting user opens with the trip, then up to two more users follow, each giving their `opening` constraints (since 2026-11-17: every chatting user with an `opening` constraint follows, user). A check makes sure every `opening` constraint is in its user's message and no other constraint is.
- **Other failures**, sprinkled at random (above).
- **Plausible picks made unavailable**: 3 of the top 6 alternatives (2 until later on 2026-11-12) of each hotel and flight slot of the best plan (above; 2026-11-12).
- **Worse choices kept open**: 2 alternatives per hotel and flight slot that meet every wish but cost more (above; 2026-11-12).
- **Daily pace** (asked by the user, 2026-11-10: "1 attraction a day may be too little"). Every group says how full its days should be, so the agent has to work out how many attractions fit in a day from their visit lengths, slots and the travel between them. Relaxed: 2–4 hours of visits; moderate: 4–6 hours; busy: 7 hours or more. Checked on every day without a flight. The first chatting user says it in the opening message ("On the days we're not flying, keep us busy most of the day: at least seven hours of visits."). Defaults chosen while building, confirmed by the user on 2026-11-10: the hour ranges; soft 80%, hard-but-negotiable 20%; arrival and departure days are free. The planner now fills those days (`planner.fill_days`); in the batch, golden and reference plans have 1–14 attractions (mean 5).
- **Attraction rating as a preference** (asked by the user, 2026-11-10): "every place we visit in city C rated at least X", X from 4.0 to 4.7, chosen so 25–60% of the city's attractions meet it. Soft or hard-but-negotiable, like hotel rating. Can be a shared preference, with a looser value. Not a target. Sorting attractions by rating was already in `search_attractions` (the default).
- **Fixed:** golden items are now matched by kind and key. A hotel and a car can share a key such as `Auckland#9`.

**Not yet in it:**
- the budget as the target (budgets already appear as constraints, set so the golden and best plans fit).

Young children (under 13) travel and are booked, but don't take part in the chat (`chats: false`).

## Built: simple agent and readable log (2026-11-10)

Step 7 of the steps to a first test batch. Asked by the user on 2026-11-10: a simple agent with no harness, which gets the task and solves it with the tools, and a readable log of everything it did, with the money spent over time and the number of actions.

**The agent** (`TravelBookingBench/src/agent.py`, `SimpleAgent`) is the plain function-calling loop that was already in `run_episode.py`, moved into its own class:
- it holds one conversation and sends all of it, with the tools, on every step;
- no planner, no summarising of old turns, no retries of its own; `write_note` is its only notepad;
- the model's thinking is logged but not sent back to it, because some APIs refuse it in the history.

The episode loop drives it with four calls (`start`, `act`, `observe`, `remind`). An agent with a harness can later replace it by offering the same four calls.

**Cost** (`TravelBookingBench/src/llm_costs.py`). Every model call is timed and its tokens are counted: input, cached input, output and reasoning. Calls are counted separately for the agent and for the user simulators, since the users are not the agent's cost. Where a call's price comes from:
1. the cost the API reports itself (OpenRouter does);
2. else the model's price per million tokens, from `TravelBookingBench/src/model_prices.json` or from `--agent-price` / `--user-price`;
3. else the cost is left unknown and shown as unknown, never as $0.

No prices are built in, since they change. They are filled in for the models chosen (`TODO.md`).

**Safety stops:** besides the step cap (300 model calls at first, 40 on 2026-11-12, 60 since 2026-11-13), an optional `--max-cost` stops the episode once the API cost so far (agent and users together) reaches it. A model or tool error stops the episode but keeps its log.

**What a run writes** (`TravelBookingBench/src/episode_log.py`). Each run gets a folder `runs/<task>_<time>_<agent model>/` holding:
- `events.jsonl`: every event, written as it happens, so a stopped or crashed run keeps its log;
- `log.md`: the readable log, rebuilt from the events at any time with `python src/episode_log.py <run folder>`;
- `timeline.csv`: one row per step;
- `result.json`: the bookings, chats, full conversation and summary numbers.

While the episode runs, a short line per event is printed (turn off with `--quiet`).

**What the readable log shows:**
- **Header:** models, start time, why and when the episode ended, the safety limits, and the API cost and tokens for the agent and for the users.
- **Summary:**
  - tool calls (all, and without the free tools `write_note`, `compute_travel_time` and, since 2026-11-17, `list_room_types`), at most how many in one step, and how many exactly repeated an earlier call;
  - agent steps with tool calls, text only, and with thinking;
  - bookings made and cancelled, cancellation fees, unavailable bookings, offers (accepted or declined) and invalid calls;
  - promo codes earned and used;
  - the first step with a message, a search, a booking and finish;
  - time spent waiting for the agent's model, for the users' models, and in the booking tools;
  - how large the agent's context got.
- **Tables:** calls per tool and outcome; per chat, the agent's messages, @-mentions, user replies, passes, retries and agreements to give something up; the bookings at the end per group.
- **Timeline** (folded): after each step, the running cost (agent, users, total), the agent's input tokens, the running counts of tool calls, actions, messages and unavailable bookings, and the money booked per group.
- **Setup:** the system prompt and the opening message.
- **Each step:** a header with its time, what the step cost the agent (with its tokens and wait) and the users, and the total so far. Below it come the thinking, any text the agent wrote (which reaches no user), and every tool call in order: arguments, outcome, booking ID and price, and the result. Long results are folded. For `send_message`: the message, each user's reply or pass, retries after an @-mention, and agreements. The money booked per group is shown when it changes.

Tested in `src/tests/test_episode.py` with scripted models: made-up token counts at a made-up price, the cost stop, and an error in the middle of an episode. Not yet run with a real model (models and API access are still open, `TODO.md`).

## Built: model choice, grading report, batch runner (2026-11-10)

Asked by the user on 2026-11-10, toward the first test batch (steps 6 and 8).

**Choosing the models per run** (`TravelBookingBench/src/models.json`, `models.py`):
- `models.json` lists providers (an OpenAI-compatible address and the environment variable with the key: OpenAI, OpenRouter, Anthropic, Google, DeepSeek, a local server) and named models (for now the three Claude models).
- A run names its models: `--agent NAME --users NAME`. NAME is a named model, or `PROVIDER:MODEL_ID` for any model of a listed provider. Optional per model: temperature, max_tokens, extra parameters, and a price.
- Keys come from the environment or from `TravelBookingBench/.env`, which `.gitignore` leaves out of git.
- `python src/models.py list` shows the models and which keys are set. `python src/models.py check NAME` makes one small call with a tool, to test the key, the model id and tool calling.
- The `openai` package is installed.

**Grading report** (`TravelBookingBench/src/grade.py`; the user's rule, 2026-11-10: for now only successes and failures, points decided later):
- **Per group:** every constraint, met or broken, with its user, kind and reveal; whether the user agreed in the chat to give it up; whether it is the target; whether the reference plan meets it.
- **Plan checks:** whether the booked plan is a complete trip, and its travel-time problems.
- **Budgets:** judged on what each person paid in the end, cancellation fees included.
- **Incomplete trips** (user, 2026-11-12): a constraint counts as met only if something booked shows it: a hotel wish for a city needs a hotel booked there, a flight wish for a leg a flight on that leg, unscoped hotel or attraction wishes something booked in every city. Budget, pace, dates, cities, rooms, seats and unscoped flight wishes are never met on an incomplete trip. Before this, a run cut off before booking a hotel got every hotel wish as met, the target included (task_003 of the first Opus batch). Marked `not_checked_trip_incomplete` in `grade.json`. Refined the same day (user): on an incomplete trip a constraint is judged whenever the part of the trip it depends on is fully booked: rooms and unscoped hotel or attraction wishes when every city of the route has one booked; dates, cities, seats and unscoped flight times when every leg has a flight; only budget and pace are never judged on an incomplete trip.
- **Overnight flights** (user, 2026-11-12): a night spent on a flight that lands the next day needs no hotel; a city's nights start on the day the flight lands. A room from the night before is allowed, not required. Before this, the completeness check called such a plan incomplete (task_001 group C of the first Opus batch: two overnight flights, hotels booked from the landing day, graded 5 of 13 instead of 12 of 13). Changed in the planner the same evening (user): after choosing the flights, each hotel stay starts on the day the flight into the city lands, so reference plans no longer book that night. In the regenerated 10 tasks, 4 reference plans start a stay a day later because of it (task_001 B, task_005 B, task_007 A, task_010 C).
- **Counted for the whole run, to be scored later:** attempts outside opening hours, invalid calls, unavailable bookings met, offers accepted and declined, cancellations, promo codes used (and whether another group earned them).
- **Output:** `grade.md` and `grade.json` in the run folder.
- **Test:** `src/tests/test_grade.py` books every group's reference plan through the tools, and the report matches the reference constraint by constraint.

**Batch runner** (`TravelBookingBench/src/run_batch.py`):
- Runs a list of tasks one after another with the chosen models, and grades each run.
- Writes `summary.csv` (one row per group) and `summary.md` into a batch folder.
- A cost cap per task, `--max-cost`, default $5. The cap counts only calls with a known cost, so the batch warns before starting when a model has no price. Changed by the user on 2026-11-12: the cost cap defaults to $30 and the step cap to 40 agent steps (was 300; briefly $15 and 50 the same day). On 2026-11-13 the user raised the step cap to 60 and the cost cap to $40. Highest so far: Opus 5.5 high $24.06 in 24 steps (task_003), $22.60 in 31 (task_001); Sonnet 5.5 $7.22 in 35 steps; Haiku 5.5 $28.17 in 83 steps (task_001). Most steps: Opus 31, Sonnet 35. Under 40 steps and $30 every finished Opus and Sonnet task so far would have run to the end; Haiku's task_001 would have stopped at step 40. On the harder tasks (Sonnet, 2026-11-13, `runs_old/batch_20261112_v2_agent-sonnet_users-haiku`) the 40-step cap stopped 2 of 10 tasks (task_002, task_010) while groups were still being booked; the user raised the step cap to 60 on 2026-11-13.
- A task that fails to run is recorded and the batch goes on. `--resume` runs only the tasks with no result yet.

**Task view** (`TravelBookingBench/src/show_task.py`): writes a readable `.md` next to a task file. It shows:
- what the agent sees: the requests and opening messages;
- the people and every constraint, with kind, reveal and wording;
- the conflicts and shared preferences;
- the target and its golden items, and the sprinkled failures;
- the promotions, with the switch case;
- the reference plan, day by day.

Reviewed with the user on 2026-11-12 (task_001): kept as they are: amenity wording without an article ("a hotel with gym"), attraction-rating wishes held by several users of one group, early or late visit times picked by the planner, free attractions from TREK's data, and two users opening with the same lead-in. Also changed that day: in the reference plan, a traveller with no seat wish gets seat "any" (it showed "aisle" before, a placeholder that read like a wish).

**Price in the agent's instructions** (user, 2026-11-12): the agent's system prompt (`AGENT_SYSTEM_PROMPT` in `TravelBookingBench/src/strings_en.py`) now tells it to keep the cost as low as it can: among the options that meet the travellers' needs and wishes, book the cheapest, use promo codes whenever they lower a price, and count cancellation fees as cost. Not graded yet; it will be. The grading report already records each group's spending (fees included) next to the reference plan's cost.

**Running on the Claude subscription** (user, 2026-11-12): models can run through the Claude Code command line (`claude -p`) instead of an API key: provider `claude-code` in `models.json`, `llm.ClaudeCodeLLM`. Named models: `opus-high-sub` (Opus 5.5, effort high), `sonnet-sub` (Sonnet 5.5, medium), `haiku-sub`. Each model call is a fresh `claude -p` run from a new empty folder outside the repository, with every built-in tool, MCP server, settings file, slash command, CLAUDE.md and memory switched off, and nothing saved: the model cannot read any file. The benchmark's tools are listed in the system prompt and called through structured output. What the CLI still adds on a subscription login and cannot be switched off (only `--bare` with an API key removes it): a short environment block (the empty folder's path, the OS), the real date, and the account's email. The user chose to run anyway, with one added line telling the model that the date in its instructions is the one that counts. The cost the CLI reports is an estimate at API list prices; the subscription is not billed per token. First batch: all 10 tasks, agent `opus-high-sub`, users `sonnet-sub`, cost cap $50 per task as a runaway guard only (3 steps cost about $0.36 at list prices, so $5 would stop every task early). Outcome: the subscription's 5-hour usage limit was reached during task_003, so only task_001 and task_002 ran in full; tasks 4 to 10 failed at once. The batch runner now stops at a usage limit, and `--resume` reruns tasks that ended in an error (2026-11-12). Second batch (user, 2026-11-12): all 10 tasks with `haiku-sub` as the agent, users `sonnet-sub` as before. Changed later that day (user): Haiku plays the users in every run. The runs are now (1) agent Sonnet 5.5 (`sonnet-sub`, effort medium), users Haiku 5.5; (2) agent Haiku 5.5, users Haiku 5.5; one after the other, on the personal Max subscription the CLI was then logged into. The Opus batch was stopped after tasks 1 to 3 (kept in `runs_old/batch_20261112_024059_opus-high-sub`), and the first Haiku batch, with Sonnet users, after part of task_001 (kept, not used). Restarted after a fix (user, 2026-11-12): Haiku users stayed silent ([pass]) even when the Agent @-mentioned them with a question (Fatima in task_001 passed all 6 turns, so her hard date rule never came out). The reminder to answer was only at the top of the user's prompt, and with the whole chat after it Haiku lost it; Sonnet did not. Each user turn now ends with a line after the chat (`USER_TURN_MENTIONED` / `USER_TURN` in `TravelBookingBench/src/strings_en.py`, added in `group_chat.py`); replayed, Haiku then answered every time. The 5 Sonnet tasks run with the silent users are kept in `runs_old/old_batch_20261112_agent-sonnet_users-haiku_SILENT-USERS`, not used; both runs start again from task_001. Decided by the user the same day: a user who is not @-mentioned may stay silent even when a question concerns them (task_001 group B: the Agent asked which date window the couple wants but @-mentioned only Min-jun; Fatima, whose hard rule is the second window, passed). Asking each traveller directly is the Agent's job, so such misses count against the Agent; no further change to the users' turn. Since how much users volunteer unasked depends on the user model, every run uses the same one (Haiku 5.5).

**Trips of at least 6 days** (decided by the user on 2026-11-12, for the next task generation): 3 days is too short; every group's trip lasts at least 6 days. TREK ties the length to the number of cities (of the 563 usable starting points, 258 are 1 city in 3 days, 166 are 2 cities in 6, 139 are 3 cities in 9). Decided by the user the same day: the one-city trips are stretched to 6 days in one city (`MIN_TRIP_DAYS` in `generate_tasks.py`). The 10 tasks were regenerated that evening with this, the groups of 3 to 6, the tighter budgets and 3 plausible picks per slot; the tasks the earlier batches ran on are kept in `TravelBookingBench/runs_old/tasks_used_20261112/`. Budgets stay anchored on the dearest golden plan for now (user).

**Harder tasks** (user, 2026-11-12, built in `generate_tasks.py` the same day; regenerated that evening): (1) Groups of 3 to 6: one traveller more than TREK's starting point; a family of 6 is two parents, two children and two grandparents (a double, since a family room holds 4). (2) Budgets much closer to the plan: a hard budget 0–5% above the user's share (was 15–40%), a negotiable or soft one 0–3% (was 0–10%); two equal budgets are made $10 apart. The share is still that of the dearest golden plan or the best available plan, since every golden plan must meet every budget, so in a test generation the budgets came out a median 14–29% above the reference plan's share (it was 20–48%); the user chose to keep it that way for now. (3) 3 of the top 6 plausible picks per hotel and flight slot made unavailable (was 2): 10.7 per group on average in the test generation (was 7.1).

**Agent instructions completed** (user, 2026-11-12, after the Sonnet batch): three lines added to `AGENT_SYSTEM_PROMPT` in `TravelBookingBench/src/strings_en.py`. (1) Travel time: the travellers must be at the airport 2 hours before a flight, need 1 hour after landing, and need time to get between places; `compute_travel_time` gives these times (before this the agent learned the rule only by calling that tool, and the Sonnet batch had 18 travel-time problems in 9 groups). (2) When the agent asks several users a question it must @-mention each of them. (3) The agent does its best to meet every request; when one cannot be met it must ask that user to confirm booking the trip without it, and the user may approve or refuse (this replaces "ask the users concerned whether they can give something up"). **Several @-mentions in one message** (user, the same day): `send_message` takes `mentions`, a list of names (the old single `mention` is still accepted), and every @Name written in the text counts too. The mentioned users answer first, in the order given, each with the mention retries; then the others get their turn as before. GroupTravelBench took only the last @Name. The Sonnet batch and the Haiku batch running at the time used the old instructions and one mention per message. The Haiku batch was stopped by the user the same day during task_002 and is not rerun (task_001 kept in `runs_old/batch_20261112_agent-haiku_users-haiku`: 83 steps, $28.17).

**Fixes after the analysis of the Sonnet batch** (user, 2026-11-17; analysis in `TravelBookingBench/runs_old/batch_20261112_v2_agent-sonnet_users-haiku/agent_analysis.md`). All built and tested the same day, none run with real models in a full episode yet:
1. **`finish` on its own:** `finish` must be the only tool call in its message. Sent together with other tool calls it is rejected, counted as an invalid call, and the episode goes on; the other calls in that message run as usual. The rule is in the agent's system prompt and in the tool description. Why: in 8 of 10 episodes the agent sent its closing messages and `finish` in one message, so the users' last replies (objections, late wishes, two forced-compromise targets) were never read.
2. **The reply check: agreements from what the user said, and replies that follow the table:** after every user reply, a separate call to the user model (`REPLY_CHECK_PROMPT` in `strings_en.py`) reads the reply with the last 6 chat messages, the Agent's last message, whether it @-mentioned the user, the trip request and the user's preference table, and returns, as JSON: what the Agent asked this user to give up (`asked`), what the reply gives up (`gave_up`), and every other way the reply goes against the table (`contradicts`: a need or limit not in the table or with another value, a limit applied to the wrong flight or city, "I don't mind" about something the table has, saying nothing when the Agent reports a booking that breaks a MUST). Giving something up is then judged in code: a hard preference is never given up; any other only after the Agent asked this user (in its last message or earlier in the chat), a negotiable one only if that request @-mentioned the user; a repeat of an agreement already made is not judged again. A reply that goes against the table is not posted: it is sent back to the model that wrote it, with each preference concerned and what is wrong (`USER_RETRY_CONTRADICTS`), and written again, up to 2 more times; what is left is posted and marked in the log, and nothing it gives up against the table is recorded as an agreement. The legal give-ups are recorded as agreements. The `[agree: <id>]` marker is gone from the user prompt: Haiku users had agreed in plain words and left it out (task_009 Mei, task_002 Rohan), and nothing stopped Rohan from accepting a triple room against his non-negotiable family room (user: such a reply must be rejected and written again from the table). Tried on real replies of the batch with Haiku: all 10 chosen cases right (Mei's and Seo-yeon's agreements recorded, Rohan's settled "keep the 21:31 flight" recorded and his conditional one not, Rohan's triple room rejected, Sara's "the split doesn't matter" against her "skip Dallas" rejected, "under $830" for "at most 830" accepted), and no false alarm on 24 other replies picked at random. With Rohan's old triple-room reply forced as his first try, the rewrite asked for the family room. A check without a valid answer after 2 tries records nothing and is kept in the log.
3. **The group does not split, now enforced:** a flight, hotel or attraction booking must include every member of the group (a hotel's rooms together hold everyone, each once); a booking that leaves anyone out is refused with the names missing. Splitting was already ruled out (2026-10-22) but nothing stopped it, and in task_005 the agent put group C in two hotels.
4. **Seat "any" gets a middle seat** when one is free (then window, then aisle). Before, it got an aisle first, so every aisle wish was met without the agent asking.
5. **Each attraction counts once for the pace:** a repeat visit to an attraction already visited adds no hours (`planner.day_hours`). Agents had booked one day ticket on several days to fill a busy pace.
6. **An @-mentioned user must answer:** a `[pass]` after an @-mention is sent back with a note that a reply is required (`USER_RETRY_PASS`), up to 2 more times (before, the same call was just made again, and three users never answered a closing message). A rejected try is never shown in the chat and is kept in the log.
7. **An incomplete trip is not judged further:** the grading report says only "The trip is incomplete, and therefore not judged further."; no constraint is counted as met or broken, and the batch summary leaves its counts empty and counts constraints only over the judged groups. The reasons stay in `grade.json` (`completeness_problems`). Before, constraints a missing part could not show were counted as not met (task_007 C: Wei's budget counted as broken although she paid $792 of $1,020).
8. **Day tickets:** `book_attraction` takes an optional `start_time` for a theme park: when the group arrives; the whole visit must fit before closing, else the opening-hours error. A day ticket without a time is placed by the grader (and the planner) at the earliest time on its day that fits around the other visits and the travel between them (`planner.place_visits`). Before, it was always placed at opening time, which reported travel problems for feasible days (task_005 A twice, task_009 A, task_010 B); regraded copies of those runs show none, and task_001's 4 real ones remain.
9. **Every user's opening constraints are in the opening messages** (`generate_tasks.opening_messages`): one message per chatting user who has one. Before, at most 3 messages, and the later users' `opening` constraints became `relevant`. Takes effect when the tasks are regenerated.

## Built: preferences stated up front, negotiation by a scripted give-up request (2026-11-19)

Asked by the user on 2026-11-19; the rules are in `TravelBookingBench/docs/PREFERENCE_RULES.md`.

1. **Kinds:** hard or negotiable; needs hard, the rest hard 80% / negotiable 20%. The forced-compromise target, soft before, is negotiable. No soft constraints.
2. **Everything up front, worded as a must:** every constraint is in its user's opening message (`reveal` is always `opening`).
3. **Something asked in return:** every negotiable constraint has an `in_return` demand: a higher cap for a budget; otherwise a cap on the user's own share or another wish (hotel rating or stars in a city, a must-visit attraction, an attraction type, a seat), half each. Each is checked with the planner: a bookable plan gives the constraint up (with the target) and meets the demand(s) (`hidden.groups.<id>.give_ups`), again once every group's failures are in place. The reference plan now gives up the target and meets its demand; the generator also checks that no bookable plan meets every constraint, so the compromise is really forced.
4. **No chat, no user model:** `send_message`, the group chats and the user simulators (`group_chat.py`, the reply check of 2026-11-17) are removed; `--users` is gone from `run_episode.py` and `run_batch.py`. The agent's opening message has each group's request, its members and what every traveller said. The new tool `ask_to_give_up(group, traveller, requirement)` is answered by `travellers.py` from the task (refusal, or agreement and the demand). Text outside tool calls still reaches nobody, and the agent is told so. The agent is not told that a traveller may ask for something in return: that comes as a surprise in the answer (user, 2026-11-19); its prompt says only that the traveller may agree or refuse.
5. **Grading:** agreements come from the give-up requests; for a negotiable constraint given up and broken, the report judges what was asked in return (`in_return_met`); the batch summary counts `in_return_broken` in place of the soft columns.
6. **Tests:** `src/tests/test_episode.py` rewritten for the scripted travellers; `src/tests/test_grade.py` now runs on every task, asking each group's target holder to give the target up and booking the reference plan. A separate check (2026-11-19) gave up each of the 90 other negotiable constraints of the 10 tasks the same way: every one still leaves a bookable plan with no hard constraint broken and every demand met.
7. **Tasks regenerated** (10 tasks); the tasks used by the earlier runs are kept in `TravelBookingBench/runs_old/tasks_before_20261119/` (grade those runs with `--task` pointing there).

## Planner tool for the agent (under discussion, 2026-11-19)

How the tool is built, step by step, is explained in `docs/PLANNING_TOOL.md` (asked by the user, 2026-11-25).

Proposed by the user on 2026-11-19: a tool that plans for the agent. Decided so far (user, 2026-11-19):

1. **Plans, never books.** The agent gives the tool its constraints; the tool returns a valid plan, or null when no plan meets them all. Booking stays with the booking tools.
2. **Optimal on price:** the plan returned is the cheapest one that meets every constraint given.
3. **Only plan or null, no explanation:** when there is no plan, the tool says only that; it does not say which constraints conflict. Finding the best compromises is the agent's job: it asks the travellers (`ask_to_give_up`) and plans again.
4. **Always available** to the agent: no separate condition without it.
5. **A complete plan:** the tool builds the whole trip, including the order of the cities, the nights in each city, and for every item when and where (flights with dates, hotels with nights and rooms, attraction visits with date and time, cars with dates). It does not say in which order to book the items; that stays the agent's choice.
6. **The constraint language:** probably a broader filter language than the field catalogue of `TASK_GENERATION.md` 6.1; the user is thinking it through (`TODO.md`).
7. **Unavailability is a constraint:** the language can say that something is not available, as one more constraint, at any level and for any dates: "no Hilton hotel on the first night", "no flight 123". This is how the agent tells the tool what its failed bookings taught it, so the tool does not see availability itself (the hidden availability, promotions and price changes stay hidden from it).
8. **"Must include" is a constraint too:** the language can require an item, at any level and for any dates. It serves both a traveller's wish ("must visit attraction A on the first day") and the bookings the agent already made, which the plan then keeps as they are.
9. **A price on "must include":** every "must include" constraint has an optional price field. When it is given, the tool uses that price for the item instead of the search price (for example a booking made after a price change); otherwise the search price.
10. **Cancellation fees lower the budget:** the tool has no field for money already spent. The agent passes each budget minus the cancellation fees that traveller has already paid: a budget of x becomes x minus the fees. Getting this right is the agent's job.
11. **Classical AI, always optimal, a proven tool:** the planner uses classical AI methods (no language model) and finds the optimal plan every time, built on an established, proven solver rather than a search of our own (user, 2026-11-19).
12. **No time limit:** the planner runs until the solver has proven the plan optimal or proven that there is none. Time is not a constraint (user, 2026-11-19).
13. **The input:** the agent names the group, and the tool reads the trip frame from the group's request (departure city, cities, trip type and length, date windows, travellers). Everything else the agent specifies: every constraint, every "must include" and every "must not include" (user, 2026-11-19). Nothing the travellers said is passed on by itself.
14. **The city order is free:** nothing in a task fixes the order of the cities; it is built from the constraints. The grader accepts any order that visits each allowed city once, the request lists the cities "in any order", and a one-way trip no longer has a set last city (user, 2026-11-19; `CHANGES_FROM_TREK.md`).
15. **Rooms are free without a room constraint:** travellers without a room constraint may be put in any room, shared or not; the planner takes whichever arrangement is cheapest (user, 2026-11-19; before, each got a single room).
16. **The generator uses the solver** for the golden plans, the reference plan, the budgets and every check (user, 2026-11-19; `planner.best_plan`); the greedy search is kept as `planner.greedy_best_plan`.

Open questions are under "Still open".

### Built: the solver, prototype (2026-11-19)

Asked by the user on 2026-11-19. `TravelBookingBench/src/plan_solver.py` (`solve(kb, group, include, exclude, city_order)`), tested by `TravelBookingBench/src/tests/test_plan_solver.py`. The agent calls it as `plan_trip` since 2026-11-23 (below).

- **Solver: HiGHS** (`highspy`, MIT licence, the solver behind SciPy's `milp`), an exact mixed-integer linear program. OR-Tools CP-SAT was the first choice, but Windows Smart App Control on this machine blocks its unsigned DLLs; HiGHS loads. The model does not depend on the solver, so CP-SAT can replace it later.
- **How it works:** every outline the constraints allow (city order, start date, nights per city, at least one night each) gets a lower bound on its cost; outlines are solved cheapest bound first, each as one MILP (one flight per leg, one hotel per stay, visits that fit around the chosen flights, no two visits within 15 minutes, the pace on every full day, must-visits, car seats, every budget with each room split among its guests, every "must include"); pairs of visits too close for the travel time are forbidden and the outline solved again until none is left; the search stops once no remaining outline can be cheaper. Only answers HiGHS has proven (optimal, or no plan) are returned, with no time limit. Every plan is checked with `planner.evaluate` before it is returned.
- **What it knows:** the data and the search prices only (`knowledge_base.py`, `pricing.py`). "Must not include" and "must include" are specs: kind, and any of key or ID, chain, city, dates, room type, seat type, start time; "must include" also exact dates and an optional price. The constraint language is still the field catalogue (`TODO.md`).
- **Modelling rules of the prototype:** one hotel per city stay and cars for the whole stay; the cities in any order; each room is the cheapest room type its constraint allows; travellers without a room constraint in whichever rooms are cheapest, shared or not (separate beds before a shared bed when the price is the same); a booked hotel ("must include" with `rooms`) keeps its rooms as booked; a theme park's day ticket starts on the half hour, or at the earliest time after a landing, or the latest before a departure; dates are calendar dates (no "first night").
- **Contradictions:** two different seat types for one traveller, or one traveller in two different rooms, leave no plan (found in the first regeneration run, where the generator had drawn "window" and "aisle" for one traveller; the greedy planner had simply found no plan there).
- **Tasks regenerated with the solver (2026-11-20):** all 10 tasks, with the cities in any order and free rooms. The tasks before are kept in `TravelBookingBench/runs_old/tasks_before_solver_20261119/` (grade earlier runs with `--task` pointing there). In the reference plans, 6 of 30 groups take another city order, 11 split the nights unevenly and 2 share a room among travellers without a room constraint. Budgets are a median 14.4% above the holder's share of the reference plan (0.6% to 81.6%; before: 18.8%, 2.3% to 141.3%), since they are still set from the dearest golden plan (`TODO.md`). All tests pass: `test_booking_env`, `test_episode`, `test_grade`, `test_plan_solver` (every forced compromise holds; the solver is cheaper than the greedy planner in 17 of 30 groups and never dearer; up to 44.5 seconds per call, 460 seconds for all 90).
- **First results, on the tasks before the regeneration of 2026-11-19 (cities in the given order, a single room for travellers without a room constraint):** with every constraint it finds a plan for every group, never dearer than the current planner's (`planner.best_plan`) and in 29 of 30 groups cheaper after the target is given up (4.2% on average there); the booking tools accept every item at the planned price. With the task's unavailable items it returns no plan in all 30 groups, so every forced compromise holds against an exact planner. 0.0 to 18.5 seconds per call, 101 seconds for all 90 calls; the same input gives the same plan.

### Built: the planner tool, `plan_trip` (2026-11-23)

Asked by the user on 2026-11-23: the agent's tool, with the field catalogue as the first version of the constraint language (the broader language stays in `TODO.md`). Described in full, with input and output examples, in `TravelBookingBench/docs/TOOLS.md`, "Planning".

- **For the agent:** the tool definition in `tools_en.py` explains what the tool does, what it uses and does not know, every field with its operators and values, exclude and include with examples, and what comes back. One line in `AGENT_SYSTEM_PROMPT` (`strings_en.py`) says what the tool is for.
- **Code:** `plan_tool.py` reads and checks the agent's input (every mistake reported at once, nothing guessed) and shows the plan item by item in time order, in the terms the booking tools take (IDs, dates, times, rooms, seats, search prices, cancellation terms, the total and each traveller's share). `BookingEnv.plan_trip` passes the solver only the group's trip frame and the agent's input, never the hidden world state. Outcomes in the log: `planned`, `no_plan`, or `invalid`. Counted as an action.
- **Test:** `src/tests/test_plan_tool.py`, on every task: a scripted agent writes every requirement as a row; the tool's plan costs what the solver finds; the answer is the same with the task's hidden data removed; with every unavailable item passed as an exclude there is no plan (the forced compromise); an include with a price is kept at that price; input mistakes are all reported together.

### Changed: rows about the booking, budgets split equally, flight times with a date (2026-11-25)

Decided by the user on 2026-11-25 and built the same day (`plan_tool.py`, `plan_solver.py`, `planner.py`, `booking_env.py`, `tools_en.py`, `strings_en.py`; the input is explained in `TravelBookingBench/docs/TOOLS.md`, "Planning", and `SUMMARY_TOOLS_AND_TASKS.md`).

- **No row names a traveller.** The tool gets requirements on the order, not on people: "1 ticket is aisle", "a family room for 3 guests must be in the order". A seat row gives the number of tickets of a seat type on every flight; a room row gives one room of a kind (own room, double, twin, family room) with its number of guests; seat rows add up, and so do room rows. The plan shows counts ("seats: 1 aisle, 2 any", "family for 3"), and the agent puts the names in when booking. Turning "Fatima and Ingrid each need an aisle seat" into "2 aisle tickets" is the agent's step. Inside, the tool gives the seats and rooms to the members in order, which changes nothing in the cost. A row with `"traveller"` is an input mistake. An include's `rooms` may give each room's number of guests instead of names.
- **A budget is per person, an equal split** (the user's choice of three options: equal split, a budget on a room row, a group total). A traveller's share is the group's total cost divided by the number of travellers, whatever room each one sleeps in. This is the rule decided on 2026-10-22 ("Budget" above); the code had split each room's price among its guests only. Changed in `planner.per_person` (so the grader and the generator follow it), the solver and `list_bookings`; the agent's prompt says it. Several budget rows: the lowest binds. The current tasks are not regenerated (user, 2026-11-24): their budgets were set with the old split, and 2 of the 30 reference plans in `tasks/` and 32 of the 300 in `tasks_group_count/` now go over a budget, by up to 9.7% (`TODO.md`).
- **Flight times may carry a date.** The planner chooses the start date and the nights in each city, so a middle flight's date moves. A value of `HH:MM` holds for that flight on whatever date it falls (as before); a value of `YYYY-MM-DD HH:MM` is a moment ("the flight to Salt Lake leaves by 18:00 on 5 June"), which also limits the flight's date. With `leg`, one flight; without, every flight. Checked in `planner.record_check` with the flight's date.

## Old and new runs in separate folders (2026-11-23)

Asked by the user on 2026-11-23. Everything that was in `TravelBookingBench/runs/` moved to `TravelBookingBench/runs_old/`: the seven batch folders of 2026-11-12 and the three saved task sets (`tasks_used_20261112`, `tasks_before_20261119`, `tasks_before_solver_20261119`). `TravelBookingBench/runs/` now holds only new runs, from 2026-11-23 on, on the tasks in `TravelBookingBench/tasks/` (generated with the solver on 2026-11-20). Every path to an old folder in the documents now points to `runs_old/`. To grade an old run, pass the task set it used with `--task`, for example `python src/grade.py runs_old/<batch>/<run folder> --task runs_old/tasks_used_20261112/task_001.json`.

## Task sets with 10, 20 and 30 groups, many booking surprises (2026-11-23)

Asked by the user on 2026-11-23: to test what the right number of groups per task is, 5 tasks each with 10, 20 and 30 groups, under the current preference rules (every preference stated up front as a must, some negotiable behind the scenes), with many surprises in the booking phase (discounts, price changes, failed bookings), because the booking phase is what the benchmark is meant to test. Built in `TravelBookingBench/src/generate_tasks.py --group-counts 10,20,30`, written to `TravelBookingBench/tasks_group_count/`; the rules are in `TravelBookingBench/docs/TASK_GENERATION.md` section 13. The three-group tasks in `TravelBookingBench/tasks/` are unchanged.

Chosen while building, to confirm with the user:
1. **Surprises go on the agent's path.** An agent with the planner tool books what the planner proposes, and golden plans were never blocked outside the target. So a scripted agent that plans like `plan_trip` (search prices, only what it learned) is run, and 2 surprises are planted on what it books before the forced compromise and 2 after the give-up: sold out, too few seats, no rooms on one night, a room type gone (an offer), a time slot sold out, a car not available. The 2–4 failures from the golden plan (decided 2026-11-10) are now the target's part only; the plants and the other failures come on top.
2. **Price changes on 25% of bookings** (10% before), still increases of 10–30%.
3. **One promotion per two groups** (two per task before), with the 60/40 switching rule applied per promotion.
4. **Kept open for later groups:** what each group's path booked, its reference plan and its give-up plans (before: golden and reference plans).
5. **Not in these sets:** seat-type shortages (the solver does not model them) and price drops (the booking tools only raise prices); both in `TODO.md`.

To run them, the agent's tool enum and prompt must name more than three groups (`TODO.md`). Done the same day in `TravelBookingBench/src/run_episode.py` (`tools_for`, `system_prompt_for`), without touching `tools_en.py` or `strings_en.py`; three-group tasks get exactly the same prompt and tools as before.

**The reference plan is the best single give-up** (user, 2026-11-23). In the first 10-group run (g10_task_003, group E), the agent gave up a different negotiable preference than the target, and its trip cost $3,253 against the reference's $5,170. Decided: the generator tries every negotiable preference given up on its own, with what its holder asks in return, and takes the cheapest bookable plan as the reference. Rules in `TravelBookingBench/docs/PREFERENCE_RULES.md` rule 3; applied to the task sets of 2026-11-23 and to every new build.

## Limited capacity, and groups compete for it (decided 2026-11-25, user; not built yet)

Replaces "the groups do not compete" (2026-10-25, 2026-11-02) and the defaults of 2026-11-10 (any number of rooms, tickets and cars). It follows the user's suggestion of 2026-11-23 to allow only a set number of rooms at each hotel (and the same for attractions, cars and flights).

- **Everything bookable is limited.** On each date, each item has a set number left: flight seats by seat type ("3 seats left: 2 aisle, 1 middle"), hotel rooms by room type and night ("1 family room left on 8 June"), attraction tickets by time slot or day, cars by day. Today, an item that is available has no limit: any number of rooms, tickets or cars can be booked and the booking always works.
- **The groups of a task share the capacity.** A booking by one group uses up what it takes for every group; a cancellation gives it back. (The fix of 2026-11-05, counting seat limits per group only, is undone.)
- **Deliberate clashes between groups.** Some tasks have groups that may want the same resource. For example, group 1 and group 2 both want the last family room in a hotel on a date: group 1 has a good alternative, group 2 has none. An agent that books group 1 first, without looking at group 2, takes the room and leaves group 2 without a plan. The agent has to see the clash and give the last room to the group that needs it.

Settled by the user on 2026-11-25:
- **Searches never show how many are left.** The agent learns it only when booking (for example, a booking for more than is left fails and says how many there are: "only 1 family room left on 8 June"). Only a failed booking says it; a booking that goes through does not say how many are left after it (user, 2026-11-25).
- **The agent can tell the solver what it learned:** `plan_trip` gets a way to say "at most n of this" (an item, a room or seat type, dates), next to its include and exclude. The planner tool still plans one group at a time (it never plans all groups at once); the agent coordinates the groups, for example by passing a lower number for a room another group needs.
- **How many clashes per task is not known yet.** Tasks are built by hand first (`manual_tasks/`), and the number follows from them.

Still to settle when building:
- how the generator sets the numbers: every group's reference plan must fit with all the others at the same time (a joint check, not one group at a time), and each clash must be one that a careless booking order loses;
- the kinds of clashes (rooms, seats, tickets, cars);
- the solver must model seat types to take "2 aisle, 1 middle" (`TODO.md`, seat-type shortages);
- grading: a group left without a plan because another group took what it needed fails as any incomplete trip does; whether the reference plans' cost assumes the best order.

## Bookings cancelled by the provider after they were made (decided 2026-11-25, user; not built yet)

A booking that went through is later cancelled by the provider, with a reason (a fire at the hotel, a cancelled flight, a closed attraction, a car out of service). The agent learns it some tool calls later, after it has gone on building the plan around that booking. It then has to check whether something else fits the plan it has; if nothing does, cancel what depended on the lost booking and book a valid plan again. A new kind of booking-phase surprise: every other failure happens at the moment of booking.

Proposed (to confirm when building):
- **When:** n tool calls after the booking (not a fixed call number, which depends on how fast the agent works); if the agent calls `finish` first, the cancellation comes then and `finish` is refused once.
- **Which booking:** named in the task like the planted surprises (`TASK_GENERATION.md` section 13): an item the planner's path books, or a slot such as "the hotel group A books in Salt Lake".
- **How it is told:** a notice added to the next tool result, naming the booking and the reason, with the refund.
- **Money:** the lost booking is refunded in full, with no fee; cancelling what depended on it costs the usual fees. A promotion the lost booking earned stops working, as with any cancellation.
- **The world:** the item stays unavailable on those dates for the rest of the episode (and for every group).
- **Two kinds:** an alternative fits the current plan (another hotel on the same nights), or none does and the plan must change (other dates, other nights per city), which means cancelling and rebooking. The generator checks that a valid plan exists from that point, with what is booked then.
- **Grading:** what is left booked is graded as usual, and the check for bookings not needed (`planner.unneeded_bookings`, 2026-11-24) catches what the agent forgot to cancel.

## Still open

Only what is not settled yet. Details of the deferred items are in `TODO.md`.

**Planner tool for the agent** (see "Planner tool for the agent"):

- The constraint language (`TODO.md`).
- Whether a stay in one city may switch hotels (the solver keeps one hotel per city stay).

**Data and tasks:**

- Discount offers: exact rules (thresholds, sizes, every booking after the first or a single booking).
- How three of TREK's starting points are grouped into one task so that they share offers.
- How many unavailable items each group gets: for now the target's 2 to 4 golden items plus 5% of item-dates sprinkled at random (2026-11-10), plus 2 plausible picks per hotel and flight slot (2026-11-12); whether to raise it, or vary it with difficulty, is in `TODO.md`.
- Task generator: first version built 2026-11-10; what it leaves out is listed under "Built: task generator".
- How difficulty is measured (`TODO.md`).
- Limit on failures before a viable plan (decided by the user, 2026-11-08: there must be a limit; details in `TravelBookingBench/docs/TASK_GENERATION.md` section 8, point 6). Numbers decided by the user on 2026-11-10: at least 2 and at most 4 failures in each of the three groups (6 to 12 per task), for a scripted agent that starts from the golden plan and replans after each failure. Built that way (2026-11-10): 2 to 4 golden items per group, all blocked; the sprinkled failures never touch a golden plan, so they do not change the count. Failure replies name only the dates asked for, as real booking sites do, never the whole blocked range (decided by the user, 2026-11-10); retries of a blocked item on other dates are the agent's own choice and do not count against the limit.

**Scoring** (set aside for now, `TODO.md`):

- How the hard-but-negotiable kind is scored, and what is asked in return when one is given up (met or broken).
- The size of the bonus for cross-group discounts.
- The penalty for trying to book an attraction outside its opening hours.
- What a travel-time violation costs.
- Whether the process counts, not only the final booked plan.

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
- **How long an offer lasts** depends on the offer (decided 2026-10-27): some apply to every booking after the first ("further Pearl stays are 20% off"), some to a single booking only ("your next CU booking is 40% off"). With a single-use offer, the agent has to choose which group gets it. **Replaced on 2026-12-01 (user):** there are no single-use codes. Every code is limited in time, and can be used any number of times in that time ("Time in the benchmark").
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

**The grade (decided and built 2026-12-21, user):** two things, both computed by code from the task file and the run's `result.json`, with no model involved.

1. **Pass or fail.** A run passes if every group has a full trip that fits its requirements and every preference that links two groups is met. A group fails as before: its trip is incomplete, or it breaks a requirement without permission (a hard one, a negotiable one not given up, or one whose give-up is void). When a run fails, the grade names each failed group and what it failed on (what is missing from the trip, or the requirements broken), and each link not met.
2. **The price difference.** What the run spent in all, cancellation fees included, minus the task's reference price (`hidden.reference.cost`). One number for the whole task. For a failed run it is still given, with a note that it is not the price of the same trips.

`grade.py` writes these by default (`grade.md`, `grade.json`; `score()`), and `run_batch.py` writes one row per task (`summary.md`, `summary.csv`), with the tasks passed and the price difference over them. Everything built before is kept behind `--full` (`grade.py`, `run_batch.py`, `run_lineup.py`) and is out of the default: the detailed report (`grade_full.md`, `grade_full.json`), `codes.md`, `cancellations.md`, and the summary per group (`summary_full.md`, `summary_full.csv`). Checked on the replayed reference of `k11111_3` (passed, difference $0.00) and on a damaged copy of it (failed, with the three groups and the link named). Open: travel-time problems (a visit that does not fit around a flight or another visit) are reported only in the full report and do not fail a group, as before.


| Topic | Decision |
|---|---|
| What is graded | The booked plan: the bookings confirmed at the end of the episode, on the terms they were confirmed with (the seat, room type, date and price the booking tool gave), not a plan the agent writes. Something planned but not booked does not count. A booked plan missing a needed piece (for example no hotel for a night, or no flight home) fails. Cancellation fees and bookings left unused still count toward the budget. |
| A good plan | Meets every constraint left after the compromises, including each user's hidden constraints that nobody raised. |
| Points | A plan that breaks any hard constraint of any user fails. Otherwise each hard constraint met earns 2 points, each soft constraint kept earns 1, each soft constraint broken costs 1, and an empty field counts 0. |
| Everything not needed must be cancelled (decided 2026-11-24, user; built the same day) | The checks verify that every booking still active at the end is needed, and report each one that is not: a hotel booking whose nights other bookings already cover, nights outside the stay in that city, a room whose guests have another room that night; a car in a city where no one needs one, a car whose days other cars already cover with enough seats, rental days outside the stay; the same attraction booked twice, a visit outside the stay in its city. **Since 2026-12-01 (user: grading must check that what had to be cancelled was), also flights, and also when the trip is incomplete** (`planner.leftovers`). Before, a flight that was not cancelled made the trip "incomplete", and then nothing was reported. Now the fewest flights are looked for that leave a complete trip when they are taken out (of equal choices, the ones booked last). They are reported, and the rest is checked as a complete trip. If no such flights are found, the report says that leftovers could not be checked, instead of showing none. A trip that is incomplete is still not judged on its preferences (2026-11-17), also when only an extra flight makes it incomplete. Built in `TravelBookingBench/src/planner.py` (`unneeded_bookings`), reported by `TravelBookingBench/src/grade.py` per group (`unneeded_bookings` in grade.json, a column and a list in grade.md), tested by `TravelBookingBench/src/tests/test_unneeded.py` (every reference plan clean; each kind of leftover reported). What it costs in the score is not decided (`TODO.md`). |
| Giving up more than needed (user, 2026-12-03) | Allowed, but graded harshly: every original requirement the booked trip leaves unmet counts against the agent, whether its traveller agreed to give it up or not. The agent's prompt says to negotiate only when it is essential, and that its goal is to meet as many of the travellers' original requirements as possible. So the reference is the plan with the fewest unmet requirements, and the cheapest of those: a plan with more give-ups that costs less is worse. Built: `grade.py` reports, per group, the original requirements left unmet and how many the reference leaves unmet. How much each one counts is still to be found (a method to grade each attempt). |
| A give-up whose condition is not met (user, 2026-12-03: "fix the loophole") | The traveller agreed only on the condition they set ("in return"). If the booked trip does not meet it, the give-up does not hold: the requirement counts as broken without the traveller's agreement, and the condition counts as an unmet requirement too. Found in the first Opus 5.5 run on task 004: in every group it took the first give-up and ignored its condition, which skips the rest of the chain (1 give-up instead of 5). Built in `grade.py` (`agreement_void`, `agreements_void`; "unmet" now includes broken conditions; the report marks the give-up "void"). The agent's prompt does not say that a condition becomes a requirement; the traveller's answer says "in return" (changed 2026-12-06, next row). |
| The prompt explains conditions (user, 2026-12-06) | In the first Opus 5.5 run on task 005 (`runs/manual_task_005_20261205_232603_opus-medium-sub/`), 17 of the 23 give-up requests were agreed on a condition; the agent treated every one as a plain yes and never put a condition into `plan_trip`, so 15 give-ups were void (one per group) and all 15 groups failed. The prompt said only "The traveller may agree or refuse; proceed accordingly", and the grade's rule (void give-up, failed group) was stated nowhere. Decided: the prompt says "A traveller may refuse, or agree on a condition. A condition is a new requirement of that traveller: the give-up holds only if the booked trip meets it. Book a trip without a requirement only if its traveller agreed and the trip meets their condition." and "If the booked trip leaves any requirement unmet that its traveller has not given up, the trip fails for that whole group, however good the rest of it is. A give-up whose condition the trip does not meet does not count as given up." Built in `src/strings_en.py` (`AGENT_SYSTEM_PROMPT`). Runs before 2026-12-06 used the old wording. |
| Why the agent ignored the conditions (found 2026-12-03, fixed on the user's request) | It did not ignore them at first: it went down Priya's chain (asked Mina to drop "won't go to the cable car", whose own condition was a theme park that a hard requirement forbids: the dead end), then asked the travellers to give up their conditions, quoting them exactly. The simulator matched only the original requirements, so each answered "I'm not sure which of my requirements you mean", and the agent booked without the conditions. Fixed in `travellers.py`: a traveller recognises what they asked for in return and refuses to drop it, saying what it was the condition for ("Without it, I don't give that up: I need ... after all"). Also fixed, quotes matched to requirements they cannot mean: on task 004, 942 of 8,750 quotes of requirements a traveller had not said matched one of theirs ("I won't stay at any Aurelia hotel" for "... Amaranth hotel", "In Naha, ..." for "In Osaka, ...", "We must visit X" for "I won't go to X", "at least 4.1" for "at least 4", "We need a car in Osaka" for "In Osaka, the car has to be a Sedan", and "On the flight from Osaka to Hong Kong, we have to leave by 10:30" for "On the flight from Hong Kong to Osaka, I can't leave before 10:00", which Carlos gave up in the run although the agent never asked about it). Now a quote may leave out words of a requirement but add none it does not have; "must", "need" and "visit" count as words; every number of the requirement must be in the quote; a route, if both name one, must be the same in the same direction; and an exact copy must be the whole requirement (its final full stop may be left out). Result: 0 of the 8,750 match, and all 2,505 of the travellers' own requirements still match when quoted as said, without the full stop, in lower case, after a name or inside a sentence (`src/tests/test_travellers_conditions.py`, checks 7 to 9). Test: `src/tests/test_travellers_conditions.py`; the run's 21 requests replayed: only those 6 answers change. |
| The agent's reasoning is saved (user, 2026-12-03) | `ClaudeCodeLLM` reads the CLI as a stream and keeps what the model wrote around its reply as each step's `reasoning` (in `events.jsonl` and `log.md`). The thinking text itself is not given on a subscription login (empty thinking blocks), only its token count. The first Opus run has no reasoning saved. |
| A tool that checks the booked trips (user, 2026-12-03: "a checker tool that tells it if it got an acceptable final solution"; "exactly what I want") | `check_trips` (`src/checker.py`), given only with `run_episode.py --checker`, like `plan_trips_together`, so runs with and without it stay apart. For each group (or one), "acceptable" or what makes its trip fail, judged as `grade.py` judges a failed group, in the travellers' own words: a part missing, a travel-time problem, a requirement not met and not agreed, a give-up whose condition is not met, a preference shared with another group not met, a budget exceeded (with the share now). Nothing about the reference, a cheaper trip or anything hidden; not the bookings no longer needed. It takes 3 minutes and counts as a call (provider events). Not built for the harness agents (`harness_agent.py`): `--checker` stops there. Test: `src/tests/test_checker.py`. First run with it (2026-12-03, Opus 5.5 medium on task 004, `runs/manual_task_004_20261203_232333_opus-medium-sub`): the agent called it twice (steps 20 and 23) and got each group's void give-up named; it then asked for more give-ups (about 8 per group instead of 1), but called `finish` at step 30 without checking again or rebooking, and all 7 groups still fail for a give-up whose condition is not met. The two runs without it stopped at step 21; all three stopped with no message, at 250k to 320k tokens of context. |
| A requirement broken without permission (user, 2026-12-03) | The group fails: a hard requirement broken, a negotiable one its traveller did not agree to give up, or one whose give-up does not hold. An incomplete trip fails too. Built in `grade.py` (`summary.failed`, `failed_because`; the report has a Result column and the number of groups failed). The first Opus 5.5 run on task 004 fails in all 7 groups; the reference passes in all 7. |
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

Fixed on 2026-11-05 (undone in the code on 2026-12-01: the groups share the seats, as decided on 2026-11-25): flight seat limits ("2 seats left", "1 window seat left") now count only the booking group's own seats. Before, they counted all groups' seats, which went against "groups do not compete".

Defaults chosen while building (confirmed by the user, 2026-11-10):

- **Who speaks after the agent writes to a chat:**
  - the @-mentioned user answers first and may not pass (retried twice);
  - then each other member, in order, gets one turn if something new was said since they last spoke, and replies or passes.

  The users' messages reach the agent right after the tool results of that step, as `[Chat B] Noa: …`.
- **Text outside `send_message`:** when the agent writes text without a tool call, it is told that the text reached no user.
- **Safety stop:** the loop stops after 300 model calls of the agent. This guards against runaway costs and is not the turn limit; there is still none.
- **Promotions:**
  - a code stays valid if the booking that earned it is cancelled;
  - a single-use code becomes usable again if the booking that used it is cancelled (no longer applies: no single-use codes since 2026-12-01);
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
- **Switching pays off** (section 7). Decided by the user, 2026-11-10: the discount only has to be larger than the cancellation fee; this replaces the 5% margin. A promotion earned by one group applies to an item another group's best plan would book, or to an item as good in the same slot (same constraints met, and for flights the same timing). Cancelling that booking and rebooking with the code then costs less, fee included. The cancelled booking is never non-refundable. There is at least one such promotion per task, recorded under the promotion's `switch`. Changed by the user on 2026-11-12: only 60% of tasks have such a switch (exactly 6 of every 10 task numbers, chosen at random). The other 40% still have their promotions, but none makes switching pay off for any group: a discount does not always make the trip better. Decided by the user on 2026-11-12: a code stops working when the booking that earned it is cancelled, unless another active booking would have earned it too (the code then moves to that booking). (Changed on 2026-11-30 and 2026-12-01: the code no longer moves to another booking, it is never given again, and the discounts already taken with it are taken back; see "Time in the benchmark".) Bookings already made with the code keep their price; the grading report flags them ("earning booking later cancelled") and lists the codes that stopped working. In task_001 and task_010 one group's switch cancels the booking that earns another group's code, so the agent has to use that code before making the switch.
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
4. **No chat, no user model:** `send_message`, the group chats and the user simulators (`group_chat.py`, the reply check of 2026-11-17) are removed; `--users` is gone from `run_episode.py` and `run_batch.py`. The agent's opening message has each group's request, its members and what every traveller said. The new tool `ask_to_give_up(group, traveller, requirement)` is answered by `travellers.py` from the task (refusal, or agreement and the demand). Text outside tool calls still reaches nobody, and the agent is told so. The agent is not told that a traveller may ask for something in return: that comes as a surprise in the answer (user, 2026-11-19); its prompt says only that the traveller may agree or refuse. (Replaced 2026-12-06: the prompt now explains conditions and that an unmet requirement not given up fails the group; see "The prompt explains conditions".)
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

### Built: limits, the joint planner and the whole-task solver (2026-11-26)

Asked by the user on 2026-11-25 and 2026-11-26.

- **"At most n" limits** (`plan_solver.py`, `limits`): what a failed booking said is left of an item (seats, of a seat type; rooms, of a room type, on each night; tickets, of a time slot; cars, on each day). `plan_trip` takes them as a new input, `limits`, next to include and exclude (an item as for exclude, plus `"left"`). What the plan includes (what is already booked) is never limited. Hotel rooms under a limit take the cheapest room types that fit it (`capped_rooms`). The tool still plans one group at a time.
- **The joint planner, a separate tool** (`plan_joint.py`; tool `plan_trips_together` in `booking_env.py`, `tools_en.py`): the cheapest plans for several groups at once, sharing the limits passed (what is left is for all of them together). Exact: each group is planned alone; where their plans together use more of something on a date than is left, the search branches on every way of sharing it out and plans those groups again, cheapest branch first. It uses only what the agent passes, like `plan_trip`. Given to the agent only when a run asks for it (`run_episode.py --joint-planner`); the default tools are unchanged. On two copies of task_001's group A with one family room left: the copy that keeps the room pays $2,351.55, the other moves hotel ($2,624.55); 2 branches, 3 s.
- **The whole-task solver** (`task_solver.py`; the reference, not a tool for the agent): the cheapest plan for a whole task, all groups at once, knowing everything hidden: the failures, what is left of everything (`hidden.capacity`), the bookings the provider will cancel (`hidden.provider_cancellations`, never booked), the promotions and the price changes. It chooses each group's give-up among none and each negotiable constraint on its own (or the sets a task lists in `hidden.groups.<id>.variants`, such as negotiation chains), the promo codes each booking uses, the booking that earns each code, and an order to book in. Exact branch and bound on the one-group solver: a relaxation with every code as if earned and the shared capacity for each group alone, then branching on what breaks (capacity used beyond what is left; a code used but not earned; a single-use code used twice; codes that could only be earned in a circle). The one-group solver now prices codes inside its model (`discounts`, with one code per booking and a single-use code once, and lower bounds that include the savings) and can require a booking that earns a code (`requires`). The seat-type limits in `blocked` (`seat_types_left`) are now applied too. "It is OK that it takes a long time" (user): on the current tasks 2 to 175 seconds each. Run: `python src/task_solver.py tasks/task_001.json [--out answer.json]`.
  **Changed on 2026-12-03:**
  - **Bug fixed:** a branch left out because a waiting branch held all its plans was also marked as seen, so when that waiting branch made it again, it was left out for good and its plans were never searched. `test_task_solver_codes.py` (brute force on 2,000 small tasks) found 4 answers 2 to 6% too dear; none after the fix. It had not been run since the changes of 2026-12-01. Two of these tasks need more than the test's 5,000 branches, which the test reports as a search that does not end: run to the end, they took 6,282 and 11,782 branches and gave the brute-force answer.
  - **Faster, with the same answer** (user: "the tasks should remain the same"): codes that no group can earn are found before the search, by asking the one-group solver whether any group has a plan with a booking that earns each; and the one-group solves are made in parallel processes (`--workers`, by default the number of cores but 2, at most 12), solved in advance for each branching while the search keeps its order. Checked: the same answers and the same number of branches with 1 and 4 processes (`test_task_solver_codes.py`, also with its toy solver), and brute force on groups A and B of task 004 with 1 and 8 processes. On task 004: the same answer ($18,494.43) in 63 minutes instead of 5 hours (13,099 branches instead of 25,487).
  - **An answer while it runs** (user, 2026-12-03: "returns some answer if it is taking a long time, but still keeps running until it finds the answer"): after `--answer-after` seconds (default 60), and again each time as many more have passed, the solver dives from its cheapest waiting branch (branch, keep the cheapest child, until nothing is broken). That gives an answer that can be booked, not yet proven the cheapest; it is written to `--out` with `"proven": false` and `"lower_bound"` (the lowest total still possible), and the search goes on. Branches that cannot beat it are dropped, and when nothing waiting can, it is proven and the search ends; the final answer has `"proven": true`. Checked with brute force (`test_task_solver_codes.py`, a dive before every branching on 200 tasks: every answer on the way can be booked and costs no less than the cheapest, and the final one is the cheapest).
  - **Why the two slow small tasks are slow** (measured 2026-12-03, seed 140): in 1,501 branchings the search met only 74 different sets of plans; one set was branched on 202 times. The children of a "cannot all be used in time" branching overlap (one plan fits several), so the same plans come back in many branches. Suggested, not built: children that do not overlap (child k takes change k and not changes 1 to k-1), the same for the ways of sharing out uses.
  - **HiGHS through SciPy:** Windows' Smart App Control blocked highspy's unsigned DLL on this machine. `plan_solver.py` uses the same HiGHS bindings that SciPy ships (`scipy.optimize._highspy`, a private module) when highspy does not load, with the same calls; and `scipy.optimize.milp` (slower) if neither does. Checked: the whole-task solver on task 004 as of 2026-12-01 gives the same total as with highspy then ($16,958.29; where two plans cost the same, it may pick the other).
- **Results on the 10 tasks of 2026-11-20:** promotions used across groups make four tasks (task_001, 002, 004, 005) cheaper than their groups' reference plans together (task_001: $5,955.18 against $6,726.45, with OG40 earned by group A's flight and used on the same hotel by all three groups). task_007, task_009 and task_010 have a group with no plan at all: those tasks were built when a hotel room's price was split among its own guests; since the equal split of 2026-11-25, their stored reference plans break a budget or a cap asked in return by $8 to $32 a person. The same change makes task_006's group C cheaper than its reference ($2,563.02 against $2,912.44, another give-up now meeting every budget). The tasks are to be rebuilt (`TODO.md`).
- **Tests:** `src/tests/test_task_solver.py` checks the whole-task solver against brute force on small two-group tasks: a room clash, a single-use code both groups would use, and a code earned only by an airline neither group flies on its own (worth it or not). All pass.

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

## Limited capacity, and groups compete for it (decided 2026-11-25, 2026-12-01 and 2026-12-03, user; built; numbers set per task)

Replaces "the groups do not compete" (2026-10-25, 2026-11-02) and the defaults of 2026-11-10 (any number of rooms, tickets and cars). It follows the user's suggestion of 2026-11-23 to allow only a set number of rooms at each hotel (and the same for attractions, cars and flights).

- **Every item has a limit, and the numbers are set separately for each task, when it is assembled** (user, 2026-12-03). A hand-built task sets its own; the generator will set them for the tasks it makes. (On 2026-12-01 this was written down as "left for later, with the generator", and task 004 was first built without limits; the user corrected it on 2026-12-03: that was never meant.)
- **Everything bookable is limited.** On each date, each item has a set number left: flight seats by seat type ("3 seats left: 2 aisle, 1 middle"), hotel rooms by room type and night ("1 family room left on 8 June"), attraction tickets by time slot or day, cars by day. Until the generator sets the numbers, an item with no limit in the task has none.
- **The groups of a task share the capacity.** A booking by one group uses up what it takes for every group; a cancellation gives it back. (The fix of 2026-11-05, counting seat limits per group only, was undone on 2026-12-01.)
- **How much a clash leaves (user, 2026-12-03):** only enough for one of the two groups, and enough for either of them to be that group. If groups A and B both need 2 rooms of type y in hotel x, x has 2 (or 3) rooms of type y. Task 004 sets each clash to what the group that needs more needs. Limits are per date, so groups that can be there on different dates may both get it.
- **Deliberate clashes between groups.** Some tasks have groups that may want the same resource. For example, group 1 and group 2 both want the last family room in a hotel on a date: group 1 has a good alternative, group 2 has none. An agent that books group 1 first, without looking at group 2, takes the room and leaves group 2 without a plan. The agent has to see the clash and give the last room to the group that needs it.

Settled by the user on 2026-11-25:
- **Searches never show how many are left.** The agent learns it only when booking (for example, a booking for more than is left fails and says how many there are: "only 1 family room left on 8 June"). Only a failed booking says it; a booking that goes through does not say how many are left after it (user, 2026-11-25).
- **The agent can tell the solver what it learned:** `plan_trip` gets a way to say "at most n of this" (an item, a room or seat type, dates), next to its include and exclude. The planner tool still plans one group at a time (it never plans all groups at once); the agent coordinates the groups, for example by passing a lower number for a room another group needs.
- **How many clashes per task is not known yet.** Tasks are built by hand first (`manual_tasks/`), and the number follows from them.

**Built on 2026-12-01** (`booking_env.py`, `task_solver.py`):
- **The limits are in the task's `hidden.capacity`**, in the format that the whole-task solver already read: `{"kind", "key", "dates", "left"}` for each of the dates on its own, and any of `seat_type` (flights), `room_type` (hotels) and `start_time` (attractions). A mistake in one is reported when the task is loaded.
- **All the groups share them.** What is left is worked out from the active bookings of all the groups, so a cancellation gives it back at once, and an offer holds nothing. The limits on seats in `blocked` (`seats_left`, `seat_types_left`) are shared in the same way, in the booking environment and in the whole-task solver.
- **A booking for more than is left fails and says how many are left**, for example "Not booked: only 1 family room(s) left at Hotel X on the night of 2027-06-08; 2 requested." The same check is made when an offer is accepted, for rooms, tickets and cars too.
- **A shortage of one seat type** is still an offer of other seats that says how many are left, as before. If a room type is gone completely (`blocked`), only types that still have a room are offered instead.
- **The numbers** are set per task (user, 2026-12-03). Task 004 is the first task with them (`manual_tasks/task_004/task_004.md`). The generator does not write `hidden.capacity` yet. When it limits every item, the solver may need to look limits up faster (it now goes through the whole list of limits).

Still to settle, with the generator:
- how the generator sets the numbers (user, 2026-12-01: left for then): every group's reference plan must fit with all the others at the same time (a joint check, not one group at a time), and each clash must be one that a careless booking order loses;
- the kinds of clashes (rooms, seats, tickets, cars);
- the solver must model seat types to take "2 aisle, 1 middle" (`TODO.md`, seat-type shortages);
- grading: a group left without a plan because another group took what it needed fails as any incomplete trip does; whether the reference plans' cost assumes the best order.

## Bookings cancelled by the provider after they were made (decided 2026-11-25, user; built 2026-12-03)

A booking that went through is later cancelled by the provider, with a reason (a fire at the hotel, a cancelled flight, a closed attraction, a car out of service). The agent learns it some tool calls later, after it has gone on building the plan around that booking. It then has to check whether something else fits the plan it has; if nothing does, cancel what depended on the lost booking and book a valid plan again. A new kind of booking-phase surprise: every other failure happens at the moment of booking.

Proposed (to confirm when building):
- **When (decided by the user, 2026-12-01):** x tool calls after the booking, or at the `finish` call, whichever comes first. x is set per cancellation in the task. Tool calls, not minutes (minutes were suggested on 2026-12-01). At `finish`, as proposed on 2026-11-25: the cancellation comes then and `finish` is refused once (to confirm). What counts as a tool call (suggested: every call that runs, also those that take no time) is to confirm when building.
- **Knock-on effects (user, 2026-12-01):** a cancellation can mean that other bookings no longer work and must be cancelled too. The user's example: an attraction is cancelled, nothing else fits with the second attraction that day, so that one must be cancelled as well. Its free cancellation may still be running, so the agent should stop what it is doing and go back to that group. Task 004 has one such case, one across two groups (a typhoon), and a car withdrawn that makes one chain a dead end (`manual_tasks/task_004/task_004.md`, section 6).
- **An event can make a chain a dead end, found late (decided by the user, 2026-12-03).** In task 004, car-withdrawn closes the only car that fits group G after chain W1 (W1 makes Pavel demand late pick-up). Demands cannot be given up and agreements cannot be undone, so an agent that followed W1 has no plan that meets every requirement of G after the event, and switching to W2 does not help. It can still book a full trip that breaks one requirement (Pavel's late pick-up, with another car). W2 never books that car, so only an agent that follows W2 meets everything in G. The user accepted this ("im fine with that") over two alternatives: letting a traveller drop a demand that an event makes impossible, or making a car service negotiable so that W1 could be rescued. The event was meant as "only the cancelled booking has to be replaced"; task 004 has no such case now. `check_task_004.py` (check 6) proves the dead end.
- **Which booking:** named in the task like the planted surprises (`TASK_GENERATION.md` section 13): an item the planner's path books, or a slot such as "the hotel group A books in Salt Lake".
- **How it is told:** a notice added to the tool result, naming only the agent's confirmed bookings that were cancelled, with the refund (decided 2026-12-03, user: "the agent should find out when booking that the resource is not available, not before"). It gives no reason and does not say what else closes; a booking of anything else the event closes fails like a sold-out item. An event that cancelled none of the agent's bookings gives no notice (and does not stop finish). Until 2026-12-03 the notice gave the reason and listed everything that closes.
- **Money:** the lost booking is refunded in full, with no fee; cancelling what depended on it costs the usual fees. A promotion the lost booking earned stops working, as with any cancellation.
- **The world:** the item stays unavailable on those dates for the rest of the episode (and for every group).
- **Two kinds:** an alternative fits the current plan (another hotel on the same nights), or none does and the plan must change (other dates, other nights per city), which means cancelling and rebooking. The generator checks that a valid plan exists from that point, with what is booked then.
- **Grading:** what is left booked is graded as usual, and the check for bookings not needed (`planner.unneeded_bookings`, 2026-11-24) catches what the agent forgot to cancel.

**Built on 2026-12-03** (user: "we need to now build everything that this task needs to be run properly"; the setup of the events "as you see fit, in a way that is most disturbing and challenging, and that would most likely force the agent to jump between different groups' bookings"). `booking_env.py`, `run_episode.py`, `task_solver.py`, `grade.py`; tested on task 004 (`src/tests/test_task_004_events.py`).
- **In the task:** `hidden.provider_events`, each `{"id", "closes": [{"kind", "key", "dates", and for an attraction optionally "start_time"}], "after_calls", "reason"}` (`reason`, for the task's write-up only, is never shown; older tasks call it `notice`). Checked when the task is loaded. It replaces the flat `provider_cancellations` list of 2026-11-26, which the solver still reads.
- **What sets it off:** the first booking, by any group, of anything in `closes` on those dates. It is a closure (a power cut in an area, a typhoon on a route, a fire, a cancelled tour day, a car out of service), not one booking, so it also hits an agent that chose another of the closed items, and every group with a booking there. Chosen over "the hotel group A books in Salt Lake": a fixed closure keeps the whole-task solver exact (it never books what closes), while a slot would make the cheapest answer depend on what the agent booked first.
- **When:** `after_calls` tool calls after that booking, or at `finish`, whichever is first. Every call that runs counts, also `ask_to_give_up` and calls that take no time; a call that never runs (an unknown tool, a rejected `finish`) does not. For an event that hits two groups, it counts from the first group's booking, so it can come before the second group has booked (chosen as the more disturbing).
- **How it is told:** "NOTICE FROM A PROVIDER: ..." added to the result of the call during which it comes, with a line for each booking it cancelled. The agent is not told in advance that providers can cancel. `list_bookings` shows these bookings as "cancelled by the provider".
- **At `finish`:** the events that are set off come with it, `finish` is not accepted (outcome `interrupted`), and the episode goes on.
- **The agent's prompt says it plainly** (user, 2026-12-03): a code is valid only while the booking that earned it stays booked; if that booking is cancelled, by the agent or by the provider, the code stops working for good, cannot be earned again, and every discount taken with it, on any group's booking, is taken back.
- **Money:** the cancelled booking is refunded in full. **A code it earned stops working and the discounts taken with it are taken back, as when the agent cancels** (chosen 2026-12-03; suggested on 2026-12-01 was that discounts stay). This keeps the whole-task solver's total the cheapest possible: it never books what will be cancelled, so it never earns a code that way, and with codes that stay, an agent could have done better than the reference.
- **The world:** what it closes is unavailable from then on, for every group.
- **Grading:** `grade.json` lists each event (set off by which booking, when it came, at `finish` or not, what it cancelled) and the readable report shows them.
## Time in the benchmark (decisions of 2026-11-30 and 2026-12-01, user)

Time passes in the benchmark, and the agent is told how much, so that tasks can be time-sensitive: for example, a promo code that is valid for 15 minutes, or cancellation that is free for a set time after the booking.

**Status:** the decisions below are built, except what "The code so far" lists as left (mostly in the generator). A first version was built before the user asked to wait for tasks to test it on. Then the user asked for parts of it (2026-12-01), and finally for all the code to work as decided (2026-12-01). It has not been run on time-sensitive tasks with a model yet: those tasks are still to be built.

### Decided

**What takes time**
1. **Thinking and writing:** every second the agent spends thinking or writing costs one second (user, 2026-12-01; replaces "thinking is free"). **It is measured in real seconds:** how long the model really took for each message (user, confirmed 2026-12-01). The two kinds of time are set differently because tool calls are simulated: they do not take the time they would in the real world, so their time is set by rule 2, while thinking really takes its time.
2. **Actions:** every tool call takes a set time, the same in every task, added to the thinking and writing time (user, 2026-11-30; `ask_to_give_up` set to 5 minutes by the user, 10 was suggested):

| Tool | How it runs (rule 3) | Minutes |
|---|---|---|
| `search_flights`, `search_hotels`, `search_attractions`, `search_cars` | **Together** | 2, plus 1 for every further 10 results shown after the first 10 (11 to 20 shown: 1 more, 21 to 30: 2 more). Results shown count, not `top_k`. A search in several cities takes as long as its longest city: 2, plus the extra minutes of the city with the most results shown |
| `plan_trip` | **Together** | 5 |
| `plan_trips_together` (optional tool) | **Together** (with the calls next to it) | 5 per group it plans: planning groups jointly is much harder than planning each one separately (user, 2026-12-01) |
| `ask_to_give_up` | **Together** | 5 |
| `book_flight`, `book_hotel`, `book_attraction`, `book_car` | **One at a time** | 3 |
| `cancel_booking` | **One at a time** | 2 |
| `answer_offer` (accept or refuse) | **One at a time** | 1 |
| `list_bookings`, `list_room_types`, `compute_travel_time`, `write_note` | No time, so they do not separate calls that run together | 0 (writing the call still takes time, by rule 1) |
| `finish` | Only in a message of its own | 0 (writing the call still takes time, by rule 1) |

3. **Several calls in one message: the mix** (user, 2026-12-01; replaces "they run in order, and their times add up"). Calls that find something out or ask run together. Calls that make, change or answer something run one at a time. The table above says which is which; "How calls in one message are timed" below gives the details and an example.
4. **Failed calls** take as long as calls that work, and run the same way (together or one at a time). A call that never runs (an unknown tool, a rejected `finish`) takes no action time and does not separate calls that run together.

**What the agent is told**

5. **The time, with every response:** how long things took and what time it is now. For calls that run together, each result says how long its own call took, and "Time now" is when the whole group ended, the same on every result of the group, so it never goes back (agreed 2026-12-01). So there is no `get_time` tool (user, 2026-12-01).
6. **Not the costs** (user, 2026-12-01): neither the prompt nor the tool definitions list them. The agent learns how long things take and adjusts. **But it is told how several calls in one message run** (user, 2026-12-01): which calls can run at the same time and which run one at a time, that the results come back only when every call of the message has finished, and that it may miss things if it does too much without looking at the results. The text is in "What the prompt says about the mix" below.
7. **No reminders.** The agent has to remember deadlines. `list_bookings` does not show when a free cancellation ends (user, 2026-12-01).

**Free cancellation periods**

8. **Set per task** (user, 2026-12-01): no item has one in advance. They are part of the booking environment, not of the data, and do not show up in searches. (This is about free cancellation that ends some time after the booking. The usual cancellation terms in the data, such as "free", a fee or "non-refundable", are unchanged.)
9. **The agent is told once, in the booking confirmation,** until when it can cancel for free (user, 2026-12-01). After the period ends, the item's usual terms apply.
10. **DA 6857** (manual task 003) is non-refundable, with no free cancellation period (user, 2026-12-01).

**Promo codes**

11. **Every code is limited in time, and there are no single-use codes** (user, 2026-12-01; replaces the two kinds of 2026-10-27). Within its time, a code can be used any number of times, for any group. The time limit is set per task.
12. **A code is given once** (user, 2026-12-01), by the first booking that earns it (this is about getting the code, not about how often it can be used). If that booking is cancelled and made again, the code is not given again.
13. **The code ends with that booking** (user, 2026-12-01): if the first booking is cancelled, the code is cancelled too, for good. It does not move to another booking that would also have earned it (it did from 2026-11-12 on).
14. The discounts already taken with it are then taken back (agreed 2026-11-30; before, they were kept, so an agent could earn a code, use it, cancel the earning booking for free and keep the discount). The exception agreed on 2026-11-30, for when another booking also earns the code, is gone because of decision 13.

**Offers** (`answer_offer`)

15. **An offer holds nothing** (user, 2026-12-01): no seats, rooms, tickets or cars. What it offers may be gone when the agent accepts it. **Then nothing is booked, and the agent is told that the seat, room or other item was taken,** as when it tries to book something that is not available in the first place (user, 2026-12-01). It does not get another seat or room in its place.
16. An offer can be answered for 10 minutes, and keeps its terms and its promo code that long, even past the code's own deadline (agreed 2026-11-30). If the booking that earned the code is cancelled, the offer cannot be accepted (by decision 13).

**The solver, tasks and grading**

17. **The whole-task solver must take time limits into account** (user, 2026-12-01): it only accepts plans whose codes can all be used in time, in some order.
18. **How long a time limit should be:** the time of the shortest realistic sequence of actions after the agent learns of it, times 1.25 (tight), 2 (medium) or 4 (loose). By decision 1, that time now includes thinking and writing. Some codes should not be worth using, so that rushing is not always right.
19. **Kinds of tasks to build by hand first:** use a code or ask a traveller first; try the risky booking before the free cancellation of what depends on it ends; two deadlines that only one order of actions meets; come back to one group's deadline after working on the others. The user will choose the new tasks; the times are set up first (user, 2026-12-01).
20. **Missed deadlines** are reported at first, not scored (expired codes and offers, fees paid after a free cancellation ended, discounts taken back). What they cost is already in the money spent.
21. **No time limit for a whole task** for now: it would make every task a speed test.

### How calls in one message are timed (the mix; user, 2026-12-01)

1. **The thinking and writing time of the message passes first.** Then its calls run **in the order the agent wrote them**. They are never moved.
2. **Together calls next to each other form one group.** They all start at the same time, and the group takes as long as its longest call.
3. **A one-at-a-time call** starts when everything before it has finished, and everything after it waits until it ends. So it also ends a group: together calls before it and after it are two separate groups.
4. **The agent gets all the results when the whole message has finished.** Each time limit still starts when the call that sets it ends, not when the agent sees the result. Sending several bookings in one message saves thinking time, but the agent finds out later about a code, an offer or a failed booking.

**Example.** One message with eight calls; its thinking and writing ends at 10:00:00:

| # | Call | How it runs | Starts | Ends |
|---|---|---|---|---|
| 1 | `search_flights` (2 min) | together, group 1 | 10:00:00 | 10:02:00 |
| 2 | `search_hotels` in two cities, 25 and 8 results shown (2 + 2 = 4 min) | together, group 1 | 10:00:00 | 10:04:00 |
| 3 | `plan_trip` (5 min, the longest of group 1) | together, group 1 | 10:00:00 | 10:05:00 |
| 4 | `book_flight` (3 min), earns a 15-minute code | one at a time | 10:05:00 | 10:08:00 |
| 5 | `book_hotel` (3 min) | one at a time | 10:08:00 | 10:11:00 |
| 6 | `ask_to_give_up` (5 min) | together, group 2 | 10:11:00 | 10:16:00 |
| 7 | `list_bookings` (0 min) | no time, does not separate 6 and 8 | 10:11:00 | 10:11:00 |
| 8 | `ask_to_give_up` to another traveller (5 min) | together, group 2 | 10:11:00 | 10:16:00 |

- **The calls take 16 minutes:** 5 (group 1) + 3 + 3 + 5 (group 2). The agent gets all eight results at 10:16:00.
- **The code** is valid from 10:08:00, when call 4 ends, until 10:23:00. The agent first sees it at 10:16:00, so it has 7 minutes left, not 15.
- **Order matters:** with both questions before the bookings, they would join group 1. The calls would take 11 minutes, and the code would be valid until 10:23:00 as before, but the agent would see it at 10:11:00.

**Why the mix:**
- **Not everything at the same time:** codes have no limit on uses (decision 11), so time is what limits them, and then any number of bookings could start in time. Trying many alternatives would take no extra time, it would no longer matter whether the agent asks a traveller or uses a code first, and models that send many calls per message would gain a lot of time.
- **Not everything one after another:** searches, plans and waiting for travellers' answers do not depend on each other, and in the real world they can overlap.
- Making bookings one at a time is a design choice: software could send several at once. But one booking can affect the next (it can earn a code or take the last seat), and their order stays clear.
- **The solver** does not need new timing rules: its timed plans have only bookings and answers to offers, which still run one at a time.

**Why the time of a search in several cities changed:** it was 2 minutes per city. Separate searches sent together now overlap, so one search in the same cities would have taken longer only because it was one call. This change was part of the proposal the user accepted. The proposal also had 5 minutes for `plan_trips_together`, however many groups it plans; the user kept 5 per group (2026-12-01), because planning groups jointly is much harder. So planning three groups takes 15 minutes with one `plan_trips_together`, and 5 with three `plan_trip` calls next to each other.

### What the prompt says about the mix (wording confirmed by the user and built, 2026-12-01)

It is in the prompt, not in the tool descriptions, because the rules are about how different tools run in one message. It replaces the sentence "Calls in the same message run one after another, in the order you give them, so their times add up." The text about the time line also says: "For calls that run at the same time, the time now is when the last of them finished." `test_clock` checks that the two lists match the code (`clock.ONE_AT_A_TIME`).

> Calls in the same message run in the order you give them:
> - These can run at the same time: searches, planning, ask_to_give_up, list_bookings, list_room_types, compute_travel_time and write_note. Calls of this kind that are next to each other start together, and together they take as long as the longest one.
> - These run one at a time: book_flight, book_hotel, book_attraction, book_car, cancel_booking and answer_offer. Each one starts when all the calls before it have finished, and the calls after it wait until it has finished.
>
> You get the results of a message only when all its calls have finished, and you cannot react to any of them before that. If a booking fails, comes back as an offer or earns a promo code, you find out only then, and any time limit it set is already running. So if you do too many things in one message without looking at the results, you may miss something.

- **No costs:** the text gives no times (decision 6). So it lists the four calls that take no time with those that can run at the same time, without saying that they take none. The timing is the same either way: a call that takes no time adds nothing to its group and does not separate other calls.
- **"Planning"** covers `plan_trip` and, in runs that have it, `plan_trips_together`. So the text names no tool that the agent does not have.
- **`finish`:** the prompt already says that it must be sent on its own.

### When a deadline is checked (agreed 2026-11-30; confirmed by the user on 2026-12-01)

A booking takes 3 minutes, so it can start before a deadline and end after it. **What counts is when the call starts**, and a call that starts exactly at the deadline is still in time. **A time limit starts when the call that sets it ends.** If that is the last call of the message, this is also when the agent finds out. Otherwise it finds out when the whole message has finished, and the limit is already running ("How calls in one message are timed" above). The same goes for promo codes, free cancellation and offers.

Example, with a 15-minute code. The booking that earns it starts at 10:39:00 and ends at 10:42:00, so the code is valid until 10:57:00. A booking with the code that starts at 10:57:00 works, although it ends at 11:00:00. One that starts at 10:57:01 fails. The thinking and writing before a call count: if the agent saw 10:56:30 in the last response and writes for 45 seconds, its first call starts at 10:57:15, too late. A booking that comes after a 2-minute search in the same message starts 2 minutes later, because it waits for the search. Another search next to it would start at the same time.

### Why the costs an agent has not seen matter for tasks

The agent is not told the costs (decision 6). Suppose it earns a code that works for a short time and wonders whether it can ask a traveller first. If it has asked before, it knows that this takes 5 minutes and can decide. If it never has, it can only guess: if asking took 1 minute there would be time, at 5 minutes there is not. Two equally good agents could then get different results only because they guessed differently, and the task would measure the guess. So when a tight time limit depends on an action, the task should give the agent a reason to do that action earlier (for example, a question to a traveller before the code is earned). Suggested, for when the tasks are built.

### Open

- **To keep in mind: thinking time depends on more than the agent.** Real seconds are decided (decision 1). The same model is faster or slower depending on the provider's load, so the same run can meet a deadline one day and miss it the next: in one recent run the speed went from 35 to 138 output tokens per second from message to message (measured over the whole model call, so also the waiting before the first token).
- **Thinking time in the solver:** it knows everything, so its plan counts only action times. Whether it should also count some thinking time is open. It is not a check that a real agent has enough time: the generator needs its own check that an agent that does not know about a code in advance can still use it in time.
- **Bookings cancelled by the provider** (built 2026-12-03, "Bookings cancelled by the provider" above): a code earned by the cancelled booking stops working and its discounts are taken back, as with any cancellation (chosen 2026-12-03, so that the whole-task solver stays the cheapest possible; the suggestion of 2026-12-01 was that discounts stay).

### What past runs show

The calls of the four different runs of 2026-11-23 and 2026-11-24 (Opus, high effort, 10 groups, with `plan_trip`; one finished, two ended in an error, one log is incomplete), with the action times above. These agents did not know about time.

The table compares three ways to time several calls in one message. **The mix is the one decided** (decision 3), with the times above. The other two columns use the times from before the mix (2 minutes per city for a search in several cities).

| | Times added up (the rule before) | **The mix (decided)** | Only the longest call of a message |
|---|---|---|---|
| Action time per run, median (range) | 1,215 min (865 to 1,246) | **756 min (477 to 847)** | 175 min (61 to 205) |
| Codes used (3 of the 18 earned): minutes after earning, without thinking time | 450, 637, 1,042 | **343, 410, 582** | 50, 80, 131 |
| Cancellations (13) within 60 / 120 minutes of the booking | 2 / 3 | **2 / 7** | 10 / 12 |

- A message had typically (median) 10 calls, and at most 40. 95 of the 133 messages with calls had both one-at-a-time calls and others. One message had 32 one-at-a-time calls.

- `plan_trip` takes 41% of the added-up time. 19 of 123 searches cost extra minutes for long result lists, 21 minutes in all.
- **Thinking and writing:** 21 to 36 minutes per run, about 3% of the added-up time. A message typically took 53 to 91 seconds (the medians of the four runs), and at most 173. In the ten Sonnet runs of 2026-11-12 (`batch_20261112_v2`, older tools and tasks) it typically took 12 to 17 seconds. So thinking time matters most for short limits, and differs a lot between models.
- **What this means for a 15-minute code** (estimated from these medians, with every action in a message of its own). To start a booking with the code after a search, a plan and a cancellation takes 9 minutes of actions and four messages: about 12.5 to 15 minutes for Opus and 10 for Sonnet. With a question to a traveller as well, it is 14 minutes of actions and five messages: about 18.5 to 21.5 minutes for Opus and 15 for Sonnet. So **an 11-minute code, suggested before thinking time counted, would be too short for Opus**, and whether a 15-minute code leaves time to ask depends on the model. Putting several calls in one message saves thinking time, and with the mix also the time of the calls that run together. These estimates do not change with the mix, because each action is in a message of its own.

### The code so far

A first version was built on 2026-12-01, before the user asked for decisions first (`clock.py`, `code_schedule.py`, changes in `booking_env.py`, `run_episode.py`, `task_solver.py`, `plan_solver.py`, `plan_tool.py`, `strings_en.py`, `tools_en.py`, `llm.py`, `episode_log.py`, `grade.py` and `search_ui`, and tests). Nothing is committed.

**It follows** decisions 1 to 16, takes time limits into account in the solver (17, see below), and reports missed deadlines (20). For decision 15, `answer_offer` checks seats, and since limited capacity was built (2026-12-01) also rooms, tickets and cars. While building it, a crash was found and fixed: accepting an offer after the booking that earned its code was cancelled ended the episode with a `KeyError`.

**Built on 2026-12-01, when the user asked for these parts** (the first three together, `list_bookings` after them):
- **Thinking and writing time** (decision 1). Every real second the model takes to reply is one second on the clock, rounded to whole seconds for each message. It passes before the first call of the message starts (`BookingEnv.think`). The clock and all deadlines are now in seconds. Chosen while building:
  - Only the attempt that gave the reply counts. Failed attempts and the waiting between them do not. For this, the `openai` package no longer retries by itself (it did so up to twice inside each of our attempts, so the time could not be told apart); `ChatLLM` still makes up to 8 attempts.
  - On the subscription (`ClaudeCodeLLM`) it is the time the command line reports for its model requests (`duration_api_ms`), without starting the program: 5.8 of 7.3 seconds in one small call, 3.8 of 4.7 in another. If that is not reported, it is the whole run's time. Requests that the command line retries by itself may be included.
  - The time to send the request and for the model to read the conversation counts too: it cannot be told apart from hidden thinking. So longer conversations can make a message take slightly longer.
  - A scripted agent takes 0 seconds unless its script says otherwise (`"seconds"`).
- **The time in every response** (decision 5). The first response to a message says how long the thinking and writing took, and every result how long its call took: `[Your thinking and writing took 45 s. This call took 3 min. Time now: 2027-03-01 11:00:15]`. The other results of the same message leave out the first sentence. The reply to a message with no tool call has it too: `[Your thinking and writing took 1 min 10 s. Time now: 2027-03-01 11:01:25]`. The prompt explains this, still without any costs. The run log, its summary and the grading report show thinking time separately.
- **Free cancellation periods** (decision 8) are no longer shown by searches, plans or the search page. The periods that the first version gave by a hash to half of the items that are not always free to cancel are gone: if they had only been hidden, a search could say "Non-refundable" for an item that could still be cancelled for free. So no item has a period unless its task sets one, and DA 6857 is only non-refundable (decision 10). The usual terms ("Free cancellation", a fee, "Non-refundable") still show.
- **`list_bookings`** (decision 7) no longer shows when a free cancellation ends, and its tool description no longer says that it does. Only the booking confirmation tells the agent.

**Built on 2026-12-01, when the user asked for all the code to work as decided:**
- **The mix** (decisions 2 and 3). `clock.batches` splits a message's calls into groups. `BookingEnv.start_call` runs each call at the group's start time, and `BookingEnv.end_batch` then moves the clock by the longest call and adds the time lines (`run_episode._do_batch`). A search in several cities takes as long as its longest city. If a call crashes the episode, the calls before it in its group are still logged.
- **The log and the grading report** give the time that really passed, so calls that ran together are not counted twice. The log also gives every tool's own time in full, and says so.
- **Codes** (decision 11). `valid_minutes` is required, and there are no single-use codes: a task that breaks either rule is refused when the booking environment or the whole-task solver loads it. `"use": "every"` in an older task is still accepted, since it means the same. The solvers have no single-use rules any more.
- **Free cancellation periods** (decision 8) are read from the task's `hidden` part. A task that has them at the top level is refused, so they are not left out without notice.
- **Offers** (decision 15). If an offered seat was taken, nothing is booked: "Not booked: seat(s) 12A (window) on GT 3446 on 2027-06-02 have been taken." If the seats are free but the flight has too few left for the group, the agent gets the same message as for a new booking. If too few of one seat type are left, the message says how many. The offer is gone either way, and the agent can try to book again.
- **The generator** makes no single-use codes. How it should choose a time limit is not decided (below), so building tasks now needs `--code-minutes N`, used for every code. It stops with an error without it.
- **Subscription runs:** the note on how to call tools (`llm.CLI_PROTOCOL`) said that calls are carried out in order, and still named the removed `send_message` tool. It now refers to the rules in the prompt.

**Because of this, the tasks in `tasks/` and `tasks_group_count/` can no longer be run:** their codes have no time limit, and some are single-use. They were not changed. Past runs can still be read and graded, and `show_task.py` still shows these tasks.

**Left, not decided or not built:** how the generator chooses time limits and free cancellation periods (18); its check that an agent that does not know about a code in advance can still use it in time; its switching-pays-off check, which still assumes that every cancellation costs its fee and that discounts are kept.


**The solver** (decision 17) has been changed, but **its checks are not finished**. `code_schedule.py` looks for an order in which every code is used in time. If there is none, `task_solver.py` branches on every change that could make it possible (`code_schedule.conflict` gives the argument that no plan is missed). Two older problems in its promo code rules were also changed: the search could go on forever if the only booking that could earn a code was one that used it (for example a code earned and used by the same airline), and when codes could only earn each other in a circle, plans that leave one of them unused were not considered.
- **Checked:** the order search agrees with trying every order on 4,000 random cases. The whole-task search agrees with trying every combination on 300 small made-up tasks (150 of each of two kinds). The old search hit a limit of 300 branches on 26 of 60 made-up tasks designed so that codes depend on each other.
- **Not checked:** a larger comparison (1,500 made-up tasks of each kind), and a check that this test notices a solver broken on purpose, were stopped before they gave a result. The check on real data for the search that never ends showed nothing: one group of the task used for it had no possible plan, so neither solver reached the problem. The last rerun of `test_plan_tool` gave no result.
- **The parts built on request** have not been run in an episode with a model yet: that waits for the tasks. Checked without a task: the clock and the time lines (also with no tool call, and exactly at a deadline); that failed attempts and waits do not count; one real `claude` call through the new code; that searches of flights, hotels and attractions show no period on the real data (226 results), nor when a period is set for a flight, and that DA 6857 is only non-refundable; the search page's flight results and code; and the log, on entries written by hand. Plans and the grading report were only checked to compile. The out-of-date tests were then updated, when the user asked (2026-12-01): `test_clock` and `test_episode` pass, and also cover thinking time (up to one second past a deadline), the time when there is no tool call, and that searches and `list_bookings` do not show a period set by the task. Both use small made-up setups and a scripted agent. In `test_plan_tool` only the text of the time line changed; it was compiled but not run, because it runs on the old tasks. Before the update, the other quick tests were run to find which were out of date, and passed: `test_booking_env`, `test_search_ui`, `test_code_schedule`, `test_unneeded` (which uses the old tasks) and `test_task_solver_codes` (the whole-task search agrees with brute force on 1,000 made-up tasks of each of two kinds). They were not run again after the change to `list_bookings`.
- **After everything was built** (2026-12-01): `test_clock` and `test_episode` were updated, run and pass. They cover which calls run together, the time lines, the example of "How calls in one message are timed" (every start and end, as in its table), the lists in the prompt, taken seats, the last seat of a flight or of a seat type, codes used many times in their time, and tasks that are refused. The generator was checked to stop without `--code-minutes`, and writes nothing then. `test_booking_env`, `test_task_solver` and `test_task_solver_codes` were updated and compiled, but **not run**, because they use made-up or old tasks: so **the solver without its single-use rules has only been compiled**. `test_plan_tool`, `test_grade` and any other test that loads the old tasks with their codes stop at loading, until there are new tasks.
- The tests of the first version used the old tasks and made-up ones. They do not show that the time rules work in the tasks they are meant for, which are still to be built.

## Cross-group preferences (user, 2026-12-01; same hotel, same flight and same visit built, except in the generator)

**The idea:** a preference that links two groups. The user's examples:
- groups 1 and 2 want to stay in the same hotel in the first 3 days of their trips;
- they want to take the same flight from X to Y;
- or something else.

**What is new about it:** every other preference is about one group's own trip. `plan_trip` plans one group at a time, and each group is graded on its own. What else links the groups is promo codes and limited capacity. A cross-group preference can only be met or broken by two groups' bookings together. The cheapest plan of each group on its own can break it, so the agent has to choose a pair of plans that fit together.

**Why it fits the booking phase:** if the second group's booking fails, the first group's booking may have to be cancelled and both groups moved. Then fees, free cancellation periods, codes and the order of bookings all matter.

### Kinds (the first two from the user, the others suggested)

| Kind | Example | Met when |
|---|---|---|
| Same hotel | the same hotel in the first 3 days of both trips | both groups have bookings in the same hotel for the nights it covers, on the same dates (decision 1) |
| Same flight | the same flight from X to Y | both have the same flight number on the same date |
| Same visit | go to the same museum together | both have the same attraction, date and time slot |
| Meeting | land in X at most 2 hours apart | the two flights' arrival times |
| Close by | hotels within 1 km of each other in X | the distance between the two hotels |
| Apart | not in the same hotel, or not on the same flight | the opposite of the first two |

Suggested: start with **same hotel** and **same flight**. Both can be checked exactly from the bookings, and both can fail when booked.

### Decided (user, 2026-12-01)

1. **"The first 3 days" means the same dates:** both groups are there together.
2. **One traveller states it, in only one of the two groups** (the user's final decision; one traveller in each group was considered the same day and dropped). No one in the other group says it, but it binds both groups.
3. **It is always hard.** It cannot be negotiated, so no one can give it up.
4. **Only pairs of groups** for now.
5. **It is graded once,** not once per group. Because it is hard, **not meeting it is a failure of the task.**
6. **A shared hotel that fits must exist** (user, 2026-12-01): at least one hotel that both groups can share and that fits all their other preferences (stars, amenities, room types and so on).

From 6 it follows that:
- **it must be possible to book it for both groups** on the shared dates, with the planned failures in place, because the preference is hard. With limited capacity, it must have enough rooms of the right types for both groups together;
- **it must fit in each group's whole trip**, not only as a hotel: budgets and travel times too. A hotel that has everything but breaks a budget does not fit;
- **the forced compromise needs care.** Every group has one negotiable preference (its target) that no bookable plan can meet (`TASK_GENERATION.md` section 8). If the target were about the shared hotel, for example its stars, no shared hotel could fit all the preferences. **Decided (user, 2026-12-03): "a constraint is never open for compromise if it is one that is shared between groups."** In these two groups, the target and every step of a compromise chain are never about what the groups share. They can be about something else, such as another city's hotel, a flight or an attraction, and giving them up, with what is asked in return, must still leave a shared choice that fits.

**The same for a shared flight and a shared visit** (user, 2026-12-03: "yes, otherwise the task will be impossible"): at least one flight (or visit) must fit both groups, with all their other preferences: flight times, seats for both groups together, budgets and the rest of each trip.

From 2 and 3 it follows that:
- the wording must name the other group (for example, in group A: "the same hotel as group B"), because the agent learns of the preference only from that one traveller's opening message, and has to apply it to both groups;
- a same-hotel wording must also say that the two groups arrive on the same day (user, 2026-12-27), since "met" needs the first nights of both trips to be the same dates: "We need to arrive on the same day as group B and stay in the same hotel as them for the first 3 nights." Changed in the 48 train and test tasks that have the link (task file and write-up) and in `src/build_light_tasks.py`; references and replays are not affected. Runs made before this (Opus on `k11111_3` and `k00001_3`, 2026-12-22) saw the old sentence;
- if the agent asks that traveller to give it up (`ask_to_give_up`), the answer is a refusal, as for every hard preference.

### Planned failures on what is shared (decided, user, 2026-12-03)

7. **Planned failures on what the two groups share** (explained again to the user on 2026-12-01). Tasks have planned failures: an item that the searches show, but that fails when it is booked. Should some of them hit the hotel or flight that the two groups would share? Example: groups A and B want the same hotel for the same 3 nights, and hotel X is the cheapest one that suits both.
   - **No such failure:** A and B both book X. The difficulty is only in finding a hotel that suits both.
   - **With one:** A books X, and then B's booking at X fails. X cannot meet the preference any more, so the agent has to cancel A's booking (perhaps with a fee, or free if it is still in time) and book both groups in another hotel, Y.

   That a fitting Y must exist is decided (6). **Decided (user, 2026-12-03): yes, in some tasks** ("that should be easy"). They are made with the shared limits (`hidden.capacity`: enough for one group but not both) or with a provider event on the shared item. Task 004 already does this: each of X-1, X-2 and X-3 is hit by a provider event.

   What the booking environment can do today: failures are the same for every group, but their effect can differ. **Seats must be shared by all groups** (decided 2026-11-25, confirmed by the user 2026-12-01): with 3 seats left, a group of 2 can book, and then 1 seat is left, so another group of 2 fails. The code does this since 2026-12-01. A room type that is gone matters only to a group that needs it, and then the group may be offered another type. A hotel can also have rooms for one group but not for both, with a limit in `hidden.capacity` (built on 2026-12-01).

**Deferred** (user, 2026-12-01, `TODO.md`): 8. whether the planning tools handle these preferences, for example with a shared row such as "same hotel" in `plan_trips_together`, or the agent combines plans itself. The whole-task solver must know the rule either way, because it gives the reference.

### Built (2026-12-01, when the user asked for the code to follow the latest decisions)

Built for **same hotel** and **same flight**. The rules are in one file, `src/cross_group.py`, which the travellers, the grader and the solver all use, so they agree on what "met" means.

- **In the task**, next to `groups` (the agent does not see the task file):

```json
"cross_group": [
  {"id": "X-1", "kind": "same hotel", "nights": 3, "groups": ["A", "B"],
   "stated_by": {"group": "A", "traveller": "Jana"},
   "wording": "We need to arrive on the same day as group B and stay in the same hotel as them for the first 3 nights."},
  {"id": "X-2", "kind": "same flight", "from": "Seoul", "to": "Chongqing", "groups": ["B", "C"],
   "stated_by": {"group": "C", "traveller": "Omar"},
   "wording": "We have to be on the same flight from Seoul to Chongqing as group B."}]
```

  It is checked when the task is loaded: two different groups; a traveller who speaks, in one of them; a wording that names the other group ("group B") and is in that traveller's opening message and in no one else's. The solver and the grader also check that flights on the route exist.
- **Met** (chosen while building): for a same hotel, the first nights with a hotel of both groups are the same dates, and one hotel covers all of them for both groups (in one booking or several). "3 days" is written as 3 nights. For a same flight, both groups have the same flight number on the same date.
- **The traveller** always refuses to give it up. Someone who did not say it, also in the other group, does not recognise it as theirs.
- **Grading** judges it once, on both groups' active bookings, also when a trip is incomplete. If it is not met, the report says that the task failed (`failed_by_cross_group` in `grade.json`). It is shown once for the whole task and mentioned in both groups' parts. The batch summary counts the tasks that failed this way. There is still no result for the whole task apart from this, so a task that did not fail this way has not necessarily passed.
- **The whole-task solver** keeps each group's own part in its plan (a first stay that is long enough, or a flight on the route). If the two groups' dates, or their hotels or flights, differ, it branches in two: both groups take the first group's choice, or neither does. Every pair of plans that meets the preference is in exactly one of the two branches, so none is lost. The answer is checked with the same rule as the grading.
- **`show_task.py`** lists these preferences.

**Same visit, built on 2026-12-03** (user: "why don't shared visits work? please fix that"): `{"kind": "same visit", "attraction": <key>, "name": ...}`. Met when both groups visit that attraction on the same date and, if it has time slots, at the same start time; a day ticket needs only the same date. In the one-group solver, the group must visit it at a time the facts allow, and the whole-task solver branches on the date and time as it does on the date of a shared hotel. Task 004's X-3 (groups A and B) is the first.

**What was checked:** there are no tasks for this yet, so only the functions were checked, on a few records written by hand: when a preference is met, the rules the solver branches on, and the two branches for all 36 pairs of 6 choices. **Not run:** the solver on a whole task, the travellers' answer, the checks when a task is loaded, and the reports. Run them on the first cross-group task.

**Not built:** decision 6 as a general check, in the generator (the question it waited for was answered on 2026-12-03; for task 004, `check_task_004.py` checks that the stored plans meet the preferences), planned failures on what is shared in the generator (7), anything in the planning tools (8), and the other kinds.

### What it changes

- **Tasks:** a list of cross-group preferences in the task, each naming its two groups and the one traveller who states it, plus its wording in that traveller's opening message.
- **Give-up requests** (`travellers.py`): this preference must be among those that traveller's quote is matched to, and it is always refused.
- **The whole-task solver:** a new link between groups (built, see above). There is no branch without it, because it is hard.
- **Grading:** a check across groups, made once (built, see above).
- **The generator (not built):** choose pairs of groups that can be in the same city on the same dates (or on the same flight), and check that plans that meet it exist for both groups, with all their other preferences and with the planned failures in place (decision 6; the forced compromise is explained there).

**Next:** the open questions were answered on 2026-12-03, and task 004 is the first task with cross-group preferences. Left: the planning tools (8) and the generator.

## Hand-built task 004 (2026-12-01, user)

`manual_tasks/task_004/` (`task_004.md` describes it; `python src/check_task_004.py` checks it): 7 groups, 4 to 8 days, in Osaka, Fukuoka and Naha; two cities from 6 days. It has compromise chains in every group, 16 codes with time limits (9 useful), and joint constraints for three pairs of groups: the same hotel, the same flight and the same visit.

**Changed on 2026-12-03** (user's answers to the first version): capacity limits for every item a stored plan uses, with five clashes; the shared visit (X-3) is now a built cross-group preference; five provider events instead of three, set up to be as disturbing as possible (every group is hit, six of them in pairs that must stay together); three codes earned only by a booking that an event cancels (user: "so that the agent knows how to respond to that"; `earned_by` can now name one item with `key`); code limits with room for an event in between; free cancellation of the knock-on visits shortened to 120 and 150 minutes; and each group's reference is the whole-task solver's answer. Extra give-ups are allowed but every unmet requirement counts (above, "Scoring"), so the reference keeps the fewest give-ups (5 per group).

Run on it (2026-12-01): the whole-task solver, the travellers' answers to all 501 requirements, and 83 bookings in the booking environment. On 2026-12-03: the provider events, `finish` with an event due, and the grader's new counts (`src/tests/test_task_004_events.py`, and a scripted episode through `run_episode.py`). **Not run on 2026-12-03, because Windows' Application Control blocked the HiGHS library (`highspy`) on this machine:** the whole-task solver with the new limits and events, so the new reference plans and best total, and the solver part of the shared-visit test. No model has been run on it.

## Built: playing a task by hand, and a demo task (2026-12-03, user)

The user asked for a page where a person solves a task with the agent's tools and gets exactly the answers the agent would get.

- **The page:** `python src/human_play.py [task.json]` (from `TravelBookingBench/`), at http://127.0.0.1:8770. The default task is the demo below. The person stands in for the model inside `run_episode.run_episode` (`HumanLLM`), so everything after the message is the agent's own code path: the system prompt, the opening message, the tools, the results, the clock, offers, codes, provider events and `finish`. The run is logged and graded like an agent's: `runs/<task>_<time>_human/` (log.md, grade.md, result.json, events.jsonl).
- **What the person sees:** the conversation as the model gets it, with the task's groups and statements on the left (with a private checklist), and a form for each tool built from its definition in `tools_en.py`. A later change to the tools needs no change to the page. Several calls can go in one message, and the page shows which run alone and which run together (`clock.ONE_AT_A_TIME`). Text outside tool calls can be sent too, and gets the same reminder. There is also a JSON mode for any call, including ones that are wrong on purpose. Clicking an ID in a result pastes it into the field last used. The page shows nothing of the hidden part: only the members' names (in the opening message) and `plan_trip`'s fields and operators (in its description) are given as suggestions.
- **Thinking time** (chosen at the start of each episode): real time, so the seconds until the message is sent count as a model's do, or paused (0 s per message, as `ScriptedLLM`).
- **Demo task:** `manual_tasks/demo_001/` (`demo_001.md`, built by `python src/build_demo_001.py`). Two groups in Osaka, 4 travellers, 3 days each, with one of each surprise: a room both groups need with one left, a sold-out hotel, an offer, a promo code, a free cancellation period, a provider cancellation and a requirement that has to be given up.
- **Checked:** `python src/tests/test_human_play.py`. The same messages, played through the page's session and through `ScriptedLLM`, give the same conversation, message by message. Over HTTP, the reference path of the demo is graded complete, with the reference cost. The page itself was also driven in headless Chrome through an episode (search, a two-call message, an offer refused by clicking its ID, `plan_trip` rows, `finish` and the grade), with no errors in the page.
- **When the page can't reach its server** (opened as a file, or the server stopped), it says so in a box with the command to start it, instead of an empty page.
- **Opening from other computers** (user, 2026-12-03): `--share` on both `human_play.py` and `task_viewer.py` (code in `src/share.py`). The server then listens on the network and prints a link with an access key (`http://<address>:<port>/?key=...`). The key is kept in a cookie after the first visit. Without the key, every request from another computer is refused; requests from this computer need none. `--key K` keeps the same key across restarts; otherwise each start makes a new one. With the viewer, other computers can look but not run the check scripts. Everyone who opens the play page plays the same episode. For computers outside the local network, run a tunnel to the port and add `--tunnel`, so the key is required from every request (a tunnel connects from this computer). Checked by `python src/tests/test_share.py` (on demo_001 and task_004).

## Agents in a harness: Claude Code, Codex, Gemini CLI (decided 2026-12-03, user; all three built; Codex and Gemini containers checked 2026-12-13, no real run in a container yet)

Asked by the user on 2026-12-03: besides `SimpleAgent` (our own loop, which sends the message list to a model), let a whole coding-agent harness be the agent: it gets the tools, the opening prompt and access to the environment, and runs in its own loop (Claude Code, and later Codex and the Gemini CLI).

### Decided (user, 2026-12-03)

1. **Prompt:** the harness keeps its own system prompt, unchanged. The benchmark's prompt is added to it, never put in its place.
2. **The harness's own tools:** all of them stay, except those that reach the internet or files outside the container (Claude Code: WebFetch and WebSearch are switched off; file tools, shell, to-do list and subagents stay).
3. **Time:** everything the harness does between two messages with benchmark tool calls counts as the agent's thinking time: its own tool calls (shell, files), subagents, compacting the conversation, its overhead.
4. **Container:** a harness agent always runs in a container (user: "better in general to run everything in a container"). This is how the isolation rule of 2026-11-12 is kept now that the harness has a shell and file tools.
5. **Order:** Claude Code first; Codex and the Gemini CLI after them.

### How it works (built for Claude Code, 2026-12-03)

**The container.** One image per CLI (the CLI and a plain Linux user; nothing from the repository). Each episode starts a fresh container with an empty working folder and removes it at the end. The CLI's login is passed in for the run only (Claude Code on the subscription: a token from `claude setup-token`, as `CLAUDE_CODE_OAUTH_TOKEN`; Codex and Gemini: their login files, mounted read-only). Network: only the model provider's API and the benchmark's tool server on this computer; everything else is blocked (an allow-list proxy), so the shell cannot reach the internet either.

**How the harness reaches the environment.** The benchmark's tools are an MCP server over HTTP, served by the episode runner on this computer, with an access key; the CLI in the container is configured with its address and nothing else. No benchmark code is copied into the container. The environment (`BookingEnv`, travellers, clock, log) stays in the runner's process, as now. The tool list is `tools_for(task)`; the results are exactly the text `SimpleAgent` gets, provider cancellation notices included.

**Adding the benchmark's prompt** (decision 1): Claude Code `--append-system-prompt-file`; Codex and Gemini CLI: their own instructions file in the empty working folder (`AGENTS.md`, `GEMINI.md`), which each harness adds to its system prompt. The date note of `ClaudeCodeLLM` (`CLI_DATE_NOTE`) is added too, since the harness's prompt shows the real date.

**Clock and the mix.** The CLI's live event stream (`--output-format stream-json` for Claude Code, `--json` for Codex, `stream-json` for Gemini) shows each assistant message with all its tool calls before they run. The runner reads it, so the benchmark calls of one message are timed together as now (`clock.batches`), and `finish` sent with other benchmark calls is rejected as now. Thinking time (decision 3): the real seconds from the moment the last benchmark result of a message went back to the CLI until the next message with benchmark calls appears. Subagents that call benchmark tools at the same time are served in the order their calls arrive.

**When the harness stops without calling finish.** The CLI's run ends when the model writes text with no tool call. The runner then resumes the same session (`--resume <session id>`, inside the same container) with the usual reminder (`text_outside_tools`, with the time), as `SimpleAgent.remind` does.

**Steps and cost.** A step is one assistant message, its own tool calls included; `max_steps` and `max_cost` stop the container. Tokens and cost per message come from the stream's usage records (Claude Code's cost is an estimate at list prices on a subscription). The log gets the same events as now (`agent_turn`, `tool_call`, `step_end`), plus the harness's own tool calls, so `log.md`, `timeline.csv` and grading need no change.

**Where it fits.** A new provider kind in `models.json` (`"harness": "claude-code"`, with the model and effort), so `run_episode.py --agent NAME` and `run_batch.py` choose it as any other model. A new agent class next to `SimpleAgent` (`HarnessAgent`) drives the container; the episode loop gains a second mode in which the harness, not the loop, decides when to call a model.

**Needed on this computer first:** no container engine is installed (no Docker, Podman or WSL, checked 2026-12-03). Docker Desktop needs WSL 2 (`wsl --install`, then Docker Desktop; both need an administrator and a restart). Codex and the Gemini CLI are not installed either; in the container they are installed in the image, not on this computer.

### Built (2026-12-03, user: "start doing what you can")

- `src/mcp_http.py`: the MCP server over HTTP (standard library; initialize, ping, tools/list, tools/call; access key).
- `src/harness_agent.py`: `run_harness_episode`, the Claude Code harness, the Docker sandbox (an internal network, the gate, limits of 4 GB, 2 CPUs and 512 processes) and `build` for the images. The images are in `src/containers/` (`claude-code/`: Node, the CLI at the version installed here, git, python3, a user `agent` and an empty `/work`; `gate/`: tinyproxy with an allow-list and socat to the tool server).
- `models.json`: provider `claude-code-harness`; models `opus-high-cc`, `sonnet-cc`, `haiku-cc`. `run_episode.py` and `run_batch.py` run them through `harness_agent.py`; `--no-container` (run_episode) is a check mode without Docker, in which the CLI has no built-in tool at all (as `ClaudeCodeLLM`). Its run folders end in `-nocontainer`; they are not results.
- The log: `agent_turn` has the harness's own calls (`harness_calls`) and, for a subagent, `parent_tool_use_id`; their results are `harness_call` events, shown in `log.md` under the step that made them. `harness_init` and `harness_run_end` record the CLI's tools, version, session and cost. The CLI's whole stream is kept as `harness_stream.jsonl`.
- What the CLI showed (2.1.334, checked 2026-12-03): it runs the MCP calls of one message one at a time, and sends each with its tool-use id (`_meta["claudecode/toolUseId"]`); with `--include-partial-messages` the stream marks the end of every message (`message_stop`) and gives its tokens (`message_delta`). So each message's benchmark calls are run together when it ends, as `clock.batches` says, and their results wait for the CLI to fetch them.
- After a stop (finish, `max_steps`, `max_cost`) the CLI gets up to 60 s to end its run, so its cost is reported; its tool calls then get "episode over". These last messages are not steps but are in the cost (2 messages in the check run below).
- Cost: with no price for the model in `model_prices.json`, the cost of each CLI run is the CLI's own figure (list prices), added when the run ends; `max_cost` is then checked only at the end of a run.

**Checked:** `python src/tests/test_harness_agent.py` (no Docker or model: a fake CLI, `src/tests/fake_harness_cli.py`, writes the CLI's stream and calls the server as the CLI does). On `demo_001`, the messages of `test_human_play.py` played through the harness and through `run_episode` with `ScriptedLLM` give the same tool results, clock, reminder and bookings; also a message with only a harness tool, a subagent's message, a call sent without its id, finish next to a harness tool (rejected), `max_steps`, and the key. A real check run of Claude Code (Haiku 5.5, `--no-container`, `demo_001`, 15 steps): 32 calls, all matched to their messages, thinking 2 to 19 s per message, offers and a failed booking handled, cost $0.032 by the CLI's estimate.

**Not done yet** (`TODO.md`): a run of Claude Code in the container. Docker is installed since 2026-12-13; Codex and the Gemini CLI are built, below.

### Codex and the Gemini CLI (built 2026-12-13, user: "for gpt and gemini, i wanted their models to be ran on a coding agent"; containers checked, no model run yet: no keys)

GPT models run in OpenAI's Codex command line and Gemini models in Google's Gemini command line, each with its maker's own API key, not through OpenRouter (user, 2026-12-13: "It might not be through open router in that case ... that is fine"). The five decisions above hold for both.

| | Codex (`codex exec --json`, 0.177.4) | Gemini CLI (`--output-format stream-json`, 0.73.0) |
|---|---|---|
| Models (`models.json`) | `codex-gpt-6.3-astra`, `codex-gpt-5` | `gemini-cli-4-carbon`, `gemini-cli-2.5-pro` |
| Login, in `src/.env` | `OPENAI_API_KEY` | `GEMINI_API_KEY` (Google AI Studio) |
| Only host allowed out | `api.openai.com` | `generativelanguage.googleapis.com` |
| Our prompt (decision 1) | `developer_instructions` in `~/.codex/config.toml` | `/work/GEMINI.md` |
| Tools switched off (decision 2) | web search (`web_search = "disabled"`), apps | `google_web_search`, `web_fetch` |
| The benchmark's tools | `[mcp_servers.tbb]`, key from the environment, marked safe to run in parallel | `mcpServers.tbb` in `~/.gemini/settings.json`, trusted |
| Resume after text with no call | `codex exec resume <thread id>` | `--resume <session id>` |
| Reasoning saved | the reasoning summaries (`model_reasoning_summary = "detailed"`) | none: the stream has no thinking, only text and calls |

The web tools must be switched off in the settings, not only blocked by the gate: both run at the maker's servers, through the one host that is allowed.

**How their streams differ from Claude Code's** (`harness_agent.py`, `_Segments`). Neither stream gives a message an id or marks its end, and the tool server gets each call without the id the stream shows. So:
- a message is what the model writes and calls until the first result of one of its calls; what it writes next starts a new message;
- a call reaching the tool server is matched to the stream by tool and arguments. It waits 0.3 s for the other calls of its message to show up, then the whole message runs as one (`clock.batches`, `finish` only alone), as for Claude Code. A call the stream does not show within 3 s, or shows with other arguments, runs on its own, once;
- tokens come once per CLI run, when it ends, and neither CLI gives a cost: the run is priced then from the model's `price` in `models.json`. So `max_cost` is checked only when a CLI run ends (a run lasts until the model writes text with no call); `max_steps` works at every message.

There is no check mode without a container for these two (`--no-container` is refused): on this computer their shell would reach the user's files.

**Checked:** `python src/tests/test_harness_codex_gemini.py` (a fake command line writes each CLI's events and calls the server without ids: the same results, clock, reminder and bookings as `run_episode` on `demo_001`; a harness-only message; `finish` next to another call; tokens and price at the end; a call sent with other arguments; `max_steps`). `python src/harness_agent.py smoke codex` and `smoke gemini`, in Docker, with no model: the tool server answers through the gate and refuses a request without the key, the model's host is reachable, `example.com` is not, there is no way out without the proxy, and each CLI lists the tool server (Gemini: "Connected").

**Not checked** (needs the keys): a real run. To confirm on the first one: the model ids `gpt-6.3-astra` and `gemini-4-carbon` (OpenRouter's names, taken to be the makers' own) and the prices copied from OpenRouter's listing; that Codex's usage in a resumed run counts only that run; that the calls of one model message reach the server within the 0.3 s; that the Gemini CLI needs no host besides the API's; the item fields of Codex's events for its own tools (read from the documentation, which shows only some).

## GLM, Kimi and Qwen in Hermes (user, 2026-12-27; built 2026-12-27)

The user (2026-12-27): "for the other models, i want to run them with hermes as the agent that runs them", then "please set up the hermes agent so i can run it like i asked using the hermes agent with the model it uses as the one we choose". This is Hermes Agent, Nous Research's open-source agent (MIT licence), not the Hermes models. It replaces the plain loop for these models. The user runs the OpenAI models separately, and may do the same with Gemini on a subscription.

**Models** (`src/models.json`, set `hermes`): `hermes-glm-5.4`, `hermes-kimi-k3`, `hermes-qwen4-max` (the strongest Qwen, user 2026-12-27), each at its maker's own API with the maker's key. Prices are those of the plain-loop entries, to be checked against the first bills.

**How to run** (from `TravelBookingBench/`, Docker running): `python src/harness_agent.py build hermes` once, `python src/harness_agent.py smoke hermes` to check without a model, then `python src/run_episode.py TASK --agent hermes-kimi-k3`, or `run_batch.py` as for any agent.

**How it works:** the five decisions of "Agents in a harness" hold. `HermesHarness` in `src/harness_agent.py`; the image and the script that runs Hermes in it are in `src/containers/hermes/`.
- Hermes's command line has no event stream, so `tbb_hermes.py` runs its Python class and writes one line per message: text, thinking text, calls with an id each, tokens, seconds.
- A fresh container, so a fresh Hermes, for every task; within a task its session goes on up to our step cap (80). Memory, skills and the search of earlier sessions are off, so nothing passes between tasks.
- It keeps the shell, files, code, the to-do list and subagents. The web, browser, media and messaging tools are off, and the gate lets through only the maker's API.
- Its own extra calls (summing up a long session) go only to the model being tested, are logged (`harness_side_call`) and count in the cost. A call to any other model is blocked.
- The version is fixed for all models: 0.19.0.

**What Hermes does by itself, left as it is:** it wraps every benchmark result in a note that it is data from an outside source, not instructions; it sums up the session when it reaches half of the model's context.

**Found in the first real run:** Kimi sent every `plan_trip` call with no constraints. Hermes adds an empty field list to objects with free fields, and Kimi then writes none. The tool list given to Hermes now says that such objects take any field (`served_tools`); a direct call to Kimi with the schema as Hermes sends it gave the constraints with this and none without it.

**Checked:** `src/tests/test_harness_hermes.py` (the real Hermes with a scripted model gives the same results, clock and bookings as `run_episode`; steps, tokens, price, reminder, step cap, subagents, tools shown), a long session with summing up, the smoke test, and Kimi on `demo_001`. **Not checked:** GLM (no key) and Qwen (next point).

**Qwen on the Token Plan (user, 2026-12-27).** The pay-as-you-go key was refused for every model (403 `AccessDenied.Unpurchased`; Qwen Cloud's docs name incomplete billing information, but the card was valid). The user bought a Qwen Cloud Token Plan (Individual, Pro) instead. The plan's policy excludes scripted, non-interactive runs, so the user asked Qwen Cloud and reports that they confirmed this benchmark is allowed (2026-12-27; keep their answer in writing). `hermes-qwen4-max` now uses the plan's address, `https://token-plan.maas.qwencloudapi.com/compatible-mode/v1`, with the plan's own key in `DASHSCOPE_API_KEY`. The plain-loop entry `qwen4-max` still has the pay-as-you-go address, so it does not work with that key. The plan is paid in credits; the cost in the logs is an estimate at pay-as-you-go prices. Not called yet.

**At a usage limit** (error 429: too many requests, or the credits are used up) Hermes waits, first 1 minute, then 10 minutes at a time, and tries again with no end; the task goes on where it was and the wait is not counted as the agent's time (`harness_waiting` in the log). This is for the main agent and its subagents, not for the call that sums up a long session. If the container itself is stopped, a Hermes task starts over: the saved replies (`replies.jsonl`) are only for models without a harness.

## Other labs' models through OpenRouter (user, 2026-12-13; built, not yet run: no key on this computer)

**Each maker's own API instead (user, 2026-12-21; built, not yet called: no keys):** OpenRouter takes a fee on every purchase of credit, so the open models are called directly. `src/models.json` has two new providers, `zai` (`https://api.z.ai/api/paas/v4`, key `ZAI_API_KEY`) and `moonshot` (`https://api.moonshot.ai/v1`, key `MOONSHOT_API_KEY`), and `glm-5.4` and `kimi-k3` now use them (model ids `glm-5.4` and `kimi-k3`); the OpenRouter entries are kept as `glm-5.4-or` and `kimi-k3-or`. Qwen stays as it was until the user decides which models. What differs from OpenRouter: the API does not report a call's cost, so each entry has a `price` (GLM $1.40 / $4.40, cached $0.26; Kimi $3 / $15, cached $0.30, per million tokens, from a search on 2026-12-21, to be checked against the first bill); no temperature is sent; `max_tokens` is 32,768; and the thinking text is sent back in the assistant message on later calls (`"replay": "reasoning_content"`, `llm.py`), as these makers' thinking models expect. To check with the first key: the model ids and addresses, that thinking is on and its text comes back, and whether a newer Kimi (a K3.1 Pro was named in the search) should be used. The OpenRouter key of 2026-12-21 was accepted but its account had no credit.

**Qwen at Alibaba's own API (user, 2026-12-27: "I want the strongest qwen"; entry made, not yet called).** `qwen4-max` in `src/models.json` is now Qwen4 Max at the `alibaba` provider (Alibaba Cloud Model Studio, `DASHSCOPE_API_KEY`, model id `qwen4-max`, which is in the model list the user's key gets), set up like `glm-5.4` and `kimi-k3`: no temperature sent, the thinking text sent back with each later call. The OpenRouter entry is kept as `qwen4-max-or`. The other Qwen entries (the sizes) are still through OpenRouter, so a run of the whole `lineup` set still needs `OPENROUTER_API_KEY`. Price $1.5 / $4.5 per million tokens, cached input 70% off, from a search on 2026-12-27, to be checked against the first bill. The connection check (`python src/models.py check qwen4-max`) was refused on 2026-12-27, as was every other model with this key: 403 `AccessDenied.Unpurchased`. The account has to be set up for paid use in Alibaba's console before the model can be called.

Asked by the user on 2026-12-13: run the agent with Gemini's best coding model and an older Gemini, OpenAI's best coding model and an older one, GLM, Kimi K3, and Qwen in several sizes; through OpenRouter; apart from the user's files.

**Changed the same day:** the GPT and Gemini models run in their makers' coding agents instead ("Codex and the Gemini CLI" above); the set `lineup` uses those. Their OpenRouter entries below stay in `models.json` for a comparison of harness against plain loop.

**How they run.** As models in the plain loop (`agent.py`, `llm.ChatLLM`), not as harnesses: each call sends OpenRouter the conversation (the benchmark's prompt, the model's own messages, the tool results) and the tool list, and nothing else. The model has no shell or file tool, so it cannot reach this computer; this is the isolation rule of 2026-11-12, kept by construction.

**The models** (`src/models.json`; ids, prices and endpoints read from OpenRouter's model list on 2026-12-13):

| Name | OpenRouter id | Why | $ per million in / out |
|---|---|---|---|
| `gemini-4-carbon` | `google/gemini-4-carbon` | Google's newest frontier model for coding (2026-11-10) | 4 / 20 |
| `gemini-2.5-pro` | `google/gemini-2.5-pro-preview` | the older Gemini (2025-06) | 1.25 / 10 |
| `gpt-6.3-astra` | `openai/gpt-6.3-astra` | OpenAI's flagship for agentic coding (2026-12-11) | 8 / 40 |
| `gpt-5` | `openai/gpt-5` | the older OpenAI model (2025-08) | 1.25 / 10 |
| `glm-5.4` | `z-ai/glm-5.4` | the newest GLM (2026-12-02); `glm-5.3` stays | 1.4 / 4.4 |
| `kimi-k3` | `moonshotai/kimi-k3` | as asked (K3.1 Pro also exists) | 3 / 15 |
| `qwen3.5-9b`, `-27b`, `-122b`, `-397b` | `qwen/qwen3.5-…` | Qwen by size, one generation, open weights | 0.1 / 0.15 to 0.39 / 2.34 |
| `qwen4-35b`, `qwen4-max` | `qwen/qwen4-35b-a3b`, `qwen/qwen4-max` | the newest Qwen, small and large | 0.06 / 0.36, 1.43 / 4.28 |

Choices that are open to change (one line each in `models.json`): Carbon and not Argon (the "flagship reasoning model" of 2026-10-13, same price) as Gemini's best; which older models; the Qwen sizes.

**Settings.** Each model is pinned to one provider, its maker's own where there is one (`qwen3.5-9b`: DeepInfra at full precision), so every call runs the same weights at the same speed; speed matters because the clock counts real reply time. Reasoning is left at each model's default (medium for Gemini and OpenAI, max for GLM and Kimi, high for Qwen4) and switched on for Qwen3.5, where it is off by default. The cost comes from OpenRouter with every call, so `--max-cost` works without a price table.

**Reasoning sent back** (`llm.py` "replay", `agent.py`): on OpenRouter, a reply's `reasoning_details` are put back unchanged on the assistant message in the conversation. Gemini and OpenAI models need them between tool calls (thought signatures, encrypted reasoning). Other APIs get nothing back, as before (DeepSeek refuses it). The readable part is logged as `reasoning`, as for every model.

**Running them.** `python src/run_lineup.py --check` tests every model of the set `lineup` with one small call; `python src/run_lineup.py --tasks TASK.json ...` runs one batch per model (`run_batch.py`, graded). Sets are in `models.json` ("sets": `lineup`, `qwen-sizes`).

**Checked:** `src/tests/test_reasoning_replay.py` (no API). **Not checked:** any real call. Needed first: `OPENROUTER_API_KEY=...` in `src/.env`, then `--check`; a pin that OpenRouter refuses shows there.

## The reference by design (user, 2026-12-06: suggested, then "go ahead with the design approach")

**Why:** on task 005 (15 groups) `task_solver.py` ran 46 hours without finding a plan for all groups. The user (2026-12-06): "if its too hard to run the solver to find the optimal solution, we can decide what it is and make sure that it is the best solution by the way we design the problem". A run means nothing without the reference (CLAUDE.md), so the reference is chosen first and the task shaped so that a short argument proves it the cheapest.

**The proof (suggested):** a floor and a plan that reaches it.
- The floor: each group's cheapest plan alone (exact, seconds per group), with every code it can use as if earned and no capacity limits. No plan for the whole task costs less than their sum.
- Each designed conflict raises the floor by a known least amount: a clash by the smaller of the two groups' losses (one of them must take its second choice); a code that cannot reach every group in time, likewise.
- If the designed reference costs exactly the floor plus those amounts, it is the cheapest; no search is needed.

**What the design must guarantee (suggested):**
1. Only the designed conflicts bind: every item outside a designed clash gets room for all groups, so it never couples groups. (The search on task 005 was stuck mostly on couplings no one planned: attraction limits shared by C and F, how many times a code can be used, the code timing of 15 groups.)
2. The designed conflicts are independent (different groups and items), so their amounts add up. The three-group clash at Osaka#144 counts as one.
3. Every useful code's best use is part of the design, and its timing is checked by replaying the reference as an agent would. A code that would help in a way not planned is made a decoy, or its earning booking is closed by an event.
4. Each group's own plan is proven as now (`check_task_00x.py`, check 3: the fewest give-ups and the chains).

**Codes that help only a little (user, 2026-12-06):** "a code can be also semi useful- give a discount on something you need, but another combination is better." Such a code is a trap: using it looks like saving, and costs more than the best plan. Ways to build one:
- the discount is on an item the group needs, but the item is dearer than another that meets the same requirements, even after the discount;
- earning it needs a booking dearer than the one the best plan makes, by more than the code saves;
- one booking takes one code: using it takes the place of a bigger code on the same booking (EASYREST12 and XKDRIVE15 on cars in Fukuoka since 2026-12-06; LOTUSNAHA12 and HAKATASTAY15 on visits in Naha);
- using it in time forces an order that loses a better code elsewhere.

It does not change the proof: the floor already counts every code as earned, and each group's exact solve picks the better combination by itself. Each trap is checked by solving the group with the trap code required (the plan must use it): that plan must cost more than the reference, by the margin chosen.

**Status:** decided (user, 2026-12-06: "go ahead with the design approach"). First on task 005 (`floor_005.py` in the build scripts; the part-by-part build was stopped).

**How it is done on task 005 (2026-12-06):** the groups fall into clusters tied by the cross-group preferences and the designed hotel and flight clashes: {A, B, H}, {C, D, M}, {E, F, G, J, K, L, N}, and I and O alone. The attraction clashes of task 004 (Osaka#74 A–C, Osaka#165 B–D, Fukuoka#118 C–F) are not used to tie clusters: a group can usually visit on another day at no cost, and if the union shows otherwise they become a design fix. Each cluster is solved exactly with task_solver's search, every code as if earned and without code timing (a relaxation); the sum is the floor. The union of the clusters' plans is checked with every rule of the task (capacity across clusters, codes earned, code uses, timing). If it breaks nothing it is the reference, proven the cheapest. Each rule it breaks is an unplanned coupling, removed by design (a limit loosened, a code's earning or target changed), recorded in `task_005.md`, and the floor and union are computed again.

## Tasks 008–013: lighter groups, take-back chains (decided 2026-12-08, user)

The user (2026-12-08): "create some with the same requirements as before, but this time, we dont need to have as many constraints- 4-5 for each person is more than enough. and, each trip is 4-5 days. I want you to build a 15 group trip like that. create different scenarios for each- some scenarios with outside cancellations (whole tasks) and some without. for all, I want there to be mutli group interactions- 2 groups that would want the same resource but one needs it more. make some scenario where initially one group doesnt want a certain resource, but after the necessary compromise, it does need it, and it would initially be full because another group would have likely already ordered it. so the best scenario would be for the agent to cancel the booking for the first group and order it for the second, because the first group has an easy alternative and the second doesnt. if they dont do that, they have to pick a different chain that is a lot less beneficial. make 3 tasks that have a few of these chains (and others as well) and also 3 tasks that have no outside cancelllations in them."

**Decided (user, 2026-12-08, answers to four questions):**
- **6 tasks of 15 groups**, every trip 4 or 5 days. Tasks 008–010 have provider cancellations; tasks 011–013 have none. **All six** have clashes (two groups want the same item, there is enough for one, and one of them needs it more) and several take-back chains, so comparing the two sets shows what the cancellations alone do.
- **Each traveller has the frame plus 4–5 preferences.** The frame is the dates, the city, the budget, and the room and pace (needed to book at all). The preferences are 4–5 of: flight time, seat, hotel stars, rating, amenity or chain, place type, a specific place, place facility, place rating, car type or car services. That is about 20 preferences per group of 4, against about 60 in tasks 004–007.
- **Chains of 3 give-ups:** two working chains, W1 and W2, and a dead end that ends in a refusal after 2 agreements. Each group is proven as before: no set of fewer give-ups works, and every set that works holds a chain.
- **The take-back chain** (the user's scenario). Group X does not want item R at first (R breaks one of X's original requirements). After the compromise of one of its chains, R is what X needs. R has room for one group only, and its cheapest user Y has most likely booked it already. Y has an easy alternative (a little dearer); X has none. The best play is to cancel Y's booking of R, book Y's alternative, and book R for X. Without that, X has to take a much worse way, of one of two kinds (user: "for some of those chains, make the alternative chain longer and more expensive. for other chains, make it just more expensive"):
  - **longer and dearer:** without R, X needs more give-ups (more requirements left unmet), and the trip also costs more;
  - **only dearer:** without R, X keeps the same give-ups, but its trip costs much more.

**Chosen when building (suggested, to confirm):**
- The same 3 cities (Osaka, Fukuoka, Naha) in October 2027, one city per trip (4–5 days), 5 groups per city, groups of 3 or 4 travellers.
- Two cross-group preferences per task (a shared hotel and a shared flight or visit), as in tasks 004–007.
- 3 take-back chains per task (one per city), and ordinary clashes where the data allows them (0–1 per task as built; see "As built").
- Tasks 008–010: 4 or 5 provider events each, every one with knock-ons written into the task (what else the hit group must cancel).
- Codes for another kind than what earns them, with time limits 1.5 times the need, plus room for an event (`CLAUDE.md`).
- **Early earners for late uses (user, 2026-12-08):** "pair early earners with late tasks on purpose. so the codes you earn from booking the things usually booked first (flights) would then be for the things you book last (attractions), with a hard time limit. and the codes you earn from the things you book last are for things you probably already ordered, like flights or hotels." So flight codes are for attraction tickets, with a limit that binds: the need counts from earning the code, as if the agent books the visits right away, so an agent that books flights for every group first and the visits last runs out of time. Codes earned by attractions or cars are for flights or hotels, which an agent working in the usual order has booked already: to use them it has to book in another order, or cancel and book again.
- The reference by design, solved per cluster (the groups tied by clashes, take-backs and shared preferences), replayed through `run_episode.py`.

### Reports after every run: promo codes and provider cancellations (user, 2026-12-08)

The user (2026-12-08): "I need a better way to track whether the right promo codes were used. it needs to be clear as day if the promo code was used for the "right" things or not. not just by the price. so with the available resources for each task, it needs to be clear to us what the right thing to book with the promo code was, and if it was done." And: "I need to know what is happeneing with the outside cancellations ... if they are able to react appropriately, cancel the other things that now no longer work but werent cancelled by the system, and then book another trip that is satisfactory. Again, this needs to be easy to track, so a report can be generated automatically after the run".

Both are written by `grade.py` after every run (`grade.json` and `grade.md`), from the task and the run's `result.json`:
- **Promo codes:** for every code, what the reference does with it (which booking earns it, and which bookings use it, in which group, and what each use saves), and for each such use what the run did: used as planned, the item booked without the code or with another code, another item booked instead, or not booked. Also the run's own uses (on what, active at the end or not, taken back), codes earned and lost (cancelled by the agent or by a provider), tries after the time limit, and bookings that could have taken an earned code that was still valid and did not. The task's write-up has the same table of planned uses.
- **Provider cancellations:** for every event, when it was set off and when it came, which bookings it cancelled, and for each group it hit: which of the group's other bookings no longer fit (written in the task for the designed knock-ons, and found on the final trip: bookings not needed, visits that no longer fit, a trip left incomplete), whether the agent cancelled them, how long after the notice and with what fees, what it booked in their place, and whether the group's final trip is complete and meets every requirement. Each event gets a verdict: handled, partly handled, or not handled.

**Built (2026-12-08):** `src/run_reports.py`, called by `grade.py`, writes `codes.md` and `cancellations.md` into every run folder, with a summary at the top of `grade.md` and the data in `grade.json` (`codes`, `provider_cancellations`). Planned code uses come from the reference plans (`reference_plan` items with `discount_code`); `python src/run_reports.py --planned <task.json>` prints the table for a task's write-up. A planned use is matched to the run's booking by group, kind, item and dates. Knock-ons are read from `knock_ons` of each provider event (task 004's single `knock_on` too), and count only for a group that lost the booking the knock-on depends on. Tested in `src/tests/test_run_reports.py` on task 007, and on the task 007 Opus run.

### As built (2026-12-08)

Scripts, all in `src/`: `light_forge.py` (one group: root, chains, fillers, proofs), `build_light_tasks.py` (stage A, the 15 groups; stage B, the design and the task file), `light_reference.py` (the reference by design, code limits from its use, the replay), `check_light_task.py` (every claim of a task checked), `light_task_md.py` (the write-up, `manual_tasks/task_0XX/task_0XX.md`, from the task file).

What the building settled (choices made on the way; to confirm with the user):
- **The take-back item is a hotel of a small chain** (2–9 hotels in the city). Amenities are each in about half the hotels, so no amenity singles out one hotel. W1's last step asks "I have to stay at a K hotel", and after W1 only R is of chain K. The holder Y is accepted only if its cheapest hotel under both its chains is such a hotel, with an alternative at most $60 dearer.
- **X's root is built around R:** requirement 1 is a stars or rating threshold R fails, and requirements 2 and 3 are amenities R has. Among the hotels that giving up requirement 1 opens, R is the only one of its chain. When only amenities of a traveller type single R out (pets, for example), the traveller who holds that requirement gets that type.
- **"Longer":** without R, X needs at least 4 give-ups, and its cheapest way with the fewest costs at least $100 more. **"Dearer":** without R, X still needs only 3 (W2), and W2 costs at least $150 (or 8%) more.
- **Ordinary clashes are hard to come by** in this data: each group's hotel requirements differ, and R (a cheap hotel) ranks first for many groups. Three ways are tried, in this order:
  1. A hotel in both groups' top 15, with the hotels ranked above it sold out (at most 12).
  2. Two groups whose travellers both stay with one small chain.
  3. An item (hotel, flight or car) in both chains' plans of two groups.

  A clash is kept only if one group loses at least $35–40 more than the other, and the reference gives the item to the group that needs it more (checked). Events never hit the groups of a designed clash, so the losses measured before the events hold.
  A group that shares a hotel or a flight with another group (a cross-group preference) never has a clash on that kind of item (2026-12-08, after task 013's first build: a flight clash of L, which flies with I, left I and L no shared flight, against the rule that a shared item fitting both groups must always exist).
- **The reference ranks plans by give-ups first, then by cost** (2026-12-08, after task 011's first build). The agent's goal is to meet as many of the original requirements as possible (user, 2026-12-03), so a plan with fewer give-ups is better at any price. In 011 a third group N also stayed at B's take-back hotel R; by cost alone the reference gave R to N and sent B the longer way (4 give-ups). Now B keeps R with 3, N moves. The floor is the cheapest among the plans with the fewest give-ups.
- **Provider events (008–010):**
  - a typhoon (every flight on a group's arrival route that day);
  - a hotel fire (the same-hotel pair's hotel, so both groups move);
  - a closed tour (a visit a group must make);
  - a withdrawn car.

  Each hits the plans an agent finds first. It never hits a take-back group or a clash group, and every hit group keeps a plan under each chain. Its knock-ons are the hit group's other bookings that no trip meeting every requirement can keep, each proven by the solver.
- **Codes:**
  - 3 earned by a flight, for visits, with a hard limit (the need is counted as if the visits were booked right after the flight);
  - 3 earned by a visit or a car, for hotels or flights (a city's return flights, or an airline);
  - 2 decoys.

  Limits are 1.5 times the need from the reference's use, plus room for an event in 008–010.

## Location preferences and per-task data (decided 2026-12-08, user)

Asked after tasks 008–013 were built with 0–1 ordinary clashes each. Clashes were rare not because the data has too few hotels but because each city has many similar ones (200 hotels per city): two groups' best hotels rarely match, and when they do both usually have a close alternative.

- **Location preferences** (user: "what about asking for a location within a city? that might help"; agreed): a new kind of hotel preference, "a hotel within N km of <place>" (an attraction), and possibly "a hotel in <area>" (each city has 4 areas of 35–70 hotels). It counts as one of a traveller's 4–5 preferences. The agent already sees each hotel's area in the search results and can check distances with the distance tool.
  - Hotels near attractions are few (Osaka: median 3, at most 9 within 2 km; Fukuoka: at most 14; Naha: at most 3), so "within 2 km of X" leaves a handful of hotels.
  - Clashes by location: two groups each want to be near the same place; among the few hotels there, the group that needs it more has its other requirements met by one only, the other group by two at about the same price. Possibly used for take-backs too.
  - Naha is thin: a larger radius (3 km) or the area preference there.
  - To build: the preference in the planner, the solver and the grader, with its wording; the builder picks landmarks with enough hotels nearby.
- **Data changes only per task** (user: "changing data only per task is ok"): where the data lacks what a design needs (a landmark with too few hotels, a hotel that is the best for two groups), the task adds or changes items in its own file, read only for that task; the shared `data/` is not changed, so no other task's references move. Each such change goes into `CHANGES_FROM_TREK.md`.
- **When:** after the current runs on tasks 008–013 (they test the take-back chains, the codes and the cancellations as built); the tasks with location clashes come as new versions.

## What a code is for: a chain, an airline, an attraction type (decided 2026-12-10, user)

**Before.** In tasks 008–013 most codes are for a kind of booking in a city: "attraction tickets in Osaka", "hotel stays in Osaka", "flights from Naha". Only two per task are for an airline. The decoys are for a city no group goes to ("hotel stays in Sapporo", "attraction tickets in Seoul"), and their names say so (`UWSAPPORO30`, `OSASEOUL20`). So the agent can tell from the confirmation alone whether a code helps, without any search. The decoys were never tried in the five runs, and that tells us nothing. (Tasks 004–007 had some codes for a hotel chain, such as Velmora or Kestrel, but most were by city as well.)

**Decided (user, 2026-12-09 and 2026-12-10):**
- A code is for a brand or type, not a city: a hotel chain, an airline, an attraction type, and so on. User: "they are supposed to be for a chain/airline/attraction type, etc."
- This holds for every code, useful ones and decoys alike. User (2026-12-10): "both decoys and regular ones should be with this type of promo code. a city wide promo code is too wide". No code is for a whole kind of booking in a city ("hotel stays in Osaka", "flights from Naha").
- The agent is told what each code can be used for. It already is, once: when the code is earned, the booking confirmation says "Promotion: you now have 25% off further attraction tickets in Osaka with promo code ESTOUR25. The code is valid for 110 minutes, until ...". A booking with a code for the wrong thing is refused with the same description ("promo code X is for ...; this is ..."). The description is the code's scope, written from `applies_to` (`booking_env._target_text`).
- A decoy must look usable: for example a chain with hotels in the groups' own cities, none of which fits any group. Only a search shows it. User: "it should be for like a chain of hotels that you find out is not offering any hotel that is relevant for you or something".

**What the data offers (checked 2026-12-10):**

| Scope | In the data | The agent sees it in |
|---|---|---|
| Hotel chain | Osaka: Kestrel 17, Halden 8, Aurelia 8, Easyrest Inn 6; Naha: Aurelia 13, Quillon 8, Halden 8; Fukuoka: Halden 9, Lotus Lane 8, Palmera 8 | the hotel results ("Brand (Chain chain)"), and the `chain` filter of `search_hotels` (added 2026-12-10) |
| Airline | the flight data | the flight results (the letters of the flight number), and the `airline` filter of `search_flights` (added 2026-12-10) |
| Attraction type | 4 types: Museum/Art Gallery, Historic Site/Landmark, Nature/Scenery/Park, Theme Park/Amusement Park (Osaka 65/51/39/36) | the attraction results, and the `type` filter of `search_attractions` |
| Car type | 9 types (Compact, Economy, Sedan, SUV, Minivan, Luxury, Convertible, EV, Wagon), 3 of each per city | the car results, and the `car_type` filter of `search_cars` |
| Car rental company | 3-5 per city from 10 invented companies, with different numbers of cars (added 2026-12-10, `build_data.py` step 13) | the car results, and the `company` filter of `search_cars` |

The car rental companies were added on 2026-12-10 (user). The searches got an airline filter and a chain filter (user, 2026-12-10: "allow a filter by airline for flights", "also, allow a filter by chain for hotels"), both built: one code or name or a list, any case; a chain matches by chain or brand name. Tokyo–Osaka alone has 95 airlines, so the airline filter matters.

**How codes would be built:**
- **Useful codes (the scope is decided, above; the rest suggested):** the use side is a chain, an airline, an attraction type or a car type, still pairing early earners with late uses, and with time limits as before. A scope may be narrowed by a city as well ("museum tickets in Osaka"), but never by a city alone (suggested). The reference's best plan uses items of that scope, so the agent must search to find which of its groups' items the code covers. One code can cover several cities.
- **The earning side:** also a chain, an airline, an attraction type or a car type, where it is now "any visit in Osaka" or "a car in Naha". The agent is not told in advance which bookings earn codes (as now).
- **Chain decoy:** a chain with several hotels in the groups' cities, but every one of them fails at least one requirement of every group in that city on its nights: stars, rating, an amenity, the room type, the area, or the budget even after the discount. Where the data has no such chain, the task changes its own copy of the chain's hotels (per-task data, above).
- **Airline decoy:** an airline that flies the groups' routes, none of whose flights fits any group: the wrong days, times, class or stops.
- **Check for a decoy:** the solver, with the code as if earned at the start and with no time limit, gives every group the same plan and cost as without it.
- **Names:** all codes are named alike, from the chain, airline or type and the percentage (`KESTREL15`, `MUSEUM20`), never from something no group needs.
- A softer kind is already an idea ("Codes that help only a little", above): the chain has a hotel that fits, but even after the discount it costs more than the best plan. That is a trap rather than a decoy, and a task may have both.

**When:** the filters are built (2026-12-10), and the codes of 008–013 are rescoped in new versions (below). Still open for the user: whether what earns a code should also be a chain, an airline or a type (suggested above; not done, so that who earns each code and when stays the same).

### New versions of 008–013 with rescoped codes (built 2026-12-10, user)

User (2026-12-10): "for the existing tasks, try to keep the same structure of chains and links with the promo codes, so that a promo code earned can be used for the same things that were supposed to be booked now. make sure it is not too obvious- it is ok for a promo code to give the promotion for several chains at once, and if it does, some should be relevant and other not ... save them in a task_0xx_new".

Built by `src/rescope_codes.py` into `manual_tasks/task_0xx_new/task_0xx_new.json` (the old tasks are kept). The groups, chains, take-backs, clashes, links, events, capacity and the reference are the same; what earns each code is the same; each code still covers every item the reference uses it on. What each kind of code becomes:

| Old code | New scope | Relevant | Not relevant |
|---|---|---|---|
| visits in a city (`…TOUR25`) | attraction types in that city | the types of the reference's visits (in every task 3 of the 4: never theme parks) | for a code the reference does not use: 2 of the 3 types at random |
| hotels in a city (`…VISIT15`) | 4–6 chains in that city | the chains of the reference's hotels | 1–2 other chains of the city |
| flights from a city (`…HOME10`) | 5–7 airlines from that city | the airlines of the reference's flights | 2–3 other airlines leaving the city, which a group could fly but the reference does not |
| one airline (`…DRIVEUW` → `…DRIVE15`) | that airline and 2 others | the airline | 2 airlines seen at the task's airports that fly none of the routes between its cities |
| decoy, hotels in Sapporo (`…SAPPORO30` → `…STAY30`) | 2 chains | none | neither has a hotel in Osaka, Naha or Fukuoka; one has hotels in the groups' home cities (Tokyo, Seoul, Shanghai, Hong Kong) |
| decoy, visits in Seoul (`…SEOUL20` → `…DRIVE20`) | 2 airlines | none | both fly from or to the task's cities, but on none of the routes between them |

- **Hotels in no chain.** Of each hotel code's 5 reference uses, 3–4 are at hotels in no chain (2–4 different hotels per task). Each is put in a chain for that task only (`data_changes` in the task file; the shared data stays as it is): one that no requirement of the task names (several travellers avoid chains), with the brand that fits its stars, and preferably a chain the city already has. `KnowledgeBase.for_task` lays a task's changes over the shared data; the environment, the solvers, the grader, the viewer and the checks all use it.
- **Why the reference stays the cheapest without solving again.** Every new scope that can reach an item a group could book lies inside the old one (same kind, same city), so no plan gets cheaper than before; every reference use is still covered, so the reference costs the same. The added airlines and the decoys reach no item on the task's routes or in its cities, and the chain a hotel is put in is named by no requirement. `rescope_codes.py` checks all of this item by item.
- **Same prices.** Price changes at booking and seat rows are drawn from the task's ID; a new version is seeded with the old ID (`seed_id`), so its reference is the same.
- **Checked:** the reference replays through `run_episode.py` exactly as before (the same total, 163 calls and 576 minutes for 008, and so on), with every planned code use applied (50–59 per task), and `check_light_task.py --quick` passes.
- **What this does not fix.** The attraction codes are by type, and the data has only four types; every reference uses three of them, so each such code covers three quarters of a city's attractions. A finer scope for visits (for example ticket sellers, like the car companies) would need the reference's 17–28 visits per code to share it, which the current references do not.
- **Three quarters is acceptable; half is preferred (user, 2026-12-10).** User: "that is fine, because it is in different times and they have to see what it fits. im ok with that. maybe go down to half (so try to use 2 out of 4 instead)". The time windows already make the agent check which visits a code fits. Codes the reference does not use already have 2 types. For the codes it does use (3 types each), going to 2 means taking out one type the reference uses. Suggested: take out the type with the fewest reference visits (in 010, 1 museum visit for ESTOUR25 and 2 historic sites for XMTOUR25; in 012, 1 museum visit for XMTOUR25; elsewhere 3–8 visits). The reference then loses those discounts, so the reference price changes. It must be built again with `light_reference.py` on the new scope, then `check_light_task.py` and the replay run again; the structure (chains, take-backs, clashes, events, what earns each code) stays. **Built (user, 2026-12-10: "stop it", then "I need it to run with the changes").** The 008_new run on the 3-type version was stopped after about 13 minutes (kept in `runs/rescoped_codes/stopped_by_user/`), and 008_new–013_new were made again with 2 types: `rescope_codes.py` leaves out, for each attraction code the first reference used, the type it used it on least, and builds the reference again with `light_reference.py` (`--three-types` still gives the 3-type version). Task 008_new: ESTOUR25 and HOTOUR25 lose historic sites (5 and 6 visits of the first reference); all 8 clusters solved exactly, the union breaks no rule, reference $26,883.00 = floor (the first reference $26,814.09, +$68.91), 44 code uses (was 50); the take-backs and the clash come out as designed; replay exact; `check_light_task.py --quick` 71 of 71. Code types left out are recorded in `hidden.rescoped.types_left_out` and in the task's write-up. Tasks 009–013 the same way, all clusters exact, every replay through, every `check_light_task.py --quick` passed:

  | Task | First reference | 2-type reference | Code uses |
  |---|---|---|---|
  | 008_new | $26,814.09 | $26,883.00 | 50 → 44 |
  | 009_new | $24,800.32 | $24,872.69 | 51 → 46 |
  | 010_new | $25,714.07 | $25,744.34 | 51 → 48 |
  | 011_new | $25,604.65 | $25,646.58 | 59 → 54 |
  | 012_new | $22,051.10 | $22,104.65 | 55 → 54 |
  | 013_new | $24,721.99 | $24,753.83 | 58 → 52 |

  For 009_new–011_new these are before the fourth traveller (next section), which changes their references again.

### Every group has 4 travellers (user, 2026-12-10; built)

User: "all groups should have 4 participants. please fix all tasks". The builder had made one plain group in five (no take-back, no shared hotel or flight) a group of 3: I in 009, G in 010, H and M in 011 (008, 012 and 013 had none). `src/add_fourth_traveller.py` adds a fourth traveller to each in the new versions, keeping everything the task was designed around:
- **The frame:** the first traveller's dates, the city, the pace, their own room (every group of 3 had a room each, so what each person pays is unchanged), and a budget $5 above the group's highest (the builder's rule).
- **4 preferences, all hard,** each a copy of a preference of another traveller of the group that neither working chain gives up (those every working plan keeps first, then the dead end's), with no seat wish. A copy of a preference every working plan keeps changes no plan, so the chains still work, the dead end stays dead, and no new set of give-ups works; the full `check_light_task.py` (check 2, every set of give-ups) proves it again.
- **The rest:** the opening messages written again with the same templates and seed (only "three" becomes "four" in the first message; the others' messages are asserted unchanged); the group's hidden plans solved again for 4 (each is the same plan for one more person: 4/3 of the cost); the limits of the items its plans use raised by what the fourth traveller adds; the designed clash 011 Osaka#144 (G and M) updated: M needs 4 rooms instead of 3 and loses $27.00 without it instead of $20.25; 4 rooms are left, enough for either group and not both, and G (loses $72.00) still needs it more. Then the reference built again with `light_reference.py`, the full check and the write-up.
- **Built and checked (2026-12-10):** every cluster solved exactly, the union breaks no rule, every replay exact, and the full `check_light_task.py` (with check 2) passed: 009_new **$25,289.29** (77 of 77 checks), 010_new **$26,077.83** (81 of 81), 011_new **$26,479.15** (68 of 68). These are the references of 009_new–011_new; 008_new, 012_new and 013_new keep their 2-type references above.
- **The builder** (`build_light_tasks.py`) now always makes groups of 4.
- Recorded in `hidden.fourth_traveller` and in the task's write-up. The old tasks 009–011 keep their groups of 3.
- Tasks 004–007 have groups of 5 (E in all four, N in 005 and 006); not changed (asked the user).

## Train and test tasks: five knobs (decided 2026-12-12, user)

The user (2026-12-12): "i want to have 25 types of tasks, which are all possible permutations of these 5 knobs ... create 2 new folders- train_tasks and test_tasks, where train tasks has 2 tasks of each kind, and train has 1. so in total, create 3 tasks of each, where each task should have 15 groups of 4 participants. the rest of the rules should be as i already mentioned." And, the same day: "run the necessary tests so that we have a reference price for all of them as well."

**The knobs.** Each is on or off in a task:

| # | Knob (the user's words) | Name in the task file | On | Off |
|---|---|---|---|---|
| 1 | "some with outside cancellations and some without" | `cancellations` | at least 3 provider events, each with its knock-ons, as in tasks 008–010 | no provider event |
| 2 | "some with take back chains and some without" | `take_back` | one take-back chain per city (3 per task), "longer" and "dearer" kinds mixed | none; the two groups are plain groups |
| 3 | "Some with cancel order to rebook with promo code" | `rebook` | 3 codes earned by what is booked late (a visit, a car) for what is booked early (a hotel chain, an airline); the reference uses at least 2 of them | no such code |
| 4 | "Some with need to share a resource and some without" | `share` | at least one clash: an item two groups both want, with room for one, that one of them needs more; the reference gives it to that group | no clash: every item has room for every group that uses it |
| 5 | "Some with a requirement of doing something together with another group and some without" | `together` | two cross-group preferences: a shared hotel and a shared flight | none |

**How many.** Five on/off knobs give 2^5 = **32** kinds, not 25. All 32 are built: 3 tasks of each, **96 tasks**, 64 in `train_tasks/` and 32 in `test_tasks/`. (Confirmed by the user, 2026-12-17: "32 is right".)

**Names.** `k<five digits>_<n>`: the digits are the knobs in the order of the table, 1 on and 0 off; `_1` and `_2` are the train tasks, `_3` the test task. `k10110_3` is the test task with cancellations, no take-backs, rebook codes, a clash and nothing done together. Each task is a folder with its task file and write-up, as in `manual_tasks/`: `train_tasks/k10110_1/k10110_1.json` and `.md`. The knobs are also in the task file (`hidden.knobs`).

**Train and test are really different** (user, 2026-12-17: "they can be used for both. we dont know how people will train on this so we want them be really be different enough. this is not learning something that should be meaningful, so change the letters if needed"). People may train or tune agents on the train tasks, so nothing about a particular train task may help on a test task. As first built, every task, train or test, was in Osaka, Fukuoka and Naha, from the same four cities: 402 of the 403 attractions the test tasks had limits for, 191 of 211 hotels and 112 of 130 flights were also in train tasks, and the letters had fixed roles (A, B, C need the take-back item, D, E, F hold it, pairs G-J, H-K, I-L, every third letter the same city).
- **Test tasks:** all 32 are built again in other cities: Bangkok, Singapore, Guangzhou, Phuket, London, Dubai, Sacramento, Salt Lake, Sapporo and Nagoya, three per task in eight sets (`TEST_WORLDS` in `src/build_knob_tasks.py`), each city with its own 3 or 4 departure cities (`TEST_CITIES`). Each set is first choice for 4 tasks, spread over the knobs, and a failed draw moves on to the next set. No city of a train task, to visit or to leave from, is among them, so no hotel, attraction, car or flight is in both. Hotel chains and airlines work in many countries and can be in both. The first 32 are kept in `test_tasks_old/`; they are not part of the benchmark.
  - Why these ten: in most of the 372 cities a hotel has about 12 amenities that tell it apart and a place about 6 facilities, against 23 and 14 in Osaka, and with the builder's rules almost no group could be built there (tried 2026-12-17 in eight sets of other cities). About 16 cities have enough hotels and places that fit.
  - Two changes for them: where most hotels have 4 stars or more (Bangkok, Singapore), a traveller may also ask for at least 4.5 or 5 (`star_limits` in `src/light_forge.py`), since 4 rules out too little; and chains put on a hotel or used as a decoy are ones that work on that city's continent (`src/rescope_codes.py` took Asian ones only). Neither changes a train task.
  - Found during the batch (2026-12-17): the first decoy code was for hotels in Sapporo, now a test city (changed there to Osaka before the codes are rescoped); and in London, Dubai, Sacramento and Salt Lake a place has only about 6 facilities, so a group there has a facility step in one of its two chains at most (`one_facility_step` in `src/build_light_tasks.py`; all 8 groups that could not be built had one in both, and all 8 build with it).
- **Letters:** drawn for every task. Test tasks (and train tasks built after this date) get them in the builder (`SHUFFLE_LETTERS`); the train tasks built before are relabelled by `src/shuffle_letters.py`, with the same groups, stock, codes and reference price, the reference replayed again. `hidden.letters` records it.
- **Done (2026-12-20):** all 32 test tasks are built in the new cities, 20 on the first draw and at most 8 draws for one task, each with a reference price equal to its floor, a replayed reference and the full checks. Checked on the finished tasks: no city (to visit or to leave from) and none of the items with a limit (3,360 in the train tasks, 5,442 in the test tasks) is in both, and no take-back hotel of a test task is in a train task. All 64 train tasks have shuffled letters. The summaries and `TASK_CREATION.md`/`.tex` describe the final 96.
- **Still the same in both:** October 2027, 15 groups, the kinds of requirements and chains, the travellers' names (one list), and the wording of the messages. These are the benchmark's rules and style.

**Everything else is as in tasks 008–013 in their new versions** ("the rest of the rules should be as i already mentioned"):
- 15 groups of 4 travellers, 5 in each of three cities (train: Osaka, Fukuoka and Naha; test: other cities, see "Train and test are really different"), one city per trip, 4 or 5 days in October 2027;
- every traveller the frame plus 4–5 preferences; chains of 3 give-ups (W1, W2 and a dead end);
- every item has a limit, shared by the groups;
- in every task, whatever the knobs: 3 codes earned by a flight for visits (early for late, with a limit that binds; the reference uses at least 2), and 2 decoys that only a search rules out;
- codes are for hotel chains, airlines and 2 of the 4 attraction types, never for a whole city; code time limits are 1.5 times the need, plus room for an event where there are events;
- a code never discounts the kind of booking that earns it;
- the reference by design: each cluster solved exactly, the union checked, replayed through `run_episode.py` and graded.

**What a knob does not switch off (chosen when building; to confirm).**
- **Take-backs and clashes are separate knobs,** although a take-back is also two groups after one hotel. With `share` off and `take_back` on, the only contested items are the take-back hotels. With `take_back` off and `share` on, the only contested items are the clashes.
- **A shared hotel or flight is not a clash.** With `together` on and `share` off, the shared item has room for both groups.
- **`rebook` on does not force a cancellation in the reference.** The reference books in the order that earns the code first (a visit, then the hotel with the code), so it pays no fee. An agent that books hotels and flights first, as agents usually do, has to cancel one and book it again to get the discount; that is what the knob tests. The run's code report (`codes.md`) shows whether it did.
- **Every task is drawn on its own:** its own groups, travellers, chains and sold-out items, from its own random start, so no train task shares a group with a test task. They all use the same three cities and the same data.

**Built (2026-12-12):** `src/build_knob_tasks.py`. For each task, each step a process of its own:
1. stages A and B of `build_light_tasks.py` with the knobs (new switches `KNOBS`, `SALT`, `TASK_ID`, `TASK_PATH`; with `KNOBS` unset it builds 008–013 exactly as before);
2. `light_reference.py`: the reference by design, the code limits, the replay;
3. `rescope_codes.py --file`: codes for chains, airlines and 2 of the 4 attraction types, the decoys; the reference built again and replayed. The task keeps its name (it is not a new version of a task that was run);
4. `check_light_task.py`, all of it, with a new check 0 for the knobs: what is on is there and is part of the reference, what is off is absent, every group has 4 travellers;
5. `light_task_md.py`: the write-up, which says which knobs are on.

**Found and fixed on the first task (`k11111_3`, 2026-12-13 and 14):**
- **A group broken by the other groups' sold-out items.** All 15 groups were built, and one no longer passed its proof in the final world. The build now takes that group out and builds it again in the world of all the others (with the other group of its take-back, since X is built around Y's hotel), up to 4 rounds, instead of drawing the whole task again.
- **A shared flight with seats for one group.** The limits came from each group's own cheapest plans. The cheapest flight the two "together" groups could share was in only one of those plans, so it got that group's 4 seats and a few more: 7 seats for 8 travellers. The shared item had become a clash nobody designed, and the exact solve of that cluster did not end in 30 minutes. Now every hotel (same hotel) or flight (same flight) in the plans of one group of a pair also counts what the other group would take, so what two groups share always has room for both. Only for tasks built with knobs; 008–013 are as they were.
- **Branching on a shared flight** (`light_reference.py`, `Relaxed.cross_clash`): when the two groups are on different flights of the same date, one child for every flight of the route that both must take, instead of two children (this flight, or not this flight), which rule out one flight at a time. Still exact: every way to share a flight is in one of the children.
- **The computer went to sleep** 2 minutes into the first build, for 3.5 hours. `build_knob_tasks.py one` and `all` now keep it awake while they run (it ends with the process; closing the lid may still put it to sleep).
- **Result:** `k11111_3` passed 89 of 89 checks; reference $26,692.62, equal to its floor; the replay went through (162 calls, 573 minutes on the clock). About 15–20 minutes of machine time for one task.

A task is kept only if every check passes. When a step fails (a group that cannot be built, no clash found, fewer than 3 events, a code the reference does not use), the task is drawn again from another start (`salt`, up to 20 tries); the draw that passed is recorded in `hidden.built_by`. `python src/build_knob_tasks.py report` writes `docs/KNOB_TASKS_BUILD.md` from the task files: every task with its knobs, what it holds, its reference price, the replay, and the hotels put in a chain for that task only.

**Found and fixed during the batch (2026-12-14):** `k00101_3` took 376 minutes, 5 hours 44 minutes of them after its floor was found. The time went to `code_schedule.py`, the search for an order of the bookings that fits the code limits, called three times for the reference. It tried the bookings that start more codes before those that use a code already running (two codes with 20 uses each ran out, and it went back over a very large number of orders). It now tries the most urgent first: the bookings whose code runs out soonest, then those that start more codes. On that task the search went from about an hour to under a second. Still exact: only the order of trying changed (`src/tests/test_code_schedule.py`: the same as brute force on 4,000 random sets).

**Several tasks at once (2026-12-17, user):** `build_knob_tasks.py all <work folder> --jobs N` builds N tasks at the same time (3 since 2026-12-17). One task alone left most of the processor idle. Memory is the limit, about 0.75 GB a worker, so the tasks share 20 workers (`BUILD_WORKERS`, 14 for a task built alone). The builds call no model. The draws per task went from 5 to 10 (2026-12-16) and to 20 (2026-12-17), because `k11011_1` passed only on its eighth and `k01010_2` failed ten; a task with 5 or more failed draws is built after the others.

**Adding a resource for one task (decided 2026-12-14, user):** a task may get a hotel, or any other resource (a flight, an attraction, a car), added to its own data when the build needs it. Not built yet: `data_changes` can only change an item that exists (`knowledge_base.py`, `for_task`), so adding one needs a new kind of entry there. The two draws it would have saved so far, both of `k01001_3`: groups left with no plan after 4 repair rounds, and a take-back holder whose way without the hotel cost $196.62 more (at most $60). Until it is built, such a draw is drawn again.

## Still open

Only what is not settled yet. Details of the deferred items are in `TODO.md`.

**Planner tool for the agent** (see "Planner tool for the agent"):

- The constraint language (`TODO.md`).
- Whether a stay in one city may switch hotels (the solver keeps one hotel per city stay).

**Data and tasks:**

- Discount offers: exact rules (thresholds, sizes). Settled on 2026-12-01: no single-use codes; every code is limited in time and can be used any number of times in that time.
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

### Codex subscription recovery

Run the 32 test files once with GPT-6.3 Astra and once with GPT-6 Luna, in separate sequential batches. Use ChatGPT sign-in in the isolated Codex container, medium reasoning and the existing 80-step cap. No train tasks or API keys.

On a Codex usage limit, keep the Python episode, tool server, gateway and container alive. Wait 600 seconds between attempts without a deadline. Resume the same thread with the logged neutral input `Continue.` because Codex saves the prompt and completed tool results. Before any thread exists, retry the opening instead. Ignore unfinished assistant fragments. Preserve completed steps, bookings and thinking time, excluding waits and repeated attempts that only return a limit. Other errors still end the episode. A running worker retries automatically. After worker loss, relaunch the same queue to recover the verified checkpoint.

Verification used Codex CLI 0.177.4 against a local stub in a container with external networking disabled. After a synthetic HTTP 429, the resumed request contained the original input, one tool call, its output and the new continuation. No real subscription-limit trace was available to confirm the fallback matcher. The fake Codex regression covers two consecutive limits, a partial tool message, a pre-thread error and a terminal non-limit error. The subscription setup and separate batch commands are in [CODEX_SUBSCRIPTION.md](CODEX_SUBSCRIPTION.md).

### Checkpoint integrity for the Codex test batches

Before applying a step the runner marks the state in progress. Once the tool results arrive it checks the saved session and commits the runner state, usage, clock, bookings, agreements, thread and working files together. When restoring, pause for review if the saved state is inconsistent or a step was only partly committed. Resuming completed steps must never execute those calls again. Keep finished results and grade them without generating another attempt. Recovery can influence subsequent model behavior through the neutral continuation, and the in-flight generation is not reproducible. Disclose restored episodes in analysis. See [Codex recovery instructions](CODEX_SUBSCRIPTION.md).

The integration test uses Codex with a scripted local Responses service and a demo fixture. The test starts with three parallel searches. It then edits a working file and makes a booking. The runner is killed after each of these three committed boundaries. Each restart uses a fresh Python process and new containers. Compare the final clock, booking records, calls and results, step count and grade to an uninterrupted control with fixed thinking times.

**First Astra launch, k00000_3.** The first step returned three search_attractions results and no bookings. The live checkpoint validator could not confirm that the thread and all tool results matched. The queue stopped before grading. The event and stream logs are preserved. The initial implementation discarded the candidate container archive when validation failed, so this attempt has no verified continuation. The updated implementation keeps a rejected candidate separately for inspection, without using it for automatic recovery. No score should be assigned to this infrastructure failure. Any replacement run must be recorded as a new attempt.

**Backup failure handling.** The first live failure occurred inside the first step's snapshot validation, not during a comparison across restarts. The failed archive was unavailable for diagnosis. The original test exercised only successful writes. In the revised test a scripted service drives the actual Codex CLI, with the first two captures forced to fail. The CLI must stay in the same live turn, catch up on the next valid snapshot and give the same outcomes as the uninterrupted control. The guard invalidates the old snapshot before actions so that process loss during a gap cannot silently replay those actions. The compatibility check uses the benchmark dependency tree, task, prompts, data, tool definitions, model and limits. Environmental notices in a session, unrelated Python files, comments, working directories, temporary directories and time zones are not reasons to discard progress.

**Astra restart, k00000_3, attempt 2.** The user authorized a fresh attempt after the ungraded infrastructure failure. The initial run directory, checkpoint and launcher log are archived under the private checkpoint directory in audit/astra-k00000_3-attempt-1. The replacement starts from the original task with no state from attempt 1. The queue runs each test task serially, with all Astra grades required before Luna starts.

**Superseding subscription protocol.** The user discarded the 80-step results. Both models now start fresh on all 32 test tasks, Astra first. The serial launcher sets no step limit and a $250 estimated cost stop per task using the same Astra reference rates for both models. Codex session token counts are cumulative, so resuming a thread does not add the same tokens twice. The stop takes effect when the usage update arrives. Subscription billing and rate windows are independent. Prior attempts and checkpoints are excluded from the active directories.

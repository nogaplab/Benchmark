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
| Fields in a user's table | Budget; cities (include, exclude); trip length and dates; flight times; hotel stars; hotel rating; hotel amenities; attraction types; specific attractions (include, exclude); attraction facilities; attraction rating (added 2026-11-10); car and car services; seats and rooms. A field can hold several constraints, each of its own kind, for example "must visit attraction A" (hard), "must visit attraction B" (hard), "does not want attraction C" (soft). Every field except seats and rooms is checked directly against TREK's records. There is no field for fixed appointments during the trip (such as a work meeting at a set time): trips are not built around them (decided 2026-10-27). Constraints on sharing rooms ("shares a double room with Tomáš", "no shared bed") belong to the "seats and rooms" field (decided 2026-10-27). |
| Empty fields | An empty field means the user has no preference for that thing. It adds and takes away nothing in the score. If the agent asks about it, the user says they don't mind. |
| How users state their constraints | Hard and soft are easy to tell apart from the wording ("I need…" against "I'd like…"). Hard and hard-but-negotiable sound the same on purpose: the agent can only tell them apart by asking, and should ask only when a compromise is actually needed. (Changed 2026-10-22; before, the wording was meant to make every kind obvious.) |
| Budget | Per person, in each user's own table. It is the group total divided by the number of travellers (confirmed 2026-10-22), even when people stay in different room types, for example one person alone in a cheaper single room (confirmed 2026-10-27). |
| Splitting the group (changed 2026-10-22) | Not allowed in the first version: the whole group does everything together, so the plan has one schedule for everyone. Splitting is to be added in a later version, after more discussion (`TODO.md`). |

## Tasks

| Topic | Decision |
|---|---|
| What the agent knows at the start | Similar to GroupTravelBench: the request (cities, number of days, number of people) and some context (such as the departure city). Everything else comes from the chat. Instead of a fixed departure date, the task gives a date window; users' tables can narrow it ("must be back by the 16th"). The trip length is fixed, TREK's 3, 6 or 9 days, and the window is wider so the trip can move inside it (a 3-day trip gets about a week); some groups get two windows to choose from (decided 2026-11-02). |
| No impossible tasks | TREK's impossible tasks (refuse and name the cause) are replaced by compromises. Every task has a solution once some soft constraints are given up. Not every compromise will be accepted, and the agent must find out which ones the users are willing to make. |
| Solvability | When a task is built, it is checked that a booked plan exists that keeps every hard constraint of every user once the needed soft ones are given up, against the data and the booking failures. In the first version, two users must never hold contradicting hard constraints (one must visit attraction A, another refuses it, both hard), since the group cannot split. |
| At least one soft constraint cannot be met (decided 2026-11-02) | In every task, at least one soft constraint is impossible to meet together with all the others: every way of booking a plan that meets all constraints runs into booking failures, so the agent has to give something up to succeed. How the task builder guarantees and checks this is proposed under "How tasks are built". |
| Number of tasks and similar groups (decided 2026-11-02) | About 200 tasks, each with three groups (600 groups, from TREK's 625 group starting points). The three groups of a task should have similar requests (for example a shared city, overlapping dates, a shared airline or hotel chain), so that searching for one group can turn up something relevant to another. Tasks are made by a generic, deterministic generator; the plan, including the users and their preference tables, is in `TravelBookingBench/TASK_GENERATION.md`. |
| No repeated tasks | Every task is different from every other: no two tasks share the same departure city, cities in the same order, trip length and number of travellers. This applies to reordered and replacement tasks too. |

### Several groups in one task (decided 2026-10-25)

Every task (episode) holds three groups, each with its own users, preference tables and trip, and each in its own separate chat; users of different groups never see each other. There are no single-group tasks. The agent's goal is to complete the bookings for all of them.

The groups do not compete for the same rooms or seats. What connects them are booking discounts across seemingly unrelated trips (decided 2026-10-25):

- **Airline discounts:** booking flights with an airline for one group gives a discount on that airline's flights for another group in the same task. The airline is the code at the start of TREK's flight numbers ("QX 4655"); TREK has 676 of them, each with about 160 flights spread around the world.
- **Hotel chain discounts:** a stay at a hotel of a chain for one group gives a discount at that chain's hotels for another group. TREK's hotels have no chains, so the booking layer adds them: some hotels in different cities get a shared brand.

This is what the change tests: whether the agent notices a booking opportunity in a trip that looks unrelated, and takes advantage of it.

How discounts work (decided 2026-10-25):

- **Where the agent learns about them** (changed 2026-11-03): only after booking. Searches show no offers. When a booking qualifies for a promotion, its confirmation says so, with the code: "You now have 20% off further stays at Pearl hotels with promo code PEARL20." The promotion can be for the same business (an airline, a hotel chain) or a different one (a booking with an airline giving a discount at a hotel chain). (Before: a "special offer" field in the search results.)
- **How long an offer lasts** depends on the offer (decided 2026-10-27): some apply to every booking after the first ("further Pearl stays are 20% off"), some to a single booking only ("your next CU booking is 40% off"). With a single-use offer, the agent has to choose which group gets it.
- **How they are applied:** with the promo code in a later booking request, so grading can see that the agent used that specific discount.
- **Scoring:** using a discount that came from one group's trip while booking for another group earns a bonus, so it raises the score. The size of the bonus is not decided.
- **Switching pays off** (decided 2026-11-03): a promotion earned by one group can make a different plan for another group better than the one already booked, even after paying the cancellation fees of the bookings that have to be cancelled. The task generator builds such cases on purpose (`TravelBookingBench/TASK_GENERATION.md`, step 5).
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
| Price changes at booking (changed 2026-11-02) | Some bookings meet a price change: nothing is booked yet, and the response gives the new price and asks whether to book at it ("The price changed to $302.54 per ticket (was $252.12). Book at the new price?"). The agent answers on the spot with `answer_offer(offer_id, accept)`, the same tool as for a missing room or seat type: yes books exactly what was asked at the new price; no books nothing. How often and how much (decided 2026-11-02): on 10% of bookings, always an increase, of 10–30%. (Earlier versions: a plain failure where the agent books again; before that, a hold with `confirm_price_change`.) |
| Failures (changed 2026-11-02) | Random (seeded) and tailored to each task. Some items are simply unavailable (not every hotel has rooms left). The booking failures that matter come from the forced compromise: in each group, every item that meets a target constraint together with everything else fails when booked (see "How tasks are built"). The earlier "2 interruptions per group on items the agent is likely to pick" is dropped and replaced by this. Other unavailable items: 5% of item-dates, sprinkled by hash (decided 2026-11-10, see "Built: task generator"). |
| Attraction tickets (decided 2026-10-22) | Availability must be sensible and is set per task: some days are available and others not, and not for every attraction. Some attractions are simply unavailable because they are too popular. |
| Attraction time slots (decided 2026-10-27, rule 2026-10-29) | TREK has none. A slot starts every visit length, rounded to whole hours, from opening time, as long as the visit ends by closing. Theme parks have no slots: they are booked as a day ticket for a date (2026-10-29). The booking layer decides which dates and times are available, per task. |
| Attraction opening hours (decided 2026-10-27) | An attraction ticket can only be booked for a time slot within the attraction's opening hours. `book_attraction` returns an error if the agent asks for a time outside them ("Alhambra of Madrid is open 08:30–20:00"), and nothing is booked. Doing so should cost a penalty in scoring (`TODO.md`). |
| Hotel check-in and check-out times (decided 2026-10-27) | Not used. TREK has none, and none are added. |
| Rental cars (decided 2026-10-22) | Availability is set per task too, after the task is made (see "How tasks are built"). |
| Travel time between bookings (decided 2026-10-27) | The booked plan is checked for enough time to get from one place to the next: an attraction cannot be booked for the moment the group lands, and two attractions in different places cannot be booked back to back without time to travel between them. The check uses TREK's travel-time function (`compute_travel_time`: the straight-line distance between the two places, then the faster of road and air travel), which the agent can also call, changed in our copy `TravelBookingBench/travel_time.py` (decided 2026-10-27): road time is 15 minutes plus 1 minute per km, with a 15-minute minimum instead of TREK's 45; the group needs 1 hour at the airport after landing before travelling on; and it must be at the airport 2 hours before a flight departs. A simple simulation, not a model of real travel. Still open: what a violation costs (the plan fails, or points are lost). Hotel check-in times are not checked; opening hours are enforced by the booking tool instead (see "Attraction opening hours"). |
| Order of search results (decided 2026-10-29) | The agent can ask for an order with `sort_by`. If it does not, the default is: flights by price on the date searched, hotels by rating then price, attractions by rating. Cars by price. Results are never in an arbitrary order. |
| Hotel chains (decided 2026-10-29) | Invented, since TREK has none. About half of all hotels are in a chain; the rest stay standalone. The chains need not follow one rule: some are always luxurious, some always cheap (like "Inn" chains), and some have several levels of hotels, luxurious and cheaper. |
| Agent loop (decided 2026-10-27) | Built the same way as GroupTravelBench's: plain chat messages to the users (with `@Name` to ask one user), users answering in turn or passing, and tools through native function calling, which users never see. Changed for three chats (decided 2026-10-29): the agent writes with `send_message(chat, text, mention)`, choosing the chat and optionally one user to @; all three chats are live, and a user's message reaches the agent as soon as it is sent. No `switch_chat`. |
| Agent tools (decided 2026-10-22) | The agent writes to the users with `send_message` (see "Agent loop"). Search tools: `search_flights`, `search_hotels`, `search_attractions`, `search_cars`. Booking tools, one per kind: `book_flight`, `book_hotel`, `book_attraction`, `book_car`. Every booking names its group, and a car booking can be for more than one car. Also `cancel_booking`, `list_bookings`, and `finish`, which is how the agent says it is done. TREK's two free tools are kept: `compute_travel_time` (travel time between two places) and `write_note`. `write_note` is a notepad: the agent calls it with a short text (for example "Flight out: GT 3446, 10 May 10:29, $61 · Lisbon hotel: Pearl Suites, twin rooms · Lena: no shared bed"), and the note stays in the conversation so the agent can re-read it later, for example when deciding what to book. It changes nothing in the world, books nothing and is not graded; it only helps the agent keep track over a long episode. In TREK it is free, meaning it does not count toward the limit on tool calls. The full arguments and responses are drafted in `TravelBookingBench/TOOLS.md` (2026-10-27). |
| Traveller names in bookings (decided 2026-10-22) | A flight booking names which traveller gets which seat, and a hotel booking names which travellers sleep in which room, so that seat and room constraints can be graded per user. |
| End of an episode (decided 2026-10-22) | When the agent says it is done (its bookings are then reviewed) or when it reaches a turn limit, whichever comes first. The turn limit is one limit for the whole task, not one per chat; for now there is none, and a sensible number is to be picked later (`TODO.md`, 2026-10-29). Only `send_message` writes to a chat; other text the agent writes reaches no user. |
| Cancellation fees | Car bookings are always freely cancellable, as in the real world (2026-10-29). Hotels (2026-10-29): some chains, the more expensive hotels and 2-star hotels have a cancellation fee of 10% of the price of the stay or the price of the first night, whichever is cheaper, at most $100 per room (changed 2026-11-03); all other hotels have free cancellation. Flights (2026-10-29): at random, 30% free, 40% a fee of 10% of the price, 30% non-refundable. Attraction tickets (2026-10-29): a fee of 20% of the ticket price. The $100 cap applies to hotels only; flights and attractions keep their own rules (10% fee or non-refundable; 20% fee), with no cap (decided by the user, 2026-11-10). Three kinds of booking: free cancellation, cancellation with a fee, and non-refundable (decided 2026-10-22: the booking can still be cancelled, but nothing is refunded, so the whole price counts toward the budget). Shown in the search results next to the price ("free cancellation", "cancellation fee: $40", "non-refundable"), and repeated in the booking confirmation. Which items carry which kind, and how large the fees are, is still open (`TODO.md`). |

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

Built on 2026-10-29 in `TravelBookingBench/build_data.py` and `TravelBookingBench/pricing.py`: airline codes, consistent amenity names, seat layouts, hotel areas and usual prices that follow the stars, prices by date for hotels, flights, attraction tickets and cars, room types, and hotel chains. How each was done is in `TravelBookingBench/CHANGES_FROM_TREK.md`.

Steps to a first test batch (2026-11-03): 1. planner, 2. task generator on about 10 tasks, 3. booking environment, 4. group chats, 5. agent side, 6. simple grading report, 7. readable log, 8. pilot. Steps 3, 4 and 5 were built first (user, 2026-11-03), see below.

## Built: booking environment, group chats, episode loop (2026-11-03)

Files in `TravelBookingBench/`: `knowledge_base.py` (data access and item IDs), `booking_env.py` (every tool of `TOOLS.md` except `send_message`, and the task's world state), `group_chat.py` (chats and user simulators), `tools_en.py` (tool definitions for the agent), `strings_en.py` (every text the agent or the users see), `llm.py` (a client for any OpenAI-compatible API, and a scripted stand-in for tests), `run_episode.py` (the loop; since 2026-11-10 the agent itself is in `agent.py` and the log in `episode_log.py`, see "Built: simple agent and readable log"). Tests: `tests/test_booking_env.py` (every booking path) and `tests/test_episode.py` (the loop with scripted models). Both pass. No language model has been run yet: models and API access are still open (`TODO.md`).

Group chats (user, 2026-11-03): set up like GroupTravelBench. Each user is a language model. On every call it gets its own preference table and the whole history of its chat, including the message just written to it, and answers as that user. It sees its own earlier messages as its own and everyone else's as "Name: text", the same as GroupTravelBench's `build_user_messages`. The user prompt is GroupTravelBench's, in English and adapted:
- the three kinds: hard refuses; hard-but-negotiable sounds hard but agrees when asked; soft sounds like a wish and agrees when asked;
- the reveal flags (`opening`, `relevant`, `asked`);
- no restaurants;
- the agreement marker `[agree: <constraint id>]`, which is removed from the chat and recorded.

Documents (2026-11-05):
- `TravelBookingBench/DATA.md` describes every column of the data and what each search shows.
- `TravelBookingBench/WORLD_STATE.md` describes what is known behind the scenes about what can and cannot be booked in a task.

Fixed on 2026-11-05: flight seat limits ("2 seats left", "1 window seat left") now count only the booking group's own seats. Before, they counted all groups' seats, which went against "groups do not compete".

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
  - "any" gets an aisle, window or middle seat, in that order;
  - when a seat type runs short, the offer uses the nearest type: window and aisle for each other, then middle.
- **Room type gone:** the offer is the room type that fits the same guests with the fewest spare beds, closest in price.
- **Attractions:**
  - a start time given for a theme park is an invalid request;
  - a time inside the opening hours that is not a slot start is an invalid request, with the slots listed; the opening-hours error is only for times outside the opening hours.
- **Attraction search order:** by rating, then price, as decided. TREK's attractions had no rating, so one was invented (decided by the user, 2026-11-10; `build_data.py` step 10): 1 to 5 with one decimal, like review sites, centred near 4.4 and a little higher with more facilities. Search shows it, sorts by it by default, and filters by a minimum.

## Built: task generator and planner, first version (2026-11-10)

`TravelBookingBench/generate_tasks.py` builds tasks (`python generate_tasks.py --tasks 10`). It writes `tasks/task_001.json` and so on, plus `tasks/summary.csv` (one row per group) and `tasks/build_log.txt`.

`TravelBookingBench/planner.py` holds the pieces the generator and the future grader share:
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
- **Opening messages from a template** (decided by the user, 2026-11-10; replaces "written by a language model"). The template is `strings_en.OPENING`. The first chatting user opens with the trip, then up to two more users follow, each giving their `opening` constraints. A check makes sure every `opening` constraint is in its user's message and no other constraint is.
- **Other failures**, sprinkled at random (above).
- **Daily pace** (asked by the user, 2026-11-10: "1 attraction a day may be too little"). Every group says how full its days should be, so the agent has to work out how many attractions fit in a day from their visit lengths, slots and the travel between them. Relaxed: 2–4 hours of visits; moderate: 4–6 hours; busy: 7 hours or more. Checked on every day without a flight. The first chatting user says it in the opening message ("On the days we're not flying, keep us busy most of the day: at least seven hours of visits."). Defaults chosen while building, confirmed by the user on 2026-11-10: the hour ranges; soft 80%, hard-but-negotiable 20%; arrival and departure days are free. The planner now fills those days (`planner.fill_days`); in the batch, golden and reference plans have 1–14 attractions (mean 5).
- **Attraction rating as a preference** (asked by the user, 2026-11-10): "every place we visit in city C rated at least X", X from 4.0 to 4.7, chosen so 25–60% of the city's attractions meet it. Soft or hard-but-negotiable, like hotel rating. Can be a shared preference, with a looser value. Not a target. Sorting attractions by rating was already in `search_attractions` (the default).
- **Fixed:** golden items are now matched by kind and key. A hotel and a car can share a key such as `Auckland#9`.

**Not yet in it:**
- the budget as the target (budgets already appear as constraints, set so the golden and best plans fit).

Young children (under 13) travel and are booked, but don't take part in the chat (`chats: false`).

## Built: simple agent and readable log (2026-11-10)

Step 7 of the steps to a first test batch. Asked by the user on 2026-11-10: a simple agent with no harness, which gets the task and solves it with the tools, and a readable log of everything it did, with the money spent over time and the number of actions.

**The agent** (`TravelBookingBench/agent.py`, `SimpleAgent`) is the plain function-calling loop that was already in `run_episode.py`, moved into its own class:
- it holds one conversation and sends all of it, with the tools, on every step;
- no planner, no summarising of old turns, no retries of its own; `write_note` is its only notepad;
- the model's thinking is logged but not sent back to it, because some APIs refuse it in the history.

The episode loop drives it with four calls (`start`, `act`, `observe`, `remind`). An agent with a harness can later replace it by offering the same four calls.

**Cost** (`TravelBookingBench/llm_costs.py`). Every model call is timed and its tokens are counted: input, cached input, output and reasoning. Calls are counted separately for the agent and for the user simulators, since the users are not the agent's cost. Where a call's price comes from:
1. the cost the API reports itself (OpenRouter does);
2. else the model's price per million tokens, from `TravelBookingBench/model_prices.json` or from `--agent-price` / `--user-price`;
3. else the cost is left unknown and shown as unknown, never as $0.

No prices are built in, since they change. They are filled in for the models chosen (`TODO.md`).

**Safety stops:** besides the 300 model calls, an optional `--max-cost` stops the episode once the API cost so far (agent and users together) reaches it. A model or tool error stops the episode but keeps its log.

**What a run writes** (`TravelBookingBench/episode_log.py`). Each run gets a folder `runs/<task>_<time>_<agent model>/` holding:
- `events.jsonl`: every event, written as it happens, so a stopped or crashed run keeps its log;
- `log.md`: the readable log, rebuilt from the events at any time with `python episode_log.py <run folder>`;
- `timeline.csv`: one row per step;
- `result.json`: the bookings, chats, full conversation and summary numbers.

While the episode runs, a short line per event is printed (turn off with `--quiet`).

**What the readable log shows:**
- **Header:** models, start time, why and when the episode ended, the safety limits, and the API cost and tokens for the agent and for the users.
- **Summary:**
  - tool calls (all, and without the free tools `write_note` and `compute_travel_time`), at most how many in one step, and how many exactly repeated an earlier call;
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

Tested in `tests/test_episode.py` with scripted models: made-up token counts at a made-up price, the cost stop, and an error in the middle of an episode. Not yet run with a real model (models and API access are still open, `TODO.md`).

## Built: model choice, grading report, batch runner (2026-11-10)

Asked by the user on 2026-11-10, toward the first test batch (steps 6 and 8).

**Choosing the models per run** (`TravelBookingBench/models.json`, `models.py`):
- `models.json` lists providers (an OpenAI-compatible address and the environment variable with the key: OpenAI, OpenRouter, Anthropic, Google, DeepSeek, a local server) and named models (for now the three Claude models).
- A run names its models: `--agent NAME --users NAME`. NAME is a named model, or `PROVIDER:MODEL_ID` for any model of a listed provider. Optional per model: temperature, max_tokens, extra parameters, and a price.
- Keys come from the environment or from `TravelBookingBench/.env`, which `.gitignore` leaves out of git.
- `python models.py list` shows the models and which keys are set. `python models.py check NAME` makes one small call with a tool, to test the key, the model id and tool calling.
- The `openai` package is installed.

**Grading report** (`TravelBookingBench/grade.py`; the user's rule, 2026-11-10: for now only successes and failures, points decided later):
- **Per group:** every constraint, met or broken, with its user, kind and reveal; whether the user agreed in the chat to give it up; whether it is the target; whether the reference plan meets it.
- **Plan checks:** whether the booked plan is a complete trip, and its travel-time problems.
- **Budgets:** judged on what each person paid in the end, cancellation fees included.
- **Counted for the whole run, to be scored later:** attempts outside opening hours, invalid calls, unavailable bookings met, offers accepted and declined, cancellations, promo codes used (and whether another group earned them).
- **Output:** `grade.md` and `grade.json` in the run folder.
- **Test:** `tests/test_grade.py` books every group's reference plan through the tools, and the report matches the reference constraint by constraint.

**Batch runner** (`TravelBookingBench/run_batch.py`):
- Runs a list of tasks one after another with the chosen models, and grades each run.
- Writes `summary.csv` (one row per group) and `summary.md` into a batch folder.
- A cost cap per task, `--max-cost`, default $5. The cap counts only calls with a known cost, so the batch warns before starting when a model has no price.
- A task that fails to run is recorded and the batch goes on. `--resume` runs only the tasks with no result yet.

**Task view** (`TravelBookingBench/show_task.py`): writes a readable `.md` next to a task file. It shows:
- what the agent sees: the requests and opening messages;
- the people and every constraint, with kind, reveal and wording;
- the conflicts and shared preferences;
- the target and its golden items, and the sprinkled failures;
- the promotions, with the switch case;
- the reference plan, day by day.

Reviewed with the user on 2026-11-12 (task_001): kept as they are: amenity wording without an article ("a hotel with gym"), attraction-rating wishes held by several users of one group, early or late visit times picked by the planner, free attractions from TREK's data, and two users opening with the same lead-in.

## Still open

Only what is not settled yet. Details of the deferred items are in `TODO.md`.

**Data and tasks:**

- Discount offers: exact rules (thresholds, sizes, every booking after the first or a single booking).
- How three of TREK's starting points are grouped into one task so that they share offers.
- How many unavailable items each group gets: for now the target's 2 to 4 golden items plus 5% of item-dates sprinkled at random (2026-11-10); whether to raise it, or vary it with difficulty, is in `TODO.md`.
- Task generator: first version built 2026-11-10; what it leaves out is listed under "Built: task generator".
- How difficulty is measured (`TODO.md`).
- Limit on failures before a viable plan (decided by the user, 2026-11-08: there must be a limit; details in `TravelBookingBench/TASK_GENERATION.md` section 8, point 6). Numbers decided by the user on 2026-11-10: at least 2 and at most 4 failures in each of the three groups (6 to 12 per task), for a scripted agent that starts from the golden plan and replans after each failure. Built that way (2026-11-10): 2 to 4 golden items per group, all blocked; the sprinkled failures never touch a golden plan, so they do not change the count. Failure replies name only the dates asked for, as real booking sites do, never the whole blocked range (decided by the user, 2026-11-10); retries of a blocked item on other dates are the agent's own choice and do not count against the limit.

**Scoring** (set aside for now, `TODO.md`):

- How the hard-but-negotiable kind is scored.
- The size of the bonus for cross-group discounts.
- The penalty for trying to book an attraction outside its opening hours.
- What a travel-time violation costs.
- Whether the process counts, not only the final booked plan.

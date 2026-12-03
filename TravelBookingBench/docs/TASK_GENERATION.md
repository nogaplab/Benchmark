# Task generation: full plan

About 200 tasks, each with three groups (needs to be calibrated via testing), are generated: generic, rule-based and deterministic. It follows every decision in `BOOKING_LAYER_PLAN.md`.

Contents:

1. Numbers and sources
2. What a task contains
3. Step 1: three starting points per task
4. Step 2: the trip of each group (shared by its users)
5. Step 3: the people
6. Step 4: the preference tables
7. Step 5: links between the three groups
8. Step 6: availability, the forced compromise and price changes
9. Step 7: opening messages
10. Checks
11. Output format
12. Defaults to confirm

## 1. Numbers and sources

- 200 tasks × 3 groups = 600 groups. (needs to be recalibrated)
- Source: TREK's 625 starting points with 2 to 5 travellers (`data/trek_queries.csv`): departure city, cities, trip length (3, 6 or 9 days; since 2026-11-12, user, at least 6: one-city trips are stretched from 3 to 6 days), number of travellers (plus one since 2026-11-12, user: groups of 3 to 6; a family of 6 is two parents, two children and two grandparents, who share a double because a family room holds 4), and TREK's traveller types for the party. The 175 single-traveller tasks are not used.
- Data: everything in `data/` (built by `build_data.py`); prices by date from `pricing.py`; travel times from `travel_time.py`.
- Determinism: every random choice comes from a hash of a fixed seed and what is being chosen (task, group, user, field), so the whole set rebuilds identically. Changing one rule changes only what depends on it.

## 2. What a task contains

| Part | Seen by | Content |
|---|---|---|
| Three groups | the agent sees each group's request; each user sees their own table | trip, people, preference tables, opening messages |
| One world state | nobody directly | availability, failures, price changes and offers for every item the three groups can use |
| Reference results | only the grader | the forced-compromise targets, a reference plan per group, the check results |

The three groups share one world: if a hotel is sold out on 8 June, it is sold out for every group in the task. Groups do not compete: a booking by one group does not use up anything another group needs. (Changed by the user on 2026-11-25 and 2026-12-01: every item has a limit, the generator sets the numbers, which it does not do yet, the groups share what is left, which the booking environment does since 2026-12-01, and some tasks have deliberate clashes over the last unit; `BOOKING_LAYER_PLAN.md`, "Limited capacity, and groups compete for it".)

## 3. Step 1: three starting points per task

**Relatedness of two starting points** (points):

| Link | Points |
|---|---|
| A city in common (the same city searched for both) | 5 per shared city |
| Cities in the same country | 2 |
| Cities on the same continent | 1 |
| An airline that flies a leg of both trips | 2 |
| A hotel chain present in a city of each trip | 1 |

**Forming tasks:** start from the starting point with the fewest possible partners; add the two partners that maximise the total points of the triple; remove all three; repeat until 200 tasks exist. Every task must contain at least one shared city or one airline or chain that two groups can both use (otherwise its offers in step 5 would be impossible); a triple that fails this is not formed.

**Routes:** a starting point with a leg that has no direct flight gets its cities reordered so every leg has one (decided); if no order works, it is skipped.

## 4. Step 2: the trip of each group (shared by its users)

These belong to the group, not to a user. No user constraint may contradict them; users may only narrow them.

| Item | Rule |
|---|---|
| Departure city | TREK's |
| Cities | TREK's, in any order (since 2026-11-19, user: the order is built from the constraints; before, TREK's order after reordering if needed) |
| Trip length | TREK's 3, 6 or 9 days, fixed and stated exactly (decided 2026-11-02) |
| Nights per city | the agent decides, at least one per city; the reference plan splits them in whichever way is cheapest (since 2026-11-19; before, as evenly as possible) |
| Period of the task | one month per task, spread so that across the 200 tasks every month, weekends, the holiday weeks, summer peak and off-season all occur |
| Date window | per group, inside the period, wide enough to move the trip around (decided 2026-11-02): trip length + 4 days, so a 3-day trip gets a week, a 6-day trip 10 days, a 9-day trip 13 days (default). Some groups (default 20%) get two separate windows to choose from instead, for example "either 3–9 May or 17–23 May". |
| Overlap | groups that share a city get windows that overlap by at least the stay in that city, so their searches cover the same dates (default: always) |
| What the agent is told | as in GroupTravelBench: a short request with the number of people, departure city, cities, trip length and date window |

## 5. Step 3: the people

**Group type**, drawn by group size:

| Size | Possible types (default weights) |
|---|---|
| 2 | couple 50%, friends 30%, colleagues 10%, parent and adult child 10% |
| 3 | family 40%, friends 40%, colleagues 20% |
| 4 | family 50%, friends 35%, colleagues 15% |
| 5 | family (with grandparent) 45%, friends 40%, colleagues 15% |

**Members and roles** by group type:

| Group type | Members |
|---|---|
| Couple | two partners |
| Family | two parents (or one), children (at least one under 12 in half the families), a grandparent in families of 5 |
| Parent and adult child | parent, adult child |
| Friends | all adults; two of them may be a couple |
| Colleagues | all adults, one team lead |

**Names:** from a fixed list of first names from many countries, chosen by seed; no two users in a task share a name.

**Room sharing** (this produces room constraints in step 4): couples and the parents share a double; young children share with their parents (family room, or a double plus a single); adult friends share twins or take singles; colleagues take singles; a grandparent takes a single.

**User types** (who cares about what): every user gets one or two types.

- TREK's traveller types of the starting point are handed to individual users (at most one TREK type per user, spread over the group); a type that only makes sense for one user goes to the most fitting member (elderly → grandparent, with children → a parent).
- Users who received no TREK type get a general type.

The 13 TREK types (from TREK's facility tables, with our amenity names) and the general types:

| User type | Hotel | Attraction | Car | Other typical constraints |
|---|---|---|---|---|
| With children | Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms | Family restrooms, Nursing rooms | Child seats, Child locks | family room |
| Road trip | Parking, 24-hour front desk, EV charging for electric vehicles | Parking | Roadside emergency support | a car every day of the trip |
| Elderly | Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options | Wheelchair rental, Benches/rest areas | Advanced driving assistance systems | own room; no departure before 08:00 |
| Business | High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine | High-speed Wi-Fi | Free Wi-Fi | own room |
| With pets | Pet-friendly, Pet rest area, Pet beds, Durable floors | Pet-friendly, Pet water stations, Pet rest area | Pet-friendly, Pet seat belts | |
| Nightlife | 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs | Night markets, Bar, Evening shows | Late pick-up service | no departure before 10:00 |
| Accessibility needs (TREK: disabled traveler) | Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage | Ramps, Elevators, Wheelchair rental, Accessible restrooms | Wheelchair space, Hand controls, Accessible car | |
| Fast-paced budget | Communal kitchens, Laundry, Lockers | City passes, Luggage storage, Self-guided tours | — | budget; many attractions |
| Couples trip | Bathtubs/jacuzzis, Scenic rooms, Spa | Scenic spots, Sunset cruises, Special couples experiences | — | double room together |
| Safety-conscious woman (TREK: solo women) | Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors | Group tours, Security | Women-only car, Airport safe waiting areas | own room |
| Luxury | Spa, Gym, Premium bedding, Bar; stars | Private tours, Skip the line passes, VIP exclusive events | First-class car, Chauffeured car, Guide/driver package | high stars, high rating, high attraction rating |
| Foodie | — | Food markets, Tasting tours | — | |
| Photography | Scenic rooms, Sunrise calls, Photography services/packages | Photo spots, Guided photo tours, Charging stations | Remote shoots | window seat |
| Budget-minded (general) | — | — | — | budget; no stars wish |
| Comfort seeker (general) | — | — | — | stars, rating, attraction rating |
| Culture lover (general) | — | museums, historic sites | — | specific attractions, attraction rating |
| Outdoors (general) | — | nature/parks | — | |
| Early bird (general) | — | — | — | wants to arrive early: no departure after a set time |
| Easy-going (general) | — | — | — | few constraints |

("Free Wi-Fi" is now in every hotel, so it is never a hotel constraint.)


## 6. Step 4: the preference tables

What a table must respect (decided, `BOOKING_LAYER_PLAN.md`): separate constraints, each hard, soft or hard-but-negotiable by an explicit field; one constraint per thing (no "middle ground" as two lines); a field may hold several constraints on different things; empty field = no preference; per-person budget; the group does not split, so two users never hold contradicting hard constraints; no fixed appointments; no restaurants (only attractions); constraints only narrow the group's trip (departure city, cities, date window), never contradict it; the trip length (6 or 9 days since 2026-11-12; 3, 6 or 9 before) is fixed and never a user constraint.

### 6.1 Field catalogue

Every constraint is one row: `field`, `operator`, `value`, `kind`. Fields marked "group" narrow the group's trip; all others are personal wishes or needs that the booked plan must meet for the whole group (the group does not split).

| Field | Checked against (booked plan) | Operators | How the value is set |
|---|---|---|---|
| Budget | total cost ÷ number of people (cancellation fees and unused bookings included) | ≤ amount | from the reference cost (6.4) |
| Dates (group) | first and last day of the trip | starts on or after; back by; only window 1 / only window 2 (for groups with two windows) | inside the window, leaving at least one possible start date |
| Cities (group) | cities booked | must include; skip | only among the group's cities; "skip" only for trips with 2–3 cities and never the first one |
| Pace (group) | hours of attraction visits on every day without a flight (the days strictly inside a hotel stay; arrival and departure days are not checked) | relaxed: 2–4 h (one or two visits); moderate: 4–6 h; busy: 7 h or more | every group has one (asked by the user, 2026-11-10; built the same day). Relaxed 30%, moderate 40%, busy 30%; with elderly, young children or accessibility needs 50/40/10; fast-paced budget 10/30/60. Held by the first chatting user, always said in the opening message; soft 80%, hard-but-negotiable 20%. A relaxed or moderate group never gets a theme-park constraint (6–8 h visits) |
| Flight times | departure time of every flight | not before; not after | a time that 30–70% of the route's flights meet |
| Seat | the seat booked for that user | window; aisle | — |
| Hotel stars | stars of every hotel | at least | a value that 25–60% of each city's hotels meet |
| Hotel rating | rating of every hotel | at least | same rule |
| Hotel amenities | amenities of every hotel | must have X | from the user's type |
| Hotel chain | chain (or brand) of every hotel | stays with chain X; avoids chain X (`planner.record_check`, built 2026-11-24; never generated before) | rare (default 5% of users); only chains present in the group's cities |
| Room | the room the user sleeps in | own room; twin (no shared bed); double with Y; family room with Y | from step 3 room sharing |
| Attraction types | types of attractions booked | at least one of type T; none of type T | the four TREK types |
| Specific attractions | attractions booked | must visit A; won't visit A | real attractions in the group's cities, open on enough days |
| Attraction facilities | facilities of every attraction booked | must have X | from the user's type |
| Attraction rating | rating (1–5) of every attraction booked in city C | at least | 4.0–4.7, a value that 25–60% of the city's attractions meet. Asked by the user, 2026-11-10; built the same day. Any user may get it; luxury, comfort seekers and culture lovers more often |
| Car | cars booked | needs a car (in city C or every day); car type; at least N seats | from the user's type and group size |
| Car services | services of every car booked | must have X | from the user's type |

A field can hold several constraints on different things (must visit A, must visit B, won't visit C). There is never more than one constraint on the same thing ("one constraint per thing", decided).

Since 2026-11-24 (user; not built yet), every speaking traveller has a constraint on every field of this table (6.3). The table's shares ("rare (default 5% of users)" for chains, "every group has one" pace held by one user, cars only from the user's type) then apply only to the tasks built before.

### 6.2 Selectivity

A numeric value is never picked freely: it is set by how many options it leaves in the data for that city or route over the group's dates. Defaults: a single constraint leaves 25–60% of the options; a type's amenity list is used only if at least 10% of the city's hotels have it. This keeps every constraint meaningful (never trivial, never impossible by itself) and is the main dial for difficulty.

### 6.3 How many constraints and which fields

**Every traveller has a constraint on every field (user, 2026-11-24; decided, not built yet: the tasks in `tasks/` and `tasks_group_count/` still follow the rule below it).** Every traveller who speaks in the request (every adult, and children of 13 or more) has at least one constraint on each field of the catalogue in 6.1, so about 17 per traveller instead of 1–6. The task must be hard but still solvable.

- **Personal fields** (budget, flight times, seat, hotel stars, hotel rating, hotel amenities, hotel chain, room, attraction types, specific attractions, attraction facilities, attraction rating, car, car services): one constraint or more each, for every speaking traveller. So every traveller has a budget (before: 1–2 per group), every group books a car (before: only groups with a car-related type), and every traveller has a seat, a chain and a room constraint. The type still picks the value where it has one (an elderly traveller's amenities are elevators and grab bars; a road-trip traveller's car is every day). Otherwise the value is picked by selectivity (6.2), for example an amenity that at least 10% of the city's hotels have.
- **Group fields** (dates, cities, pace): every speaking traveller holds one too, and the values must leave at least one trip they all allow: date constraints that overlap, a city to skip only where no one must include it, and the same pace (relaxed, moderate and busy barely overlap).
- **Bundles, and wishes scoped to one city** (user, 2026-11-24): hotel amenities, attraction facilities and car services come in fixed bundles (3 of 12 per hotel, 1–3 of 13 per attraction, 3 of 10 per car), so four travellers each wanting one from a different bundle leave almost nothing. Two remedies, both used: (1) more items in the group's cities (`build_data.py` step 11, `CHANGES_FROM_TREK.md`); (2) some personal wishes hold in one city only ("In Salt Lake, every attraction must have ramps"; the `city` scope the planner already reads). Travellers may also want things from the same bundle, or a name that is in two bundles (Elevators: elderly and accessibility).
- **A field that cannot apply stays empty:** for example skipping a city on a one-city trip. These are the only empty fields.
- **The group does not split:** two hard constraints of different travellers on a shared thing must not contradict (one needs chain X, another refuses it). Seats and rooms are each person's own, so one traveller's window seat and another's aisle seat do not clash. Two travellers may hold different constraints on the same thing (one needs 3 stars, another 4); the stricter one binds.
- **Hard but solvable:** with so many constraints, 6.2's rule (each value leaves 25–60% of the options) can no longer be applied to each constraint on its own, or the group's constraints together would leave nothing. Values are drawn one after another, each set against the options that still meet every constraint drawn before it in the group. The checks of section 10 are unchanged: the group's hard constraints together must still leave a golden plan, and check (b) must still find a bookable reference plan once a negotiable constraint is given up. A task is hard when few plans meet everything; how few, and how it is measured, is to be settled while building (`TODO.md`, difficulty).
- **Unchanged:** the kinds (6.5: needs hard; everything else hard 80%, negotiable 20%), every constraint stated up front and worded as a must (6.6), one constraint per thing for each traveller.

To settle while building: how a shared preference (section 7) is planted when the later group's traveller already has a constraint on that field (made stricter instead of added?); the cap asked in return (6.5) must be below every cap the user has, and now every user has a budget; opening messages become much longer.

**Before 2026-11-24** (the rule in the current tasks):

- Per user, by type (default): easy-going 1–2; most types 3–5; luxury, accessibility, with children 4–6.
- A type's own fields are drawn first (needs before wants), then general fields (budget, flight times, seat, attractions) to reach the number.
- Every field not drawn stays empty: the user has no preference there, says "I don't mind" if asked, and it scores nothing.
- Typical empty fields: seats for most users; car for groups with no car-related type; chain almost always.

### 6.4 Values that depend on the whole group

- **Reference cost:** the planner (section 10) finds the cheapest plan that meets every hard constraint of the group; its cost per person is the reference.
- **Budgets:** not every user has one (default: 1 or 2 users per group; from 2026-11-24, every speaking traveller has one, 6.3, not built yet). A hard budget is set 0–5% above the user's share of the dearest golden or best available plan; a hard-but-negotiable or soft one 0–3% above (user, 2026-11-12: much closer to the best plan; it was 15–40% and 0–10%). Two budgets that come out equal are made $10 apart. Different users get different budgets.
- **Shared items:** "must visit A" from one user and "won't visit A" from another can never both be hard (the group does not split).

### 6.5 Kinds: hard or negotiable (since 2026-11-19, user; `PREFERENCE_RULES.md`)

| Constraint is | Kind |
|---|---|
| a need: accessibility, children's safety, pets, a grandparent's own room, room sharing, group dates, a car where needed | always hard |
| anything else | hard 80%, negotiable 20% (`NEGOTIABLE_SHARE`) |
| the forced-compromise target (section 8) | always negotiable |

In the 10 tasks of 2026-11-19: 419 hard, 120 negotiable (22%, targets included). Every negotiable constraint has an `in_return` demand, what its user asks for when giving it up (`PREFERENCE_RULES.md` rule 3): for a budget, a cap 10–25% higher; otherwise, half each, a cap on the user's own share (0–3% above their share in the best plan without the constraint, and lower than every cap they already have) or another wish (hotel rating or stars in a city, a must-visit attraction or an attraction type in a city with full days, a seat) that the best plan without the constraint does not meet but a bookable plan can. In the 10 tasks: 57 caps, 57 wishes, 6 higher caps.

Before 2026-11-19 there were three kinds: needs hard; strong wishes (budget, stars, a must-visit attraction, flight times) hard 40%, hard-but-negotiable 30%, soft 30%; nice-to-haves soft 80%, hard-but-negotiable 20%.

### 6.6 How and when users state their constraints

- **Wording** (since 2026-11-19): every constraint is worded as a must ("I need a hotel with an elevator", "we have to be back by the 16th"); hard and negotiable sound the same. Before, soft ones sounded like wishes ("I'd like a window seat").
- **When** (since 2026-11-19): every constraint is said in its user's opening message (section 9); `reveal` is always `opening`. Before, each constraint had a reveal flag: `opening` 30%, `relevant` 50% (said when the topic came up in the chat), `asked` 20% (only when the agent asked).
- **Compromise answers** (since 2026-11-19 scripted, `travellers.py`): asked with `ask_to_give_up` to give a constraint up, a user refuses a hard one, and agrees to a negotiable one, saying its `in_return` demand, which then has to be met as well. Before, a language-model user agreed for soft and hard-but-negotiable constraints and refused for hard ones.

### 6.7 Deliberate conflicts inside a group

Each group gets at least 2 conflicts (default), picked from:

| Conflict | Example |
|---|---|
| Budget against comfort | one user's budget against another's stars or rating |
| Budget against needs | a tight budget against accessibility or family rooms, which only some hotels have |
| Time against price | "no departure before 10:00" when the cheap flights leave early |
| Taste against taste | one user must visit a theme park, another wants no theme parks (at most one of the two hard) |
| Wish against availability | the forced-compromise target (step 6) |

The target constraint is always part of one conflict.

**As built (2026-11-10):** every group has the target ("wish against availability") and at least one conflict between two users, found among the drawn constraints or planted. Conflicts are tensions that the golden plans still meet:
- budget against comfort: a user's stars, rating or amenity makes the cheapest hotel at least 15% more expensive, against another user's budget;
- budget against needs: the same, for a hard amenity;
- time against price: a user's flight time rules out the cheapest flight on a leg, against another user's budget.

In a group with only one chatting user, the conflict is between that user's wish and their own budget. Taste against taste is left out (chosen while building): "a theme park" against "no theme parks" cannot both be met, so no golden plan could exist. The task records the conflicts per group under `hidden.groups.<id>.conflicts`.

## 7. Step 5: links between the three groups

- **Shared preferences:** for every city shared by two groups, plant at least one similar constraint in both groups for that city (default), for example both need a hotel with elevators in Vienna, or both want a museum there. Their searches then return the same hotels and attractions, so what the agent learns for one group (prices, failures, offers) is relevant to the other. As built (2026-11-10): one of the earlier group's constraints there is copied to a user of the later group: an attraction type, stars, a hotel or attraction rating, or an amenity that is not a need. Stars and ratings may be looser. A target is never copied. Recorded under `shared_preferences`.
- **Promotions** (decided rules: the promo code appears only in the confirmation of a booking that earns it, never in searches; it can be for the same business or a different one; since 2026-12-01 every code is limited in time, can be used any number of times in that time, and none is single-use (before: some for every later booking, some for one booking only); using one earned by another group's booking earns a bonus):
  - at least one per task earned by booking an airline that flies a leg of one group, giving a discount the other groups can use (on that airline, or on a hotel chain in their cities);
  - at least one per task earned by a stay at a hotel chain, giving a discount that another group can use;
  - the earning booking is one a sensible plan would make (so a good agent actually receives the code).
  - discount 15–40% (default). Every code gets a time limit, set per task; no single-use codes (user, 2026-12-01; built: the generator gives every code the limit of `--code-minutes`, which is required until how to choose it per task is decided).
- An offer must be usable by an agent that meets every hard constraint (check (d) in section 10).
- **Switching pays off, even after cancellation fees** (decided 2026-11-03). A promotion earned by one group can make a *different* plan for another group better than the one that group already booked: another hotel, another airline, another route through the dates. The generator builds this so that switching is the best move:
  1. Take each group's best plan without promotions (the plan a good agent books before it has any codes).
  2. Pick the promotion so that, for another group, a different plan that uses it is better: it costs less **after adding the cancellation fees of every booking that has to be cancelled**, and it meets the users' constraints at least as well (for example it now keeps a soft budget that was broken before).
  3. Set the discount and the cancellation terms of the bookings to be cancelled so that this holds with a margin (default: at least 5% of the group's trip cost). Bookings that would have to be cancelled are never non-refundable.
  4. Check with the planner: for that group, the best plan given the earlier bookings and the promotion is the switched plan, and keeping the first plan is worse.
  This rewards an agent that, after earning a code, re-examines plans it already booked. (Whether every task has such a case: default yes, at least one per task.)

  **As built (2026-11-10; the user's rule that day: the discount only has to be larger than the cancellation fee, which replaces the 5% margin of point 3):** the promotion applies to an item another group's best plan would book, or to an item as good in the same slot: same constraints met, and for a flight the same timing for the plan's attractions. Cancelling that booking (never a non-refundable one) and rebooking with the code then costs less, fee included, and the discount is larger than the fee. At least one per task; recorded in the promotion as `switch`. Changed by the user on 2026-11-12: only 60% of tasks have such a switch (exactly 6 of every 10 task numbers, chosen at random). The other 40% still have their promotions, but none makes switching pay off for any group: a discount does not always make the trip better.

## 8. Step 6: availability, the forced compromise and price changes

**Golden plans** (decided by the user, 2026-11-10): for every group the constraints are drawn so that 2 to 4 golden plans exist, and all of them fail when booked. A golden plan meets every constraint of the group. Golden plans are counted by the items of the target constraint: plans that differ only in that item (another hotel that also meets everything) count separately, while the other parts of the plan may vary freely and do not multiply the count (user's choice, 2026-11-10). The best plan that can be booked breaks one soft constraint; which one does not matter for now (user, 2026-11-10), and in practice it is the target. Since 2026-11-19 the target is negotiable: the generator checks that no bookable plan meets every constraint, and the reference plan is the best bookable plan that gives up the target and meets what its user asks in return (it breaks only the target, checked). This replaces the counting of point 6 below: the failures an agent meets from a golden plan are the 2 to 4 golden items, and the other unavailable items of point 4 are sprinkled only where they cannot hit a golden plan or the best available plan (see point 4).


For each group:

1. **Target:** pick one constraint (soft, sometimes hard-but-negotiable; decided; as built, soft until 2026-11-19 and negotiable since), about one kind of booking only, and part of a conflict. Eligible: hotel stars, rating, amenity, chain; flight times; seats; attraction type or specific attraction; car type or service; budget.
2. **Block:** every item that meets the target together with all other constraints on that kind of booking fails when booked, on every date the trip could use: sold out, or (for room and seat types) only an offer of a different type (the agent can accept or refuse it). For a budget target: the cheap items are blocked so that the cheapest plan meeting everything else costs more than the budget.
3. **Keep a way out:** items meeting everything except the target stay bookable.
4. **Other unavailable items:** **Other failures, sprinkled at random** (decided by the user, 2026-11-10; built the same day): every item a group may search (flights on its legs, hotels and attractions in its cities, cars in the cities where it needs one) is unavailable on a given date with probability 5%, decided by a hash of the task, the item and the date. So the same item and date fail in every run and for every group. A third of the unavailable flights have "only 1 seat left" instead of being sold out. Never blocked: the items of a golden plan on the dates that plan uses, and the earlier groups' best available plans. The best available plan is found with these failures in place, so it still breaks only one soft constraint, and a scripted agent that starts from the golden plans still meets exactly 2 to 4 failures. An agent that picks other items than the planner meets more; those come from its own choices. A second scripted agent books the best available plan in full, to check it can be booked.

   **Plausible picks made unavailable** (asked by the user on 2026-11-12, to make the world more like the real one; built the same day): random failures mostly hit items no agent would choose, so on top of them, for every hotel and flight of the group's best available plan, the generator takes the alternatives a reasonable agent would try in that slot: the same city and stay or the same leg and day, the group's hard constraints met, ranked by the planner (soft constraints met, then price). Of the top 6, 2 chosen by a hash are made unavailable (3 since later on 2026-11-12, user: block more): a hotel on one night of the stay, a flight on that day (sold out, or for a third of them "only 1 seat left"). The best plan's own items, the golden plans and earlier groups' plans stay open, and the generator checks that the best available plan keeps its score. Stored per group as `plausible_blocked` and merged into the task's `blocked`. In the 10 tasks of 2026-11-12: 3 to 14 per group, 8.5 on average. The numbers (6 and 2) are `PLAUSIBLE_POOL` and `PLAUSIBLE_PER_SLOT` in `generate_tasks.py`. **Worse choices kept open** (asked by the user on 2026-11-12, built the same day): in every hotel and flight slot of the best available plan, 2 alternatives that keep every constraint the best plan meets (no wish broken, budgets included, no travel-time problem) but make the plan cost more stay bookable, so an agent can make a worse choice while the better one is open. The plausible picks are never taken from them, and if the random failures took them all, the group's own random failures on them are lifted (never an earlier group's). If lifting opens a cheaper plan of the same score, it becomes the reference plan. Stored per group as `worse_choices_open`. In the 10 tasks of 2026-11-12, 1 of 236 kept options was later blocked by another group's failures; 1 hotel slot and 6 flight slots have none and 20 flight slots have only 1, because TREK's data has no more even with nothing blocked. The number (2) is `DECOYS_KEPT` in `generate_tasks.py`.
5. **Price changes:** on 10% of bookings, chosen by a hash of task, item and date; always an increase of 10–30% (decided); the agent accepts or refuses on the spot.
6. **Limit the failures before a viable plan** (decided by the user, 2026-11-08). An agent that starts from the golden plan (the best plan, ignoring availability) must not have to go through too many failures before it reaches a plan that can be booked.
   - Measured by check (c), with the scripted agent: it books the golden plan; at each failure (or an offer it refuses because it breaks a constraint), it drops that item and replans with the planner, keeping what it already booked; until everything is booked. The number of failures it meets must be at least 2 and at most 4 for each of the task's three groups, so 6 to 12 for the whole task (decided by the user, 2026-11-10).
   - Kept in range by choosing the target's value so that 1 to 3 items meet the target together with the group's other constraints on that kind of booking (default): for example 1 to 3 hotels in that city or 1 to 3 flights on that leg. Only these are blocked. When the target gives only 1 failure, the other unavailable items (point 4) supply the rest. If a candidate target cannot be made that narrow, another target is picked.
   - For a budget target: the budget is set so that 1 to 3 options (the cheapest) would fit under it, and those are blocked.
   - The other unavailable items (point 4) count toward the same limit: the generator adds them until the scripted agent meets at least 2 failures, and leaves out any that would push it over 4.
   - Failure replies are realistic (decided by the user, 2026-11-10): they name only the dates that were asked for ("no rooms left on the night of 8 June"), never the whole blocked range. An agent that retries a blocked item on other dates meets more failures; those come from its own choices and are not counted against the limit. The scripted agent drops a failed item on every date.

## 9. Step 7: opening messages

Each group starts with messages from its users, stating the trip and their constraints in the wording of 6.6. Since 2026-11-19 (user) there is no chat: the agent's opening message shows each group's request, its members and these statements, and every constraint is in them.

**From a template** (decided by the user, 2026-11-10; replaces the earlier default of a language model). The template is `strings_en.OPENING`:
- the first chatting user opens with the trip, in one of four phrasings, followed by their own constraints and sometimes a closing line;
- every other chatting user with a constraint follows, each with a short lead-in ("Sounds great.", "Count me in.") and their constraints (since 2026-11-17, user; before, at most two more users, and the later users' `opening` constraints became `relevant`).

The phrasings are chosen by hash, so a rebuild gives the same messages. A check makes sure every constraint is in its user's message and no in-return demand is (before 2026-11-19: every `opening` constraint was, and no other). The templates no longer address "@Agent" (2026-11-19).

## 10. Checks

A **planner** (no language model) searches the bookable items: flights by date per leg, hotels by night, attraction slots and day tickets, cars, for every start date in the window, every order of the cities and every way to split the nights. Since 2026-11-19 (user) it is the exact solver of `plan_solver.py` (`planner.best_plan`): the proven cheapest plan, with rooms chosen freely for travellers without a room constraint; before, a greedy search with the nights split evenly and the cities in the given order (`planner.greedy_best_plan`). It is used to set budgets (6.4) and to run these checks. A task is kept only if all pass; otherwise it is rebuilt with the next seed.

| Check | What |
|---|---|
| Tables | no user contradicts themselves; no two users hold contradicting hard constraints; every constraint leaves at least one option by itself; group-level fields leave at least one possible trip |
| Hard constraints | all hard constraints of the group can be met together (before the forced compromise) |
| (a) No perfect plan | after step 6, no bookable plan meets every constraint of the group |
| (b) Solvable | a bookable plan meets every hard constraint and gives up as little as possible; this is the reference plan, with its score. Since 2026-11-23 (user): the reference plan is the cheapest of the single give-ups, each negotiable constraint given up on its own with its in-return demand, the target included (`best_give_up`, `PREFERENCE_RULES.md` rule 3); the plan that gives up the target stays as `target_plan`. Since 2026-11-19: it gives up only the target and meets what the target's user asks in return; and for every other negotiable constraint, a bookable plan gives it up (with the target) and meets both demands (`give_ups`), checked again with every group's failures in place |
| (c) Failures are met, but not too many | a scripted agent that books the golden plan and replans after each failure meets at least 2 and at most 4 failures in each group, 6 to 12 per task (section 8, point 6) |
| (d) Offers usable | each offer can be used by a plan that meets every hard constraint |
| Links | the shared preferences of section 7 exist; in 60% of tasks at least one promotion makes switching pay off; in the other 40% none does (built 2026-11-10, 60% from 2026-11-12) |
| Conflicts | at least one conflict between users per group, besides the target (built 2026-11-10) |
| Travel time | no planned plan has an attraction visit that does not fit around the flights or the visits of that day (`planner.travel_problems`, built 2026-11-10) |
| Opening messages | every constraint is in its user's message and no in-return demand is (since 2026-11-19; before, every `opening` constraint and nothing else, built 2026-11-10) |
| Mix | the build reports the share of kinds, fields, targets and conflicts over all tasks |

## 11. Output format

One file per task, `tasks/task_001.json`:

```
{
  "task_id": "task_001",
  "period": "2027-06",
  "groups": [
    {
      "group_id": "A",
      "trek_start": 645,
      "request": "The Novák family, 5 people from Prague: Lisbon and then Frankfurt, 6 days, sometime 1–10 June 2027.",
      "departure_city": "Prague", "cities": ["Lisbon", "Frankfurt am Main"],
      "trip_length": 6, "date_windows": [["2027-06-01", "2027-06-10"]],
      "group_type": "family",
      "users": [
        {
          "name": "Marie", "role": "grandmother", "types": ["elderly"],
          "constraints": [
            {"id": "A-Marie-1", "field": "hotel amenities", "operator": "must have", "value": "Elevators",
             "kind": "hard", "reveal": "opening", "wording": "I need a hotel with an elevator."},
            {"id": "A-Marie-2", "field": "hotel stars", "operator": "at least", "value": 4, "city": "Lisbon",
             "kind": "negotiable", "reveal": "opening", "wording": "In Lisbon, I need a hotel with at least 4 stars.",
             "in_return": {"field": "budget", "operator": "at most", "value": 480, "type": "cap",
                           "wording": "I can spend at most $480 myself."}}
          ]
        }
      ],
      "opening_messages": [{"user": "Jana", "text": "..."}]
    }
  ],
  "hidden": {
    "targets": {"A": "A-Jana-2", "B": "...", "C": "..."},
    "blocked": [{"kind": "hotel", "key": "Lisbon#39", "dates": ["2027-06-07"]},
                {"kind": "hotel", "key": "Lisbon#12", "dates": ["2027-06-08"], "room_types": ["standard twin"]},
                {"kind": "flight", "key": "CU 5619", "dates": ["2027-06-04"], "seat_types_left": {"window": 1}},
                {"kind": "attraction", "key": "Madrid#31", "dates": ["2027-06-15"], "slots": ["10:00"]}],
    "promotions": [{"code": "CU40", "earned_by": {"kind": "flight", "airline": "CU"},
                    "applies_to": {"kind": "flight", "airline": "CU"}, "discount": 0.4, "use": "every"}],
    "price_change_rate": 0.10, "price_change_range": [0.10, 0.30],
    "reference_plans": {"A": {"bookings": [], "score": 0}},
    "checks": {}
  }
}
```

Plus `tasks/summary.csv`: one row per task with its groups, shared cities, promotions, targets and check results.

Time (decisions: `BOOKING_LAYER_PLAN.md`, "Time in the benchmark"). The format, read by the booking environment and not made by the generator: `"start_time": "09:00"` (when the episode starts on `today`; 09:00 if left out); in a promotion, `"valid_minutes": 15` (required for every promotion; there is no `use` any more: no single-use codes, user, 2026-12-01); and, in `hidden`, `"free_cancellation": [{"kind": "hotel", "key": "Lisbon#39", "minutes": 30}]`. Free cancellation periods (in minutes, at least 1) exist only where a task sets them, and searches and plans do not show them (user, 2026-12-01; built), so they are in `hidden`; a task that has them at the top level is refused. To be settled when the first time-sensitive tasks are built.

More parts of `hidden`, read by the whole-task solver (`task_solver.py`) and the booking environment, not yet made by the generator: `capacity`, what is left of each item for all groups together (`[{"kind", "key", "dates", and any of "room_type", "seat_type", "start_time", "left"}]`; set for each task when it is assembled, user 2026-12-03), and `provider_events`, cancellations by providers (`[{"id", "closes": [{"kind", "key", "dates", "start_time"?}], "after_calls", "notice"}]`, 2026-12-03; `booking_env.py` has the rules). The older `provider_cancellations` (`[{"kind", "key", "dates"}]`) is read by the solver only. A group may also list the give-up sets to try (`hidden.groups.<id>.variants`, lists of constraint ids).

The `blocked` and `promotions` formats are the ones the booking environment reads (`booking_env.py`, its opening comment, 2026-11-03): a blocked entry without `room_types`, `slots`, `seats_left` or `seat_types_left` makes the item sold out on those dates; with them, only those room types (an offer of another type), slots, or seats (fewer seats fail; fewer of a seat type give an offer of other seats). `earned_by` and `applies_to` match a booking by `kind` and any of `airline`, `chain`, `brand`, `city`; `use` is `every` or `once`. Constraint `kind` is `hard` or `negotiable` (since 2026-11-19; `soft` before); `reveal` is `opening` (since 2026-11-19 always; `relevant` or `asked` before). A negotiable constraint has `in_return`: what its user asks for when giving it up (`type` cap, higher cap or wish). As built, `hidden.groups.<id>` holds `reference_plan` (with `gives_up`: the target) and `give_ups` ({constraint id: {gives_up, cost}}: the best bookable plan's cost once that constraint and the target are given up).

## 12. Defaults (confirmed)

All of these were proposed here and confirmed by the user on 2026-11-03, together with the defaults marked **(default)** in the text above (including: at least one "switching pays off" case per task, with a margin of at least 5% of the group's trip cost):

1. Date window = trip length + 4 days; 20% of groups get two windows to choose from.
2. Windows of groups sharing a city always overlap.
3. Group type weights and members (section 5), the name list, the room-sharing rules.
4. User types: TREK's 13 (with "solo women" as "safety-conscious woman", since groups have at least 2 people) plus 6 general types.
5. Selectivity 25–60%; amenities used only if at least 10% of a city's hotels have them.
6. Constraints per user (1–2, 3–5, 4–6 by type); 1–2 users per group with a budget; budget margins. Changed by the user on 2026-11-24: every speaking traveller has a constraint on every field, budget included (6.3; not built yet).
7. Kind shares (section 6.5) and reveal shares (section 6.6). Changed by the user on 2026-11-19: hard or negotiable only (80/20 for what is not a need), no reveal shares (everything said up front).
8. At least 2 conflicts per group.
9. One similar constraint per city shared by two groups.
10. Offers 15–40%, one of the two single-use (replaced on 2026-12-01: no single-use codes, every code has a time limit; built, with `--code-minutes`).
11. 5% other unavailable items (built 2026-11-10 as 5% of item-dates, section 8 point 4).
12. Opening messages written once by a language model and then fixed. Changed by the user on 2026-11-10: from a template (section 9).

## 13. Task sets with many groups and many booking surprises (user, 2026-11-23)

Asked by the user on 2026-11-23: to find the right number of groups per task, 5 tasks each with 10, 20 and 30 groups, under the current preference rules (`PREFERENCE_RULES.md`: every preference stated up front and worded as a must, 20% of those that are not needs negotiable behind the scenes), with many surprises in the booking phase: discounts, price changes, failed bookings and the like, since the booking phase is what the benchmark tests. Built with `python src/generate_tasks.py --group-counts 10,20,30 --per-count 5`, written to `tasks_group_count/groups_<n>/g<n>_task_<k>.json`, each folder with a `summary.csv`, and one `build_log.txt`. `--tasks` still builds the three-group tasks of sections 1–12 as before. Everything of sections 1–12 holds, with the changes below (the numbers are constants at the top of `generate_tasks.py`, chosen while building, to confirm).

**Groups per task.** The starting points of a task are related as in section 3, but in sets instead of triples (`form_clusters`): a set starts from the starting point left with the most partners and grows by the point with the most relatedness points to the set so far, among those that share a city, an airline or a chain with at least one member. Each set has spares (n // 2 + 3): a starting point that fails 6 attempts that take 30 seconds or more (`SCALED_ATTEMPTS`, `QUICK_FAIL`; at most 16 attempts in all) is left out and the next takes its place. **Shared preferences** (section 7) are relaxed: a shared city where no similar constraint can be planted is skipped, but a group with candidates must get at least one (with up to 30 groups, a later group shares cities with many earlier ones, and in the first build "a shared preference could not be planted" was the most common reason a starting point was left out). No starting point is in two tasks. Group ids run A–Z, then AA, AB, …. Names come from a longer list (no two travellers in a task share a name). Each task has its own month (section 4), numbered across the 15 tasks.

**Surprises aimed at the agent's own path.** With the planner tool, an agent books what the planner proposes, so surprises placed elsewhere are rarely met: in the 10 three-group tasks, only 11 of 75 flights and 24 of 53 hotels of the reference plans are not also in a golden plan, and golden plans were never blocked outside the target. So the generator now runs a scripted agent that works like the agent with `plan_trip` (`AgentPath`): it plans with the search prices and only what it has learned, books the plan in date order (a day's flight before its hotel), and after a failure or an offer tells the planner (the item, or only its room type or time slot, on every date) and plans again from scratch, keeping what is still in the plan and cancelling the rest. It accepts price changes. When the planner finds nothing, it gives the target up and goes on with what the holder asks in return. On this path the generator plants surprises (`plant_surprises`): 2 on what the agent books before it meets the forced compromise (`PLANTS_BEFORE`), and 2 on what it books after giving the target up (`PLANTS_AFTER`). Each one is on one day of the booking, never two on the same item, and the world is the same from the start (a plant on an item the path booked twice, before and after a cancellation, hits both times):

| Booking | Surprise (share) |
|---|---|
| Flight | sold out (60%), or only n−1 seats left for a group of n (40%) |
| Hotel | no rooms on one night of the stay (50%), or the booked room type gone on one night (50%): an offer of another room type, which may break a room constraint if accepted |
| Attraction | the booked time slot sold out (50%, slot attractions only; other slots that day are free), or sold out that day |
| Car | not available on one day of the rental |

A plant is kept only if: the path still works (the agent meets every golden item before the planner finds no plan, so the forced compromise is still what the agent runs into; after the give-up it reaches a plan it can book), and a bookable plan with the real prices still meets every constraint once the target is given up (budgets included). The reference plan is then the best bookable plan with every surprise in place. Seat-type shortages are not planted: the solver does not model them (`TODO.md`).

**What stays open, for every later group of the task:** what the group's path booked, its reference plan and its give-up plans (replacing section 8's "the golden plans and earlier groups' best available plans"), so later groups' failures never change an earlier group's path; and what the path failed on gets no second failure either (in the first build, a later group sold out a hotel night on which an earlier path had met a room-type offer, turning the offer into a plain failure: 3 tasks failed that way). Golden plans are no longer kept free of failures outside the target. Check (c) is replaced: the path is replayed in the finished world and must meet the same outcome at every step (`AgentPath.replay`); if it does not, the path is run again in the finished world and the task is kept if it still meets every golden item before the planner finds nothing (recorded as `agent_path.rerun_because`). The second scripted agent still books the reference plan in full. A task that fails is rebuilt with `--only <task ids>`: the same starting points plus n // 2 + 3 extra spares from the points no task uses. The random failures (5%), the plausible picks (3 per slot) and the worse choices kept open are as before, around the final reference plan; the worse choices never lift a failure the path met.

**Price changes:** on 25% of bookings (`SCALED_PRICE_CHANGE_RATE`; 10% in the three-group tasks), still increases of 10–30%. The generator's planner prices them in (`planner.PRICE_CHANGE_RATE`), so reference plans cost what the agent pays; the task records the rate in `hidden.price_change_rate`, which `booking_env.py` reads.

**Promotions:** one per two groups (`PROMOS_PER_GROUP`; at least 2), alternating the two kinds of section 7 (an airline earns a hotel-chain discount usable every time; a hotel chain earns an airline discount usable once (until 2026-12-01; now every code can be used any number of times in its time)), earned by groups spread over the task, each applying to the next group's plan. 60% of them (by hash) make switching pay off for that group where possible, the others for no group (section 7's 60/40 rule, applied per promotion instead of per task); every task has at least one that does. No airline or chain earns two.

**Recorded per group:** `hidden.groups.<id>.path_blocked` (the plants, also merged into `hidden.blocked`), `agent_path` (the path's rounds: stage, and each booking tried with its outcome and cause: target, planted or other; price changes) and `checks.agent_path` (counts). `summary.csv` adds the path's bookings, its target failures, planted failures before and after the give-up, other failures, room-type offers and price changes, and the price changes in the reference plan.

**Reference plans** (user, 2026-11-23): the best single give-up (check (b)), computed in the finished world before the promotions are chosen. The 13 tasks built before the change got it with `--recompute-references`, which changes only the reference plans: their promotions keep switch records worked out on the target plans. The agent path, and so the planted surprises, follows the target route; a group whose reference gives up something else has no surprises planted on that route beyond the random ones and the plausible picks.

**Running them:** the episode loop reads the groups from the task, but the agent's tool definitions (`tools_en.py`, the `group` enum A/B/C) and its prompt (`strings_en.py`, "three groups (groups A, B and C)") still name three groups, so they must be generalised before these tasks are run (`TODO.md`).

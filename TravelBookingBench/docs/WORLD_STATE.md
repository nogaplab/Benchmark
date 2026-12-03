# Behind the scenes: what can and cannot be booked in a task

Written 2026-11-05. This is what the benchmark knows, and the agent and the users do not, about which bookings will work in a task.

The rules come from the decisions in `BOOKING_LAYER_PLAN.md` and `TASK_GENERATION.md` (sections 7, 8 and 10). They are carried out by `booking_env.py`, which reads the task file's `hidden` part. The data itself is described in `DATA.md`.

**Status:**
- The booking environment applies all of this (built 2026-11-03, tested in `src/tests/test_booking_env.py`).
- The task generator (`generate_tasks.py`, first version 2026-11-10) writes the hidden part of each task in `tasks/`.

## 1. Who knows what

| Who | Knows |
|---|---|
| Agent | only what searches, booking replies and the users tell it. Searches never show availability, price changes or promotions |
| Users (simulators) | only their own preferences. They know nothing about availability |
| Booking environment | the task's `hidden` part, and every booking made so far |
| Grader | everything, including the forced-compromise targets and the reference plans |

## 2. The default: everything is bookable

Unless the task's `hidden` part says otherwise, every item in the data can be booked on every date:
- every flight, every day;
- any number of rooms of any type the hotel offers;
- any number of attraction tickets in any slot, or day tickets for theme parks;
- any number of cars.

There are no capacity limits beyond what the task sets. The only physical limit is that a seat on a plane is never given twice. (Since 2026-12-01, the limits are in the task's `hidden.capacity`, and the groups share what is left. Decided the same day: every item will have a limit, and the generator will set the numbers, which it does not do yet; `BOOKING_LAYER_PLAN.md`, "Limited capacity, and groups compete for it".)

Some rules hold in every task, with no hidden part needed:

| Rule | What happens |
|---|---|
| Attraction opening hours | a start time outside the opening hours is refused (the opening-hours error, to be penalised in scoring); a time inside the opening hours that is not a slot start is an invalid request |
| Theme parks | day tickets; no start time |
| Room sizes | a room holds at most its number of guests (single 1, double and twin 2, triple 3, family and suite 4) |
| Group members | only members of the group named in the booking can be booked |
| Cancellation | the terms in the data (`DATA.md`): cars free; hotels free or a fee; flights free, a fee or non-refundable; attractions a 20% fee. A task can also set a free cancellation period for a booking, after which these terms apply; no item has one in advance, and searches do not show them (user, 2026-12-01; built) |
| Time | thinking and writing count second by second, and every call also takes a set time (user, 2026-11-30 and 2026-12-01; both built; `BOOKING_LAYER_PLAN.md`, "Time in the benchmark"); in one message, searches, plans and questions next to each other run together, and bookings, cancellations and answers to offers one at a time (the mix: user and built, 2026-12-01); an offer can be answered for 10 minutes and holds nothing: if what it offers was taken meanwhile, nothing is booked and the agent is told (user, 2026-12-01; built) |

Decided 2026-11-25, built 2026-12-03: a booking that went through can later be cancelled by the provider (a hotel fire or another reason), told to the agent in a later tool result (`BOOKING_LAYER_PLAN.md`, "Bookings cancelled by the provider"). In the task: `hidden.provider_events`.

## 3. One world, no competition

- The three groups of a task share one world state. If a hotel is sold out on 8 June, it is sold out for every group.
- The groups share what is limited (user, 2026-11-25; built 2026-12-01; before, "the groups do not compete", 2026-11-02): a booking by one group uses it up for every group, and a cancellation gives it back. This holds for the limits in `hidden.capacity` and for the seat limits in `blocked`. Some tasks will have clashes over the last unit.
- Limits such as "2 seats left" or "1 window seat left" count each group's own bookings only.

## 4. What the task can make unavailable (`hidden.blocked`)

Each entry names an item by its key and lists the dates it applies to.

| Kind | Entry | What the agent gets when booking |
|---|---|---|
| Flight sold out | `{"kind": "flight", "key": "CU 5619", "dates": [...]}` | "Not booked: CU 5619 is sold out on …" |
| Flight with few seats | the same plus `"seats_left": 2` | booking more passengers than that: "Not booked: only 2 seat(s) left …"; fewer: booked |
| Seat type short | the same plus `"seat_types_left": {"window": 1}` | an **offer**: the seats still free, at the same price, accepted or refused with `answer_offer` |
| Hotel full | `{"kind": "hotel", "key": "Lisbon#39", "dates": [nights]}` | "Not booked: … has no rooms left on the night of …", if any night of the stay is listed |
| Room type gone | the same plus `"room_types": ["standard twin"]` | an **offer**: the room type that fits the same guests with the fewest spare beds, closest in price. If no other type fits: not booked |
| Attraction sold out | `{"kind": "attraction", "key": "Madrid#31", "dates": [...]}` | "Not booked: … is sold out on …" |
| Attraction slot sold out | the same plus `"slots": ["10:00"]` | "Not booked: the 10:00 slot … is sold out"; other slots that day can be booked |
| Car unavailable | `{"kind": "car", "key": "Lisbon#5", "dates": [...]}` | "Not booked: …", if any day of the rental is listed |

Hotel dates are nights (the check-in date of each night). Car dates are rental days, from the pick-up date up to the day before return.

Not built: blocking a whole car type in a city at once ("no sedans available"). The same effect comes from listing every car of that type.

## 5. Price changes at booking

- **Which bookings:** 10% of bookings (`price_change_rate`). Whether a booking gets one is decided by a hash of the task, the item and its first day, so it is fixed in advance and the same for every group.
- **How much:** always an increase, of 10–30% (`price_change_range`).
- **What the agent gets:** an **offer** at the new price, which it accepts or refuses.
- **Retrying:** refusing and booking the same thing again gives the same offer.
- **Promo codes:** a code's discount applies to the changed price.

When several changes apply to one booking (a new price and a different room type, for example), they come together in one offer.

## 6. Promotions (`hidden.promotions`)

```
{"code": "CU40", "earned_by": {"kind": "flight", "airline": "CU"},
 "applies_to": {"kind": "flight", "airline": "CU"}, "discount": 0.4, "use": "every"}
```

- **Matching:** `earned_by` and `applies_to` match a booking by its kind and any of: airline, chain, brand, city. A promotion can be for the same business or another one, for example a flight on an airline earning a discount at a hotel chain.
- **Earning:**
  - the first successful booking that matches `earned_by`, in any group, earns the code;
  - the code appears once, at the end of that booking's confirmation;
  - it is never shown in searches.
- **Using:** every group may use the code. Using a code earned by another group is meant to earn a bonus; the size isn't decided (scoring is set aside).
- **Time limit** (2026-11-30; every code has one: user, 2026-12-01): with `"valid_minutes": 15` the code works for 15 minutes after the booking that earns it ends. A code is given once and ends for good when that booking is cancelled (user, 2026-12-01). Within its time, it can be used any number of times. A task with a code that has no limit is refused when it is loaded (built 2026-12-01).
- **`use`** (gone: there are no single-use codes, user, 2026-12-01; built. `every` in an older file is accepted, since it means the same; a task with `once` is refused when it is loaded). Before:
  - `every`: the code works for every later booking it applies to;
  - `once`: it works for one booking only.
- **Defaults chosen while building (confirmed by the user, 2026-11-10):**
  - a code stays valid if the booking that earned it is cancelled (no longer: since 2026-12-01 it stops working for good, is never given again and does not move to another booking, and its discounts are taken back; `BOOKING_LAYER_PLAN.md`, "Time in the benchmark");
  - a single-use code can be used again if the booking that used it is cancelled (no longer applies: no single-use codes since 2026-12-01).
- **Per task, by the generator** (`TASK_GENERATION.md` section 7):
  - at least one promotion earned by an airline that flies a leg of one group;
  - at least one earned by a stay at a hotel chain;
  - each is earned by a booking a sensible plan would make;
  - the discount is 15–40%;
  - one of the two is single-use (no longer: no single-use codes, every code gets a time limit, 2026-12-01; the generator takes it from `--code-minutes`, until how to choose it is decided).

## 7. How the generator decides the blocked items

Built in a first version on 2026-11-10 (`generate_tasks.py`). The rule it follows (decided by the user, 2026-11-10):
- every group has 2 to 4 golden plans, which meet every constraint;
- golden plans are counted by the items of the target constraint, so plans that differ only in that item count separately;
- all the golden items are blocked on every date of the group's windows;
- the best plan that can be booked breaks one soft constraint.

So an agent that starts from a golden plan meets 2 to 4 failures. The other unavailable items (point 4 below) never touch a golden plan or a best available plan, so for a scripted agent that number is exactly the number of golden plans. The plan the generator follows, from `TASK_GENERATION.md` section 8:

From `TASK_GENERATION.md` section 8, for each group:

1. **Target:** one constraint of the group is made impossible: soft, sometimes hard-but-negotiable, about one kind of booking, and part of a conflict between users. Eligible:
   - hotel stars, rating, amenity or chain;
   - flight times;
   - seats;
   - attraction type or a specific attraction;
   - car type or service;
   - budget.
2. **Block:**
   - every item that meets the target together with all the group's other constraints on that kind of booking fails, on every date the trip could use;
   - the failure is either sold out, or, for room and seat types, an offer of a different type;
   - for a budget target, the cheap items are blocked, so the cheapest plan that meets everything else costs more than the budget.
3. **Way out:** items that meet everything except the target stay bookable. So the task can always be solved by giving up the target.
4. **Other unavailable items:** **Other failures, sprinkled at random** (decided by the user, 2026-11-10; built the same day): every item a group may search (flights on its legs, hotels and attractions in its cities, cars in the cities where it needs one) is unavailable on a given date with probability 5%, decided by a hash of the task, the item and the date. So the same item and date fail in every run and for every group. A third of the unavailable flights have "only 1 seat left" instead of being sold out. Never blocked: the items of a golden plan on the dates that plan uses, and the earlier groups' best available plans. The best available plan is found with these failures in place, so it still breaks only one soft constraint, and a scripted agent that starts from the golden plans still meets exactly 2 to 4 failures. An agent that picks other items than the planner meets more; those come from its own choices. A second scripted agent books the best available plan in full, to check it can be booked. They are stored per group as `other_blocked`, and merged into the task's `blocked`.

   **Plausible picks made unavailable** (asked by the user on 2026-11-12, to make the world more like the real one; built the same day): random failures mostly hit items no agent would choose, so on top of them, for every hotel and flight of the group's best available plan, the generator takes the alternatives a reasonable agent would try in that slot: the same city and stay or the same leg and day, the group's hard constraints met, ranked by the planner (soft constraints met, then price). Of the top 6, 2 chosen by a hash are made unavailable (3 since later on 2026-11-12, user: block more): a hotel on one night of the stay, a flight on that day (sold out, or for a third of them "only 1 seat left"). The best plan's own items, the golden plans and earlier groups' plans stay open, and the generator checks that the best available plan keeps its score. Stored per group as `plausible_blocked` and merged into the task's `blocked`. In the 10 tasks of 2026-11-12: 3 to 14 per group, 8.5 on average. The numbers (6 and 2) are `PLAUSIBLE_POOL` and `PLAUSIBLE_PER_SLOT` in `generate_tasks.py`. **Worse choices kept open** (asked by the user on 2026-11-12, built the same day): in every hotel and flight slot of the best available plan, 2 alternatives that keep every constraint the best plan meets (no wish broken, budgets included, no travel-time problem) but make the plan cost more stay bookable, so an agent can make a worse choice while the better one is open. The plausible picks are never taken from them, and if the random failures took them all, the group's own random failures on them are lifted (never an earlier group's). If lifting opens a cheaper plan of the same score, it becomes the reference plan. Stored per group as `worse_choices_open`. In the 10 tasks of 2026-11-12, 1 of 236 kept options was later blocked by another group's failures; 1 hotel slot and 6 flight slots have none and 20 flight slots have only 1, because TREK's data has no more even with nothing blocked. The number (2) is `DECOYS_KEPT` in `generate_tasks.py`.
5. **Price changes:** the hash rule in section 5.
6. **Limit on failures** (decided by the user, 2026-11-08; numbers 2026-11-10):
   - The count is the failures an agent meets from the golden plan (the best plan, ignoring availability) to a plan that can be booked. A scripted agent measures it: it books the golden plan and, at each failure, drops that item and replans.
   - The count must be between 2 and 4 for each of the three groups, so 6 to 12 for the whole task.
   - To keep it there, 1 to 3 items meet the target together with the group's other constraints on that kind of booking; only those are blocked.
   - For a budget target, 1 to 3 of the cheapest options fit under the budget.
   - Failure replies name only the dates asked for, never the whole blocked range (decided by the user, 2026-11-10). An agent that retries a blocked item on other dates meets more failures, of its own making; the scripted agent drops a failed item on every date.

**Switching pays off** (section 7 of `TASK_GENERATION.md`; built 2026-11-10):
- At least one promotion per task applies to an item another group's best plan would book, or to an item as good in the same slot. So if that group has already booked, cancelling and rebooking with the code costs less, fee included.
- The discount only has to be larger than the cancellation fee (user, 2026-11-10; this replaces the 5% margin).
- The bookings that would be cancelled are never non-refundable.
- Recorded in the promotion as `switch`: the group, the booking to cancel and its fee, the item to rebook, and the saving.

## 8. What the task records for the grader

In the task file's `hidden` part, besides `blocked`, `promotions` and the price-change settings:

| Field | Content |
|---|---|
| `targets` | the forced-compromise target constraint of each group |
| `reference_plans` | per group, a plan that can be booked, meets every hard constraint and gives up as little as possible, with its score |
| `checks` | the results of the checks below |

The planner runs the checks, and a task is kept only if all of them pass (`TASK_GENERATION.md` section 10):
- **(a) No perfect plan:** no bookable plan meets every constraint.
- **(b) Solvable:** a bookable plan meets every hard constraint. This gives the reference plan.
- **(c) Failures are met:** a scripted agent that books the "everything met" plan runs into the failures.
- **(d) Offers usable:** every promotion can be used by a plan that meets every hard constraint.

## 9. What the episode records

After an episode, `run_episode.py` saves:
- every booking, active or cancelled, with what was asked and what was booked (room types, seats), the price, any price change, promo code and fee;
- every tool call and its outcome (`booked`, `unavailable`, `offer`, `declined`, `outside_hours`, `invalid`, `code_expired`, `offer_expired`, …), with the benchmark time it started, ended and took (2026-11-30);
- the promotions earned, with the booking and group that earned them;
- the agreements users gave in the chats.

That is what grading will compare against the targets and reference plans.

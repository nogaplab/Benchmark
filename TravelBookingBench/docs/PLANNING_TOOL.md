# How the planning tool works

`plan_trip` is the agent's planning tool. Given a group and a list of requirements, it returns the **cheapest complete plan** that meets every requirement, or says that **no such plan exists**. It plans; it never books.

This document explains how it is built, from the agent's call to the answer. The decisions behind it are in `BOOKING_LAYER_PLAN.md` ("Planner tool for the agent"); the agent-facing description with examples is in `TOOLS.md` ("Planning").

## Contents

1. [The files](#1-the-files)
2. [The rules it was built to](#2-the-rules-it-was-built-to)
3. [One call, step by step](#3-one-call-step-by-step)
4. [Step 1: reading the agent's input](#4-step-1-reading-the-agents-input)
5. [Step 2: what the planner knows](#5-step-2-what-the-planner-knows)
6. [Step 3: finding the cheapest plan](#6-step-3-finding-the-cheapest-plan)
7. [Step 4: checking the plan](#7-step-4-checking-the-plan)
8. [Step 5: the answer the agent sees](#8-step-5-the-answer-the-agent-sees)
9. [The second user: the task generator](#9-the-second-user-the-task-generator)
10. [Modelling rules and limits](#10-modelling-rules-and-limits)
11. [Why HiGHS](#11-why-highs)
12. [Tests and results](#12-tests-and-results)
13. [History](#13-history)

---

## 1. The files

| File | What it does |
|---|---|
| `src/booking_env.py`, `BookingEnv.plan_trip` | The entry point. Receives the agent's call, takes the group's trip frame, and connects the steps below. |
| `src/plan_tool.py` | Reads and checks what the agent wrote (`read_request`), and writes the plan as text for the agent (`render`). |
| `src/plan_solver.py` | Finds the cheapest plan (`solve`, class `PlanSolver`), using the solver HiGHS. |
| `src/planner.py` | The rules of a valid plan, shared with the grader: what each constraint means on an item (`record_check`) and on a whole plan (`evaluate`, `travel_problems`). `best_plan` is the generator's way into the solver. |
| `src/pricing.py`, `src/knowledge_base.py`, `src/travel_time.py` | The prices on each date, the data, and the travel-time rules. The same ones the search and booking tools use. |
| `src/tools_en.py` | The tool definition the agent receives: what the tool does, every field, examples of input and output. |
| `src/strings_en.py` | Every text the agent sees from the tool (plan lines, error messages), and the line about `plan_trip` in the agent's system prompt. |
| `src/tests/test_plan_solver.py`, `src/tests/test_plan_tool.py` | The tests (section 12). |

The only outside library is **HiGHS** (`highspy` in `requirements.txt`), an exact optimisation solver.

## 2. The rules it was built to

All decided by the user between 2026-11-19 and 2026-11-24 (numbers as in `BOOKING_LAYER_PLAN.md`):

- **It plans, never books** (1). Booking stays with the booking tools.
- **Cheapest** (2): among all plans that meet every requirement, the one with the lowest total price.
- **Plan or nothing** (3): when no plan exists it says only that. It never says which requirements clash; finding the compromise is the agent's job.
- **Always available** to the agent (4).
- **A complete plan** (5): every flight with seats, every hotel night with who sleeps where, every visit with date and time, cars where needed. It also chooses the order of the cities, the start date and the nights in each city. It does not say in which order to book.
- **"Must not include" and "must include"** are requirements like any other (7, 8), at any level (one flight, a hotel chain) and for any dates. A "must include" can carry the price actually paid (9). Cancellation fees are not passed: the agent lowers the budgets by them (10).
- **Classical, always optimal, a proven solver** (11), and **no time limit** (12): an answer is given only once it is proven.
- **The input** (13): the agent names the group; the trip frame comes from the group's request; everything else the agent writes.
- **Cities in any order** (14) and **free rooms** for travellers without a room requirement (15).

## 3. One call, step by step

```
agent calls plan_trip(group, constraints, exclude, include)
   │
   ├─ 1. plan_tool.read_request    check every row; turn it into the solver's form
   │                               (any mistake: list them all and stop)
   ├─ 2. what the planner knows    the data and the search prices; nothing hidden
   ├─ 3. plan_solver.solve         try trip outlines, solve each exactly, keep the cheapest
   ├─ 4. planner.evaluate          check the plan with the grader's own rules
   └─ 5. plan_tool.render          write the plan as text in the booking tools' terms
   │
agent receives: the plan, or "no plan meets all of these", or the list of input mistakes
```

`BookingEnv.plan_trip` does only this wiring. It hands the solver the group's trip frame and the agent's input, and nothing else from the task.

## 4. Step 1: reading the agent's input

### 4.1 The trip frame (from the group, not from the agent)

From the group's request: departure city, cities, trip type (round or one way), trip length, date windows, and the travellers' names. The travellers' requirements are **not** taken from the task, even though the task holds them: only the agent's rows count.

### 4.2 Constraint rows

One row per requirement, all of them musts:

```json
{"field": "hotel rating", "operator": "at least", "value": 9, "city": "Karachi"}
```

Optional keys: `traveller` (whose requirement it is; required for budget, seat and room), `city` (limits a hotel, attraction or car row to one city; without it the row holds in every city), `leg` (limits a flight-time row to one flight, written `"From→To"`; `->`, ` to ` and `-` also work).

The fields are the catalogue of `TASK_GENERATION.md` 6.1, the first version of the constraint language (a broader one is in `TODO.md`):

| Field | Operators | Value |
|---|---|---|
| `budget` | `at most` | USD: the traveller's share of the whole trip |
| `dates` | `starts on or after`, `back by`, `only window` | a date; for `only window`, the window number |
| `cities` | `must include`, `skip` | one of the group's cities |
| `pace` | `relaxed` (2–4 h), `moderate` (4–6 h), `busy` (7 h or more) | none: hours of visits on every day without a flight |
| `flight times` | `not before`, `not after` | `HH:MM`, departure time |
| `seat` | `window`, `aisle`, `middle` | none |
| `hotel stars` / `hotel rating` | `at least` | 1–5 / 0–10 |
| `hotel amenities` | `must have` | an amenity |
| `hotel chain` | `stays with`, `avoids` | a chain or brand (added 2026-11-24) |
| `room` | `own room`, `double with`, `twin with`, `family room with` | none / the others in the room |
| `attraction types` | `at least one of`, `none of` | one of the 4 types |
| `specific attractions` | `must visit`, `won't visit` | an attraction ID such as `A-MAD-31` |
| `attraction facilities` / `attraction rating` | `must have` / `at least` | a facility / 1–5 |
| `car` | `needs a car in`, `type is`, `at least seats` | a city / a car type / a number |
| `car services` | `must have` | a service |

### 4.3 Exclude and include

Each is an object with `kind` (`flight`, `hotel`, `attraction` or `car`) and any of:

| Key | Meaning |
|---|---|
| `id` | a flight number or an item ID (`H-LIS-23`) |
| `chain` | hotels of a chain or brand |
| `city` | items in that city |
| `dates` (or one `date`) | only these dates (for a hotel: these nights); left out: every date |
| `room_type`, `seat_type`, `start_time` | only that room type, seat type or time slot |
| include only: `check_in`, `check_out`, `rooms`, `pickup_date`, `return_date`, `count`, `price` | the exact booking, and the price paid |

An exclude needs an `id`, a `chain` or a `city`. An include needs an `id`.

### 4.4 The checks

`plan_tool.Reader` checks everything and collects **every** problem before answering. It never guesses what the agent meant.

| Check | Example of the message |
|---|---|
| known field, operator valid for it | `constraints[1]: "at most" is not an operator of "hotel rating". Operators: "at least".` |
| `traveller` given where needed, and a member | `constraints[2]: a "budget" row needs "traveller": whose requirement it is.` |
| `city` one of the group's, and allowed on that field | `"Atlantis" is not one of the group's cities (...)` |
| value of the right kind and range (date, time, number, names) | `"7.30" is not a valid value for "flight times": a time, HH:MM.` |
| names (amenity, facility, service, car type, attraction type, chain) exist in the data, ignoring case | `no amenity called "Free Wifi". Use the names the search results show.` |
| IDs exist (flight numbers, item IDs; a must-visit in one of the group's cities) | `no flight with ID "ZZ 0000".` |
| exclude/include complete; `rooms` holds every member once | `an exclude needs "id", "chain" or "city": what must not be in the plan.` |
| no unknown keys | `unknown keys: colour.` |

Names are checked against the **whole** data, not the group's cities. This catches typos without revealing anything about a particular city.

If anything is wrong, the agent gets the whole list and nothing is planned. The call is logged as `invalid`. Otherwise the rows become the solver's input: a group with the trip frame, and each traveller's constraints in the same format as the task tables, so the grader's own rules apply to them unchanged.

## 5. Step 2: what the planner knows

- **The data:** every flight on each route, and every hotel, attraction and car in each city (`knowledge_base.py`).
- **The prices on each date,** from the functions the search tools call (`pricing.py`). Per item:
  - flight: price per ticket on that date × number of travellers;
  - hotel: the room's price for those nights, per room;
  - attraction: ticket price on that date × number of travellers;
  - car: the daily prices summed over the rental, per car.

  Each total is rounded to cents. Inside the solver every price is a whole number of cents, so all the arithmetic is exact.
- **The travel-time rules** (`travel_time.py`): 1 hour at the airport after landing, then the trip to the first place; leave a place in time to travel to the airport and be there 2 hours before departure; between two places, at least 15 minutes, plus 1 minute per km on the ground.

What it **never** knows: which items are unavailable, the promotions, and the price changes at booking. These sit in the task's hidden part, which `plan_trip` never passes to it. The agent tells it what it has learned through exclude and include.

## 6. Step 3: finding the cheapest plan

### 6.1 The idea in one paragraph

A trip has a **skeleton**, here called an outline: the order of the cities, the start date, and how many nights in each city. Once the outline is fixed, the dates of every flight and every hotel stay are fixed too. What's left is choosing *which* flight, *which* hotel, *which* visits at *what* time, and *which* cars. That is a puzzle with many yes/no choices and some rules, which the solver HiGHS solves exactly. So the planner lists every possible outline, solves the puzzle for the promising ones, and keeps the cheapest answer. Outlines that provably can't beat the best plan found so far are never solved.

### 6.2 Outlines

For a trip of `L` days through `k` cities there are `L − 1` nights:

- **city orders:** every order of the cities (`k!`), after removing any city a `skip` row drops;
- **start dates:** every day in the date windows where the whole trip fits and the date rows hold;
- **nights:** every split of the nights with at least one night per city. For example, 8 nights over 3 cities gives 21 splits.

On the tasks of 2026-11-19 this was from 3 to about 1,100 outlines per group with a fixed order, and up to six times more with any order. Each outline gives the legs (from, to, date) and the stays (city, first night, last night).

### 6.3 The options for each part of the trip

Before any puzzle is built, each part of the trip gets its list of options. These lists don't depend on the outline, so each is computed once and reused.

- **Filters:** a requirement about a single item (stars, rating, amenities, chain, flight times, attraction rating, facilities, type, car type, seats, services, "won't visit") removes the items that break it. This uses the grader's own check, `planner.record_check`.
- **Exclusions** remove items:
  - flights: on the dates given. A `seat_type` exclusion removes the flight only if a traveller needs that seat type.
  - hotels: if an excluded night falls inside the stay. A `room_type` exclusion removes only that room type.
  - attractions: on the dates given, or only the `start_time` slot given.
  - cars: if an excluded day falls inside the rental.
- **Hotels and rooms.** For each hotel and stay:
  - **Rooms set by a room row** ("family room with Ingrid and Lars") take the cheapest room type that row allows.
  - **Travellers without a room row** can go in any rooms. The planner tries every way of grouping them, at most 4 to a room, and gives each group the cheapest room type that holds it.
  - **Arrangements that can never help are dropped.** An arrangement is dropped if another costs no more and gives no traveller with a budget a larger share.
  - **Ties:** when two room types cost the same, separate beds come before a shared bed.
- **Visits.** For each attraction and day:
  - **Time-slot attractions** start at their slot times.
  - **Day tickets** (theme parks) start every half hour from opening, as long as the visit ends by closing. They can also start at the earliest moment after each landing, or the latest moment before each departure.
- **Overnight flights.** A flight that lands the next day moves the first hotel night to the day it lands (no hotel for a night spent in the air). So for each stay there can be two versions, "landed the same day" and "landed the next day", each with its own hotel and car options. A version is dropped if it would leave the city with no night.

### 6.4 Lower bounds: which outlines to solve

Each outline gets a **lower bound**: a price that no plan on that outline can go below. It is the sum of:

- the cheapest allowed flight on each leg;
- the cheapest allowed hotel (and cars, if needed) for each stay;
- for each day without a flight, the cheapest set of visits whose hours meet the pace. This is a small knapsack problem that ignores times, so it can only underestimate.

The same is done for **each traveller's share**. If even this floor breaks someone's budget, the outline has no plan and is dropped. It is also dropped if some part of it has no option at all.

The remaining outlines are solved **cheapest bound first**. Each one is solved with the extra rule "cheaper than the best plan so far". The search stops as soon as the next outline's bound is not below the best plan found: every remaining outline then costs at least that much. So the answer is the true cheapest. If no outline gives a plan, there is none, which is a proof, not a guess.

### 6.5 The puzzle for one outline

The solver works with a **mixed-integer linear program**: variables that take whole values, rules that are sums of variables compared with numbers, and a total to minimise.

**Variables**, all whole numbers:

| Variable | Meaning |
|---|---|
| one yes/no per flight on each leg | this flight is taken |
| one yes/no per hotel option of each stay version | this hotel, with this room arrangement |
| one count per car of each stay version (0 up to enough cars for everyone) | this many of this car |
| one yes/no per (attraction, day, start time) | this visit |

**Rules:**

| Rule | In words |
|---|---|
| one flight per leg | the flight variables of a leg add up to 1 |
| one hotel per stay | for each version, the hotel variables add up to the number of that version's flights taken (1 or 0) |
| enough car seats | in a city that needs a car, seats of the cars taken ≥ number of travellers, for the version taken; no cars for a version not taken |
| visits fit around the flights | a visit can be taken only together with a flight in that it starts after (landing + 1 h + travel), and a flight out that it ends before (departure − travel − 2 h) |
| no overlaps | at every moment, at most one visit is going on, counting 15 minutes after each visit (the shortest possible trip) |
| each attraction once | a repeat visit adds no hours to the pace, so it is never useful |
| pace | on every day without a flight, the hours of visits are within the pace range. The day after arrival counts as such a day only if the group landed the day before, so that rule is switched on by the "landed the same day" flights. |
| must-visit, "at least one of type T" | the matching visit variables add up to at least 1 |
| must include | at least one matching variable is chosen (a hotel with given dates: exactly that stay; with `rooms`: those rooms) |
| budgets | each traveller's share ≤ their budget. A room's price is split among its guests; everything else is split evenly. To keep this exact, shares are counted in whole fractions of a cent (1/L cent, where L is a multiple of the group size and every room size). |
| cheaper than the best so far | total ≤ best total − 1 cent |

**Objective:** the total price in cents, as small as possible.

#### A tiny example of the same kind of puzzle

Two travellers, two flights left after the filters (F2 $280 for both, F3 $300), two hotels (H2 $260, H3 $320), and a budget of $300 each:

```
yes/no:  f2, f3, h2, h3
rules:   f2 + f3 = 1
         h2 + h3 = 1
         (280 f2 + 300 f3 + 260 h2 + 320 h3) / 2 ≤ 300      each traveller's share
minimise 280 f2 + 300 f3 + 260 h2 + 320 h3
answer:  f2 = 1, h2 = 1 → $540, $270 each
```

With budgets of $250 each, even the cheapest choice ($270 each) breaks them, and HiGHS proves there is no answer.

### 6.6 Travel time between visits

The no-overlap rule only guarantees 15 minutes between visits. Two places far apart need longer. Adding a rule for every pair of possible visits would make the puzzle huge, so the planner does this instead:

1. Solve.
2. Look at the visits chosen, in time order. If two consecutive visits are too close for the travel time between them, add the rule "not both of these two".
3. Solve again, and repeat until no pair is too close.

This keeps the answer exact. A rule is only ever added against a combination that really is invalid. Putting another visit between the two can't help either: the route through it is at least as long, and the visit itself takes time.

### 6.7 How HiGHS is run

| Setting | Why |
|---|---|
| one thread, fixed random seed | the same input always gives the same plan (checked) |
| relative gap 0, absolute gap 0.99 cent | prices are whole cents, so a gap below 1 cent means "proven optimal" |
| no time limit | decided by the user: time is not a constraint |

HiGHS answers with a status. "Optimal" gives the plan. "Infeasible" means no plan on this outline. Any other status stops the tool with an error rather than return an unproven answer.

### 6.8 Contradictions

Two different seat types for one traveller, or one traveller in two different rooms, can never be met together. The planner returns "no plan" for these at once.

## 7. Step 4: checking the plan

Before the plan is returned it goes through `planner.evaluate` and `planner.travel_problems`. These are the grader's own checks, separate code from the puzzle. The plan must be complete, break no requirement, have no travel-time problem, and its cost must equal the solver's total. If any of this fails, the tool stops with an error naming the problem. It never hands the agent a plan that the grader would reject. This check caught one real case during development (section 13).

## 8. Step 5: the answer the agent sees

`plan_tool.render` writes the plan item by item in time order, in the terms the booking tools take. Flights are ordered by departure; a hotel or car comes right after the flight that lands in its city; visits are ordered by start time.

```
Cheapest plan for group B: $2,214.57 in all. Route: Sharjah → Bangalore → Abu Dhabi → Karachi.
Per traveller: Fatima $738.19, Ingrid $738.19, Lars $738.19.
2027-06-29 · flight AH 2627 · Sharjah 21:18 → Bangalore 02:40 (+1 day) · seats: Fatima aisle, Ingrid any, Lars any · $640.29 · Free cancellation
2027-06-30 · hotel H-BLR-80 Bangalore View Inn 71 (Bangalore) · 2027-06-30 to 2027-07-03, 3 night(s) · family: Fatima, Ingrid, Lars $296.40 · $296.40 · Cancellation fee: ...
2027-07-01 · 08:00–14:00 · attraction A-BLR-86 Bangalore Skyline Adventure Zone (Bangalore) · day ticket, arrive at the start time · $1.17 for the group · cancellation fee 20% of the price
...
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
```

- **No plan:** `No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.` Logged as `no_plan`.
- **Input mistakes:** the list from section 4.4, ending `Fix them and call plan_trip again.` Logged as `invalid`.
- **Seats:** "any" means the traveller has no seat requirement. It is also the value `book_flight` takes for that.

`plan_trip` counts as an action, like the searches. A call takes from a fraction of a second to about 45 seconds on the current tasks.

## 9. The second user: the task generator

The same solver builds the tasks (`generate_tasks.py`, through `planner.best_plan`). Here it is given what the agent never sees:

| Generator input | Passed to the solver as |
|---|---|
| the task's hidden unavailable items | exclusions (`plan_solver.exclusions_from_blocked`, which reads them the way the booking tools do) |
| the hidden price changes | `price_factor`, so planned prices equal what booking will charge |
| "never use these items" (`banned`) | exclusions |
| "this item must be in it" (`choose`, for the golden plans) | includes |

It finds the golden plans, the reference plan, the budgets, and every check, such as "with the unavailable items, no plan meets every requirement", so the compromise is really forced. The earlier, inexact planner is kept as `planner.greedy_best_plan`, for comparison only. It split nights evenly, kept the given city order, gave every traveller without a room requirement a single room, and could miss the cheapest plan.

## 10. Modelling rules and limits

These are choices made in the model. A plan outside them is not considered:

- **One hotel per city stay** (no switching hotels mid-stay), and **cars for the whole stay** in a city that needs one. Whether a stay may switch hotels is still open.
- **At least one night in every city** visited.
- **Each room** gets the cheapest room type its requirement allows. Among equal prices, separate beds come first.
- **Day tickets** start on the half hour, or at the earliest time after a landing, or the latest before a departure. A plan that needs, say, 10:10 is not found.
- **Each attraction at most once:** a repeat visit adds no hours, so it never helps.
- **Dates are calendar dates.** "The first night" cannot be written yet; that belongs to the broader language in `TODO.md`.
- **A leg-limited flight-time row** applies only if the plan uses that leg. With the cities in another order, that leg may not exist, and the row then has nothing to judge.
- **All rows are musts.** There are no soft wishes.

## 11. Why HiGHS

The first choice was Google's OR-Tools CP-SAT, which has won gold in every category of the MiniZinc Challenge, the main competition for this kind of solver (2025 results). On this machine, Windows Smart App Control blocks its unsigned files, so it cannot load. We did not try to get around that.

HiGHS (MIT licence, University of Edinburgh) is an exact solver for the same kind of problem, a mixed-integer linear program, and it loads. It is the solver behind SciPy's optimisation functions (`scipy.optimize.milp`), and its performance is reported regularly on the standard benchmarks.

The puzzle is written independently of the solver (class `Milp` in `plan_solver.py`), so another exact solver could replace HiGHS without changing the model.

Both are classical methods: exhaustive search with deduction and bounds, with no learning and no language model.

## 12. Tests and results

**`src/tests/test_plan_solver.py`** runs on every task, three cases per group:

1. **Every requirement, nothing excluded.** A plan must be found, it must cost no more than the old greedy planner's, and every item must book through the booking tools at the planned price in a world with nothing hidden.
2. **Every requirement, with the task's unavailable items excluded.** There must be no plan: the forced compromise.
3. **The target given up, with its in-return demand.** A plan must be found, no dearer than the greedy planner's.

On the tasks of 2026-11-20 (30 groups): every case passed. The compromise held in all 30 groups, and the solver was cheaper than the greedy planner in 17. A call took up to 44.5 seconds, and all 90 calls took 460 seconds. On the earlier tasks (2026-11-19) it was cheaper in 29 of 30 groups, by 4.2% on average.

**`src/tests/test_plan_tool.py`** runs on every task. A scripted agent writes every requirement as a row. For every group:

1. the tool's plan costs exactly what the solver finds;
2. the answer is identical when the task's hidden data is removed, so the tool uses none of it;
3. with every unavailable item passed as an exclude, there is no plan;
4. an included booking with a price is kept at that price.

It also checks that 11 input mistakes in one call are all reported together, and that the tool is in the agent's tool list and prompt. On 2026-11-23 it passed in all 30 groups.

**Same input, same plan:** checked by solving the same groups twice.

## 13. History

| Date | What |
|---|---|
| 2026-11-19 | Decided with the user: plan or nothing, cheapest, always available, a complete plan, include and exclude, prices on includes, fees lower the budgets, classical and proven, no time limit, the input. The solver is built (`plan_solver.py`). CP-SAT is blocked on this machine, so HiGHS is used. |
| 2026-11-19 | The cities in any order (the grader too), free rooms, and the generator moved to the solver. |
| 2026-11-20 | The tasks are regenerated with the solver. The first run stopped at the plan check (section 7): the generator had given one traveller both "window" and "aisle". Since then, contradictions give "no plan" (section 6.8). |
| 2026-11-23 | The tool `plan_trip`: input checks, the plan as text, the agent's explanation, the prompt line, `TOOLS.md`, and the test. A city may limit car and specific-attraction rows too, as the task tables do. |
| 2026-11-24 | The `hotel chain` field (`stays with`, `avoids`). |
| 2026-11-26 | Limits ("at most n" of an item: seats of a seat type, rooms of a room type, tickets of a slot, cars), in the solver and as `plan_trip`'s `limits`. Discounts (promo codes priced inside the model, one per booking, single-use codes once, savings in the lower bounds) and required earning bookings, for the whole-task solver (`task_solver.py`). The joint planner for several groups (`plan_joint.py`, tool `plan_trips_together`). `BOOKING_LAYER_PLAN.md`, "Built: limits, the joint planner and the whole-task solver". |
| 2026-12-01 | A call takes 5 minutes of benchmark time. `plan_trips_together` takes 5 per group, because planning groups jointly is much harder than planning each one separately (user, 2026-12-01). Plans next to each other in one message run together (the mix, built the same day). The one-group solver no longer has single-use codes. Decided: free cancellation periods do not show up in searches, so plans should not show them either, since the planner knows only what searches show. Built the same day: plans no longer show them (`BOOKING_LAYER_PLAN.md`, "Time in the benchmark"). |

Sources on the solvers:
- [MiniZinc Challenge 2025 results](https://minizinc.org/challenge/2025/results)
- [HiGHS optimization solver (Wikipedia)](https://en.wikipedia.org/wiki/HiGHS_optimization_solver)
- [scipy.optimize.milp documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html)
- [HiGHS documentation](https://ergo-code.github.io/HiGHS/dev/)

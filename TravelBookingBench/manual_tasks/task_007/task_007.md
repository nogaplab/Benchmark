# Hand-built task 007: task 004 with codes for another kind of booking

Started on 2026-12-06. The user asked to "create task 007, which is very similar to task 004, but now the promo codes are for a different resource than the one that landed the promo code (booked a hotel, got a promo code for a car or a flight, etc). also, make sure that for all groups, the time limit is x2. I want to make sure it has the time to try and doesnt give up early because it knows it wont make it in time."

- **Task file:** `task_007.json`, made from `manual_tasks/task_004/task_004.json`, with `task_id` `manual_task_007` and `hidden.built_from`. Task 004 stays as it is.
- **Status (2026-12-06): built, with the reference ($17,078.61, proven the cheapest, by design) and the checks.** The reference was replayed through `run_episode.py`. `src/check_task_007.py` (a copy of `check_task_004.py`) passes everything: 74 checks, the full check 3 included.
- **Model run (2026-12-06):** Opus 5.5 medium, `runs/manual_task_007_20261206_181522_opus-medium-sub/`.
  - Result: 4 groups of 7 passed (A, B, E, F). Every trip is complete and every link is met.
  - C and D fail on a condition visit: C's was never booked, and D's was cancelled by the power-cut and never booked again.
  - G took chain W1 into the car-withdrawn dead end.
  - Price +11.0%; 60% of the code savings kept.
  - Report: `docs/RUN_REPORT_TASKS_006_007_004_20261206.md`.
  - The first run (started 12:37) was cut off by the subscription's 5-hour limit and is not counted.

## 1. Decisions

- **Everything is as in task 004 except the codes:**
  - the 7 groups (A–G) and their requirements, chains and dead ends;
  - the 3 cross-group preferences (X-1 C–D same hotel, X-2 E–F same flight, X-3 A–B same visit);
  - the 5 provider events (power-cut, typhoon, hotel-fire, tour-cancelled, car-withdrawn);
  - the blocks and the capacity limits.
- **No code discounts the kind of booking that earns it.** Task 004 had 6 codes that did: flights that earned a discount on flights, and an Easyrest Inn hotel that earned one on hotels. They are replaced by task 005's versions of 2026-12-06, which were designed around these same groups (task 005, section 4). The other 13 codes already discounted another kind and stay as they were.
- **The time limit of every code is 2 times what an agent needs** (user, 2026-12-06), plus the room for a provider event (10 minutes for a group's own code, 30 for another group's). These are the same rules as task 004's, which was already at 2 times.
  - A group's own code: 45 minutes.
  - Another group's code: 320–465 minutes.
  - The limits of the codes the reference uses come from its use (section 3).

| Task 004 | Task 007 | Earned by | Applies to |
|---|---|---|---|
| TFBACK20 (TF → flights of YY) | TFDRIVE20 | flights of TF (C's) | cars in Osaka, 20% |
| EZHOME15 (EZ → flights of JH) | TOSTAY15 | flights of TO (G's) | hotels in Naha, 15% |
| ZKRETURN15 (ZK → flights of UW) | ZKSTAY15 | flights of ZK (F's) | hotels in Fukuoka, 15% |
| BNFLY25 (BN → flights of DG) | BNSTAY25 | flights of BN (B's) | hotels in Osaka, 25% |
| XKFLY15 (XK → flights of JW) | XKDRIVE15 | flights of XK (A's) | cars in Fukuoka, 15% |
| EASYREST12 (Easyrest Inn → hotels in Fukuoka) | EASYREST12 | an Easyrest Inn hotel | cars in Fukuoka, 12% |

## 2. Groups

| Group | From | Cities | Reference | Chain | Codes in the reference |
|---|---|---|---|---|---|
| A | Seoul | Osaka | $1,802.32 | W2 | BNSTAY25, TFDRIVE20 |
| B | Hong Kong | Osaka | $1,875.13 | W2 | BNSTAY25, TFDRIVE20 |
| C | Shanghai | Osaka and Fukuoka | $2,698.91 | W1 | BNSTAY25, OSAKADRIVE20, TFDRIVE20, ZKSTAY15 |
| D | Seoul | Osaka and Fukuoka | $1,728.85 | W1 | BNSTAY25, OSAKADRIVE20, XKDRIVE15, ZKSTAY15 |
| E | Hong Kong | Fukuoka and Naha | $3,409.55 | W2 | MVDRIVE25, OSAKADRIVE20, TOSTAY15, ZKSTAY15 |
| F | Seoul | Fukuoka and Naha | $2,101.84 | W1 | MVDRIVE25, OSAKADRIVE20, TOSTAY15, ZKSTAY15 |
| G | Shanghai | Naha | $3,462.01 | W2 | MVDRIVE25, TOSTAY15 |

Task 004's reference was $18,494.43. Task 007's is cheaper because the new codes give larger discounts on what these groups book.

## 3. The reference by design (2026-12-06)

The method is the one used for task 005 (`docs/BOOKING_LAYER_PLAN.md`, "The reference by design").

- **Codes no group can earn**, left out: DLNAHA25, OASIS20, RYUKYU15.
- **Round 0.** The clusters {A, B, C, D} and {E, F, G} were solved exactly: $8,105.21 + $8,973.22 = $17,078.43. The union broke 2 rules:
  - C and F both visit Fukuoka#118 on 10 October (8 tickets, 4 left). This is the designed attraction clash between C and F, which are in different clusters.
  - D used BZDRIVE15, task 005's version of XKFLY15, earned by BZ flights. Here A flies XK 4280, not BZ, so no booking earned it.
- **Fixes:**
  - **All 7 groups solved as one cluster**, so the clash is decided exactly: **$17,078.61**. That is the floor (110 branches, 10 minutes).
  - **The code is earned by XK flights again** (XKDRIVE15, as task 005 had it at first, and as XKFLY15 was in task 004). It is the same discount on the same kind, so the floor does not move.
- **The plan breaks no rule of the task**, so it costs the floor and is the cheapest.
- **The reference:**
  - 35 give-ups (each group one chain of 5);
  - 84 bookings, 43 of them with a code;
  - codes save $2,254.93 (11.7% of the list price).
- **The replay** (`run_episode.py`): every give-up agreed and every booking made, $17,078.61, 427 minutes on the clock. The grader finds every group complete, with nothing unmet beyond the reference.

**Code limits from the reference's use** (2 times the need, plus the room):

| Code | Earned by (reference) | Used by | Uses | Limit |
|---|---|---|---|---|
| OSAKADRIVE20 | a car in Osaka (C's) | C, D, E, F | 25 | 465 min |
| BNSTAY25 | B | A, B, C, D | 4 | 340 |
| ZKSTAY15 | F | C, D, E, F | 4 | 340 |
| TFDRIVE20 | C | A, B, C | 3 | 335 |
| TOSTAY15 | G | E, F, G | 3 | 335 |
| MVDRIVE25 | D | E, F, G | 3 | 335 |
| XKDRIVE15 | A | D | 1 | 320 |

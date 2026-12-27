# Hand-built task 006: ten groups in Osaka, Fukuoka and Naha

Started on 2026-12-06 (user: "lets also build a task 006 with the same goal but only with 10 groups and see how it does there").

- **Task file:** `task_006.json`, made from `manual_tasks/task_005/task_005.json` as it was on 2026-12-06 (codes for another kind, limits 1.5 times the need), with `task_id` `manual_task_006` and `hidden.built_from`. Task 005 stays as it is.
- **Status (2026-12-06): built, with the reference ($24,675.43, proven the cheapest, by design) and the checks.** `src/check_task_006.py` passes everything (105 checks, the full check 3 included). The reference was replayed through `run_episode.py`.
- **Model run (2026-12-06):** Opus 5.5 medium, `runs/manual_task_006_20261206_121644_opus-medium-sub/`.
  - Result: 1 group of 10 passed (A). Every trip is complete and every link is met.
  - The other 9 groups each fail on one give-up whose condition, a visit, was never booked.
  - Price +10.2%; 36% of the code savings kept.
  - Report: `docs/RUN_REPORT_TASKS_006_007_004_20261206.md`.

## 1. Decisions

- **Which 10 groups** (decided 2026-12-06; the user asked for 10 groups and left the choice open): task 004's seven groups A–G, plus M, N and O. Groups H, I, J, K and L are left out.
  - **Links:** this keeps 5 of task 005's 6 cross-group preferences. X-4 (J and K) goes with its groups.
  - **Events:** it keeps 7 of the 8 provider events. `tour-cancelled-fukuoka` hit only J and K's shared visit, so it goes too.
  - **Codes:** M, N and O earn codes the others use: JTNAHA12 (M; used by E, F, G, N, O), YMSTAY15 (N; C, D, F, M) and QUILLONFLY15 (O; A, M).
  - **No 10-group set keeps whole clusters.** Task 005's clusters have 1, 1, 6 and 7 groups, so 10 groups cannot be made of whole clusters. The reference had to be solved again anyway.
- **Everything else as in task 005:**
  - the groups' requirements, chains and dead ends;
  - the blocks, including those that were the targets of the groups left out (they stay unavailable, so the proofs of every group hold as they were);
  - the capacity limits and the codes.
- **Two clashes are no longer clashes.** Hotel Fukuoka#171 (F and J) and flight UW 7194 (F and L) are now marked "enough": the other group of each clash is not in the task.

## 2. Groups and links

| Group | From | Cities | Reference | Chain |
|---|---|---|---|---|
| A | Seoul | Osaka | $1,801.09 | W1 |
| B | Hong Kong | Osaka | $1,858.26 | W2 |
| C | Shanghai | Osaka and Fukuoka | $2,972.01 | W1 |
| D | Seoul | Osaka and Fukuoka | $1,737.35 | W1 |
| E | Hong Kong | Fukuoka and Naha | $3,413.48 | W2 |
| F | Seoul | Fukuoka and Naha | $2,099.85 | W1 |
| G | Shanghai | Naha | $3,417.37 | W2 |
| M | Hong Kong | Osaka and Fukuoka | $1,893.32 | W2 |
| N | Tokyo | Fukuoka and Naha | $2,814.85 | W2 |
| O | Shanghai | Naha and Osaka | $2,667.85 | W1 |

Links:
- X-1: C and D, the same hotel for the first 2 nights.
- X-2: E and F, the same flight from Fukuoka to Naha.
- X-3: A and B, the same visit.
- X-5: N and E, the same hotel for the first 2 nights.
- X-6: M and C, the same flight from Osaka to Fukuoka.

Provider events: power-cut, typhoon, hotel-fire, tour-cancelled, car-withdrawn, flight-grounded and hotel-flood.

## 3. The reference by design (2026-12-06)

The method is the one used for task 005 (`docs/BOOKING_LAYER_PLAN.md`, "The reference by design").

- **The floor.** The clusters {O}, {A, B, C, D, M} and {E, F, G, N} were each solved exactly, with every code as if earned and no code timing: $2,667.85 + $10,262.03 + $11,745.55 = **$24,675.43**.
- **Codes no group can earn**, left out: DLNAHA25, EEKESTREL10, HAKATASTAY15, OASIS20, RADRIVE15, RYUKYU15.
- **The union of the cluster plans breaks no rule of the task**: capacity across the clusters, every code earned, code uses, and timing. So it costs the floor and is the cheapest. No design fix was needed.
- **The reference:**
  - 50 give-ups (each group one chain of 5; O has 4 unmet, since one of its give-ups is met anyway);
  - 121 bookings, 66 of them with a code;
  - codes save $3,535.40 (12.5% of the list price).
- **The replay** (`run_episode.py`): every give-up agreed and every booking made, $24,675.44 (a cent of rounding), 613 minutes on the clock. The grader finds every group complete, with nothing unmet beyond the reference.

## 4. Promo codes and time limits

The codes are task 005's: no code discounts the kind of booking that earns it.

**Time limits** are 1.5 times what an agent needs, from the reference's use (`finish_006.py`, copied from `finish_005.py`):
- A code only its earning group uses is that group's own: 17 minutes, plus 3 for each further booking, plus 10.
- Any other code: 145 minutes, plus 3 for each further booking, plus 30.
- Codes the reference does not use keep task 005's 1.5 limits: 40 minutes for a group's own code, 250–310 for another's.

| Code | Earned by (reference) | Used by | Uses | Limit |
|---|---|---|---|---|
| OSAKADRIVE20 | any car in Osaka (A's and C's) | C, D, E, F, M, N | 28 | 370 min |
| JTNAHA12 | M | E, F, G, N, O | 9 | 285 |
| BNSTAY25 | B | A, B, C, D, M, O | 6 | 270 |
| TOSTAY15 | G | E, F, G, N, O | 5 | 270 |
| TFDRIVE20 | C | A, B, C, O | 4 | 265 |
| YMSTAY15 | N | C, D, F, M | 4 | 265 |
| MVDRIVE25 | D | E, F, G, N | 4 | 265 |
| QUILLONFLY15 | O | A, M | 2 | 255 |
| BZDRIVE15 | A | D, M | 2 | 255 |
| ZKSTAY15 | F | E, N | 2 | 255 |

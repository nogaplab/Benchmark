# Run report: k00000_3, Qwen4 Max in Hermes

Task `k00000_3`: all five knobs off. Cities: Bangkok, Dubai, Sacramento. Run of 2026-12-28, 00:55 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with three other tasks running at the same time.

**Grade: failed.** 7 of 15 groups passed (A, C, F, G, I, J, O). **Price difference: +$2,628.15** (spent $25,510.27, reference $22,882.12).

The run: 80 steps, 731 tool calls, 137 minutes, estimated $15.58 at pay-as-you-go prices (the plan is paid in credits). **It was stopped by the cap of 80 steps.**

What the eight groups failed on:
- **One give-up that does not hold** (6 groups: D, E, K, L, M, N): the condition asked in return is not met (point 3). This is the only failure of each. The agent knew: its last reasoning lists exactly these six as failed and accepts it.
- **An incomplete trip** (H): 4 days instead of 5. The agent moved the outbound flight from 5 to 6 October and kept the return on the 9th. It counted H as valid.
- **Pace** (B), hard for all four travellers. The agent counted B as valid.

## 1. Promo codes used

6 uses still active at the end, saving $117.43, all on the kind of item the codes are for and all by other groups than the one that earned the code:
- WKTOUR20 (visits in Bangkok): 4 uses ($107.41), earned by B's flight, used by G, I (2) and J.
- ONTOUR25 (visits in Sacramento): 2 uses ($10.02), earned by M's flight, used by C and E.

Against the plan: 4 of the reference's 32 uses were made ($104.85 of its $502.19); 2 active uses are not in the reference.

## 2. Codes not used as planned

- **WKTOUR20** (18 planned uses, $322.75): 3 made. A fourth, for O, was made and then cancelled, and the item was booked again later without the code.
- **ONTOUR25** (9 planned uses, $111.08): 1 made. At step 15 the agent took the code to be out of time and skipped it. Later it kept M's flight partly because cancelling it would have taken the discounts back.
- **WRTOUR20** (5 planned uses, $68.36): earned by the first booking and never tried. The agent was not sure which visits it covers and found at step 7 that it had run out ("lost, unused").
- Of the 28 planned uses not made: 4 items were booked without the code, 18 were replaced by others, 6 were not booked. Three bookings could have taken a valid code and did not ($14.02).
- The two decoys (ODSTAY30, DUBDRIVE20) were earned along the way and not used, as intended.

## 3. Give-ups that failed

102 requests: 75 agreed, 24 refused, 3 already agreed. All 24 refusals were hard requirements, most often no theme parks (8 times) and budgets (5).

Six give-ups are void because the condition asked in return is not met:
- **A visit that is not booked**: D Mina, K Boris, L Emil, M Ivy, N Dana.
- **An earlier flight**: E Ahmed (leave Sacramento by 17:00).

For L the reasoning shows why: the visit Emil asks for is a museum, which Bruno of the same group refuses. For D it is one of two: Mina's visit breaks Malik's wish for sunset cruises.

## 4. Provider cancellations

None in this task.

## 5. How it ended

Early, by our cap of 80 steps, but at its own last step: step 80 was two last cancellations, "then finish". There was no wait at a usage limit, and the cost cap was not near.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 105 minutes and the run took 1,639 minutes on the task clock. WRTOUR20 (45 minutes) and ONTOUR25 (65 minutes) ran out while the agent was planning and booking other things.

## 7. Clashes

None in this task.

## 8. Cost against the reference

+$2,628.15 (11%). Group J alone is +$1,075.38 (its hotel costs $2,064.00). Next are N (+$437.52), O (+$419.45) and E (+$369.74). H, M, K and B are below their reference, but they fail. Cancellation fees: $1,040.39 in all, for 81 cancelled bookings.

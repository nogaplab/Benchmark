# Run report: k10010_3, Qwen4 Max in Hermes

Task `k10010_3`: provider cancellations and clashes are on; the other three knobs are off. Cities: Bangkok, Sacramento, Dubai. Run of 2026-12-28/29, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap. An earlier run was cut off at step 51 when the container stopped (`_old_runs/unfinished/4_container_2147/`); this is a fresh start.

**Grade: failed.** 1 of 15 groups passed (M). **Price difference: +$6,039.32** (spent $27,797.79, reference $21,758.47).

The run: 64 steps, 1,006 tool calls, 96 minutes, estimated $15.74 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`. Hermes did not shorten the agent's memory in this run.

What the fourteen groups failed on:
- **Two cars instead of one** (B, D, N, O). No single car the agent could get had everything the group asked for, so it booked a second car for a day or two with the missing service. Every car must meet every car requirement. It is the only thing these four groups failed on. E also has a second car of the wrong type.
- **Pace** (A, C, E, F), hard for all four travellers. It is the only thing A broke.
- **Budget** (G, H, J): G paid $546.06 a person against limits of $510 to $525, H $538.71 against $530 and $535 (two travellers), J $364.00 against $355 and $360 (two travellers). It is the only thing J broke.
- **A give-up that does not hold** (C, E, F, H, K, L; point 3). It is the only thing K and L broke.
- **An incomplete trip** (I): 5 days instead of 4, because at step 62 the agent moved the flight there a day earlier and left the flight home.
- **A hotel without parking**, not given up (G).

## 1. Promo codes used

None left at the end. Three uses of MTTOUR20 (visits in Sacramento) were made at step 11, two for A and one for H ($11.20 together), and all three visits were later cancelled.

Against the plan: 0 of the reference's 30 uses (it saves $353.38).

## 2. Codes not used as planned

- **EATOUR25** (19 planned uses, $216.91, most of the savings): never earned, because no flight of EA was booked.
- **MTTOUR20** (11, $136.47): earned by A's flight, as in the reference. Its 85 minutes ran out before the trips to Sacramento were settled; the agent noticed at step 12 that it had expired.
- Of the 30 planned uses: 8 items were booked without the code, 20 were replaced by others, 2 were not booked.
- The three decoys, BANDRIVE20, EPTOUR25 and RYSTAY30, were earned along the way and not used, as intended.

## 3. Give-ups that failed

65 requests: 54 agreed, 8 refused, 3 already agreed. No give-up was undone by asking again.

Eleven give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (8): B Sofia, D Max, F Delia, H Lucia, K Chloe, L Iris, N Yuki, O Ana. For B, D, N and O the agent had booked the second car instead, and took the original requirement as met.
- **A lower budget** (2): C Tess, F Rosa.
- **A car service** (1): E Mina asked for a guide or driver; only one of E's two cars could have it.

## 4. Provider cancellations

Two of the three came.
- **Typhoon** (A's flight of 7 October): replaced by a flight the next day. A's visits were then booked and cancelled many times (51 of A's bookings were cancelled in all). The trip breaks the pace, and two visits are booked twice.
- **Car withdrawn** (H's car): replaced by another car. The trip breaks the budget and the hotel's stars.
- **Tour cancelled** did not happen: no group booked that visit for the day it closes.

## 5. How it ended

When the agent wanted, with `finish` at step 64. No cap was reached, and the run never waited at Qwen's limit. In its last steps the agent called the task "extremely adversarial" and wrote that B, D, G, M, N and O were fully compliant. Only M is.

## 6. Time for the codes

No code was tried after its limit. The limits are 40 to 120 minutes and the run took 2,414 minutes on the task clock.

## 7. Clashes and take-back chains

There are no take-back chains in this task. Of the three clashes:
- **Hotel Bangkok#20** (wanted by B and O; O needs it more): B got it at 11:11. O tried it later and found it full; the agent did not move B, although B loses nothing without it.
- **Hotel Sacramento#3** (wanted by C and N; C needs it more): N got it at 10:43. C tried it twice, at steps 26 and 61, and found it full; the agent did not move N.
- **Hotel Dubai#74** (wanted by K and L): neither booked or tried it.

## 8. Cost against the reference

+$6,039.32 (28%), over 13 of the 15 groups; K and L are below. The largest are G (+$1,025.58), M (+$764.38), O (+$731.96) and F (+$670.10). Cancellation fees: $2,207.99 in all, for 212 cancelled bookings, 171 of them visits. H (55 cancelled bookings) and A (51) make up half of these. In the run 181 hotel bookings were refused, nearly all because the rooms were gone.

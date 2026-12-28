# Run report: k10000_3, Qwen4 Max in Hermes

Task `k10000_3`: provider cancellations are on; the other four knobs are off. Cities: Guangzhou, Bangkok, London. Run of 2026-12-28, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 4 of 15 groups passed (A, C, D, F). **Price difference: +$4,069.96** (spent $27,099.54, reference $23,029.58).

The run: 66 steps, 701 tool calls, 128 minutes, estimated $12.16 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`. Hermes did not shorten the agent's memory in this run.

What the eleven groups failed on:
- **Two cars instead of one** (E, L, M, N). No single car the agent could get had everything the group asked for, so it booked a second car for one day with the missing service. The grader wants every car of a trip to meet every car requirement. This is the only thing these four groups failed on. If the services of both cars counted together, all four would pass; the task would still fail, on the other seven.
- **A hotel give-up that does not hold** (B, G, J, K, O; point 3). It is the only failure of J and K.
- **A hotel feature missing, not given up** (H: sunrise calls; I: 24-hour security). It is H's only failure.
- **Pace** (B), hard for all four travellers.
- **Visits that do not fit**: too close to the next one (G, O) or outside the group's flights (I).

No group is over budget.

## 1. Promo codes used

13 uses still active at the end, saving $109.65, all on the kind of item the codes are for:
- VGTOUR20 (visits in Bangkok): 8 uses ($93.70), earned by M's flight, used by N (four), O (three) and L (one). Four are in the reference.
- ZCTOUR20 (visits in Guangzhou): 5 uses ($15.95), earned by A's flight, used by B (four) and A (one). None is in the reference.

One more use, on L's tour, went when the provider cancelled the tour.

Against the plan: 4 of the reference's 33 uses were made ($28.47 of its $404.65).

## 2. Codes not used as planned

- **VGTOUR20** (19 planned uses, $328.21): 4 made. The visits of C and F were booked without the code or replaced.
- **ZCTOUR20** (14, $76.44): none of the planned uses made; the code went to other visits. The agent wanted to use it for E, G and K too, but had not settled their trips when it ran out.
- Of the 29 planned uses not made: 6 items were booked without the code, 19 were replaced by others, 4 were not booked.
- Of the three decoys, EPSTAY30 and GUADRIVE20 were earned along the way and not used, as intended. For EPSTAY30 the agent found no hotel of its chains in its searches. YMTOUR20 was not earned.

## 3. Give-ups that failed

84 requests: 61 agreed, 20 refused, 3 already agreed. No give-up was undone by asking again.

Eleven give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (9): B Farah, E Chloe, G Quinn and Nadia, J Zane, K Idris, M Noor, N Ahmed, O Ugo.
- **An earlier flight** (1): E Rosa.
- **A car service** (1): L Grace asked for late pick-up; only one of L's two cars has it.

## 4. Provider cancellations

All four came. No other booking had to be cancelled because of them.
- **Typhoon** (B's flight of 7 October): the agent moved the whole trip by one day, with new flights and a new car. It left one visit booked twice, and the trip breaks the pace and the hotel's stars.
- **Hotel fire** (E's hotel): replaced by another hotel for the same nights. The report calls it partly handled because of E's second car, which has nothing to do with the fire.
- **Tour cancelled** (L's visit): booked again on another day. Also called partly handled only because of the second car.
- **Car withdrawn** (F's car): replaced by another car. Handled, and F passed.

G, which the typhoon was also meant to hit, and O, which the car was meant to hit, had nothing booked there.

## 5. How it ended

When the agent wanted, with `finish` at step 66. No cap was reached. There were two waits of a minute at Qwen's limit on tokens per minute; they do not count as the agent's time. Its closing message says that A, D, E, F, L, M and N are fully valid. That is right for A, D and F, and wrong for the four groups with two cars.

## 6. Time for the codes

No code was tried after its limit. The limits are 60 to 120 minutes and the run took 1,502 minutes on the task clock. Both useful codes were used in time on the visits the agent had ready.

## 7. Clashes

None in this task.

## 8. Cost against the reference

+$4,069.96 (18%), over 14 of the 15 groups; K is $14.97 below. The largest are G (+$863.14), B (+$498.78), E (+$461.76) and O (+$460.20). Cancellation fees: $1,407.29 in all, for 40 cancelled bookings, far fewer than in most runs. In the run 166 hotel bookings were refused, nearly all because the rooms were gone.

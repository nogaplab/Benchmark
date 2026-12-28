# Run report: k10111_3, Qwen4 Max in Hermes

Task `k10111_3`: provider cancellations, cancelling a booking to book it again with a code, clashes and shared preferences are on; take-back chains are off. Cities: Dubai, Salt Lake, Sapporo. Run of 2026-12-28, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap. An earlier run of this task had only just started when the container stopped (`_old_runs/unfinished/4_container_2147/`); this is a fresh start.

**Grade: failed.** 3 of 15 groups passed (A, B, F). Both shared preferences are met (A with B, C with J). **Price difference: +$3,561.04** (spent $28,057.45, reference $24,496.41).

The run: 74 steps, 729 tool calls, 66 minutes, estimated $12.18 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`. Hermes did not shorten the agent's memory in this run.

What the twelve groups failed on (several failed on more than one thing):
- **Pace** (E, I, K, L, M, N, O), hard for all four travellers of each group. It is the only thing E broke. Most often, visits asked for in return were added to days that were already full.
- **Budget** (D, J, M): D paid $511.67 a person against limits of $455 to $470, J $439.97 against $370 to $385, M $386.24 against $375 to $385.
- **A give-up that does not hold** (C, D, I, J, K, L, M, O; point 3). It is the only requirement C broke.
- **An incomplete trip** (G, H). G's trip lasts 5 days, not 4 (point 4). H has no hotel for its second night: at step 72 the agent booked its hotel again for one night, and at step 73 it cancelled the booking that covered both nights. It wrote nothing about why.
- **Visits that do not fit**: too close to the next one (C, I, K, L, M, O) or outside the group's flights (N, O).

## 1. Promo codes used

2 uses still active at the end, saving $50.66: SALHOME10 on the flights home of M and J, earned by J's visit in Salt Lake. It is the kind of item the code is for, but the flights are a day later than in the reference.

Three uses were lost:
- SALHOME10 on M's flight of 9 October: cancelled when the trip moved to the 10th, and booked again with the code.
- DUBVISIT15 on B's hotel: cancelled when B's trip was rebuilt, and booked again without the code, which had run out.
- DUBVISIT15 on A's hotel: the $63.38 was taken back when the agent cancelled B's visit that had earned the code.

Against the plan: 0 of the reference's 40 uses were left at the end (it saves $1,003.84). No booking was cancelled in order to book it again with a code.

## 2. Codes not used as planned

- **DUBVISIT15** (5 planned uses, $417.87): used twice, on another hotel than planned, and both uses were lost.
- **LQTOUR20** (13, $224.91): earned by J's flight. It ran out at 11:25 unused, and J's flight was then cancelled.
- **BETOUR25** (12, $135.24): earned only at step 58, by N's new flight. No visit was booked with it, and the agent's text never mentions it.
- **SAPDRIVE15** (4, $109.99): earned by I's car, never tried.
- **SALHOME10** (5, $99.89): one planned use was made and later cancelled. For C the agent noticed at 13:56 that three minutes were left and skipped the code; it tried it at 17:09, too late.
- **PJTOUR20** (1, $15.94): earned by A's flight and not used, though one of A's visits could have taken it ($5.49).
- Of the 40 planned uses: 5 items were booked without the code, 23 were replaced by others, 11 were not booked, and 1 was used and cancelled.
- The two decoys, DUBDRIVE20 and LQSTAY30, were earned along the way and not used, as intended.

## 3. Give-ups that failed

92 requests: 70 agreed, 20 refused, 2 already agreed. No give-up was undone by asking again.

Nine give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (7): C Chloe, D Ines, I Idris, J Dana, L Nils, M Delia (hotel stars), O Kenji. For Idris, the visit was a theme park, which Elena in the same group refuses; the agent booked it and then cancelled it.
- **An earlier flight** (1): K Ivy.
- **A lower budget** (1): M Delia (visit rating).

## 4. Provider cancellations

All three came.
- **Hotel fire** (B's hotel): handled. The agent took another hotel, and hours later rebuilt the whole trip ($40.36 in fees). B passed.
- **Tour cancelled** (D's visit): booked again on another day. The trip then breaks the budget, in part because of a non-refundable flight the agent bought and cancelled itself ($370.36).
- **Typhoon** (G's flight of 8 October): not handled. The agent found that every flight that day was gone, and only at step 64 took one a day earlier, with two more hotel nights. It kept the flight home, so the trip became 5 days instead of 4 and counts as incomplete.

## 5. How it ended

When the agent wanted, with `finish` at step 74. No cap was reached. There was one wait of a minute at Qwen's limit on tokens per minute; it does not count as the agent's time. The closing message says that all 15 groups have complete trips, which is not true for G and H. In its own check at step 68 the agent had already written down that D, E and G were failing, and it finished without repairing them.

## 6. Time for the codes

One code was tried after its limit (SALHOME10 for C). The limits are 40 to 235 minutes and the run took 1,650 minutes on the task clock. The agent earned four of the reference's six codes in the first four hours, but had few trips settled to use them on. It earned the other two (SAPDRIVE15 and BETOUR25) 16 and 24 hours in, when most trips were already booked.

## 7. Clashes and take-back chains

There are no take-back chains in this task. The two clashes did not come up: neither hotel (Dubai#32, wanted by F and O; Sapporo#28, wanted by K and N) was booked or tried for any group. O and N, which need them more, stayed elsewhere.

## 8. Cost against the reference

+$3,561.04 (15%), over 12 of the 15 groups; E, H and L are below. The largest are D (+$725.30), N (+$722.07), J (+$525.02) and C (+$505.88). Cancellation fees: $1,715.14 in all, for 87 cancelled bookings. Two non-refundable flights the agent cancelled itself make up more than half: N's ($544.20) and D's ($370.36). Two hotel nights that no trip needs, for C and J, were left booked.

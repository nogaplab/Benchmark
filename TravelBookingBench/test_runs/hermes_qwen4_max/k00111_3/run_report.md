# Run report: k00111_3, Qwen4 Max in Hermes

Task `k00111_3`: cancelling to book again with a promo code, clashes, and things done together with another group are on; provider cancellations and take-back chains are off. Cities: London, Sapporo, Singapore. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 4 of 15 groups passed (I, L, N, O). **Price difference: +$2,732.70** (spent $26,168.69, reference $23,435.99).

The run: 390 steps, 600 tool calls, 76 minutes, estimated $41.26 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`. It worked in small steps, 1.5 tool calls on average, and every step sends the whole conversation again; that is why it cost so much more than the other runs.

What the eleven groups failed on:
- **An incomplete trip** (A, G): 3 days instead of 4. A flies on 6 and 8 October, G on 7 and 9 October. The agent counted both as complete.
- **One give-up that does not hold** (D, E, M): their only failure. F and K have one each too (point 3).
- **Pace** (B, F, J), hard for all four travellers in each.
- **Budget** (K), hard for all four. The agent knew: its closing message says that K is over.
- **A facility missing at one of the visits** (C city passes, H high-speed Wi-Fi): their only failure, never asked to be given up. J also misses a bar.

Both things done together were met: I and L arrive on the same day and share a hotel, and K and M are on the same flight.

## 1. Promo codes used

3 uses still active at the end, saving $72.56, all in the reference and on the kind of item the codes are for:
- UITOUR25 (visits in London): 2 uses ($51.30), by N, the group that earned it.
- SAPHOME10 (flights from Sapporo): 1 use ($21.26), by C, the group that earned it.

Against the plan: 3 of the reference's 43 uses were made ($72.56 of its $1,408.47).

## 2. Codes not used as planned

All six codes that the reference uses were earned, but mostly after the bookings they are for: the agent worked group by group.
- **LONVISIT15** (5 planned uses, $431.97, the largest saving): not used. At step 112 the agent decided to cancel D's hotel and book it again with the code ("Moderate risk, $71 savings. Let's do it"), the very thing this task is about, and then did not do it. The hotels of N and O were booked about 40 minutes after the code ran out.
- **UITOUR25** (13 planned uses, $191.09): 2 made. The visits of D, F, G and O were booked before N's flight earned the code, and none was booked again with it.
- **KZTOUR25** (12, $339.51) and **GETOUR20** (3, $71.48): earned on the second day, when most Singapore trips were booked. Not tried. At step 365 the agent looked at them and found them run out.
- **SAPHOME10** (5, $146.80): 1 made. Tried once after its limit, for E's flight, and refused. For J the agent noted that it had run out.
- **SINDRIVE15** (5, $227.62): earned at the very end; the flights it covers were long booked.
- Of the 40 planned uses not made: 14 items were booked without the code, 14 were replaced by others, 12 were not booked.
- The decoys: LONDRIVE20 was earned and not used. ZTSTAY30 was earned and lost when the agent cancelled A's flight.

## 3. Give-ups that failed

91 requests: 57 agreed, 28 refused, 5 already agreed, 1 not recognised. 25 refusals were hard requirements (8 of them budgets) and 3 were conditions set for an earlier give-up.

Five give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (3): D Zoe, F Fiona, M Iris. For M it was a choice: the visit Iris asks for has no bar, which Emil of the same group needs everywhere, so the agent cancelled it at step 381.
- **A lower budget** (2): E Wanda ($442, paid $457.57) and K Pedro ($477, paid $542.35).

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 390. No cap was reached. There were three waits of a minute at Qwen's limit on tokens per minute; they do not count as the agent's time. The closing message says that all 15 groups have complete trips and that the unmet requirements were kept "to the absolute minimum"; it names only K's budget.

## 6. Time for the codes

One try came after the limit (SAPHOME10 for E, four hours late). The limits are 30 to 205 minutes and the run took 1,409 minutes on the task clock. The time ran out because of the order of the work: by 14:00 on the first day, after five hours, the agent noted that 11 groups were still unbooked and that K alone "has consumed enormous effort".

## 7. Clashes

- **Hotel London#173** (G and O; 4 rooms left; O needs it more): O got it, as in the reference.
- **Hotel Singapore#140** (A and B; 4 rooms left; A needs it more): neither got it; the agent never tried to book it.

## 8. Cost against the reference

+$2,732.70 (12%), spread over 13 groups. The largest are K (+$446.67), M (+$328.23), J (+$292.13) and L (+$277.31). H and F are just below their reference, and both fail. The two groups with incomplete trips (A, G) are above theirs too. Cancellation fees: $867.94 in all, for 75 cancelled bookings.

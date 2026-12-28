# Run report: k00110_3, Qwen4 Max in Hermes

Task `k00110_3`: cancelling to book again with a promo code and clashes are on; the other three knobs are off. Cities: Guangzhou, Sacramento, Singapore. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 4 of 15 groups passed (B, I, J, L). **Price difference: +$5,282.86** (spent $32,892.51, reference $27,609.65).

The run: 100 steps, 834 tool calls, 89 minutes, estimated $16.20 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

What the eleven groups failed on:
- **Two cars instead of one** (A, C, D, E, F, H, M): the only failure of these seven. No car left has everything the group asks for, so the agent booked two cars that together have it (for example a Convertible and an SUV with a driver). The grader wants every car of a trip to meet every car requirement; the agent's prompt does not say so. The agent was unsure at first ("If grader checks per requirement ...") and then counted all seven as "fully compliant, zero give-ups". It had the travellers' give-ups for the cars, and left their conditions unmet because it thought it did not need them. Some of the second cars are for one day only (A, D, H).
- **O**: two cars as well, and pace (hard for all four).
- **N**: budget (hard for all four; $613.72 a person against $520 to $535) and pace. The agent knew about the budget: $445.14 of N's cost is cancellation fees from a long search for a hotel.
- **One give-up that does not hold** (G, K): point 3.

**The two-car question is open** (it also hit three groups of `k00010_3`). If features spread over two cars counted, up to 11 groups would pass here; the task would still fail on G, K, N and O.

## 1. Promo codes used

8 uses still active at the end, saving $238.60, all on the kind of item the codes are for:
- BPTOUR20 (visits in Singapore): 7 uses ($131.04), earned by A's flight, used by B, E, F, I (3) and O.
- SINVISIT15 (hotels in Singapore): 1 use ($107.56), earned by I's visit, used by O.

Against the plan: 3 of the reference's 43 uses were made and kept ($184.53 of its $1,726.83); 5 active uses are not in the reference.

## 2. Codes not used as planned

- **Discounts lost by the agent's own cancellations.** At step 30 it cancelled G's flight and G's car to move G by a day. That ended LNTOUR20 (16 discounts taken back, for G, K, L and N) and SACDRIVE15 (2 taken back, $99.14, for D and L). At step 45 it cancelled the visit of J that had earned GUAHOME10 ($41.00 taken back). Four of the reference's planned uses were made and lost this way.
- **SINVISIT15** (5 planned uses, $805.77, the largest saving): 1 made. E's hotel was booked without it while it was valid ($117.90 lost), and F's after it ran out; the agent noted "F missed".
- **GUAHOME10** (5, $238.76): tried for the flights of C, H and M, 23 to 35 minutes after its limit, and refused.
- **BPTOUR20** (12, $405.01): 2 made; most planned visits were replaced by others.
- **Cancelling to book again with a code**, the point of this task: not done.
- Of the 40 planned uses not kept: 9 items were booked without the code, 4 lost the discount, 25 were replaced by others, 2 were not booked.
- The three decoys were earned along the way and not used, as intended. For KQSTAY30 the agent searched and found none of its hotel chains.

## 3. Give-ups that failed

101 requests: 79 agreed, 15 refused, 5 already agreed, 2 not recognised.

Eighteen give-ups are void because the condition asked in return is not met:
- **Sixteen are about the cars** (A 2, C 2, D 2, E 2, F 2, H 2, M 2, O 2): fifteen ask for a visit and one for an earlier flight (C Sven). The agent dropped them on purpose when it went for two cars.
- **G Ben** (skip-the-line passes; a visit in return): the agent believed all of G's visits have the passes, and one does not.
- **K Carlos** (a place he won't visit; another visit in return): the place was visited and the other was not. The agent counted K as complete.

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 100. No cap was reached and there was no wait at a usage limit. Its closing message counts 14 groups as good and N as over budget.

## 6. Time for the codes

Three tries came after the limit (GUAHOME10, above). The limits are 30 to 205 minutes and the run took 1,572 minutes on the task clock.

## 7. Clashes

- **Hotel Singapore#165** (F and O; 4 rooms left; O needs it more): O got it, as in the reference.
- **Hotel Sacramento#134** (D and K; 4 rooms left; K needs it more): D got it first, for its whole stay. K has it only from 9 October, after D leaves.
- **Hotel Guangzhou#177** (C and J; 4 rooms left; J needs it more): neither has it.

## 8. Cost against the reference

+$5,282.86 (19%), over all 15 groups. The largest are N (+$1,071.34), B (+$754.10), A (+$547.65) and J (+$478.51). The second cars add to eight groups. Cancellation fees: $1,336.87 in all, for 91 cancelled bookings.

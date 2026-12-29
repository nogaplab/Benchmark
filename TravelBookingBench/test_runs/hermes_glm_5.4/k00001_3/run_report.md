# Run report: k00001_3, GLM 5.4 with Hermes

Task `k00001_3`: one knob on, something done together with another group. Cities: Guangzhou, Phuket, Salt Lake. Run of 2026-12-28, 23:15 UTC, to 2026-12-29, 05:19 UTC, on the Z.AI plan, in the cloud, with Hermes as the agent, no step limit, and a $50 cost cap.

**Grade: failed.** 2 of 15 groups (B and L) have a full trip that fits their requirements. Both links between groups are met. **Price difference: +$5,597.11** (spent $29,602.11, reference $24,005.00). The run failed, so its price is not for the same trips as the reference price.

The run: 575 steps, 755 tool calls, 364 minutes (61 of them waiting for the plan's limit), estimated $46.88 at pay-as-you-go prices (not billed).

What the 13 failed groups failed on (a group can be in several rows):

| Why | Groups |
|---|---|
| A give-up is void, because the condition asked in return is not met | A, C, E, F, I, J, K, M, N |
| Over a traveller's budget | F, I, J, K |
| A window or aisle seat missing on the return flight | A, C, H, M, O |
| Trip incomplete: no hotel on the last night, and a day too long | D |
| Wrong car type | E |
| Twin rooms where doubles are required | I |
| Pace is not relaxed | G |

The agent's last message says that every give-up has its condition met and that ten groups meet everything. Neither is true. It does say that D, F, I, J and K are over budget.

## 1. Promo codes used

3 uses, all active at the end, saving $18.98. All on visits, the kind the code is for.

| Code | Earned by | Uses | Used by |
|---|---|---|---|
| ZCTOUR25 (visits in Guangzhou) | D, flight ZC 3821 | 3 | D itself |

Against the plan: 1 of the reference's 31 uses was made ($16.61 of its $338.53); 2 uses are not in the reference. No code was used by another group than the one that earned it.

## 2. Codes not used as planned

- **ZCTOUR25**: 1 of 14 planned uses. One try for group M came after the limit (17:47, the code ended at 17:05); the agent then booked without it.
- **KXTOUR25** (visits in Salt Lake, 13 planned uses, $125.93): earned by B's flight, never tried. The agent wrote later: "expired now. Missed opportunity, but fine."
- **YTTOUR20** (visits in Guangzhou, 4 planned uses, $31.45): earned by C's flight, never tried. The agent saw that it was still valid for a few minutes, but had no Guangzhou visits ready: "Skip."
- Of the 30 planned uses not made: 9 items were booked without the code, 15 were replaced by other items, 6 were not booked.
- The decoys: PHUDRIVE20 and YTSTAY30 were earned and not used. The agent noted that no hotel in Guangzhou is covered by YTSTAY30.

Why: the agent finished one group before it started the next, so when a code was earned the other groups' visits were not chosen yet.

## 3. Give-ups that failed

127 requests counted: 78 agreed, 40 refused, 6 asked again after an agreement, 3 not understood. One more call was invalid (a traveller of another group).

- **Refused (40)**: mostly budgets (18) and window or aisle seats (9), which are hard requirements; the rest are theme parks, hotel features, rooms and places. Several were asked twice (J's four budgets, the seats of Ines and Lucia).
- **Void (15)**: A 2, C 2, E 2, F 2, I 1, J 2, K 2, M 1, N 1. In 14 of them the condition was a visit, a car feature or a flight time that the trip does not have; in I it was a lower budget ($313; the trip costs $377.94 each).
- 96 of the 128 calls came after step 400, most of them once every group was booked: the agent used them to get permission for what its bookings already broke. Ten of the 15 void give-ups are about car services.

## 4. Provider cancellations

None in this task.

## 5. How it ended

The agent called `finish` itself at step 575. No cap was hit: the estimated cost was $46.88 of $50, so it was close.

- The plan's 5-hour limit stopped the run once, at step 459, for 61 minutes. It went on by itself where it was, and the wait is not on the task clock.
- At step 450 a reply broke off. Hermes went on by itself, and the agent thought again in the next step. Nothing was lost but that reply, and it is not on the task clock.

## 6. Time for the codes

The codes last 30 to 85 minutes; the run took 2,148 minutes on the task clock, 303 of them thinking and writing.

GLM's speed is not why the codes ran out. While the codes were valid, thinking took about a minute or less in each window; the rest went to calls, each of which takes minutes on the task clock:

- KXTOUR25 (80 minutes): 23 hotel bookings tried for B, all refused as full.
- ZCTOUR25 (85 minutes): 19 hotel bookings tried for M, all refused as full. D's three visits were booked in between.
- YTTOUR20 (40 minutes): the bookings of C and K, the linked pair.

In the whole run, 211 of 242 hotel bookings tried were refused as full. 518 of the 574 steps with calls had a single call.

## 7. Clashes, and the links between groups

No clash in this task. Both links are met:

- C and K: the same hotel (H-HKT-154) for the first 2 nights, both from 6 October.
- D and M: the same flight ZC 3821 from Chengdu to Guangzhou on 4 October.

## 8. Cost against the reference

+$5,597.11 (23%). Cancellation fees are half of it: $2,843.40 in all, for 55 cancellations.

- D +$1,775.14: $1,349.16 is fees. The agent cancelled the same non-refundable return flight (ZD 9906, 7 October, $449.72) three times: it booked it again twice at the same price, then moved to 8 October, which cost more ($547.68) and left the group without a hotel that night.
- O +$699.76: $398.63 is fees, $283.56 of it for a non-refundable flight.
- K +$629.01 and J +$628.91: fees of $226.50 and $384.97. K also has three cars at the end ($786.55).
- M +$468.31, L +$393.03: hotels H-CAN-32 at $1,134.00 and H-CAN-36 at $613.74.
- I +$319.94: $192.97 is fees.
- F +$316.81: two cars at the end ($727.10).
- B +$278.63, C +$205.13.

The other five groups (A, E, G, H, N) are within $110 of their reference; E, N and A are below it, but their trips do not meet all the requirements.

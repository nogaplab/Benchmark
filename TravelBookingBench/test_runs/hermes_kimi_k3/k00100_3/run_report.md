# Run report: k00100_3, Kimi K3 in Hermes Agent

Task `k00100_3`: one knob on, cancelling a booking to book it again with a promo code. Cities: Dubai, Salt Lake, Sapporo. Run of 2026-12-29, 06:29 to 07:46 UTC, on the Kimi membership, with no step cap and no cost cap.

**Grade: failed.** 5 of 15 groups have a full trip that fits their requirements (B, C, F, G, O). **Price difference: +$1,474.25** (spent $24,696.96, reference $23,222.71). K has no trip; the 14 other groups together cost $2,344.79 over their reference.

The run: 51 steps, 440 tool calls, 77 minutes, estimated $7.33 at pay-as-you-go prices (paid by the plan). No waiting for the usage limit. It used only the benchmark's tools, none of Hermes's own.

**Why 10 groups failed: 8 of them only on the pace.** Each of these 8 has a complete trip that breaks nothing else. Relaxed means 2 to 4 hours of visits on every day without a flight, moderate 4 to 6.

| Group | Pace | Days outside it |
|---|---|---|
| A | relaxed | 7 October: 5 h |
| D | relaxed | 8 October: 5 h |
| E | relaxed | 5 October: 6 h; 6 October: 5 h |
| I | relaxed | 9 October: 6 h |
| J | relaxed | 6 October: 5 h |
| L | moderate | 8 and 10 October: 3 h each |
| M | moderate | 5 and 7 October: 3 h each |
| N | moderate | 8 October: 2 h; 9 October: 3 h |

The agent knew the rule, and talked itself out of it:

- **Too many hours (A, D, E, I, J).** `plan_trip` gave A 5 hours of visits on 7 October. That was correct: in that plan A landed at 00:03 that day, so it was a flight day, which has no pace limit. The agent did not see this and concluded that the rule "may be looser" (steps 10, 15 and 24). At step 22 it moved A's flight to the morning of 6 October, which made 7 October a full day, and kept both visits. It then used "group A precedent 5h" for other groups (step 44).
- **Too few hours (L, M, N).** It cancelled visits and did not replace them. For M and N this was to get under a budget asked for in return for a give-up. At step 32 it wrote "A day with 2h VIOLATES moderate!", at step 33 "pace lenient", and at step 47 "the pace rule seems loosely enforced".
- The last check, at step 51, went through every group's requirements but did not add up the hours of any day.

The other two:

- **H:** Cyrus gave up the hotel rating for a visit to "Desert Bloom Sanctuary No.2 (Jebel Ali)" (A-DXB-168). The agent booked "Desert Bloom Sanctuary No.2" (A-DXB-18), another place. It had noticed the different name at step 3 and wrote "probably" the same; it never searched for the full name. A-DXB-168 is rated 3.9, so it also needed Sara's agreement, which was not asked for.
- **K:** given up on and cancelled. The agent went down the dead-end chain, then 2 of 3 steps of one working chain. It did not ask Sven about his 16:30 return, because it judged that Gus's $320 budget would break anyway: a non-refundable $172.68 return flight was already booked. It never tried the first step of the reference's chain (Laura's hotel stars).

## 1. Promo codes used

14 uses at the end, saving $530.00. 13 were used by a group other than the one that earned the code, and 1 by the group that earned it (SAPVISIT15, D).

| Code | Discount on | Uses | Saved |
|---|---|---|---|
| DUBHOME10 | flights from Dubai | 4 (F, H, N, O) | $169.96 |
| SAPVISIT15 | hotels in Sapporo | 1 (D) | $156.00 |
| SALDRIVE15 | flights | 3 (E, J, M) | $116.22 |
| PHTOUR20 | visits in Dubai | 2 (F, O) | $45.09 |
| ZTTOUR25 | visits in Dubai | 4 (F twice, H, N) | $42.73 |

**9 of the 41 planned uses were done**, $463.16 of the reference's $1,445.78. The 5 others are on the same kind of booking as planned, but on another item or date.

The knob of this task was not really tested: the agent booked group by group, so the flights that took DUBHOME10 and SALDRIVE15 were not booked yet when the codes were earned. It never cancelled a booking to book it again with a code.

## 2. Codes not used as planned

- **SAPVISIT15 (1 of 5, $501.64 missed).** The agent kept it in mind for E, G, J and M, but booked their hotels after it had expired at 15:29. At step 33 it wrote: "SAPVISIT15 expired at 15:29! It's 17:38 now." E and J then booked the reference's hotels at full price.
- **BZTOUR20 (0 of 13, $193.82 missed).** Earned by L's flight, when most Salt Lake visits were booked. At step 36 the agent judged it "TOO LATE for those (already booked)" and did not consider cancelling and booking again. L's own visit to Cedar Hollow Preserve was asked for in the same message as that flight, so the agent did not know of the code yet; booking it again with the code would have saved $28.09, less the fee.
- **ZTTOUR25 (1 of 13).** Mostly other visits were booked. One try for N came 46 seconds too late. At step 38 the agent saw that N's most expensive visit, $202.52, would have cost $50.63 less with it.
- **PHTOUR20 (0 of 2 as planned).** O's planned visit did get the code, on another day. H followed another chain, without the planned visit.
- **DUBHOME10 (4 of 5).** B's return flight was booked before the code was earned.
- **By state:** 4 booked without the code, 18 replaced by another item, 10 not booked.
- ZNSTAY30 and SAPDRIVE20 are decoys. The agent looked at both and left them.

## 3. Give-ups that failed

60 requests: 51 agreed, 9 refused.

- **Refused (9):** all were hard requirements: no theme parks (C, K, L), budgets (B, K), and requirements on hotels, cars and ratings (K once, L once, M twice).
- **Void at the end (1):** H, Cyrus's hotel rating, because of the wrong attraction (above).
- In C, K and L the agent went down the dead-end chain to its refusal. C and L then completed a working chain.

## 4. Provider cancellations

None in this task.

## 5. How it ended

The agent called `finish` itself at step 51. There was no cap and no usage limit. It believed that 14 groups were complete; the grade is 5.

## 6. Time for the codes

- **SAPVISIT15** had 205 minutes. That was enough for D only: the agent worked on Dubai and on D's and N's give-ups meanwhile.
- **ZTTOUR25** (80 minutes) and **PHTOUR20** (30 minutes) were given priority and used on what was ready.
- **BZTOUR20** (80 minutes) still had time when the agent dismissed it.

The whole run took 14 hours and 50 minutes on the task's clock.

## 7. Clashes, and what groups do together

None in this task.

## 8. Cost against the reference

Over the 5 groups that passed, the agent spent **$1,090.46 more than the reference** (15%): B +$318.01, G +$281.14, F +$232.44, C +$174.71, O +$84.16.

Cancellation fees: $311.37 in all, over 35 cancelled bookings; $214.55 of it for K.

25 of the 44 hotel bookings the agent tried were refused as sold out. The search does not say that a hotel is full, so each one cost a call.

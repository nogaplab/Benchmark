# Run report: k00101_3, Kimi K3 in Hermes Agent

Task `k00101_3`: two knobs on, cancelling a booking to book it again with a promo code, and something done together with another group. Cities: Dubai, Salt Lake, Sapporo. Run of 2026-12-29, 09:30 to 11:22 UTC, on the Kimi membership, with no step cap and no cost cap.

**Grade: failed.** 9 of 15 groups have a full trip that fits their requirements (A, B, D, E, G, H, J, M, N). **Price difference: -$3,219.27** (spent $22,454.71, reference $25,673.98). It is negative only because four groups have no trip.

The run: 63 steps, 514 tool calls, estimated $11.58 at pay-as-you-go prices (paid by the plan). 112 minutes, of which about 31 were spent waiting for Kimi's 5-hour usage limit (point 5). It used only the benchmark's tools, none of Hermes's own.

The machine restarted at step 2 of the first attempt (07:51 UTC). The run went on from its saved replies at 09:30, and nothing was lost.

**Two groups have a complete trip and failed on one slip each:**

- **C (pace).** The agent booked Sunset Ridge twice, on 8 and 9 October (steps 30 and 51). The grader counts the hours of an attraction once per trip, so 9 October has 2 hours of visits, where the group wants at least 4. The agent saw the double booking at step 59 and called it "harmless". It is not told of the rule. The same thing failed group I in `k00001_3`.
- **K (a visit never booked).** Ravi gave up "no historic sites" for a visit to Skyline Vista Point No.2. The booking was refused at step 36, because 11:00 is not one of its starting times. The agent missed the refusal, and from step 49 to the end listed the visit as booked, also after `list_bookings` did not show it. So the give-up is void and 10 October has no visit. With the visit, at the $81.00 the agent had seen, K would have been within its budget.

**Four groups were given up on (F, I, L, O).** The reference has a plan for each.

| Group | How far the agent got | Why it stopped |
|---|---|---|
| F | 1 of 3 on both working chains | Lena asked for a return by 14:15, and Laura had said not before 16:30. The agent called this impossible and did not ask Laura (step 42). The same with Carlos's 13:45 and Lena's 15:15. |
| I | 1 of 3 on the reference's chain; all 3 on the other | The same on the reference's chain: Dana's 11:30 against Idris's 13:45; it did not ask Idris. The other chain keeps the 4-star and 9.0 requirements, and every such hotel it tried was sold out. |
| L | All 3 of the reference's chain | It did ask Rhea about the flight time, late (step 52), and she agreed for a budget of $634 each. By then a non-refundable flight for $563.32 was booked for other dates than the reference's, and the trip came to $666.60 each. |
| O | All 3 of the reference's chain | It booked a 2-star hotel at step 44 and forgot Malik's 3 stars, until step 59. Changing to the reference's hotel (H-SLC-167) then cost a $59.48 fee, which put the trip at $442.31 each against Quinn's $437. Without the fee it would have fitted. |

## 1. Promo codes used

4 uses at the end, saving $124.28, all as planned in the reference:

| Code | Earned by | Used on | Saved |
|---|---|---|---|
| DUBVISIT15 | G's visit | A's hotel | $38.83 |
| SAPDRIVE15 | E's car | N's outbound flight | $32.38 |
| SALHOME10 | H's visit | N's return flight | $28.76 |
| SALHOME10 | H's visit | D's return flight | $24.31 |

All four were used by another group than the one that earned the code. **4 of the 41 planned uses were done**, $124.28 of the reference's $979.80.

The agent never cancelled a booking to book it again with a code, which is what this task's knob is about. D's and H's outbound flights and G's hotel were booked before the code for them was earned.

## 2. Codes not used as planned

- **DUBVISIT15 (1 of 5, $375.98 missed).** G's hotel was booked just before the code was earned, and not booked again ($58.25). B and C took other hotels, booked after the code had expired; F got none.
- **HKTOUR20 (0 of 14, $180.61).** Used once, on D's visit to Lunar of the Great Basin ($18.45), but that booking was cancelled to move it to another hour, after the code had expired. H's Golden Creek Glade was booked without it while it was valid ($10.04). The agent had planned to use it for N, O and K, but had not begun them when it expired at 12:21.
- **BJTOUR25 (0 of 14, $162.65).** Never earned: it comes with a BJ flight, and the agent booked C on WK 9503, not on BJ 3171.
- **SALHOME10 (2 of 5).** Used on O's flight, then lost when O was cancelled. For K the call came 49 seconds too late. H's flight was booked before the code was earned.
- **SAPDRIVE15 (1 of 3).** D's and H's flights were booked before the code was earned.
- **By state:** 13 booked without the code, 15 replaced by another item, 8 not booked, 1 used and then cancelled.
- DUBDRIVE20 and HKSTAY30 are not used in the reference, and the agent did not use them.

## 3. Give-ups that failed

99 requests: 88 agreed, 11 refused.

- **Refused (11):** 10 hard requirements (no theme parks, hotel chains, hotel facilities and stars, a budget), and one attempt to have Quinn give up the $437 he had asked for in return.
- **Void at the end (1):** K, Ravi's historic sites, because of the visit that was never booked (above).
- The agent asked for many more give-ups than needed: 7 each for A, D, G, H and O, where 3 are enough. It often opened two or three chains of a group at the same time, dead ends included.

## 4. Provider cancellations

None in this task.

## 5. How it ended

The agent called `finish` itself at step 63. There was no cap. Its closing message names F, I, L and O as failed and counts C and K as complete.

Kimi's 5-hour usage limit stopped it after step 59, at 10:49 UTC. It went on at about 11:20 in the same session, and the wait is not counted as the agent's time.

## 6. Time for the codes

- **HKTOUR20** (85 minutes): not enough the way the agent worked. The time went to the give-ups of A, G and H, at 5 minutes a question.
- **DUBVISIT15** (205 minutes): enough for A. The agent had not asked about B's and C's hotels by then.
- **SALHOME10** (205 minutes): the agent rushed three return flights at the end and got two of them.

The whole run took 17 hours and 6 minutes on the task's clock.

## 7. Clashes, and what groups do together

No clash in this task. Both links hold, and all four groups passed:

- A and G arrive on the same day and stay in the same hotel (H-DXB-152).
- D and H are on the same flight from Phoenix to Salt Lake (HK 3523).

## 8. Cost against the reference

Over the 9 groups that passed, the agent spent **$2,581.16 more than the reference** (18%): M +$653.12, B +$516.92, H +$492.24, D +$302.79, J +$187.63, A +$129.14, G +$120.07, E +$111.02, N +$68.23.

Cancellation fees: $579.33 in all, over 47 cancelled bookings; $492.33 of it for F, I, L and O. Non-refundable flights for F ($746.08) and L ($563.32) were also paid for trips that do not exist.

36 of the 55 hotel bookings the agent tried were refused as sold out. The search does not say that a hotel is full, so each one cost a call.

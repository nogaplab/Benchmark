# Run report: k00111_3, Kimi K3 in Hermes Agent

Task `k00111_3`: three knobs on, cancelling a booking to book it again with a promo code, a resource two groups both need (a clash), and something done together with another group. Cities: London, Sapporo, Singapore. Run from 2026-12-29, 12:38 UTC to 2027-01-02, 13:13 UTC, on the Kimi membership, with no step cap and no cost cap.

**Grade: failed.** 8 of 15 groups have a full trip that fits their requirements (C, G, H, J, K, L, M, O). **Price difference: +$4,168.09** (spent $27,604.08, reference $23,435.99). All 15 groups have bookings; A has one night without a hotel.

The run: 180 steps, 697 tool calls, estimated $26.71 at pay-as-you-go prices (paid by the plan), about 170 minutes of work. The rest of the four days was waiting (point 5). It is the longest run in cost so far.

It used two tools of Hermes's own: a note (step 5), and eight times a helper agent for batches of attraction bookings (steps 120 to 173).

**What went wrong at step 92 to 104.** After step 92 the conversation had reached about 508,000 tokens, and Hermes replaced most of it by a summary. This is Hermes's own behaviour at that length, not an effect of the restart; no earlier run got past it. The summary did not say which booking number belonged to which flight. At step 99 the agent wanted to cancel F's return flight and guessed "B-0021". That was I's outbound flight, non-refundable, $544.20. It noticed from the fee, and booked the same flight again at step 103. I's trip has been over budget since.

**Why seven groups failed:**

| Group | Why | Did the agent know? |
|---|---|---|
| A | It moved the flight to the morning of 5 October and kept the hotel from 6 October. The night of the 5th is missing. | No |
| B | Hiro's condition was the "Singapore Marina Bay Sands SkyPark Observatory". The agent booked the "Marina Bay Sands SkyPark Observation Deck" ("close enough", step 35). | No |
| D | D was complete at $185.07 each, with Tess's limit at $186. At step 145 the agent cancelled N's flight, which had earned UITOUR25. The discounts were taken back, D went to $187.58, and its chain of three give-ups fell apart. Later changes added $187.46 in fees. | Yes |
| E | Nothing is booked on 9 October. The agent saw this at step 141 and planned visits, but never booked them. The car lacks Yusuf's first-class service; his give-up is on the dead-end chain. | Only the car |
| F | $492.70 each against $440. Flights and hotels were changed several times, for $346.59 in fees. It held all three give-ups of both chains. | Yes |
| I | $580.58 each against $515, because of the $544.20 above. The car also lacks Bea's wi-fi. | Yes |
| N | The car lacks Laura's waiting areas; her give-up is on the dead-end chain. On the reference's chain it had two of the three and did not ask Grace about the Compact. | Yes |

## 1. Promo codes used

9 uses at the end, saving $223.71, all by another group than the one that earned the code:

| Code | Discount on | Uses | Saved |
|---|---|---|---|
| KZTOUR25 | visits in Singapore | 5 (B twice, K, M twice) | $102.62 |
| SINDRIVE15 | flights | 2 (K, M) | $79.00 |
| SAPHOME10 | flights from Sapporo | 1 (E) | $21.55 |
| GETOUR20 | visits in Singapore | 1 (A) | $20.54 |

**2 of the 43 planned uses were done**, $48.33 of the reference's $1,408.47. The 7 others are on the same kind of booking as planned, but on another item or date.

**This is the first run in which Kimi cancelled bookings to book them again with a code**, which is one of this task's knobs. At step 46 it did so for K's and M's flight, on the same flight, so that their link held; the $39.50 saved also brought M under its $450 limit. At steps 51 to 53 it did so for E's return flight, after forgetting to give the code twice.

## 2. Codes not used as planned

- **LONVISIT15 (0 of 5, $431.97).** The agent listed at step 23 which London hotels it covers. It then spent its time on the Singapore hotels, and wrote at step 48: "IT'S 17:43 NOW — EXPIRED!" D and N later booked the planned hotels at full price.
- **UITOUR25 (0 of 13, $191.09).** Used on seven visits, then taken back with N's flight ($41.93).
- **KZTOUR25 (1 of 12).** Used on other visits, or on other days than planned. Two planned visits of M were booked after it had expired.
- **SINDRIVE15 (0 of 5 as planned).** K and M used it a day later than planned. E's outbound flight was not booked again with it ($64.04).
- **SAPHOME10 (1 of 5).** The agent saw that the return flights of C, I, J and L also qualify, and did this only for E, whose cancellation was free.
- **GETOUR20 (0 of 3 as planned).** A used it on the planned visit, a day later.
- **By state:** 8 booked without the code, 21 replaced by another item, 11 not booked, 1 used and then taken back.
- LONDRIVE20 and ZTSTAY30 are not used in the reference, nor by the agent.

## 3. Give-ups that failed

118 requests: 90 agreed, 23 refused, 5 already agreed.

- **Refused (23):** 10 budgets, 6 times no theme parks, 6 hotel or visit facilities, 1 visit rating. All hard.
- **Void at the end (5):** B (Hiro, the wrong attraction), D (Ana, the visit was cancelled), E (Yusuf), I (Bea), N (Laura): for the last three the visit asked for was never booked, because it starts a dead-end chain.

## 4. Provider cancellations

None in this task.

## 5. How it ended

The agent called `finish` itself at step 180. There was no cap. Its closing message counts 10 groups as complete (the grade is 8, without A and B) and names D, E, F, I and N as failed.

Kimi's 5-hour usage limit stopped it after step 91, on 29 December at 14:08 UTC. At about 16:09 UTC, still waiting, the cloud machine went off, until 2 January, 11:52 UTC. The run then went on from its saved replies. The wait is not counted as the agent's time.

## 6. Time for the codes

There was enough time for LONVISIT15 and SAPHOME10 (205 minutes each); the first was forgotten, the second left for most groups. The short codes (GETOUR20, KZTOUR25, UITOUR25) were used at once, on what was ready.

The whole run took 26 hours and 40 minutes on the task's clock, the longest so far. 62 attraction bookings failed as invalid, most of them because the agent left out the start time, at 3 minutes each.

## 7. Clashes, and what groups do together

| Item | Groups | Needs it more | Who got it |
|---|---|---|---|
| Hotel H-SIN-140, Singapore | A, B | A (loses $168.00; B $12.00) | Nobody. The agent never tried it. |
| Hotel H-LHR-173, London | G, O | O (loses $140.04; G $38.38) | **G**, step 93. O was tried in the same step and found it full. G's booking was cancelled later, as one hotel too many, and O was not tried again. O paid $976.52 for H-LHR-110 instead of $660.48. |

Both links hold: I and L arrive on the same day and stay in the same hotel (H-CTS-7), and K and M are on the same flight (ZT 5160).

## 8. Cost against the reference

Over the 8 groups that passed, the agent spent **$2,340.87 more than the reference** (18%): J +$522.29, O +$453.24, G +$357.94, K +$301.20, L +$276.35, H +$211.11, M +$169.05, C +$49.69.

Cancellation fees: $1,322.14 in all, over 53 cancelled bookings, the most so far; $1,078.25 of it for I, F and D.

39 of the 74 hotel bookings the agent tried were refused as sold out. The search does not say that a hotel is full, so each one cost a call.

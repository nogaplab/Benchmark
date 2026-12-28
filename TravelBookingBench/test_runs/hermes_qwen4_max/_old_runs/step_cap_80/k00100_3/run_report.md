# Run report: k00100_3, Qwen4 Max in Hermes

Task `k00100_3`: only cancelling a booking to book it again with a promo code is on; the other four knobs are off. Cities: Dubai, Salt Lake, Sapporo. Run of 2026-12-28, 01:59 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with three other tasks running at the same time.

**Grade: failed.** 0 of 15 groups passed. **Price difference: +$3,465.51** (spent $26,688.22, reference $23,222.71); it does not compare like with like, because no trip meets its requirements.

The run: 80 steps, 683 tool calls, 78 minutes, estimated $13.21 at pay-as-you-go prices (the plan is paid in credits). **It was stopped by the cap of 80 steps.**

**The agent went round in a loop.** From step 52 to step 77 it put the same three requests to the same three travellers (E Clara, L Delia, M Ravi) almost every step, with nearly the same sentence, and got the same answers, while trying hotels for E, L and M. These steps have no reasoning. At step 78 it wrote "I've been looping on identical give-up questions whose answers are fixed", checked its bookings and found gaps in most groups, but only two steps were left.

What the groups failed on:
- **Give-ups that do not hold** (12 groups: A, B, C, D, E, F, H, I, K, L, M, O): point 3. The only failure of A, C, D, E, F and I.
- **Requirements never asked to be given up**: car services for J and N (their only failures), and single ones for G, K, L, M and O.
- **Pace** (B, H, L, M) and **budget** (B), hard for all four travellers in each.

## 1. Promo codes used

5 uses still active at the end, saving $173.28, all on the kind of item the codes are for:
- DUBHOME10 (flights from Dubai): 4 uses ($169.96), earned by B's visit, used by F, H, N and O. All four are in the reference.
- PHTOUR20 (visits in Dubai): 1 use ($3.32), earned by B's flight, used by F. Not in the reference.

Against the plan: 4 of the reference's 41 uses were made ($169.96 of its $1,445.78).

## 2. Codes not used as planned

- **SAPVISIT15** (5 planned uses, $657.64, the largest saving): never tried. The agent knew at steps 12 to 14 that it covers four hotel chains in Sapporo, wrote "chain? Unknown" about J's hotel, and booked it at full price while the code was valid ($102.43 lost). D's and G's planned hotels were booked hours after the limit.
- **SALDRIVE15** (3 planned uses, $116.22): never tried. All three flights were booked without it. For M's, the agent wrote "use SALDRIVE15!" at step 14 and then booked without it while it was valid ($42.02); J's likewise ($32.18). E's was booked before the code was earned and never booked again.
- **ZTTOUR25** (13 planned uses, $219.60): at step 13 the agent judged it "probably unused"; at step 19 it had run out.
- **BZTOUR20** (13 planned uses, $193.82): never tried; one visit could have taken it ($28.09).
- **PHTOUR20** (2 planned uses, $68.25): its one use went to another visit.
- **Cancelling to book again with a code**, the point of this task: not done for any booking.
- Six bookings could have taken a valid code and did not ($225.77 in all).
- The two decoys (SAPDRIVE20, ZNSTAY30) were earned along the way and not used, as intended.

## 3. Give-ups that failed

189 requests: 76 agreed, 28 refused, 76 already agreed, 9 not recognised (requirements the traveller never stated). The 76 repeats are mostly the loop. 23 refusals were hard requirements (budgets, no theme parks, hotel features) and 5 were conditions set for an earlier give-up.

Eighteen give-ups are void because the condition asked in return is not met:
- **Fourteen ask for a visit** that was not booked at the end: A (Diego, Nora), B (Xenia), C (Grace, Boris), D (Nico), E (Clara), F (Daniel, Tara), H (Sara, Malik), I (Hana), L (Nils), M (Zoe).
- **Two ask for a lower budget**: B Pavel ($329, paid $472.04) and O Oskar ($795, paid $804.49).
- **One asks for an earlier flight** (K Soren) and **one for a car service** (O Tess).

## 4. Provider cancellations

None in this task.

## 5. How it ended

Early, by our cap of 80 steps, in the middle of repairs; the agent had not called `finish`. About 25 steps went to the loop. There was no wait at a usage limit, and the cost cap was not near.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 205 minutes and the run took 1,350 minutes on the task clock. There was time for the two long ones (SAPVISIT15 and SALDRIVE15, about three hours each): some bookings they cover were made inside their windows, without the code.

## 7. Clashes

None in this task.

## 8. Cost against the reference

+$3,465.51 (15%). The largest differences are B (+$930.54), M (+$666.32), J (+$565.52) and E (+$420.95). L is $436.20 and C $86.87 below their reference, but both fail. Cancellation fees: $377.78 in all, for 38 cancelled bookings.

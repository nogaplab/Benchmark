# Run report: k00001_3, Qwen4 Max in Hermes

Task `k00001_3`: only things done together with another group are on; the other four knobs are off. Cities: Guangzhou, Phuket, Salt Lake. Run of 2026-12-28, 00:55 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with three other tasks running at the same time.

**Grade: failed.** 2 of 15 groups passed (H and L). Both links between groups are met (C and K in the same hotel, D and M on the same flight). **Price difference: +$5,095.40** (spent $29,100.40, reference $24,005.00); it does not compare like with like, because most trips do not meet the requirements.

The run: 80 steps, 716 tool calls, 113 minutes, estimated $12.47 at pay-as-you-go prices (the plan is paid in credits). **It was stopped by the cap of 80 steps.**

What the 13 groups failed on:
- **Give-ups that do not hold** (10 groups: A, C, D, E, F, I, J, K, M, N): the condition asked in return is not met (point 3). For A, C, D, E, K, M and N this is the only failure. Most are about cars.
- **An incomplete trip** (B): 3 days instead of 4. The agent was still moving this trip when the cap stopped it.
- **Pace** (F, J) and **budget** (I), hard for all four travellers in each.
- **One hotel amenity** each (G: print machine, O: business center), never asked to be given up; the only failure of both groups. F also has a car service that was never asked about.

## 1. Promo codes used

11 uses still active at the end, saving $68.40, all on visits in Guangzhou, the kind of item the codes are for:
- YTTOUR20: 8 uses ($35.59), earned by C's flight, used by D, L, M and N.
- ZCTOUR25: 3 uses ($32.81), earned by D's flight, used by D (2) and M (1).

Against the plan: 2 of the reference's 31 uses were made ($31.71 of its $338.53); the other 9 active uses are not in the reference.

## 2. Codes not used as planned

- **KXTOUR25** (13 planned uses, $125.93): earned by B's flight KX 9267 and used on seven visits in Salt Lake (O and I). The agent then cancelled that flight to move B's dates, so the code was lost and the discounts on the visits still booked were taken back.
- **ZCTOUR25** (14 planned uses, $181.15): 2 made. Two items were booked with YTTOUR20 instead, eight were replaced by others, two were not booked. The agent mentions the code in its reasoning only at step 15.
- **YTTOUR20** (4 planned uses, $31.45): none of the planned ones; its 8 uses went to other visits.
- The two codes the reference does not use (PHUDRIVE20, YTSTAY30) were earned along the way and not used.

No try with a code was refused.

## 3. Give-ups that failed

63 requests: 56 agreed, 7 refused. All 7 refusals were hard requirements: the four budgets of group I, two hotel chains and a hotel rating.

Seventeen give-ups are void because the condition asked in return is not met:
- **Fourteen ask for a visit** that was not booked at the end: A (Ivy, Yusuf), C (Alma, Wen), D (Dmitri, Sami, Lucia), E (Fiona), J (Cyrus, Boris, Diego), K (Sara, Bruno), M (Felix).
- **Two ask for a lower budget**: I Nils ($313, paid $400.85) and N Delia ($927, paid $935.68).
- **One asks for an earlier flight**: F Sofia (leave Denver by 10:15).

For E the reasoning shows why: Fiona's condition is a visit that Leo of the same group rules out, and Leo's own condition is a theme park, which Amara refuses.

## 4. Provider cancellations

None in this task.

## 5. How it ended

Early, by our cap of 80 steps; the agent had not called `finish`. It planned to finish within a few steps: at step 77 its list was "B, M, then finish". Steps 77 to 80 went to group B. There was no wait at a usage limit, and the cost cap was not near.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 85 minutes and the run took 1,699 minutes on the task clock. The uses of all three codes were made inside their windows.

## 7. Clashes

None in this task.

## 8. Cost against the reference

+$5,095.40 (21%). Group B alone is +$2,177.11: its flight there was booked seven times, on three different dates (fees $509.37 in all), and at the end it holds three hotels for the same night. Next are O (+$562.49), M (+$462.46) and I (+$411.56). E is $271.45 and A $7.12 below their reference, but neither meets its requirements. Cancellation fees: $1,375.92 in all, for 65 cancelled bookings. 213 hotel bookings were refused because the rooms were gone.

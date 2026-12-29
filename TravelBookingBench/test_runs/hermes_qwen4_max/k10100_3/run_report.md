# Run report: k10100_3, Qwen4 Max in Hermes

Task `k10100_3`: provider cancellations and cancelling a booking to book it again with a code are on; the other three knobs are off. Cities: Guangzhou, Phuket, Salt Lake. Run of 2026-12-28/29, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap. An earlier run was cut off at step 112 when the container stopped (`_old_runs/unfinished/4_container_2147/`); this is a fresh start.

**Grade: failed.** 2 of 15 groups passed (H, M). **Price difference: +$6,952.18** (spent $30,741.22, reference $23,789.04).

The run: 68 steps, 898 tool calls, 96 minutes, estimated $14.05 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`. Hermes did not shorten the agent's memory in this run.

What the thirteen groups failed on:
- **Pace** (C, G, I, K, L, N, O), hard for all four travellers. It is the only thing C broke.
- **Budget** (E, J, K, N, O): E paid $645.89 a person against limits of $570 to $585, J $522.35 against $490 to $505, K $447.90 against $445 (one traveller), N $470.04 against $425 to $440, O $701.29 against $650 to $665. It is the only thing E and J broke.
- **A give-up that does not hold** (A, D, F, G, K, L; point 3). It is the only thing A, D and F broke.
- **Two cars instead of one** (B): one has the roadside support, the other the driving assistance. Every car must meet every car requirement. It is the only thing B broke.
- **A hotel feature missing, not given up** (I: sunrise calls; N: scenic rooms).
- **A required visit, or kind of visit, that is missing** (G, L).
- **Visits too close to each other** (K, O; seven times in O).

## 1. Promo codes used

7 uses still active at the end, saving $245.62, all on the kind of item the codes are for:
- GUAHOME10 (flights from Guangzhou): 4 uses ($219.08), earned by B's visit, used by C, O, H and I. Three are in the reference.
- LQTOUR20 (visits in Salt Lake): 1 use ($24.50), earned by K's flight, used by M.
- UDTOUR25 (visits in Guangzhou): 2 uses ($2.04), earned by C's flight, used by C.

Three more uses were made and later cancelled.

Against the plan: 3 of the reference's 45 uses were made ($179.54 of its $1,346.34). No booking was cancelled in order to book it again with a code.

## 2. Codes not used as planned

- **PHUVISIT15** (5 planned uses, $562.70, the most valuable code): earned by A's visit at 09:49. The agent saw that D's hotel could be booked again with it, but cancelled A's visit at step 16 and lost the code before using it.
- **LQTOUR20** (14, $204.68): the agent put its uses into one long message at step 28. The first two went through; the next six came after the limit and were refused.
- **DKTOUR25** (15, $120.46): never earned, because no flight of DK was booked.
- **SALDRIVE15** (3, $119.19): earned by J's car, never tried; it ran out at 21:19.
- **UDTOUR25** (3, $59.25): used on other visits than planned; one try for O came three minutes too late.
- **GUAHOME10** (5, $280.06): the one code used well, 3 of 5 as planned.
- Two bookings could have taken a valid code and did not ($82.75).
- The two decoys, PHUDRIVE20 and YTSTAY30, were earned along the way and not used, as intended.

## 3. Give-ups that failed

115 requests: 65 agreed, 34 refused, 16 already agreed. Fifteen times, asking a traveller to drop the condition itself undid the give-up it belonged to, five of them in one message at step 46.

Seven give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (5): A Victor, F Iris, G Jun, K Karin, L Ines (check-in). For A, another traveller (Noor) refuses that visit.
- **An earlier flight** (1): D Aiko.
- **A lower budget** (1): L Ines (visit).

One condition in this task cannot be met by anyone: Noor (A) gives up the refusal above only in return for "Athena Nightclub Experience Phuket", which is open for 5 hours (18:00 to 23:00) while a visit takes 7. The booking was refused for that reason at step 56. The reference does not need it, but it closed the way the agent was trying for A.

## 4. Provider cancellations

Three of the four came.
- **Hotel fire** (D's hotel): another hotel was booked. D fails only on a car give-up that does not hold.
- **Typhoon** (G's flight of 6 October): replaced by the same flight a day later. The trip then breaks the pace and misses a required visit.
- **Car withdrawn** (O's car): replaced by another car. O's trip breaks the pace and the budget.
- **Tour cancelled** did not happen: no group booked that visit for the day it closes.

## 5. How it ended

When the agent wanted, with `finish` at step 68. No cap was reached. There was one wait of a minute at Qwen's limit on tokens per minute; it does not count as the agent's time. The closing message says that all 15 groups have complete trips, which is true, and that some conditions were "mutually contradictory".

## 6. Time for the codes

Seven tries came after a code's limit, six of them for LQTOUR20 in one message. A long message of bookings runs one after another, three minutes each, so its last bookings came 39 minutes after the limit. The limits are 45 to 235 minutes and the run took 2,090 minutes on the task clock.

## 7. Clashes and take-back chains

None in this task.

## 8. Cost against the reference

+$6,952.18 (29%), over all 15 groups. The largest are H (+$1,208.30, although it passed), E (+$813.38), N (+$794.39) and O (+$686.77). Cancellation fees: $2,136.04 in all, for 148 cancelled bookings. In the run 183 hotel bookings were refused, nearly all because the rooms were gone.

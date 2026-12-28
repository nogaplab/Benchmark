# Run report: k00011_3, Qwen4 Max in Hermes

Task `k00011_3`: clashes and things done together with another group are on; the other three knobs are off. Cities: Bangkok, London, Nagoya. Run of 2026-12-28, 00:55 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with three other tasks running at the same time.

**Grade: failed.** 1 of 15 groups passed (H). Both links between groups are met (G and K in the same hotel, J and M on the same flight). **Price difference: +$4,250.21** (spent $24,187.34, reference $19,937.13); it does not compare like with like, because the trips do not meet the requirements.

The run: 53 steps, 581 tool calls, 64 minutes, estimated $11.11 at pay-as-you-go prices (the plan is paid in credits).

What the 14 groups failed on:
- **Pace** (8 groups: C, D, E, G, I, L, N, O). Visits added late in the run, many of them asked for in return for give-ups, were stacked on days that already had visits.
- **Budget** (3 groups: B, J, M), hard for all four travellers in each. Cancellation fees are a large part of it: $328.43, $917.12 and $187.73.
- **An incomplete trip** (F): the agent replaced a flight late on 4 October with a morning one and did not add a hotel for that night.
- **Other requirements**: attraction facilities (10 times), places a traveller will not visit (4), hotel amenities (3), and a few single ones. For A and K these are the only failures.

## 1. Promo codes used

8 uses still active at the end, saving $51.30. All are EFTOUR20 (visits in London), earned by group K's flight and used by B, I, K and O, on the kind of item the code is for.

Against the plan: 3 of the reference's 30 uses were made ($41.93 of its $548.73); the other 5 active uses are not in the reference.

## 2. Codes not used as planned

- **JKTOUR25** (14 planned uses, $311.11): used on ten visits in Bangkok, then lost. The agent cancelled the flight that earned it (F's JK 9156, fee $131.16), and all ten discounts were taken back. Its reasoning later notes that the code was "already lost".
- **EFTOUR20**: 3 of 11 planned uses. Two of the planned items were booked without the code, after its time had run out; four were replaced by others, two were not booked.
- **WATOUR25** (5 planned uses, $66.10): earned by H's flight, never tried. The reasoning does not mention it until the last step, where the agent's summary says, wrongly, that it was applied.
- Of the 27 planned uses not made: 17 were replaced by another item, 4 items were booked without the code, 2 were taken back, 4 were not booked.
- The two codes the reference does not use (NAGDRIVE20, WYSTAY30) were earned along the way and not used.

Three tries with EFTOUR20 were refused because the visit was of a type the code does not cover.

## 3. Give-ups that failed

79 requests: 57 agreed, 21 refused, 1 already agreed. All 21 refusals were hard requirements, most often no theme parks (6 times), lower ratings and budgets.

Seven give-ups are void because the condition asked in return is not met:
- **A Zane** and **B Pedro**: a lower budget ($363 and $276); they paid $398.89 and $350.42.
- **J Paolo**: a car with late pick-up. The agent found that none of the cars it knew had it.
- **L Ivy**, **N Laura**: a visit to Ancient City. **O Nora**: a visit to Eldergrove Manor. Not booked at the end.
- **M Clara**: a visit to a theme park, while Dmitri of the same group refuses theme parks.

## 4. Provider cancellations

None in this task.

## 5. How it ended

The agent called `finish` itself at step 53 of 80. No cap was hit and there was no wait at a usage limit. It knew that requirements were unmet: its last reasoning says "I cannot resolve them all" and "I'll accept the current state and finish".

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 85 minutes and the run took 1,217 minutes on the task clock. There was time for JKTOUR25: ten uses were booked inside its window before the code was lost.

## 7. Clashes

- **Bangkok#200** (L and N; N needs it more): neither. Group C, which is not part of the clash, booked all 4 rooms.
- **London#146** (B and O; O needs it more): B got it.
- **Nagoya#164** (D and J; D needs it more): D got it, as in the reference.

## 8. Cost against the reference

+$4,250.21 (21%). Cancellation fees are $2,034.47 of it: the agent cancelled 77 bookings. The largest differences are J (+$1,022.27), L (+$713.23) and M (+$585.44). J booked and cancelled the same non-refundable return flight twice, at $426.96 each time. Closest to the reference: K (+$14.75), H (+$29.64) and F (+$37.45, incomplete).

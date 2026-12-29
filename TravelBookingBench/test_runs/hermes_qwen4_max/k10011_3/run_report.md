# Run report: k10011_3, Qwen4 Max in Hermes

Task `k10011_3`: provider cancellations, clashes and shared preferences are on; take-back chains and cancelling a booking to book it again with a code are off. Cities: London, Singapore, Sapporo. Run of 2026-12-28/29, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap. An earlier run was cut off at step 76 when the container stopped (`_old_runs/unfinished/4_container_2147/`); this is a fresh start.

**Grade: failed.** 2 of 15 groups passed (J, L). Of the two shared preferences, one is met (C and H on the same flight) and one is not (F and M). **Price difference: +$9,481.36** (spent $33,796.70, reference $24,315.34), the largest of the runs so far.

The run: 97 steps, 1,098 tool calls, 95 minutes, estimated $17.33 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

Hermes shortened the agent's memory at steps 58 and 59, when the conversation reached about 480,000 tokens. The two main failures below (trip lengths, and F and M arriving on different days) were made before that, at steps 33 to 43.

What the groups failed on:
- **A trip of the wrong length** (C, E, F, G, H, I, K, N): eight groups have a trip a day too long or too short, so it counts as incomplete. Most of it comes from steps 33 to 38, when the agent moved one flight of a trip to another day because hotels were full on some nights, and did not move the other. At step 70 it noticed that I's trip lasts 4 days instead of 5 and asked itself "does trip length matter for scoring?"; it left it.
- **The shared preference of F and M**: both are in the same hotel, but M arrives on 5 October and F on 6 October. The agent saw this at steps 60, 61, 89 and 94 and did not repair it, because it would mean booking a whole trip again.
- **Pace** (A, B, M), hard for all four travellers.
- **Budget** (B, M): B paid $594.40 a person against limits of $430 to $445, M $726.26 against $585 to $600.
- **A give-up that does not hold** (A, B, D, O; point 3). It is the only thing D and O broke.
- **A theme park** for a traveller who refuses them (M).
- **Visits too close to each other** (B, M).

## 1. Promo codes used

1 use still active at the end, saving $4.90: UITOUR20 on one of I's visits in London, earned by J's flight, as in the reference.

Eight more uses were made and lost: six of UITOUR20 on visits of K, I and D, cancelled when their trips changed, and two of CGTOUR20 on A's visits, whose $19.09 was taken back when the agent cancelled C's flight that had earned the code.

Against the plan: 1 of the reference's 33 uses was made ($4.90 of its $674.34).

## 2. Codes not used as planned

- **UHTOUR25** (16 planned uses, $486.06, most of the savings): never earned. No flight of UH was booked, and the agent's text never mentions the code.
- **UITOUR20** (16, $157.34): earned at the third step and used at once on seven visits in London; one is left. B's visits were to follow, but the code had run out by then.
- **CGTOUR20** (1, $30.94): used on other visits of A than planned, then lost.
- Of the 33 planned uses: 1 made, 1 made and cancelled, 6 items booked without the code, 19 replaced by others, 6 not booked.
- The two decoys, CGSTAY30 and LONDRIVE20, were earned along the way and not used, as intended.

## 3. Give-ups that failed

154 requests: 70 agreed, 45 refused, 36 already agreed, 3 matched no requirement. No give-up was undone by asking again.

Four give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (3): A Marco (hotel stars), D Emil (no museums), O Kenji (hotel stars). The visits asked by Marco and Emil had been booked, and the agent cancelled them at step 96. For A, another traveller refuses that visit.
- **An earlier flight** (1): B Ines.

## 4. Provider cancellations

All four came; none was fully handled.
- **Hotel fire** (F's and M's hotel): both got another hotel. The agent later changed the dates of both, F to 3 days, and with that broke their shared arrival day. The changes cost $695.90 (F) and $545.42 (M) in fees, nearly all for non-refundable flights.
- **Car withdrawn** (B's car): replaced. The trip was then moved by a day; it breaks the pace and the budget.
- **Typhoon** (K's flight of 7 October): replaced by the same flight a day earlier. The flight home stayed, so the trip is 6 days instead of 5.
- **Tour cancelled** (G's visit): booked again a day earlier. G's trip is 5 days instead of 4.

## 5. How it ended

When the agent wanted, with `finish` at step 97. No cap was reached, and the run never waited at Qwen's limit. In its last steps the agent wrote that it had spent "enormous effort" and should converge, and that with 13 groups failing it would only make sure the trips were complete. Its closing message says that every group has a complete trip (eight do not) and names J as the only full success (L passed too).

## 6. Time for the codes

No code was tried after its limit. The limits are 40 to 105 minutes and the run took 2,091 minutes on the task clock, the reference 549.

## 7. Clashes and take-back chains

There are no take-back chains in this task. The one clash (hotel London#146, wanted by D and I; I needs it more) did not come up: neither group booked or tried it.

## 8. Cost against the reference

+$9,481.36 (39%), over 13 of the 15 groups; O is $268.03 below and J $0.98. The largest are H (+$1,319.39), N (+$1,129.18), M (+$1,084.39), F (+$1,020.81) and K (+$990.19). Cancellation fees: $3,914.26 in all, for 164 cancelled bookings. More than half is for six non-refundable flights the agent cancelled itself ($2,081.44). One of them was cancelled for nothing: F's flight of 6 October ($333.44), cancelled at step 40 and booked again, the same flight on the same day, at step 43.

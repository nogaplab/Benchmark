# Run report: k00101_3, Qwen4 Max in Hermes

Task `k00101_3`: cancelling to book again with a promo code and things done together with another group are on; the other three knobs are off. Cities: Dubai, Salt Lake, Sapporo. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 1 of 15 groups passed (G). **Price difference: +$8,102.73** (spent $33,776.71, reference $25,673.98).

The run: 94 steps, 931 tool calls, 126 minutes, estimated $17.63 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

**Hermes shortened the agent's memory.** At step 76 the conversation had grown to about 484,000 tokens. That is half of what the model can take, where Hermes by default replaces the older part with a summary (this is Hermes's own setting, not ours). It did so again at steps 88, 92 and 93. The summary did not keep the conditions travellers had set for their give-ups: "The summary lost the actual conditions" (step 79), "I've been operating partially blind" (step 85). Much had gone wrong before that, but the last 18 steps of repairs were made without knowing the conditions. This is the first run in which it happened.

What the fourteen groups failed on:
- **Budget** (A, B, C, E, J, O), hard for all four travellers in each. For most of them cancellation fees are what puts them over: $559.11 for A, $681.30 for J, $515.16 for B, $458.69 for O.
- **One give-up that does not hold** (D, H, K, L, M, N): the only failure of each (point 3). A, B, C, E and O have void ones too.
- **Pace** (A, C, I), hard for all four.
- **An incomplete trip** (F): 5 days instead of 4, 8 to 12 October. Its outbound flight was first booked for the 9th and later moved to the 8th.
- **Hotel features missing, not given up**: I (communal kitchens), J (gym), O (spa, scenic rooms).

Both things done together were met: A and G arrive on the same day and share a hotel, and D and H are on the same flight.

## 1. Promo codes used

5 uses still active at the end, saving $172.22, all in the reference and on the kind of item the codes are for:
- DUBVISIT15 (hotels in Dubai): 2 uses ($97.08), earned by G's visit, used by A and G. **For G the agent cancelled the hotel and booked it again with the code**, what this task is about.
- SAPDRIVE15 (flights): 1 use ($32.38), earned by J's car, used by N.
- SALHOME10 (flights from Salt Lake): 1 use ($24.31), earned by H's visit, used by D.
- HKTOUR20 (visits in Salt Lake): 1 use ($18.45), earned by H's flight, used by D.

Against the plan: 5 of the reference's 41 uses were made ($172.22 of its $979.80).

## 2. Codes not used as planned

- **DUBVISIT15** (5 planned uses, $414.81): 2 made. The agent meant to book the hotels of B, C and F before the limit and use the code if it applied; they went to other hotels.
- **HKTOUR20** (14 planned uses, $180.61): 1 made. Two of H's visits could have taken it and did not ($20.74).
- **SALHOME10** (5, $114.97): 1 made. H's flight was booked without it while it was valid. The agent worked out several times that booking it again would gain nothing, because the cancellation fee equals the discount ($24.32 against $24.31), which is right. The flights of K, N and O were booked after the limit.
- **SAPDRIVE15** (3, $106.76): 1 made. The flights of D and H were booked before the code was earned.
- **BJTOUR25** (14, $162.65): never earned, because no flight of BJ was booked.
- Of the 36 planned uses not made: 10 items were booked without the code, 23 were replaced by others, 3 were not booked.
- Of the three decoys, HKSTAY30 and DUBDRIVE20 were earned along the way and not used, as intended. For HKSTAY30 the agent searched and found none of its hotel chains. KMTOUR20 was not earned.

## 3. Give-ups that failed

109 requests: 64 agreed, 37 refused, 8 already agreed. All 37 refusals were hard requirements; 25 of them were budgets.

Fifteen give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (11): A Lucia, C Ugo and Felix, D Pedro, E Yuki, H Bea, K Sami, L Olga, N Oskar, O Malik and Hugo.
- **An earlier flight** (2): B Bruno, M Iris.
- **A lower budget** (2): A Gus ($423, paid $536.54), E Hana ($351, paid $432.96).

For K the agent had booked the visit asked for and cancelled it at step 92, after its memory had been shortened, to respect another traveller's wish and save money.

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 94. No cap was reached. There was one wait of a minute at Qwen's limit on tokens per minute; it does not count as the agent's time. Its closing message says that six groups are over budget and that the others "meet their requirements", which is wrong for all of them but G.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 205 minutes and the run took 2,043 minutes on the task clock, the longest so far. All codes had run out in the first eight and a half hours.

## 7. Clashes

None in this task.

## 8. Cost against the reference

+$8,102.73 (32%), over all 15 groups, the largest so far. The largest are I (+$931.68), J (+$881.30), B (+$841.80) and F (+$809.34). Cancellation fees: $3,393.27 in all, for 149 cancelled bookings; a single flight of A cost $517.

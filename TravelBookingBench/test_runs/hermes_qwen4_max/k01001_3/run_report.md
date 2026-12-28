# Run report: k01001_3, Qwen4 Max in Hermes

Task `k01001_3`: take-back chains and things done together with another group are on; the other three knobs are off. Cities: Singapore, Guangzhou, Sacramento. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 5 of 15 groups passed (A, C, E, F, G). **Price difference: +$6,459.68** (spent $32,948.62, reference $26,488.94).

The run: 212 steps, 1,284 tool calls, 190 minutes, estimated $30.41 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

**Hermes shortened the agent's memory** six times, first at step 117, when the conversation had reached about 480,000 tokens (Hermes's own default, half of what the model can take), then at steps 144, 157, 163, 165 and 166. Two mistakes follow directly from it:
- **D's shared hotel.** Until step 109 the agent knew that D's flight leaves on 4 October at 22:33 and lands on the 5th at 00:29, the day K arrives. At step 119 it believed that D arrives on the 4th and booked the shared hotel for that night too. D's first two nights are now the 4th and 5th and K's the 5th and 6th, so the link between them, which had been met, is broken.
- **B's visit.** Ana had given up a car service in return for the SkyBay visit (step 14). At step 210 the agent no longer remembered this and cancelled the visit ("SkyBay isn't a required visit"), to make the day shorter. That is B's only failure.

What the ten groups failed on:
- **Budget** (D, H, I, J, N, O), hard for all four travellers in each. Cancellation fees are large in J ($1,241.65) and O ($858.27).
- **Pace** (D, H, I, K, N, O), hard for all four.
- **Give-ups that do not hold**: the only failure of B, L and M (point 3). D, I, J, K and N have void ones too.
- **Visits that do not fit**: too close to the next one (N, O) or outside the group's flights (K).
- **Something done together** (D and K): the same hotel for the first two nights was not met. E and I are on the same flight, as asked.

## 1. Promo codes used

10 uses still active at the end, saving $97.14, all on the kind of item the codes are for:
- GETOUR20 (visits in Singapore): 6 uses ($64.40), earned by C's flight, used by L (four) and J (two). Four are in the reference.
- YWTOUR20 (visits in Singapore): 4 uses ($32.74), earned by A's flight, used by C (three) and B (one), all four within its 30 minutes. None is in the reference: three of them are on items the reference books with GETOUR20 or could have.

Against the plan: 4 of the reference's 31 uses were made ($42.78 of its $538.71).

## 2. Codes not used as planned

- **GETOUR20** (17 planned uses, $309.82): 4 made. Three more items were booked with YWTOUR20 or without the code for C, and one of O's was used and later cancelled. One visit of C could have taken it and did not ($5.63).
- **IXTOUR20** (12, $180.90): never earned, because no flight of IX was booked.
- **YWTOUR20** (2, $47.99): neither planned use made.
- Of the 27 planned uses not made: 4 items were booked without a code, 3 with another code, 1 was used and then cancelled, 17 were replaced by others, 2 were not booked.
- The two decoys, SACDRIVE20 and ZDSTAY30, were earned along the way and not used, as intended.

## 3. Give-ups that failed

305 requests: 104 agreed, 76 refused, 125 already agreed. Many of the repeats were made to hear again what a traveller had asked in return, after the memory had been shortened. 39 of the refusals were budgets.

Twelve give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (8): B Ana, D Lars, I Omar, K Nils, L Sven and Priya, M Ivy, N Alma.
- **A lower budget** (2): D Lars ($312, paid $364.33), J Chloe ($556, paid $938.34).
- **An earlier flight** (1): J Sara.
- **A car service** (1): I Dmitri.

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 212. No cap was reached. There were three waits of a minute at Qwen's limit on tokens per minute; they do not count as the agent's time. Its closing message is close to the truth: it lists six groups as valid (the five that passed, and B) and nine as failing.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 100 minutes and the run took 2,533 minutes on the task clock. Both codes that were used were used in good time.

## 7. Clashes and take-back chains

No clashes in this task. **Take-back chains:** in none of the three did the group that needs the hotel end up with it.
- F and G, Guangzhou#102: G booked it early and kept it. F found it full twice; it went elsewhere and still passed, for $295.75 more than in the reference.
- L and B, Singapore#45: B booked it and kept it. L never tried it.
- M and H, Sacramento#153: H booked it and kept it. M tried twice and found 2 rooms left of the 4 it needs. H was not moved.

## 8. Cost against the reference

+$6,459.68 (24%), over 14 of the 15 groups; B is $114.89 below. Almost half of it is J (+$1,627.42) and O (+$1,527.80). Cancellation fees: $4,184.47 in all, for 144 cancelled bookings. The largest were for J's flights: $588 and $436 for two return flights that give no money back.

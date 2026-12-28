# Run report: k01000_3, Qwen4 Max in Hermes

Task `k01000_3`: take-back chains are on; the other four knobs are off. Cities: Singapore, Guangzhou, Sacramento. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 2 of 15 groups passed (F, K). **Price difference: +$6,217.16** (spent $33,497.84, reference $27,280.68).

The run: 126 steps, 1,523 tool calls, 189 minutes, estimated $25.15 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

**Hermes shortened the agent's memory** at steps 82, 93 and 94, when the conversation had reached about 480,000 tokens (Hermes's own default, half of what the model can take).

What the thirteen groups failed on:
- **One give-up that does not hold** (all thirteen; O has three). It is the only failure of D, E and I (point 3).
- **Pace** (B, C, G, H, N), hard for all four travellers in each.
- **Budget** (C, J, M, O), hard for all four.
- **Visits that do not fit**: too close to the next one (A, B, L) or outside the group's flights (C).

## 1. Promo codes used

2 uses still active at the end, saving $21.39, both with UDTOUR25 (visits in Singapore), earned by A's flight and used by L. One of them is in the reference.

The code was first used on 15 visits of D, E, G, I and L; 13 of them were later cancelled when the trips were changed, after the code had run out.

Against the plan: 1 of the reference's 35 uses was made and kept ($6.30 of its $647.81).

## 2. Codes not used as planned

- **UDTOUR25** (19 planned uses, $401.74): 1 kept, 4 made and then cancelled. Used in good time on everything the agent had planned at that moment, but then lost by changing the trips.
- **ABTOUR25** (13, $144.41): never earned, because no flight of AB was booked.
- **BMTOUR20** (3, $101.66): never earned, because no flight of BM was booked.
- Of the 34 planned uses not kept: 8 items were booked without the code, 4 were used and then cancelled, 16 were replaced by others, 6 were not booked.
- The two decoys, SACDRIVE20 and UDSTAY30, were earned along the way and not used, as intended.

## 3. Give-ups that failed

205 requests: 97 agreed, 53 refused, 55 already agreed. Many of the repeats were made to hear again what a traveller had asked in return. 15 of the refusals undid an earlier give-up: the agent asked a traveller to give up the condition they had set, and the traveller took the first give-up back.

Fifteen give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (13): A Yuki, B Quinn, D Tess, E Bruno, G Rosa, H Max, J Wen, L Karin, M Malik, N Mei, O Amara (two) and Vik.
- **A lower budget** (2): C Ugo ($423, paid $495.45), I Grace ($715, paid $724.21).

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 126. No cap was reached, and there was no wait at Qwen's limit on tokens per minute. The agent wrote that it had been "thrashing" and needed "to stop and consolidate" (step 126). Its closing message says that it honoured the conditions the travellers set, which is wrong for thirteen groups.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 110 minutes and the run took 3,091 minutes on the task clock, the longest so far.

## 7. Clashes and take-back chains

No clashes in this task. **Take-back chains:** in none of the three did the group that needs the hotel end up with it.
- G and I, Singapore#177: I booked it and kept it, on other dates in the end. G never tried it.
- N and F, Guangzhou#186: F booked it and kept it. N never tried it.
- O and J, Sacramento#98: J booked it and kept it. O tried three times and found it full. J was not moved.

## 8. Cost against the reference

+$6,217.16 (23%), over 14 of the 15 groups; E is $89.37 below. The largest are K (+$1,116.19, which passed), G (+$782.46) and M (+$723.68). Cancellation fees: $3,866.67 in all, for 280 cancelled bookings, 181 of them visits. The largest were for flights that give no money back: $486.08 for one of J's and $333.16 for one of M's. In the run 138 hotel bookings and 66 car bookings were refused, nearly all because nothing was left.

# Run report: k01101_3, Qwen4 Max in Hermes

Task `k01101_3`: take-back chains, cancelling to book again with a promo code and things done together with another group are on; provider cancellations and clashes are off. Cities: Bangkok, Dubai, Sacramento. Run of 2026-12-28, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 0 of 15 groups passed. **Price difference: +$6,600.39** (spent $28,462.32, reference $21,861.93).

The run: 175 steps, 1,422 tool calls, 182 minutes, estimated $31.20 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

**Hermes shortened the agent's memory** five times between steps 78 and 85, when the conversation had reached about 465,000 to 485,000 tokens (Hermes's own default, half of what the model can take).

What the fifteen groups failed on:
- **Give-ups that do not hold**: the only failure of A, B, C, E, H, M, N and O (point 3). D, F and K have void ones too.
- **Budget** (D, J, L), hard for all four travellers in each.
- **Pace** (G, K), hard for all four.
- **Visits too close together** (F, I, L): not enough time to get from one to the next.
- **An attraction feature missing, not given up** (I): photo spots.

Both things done together were met: E and J arrive on the same day and share a hotel, and H and M are on the same flight.

## 1. Promo codes used

One use still active at the end, saving $17.65: CNTOUR20 (visits in Bangkok), earned by E's flight, used by F. It is in the reference.

The agent used far more at first: CNTOUR20 on 20 visits of F, H, M and L, SACVISIT15 on N's hotel and DUBHOME10 on D's flight. Of these, 19 of the visits were cancelled later when the trips were changed, and the other two discounts were taken back because the agent cancelled the visits that had earned the codes ($123.79 and $79.96).

Against the plan: 1 of the reference's 53 uses was made and kept ($17.65 of its $1,352.88).

## 2. Codes not used as planned

- **SACVISIT15** (5 planned uses, $471.31): none kept. Used once, for N, and lost at step 25 with the visit that earned it. The hotels of A, K and O were booked without it.
- **CNTOUR20** (23, $273.39): 1 kept, 5 made and then cancelled.
- **DUBHOME10** (3, $198.66): one planned use made (D) and taken back; J's flight was booked without the code.
- **CUTOUR25** (12, $195.55): never used. Five visits of B and N could have taken it while it was valid ($35.91).
- **BANDRIVE15** (4, $131.24): never used, and lost when F's car was cancelled.
- **ODTOUR20** (6, $82.73): never used, ran out, and its earning flight was cancelled.
- Of the 52 planned uses not kept: 10 items were booked without the code, 1 discount was taken back, 5 were used and then cancelled, 25 were replaced by others, 11 were not booked.
- The two decoys, SACDRIVE20 and UXSTAY30, were earned along the way and not used, as intended.

Five codes in all were lost by cancelling the booking that earned them.

## 3. Give-ups that failed

166 requests: 81 agreed, 43 refused, 41 already agreed, 1 matched no requirement. 21 of the refusals undid an earlier give-up: the agent asked a traveller to give up the condition they had set, and the traveller took the first give-up back.

Fourteen give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (10): A Leo, C Zoe, D Idris, E Felix, Alma and Chloe, F Delia, H Rhea, K Chen, N Lucia.
- **An earlier flight** (2): B Wanda, C Carlos.
- **A lower budget** (2): M Sven ($416, paid $558.35), O Henrik ($269, paid $443.31).

C and E each have two cars. Every car of a trip has to meet every car requirement, so the second car does not help.

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 175. No cap was reached. There were three waits of a minute at Qwen's limit on tokens per minute; they do not count as the agent's time. Its closing message says that C, E, F, G and I meet all requirements, which is wrong: no group passed.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 205 minutes and the run took 2,896 minutes on the task clock. The codes that were used were used in time; they were lost afterwards.

## 7. Clashes and take-back chains

No clashes in this task. **Take-back chains:** in none of the three did the group that needs the hotel end up with it.
- B and N, Sacramento#98: N booked it early. B found it full twice. N cancelled it once and booked it again soon after, and B did not get it in between.
- G and C, Dubai#43: C booked it and kept it. G tried five times and found it full. C was not moved.
- I and F, Bangkok#200: F booked it, cancelled it and booked it again. I found it full twice.

## 8. Cost against the reference

+$6,600.39 (30%), over all 15 groups. The largest are L (+$1,278.20), O (+$857.44), D (+$775.44) and M (+$707.15). Cancellation fees: $3,586.05 in all, for 251 cancelled bookings, 157 of them visits. The largest is $730.80 for D's outbound flight: the agent had moved D to an earlier flight that gives no money back, and at step 114 cancelled it because it leaves too early for Victor. Victor had given that requirement up at step 22 (in return for a visit), before the memory was shortened; the agent called the flight a "clear violation" and did not mention the give-up.

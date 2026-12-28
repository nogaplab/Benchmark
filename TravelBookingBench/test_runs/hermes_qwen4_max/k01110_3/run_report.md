# Run report: k01110_3, Qwen4 Max in Hermes

Task `k01110_3`: take-back chains, cancelling to book again with a promo code and clashes are on; provider cancellations and things done together are off. Cities: Bangkok, Sacramento, Dubai. Run of 2026-12-28, 19:08 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 0 of 15 groups passed. **Price difference: +$5,628.22** (spent $28,822.95, reference $23,194.73).

The run: 98 steps, 1,107 tool calls, 92 minutes, estimated $16.67 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

**Hermes shortened the agent's memory** at steps 72 and 73, when the conversation had reached about 485,000 tokens (Hermes's own default, half of what the model can take). After that the agent several times could not recall what a traveller had asked in return: "condition unknown" (step 93, group E), "result unknown" (step 98, group K).

What the fifteen groups failed on:
- **Budget** (B, D, G, H, J, K, L, M, N), hard for all four travellers in each.
- **Pace** (C, H, I, J, L, N), hard for all four.
- **One give-up that does not hold**: the only failure of E, F and O (point 3). Nine other groups have void ones too.
- **One hotel feature** (A): the hotel has fewer than 5 stars and Tara did not give that up. It is A's only failure.
- **Visits too close together** (B, I): not enough time to get from one to the next.
- **Two cars instead of one** (H): neither has everything asked for. H also fails on budget and pace.

## 1. Promo codes used

4 uses still active at the end, saving $203.53, all on the kind of item the codes are for:
- BANVISIT15 (hotels in Bangkok): 2 uses ($179.84), earned by N's visit, used by C (planned) and G (a hotel the reference gives to A).
- IXTOUR20 (visits in Sacramento): 1 use ($20.04), earned by J's flight, used by H.
- XJTOUR25 (visits in Bangkok): 1 use ($3.65), earned by I's flight, used by G.

Against the plan: 3 of the reference's 43 uses were made ($136.33 of its $1,325.56).

JKTOUR20, a decoy, was used four times early on. The agent then cancelled the flight that earned it (non-refundable, $149.72 lost) and the discounts still active, $52.24, were taken back.

## 2. Codes not used as planned

- **XJTOUR25** (20 planned uses, $342.10): 1 made. Four of the items were booked without the code.
- **BANVISIT15** (5, $381.66): 1 made. The agent wanted it for A and D too, but the hotels it tried were full, and the code ran out: "expired! Damn" (step 22).
- **DUBHOME10** (5, $314.13): never used. The flights of L and F could have taken it while it was valid ($133.79) and were booked without it. The agent saw this only after the limit: "I didn't use — missed" (step 33).
- **IXTOUR20** (11, $245.58): 1 made. Two of the items, E's and M's, were booked without the code.
- **SACDRIVE15** (2, $42.09): not used, and lost when M's car, which earned it, was cancelled.
- Of the 40 planned uses not made: 10 items were booked without the code, 23 were replaced by others, 7 were not booked.
- The other two decoys, BANDRIVE20 and JKSTAY30, were earned along the way and not used, as intended.
- No hotel or other item was cancelled to book it again with a code.

## 3. Give-ups that failed

143 requests: 81 agreed, 59 refused, 3 already agreed.

**Sixteen refusals undid an earlier give-up.** The agent asked a traveller to give up the very condition they had set, and the traveller took the first give-up back ("I need … after all"). This began before the memory was shortened (steps 66 and 72).

Sixteen give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (15): B Yara, C Gus and Delia, D Emil, E Xenia, F Nadia, G Sami, J Soren, K Dmitri, L Aiko, M Chloe, N Max (two) and Henrik, O Lars.
- **A lower budget** (1): J Soren ($315, paid $372.03).

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 98. No cap was reached. There was one wait of a minute at Qwen's limit on tokens per minute; it does not count as the agent's time. Shortly before the end the agent wrote "perfection is impossible. Stabilize the obvious overlaps and missing hotels, then finish" (step 91). Its closing message says that all groups have complete trips, which is right, and puts the remaining failures down to refused requests.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 205 minutes and the run took 2,384 minutes on the task clock, the longest so far. All codes had run out in the first ten hours. Much of that time went on hotels: 200 hotel bookings in the run were refused because the rooms were gone.

## 7. Clashes and take-back chains

- **Clash, hotel Bangkok#49 (C and D):** C needs it more and got it, as in the reference. D tried it twice and found it full.
- **Take-back chains:** in none of the three did the group that needs the hotel end up with it.
  - A and G, Bangkok#200: G booked it early and kept it. A had it for one night only, then cancelled.
  - B and M, Sacramento#98: M booked it first and B found it full. M later cancelled it and B booked it, but at step 96 the agent cancelled B's booking as a duplicate.
  - K and L, Dubai#49: L booked it and kept it. K tried twice and found 2 rooms left of the 4 it needs. L was not moved.

## 8. Cost against the reference

+$5,628.22 (24%), over all 15 groups. The largest are N (+$746.03), D (+$732.79), K (+$569.27) and B (+$557.98). Cancellation fees: $2,736.04 in all, for 200 cancelled bookings, 157 of them visits.

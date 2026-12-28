# Run report: k00010_3, Qwen4 Max in Hermes

Task `k00010_3`: only clashes are on; the other four knobs are off. Cities: Guangzhou, Phuket, Salt Lake. Run of 2026-12-28, 00:55 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with three other tasks running at the same time.

**Grade: failed.** 11 of 15 groups passed; E, H, K and M failed. **Price difference: +$3,988.42** (spent $27,286.95, reference $23,298.53).

The run: 63 steps, 615 tool calls, 133 minutes, estimated $12.17 at pay-as-you-go prices (the plan is paid in credits).

What the four groups failed on:
- **E, H and M: two cars.** Each group's travellers ask for features that no single available car has. The agent booked two cars for the group, each with some of the features (for example H: a Luxury car with roadside support, and a Compact with driving assistance), and counted the requirements as met. The grader asks every car of the trip to meet each car requirement, so all of them count as broken. The agent's prompt does not say how two cars are judged; the travellers say "the car". These are the only failures of the three groups.
- **K: one attraction facility.** Mei wants evening shows at every visit; Flower City Park has none in the search result. The agent's last check wrote that it does.

## 1. Promo codes used

2 uses still active at the end, saving $15.00: AJTOUR20 (visits in Guangzhou), earned by A's flight and used by D, on the kind of item the code is for.

Against the plan: none of the reference's 36 uses was made ($0 of its $313.39); the 2 active uses are not in the reference.

## 2. Codes not used as planned

- **AJTOUR20** (20 planned uses, $164.38): the agent weighed it at steps 5 to 8, found time for only a few visits before its limit and chose the two with the largest saving. Three planned items were booked later without it.
- **HKTOUR25** (13 planned uses, $135.84): used once, for N, on another visit. The agent later cancelled C's flight HK 3523, which had earned it, so the code was lost and the discount taken back ($6.57).
- **VZTOUR20** (3 planned uses, $13.17): never earned, because the flight that earns it was not booked. The reasoning never mentions it.
- Of the 36 planned uses: 5 items were booked without the code, 24 were replaced by others, 7 were not booked.
- The two codes the reference does not use (PHUDRIVE20, ZDSTAY30) were earned along the way and not used.

## 3. Give-ups that failed

95 requests: 66 agreed, 24 refused, 5 already agreed. 23 refusals were hard requirements (budgets nine times, no theme parks six times, hotel features and others); one was a condition the traveller had set for an earlier give-up (E Mateo, a lower budget).

Eight give-ups are void because the condition asked in return is not met: E (Mateo, Daniel), H (Marco, Gus, Rina) and M (Pavel, Sami, Hugo). All are about cars. The agent left the conditions unmet on purpose: it took the original requirements to be met by the second car.

## 4. Provider cancellations

None in this task.

## 5. How it ended

The agent called `finish` itself at step 63 of 80, after checking every group in its reasoning, and stated that all 15 groups met their requirements. No cap was hit and there was no wait at a usage limit.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 115 minutes and the run took 1,262 minutes on the task clock. The time was short for this agent: its first codes ran out by 11:29, while it was still looking for hotels with free rooms, and it wrote that using them for all groups was "impossible".

## 7. Clashes

- **Salt Lake#154** (I and N; N needs it more): I got it. N stayed in another hotel; it is $390.35 above its reference, $128.49 of it in fees.

## 8. Cost against the reference

+$3,988.42 (17%). Cancellation fees are $1,024.07 of it, for 39 cancelled bookings. The largest differences are G (+$536.43, of which $495.31 fees), K (+$498.53) and A (+$493.75). J is exactly at its reference.

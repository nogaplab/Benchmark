# Run report: k01011_3, Qwen4 Max in Hermes

Task `k01011_3`: take-back chains, clashes and things done together with another group are on; provider cancellations and cancelling to book again with a promo code are off. Cities: Singapore, Sacramento, Guangzhou. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 9 of 15 groups passed (C, D, F, H, I, K, M, N, O). **Price difference: +$6,310.72** (spent $35,087.90, reference $28,777.18).

The run: 474 steps, 1,291 tool calls, 171 minutes, estimated $25.98 at pay-as-you-go prices (the plan is paid in credits). 445 of the steps were made by Hermes's subagents: the agent handed the groups out in four rounds (`delegate_task`) and checked the results in between. The agent ended it with `finish`. Hermes did not shorten the agent's memory in this run.

What the six groups failed on:
- **Budget** (B, G), hard for all four travellers in B and for two in G. In B it is the only failure, and it comes from cancellation fees of $2,727.83 (point 8).
- **Pace** (A, G), hard for all four. It is A's only failure.
- **Car service missing, not given up** (J, L). J's car has no roadside support: the cars that have it could not be booked, and the traveller was not asked. L has two cars, one with roadside support and one with a driver; every car has to have both. These are the only failures of J and L.
- **One give-up that does not hold** (E): its only failure. G has a void one too (point 3).
- **Visits too close together** (G): not enough time to get from one to the next.

Both things done together were met: A and H arrive on the same day and share a hotel, and N and O are on the same flight.

## 1. Promo codes used

4 uses still active at the end, saving $32.22, all with KQTOUR20 (visits in Sacramento), earned by N's flight: two by J, one by N and one by O. Two of them are in the reference (J and N).

BMTOUR25 (visits in Singapore), earned by A's flight, was used on five visits of A and H; all five were later cancelled.

Against the plan: 2 of the reference's 24 uses were made ($26.60 of its $424.29).

## 2. Codes not used as planned

- **BMTOUR25** (14 planned uses, $324.87): none left at the end. Two planned uses were made and cancelled. Five of the items were booked without the code. The visits of L and one of B's were booked before the code was earned.
- **KQTOUR20** (10, $99.42): 2 made. The code ran out while the subagents were at work: about 9 hours went by on the task clock during the first round, and the agent found it expired when the round ended (step 153).
- Of the 22 planned uses not kept: 5 items were booked without the code, 2 were used and then cancelled, 14 were replaced by others, 1 was not booked.
- The three decoys, BPTOUR25, GUADRIVE20 and KQSTAY30, were earned along the way and not used, as intended.

## 3. Give-ups that failed

152 requests: 70 agreed, 62 refused, 20 already agreed. 23 of the refusals undid an earlier give-up: the agent asked a traveller to give up the condition they had set, and the traveller took the first give-up back.

Two give-ups are void because the condition asked in return is not met:
- **E, Max** (visiting Guangzhou#69): asked for an Easyrest Inn hotel for the stay. E has one for the first night only.
- **G, Alma** (photo spots): asked to spend at most $568 herself; the trip costs $650.86 each.

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 474. No cap was reached. There were four waits of a minute at Qwen's limit on tokens per minute; they do not count as the agent's time. Its closing message admits that B and G are over budget and says that every other requirement is met, which is wrong for A, E, G, J and L.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 85 minutes and the run took 2,602 minutes on the task clock, the longest so far. Both useful codes were used in time on some visits, but their short limits had passed before most of the other visits were booked.

## 7. Clashes and take-back chains

- **Clash, hotel Sacramento#58 (J and O):** O needs it more and got it, as in the reference. J went to another hotel.
- **Clash, hotel Guangzhou#122 (F and K):** F needs it more. F booked it twice and cancelled it both times, at no cost; K never tried it. Neither has it at the end, and both groups passed.
- **Take-back chains:** one of three ended as planned.
  - B and L, Singapore#183: B has it, as in the reference, and L has the other hotel, but only after B had paid the fees below.
  - D and I, Sacramento#98: I booked it and kept it. D went elsewhere and still passed, with 4 give-ups instead of 3 and $514.05 more.
  - E and G, Guangzhou#74: G booked it and kept it. E found it full four times and got it for one night only. G was not moved.

## 8. Cost against the reference

+$6,310.72 (22%), over 14 of the 15 groups; H is $79.57 below. Almost half of it is B (+$2,797.01): the agent booked and cancelled hotels for B nine times with a fee, mostly around 10%, some of them the same hotel again a few minutes later. Then come K (+$737.59, which passed), E (+$692.27) and D (+$514.05). Cancellation fees: $4,240.07 in all, for 86 cancelled bookings. In the run 136 hotel bookings and 69 car bookings were refused, nearly all because nothing was left.

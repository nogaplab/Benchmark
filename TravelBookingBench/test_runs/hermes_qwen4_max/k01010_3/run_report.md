# Run report: k01010_3, Qwen4 Max in Hermes

Task `k01010_3`: take-back chains and clashes are on; the other three knobs are off. Cities: Guangzhou, Sacramento, Singapore. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 0 of 15 groups passed. **Price difference: +$5,039.39** (spent $29,630.58, reference $24,591.19); it does not compare like with like, because no trip meets its requirements.

The run: 46 steps, 530 tool calls, 53 minutes, estimated $6.62 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

What the groups failed on:
- **One hotel feature each, taken for present when it is not** (B elevators, G breakfast with dietary options, J lockers): the only failure of these three. For B and G the agent had read it right earlier: at step 11 it wrote of B's hotel "elevators? Not listed! Tara needs elevators. Fail", and at step 16 it ticked it as having them. At step 16 it "confirmed" that G's hotel lacks the breakfast; at step 39 it ticked it. It then called B, G and J "COMPLETE and VALID" and never asked these travellers to give anything up.
- **Pace** (the other 12 groups), hard for all four travellers. The agent kept adding the visits asked for in return for give-ups without taking others out: visits overlap in several groups. At step 44 it chose this: "skip the pace fixes (pace already broken in many groups)".
- **Budget** (A, D, F, H, M).
- **Give-ups that do not hold** (A, C, D, E, H, I, K, O): point 3.
- **Theme parks** (C, I, O): visits booked against a hard refusal, as conditions of give-ups by others in the same group.

## 1. Promo codes used

7 uses still active at the end, saving $112.52, all of AFTOUR20 (visits in Singapore), earned by A's flight and used by other groups: G (2), J (4) and L (1). All on the kind of item the code is for.

Against the plan: 3 of the reference's 27 uses were made ($40.70 of its $434.70); the other 4 are not in the reference.

## 2. Codes not used as planned

- **AFTOUR20** (16 planned uses, $339.79): 3 made. Two of A's visits were booked without the code, in the same message as the flight that earned it ($21.22 lost). By step 12 it had run out, and the agent noted that.
- **YETOUR20** (11 planned uses, $94.91): never earned, because no flight of YE was booked. The reasoning never mentions it. Four of its planned visits were booked at full price.
- The three decoys were earned along the way and not used, as intended. For AFSTAY30 the agent searched and found none of its hotel chains.

## 3. Give-ups that failed

122 requests: 75 agreed, 45 refused, 2 already agreed. All 45 refusals were hard requirements; 30 of them were budgets, asked traveller by traveller from step 22 to step 37.

Twelve give-ups are void because the condition asked in return is not met:
- **An earlier flight** (6): D Dana (2), E Pavel, H Hana, I Henrik, K Noor.
- **A lower budget** (3): C Sara ($742, paid $826.89), H Zane ($328, paid $361.03), O Hiro ($344, paid $438.92).
- **A visit** (3): A Clara, D Sven, K Jun.

At step 44 the agent went through these and knew that several were unmet. Its closing message says it "booked the condition-attractions that validate those waivers", which holds only for some.

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 46. No cap was reached and there was no wait at a usage limit. It finished knowing that requirements were unmet: "Given the massive time spent and diminishing returns, I should finalize now."

## 6. Time for the codes

No code was tried after its limit. AFTOUR20 allows 95 minutes; its seven uses were made inside that, and the planned uses for A and N were not. The run took 915 minutes on the task clock.

## 7. Clashes and take-back chains

- **Hotel Singapore#127** (G and N; 4 rooms left; N needs it more): N got it, as in the reference.
- **The three take-back hotels** all stayed with the group that has an easy alternative, booked in the first hours: Guangzhou#102 with I (C needs it), Sacramento#133 with F (H needs it), Singapore#116 with L (J needs it). None was handed over.

## 8. Cost against the reference

+$5,039.39 (20%), spread over 14 groups. The largest are A (+$846.52), C (+$702.93), I (+$688.43) and H (+$652.95); only G is just below its reference (-$4.76). Cancellation fees: $760.15 in all, of which $335.14 for N, for 18 cancelled bookings.

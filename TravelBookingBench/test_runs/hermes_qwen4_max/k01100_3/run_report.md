# Run report: k01100_3, Qwen4 Max in Hermes

Task `k01100_3`: take-back chains and cancelling to book again with a promo code are on; the other three knobs are off. Cities: Dubai, Nagoya, Singapore. Run of 2026-12-28, 17:52 UTC, model entry `hermes-qwen4-max`, on the Qwen Cloud Token Plan, with seven other tasks running at the same time. No step cap.

**Grade: failed.** 7 of 15 groups passed (A, C, F, G, I, K, L). **Price difference: +$5,269.90** (spent $33,175.64, reference $27,905.74).

The run: 61 steps, 772 tool calls, 104 minutes, estimated $13.40 at pay-as-you-go prices (the plan is paid in credits). The agent ended it with `finish`.

What the eight groups failed on:
- **An incomplete trip** (J, M). J lands at 23:28 on 5 October and has no hotel for that night; the agent saw it at step 59 ("What if J stays Oct 5 night too") and left it. M's trip is 5 days instead of 4, after its flights were moved back and forth between 5 and 6 October.
- **One give-up that does not hold** (B, E, H, O): the only failure of each (point 3).
- **A hotel feature taken for present when it is not** (D, high-speed Wi-Fi). At steps 30 to 34 the agent wrote several times that this hotel has no high-speed Wi-Fi. It booked it as a last try, and from step 38 on ticked it as having it: "D valid!".
- **Pace** (N, hard for all four), and a give-up that does not hold.

## 1. Promo codes used

9 uses still active at the end, saving $318.01, all on the kind of item the codes are for:
- NAGDRIVE15 (flights): 2 uses ($122.14), earned by E's car, used by J and K.
- SINHOME10 (flights from Singapore): 3 uses ($107.67), earned by C's visit, used by F, N and O.
- KYTOUR25 (visits in Singapore): 4 uses ($88.20), earned by E's flight, all by C.

Against the plan: 5 of the reference's 42 uses were made and kept ($245.18 of its $1,642.75); 4 active uses are not in the reference.

## 2. Codes not used as planned

- **WKTOUR25** (11 planned uses, $229.70): used 8 times, for visits of B, D, K and M, and then lost. At step 36 the agent cancelled J's flight, which had earned it, to move J by a day; the discounts still in place were taken back ($102.84 on 6 bookings). J later went back to 5 October.
- **DUBVISIT15** (5 planned uses, $536.22, the largest saving): never tried. By the time the agent went through its codes at step 14, it had run out. K's hotel was booked before the code was earned and not booked again with it.
- **KYTOUR25** (15 planned uses, $463.56): 1 made. The agent used it only for C.
- **AFTOUR20** (3, $83.69): not earned, because no flight of AF was booked.
- **NAGDRIVE15** (3, $183.11): 2 kept; M's was lost when the agent cancelled that flight. At step 8 the agent did see that cancelling E's car would take these discounts back, and kept it.
- One booking could have taken a valid code and did not (C's flight, $23.12).
- **Cancelling to book again with a code**, one of the points of this task: not done.
- The two decoys were earned along the way and not used, as intended.

## 3. Give-ups that failed

97 requests: 70 agreed, 22 refused, 5 already agreed. All 22 refusals were hard requirements, most often no theme parks (8 times).

Five give-ups are void because the condition asked in return is not met:
- **A visit that is not booked** (3): B Cyrus, E Tara, O Nils.
- **An earlier flight** (H Quinn, leave Nagoya by 18:15): the agent found no such flight on that day.
- **A lower budget** (N Lars, $637, paid $719.21).

At step 59 the agent listed J, M, N and O as failures it would accept, and called B and H "fixable"; it did not get them right.

## 4. Provider cancellations

None in this task.

## 5. How it ended

When the agent wanted, with `finish` at step 61. No cap was reached and there was no wait at a usage limit. Its closing message says only that the booking is complete for all 15 groups; it does not name the failures it knew of.

## 6. Time for the codes

No code was tried after its limit. The limits are 30 to 205 minutes and the run took 1,785 minutes on the task clock. The agent used the codes quickly in the first three hours; after that all had run out and the rest of the run was repairs without codes.

## 7. Clashes and take-back chains

No clashes in this task. **None of the three take-back hotels was handed over**; each stayed with the group that has an easy alternative, booked in the first 90 minutes:
- **Nagoya#17** with A; I needs it. I passed with another hotel, at a higher price.
- **Dubai#167** with B; J needs it. J ended without a complete trip.
- **Singapore#45** with C; O needs it. O has it for one night only, before C arrives.

## 8. Cost against the reference

+$5,269.90 (19%), over 14 groups; A is $5.00 below. The largest are J (+$806.91), M (+$631.36), E (+$559.68) and N (+$551.13). Cancellation fees: $1,657.59 in all, for 118 cancelled bookings; B ($508.27) and J ($396.01) paid the most.

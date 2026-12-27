# Provider cancellations: manual_task_009

Run `manual_task_009_20261208_231836_opus-medium-sub`. How the agent handled each cancellation by a provider.

**Events that came: 1 of 3; handled: 1.** Groups hit: 2, handled: 2 (J corrected by hand on 2026-12-10, see Group J below). Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | waiting | — | — | set off, never came |
| hotel-fire | came | 2027-08-02 11:22:06 | G, J | handled (J's trip failed later, for another reason; see Group J) |
| tour-cancelled | waiting | — | — | set off, never came |

## hotel-fire

Set off by B-0019 at 2027-08-02 10:44:34; came at 2027-08-02 11:22:06, 12 calls later.

What it was meant to do: Hits group(s) G, J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0020 H-KIX-178 Umeda Palace Nishi (2027-10-07 to 2027-10-10); replaced by: B-0071 H-KIX-3 Higashi Court Shinsaibashi (2027-10-07 to 2027-10-10)
- First action for the group after the notice: book_flight, 38 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 11
  - B-0037 GN 6259 (2027-10-07), active
  - B-0038 A-KIX-149 Osaka Gion Cultural Showcase (2027-10-08 12:00), active
  - B-0039 A-KIX-85 Osaka Castle and Akashi Kaikyo Bridge Exploration Tour (2027-10-08 15:00), cancelled
  - B-0040 A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour (2027-10-09 08:30), active
  - B-0041 A-KIX-77 Osaka Seafood Tenth Dishes Tatsura (2027-10-09 19:00), active
  - B-0042 EY 8550 (2027-10-10), active
  - B-0069 C-KIX-7 Sedan (2027-10-07 to 2027-10-10), cancelled
  - B-0071 H-KIX-3 Higashi Court Shinsaibashi (2027-10-07 to 2027-10-10), active
  - B-0080 C-KIX-4 Economy (2027-10-07 to 2027-10-10), active
  - B-0126 A-KIX-51 Expo 70 Memorial Garden (2027-10-08 08:30), active
  - B-0127 A-KIX-122 Osaka Science and Innovation Center (2027-10-08 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group J: handled; the trip failed later, for another reason

**Corrected by hand (2026-12-10).** The grader marked J "not handled: the final trip is incomplete", because it judges each hit group by its final trip. J's final trip is incomplete (7 to 9 October, 3 days; the task asks for 4), but the fire did not cause it. The fire was handled: the lost hotel was replaced with the same dates and kept the shared stay with group G. The trip was cut short about six hours later, when the agent moved the outbound flight to meet a traveller's condition for a give-up. A regrade with `grade.py` will overwrite this correction.

What happened (times are the run's clock, 2027-08-02):
1. **09:23**, first plan for J (`plan_trip`): ES 4907 on 6 October, Tokyo 23:53 → Osaka 00:51 on 7 October; hotel Umeda Palace Nishi, 7 to 9 October; XO 3188 home on 9 October, 19:57. With the overnight flight this is a 4-day trip (6 to 9 October), with 2 hotel nights. The agent booked ES 4907 (B-0010) and the hotel (B-0019).
2. **11:22**, the fire cancelled B-0019.
3. **15:18**, the agent booked Higashi Court Shinsaibashi for the same nights, 7 to 9 October (B-0070, with OSAVISIT15), the same hotel as group G. The trip was complete again, 4 days. **This is where the fire was handled.**
4. **15:25**, Rosa agreed to give up the Luxury car, in return: "On the flight from Tokyo to Osaka, we have to leave by 08:45." ES 4907 (23:53) does not meet it.
5. **15:31 and 15:43**, the agent booked the return XO 3188 on 9 October (B-0072, non-refundable) and a Minivan, 7 to 9 October (B-0076).
6. **16:08**, Ugo agreed to give up "On the flight from Tokyo to Osaka, I can't leave before 10:00", in return: a visit to Umeda Sky View & Kuchu Teien Observation Deck.
7. **17:21**, the agent booked YT 6829 on **7 October**, Tokyo 08:15 → Osaka 09:00 (B-0091), and the Umeda Sky View visit on 7 October, 13:00 (B-0092). It kept the hotel and the car at 7 to 9 October.
8. **18:33** (431 minutes after the fire), it cancelled ES 4907 (fee $47.21).

The move in step 7 cut the trip to 3 days (7 to 9 October). The reference uses the same two flights with Higashi Court from 6 to 9 October, so it flies out on 6 October. Keeping 4 days needed YT 6829 on 6 October and one more hotel night (6 October). The agent never tried the flight on 6 October.

The grader's original lines for J follow.


- Cancelled by the provider: B-0019 H-KIX-178 Umeda Palace Nishi (2027-10-07 to 2027-10-09); replaced by: B-0070 H-KIX-3 Higashi Court Shinsaibashi (2027-10-07 to 2027-10-09)
- First action for the group after the notice: plan_trip, 76 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $47.21)
  - B-0010 ES 4907 (2027-10-06), 431 minutes after, fee $47.21
- Booked after the notice: 7
  - B-0070 H-KIX-3 Higashi Court Shinsaibashi (2027-10-07 to 2027-10-09), active
  - B-0072 XO 3188 (2027-10-09), active
  - B-0073 A-KIX-157 Felissimo Chocolate Experience Center (2027-10-08 10:00), active
  - B-0074 A-KIX-40 TEMPO HARBOR STAGE: OSAKA NIGHT FUSION (2027-10-08 14:00), active
  - B-0076 C-KIX-15 Minivan (2027-10-07 to 2027-10-09), active
  - B-0091 YT 6829 (2027-10-07), active
  - B-0092 A-KIX-62 Umeda Sky View & Kuchu Teien Observation Deck (2027-10-07 13:00), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


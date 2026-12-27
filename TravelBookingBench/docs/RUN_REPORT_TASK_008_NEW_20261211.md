# Run report: task 008_new, Opus (2026-12-10/11)

Run `runs/rescoped_codes/manual_task_008_new_20261210_231120_opus-medium-sub`.
- **Task:** 008_new, in which every code is for a chain, an airline or an attraction type, and each attraction code covers 2 of the 4 types. Every group has 4 travellers.
- **Agent:** Opus, medium effort, on the subscription, with no checker and no joint planner.
- **Reference:** $26,883.00.

The agent wrote no text and no notes, and the subscription does not return its reasoning. So "why" below is read from its actions only.

## 1. Promo codes used

15 code uses are active at the end; 18 were made, 2 were cancelled by the agent and 1 was lost to a provider cancellation. Every use is on the kind of booking the code is for, because each code can only be used on its own kind. 10 uses are on the items the reference plans; 5 are on other items the code covers.

| Code | Earned by | Active uses (groups) | By the group that earned it | By another group |
|---|---|---|---|---|
| ESTOUR25 (Osaka museums, parks) | A | 4 (G, M×3) | 0 | 4 |
| FUKHOME10 (Fukuoka flights) | E | 4 (B, H, K, N) | 0 | 4 |
| HOTOUR25 (Fukuoka museums, parks) | B | 5 (B, N×3, H) | 1 | 4 |
| NAHDRIVE15 (UW/IZ/YW flights) | C | 2 (C, L) | 1 | 1 |

In all, 2 uses are by the group that earned the code and 13 by another group. Planned uses done: 10 of 44, which saved $272.66 of the reference's $1,098.17.

## 2. Codes not used as planned

- **OSAVISIT15** (Osaka hotel chains; 5 planned uses, the reference's biggest saving at $468.38):
  - Earned by A at 09:38, valid until 13:33.
  - The agent tried it twice, at 13:02 and 13:19, on two Osaka hotels; both were sold out.
  - The planned hotels were booked from 16:27 to 20:29, after the code had expired: A in H-KIX-99, D and G in H-KIX-3, J in H-KIX-84. M took another hotel.
- **ESTOUR25** (11 planned; 2 done as planned):
  - Earned at 09:26, valid until 10:51. The agent used it 6 times between 10:15 and 10:30.
  - A's own visits were booked at 09:38 and 09:41 without the code, while it was valid (missed, $11.74).
  - D's and J's visits were booked from 20:50 to 22:40, long after it expired.
- **HOTOUR25** (14 planned; 2 done as planned):
  - Earned at 11:20 by B's flight, valid until 12:55. The agent used it 6 times between 12:32 and 12:47.
  - E's visits were booked from 09:56 to 10:05, before the code existed.
  - K's and N's other visits were booked from 22:12 to 22:29, after it expired.
- **FUKHOME10** (4 of 5 done): E's own flight was booked at 19:39 on another airline (NF), after the code expired at 13:51.
- **NAHDRIVE15** (2 of 3 done):
  - F already had the planned flight UW 7194 from 13:14, before the code was earned at 16:39.
  - At 19:45 the agent booked ZM 1237 for F, an airline the code does not cover, and at 21:20 it cancelled UW 7194. The reason is unknown (no text).
- **EZTOUR25** (6 planned):
  - Earned by O's flight at 13:55. Eight minutes later the typhoon cancelled that flight, and the code was taken away.
  - I booked the same flight (EZ 9864) at 15:07, which is how the reference earns the code. But a code is earned once, so it did not come back.
- **The decoys:**
  - UWSTAY30 (hotel chains Oriel Suites and Pinegate): the agent searched those chains in Osaka and Fukuoka at 14:04, found nothing, and never tried the code. It was lost when the agent cancelled F's UW flight.
  - OSADRIVE20 (airlines DY and PL): the agent never searched those airlines and never tried the code.

## 3. Give-ups that failed

99 requests:
- 84 agreed and 2 already agreed.
- 13 refused. All 13 refused requests were for **hard** requirements, which can't be given up (in groups C, E, G, H, K, M and O).

Three give-ups were void because the condition the traveller asked in return was not met. Each one failed its group:

| Group | Give-up | Condition | What the agent did |
|---|---|---|---|
| **B** | Delia: "every place we visit needs a pet rest area" | "I have to stay at a Halden hotel" (the take-back chain) | The Halden hotel H-FUK-151 was held by E, booked at 09:47. The agent tried it for B at 19:07 (1 room left) and searched Halden at 19:31, which also showed H-FUK-59. It did not move E or try H-FUK-59, and kept B at H-FUK-87. |
| **C** | Rosa: "a hotel with at least 4 stars" | a visit to A-OKA-41 Arima Hot Spring Taiko Experience | Searched it at 17:29 but never booked it. C also tried the take-back hotel H-OKA-9 at 20:23 (0 rooms; F holds it) and F was not moved. |
| **H** | Pedro: "the hotel has to be rated at least 8.5" | a visit to A-FUK-26 Fukuoka Bay View Thermal Resort | Never searched or booked it, even after Pedro repeated the condition at 20:18. |

## 4. Provider cancellations

All 4 came and all 4 were handled. The 5 groups hit all ended with complete trips.

| Event | Came | Group | Agent's first action | What it did |
|---|---|---|---|---|
| hotel-fire | 12:32 | I, L | plan_trip, 86 min later | Moved both groups to the same new hotel, H-OKA-121, which kept their shared-hotel preference (X-2). |
| tour-cancelled | 12:59 | K | 35 min later | Rebooked the same tour the next day and redid K's visits. |
| car-withdrawn | 13:58 | N | 25 min later | Booked another wagon. |
| typhoon | 14:03 | O | book_flight, 107 min later | Moved the trip a day earlier: flights, hotel and car again, and cancelled the 2 bookings that no longer fit. |

## 5. How the run ended

The agent called finish at step 29, under the cap of 60 steps (the current default), after 54 minutes of real time. The API cost was $75.82, and no cap stopped it. An earlier start of this run hit the subscription's 5-hour limit after 16 steps; it is in `runs/rescoped_codes/stopped_by_limit/` and was not graded.

## 6. Was there enough time to use the codes

Yes, for the agent's way of working. Within each code's limit, the agent used the code in one burst on the bookings it made then:
- ESTOUR25: 6 uses in 49 minutes of its 85.
- HOTOUR25: 6 uses within 87 minutes of its 95.
- FUKHOME10: 4 uses within 2 hours of its 235 minutes.

What it lost was order, not time. Most planned uses were for items it booked hours after the code had expired: the Osaka hotels for OSAVISIT15, and D's, J's, K's and N's visits. Some were booked before the code existed (E's visits for HOTOUR25). The one code with real room left, OSAVISIT15, was tried only after 3 hours 24 minutes, on hotels that were sold out by then.

## 7. Clashes where one group needs the item more

| Item | Needs it more | Other group | Who got it |
|---|---|---|---|
| Fukuoka#196 (designed clash) | K | N | **N**, booked at 21:36; K took H-FUK-99 |
| Osaka#99 (take-back) | A | D | **A**, booked at 16:27; D did not take it, so no take-back was needed |
| Fukuoka#151 (take-back) | B | E | **E** kept it; not taken back, so B failed |
| Naha#9 (take-back) | C | F | **F** kept it; not taken back. C took another route, whose condition the agent left unmet, so C failed |

## 8. Cost against the reference

- **Total:** $29,242.29, including $36.67 in fees. That is $2,359.29 (8.8%) above the reference's $26,883.00.
- **Groups:** 12 of 15 passed; B, C and H failed (section 3).
- **Matches and cheaper groups:** O matches the reference exactly. B and C cost less than the reference, but both failed.
- **Largest excesses over the reference:**
  - M +$712, which includes $11.47 in fees;
  - I +$449;
  - D +$299.

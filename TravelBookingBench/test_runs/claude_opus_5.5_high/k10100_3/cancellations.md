# Provider cancellations: k10100_3

Run `k10100_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 4; handled: 2.** Groups hit: 3, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:05:20 | G | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 10:38:10 | D | handled |
| tour-cancelled | waiting | — | — | set off, never came |
| car-withdrawn | came | 2027-08-02 11:35:10 | O | handled |

## typhoon

Set off by B-0048 at 2027-08-02 12:46:13; came at 2027-08-02 13:05:20, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group G: not handled: the final trip is incomplete

- Cancelled by the provider: B-0048 YT 2769 (2027-10-06); replaced by: B-0133 UE 6440 (2027-10-07)
- First action for the group after the notice: plan_trip, 29 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 3 (fees $25.46)
  - B-0049 BH 7922 (2027-10-09), 743 minutes after, fee $18.28
  - B-0050 A-HKT-4 Phuket: Phi Phi Island by Premium Cruise (2027-10-07 14:00), 704 minutes after, fee $2.44
  - B-0051 A-HKT-87 The Eternal Stone Garden & Phuket Crocodile Sanctuary (2027-10-08 12:00), 826 minutes after, fee $4.74
- Booked after the notice: 14
  - B-0127 H-HKT-189 Rawai Oasis Rawai (2027-10-06 to 2027-10-09), cancelled
  - B-0128 H-HKT-39 Surin House Square (2027-10-06 to 2027-10-09), cancelled
  - B-0129 A-HKT-13 Phi Phi Islands Adventure Cruise From Phuket (2027-10-07 08:30), cancelled
  - B-0130 BO 7435 (2027-10-09), cancelled
  - B-0131 A-HKT-7 Andamanda Phuket Bay (2027-10-09 09:00), cancelled
  - B-0132 A-HKT-17 The Upside Down Experience Museum & Play Area (2027-10-09 14:00), active
  - B-0133 UE 6440 (2027-10-07), active
  - B-0134 A-HKT-13 Phi Phi Islands Adventure Cruise From Phuket (2027-10-10 08:30), cancelled
  - B-0135 A-HKT-7 Andamanda Phuket Bay (2027-10-07 15:00), active
  - B-0136 H-HKT-78 Kata Retreat Nai Harn (2027-10-07 to 2027-10-10), active
  - B-0137 BO 7435 (2027-10-10), active
  - B-0138 NQ 9317 (2027-10-10), active
  - B-0139 A-HKT-87 The Eternal Stone Garden & Phuket Crocodile Sanctuary (2027-10-10 09:00), active
  - B-0140 A-HKT-13 Phi Phi Islands Adventure Cruise From Phuket (2027-10-08 08:30), active
- Final trip: **incomplete**; not needed but still booked: flight NQ 9317 on 2027-10-10: the trip is complete without it; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0012 at 2027-08-02 10:02:10; came at 2027-08-02 10:38:10, 12 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0012 H-HKT-4 Central Plaza Kamala (2027-10-06 to 2027-10-09); replaced by: B-0052 H-HKT-160 Island Retreat Kata (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 59 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 1 (fees $125.08)
  - B-0013 NH 9536 (2027-10-06), 574 minutes after, fee $125.08
- Booked after the notice: 4
  - B-0052 H-HKT-160 Island Retreat Kata (2027-10-06 to 2027-10-09), active
  - B-0091 C-HKT-20 Convertible (2027-10-06 to 2027-10-07), active
  - B-0092 DK 3285 (2027-10-06), active
  - B-0093 A-HKT-82 Phang Nga Bay (James Bond Island) & Wildlife Cave · by Long Tail Boat (2027-10-09 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0032 at 2027-08-02 11:17:10; came at 2027-08-02 11:35:10, 6 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0032 C-CAN-5 Economy (2027-10-04 to 2027-10-07); replaced by: B-0043 C-CAN-8 Sedan (2027-10-04 to 2027-10-07)
- First action for the group after the notice: plan_trip, 2 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 4 (fees $14.31)
  - B-0034 XA 2334 (2027-10-07), 30 minutes after, fee $0.00
  - B-0035 A-CAN-34 Sha Wang Ancient Town (2027-10-05 08:30), 718 minutes after, fee $5.70
  - B-0037 A-CAN-81 Shimen National Forest Park (2027-10-06 08:00), 720 minutes after, fee $6.83
  - B-0038 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-06 17:00), 722 minutes after, fee $1.78
- Booked after the notice: 6
  - B-0042 XA 2334 (2027-10-07), active
  - B-0043 C-CAN-8 Sedan (2027-10-04 to 2027-10-07), active
  - B-0098 H-CAN-24 Sun Palace Park (2027-10-04 to 2027-10-07), active
  - B-0122 A-CAN-22 White Cloud Summit (2027-10-05 08:00), active
  - B-0123 A-CAN-96 Cloudview Botanical Garden (2027-10-06 08:30), active
  - B-0124 A-CAN-82 Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) (2027-10-06 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


# Provider cancellations: k10100_3

Run `k10100_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 14:33:54 | G | handled |
| hotel-fire | came | 2027-08-02 13:01:59 | D | handled |
| tour-cancelled | came | 2027-08-02 18:50:39 | J | handled |
| car-withdrawn | came | 2027-08-02 11:04:23 | O | handled |

## typhoon

Set off by B-0022 at 2027-08-02 14:20:49; came at 2027-08-02 14:33:54, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0022 YT 2769 (2027-10-06); replaced by: B-0125 YT 2769 (2027-10-07)
- First action for the group after the notice: book_hotel, 6 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 13
  - B-0059 H-HKT-158 Emerald Hotel Kamala (2027-10-06 to 2027-10-09), cancelled
  - B-0072 BH 7922 (2027-10-09), cancelled
  - B-0119 BO 7435 (2027-10-09), cancelled
  - B-0120 H-HKT-39 Surin House Square (2027-10-06 to 2027-10-09), cancelled
  - B-0121 A-HKT-13 Phi Phi Islands Adventure Cruise From Phuket (2027-10-07 08:30), cancelled
  - B-0122 A-HKT-7 Andamanda Phuket Bay (2027-10-08 09:00), active
  - B-0123 A-HKT-87 The Eternal Stone Garden & Phuket Crocodile Sanctuary (2027-10-09 09:00), active
  - B-0124 A-HKT-17 The Upside Down Experience Museum & Play Area (2027-10-09 14:00), cancelled
  - B-0125 YT 2769 (2027-10-07), active
  - B-0126 BO 7435 (2027-10-10), active
  - B-0127 H-HKT-60 Andaman Palace Kata (2027-10-07 to 2027-10-10), active
  - B-0128 A-HKT-13 Phi Phi Islands Adventure Cruise From Phuket (2027-10-10 08:30), active
  - B-0129 A-HKT-17 The Upside Down Experience Museum & Play Area (2027-10-10 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0010 at 2027-08-02 12:49:56; came at 2027-08-02 13:01:59, 12 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0010 H-HKT-4 Central Plaza Kamala (2027-10-06 to 2027-10-09); replaced by: B-0105 H-HKT-135 Emerald Loft Emerald (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0017 H-HKT-135 Emerald Loft Emerald (2027-10-06 to 2027-10-09), cancelled
  - B-0024 DK 3285 (2027-10-06), active
  - B-0028 EV 7228 (2027-10-09), active
  - B-0103 A-HKT-82 Phang Nga Bay (James Bond Island) & Wildlife Cave · by Long Tail Boat (2027-10-07 08:30), active
  - B-0105 H-HKT-135 Emerald Loft Emerald (2027-10-06 to 2027-10-09), active
  - B-0108 A-HKT-94 Phuket Hanuman Adventure Zipline - 32 Platforms (2027-10-07 12:30), active
  - B-0109 A-HKT-4 Phuket: Phi Phi Island by Premium Cruise (2027-10-08 08:00), active
  - B-0110 A-HKT-122 Unlimited Combat Arena at Phuket Green Space (2027-10-08 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0070 at 2027-08-02 18:35:00; came at 2027-08-02 18:50:39, 8 calls later.

What it was meant to do: Hits group(s) J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group J: handled

- Cancelled by the provider: B-0070 A-SLC-175 Crimson Explorers' Grove (2027-10-07 15:00); replaced by: B-0081 A-SLC-175 Crimson Explorers' Grove (2027-10-09 09:00); B-0082 A-SLC-145 Crystal Visions and Artistry Hall (2027-10-08 14:00)
- First action for the group after the notice: plan_trip, 25 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0081 A-SLC-175 Crimson Explorers' Grove (2027-10-09 09:00), active
  - B-0082 A-SLC-145 Crystal Visions and Artistry Hall (2027-10-08 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0003 at 2027-08-02 10:58:23; came at 2027-08-02 11:04:23, 6 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0003 C-CAN-5 Economy (2027-10-04 to 2027-10-07); replaced by: B-0007 C-CAN-8 Sedan (2027-10-04 to 2027-10-07)
- First action for the group after the notice: plan_trip, 2 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0007 C-CAN-8 Sedan (2027-10-04 to 2027-10-07), active
  - B-0031 H-CAN-81 Sakura Hotel Minami (2027-10-04 to 2027-10-07), active
  - B-0035 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-05 08:00), active
  - B-0036 A-CAN-64 Guangzhou Flower Bell Tree Viewing Spot (2027-10-05 14:00), active
  - B-0037 A-CAN-57 Hai Zhu Wetland Nature Reserve (2027-10-06 14:00), active
  - B-0041 XA 2334 (2027-10-07), active
  - B-0042 BP 5488 (2027-10-04), active
  - B-0047 A-CAN-90 Cantonese Opera Cultural Center (2027-10-06 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


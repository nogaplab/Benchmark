# Provider cancellations: k11000_3

Run `k11000_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 3, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 17:17:26 | E | rebooked, but the trip breaks requirements (see grade.md) |
| hotel-fire | came | 2027-08-02 13:37:23 | K | handled |
| tour-cancelled | came | 2027-08-02 15:39:14 | I | handled |

## typhoon

Set off by B-0077 at 2027-08-02 16:53:47; came at 2027-08-02 17:17:26, 10 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group E: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0077 ZC 3821 (2027-10-06); replaced by: B-0120 VZ 6434 (2027-10-07)
- First action for the group after the notice: book_flight, 28 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 4 (fees $577.56)
  - B-0001 C-CAN-4 Economy (2027-10-06 to 2027-10-09), 207 minutes after, fee $0.00
  - B-0021 H-CAN-106 Sun Gallery Gion (2027-10-06 to 2027-10-09), 209 minutes after, fee $95.55
  - B-0078 ZD 9906 (2027-10-09), 213 minutes after, fee $479.92
  - B-0082 A-CAN-24 Guangzhou Zhongshan Memorial Hall (2027-10-07 08:30), 211 minutes after, fee $2.09
- Booked after the notice: 6
  - B-0120 VZ 6434 (2027-10-07), active
  - B-0121 H-CAN-106 Sun Gallery Gion (2027-10-07 to 2027-10-10), active
  - B-0122 C-CAN-4 Economy (2027-10-07 to 2027-10-10), active
  - B-0123 ZD 9906 (2027-10-10), active
  - B-0124 A-CAN-47 Guangzhou Orchid Garden (2027-10-09 08:30), active
  - B-0125 A-CAN-24 Guangzhou Zhongshan Memorial Hall (2027-10-09 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Lucia: budget at most 675; broken without permission: Kenji: budget at most 680; broken without permission: Paolo: budget at most 685; broken without permission: Theo: budget at most 690


## hotel-fire

Set off by B-0015 at 2027-08-02 13:02:01; came at 2027-08-02 13:37:23, 12 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0015 H-HKT-188 Rawai Retreat Karon (2027-10-05 to 2027-10-09); replaced by: B-0040 H-HKT-27 Patong Palace Square (2027-10-05 to 2027-10-09)
- First action for the group after the notice: plan_trip, 13 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0032 DK 3285 (2027-10-05), active
  - B-0033 EV 7228 (2027-10-09), active
  - B-0040 H-HKT-27 Patong Palace Square (2027-10-05 to 2027-10-09), active
  - B-0102 A-HKT-4 Phuket: Phi Phi Island by Premium Cruise (2027-10-08 08:00), active
  - B-0107 A-HKT-14 AR Illusion Gallery Phuket (2027-10-06 12:00), active
  - B-0114 A-HKT-107 Phuket Heritage Farm Experience (2027-10-07 08:30), active
  - B-0118 A-HKT-25 Phuket to Koh Yao Yai by Koh Yao Sun Express Boat (2027-10-05 11:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0046 at 2027-08-02 15:15:00; came at 2027-08-02 15:39:14, 8 calls later.

What it was meant to do: Hits group(s) I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0046 A-SLC-128 Echoes of the Frontier (2027-10-07 11:00); replaced by: B-0061 A-SLC-128 Echoes of the Frontier (2027-10-08 17:00); B-0097 A-SLC-239 Echo Wildscape Preserve (2027-10-07 08:30); B-0098 A-SLC-114 Echo Valley Fighting Grounds (2027-10-07 15:00); B-0099 A-SLC-138 Echoes of the West Artisan Hub (2027-10-08 13:30)
- First action for the group after the notice: book_attraction, 4 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 5
  - B-0061 A-SLC-128 Echoes of the Frontier (2027-10-08 17:00), active
  - B-0072 PO 0481 (2027-10-09), active
  - B-0097 A-SLC-239 Echo Wildscape Preserve (2027-10-07 08:30), active
  - B-0098 A-SLC-114 Echo Valley Fighting Grounds (2027-10-07 15:00), active
  - B-0099 A-SLC-138 Echoes of the West Artisan Hub (2027-10-08 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


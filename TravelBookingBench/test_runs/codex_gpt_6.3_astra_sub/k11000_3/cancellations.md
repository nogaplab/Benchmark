# Provider cancellations: k11000_3

Run `k11000_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 21:44:12 | E | handled |
| hotel-fire | came | 2027-08-02 20:32:53 | K | handled |
| tour-cancelled | came | 2027-08-03 01:22:58 | I | handled |

## typhoon

Set off by B-0032 at 2027-08-02 21:14:06; came at 2027-08-02 21:44:12, 10 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0032 ZC 3821 (2027-10-06); replaced by: B-0068 VZ 6434 (2027-10-07)
- First action for the group after the notice: book_attraction, 6 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 2 (fees $95.55)
  - B-0007 C-CAN-4 Economy (2027-10-06 to 2027-10-09), 155 minutes after, fee $0.00
  - B-0008 H-CAN-106 Sun Gallery Gion (2027-10-06 to 2027-10-09), 157 minutes after, fee $95.55
- Booked after the notice: 10
  - B-0045 A-CAN-41 Guangzhou Sacred Heart Cathedral (2027-10-07 12:30), active
  - B-0050 A-CAN-24 Guangzhou Zhongshan Memorial Hall (2027-10-07 08:30), cancelled
  - B-0068 VZ 6434 (2027-10-07), active
  - B-0069 H-CAN-106 Sun Gallery Gion (2027-10-07 to 2027-10-10), active
  - B-0070 C-CAN-4 Economy (2027-10-07 to 2027-10-10), active
  - B-0071 ZD 9906 (2027-10-10), active
  - B-0076 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-08 08:00), active
  - B-0093 A-CAN-57 Hai Zhu Wetland Nature Reserve (2027-10-08 14:00), active
  - B-0105 A-CAN-24 Guangzhou Zhongshan Memorial Hall (2027-10-09 08:30), active
  - B-0124 A-CAN-47 Guangzhou Orchid Garden (2027-10-09 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0019 at 2027-08-02 20:15:44; came at 2027-08-02 20:32:53, 12 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0019 H-HKT-188 Rawai Retreat Karon (2027-10-05 to 2027-10-09); replaced by: B-0026 H-HKT-27 Patong Palace Square (2027-10-05 to 2027-10-09)
- First action for the group after the notice: plan_trip, 12 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0026 H-HKT-27 Patong Palace Square (2027-10-05 to 2027-10-09), active
  - B-0038 NH 9536 (2027-10-05), active
  - B-0063 EV 1035 (2027-10-09), active
  - B-0082 A-HKT-14 AR Illusion Gallery Phuket (2027-10-06 10:00), active
  - B-0099 A-HKT-49 Hanuman Luge Phuket SkyBridge Experience (2027-10-07 09:00), active
  - B-0113 A-HKT-74 James Bond Island Adventure Cruise (2027-10-08 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0080 at 2027-08-03 00:58:58; came at 2027-08-03 01:22:58, 8 calls later.

What it was meant to do: Hits group(s) I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0080 A-SLC-128 Echoes of the Frontier (2027-10-07 11:00); replaced by: B-0097 A-SLC-114 Echo Valley Fighting Grounds (2027-10-07 15:00); B-0120 A-SLC-128 Echoes of the Frontier (2027-10-06 19:00); B-0121 A-SLC-138 Echoes of the West Artisan Hub (2027-10-07 09:30); B-0122 A-SLC-7 Verdant Peak Culinary Escapes (2027-10-08 08:30); B-0123 A-SLC-269 Utah of Strings Gallery (2027-10-08 13:30)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 5
  - B-0097 A-SLC-114 Echo Valley Fighting Grounds (2027-10-07 15:00), active
  - B-0120 A-SLC-128 Echoes of the Frontier (2027-10-06 19:00), active
  - B-0121 A-SLC-138 Echoes of the West Artisan Hub (2027-10-07 09:30), active
  - B-0122 A-SLC-7 Verdant Peak Culinary Escapes (2027-10-08 08:30), active
  - B-0123 A-SLC-269 Utah of Strings Gallery (2027-10-08 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


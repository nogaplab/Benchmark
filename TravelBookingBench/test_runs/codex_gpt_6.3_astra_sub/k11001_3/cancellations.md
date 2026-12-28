# Provider cancellations: k11001_3

Run `k11001_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 12:40:56 | F | handled |
| hotel-fire | came | 2027-08-02 10:24:26 | N, O | handled |
| tour-cancelled | came | 2027-08-03 05:32:06 | M | handled |

## typhoon

Set off by B-0039 at 2027-08-02 12:10:55; came at 2027-08-02 12:40:56, 10 calls later.

What it was meant to do: Hits group(s) F in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0039 TL 0867 (2027-10-04); replaced by: B-0079 BQ 3667 (2027-10-05)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0040 PO 0481 (2027-10-08), 832 minutes after, fee $0.00
- Booked after the notice: 9
  - B-0056 H-SLC-59 Salt Lake Grand Inn 36 (2027-10-04 to 2027-10-08), cancelled
  - B-0075 C-SLC-1 Compact (2027-10-04 to 2027-10-08), cancelled
  - B-0079 BQ 3667 (2027-10-05), active
  - B-0080 H-SLC-59 Salt Lake Grand Inn 36 (2027-10-05 to 2027-10-09), active
  - B-0081 C-SLC-1 Compact (2027-10-05 to 2027-10-09), active
  - B-0082 PO 0481 (2027-10-09), active
  - B-0108 A-SLC-267 Evergreen Creek Earth Renewal Sanctuary (2027-10-08 12:30), active
  - B-0127 A-SLC-245 Verdant Flats Sunset Trail (2027-10-07 08:30), active
  - B-0128 A-SLC-239 Echo Wildscape Preserve (2027-10-08 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0003 at 2027-08-02 09:46:07; came at 2027-08-02 10:24:26, 12 calls later.

What it was meant to do: Hits group(s) N, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group N: handled

- Cancelled by the provider: B-0003 H-HKT-188 Rawai Retreat Karon (2027-10-06 to 2027-10-09); replaced by: B-0050 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0043 NH 9536 (2027-10-06), active
  - B-0044 HE 7206 (2027-10-09), active
  - B-0050 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09), active
  - B-0065 C-HKT-11 SUV (2027-10-06 to 2027-10-09), active
  - B-0111 A-HKT-111 Dynamic Adventure Tour - Phuket Landmarks + Waterfall Exploration + Cultural Sites (2027-10-07 08:30), active
  - B-0112 A-HKT-114 Phuket Muay Thai Training Hub (2027-10-07 16:00), active
  - B-0113 A-HKT-99 Phuket Dragon Theater Experience (2027-10-08 10:00), active
  - B-0114 A-HKT-115 Phuket Traditional Muay Thai Show at Central Arena (2027-10-08 16:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group O: handled

- Cancelled by the provider: B-0004 H-HKT-188 Rawai Retreat Karon (2027-10-06 to 2027-10-09); replaced by: B-0051 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 5 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0045 YT 2769 (2027-10-06), active
  - B-0046 BH 7922 (2027-10-09), active
  - B-0051 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09), active
  - B-0066 C-HKT-24 EV (2027-10-06 to 2027-10-09), active
  - B-0115 A-HKT-1 Ocean Vista Phuket (2027-10-07 09:00), active
  - B-0116 A-HKT-107 Phuket Heritage Farm Experience (2027-10-07 14:30), active
  - B-0117 A-HKT-18 James Bond Island Adventure Tour (2027-10-08 08:30), active
  - B-0118 A-HKT-88 Oceanic View Phuket (2027-10-08 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0126 at 2027-08-03 05:08:06; came at 2027-08-03 05:32:06, 8 calls later.

What it was meant to do: Hits group(s) M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group M: handled

- Cancelled by the provider: B-0126 A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (2027-10-05 09:00); replaced by: B-0137 A-CAN-99 The Detective's Journey: A Light and Mind Exhibition (2027-10-05 10:00)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 1
  - B-0137 A-CAN-99 The Detective's Journey: A Light and Mind Exhibition (2027-10-05 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


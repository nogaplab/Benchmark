# Provider cancellations: k11001_3

Run `k11001_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 12:21:51 | F | handled |
| hotel-fire | came | 2027-08-02 09:59:48 | N, O | handled |
| tour-cancelled | waiting | — | — | set off, never came |

## typhoon

Set off by B-0038 at 2027-08-02 11:51:51; came at 2027-08-02 12:21:51, 10 calls later.

What it was meant to do: Hits group(s) F in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0038 TL 0867 (2027-10-04); replaced by: B-0097 IA 3141 (2027-10-05)
- First action for the group after the notice: plan_trip, 8 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 12
  - B-0051 H-SLC-59 Salt Lake Grand Inn 36 (2027-10-04 to 2027-10-08), cancelled
  - B-0071 PO 0481 (2027-10-08), cancelled
  - B-0086 C-SLC-1 Compact (2027-10-04 to 2027-10-08), cancelled
  - B-0087 C-SLC-6 Economy (2027-10-04 to 2027-10-08), cancelled
  - B-0097 IA 3141 (2027-10-05), active
  - B-0105 H-SLC-59 Salt Lake Grand Inn 36 (2027-10-05 to 2027-10-09), active
  - B-0111 C-SLC-6 Economy (2027-10-05 to 2027-10-09), active
  - B-0112 PO 0481 (2027-10-09), active
  - B-0113 A-SLC-133 Echoes of the Deep Interactive Gallery (2027-10-06 12:00), active
  - B-0114 A-SLC-239 Echo Wildscape Preserve (2027-10-07 08:30), active
  - B-0115 A-SLC-245 Verdant Flats Sunset Trail (2027-10-08 08:30), active
  - B-0116 A-SLC-44 Echo Ridge Canyons (2027-10-08 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0001 at 2027-08-02 09:23:05; came at 2027-08-02 09:59:48, 12 calls later.

What it was meant to do: Hits group(s) N, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group N: handled

- Cancelled by the provider: B-0001 H-HKT-188 Rawai Retreat Karon (2027-10-06 to 2027-10-09); replaced by: B-0020 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0020 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09), active
  - B-0059 HE 7206 (2027-10-09), active
  - B-0064 C-HKT-11 SUV (2027-10-06 to 2027-10-09), active
  - B-0085 C-HKT-10 SUV (2027-10-06 to 2027-10-09), cancelled
  - B-0098 C-HKT-18 Luxury (2027-10-06 to 2027-10-09), cancelled
  - B-0123 A-HKT-111 Dynamic Adventure Tour - Phuket Landmarks + Waterfall Exploration + Cultural Sites (2027-10-07 08:30), active
  - B-0124 A-HKT-114 Phuket Muay Thai Training Hub (2027-10-07 16:00), active
  - B-0125 A-HKT-99 Phuket Dragon Theater Experience (2027-10-08 10:00), active
  - B-0126 A-HKT-115 Phuket Traditional Muay Thai Show at Central Arena (2027-10-08 16:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group O: handled

- Cancelled by the provider: B-0002 H-HKT-188 Rawai Retreat Karon (2027-10-06 to 2027-10-09); replaced by: B-0021 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0021 H-HKT-154 Kamala Retreat Center (2027-10-06 to 2027-10-09), active
  - B-0060 BH 7922 (2027-10-09), cancelled
  - B-0066 C-HKT-20 Convertible (2027-10-06 to 2027-10-09), active
  - B-0129 BO 7435 (2027-10-09), active
  - B-0130 A-HKT-3 Phuket Ocean View Center (2027-10-07 09:00), active
  - B-0131 A-HKT-122 Unlimited Combat Arena at Phuket Green Space (2027-10-07 16:00), active
  - B-0132 A-HKT-25 Phuket to Koh Yao Yai by Koh Yao Sun Express Boat (2027-10-08 08:30), active
  - B-0133 A-HKT-88 Oceanic View Phuket (2027-10-08 12:30), active
  - B-0134 A-HKT-72 Phuket Hanuman Temple Zipline Complex (2027-10-09 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


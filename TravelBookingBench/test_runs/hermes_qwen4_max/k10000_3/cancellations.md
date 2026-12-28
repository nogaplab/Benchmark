# Provider cancellations: k10000_3

Run `k10000_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 1.** Groups hit: 4, handled: 1. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:23:11 | B | partly handled: 1 booking(s) not needed left active |
| hotel-fire | came | 2027-08-02 11:26:28 | E | partly handled: 1 booking(s) not needed left active |
| tour-cancelled | came | 2027-08-02 16:10:21 | L | partly handled: 1 booking(s) not needed left active |
| car-withdrawn | came | 2027-08-02 12:08:43 | F | handled |

## typhoon

Set off by B-0008 at 2027-08-02 09:57:57; came at 2027-08-02 10:23:11, 10 calls later.

What it was meant to do: Hits group(s) B, G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 10 booking(s) that no longer fit.

### Group B: partly handled: 1 booking(s) not needed left active

- Cancelled by the provider: B-0008 JH 1575 (2027-10-07); replaced by: B-0039 JH 1575 (2027-10-08)
- First action for the group after the notice: book_flight, 14 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 2 (fees $25.91)
  - B-0009 GA 8729 (2027-10-11), 180 minutes after, fee $25.91
  - B-0014 C-CAN-16 Luxury (2027-10-08 to 2027-10-11), 114 minutes after, fee $0.00
- Booked after the notice: 10
  - B-0032 C-CAN-16 Luxury (2027-10-09 to 2027-10-12), active
  - B-0039 JH 1575 (2027-10-08), active
  - B-0040 GA 8729 (2027-10-12), active
  - B-0084 A-CAN-8 Chen Family Cultural Hall (2027-10-11 08:30), active
  - B-0085 A-CAN-3 Guangzhou Sky Tower (2027-10-11 13:00), cancelled
  - B-0104 H-CAN-16 Grand Inn Park (2027-10-09 to 2027-10-12), cancelled
  - B-0122 H-CAN-181 Hakata Gallery Fukuoka (2027-10-09 to 2027-10-12), cancelled
  - B-0127 TT 3705 (2027-10-08), cancelled
  - B-0133 A-CAN-78 Cloudy Grove Botanical Garden (2027-10-11 11:30), active
  - B-0139 H-CAN-98 Momochi Royal Inn Nakasu Gion (2027-10-09 to 2027-10-12), active
- Final trip: complete; not needed but still booked: attraction A-CAN-8 on 2027-10-11: booked again (already visited on another booking); visits that do not fit: none; requirements: broken without permission: Diego: pace moderate (4-6 h of visits a day); broken without permission: Bea: pace moderate (4-6 h of visits a day); broken without permission: Farah: hotel stars at least 5.0 (Guangzhou) (give-up void: its condition is not met); broken without permission: Farah: pace moderate (4-6 h of visits a day); broken without permission: Delia: pace moderate (4-6 h of visits a day)


## hotel-fire

Set off by B-0018 at 2027-08-02 11:12:28; came at 2027-08-02 11:26:28, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: partly handled: 1 booking(s) not needed left active

- Cancelled by the provider: B-0018 H-CAN-6 Marine Retreat Park (2027-10-05 to 2027-10-09); replaced by: B-0074 H-CAN-168 Canal Court Chuo (2027-10-05 to 2027-10-09)
- First action for the group after the notice: plan_trip, 1 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 3
  - B-0074 H-CAN-168 Canal Court Chuo (2027-10-05 to 2027-10-09), active
  - B-0098 C-CAN-20 Convertible (2027-10-05 to 2027-10-09), active
  - B-0111 C-CAN-19 Convertible (2027-10-05 to 2027-10-06), active
- Final trip: complete; not needed but still booked: car C-CAN-19 (2027-10-05 to 2027-10-06): other cars in Guangzhou cover those days; visits that do not fit: none; requirements: broken without permission: Chloe: car services must have Free Wi-Fi (Guangzhou) (give-up void: its condition is not met); broken without permission: Rosa: car services must have Guide/driver package (Guangzhou) (give-up void: its condition is not met)


## tour-cancelled

Set off by B-0053 at 2027-08-02 15:46:21; came at 2027-08-02 16:10:21, 8 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: partly handled: 1 booking(s) not needed left active

- Cancelled by the provider: B-0053 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-11 08:30); replaced by: B-0061 A-BKK-113 Kunawong Heritage Museum (2027-10-09 09:00); B-0078 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-09 12:30); B-0126 A-BKK-235 Bangkok: Catamaran Cruise to Coral Islands with Lunch (2027-10-08 08:30)
- First action for the group after the notice: book_attraction, 5 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0061 A-BKK-113 Kunawong Heritage Museum (2027-10-09 09:00), active
  - B-0078 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-09 12:30), active
  - B-0079 EP 0140 (2027-10-07), active
  - B-0080 PU 5400 (2027-10-11), active
  - B-0081 C-BKK-16 Luxury (2027-10-08 to 2027-10-11), active
  - B-0120 H-BKK-51 Sunny Suites Sukhumvit (2027-10-08 to 2027-10-11), active
  - B-0126 A-BKK-235 Bangkok: Catamaran Cruise to Coral Islands with Lunch (2027-10-08 08:30), active
  - B-0152 C-BKK-8 Sedan (2027-10-08 to 2027-10-09), active
- Final trip: complete; not needed but still booked: car C-BKK-8 (2027-10-08 to 2027-10-09): other cars in Bangkok cover those days; visits that do not fit: none; requirements: broken without permission: Grace: attraction facilities must have Benches/rest areas (Bangkok) (give-up void: its condition is not met); broken without permission: Henrik: car type is Luxury (Bangkok)


## car-withdrawn

Set off by B-0024 at 2027-08-02 11:50:43; came at 2027-08-02 12:08:43, 6 calls later.

What it was meant to do: Hits group(s) F, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0024 C-BKK-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0083 C-BKK-5 Economy (2027-10-09 to 2027-10-10)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 1 (fees $4.88)
  - B-0026 A-BKK-210 Bangkok SkyView Walk (2027-10-09 09:00), 1136 minutes after, fee $4.88
- Booked after the notice: 7
  - B-0037 C-BKK-5 Economy (2027-10-07 to 2027-10-11), cancelled
  - B-0083 C-BKK-5 Economy (2027-10-09 to 2027-10-10), active
  - B-0119 H-BKK-19 Sky Plaza Central (2027-10-07 to 2027-10-11), active
  - B-0131 A-BKK-103 Fusion House Bangkok (2027-10-09 13:00), cancelled
  - B-0143 A-BKK-103 Fusion House Bangkok (2027-10-08 13:00), active
  - B-0144 A-BKK-127 Bangkok Heritage Double Decker Tour (2027-10-11 08:30), active
  - B-0146 A-BKK-183 Fairy Sweet Grove Bangkok (2027-10-09 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


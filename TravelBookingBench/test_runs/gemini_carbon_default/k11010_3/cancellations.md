# Provider cancellations: k11010_3

Run `k11010_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:34:30 | H | handled |
| hotel-fire | came | 2027-08-02 17:11:41 | E | handled |
| tour-cancelled | came | 2027-08-02 20:44:41 | K | handled |
| car-withdrawn | came | 2027-08-02 12:04:29 | L | handled |

## typhoon

Set off by B-0010 at 2027-08-02 13:26:49; came at 2027-08-02 13:34:30, 10 calls later.

What it was meant to do: Hits group(s) H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group H: handled

- Cancelled by the provider: B-0010 KY 1432 (2027-10-07); replaced by: B-0134 KY 1432 (2027-10-08)
- First action for the group after the notice: plan_trip, 71 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0002 H-NGO-138 Urban Retreat Sakae (2027-10-07 to 2027-10-11), 609 minutes after, fee $0.00
- Booked after the notice: 13
  - B-0041 C-NGO-20 Convertible (2027-10-07 to 2027-10-11), cancelled
  - B-0099 WY 8827 (2027-10-11), cancelled
  - B-0100 A-NGO-110 Kankyo Art Grove (2027-10-07 15:00), cancelled
  - B-0101 A-NGO-90 Koshien Historical Heritage Center (2027-10-08 11:30), cancelled
  - B-0102 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-09 10:00), active
  - B-0103 A-NGO-148 Nagoya River Scenic Cruise with English Guide (2027-10-10 09:30), active
  - B-0104 A-NGO-29 Toyohashi Nature & Botanical Garden (2027-10-11 08:30), active
  - B-0134 KY 1432 (2027-10-08), active
  - B-0135 H-NGO-138 Urban Retreat Sakae (2027-10-08 to 2027-10-12), active
  - B-0136 C-NGO-20 Convertible (2027-10-08 to 2027-10-12), active
  - B-0137 EN 9003 (2027-10-12), active
  - B-0138 A-NGO-110 Kankyo Art Grove (2027-10-08 15:00), active
  - B-0139 A-NGO-90 Koshien Historical Heritage Center (2027-10-12 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0043 at 2027-08-02 16:59:16; came at 2027-08-02 17:11:41, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0043 H-LHR-152 London Sky Inn 34 (2027-10-06 to 2027-10-09); replaced by: B-0070 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 34 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0070 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09), active
  - B-0071 TC 0068 (2027-10-06), active
  - B-0072 IX 1641 (2027-10-09), active
  - B-0073 A-LHR-251 Luton Heritage Spire: Premium Access Pass (2027-10-07 11:00), active
  - B-0074 A-LHR-147 Echoes of the East Gallery No.2 (2027-10-07 16:00), active
  - B-0075 A-LHR-16 Skyline Seaside Express (2027-10-08 12:00), active
  - B-0076 A-LHR-278 Legacy of the Luton Wrestler (2027-10-08 18:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0094 at 2027-08-02 20:20:41; came at 2027-08-02 20:44:41, 8 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0094 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-08 12:00); replaced by: B-0132 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-09 09:00); B-0133 A-NGO-149 Kodo Cultural Center (2027-10-08 13:00)
- First action for the group after the notice: plan_trip, 102 minutes later
- Other bookings of the group when it came: 9; cancelled by the agent afterwards: 1 (fees $2.65)
  - B-0095 A-NGO-108 Adventure Pass for Guaranteed Departure for Solo Traveler (2027-10-09 09:00), 110 minutes after, fee $2.65
- Booked after the notice: 2
  - B-0132 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-09 09:00), active
  - B-0133 A-NGO-149 Kodo Cultural Center (2027-10-08 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0006 at 2027-08-02 11:57:49; came at 2027-08-02 12:04:29, 6 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0006 C-LHR-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0077 C-LHR-34 Sedan (2027-10-08 to 2027-10-12)
- First action for the group after the notice: book_hotel, 15 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 11
  - B-0022 H-LHR-65 London Central Suites 50 (2027-10-08 to 2027-10-12), active
  - B-0068 VG 1920 (2027-10-08), active
  - B-0069 BN 0811 (2027-10-12), active
  - B-0077 C-LHR-34 Sedan (2027-10-08 to 2027-10-12), active
  - B-0078 A-LHR-164 Silverleaf Glade (2027-10-09 08:30), active
  - B-0079 A-LHR-186 Havenwood Prehistoric Trail (2027-10-09 12:00), active
  - B-0080 A-LHR-35 Skyline Haven (2027-10-10 09:30), active
  - B-0081 A-LHR-159 Horizon Haven (2027-10-10 15:00), active
  - B-0082 A-LHR-154 Luton Bay Walk (2027-10-11 09:00), active
  - B-0083 A-LHR-102 Westminster Echoes Hall (2027-10-11 14:30), active
  - B-0084 A-LHR-169 Havenwood Grove & Riverway Express Tour (2027-10-12 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


# Provider cancellations: k11010_3

Run `k11010_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 15:48:58 | H | handled |
| hotel-fire | came | 2027-08-02 10:09:51 | E | handled |
| tour-cancelled | came | 2027-08-02 18:11:36 | K | handled |
| car-withdrawn | came | 2027-08-02 11:09:51 | L | handled |

## typhoon

Set off by B-0043 at 2027-08-02 15:40:11; came at 2027-08-02 15:48:58, 10 calls later.

What it was meant to do: Hits group(s) H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group H: handled

- Cancelled by the provider: B-0043 KY 1432 (2027-10-07); replaced by: B-0151 KY 1432 (2027-10-08)
- First action for the group after the notice: book_attraction, 24 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 3 (fees $0.00)
  - B-0011 H-NGO-138 Urban Retreat Sakae (2027-10-07 to 2027-10-11), 546 minutes after, fee $0.00
  - B-0028 C-NGO-17 Luxury (2027-10-07 to 2027-10-11), 456 minutes after, fee $0.00
  - B-0044 AX 7615 (2027-10-11), 458 minutes after, fee $0.00
- Booked after the notice: 25
  - B-0051 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-07 12:00), cancelled
  - B-0052 A-NGO-139 Nagoya Green Valley Park (2027-10-08 08:30), cancelled
  - B-0053 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-09 10:00), cancelled
  - B-0054 A-NGO-90 Koshien Historical Heritage Center (2027-10-10 09:30), cancelled
  - B-0063 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-09 09:00), cancelled
  - B-0126 C-NGO-20 Convertible (2027-10-07 to 2027-10-11), cancelled
  - B-0138 A-NGO-110 Kankyo Art Grove (2027-10-07 15:00), cancelled
  - B-0139 A-NGO-148 Nagoya River Scenic Cruise with English Guide (2027-10-08 09:30), cancelled
  - B-0140 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-09 10:00), cancelled
  - B-0141 A-NGO-29 Toyohashi Nature & Botanical Garden (2027-10-11 08:30), cancelled
  - B-0142 WY 8827 (2027-10-11), cancelled
  - B-0147 C-NGO-20 Convertible (2027-10-07 to 2027-10-10), cancelled
  - B-0148 A-NGO-110 Kankyo Art Grove (2027-10-09 13:00), cancelled
  - B-0149 C-NGO-20 Convertible (2027-10-07 to 2027-10-08), cancelled
  - B-0150 C-NGO-20 Convertible (2027-10-07 to 2027-10-09), cancelled
  - B-0151 KY 1432 (2027-10-08), active
  - B-0152 H-NGO-138 Urban Retreat Sakae (2027-10-08 to 2027-10-12), active
  - B-0153 C-NGO-20 Convertible (2027-10-08 to 2027-10-12), active
  - B-0154 EN 9003 (2027-10-12), active
  - B-0155 A-NGO-110 Kankyo Art Grove (2027-10-08 15:00), active
  - B-0156 A-NGO-106 JR Tower Sky View T37 in Nagoya (2027-10-09 09:00), active
  - B-0157 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-10 10:00), active
  - B-0158 A-NGO-29 Toyohashi Nature & Botanical Garden (2027-10-11 08:30), active
  - B-0159 A-NGO-148 Nagoya River Scenic Cruise with English Guide (2027-10-12 09:30), active
  - B-0160 A-NGO-90 Koshien Historical Heritage Center (2027-10-12 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0004 at 2027-08-02 09:34:31; came at 2027-08-02 10:09:51, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0004 H-LHR-152 London Sky Inn 34 (2027-10-06 to 2027-10-09); replaced by: B-0020 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_car, 150 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0005 UJ 9264 (2027-10-09), 249 minutes after, fee $0.00
- Booked after the notice: 8
  - B-0020 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09), active
  - B-0021 C-LHR-12 SUV (2027-10-06 to 2027-10-09), cancelled
  - B-0025 C-LHR-40 Minivan (2027-10-06 to 2027-10-09), active
  - B-0026 IX 1641 (2027-10-09), active
  - B-0029 A-LHR-251 Luton Heritage Spire: Premium Access Pass (2027-10-07 11:00), active
  - B-0030 A-LHR-16 Skyline Seaside Express (2027-10-07 15:00), active
  - B-0031 A-LHR-278 Legacy of the Luton Wrestler (2027-10-08 10:00), active
  - B-0032 A-LHR-147 Echoes of the East Gallery No.2 (2027-10-08 18:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0069 at 2027-08-02 17:47:36; came at 2027-08-02 18:11:36, 8 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0069 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-08 12:00); replaced by: B-0110 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-09 09:00); B-0111 A-NGO-149 Kodo Cultural Center (2027-10-08 13:00)
- First action for the group after the notice: book_attraction, 79 minutes later
- Other bookings of the group when it came: 9; cancelled by the agent afterwards: 1 (fees $2.65)
  - B-0070 A-NGO-108 Adventure Pass for Guaranteed Departure for Solo Traveler (2027-10-09 09:00), 138 minutes after, fee $2.65
- Booked after the notice: 2
  - B-0110 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-09 09:00), active
  - B-0111 A-NGO-149 Kodo Cultural Center (2027-10-08 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0015 at 2027-08-02 10:51:51; came at 2027-08-02 11:09:51, 6 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0015 C-LHR-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0019 C-LHR-34 Sedan (2027-10-07 to 2027-10-11)
- First action for the group after the notice: plan_trip, 2 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 11
  - B-0019 C-LHR-34 Sedan (2027-10-07 to 2027-10-11), active
  - B-0059 H-LHR-65 London Central Suites 50 (2027-10-07 to 2027-10-11), active
  - B-0074 GT 1294 (2027-10-07), active
  - B-0075 BN 0811 (2027-10-11), active
  - B-0076 A-LHR-102 Westminster Echoes Hall (2027-10-08 08:30), active
  - B-0077 A-LHR-154 Luton Bay Walk (2027-10-08 12:00), active
  - B-0078 A-LHR-164 Silverleaf Glade (2027-10-09 08:30), active
  - B-0079 A-LHR-186 Havenwood Prehistoric Trail (2027-10-09 12:00), active
  - B-0080 A-LHR-35 Skyline Haven (2027-10-10 09:30), active
  - B-0081 A-LHR-159 Horizon Haven (2027-10-10 15:00), active
  - B-0082 A-LHR-169 Havenwood Grove & Riverway Express Tour (2027-10-11 11:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


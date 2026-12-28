# Provider cancellations: k11010_3

Run `k11010_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 17:24:52 | H | handled |
| hotel-fire | came | 2027-08-02 11:22:49 | E | handled |
| tour-cancelled | came | 2027-08-03 01:16:44 | K | handled |
| car-withdrawn | came | 2027-08-02 19:34:19 | L | handled |

## typhoon

Set off by B-0019 at 2027-08-02 16:54:45; came at 2027-08-02 17:24:52, 10 calls later.

What it was meant to do: Hits group(s) H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group H: handled

- Cancelled by the provider: B-0019 KY 1432 (2027-10-07); replaced by: B-0084 KY 1432 (2027-10-08)
- First action for the group after the notice: book_flight, 29 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0002 H-NGO-138 Urban Retreat Sakae (2027-10-07 to 2027-10-11), 403 minutes after, fee $0.00
- Booked after the notice: 12
  - B-0037 WY 8827 (2027-10-11), cancelled
  - B-0057 C-NGO-20 Convertible (2027-10-07 to 2027-10-11), cancelled
  - B-0084 KY 1432 (2027-10-08), active
  - B-0085 EN 9003 (2027-10-12), active
  - B-0086 H-NGO-138 Urban Retreat Sakae (2027-10-08 to 2027-10-12), active
  - B-0087 C-NGO-20 Convertible (2027-10-08 to 2027-10-12), active
  - B-0095 A-NGO-110 Kankyo Art Grove (2027-10-08 13:00), active
  - B-0108 A-NGO-106 JR Tower Sky View T37 in Nagoya (2027-10-09 09:00), active
  - B-0119 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-10 10:00), active
  - B-0125 A-NGO-29 Toyohashi Nature & Botanical Garden (2027-10-11 08:30), active
  - B-0130 A-NGO-90 Koshien Historical Heritage Center (2027-10-12 09:30), active
  - B-0132 A-NGO-148 Nagoya River Scenic Cruise with English Guide (2027-10-12 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0003 at 2027-08-02 11:02:44; came at 2027-08-02 11:22:49, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0003 H-LHR-152 London Sky Inn 34 (2027-10-06 to 2027-10-09); replaced by: B-0012 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 192 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0012 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09), active
  - B-0020 TC 0068 (2027-10-06), active
  - B-0038 UJ 9264 (2027-10-09), cancelled
  - B-0056 C-LHR-40 Minivan (2027-10-06 to 2027-10-09), active
  - B-0059 IX 1641 (2027-10-09), active
  - B-0083 A-LHR-251 Luton Heritage Spire: Premium Access Pass (2027-10-07 11:00), active
  - B-0092 A-LHR-16 Skyline Seaside Express (2027-10-07 15:00), active
  - B-0106 A-LHR-278 Legacy of the Luton Wrestler (2027-10-08 10:00), active
  - B-0118 A-LHR-147 Echoes of the East Gallery No.2 (2027-10-08 18:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0098 at 2027-08-03 00:52:44; came at 2027-08-03 01:16:44, 8 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0098 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-08 12:00); replaced by: B-0134 A-NGO-149 Kodo Cultural Center (2027-10-08 13:00); B-0135 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-09 09:00); B-0136 A-NGO-7 Aichi 2025 International Art Showcase Contemporary Gallery (2027-10-09 14:00); B-0137 A-NGO-87 Okinawan Botanical Oasis (2027-10-10 09:00); B-0138 A-NGO-156 Nagoya Art Walk Experience (2027-10-10 15:00)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 5
  - B-0134 A-NGO-149 Kodo Cultural Center (2027-10-08 13:00), active
  - B-0135 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-09 09:00), active
  - B-0136 A-NGO-7 Aichi 2025 International Art Showcase Contemporary Gallery (2027-10-09 14:00), active
  - B-0137 A-NGO-87 Okinawan Botanical Oasis (2027-10-10 09:00), active
  - B-0138 A-NGO-156 Nagoya Art Walk Experience (2027-10-10 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0051 at 2027-08-02 19:24:19; came at 2027-08-02 19:34:19, 6 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0051 C-LHR-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0055 C-LHR-34 Sedan (2027-10-07 to 2027-10-11)
- First action for the group after the notice: plan_trip, 17 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0055 C-LHR-34 Sedan (2027-10-07 to 2027-10-11), active
  - B-0082 A-LHR-294 Luton Echoes of Sound (2027-10-07 12:00), active
  - B-0099 A-LHR-300 Luton Heritage Wellness Centre (2027-10-08 09:00), active
  - B-0111 A-LHR-154 Luton Bay Walk (2027-10-08 12:00), active
  - B-0121 A-LHR-186 Havenwood Prehistoric Trail (2027-10-09 09:00), active
  - B-0126 A-LHR-147 Echoes of the East Gallery No.2 (2027-10-09 14:00), active
  - B-0131 A-LHR-109 Tower of Echoes Observation Lounge (2027-10-10 08:00), active
  - B-0133 A-LHR-16 Skyline Seaside Express (2027-10-10 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


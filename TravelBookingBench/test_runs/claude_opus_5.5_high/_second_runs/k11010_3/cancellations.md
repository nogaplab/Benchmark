# Provider cancellations: k11010_3

Run `k11010_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 12:33:59 | H | handled |
| hotel-fire | came | 2027-08-02 10:21:55 | E | handled |
| tour-cancelled | came | 2027-08-02 18:50:58 | K | handled |
| car-withdrawn | came | 2027-08-02 13:34:16 | L | handled |

## typhoon

Set off by B-0013 at 2027-08-02 12:10:52; came at 2027-08-02 12:33:59, 10 calls later.

What it was meant to do: Hits group(s) H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group H: handled

- Cancelled by the provider: B-0013 KY 1432 (2027-10-07); replaced by: B-0144 KY 1432 (2027-10-08)
- First action for the group after the notice: book_car, 24 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 2 (fees $335.84)
  - B-0004 H-NGO-138 Urban Retreat Sakae (2027-10-07 to 2027-10-11), 816 minutes after, fee $0.00
  - B-0014 WY 8827 (2027-10-11), 824 minutes after, fee $335.84
- Booked after the notice: 16
  - B-0038 A-NGO-90 Koshien Historical Heritage Center (2027-10-08 09:30), cancelled
  - B-0054 C-NGO-20 Convertible (2027-10-07 to 2027-10-11), cancelled
  - B-0070 A-NGO-110 Kankyo Art Grove (2027-10-08 13:00), cancelled
  - B-0071 A-NGO-29 Toyohashi Nature & Botanical Garden (2027-10-09 08:30), active
  - B-0072 A-NGO-148 Nagoya River Scenic Cruise with English Guide (2027-10-10 09:30), active
  - B-0135 C-NGO-20 Convertible (2027-10-07 to 2027-10-10), cancelled
  - B-0141 A-NGO-106 JR Tower Sky View T37 in Nagoya (2027-10-09 15:00), cancelled
  - B-0142 C-NGO-20 Convertible (2027-10-07 to 2027-10-09), cancelled
  - B-0143 C-NGO-20 Convertible (2027-10-07 to 2027-10-08), cancelled
  - B-0144 KY 1432 (2027-10-08), active
  - B-0148 H-NGO-138 Urban Retreat Sakae (2027-10-11 to 2027-10-12), active
  - B-0149 H-NGO-138 Urban Retreat Sakae (2027-10-08 to 2027-10-11), active
  - B-0150 EN 9003 (2027-10-12), active
  - B-0151 C-NGO-20 Convertible (2027-10-08 to 2027-10-12), active
  - B-0152 A-NGO-90 Koshien Historical Heritage Center (2027-10-11 09:30), active
  - B-0154 A-NGO-110 Kankyo Art Grove (2027-10-11 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0003 at 2027-08-02 09:49:31; came at 2027-08-02 10:21:55, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0003 H-LHR-152 London Sky Inn 34 (2027-10-06 to 2027-10-09); replaced by: B-0008 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 19 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0008 H-LHR-8 London Plaza Inn 4 (2027-10-06 to 2027-10-09), active
  - B-0009 TC 0068 (2027-10-06), active
  - B-0010 UJ 9264 (2027-10-09), cancelled
  - B-0052 C-LHR-40 Minivan (2027-10-06 to 2027-10-09), active
  - B-0057 IX 1641 (2027-10-09), active
  - B-0073 A-LHR-278 Legacy of the Luton Wrestler (2027-10-07 10:00), active
  - B-0074 A-LHR-251 Luton Heritage Spire: Premium Access Pass (2027-10-07 13:00), active
  - B-0075 A-LHR-274 Luton Heritage Hub (2027-10-08 09:00), active
  - B-0076 A-LHR-186 Havenwood Prehistoric Trail (2027-10-08 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0087 at 2027-08-02 18:24:12; came at 2027-08-02 18:50:58, 8 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0087 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-08 09:00); replaced by: B-0103 A-NGO-140 Nagoya Expo Memorial Park | Green Spaces and Expo Beast Experience (2027-10-09 08:30); B-0104 A-NGO-47 Nagoya Sky Wheel Viewing Deck (2027-10-09 15:00); B-0105 A-NGO-87 Okinawan Botanical Oasis (2027-10-10 09:00); B-0106 A-NGO-161 Nagoya Koenji Awa Odori Observation Deck (2027-10-10 14:00); B-0126 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-11 09:00); B-0127 A-NGO-108 Adventure Pass for Guaranteed Departure for Solo Traveler (2027-10-08 09:00)
- First action for the group after the notice: book_flight, 33 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0102 BS 5231 (2027-10-11), active
  - B-0103 A-NGO-140 Nagoya Expo Memorial Park | Green Spaces and Expo Beast Experience (2027-10-09 08:30), active
  - B-0104 A-NGO-47 Nagoya Sky Wheel Viewing Deck (2027-10-09 15:00), active
  - B-0105 A-NGO-87 Okinawan Botanical Oasis (2027-10-10 09:00), active
  - B-0106 A-NGO-161 Nagoya Koenji Awa Odori Observation Deck (2027-10-10 14:00), active
  - B-0126 A-NGO-119 Nagoya Fireworks Festival Day Tour | Atami Fireworks Experience and Enoden Boat Ride (2027-10-11 09:00), active
  - B-0127 A-NGO-108 Adventure Pass for Guaranteed Departure for Solo Traveler (2027-10-08 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0024 at 2027-08-02 13:28:16; came at 2027-08-02 13:34:16, 6 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0024 C-LHR-3 Compact (2027-10-08 to 2027-10-12); replaced by: B-0037 C-LHR-34 Sedan (2027-10-08 to 2027-10-12)
- First action for the group after the notice: plan_trip, 4 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 15
  - B-0037 C-LHR-34 Sedan (2027-10-08 to 2027-10-12), active
  - B-0046 H-LHR-26 London Sky Suites 19 (2027-10-08 to 2027-10-12), active
  - B-0107 BN 0811 (2027-10-12), cancelled
  - B-0108 A-LHR-164 Silverleaf Glade (2027-10-09 08:30), active
  - B-0109 A-LHR-102 Westminster Echoes Hall (2027-10-09 14:30), cancelled
  - B-0110 A-LHR-169 Havenwood Grove & Riverway Express Tour (2027-10-10 08:30), cancelled
  - B-0111 A-LHR-159 Horizon Haven (2027-10-10 15:00), active
  - B-0112 A-LHR-154 Luton Bay Walk (2027-10-11 09:00), active
  - B-0113 A-LHR-300 Luton Heritage Wellness Centre (2027-10-11 15:00), active
  - B-0119 A-LHR-294 Luton Echoes of Sound (2027-10-09 14:00), cancelled
  - B-0120 A-LHR-35 Skyline Haven (2027-10-10 09:30), active
  - B-0121 MR 1507 (2027-10-12), active
  - B-0136 A-LHR-186 Havenwood Prehistoric Trail (2027-10-09 12:00), cancelled
  - B-0137 BN 0811 (2027-10-12), cancelled
  - B-0138 A-LHR-294 Luton Echoes of Sound (2027-10-09 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


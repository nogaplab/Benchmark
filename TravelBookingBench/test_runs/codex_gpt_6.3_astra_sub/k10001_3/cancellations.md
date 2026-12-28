# Provider cancellations: k10001_3

Run `k10001_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 11:42:11 | A, L | handled |
| hotel-fire | came | 2027-08-02 10:17:40 | E, O | handled |
| tour-cancelled | came | 2027-08-03 01:05:18 | M | handled |

## typhoon

Set off by B-0023 at 2027-08-02 11:12:03; came at 2027-08-02 11:42:11, 10 calls later.

What it was meant to do: Hits group(s) A, L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0023 KK 4793 (2027-10-07); replaced by: B-0033 KK 4793 (2027-10-08)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0033 KK 4793 (2027-10-08), active
  - B-0035 WY 8827 (2027-10-11), active
  - B-0051 H-NGO-138 Urban Retreat Sakae (2027-10-08 to 2027-10-11), active
  - B-0060 C-NGO-17 Luxury (2027-10-08 to 2027-10-11), active
  - B-0076 A-NGO-33 Skyline Observation Deck at Nagoya Tower (2027-10-09 09:00), active
  - B-0077 A-NGO-122 Nagoya Heritage Rail Pass + Mt. Hiei Summit Ride + Ukyo Onsen (2027-10-10 08:30), active
  - B-0078 A-NGO-37 Miyagi Bay Scenic Cruise Experience (2027-10-11 09:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group L: handled

- Cancelled by the provider: B-0031 KY 1432 (2027-10-07); replaced by: B-0047 KY 1432 (2027-10-06)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0047 KY 1432 (2027-10-06), active
  - B-0048 WY 8827 (2027-10-10), active
  - B-0071 H-NGO-105 Nakamura Palace Atsuta (2027-10-06 to 2027-10-10), active
  - B-0103 A-NGO-33 Skyline Observation Deck at Nagoya Tower (2027-10-07 09:00), active
  - B-0104 A-NGO-152 Nagoya Seafood Tenth Dishes Tatsura (2027-10-08 10:00), active
  - B-0105 A-NGO-63 Nagoya Minami River Cruise Experience (2027-10-09 09:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0003 at 2027-08-02 09:46:15; came at 2027-08-02 10:17:40, 12 calls later.

What it was meant to do: Hits group(s) E, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0004 H-SIN-45 River Plaza Center (2027-10-06 to 2027-10-08); replaced by: B-0018 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08)
- First action for the group after the notice: book_flight, 0 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0013 QU 5647 (2027-10-05), active
  - B-0018 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08), active
  - B-0042 ZA 5175 (2027-10-08), cancelled
  - B-0058 ZV 1430 (2027-10-08), active
  - B-0063 C-SIN-24 EV (2027-10-06 to 2027-10-08), active
  - B-0086 A-SIN-27 Singapore Waterway Excursion (2027-10-06 10:00), active
  - B-0087 A-SIN-143 Skyline Observation Wheel (2027-10-07 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group O: handled

- Cancelled by the provider: B-0003 H-SIN-45 River Plaza Center (2027-10-06 to 2027-10-08); replaced by: B-0017 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08)
- First action for the group after the notice: plan_trip, 12 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0017 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08), active
  - B-0041 YD 7267 (2027-10-08), active
  - B-0068 C-SIN-24 EV (2027-10-06 to 2027-10-08), active
  - B-0112 A-SIN-110 Asian Heritage Museum (2027-10-06 14:00), active
  - B-0113 A-SIN-39 Singapore Marina Bay Sands Sky Park Observation Deck (2027-10-07 13:00), active
  - B-0114 A-SIN-41 SkyView: Observation Deck + Botanic Garden Access (2027-10-08 08:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0106 at 2027-08-03 00:41:18; came at 2027-08-03 01:05:18, 8 calls later.

What it was meant to do: Hits group(s) M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group M: handled

- Cancelled by the provider: B-0106 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-10 10:00); replaced by: B-0115 A-NGO-32 Nagoya Iwate River Scenic Cruise (2027-10-10 09:30)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 1
  - B-0115 A-NGO-32 Nagoya Iwate River Scenic Cruise (2027-10-10 09:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


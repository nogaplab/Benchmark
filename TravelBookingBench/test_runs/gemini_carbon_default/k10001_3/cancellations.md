# Provider cancellations: k10001_3

Run `k10001_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 4, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:55:48 | L | rebooked, but the trip breaks requirements (see grade.md) |
| hotel-fire | came | 2027-08-02 14:28:56 | E, O | handled |
| tour-cancelled | came | 2027-08-02 18:54:08 | M | handled |

## typhoon

Set off by B-0004 at 2027-08-02 10:49:42; came at 2027-08-02 10:55:48, 10 calls later.

What it was meant to do: Hits group(s) A, L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group L: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0004 KY 1432 (2027-10-07); replaced by: B-0106 KY 1432 (2027-10-06)
- First action for the group after the notice: book_hotel, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0026 H-NGO-46 Urban Loft Sakae (2027-10-07 to 2027-10-11), cancelled
  - B-0035 WY 8827 (2027-10-11), cancelled
  - B-0106 KY 1432 (2027-10-06), active
  - B-0110 H-NGO-105 Nakamura Palace Atsuta (2027-10-06 to 2027-10-10), active
  - B-0113 WY 8827 (2027-10-10), active
  - B-0114 A-NGO-33 Skyline Observation Deck at Nagoya Tower (2027-10-07 09:00), active
  - B-0115 A-NGO-152 Nagoya Seafood Tenth Dishes Tatsura (2027-10-08 10:00), active
  - B-0116 A-NGO-63 Nagoya Minami River Cruise Experience (2027-10-09 09:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Rina: budget at most 480; broken without permission: Sami: attraction rating at least 4.3 (Nagoya) (give-up void: its condition is not met)


## hotel-fire

Set off by B-0027 at 2027-08-02 13:59:32; came at 2027-08-02 14:28:56, 12 calls later.

What it was meant to do: Hits group(s) E, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0027 H-SIN-45 River Plaza Center (2027-10-07 to 2027-10-09); replaced by: B-0040 H-SIN-70 Urban Loft Merlion (2027-10-07 to 2027-10-09)
- First action for the group after the notice: plan_trip, 13 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 4
  - B-0036 A-SIN-27 Singapore Waterway Excursion (2027-10-08 10:00), active
  - B-0039 A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (2027-10-07 09:00), active
  - B-0040 H-SIN-70 Urban Loft Merlion (2027-10-07 to 2027-10-09), active
  - B-0051 A-SIN-143 Skyline Observation Wheel (2027-10-07 19:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group O: handled

- Cancelled by the provider: B-0028 H-SIN-45 River Plaza Center (2027-10-07 to 2027-10-09); replaced by: B-0041 H-SIN-70 Urban Loft Merlion (2027-10-07 to 2027-10-09)
- First action for the group after the notice: plan_trip, 13 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 4
  - B-0037 A-SIN-110 Asian Heritage Museum (2027-10-08 10:00), active
  - B-0038 A-SIN-41 SkyView: Observation Deck + Botanic Garden Access (2027-10-08 14:00), active
  - B-0041 H-SIN-70 Urban Loft Merlion (2027-10-07 to 2027-10-09), active
  - B-0052 A-SIN-39 Singapore Marina Bay Sands Sky Park Observation Deck (2027-10-07 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0089 at 2027-08-02 18:34:04; came at 2027-08-02 18:54:08, 8 calls later.

What it was meant to do: Hits group(s) M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group M: handled

- Cancelled by the provider: B-0089 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-10 10:00); replaced by: B-0095 A-NGO-25 Nagoya Hozu River Boat Cruise (2027-10-11 09:00); B-0096 A-NGO-115 Nagoya Dome Exploration (2027-10-12 09:00); B-0102 A-NGO-32 Nagoya Iwate River Scenic Cruise (2027-10-10 09:30)
- First action for the group after the notice: book_attraction, 6 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 3
  - B-0095 A-NGO-25 Nagoya Hozu River Boat Cruise (2027-10-11 09:00), active
  - B-0096 A-NGO-115 Nagoya Dome Exploration (2027-10-12 09:00), active
  - B-0102 A-NGO-32 Nagoya Iwate River Scenic Cruise (2027-10-10 09:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


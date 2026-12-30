# Provider cancellations: k10001_3

Run `k10001_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 09:53:27 | A | handled |
| hotel-fire | came | 2027-08-02 11:30:28 | E, O | handled |
| tour-cancelled | came | 2027-08-02 14:22:40 | M | handled |

## typhoon

Set off by B-0001 at 2027-08-02 09:23:27; came at 2027-08-02 09:53:27, 10 calls later.

What it was meant to do: Hits group(s) A, L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0001 KK 4793 (2027-10-07); replaced by: B-0026 KK 4793 (2027-10-08)
- First action for the group after the notice: plan_trip, 46 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0026 KK 4793 (2027-10-08), active
  - B-0029 WY 8827 (2027-10-11), active
  - B-0044 H-NGO-138 Urban Retreat Sakae (2027-10-08 to 2027-10-11), active
  - B-0056 A-NGO-32 Nagoya Iwate River Scenic Cruise (2027-10-09 12:30), cancelled
  - B-0057 A-NGO-122 Nagoya Heritage Rail Pass + Mt. Hiei Summit Ride + Ukyo Onsen (2027-10-10 11:30), active
  - B-0072 C-NGO-17 Luxury (2027-10-08 to 2027-10-11), active
  - B-0086 A-NGO-37 Miyagi Bay Scenic Cruise Experience (2027-10-09 09:30), active
  - B-0087 A-NGO-33 Skyline Observation Deck at Nagoya Tower (2027-10-11 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0027 at 2027-08-02 10:54:28; came at 2027-08-02 11:30:28, 12 calls later.

What it was meant to do: Hits group(s) E, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0027 H-SIN-45 River Plaza Center (2027-10-06 to 2027-10-08); replaced by: B-0054 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08)
- First action for the group after the notice: plan_trip, 53 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $38.37)
  - B-0033 ZA 5175 (2027-10-08), 561 minutes after, fee $38.37
- Booked after the notice: 8
  - B-0054 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08), active
  - B-0061 A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (2027-10-08 09:00), cancelled
  - B-0074 C-SIN-24 EV (2027-10-06 to 2027-10-08), cancelled
  - B-0118 ZV 1430 (2027-10-08), active
  - B-0119 A-SIN-27 Singapore Waterway Excursion (2027-10-06 10:00), active
  - B-0120 A-SIN-143 Skyline Observation Wheel (2027-10-07 13:00), active
  - B-0121 C-SIN-24 EV (2027-10-06 to 2027-10-07), active
  - B-0133 C-SIN-24 EV (2027-10-07 to 2027-10-08), cancelled
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group O: handled

- Cancelled by the provider: B-0028 H-SIN-45 River Plaza Center (2027-10-06 to 2027-10-08); replaced by: B-0055 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08)
- First action for the group after the notice: book_flight, 9 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0043 YD 7267 (2027-10-08), active
  - B-0055 H-SIN-70 Urban Loft Merlion (2027-10-06 to 2027-10-08), active
  - B-0071 A-SIN-172 Singapore Sky Wheel with Time Capsule (2027-10-07 13:00), active
  - B-0075 C-SIN-21 Convertible (2027-10-06 to 2027-10-08), active
  - B-0084 A-SIN-97 Singapore Wildlife Adventure with Tram Tour (2027-10-06 08:30), active
  - B-0085 A-SIN-123 Skyline Observation Pass (2027-10-08 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0068 at 2027-08-02 14:13:40; came at 2027-08-02 14:22:40, 8 calls later.

What it was meant to do: Hits group(s) M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group M: handled

- Cancelled by the provider: B-0068 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-10 10:00); replaced by: B-0073 A-NGO-47 Nagoya Sky Wheel Viewing Deck (2027-10-10 09:00); B-0104 A-NGO-25 Nagoya Hozu River Boat Cruise (2027-10-11 09:00); B-0113 A-NGO-115 Nagoya Dome Exploration (2027-10-12 09:00)
- First action for the group after the notice: plan_trip, 2 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 2 (fees $2.65)
  - B-0069 A-NGO-32 Nagoya Iwate River Scenic Cruise (2027-10-11 09:30), 235 minutes after, fee $1.07
  - B-0070 A-NGO-82 Nagoya Eco Exploration Park (2027-10-12 09:00), 313 minutes after, fee $1.58
- Booked after the notice: 4
  - B-0073 A-NGO-47 Nagoya Sky Wheel Viewing Deck (2027-10-10 09:00), active
  - B-0093 H-NGO-69 North Hotel Meieki (2027-10-09 to 2027-10-13), active
  - B-0104 A-NGO-25 Nagoya Hozu River Boat Cruise (2027-10-11 09:00), active
  - B-0113 A-NGO-115 Nagoya Dome Exploration (2027-10-12 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


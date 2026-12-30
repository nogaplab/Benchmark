# Provider cancellations: k10101_3

Run `k10101_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:32:04 | G | handled |
| hotel-fire | came | 2027-08-02 14:02:12 | D, H | handled |
| tour-cancelled | came | 2027-08-02 19:40:42 | C | handled |
| car-withdrawn | came | 2027-08-02 10:12:15 | O | handled |

## typhoon

Set off by B-0017 at 2027-08-02 13:26:18; came at 2027-08-02 13:32:04, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 4 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0017 EF 1060 (2027-10-06); replaced by: B-0120 EF 1060 (2027-10-07)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0016 C-LHR-5 Economy (2027-10-07 to 2027-10-09), 402 minutes after, fee $0.00
- Booked after the notice: 10
  - B-0057 H-LHR-98 London Garden Suites 77 (2027-10-07 to 2027-10-09), cancelled
  - B-0063 XS 4411 (2027-10-09), cancelled
  - B-0120 EF 1060 (2027-10-07), active
  - B-0121 C-LHR-5 Economy (2027-10-08 to 2027-10-10), active
  - B-0122 AM 5336 (2027-10-10), active
  - B-0123 H-LHR-98 London Garden Suites 77 (2027-10-08 to 2027-10-10), active
  - B-0124 A-LHR-157 Greenleaf Heights Eco Retreat (2027-10-08 18:00), active
  - B-0125 A-LHR-165 Luton Green Haven (2027-10-09 09:00), active
  - B-0126 A-LHR-47 Golden Thames Glade (2027-10-10 08:00), active
  - B-0127 A-LHR-96 Trafalgar Legacy Hall (2027-10-10 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0022 at 2027-08-02 13:47:04; came at 2027-08-02 14:02:12, 12 calls later.

What it was meant to do: Hits group(s) D, H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0022 H-LHR-145 Larkspur Garden Resort (2027-10-06 to 2027-10-09); replaced by: B-0039 H-LHR-22 London Palace Hotel 15 (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 16 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0039 H-LHR-22 London Palace Hotel 15 (2027-10-06 to 2027-10-09), active
  - B-0064 OW 8643 (2027-10-09), active
  - B-0087 A-LHR-256 Luton Heritage Fashion Gallery (2027-10-08 20:00), active
  - B-0097 A-LHR-192 Secret Cove Canoe Expeditions (2027-10-08 11:30), active
  - B-0112 A-LHR-120 Echoes of the Eastern Veil (2027-10-07 06:00), active
  - B-0118 A-LHR-40 Thames Riverboat Journey to the Royal Parks (2027-10-07 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group H: handled

- Cancelled by the provider: B-0023 H-LHR-145 Larkspur Garden Resort (2027-10-06 to 2027-10-09); replaced by: B-0040 H-LHR-22 London Palace Hotel 15 (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 16 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0040 H-LHR-22 London Palace Hotel 15 (2027-10-06 to 2027-10-09), active
  - B-0069 FP 6329 (2027-10-09), active
  - B-0085 A-LHR-274 Luton Heritage Hub (2027-10-07 09:00), active
  - B-0086 A-LHR-109 Tower of Echoes Observation Lounge (2027-10-08 08:00), active
  - B-0101 A-LHR-121 Echoing Haven (2027-10-07 12:30), active
  - B-0110 A-LHR-155 Moonlit Riverside Journey (2027-10-08 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0114 at 2027-08-02 19:19:28; came at 2027-08-02 19:40:42, 8 calls later.

What it was meant to do: Hits group(s) C in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group C: handled

- Cancelled by the provider: B-0114 A-NGO-1 Nagoya Marine Discovery Center (2027-10-08 11:30); replaced by: B-0128 A-NGO-1 Nagoya Marine Discovery Center (2027-10-07 11:30); B-0129 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-08 10:00)
- First action for the group after the notice: book_attraction, 8 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0128 A-NGO-1 Nagoya Marine Discovery Center (2027-10-07 11:30), active
  - B-0129 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-08 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0003 at 2027-08-02 10:09:36; came at 2027-08-02 10:12:15, 6 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0003 C-BKK-1 Compact (2027-10-08 to 2027-10-11); replaced by: B-0056 C-BKK-22 EV (2027-10-09 to 2027-10-12)
- First action for the group after the notice: book_car, 21 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0004 C-BKK-25 Wagon (2027-10-08 to 2027-10-11), cancelled
  - B-0037 H-BKK-66 Diamond Hub Tower (2027-10-09 to 2027-10-12), active
  - B-0046 A-BKK-239 Grand Bangkok Heritage Tour : R. Grand Palace, w. Phra Kaew and Wat Arun (2027-10-11 08:30), active
  - B-0050 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-10 08:30), active
  - B-0056 C-BKK-22 EV (2027-10-09 to 2027-10-12), active
  - B-0065 WR 4808 (2027-10-09), active
  - B-0066 VI 1854 (2027-10-12), active
  - B-0080 A-BKK-145 Free eSIM Bangsaen Secret Japanese Style (Airplane Cafe, Fish Market) (2027-10-11 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


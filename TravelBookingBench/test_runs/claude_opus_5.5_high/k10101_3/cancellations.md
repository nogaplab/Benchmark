# Provider cancellations: k10101_3

Run `k10101_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 4; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:09:20 | G | handled |
| hotel-fire | waiting | — | — | set off, never came |
| tour-cancelled | came | 2027-08-02 16:56:58 | C | handled |
| car-withdrawn | came | 2027-08-02 12:35:22 | O | handled |

## typhoon

Set off by B-0011 at 2027-08-02 10:00:19; came at 2027-08-02 10:09:20, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 4 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0011 EF 1060 (2027-10-06); replaced by: B-0139 AA 8320 (2027-10-07)
- First action for the group after the notice: plan_trip, 1 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 17
  - B-0037 H-LHR-98 London Garden Suites 77 (2027-10-07 to 2027-10-09), active
  - B-0062 H-LHR-98 London Garden Suites 77 (2027-10-06 to 2027-10-07), cancelled
  - B-0106 C-LHR-5 Economy (2027-10-06 to 2027-10-09), cancelled
  - B-0107 XS 4411 (2027-10-09), cancelled
  - B-0119 A-LHR-157 Greenleaf Heights Eco Retreat (2027-10-07 18:00), active
  - B-0120 A-LHR-47 Golden Thames Glade (2027-10-08 11:00), active
  - B-0121 A-LHR-96 Trafalgar Legacy Hall (2027-10-09 08:30), cancelled
  - B-0122 A-LHR-165 Luton Green Haven (2027-10-09 12:00), active
  - B-0128 C-LHR-5 Economy (2027-10-07 to 2027-10-09), cancelled
  - B-0134 C-LHR-1 Compact (2027-10-07 to 2027-10-09), cancelled
  - B-0138 C-LHR-1 Compact (2027-10-07 to 2027-10-09), cancelled
  - B-0139 AA 8320 (2027-10-07), active
  - B-0140 H-LHR-98 London Garden Suites 77 (2027-10-09 to 2027-10-10), active
  - B-0141 C-LHR-1 Compact (2027-10-07 to 2027-10-10), cancelled
  - B-0142 TE 7152 (2027-10-10), active
  - B-0143 A-LHR-96 Trafalgar Legacy Hall (2027-10-07 10:30), active
  - B-0144 C-LHR-5 Economy (2027-10-07 to 2027-10-10), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0066 at 2027-08-02 16:32:58; came at 2027-08-02 16:56:58, 8 calls later.

What it was meant to do: Hits group(s) C in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group C: handled

- Cancelled by the provider: B-0066 A-NGO-1 Nagoya Marine Discovery Center (2027-10-08 11:30); replaced by: B-0096 A-NGO-1 Nagoya Marine Discovery Center (2027-10-09 09:30); B-0097 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-08 10:00)
- First action for the group after the notice: book_attraction, 85 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0040 C-NGO-23 EV (2027-10-06 to 2027-10-09), 109 minutes after, fee $0.00
- Booked after the notice: 2
  - B-0096 A-NGO-1 Nagoya Marine Discovery Center (2027-10-09 09:30), active
  - B-0097 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-08 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0036 at 2027-08-02 12:35:22; came at 2027-08-02 12:35:22, 6 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0036 C-BKK-1 Compact (2027-10-08 to 2027-10-11); replaced by: B-0048 C-BKK-22 EV (2027-10-08 to 2027-10-11)
- First action for the group after the notice: plan_trip, 3 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $2.21)
  - B-0026 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-09 08:30), 667 minutes after, fee $2.21
- Booked after the notice: 9
  - B-0048 C-BKK-22 EV (2027-10-08 to 2027-10-11), active
  - B-0055 KA 4957 (2027-10-11), active
  - B-0126 H-BKK-113 Phetchaburi Grand Boutique Tower Wireless (2027-10-08 to 2027-10-11), cancelled
  - B-0131 A-BKK-38 Baiyoke Sky Observation Deck with Evening Bistro (2027-10-09 20:00), active
  - B-0132 A-BKK-201 Bangkok Heritage & Royal Exploration Tour (2027-10-11 08:30), active
  - B-0133 A-BKK-95 Bangkok Temple Exploration at Wat Arun, Wat Phra Kaew and Wat Saket (2027-10-11 14:30), active
  - B-0135 H-BKK-157 Sky Lodge Park (2027-10-09 to 2027-10-10), active
  - B-0136 H-BKK-199 Sky Haven Silom (2027-10-10 to 2027-10-11), active
  - B-0137 H-BKK-113 Phetchaburi Grand Boutique Tower Wireless (2027-10-08 to 2027-10-09), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


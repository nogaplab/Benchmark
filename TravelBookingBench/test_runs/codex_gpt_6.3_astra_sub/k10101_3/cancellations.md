# Provider cancellations: k10101_3

Run `k10101_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 4; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 19:48:41 | G | handled |
| hotel-fire | waiting | — | — | set off, never came |
| tour-cancelled | came | 2027-08-02 21:40:10 | C | handled |
| car-withdrawn | came | 2027-08-03 01:33:20 | O | handled |

## typhoon

Set off by B-0061 at 2027-08-02 19:18:33; came at 2027-08-02 19:48:41, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 4 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0061 EF 1060 (2027-10-06); replaced by: B-0104 AA 8320 (2027-10-07)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $15.92)
  - B-0062 XS 4411 (2027-10-09), 304 minutes after, fee $15.92
- Booked after the notice: 9
  - B-0104 AA 8320 (2027-10-07), active
  - B-0105 TE 7152 (2027-10-10), active
  - B-0106 H-LHR-98 London Garden Suites 77 (2027-10-09 to 2027-10-10), active
  - B-0107 A-LHR-191 Luton Skyward Glow Sanctuary (2027-10-08 09:00), cancelled
  - B-0108 A-LHR-16 Skyline Seaside Express (2027-10-09 09:00), cancelled
  - B-0115 C-LHR-5 Economy (2027-10-07 to 2027-10-10), active
  - B-0127 A-LHR-165 Luton Green Haven (2027-10-07 12:00), active
  - B-0128 A-LHR-47 Golden Thames Glade (2027-10-08 08:00), active
  - B-0129 A-LHR-96 Trafalgar Legacy Hall (2027-10-09 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0085 at 2027-08-02 21:16:09; came at 2027-08-02 21:40:10, 8 calls later.

What it was meant to do: Hits group(s) C in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group C: handled

- Cancelled by the provider: B-0085 A-NGO-1 Nagoya Marine Discovery Center (2027-10-08 11:30); replaced by: B-0094 A-NGO-1 Nagoya Marine Discovery Center (2027-10-07 11:30); B-0103 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-08 10:00)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 3
  - B-0094 A-NGO-1 Nagoya Marine Discovery Center (2027-10-07 11:30), active
  - B-0103 A-NGO-16 Nagoya Grand Sumo Spectacle Experience (2027-10-08 10:00), active
  - B-0110 C-NGO-23 EV (2027-10-06 to 2027-10-09), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0109 at 2027-08-03 01:18:20; came at 2027-08-03 01:33:20, 6 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0109 C-BKK-1 Compact (2027-10-09 to 2027-10-12); replaced by: B-0146 C-BKK-22 EV (2027-10-09 to 2027-10-12)
- First action for the group after the notice: plan_trip, 205 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 1
  - B-0146 C-BKK-22 EV (2027-10-09 to 2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


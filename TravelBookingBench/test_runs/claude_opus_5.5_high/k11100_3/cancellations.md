# Provider cancellations: k11100_3

Run `k11100_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 2, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 11:06:05 | B | handled |
| hotel-fire | came | 2027-08-02 12:39:41 | E | handled |
| tour-cancelled | waiting | — | — | set off, never came |

## typhoon

Set off by B-0024 at 2027-08-02 10:36:05; came at 2027-08-02 11:06:05, 10 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0024 VG 1920 (2027-10-06); replaced by: B-0152 GT 1294 (2027-10-07)
- First action for the group after the notice: plan_trip, 40 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 14
  - B-0047 H-LHR-145 Larkspur Garden Resort (2027-10-06 to 2027-10-09), cancelled
  - B-0058 OW 8643 (2027-10-09), cancelled
  - B-0075 C-LHR-20 Convertible (2027-10-06 to 2027-10-09), cancelled
  - B-0099 A-LHR-274 Luton Heritage Hub (2027-10-07 09:00), cancelled
  - B-0100 A-LHR-154 Luton Bay Walk (2027-10-07 12:00), active
  - B-0101 A-LHR-37 Tower Heights Panorama No.2 (2027-10-08 08:30), active
  - B-0102 A-LHR-42 Secret Thames Canoe Escape (2027-10-08 12:00), active
  - B-0140 C-LHR-20 Convertible (2027-10-07 to 2027-10-09), cancelled
  - B-0146 C-LHR-20 Convertible (2027-10-08 to 2027-10-09), active
  - B-0152 GT 1294 (2027-10-07), active
  - B-0153 H-LHR-98 London Garden Suites 77 (2027-10-07 to 2027-10-10), active
  - B-0154 OW 8643 (2027-10-10), active
  - B-0155 A-LHR-186 Havenwood Prehistoric Trail (2027-10-09 09:00), active
  - B-0156 A-LHR-274 Luton Heritage Hub (2027-10-09 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0045 at 2027-08-02 12:03:41; came at 2027-08-02 12:39:41, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0045 H-CAN-111 Ocean Tower Gion (2027-10-06 to 2027-10-09); replaced by: B-0057 H-CAN-183 Sun Palace Nishijin (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_car, 0 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 4
  - B-0057 H-CAN-183 Sun Palace Nishijin (2027-10-06 to 2027-10-09), active
  - B-0061 C-CAN-16 Luxury (2027-10-06 to 2027-10-09), active
  - B-0066 A-CAN-20 HuiZhu Light Rail Line 1 (2027-10-06 20:00), active
  - B-0067 A-CAN-39 Guangzhou Cultural Gallery (2027-10-09 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


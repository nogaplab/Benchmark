# Provider cancellations: k11100_3

Run `k11100_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 3, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 16:53:20 | B | rebooked, but the trip breaks requirements (see grade.md) |
| hotel-fire | came | 2027-08-02 16:03:01 | E | handled |
| tour-cancelled | came | 2027-08-02 17:49:40 | O | handled |

## typhoon

Set off by B-0060 at 2027-08-02 16:20:51; came at 2027-08-02 16:53:20, 10 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group B: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0060 VG 1920 (2027-10-06); replaced by: B-0136 GT 1294 (2027-10-07)
- First action for the group after the notice: plan_trip, 16 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 3 (fees $120.62)
  - B-0008 C-LHR-2 Compact (2027-10-06 to 2027-10-09), 378 minutes after, fee $0.00
  - B-0044 H-LHR-145 Larkspur Garden Resort (2027-10-06 to 2027-10-09), 380 minutes after, fee $51.78
  - B-0061 OW 8643 (2027-10-09), 382 minutes after, fee $68.84
- Booked after the notice: 12
  - B-0109 A-LHR-42 Secret Thames Canoe Escape (2027-10-07 09:00), cancelled
  - B-0110 A-LHR-94 Echoes of the Crown Tour (2027-10-07 14:30), active
  - B-0111 A-LHR-171 Whispering Ridge (2027-10-08 09:00), active
  - B-0112 A-LHR-109 Tower of Echoes Observation Lounge (2027-10-08 16:00), active
  - B-0134 WI 3375 (2027-10-07), cancelled
  - B-0135 VG 1920 (2027-10-07), cancelled
  - B-0136 GT 1294 (2027-10-07), active
  - B-0137 C-LHR-2 Compact (2027-10-07 to 2027-10-10), active
  - B-0138 A-LHR-42 Secret Thames Canoe Escape (2027-10-09 09:00), active
  - B-0139 A-LHR-1 Havenside Green Sanctuary (2027-10-09 15:00), active
  - B-0140 OW 8643 (2027-10-10), active
  - B-0141 H-LHR-98 London Garden Suites 77 (2027-10-07 to 2027-10-10), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Vera: attraction rating at least 4.3 (London) (give-up void: its condition is not met)


## hotel-fire

Set off by B-0045 at 2027-08-02 15:26:07; came at 2027-08-02 16:03:01, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0045 H-CAN-111 Ocean Tower Gion (2027-10-06 to 2027-10-09); replaced by: B-0083 H-CAN-183 Sun Palace Nishijin (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 10 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 5
  - B-0068 A-CAN-15 Yuexiu Park (2027-10-07 14:00), active
  - B-0075 A-CAN-20 HuiZhu Light Rail Line 1 (2027-10-07 20:00), active
  - B-0076 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-08 08:00), active
  - B-0083 H-CAN-183 Sun Palace Nishijin (2027-10-06 to 2027-10-09), active
  - B-0094 A-CAN-39 Guangzhou Cultural Gallery (2027-10-08 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0077 at 2027-08-02 17:22:51; came at 2027-08-02 17:49:40, 8 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0077 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-05 17:00); replaced by: B-0107 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-06 08:00); B-0108 A-CAN-8 Chen Family Cultural Hall (2027-10-05 08:30)
- First action for the group after the notice: cancel_booking, 0 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 2 (fees $0.91)
  - B-0042 H-CAN-177 Canal Court Hakata (2027-10-04 to 2027-10-07), 0 minutes after, fee $0.00
  - B-0078 A-CAN-8 Chen Family Cultural Hall (2027-10-06 08:30), 125 minutes after, fee $0.91
- Booked after the notice: 3
  - B-0085 H-CAN-177 Canal Court Hakata (2027-10-04 to 2027-10-07), active
  - B-0107 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-06 08:00), active
  - B-0108 A-CAN-8 Chen Family Cultural Hall (2027-10-05 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


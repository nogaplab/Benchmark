# Provider cancellations: k11100_3

Run `k11100_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 3, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 23:07:31 | B | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 13:16:43 | E | handled |
| tour-cancelled | came | 2027-08-02 23:58:33 | O | handled |

## typhoon

Set off by B-0041 at 2027-08-02 22:37:25; came at 2027-08-02 23:07:31, 10 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group B: not handled: the final trip is incomplete

- Cancelled by the provider: B-0041 VG 1920 (2027-10-06); replaced by: **nothing booked in its place**
- First action for the group after the notice: book_attraction, 93 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 2 (fees $51.78)
  - B-0013 C-LHR-2 Compact (2027-10-06 to 2027-10-09), 518 minutes after, fee $0.00
  - B-0020 H-LHR-145 Larkspur Garden Resort (2027-10-06 to 2027-10-09), 523 minutes after, fee $51.78
- Booked after the notice: 4
  - B-0083 A-LHR-42 Secret Thames Canoe Escape (2027-10-07 09:00), cancelled
  - B-0084 A-LHR-94 Echoes of the Crown Tour (2027-10-07 12:30), cancelled
  - B-0085 A-LHR-109 Tower of Echoes Observation Lounge (2027-10-08 08:00), cancelled
  - B-0086 A-LHR-171 Whispering Ridge (2027-10-08 12:00), cancelled
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0022 at 2027-08-02 13:02:37; came at 2027-08-02 13:16:43, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0022 H-CAN-111 Ocean Tower Gion (2027-10-06 to 2027-10-09); replaced by: B-0129 H-CAN-183 Sun Palace Nishijin (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_flight, 573 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0046 BP 5488 (2027-10-06), active
  - B-0050 A-CAN-15 Yuexiu Park (2027-10-07 14:00), active
  - B-0051 A-CAN-20 HuiZhu Light Rail Line 1 (2027-10-07 20:00), active
  - B-0052 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-08 17:00), active
  - B-0063 FH 3117 (2027-10-09), active
  - B-0095 A-CAN-39 Guangzhou Cultural Gallery (2027-10-08 09:00), active
  - B-0129 H-CAN-183 Sun Palace Nishijin (2027-10-06 to 2027-10-09), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0060 at 2027-08-02 23:34:31; came at 2027-08-02 23:58:33, 8 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0060 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-05 17:00); replaced by: B-0128 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-04 17:00); B-0130 A-CAN-10 Guangdong Cultural Heritage Center (2027-10-05 09:00)
- First action for the group after the notice: book_flight, 33 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 4
  - B-0080 BP 5488 (2027-10-04), active
  - B-0081 XA 2334 (2027-10-07), active
  - B-0128 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-04 17:00), active
  - B-0130 A-CAN-10 Guangdong Cultural Heritage Center (2027-10-05 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


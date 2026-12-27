# Provider cancellations: k11111_3

Run `k11111_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 2, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:23:11 | F | handled |
| hotel-fire | came | 2027-08-02 10:03:55 | M | handled |
| tour-cancelled | waiting | — | — | set off, never came |

## typhoon

Set off by B-0041 at 2027-08-02 13:15:20; came at 2027-08-02 13:23:11, 10 calls later.

What it was meant to do: Hits group(s) F in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 8 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0041 OF 6210 (2027-10-06); replaced by: B-0143 YM 6446 (2027-10-07)
- First action for the group after the notice: book_car, 26 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 3 (fees $4.09)
  - B-0026 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-07 09:00), 717 minutes after, fee $4.09
  - B-0036 H-BKK-29 Diamond Boutique Chinatown (2027-10-06 to 2027-10-09), 713 minutes after, fee $0.00
  - B-0042 VL 2410 (2027-10-09), 715 minutes after, fee $0.00
- Booked after the notice: 11
  - B-0048 C-BKK-20 Convertible (2027-10-06 to 2027-10-09), cancelled
  - B-0052 A-BKK-37 Tussauds Gallery Bangkok (2027-10-07 12:00), cancelled
  - B-0053 A-BKK-166 Aquaria Bangkok Hub (2027-10-09 12:00), active
  - B-0115 C-BKK-20 Convertible (2027-10-07 to 2027-10-09), cancelled
  - B-0127 H-BKK-126 Metro Plaza City (2027-10-06 to 2027-10-09), cancelled
  - B-0128 C-BKK-20 Convertible (2027-10-08 to 2027-10-09), active
  - B-0143 YM 6446 (2027-10-07), active
  - B-0144 VL 2410 (2027-10-10), active
  - B-0145 H-BKK-29 Diamond Boutique Chinatown (2027-10-07 to 2027-10-10), active
  - B-0146 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-07 15:00), active
  - B-0147 A-BKK-37 Tussauds Gallery Bangkok (2027-10-07 18:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0005 at 2027-08-02 09:42:27; came at 2027-08-02 10:03:55, 12 calls later.

What it was meant to do: Hits group(s) B, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group M: handled

- Cancelled by the provider: B-0005 H-DXB-152 Dubai View Resort 25 (2027-10-07 to 2027-10-10); replaced by: B-0031 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 23 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0031 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10), active
  - B-0045 SL 4726 (2027-10-10), active
  - B-0061 C-DXB-30 Compact (2027-10-07 to 2027-10-10), active
  - B-0087 A-DXB-20 Lagoon Mirage Park (2027-10-08 09:00), active
  - B-0088 A-DXB-96 Al Mina Heritage and Innovation Hub (2027-10-08 14:30), active
  - B-0089 A-DXB-1 Desert Oasis Sanctuary (2027-10-09 08:30), active
  - B-0090 A-DXB-14 Azure Vista Garden (2027-10-09 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


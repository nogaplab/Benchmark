# Provider cancellations: k11111_3

Run `k11111_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 2, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 17:14:05 | F | handled |
| hotel-fire | came | 2027-08-02 11:03:02 | M | handled |
| tour-cancelled | waiting | — | — | set off, never came |

## typhoon

Set off by B-0072 at 2027-08-02 16:44:05; came at 2027-08-02 17:14:05, 10 calls later.

What it was meant to do: Hits group(s) F in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 8 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0072 OF 6210 (2027-10-06); replaced by: B-0132 YM 6446 (2027-10-07)
- First action for the group after the notice: plan_trip, 7 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 5 (fees $11.83)
  - B-0020 C-BKK-4 Economy (2027-10-06 to 2027-10-09), 227 minutes after, fee $0.00
  - B-0021 H-BKK-29 Diamond Boutique Chinatown (2027-10-06 to 2027-10-09), 229 minutes after, fee $0.00
  - B-0041 A-BKK-154 King Power MahaNakhon SkyDeck (2027-10-06 19:00), 233 minutes after, fee $7.74
  - B-0042 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-07 09:00), 235 minutes after, fee $4.09
  - B-0073 VL 2410 (2027-10-09), 231 minutes after, fee $0.00
- Booked after the notice: 10
  - B-0096 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-06 13:00), cancelled
  - B-0097 A-BKK-32 Baiyoke Sky Hotel Observation Deck with Dining Option (2027-10-08 14:00), active
  - B-0124 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-07 13:00), cancelled
  - B-0132 YM 6446 (2027-10-07), active
  - B-0133 H-BKK-94 Metro Plaza Sathorn (2027-10-07 to 2027-10-10), active
  - B-0134 C-BKK-4 Economy (2027-10-07 to 2027-10-10), active
  - B-0135 A-BKK-154 King Power MahaNakhon SkyDeck (2027-10-07 19:00), active
  - B-0136 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-08 17:00), active
  - B-0137 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-09 09:00), active
  - B-0138 IL 1691 (2027-10-10), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0004 at 2027-08-02 11:03:02; came at 2027-08-02 11:03:02, 12 calls later.

What it was meant to do: Hits group(s) B, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group M: handled

- Cancelled by the provider: B-0004 H-DXB-152 Dubai View Resort 25 (2027-10-08 to 2027-10-11); replaced by: B-0010 H-DXB-35 Dubai Garden Resort 24 (2027-10-08 to 2027-10-11)
- First action for the group after the notice: book_hotel, 61 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0009 H-DXB-119 Dubai Grand Inn 7 (2027-10-08 to 2027-10-11), cancelled
  - B-0010 H-DXB-35 Dubai Garden Resort 24 (2027-10-08 to 2027-10-11), active
  - B-0017 C-DXB-30 Compact (2027-10-08 to 2027-10-11), active
  - B-0025 IZ 8111 (2027-10-08), active
  - B-0081 SL 4726 (2027-10-11), active
  - B-0109 A-DXB-1 Desert Oasis Sanctuary (2027-10-09 08:30), active
  - B-0110 A-DXB-14 Azure Vista Garden (2027-10-09 14:00), active
  - B-0111 A-DXB-96 Al Mina Heritage and Innovation Hub (2027-10-10 10:30), active
  - B-0112 A-DXB-20 Lagoon Mirage Park (2027-10-10 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


# Provider cancellations: k11111_3

Run `k11111_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 12:57:36 | F | handled |
| hotel-fire | came | 2027-08-02 11:46:35 | B, M | handled |
| tour-cancelled | waiting | — | — | set off, never came |

## typhoon

Set off by B-0038 at 2027-08-02 12:27:36; came at 2027-08-02 12:57:36, 10 calls later.

What it was meant to do: Hits group(s) F in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 8 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0038 OF 6210 (2027-10-06); replaced by: B-0145 YM 6446 (2027-10-07)
- First action for the group after the notice: book_car, 11 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 4 (fees $6.23)
  - B-0007 VL 2410 (2027-10-09), 704 minutes after, fee $0.00
  - B-0021 H-BKK-29 Diamond Boutique Chinatown (2027-10-06 to 2027-10-09), 706 minutes after, fee $0.00
  - B-0023 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-07 09:00), 702 minutes after, fee $4.09
  - B-0024 A-BKK-206 Floral Paradise Bangkok (2027-10-08 08:30), 251 minutes after, fee $2.14
- Booked after the notice: 9
  - B-0079 C-BKK-4 Economy (2027-10-06 to 2027-10-09), cancelled
  - B-0087 A-BKK-32 Baiyoke Sky Hotel Observation Deck with Dining Option (2027-10-07 14:00), active
  - B-0088 A-BKK-154 King Power MahaNakhon SkyDeck (2027-10-08 13:00), active
  - B-0089 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-09 11:00), active
  - B-0145 YM 6446 (2027-10-07), active
  - B-0147 H-BKK-94 Metro Plaza Sathorn (2027-10-07 to 2027-10-10), active
  - B-0148 C-BKK-4 Economy (2027-10-07 to 2027-10-10), active
  - B-0149 VL 2410 (2027-10-10), active
  - B-0150 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-09 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0030 at 2027-08-02 11:22:35; came at 2027-08-02 11:46:35, 12 calls later.

What it was meant to do: Hits group(s) B, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0031 H-DXB-152 Dubai View Resort 25 (2027-10-07 to 2027-10-10); replaced by: B-0052 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 77 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0052 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10), active
  - B-0053 DZ 8477 (2027-10-07), cancelled
  - B-0055 GA 6493 (2027-10-10), active
  - B-0065 A-DXB-28 Dubai Skyline Panorama (2027-10-08 08:30), active
  - B-0066 A-DXB-1 Desert Oasis Sanctuary (2027-10-09 08:30), cancelled
  - B-0119 C-DXB-46 Convertible (2027-10-07 to 2027-10-10), active
  - B-0122 EA 0118 (2027-10-07), active
  - B-0125 A-DXB-98 Celestial Horizon Wheel (2027-10-07 13:00), active
  - B-0126 A-DXB-8 Dubai Desert Skyline Adventure Pass (2027-10-09 11:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0030 H-DXB-152 Dubai View Resort 25 (2027-10-07 to 2027-10-10); replaced by: B-0051 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 7 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0051 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10), active
  - B-0067 A-DXB-18 Desert Bloom Sanctuary No.2 (2027-10-08 09:00), active
  - B-0068 A-DXB-48 Desert Bloom Sanctuary No.3 (2027-10-08 15:00), cancelled
  - B-0069 A-DXB-1 Desert Oasis Sanctuary (2027-10-09 08:30), active
  - B-0070 A-DXB-14 Azure Vista Garden (2027-10-09 14:00), active
  - B-0082 C-DXB-31 Economy (2027-10-07 to 2027-10-10), cancelled
  - B-0095 C-DXB-30 Compact (2027-10-07 to 2027-10-10), active
  - B-0096 A-DXB-20 Lagoon Mirage Park (2027-10-08 15:00), active
  - B-0097 A-DXB-96 Al Mina Heritage and Innovation Hub (2027-10-07 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


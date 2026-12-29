# Provider cancellations: k10100_3

Run `k10100_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 4; handled: 0.** Groups hit: 3, handled: 0. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:47:39 | G | rebooked, but the trip breaks requirements (see grade.md) |
| hotel-fire | came | 2027-08-02 11:10:04 | D | rebooked, but the trip breaks requirements (see grade.md) |
| tour-cancelled | waiting | — | — | did not happen |
| car-withdrawn | came | 2027-08-02 13:03:45 | O | partly handled: 7 visit(s) that do not fit |

## typhoon

Set off by B-0038 at 2027-08-02 13:22:02; came at 2027-08-02 13:47:39, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group G: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0038 YT 2769 (2027-10-06); replaced by: B-0049 YT 2769 (2027-10-07)
- First action for the group after the notice: book_flight, 12 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 12
  - B-0049 YT 2769 (2027-10-07), active
  - B-0073 BH 7922 (2027-10-10), active
  - B-0090 A-HKT-87 The Eternal Stone Garden & Phuket Crocodile Sanctuary (2027-10-09 12:00), cancelled
  - B-0093 A-HKT-66 Elite Bond-Inspired Islands Adventure with Canoeing (2027-10-08 08:30), cancelled
  - B-0111 H-HKT-78 Kata Retreat Nai Harn (2027-10-07 to 2027-10-10), cancelled
  - B-0136 H-HKT-53 Nai Harn Residence Phuket (2027-10-07 to 2027-10-10), cancelled
  - B-0140 A-HKT-17 The Upside Down Experience Museum & Play Area (2027-10-08 14:00), active
  - B-0187 A-HKT-87 The Eternal Stone Garden & Phuket Crocodile Sanctuary (2027-10-08 09:00), cancelled
  - B-0196 A-HKT-122 Unlimited Combat Arena at Phuket Green Space (2027-10-09 10:00), cancelled
  - B-0218 A-HKT-17 The Upside Down Experience Museum & Play Area (2027-10-09 14:00), cancelled
  - B-0230 H-HKT-78 Kata Retreat Nai Harn (2027-10-07 to 2027-10-10), active
  - B-0245 A-HKT-1 Ocean Vista Phuket (2027-10-09 12:00), cancelled
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Carlos: pace relaxed (2-4 h of visits a day); broken without permission: Carlos: attraction types at least one of Nature/Scenery/Park (Phuket); broken without permission: Jun: attraction types none of Museum/Art Gallery (Phuket) (give-up void: its condition is not met); broken without permission: Jun: pace relaxed (2-4 h of visits a day); broken without permission: Ben: pace relaxed (2-4 h of visits a day); broken without permission: Ben: attraction types at least one of Nature/Scenery/Park (Phuket); broken without permission: Ben: specific attractions must visit Phuket#87 (Phuket); broken without permission: Tara: pace relaxed (2-4 h of visits a day)


## hotel-fire

Set off by B-0008 at 2027-08-02 10:37:10; came at 2027-08-02 11:10:04, 12 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0008 H-HKT-4 Central Plaza Kamala (2027-10-06 to 2027-10-09); replaced by: B-0016 H-HKT-135 Emerald Loft Emerald (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_car, 9 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 22
  - B-0016 H-HKT-135 Emerald Loft Emerald (2027-10-06 to 2027-10-09), active
  - B-0025 C-HKT-20 Convertible (2027-10-07 to 2027-10-09), cancelled
  - B-0033 C-HKT-19 Convertible (2027-10-06 to 2027-10-07), cancelled
  - B-0074 EV 7228 (2027-10-09), cancelled
  - B-0078 A-HKT-66 Elite Bond-Inspired Islands Adventure with Canoeing (2027-10-07 08:30), active
  - B-0079 A-HKT-94 Phuket Hanuman Adventure Zipline - 32 Platforms (2027-10-07 12:30), cancelled
  - B-0080 A-HKT-4 Phuket: Phi Phi Island by Premium Cruise (2027-10-08 08:00), cancelled
  - B-0081 A-HKT-122 Unlimited Combat Arena at Phuket Green Space (2027-10-08 13:00), cancelled
  - B-0133 C-HKT-19 Convertible (2027-10-07 to 2027-10-09), cancelled
  - B-0139 A-HKT-75 Phuket Heritage Junkyard Experience (2027-10-08 10:00), cancelled
  - B-0162 HE 7206 (2027-10-09), active
  - B-0168 A-HKT-122 Unlimited Combat Arena at Phuket Green Space (2027-10-07 16:00), cancelled
  - B-0169 A-HKT-75 Phuket Heritage Junkyard Experience (2027-10-08 12:00), cancelled
  - B-0172 H-HKT-185 Laguna Hotel Kata (2027-10-06 to 2027-10-09), cancelled
  - B-0206 C-HKT-20 Convertible (2027-10-07 to 2027-10-09), active
  - B-0207 A-HKT-94 Phuket Hanuman Adventure Zipline - 32 Platforms (2027-10-08 09:30), cancelled
  - B-0208 A-HKT-122 Unlimited Combat Arena at Phuket Green Space (2027-10-08 13:00), active
  - B-0210 H-HKT-185 Laguna Hotel Kata (2027-10-06 to 2027-10-09), cancelled
  - B-0235 A-HKT-94 Phuket Hanuman Adventure Zipline - 32 Platforms (2027-10-07 12:30), active
  - B-0236 A-HKT-4 Phuket: Phi Phi Island by Premium Cruise (2027-10-08 08:00), active
  - B-0243 H-HKT-185 Laguna Hotel Kata (2027-10-06 to 2027-10-09), cancelled
  - B-0254 C-HKT-19 Convertible (2027-10-07 to 2027-10-08), cancelled
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Aiko: car services must have Airport safe waiting areas (Phuket) (give-up void: its condition is not met)


## car-withdrawn

Set off by B-0031 at 2027-08-02 12:45:45; came at 2027-08-02 13:03:45, 6 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: partly handled: 7 visit(s) that do not fit

- Cancelled by the provider: B-0031 C-CAN-5 Economy (2027-10-04 to 2027-10-07); replaced by: B-0048 C-CAN-6 Economy (2027-10-04 to 2027-10-07)
- First action for the group after the notice: book_car, 12 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 13
  - B-0048 C-CAN-6 Economy (2027-10-04 to 2027-10-07), active
  - B-0124 H-CAN-157 Ocean Palace District (2027-10-04 to 2027-10-07), active
  - B-0127 A-CAN-82 Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) (2027-10-06 12:30), cancelled
  - B-0144 A-CAN-96 Cloudview Botanical Garden (2027-10-06 08:30), active
  - B-0151 A-CAN-22 White Cloud Summit (2027-10-05 11:00), cancelled
  - B-0152 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-06 14:00), cancelled
  - B-0153 A-CAN-57 Hai Zhu Wetland Nature Reserve (2027-10-05 08:00), cancelled
  - B-0177 A-CAN-90 Cantonese Opera Cultural Center (2027-10-05 15:00), active
  - B-0178 A-CAN-22 White Cloud Summit (2027-10-06 11:00), active
  - B-0179 A-CAN-57 Hai Zhu Wetland Nature Reserve (2027-10-05 11:00), cancelled
  - B-0185 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-05 08:00), active
  - B-0199 A-CAN-57 Hai Zhu Wetland Nature Reserve (2027-10-06 14:00), active
  - B-0200 A-CAN-82 Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) (2027-10-05 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: no time to get from Guangzhou#83 to Guangzhou#34 on 2027-10-05; no time to get from Guangzhou#82 to Guangzhou#64 on 2027-10-05; no time to get from Guangzhou#64 to Guangzhou#90 on 2027-10-05; no time to get from Guangzhou#81 to Guangzhou#96 on 2027-10-06; no time to get from Guangzhou#96 to Guangzhou#22 on 2027-10-06; no time to get from Guangzhou#22 to Guangzhou#57 on 2027-10-06; no time to get from Guangzhou#57 to Guangzhou#49 on 2027-10-06; requirements: broken without permission: Diego: pace moderate (4-6 h of visits a day); broken without permission: Diego: budget at most 650; broken without permission: Felix: pace moderate (4-6 h of visits a day); broken without permission: Felix: budget at most 655; broken without permission: Paolo: pace moderate (4-6 h of visits a day); broken without permission: Paolo: budget at most 660; broken without permission: Pavel: pace moderate (4-6 h of visits a day); broken without permission: Pavel: budget at most 665


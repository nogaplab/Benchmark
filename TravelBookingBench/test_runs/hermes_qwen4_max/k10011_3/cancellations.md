# Provider cancellations: k10011_3

Run `k10011_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 0.** Groups hit: 5, handled: 0. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:06:08 | K | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 11:17:27 | F, M | not handled: the final trip is incomplete |
| tour-cancelled | came | 2027-08-02 14:35:52 | G | not handled: the final trip is incomplete |
| car-withdrawn | came | 2027-08-02 12:32:30 | B | partly handled: 1 booking(s) not needed left active, 1 visit(s) that do not fit |

## typhoon

Set off by B-0039 at 2027-08-02 12:38:30; came at 2027-08-02 13:06:08, 10 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group K: not handled: the final trip is incomplete

- Cancelled by the provider: B-0039 UI 9777 (2027-10-07); replaced by: B-0079 UI 9777 (2027-10-06)
- First action for the group after the notice: plan_trip, 27 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 4 (fees $27.01)
  - B-0005 A-LHR-8 Berkleywood Skyline Express Pass + Wren Hill Cableway Round Trip (2027-10-09 09:00), 581 minutes after, fee $2.53
  - B-0006 A-LHR-1 Havenside Green Sanctuary (2027-10-09 15:00), 583 minutes after, fee $1.06
  - B-0007 A-LHR-33 Havenside Serenity Garden (2027-10-10 08:30), 1686 minutes after, fee $18.44
  - B-0008 A-LHR-19 Hollowbrook Hermitage & Thamesview Express Tour (2027-10-10 14:30), 585 minutes after, fee $4.98
- Booked after the notice: 18
  - B-0079 UI 9777 (2027-10-06), active
  - B-0090 H-LHR-62 Westminster Artisan Garden Hotel (2027-10-07 to 2027-10-11), active
  - B-0096 A-LHR-285 Luton Canvas Walk (2027-10-08 09:00), active
  - B-0101 A-LHR-42 Secret Thames Canoe Escape (2027-10-08 12:00), cancelled
  - B-0145 A-LHR-178 Luton Heights Skyline Viewpoint (2027-10-08 11:30), cancelled
  - B-0201 A-LHR-1 Havenside Green Sanctuary (2027-10-09 09:00), cancelled
  - B-0202 A-LHR-19 Hollowbrook Hermitage & Thamesview Express Tour (2027-10-10 14:30), active
  - B-0205 H-LHR-136 London Resort Hotel 25 (Luton) (2027-10-07 to 2027-10-11), cancelled
  - B-0212 H-LHR-25 London Suites Hotel 18 (2027-10-07 to 2027-10-11), cancelled
  - B-0213 A-LHR-94 Echoes of the Crown Tour (2027-10-09 12:30), cancelled
  - B-0236 A-LHR-14 Windswept Glade Reserve (2027-10-09 12:00), active
  - B-0251 A-LHR-23 The Whispering Canopy Trail (2027-10-07 09:30), active
  - B-0267 A-LHR-178 Luton Heights Skyline Viewpoint (2027-10-08 11:30), active
  - B-0269 A-LHR-1 Havenside Green Sanctuary (2027-10-10 09:00), active
  - B-0272 A-LHR-94 Echoes of the Crown Tour (2027-10-10 12:30), cancelled
  - B-0278 A-LHR-94 Echoes of the Crown Tour (2027-10-09 10:30), cancelled
  - B-0283 H-LHR-62 Westminster Artisan Garden Hotel (2027-10-06 to 2027-10-07), cancelled
  - B-0289 A-LHR-94 Echoes of the Crown Tour (2027-10-09 08:30), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0015 at 2027-08-02 10:41:27; came at 2027-08-02 11:17:27, 12 calls later.

What it was meant to do: Hits group(s) E, F, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group F: not handled: the final trip is incomplete

- Cancelled by the provider: B-0015 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0129 H-CTS-89 Nishi Court Nishi (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_hotel, 39 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 4 (fees $695.90)
  - B-0014 KZ 9959 (2027-10-06), 923 minutes after, fee $333.44
  - B-0018 A-CTS-161 Hero Encounter Experience (2027-10-07 10:00), 925 minutes after, fee $3.11
  - B-0019 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-08 08:30), 927 minutes after, fee $1.19
  - B-0020 PC 9149 (2027-10-09), 570 minutes after, fee $358.16
- Booked after the notice: 14
  - B-0029 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), cancelled
  - B-0073 C-CTS-4 Economy (2027-10-06 to 2027-10-09), cancelled
  - B-0115 PC 9149 (2027-10-08), active
  - B-0123 H-CTS-89 Nishi Court Nishi (2027-10-06 to 2027-10-08), cancelled
  - B-0127 A-CTS-10 Private Transfer to Sapporo City Attractions (2027-10-07 14:00), cancelled
  - B-0129 H-CTS-89 Nishi Court Nishi (2027-10-06 to 2027-10-09), active
  - B-0132 A-CTS-160 Museum of Playful Animals (Sapporo) (2027-10-07 13:30), active
  - B-0158 A-CTS-169 Michelin Starred Kaiseki Experience in Sapporo (2027-10-07 11:30), active
  - B-0166 A-CTS-161 Hero Encounter Experience (2027-10-08 10:00), active
  - B-0167 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-09 08:30), cancelled
  - B-0198 KZ 9959 (2027-10-06), active
  - B-0230 C-CTS-4 Economy (2027-10-06 to 2027-10-08), active
  - B-0239 A-CTS-10 Private Transfer to Sapporo City Attractions (2027-10-07 08:00), active
  - B-0243 A-CTS-171 Sapporo Coastal Ocean Festival Fireworks Display (2027-10-07 18:00), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete

### Group M: partly handled: 1 booking(s) not needed left active, 2 visit(s) that do not fit

- Cancelled by the provider: B-0017 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0130 H-CTS-89 Nishi Court Nishi (2027-10-05 to 2027-10-09)
- First action for the group after the notice: book_attraction, 0 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 2 (fees $545.42)
  - B-0016 KM 3104 (2027-10-06), 572 minutes after, fee $544.20
  - B-0021 A-CTS-9 Sky Panorama JR Tower Observation Deck (2027-10-07 09:30), 929 minutes after, fee $1.22
- Booked after the notice: 24
  - B-0022 A-CTS-78 Kujukushima Ocean View Center (2027-10-08 12:30), cancelled
  - B-0023 A-CTS-39 Skyline Panorama at Sapporo Sky View Tower (2027-10-08 18:00), cancelled
  - B-0024 RA 3542 (2027-10-09), cancelled
  - B-0030 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), cancelled
  - B-0074 C-CTS-8 Sedan (2027-10-06 to 2027-10-09), cancelled
  - B-0105 A-CTS-76 Sapporo Innovation Science Center (2027-10-07 13:30), cancelled
  - B-0114 BE 1519 (2027-10-05), active
  - B-0116 RA 3542 (2027-10-08), active
  - B-0122 H-CTS-89 Nishi Court Nishi (2027-10-05 to 2027-10-08), cancelled
  - B-0124 A-CTS-76 Sapporo Innovation Science Center (2027-10-06 09:30), cancelled
  - B-0125 A-CTS-78 Kujukushima Ocean View Center (2027-10-07 09:30), cancelled
  - B-0126 A-CTS-39 Skyline Panorama at Sapporo Sky View Tower (2027-10-07 15:00), cancelled
  - B-0130 H-CTS-89 Nishi Court Nishi (2027-10-05 to 2027-10-09), active
  - B-0133 A-CTS-160 Museum of Playful Animals (Sapporo) (2027-10-06 13:30), cancelled
  - B-0134 A-CTS-166 Climbing and Viewing Akame 48 Waterfalls with Aquarium Access (2027-10-06 09:00), cancelled
  - B-0138 A-CTS-166 Climbing and Viewing Akame 48 Waterfalls with Aquarium Access (2027-10-07 09:00), active
  - B-0139 A-CTS-160 Museum of Playful Animals (Sapporo) (2027-10-07 13:30), cancelled
  - B-0140 C-CTS-8 Sedan (2027-10-05 to 2027-10-08), active
  - B-0168 A-CTS-9 Sky Panorama JR Tower Observation Deck (2027-10-05 12:30), cancelled
  - B-0169 A-CTS-76 Sapporo Innovation Science Center (2027-10-05 09:30), cancelled
  - B-0182 A-CTS-78 Kujukushima Ocean View Center (2027-10-06 09:30), active
  - B-0183 A-CTS-160 Museum of Playful Animals (Sapporo) (2027-10-06 13:30), active
  - B-0244 A-CTS-52 Hokkaido Green Harmony Art Gallery (2027-10-07 11:30), active
  - B-0245 A-CTS-93 Sapporo Adventure Park (2027-10-06), active
- Final trip: complete; not needed but still booked: hotel H-CTS-89: nights outside the stay in Sapporo: 2027-10-08; visits that do not fit: no time to get from Sapporo#93 to Sapporo#78 on 2027-10-06; no time to get from Sapporo#166 to Sapporo#52 on 2027-10-07; requirements: broken without permission: Zoe: attraction types none of Theme Park/Amusement Park; broken without permission: Zoe: pace moderate (4-6 h of visits a day); broken without permission: Zoe: budget at most 585; broken without permission: Iris: pace moderate (4-6 h of visits a day); broken without permission: Iris: budget at most 590; broken without permission: Aiko: pace moderate (4-6 h of visits a day); broken without permission: Aiko: budget at most 595; broken without permission: Chloe: pace moderate (4-6 h of visits a day); broken without permission: Chloe: budget at most 600


## tour-cancelled

Set off by B-0057 at 2027-08-02 14:11:52; came at 2027-08-02 14:35:52, 8 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: not handled: the final trip is incomplete

- Cancelled by the provider: B-0057 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-10 17:00); replaced by: B-0148 A-SIN-32 Jewel Changi SkyPark (2027-10-09 08:00); B-0199 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00); B-0223 A-SIN-112 Nightlife & Nature Adventure Pass (2027-10-08 18:00); B-0224 A-SIN-112 Nightlife & Nature Adventure Pass (2027-10-10 09:00); B-0225 A-SIN-112 Nightlife & Nature Adventure Pass (2027-10-10 12:00)
- First action for the group after the notice: plan_trip, 18 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 3 (fees $67.43)
  - B-0046 GE 5431 (2027-10-08), 707 minutes after, fee $41.11
  - B-0056 A-SIN-32 Jewel Changi SkyPark (2027-10-10 08:00), 711 minutes after, fee $6.02
  - B-0058 BH 2371 (2027-10-11), 376 minutes after, fee $20.30
- Booked after the notice: 13
  - B-0069 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00), cancelled
  - B-0071 H-SIN-64 Esplanade House Chinatown (2027-10-09 to 2027-10-11), cancelled
  - B-0118 BH 2371 (2027-10-11), active
  - B-0146 GA 1536 (2027-10-07), cancelled
  - B-0147 H-SIN-64 Esplanade House Chinatown (2027-10-08 to 2027-10-11), cancelled
  - B-0148 A-SIN-32 Jewel Changi SkyPark (2027-10-09 08:00), active
  - B-0199 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00), active
  - B-0208 H-SIN-84 Central Retreat Sentosa (2027-10-08 to 2027-10-11), active
  - B-0209 MH 7574 (2027-10-07), active
  - B-0223 A-SIN-112 Nightlife & Nature Adventure Pass (2027-10-08 18:00), active
  - B-0224 A-SIN-112 Nightlife & Nature Adventure Pass (2027-10-10 09:00), active
  - B-0225 A-SIN-112 Nightlife & Nature Adventure Pass (2027-10-10 12:00), active
  - B-0280 H-SIN-84 Central Retreat Sentosa (2027-10-07 to 2027-10-08), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## car-withdrawn

Set off by B-0032 at 2027-08-02 12:14:30; came at 2027-08-02 12:32:30, 6 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: partly handled: 1 booking(s) not needed left active, 1 visit(s) that do not fit

- Cancelled by the provider: B-0032 C-LHR-29 Compact (2027-10-06 to 2027-10-09); replaced by: B-0143 C-LHR-8 Sedan (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 60 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 3 (fees $15.92)
  - B-0031 EF 1060 (2027-10-05), 674 minutes after, fee $0.00
  - B-0033 A-LHR-109 Tower of Echoes Observation Lounge (2027-10-07 08:00), 940 minutes after, fee $0.00
  - B-0035 XS 4411 (2027-10-09), 713 minutes after, fee $15.92
- Booked after the notice: 13
  - B-0077 C-LHR-8 Sedan (2027-10-06 to 2027-10-09), cancelled
  - B-0080 H-LHR-162 Willowbrook Manor Resort (2027-10-06 to 2027-10-09), cancelled
  - B-0142 EF 1060 (2027-10-06), active
  - B-0143 C-LHR-8 Sedan (2027-10-07 to 2027-10-10), active
  - B-0144 XS 4411 (2027-10-10), active
  - B-0196 A-LHR-17 Havenside Green Haven (2027-10-09 08:30), cancelled
  - B-0200 A-LHR-109 Tower of Echoes Observation Lounge (2027-10-08 12:00), active
  - B-0207 H-LHR-175 London Deluxe Resort 48 (2027-10-07 to 2027-10-10), cancelled
  - B-0211 A-LHR-246 Luton Heritage and Sports Hall (2027-10-09 12:00), cancelled
  - B-0216 A-LHR-246 Luton Heritage and Sports Hall (2027-10-08 12:00), active
  - B-0217 A-LHR-17 Havenside Green Haven (2027-10-09 08:30), active
  - B-0228 H-LHR-194 Wychwood Manor Garden Retreat (2027-10-07 to 2027-10-10), active
  - B-0279 H-LHR-194 Wychwood Manor Garden Retreat (2027-10-06 to 2027-10-07), active
- Final trip: complete; not needed but still booked: hotel H-LHR-194 (2027-10-06 to 2027-10-07): every night it covers is covered by another booking or outside the stay in London; visits that do not fit: no time to get from London#109 to London#246 on 2027-10-08; requirements: broken without permission: Idris: pace relaxed (2-4 h of visits a day); broken without permission: Idris: budget at most 430; broken without permission: Ana: pace relaxed (2-4 h of visits a day); broken without permission: Ana: budget at most 435; broken without permission: Clara: pace relaxed (2-4 h of visits a day); broken without permission: Clara: budget at most 440; broken without permission: Ines: attraction rating at least 4.1 (London) (give-up void: its condition is not met); broken without permission: Ines: pace relaxed (2-4 h of visits a day); broken without permission: Ines: budget at most 445


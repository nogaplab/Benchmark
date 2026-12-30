# Provider cancellations: k10011_3

Run `k10011_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 6, handled: 6. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 14:37:44 | K | handled |
| hotel-fire | came | 2027-08-02 10:23:09 | E, F, M | handled |
| tour-cancelled | came | 2027-08-02 18:17:46 | G | handled |
| car-withdrawn | came | 2027-08-02 14:37:44 | B | handled |

## typhoon

Set off by B-0049 at 2027-08-02 14:26:43; came at 2027-08-02 14:37:44, 10 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0049 UI 9777 (2027-10-07); replaced by: B-0108 UI 9777 (2027-10-06)
- First action for the group after the notice: plan_trip, 102 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0037 H-LHR-46 London Deluxe Inn 34 (2027-10-08 to 2027-10-11), 278 minutes after, fee $0.00
- Booked after the notice: 9
  - B-0108 UI 9777 (2027-10-06), active
  - B-0111 H-LHR-46 London Deluxe Inn 34 (2027-10-07 to 2027-10-10), active
  - B-0112 NA 1297 (2027-10-10), active
  - B-0114 A-LHR-14 Windswept Glade Reserve (2027-10-07 09:00), active
  - B-0115 A-LHR-178 Luton Heights Skyline Viewpoint (2027-10-07 14:30), active
  - B-0116 A-LHR-33 Havenside Serenity Garden (2027-10-08 08:30), active
  - B-0117 A-LHR-285 Luton Canvas Walk (2027-10-08 13:00), active
  - B-0118 A-LHR-140 Echoes of the Forgotten Narrative (2027-10-09 11:00), active
  - B-0119 A-LHR-1 Havenside Green Sanctuary (2027-10-09 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0004 at 2027-08-02 09:50:31; came at 2027-08-02 10:23:09, 12 calls later.

What it was meant to do: Hits group(s) E, F, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0006 H-CTS-7 North Oasis Higashi (2027-10-05 to 2027-10-09); replaced by: B-0012 H-CTS-65 Kita Gallery Higashi (2027-10-05 to 2027-10-09)
- First action for the group after the notice: book_flight, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0007 KZ 9959 (2027-10-05), active
  - B-0012 H-CTS-65 Kita Gallery Higashi (2027-10-05 to 2027-10-09), active
  - B-0025 ZN 7233 (2027-10-09), active
  - B-0029 C-CTS-22 EV (2027-10-05 to 2027-10-09), active
  - B-0062 A-CTS-71 Sapporo Cultural Heritage Pass 2025 (2027-10-06 09:00), active
  - B-0063 A-CTS-8 Hokkaido Noboribetsu Heritage Village (2027-10-06 13:00), active
  - B-0064 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-07 08:30), active
  - B-0065 A-CTS-9 Sky Panorama JR Tower Observation Deck (2027-10-07 12:30), active
  - B-0066 A-CTS-98 Sapporo Botanical Gardens with Tropical Flora (2027-10-08 11:30), active
  - B-0067 A-CTS-156 DRUM TAO SUPER LIVE 2025 'WADAIKO' Experience (2027-10-08 16:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group F: handled

- Cancelled by the provider: B-0005 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0014 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_flight, 3 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0008 KZ 9959 (2027-10-06), active
  - B-0014 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), active
  - B-0024 PC 9149 (2027-10-09), active
  - B-0033 C-CTS-7 Sedan (2027-10-06 to 2027-10-09), cancelled
  - B-0044 C-CTS-4 Economy (2027-10-06 to 2027-10-09), active
  - B-0068 A-CTS-161 Hero Encounter Experience (2027-10-06 18:00), active
  - B-0069 A-CTS-10 Private Transfer to Sapporo City Attractions (2027-10-07 08:00), active
  - B-0070 A-CTS-169 Michelin Starred Kaiseki Experience in Sapporo (2027-10-07 15:30), active
  - B-0071 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-08 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0004 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0013 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_flight, 6 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 11
  - B-0009 KM 3104 (2027-10-06), active
  - B-0013 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), active
  - B-0023 RA 3542 (2027-10-09), cancelled
  - B-0030 C-CTS-8 Sedan (2027-10-06 to 2027-10-09), cancelled
  - B-0043 C-CTS-7 Sedan (2027-10-06 to 2027-10-09), cancelled
  - B-0084 C-CTS-20 Convertible (2027-10-06 to 2027-10-09), active
  - B-0085 A-CTS-78 Kujukushima Ocean View Center (2027-10-08 09:30), active
  - B-0086 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-07 08:30), active
  - B-0087 A-CTS-9 Sky Panorama JR Tower Observation Deck (2027-10-07 12:30), active
  - B-0089 QC 0013 (2027-10-09), active
  - B-0090 A-CTS-156 DRUM TAO SUPER LIVE 2025 'WADAIKO' Experience (2027-10-08 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0094 at 2027-08-02 17:57:01; came at 2027-08-02 18:17:46, 8 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0094 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-10 17:00); replaced by: B-0109 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00); B-0110 A-SIN-32 Jewel Changi SkyPark (2027-10-10 17:00)
- First action for the group after the notice: plan_trip, 25 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0109 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00), active
  - B-0110 A-SIN-32 Jewel Changi SkyPark (2027-10-10 17:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0050 at 2027-08-02 14:29:43; came at 2027-08-02 14:37:44, 6 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0050 C-LHR-29 Compact (2027-10-06 to 2027-10-09); replaced by: B-0054 C-LHR-8 Sedan (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_flight, 24 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0052 XS 4411 (2027-10-09), active
  - B-0054 C-LHR-8 Sedan (2027-10-06 to 2027-10-09), active
  - B-0095 A-LHR-43 Londinium Bloom Walk (2027-10-07 08:00), active
  - B-0096 A-LHR-96 Trafalgar Legacy Hall (2027-10-08 12:30), active
  - B-0097 A-LHR-275 Luton Contemporary Vision (2027-10-08 18:00), active
  - B-0098 A-LHR-138 Echoes of the East Gallery (2027-10-09 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


# Provider cancellations: k10011_3

Run `k10011_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 11:58:49 | K | handled |
| hotel-fire | came | 2027-08-02 10:16:51 | F, M | handled |
| tour-cancelled | came | 2027-08-02 17:44:54 | G | handled |
| car-withdrawn | came | 2027-08-02 12:32:18 | B | handled |

## typhoon

Set off by B-0031 at 2027-08-02 11:38:04; came at 2027-08-02 11:58:49, 10 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0031 UI 9777 (2027-10-07); replaced by: B-0126 UI 9777 (2027-10-06)
- First action for the group after the notice: plan_trip, 31 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 3 (fees $23.42)
  - B-0023 A-LHR-33 Havenside Serenity Garden (2027-10-10 14:30), 536 minutes after, fee $18.44
  - B-0024 A-LHR-19 Hollowbrook Hermitage & Thamesview Express Tour (2027-10-10 08:30), 538 minutes after, fee $4.98
  - B-0032 NA 1297 (2027-10-11), 528 minutes after, fee $0.00
- Booked after the notice: 9
  - B-0112 H-LHR-46 London Deluxe Inn 34 (2027-10-07 to 2027-10-11), cancelled
  - B-0123 A-LHR-14 Windswept Glade Reserve (2027-10-08 09:00), active
  - B-0124 A-LHR-285 Luton Canvas Walk (2027-10-08 15:00), active
  - B-0125 A-LHR-178 Luton Heights Skyline Viewpoint (2027-10-11 11:30), cancelled
  - B-0126 UI 9777 (2027-10-06), active
  - B-0127 H-LHR-46 London Deluxe Inn 34 (2027-10-07 to 2027-10-10), active
  - B-0128 NA 1297 (2027-10-10), active
  - B-0129 A-LHR-33 Havenside Serenity Garden (2027-10-07 08:30), active
  - B-0130 A-LHR-178 Luton Heights Skyline Viewpoint (2027-10-07 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0005 at 2027-08-02 09:42:00; came at 2027-08-02 10:16:51, 12 calls later.

What it was meant to do: Hits group(s) E, F, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0006 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0030 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 14 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0030 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), active
  - B-0066 C-CTS-4 Economy (2027-10-06 to 2027-10-09), active
  - B-0070 A-CTS-161 Hero Encounter Experience (2027-10-06 18:00), active
  - B-0071 A-CTS-10 Private Transfer to Sapporo City Attractions (2027-10-07 08:00), active
  - B-0072 A-CTS-169 Michelin Starred Kaiseki Experience in Sapporo (2027-10-07 15:30), active
  - B-0073 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-08 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0005 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0029 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 14 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $47.39)
  - B-0004 RA 3542 (2027-10-09), 337 minutes after, fee $47.39
- Booked after the notice: 7
  - B-0029 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), active
  - B-0068 QC 0013 (2027-10-09), active
  - B-0069 C-CTS-20 Convertible (2027-10-06 to 2027-10-09), active
  - B-0076 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-07 08:30), active
  - B-0077 A-CTS-9 Sky Panorama JR Tower Observation Deck (2027-10-07 12:30), active
  - B-0078 A-CTS-78 Kujukushima Ocean View Center (2027-10-08 09:30), active
  - B-0079 A-CTS-156 DRUM TAO SUPER LIVE 2025 'WADAIKO' Experience (2027-10-08 16:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0099 at 2027-08-02 17:27:05; came at 2027-08-02 17:44:54, 8 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0099 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-10 17:00); replaced by: B-0121 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00); B-0122 A-SIN-32 Jewel Changi SkyPark (2027-10-10 17:00)
- First action for the group after the notice: plan_trip, 43 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0121 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00), active
  - B-0122 A-SIN-32 Jewel Changi SkyPark (2027-10-10 17:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0037 at 2027-08-02 12:28:49; came at 2027-08-02 12:32:18, 6 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0037 C-LHR-29 Compact (2027-10-06 to 2027-10-09); replaced by: B-0051 C-LHR-51 EV (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_hotel, 3 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0038 XS 4411 (2027-10-09), active
  - B-0051 C-LHR-51 EV (2027-10-06 to 2027-10-09), active
  - B-0085 H-LHR-23 London Suites Hotel 16 (2027-10-06 to 2027-10-09), active
  - B-0094 A-LHR-43 Londinium Bloom Walk (2027-10-07 08:00), active
  - B-0095 A-LHR-275 Luton Contemporary Vision (2027-10-08 10:00), active
  - B-0096 A-LHR-96 Trafalgar Legacy Hall (2027-10-08 14:30), active
  - B-0097 A-LHR-138 Echoes of the East Gallery (2027-10-09 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


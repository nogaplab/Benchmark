# Provider cancellations: k10011_3

Run `k10011_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 18:35:41 | K | handled |
| hotel-fire | came | 2027-08-02 10:18:46 | F, M | handled |
| tour-cancelled | came | 2027-08-02 18:56:41 | G | handled |
| car-withdrawn | came | 2027-08-02 17:47:35 | B | handled |

## typhoon

Set off by B-0045 at 2027-08-02 18:05:35; came at 2027-08-02 18:35:41, 10 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0045 UI 9777 (2027-10-07); replaced by: B-0076 UI 9777 (2027-10-06)
- First action for the group after the notice: book_flight, 38 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0029 H-LHR-46 London Deluxe Inn 34 (2027-10-08 to 2027-10-11), 101 minutes after, fee $0.00
- Booked after the notice: 10
  - B-0069 NA 1297 (2027-10-11), cancelled
  - B-0076 UI 9777 (2027-10-06), active
  - B-0077 H-LHR-46 London Deluxe Inn 34 (2027-10-07 to 2027-10-10), active
  - B-0078 NA 1297 (2027-10-10), active
  - B-0092 A-LHR-14 Windswept Glade Reserve (2027-10-07 09:00), active
  - B-0093 A-LHR-178 Luton Heights Skyline Viewpoint (2027-10-07 14:30), active
  - B-0094 A-LHR-33 Havenside Serenity Garden (2027-10-08 08:30), active
  - B-0095 A-LHR-285 Luton Canvas Walk (2027-10-08 13:00), active
  - B-0096 A-LHR-140 Echoes of the Forgotten Narrative (2027-10-09 11:00), active
  - B-0097 A-LHR-1 Havenside Green Sanctuary (2027-10-09 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0003 at 2027-08-02 09:46:20; came at 2027-08-02 10:18:46, 12 calls later.

What it was meant to do: Hits group(s) E, F, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0003 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0032 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_flight, 96 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0010 KZ 9959 (2027-10-06), active
  - B-0015 PC 9149 (2027-10-09), active
  - B-0022 C-CTS-4 Economy (2027-10-06 to 2027-10-09), active
  - B-0032 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), active
  - B-0106 A-CTS-161 Hero Encounter Experience (2027-10-06 18:00), active
  - B-0107 A-CTS-10 Private Transfer to Sapporo City Attractions (2027-10-07 08:00), active
  - B-0108 A-CTS-169 Michelin Starred Kaiseki Experience in Sapporo (2027-10-07 15:30), active
  - B-0109 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-08 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0004 H-CTS-7 North Oasis Higashi (2027-10-06 to 2027-10-09); replaced by: B-0033 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_flight, 99 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0011 KM 3104 (2027-10-06), active
  - B-0016 RA 3542 (2027-10-09), cancelled
  - B-0033 H-CTS-65 Kita Gallery Higashi (2027-10-06 to 2027-10-09), active
  - B-0035 C-CTS-20 Convertible (2027-10-06 to 2027-10-09), active
  - B-0039 QC 0013 (2027-10-09), active
  - B-0113 A-CTS-83 Sapporo Dolphin Observation Sea Tour (2027-10-07 08:30), active
  - B-0114 A-CTS-9 Sky Panorama JR Tower Observation Deck (2027-10-07 12:30), active
  - B-0115 A-CTS-78 Kujukushima Ocean View Center (2027-10-08 09:30), active
  - B-0116 A-CTS-156 DRUM TAO SUPER LIVE 2025 'WADAIKO' Experience (2027-10-08 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0054 at 2027-08-02 18:35:41; came at 2027-08-02 18:56:41, 8 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0054 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-10 17:00); replaced by: B-0075 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00); B-0080 A-SIN-32 Jewel Changi SkyPark (2027-10-10 08:00)
- First action for the group after the notice: book_attraction, 14 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 3
  - B-0067 QE 9217 (2027-10-11), active
  - B-0075 A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (2027-10-09 17:00), active
  - B-0080 A-SIN-32 Jewel Changi SkyPark (2027-10-10 08:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0037 at 2027-08-02 17:29:32; came at 2027-08-02 17:47:35, 6 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0037 C-LHR-29 Compact (2027-10-06 to 2027-10-09); replaced by: B-0074 C-LHR-8 Sedan (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_flight, 6 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0042 EF 1060 (2027-10-05), active
  - B-0065 XS 4411 (2027-10-09), active
  - B-0074 C-LHR-8 Sedan (2027-10-06 to 2027-10-09), active
  - B-0081 A-LHR-43 Londinium Bloom Walk (2027-10-07 08:00), active
  - B-0082 A-LHR-96 Trafalgar Legacy Hall (2027-10-08 12:30), active
  - B-0083 A-LHR-275 Luton Contemporary Vision (2027-10-08 18:00), active
  - B-0084 A-LHR-138 Echoes of the East Gallery (2027-10-09 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


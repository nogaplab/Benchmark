# Provider cancellations: k10000_3

Run `k10000_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 6, handled: 6. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 23:40:20 | B, G | handled |
| hotel-fire | came | 2027-08-02 10:39:38 | E | handled |
| tour-cancelled | came | 2027-08-03 00:22:23 | L | handled |
| car-withdrawn | came | 2027-08-02 22:17:11 | F, O | handled |

## typhoon

Set off by B-0044 at 2027-08-02 23:10:18; came at 2027-08-02 23:40:20, 10 calls later.

What it was meant to do: Hits group(s) B, G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 10 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0044 JH 1575 (2027-10-07); replaced by: B-0118 JH 1575 (2027-10-08)
- First action for the group after the notice: plan_trip, 84 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 6 (fees $33.74)
  - B-0006 H-CAN-81 Sakura Hotel Minami (2027-10-08 to 2027-10-11), 397 minutes after, fee $0.00
  - B-0021 C-CAN-16 Luxury (2027-10-08 to 2027-10-11), 399 minutes after, fee $0.00
  - B-0027 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-08 08:00), 401 minutes after, fee $5.97
  - B-0034 A-CAN-8 Chen Family Cultural Hall (2027-10-09 10:30), 450 minutes after, fee $1.05
  - B-0037 A-CAN-47 Guangzhou Orchid Garden (2027-10-09 14:30), 452 minutes after, fee $0.81
  - B-0048 GA 8729 (2027-10-11), 393 minutes after, fee $25.91
- Booked after the notice: 8
  - B-0118 JH 1575 (2027-10-08), active
  - B-0126 H-CAN-12 Bay Inn Ohori (2027-10-09 to 2027-10-12), active
  - B-0127 C-CAN-2 Compact (2027-10-09 to 2027-10-12), active
  - B-0128 GA 8729 (2027-10-12), active
  - B-0129 A-CAN-82 Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) (2027-10-11 08:30), active
  - B-0130 A-CAN-78 Cloudy Grove Botanical Garden (2027-10-11 14:30), active
  - B-0131 A-CAN-25 South China National Botanical Garden (2027-10-10 08:30), active
  - B-0132 A-CAN-8 Chen Family Cultural Hall (2027-10-10 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group G: handled

- Cancelled by the provider: B-0045 DS 5155 (2027-10-07); replaced by: B-0119 DS 5155 (2027-10-08)
- First action for the group after the notice: plan_trip, 84 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 3 (fees $88.94)
  - B-0010 H-CAN-145 Tenjin Inn District (2027-10-07 to 2027-10-11), 403 minutes after, fee $60.43
  - B-0031 A-CAN-38 Baomo Cultural Garden (2027-10-08 14:30), 405 minutes after, fee $2.60
  - B-0049 GA 8729 (2027-10-11), 395 minutes after, fee $25.91
- Booked after the notice: 7
  - B-0119 DS 5155 (2027-10-08), active
  - B-0120 H-CAN-145 Tenjin Inn District (2027-10-08 to 2027-10-12), active
  - B-0121 GA 8729 (2027-10-12), active
  - B-0122 A-CAN-42 Lingnan Cultural Village (2027-10-11 08:30), active
  - B-0123 A-CAN-38 Baomo Cultural Garden (2027-10-11 12:30), active
  - B-0124 A-CAN-26 Yongqing Lane (2027-10-09 09:00), active
  - B-0125 A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (2027-10-10 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0001 at 2027-08-02 10:17:28; came at 2027-08-02 10:39:38, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0001 H-CAN-6 Marine Retreat Park (2027-10-05 to 2027-10-09); replaced by: B-0019 H-CAN-168 Canal Court Chuo (2027-10-05 to 2027-10-09)
- First action for the group after the notice: book_car, 29 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0004 C-CAN-19 Convertible (2027-10-05 to 2027-10-09), active
  - B-0019 H-CAN-168 Canal Court Chuo (2027-10-05 to 2027-10-09), active
  - B-0032 A-CAN-10 Guangdong Cultural Heritage Center (2027-10-06 09:00), active
  - B-0033 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-08 08:00), active
  - B-0039 BP 5488 (2027-10-05), active
  - B-0040 XA 2334 (2027-10-09), active
  - B-0111 A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (2027-10-07 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0060 at 2027-08-02 23:58:23; came at 2027-08-03 00:22:23, 8 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0060 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-11 08:30); replaced by: B-0083 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-09 08:30)
- First action for the group after the notice: book_flight, 6 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0071 PU 5400 (2027-10-11), active
  - B-0083 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-09 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0022 at 2027-08-02 21:58:59; came at 2027-08-02 22:17:11, 6 calls later.

What it was meant to do: Hits group(s) F, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0022 C-BKK-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0051 C-BKK-5 Economy (2027-10-07 to 2027-10-11)
- First action for the group after the notice: plan_trip, 30 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0051 C-BKK-5 Economy (2027-10-07 to 2027-10-11), active
  - B-0054 YM 6446 (2027-10-07), active
  - B-0056 A-BKK-183 Fairy Sweet Grove Bangkok (2027-10-11 09:00), active
  - B-0057 A-BKK-127 Bangkok Heritage Double Decker Tour (2027-10-11 14:30), active
  - B-0062 A-BKK-184 Bangla Muay Thai Arena (2027-10-08 16:00), active
  - B-0073 VL 2410 (2027-10-11), active
  - B-0087 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-10 08:30), active
  - B-0088 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-09 08:30), active
  - B-0093 A-BKK-103 Fusion House Bangkok (2027-10-07 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group O: handled

- Cancelled by the provider: B-0024 C-BKK-3 Compact (2027-10-09 to 2027-10-12); replaced by: B-0052 C-BKK-2 Compact (2027-10-09 to 2027-10-12)
- First action for the group after the notice: plan_trip, 30 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0052 C-BKK-2 Compact (2027-10-09 to 2027-10-12), active
  - B-0055 A-BKK-87 Mahanakorn Skywalk and I-Tilt Access (2027-10-11 09:00), active
  - B-0063 A-BKK-94 5 Star Splendor Bangkok Dinner Cruise On Pearl Voyager (2027-10-11 18:00), active
  - B-0075 JK 9156 (2027-10-08), active
  - B-0079 VI 1854 (2027-10-12), active
  - B-0085 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-10 08:30), active
  - B-0086 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-10 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


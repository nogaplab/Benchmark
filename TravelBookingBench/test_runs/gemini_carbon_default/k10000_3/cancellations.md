# Provider cancellations: k10000_3

Run `k10000_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 17:26:26 | B | handled |
| hotel-fire | came | 2027-08-02 12:32:11 | E | handled |
| tour-cancelled | came | 2027-08-02 21:42:24 | L | handled |
| car-withdrawn | came | 2027-08-02 09:57:28 | F, O | handled |

## typhoon

Set off by B-0055 at 2027-08-02 16:56:30; came at 2027-08-02 17:26:26, 10 calls later.

What it was meant to do: Hits group(s) B, G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 10 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0055 JH 1575 (2027-10-07); replaced by: B-0088 JH 1575 (2027-10-08)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 3 (fees $25.91)
  - B-0002 C-CAN-16 Luxury (2027-10-08 to 2027-10-11), 78 minutes after, fee $0.00
  - B-0054 H-CAN-81 Sakura Hotel Minami (2027-10-08 to 2027-10-11), 80 minutes after, fee $0.00
  - B-0056 GA 8729 (2027-10-11), 82 minutes after, fee $25.91
- Booked after the notice: 8
  - B-0086 H-CAN-81 Sakura Hotel Minami (2027-10-09 to 2027-10-12), active
  - B-0087 C-CAN-17 Luxury (2027-10-09 to 2027-10-12), active
  - B-0088 JH 1575 (2027-10-08), active
  - B-0089 QC 7296 (2027-10-12), active
  - B-0093 A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (2027-10-10 09:00), active
  - B-0094 A-CAN-8 Chen Family Cultural Hall (2027-10-10 12:30), active
  - B-0095 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-11 08:00), active
  - B-0096 A-CAN-100 Guangzhou: Meni 2025 'Opening' National Tour (2027-10-11 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0008 at 2027-08-02 12:28:46; came at 2027-08-02 12:32:11, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0008 H-CAN-6 Marine Retreat Park (2027-10-05 to 2027-10-09); replaced by: B-0013 H-CAN-168 Canal Court Chuo (2027-10-05 to 2027-10-09)
- First action for the group after the notice: plan_trip, 14 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0013 H-CAN-168 Canal Court Chuo (2027-10-05 to 2027-10-09), active
  - B-0014 C-CAN-10 SUV (2027-10-05 to 2027-10-09), active
  - B-0015 BP 5488 (2027-10-05), active
  - B-0043 A-CAN-92 Litchi Creek Waterway (2027-10-06 08:30), active
  - B-0044 A-CAN-84 Heartbridge Park (2027-10-08 08:30), active
  - B-0046 A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (2027-10-07 09:00), active
  - B-0047 FH 3117 (2027-10-09), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0124 at 2027-08-02 21:18:49; came at 2027-08-02 21:42:24, 8 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0124 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-11 08:30); replaced by: B-0130 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-08 08:30)
- First action for the group after the notice: book_attraction, 12 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 1
  - B-0130 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-08 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0003 at 2027-08-02 09:48:34; came at 2027-08-02 09:57:28, 6 calls later.

What it was meant to do: Hits group(s) F, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0003 C-BKK-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0027 C-BKK-5 Economy (2027-10-07 to 2027-10-11)
- First action for the group after the notice: book_hotel, 12 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0026 H-BKK-47 Ocean Suites Riverside (2027-10-07 to 2027-10-11), active
  - B-0027 C-BKK-5 Economy (2027-10-07 to 2027-10-11), active
  - B-0028 A-BKK-220 Private Funky Frog Tuk Tuk Ride Tour in Ayutthaya Attractions (2027-10-07 15:00), active
  - B-0029 A-BKK-184 Bangla Muay Thai Arena (2027-10-08 20:00), active
  - B-0030 A-BKK-167 Muay Thai Patong Boxing Arena (2027-10-09 12:00), active
  - B-0031 A-BKK-206 Floral Paradise Bangkok (2027-10-10 08:30), active
  - B-0032 A-BKK-192 Historic Heritage Loop at Ayutthaya by ATV Adventure (2027-10-11 12:30), active
  - B-0048 YM 6446 (2027-10-07), active
  - B-0049 VL 2410 (2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group O: handled

- Cancelled by the provider: B-0005 C-BKK-3 Compact (2027-10-09 to 2027-10-12); replaced by: B-0039 C-BKK-2 Compact (2027-10-09 to 2027-10-12)
- First action for the group after the notice: plan_trip, 19 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0034 A-BKK-87 Mahanakorn Skywalk and I-Tilt Access (2027-10-11 12:00), active
  - B-0035 A-BKK-94 5 Star Splendor Bangkok Dinner Cruise On Pearl Voyager (2027-10-11 18:00), active
  - B-0036 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-10 08:30), active
  - B-0037 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-10 14:00), active
  - B-0038 H-BKK-198 Ocean Haven Central (2027-10-09 to 2027-10-12), active
  - B-0039 C-BKK-2 Compact (2027-10-09 to 2027-10-12), active
  - B-0052 JK 9156 (2027-10-08), active
  - B-0053 VI 1854 (2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


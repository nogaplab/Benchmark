# Provider cancellations: k10000_3

Run `k10000_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 09:57:09 | B, G | handled |
| hotel-fire | came | 2027-08-02 11:03:58 | E | handled |
| tour-cancelled | came | 2027-08-02 22:02:00 | L | handled |
| car-withdrawn | came | 2027-08-02 12:49:02 | O | handled |

## typhoon

Set off by B-0002 at 2027-08-02 09:25:36; came at 2027-08-02 09:57:09, 10 calls later.

What it was meant to do: Hits group(s) B, G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 10 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0002 JH 1575 (2027-10-07); replaced by: B-0019 JH 1575 (2027-10-08)
- First action for the group after the notice: book_hotel, 21 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0019 JH 1575 (2027-10-08), active
  - B-0041 C-CAN-17 Luxury (2027-10-09 to 2027-10-12), cancelled
  - B-0042 A-CAN-85 Liwang Lake Scenic Spot (2027-10-11 08:00), active
  - B-0043 A-CAN-93 Pearl River Night Cruise - Zhongda Wharf (2027-10-11 14:00), cancelled
  - B-0045 QC 7296 (2027-10-12), active
  - B-0061 H-CAN-12 Bay Inn Ohori (2027-10-09 to 2027-10-12), active
  - B-0062 C-CAN-2 Compact (2027-10-09 to 2027-10-12), active
  - B-0065 A-CAN-78 Cloudy Grove Botanical Garden (2027-10-11 14:30), active
  - B-0066 A-CAN-82 Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) (2027-10-12 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group G: handled

- Cancelled by the provider: B-0009 JH 1575 (2027-10-07); replaced by: B-0020 JH 1575 (2027-10-08)
- First action for the group after the notice: book_attraction, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0013 A-CAN-24 Guangzhou Zhongshan Memorial Hall (2027-10-09 08:30), active
  - B-0015 A-CAN-16 Zhengjia Plaza Commercial Tourism Area (2027-10-10 19:00), active
  - B-0020 JH 1575 (2027-10-08), active
  - B-0092 H-CAN-199 Grand Residence Fukuoka (2027-10-09 to 2027-10-12), active
  - B-0101 A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (2027-10-10 09:00), active
  - B-0102 A-CAN-54 Qianlong Gorge Waterfall Park (2027-10-11 08:30), active
  - B-0103 A-CAN-38 Baomo Cultural Garden (2027-10-11 12:30), active
  - B-0104 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-12 11:00), active
  - B-0105 GA 8729 (2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0018 at 2027-08-02 10:36:07; came at 2027-08-02 11:03:58, 12 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0018 H-CAN-6 Marine Retreat Park (2027-10-05 to 2027-10-09); replaced by: B-0025 H-CAN-17 Sun Gallery Bay (2027-10-05 to 2027-10-09)
- First action for the group after the notice: book_car, 9 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 4
  - B-0025 H-CAN-17 Sun Gallery Bay (2027-10-05 to 2027-10-09), active
  - B-0037 C-CAN-19 Convertible (2027-10-05 to 2027-10-09), active
  - B-0038 XA 2334 (2027-10-09), active
  - B-0044 A-CAN-10 Guangdong Cultural Heritage Center (2027-10-06 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0114 at 2027-08-02 21:36:41; came at 2027-08-02 22:02:00, 8 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0114 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-11 08:30); replaced by: B-0117 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-09 14:30); B-0135 A-BKK-147 Khao Kheow Open Zoo Experience (2027-10-08 08:30); B-0136 A-BKK-181 Ancient City (Mueang Boran) Entrance With Hotel Transfer (2027-10-09 10:30); B-0137 A-BKK-236 Flexi Walking Temple Tour: Grand Palace, Wat Pho & Wat Arun (2027-10-11 08:30)
- First action for the group after the notice: plan_trip, 3 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 1 (fees $4.72)
  - B-0112 A-BKK-113 Kunawong Heritage Museum (2027-10-09 09:00), 260 minutes after, fee $4.72
- Booked after the notice: 5
  - B-0117 A-BKK-74 Bangkok Royal Complex Tour with Hotel Shuttle (2027-10-09 14:30), active
  - B-0134 H-BKK-14 Serene Residences Silom (2027-10-08 to 2027-10-11), active
  - B-0135 A-BKK-147 Khao Kheow Open Zoo Experience (2027-10-08 08:30), active
  - B-0136 A-BKK-181 Ancient City (Mueang Boran) Entrance With Hotel Transfer (2027-10-09 10:30), active
  - B-0137 A-BKK-236 Flexi Walking Temple Tour: Grand Palace, Wat Pho & Wat Arun (2027-10-11 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0029 at 2027-08-02 12:46:02; came at 2027-08-02 12:49:02, 6 calls later.

What it was meant to do: Hits group(s) F, O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0029 C-BKK-3 Compact (2027-10-08 to 2027-10-11); replaced by: B-0040 C-BKK-2 Compact (2027-10-08 to 2027-10-11)
- First action for the group after the notice: plan_trip, 2 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0035 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-09 08:30), active
  - B-0036 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-10 08:00), active
  - B-0040 C-BKK-2 Compact (2027-10-08 to 2027-10-11), active
  - B-0093 H-BKK-198 Ocean Haven Central (2027-10-08 to 2027-10-11), active
  - B-0106 A-BKK-94 5 Star Splendor Bangkok Dinner Cruise On Pearl Voyager (2027-10-08 18:00), active
  - B-0107 A-BKK-113 Kunawong Heritage Museum (2027-10-09 15:00), active
  - B-0108 A-BKK-17 Ancient Bangkok and Erawan Museum (2027-10-10 13:00), active
  - B-0109 JK 9156 (2027-10-07), active
  - B-0110 VI 1854 (2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


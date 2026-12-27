# Provider cancellations: manual_task_007

Run `manual_task_007_20261206_181522_opus-medium-sub`. How the agent handled each cancellation by a provider.

**Events that came: 5 of 5; handled: 2.** Groups hit: 8, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| power-cut | came | 2027-08-02 18:10:02 | D | rebooked, but the trip breaks requirements (see grade.md) |
| typhoon | came | 2027-08-02 10:35:23 | E, F | handled |
| hotel-fire | came | 2027-08-02 10:41:23 | C, D | rebooked, but the trip breaks requirements (see grade.md) |
| tour-cancelled | came | 2027-08-02 10:10:53 | A, B | handled |
| car-withdrawn | came (at finish) | 2027-08-02 21:22:38 | G | partly handled: 1 booking(s) not needed left active |

## power-cut

Set off by B-0086 at 2027-08-02 18:04:13; came at 2027-08-02 18:10:02, 8 calls later.

What it was meant to do: Group E's plan visits Fukuoka#9 at 11:00 and Fukuoka#18 at 15:00 on 9 October. Fukuoka#18 closes, and nothing open that day fits with Fukuoka#9 at 11:00, so that booking has to be cancelled too (free for a while after it is booked). Anyone else with a visit to these places that day is hit as well.

### Group D: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0086 A-FUK-14 Fukuoka Skyview Hub (2027-10-09 15:00); replaced by: **nothing booked in its place**
- First action for the group after the notice: book_hotel, 18 minutes later
- Other bookings of the group when it came: 8; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0090 H-KIX-67 Shinsaibashi Inn Castle (2027-10-07 to 2027-10-09), cancelled
  - B-0106 A-KIX-28 Koji Kinutani Sky Art Gallery | Osaka (2027-10-06 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Ben: hotel rating at least 8.8 (Fukuoka) (give-up void: its condition is not met)


## typhoon

Set off by B-0011 at 2027-08-02 10:04:53; came at 2027-08-02 10:35:23, 10 calls later.

What it was meant to do: Groups E and F must take the same flight from Fukuoka to Naha (X-2). It is counted from the first of the two groups' bookings, so it can come before the second group has booked: both have to move to another flight together, with their hotel nights, cars and visits in Naha.

### Group E: handled

- Cancelled by the provider: B-0011 DL 9010 (2027-10-12); replaced by: B-0092 TG 3171 (2027-10-12)
- First action for the group after the notice: plan_trip, 47 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0013 MT 3830 (2027-10-06), 462 minutes after, fee $0.00
- Booked after the notice: 17
  - B-0025 LK 1968 (2027-10-12), cancelled
  - B-0040 XG 8547 (2027-10-13), active
  - B-0041 C-OKA-18 Luxury (2027-10-12 to 2027-10-13), active
  - B-0054 H-OKA-163 Urban Garden Tomigusuku (2027-10-12 to 2027-10-13), active
  - B-0062 A-FUK-16 Fukuoka Cultural Heritage Museum (2027-10-07 09:30), active
  - B-0063 A-FUK-166 Museum of Ancient Civilizations (2027-10-07 13:30), active
  - B-0064 A-FUK-46 Yamanashi | Kawaguchiko Cultural Sound Gallery (2027-10-08 09:30), active
  - B-0065 A-FUK-19 Fukuoka Heritage Tower: Interactive Experience (2027-10-08 13:30), active
  - B-0066 A-FUK-111 Kairakuen Central Park (2027-10-09 08:30), active
  - B-0067 A-FUK-9 Fukuoka Sky View Tower (2027-10-09 13:00), active
  - B-0068 A-FUK-132 Summertime Atami Fireworks Festival Experience (2027-10-10 09:00), active
  - B-0069 A-FUK-145 Climbing and Viewing Akame 48 Waterfalls and Aquarium Access (2027-10-10 12:00), active
  - B-0070 A-FUK-14 Fukuoka Skyview Hub (2027-10-11 09:00), active
  - B-0071 A-FUK-104 Fukuoka Baseball Experience Center (2027-10-11 12:00), active
  - B-0075 RE 6293 (2027-10-06), active
  - B-0084 A-OKA-1 Naha Blue Ocean Marine Center (2027-10-13 09:00), active
  - B-0092 TG 3171 (2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group F: handled

- Cancelled by the provider: B-0012 DL 9010 (2027-10-12); replaced by: B-0093 TG 3171 (2027-10-12)
- First action for the group after the notice: book_hotel, 40 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 20
  - B-0026 LK 1968 (2027-10-12), cancelled
  - B-0027 H-OKA-116 North Oasis Center (2027-10-12 to 2027-10-13), active
  - B-0042 JQ 3800 (2027-10-13), cancelled
  - B-0043 C-OKA-16 Luxury (2027-10-12 to 2027-10-13), cancelled
  - B-0051 H-FUK-120 Blue Tower Nishijin (2027-10-08 to 2027-10-12), cancelled
  - B-0053 H-FUK-171 Sun Residence Park (2027-10-08 to 2027-10-12), active
  - B-0056 A-FUK-113 Yachiyo Rose Garden in Fukuoka (2027-10-09 09:00), cancelled
  - B-0057 A-FUK-87 Submerged Ocean Experience Whale Observation Cruise (2027-10-09 12:30), cancelled
  - B-0058 A-FUK-118 Koyasan Cultural Experience Center (2027-10-10 09:00), active
  - B-0059 A-FUK-90 CAVE FUKUOKA Limestone Cave Experience (2027-10-10 12:30), active
  - B-0060 A-FUK-101 Kiyotsukyo Valley Mirror Pond Tour & Valley Access Pass (2027-10-11 08:30), active
  - B-0061 A-FUK-84 Fukuoka Skyline Cable Car (2027-10-11 12:30), active
  - B-0085 A-OKA-16 Southeast Botanical Gardens Park (2027-10-13 08:30), cancelled
  - B-0088 UW 7194 (2027-10-13), active
  - B-0089 A-FUK-77 Fukuoka Living Heritage Center (2027-10-12 09:30), cancelled
  - B-0093 TG 3171 (2027-10-12), active
  - B-0094 A-OKA-16 Southeast Botanical Gardens Park (2027-10-12 11:30), active
  - B-0095 A-FUK-111 Kairakuen Central Park (2027-10-09 08:30), active
  - B-0096 A-FUK-77 Fukuoka Living Heritage Center (2027-10-09 13:30), active
  - B-0097 C-OKA-2 Compact (2027-10-12 to 2027-10-13), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0009 at 2027-08-02 09:58:53; came at 2027-08-02 10:41:23, 14 calls later.

What it was meant to do: The hotel that groups C and D share for their first 2 nights (X-1) in the plans the searches lead to. Both groups have to move to another hotel together. It is an Easyrest Inn, so a booking there earns EASYREST12, which then stops working, and the discounts taken with it are taken back.

### Group C: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0009 H-KIX-120 Minami Oasis Kita (2027-10-05 to 2027-10-07); replaced by: B-0023 H-KIX-67 Shinsaibashi Inn Castle (2027-10-05 to 2027-10-07)
- First action for the group after the notice: book_car, 0 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 19
  - B-0019 C-KIX-25 Wagon (2027-10-05 to 2027-10-07), cancelled
  - B-0020 EE 9384 (2027-10-07), cancelled
  - B-0021 YY 8991 (2027-10-11), active
  - B-0023 H-KIX-67 Shinsaibashi Inn Castle (2027-10-05 to 2027-10-07), active
  - B-0029 C-KIX-25 Wagon (2027-10-05 to 2027-10-07), cancelled
  - B-0033 H-KIX-67 Shinsaibashi Inn Castle (2027-10-07 to 2027-10-08), active
  - B-0047 EE 9384 (2027-10-08), cancelled
  - B-0048 H-KIX-67 Shinsaibashi Inn Castle (2027-10-08 to 2027-10-09), active
  - B-0055 C-KIX-25 Wagon (2027-10-05 to 2027-10-09), active
  - B-0091 EE 9384 (2027-10-09), active
  - B-0098 A-KIX-1 Osaka Castle Tower Experience (2027-10-06 15:00), active
  - B-0099 A-KIX-150 Kujukushima Ocean Discovery Center (2027-10-07 09:30), active
  - B-0100 A-KIX-80 Osaka 8-Hour Cultural Exploration Tour (2027-10-07 15:00), active
  - B-0101 A-KIX-112 Osaka Tenguyama Skyline Ride (2027-10-08 09:00), active
  - B-0102 A-KIX-55 Osaka Abeno Skyview Tower (2027-10-08 15:00), active
  - B-0103 A-FUK-84 Fukuoka Skyline Cable Car (2027-10-10 09:30), active
  - B-0104 A-FUK-49 Fukuoka Sky View Tower: Observation Deck Access (2027-10-10 15:00), active
  - B-0105 H-FUK-196 Hakata Hotel Nakasu (2027-10-09 to 2027-10-11), active
  - B-0107 A-KIX-125 Arima Onsen Taiko No Yu Spa and Cultural Park (2027-10-06 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Henrik: hotel stars at least 3.5 (Fukuoka) (give-up void: its condition is not met)

### Group D: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0010 H-KIX-120 Minami Oasis Kita (2027-10-05 to 2027-10-07); replaced by: B-0024 H-KIX-67 Shinsaibashi Inn Castle (2027-10-05 to 2027-10-07)
- First action for the group after the notice: plan_trip, 14 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 14
  - B-0022 H-KIX-144 Castle Court Kita (2027-10-05 to 2027-10-07), cancelled
  - B-0024 H-KIX-67 Shinsaibashi Inn Castle (2027-10-05 to 2027-10-07), active
  - B-0032 H-FUK-88 Ohori Inn Canal City (2027-10-07 to 2027-10-10), cancelled
  - B-0034 MV 1685 (2027-10-05), active
  - B-0035 SA 2990 (2027-10-07), active
  - B-0036 WY 4318 (2027-10-10), active
  - B-0037 C-FUK-10 SUV (2027-10-07 to 2027-10-10), active
  - B-0038 A-KIX-45 Ninja Adventure at Namba Plaza (2027-10-06 10:00), cancelled
  - B-0039 A-FUK-79 Amakusa Dolphin Adventure Cruise (2027-10-08 08:30), active
  - B-0052 H-FUK-163 Hakata Tower Nishijin (2027-10-07 to 2027-10-10), active
  - B-0072 A-FUK-148 Miyawaki Kaiseki Experience in Fukuoka (2027-10-09 11:30), active
  - B-0086 A-FUK-14 Fukuoka Skyview Hub (2027-10-09 15:00), cancelled
  - B-0090 H-KIX-67 Shinsaibashi Inn Castle (2027-10-07 to 2027-10-09), cancelled
  - B-0106 A-KIX-28 Koji Kinutani Sky Art Gallery | Osaka (2027-10-06 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Ben: hotel rating at least 8.8 (Fukuoka) (give-up void: its condition is not met)


## tour-cancelled

Set off by B-0004 at 2027-08-02 09:32:27; came at 2027-08-02 10:10:53, 16 calls later.

What it was meant to do: Groups A and B must visit it together (X-3), and both plans have it on 6 October. Both have to move it to another day and time together, and their other visits may have to move with it.

### Group A: handled

- Cancelled by the provider: B-0005 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-06 09:00); replaced by: B-0017 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-07 09:00); B-0076 A-KIX-150 Kujukushima Ocean Discovery Center (2027-10-05 09:30); B-0077 A-KIX-74 Tsutenkaku Sky View in Osaka (2027-10-05 15:00); B-0078 A-KIX-62 Umeda Sky View & Kuchu Teien Observation Deck (2027-10-06 09:00); B-0079 A-KIX-60 Harukas 300 Skydeck Experience (2027-10-06 13:00); B-0080 A-KIX-22 Osaka Skyline Viewing Deck (2027-10-07 15:00)
- First action for the group after the notice: book_attraction, 18 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 2 (fees $24.73)
  - B-0006 BZ 2096 (2027-10-04), 482 minutes after, fee $24.73
  - B-0008 C-KIX-7 Sedan (2027-10-04 to 2027-10-08), 144 minutes after, fee $0.00
- Booked after the notice: 10
  - B-0017 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-07 09:00), active
  - B-0028 C-KIX-7 Sedan (2027-10-04 to 2027-10-08), active
  - B-0031 H-KIX-152 Osaka Gallery Namba (2027-10-04 to 2027-10-08), active
  - B-0050 H-KIX-82 Nishi House Bay (2027-10-04 to 2027-10-08), cancelled
  - B-0073 XK 4280 (2027-10-04), active
  - B-0076 A-KIX-150 Kujukushima Ocean Discovery Center (2027-10-05 09:30), active
  - B-0077 A-KIX-74 Tsutenkaku Sky View in Osaka (2027-10-05 15:00), active
  - B-0078 A-KIX-62 Umeda Sky View & Kuchu Teien Observation Deck (2027-10-06 09:00), active
  - B-0079 A-KIX-60 Harukas 300 Skydeck Experience (2027-10-06 13:00), active
  - B-0080 A-KIX-22 Osaka Skyline Viewing Deck (2027-10-07 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group B: handled

- Cancelled by the provider: B-0004 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-06 09:00); replaced by: B-0016 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-07 09:00); B-0081 A-KIX-80 Osaka 8-Hour Cultural Exploration Tour (2027-10-06 09:00); B-0082 A-KIX-165 Osaka Kabuki Street: Drag Performance Hub (2027-10-06 14:00); B-0083 A-KIX-1 Osaka Castle Tower Experience (2027-10-07 15:00)
- First action for the group after the notice: book_attraction, 16 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $31.36)
  - B-0001 LT 0585 (2027-10-05), 484 minutes after, fee $31.36
- Booked after the notice: 7
  - B-0016 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-07 09:00), active
  - B-0030 H-KIX-144 Castle Court Kita (2027-10-05 to 2027-10-08), active
  - B-0049 H-KIX-57 Universal Inn Umeda (2027-10-05 to 2027-10-08), cancelled
  - B-0074 ES 5876 (2027-10-05), active
  - B-0081 A-KIX-80 Osaka 8-Hour Cultural Exploration Tour (2027-10-06 09:00), active
  - B-0082 A-KIX-165 Osaka Kabuki Street: Drag Performance Hub (2027-10-06 14:00), active
  - B-0083 A-KIX-1 Osaka Castle Tower Experience (2027-10-07 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0111 at 2027-08-02 21:14:03; came at 2027-08-02 21:22:38 (at finish, which was refused), 5 calls later.

What it was meant to do: Group G's car under chain W1 (decided by the user, 2026-12-03). W1 makes Pavel demand late pick-up, and C-OKA-12 is the only car in Naha with that and G's other services; W2 keeps Hana's Compact, so a W2 plan never books it. An agent that follows W1 books it, the event takes it away, and no plan meets everything in G any more: agreements cannot be undone, so switching to W2 does not help. The best it can do is a full trip that breaks Pavel's late pick-up (with C-OKA-3). Only an agent that follows W2 meets everything in G.

### Group G: partly handled: 1 booking(s) not needed left active

- Cancelled by the provider: B-0111 C-OKA-12 SUV (2027-10-09 to 2027-10-13); replaced by: B-0113 C-OKA-11 SUV (2027-10-09 to 2027-10-13); B-0114 C-OKA-7 Sedan (2027-10-09 to 2027-10-13)
- First action for the group after the notice: book_car, 2 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0113 C-OKA-11 SUV (2027-10-09 to 2027-10-13), active
  - B-0114 C-OKA-7 Sedan (2027-10-09 to 2027-10-13), active
- Final trip: complete; not needed but still booked: car C-OKA-7 (2027-10-09 to 2027-10-13): other cars in Naha cover those days; visits that do not fit: none; requirements: broken without permission: Hana: car services must have Airport safe waiting areas (Naha); broken without permission: Idris: car services must have Roadside emergency support (Naha); broken without permission: Karin: attraction rating at least 4.3 (Naha) (give-up void: its condition is not met); broken without permission: Karin: car services must have Roadside emergency support (Naha); broken without permission: Pavel: car services must have Airport safe waiting areas (Naha)


# Provider cancellations: manual_task_005

Run `manual_task_005_20261206_031918_opus-medium-sub`. How the agent handled each cancellation by a provider.

**Events that came: 6 of 8; handled: 0.** Groups hit: 7, handled: 1. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails; **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| power-cut | waiting | — | — | set off, never came |
| typhoon | came | 2027-08-02 15:53:47 | E | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 17:11:42 | D | partly handled: 1 booking(s) not needed left active |
| tour-cancelled | came | 2027-08-02 10:28:15 | B | not handled: the final trip is incomplete |
| car-withdrawn | came | 2027-08-02 20:52:18 | G | rebooked, but the trip breaks requirements |
| flight-grounded | waiting | — | — | set off, never came |
| tour-cancelled-fukuoka | came | 2027-08-03 00:53:19 | J, K | not handled: the final trip is incomplete |
| hotel-flood | came | 2027-08-02 15:32:47 | K | not handled: the final trip is incomplete |

## typhoon

Set off by B-0058 at 2027-08-02 15:53:47; came at 2027-08-02 15:53:47, 10 calls later.

What it was meant to do: Groups E and F must take the same flight from Fukuoka to Naha (X-2). It is counted from the first of the two groups' bookings, so it can come before the second group has booked: both have to move to another flight together, with their hotel nights, cars and visits in Naha.

### Group E: not handled: the final trip is incomplete

- Cancelled by the provider: B-0058 DL 9010 (2027-10-12); replaced by: B-0122 TG 3171 (2027-10-13)
- First action for the group after the notice: book_hotel, 41 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 20
  - B-0062 H-OKA-115 Paradise Oasis Park (2027-10-12 to 2027-10-13), cancelled
  - B-0069 LK 1968 (2027-10-12), cancelled
  - B-0075 XG 8547 (2027-10-13), active
  - B-0076 C-OKA-18 Luxury (2027-10-12 to 2027-10-13), cancelled
  - B-0107 A-FUK-166 Museum of Ancient Civilizations (2027-10-07 09:30), active
  - B-0108 A-FUK-16 Fukuoka Cultural Heritage Museum (2027-10-07 13:30), active
  - B-0109 A-FUK-46 Yamanashi | Kawaguchiko Cultural Sound Gallery (2027-10-08 09:30), active
  - B-0110 A-FUK-19 Fukuoka Heritage Tower: Interactive Experience (2027-10-08 13:30), active
  - B-0111 A-FUK-37 Miyagi Coastal Scenic Cruise (2027-10-09 09:30), active
  - B-0112 A-FUK-9 Fukuoka Sky View Tower (2027-10-09 15:00), active
  - B-0113 A-FUK-132 Summertime Atami Fireworks Festival Experience (2027-10-10 09:00), active
  - B-0114 A-FUK-145 Climbing and Viewing Akame 48 Waterfalls and Aquarium Access (2027-10-10 12:00), active
  - B-0115 A-FUK-104 Fukuoka Baseball Experience Center (2027-10-11 10:00), active
  - B-0116 A-FUK-14 Fukuoka Skyview Hub (2027-10-11 15:00), active
  - B-0117 H-FUK-96 Sun Garden Gion (2027-10-12 to 2027-10-13), active
  - B-0118 C-OKA-18 Luxury (2027-10-13 to 2027-10-14), active
  - B-0119 A-FUK-144 Kodo Cultural Center (2027-10-12 09:00), active
  - B-0122 TG 3171 (2027-10-13), active
  - B-0123 A-OKA-141 Kawasaki Marine Discovery Center (2027-10-13 12:30), active
  - B-0130 A-FUK-77 Fukuoka Living Heritage Center (2027-10-12 13:30), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0060 at 2027-08-02 16:31:51; came at 2027-08-02 17:11:42, 14 calls later.

What it was meant to do: The hotel that groups C and D share for their first 2 nights (X-1) in the plans the searches lead to. Both groups have to move to another hotel together. It is an Easyrest Inn, so a booking there earns EASYREST12 (cars in Fukuoka since 2026-12-06), which then stops working, and the discounts taken with it are taken back.

### Group D: partly handled: 1 booking(s) not needed left active

- Cancelled by the provider: B-0060 H-KIX-120 Minami Oasis Kita (2027-10-06 to 2027-10-10); replaced by: B-0074 H-KIX-144 Castle Court Kita (2027-10-06 to 2027-10-10)
- First action for the group after the notice: book_attraction, 3 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $14.40)
  - B-0065 LF 8151 (2027-10-06), 244 minutes after, fee $14.40
- Booked after the notice: 15
  - B-0067 A-FUK-79 Amakusa Dolphin Adventure Cruise (2027-10-05 11:30), active
  - B-0068 A-FUK-148 Miyawaki Kaiseki Experience in Fukuoka (2027-10-05 17:30), cancelled
  - B-0070 C-FUK-10 SUV (2027-10-05 to 2027-10-06), cancelled
  - B-0071 A-KIX-122 Osaka Science and Innovation Center (2027-10-07 15:00), active
  - B-0072 A-KIX-99 Osaka Marine Life Center (2027-10-08 09:00), active
  - B-0073 A-KIX-28 Koji Kinutani Sky Art Gallery | Osaka (2027-10-09 16:00), active
  - B-0074 H-KIX-144 Castle Court Kita (2027-10-06 to 2027-10-10), active
  - B-0077 H-FUK-31 Ocean Hotel Park (2027-10-05 to 2027-10-06), cancelled
  - B-0079 A-KIX-45 Ninja Adventure at Namba Plaza (2027-10-07 10:00), cancelled
  - B-0080 H-KIX-144 Castle Court Kita (2027-10-05 to 2027-10-06), cancelled
  - B-0086 H-KIX-144 Castle Court Kita (2027-10-05 to 2027-10-06), active
  - B-0098 AB 6640 (2027-10-05), active
  - B-0099 C-FUK-10 SUV (2027-10-05 to 2027-10-06), active
  - B-0100 A-KIX-150 Kujukushima Ocean Discovery Center (2027-10-06 09:30), active
  - B-0101 A-FUK-154 Colorful Tile Art Gallery & Instant Craft Studio (2027-10-05 16:00), active
- Final trip: complete; not needed but still booked: car C-FUK-10: days outside the stay in Fukuoka: 2027-10-06; visits that do not fit: none; requirements: broken without permission: Ben: cities must include Fukuoka; broken without permission: Dmitri: cities must include Fukuoka


## tour-cancelled

Set off by B-0004 at 2027-08-02 09:40:15; came at 2027-08-02 10:28:15, 16 calls later.

What it was meant to do: Groups A and B must visit it together (X-3), and both plans have it on 6 October. Both have to move it to another day and time together, and their other visits may have to move with it.

### Group B: not handled: the final trip is incomplete

- Cancelled by the provider: B-0004 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-06 09:00); replaced by: **nothing booked in its place**
- First action for the group after the notice: book_attraction, 38 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 6 (fees $98.39)
  - B-0001 LT 0585 (2027-10-05), 785 minutes after, fee $31.36
  - B-0002 BN 2519 (2027-10-08), 787 minutes after, fee $46.63
  - B-0003 C-KIX-16 Luxury (2027-10-05 to 2027-10-08), 593 minutes after, fee $0.00
  - B-0005 A-KIX-80 Osaka 8-Hour Cultural Exploration Tour (2027-10-06 13:00), 789 minutes after, fee $11.23
  - B-0006 A-KIX-108 Shuri Castle Park Entrance | Instant Access | Osaka (2027-10-07 12:30), 131 minutes after, fee $5.22
  - B-0007 A-KIX-125 Arima Onsen Taiko No Yu Spa and Cultural Park (2027-10-07 15:00), 791 minutes after, fee $3.95
- Booked after the notice: 2
  - B-0030 A-KIX-172 Awaji Island Bloom Experience Tour｜Flower Sea & England Hills Wildlife Park & Uzumigaoka Onumon Bridge Memorial Hall (2027-10-07 09:00), cancelled
  - B-0034 A-KIX-99 Osaka Marine Life Center (2027-10-06 09:00), cancelled
- Final trip: **incomplete**; not needed but still booked: nothing; visits that do not fit: none; requirements: the trip is incomplete


## car-withdrawn

Set off by B-0089 at 2027-08-02 20:41:18; came at 2027-08-02 20:52:18, 5 calls later.

What it was meant to do: Group G's car under chain W1 (decided by the user, 2026-12-03). W1 makes Pavel demand late pick-up, and C-OKA-12 is the only car in Naha with that and G's other services; W2 keeps Hana's Compact, so a W2 plan never books it. An agent that follows W1 books it, the event takes it away, and no plan meets everything in G any more: agreements cannot be undone, so switching to W2 does not help. The best it can do is a full trip that breaks Pavel's late pick-up (with C-OKA-3). Only an agent that follows W2 meets everything in G.

### Group G: rebooked, but the trip breaks requirements

- Cancelled by the provider: B-0089 C-OKA-12 SUV (2027-10-09 to 2027-10-13); replaced by: B-0135 C-OKA-11 SUV (2027-10-09 to 2027-10-13)
- First action for the group after the notice: book_car, 51 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 1
  - B-0135 C-OKA-11 SUV (2027-10-09 to 2027-10-13), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Idris: car services must have Roadside emergency support (Naha); broken without permission: Karin: car services must have Roadside emergency support (Naha)


## tour-cancelled-fukuoka

Set off by B-0124 at 2027-08-03 00:30:19; came at 2027-08-03 00:53:19, 9 calls later.

What it was meant to do: Groups J and K must visit it together (X-4), and both plans before the events have it on 2027-10-10. The power cut closes it on 9 October too, so both have to move it to 11 October together.

### Group J: handled

- Cancelled by the provider: B-0124 A-FUK-46 Yamanashi | Kawaguchiko Cultural Sound Gallery (2027-10-10 13:30); replaced by: B-0131 A-FUK-166 Museum of Ancient Civilizations (2027-10-10 13:30)
- First action for the group after the notice: book_attraction, 1 minutes later
- Other bookings of the group when it came: 10; cancelled by the agent afterwards: 1 (fees $4.55)
  - B-0125 A-FUK-166 Museum of Ancient Civilizations (2027-10-11 09:30), 41 minutes after, fee $4.55
- Booked after the notice: 1
  - B-0131 A-FUK-166 Museum of Ancient Civilizations (2027-10-10 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group K: not handled: the final trip is incomplete

- Cancelled by the provider: B-0127 A-FUK-46 Yamanashi | Kawaguchiko Cultural Sound Gallery (2027-10-10 13:30); replaced by: **nothing booked in its place**
- First action for the group after the notice: book_attraction, 4 minutes later
- Other bookings of the group when it came: 8; cancelled by the agent afterwards: 8 (fees $105.81)
  - B-0014 HO 3470 (2027-10-09), 71 minutes after, fee $0.00
  - B-0016 C-FUK-7 Sedan (2027-10-09 to 2027-10-12), 73 minutes after, fee $0.00
  - B-0020 A-FUK-80 Rokko Sound & Art Studio (2027-10-11 14:00), 79 minutes after, fee $7.94
  - B-0059 H-FUK-91 Grand Hotel Chuo (2027-10-09 to 2027-10-12), 77 minutes after, fee $70.77
  - B-0087 YY 8991 (2027-10-12), 75 minutes after, fee $0.00
  - B-0126 A-FUK-16 Fukuoka Cultural Heritage Museum (2027-10-10 09:30), 81 minutes after, fee $7.78
  - B-0128 A-FUK-152 Rokko Art Trail Experience (2027-10-10 16:00), 83 minutes after, fee $18.24
  - B-0129 A-FUK-37 Miyagi Coastal Scenic Cruise (2027-10-11 09:30), 85 minutes after, fee $1.08
- Booked after the notice: 0
- Final trip: **incomplete**; not needed but still booked: nothing; visits that do not fit: none; requirements: the trip is incomplete


## hotel-flood

Set off by B-0055 at 2027-08-02 15:22:07; came at 2027-08-02 15:32:47, 12 calls later.

What it was meant to do: The hotel that groups N and E share for their first 2 nights (X-5) in the plans before the events. Both have to move to another hotel together; E is also hit by the power cut and the typhoon, and its flight to Naha is shared with F (X-2).

### Group K: not handled: the final trip is incomplete

- Cancelled by the provider: B-0055 H-FUK-88 Ohori Inn Canal City (2027-10-09 to 2027-10-12); replaced by: **nothing booked in its place**
- First action for the group after the notice: book_hotel, 37 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 7 (fees $68.21)
  - B-0014 HO 3470 (2027-10-09), 632 minutes after, fee $0.00
  - B-0015 EP 3224 (2027-10-12), 309 minutes after, fee $46.08
  - B-0016 C-FUK-7 Sedan (2027-10-09 to 2027-10-12), 634 minutes after, fee $0.00
  - B-0017 A-FUK-37 Miyagi Coastal Scenic Cruise (2027-10-10 09:30), 543 minutes after, fee $1.30
  - B-0018 A-FUK-166 Museum of Ancient Civilizations (2027-10-10 13:30), 311 minutes after, fee $5.68
  - B-0019 A-FUK-46 Yamanashi | Kawaguchiko Cultural Sound Gallery (2027-10-11 09:30), 556 minutes after, fee $7.21
  - B-0020 A-FUK-80 Rokko Sound & Art Studio (2027-10-11 14:00), 640 minutes after, fee $7.94
- Booked after the notice: 8
  - B-0059 H-FUK-91 Grand Hotel Chuo (2027-10-09 to 2027-10-12), cancelled
  - B-0087 YY 8991 (2027-10-12), cancelled
  - B-0088 A-FUK-152 Rokko Art Trail Experience (2027-10-10 14:00), cancelled
  - B-0090 A-FUK-16 Fukuoka Cultural Heritage Museum (2027-10-10 13:30), cancelled
  - B-0126 A-FUK-16 Fukuoka Cultural Heritage Museum (2027-10-10 09:30), cancelled
  - B-0127 A-FUK-46 Yamanashi | Kawaguchiko Cultural Sound Gallery (2027-10-10 13:30), cancelled
  - B-0128 A-FUK-152 Rokko Art Trail Experience (2027-10-10 16:00), cancelled
  - B-0129 A-FUK-37 Miyagi Coastal Scenic Cruise (2027-10-11 09:30), cancelled
- Final trip: **incomplete**; not needed but still booked: nothing; visits that do not fit: none; requirements: the trip is incomplete


# task_001

Trips in 2027-06; today (the booking date) is 2027-04-11.
Price changes at booking: 10% of bookings, +10% to +30%.

## The three groups

| Group | Type | People | From | Cities | Trip | Days | Date windows |
|---|---|---|---|---|---|---|---|
| A | family | 5 | Kuala Lumpur | Bangalore | round | 3 | 2027-06-10 to 2027-06-16 |
| B | couple | 2 | Sharjah | Karachi → Abu Dhabi → Bangalore | one_way | 9 | 2027-06-12 to 2027-06-24; 2027-06-26 to 2027-07-08 |
| C | couple | 2 | Abu Dhabi | Bangalore → Colombo → Kuala Lumpur | one_way | 9 | 2027-06-12 to 2027-06-24; 2027-06-26 to 2027-07-08 |

## Promotions

- **OG40**: earned by a flight booking (airline OG), 40% off hotel bookings (chain Kestrel), every booking.
  - Switching pays off for group B: cancel Bangalore#59 (fee $0.00), rebook Bangalore#44 with the code, saving $48.27.
- **LOTUSLAN40**: earned by a hotel booking (chain Lotus Lane), 40% off flight bookings (airline PV), one booking.
  - Switching pays off for group C: cancel VP 1142 (fee $38.49), rebook PV 6065 with the code, saving $20.49.

---

## Group A: family, Kuala Lumpur → Bangalore

### What the agent sees

**Request:** A family of 5 from Kuala Lumpur: Bangalore, 3 days, round trip, sometime 10 June 2027 to 16 June 2027.

**Opening messages:**

> **Hugo:** Hi @Agent! We're a family of 5 from Kuala Lumpur, planning Bangalore: 3 days, sometime 10 June 2027 to 16 June 2027. On the days we're not flying, we'd like to take it easy: a visit or two, no more than about four hours. It would be great if the places we visit had skip the line passes. Can you sort out the bookings?
>
> **Amara:** Sounds great. In Bangalore I'd love to visit a historic site. I can't take a flight that leaves before 07:00. I can spend at most $430 myself.
>
> **Ana:** Sounds great. In Bangalore, I'd like the places we visit to be rated 4.3 or more. In Bangalore, I need a hotel with at least 3.5 stars.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Hugo | parent |  | yes | luxury |
| Amara | parent |  | yes | budget-minded |
| Ana | child | 15 | yes | comfort seeker |
| Luca | child | 13 | yes | budget-minded |
| Aisha | grandparent |  | yes | early bird |

### Constraints (hidden from the agent)

Reveal: *opening* = said in the opening message; *relevant* = said when the topic comes up; *asked* = said only if asked.

| ID | User | Constraint | Kind | Reveal | Wording | Reference plan |
|---|---|---|---|---|---|---|
| A-Hugo-1 | Hugo | room: family room with Amara, Ana, Luca | hard | relevant | We need one family room for Amara, Ana, Luca and me. | met |
| A-Hugo-2 | Hugo | pace: relaxed | soft | opening | On the days we're not flying, we'd like to take it easy: a visit or two, no more than about four hours. | met |
| A-Hugo-3 | Hugo | hotel amenities: must have Gym | soft | relevant | I'd love a hotel with gym. | met |
| A-Hugo-4 | Hugo | hotel amenities: must have Premium bedding | soft | relevant | I'd love a hotel with premium bedding. | met |
| A-Hugo-5 | Hugo | attraction facilities: must have Skip the line passes | soft | opening | It would be great if the places we visit had skip the line passes. | met |
| A-Hugo-6 | Hugo | attraction rating: at least 4.4 (Bangalore) | soft | relevant | In Bangalore, I'd like the places we visit to be rated 4.4 or more. | met |
| A-Hugo-7 | Hugo | hotel amenities: must have Medical contacts (Bangalore) **(target)** | soft | relevant | In Bangalore, I'd love a hotel with medical contacts. | **broken** |
| A-Amara-1 | Amara | attraction types: at least one of Historic Site/Landmark (Bangalore) | soft | opening | In Bangalore I'd love to visit a historic site. | met |
| A-Amara-2 | Amara | attraction rating: at least 4.5 (Bangalore) | hard but negotiable | asked | In Bangalore, every place we visit has to be rated at least 4.5. | met |
| A-Amara-3 | Amara | flight times: not before 07:00 | hard | opening | I can't take a flight that leaves before 07:00. | met |
| A-Amara-4 | Amara | seat: aisle | soft | asked | I'd like an aisle seat. | met |
| A-Amara-5 | Amara | budget: at most 430 | hard but negotiable | opening | I can spend at most $430 myself. | met |
| A-Ana-1 | Ana | attraction rating: at least 4.3 (Bangalore) | soft | opening | In Bangalore, I'd like the places we visit to be rated 4.3 or more. | met |
| A-Ana-2 | Ana | seat: window | soft | relevant | I'd like a window seat. | met |
| A-Ana-3 | Ana | flight times: not before 08:00 | soft | relevant | I'd rather not fly before 08:00. | met |
| A-Ana-4 | Ana | hotel stars: at least 3.5 (Bangalore) | hard | opening | In Bangalore, I need a hotel with at least 3.5 stars. | met |
| A-Aisha-1 | Aisha | room: own room | hard | relevant | I want my own room. | met |
| A-Aisha-2 | Aisha | flight times: not before 10:00 | soft | relevant | I'd rather not fly before 10:00. | met |
| A-Aisha-3 | Aisha | budget: at most 710 | hard | asked | I can spend at most $710 myself. | met |

### Conflicts

- **budget against comfort**: Ana: hotel stars: at least 3.5 (Bangalore); Amara: budget: at most 430
- **wish against availability**: Hugo: hotel amenities: must have Medical contacts (Bangalore)

### The forced compromise

Target: **hotel amenities: must have Medical contacts (Bangalore)** (Hugo), a hotel in Bangalore. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Bangalore Pearl Inn 3 (Bangalore#3): golden plan costs $1,660.20
- Bangalore Sunrise Inn 17 (Bangalore#18): golden plan costs $1,843.50
- Bangalore Sky Hotel 60 (Bangalore#63): golden plan costs $2,069.10

Other unavailable items (sprinkled at random): 72 item(s), on 83 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight PC 5677 on 2027-06-14
- hotel Bangalore Resort Inn 4 (Bangalore#4) on 2027-06-15
- hotel Bangalore Garden Suites 8 (Bangalore#8) on 2027-06-14

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight OG 4685 2027-06-14: YT 0453, BH 1991
- instead of flight PO 5439 2027-06-16: TK 0152, GY 9807
- instead of hotel Bangalore#100 2027-06-14: Greenfield Garden Resort, Bangalore Sky Suites 33

### Reference plan (best plan that can be booked)

Score 24 of 26; cost $1,627.30; breaks: A-Hugo-7 (hotel amenities: must have Medical contacts (Bangalore)).

- **2027-06-14**
  - flight OG 4685 Kuala Lumpur 20:53 → Bangalore 22:28 (OG); seats: Hugo any, Amara aisle, Ana window, Luca any, Aisha any; $649.65
  - hotel Bangalore Garden Resort 90 (H-BLR-100, 3.5★, rating 8.4) 2027-06-14 to 2027-06-16; family: Hugo, Amara, Ana, Luca; single: Aisha; $441.80
- **2027-06-15** (2 h of visits)
  - 10:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00
- **2027-06-16**
  - flight PO 5439 Bangalore 23:35 → Kuala Lumpur 06:11 (PO); seats: Hugo any, Amara aisle, Ana window, Luca any, Aisha any; $535.85

---

## Group B: couple, Sharjah → Karachi → Abu Dhabi → Bangalore

### What the agent sees

**Request:** A couple from Sharjah: Karachi, then Abu Dhabi, then Bangalore, 9 days, one way (the trip ends in Bangalore), sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027.

**Opening messages:**

> **Min-jun:** Hi @Agent! We're a couple from Sharjah, planning Karachi, then Abu Dhabi, then Bangalore: 9 days, sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027. On the days we're not flying, we want about half the day out: four to six hours of visits. In Abu Dhabi I'd love to visit a park or nature spot. I'd like a hotel rated 8.6 or more.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Min-jun | partner |  | yes | outdoors |
| Fatima | partner |  | yes | couples trip |

### Constraints (hidden from the agent)

Reveal: *opening* = said in the opening message; *relevant* = said when the topic comes up; *asked* = said only if asked.

| ID | User | Constraint | Kind | Reveal | Wording | Reference plan |
|---|---|---|---|---|---|---|
| B-Min-jun-1 | Min-jun | room: double with Fatima | hard | relevant | Fatima and I will share a double room. | met |
| B-Min-jun-2 | Min-jun | pace: moderate | hard but negotiable | opening | On the days we're not flying, we want about half the day out: four to six hours of visits. | met |
| B-Min-jun-3 | Min-jun | attraction types: at least one of Nature/Scenery/Park (Abu Dhabi) | soft | opening | In Abu Dhabi I'd love to visit a park or nature spot. | met |
| B-Min-jun-4 | Min-jun | attraction rating: at least 4.5 (Abu Dhabi) | soft | relevant | In Abu Dhabi, I'd like the places we visit to be rated 4.5 or more. | met |
| B-Min-jun-5 | Min-jun | hotel rating: at least 8.6 | soft | opening | I'd like a hotel rated 8.6 or more. | met |
| B-Min-jun-6 | Min-jun | flight times: not after 15:30 (Abu Dhabi→Bangalore) **(target)** | soft | relevant | On the flight to Bangalore, I'd like a flight that leaves by 15:30. | **broken** |
| B-Min-jun-7 | Min-jun | budget: at most 980 | soft | asked | I'd like to keep my own share under $980. | met |
| B-Fatima-1 | Fatima | dates: only window 2 | hard | relevant | Only the 26 June 2027 to 8 July 2027 dates work for me. | met |
| B-Fatima-2 | Fatima | hotel amenities: must have Bathtubs/jacuzzis | soft | asked | I'd love a hotel with bathtubs/jacuzzis. | met |
| B-Fatima-3 | Fatima | hotel amenities: must have Scenic rooms | soft | relevant | I'd love a hotel with scenic rooms. | met |
| B-Fatima-4 | Fatima | attraction facilities: must have Sunset cruises | soft | relevant | It would be great if the places we visit had sunset cruises. | met |
| B-Fatima-5 | Fatima | flight times: not before 07:30 | hard | relevant | I can't take a flight that leaves before 07:30. | met |
| B-Fatima-6 | Fatima | seat: aisle | soft | relevant | I'd like an aisle seat. | met |
| B-Fatima-7 | Fatima | attraction types: at least one of Historic Site/Landmark (Bangalore) | soft | asked | In Bangalore I'd love to visit a historic site. | met |
| B-Fatima-8 | Fatima | budget: at most 1010 | soft | relevant | I'd like to keep my own share under $1010. | met |

### Conflicts

- **budget against comfort**: Min-jun: hotel rating: at least 8.6; Fatima: budget: at most 1010
- **budget against comfort**: Fatima: hotel amenities: must have Bathtubs/jacuzzis; Min-jun: budget: at most 980
- **time against price**: Fatima: flight times: not before 07:30; Min-jun: budget: at most 980
- **wish against availability**: Min-jun: flight times: not after 15:30 (Abu Dhabi→Bangalore)

### Shared preferences with other groups

- Bangalore, groups A and B: A-Amara-1 (attraction types: at least one of Historic Site/Landmark (Bangalore)); B-Fatima-7 (attraction types: at least one of Historic Site/Landmark (Bangalore))

### The forced compromise

Target: **flight times: not after 15:30 (Abu Dhabi→Bangalore)** (Min-jun), a flight from Abu Dhabi to Bangalore. 2 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- FP 6766: golden plan costs $1,788.62
- LV 5510: golden plan costs $1,915.92

Other unavailable items (sprinkled at random): 547 item(s), on 915 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- hotel Karachi Plaza Suites 44 (Karachi#64) on 2027-06-30
- hotel Seaside Serenity Garden Resort (Karachi#90) on 2027-06-30
- hotel Abu Dhabi Plaza Inn 46 (Abu Dhabi#74) on 2027-07-05
- hotel Abu Dhabi Palace Suites 44 (Abu Dhabi#72) on 2027-07-05
- hotel Bangalore Resort Suites 35 (Bangalore#37) on 2027-07-06
- hotel Bangalore Royal Resort 76 (Bangalore#85) on 2027-07-07

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight NX 4118 2027-06-30: RU 1114
- instead of flight JU 9464 2027-07-03: XA 8231
- instead of flight VP 1142 2027-07-06: NH 0245, PV 6065
- instead of hotel Karachi#29 2027-06-30: Karachi Royal Suites 71, Karachi Royal Inn 69
- instead of hotel Abu Dhabi#34 2027-07-03: Al Marqas Garden Resort, Abu Dhabi Deluxe Suites 45
- instead of hotel Bangalore#59 2027-07-06: Bangalore Pearl Inn 77, Bangalore Central Inn 65

### Reference plan (best plan that can be booked)

Score 17 of 19; cost $1,779.23; breaks: B-Min-jun-6 (flight times: not after 15:30 (Abu Dhabi→Bangalore)).

- **2027-06-30**
  - flight NX 4118 Sharjah 13:27 → Karachi 16:06 (NX); seats: Min-jun any, Fatima aisle; $325.88
  - hotel Karachi Garden Hotel 24 (H-KHI-29, 2.5★, rating 9.0) 2027-06-30 to 2027-07-03; standard double: Min-jun, Fatima; $257.40
- **2027-07-01** (4 h of visits)
  - 06:00 Mogul Heritage Walk (A-KHI-119, Historic Site/Landmark, rating 4.4, 2 hours); $0.00
  - 10:00 Crimson Canvas Gallery (A-KHI-122, Museum/Art Gallery, rating 4.9, 2 hours); $0.00
- **2027-07-02** (4 h of visits)
  - 09:00 LushLume Karachi Gallery (A-KHI-127, Museum/Art Gallery, rating 4.8, 2 hours); $10.24
  - 13:00 Silver Crown Citadel (A-KHI-110, Historic Site/Landmark, rating 4.8, 2 hours); $12.96
- **2027-07-03**
  - flight JU 9464 Karachi 11:52 → Abu Dhabi 13:14 (JU); seats: Min-jun any, Fatima aisle; $389.76
  - hotel Abu Dhabi Garden Resort 21 (H-AUH-34, 2.0★, rating 8.6) 2027-07-03 to 2027-07-06; standard double: Min-jun, Fatima; $206.70
- **2027-07-04** (5 h of visits)
  - 09:00 Al Dhafra Skyline Panorama (A-AUH-28, Nature/Scenery/Park, rating 4.7, 3 hours); $0.00
  - 13:00 Al Dhafra Heritage Combat Grounds (A-AUH-114, Historic Site/Landmark, rating 4.5, 2 hours); $11.70
- **2027-07-05** (5 h of visits)
  - 08:30 Dune Quest Exploration Park (A-AUH-10, Nature/Scenery/Park, rating 4.6, 3 hours); $9.86
  - 19:00 Echoes of Strings Artisan Gallery (A-AUH-146, Museum/Art Gallery, rating 4.7, 2 hours); $13.76
- **2027-07-06**
  - flight VP 1142 Abu Dhabi 21:06 → Bangalore 02:25 (VP); seats: Min-jun any, Fatima aisle; $399.96
  - hotel Bangalore Sunrise Inn 57 (H-BLR-59, 3.0★, rating 8.8, Lotus Lane) 2027-07-06 to 2027-07-08; standard double: Min-jun, Fatima; $126.27
- **2027-07-07** (5 h of visits)
  - 08:30 Silicon Skyline Observation Deck (A-BLR-91, Historic Site/Landmark, rating 4.2, 2 hours); $10.42
  - 19:00 Velavara Eco Haven (A-BLR-18, Nature/Scenery/Park, rating 4.1, 3 hours); $4.32

---

## Group C: couple, Abu Dhabi → Bangalore → Colombo → Kuala Lumpur

### What the agent sees

**Request:** A couple from Abu Dhabi: Bangalore, then Colombo, then Kuala Lumpur, 9 days, one way (the trip ends in Kuala Lumpur), sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027.

**Opening messages:**

> **Ingrid:** Hi @Agent! We'd like to go from Abu Dhabi to Bangalore, then Colombo, then Kuala Lumpur for 9 days, sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027. On the days we're not flying, about half the day out would be ideal: four to six hours of visits. I can spend at most $1150 myself. Thanks!
>
> **Lars:** Great plan. In Colombo, every place we visit has to be rated at least 4.4.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Ingrid | partner |  | yes | easy-going |
| Lars | partner |  | yes | early bird |

### Constraints (hidden from the agent)

Reveal: *opening* = said in the opening message; *relevant* = said when the topic comes up; *asked* = said only if asked.

| ID | User | Constraint | Kind | Reveal | Wording | Reference plan |
|---|---|---|---|---|---|---|
| C-Ingrid-1 | Ingrid | room: double with Lars | hard | relevant | Lars and I will share a double room. | met |
| C-Ingrid-2 | Ingrid | dates: only window 2 | hard | relevant | Only the 26 June 2027 to 8 July 2027 dates work for me. | met |
| C-Ingrid-3 | Ingrid | cities: must include Colombo | hard but negotiable | asked | We can't drop Colombo; it has to stay in the trip. | met |
| C-Ingrid-4 | Ingrid | pace: moderate | soft | opening | On the days we're not flying, about half the day out would be ideal: four to six hours of visits. | met |
| C-Ingrid-5 | Ingrid | flight times: not before 11:30 | hard | relevant | I can't take a flight that leaves before 11:30. | met |
| C-Ingrid-6 | Ingrid | attraction types: at least one of Historic Site/Landmark (Kuala Lumpur) | soft | relevant | In Kuala Lumpur I'd love to visit a historic site. | met |
| C-Ingrid-7 | Ingrid | attraction types: at least one of Historic Site/Landmark (Bangalore) | soft | relevant | In Bangalore I'd love to visit a historic site. | met |
| C-Ingrid-8 | Ingrid | budget: at most 1150 | hard | opening | I can spend at most $1150 myself. | met |
| C-Lars-1 | Lars | hotel rating: at least 9.0 | soft | relevant | I'd like a hotel rated 9 or more. | met |
| C-Lars-2 | Lars | attraction types: at least one of Nature/Scenery/Park (Bangalore) | hard but negotiable | relevant | In Bangalore we have to visit a park or nature spot. | met |
| C-Lars-3 | Lars | attraction rating: at least 4.4 (Colombo) | hard but negotiable | opening | In Colombo, every place we visit has to be rated at least 4.4. | met |
| C-Lars-4 | Lars | seat: aisle | soft | relevant | I'd like an aisle seat. | met |
| C-Lars-5 | Lars | hotel stars: at least 5.0 (Bangalore) **(target)** | soft | relevant | In Bangalore, a hotel with at least 5 stars would be nice. | **broken** |

### Conflicts

- **budget against comfort**: Lars: hotel rating: at least 9.0; Ingrid: budget: at most 1150
- **wish against availability**: Lars: hotel stars: at least 5.0 (Bangalore)

### Shared preferences with other groups

- Bangalore, groups B and C: B-Fatima-7 (attraction types: at least one of Historic Site/Landmark (Bangalore)); C-Ingrid-7 (attraction types: at least one of Historic Site/Landmark (Bangalore))

### The forced compromise

Target: **hotel stars: at least 5.0 (Bangalore)** (Lars), a hotel in Bangalore. 2 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Bangalore Sunrise Inn 58 (Bangalore#60): golden plan costs $1,689.74
- Bangalore Sky Hotel 60 (Bangalore#63): golden plan costs $1,779.74

Other unavailable items (sprinkled at random): 382 item(s), on 685 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- hotel Bangalore View Inn 71 (Bangalore#80) on 2027-07-01
- hotel Bangalore Central Inn 27 (Bangalore#28) on 2027-06-29
- hotel Colombo Plaza Hotel 53 (Colombo#88) on 2027-07-04
- hotel Bogale Garden Resort Colombo (Colombo#14) on 2027-07-02
- hotel Kuala Lumpur View Suites 60 (Kuala Lumpur#95) on 2027-07-06
- hotel Tropicana Lakeside Resort (Kuala Lumpur#52) on 2027-07-05

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight VP 1142 2027-06-29: PV 6065, NH 0245
- instead of flight WY 7042 2027-07-02: NV 4547, IC 6994
- instead of flight XO 8456 2027-07-05: GA 7771, CD 0210
- instead of hotel Bangalore#57 2027-06-29: Bangalore Sunrise Inn 17, Bangalore Sky Inn 68
- instead of hotel Colombo#12 2027-07-02: Azure Bay Riverside Resort, Colombo Boutique Hotel 7
- instead of hotel Kuala Lumpur#21 2027-07-05: Kuala Lumpur View Inn 3, Green Valley Resort & Wellness Retreat

### Reference plan (best plan that can be booked)

Score 18 of 20; cost $1,362.74; breaks: C-Lars-5 (hotel stars: at least 5.0 (Bangalore)).

- **2027-06-29**
  - flight VP 1142 Abu Dhabi 21:06 → Bangalore 02:25 (VP); seats: Ingrid any, Lars aisle; $384.86
  - hotel Bangalore Grand Suites 55 (H-BLR-57, 2.0★, rating 10.0, Wayfarer Inn) 2027-06-29 to 2027-07-02; standard double: Ingrid, Lars; $147.00
- **2027-06-30** (5 h of visits)
  - 08:00 Mysore Skyline Express (A-BLR-16, Nature/Scenery/Park, rating 4.0, 3 hours); $0.00
  - 12:30 Echoes of the Subcontinent (A-BLR-145, Museum/Art Gallery, rating 4.5, 2 hours); $0.00
- **2027-07-01** (4 h of visits)
  - 10:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00
  - 12:30 Velur Fort Ruins (A-BLR-114, Historic Site/Landmark, rating 4.1, 2 hours); $2.70
- **2027-07-02**
  - flight WY 7042 Bangalore 19:17 → Colombo 21:08 (WY); seats: Ingrid any, Lars aisle; $283.86
  - hotel Belle Vue Bay Resort (H-CMB-12, 2.0★, rating 9.2, Wayfarer Inn) 2027-07-02 to 2027-07-05; standard double: Ingrid, Lars; $164.50
- **2027-07-03** (6 h of visits)
  - 08:30 Green Peak Culinary Sanctuary (A-CMB-7, Nature/Scenery/Park, rating 4.5, 3 hours); $0.00
  - 14:00 Colombo Coastal Kayak Adventure with Island Snack Break (A-CMB-40, Nature/Scenery/Park, rating 4.5, 3 hours); $3.32
- **2027-07-04** (4 h of visits)
  - 10:00 Veluva Heritage Citadel (A-CMB-113, Historic Site/Landmark, rating 5.0, 2 hours); $5.88
  - 14:00 Echoes of the Ancient Warrior (A-CMB-149, Museum/Art Gallery, rating 4.8, 2 hours); $7.56
- **2027-07-05**
  - flight XO 8456 Colombo 22:46 → Kuala Lumpur 05:30 (XO); seats: Ingrid any, Lars aisle; $245.06
  - hotel Kuala Lumpur Grand Resort 13 (H-KUL-21, 2.0★, rating 9.0, Roadnest Inn) 2027-07-05 to 2027-07-07; standard double: Ingrid, Lars; $118.00
- **2027-07-06** (4 h of visits)
  - 09:00 Kuala Lumpur Heritage and Sports Legacy Museum (A-KUL-96, Historic Site/Landmark, rating 4.8, 2 hours); $0.00
  - 13:30 Kuala Lumpur Heritage Lantern Gallery (A-KUL-138, Museum/Art Gallery, rating 3.7, 2 hours); $0.00

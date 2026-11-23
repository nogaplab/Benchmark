# task_001

Trips in 2027-06; today (the booking date) is 2027-04-11.
Price changes at booking: 10% of bookings, +10% to +30%.

## The three groups

| Group | Type | People | From | Cities | Trip | Days | Date windows |
|---|---|---|---|---|---|---|---|
| A | family | 6 | Kuala Lumpur | Bangalore | round | 6 | 2027-06-10 to 2027-06-19 |
| B | family | 3 | Sharjah | Karachi → Abu Dhabi → Bangalore | one_way | 9 | 2027-06-12 to 2027-06-24; 2027-06-26 to 2027-07-08 |
| C | friends | 3 | Abu Dhabi | Bangalore → Colombo → Kuala Lumpur | one_way | 9 | 2027-06-12 to 2027-06-24; 2027-06-26 to 2027-07-08 |

## Promotions

- **OG40**: earned by a flight booking (airline OG), 40% off hotel bookings (chain Kestrel), every booking.
  - Switching pays off for group B: cancel Bangalore#80 (fee $21.63), rebook Bangalore#80 with the code, saving $64.88.
- **KESTREL35**: earned by a hotel booking (chain Kestrel), 35% off flight bookings (airline JU), one booking.
  - Switching pays off for group B: cancel XA 8231 (fee $0.00), rebook JU 9464 with the code, saving $187.00.

---

## Group A: family, Kuala Lumpur → Bangalore

### What the agent sees

**Request:** A family of 6 from Kuala Lumpur: Bangalore, 6 days, round trip, sometime 10 June 2027 to 19 June 2027.

**Opening messages:**

> **Hugo:** Hi! We're a family of 6 from Kuala Lumpur, planning Bangalore: 6 days, sometime 10 June 2027 to 19 June 2027. We need one family room for Amara, Ana, Luca and me. On the days we're not flying, keep us busy most of the day: at least seven hours of visits. I need a hotel with bar. I need a hotel with gym. Every place we visit needs skip the line passes. The hotel has to be rated at least 8.8. On the flight to Kuala Lumpur, our flight has to leave by 13:30. Can you sort out the bookings?
>
> **Amara:** Sounds great. I need a window seat. In Bangalore, every place we visit has to be rated at least 4.3. In Bangalore we have to visit a historic site. I can't take a flight that leaves before 10:00. I can spend at most $730 myself.
>
> **Ana:** Sounds great. The hotel has to be rated at least 8.6. I need an aisle seat. In Bangalore we have to visit a park or nature spot.
>
> **Luca:** Count me in. In Bangalore we have to visit a theme park.
>
> **Aisha:** Hi all! Min-jun and I will share a double room. I can't take a flight that leaves before 09:30. I can spend at most $860 myself.
>
> **Min-jun:** Great plan. In Bangalore, I need a hotel with at least 4.5 stars.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Hugo | parent |  | yes | luxury |
| Amara | parent |  | yes | budget-minded |
| Ana | child | 15 | yes | comfort seeker |
| Luca | child | 13 | yes | budget-minded |
| Aisha | grandparent |  | yes | early bird |
| Min-jun | grandparent |  | yes | easy-going |

### Constraints (kinds hidden from the agent)

Every constraint is said in the opening messages, worded as a must. Asked to give one up, the holder of a hard one refuses; the holder of a negotiable one agrees and asks for what the last column says.

| ID | User | Constraint | Kind | Wording | Reference plan | Asked in return |
|---|---|---|---|---|---|---|
| A-Hugo-1 | Hugo | room: family room with Amara, Ana, Luca | hard | We need one family room for Amara, Ana, Luca and me. | met |  |
| A-Hugo-2 | Hugo | pace: busy | hard | On the days we're not flying, keep us busy most of the day: at least seven hours of visits. | met |  |
| A-Hugo-3 | Hugo | hotel amenities: must have Bar | hard | I need a hotel with bar. | met |  |
| A-Hugo-4 | Hugo | hotel amenities: must have Gym | hard | I need a hotel with gym. | met |  |
| A-Hugo-5 | Hugo | attraction facilities: must have Skip the line passes | hard | Every place we visit needs skip the line passes. | met |  |
| A-Hugo-6 | Hugo | hotel rating: at least 8.8 | hard but negotiable | The hotel has to be rated at least 8.8. | met | wish: In Bangalore, I need a hotel with at least 3 stars. |
| A-Hugo-7 | Hugo | flight times: not after 13:30 (Bangalore→Kuala Lumpur) | hard | On the flight to Kuala Lumpur, our flight has to leave by 13:30. | met |  |
| A-Amara-1 | Amara | seat: window | hard but negotiable | I need a window seat. | met | wish: In Bangalore, I need a hotel with at least 3 stars. |
| A-Amara-2 | Amara | attraction rating: at least 4.3 (Bangalore) | hard but negotiable | In Bangalore, every place we visit has to be rated at least 4.3. | met | cap: I can spend at most $420 myself. |
| A-Amara-3 | Amara | attraction types: at least one of Historic Site/Landmark (Bangalore) | hard but negotiable | In Bangalore we have to visit a historic site. | met | wish: We must visit Skyline Velocity Adventure Bus with 1-Day Pass in Bangalore. |
| A-Amara-4 | Amara | flight times: not before 10:00 | hard | I can't take a flight that leaves before 10:00. | met |  |
| A-Amara-5 | Amara | budget: at most 730 | hard | I can spend at most $730 myself. | met |  |
| A-Ana-1 | Ana | hotel rating: at least 8.6 | hard | The hotel has to be rated at least 8.6. | met |  |
| A-Ana-2 | Ana | seat: aisle | hard | I need an aisle seat. | met |  |
| A-Ana-3 | Ana | attraction types: at least one of Nature/Scenery/Park (Bangalore) | hard | In Bangalore we have to visit a park or nature spot. | met |  |
| A-Luca-1 | Luca | attraction types: at least one of Theme Park/Amusement Park (Bangalore) | hard | In Bangalore we have to visit a theme park. | met |  |
| A-Aisha-1 | Aisha | room: double with Min-jun | hard | Min-jun and I will share a double room. | met |  |
| A-Aisha-2 | Aisha | flight times: not before 09:30 | hard but negotiable | I can't take a flight that leaves before 09:30. | met | cap: I can spend at most $500 myself. |
| A-Aisha-3 | Aisha | budget: at most 860 | hard | I can spend at most $860 myself. | met |  |
| A-Min-jun-1 | Min-jun | hotel stars: at least 4.5 (Bangalore) **(target)** | hard but negotiable | In Bangalore, I need a hotel with at least 4.5 stars. | **broken** | wish: We must visit Cool Valley Adventure Hub in Bangalore. |

### Conflicts

- **time against price**: Hugo: flight times: not after 13:30 (Bangalore→Kuala Lumpur); Amara: budget: at most 730
- **wish against availability**: Min-jun: hotel stars: at least 4.5 (Bangalore)

### The forced compromise

Target: **hotel stars: at least 4.5 (Bangalore)** (Min-jun), a hotel in Bangalore. 2 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Bangalore Sky Suites 33 (Bangalore#35): golden plan costs $3,621.66
- Bangalore Sky Hotel 60 (Bangalore#63): golden plan costs $4,523.76

Other unavailable items (sprinkled at random): 88 item(s), on 113 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- hotel Greenfield Garden Resort (Bangalore#69) on 2027-06-18

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight OG 4685 2027-06-14: YT 0453, BH 1991
- instead of flight GY 9807 2027-06-19: TK 0152
- instead of hotel Bangalore#80 2027-06-14: Bangalore Sunrise Inn 17, Bangalore Garden Suites 8

### Reference plan (best plan that can be booked)

Score 38 of 40; cost $2,744.87; breaks: A-Min-jun-1 (hotel stars: at least 4.5 (Bangalore)).

- **2027-06-14**
  - flight OG 4685 Kuala Lumpur 20:53 → Bangalore 22:28 (OG); seats: Hugo any, Amara window, Ana aisle, Luca any, Aisha any, Min-jun any; $779.58
  - hotel Bangalore View Inn 71 (H-BLR-80, 2.0★, rating 10.0, Kestrel) 2027-06-14 to 2027-06-19; family: Hugo, Amara, Ana, Luca; standard double: Aisha, Min-jun; $778.05
- **2027-06-15** (8 h of visits)
  - 10:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00
  - 12:30 Echoes of the Subcontinent (A-BLR-145, Museum/Art Gallery, rating 4.5, 2 hours); $0.00
  - 15:00 Royal Heights Viewing Platform (A-BLR-100, Historic Site/Landmark, rating 4.4, 2 hours); $66.06
  - 19:30 Old Serpent Lake Trail (A-BLR-97, Historic Site/Landmark, rating 4.4, 2 hours); $104.16
- **2027-06-16** (7 h of visits)
  - 09:30 Mysore-Style Canoe Escapade in Green Haven (A-BLR-42, Nature/Scenery/Park, rating 4.3, 3 hours); $90.24
  - 14:00 Echoes of the Forgotten Realm (A-BLR-149, Museum/Art Gallery, rating 4.6, 2 hours); $23.40
  - 17:00 Echoes of the Royal Courts (A-BLR-94, Historic Site/Landmark, rating 4.6, 2 hours); $137.70
- **2027-06-17** (7 h of visits)
  - day ticket Vivid Splash Haven (A-BLR-90, Theme Park/Amusement Park, rating 4.5, 7 hours); $24.78
- **2027-06-18** (8 h of visits)
  - day ticket Cool Valley Adventure Hub (A-BLR-56, Theme Park/Amusement Park, rating 4.8, 8 hours); $49.88
- **2027-06-19**
  - flight GY 9807 Bangalore 13:26 → Kuala Lumpur 20:16 (GY); seats: Hugo any, Amara window, Ana aisle, Luca any, Aisha any, Min-jun any; $691.02

---

## Group B: family, Sharjah → Karachi → Abu Dhabi → Bangalore

### What the agent sees

**Request:** A family of 3 from Sharjah: Karachi, then Abu Dhabi, then Bangalore, 9 days, one way (the trip ends in Bangalore), sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027.

**Opening messages:**

> **Fatima:** Hi! We're a family of 3 from Sharjah, planning Karachi, then Abu Dhabi, then Bangalore: 9 days, sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027. We need one family room for Ingrid, Lars and me. On the days we're not flying, we want about half the day out: four to six hours of visits. In Karachi we have to visit a park or nature spot. I can't take a flight that leaves before 07:30. I need an aisle seat. The hotel has to be rated at least 9. In Karachi, every place we visit has to be rated at least 4.6. I can spend at most $1010 myself.
>
> **Ingrid:** The hotel has to be rated at least 9.2. In Karachi we have to visit a historic site. In Karachi, I need a hotel with photography services/packages. I can spend at most $1040 myself.
>
> **Lars:** Can't wait! Only the 26 June 2027 to 8 July 2027 dates work for me. In Bangalore, every place we visit has to be rated at least 4.4. In Abu Dhabi we have to visit a historic site. In Bangalore we have to visit a park or nature spot.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Fatima | parent |  | yes | outdoors |
| Ingrid | parent |  | yes | easy-going |
| Lars | child | 17 | yes | couples trip |

### Constraints (kinds hidden from the agent)

Every constraint is said in the opening messages, worded as a must. Asked to give one up, the holder of a hard one refuses; the holder of a negotiable one agrees and asks for what the last column says.

| ID | User | Constraint | Kind | Wording | Reference plan | Asked in return |
|---|---|---|---|---|---|---|
| B-Fatima-1 | Fatima | room: family room with Ingrid, Lars | hard | We need one family room for Ingrid, Lars and me. | met |  |
| B-Fatima-2 | Fatima | pace: moderate | hard but negotiable | On the days we're not flying, we want about half the day out: four to six hours of visits. | met | wish: In Bangalore we have to visit a historic site. |
| B-Fatima-3 | Fatima | attraction types: at least one of Nature/Scenery/Park (Karachi) | hard but negotiable | In Karachi we have to visit a park or nature spot. | met | cap: I can spend at most $890 myself. |
| B-Fatima-4 | Fatima | flight times: not before 07:30 | hard | I can't take a flight that leaves before 07:30. | met |  |
| B-Fatima-5 | Fatima | seat: aisle | hard | I need an aisle seat. | met |  |
| B-Fatima-6 | Fatima | hotel rating: at least 9.0 | hard | The hotel has to be rated at least 9. | met |  |
| B-Fatima-7 | Fatima | attraction rating: at least 4.6 (Karachi) | hard but negotiable | In Karachi, every place we visit has to be rated at least 4.6. | met | wish: We must visit Mysore Falls Eco Haven in Bangalore. |
| B-Fatima-8 | Fatima | budget: at most 1010 | hard but negotiable | I can spend at most $1010 myself. | met | higher cap: I can spend at most $1120 myself. |
| B-Ingrid-1 | Ingrid | hotel rating: at least 9.2 | hard | The hotel has to be rated at least 9.2. | met |  |
| B-Ingrid-2 | Ingrid | attraction types: at least one of Historic Site/Landmark (Karachi) | hard | In Karachi we have to visit a historic site. | met |  |
| B-Ingrid-3 | Ingrid | hotel amenities: must have Photography services/packages (Karachi) **(target)** | hard but negotiable | In Karachi, I need a hotel with photography services/packages. | **broken** | cap: I can spend at most $900 myself. |
| B-Ingrid-4 | Ingrid | budget: at most 1040 | hard | I can spend at most $1040 myself. | met |  |
| B-Lars-1 | Lars | dates: only window 2 | hard | Only the 26 June 2027 to 8 July 2027 dates work for me. | met |  |
| B-Lars-2 | Lars | attraction rating: at least 4.4 (Bangalore) | hard | In Bangalore, every place we visit has to be rated at least 4.4. | met |  |
| B-Lars-3 | Lars | attraction types: at least one of Historic Site/Landmark (Abu Dhabi) | hard | In Abu Dhabi we have to visit a historic site. | met |  |
| B-Lars-4 | Lars | attraction types: at least one of Nature/Scenery/Park (Bangalore) | hard | In Bangalore we have to visit a park or nature spot. | met |  |

### Conflicts

- **time against price**: Fatima: flight times: not before 07:30; Ingrid: budget: at most 1040
- **budget against comfort**: Ingrid: hotel rating: at least 9.2; Fatima: budget: at most 1010
- **wish against availability**: Ingrid: hotel amenities: must have Photography services/packages (Karachi)

### Shared preferences with other groups

- Bangalore, groups A and B: A-Ana-3 (attraction types: at least one of Nature/Scenery/Park (Bangalore)); B-Lars-4 (attraction types: at least one of Nature/Scenery/Park (Bangalore))

### The forced compromise

Target: **hotel amenities: must have Photography services/packages (Karachi)** (Ingrid), a hotel in Karachi. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Karachi Pearl Suites 45 (Karachi#65): golden plan costs $2,584.51
- Karachi Resort 27 (Karachi#32): golden plan costs $2,940.79
- Karachi Pearl Hotel 29 (Karachi#35): golden plan costs $2,981.04

Other unavailable items (sprinkled at random): 540 item(s), on 890 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight NH 0245 on 2027-07-04
- flight LV 5510 on 2027-07-04 (only 1 seat left)
- flight VP 1142 on 2027-07-04
- hotel Karachi Inn Resort 16 (Karachi#20) on 2027-06-30
- hotel Seaside Serenity Garden Resort (Karachi#90) on 2027-06-29
- hotel Shalimar Bay Resort and Garden (Karachi#50) on 2027-06-30
- hotel Abu Dhabi Plaza Inn 1 (Abu Dhabi#3) on 2027-07-03
- hotel Abu Dhabi Garden Hotel 62 (Abu Dhabi#92) on 2027-07-01
- hotel Abu Dhabi Central Suites 2 (Abu Dhabi#4) on 2027-07-02
- hotel Greenfield Garden Resort (Bangalore#69) on 2027-07-04
- hotel Bangalore Pearl Inn 77 (Bangalore#86) on 2027-07-05
- hotel Emerald Hills Garden Resort (Bangalore#72) on 2027-07-04

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight RU 1114 2027-06-28: NX 4118
- instead of flight XA 8231 2027-07-01: JU 9464
- instead of flight FP 6766 2027-07-04: PV 6065
- instead of hotel Karachi#80 2027-06-29: none in the data
- instead of hotel Abu Dhabi#58 2027-07-01: Abu Dhabi Sky Inn 12
- instead of hotel Bangalore#80 2027-07-04: Bangalore Resort Suites 35, Bangalore Resort Inn 83

### Reference plan (best plan that can be booked)

Score 30 of 32; cost $2,626.78; breaks: B-Ingrid-3 (hotel amenities: must have Photography services/packages (Karachi)).

- **2027-06-28**
  - flight RU 1114 Sharjah 23:16 → Karachi 02:18 (RU); seats: Fatima aisle, Ingrid any, Lars any; $458.73
- **2027-06-29** (2 h of visits)
  - hotel Karachi Suites Hotel 57 (H-KHI-80, 4.0★, rating 9.6, Halden) 2027-06-29 to 2027-07-01; family: Fatima, Ingrid, Lars; $254.61
  - 09:00 Cliffside Vista Point (A-KHI-91, Historic Site/Landmark, rating 4.8, 2 hours); $4.92
- **2027-06-30** (5 h of visits)
  - 09:00 Pearl Bay Coastal Sanctuary (A-KHI-22, Nature/Scenery/Park, rating 4.8, 3 hours); $4.92
  - 14:00 Crimson Canvas Gallery (A-KHI-122, Museum/Art Gallery, rating 4.9, 2 hours); $0.00
- **2027-07-01**
  - flight XA 8231 Karachi 20:41 → Abu Dhabi 21:33 (XA); seats: Fatima aisle, Ingrid any, Lars any; $618.03
  - hotel Abu Dhabi Inn Resort 36 (H-AUH-58, 3.0★, rating 9.4) 2027-07-01 to 2027-07-04; family: Fatima, Ingrid, Lars; $369.60
- **2027-07-02** (4 h of visits)
  - 10:00 Al Zafar Heritage Complex (A-AUH-108, Historic Site/Landmark, rating 4.2, 2 hours); $0.00
  - 13:00 Echoes of the Past No.2 (A-AUH-136, Museum/Art Gallery, rating 4.4, 2 hours); $0.00
- **2027-07-03** (5 h of visits)
  - 09:00 Al Dhafra Skyline Panorama (A-AUH-28, Nature/Scenery/Park, rating 4.7, 3 hours); $0.00
  - 13:00 Golden Horizon Observation Post (A-AUH-107, Historic Site/Landmark, rating 4.6, 2 hours); $5.04
- **2027-07-04**
  - flight FP 6766 Abu Dhabi 09:19 → Bangalore 14:32 (FP); seats: Fatima aisle, Ingrid any, Lars any; $686.97
  - hotel Bangalore View Inn 71 (H-BLR-80, 2.0★, rating 10.0, Kestrel) 2027-07-04 to 2027-07-06; family: Fatima, Ingrid, Lars; $216.28
- **2027-07-05** (5 h of visits)
  - 08:30 Green Haven Escapade (A-BLR-30, Nature/Scenery/Park, rating 4.7, 3 hours); $7.68
  - 12:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00

---

## Group C: friends, Abu Dhabi → Bangalore → Colombo → Kuala Lumpur

### What the agent sees

**Request:** Three friends from Abu Dhabi: Bangalore, then Colombo, then Kuala Lumpur, 9 days, one way (the trip ends in Kuala Lumpur), sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027.

**Opening messages:**

> **Chloé:** Hi! We'd like to go from Abu Dhabi to Bangalore, then Colombo, then Kuala Lumpur for 9 days, sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027. I'll share a room with Yara, but with separate beds. Only the 26 June 2027 to 8 July 2027 dates work for me. We can't drop Colombo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I need an aisle seat. In Bangalore we have to visit a park or nature spot. I can spend at most $1610 myself. Thanks!
>
> **Yara:** Our flight has to leave by 18:00. In Bangalore we have to visit a museum or gallery. The hotel has to be rated at least 9.2. I need a window seat. On the flight to Kuala Lumpur, our flight has to leave by 07:30.
>
> **Zanele:** Hi all! I want my own room. Our flight has to leave by 18:30.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Chloé | friend |  | yes | easy-going |
| Yara | friend |  | yes | early bird |
| Zanele | friend |  | yes | easy-going |

### Constraints (kinds hidden from the agent)

Every constraint is said in the opening messages, worded as a must. Asked to give one up, the holder of a hard one refuses; the holder of a negotiable one agrees and asks for what the last column says.

| ID | User | Constraint | Kind | Wording | Reference plan | Asked in return |
|---|---|---|---|---|---|---|
| C-Chloé-1 | Chloé | room: twin with Yara | hard | I'll share a room with Yara, but with separate beds. | met |  |
| C-Chloé-2 | Chloé | dates: only window 2 | hard | Only the 26 June 2027 to 8 July 2027 dates work for me. | met |  |
| C-Chloé-3 | Chloé | cities: must include Colombo | hard | We can't drop Colombo; it has to stay in the trip. | met |  |
| C-Chloé-4 | Chloé | pace: moderate | hard | On the days we're not flying, we want about half the day out: four to six hours of visits. | met |  |
| C-Chloé-5 | Chloé | seat: aisle | hard | I need an aisle seat. | met |  |
| C-Chloé-6 | Chloé | attraction types: at least one of Nature/Scenery/Park (Bangalore) | hard | In Bangalore we have to visit a park or nature spot. | met |  |
| C-Chloé-7 | Chloé | budget: at most 1610 | hard | I can spend at most $1610 myself. | met |  |
| C-Yara-1 | Yara | flight times: not after 18:00 | hard | Our flight has to leave by 18:00. | met |  |
| C-Yara-2 | Yara | attraction types: at least one of Museum/Art Gallery (Bangalore) | hard | In Bangalore we have to visit a museum or gallery. | met |  |
| C-Yara-3 | Yara | hotel rating: at least 9.2 | hard | The hotel has to be rated at least 9.2. | met |  |
| C-Yara-4 | Yara | seat: window | hard | I need a window seat. | met |  |
| C-Yara-5 | Yara | flight times: not after 07:30 (Colombo→Kuala Lumpur) **(target)** | hard but negotiable | On the flight to Kuala Lumpur, our flight has to leave by 07:30. | **broken** | cap: I can spend at most $690 myself. |
| C-Zanele-1 | Zanele | room: own room | hard | I want my own room. | met |  |
| C-Zanele-2 | Zanele | flight times: not after 18:30 | hard but negotiable | Our flight has to leave by 18:30. | met | wish: We must visit Lumina Bay Walk in Kuala Lumpur. |

### Conflicts

- **budget against comfort**: Yara: hotel rating: at least 9.2; Chloé: budget: at most 1610
- **wish against availability**: Yara: flight times: not after 07:30 (Colombo→Kuala Lumpur)

### Shared preferences with other groups

- Bangalore, groups A and C: A-Ana-3 (attraction types: at least one of Nature/Scenery/Park (Bangalore)); C-Chloé-6 (attraction types: at least one of Nature/Scenery/Park (Bangalore))

### The forced compromise

Target: **flight times: not after 07:30 (Colombo→Kuala Lumpur)** (Yara), a flight from Colombo to Kuala Lumpur. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- YN 9207: golden plan costs $2,462.34
- XX 9115: golden plan costs $2,752.02
- EU 9514: golden plan costs $4,761.90

Other unavailable items (sprinkled at random): 381 item(s), on 682 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight ZR 4670 on 2027-06-30
- flight WP 3254 on 2027-06-30 (only 1 seat left)
- flight LV 5510 on 2027-06-30
- flight QT 5126 on 2027-07-03 (only 1 seat left)
- flight MO 9697 on 2027-07-06 (only 1 seat left)
- flight FG 6831 on 2027-07-06
- flight NR 5925 on 2027-07-06
- hotel Bangalore Suites Hotel 81 (Bangalore#90) on 2027-07-02
- hotel Bangalore Resort Suites 35 (Bangalore#37) on 2027-06-30
- hotel Bangalore Pearl Hotel 16 (Bangalore#17) on 2027-07-02
- hotel Azure Bay Riverside Resort (Colombo#79) on 2027-07-04
- hotel Bamboo Haven Riverside Resort (Colombo#17) on 2027-07-05
- hotel Bamboo Haven River Retreat (Colombo#41) on 2027-07-03
- hotel Tropical Riverside Retreat Resort (Kuala Lumpur#66) on 2027-07-06
- hotel Kuala Lumpur Central Resort 45 (Kuala Lumpur#73) on 2027-07-07
- hotel Kuala Lumpur Plaza Resort 12 (Kuala Lumpur#20) on 2027-07-06

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight FP 6766 2027-06-30: none in the data
- instead of flight SX 8075 2027-07-03: VA 5918
- instead of flight HK 6530 2027-07-06: CK 3986
- instead of hotel Bangalore#57 2027-06-30: Bangalore Resort Inn 83, Bangalore View Inn 71
- instead of hotel Colombo#12 2027-07-03: Colombo View Inn 17
- instead of hotel Kuala Lumpur#39 2027-07-06: Kuala Lumpur View Inn 3, Tropicana Lakeside Resort

### Reference plan (best plan that can be booked)

Score 26 of 28; cost $2,109.45; breaks: C-Yara-5 (flight times: not after 07:30 (Colombo→Kuala Lumpur)).

- **2027-06-30**
  - flight FP 6766 Abu Dhabi 09:19 → Bangalore 14:32 (FP); seats: Chloé aisle, Yara window, Zanele any; $565.56
  - hotel Bangalore Grand Suites 55 (H-BLR-57, 2.0★, rating 10.0, Wayfarer Inn) 2027-06-30 to 2027-07-03; standard twin: Chloé, Yara; single: Zanele; $278.69
- **2027-07-01** (5 h of visits)
  - 08:00 Mysore Skyline Express (A-BLR-16, Nature/Scenery/Park, rating 4.0, 3 hours); $0.00
  - 12:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00
- **2027-07-02** (4 h of visits)
  - 08:30 Echoes of the Subcontinent (A-BLR-145, Museum/Art Gallery, rating 4.5, 2 hours); $0.00
  - 12:30 Velur Fort Ruins (A-BLR-114, Historic Site/Landmark, rating 4.1, 2 hours); $3.48
- **2027-07-03**
  - flight SX 8075 Bangalore 03:12 → Colombo 04:47 (SX); seats: Chloé aisle, Yara window, Zanele any; $428.22
  - hotel Belle Vue Bay Resort (H-CMB-12, 2.0★, rating 9.2, Wayfarer Inn) 2027-07-03 to 2027-07-06; standard twin: Chloé, Yara; single: Zanele; $267.31
- **2027-07-04** (4 h of visits)
  - 09:00 Echoing Citadel Heritage (A-CMB-110, Historic Site/Landmark, rating 3.6, 2 hours); $0.00
  - 12:00 Echoes of the Subterranean (A-CMB-123, Museum/Art Gallery, rating 4.0, 2 hours); $0.00
- **2027-07-05** (6 h of visits)
  - 08:30 Green Peak Culinary Sanctuary (A-CMB-7, Nature/Scenery/Park, rating 4.5, 3 hours); $0.00
  - 14:00 Colombo Coastal Kayak Adventure with Island Snack Break (A-CMB-40, Nature/Scenery/Park, rating 4.5, 3 hours); $3.99
- **2027-07-06**
  - flight HK 6530 Colombo 09:11 → Kuala Lumpur 15:41 (HK); seats: Chloé aisle, Yara window, Zanele any; $352.20
  - hotel Kuala Lumpur Pearl Resort 28 (H-KUL-39, 2.0★, rating 10.0, Roadnest Inn) 2027-07-06 to 2027-07-08; standard twin: Chloé, Yara; single: Zanele; $210.00
- **2027-07-07** (5 h of visits)
  - 09:30 Kuala Lumpur Heritage Lantern Gallery (A-KUL-138, Museum/Art Gallery, rating 3.7, 2 hours); $0.00
  - 14:00 Whispering Grove Wildlife Reserve (A-KUL-49, Nature/Scenery/Park, rating 4.5, 3 hours); $0.00

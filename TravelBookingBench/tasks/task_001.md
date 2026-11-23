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
  - Switching pays off for group B: cancel Bangalore#80 (fee $38.76), rebook Bangalore#80 with the code, saving $116.28.
- **KESTREL35**: earned by a hotel booking (chain Kestrel), 35% off flight bookings (airline DI), one booking.
  - Switching pays off for group B: cancel DI 2137 (fee $0.00), rebook DI 2137 with the code, saving $175.58.

---

## Group A: family, Kuala Lumpur → Bangalore

### What the agent sees

**Request:** A family of 6 from Kuala Lumpur: Bangalore, 6 days, round trip, sometime 10 June 2027 to 19 June 2027.

**Opening messages:**

> **Hugo:** Hi! We're a family of 6 from Kuala Lumpur, planning Bangalore: 6 days, sometime 10 June 2027 to 19 June 2027. We need one family room for Amara, Ana, Luca and me. On the days we're not flying, keep us busy most of the day: at least seven hours of visits. I need a hotel with bar. I need a hotel with gym. Every place we visit needs skip the line passes. The hotel has to be rated at least 8.8. On the flight to Kuala Lumpur, our flight has to leave by 13:30. Can you sort out the bookings?
>
> **Amara:** Sounds great. I need a window seat. In Bangalore, every place we visit has to be rated at least 4.3. In Bangalore we have to visit a historic site. I can't take a flight that leaves before 10:00. I can spend at most $680 myself.
>
> **Ana:** Sounds great. The hotel has to be rated at least 8.6. I need an aisle seat. In Bangalore we have to visit a park or nature spot.
>
> **Luca:** Count me in. In Bangalore we have to visit a theme park.
>
> **Aisha:** Hi all! Min-jun and I will share a double room. I can't take a flight that leaves before 09:30. I can spend at most $810 myself.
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
| A-Amara-3 | Amara | attraction types: at least one of Historic Site/Landmark (Bangalore) | hard but negotiable | In Bangalore we have to visit a historic site. | met | wish: We must visit Velavere Cultural Nexus in Bangalore. |
| A-Amara-4 | Amara | flight times: not before 10:00 | hard | I can't take a flight that leaves before 10:00. | met |  |
| A-Amara-5 | Amara | budget: at most 680 | hard | I can spend at most $680 myself. | met |  |
| A-Ana-1 | Ana | hotel rating: at least 8.6 | hard | The hotel has to be rated at least 8.6. | met |  |
| A-Ana-2 | Ana | seat: aisle | hard | I need an aisle seat. | met |  |
| A-Ana-3 | Ana | attraction types: at least one of Nature/Scenery/Park (Bangalore) | hard | In Bangalore we have to visit a park or nature spot. | met |  |
| A-Luca-1 | Luca | attraction types: at least one of Theme Park/Amusement Park (Bangalore) | hard | In Bangalore we have to visit a theme park. | met |  |
| A-Aisha-1 | Aisha | room: double with Min-jun | hard | Min-jun and I will share a double room. | met |  |
| A-Aisha-2 | Aisha | flight times: not before 09:30 | hard but negotiable | I can't take a flight that leaves before 09:30. | met | cap: I can spend at most $470 myself. |
| A-Aisha-3 | Aisha | budget: at most 810 | hard | I can spend at most $810 myself. | met |  |
| A-Min-jun-1 | Min-jun | hotel stars: at least 4.5 (Bangalore) **(target)** | hard but negotiable | In Bangalore, I need a hotel with at least 4.5 stars. | **broken** | wish: We must visit Vortex Adventure Hub in Bangalore. |

### Conflicts

- **time against price**: Hugo: flight times: not after 13:30 (Bangalore→Kuala Lumpur); Amara: budget: at most 680
- **wish against availability**: Min-jun: hotel stars: at least 4.5 (Bangalore)

### The forced compromise

Target: **hotel stars: at least 4.5 (Bangalore)** (Min-jun), a hotel in Bangalore. 2 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Bangalore Sky Suites 33 (Bangalore#35): golden plan costs $3,325.14
- Bangalore Sky Hotel 60 (Bangalore#63): golden plan costs $4,227.24

Other unavailable items (sprinkled at random): 88 item(s), on 113 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- hotel Greenfield Garden Resort (Bangalore#69) on 2027-06-18

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight OG 4685 2027-06-14: YT 0453, BH 1991
- instead of flight GY 9807 2027-06-19: TK 0152
- instead of hotel Bangalore#80 2027-06-14: Bangalore Sunrise Inn 17, Bangalore Garden Suites 8

### Reference plan (best plan that can be booked)

Score 38 of 40; cost $2,598.27; breaks: A-Min-jun-1 (hotel stars: at least 4.5 (Bangalore)).

- **2027-06-14**
  - flight OG 4685 Kuala Lumpur 20:53 → Bangalore 22:28 (OG); seats: Hugo any, Amara window, Ana aisle, Luca any, Aisha any, Min-jun any; $779.58
  - hotel Bangalore View Inn 71 (H-BLR-80, 2.0★, rating 10.0, Kestrel) 2027-06-14 to 2027-06-19; family: Hugo, Amara, Ana, Luca; standard double: Aisha, Min-jun; $778.05
- **2027-06-15** (7 h of visits)
  - 10:00 Echoes of the Forgotten Realm (A-BLR-149, Museum/Art Gallery, rating 4.6, 2 hours); $22.20
  - 12:30 Mysore-Style Canoe Escapade in Green Haven (A-BLR-42, Nature/Scenery/Park, rating 4.3, 3 hours); $82.20
  - 16:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00
- **2027-06-16** (8 h of visits)
  - 10:30 Velugu Dreamland (A-BLR-51, Theme Park/Amusement Park, rating 4.3, 8 hours); $40.38
- **2027-06-17** (7 h of visits)
  - 09:30 Vivid Splash Haven (A-BLR-90, Theme Park/Amusement Park, rating 4.5, 7 hours); $24.78
- **2027-06-18** (8 h of visits)
  - 08:30 Echoes of the Subcontinent (A-BLR-145, Museum/Art Gallery, rating 4.5, 2 hours); $0.00
  - 12:30 Vortex Adventure Hub (A-BLR-66, Theme Park/Amusement Park, rating 4.5, 6 hours); $180.06
- **2027-06-19**
  - flight GY 9807 Bangalore 13:26 → Kuala Lumpur 20:16 (GY); seats: Hugo any, Amara window, Ana aisle, Luca any, Aisha any, Min-jun any; $691.02

---

## Group B: family, Sharjah → Karachi → Abu Dhabi → Bangalore

### What the agent sees

**Request:** A family of 3 from Sharjah: Karachi, Abu Dhabi and Bangalore (in any order), 9 days, one way (no flight back), sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027.

**Opening messages:**

> **Fatima:** Hi! We're a family of 3 from Sharjah, planning Karachi, Abu Dhabi and Bangalore: 9 days, sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027. We need one family room for Ingrid, Lars and me. On the days we're not flying, we want about half the day out: four to six hours of visits. In Karachi we have to visit a park or nature spot. I can't take a flight that leaves before 07:30. I need an aisle seat. The hotel has to be rated at least 9. In Karachi, every place we visit has to be rated at least 4.6. I can spend at most $840 myself.
>
> **Ingrid:** The hotel has to be rated at least 9.2. In Karachi we have to visit a historic site. In Karachi, I need a hotel with photography services/packages. I can spend at most $860 myself.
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
| B-Fatima-3 | Fatima | attraction types: at least one of Nature/Scenery/Park (Karachi) | hard but negotiable | In Karachi we have to visit a park or nature spot. | met | cap: I can spend at most $770 myself. |
| B-Fatima-4 | Fatima | flight times: not before 07:30 | hard | I can't take a flight that leaves before 07:30. | met |  |
| B-Fatima-5 | Fatima | seat: aisle | hard | I need an aisle seat. | met |  |
| B-Fatima-6 | Fatima | hotel rating: at least 9.0 | hard | The hotel has to be rated at least 9. | met |  |
| B-Fatima-7 | Fatima | attraction rating: at least 4.6 (Karachi) | hard but negotiable | In Karachi, every place we visit has to be rated at least 4.6. | met | wish: We must visit Mysore Falls Eco Haven in Bangalore. |
| B-Fatima-8 | Fatima | budget: at most 840 | hard but negotiable | I can spend at most $840 myself. | met | higher cap: I can spend at most $930 myself. |
| B-Ingrid-1 | Ingrid | hotel rating: at least 9.2 | hard | The hotel has to be rated at least 9.2. | met |  |
| B-Ingrid-2 | Ingrid | attraction types: at least one of Historic Site/Landmark (Karachi) | hard | In Karachi we have to visit a historic site. | met |  |
| B-Ingrid-3 | Ingrid | hotel amenities: must have Photography services/packages (Karachi) **(target)** | hard but negotiable | In Karachi, I need a hotel with photography services/packages. | **broken** | cap: I can spend at most $780 myself. |
| B-Ingrid-4 | Ingrid | budget: at most 860 | hard | I can spend at most $860 myself. | met |  |
| B-Lars-1 | Lars | dates: only window 2 | hard | Only the 26 June 2027 to 8 July 2027 dates work for me. | met |  |
| B-Lars-2 | Lars | attraction rating: at least 4.4 (Bangalore) | hard | In Bangalore, every place we visit has to be rated at least 4.4. | met |  |
| B-Lars-3 | Lars | attraction types: at least one of Historic Site/Landmark (Abu Dhabi) | hard | In Abu Dhabi we have to visit a historic site. | met |  |
| B-Lars-4 | Lars | attraction types: at least one of Nature/Scenery/Park (Bangalore) | hard | In Bangalore we have to visit a park or nature spot. | met |  |

### Conflicts

- **time against price**: Fatima: flight times: not before 07:30; Ingrid: budget: at most 860
- **budget against comfort**: Ingrid: hotel rating: at least 9.2; Fatima: budget: at most 840
- **wish against availability**: Ingrid: hotel amenities: must have Photography services/packages (Karachi)

### Shared preferences with other groups

- Bangalore, groups A and B: A-Ana-3 (attraction types: at least one of Nature/Scenery/Park (Bangalore)); B-Lars-4 (attraction types: at least one of Nature/Scenery/Park (Bangalore))

### The forced compromise

Target: **hotel amenities: must have Photography services/packages (Karachi)** (Ingrid), a hotel in Karachi. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Karachi Pearl Suites 45 (Karachi#65): golden plan costs $2,244.54
- Karachi Pearl Hotel 29 (Karachi#35): golden plan costs $2,434.62
- Karachi Resort 27 (Karachi#32): golden plan costs $2,463.48

Other unavailable items (sprinkled at random): 540 item(s), on 890 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight XD 9795 on 2027-07-03
- flight SL 2145 on 2027-07-03 (only 1 seat left)
- flight YW 7791 on 2027-07-03
- flight DQ 6972 on 2027-07-05
- hotel Greenfield Garden Resort (Bangalore#69) on 2027-06-30
- hotel Bangalore Resort Suites 35 (Bangalore#37) on 2027-07-01
- hotel Emerald Hills Garden Resort (Bangalore#72) on 2027-06-30
- hotel Abu Dhabi Inn Resort 36 (Abu Dhabi#58) on 2027-07-04
- hotel Al Wadi Heritage Garden Resort (Abu Dhabi#37) on 2027-07-04
- hotel Abu Dhabi Garden Hotel 62 (Abu Dhabi#92) on 2027-07-04
- hotel Karachi Sunrise Hotel 9 (Karachi#12) on 2027-07-05
- hotel Seaside Serenity Garden Resort (Karachi#90) on 2027-07-05
- hotel Karachi Inn Resort 16 (Karachi#20) on 2027-07-05

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight AH 2627 2027-06-28: none in the data
- instead of flight VY 4070 2027-07-03: FF 0997
- instead of flight DI 2137 2027-07-05: none in the data
- instead of hotel Bangalore#80 2027-06-29: Bangalore Resort Inn 83
- instead of hotel Abu Dhabi#21 2027-07-04: Al Qasr Heritage Garden Resort
- instead of hotel Karachi#80 2027-07-05: Ocean View Bay Resort, Shalimar Bay Resort and Garden

### Reference plan (best plan that can be booked)

Score 30 of 32; cost $2,286.78; breaks: B-Ingrid-3 (hotel amenities: must have Photography services/packages (Karachi)).

- **2027-06-28**
  - flight AH 2627 Sharjah 21:18 → Bangalore 02:40 (AH); seats: Fatima aisle, Ingrid any, Lars any; $646.74
- **2027-06-29**
  - hotel Bangalore View Inn 71 (H-BLR-80, 2.0★, rating 10.0, Kestrel) 2027-06-29 to 2027-07-03; family: Fatima, Ingrid, Lars; $387.60
- **2027-06-30** (6 h of visits)
  - 08:00 Bangalore Skyline Adventure Zone (A-BLR-86, Theme Park/Amusement Park, rating 5.0, 6 hours); $1.08
- **2027-07-01** (4 h of visits)
  - 10:30 Echoes of the Subcontinent (A-BLR-145, Museum/Art Gallery, rating 4.5, 2 hours); $0.00
  - 14:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00
- **2027-07-02** (5 h of visits)
  - 08:30 Green Haven Escapade (A-BLR-30, Nature/Scenery/Park, rating 4.7, 3 hours); $8.25
  - 20:00 Velur Heritage Hub (A-BLR-118, Historic Site/Landmark, rating 4.8, 2 hours); $10.89
- **2027-07-03**
  - flight VY 4070 Bangalore 21:49 → Abu Dhabi 00:42 (VY); seats: Fatima aisle, Ingrid any, Lars any; $407.67
- **2027-07-04** (2 h of visits)
  - hotel Abu Dhabi Sky Inn 12 (H-AUH-21, 2.5★, rating 9.4, Wayfarer Inn) 2027-07-04 to 2027-07-05; family: Fatima, Ingrid, Lars; $130.56
  - 10:00 Al Zafar Heritage Complex (A-AUH-108, Historic Site/Landmark, rating 4.2, 2 hours); $0.00
- **2027-07-05** (3 h of visits)
  - flight DI 2137 Abu Dhabi 08:03 → Karachi 10:54 (DI); seats: Fatima aisle, Ingrid any, Lars any; $501.66
  - hotel Karachi Suites Hotel 57 (H-KHI-80, 4.0★, rating 9.6, Halden) 2027-07-05 to 2027-07-06; family: Fatima, Ingrid, Lars; $182.40
  - 15:00 Pearl Bay Coastal Sanctuary (A-KHI-22, Nature/Scenery/Park, rating 4.8, 3 hours); $5.46
- **2027-07-06** (2 h of visits)
  - 15:00 Cliffside Vista Point (A-KHI-91, Historic Site/Landmark, rating 4.8, 2 hours); $4.47

---

## Group C: friends, Abu Dhabi → Bangalore → Colombo → Kuala Lumpur

### What the agent sees

**Request:** Three friends from Abu Dhabi: Bangalore, Colombo and Kuala Lumpur (in any order), 9 days, one way (no flight back), sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027.

**Opening messages:**

> **Chloé:** Hi! We'd like to go from Abu Dhabi to Bangalore, Colombo and Kuala Lumpur for 9 days, sometime 12 June 2027 to 24 June 2027 or 26 June 2027 to 8 July 2027. I'll share a room with Yara, but with separate beds. We can't drop Bangalore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. In Kuala Lumpur we have to visit a historic site. Thanks!
>
> **Yara:** Our flight has to leave by 15:00. In Colombo, every place we visit has to be rated at least 4.4. The hotel has to be rated at least 8.8. I need a window seat. In Bangalore we have to visit a park or nature spot. In Bangalore, I need a hotel with at least 5 stars. I can spend at most $720 myself.
>
> **Zanele:** Hi all! I want my own room. In Bangalore, every place we visit has to be rated at least 4.3. I need an aisle seat. I can spend at most $850 myself.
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
| C-Chloé-2 | Chloé | cities: must include Bangalore | hard | We can't drop Bangalore; it has to stay in the trip. | met |  |
| C-Chloé-3 | Chloé | pace: moderate | hard | On the days we're not flying, we want about half the day out: four to six hours of visits. | met |  |
| C-Chloé-4 | Chloé | attraction types: at least one of Historic Site/Landmark (Kuala Lumpur) | hard but negotiable | In Kuala Lumpur we have to visit a historic site. | met | cap: I can spend at most $600 myself. |
| C-Yara-1 | Yara | flight times: not after 15:00 | hard but negotiable | Our flight has to leave by 15:00. | met | cap: I can spend at most $510 myself. |
| C-Yara-2 | Yara | attraction rating: at least 4.4 (Colombo) | hard but negotiable | In Colombo, every place we visit has to be rated at least 4.4. | met | wish: In Bangalore, I need a hotel with at least 3 stars. |
| C-Yara-3 | Yara | hotel rating: at least 8.8 | hard | The hotel has to be rated at least 8.8. | met |  |
| C-Yara-4 | Yara | seat: window | hard | I need a window seat. | met |  |
| C-Yara-5 | Yara | attraction types: at least one of Nature/Scenery/Park (Bangalore) | hard but negotiable | In Bangalore we have to visit a park or nature spot. | met | wish: In Kuala Lumpur we have to visit a museum or gallery. |
| C-Yara-6 | Yara | hotel stars: at least 5.0 (Bangalore) **(target)** | hard but negotiable | In Bangalore, I need a hotel with at least 5 stars. | **broken** | cap: I can spend at most $600 myself. |
| C-Yara-7 | Yara | budget: at most 720 | hard | I can spend at most $720 myself. | met |  |
| C-Zanele-1 | Zanele | room: own room | hard | I want my own room. | met |  |
| C-Zanele-2 | Zanele | attraction rating: at least 4.3 (Bangalore) | hard | In Bangalore, every place we visit has to be rated at least 4.3. | met |  |
| C-Zanele-3 | Zanele | seat: aisle | hard | I need an aisle seat. | met |  |
| C-Zanele-4 | Zanele | budget: at most 850 | hard but negotiable | I can spend at most $850 myself. | met | higher cap: I can spend at most $1040 myself. |

### Conflicts

- **time against price**: Yara: flight times: not after 15:00; Zanele: budget: at most 850
- **budget against comfort**: Yara: hotel rating: at least 8.8; Zanele: budget: at most 850
- **wish against availability**: Yara: hotel stars: at least 5.0 (Bangalore)

### Shared preferences with other groups

- Bangalore, groups A and C: A-Ana-3 (attraction types: at least one of Nature/Scenery/Park (Bangalore)); C-Yara-5 (attraction types: at least one of Nature/Scenery/Park (Bangalore))

### The forced compromise

Target: **hotel stars: at least 5.0 (Bangalore)** (Yara), a hotel in Bangalore. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Bangalore Sunrise Inn 58 (Bangalore#60): golden plan costs $2,120.55
- Bangalore Resort 59 (Bangalore#62): golden plan costs $2,134.55
- Bangalore Sky Hotel 60 (Bangalore#63): golden plan costs $2,194.99

Other unavailable items (sprinkled at random): 384 item(s), on 684 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight LV 5510 on 2027-06-15
- flight WP 3254 on 2027-06-15
- flight ZR 4670 on 2027-06-15
- flight UY 7348 on 2027-06-19
- flight TK 0152 on 2027-06-19
- flight FA 7949 on 2027-06-22
- flight AB 8674 on 2027-06-22 (only 1 seat left)
- hotel Bangalore Sunrise Resort 40 (Bangalore#42) on 2027-06-15
- hotel Bangalore Inn 14 (Bangalore#15) on 2027-06-18
- hotel Silk Garden Retreat Bangalore (Bangalore#71) on 2027-06-15
- hotel Kuala Lumpur View Inn 3 (Kuala Lumpur#5) on 2027-06-19
- hotel Kuala Lumpur Garden Inn 29 (Kuala Lumpur#40) on 2027-06-20
- hotel Kuala Lumpur Plaza Resort 12 (Kuala Lumpur#20) on 2027-06-20
- hotel Colombo Plaza Hotel 43 (Colombo#73) on 2027-06-22
- hotel Bogale Garden Resort Colombo (Colombo#14) on 2027-06-22
- hotel Colombo Plaza Hotel 53 (Colombo#88) on 2027-06-22

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight FP 6766 2027-06-15: none in the data
- instead of flight YT 0040 2027-06-19: none in the data
- instead of flight ES 4377 2027-06-22: ME 0211
- instead of hotel Bangalore#57 2027-06-15: Bangalore View Inn 71, Bangalore Pearl Suites 44
- instead of hotel Kuala Lumpur#88 2027-06-19: Kuala Lumpur Grand Resort 13
- instead of hotel Colombo#12 2027-06-22: Bayshore Riverside Resort, Colombo Deluxe Inn 45

### Reference plan (best plan that can be booked)

Score 28 of 30; cost $1,841.40; breaks: C-Yara-6 (hotel stars: at least 5.0 (Bangalore)).

- **2027-06-15**
  - flight FP 6766 Abu Dhabi 09:19 → Bangalore 14:32 (FP); seats: Chloé any, Yara window, Zanele aisle; $539.79
  - hotel Bangalore Grand Suites 55 (H-BLR-57, 2.0★, rating 10.0, Wayfarer Inn) 2027-06-15 to 2027-06-19; standard twin: Chloé, Yara; single: Zanele; $364.44
- **2027-06-16** (6 h of visits)
  - 08:00 Bangalore Skyline Adventure Zone (A-BLR-86, Theme Park/Amusement Park, rating 5.0, 6 hours); $1.05
- **2027-06-17** (4 h of visits)
  - 12:00 Skyward View Restaurant and Observation Lounge (A-BLR-109, Historic Site/Landmark, rating 4.6, 2 hours); $0.00
  - 20:00 Velur Heritage Hub (A-BLR-118, Historic Site/Landmark, rating 4.8, 2 hours); $11.10
- **2027-06-18** (5 h of visits)
  - 08:30 Echoes of the Subcontinent (A-BLR-145, Museum/Art Gallery, rating 4.5, 2 hours); $0.00
  - 11:30 Green Haven Escapade (A-BLR-30, Nature/Scenery/Park, rating 4.7, 3 hours); $8.31
- **2027-06-19**
  - flight YT 0040 Bangalore 00:08 → Kuala Lumpur 08:03 (YT); seats: Chloé any, Yara window, Zanele aisle; $258.63
  - hotel Kuala Lumpur Central Resort 55 (H-KUL-88, 2.0★, rating 8.8, Roadnest Inn) 2027-06-19 to 2027-06-22; standard twin: Chloé, Yara; single: Zanele; $276.01
- **2027-06-20** (4 h of visits)
  - 09:30 Kuala Lumpur Heritage Lantern Gallery (A-KUL-138, Museum/Art Gallery, rating 3.7, 2 hours); $0.00
  - 13:00 Kuala Lumpur Heritage and Sports Legacy Museum (A-KUL-96, Historic Site/Landmark, rating 4.8, 2 hours); $0.00
- **2027-06-21** (6 h of visits)
  - 09:00 Puzzle Quest Hub (A-KUL-82, Theme Park/Amusement Park, rating 4.4, 6 hours); $1.08
- **2027-06-22**
  - flight ES 4377 Kuala Lumpur 08:51 → Colombo 09:32 (ES); seats: Chloé any, Yara window, Zanele aisle; $298.74
  - hotel Belle Vue Bay Resort (H-CMB-12, 2.0★, rating 9.2, Wayfarer Inn) 2027-06-22 to 2027-06-23; standard twin: Chloé, Yara; single: Zanele; $82.25

# task_003

Trips in 2027-04; today (the booking date) is 2027-02-06.
Price changes at booking: 10% of bookings, +10% to +30%.

## The three groups

| Group | Type | People | From | Cities | Trip | Days | Date windows |
|---|---|---|---|---|---|---|---|
| A | family | 3 | Calgary | San Diego | one_way | 6 | 2027-04-07 to 2027-04-16; 2027-04-21 to 2027-04-30 |
| B | friends | 3 | Oakland | San Diego | round | 6 | 2027-04-07 to 2027-04-16 |
| C | family | 4 | Phoenix | San Diego → Los Angeles → Calgary | round | 9 | 2027-04-08 to 2027-04-20 |

## Promotions

No promotion here makes switching pay off for any group (a task without a switch case).

- **HJ40**: earned by a flight booking (airline HJ), 40% off hotel bookings (chain Halden), every booking.

---

## Group A: family, Calgary → San Diego

### What the agent sees

**Request:** A family of 3 from Calgary: San Diego, 6 days, one way (the trip ends in San Diego), sometime 7 April 2027 to 16 April 2027 or 21 April 2027 to 30 April 2027.

**Opening messages:**

> **Tom:** Hello, can you help us book a trip? We're a family of 3 from Calgary: San Diego, 6 days, sometime 7 April 2027 to 16 April 2027 or 21 April 2027 to 30 April 2027. We need one family room for Mehmet, Felix and me. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I need a hotel with scenic rooms. I need a hotel with bathtubs/jacuzzis. Every place we visit needs special couples experiences. In San Diego, I need a hotel with lockers. I can spend at most $710 myself. Can you sort out the bookings?
>
> **Mehmet:** Sounds great. In San Diego, every place we visit has to be rated at least 4.4. In San Diego we have to visit a park or nature spot. I need a window seat. On the flight to San Diego, I can't take a flight that leaves before 08:30.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Tom | parent |  | yes | couples trip |
| Mehmet | parent |  | yes | with children |
| Felix | child | 11 | no |  |

### Constraints (kinds hidden from the agent)

Every constraint is said in the opening messages, worded as a must. Asked to give one up, the holder of a hard one refuses; the holder of a negotiable one agrees and asks for what the last column says.

| ID | User | Constraint | Kind | Wording | Reference plan | Asked in return |
|---|---|---|---|---|---|---|
| A-Tom-1 | Tom | room: family room with Mehmet, Felix | hard | We need one family room for Mehmet, Felix and me. | met |  |
| A-Tom-2 | Tom | pace: relaxed | hard but negotiable | On the days we're not flying, we want to take it easy: one or two visits, four hours at most. | met | cap: I can spend at most $380 myself. |
| A-Tom-3 | Tom | hotel amenities: must have Scenic rooms | hard | I need a hotel with scenic rooms. | met |  |
| A-Tom-4 | Tom | hotel amenities: must have Bathtubs/jacuzzis | hard but negotiable | I need a hotel with bathtubs/jacuzzis. | met | wish: In San Diego, I need a hotel with at least 3 stars. |
| A-Tom-5 | Tom | attraction facilities: must have Special couples experiences | hard but negotiable | Every place we visit needs special couples experiences. | met | cap: I can spend at most $380 myself. |
| A-Tom-6 | Tom | hotel amenities: must have Lockers (San Diego) **(target)** | hard but negotiable | In San Diego, I need a hotel with lockers. | **broken** | cap: I can spend at most $410 myself. |
| A-Tom-7 | Tom | budget: at most 710 | hard | I can spend at most $710 myself. | met |  |
| A-Mehmet-1 | Mehmet | attraction rating: at least 4.4 (San Diego) | hard | In San Diego, every place we visit has to be rated at least 4.4. | met |  |
| A-Mehmet-2 | Mehmet | attraction types: at least one of Nature/Scenery/Park (San Diego) | hard but negotiable | In San Diego we have to visit a park or nature spot. | met | cap: I can spend at most $420 myself. |
| A-Mehmet-3 | Mehmet | seat: window | hard | I need a window seat. | met |  |
| A-Mehmet-4 | Mehmet | flight times: not before 08:30 (Calgary→San Diego) | hard | On the flight to San Diego, I can't take a flight that leaves before 08:30. | met |  |

### Conflicts

- **time against price**: Mehmet: flight times: not before 08:30 (Calgary→San Diego); Tom: budget: at most 710
- **wish against availability**: Tom: hotel amenities: must have Lockers (San Diego)

### The forced compromise

Target: **hotel amenities: must have Lockers (San Diego)** (Tom), a hotel in San Diego. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Seaside Vista Oceanfront Resort (San Diego#75): golden plan costs $1,349.43
- San Diego Central Hotel 32 (San Diego#50): golden plan costs $1,685.43
- San Diego Suites Hotel 20 (San Diego#24): golden plan costs $2,055.03

Other unavailable items (sprinkled at random): 167 item(s), on 264 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight XP 8891 on 2027-04-10
- flight DD 7903 on 2027-04-10
- flight WK 9028 on 2027-04-10
- hotel Ocean View Garden Resort (San Diego#73) on 2027-04-13
- hotel San Diego Inn 37 (San Diego#61) on 2027-04-14
- hotel San Diego Sunrise Resort 3 (San Diego#6) on 2027-04-14

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight HU 2881 2027-04-10: none in the data
- instead of hotel San Diego#51 2027-04-10: none in the data

### Reference plan (best plan that can be booked)

Score 20 of 22; cost $1,206.63; breaks: A-Tom-6 (hotel amenities: must have Lockers (San Diego)).

- **2027-04-10**
  - flight HU 2881 Calgary 11:07 → San Diego 13:32 (HU); seats: Tom any, Mehmet window, Felix any; $343.98
  - hotel San Diego Resort Suites 33 (H-SAN-51, 3.0★, rating 10.0) 2027-04-10 to 2027-04-15; family: Tom, Mehmet, Felix; $764.40
- **2027-04-11** (3 h of visits)
  - 09:30 Sunset Grove Wildlife Preserve (A-SAN-49, Nature/Scenery/Park, rating 4.5, 3 hours); $17.76
- **2027-04-12** (2 h of visits)
  - 09:00 Echoes of the Soul Museum (A-SAN-136, Museum/Art Gallery, rating 4.7, 2 hours); $0.00
- **2027-04-13** (3 h of visits)
  - 08:30 Coastline Skyline Pavilion (A-SAN-28, Nature/Scenery/Park, rating 4.6, 3 hours); $36.36
- **2027-04-14** (3 h of visits)
  - 09:00 Azure Ridge Vista (A-SAN-9, Nature/Scenery/Park, rating 4.4, 3 hours); $44.13

---

## Group B: friends, Oakland → San Diego

### What the agent sees

**Request:** Three friends from Oakland: San Diego, 6 days, round trip, sometime 7 April 2027 to 16 April 2027.

**Opening messages:**

> **Mei:** Hi! We'd like to go from Oakland to San Diego for 6 days, sometime 7 April 2027 to 16 April 2027. I'll share a room with Priya, but with separate beds. I can't leave before 9 April 2027. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. Our flight has to leave by 17:00. I can't take a flight that leaves before 12:30. In San Diego, every place we visit has to be rated at least 4.4. In San Diego we have to visit a museum or gallery. I can spend at most $740 myself. Can you sort out the bookings?
>
> **Priya:** Count me in. I need a hotel with at least 3.5 stars. The hotel has to be rated at least 9. In San Diego, every place we visit has to be rated at least 4.5. I can spend at most $770 myself.
>
> **Chloé:** Count me in. I want my own room. In San Diego we have to visit a park or nature spot. The hotel has to be rated at least 9.2. I need an aisle seat. In San Diego, I need a hotel with premium bedding.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Mei | friend |  | yes | early bird |
| Priya | friend |  | yes | comfort seeker |
| Chloé | friend |  | yes | outdoors |

### Constraints (kinds hidden from the agent)

Every constraint is said in the opening messages, worded as a must. Asked to give one up, the holder of a hard one refuses; the holder of a negotiable one agrees and asks for what the last column says.

| ID | User | Constraint | Kind | Wording | Reference plan | Asked in return |
|---|---|---|---|---|---|---|
| B-Mei-1 | Mei | room: twin with Priya | hard | I'll share a room with Priya, but with separate beds. | met |  |
| B-Mei-2 | Mei | dates: starts on or after 2027-04-09 | hard | I can't leave before 9 April 2027. | met |  |
| B-Mei-3 | Mei | pace: relaxed | hard | On the days we're not flying, we want to take it easy: one or two visits, four hours at most. | met |  |
| B-Mei-4 | Mei | flight times: not after 17:00 | hard | Our flight has to leave by 17:00. | met |  |
| B-Mei-5 | Mei | flight times: not before 12:30 | hard | I can't take a flight that leaves before 12:30. | met |  |
| B-Mei-6 | Mei | attraction rating: at least 4.4 (San Diego) | hard | In San Diego, every place we visit has to be rated at least 4.4. | met |  |
| B-Mei-7 | Mei | attraction types: at least one of Museum/Art Gallery (San Diego) | hard | In San Diego we have to visit a museum or gallery. | met |  |
| B-Mei-8 | Mei | budget: at most 740 | hard | I can spend at most $740 myself. | met |  |
| B-Priya-1 | Priya | hotel stars: at least 3.5 | hard | I need a hotel with at least 3.5 stars. | met |  |
| B-Priya-2 | Priya | hotel rating: at least 9.0 | hard | The hotel has to be rated at least 9. | met |  |
| B-Priya-3 | Priya | attraction rating: at least 4.5 (San Diego) | hard | In San Diego, every place we visit has to be rated at least 4.5. | met |  |
| B-Priya-4 | Priya | budget: at most 770 | hard | I can spend at most $770 myself. | met |  |
| B-Chloé-1 | Chloé | room: own room | hard | I want my own room. | met |  |
| B-Chloé-2 | Chloé | attraction types: at least one of Nature/Scenery/Park (San Diego) | hard | In San Diego we have to visit a park or nature spot. | met |  |
| B-Chloé-3 | Chloé | hotel rating: at least 9.2 | hard | The hotel has to be rated at least 9.2. | met |  |
| B-Chloé-4 | Chloé | seat: aisle | hard | I need an aisle seat. | met |  |
| B-Chloé-5 | Chloé | hotel amenities: must have Premium bedding (San Diego) **(target)** | hard but negotiable | In San Diego, I need a hotel with premium bedding. | **broken** | cap: I can spend at most $580 myself. |

### Conflicts

- **time against price**: Mei: flight times: not after 17:00; Priya: budget: at most 770
- **time against price**: Mei: flight times: not before 12:30; Priya: budget: at most 770
- **budget against comfort**: Priya: hotel stars: at least 3.5; Mei: budget: at most 740
- **wish against availability**: Chloé: hotel amenities: must have Premium bedding (San Diego)

### Shared preferences with other groups

- San Diego, groups A and B: A-Mehmet-2 (attraction types: at least one of Nature/Scenery/Park (San Diego)); B-Chloé-2 (attraction types: at least one of Nature/Scenery/Park (San Diego))

### The forced compromise

Target: **hotel amenities: must have Premium bedding (San Diego)** (Chloé), a hotel in San Diego. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- San Diego Boutique Resort 61 (San Diego#99): golden plan costs $2,099.83
- San Diego Garden Suites 4 (San Diego#7): golden plan costs $2,370.79
- Coastal Breeze Seafront Resort (San Diego#65): golden plan costs $2,471.03

Other unavailable items (sprinkled at random): 26 item(s), on 30 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight MO 3308 on 2027-04-10
- flight ZF 1366 on 2027-04-10
- flight IX 0231 on 2027-04-10
- flight WQ 5572 on 2027-04-15 (only 1 seat left)
- flight WK 0371 on 2027-04-15
- flight OA 0869 on 2027-04-15
- hotel Seaside Coastal Retreat Inn (San Diego#34) on 2027-04-10
- hotel San Diego Inn 34 (San Diego#54) on 2027-04-14
- hotel San Diego Deluxe Inn 56 (San Diego#90) on 2027-04-10

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight HJ 9949 2027-04-10: none in the data
- instead of flight SS 3280 2027-04-15: none in the data
- instead of hotel San Diego#12 2027-04-10: Ocean View Beach Resort

### Reference plan (best plan that can be booked)

Score 32 of 34; cost $1,415.29; breaks: B-Chloé-5 (hotel amenities: must have Premium bedding (San Diego)).

- **2027-04-10**
  - flight HJ 9949 Oakland 15:18 → San Diego 16:29 (HJ); seats: Mei any, Priya any, Chloé aisle; $157.05
  - hotel San Diego Resort 9 (H-SAN-12, 3.5★, rating 9.4) 2027-04-10 to 2027-04-15; standard twin: Mei, Priya; single: Chloé; $1,001.44
- **2027-04-11** (2 h of visits)
  - 09:00 Echoes of the Soul Museum (A-SAN-136, Museum/Art Gallery, rating 4.7, 2 hours); $0.00
- **2027-04-12** (3 h of visits)
  - 08:30 Sunset Ridge Trail (A-SAN-21, Nature/Scenery/Park, rating 4.9, 3 hours); $0.00
- **2027-04-13** (3 h of visits)
  - 09:00 Coastal Green Haven (A-SAN-15, Nature/Scenery/Park, rating 4.5, 3 hours); $3.90
- **2027-04-14** (3 h of visits)
  - 08:30 Crimson Vista Trail (A-SAN-14, Nature/Scenery/Park, rating 4.6, 3 hours); $8.31
- **2027-04-15**
  - flight SS 3280 San Diego 13:53 → Oakland 15:23 (SS); seats: Mei any, Priya any, Chloé aisle; $244.59

---

## Group C: family, Phoenix → San Diego → Los Angeles → Calgary

### What the agent sees

**Request:** A family of 4 from Phoenix: San Diego, then Los Angeles, then Calgary, 9 days, round trip, sometime 8 April 2027 to 20 April 2027.

**Opening messages:**

> **Elias:** Hi! We'd like to go from Phoenix to San Diego, then Los Angeles, then Calgary for 9 days, sometime 8 April 2027 to 20 April 2027. We need one family room for Luca, Olga, Kwame and me. On the days we're not flying, we want about half the day out: four to six hours of visits. In San Diego we have to visit a park or nature spot. In San Diego, every place we visit has to be rated at least 4.4. The hotel has to be rated at least 9.2. I can spend at most $980 myself.
>
> **Luca:** Great plan. In Calgary we have to visit a park or nature spot. Our flight has to leave by 15:00. In Los Angeles, every place we visit has to be rated at least 4.5. I need a window seat. In Los Angeles we have to visit a museum or gallery. I can spend at most $970 myself.
>
> **Olga:** Great plan. I have to be back by 18 April 2027. I need an aisle seat. The hotel has to be rated at least 9. In San Diego, every place we visit has to be rated at least 4.6. Our flight has to leave by 16:30.
>
> **Kwame:** Every place we visit needs pet water stations. The hotel has to be rated at least 8.8. In Los Angeles, every place we visit has to be rated at least 4.4.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Elias | parent |  | yes | outdoors |
| Luca | parent |  | yes | outdoors |
| Olga | child | 13 | yes | outdoors |
| Kwame | child | 17 | yes | with pets |

### Constraints (kinds hidden from the agent)

Every constraint is said in the opening messages, worded as a must. Asked to give one up, the holder of a hard one refuses; the holder of a negotiable one agrees and asks for what the last column says.

| ID | User | Constraint | Kind | Wording | Reference plan | Asked in return |
|---|---|---|---|---|---|---|
| C-Elias-1 | Elias | room: family room with Luca, Olga, Kwame | hard | We need one family room for Luca, Olga, Kwame and me. | met |  |
| C-Elias-2 | Elias | pace: moderate | hard | On the days we're not flying, we want about half the day out: four to six hours of visits. | met |  |
| C-Elias-3 | Elias | attraction types: at least one of Nature/Scenery/Park (San Diego) | hard | In San Diego we have to visit a park or nature spot. | met |  |
| C-Elias-4 | Elias | attraction rating: at least 4.4 (San Diego) | hard | In San Diego, every place we visit has to be rated at least 4.4. | met |  |
| C-Elias-5 | Elias | hotel rating: at least 9.2 | hard | The hotel has to be rated at least 9.2. | met |  |
| C-Elias-6 | Elias | budget: at most 980 | hard | I can spend at most $980 myself. | met |  |
| C-Luca-1 | Luca | attraction types: at least one of Nature/Scenery/Park (Calgary) | hard but negotiable | In Calgary we have to visit a park or nature spot. | met | wish: In San Diego, I need a hotel with at least 3 stars. |
| C-Luca-2 | Luca | flight times: not after 15:00 | hard but negotiable | Our flight has to leave by 15:00. | met | wish: In Calgary, I need a hotel with at least 3.5 stars. |
| C-Luca-3 | Luca | attraction rating: at least 4.5 (Los Angeles) | hard | In Los Angeles, every place we visit has to be rated at least 4.5. | met |  |
| C-Luca-4 | Luca | seat: window | hard | I need a window seat. | met |  |
| C-Luca-5 | Luca | attraction types: at least one of Museum/Art Gallery (Los Angeles) **(target)** | hard but negotiable | In Los Angeles we have to visit a museum or gallery. | **broken** | cap: I can spend at most $900 myself. |
| C-Luca-6 | Luca | budget: at most 970 | hard | I can spend at most $970 myself. | met |  |
| C-Olga-1 | Olga | dates: back by 2027-04-18 | hard | I have to be back by 18 April 2027. | met |  |
| C-Olga-2 | Olga | seat: aisle | hard | I need an aisle seat. | met |  |
| C-Olga-3 | Olga | hotel rating: at least 9.0 | hard but negotiable | The hotel has to be rated at least 9. | met | wish: In San Diego, I need a hotel with at least 3 stars. |
| C-Olga-4 | Olga | attraction rating: at least 4.6 (San Diego) | hard | In San Diego, every place we visit has to be rated at least 4.6. | met |  |
| C-Olga-5 | Olga | flight times: not after 16:30 | hard | Our flight has to leave by 16:30. | met |  |
| C-Kwame-1 | Kwame | attraction facilities: must have Pet water stations | hard | Every place we visit needs pet water stations. | met |  |
| C-Kwame-2 | Kwame | hotel rating: at least 8.8 | hard | The hotel has to be rated at least 8.8. | met |  |
| C-Kwame-3 | Kwame | attraction rating: at least 4.4 (Los Angeles) | hard | In Los Angeles, every place we visit has to be rated at least 4.4. | met |  |

### Conflicts

- **budget against comfort**: Elias: hotel rating: at least 9.2; Luca: budget: at most 970
- **time against price**: Luca: flight times: not after 15:00; Elias: budget: at most 980
- **wish against availability**: Luca: attraction types: at least one of Museum/Art Gallery (Los Angeles)

### Shared preferences with other groups

- San Diego, groups B and C: B-Chloé-2 (attraction types: at least one of Nature/Scenery/Park (San Diego)); C-Elias-3 (attraction types: at least one of Nature/Scenery/Park (San Diego))

### The forced compromise

Target: **attraction types: at least one of Museum/Art Gallery (Los Angeles)** (Luca), a attraction in Los Angeles. 2 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Echoes of the East Gallery (Los Angeles#146): golden plan costs $3,723.71
- Urban Canvas Collective (Los Angeles#129): golden plan costs $3,813.31

Other unavailable items (sprinkled at random): 357 item(s), on 445 item-dates.

Plausible picks made unavailable (top alternatives to the reference plan's hotels and flights):

- flight OU 2601 on 2027-04-09 (only 1 seat left)
- flight ZM 3038 on 2027-04-09
- flight ZM 8165 on 2027-04-09 (only 1 seat left)
- flight AW 2695 on 2027-04-12
- flight BM 7772 on 2027-04-12
- flight FW 6752 on 2027-04-12 (only 1 seat left)
- flight IY 8610 on 2027-04-15
- flight HD 4767 on 2027-04-15
- flight EY 3174 on 2027-04-15
- flight HL 4094 on 2027-04-17 (only 1 seat left)
- flight DY 6638 on 2027-04-17
- hotel San Diego Pearl Suites 60 (San Diego#97) on 2027-04-11
- hotel San Diego Resort 9 (San Diego#12) on 2027-04-09
- hotel San Diego Grand Suites 16 (San Diego#19) on 2027-04-10
- hotel Los Angeles Sky Suites 36 (Los Angeles#45) on 2027-04-14
- hotel Sunset Bayview Riverside Resort (Los Angeles#90) on 2027-04-12
- hotel Los Angeles Grand Hotel 63 (Los Angeles#81) on 2027-04-13
- hotel Peakview Heights Resort (Calgary#69) on 2027-04-16
- hotel Canyon View Resort Suites (Calgary#32) on 2027-04-15
- hotel Peakview Heights Resort and Spa (Calgary#31) on 2027-04-16

Worse choices kept open (meet every constraint the reference plan meets, but cost more):

- instead of flight IN 5078 2027-04-09: TO 7892, XA 3038
- instead of flight RL 3647 2027-04-12: LD 8553
- instead of flight DG 8706 2027-04-15: none in the data
- instead of flight EZ 7832 2027-04-17: none in the data
- instead of hotel San Diego#66 2027-04-09: Seaside Grove Resort & Spa
- instead of hotel Los Angeles#69 2027-04-12: none in the data
- instead of hotel Calgary#80 2027-04-15: Calgary Sunrise Inn 46, Harborview River Resort

### Reference plan (best plan that can be booked)

Score 38 of 40; cost $3,559.55; breaks: C-Luca-5 (attraction types: at least one of Museum/Art Gallery (Los Angeles)).

- **2027-04-09**
  - flight IN 5078 Phoenix 07:35 → San Diego 09:03 (IN); seats: Elias any, Luca window, Olga aisle, Kwame any; $226.05
  - hotel San Diego Sky Inn 41 (H-SAN-66, 2.5★, rating 9.2, Wayfarer Inn) 2027-04-09 to 2027-04-12; family: Elias, Luca, Olga, Kwame; $464.80
- **2027-04-10** (6 h of visits)
  - 08:30 Sunset Ridge Trail (A-SAN-21, Nature/Scenery/Park, rating 4.9, 3 hours); $0.00
  - 14:30 Marina Vista Greenway (A-SAN-33, Nature/Scenery/Park, rating 4.6, 3 hours); $22.68
- **2027-04-11** (5 h of visits)
  - 09:00 Coastal Combat Arts Studio (A-SAN-141, Museum/Art Gallery, rating 4.7, 2 hours); $28.56
  - 13:00 Tidepool Exploration Hub (A-SAN-22, Nature/Scenery/Park, rating 4.6, 3 hours); $38.36
- **2027-04-12**
  - flight RL 3647 San Diego 06:28 → Los Angeles 07:32 (RL); seats: Elias any, Luca window, Olga aisle, Kwame any; $717.84
  - hotel Los Angeles Central Suites 52 (H-LAX-69, 2.5★, rating 9.4) 2027-04-12 to 2027-04-15; family: Elias, Luca, Olga, Kwame; $326.40
- **2027-04-13** (6 h of visits)
  - 09:00 Verdant Hollow Exploration Trail (A-LAX-44, Nature/Scenery/Park, rating 4.5, 3 hours); $27.16
  - 19:00 Sunset Ridge Escape (A-LAX-30, Nature/Scenery/Park, rating 4.5, 3 hours); $24.14
- **2027-04-14** (6 h of visits)
  - day ticket AquaWings Ocean Quest (A-LAX-53, Theme Park/Amusement Park, rating 4.7, 6 hours); $64.64
- **2027-04-15**
  - flight DG 8706 Los Angeles 11:30 → Calgary 15:55 (DG); seats: Elias any, Luca window, Olga aisle, Kwame any; $356.76
  - hotel Calgary Grand Inn 38 (H-YYC-80, 3.0★, rating 9.2, Pinegate) 2027-04-15 to 2027-04-17; family: Elias, Luca, Olga, Kwame; $284.40
- **2027-04-16** (5 h of visits)
  - 08:30 Skyline Explorers Hub (A-YYC-10, Nature/Scenery/Park, rating 4.4, 3 hours); $25.44
  - 13:00 Legacy of the Warrior (A-YYC-128, Museum/Art Gallery, rating 4.5, 2 hours); $17.16
- **2027-04-17**
  - flight EZ 7832 Calgary 07:55 → Phoenix 11:09 (EZ); seats: Elias any, Luca window, Olga aisle, Kwame any; $935.16

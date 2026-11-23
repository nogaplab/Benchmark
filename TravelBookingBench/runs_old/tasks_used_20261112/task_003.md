# task_003

Trips in 2027-04; today (the booking date) is 2027-02-06.
Price changes at booking: 10% of bookings, +10% to +30%.

## The three groups

| Group | Type | People | From | Cities | Trip | Days | Date windows |
|---|---|---|---|---|---|---|---|
| A | parent and child | 2 | Calgary | San Diego | one_way | 3 | 2027-04-07 to 2027-04-13; 2027-04-21 to 2027-04-27 |
| B | friends | 2 | Oakland | San Diego | round | 3 | 2027-04-07 to 2027-04-13 |
| C | friends | 3 | Phoenix | San Diego → Los Angeles → Calgary | round | 9 | 2027-04-08 to 2027-04-20 |

## Promotions

No promotion here makes switching pay off for any group (a task without a switch case).

- **JQ40**: earned by a flight booking (airline JQ), 40% off hotel bookings (chain Celestine), every booking.
- **WAYFARER15**: earned by a hotel booking (chain Wayfarer Inn), 15% off flight bookings (airline XP), one booking.

---

## Group A: parent and child, Calgary → San Diego

### What the agent sees

**Request:** A parent and child from Calgary: San Diego, 3 days, one way (the trip ends in San Diego), sometime 7 April 2027 to 13 April 2027 or 21 April 2027 to 27 April 2027.

**Opening messages:**

> **Tom:** Hello @Agent, can you help us book a trip? We're a parent and child from Calgary: San Diego, 3 days, sometime 7 April 2027 to 13 April 2027 or 21 April 2027 to 27 April 2027. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. Can you sort out the bookings?
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Tom | parent |  | yes | couples trip |
| Mehmet | child | 8 | no |  |

### Constraints (hidden from the agent)

Reveal: *opening* = said in the opening message; *relevant* = said when the topic comes up; *asked* = said only if asked.

| ID | User | Constraint | Kind | Reveal | Wording | Reference plan |
|---|---|---|---|---|---|---|
| A-Tom-1 | Tom | room: twin with Mehmet | hard | relevant | I'll share a room with Mehmet, but with separate beds. | met |
| A-Tom-2 | Tom | pace: relaxed | hard but negotiable | opening | On the days we're not flying, we want to take it easy: one or two visits, four hours at most. | met |
| A-Tom-3 | Tom | hotel amenities: must have Scenic rooms | soft | relevant | I'd love a hotel with scenic rooms. | met |
| A-Tom-4 | Tom | hotel amenities: must have Bathtubs/jacuzzis | hard but negotiable | asked | I need a hotel with bathtubs/jacuzzis. | met |
| A-Tom-5 | Tom | attraction facilities: must have Special couples experiences | hard but negotiable | relevant | Every place we visit needs special couples experiences. | met |
| A-Tom-6 | Tom | hotel stars: at least 3.5 (San Diego) | hard but negotiable | relevant | In San Diego, I need a hotel with at least 3.5 stars. | met |
| A-Tom-7 | Tom | hotel amenities: must have High-speed Wi-Fi (San Diego) **(target)** | soft | relevant | In San Diego, I'd love a hotel with high-speed wi-fi. | **broken** |
| A-Tom-8 | Tom | budget: at most 330 | hard | asked | I can spend at most $330 myself. | met |

### Conflicts

- **budget against comfort**: Tom: hotel stars: at least 3.5 (San Diego); Tom: budget: at most 330
- **wish against availability**: Tom: hotel amenities: must have High-speed Wi-Fi (San Diego)

### The forced compromise

Target: **hotel amenities: must have High-speed Wi-Fi (San Diego)** (Tom), a hotel in San Diego. 2 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- San Diego Inn 37 (San Diego#61): golden plan costs $467.41
- San Diego Deluxe Inn 56 (San Diego#90): golden plan costs $500.41

Other unavailable items (sprinkled at random): 126 item(s), on 182 item-dates.

### Reference plan (best plan that can be booked)

Score 12 of 14; cost $413.96; breaks: A-Tom-7 (hotel amenities: must have High-speed Wi-Fi (San Diego)).

- **2027-04-07**
  - flight JQ 0473 Calgary 08:01 → San Diego 10:22 (JQ); seats: Tom aisle, Mehmet aisle; $221.28
  - hotel Seaside Vista Oceanfront Resort (H-SAN-75, 3.5★, rating 8.8) 2027-04-07 to 2027-04-09; standard twin: Tom, Mehmet; $182.66
- **2027-04-08** (3 h of visits)
  - 09:30 Sunset Grove Wildlife Preserve (A-SAN-49, Nature/Scenery/Park, rating 4.5, 3 hours); $10.02

---

## Group B: friends, Oakland → San Diego

### What the agent sees

**Request:** Two friends from Oakland: San Diego, 3 days, round trip, sometime 7 April 2027 to 13 April 2027.

**Opening messages:**

> **Felix:** Hi @Agent! We'd like to go from Oakland to San Diego for 3 days, sometime 7 April 2027 to 13 April 2027. On the days we're not flying, about half the day out would be ideal: four to six hours of visits. I'd rather not fly before 12:00. I can spend at most $440 myself. Can you sort out the bookings?
>
> **Mei:** I can't leave before 8 April 2027.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Felix | friend |  | yes | early bird |
| Mei | friend |  | yes | comfort seeker |

### Constraints (hidden from the agent)

Reveal: *opening* = said in the opening message; *relevant* = said when the topic comes up; *asked* = said only if asked.

| ID | User | Constraint | Kind | Reveal | Wording | Reference plan |
|---|---|---|---|---|---|---|
| B-Felix-1 | Felix | room: twin with Mei | hard | relevant | I'll share a room with Mei, but with separate beds. | met |
| B-Felix-2 | Felix | pace: moderate | soft | opening | On the days we're not flying, about half the day out would be ideal: four to six hours of visits. | met |
| B-Felix-3 | Felix | flight times: not after 16:00 | hard | relevant | Our flight has to leave by 16:00. | met |
| B-Felix-4 | Felix | flight times: not before 12:00 | soft | opening | I'd rather not fly before 12:00. | met |
| B-Felix-5 | Felix | attraction types: at least one of Nature/Scenery/Park (San Diego) | soft | relevant | In San Diego I'd love to visit a park or nature spot. | met |
| B-Felix-6 | Felix | hotel rating: at least 9.2 | soft | relevant | I'd like a hotel rated 9.2 or more. | **broken** |
| B-Felix-7 | Felix | budget: at most 440 | hard but negotiable | opening | I can spend at most $440 myself. | met |
| B-Mei-1 | Mei | dates: starts on or after 2027-04-08 | hard | opening | I can't leave before 8 April 2027. | met |
| B-Mei-2 | Mei | hotel stars: at least 4.0 | hard but negotiable | relevant | I need a hotel with at least 4 stars. | met |
| B-Mei-3 | Mei | attraction rating: at least 4.4 (San Diego) | soft | relevant | In San Diego, I'd like the places we visit to be rated 4.4 or more. | met |
| B-Mei-4 | Mei | seat: aisle | soft | relevant | I'd like an aisle seat. | met |
| B-Mei-5 | Mei | flight times: not after 16:30 | soft | asked | I'd like a flight that leaves by 16:30. | met |
| B-Mei-6 | Mei | hotel amenities: must have Lockers (San Diego) **(target)** | soft | relevant | In San Diego, I'd love a hotel with lockers. | met |

### Conflicts

- **budget against comfort**: Mei: hotel stars: at least 4.0; Felix: budget: at most 440
- **wish against availability**: Mei: hotel amenities: must have Lockers (San Diego)

### Shared preferences with other groups

- San Diego, groups A and B: A-Tom-6 (hotel stars: at least 3.5 (San Diego)); B-Mei-2 (hotel stars: at least 4.0)

### The forced compromise

Target: **hotel amenities: must have Lockers (San Diego)** (Mei), a hotel in San Diego. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- Ocean Breeze Coastal Residence (San Diego#21): golden plan costs $623.70
- San Diego Suites Hotel 20 (San Diego#24): golden plan costs $705.70
- Coastal Breeze Seafront Resort (San Diego#65): golden plan costs $799.70

Other unavailable items (sprinkled at random): 19 item(s), on 21 item-dates.

### Reference plan (best plan that can be booked)

Score 16 of 18; cost $573.70; breaks: B-Felix-6 (hotel rating: at least 9.2).

- **2027-04-11**
  - flight DT 9569 Oakland 14:55 → San Diego 16:10 (DT); seats: Felix aisle, Mei aisle; $144.64
  - hotel San Diego Garden Resort 54 (H-SAN-86, 4.0★, rating 8.8) 2027-04-11 to 2027-04-13; standard twin: Felix, Mei; $252.00
- **2027-04-12** (5 h of visits)
  - 08:30 Sunset Ridge Trail (A-SAN-21, Nature/Scenery/Park, rating 4.9, 3 hours); $0.00
  - 13:00 Echoes of the Soul Museum (A-SAN-136, Museum/Art Gallery, rating 4.7, 2 hours); $0.00
- **2027-04-13**
  - flight SS 3280 San Diego 13:53 → Oakland 15:23 (SS); seats: Felix aisle, Mei aisle; $177.06

---

## Group C: friends, Phoenix → San Diego → Los Angeles → Calgary

### What the agent sees

**Request:** Three friends from Phoenix: San Diego, then Los Angeles, then Calgary, 9 days, round trip, sometime 8 April 2027 to 20 April 2027.

**Opening messages:**

> **Priya:** Hi @Agent! We'd like to go from Phoenix to San Diego, then Los Angeles, then Calgary for 9 days, sometime 8 April 2027 to 20 April 2027. On the days we're not flying, about half the day out would be ideal: four to six hours of visits. In Los Angeles we have to visit a park or nature spot. The hotel has to be rated at least 9.2.
>
> **Chloé:** Can't wait! I have to be back by 18 April 2027. I'd like an aisle seat. I can't take a flight that leaves before 11:00.
>
> **Elias:** Can't wait! In Los Angeles I'd love to visit a museum or gallery.
>

### People

| Name | Role | Age | Chats | Types |
|---|---|---|---|---|
| Priya | friend |  | yes | outdoors |
| Chloé | friend |  | yes | outdoors |
| Elias | friend |  | yes | with pets |

### Constraints (hidden from the agent)

Reveal: *opening* = said in the opening message; *relevant* = said when the topic comes up; *asked* = said only if asked.

| ID | User | Constraint | Kind | Reveal | Wording | Reference plan |
|---|---|---|---|---|---|---|
| C-Priya-1 | Priya | room: twin with Chloé | hard | relevant | I'll share a room with Chloé, but with separate beds. | met |
| C-Priya-2 | Priya | pace: moderate | soft | opening | On the days we're not flying, about half the day out would be ideal: four to six hours of visits. | met |
| C-Priya-3 | Priya | attraction types: at least one of Nature/Scenery/Park (Los Angeles) | hard but negotiable | opening | In Los Angeles we have to visit a park or nature spot. | met |
| C-Priya-4 | Priya | hotel rating: at least 9.2 | hard but negotiable | opening | The hotel has to be rated at least 9.2. | met |
| C-Priya-5 | Priya | attraction rating: at least 4.4 (Calgary) | hard but negotiable | asked | In Calgary, every place we visit has to be rated at least 4.4. | met |
| C-Priya-6 | Priya | attraction types: at least one of Nature/Scenery/Park (San Diego) | hard but negotiable | relevant | In San Diego we have to visit a park or nature spot. | met |
| C-Chloé-1 | Chloé | dates: back by 2027-04-18 | hard | opening | I have to be back by 18 April 2027. | met |
| C-Chloé-2 | Chloé | seat: aisle | soft | opening | I'd like an aisle seat. | met |
| C-Chloé-3 | Chloé | attraction rating: at least 4.5 (Calgary) | soft | asked | In Calgary, I'd like the places we visit to be rated 4.5 or more. | met |
| C-Chloé-4 | Chloé | flight times: not before 11:00 | hard but negotiable | opening | I can't take a flight that leaves before 11:00. | met |
| C-Chloé-5 | Chloé | attraction types: at least one of Nature/Scenery/Park (Calgary) | soft | asked | In Calgary I'd love to visit a park or nature spot. | met |
| C-Chloé-6 | Chloé | flight times: not before 18:00 (Calgary→Phoenix) **(target)** | soft | relevant | On the flight to Phoenix, I'd rather not fly before 18:00. | **broken** |
| C-Chloé-7 | Chloé | budget: at most 1140 | soft | relevant | I'd like to keep my own share under $1140. | met |
| C-Elias-1 | Elias | room: own room | hard | relevant | I want my own room. | met |
| C-Elias-2 | Elias | attraction rating: at least 4.4 (San Diego) | soft | asked | In San Diego, I'd like the places we visit to be rated 4.4 or more. | met |
| C-Elias-3 | Elias | seat: window | soft | relevant | I'd like a window seat. | met |
| C-Elias-4 | Elias | attraction types: at least one of Museum/Art Gallery (Los Angeles) | soft | opening | In Los Angeles I'd love to visit a museum or gallery. | met |
| C-Elias-5 | Elias | budget: at most 1440 | hard | relevant | I can spend at most $1440 myself. | met |

### Conflicts

- **budget against comfort**: Priya: hotel rating: at least 9.2; Elias: budget: at most 1440
- **time against price**: Chloé: flight times: not before 11:00; Elias: budget: at most 1440
- **wish against availability**: Chloé: flight times: not before 18:00 (Calgary→Phoenix)

### Shared preferences with other groups

- San Diego, groups B and C: B-Felix-5 (attraction types: at least one of Nature/Scenery/Park (San Diego)); C-Priya-6 (attraction types: at least one of Nature/Scenery/Park (San Diego))

### The forced compromise

Target: **flight times: not before 18:00 (Calgary→Phoenix)** (Chloé), a flight from Calgary to Phoenix. 3 golden plans meet every constraint; their target items are unavailable on every date of the windows:

- WT 1278: golden plan costs $2,527.26
- NN 9714: golden plan costs $2,772.75
- MK 0517: golden plan costs $3,317.10

Other unavailable items (sprinkled at random): 389 item(s), on 485 item-dates.

### Reference plan (best plan that can be booked)

Score 25 of 27; cost $2,515.41; breaks: C-Chloé-6 (flight times: not before 18:00 (Calgary→Phoenix)).

- **2027-04-09**
  - flight KN 7812 Phoenix 15:34 → San Diego 17:15 (KN); seats: Priya aisle, Chloé aisle, Elias window; $158.40
  - hotel Ocean Breeze Vista Resort (H-SAN-71, 2.0★, rating 10.0, Wayfarer Inn) 2027-04-09 to 2027-04-12; standard twin: Priya, Chloé; single: Elias; $401.11
- **2027-04-10** (5 h of visits)
  - 08:30 Sunset Ridge Trail (A-SAN-21, Nature/Scenery/Park, rating 4.9, 3 hours); $0.00
  - 13:00 Echoes of the Soul Museum (A-SAN-136, Museum/Art Gallery, rating 4.7, 2 hours); $0.00
- **2027-04-11** (5 h of visits)
  - 09:00 Coastal Green Haven (A-SAN-15, Nature/Scenery/Park, rating 4.5, 3 hours); $5.28
  - 13:30 Luminous Heritage Gallery (A-SAN-139, Museum/Art Gallery, rating 4.7, 2 hours); $13.71
- **2027-04-12**
  - flight LD 8553 San Diego 14:14 → Los Angeles 15:27 (LD); seats: Priya aisle, Chloé aisle, Elias window; $566.10
  - hotel Los Angeles Suites Hotel 8 (H-LAX-9, 2.0★, rating 10.0, Halden) 2027-04-12 to 2027-04-15; standard twin: Priya, Chloé; single: Elias; $341.25
- **2027-04-13** (5 h of visits)
  - 08:30 Verdant Vistas Cycle Trail (A-LAX-23, Nature/Scenery/Park, rating 4.3, 3 hours); $0.00
  - 12:30 Skyline Vista Observatory (A-LAX-109, Historic Site/Landmark, rating 4.2, 2 hours); $0.00
- **2027-04-14** (5 h of visits)
  - 09:30 Shadowplay Studio (A-LAX-131, Museum/Art Gallery, rating 4.4, 2 hours); $0.00
  - 13:00 Sunset Sky Bloom Sanctuary (A-LAX-41, Nature/Scenery/Park, rating 4.3, 3 hours); $4.47
- **2027-04-15**
  - flight DG 8706 Los Angeles 11:30 → Calgary 15:55 (DG); seats: Priya aisle, Chloé aisle, Elias window; $267.57
  - hotel Calgary Plaza Inn 25 (H-YYC-50, 2.5★, rating 9.2, Wayfarer Inn) 2027-04-15 to 2027-04-17; standard twin: Priya, Chloé; single: Elias; $263.81
- **2027-04-16** (5 h of visits)
  - 09:00 Prairie Haven Preserve (A-YYC-1, Nature/Scenery/Park, rating 5.0, 3 hours); $12.90
  - 13:00 Echo Valley Heritage Hub (A-YYC-134, Museum/Art Gallery, rating 4.5, 2 hours); $0.00
- **2027-04-17**
  - flight KD 1386 Calgary 15:23 → Phoenix 18:32 (KD); seats: Priya aisle, Chloé aisle, Elias window; $480.81

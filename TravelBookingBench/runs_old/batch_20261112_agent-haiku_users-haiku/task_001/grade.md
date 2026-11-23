# Grading report: task_001

Run `task_001`. Successes and failures only; no points yet.

| Group | Complete trip | Constraints met | Hard broken | Negotiable broken (agreed) | Soft broken (agreed) | Target met | Travel problems | Spent (fees) | Reference cost |
|---|---|---|---|---|---|---|---|---|---|
| A | no | 15 of 19 | 1 | 1 (1) | 2 (1) | no | 0 | $2630.09 ($0.00) | $1627.30 |
| B | no | 3 of 15 | 3 | 1 (0) | 8 (1) | no | 0 | $1673.87 ($380.59) | $1779.23 |
| C | yes | 12 of 13 | 0 | 0 (0) | 1 (0) | no | 0 | $1287.44 ($0.00) | $1362.74 |

## Group A

**Not a complete trip:**
- the trip lasts 7 days, not 3

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| room family room with Amara, Ana, Luca | Hugo | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Hugo | soft | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| hotel amenities must have Gym | Hugo | soft | **yes** | no | yes |  |
| hotel amenities must have Premium bedding | Hugo | soft | **yes** | no | yes |  |
| attraction facilities must have Skip the line passes | Hugo | soft | **yes** | no | yes |  |
| attraction rating at least 4.4 (Bangalore) | Hugo | soft | **yes** | no | yes |  |
| hotel amenities must have Medical contacts (Bangalore) | Hugo | soft | **no** | yes | no | target |
| attraction types at least one of Historic Site/Landmark (Bangalore) | Amara | soft | **yes** | no | yes |  |
| attraction rating at least 4.5 (Bangalore) | Amara | negotiable | **yes** | no | yes |  |
| flight times not before 07:00 | Amara | hard | **yes** | no | yes |  |
| seat aisle | Amara | soft | **yes** | no | yes |  |
| budget at most 430 | Amara | negotiable | **no** | yes | yes | paid $483.25 |
| attraction rating at least 4.3 (Bangalore) | Ana | soft | **yes** | no | yes |  |
| seat window | Ana | soft | **yes** | no | yes |  |
| flight times not before 08:00 | Ana | soft | **yes** | no | yes |  |
| hotel stars at least 3.5 (Bangalore) | Ana | hard | **yes** | no | yes |  |
| room own room | Aisha | hard | **yes** | no | yes |  |
| flight times not before 10:00 | Aisha | soft | **yes** | no | yes |  |
| budget at most 710 | Aisha | hard | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it; paid $697.09 |

## Group B

**Not a complete trip:**
- flights [('Karachi', 'Abu Dhabi'), ('Abu Dhabi', 'Bangalore')] do not follow an allowed route [[('Sharjah', 'Karachi'), ('Karachi', 'Abu Dhabi'), ('Abu Dhabi', 'Bangalore')]]

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| room double with Fatima | Min-jun | hard | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| pace moderate (4-6 h of visits a day) | Min-jun | negotiable | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| attraction types at least one of Nature/Scenery/Park (Abu Dhabi) | Min-jun | soft | **yes** | no | yes |  |
| attraction rating at least 4.5 (Abu Dhabi) | Min-jun | soft | **yes** | no | yes |  |
| hotel rating at least 8.6 | Min-jun | soft | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| flight times not after 15:30 (Abu Dhabi→Bangalore) | Min-jun | soft | **no** | no | no | target |
| budget at most 980 | Min-jun | soft | **no** | yes | yes | counted as not met: the trip is not complete and nothing booked shows it; paid $836.93 |
| dates only window 2 | Fatima | hard | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| hotel amenities must have Bathtubs/jacuzzis | Fatima | soft | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| hotel amenities must have Scenic rooms | Fatima | soft | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| attraction facilities must have Sunset cruises | Fatima | soft | **no** | no | yes |  |
| flight times not before 07:30 | Fatima | hard | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| seat aisle | Fatima | soft | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it |
| attraction types at least one of Historic Site/Landmark (Bangalore) | Fatima | soft | **yes** | no | yes |  |
| budget at most 1010 | Fatima | soft | **no** | no | yes | counted as not met: the trip is not complete and nothing booked shows it; paid $836.93 |

## Group C

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| room double with Lars | Ingrid | hard | **yes** | no | yes |  |
| dates only window 2 | Ingrid | hard | **yes** | no | yes |  |
| cities must include Colombo | Ingrid | negotiable | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ingrid | soft | **yes** | no | yes |  |
| flight times not before 11:30 | Ingrid | hard | **yes** | no | yes |  |
| attraction types at least one of Historic Site/Landmark (Kuala Lumpur) | Ingrid | soft | **yes** | no | yes |  |
| attraction types at least one of Historic Site/Landmark (Bangalore) | Ingrid | soft | **yes** | no | yes |  |
| budget at most 1150 | Ingrid | hard | **yes** | no | yes | paid $643.72 |
| hotel rating at least 9.0 | Lars | soft | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Bangalore) | Lars | negotiable | **yes** | no | yes |  |
| attraction rating at least 4.4 (Colombo) | Lars | negotiable | **yes** | no | yes |  |
| seat aisle | Lars | soft | **yes** | no | yes |  |
| hotel stars at least 5.0 (Bangalore) | Lars | soft | **no** | no | no | target |

## To be scored later (counts for the whole run)

- Episode ended by: finish
- Attraction bookings tried outside opening hours: 0
- Invalid tool calls: 8
- Unavailable bookings met: 22
- Offers accepted / declined: 5 / 1
- Cancellations: 4
- Promo codes used: 2, of them earned by another group: 2; whose earning booking was later cancelled: 0
- Codes that stopped working (earning booking cancelled): none

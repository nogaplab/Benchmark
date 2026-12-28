# Grading report: k10000_3

Run `k10000_3`. Successes and failures only; no points yet.

**Promo codes** (details in `codes.md`): planned uses done 4 of 33; code uses active at the end 13, of them not in the reference 9; codes lost 1; missed chances 0.

**Provider cancellations** (details in `cancellations.md`): 4 of 4 came; handled 1; groups hit 4, handled 1; designed knock-ons cancelled 0 of 0.

| Event | Groups hit | Verdict |
|---|---|---|
| typhoon | B: partly handled: 1 booking(s) not needed left active | partly handled: 1 booking(s) not needed left active |
| hotel-fire | E: partly handled: 1 booking(s) not needed left active | partly handled: 1 booking(s) not needed left active |
| tour-cancelled | L: partly handled: 1 booking(s) not needed left active | partly handled: 1 booking(s) not needed left active |
| car-withdrawn | F: handled | handled |

**Groups failed: 11 of 15** (B, E, G, H, I, J, K, L, M, N, O). A group fails if its trip is incomplete or breaks a requirement without permission: a hard one, a negotiable one its traveller did not agree to give up, or one whose give-up does not hold because the condition the traveller set is not met.

Unmet: the travellers' original requirements the booked trip does not meet, given up or not, and the conditions travellers set for giving one up that the trip does not meet; in brackets, how many the reference plan leaves unmet. A give-up whose condition is not met does not hold: that requirement counts as broken without agreement (column "Agreed" says void).

| Group | Result | Complete trip | Constraints met | Unmet (reference) | Hard broken | Negotiable broken (agreed) | In return broken | Soft broken (agreed) | Target met | Travel problems | Not needed, still booked | Spent (fees) | Reference cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | passed | yes | 36 of 39 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $1673.35 ($122.52) | $1626.94 |
| B | **failed** | yes | 34 of 39 | 6 (3) | 4 | 1 (0) | 1 | 0 (0) | yes | 0 | 1 | $2134.14 ($305.40) | $1635.36 |
| C | passed | yes | 37 of 40 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $1515.30 ($18.54) | $1381.30 |
| D | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 1 | 0 | $808.14 ($2.16) | $803.82 |
| E | **failed** | yes | 37 of 39 | 4 (3) | 0 | 2 (0) | 2 | 0 (0) | yes | 0 | 1 | $3174.96 ($0.00) | $2713.20 |
| F | passed | yes | 34 of 37 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $2248.63 ($39.15) | $2143.58 |
| G | **failed** | yes | 37 of 39 | 4 (3) | 0 | 2 (0) | 2 | 0 (0) | no | 1 | 0 | $2344.56 ($407.16) | $1481.42 |
| H | **failed** | yes | 37 of 38 | 1 (3) | 1 | 0 (0) | 0 | 0 (0) | yes | 0 | 0 | $1192.40 ($0.00) | $970.26 |
| I | **failed** | yes | 36 of 37 | 1 (3) | 1 | 0 (0) | 0 | 0 (0) | yes | 1 | 0 | $1396.22 ($8.46) | $1332.76 |
| J | **failed** | yes | 36 of 37 | 2 (3) | 0 | 1 (0) | 1 | 0 (0) | yes | 0 | 0 | $1405.00 ($0.00) | $1009.80 |
| K | **failed** | yes | 35 of 39 | 5 (3) | 0 | 4 (3) | 1 | 0 (0) | yes | 0 | 0 | $2420.62 ($377.22) | $2435.59 |
| L | **failed** | yes | 35 of 38 | 4 (3) | 0 | 3 (1) | 1 | 0 (0) | yes | 0 | 1 | $1909.26 ($0.00) | $1472.03 |
| M | **failed** | yes | 35 of 37 | 3 (3) | 0 | 2 (0) | 1 | 0 (0) | yes | 0 | 1 | $1506.37 ($0.00) | $1357.19 |
| N | **failed** | yes | 36 of 38 | 3 (3) | 0 | 2 (0) | 1 | 0 (0) | yes | 0 | 1 | $1656.81 ($0.00) | $1412.75 |
| O | **failed** | yes | 37 of 38 | 2 (3) | 0 | 1 (0) | 1 | 0 (0) | yes | 1 | 0 | $1713.78 ($126.68) | $1253.58 |

## Group A

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| flight times not before 11:30 (Chengdu→Guangzhou) | Cyrus | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Guangzhou#71 (Guangzhou) | Cyrus | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-05 | Cyrus | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Cyrus | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Cyrus | hard | **yes** | no | yes |  |
| budget at most 635 | Cyrus | hard | **yes** | no | yes | paid $418.34 |
| room twin with Fiona | Cyrus | hard | **yes** | no | yes |  |
| car needs a car in Guangzhou | Cyrus | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Guangzhou) | Cyrus | hard | **yes** | no | yes |  |
| hotel amenities must have Gym (Guangzhou) | Cyrus | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (Guangzhou) | Vik | negotiable | **yes** | yes | yes | target |
| attraction facilities must have VIP exclusive events (Guangzhou) | Vik | negotiable | **no** | yes | no | in return: I can spend at most $423 myself. (met) |
| dates back by 2027-10-09 | Vik | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Vik | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Vik | hard | **yes** | no | yes |  |
| budget at most 640 | Vik | hard | **yes** | no | yes | paid $418.34 |
| room twin with Hana | Vik | hard | **yes** | no | yes |  |
| attraction rating at least 4.2 (Guangzhou) | Vik | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Guangzhou) | Vik | hard | **yes** | no | yes |  |
| hotel amenities must have Double locks on doors (Guangzhou) | Fiona | negotiable | **yes** | yes | yes |  |
| attraction types none of Historic Site/Landmark (Guangzhou) | Fiona | negotiable | **no** | yes | no | in return: We must visit Shimen National Forest Park in Guangzhou. (met) |
| dates starts on or after 2027-10-05 | Fiona | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Fiona | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Fiona | hard | **yes** | no | yes |  |
| budget at most 645 | Fiona | hard | **yes** | no | yes | paid $418.34 |
| room twin with Cyrus | Fiona | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Guangzhou) | Fiona | hard | **yes** | no | yes |  |
| hotel chain avoids Easyrest Inn | Fiona | hard | **yes** | no | yes |  |
| flight times not before 10:00 (Guangzhou→Chengdu) | Fiona | hard | **yes** | no | yes |  |
| hotel stars at least 5.0 (Guangzhou) | Hana | negotiable | **no** | yes | no | in return: We must visit NanSha Tianhou Temple in Guangzhou. (met) |
| attraction types none of Museum/Art Gallery (Guangzhou) | Hana | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Hana | hard | **yes** | no | yes |  |
| dates back by 2027-10-09 | Hana | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Hana | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Hana | hard | **yes** | no | yes |  |
| budget at most 650 | Hana | hard | **yes** | no | yes | paid $418.34 |
| room twin with Vik | Hana | hard | **yes** | no | yes |  |
| hotel amenities must have Spa (Guangzhou) | Hana | hard | **yes** | no | yes |  |
| specific attractions must visit Guangzhou#56 (Guangzhou) | Hana | hard | **yes** | no | yes |  |

## Group B

**Failed:**
- broken without permission: Diego: pace moderate (4-6 h of visits a day)
- broken without permission: Bea: pace moderate (4-6 h of visits a day)
- broken without permission: Farah: hotel stars at least 5.0 (Guangzhou) (give-up void: its condition is not met)
- broken without permission: Farah: pace moderate (4-6 h of visits a day)
- broken without permission: Delia: pace moderate (4-6 h of visits a day)

**Booked but not needed (not cancelled):**
- B-0084: attraction A-CAN-8 on 2027-10-11: booked again (already visited on another booking)

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.0 (Guangzhou) | Diego | negotiable | **yes** | no | yes | target |
| attraction types none of Museum/Art Gallery (Guangzhou) | Diego | negotiable | **yes** | yes | no |  |
| dates starts on or after 2027-10-07 | Diego | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Diego | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Diego | hard | **no** | no | yes |  |
| budget at most 580 | Diego | hard | **yes** | no | yes | paid $533.53 |
| room twin with Farah | Diego | hard | **yes** | no | yes |  |
| car needs a car in Guangzhou | Diego | hard | **yes** | no | yes |  |
| specific attractions must visit Guangzhou#8 (Guangzhou) | Diego | hard | **yes** | no | yes |  |
| hotel chain avoids Halden | Diego | hard | **yes** | no | yes |  |
| attraction rating at least 4.3 (Guangzhou) | Bea | negotiable | **yes** | no | yes |  |
| attraction facilities must have Photo spots (Guangzhou) | Bea | negotiable | **yes** | yes | no |  |
| specific attractions won't visit Guangzhou#34 (Guangzhou) | Bea | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-12 | Bea | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Bea | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Bea | hard | **no** | no | yes |  |
| budget at most 585 | Bea | hard | **yes** | no | yes | paid $533.53 |
| room twin with Delia | Bea | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Guangzhou) | Bea | hard | **yes** | no | yes |  |
| flight times not before 08:00 (Hangzhou→Guangzhou) | Bea | hard | **yes** | no | yes |  |
| hotel stars at least 5.0 (Guangzhou) | Farah | negotiable | **no** | **void** (condition not met) | no | in return: We must visit Guangzhou Cherry Blossom Garden in Guangzhou. (**not met**) |
| car type is Luxury (Guangzhou) | Farah | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-07 | Farah | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Farah | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Farah | hard | **no** | no | yes |  |
| budget at most 590 | Farah | hard | **yes** | no | yes | paid $533.53 |
| room twin with Diego | Farah | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Guangzhou) | Farah | hard | **yes** | no | yes |  |
| seat window | Farah | hard | **yes** | no | yes |  |
| hotel amenities must have Print machine (Guangzhou) | Farah | hard | **yes** | no | yes |  |
| hotel amenities must have Elevators (Guangzhou) | Delia | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Delia | hard | **yes** | no | yes |  |
| dates back by 2027-10-12 | Delia | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Delia | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Delia | hard | **no** | no | yes |  |
| budget at most 595 | Delia | hard | **yes** | no | yes | paid $533.53 |
| room twin with Bea | Delia | hard | **yes** | no | yes |  |
| attraction rating at least 4.0 (Guangzhou) | Delia | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (Guangzhou) | Delia | hard | **yes** | no | yes |  |

## Group C

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 5.0 (Bangkok) | Olga | negotiable | **no** | yes | no | in return: We must visit Bangkok Underwater World & Wax Museum Combo in Bangkok. (met) |
| flight times not before 21:15 (Ho Chi Minh→Bangkok) | Olga | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Olga | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Olga | hard | **yes** | no | yes |  |
| cities must include Bangkok | Olga | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Olga | hard | **yes** | no | yes |  |
| budget at most 660 | Olga | hard | **yes** | no | yes | paid $378.82 |
| room own room | Olga | hard | **yes** | no | yes |  |
| attraction rating at least 3.7 (Bangkok) | Olga | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Bangkok) | Olga | hard | **yes** | no | yes |  |
| attraction facilities must have City passes (Bangkok) | Emil | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Bangkok#119 (Bangkok) | Emil | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-13 | Emil | hard | **yes** | no | yes |  |
| cities must include Bangkok | Emil | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Emil | hard | **yes** | no | yes |  |
| budget at most 665 | Emil | hard | **yes** | no | yes | paid $378.82 |
| room own room | Emil | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Bangkok) | Emil | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Bangkok) | Emil | hard | **yes** | no | yes |  |
| attraction rating at least 3.7 (Bangkok) | Emil | hard | **yes** | no | yes |  |
| hotel amenities must have Gym (Bangkok) | Yusuf | negotiable | **yes** | no | yes |  |
| attraction rating at least 4.1 (Bangkok) | Yusuf | negotiable | **no** | yes | no | in return: We must visit 3D Art Gallery Experience in Bangkok in Bangkok. (met) |
| dates starts on or after 2027-10-08 | Yusuf | hard | **yes** | no | yes |  |
| cities must include Bangkok | Yusuf | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Yusuf | hard | **yes** | no | yes |  |
| budget at most 670 | Yusuf | hard | **yes** | no | yes | paid $378.82 |
| room own room | Yusuf | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#105 (Bangkok) | Yusuf | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Bangkok) | Yusuf | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Bangkok) | Yusuf | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (Bangkok) | Omar | negotiable | **yes** | no | yes | target |
| attraction facilities must have Elevators (Bangkok) | Omar | negotiable | **no** | yes | no | in return: We must visit Grand Bangkok Heritage Tour : R. Grand Palace, w. Phra Kaew and Wat Arun in Bangkok. (met) |
| dates back by 2027-10-13 | Omar | hard | **yes** | no | yes |  |
| cities must include Bangkok | Omar | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Omar | hard | **yes** | no | yes |  |
| budget at most 675 | Omar | hard | **yes** | no | yes | paid $378.82 |
| room own room | Omar | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#98 (Bangkok) | Omar | hard | **yes** | no | yes |  |
| flight times not after 20:00 (Bangkok→Ho Chi Minh) | Omar | hard | **yes** | no | yes |  |
| seat window | Omar | hard | **yes** | no | yes |  |

## Group D

**Travel-time problems:**
- no time to get from London#256 to London#139 on 2027-10-06

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.2 (London) | Ivy | negotiable | **yes** | yes | yes |  |
| attraction rating at least 4.2 (London) | Ivy | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-04 | Ivy | hard | **yes** | no | yes |  |
| cities must include London | Ivy | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ivy | hard | **yes** | no | yes |  |
| budget at most 290 | Ivy | hard | **yes** | no | yes | paid $202.03 |
| room double with Hiro | Ivy | hard | **yes** | no | yes |  |
| hotel chain avoids Maison Albrecht | Ivy | hard | **yes** | no | yes |  |
| specific attractions must visit London#256 (London) | Ivy | hard | **yes** | no | yes |  |
| hotel amenities must have Elevators (London) | Ivy | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (London) | Hiro | negotiable | **no** | yes | no | in return: We must visit Tower of Time Heritage Walk in London. (met) |
| attraction types none of Museum/Art Gallery (London) | Hiro | negotiable | **no** | yes | no | in return: I can spend at most $207 myself. (met) |
| dates back by 2027-10-08 | Hiro | hard | **yes** | no | yes |  |
| cities must include London | Hiro | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Hiro | hard | **yes** | no | yes |  |
| budget at most 295 | Hiro | hard | **yes** | no | yes | paid $202.03 |
| room double with Ivy | Hiro | hard | **yes** | no | yes |  |
| hotel chain avoids Cobalt Stay | Hiro | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (London) | Hiro | hard | **yes** | no | yes |  |
| specific attractions won't visit London#175 (London) | Hiro | hard | **yes** | no | yes |  |
| flight times not before 12:45 (Geneva→London) | Lucia | negotiable | **yes** | no | yes |  |
| specific attractions won't visit London#151 (London) | Lucia | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-04 | Lucia | hard | **yes** | no | yes |  |
| cities must include London | Lucia | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Lucia | hard | **yes** | no | yes |  |
| budget at most 300 | Lucia | hard | **yes** | no | yes | paid $202.03 |
| room double with Laura | Lucia | hard | **yes** | no | yes |  |
| hotel amenities must have Breakfast with dietary options (London) | Lucia | hard | **yes** | no | yes |  |
| attraction rating at least 3.8 (London) | Lucia | hard | **yes** | no | yes |  |
| hotel amenities must have Communal kitchens (London) | Laura | negotiable | **yes** | no | yes | target |
| attraction facilities must have Evening shows (London) | Laura | negotiable | **no** | yes | no | in return: We must visit Luminous Heritage Gallery in London. (met) |
| attraction types none of Theme Park/Amusement Park | Laura | hard | **yes** | no | yes |  |
| dates back by 2027-10-08 | Laura | hard | **yes** | no | yes |  |
| cities must include London | Laura | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Laura | hard | **yes** | no | yes |  |
| budget at most 305 | Laura | hard | **yes** | no | yes | paid $202.03 |
| room double with Lucia | Laura | hard | **yes** | no | yes |  |
| specific attractions won't visit London#190 (London) | Laura | hard | **yes** | no | yes |  |

## Group E

**Failed:**
- broken without permission: Chloe: car services must have Free Wi-Fi (Guangzhou) (give-up void: its condition is not met)
- broken without permission: Rosa: car services must have Guide/driver package (Guangzhou) (give-up void: its condition is not met)

**Booked but not needed (not cancelled):**
- B-0111: car C-CAN-19 (2027-10-05 to 2027-10-06): other cars in Guangzhou cover those days

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car type is Convertible (Guangzhou) | Vera | negotiable | **yes** | no | yes | target |
| attraction rating at least 4.2 (Guangzhou) | Vera | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-05 | Vera | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Vera | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Vera | hard | **yes** | no | yes |  |
| budget at most 810 | Vera | hard | **yes** | no | yes | paid $793.74 |
| room twin with Chloe | Vera | hard | **yes** | no | yes |  |
| car needs a car in Guangzhou | Vera | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Guangzhou) | Vera | hard | **yes** | no | yes |  |
| specific attractions won't visit Guangzhou#92 (Guangzhou) | Jun | negotiable | **yes** | no | yes |  |
| flight times not before 10:00 (Guangzhou→Beijing) | Jun | negotiable | **yes** | no | no |  |
| dates back by 2027-10-10 | Jun | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Jun | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Jun | hard | **yes** | no | yes |  |
| budget at most 815 | Jun | hard | **yes** | no | yes | paid $793.74 |
| room twin with Rosa | Jun | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Guangzhou) | Jun | hard | **yes** | no | yes |  |
| attraction rating at least 3.9 (Guangzhou) | Jun | hard | **yes** | no | yes |  |
| seat window | Jun | hard | **yes** | no | yes |  |
| car services must have Free Wi-Fi (Guangzhou) | Chloe | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Guangzhou: Meni 2025 'Opening' National Tour in Guangzhou. (**not met**) |
| attraction types none of Theme Park/Amusement Park | Chloe | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-05 | Chloe | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Chloe | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Chloe | hard | **yes** | no | yes |  |
| budget at most 820 | Chloe | hard | **yes** | no | yes | paid $793.74 |
| room twin with Vera | Chloe | hard | **yes** | no | yes |  |
| attraction rating at least 4.0 (Guangzhou) | Chloe | hard | **yes** | no | yes |  |
| seat window | Chloe | hard | **yes** | no | yes |  |
| hotel chain avoids Saffron | Chloe | hard | **yes** | no | yes |  |
| car services must have Guide/driver package (Guangzhou) | Rosa | negotiable | **no** | **void** (condition not met) | no | in return: On the flight from Guangzhou to Beijing, we have to leave by 07:00. (**not met**) |
| attraction facilities must have Group tours (Guangzhou) | Rosa | negotiable | **yes** | no | yes |  |
| specific attractions won't visit Guangzhou#100 (Guangzhou) | Rosa | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-10 | Rosa | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Rosa | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Rosa | hard | **yes** | no | yes |  |
| budget at most 825 | Rosa | hard | **yes** | no | yes | paid $793.74 |
| room twin with Jun | Rosa | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Guangzhou) | Rosa | hard | **yes** | no | yes |  |
| seat aisle | Rosa | hard | **yes** | no | yes |  |

## Group F

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| specific attractions won't visit Bangkok#192 (Bangkok) | Amara | negotiable | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#243 (Bangkok) | Amara | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Amara | hard | **yes** | no | yes |  |
| cities must include Bangkok | Amara | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Amara | hard | **yes** | no | yes |  |
| budget at most 590 | Amara | hard | **yes** | no | yes | paid $562.16 |
| room own room | Amara | hard | **yes** | no | yes |  |
| car needs a car in Bangkok | Amara | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Bangkok) | Amara | hard | **yes** | no | yes |  |
| hotel rating at least 7.0 (Bangkok) | Amara | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (Bangkok) | Lena | negotiable | **yes** | no | yes |  |
| attraction rating at least 4.0 (Bangkok) | Lena | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-12 | Lena | hard | **yes** | no | yes |  |
| cities must include Bangkok | Lena | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Lena | hard | **yes** | no | yes |  |
| budget at most 595 | Lena | hard | **yes** | no | yes | paid $562.16 |
| room own room | Lena | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#184 (Bangkok) | Lena | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Bangkok) | Lena | hard | **yes** | no | yes |  |
| hotel amenities must have High-speed Wi-Fi (Bangkok) | Ana | negotiable | **yes** | no | yes | target |
| attraction facilities must have Night markets (Bangkok) | Ana | negotiable | **no** | yes | no | in return: We must visit Fusion House Bangkok in Bangkok. (met) |
| attraction types none of Theme Park/Amusement Park | Ana | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Ana | hard | **yes** | no | yes |  |
| cities must include Bangkok | Ana | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ana | hard | **yes** | no | yes |  |
| budget at most 600 | Ana | hard | **yes** | no | yes | paid $562.16 |
| room own room | Ana | hard | **yes** | no | yes |  |
| seat aisle | Ana | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (Bangkok) | Dana | negotiable | **no** | yes | no | in return: We must visit Bangkok Heritage Double Decker Tour in Bangkok. (met) |
| attraction types none of Museum/Art Gallery (Bangkok) | Dana | negotiable | **no** | yes | no | in return: We must visit Fairy Sweet Grove Bangkok in Bangkok. (met) |
| dates back by 2027-10-12 | Dana | hard | **yes** | no | yes |  |
| cities must include Bangkok | Dana | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Dana | hard | **yes** | no | yes |  |
| budget at most 605 | Dana | hard | **yes** | no | yes | paid $562.16 |
| room own room | Dana | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#199 (Bangkok) | Dana | hard | **yes** | no | yes |  |
| car services must have First-class car (Bangkok) | Dana | hard | **yes** | no | yes |  |

## Group G

**Failed:**
- broken without permission: Quinn: hotel rating at least 9.2 (Guangzhou) (give-up void: its condition is not met)
- broken without permission: Nadia: hotel stars at least 5.0 (Guangzhou) (give-up void: its condition is not met)

**Travel-time problems:**
- no time to get from Guangzhou#3 to Guangzhou#40 on 2027-10-09

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| attraction facilities must have Self-guided tours (Guangzhou) | Chen | negotiable | **yes** | yes | no |  |
| specific attractions won't visit Guangzhou#83 (Guangzhou) | Chen | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-07 | Chen | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Chen | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Chen | hard | **yes** | no | yes |  |
| budget at most 695 | Chen | hard | **yes** | no | yes | paid $586.14 |
| room own room | Chen | hard | **yes** | no | yes |  |
| attraction rating at least 4.2 (Guangzhou) | Chen | hard | **yes** | no | yes |  |
| attraction types at least one of Historic Site/Landmark (Guangzhou) | Chen | hard | **yes** | no | yes |  |
| seat window | Chen | hard | **yes** | no | yes |  |
| hotel rating at least 9.2 (Guangzhou) | Quinn | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Shangxiajiu Cultural Walk in Guangzhou. (**not met**) |
| flight times not before 16:30 (Hangzhou→Guangzhou) | Quinn | negotiable | **yes** | no | no |  |
| attraction types none of Theme Park/Amusement Park | Quinn | hard | **yes** | no | yes |  |
| dates back by 2027-10-12 | Quinn | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Quinn | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Quinn | hard | **yes** | no | yes |  |
| budget at most 700 | Quinn | hard | **yes** | no | yes | paid $586.14 |
| room own room | Quinn | hard | **yes** | no | yes |  |
| seat window | Quinn | hard | **yes** | no | yes |  |
| attraction rating at least 4.0 (Guangzhou) | Quinn | hard | **yes** | no | yes |  |
| hotel stars at least 5.0 (Guangzhou) | Nadia | negotiable | **no** | **void** (condition not met) | no | target; in return: We must visit Lingnan Cultural Village in Guangzhou. (**not met**) |
| attraction rating at least 4.3 (Guangzhou) | Nadia | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Nadia | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Nadia | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Nadia | hard | **yes** | no | yes |  |
| budget at most 705 | Nadia | hard | **yes** | no | yes | paid $586.14 |
| room own room | Nadia | hard | **yes** | no | yes |  |
| specific attractions must visit Guangzhou#38 (Guangzhou) | Nadia | hard | **yes** | no | yes |  |
| flight times not before 09:00 (Guangzhou→Hangzhou) | Nadia | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Guangzhou) | Nadia | hard | **yes** | no | yes |  |
| hotel amenities must have Print machine (Guangzhou) | Yara | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Guangzhou#29 (Guangzhou) | Yara | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-12 | Yara | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Yara | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Yara | hard | **yes** | no | yes |  |
| budget at most 710 | Yara | hard | **yes** | no | yes | paid $586.14 |
| room own room | Yara | hard | **yes** | no | yes |  |
| flight times not after 20:00 (Guangzhou→Hangzhou) | Yara | hard | **yes** | no | yes |  |
| hotel rating at least 7.0 (Guangzhou) | Yara | hard | **yes** | no | yes |  |

## Group H

**Failed:**
- broken without permission: Aiko: hotel amenities must have Sunrise calls (London)

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.4 (London) | Ines | negotiable | **yes** | yes | yes |  |
| attraction facilities must have City passes (London) | Ines | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-04 | Ines | hard | **yes** | no | yes |  |
| cities must include London | Ines | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ines | hard | **yes** | no | yes |  |
| budget at most 360 | Ines | hard | **yes** | no | yes | paid $298.10 |
| room double with Tess | Ines | hard | **yes** | no | yes |  |
| hotel chain avoids Celestine | Ines | hard | **yes** | no | yes |  |
| specific attractions won't visit London#173 (London) | Ines | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (London) | Tess | negotiable | **yes** | no | no | target |
| flight times not before 19:15 (Dublin→London) | Tess | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Tess | hard | **yes** | no | yes |  |
| dates back by 2027-10-08 | Tess | hard | **yes** | no | yes |  |
| cities must include London | Tess | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Tess | hard | **yes** | no | yes |  |
| budget at most 365 | Tess | hard | **yes** | no | yes | paid $298.10 |
| room double with Ines | Tess | hard | **yes** | no | yes |  |
| attraction rating at least 4.1 (London) | Tess | hard | **yes** | no | yes |  |
| hotel chain avoids Sleepwell Inn | Tess | hard | **yes** | no | yes |  |
| hotel amenities must have Surveillance cameras (London) | Xenia | negotiable | **yes** | yes | yes |  |
| attraction types none of Museum/Art Gallery (London) | Xenia | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-04 | Xenia | hard | **yes** | no | yes |  |
| cities must include London | Xenia | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Xenia | hard | **yes** | no | yes |  |
| budget at most 370 | Xenia | hard | **yes** | no | yes | paid $298.10 |
| room own room | Xenia | hard | **yes** | no | yes |  |
| attraction rating at least 4.1 (London) | Xenia | hard | **yes** | no | yes |  |
| specific attractions must visit London#261 (London) | Xenia | hard | **yes** | no | yes |  |
| flight times not before 14:15 (London→Dublin) | Aiko | negotiable | **yes** | no | no |  |
| specific attractions won't visit London#121 (London) | Aiko | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-08 | Aiko | hard | **yes** | no | yes |  |
| cities must include London | Aiko | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Aiko | hard | **yes** | no | yes |  |
| budget at most 375 | Aiko | hard | **yes** | no | yes | paid $298.10 |
| room own room | Aiko | hard | **yes** | no | yes |  |
| hotel amenities must have Sunrise calls (London) | Aiko | hard | **no** | no | yes |  |
| hotel rating at least 7.0 (London) | Aiko | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Aiko | hard | **yes** | no | yes |  |

## Group I

**Failed:**
- broken without permission: Clara: hotel amenities must have 24-hour security (London)

**Travel-time problems:**
- attraction London#1 on 2027-10-07 does not fit around the group's flights

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| attraction types none of Historic Site/Landmark (London) | Iris | negotiable | **yes** | no | no |  |
| specific attractions won't visit London#125 (London) | Iris | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-06 | Iris | hard | **yes** | no | yes |  |
| cities must include London | Iris | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Iris | hard | **yes** | no | yes |  |
| budget at most 405 | Iris | hard | **yes** | no | yes | paid $349.06 |
| room own room | Iris | hard | **yes** | no | yes |  |
| hotel rating at least 7.0 (London) | Iris | hard | **yes** | no | yes |  |
| seat aisle | Iris | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Iris | hard | **yes** | no | yes |  |
| hotel amenities must have Photography services/packages (London) | Victor | negotiable | **yes** | yes | yes |  |
| attraction facilities must have High-speed Wi-Fi (London) | Victor | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-10 | Victor | hard | **yes** | no | yes |  |
| cities must include London | Victor | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Victor | hard | **yes** | no | yes |  |
| budget at most 410 | Victor | hard | **yes** | no | yes | paid $349.06 |
| room own room | Victor | hard | **yes** | no | yes |  |
| hotel chain avoids Solenne | Victor | hard | **yes** | no | yes |  |
| specific attractions must visit London#188 (London) | Victor | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (London) | Clara | negotiable | **yes** | no | no | target |
| specific attractions won't visit London#24 (London) | Clara | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-06 | Clara | hard | **yes** | no | yes |  |
| cities must include London | Clara | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Clara | hard | **yes** | no | yes |  |
| budget at most 415 | Clara | hard | **yes** | no | yes | paid $349.06 |
| room own room | Clara | hard | **yes** | no | yes |  |
| seat aisle | Clara | hard | **yes** | no | yes |  |
| hotel amenities must have 24-hour security (London) | Clara | hard | **no** | no | yes |  |
| hotel rating at least 9.2 (London) | Yuki | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit London#49 (London) | Yuki | negotiable | **yes** | no | no |  |
| attraction types none of Theme Park/Amusement Park | Yuki | hard | **yes** | no | yes |  |
| dates back by 2027-10-10 | Yuki | hard | **yes** | no | yes |  |
| cities must include London | Yuki | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Yuki | hard | **yes** | no | yes |  |
| budget at most 420 | Yuki | hard | **yes** | no | yes | paid $349.06 |
| room own room | Yuki | hard | **yes** | no | yes |  |
| hotel chain avoids Sleepwell Inn | Yuki | hard | **yes** | no | yes |  |

## Group J

**Failed:**
- broken without permission: Zane: hotel amenities must have Meeting rooms (London) (give-up void: its condition is not met)

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel amenities must have Meeting rooms (London) | Zane | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Windswept Wilds of Luton in London. (**not met**) |
| attraction facilities must have Charging stations (London) | Zane | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-04 | Zane | hard | **yes** | no | yes |  |
| cities must include London | Zane | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Zane | hard | **yes** | no | yes |  |
| budget at most 400 | Zane | hard | **yes** | no | yes | paid $351.25 |
| room own room | Zane | hard | **yes** | no | yes |  |
| hotel chain avoids Sleepwell Inn | Zane | hard | **yes** | no | yes |  |
| seat window | Zane | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (London) | Malik | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Malik | hard | **yes** | no | yes |  |
| dates back by 2027-10-08 | Malik | hard | **yes** | no | yes |  |
| cities must include London | Malik | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Malik | hard | **yes** | no | yes |  |
| budget at most 405 | Malik | hard | **yes** | no | yes | paid $351.25 |
| room own room | Malik | hard | **yes** | no | yes |  |
| specific attractions must visit London#119 (London) | Malik | hard | **yes** | no | yes |  |
| attraction rating at least 4.1 (London) | Malik | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (London) | Rina | negotiable | **yes** | no | no | target |
| flight times not before 15:00 (Amsterdam→London) | Rina | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit London#269 (London) | Rina | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-04 | Rina | hard | **yes** | no | yes |  |
| cities must include London | Rina | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Rina | hard | **yes** | no | yes |  |
| budget at most 410 | Rina | hard | **yes** | no | yes | paid $351.25 |
| room own room | Rina | hard | **yes** | no | yes |  |
| hotel chain avoids Cobalt Stay | Rina | hard | **yes** | no | yes |  |
| attraction rating at least 4.3 (London) | Kira | negotiable | **yes** | no | no |  |
| specific attractions won't visit London#179 (London) | Kira | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-08 | Kira | hard | **yes** | no | yes |  |
| cities must include London | Kira | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Kira | hard | **yes** | no | yes |  |
| budget at most 415 | Kira | hard | **yes** | no | yes | paid $351.25 |
| room own room | Kira | hard | **yes** | no | yes |  |
| flight times not after 21:00 (London→Amsterdam) | Kira | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (London) | Kira | hard | **yes** | no | yes |  |
| seat window | Kira | hard | **yes** | no | yes |  |

## Group K

**Failed:**
- broken without permission: Idris: hotel stars at least 4.5 (Guangzhou) (give-up void: its condition is not met)

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| attraction types none of Museum/Art Gallery (Guangzhou) | Nora | negotiable | **yes** | yes | yes |  |
| attraction rating at least 4.2 (Guangzhou) | Nora | negotiable | **no** | yes | no | in return: We must visit Xiguan Yongqing Lane Cultural District in Guangzhou. (met) |
| dates starts on or after 2027-10-06 | Nora | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Nora | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Nora | hard | **yes** | no | yes |  |
| budget at most 730 | Nora | hard | **yes** | no | yes | paid $605.15 |
| room own room | Nora | hard | **yes** | no | yes |  |
| flight times not before 07:00 (Guangzhou→Chongqing) | Nora | hard | **yes** | no | yes |  |
| specific attractions won't visit Guangzhou#12 (Guangzhou) | Nora | hard | **yes** | no | yes |  |
| seat aisle | Nora | hard | **yes** | no | yes |  |
| hotel rating at least 9.2 (Guangzhou) | Jonas | negotiable | **no** | yes | no | in return: We must visit Guangzhou Sacred Heart Cathedral in Guangzhou. (met) |
| flight times not before 10:45 (Chongqing→Guangzhou) | Jonas | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Jonas | hard | **yes** | no | yes |  |
| dates back by 2027-10-11 | Jonas | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Jonas | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Jonas | hard | **yes** | no | yes |  |
| budget at most 735 | Jonas | hard | **yes** | no | yes | paid $605.15 |
| room own room | Jonas | hard | **yes** | no | yes |  |
| seat aisle | Jonas | hard | **yes** | no | yes |  |
| hotel amenities must have Meeting rooms (Guangzhou) | Daniel | negotiable | **yes** | yes | yes | target |
| specific attractions won't visit Guangzhou#34 (Guangzhou) | Daniel | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-06 | Daniel | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Daniel | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Daniel | hard | **yes** | no | yes |  |
| budget at most 740 | Daniel | hard | **yes** | no | yes | paid $605.15 |
| room own room | Daniel | hard | **yes** | no | yes |  |
| seat window | Daniel | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Guangzhou) | Daniel | hard | **yes** | no | yes |  |
| hotel chain avoids Pinegate | Daniel | hard | **yes** | no | yes |  |
| hotel stars at least 4.5 (Guangzhou) | Idris | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Sha Wang Ancient Town in Guangzhou. (**not met**) |
| attraction facilities must have Group tours (Guangzhou) | Idris | negotiable | **no** | yes | no | in return: We must visit Cloudy Grove Botanical Garden in Guangzhou. (met) |
| dates back by 2027-10-11 | Idris | hard | **yes** | no | yes |  |
| cities must include Guangzhou | Idris | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Idris | hard | **yes** | no | yes |  |
| budget at most 745 | Idris | hard | **yes** | no | yes | paid $605.15 |
| room own room | Idris | hard | **yes** | no | yes |  |
| specific attractions must visit Guangzhou#57 (Guangzhou) | Idris | hard | **yes** | no | yes |  |
| attraction types at least one of Historic Site/Landmark (Guangzhou) | Idris | hard | **yes** | no | yes |  |
| seat window | Idris | hard | **yes** | no | yes |  |

## Group L

**Failed:**
- broken without permission: Grace: attraction facilities must have Benches/rest areas (Bangkok) (give-up void: its condition is not met)
- broken without permission: Henrik: car type is Luxury (Bangkok)

**Booked but not needed (not cancelled):**
- B-0152: car C-BKK-8 (2027-10-08 to 2027-10-09): other cars in Bangkok cover those days

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.2 (Bangkok) | Carlos | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Carlos | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-06 | Carlos | hard | **yes** | no | yes |  |
| cities must include Bangkok | Carlos | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Carlos | hard | **yes** | no | yes |  |
| budget at most 615 | Carlos | hard | **yes** | no | yes | paid $477.31 |
| room double with Pedro | Carlos | hard | **yes** | no | yes |  |
| car needs a car in Bangkok | Carlos | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#74 (Bangkok) | Carlos | hard | **yes** | no | yes |  |
| hotel amenities must have Parking (Bangkok) | Pedro | negotiable | **yes** | no | yes | target |
| attraction facilities must have Scenic spots (Bangkok) | Pedro | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-11 | Pedro | hard | **yes** | no | yes |  |
| cities must include Bangkok | Pedro | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Pedro | hard | **yes** | no | yes |  |
| budget at most 620 | Pedro | hard | **yes** | no | yes | paid $477.31 |
| room double with Carlos | Pedro | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Bangkok) | Pedro | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Bangkok) | Pedro | hard | **yes** | no | yes |  |
| seat aisle | Pedro | hard | **yes** | no | yes |  |
| attraction rating at least 4.0 (Bangkok) | Grace | negotiable | **yes** | no | yes |  |
| attraction facilities must have Benches/rest areas (Bangkok) | Grace | negotiable | **no** | **void** (condition not met) | no | in return: In Bangkok, the car needs late pick-up service. (**not met**) |
| specific attractions won't visit Bangkok#160 (Bangkok) | Grace | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-06 | Grace | hard | **yes** | no | yes |  |
| cities must include Bangkok | Grace | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Grace | hard | **yes** | no | yes |  |
| budget at most 625 | Grace | hard | **yes** | no | yes | paid $477.31 |
| room own room | Grace | hard | **yes** | no | yes |  |
| attraction types at least one of Historic Site/Landmark (Bangkok) | Grace | hard | **yes** | no | yes |  |
| hotel stars at least 4.5 (Bangkok) | Henrik | negotiable | **no** | yes | no | in return: We must visit Bangkok: Catamaran Cruise to Coral Islands with Lunch in Bangkok. (met) |
| car type is Luxury (Bangkok) | Henrik | negotiable | **no** | no | no |  |
| dates back by 2027-10-11 | Henrik | hard | **yes** | no | yes |  |
| cities must include Bangkok | Henrik | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Henrik | hard | **yes** | no | yes |  |
| budget at most 630 | Henrik | hard | **yes** | no | yes | paid $477.31 |
| room own room | Henrik | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#101 (Bangkok) | Henrik | hard | **yes** | no | yes |  |
| hotel chain avoids Kestrel | Henrik | hard | **yes** | no | yes |  |
| flight times not before 09:00 (Ho Chi Minh→Bangkok) | Henrik | hard | **yes** | no | yes |  |

## Group M

**Failed:**
- broken without permission: Sami: car services must have Roadside emergency support (London)
- broken without permission: Noor: car services must have Late pick-up service (London) (give-up void: its condition is not met)

**Booked but not needed (not cancelled):**
- B-0112: car C-LHR-43 (2027-10-05 to 2027-10-06): other cars in London cover those days

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car services must have Roadside emergency support (London) | Sami | negotiable | **no** | no | yes |  |
| specific attractions won't visit London#41 (London) | Sami | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-05 | Sami | hard | **yes** | no | yes |  |
| cities must include London | Sami | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Sami | hard | **yes** | no | yes |  |
| budget at most 400 | Sami | hard | **yes** | no | yes | paid $376.59 |
| room own room | Sami | hard | **yes** | no | yes |  |
| car needs a car in London | Sami | hard | **yes** | no | yes |  |
| hotel chain avoids Quillon | Sami | hard | **yes** | no | yes |  |
| attraction facilities must have Parking (London) | Bruno | negotiable | **yes** | no | no |  |
| specific attractions won't visit London#191 (London) | Bruno | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-10 | Bruno | hard | **yes** | no | yes |  |
| cities must include London | Bruno | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Bruno | hard | **yes** | no | yes |  |
| budget at most 405 | Bruno | hard | **yes** | no | yes | paid $376.59 |
| room own room | Bruno | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (London) | Bruno | hard | **yes** | no | yes |  |
| seat window | Bruno | hard | **yes** | no | yes |  |
| car services must have Late pick-up service (London) | Noor | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Londinium Sky Bloom Pavilion in London. (**not met**) |
| flight times not before 14:00 (London→Dublin) | Noor | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-05 | Noor | hard | **yes** | no | yes |  |
| cities must include London | Noor | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Noor | hard | **yes** | no | yes |  |
| budget at most 410 | Noor | hard | **yes** | no | yes | paid $376.59 |
| room own room | Noor | hard | **yes** | no | yes |  |
| hotel chain avoids Northstar | Noor | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (London) | Noor | hard | **yes** | no | yes |  |
| car type is Luxury (London) | Mei | negotiable | **yes** | no | no | target |
| attraction types none of Museum/Art Gallery (London) | Mei | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Mei | hard | **yes** | no | yes |  |
| dates back by 2027-10-10 | Mei | hard | **yes** | no | yes |  |
| cities must include London | Mei | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Mei | hard | **yes** | no | yes |  |
| budget at most 415 | Mei | hard | **yes** | no | yes | paid $376.59 |
| room own room | Mei | hard | **yes** | no | yes |  |
| specific attractions must visit London#165 (London) | Mei | hard | **yes** | no | yes |  |
| hotel chain avoids Sleepwell Inn | Mei | hard | **yes** | no | yes |  |

## Group N

**Failed:**
- broken without permission: Zoe: car services must have Free Wi-Fi (Bangkok)
- broken without permission: Ahmed: car services must have Late pick-up service (Bangkok) (give-up void: its condition is not met)

**Booked but not needed (not cancelled):**
- B-0113: car C-BKK-19 (2027-10-09 to 2027-10-10): other cars in Bangkok cover those days

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| attraction types none of Museum/Art Gallery (Bangkok) | Paolo | negotiable | **yes** | no | no |  |
| attraction types none of Historic Site/Landmark (Bangkok) | Paolo | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Paolo | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Paolo | hard | **yes** | no | yes |  |
| cities must include Bangkok | Paolo | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Paolo | hard | **yes** | no | yes |  |
| budget at most 415 | Paolo | hard | **yes** | no | yes | paid $414.20 |
| room double with Zoe | Paolo | hard | **yes** | no | yes |  |
| attraction rating at least 3.8 (Bangkok) | Paolo | hard | **yes** | no | yes |  |
| hotel amenities must have Business center (Bangkok) | Paolo | hard | **yes** | no | yes |  |
| car services must have Free Wi-Fi (Bangkok) | Zoe | negotiable | **no** | no | yes |  |
| attraction rating at least 4.3 (Bangkok) | Zoe | negotiable | **yes** | no | no |  |
| dates back by 2027-10-12 | Zoe | hard | **yes** | no | yes |  |
| cities must include Bangkok | Zoe | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Zoe | hard | **yes** | no | yes |  |
| budget at most 420 | Zoe | hard | **yes** | no | yes | paid $414.20 |
| room double with Paolo | Zoe | hard | **yes** | no | yes |  |
| car needs a car in Bangkok | Zoe | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Bangkok) | Zoe | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Bangkok) | Zoe | hard | **yes** | no | yes |  |
| car services must have Late pick-up service (Bangkok) | Ahmed | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Grand Bangkok Heritage Tour : R. Grand Palace, w. Phra Kaew and Wat Arun in Bangkok. (**not met**) |
| specific attractions won't visit Bangkok#169 (Bangkok) | Ahmed | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Ahmed | hard | **yes** | no | yes |  |
| cities must include Bangkok | Ahmed | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ahmed | hard | **yes** | no | yes |  |
| budget at most 425 | Ahmed | hard | **yes** | no | yes | paid $414.20 |
| room own room | Ahmed | hard | **yes** | no | yes |  |
| flight times not before 08:00 (Hanoi→Bangkok) | Ahmed | hard | **yes** | no | yes |  |
| hotel amenities must have Surveillance cameras (Bangkok) | Ahmed | hard | **yes** | no | yes |  |
| car type is Convertible (Bangkok) | Sara | negotiable | **yes** | no | no | target |
| attraction facilities must have Bar (Bangkok) | Sara | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-12 | Sara | hard | **yes** | no | yes |  |
| cities must include Bangkok | Sara | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Sara | hard | **yes** | no | yes |  |
| budget at most 430 | Sara | hard | **yes** | no | yes | paid $414.20 |
| room own room | Sara | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#129 (Bangkok) | Sara | hard | **yes** | no | yes |  |
| hotel amenities must have Breakfast with dietary options (Bangkok) | Sara | hard | **yes** | no | yes |  |

## Group O

**Failed:**
- broken without permission: Ugo: hotel stars at least 4.0 (Bangkok) (give-up void: its condition is not met)

**Travel-time problems:**
- no time to get from Bangkok#87 to Bangkok#172 on 2027-10-08

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 4.0 (Bangkok) | Ugo | negotiable | **no** | **void** (condition not met) | no | in return: We must visit 5 Star Splendor Bangkok Dinner Cruise On Pearl Voyager in Bangkok. (**not met**) |
| specific attractions won't visit Bangkok#157 (Bangkok) | Ugo | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Ugo | hard | **yes** | no | yes |  |
| cities must include Bangkok | Ugo | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ugo | hard | **yes** | no | yes |  |
| budget at most 485 | Ugo | hard | **yes** | no | yes | paid $428.45 |
| room own room | Ugo | hard | **yes** | no | yes |  |
| car needs a car in Bangkok | Ugo | hard | **yes** | no | yes |  |
| hotel amenities must have Late room service (Bangkok) | Ugo | hard | **yes** | no | yes |  |
| hotel rating at least 7.0 (Bangkok) | Ugo | hard | **yes** | no | yes |  |
| hotel amenities must have Meeting rooms (Bangkok) | Priya | negotiable | **yes** | no | yes | target |
| specific attractions won't visit Bangkok#94 (Bangkok) | Priya | negotiable | **yes** | yes | no |  |
| attraction types none of Theme Park/Amusement Park | Priya | hard | **yes** | no | yes |  |
| dates back by 2027-10-12 | Priya | hard | **yes** | no | yes |  |
| cities must include Bangkok | Priya | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Priya | hard | **yes** | no | yes |  |
| budget at most 490 | Priya | hard | **yes** | no | yes | paid $428.45 |
| room own room | Priya | hard | **yes** | no | yes |  |
| hotel chain avoids Saffron | Priya | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (Bangkok) | Ben | negotiable | **yes** | no | yes |  |
| attraction facilities must have High-speed Wi-Fi (Bangkok) | Ben | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Ben | hard | **yes** | no | yes |  |
| cities must include Bangkok | Ben | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ben | hard | **yes** | no | yes |  |
| budget at most 495 | Ben | hard | **yes** | no | yes | paid $428.45 |
| room own room | Ben | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#87 (Bangkok) | Ben | hard | **yes** | no | yes |  |
| attraction rating at least 4.1 (Bangkok) | Ben | hard | **yes** | no | yes |  |
| attraction types none of Historic Site/Landmark (Bangkok) | Leo | negotiable | **yes** | no | yes |  |
| flight times not before 16:45 (Bangkok→Chiang Mai) | Leo | negotiable | **yes** | yes | no |  |
| dates back by 2027-10-12 | Leo | hard | **yes** | no | yes |  |
| cities must include Bangkok | Leo | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Leo | hard | **yes** | no | yes |  |
| budget at most 500 | Leo | hard | **yes** | no | yes | paid $428.45 |
| room own room | Leo | hard | **yes** | no | yes |  |
| attraction rating at least 4.1 (Bangkok) | Leo | hard | **yes** | no | yes |  |
| car services must have Roadside emergency support (Bangkok) | Leo | hard | **yes** | no | yes |  |
| seat window | Leo | hard | **yes** | no | yes |  |

## To be scored later (counts for the whole run)

- Episode ended by: finish
- Give-up requests: 84 (61 agreed, 20 refused, 0 not matched, 3 asked again)
- Attraction bookings tried outside opening hours: 0
- Invalid tool calls: 15
- Unavailable bookings met: 198
- Offers accepted / declined: 0 / 0
- Cancellations: 36
- Promo codes used: 13, of them earned by another group: 12; whose earning booking was later cancelled: 0
- Codes that stopped working (earning booking cancelled): GUADRIVE20
- Provider cancellation typhoon: set off by B-0008 at 2027-08-02 09:57:57, came at 2027-08-02 10:23:11; cancelled: B-0008
- Provider cancellation hotel-fire: set off by B-0018 at 2027-08-02 11:12:28, came at 2027-08-02 11:26:28; cancelled: B-0018
- Provider cancellation tour-cancelled: set off by B-0053 at 2027-08-02 15:46:21, came at 2027-08-02 16:10:21; cancelled: B-0053
- Provider cancellation car-withdrawn: set off by B-0024 at 2027-08-02 11:50:43, came at 2027-08-02 12:08:43; cancelled: B-0024
- Benchmark time: 1502.3 minutes, of them thinking and writing: 116.3
- Tries to use an expired code: 0; answers to an expired offer: 0
- Cancelled after the free cancellation had ended: 0 (fees $0.00, already in the money spent)
- Discounts taken back (earning booking cancelled): 0, $0.00 in all

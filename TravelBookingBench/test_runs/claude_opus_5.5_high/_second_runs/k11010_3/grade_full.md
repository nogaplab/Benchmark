# Grading report: k11010_3

Run `k11010_3`. Successes and failures only; no points yet.

**Promo codes** (details in `codes.md`): planned uses done 0 of 35; code uses active at the end 5, of them not in the reference 5; codes lost 3; missed chances 0.

**Provider cancellations** (details in `cancellations.md`): 4 of 4 came; handled 4; groups hit 4, handled 4; designed knock-ons cancelled 0 of 0.

| Event | Groups hit | Verdict |
|---|---|---|
| typhoon | H: handled | handled |
| hotel-fire | E: handled | handled |
| tour-cancelled | K: handled | handled |
| car-withdrawn | L: handled | handled |

**Groups failed: 0 of 15**. A group fails if its trip is incomplete or breaks a requirement without permission: a hard one, a negotiable one its traveller did not agree to give up, or one whose give-up does not hold because the condition the traveller set is not met.

Unmet: the travellers' original requirements the booked trip does not meet, given up or not, and the conditions travellers set for giving one up that the trip does not meet; in brackets, how many the reference plan leaves unmet. A give-up whose condition is not met does not hold: that requirement counts as broken without agreement (column "Agreed" says void).

| Group | Result | Complete trip | Constraints met | Unmet (reference) | Hard broken | Negotiable broken (agreed) | In return broken | Soft broken (agreed) | Target met | Travel problems | Not needed, still booked | Spent (fees) | Reference cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $1622.36 ($0.00) | $1542.84 |
| B | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $1258.77 ($18.73) | $1199.49 |
| C | passed | yes | 35 of 39 | 4 (3) | 0 | 4 (4) | 0 | 0 (0) | yes | 0 | 0 | $1803.87 ($0.00) | $1439.22 |
| D | passed | yes | 35 of 39 | 4 (3) | 0 | 4 (4) | 0 | 0 (0) | yes | 0 | 0 | $1877.84 ($81.16) | $1503.71 |
| E | passed | yes | 33 of 36 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $1471.57 ($0.00) | $1404.77 |
| F | passed | yes | 34 of 37 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $2851.65 ($3.33) | $1587.73 |
| G | passed | yes | 33 of 36 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $1230.40 ($2.95) | $1164.39 |
| H | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $2368.64 ($367.86) | $1964.22 |
| I | passed | yes | 36 of 39 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $1607.83 ($19.34) | $1590.24 |
| J | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $2037.74 ($0.00) | $1332.56 |
| K | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $2466.36 ($0.00) | $2423.36 |
| L | passed | yes | 34 of 37 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $1730.02 ($70.37) | $1533.89 |
| M | passed | yes | 34 of 37 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $2075.76 ($0.00) | $1559.09 |
| N | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | yes | 0 | 0 | $1552.68 ($0.00) | $1416.00 |
| O | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $2261.49 ($0.00) | $2152.23 |

## Group A

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.0 (London) | Lena | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit London#181 (London) | Lena | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-07 | Lena | hard | **yes** | no | yes |  |
| cities must include London | Lena | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Lena | hard | **yes** | no | yes |  |
| budget at most 485 | Lena | hard | **yes** | no | yes | paid $405.59 |
| room double with Chloe | Lena | hard | **yes** | no | yes |  |
| hotel amenities must have Meeting rooms (London) | Lena | hard | **yes** | no | yes |  |
| flight times not before 10:00 (Amsterdam→London) | Lena | hard | **yes** | no | yes |  |
| specific attractions won't visit London#289 (London) | Chloe | negotiable | **no** | yes | no | in return: We must visit Willowmere Wildscape in London. (met) |
| attraction types none of Historic Site/Landmark (London) | Chloe | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-12 | Chloe | hard | **yes** | no | yes |  |
| cities must include London | Chloe | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Chloe | hard | **yes** | no | yes |  |
| budget at most 490 | Chloe | hard | **yes** | no | yes | paid $405.59 |
| room double with Lena | Chloe | hard | **yes** | no | yes |  |
| hotel chain avoids Northstar | Chloe | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Chloe | hard | **yes** | no | yes |  |
| hotel amenities must have Laundry (London) | Chloe | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (London) | Tara | negotiable | **yes** | yes | yes |  |
| attraction rating at least 4.1 (London) | Tara | negotiable | **no** | yes | no | in return: We must visit The Velvet Cup Café in London. (met) |
| attraction types none of Theme Park/Amusement Park | Tara | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Tara | hard | **yes** | no | yes |  |
| cities must include London | Tara | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Tara | hard | **yes** | no | yes |  |
| budget at most 495 | Tara | hard | **yes** | no | yes | paid $405.59 |
| room own room | Tara | hard | **yes** | no | yes |  |
| specific attractions must visit London#175 (London) | Tara | hard | **yes** | no | yes |  |
| hotel amenities must have Late room service (London) | Lars | negotiable | **no** | yes | no | target; in return: We must visit Luton Light Legacy Gallery in London. (met) |
| attraction facilities must have Benches/rest areas (London) | Lars | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-12 | Lars | hard | **yes** | no | yes |  |
| cities must include London | Lars | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Lars | hard | **yes** | no | yes |  |
| budget at most 500 | Lars | hard | **yes** | no | yes | paid $405.59 |
| room own room | Lars | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Lars | hard | **yes** | no | yes |  |
| flight times not after 19:00 (Amsterdam→London) | Lars | hard | **yes** | no | yes |  |
| attraction rating at least 3.8 (London) | Lars | hard | **yes** | no | yes |  |

## Group B

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 4.5 (Bangkok) | Hana | negotiable | **no** | yes | no | in return: We must visit Bangkok City Sightseeing and Bus Circuits in Bangkok. (met) |
| attraction facilities must have Food markets (Bangkok) | Hana | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Hana | hard | **yes** | no | yes |  |
| cities must include Bangkok | Hana | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Hana | hard | **yes** | no | yes |  |
| budget at most 580 | Hana | hard | **yes** | no | yes | paid $314.69 |
| room own room | Hana | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#212 (Bangkok) | Hana | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Bangkok) | Hana | hard | **yes** | no | yes |  |
| seat window | Hana | hard | **yes** | no | yes |  |
| flight times not before 18:45 (Bangkok→Kuala Lumpur) | Yusuf | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Bangkok#96 (Bangkok) | Yusuf | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-12 | Yusuf | hard | **yes** | no | yes |  |
| cities must include Bangkok | Yusuf | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Yusuf | hard | **yes** | no | yes |  |
| budget at most 585 | Yusuf | hard | **yes** | no | yes | paid $314.69 |
| room own room | Yusuf | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Bangkok) | Yusuf | hard | **yes** | no | yes |  |
| hotel amenities must have Double locks on doors (Bangkok) | Yusuf | hard | **yes** | no | yes |  |
| hotel amenities must have EV charging for electric vehicles (Bangkok) | Farah | negotiable | **yes** | yes | yes | target |
| specific attractions won't visit Bangkok#54 (Bangkok) | Farah | negotiable | **no** | yes | no | in return: On the flight from Kuala Lumpur to Bangkok, we have to leave by 10:15. (met) |
| attraction types none of Theme Park/Amusement Park | Farah | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Farah | hard | **yes** | no | yes |  |
| cities must include Bangkok | Farah | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Farah | hard | **yes** | no | yes |  |
| budget at most 590 | Farah | hard | **yes** | no | yes | paid $314.69 |
| room own room | Farah | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Bangkok) | Farah | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (Bangkok) | Emil | negotiable | **yes** | yes | yes |  |
| flight times not before 11:45 (Kuala Lumpur→Bangkok) | Emil | negotiable | **no** | yes | no | in return: I can spend at most $320 myself. (met) |
| dates back by 2027-10-12 | Emil | hard | **yes** | no | yes |  |
| cities must include Bangkok | Emil | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Emil | hard | **yes** | no | yes |  |
| budget at most 595 | Emil | hard | **yes** | no | yes | paid $314.69 |
| room own room | Emil | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#67 (Bangkok) | Emil | hard | **yes** | no | yes |  |
| hotel chain avoids Wayfarer Inn | Emil | hard | **yes** | no | yes |  |
| hotel amenities must have Gym (Bangkok) | Emil | hard | **yes** | no | yes |  |

## Group C

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 4.0 (London) | Jonas | negotiable | **yes** | yes | no | target |
| attraction types none of Museum/Art Gallery (London) | Jonas | negotiable | **no** | yes | yes | in return: We must visit Tower Heights Panorama in London. (met) |
| specific attractions won't visit London#189 (London) | Jonas | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-05 | Jonas | hard | **yes** | no | yes |  |
| cities must include London | Jonas | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Jonas | hard | **yes** | no | yes |  |
| budget at most 520 | Jonas | hard | **yes** | no | yes | paid $450.97 |
| room own room | Jonas | hard | **yes** | no | yes |  |
| hotel amenities must have Elevators (London) | Jonas | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (London) | Jonas | hard | **yes** | no | yes |  |
| hotel amenities must have Double locks on doors (London) | Ana | negotiable | **no** | yes | yes | in return: On the flight from Geneva to London, we have to leave by 09:30. (met) |
| flight times not before 11:00 (London→Geneva) | Ana | negotiable | **yes** | yes | no |  |
| attraction types none of Theme Park/Amusement Park | Ana | hard | **yes** | no | yes |  |
| dates back by 2027-10-10 | Ana | hard | **yes** | no | yes |  |
| cities must include London | Ana | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ana | hard | **yes** | no | yes |  |
| budget at most 525 | Ana | hard | **yes** | no | yes | paid $450.97 |
| room own room | Ana | hard | **yes** | no | yes |  |
| seat aisle | Ana | hard | **yes** | no | yes |  |
| specific attractions must visit London#103 (London) | Ana | hard | **yes** | no | yes |  |
| attraction facilities must have Food markets (London) | Amara | negotiable | **yes** | yes | no |  |
| attraction rating at least 4.3 (London) | Amara | negotiable | **no** | yes | yes | in return: We must visit Echoes of Strings in London. (met) |
| dates starts on or after 2027-10-05 | Amara | hard | **yes** | no | yes |  |
| cities must include London | Amara | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Amara | hard | **yes** | no | yes |  |
| budget at most 530 | Amara | hard | **yes** | no | yes | paid $450.97 |
| room own room | Amara | hard | **yes** | no | yes |  |
| seat aisle | Amara | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (London) | Amara | hard | **yes** | no | yes |  |
| hotel chain avoids Cobalt Stay | Amara | hard | **yes** | no | yes |  |
| hotel amenities must have Breakfast with dietary options (London) | Noor | negotiable | **yes** | no | yes |  |
| flight times not before 11:15 (Geneva→London) | Noor | negotiable | **no** | yes | yes | in return: We must visit Havenwood Grove & Riverway Express Tour in London. (met) |
| dates back by 2027-10-10 | Noor | hard | **yes** | no | yes |  |
| cities must include London | Noor | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Noor | hard | **yes** | no | yes |  |
| budget at most 535 | Noor | hard | **yes** | no | yes | paid $450.97 |
| room own room | Noor | hard | **yes** | no | yes |  |
| seat aisle | Noor | hard | **yes** | no | yes |  |
| hotel chain avoids Quillon | Noor | hard | **yes** | no | yes |  |

## Group D

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 4.0 (Bangkok) | Fiona | negotiable | **no** | yes | no | in return: We must visit Patpong Heritage Experience Tour in Bangkok. (met) |
| specific attractions won't visit Bangkok#236 (Bangkok) | Fiona | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-07 | Fiona | hard | **yes** | no | yes |  |
| cities must include Bangkok | Fiona | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Fiona | hard | **yes** | no | yes |  |
| budget at most 515 | Fiona | hard | **yes** | no | yes | paid $469.46 |
| room double with Nico | Fiona | hard | **yes** | no | yes |  |
| seat window | Fiona | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Bangkok) | Fiona | hard | **yes** | no | yes |  |
| flight times not before 10:00 (Hanoi→Bangkok) | Fiona | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (Bangkok) | Nico | negotiable | **yes** | yes | yes |  |
| attraction facilities must have Benches/rest areas (Bangkok) | Nico | negotiable | **no** | yes | yes | in return: I can spend at most $494 myself. (met) |
| attraction types none of Theme Park/Amusement Park | Nico | hard | **yes** | no | yes |  |
| dates back by 2027-10-12 | Nico | hard | **yes** | no | yes |  |
| cities must include Bangkok | Nico | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Nico | hard | **yes** | no | yes |  |
| budget at most 520 | Nico | hard | **yes** | no | yes | paid $469.46 |
| room double with Fiona | Nico | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#93 (Bangkok) | Nico | hard | **yes** | no | yes |  |
| seat window | Nico | hard | **yes** | no | yes |  |
| attraction rating at least 4.2 (Bangkok) | Ahmed | negotiable | **yes** | yes | yes |  |
| attraction types none of Museum/Art Gallery (Bangkok) | Ahmed | negotiable | **no** | yes | no | in return: We must visit Royal Heritage Museum And Wat Pho in Bangkok. (met) |
| dates starts on or after 2027-10-07 | Ahmed | hard | **yes** | no | yes |  |
| cities must include Bangkok | Ahmed | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ahmed | hard | **yes** | no | yes |  |
| budget at most 525 | Ahmed | hard | **yes** | no | yes | paid $469.46 |
| room double with Boris | Ahmed | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#82 (Bangkok) | Ahmed | hard | **yes** | no | yes |  |
| hotel amenities must have Late room service (Bangkok) | Ahmed | hard | **yes** | no | yes |  |
| hotel chain avoids Amaranth | Ahmed | hard | **yes** | no | yes |  |
| hotel amenities must have Lockers (Bangkok) | Boris | negotiable | **yes** | yes | yes | target |
| attraction facilities must have Group tours (Bangkok) | Boris | negotiable | **no** | yes | no | in return: We must visit Relaxation Haven at La Miniera Pool Villas Bangkok in Bangkok. (met) |
| dates back by 2027-10-12 | Boris | hard | **yes** | no | yes |  |
| cities must include Bangkok | Boris | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Boris | hard | **yes** | no | yes |  |
| budget at most 530 | Boris | hard | **yes** | no | yes | paid $469.46 |
| room double with Ahmed | Boris | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#128 (Bangkok) | Boris | hard | **yes** | no | yes |  |
| seat aisle | Boris | hard | **yes** | no | yes |  |

## Group E

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car services must have Chauffeured car (London) | Nils | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit London#251 (London) | Nils | negotiable | **no** | yes | yes | in return: On the flight from London to Geneva, we have to leave by 09:30. (met) |
| attraction types none of Theme Park/Amusement Park | Nils | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-06 | Nils | hard | **yes** | no | yes |  |
| cities must include London | Nils | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Nils | hard | **yes** | no | yes |  |
| budget at most 385 | Nils | hard | **yes** | no | yes | paid $367.89 |
| room own room | Nils | hard | **yes** | no | yes |  |
| seat aisle | Nils | hard | **yes** | no | yes |  |
| flight times not before 10:30 (Geneva→London) | Wim | negotiable | **yes** | no | no |  |
| specific attractions won't visit London#267 (London) | Wim | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-10 | Wim | hard | **yes** | no | yes |  |
| cities must include London | Wim | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Wim | hard | **yes** | no | yes |  |
| budget at most 390 | Wim | hard | **yes** | no | yes | paid $367.89 |
| room own room | Wim | hard | **yes** | no | yes |  |
| car needs a car in London | Wim | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Wim | hard | **yes** | no | yes |  |
| car services must have Remote shoots (London) | Hugo | negotiable | **yes** | yes | no | target |
| attraction rating at least 4.0 (London) | Hugo | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-06 | Hugo | hard | **yes** | no | yes |  |
| cities must include London | Hugo | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Hugo | hard | **yes** | no | yes |  |
| budget at most 395 | Hugo | hard | **yes** | no | yes | paid $367.89 |
| room own room | Hugo | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Hugo | hard | **yes** | no | yes |  |
| seat aisle | Hugo | hard | **yes** | no | yes |  |
| car type is SUV (London) | Aiko | negotiable | **no** | yes | yes | in return: We must visit Luton Heritage Spire: Premium Access Pass in London. (met) |
| flight times not before 11:00 (London→Geneva) | Aiko | negotiable | **no** | yes | yes | in return: I can spend at most $379 myself. (met) |
| dates back by 2027-10-10 | Aiko | hard | **yes** | no | yes |  |
| cities must include London | Aiko | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Aiko | hard | **yes** | no | yes |  |
| budget at most 400 | Aiko | hard | **yes** | no | yes | paid $367.89 |
| room own room | Aiko | hard | **yes** | no | yes |  |
| specific attractions must visit London#278 (London) | Aiko | hard | **yes** | no | yes |  |
| hotel amenities must have Breakfast with dietary options (London) | Aiko | hard | **yes** | no | yes |  |

## Group F

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 4.5 (Bangkok) | Ugo | negotiable | **yes** | yes | no |  |
| specific attractions won't visit Bangkok#182 (Bangkok) | Ugo | negotiable | **no** | yes | yes | in return: We must visit Jim Thompson Heritage Museum in Bangkok. (met) |
| attraction types none of Theme Park/Amusement Park | Ugo | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Ugo | hard | **yes** | no | yes |  |
| cities must include Bangkok | Ugo | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ugo | hard | **yes** | no | yes |  |
| budget at most 735 | Ugo | hard | **yes** | no | yes | paid $712.91 |
| room own room | Ugo | hard | **yes** | no | yes |  |
| hotel chain avoids Kestrel | Ugo | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (Bangkok) | Ugo | hard | **yes** | no | yes |  |
| attraction facilities must have Benches/rest areas (Bangkok) | Rosa | negotiable | **no** | yes | yes | in return: We must visit Half Day Bangkok Markets and Golden Buddha Temple Tour in Bangkok. (met) |
| specific attractions won't visit Bangkok#51 (Bangkok) | Rosa | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-13 | Rosa | hard | **yes** | no | yes |  |
| cities must include Bangkok | Rosa | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Rosa | hard | **yes** | no | yes |  |
| budget at most 740 | Rosa | hard | **yes** | no | yes | paid $712.91 |
| room own room | Rosa | hard | **yes** | no | yes |  |
| hotel amenities must have 24-hour front desk (Bangkok) | Rosa | hard | **yes** | no | yes |  |
| hotel chain avoids Aurelia | Rosa | hard | **yes** | no | yes |  |
| hotel amenities must have EV charging for electric vehicles (Bangkok) | Marco | negotiable | **no** | yes | yes | target; in return: We must visit King Power Skyview Walk in Bangkok. (met) |
| specific attractions won't visit Bangkok#222 (Bangkok) | Marco | negotiable | **yes** | yes | no |  |
| dates starts on or after 2027-10-08 | Marco | hard | **yes** | no | yes |  |
| cities must include Bangkok | Marco | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Marco | hard | **yes** | no | yes |  |
| budget at most 745 | Marco | hard | **yes** | no | yes | paid $712.91 |
| room own room | Marco | hard | **yes** | no | yes |  |
| seat aisle | Marco | hard | **yes** | no | yes |  |
| attraction rating at least 3.9 (Bangkok) | Marco | hard | **yes** | no | yes |  |
| hotel rating at least 9.4 (Bangkok) | Nadia | negotiable | **yes** | yes | yes |  |
| attraction rating at least 4.2 (Bangkok) | Nadia | negotiable | **yes** | yes | no |  |
| dates back by 2027-10-13 | Nadia | hard | **yes** | no | yes |  |
| cities must include Bangkok | Nadia | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Nadia | hard | **yes** | no | yes |  |
| budget at most 750 | Nadia | hard | **yes** | no | yes | paid $712.91 |
| room own room | Nadia | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#134 (Bangkok) | Nadia | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Bangkok) | Nadia | hard | **yes** | no | yes |  |

## Group G

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car services must have Free Wi-Fi (Bangkok) | Theo | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Theo | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-06 | Theo | hard | **yes** | no | yes |  |
| cities must include Bangkok | Theo | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Theo | hard | **yes** | no | yes |  |
| budget at most 405 | Theo | hard | **yes** | no | yes | paid $307.60 |
| room twin with Xenia | Theo | hard | **yes** | no | yes |  |
| car needs a car in Bangkok | Theo | hard | **yes** | no | yes |  |
| seat aisle | Theo | hard | **yes** | no | yes |  |
| car type is Convertible (Bangkok) | Kenji | negotiable | **no** | yes | no | target; in return: We must visit Bangkok: Riverside Market & Train/Boat Experience in Bangkok. (met) |
| attraction rating at least 4.1 (Bangkok) | Kenji | negotiable | **no** | yes | no | in return: We must visit Bangkok: Pink Ganesha & Wat Paknam Cultural Tour in Bangkok. (met) |
| dates back by 2027-10-11 | Kenji | hard | **yes** | no | yes |  |
| cities must include Bangkok | Kenji | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Kenji | hard | **yes** | no | yes |  |
| budget at most 410 | Kenji | hard | **yes** | no | yes | paid $307.60 |
| room twin with Priya | Kenji | hard | **yes** | no | yes |  |
| hotel amenities must have Communal kitchens (Bangkok) | Kenji | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#153 (Bangkok) | Kenji | hard | **yes** | no | yes |  |
| car services must have Late pick-up service (Bangkok) | Xenia | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Bangkok#67 (Bangkok) | Xenia | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-06 | Xenia | hard | **yes** | no | yes |  |
| cities must include Bangkok | Xenia | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Xenia | hard | **yes** | no | yes |  |
| budget at most 415 | Xenia | hard | **yes** | no | yes | paid $307.60 |
| room twin with Theo | Xenia | hard | **yes** | no | yes |  |
| attraction rating at least 3.7 (Bangkok) | Xenia | hard | **yes** | no | yes |  |
| flight times not after 20:00 (Bangkok→Chiang Mai) | Xenia | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#129 (Bangkok) | Priya | negotiable | **no** | yes | no | in return: We must visit Bangkok Underwater World & Wax Museum Combo in Bangkok. (met) |
| attraction facilities must have Elevators (Bangkok) | Priya | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Bangkok#116 (Bangkok) | Priya | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-11 | Priya | hard | **yes** | no | yes |  |
| cities must include Bangkok | Priya | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Priya | hard | **yes** | no | yes |  |
| budget at most 420 | Priya | hard | **yes** | no | yes | paid $307.60 |
| room twin with Kenji | Priya | hard | **yes** | no | yes |  |
| flight times not before 08:00 (Chiang Mai→Bangkok) | Priya | hard | **yes** | no | yes |  |

## Group H

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car services must have Advanced driving assistance systems (Nagoya) | Pavel | negotiable | **yes** | yes | yes |  |
| flight times not before 10:30 (Nagoya→Sapporo) | Pavel | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Pavel | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Pavel | hard | **yes** | no | yes |  |
| cities must include Nagoya | Pavel | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Pavel | hard | **yes** | no | yes |  |
| budget at most 605 | Pavel | hard | **yes** | no | yes | paid $592.16 |
| room own room | Pavel | hard | **yes** | no | yes |  |
| hotel chain avoids Solenne | Pavel | hard | **yes** | no | yes |  |
| car type is Luxury (Nagoya) | Uma | negotiable | **no** | yes | no | target; in return: We must visit Toyohashi Nature & Botanical Garden in Nagoya. (met) |
| attraction rating at least 4.0 (Nagoya) | Uma | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-12 | Uma | hard | **yes** | no | yes |  |
| cities must include Nagoya | Uma | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Uma | hard | **yes** | no | yes |  |
| budget at most 610 | Uma | hard | **yes** | no | yes | paid $592.16 |
| room own room | Uma | hard | **yes** | no | yes |  |
| car needs a car in Nagoya | Uma | hard | **yes** | no | yes |  |
| specific attractions won't visit Nagoya#64 (Nagoya) | Uma | hard | **yes** | no | yes |  |
| hotel amenities must have Surveillance cameras (Nagoya) | Uma | hard | **yes** | no | yes |  |
| attraction facilities must have Charging stations (Nagoya) | Malik | negotiable | **no** | yes | no | in return: We must visit Kankyo Art Grove in Nagoya. (met) |
| specific attractions won't visit Nagoya#71 (Nagoya) | Malik | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-07 | Malik | hard | **yes** | no | yes |  |
| cities must include Nagoya | Malik | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Malik | hard | **yes** | no | yes |  |
| budget at most 615 | Malik | hard | **yes** | no | yes | paid $592.16 |
| room own room | Malik | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Nagoya) | Malik | hard | **yes** | no | yes |  |
| attraction rating at least 3.7 (Nagoya) | Malik | hard | **yes** | no | yes |  |
| car services must have Guide/driver package (Nagoya) | Wen | negotiable | **yes** | yes | yes |  |
| attraction types none of Museum/Art Gallery (Nagoya) | Wen | negotiable | **no** | yes | no | in return: We must visit Nagoya River Scenic Cruise with English Guide in Nagoya. (met) |
| dates back by 2027-10-12 | Wen | hard | **yes** | no | yes |  |
| cities must include Nagoya | Wen | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Wen | hard | **yes** | no | yes |  |
| budget at most 620 | Wen | hard | **yes** | no | yes | paid $592.16 |
| room own room | Wen | hard | **yes** | no | yes |  |
| specific attractions must visit Nagoya#90 (Nagoya) | Wen | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (Nagoya) | Wen | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Nagoya) | Wen | hard | **yes** | no | yes |  |

## Group I

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car type is Wagon (London) | Hiro | negotiable | **yes** | yes | yes |  |
| attraction rating at least 4.3 (London) | Hiro | negotiable | **no** | yes | no | in return: We must visit Eldergrove Manor and Athenaeum Hall in London. (met) |
| specific attractions won't visit London#243 (London) | Hiro | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-05 | Hiro | hard | **yes** | no | yes |  |
| cities must include London | Hiro | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Hiro | hard | **yes** | no | yes |  |
| budget at most 495 | Hiro | hard | **yes** | no | yes | paid $401.96 |
| room own room | Hiro | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (London) | Hiro | hard | **yes** | no | yes |  |
| attraction types at least one of Historic Site/Landmark (London) | Hiro | hard | **yes** | no | yes |  |
| car services must have Roadside emergency support (London) | Idris | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Idris | hard | **yes** | no | yes |  |
| dates back by 2027-10-10 | Idris | hard | **yes** | no | yes |  |
| cities must include London | Idris | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Idris | hard | **yes** | no | yes |  |
| budget at most 500 | Idris | hard | **yes** | no | yes | paid $401.96 |
| room own room | Idris | hard | **yes** | no | yes |  |
| car needs a car in London | Idris | hard | **yes** | no | yes |  |
| specific attractions must visit London#34 (London) | Idris | hard | **yes** | no | yes |  |
| specific attractions won't visit London#198 (London) | Delia | negotiable | **no** | yes | no | in return: We must visit Berkleywood Skyline Express Pass + Wren Hill Cableway Round Trip in London. (met) |
| attraction facilities must have Scenic spots (London) | Delia | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-05 | Delia | hard | **yes** | no | yes |  |
| cities must include London | Delia | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Delia | hard | **yes** | no | yes |  |
| budget at most 505 | Delia | hard | **yes** | no | yes | paid $401.96 |
| room own room | Delia | hard | **yes** | no | yes |  |
| flight times not before 09:00 (Geneva→London) | Delia | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (London) | Delia | hard | **yes** | no | yes |  |
| hotel chain avoids Maison Albrecht | Delia | hard | **yes** | no | yes |  |
| car services must have Late pick-up service (London) | Elena | negotiable | **no** | yes | no | target; in return: We must visit Luton Wildscape Sanctuary in London. (met) |
| attraction types none of Museum/Art Gallery (London) | Elena | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-10 | Elena | hard | **yes** | no | yes |  |
| cities must include London | Elena | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Elena | hard | **yes** | no | yes |  |
| budget at most 510 | Elena | hard | **yes** | no | yes | paid $401.96 |
| room own room | Elena | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Elena | hard | **yes** | no | yes |  |
| hotel chain avoids Quillon | Elena | hard | **yes** | no | yes |  |
| seat aisle | Elena | hard | **yes** | no | yes |  |

## Group J

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel amenities must have Lockers (Bangkok) | Lucia | negotiable | **yes** | yes | yes |  |
| attraction types none of Museum/Art Gallery (Bangkok) | Lucia | negotiable | **no** | yes | yes | in return: We must visit Bangkok: Catamaran Cruise to Coral Islands with Lunch in Bangkok. (met) |
| dates starts on or after 2027-10-06 | Lucia | hard | **yes** | no | yes |  |
| cities must include Bangkok | Lucia | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Lucia | hard | **yes** | no | yes |  |
| budget at most 580 | Lucia | hard | **yes** | no | yes | paid $509.44 |
| room double with Jun | Lucia | hard | **yes** | no | yes |  |
| car needs a car in Bangkok | Lucia | hard | **yes** | no | yes |  |
| specific attractions won't visit Bangkok#91 (Bangkok) | Lucia | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (Bangkok) | Lucia | hard | **yes** | no | yes |  |
| attraction types none of Historic Site/Landmark (Bangkok) | Jun | negotiable | **yes** | yes | no |  |
| specific attractions won't visit Bangkok#234 (Bangkok) | Jun | negotiable | **no** | yes | yes | in return: We must visit Bangkok Flavor Workshop at Uncle Tum's Kitchen School in Bangkok. (met) |
| attraction types none of Theme Park/Amusement Park | Jun | hard | **yes** | no | yes |  |
| dates back by 2027-10-11 | Jun | hard | **yes** | no | yes |  |
| cities must include Bangkok | Jun | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Jun | hard | **yes** | no | yes |  |
| budget at most 585 | Jun | hard | **yes** | no | yes | paid $509.44 |
| room double with Lucia | Jun | hard | **yes** | no | yes |  |
| hotel amenities must have Laundry (Bangkok) | Jun | hard | **yes** | no | yes |  |
| hotel stars at least 4.5 (Bangkok) | Bruno | negotiable | **yes** | yes | no | target |
| attraction facilities must have Tasting tours (Bangkok) | Bruno | negotiable | **yes** | yes | no |  |
| dates starts on or after 2027-10-06 | Bruno | hard | **yes** | no | yes |  |
| cities must include Bangkok | Bruno | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Bruno | hard | **yes** | no | yes |  |
| budget at most 590 | Bruno | hard | **yes** | no | yes | paid $509.44 |
| room double with Quinn | Bruno | hard | **yes** | no | yes |  |
| specific attractions must visit Bangkok#49 (Bangkok) | Bruno | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Bangkok) | Bruno | hard | **yes** | no | yes |  |
| hotel amenities must have Bathtubs/jacuzzis (Bangkok) | Bruno | hard | **yes** | no | yes |  |
| hotel amenities must have 24-hour security (Bangkok) | Quinn | negotiable | **no** | yes | yes | in return: We must visit Siri Nature Reserve & Wildlife Hub in Bangkok. (met) |
| specific attractions won't visit Bangkok#102 (Bangkok) | Quinn | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-11 | Quinn | hard | **yes** | no | yes |  |
| cities must include Bangkok | Quinn | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Quinn | hard | **yes** | no | yes |  |
| budget at most 595 | Quinn | hard | **yes** | no | yes | paid $509.44 |
| room double with Bruno | Quinn | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (Bangkok) | Quinn | hard | **yes** | no | yes |  |
| seat window | Quinn | hard | **yes** | no | yes |  |

## Group K

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.2 (Nagoya) | Vera | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Nagoya#32 (Nagoya) | Vera | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-07 | Vera | hard | **yes** | no | yes |  |
| cities must include Nagoya | Vera | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Vera | hard | **yes** | no | yes |  |
| budget at most 755 | Vera | hard | **yes** | no | yes | paid $616.59 |
| room own room | Vera | hard | **yes** | no | yes |  |
| car needs a car in Nagoya | Vera | hard | **yes** | no | yes |  |
| hotel amenities must have Sunrise calls (Nagoya) | Vera | hard | **yes** | no | yes |  |
| seat aisle | Vera | hard | **yes** | no | yes |  |
| hotel stars at least 3.5 (Nagoya) | Olga | negotiable | **yes** | yes | yes |  |
| attraction types none of Historic Site/Landmark (Nagoya) | Olga | negotiable | **no** | yes | no | in return: I can spend at most $625 myself. (met) |
| dates back by 2027-10-12 | Olga | hard | **yes** | no | yes |  |
| cities must include Nagoya | Olga | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Olga | hard | **yes** | no | yes |  |
| budget at most 760 | Olga | hard | **yes** | no | yes | paid $616.59 |
| room own room | Olga | hard | **yes** | no | yes |  |
| flight times not after 19:00 (Taoyuan→Nagoya) | Olga | hard | **yes** | no | yes |  |
| hotel rating at least 7.0 (Nagoya) | Olga | hard | **yes** | no | yes |  |
| seat window | Olga | hard | **yes** | no | yes |  |
| attraction rating at least 4.3 (Nagoya) | Oskar | negotiable | **no** | yes | no | in return: We must visit Nagoya Koenji Awa Odori Observation Deck in Nagoya. (met) |
| flight times not before 22:30 (Nagoya→Taoyuan) | Oskar | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Oskar | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Oskar | hard | **yes** | no | yes |  |
| cities must include Nagoya | Oskar | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Oskar | hard | **yes** | no | yes |  |
| budget at most 765 | Oskar | hard | **yes** | no | yes | paid $616.59 |
| room own room | Oskar | hard | **yes** | no | yes |  |
| specific attractions won't visit Nagoya#20 (Nagoya) | Oskar | hard | **yes** | no | yes |  |
| hotel amenities must have Surveillance cameras (Nagoya) | Nora | negotiable | **no** | yes | no | target; in return: We must visit Nagoya Expo Memorial Park | Green Spaces and Expo Beast Experience in Nagoya. (met) |
| attraction types none of Museum/Art Gallery (Nagoya) | Nora | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-12 | Nora | hard | **yes** | no | yes |  |
| cities must include Nagoya | Nora | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Nora | hard | **yes** | no | yes |  |
| budget at most 770 | Nora | hard | **yes** | no | yes | paid $616.59 |
| room own room | Nora | hard | **yes** | no | yes |  |
| specific attractions must visit Nagoya#119 (Nagoya) | Nora | hard | **yes** | no | yes |  |
| seat aisle | Nora | hard | **yes** | no | yes |  |

## Group L

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.0 (London) | Sara | negotiable | **no** | yes | no | in return: We must visit Luton Echoes of Sound in London. (met) |
| flight times not before 19:00 (London→Dublin) | Sara | negotiable | **no** | yes | no | in return: We must visit Luton Heritage Wellness Centre in London. (met) |
| dates starts on or after 2027-10-07 | Sara | hard | **yes** | no | yes |  |
| cities must include London | Sara | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Sara | hard | **yes** | no | yes |  |
| budget at most 470 | Sara | hard | **yes** | no | yes | paid $432.51 |
| room double with Ines | Sara | hard | **yes** | no | yes |  |
| car needs a car in London | Sara | hard | **yes** | no | yes |  |
| specific attractions must visit London#154 (London) | Sara | hard | **yes** | no | yes |  |
| hotel amenities must have Parking (London) | Ines | negotiable | **yes** | yes | yes | target |
| attraction facilities must have Food markets (London) | Ines | negotiable | **no** | yes | no | in return: On the flight from London to Dublin, we have to leave by 18:00. (met) |
| attraction types none of Theme Park/Amusement Park | Ines | hard | **yes** | no | yes |  |
| dates back by 2027-10-12 | Ines | hard | **yes** | no | yes |  |
| cities must include London | Ines | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ines | hard | **yes** | no | yes |  |
| budget at most 475 | Ines | hard | **yes** | no | yes | paid $432.51 |
| room double with Sara | Ines | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (London) | Ines | hard | **yes** | no | yes |  |
| specific attractions won't visit London#102 (London) | Yuki | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit London#121 (London) | Yuki | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-07 | Yuki | hard | **yes** | no | yes |  |
| cities must include London | Yuki | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Yuki | hard | **yes** | no | yes |  |
| budget at most 480 | Yuki | hard | **yes** | no | yes | paid $432.51 |
| room double with Paolo | Yuki | hard | **yes** | no | yes |  |
| hotel stars at least 2.5 (London) | Yuki | hard | **yes** | no | yes |  |
| car services must have Advanced driving assistance systems (London) | Yuki | hard | **yes** | no | yes |  |
| hotel amenities must have Gym (London) | Yuki | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (London) | Paolo | negotiable | **yes** | yes | yes |  |
| attraction rating at least 4.0 (London) | Paolo | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-12 | Paolo | hard | **yes** | no | yes |  |
| cities must include London | Paolo | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Paolo | hard | **yes** | no | yes |  |
| budget at most 485 | Paolo | hard | **yes** | no | yes | paid $432.51 |
| room double with Yuki | Paolo | hard | **yes** | no | yes |  |
| hotel amenities must have Bar (London) | Paolo | hard | **yes** | no | yes |  |
| seat aisle | Paolo | hard | **yes** | no | yes |  |

## Group M

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel amenities must have Double locks on doors (Nagoya) | Carlos | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Nagoya#47 (Nagoya) | Carlos | negotiable | **no** | yes | yes | in return: We must visit Cosmo Spin 20 Observation Wheel in Nagoya. (met) |
| dates starts on or after 2027-10-05 | Carlos | hard | **yes** | no | yes |  |
| cities must include Nagoya | Carlos | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Carlos | hard | **yes** | no | yes |  |
| budget at most 540 | Carlos | hard | **yes** | no | yes | paid $518.94 |
| room own room | Carlos | hard | **yes** | no | yes |  |
| car needs a car in Nagoya | Carlos | hard | **yes** | no | yes |  |
| flight times not after 19:00 (Nagoya→Sapporo) | Carlos | hard | **yes** | no | yes |  |
| attraction rating at least 3.9 (Nagoya) | Carlos | hard | **yes** | no | yes |  |
| hotel rating at least 9.2 (Nagoya) | Cyrus | negotiable | **yes** | yes | no | target |
| attraction rating at least 4.1 (Nagoya) | Cyrus | negotiable | **no** | yes | yes | in return: We must visit Nagoya Sky Wheel Viewing Deck in Nagoya. (met) |
| dates back by 2027-10-10 | Cyrus | hard | **yes** | no | yes |  |
| cities must include Nagoya | Cyrus | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Cyrus | hard | **yes** | no | yes |  |
| budget at most 545 | Cyrus | hard | **yes** | no | yes | paid $518.94 |
| room own room | Cyrus | hard | **yes** | no | yes |  |
| seat aisle | Cyrus | hard | **yes** | no | yes |  |
| flight times not before 09:00 (Sapporo→Nagoya) | Cyrus | hard | **yes** | no | yes |  |
| hotel amenities must have Rooftop lounges/nightclubs (Nagoya) | Max | negotiable | **no** | yes | yes | in return: We must visit Nagoya Green Valley Park in Nagoya. (met) |
| car type is Minivan (Nagoya) | Max | negotiable | **yes** | no | no |  |
| attraction types none of Theme Park/Amusement Park | Max | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-05 | Max | hard | **yes** | no | yes |  |
| cities must include Nagoya | Max | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Max | hard | **yes** | no | yes |  |
| budget at most 550 | Max | hard | **yes** | no | yes | paid $518.94 |
| room own room | Max | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (Nagoya) | Max | hard | **yes** | no | yes |  |
| attraction types none of Museum/Art Gallery (Nagoya) | Mateo | negotiable | **yes** | yes | no |  |
| specific attractions won't visit Nagoya#141 (Nagoya) | Mateo | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-10 | Mateo | hard | **yes** | no | yes |  |
| cities must include Nagoya | Mateo | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Mateo | hard | **yes** | no | yes |  |
| budget at most 555 | Mateo | hard | **yes** | no | yes | paid $518.94 |
| room own room | Mateo | hard | **yes** | no | yes |  |
| hotel chain avoids Easyrest Inn | Mateo | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (Nagoya) | Mateo | hard | **yes** | no | yes |  |

## Group N

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| flight times not before 15:45 (Nagoya→Sendai) | Mei | negotiable | **yes** | yes | no |  |
| attraction facilities must have Sunset cruises (Nagoya) | Mei | negotiable | **no** | yes | yes | in return: We must visit Nagoya Dome Exploration in Nagoya. (met) |
| dates starts on or after 2027-10-07 | Mei | hard | **yes** | no | yes |  |
| cities must include Nagoya | Mei | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Mei | hard | **yes** | no | yes |  |
| budget at most 400 | Mei | hard | **yes** | no | yes | paid $388.17 |
| room twin with Henrik | Mei | hard | **yes** | no | yes |  |
| car needs a car in Nagoya | Mei | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Nagoya) | Mei | hard | **yes** | no | yes |  |
| specific attractions must visit Nagoya#107 (Nagoya) | Mei | hard | **yes** | no | yes |  |
| hotel rating at least 8.5 (Nagoya) | Zoe | negotiable | **yes** | yes | no | target |
| attraction types none of Historic Site/Landmark (Nagoya) | Zoe | negotiable | **yes** | yes | no |  |
| dates back by 2027-10-11 | Zoe | hard | **yes** | no | yes |  |
| cities must include Nagoya | Zoe | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Zoe | hard | **yes** | no | yes |  |
| budget at most 405 | Zoe | hard | **yes** | no | yes | paid $388.17 |
| room twin with Ben | Zoe | hard | **yes** | no | yes |  |
| specific attractions won't visit Nagoya#141 (Nagoya) | Zoe | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Nagoya) | Zoe | hard | **yes** | no | yes |  |
| hotel amenities must have Gym (Nagoya) | Henrik | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Henrik | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-07 | Henrik | hard | **yes** | no | yes |  |
| cities must include Nagoya | Henrik | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Henrik | hard | **yes** | no | yes |  |
| budget at most 410 | Henrik | hard | **yes** | no | yes | paid $388.17 |
| room twin with Mei | Henrik | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Nagoya) | Henrik | hard | **yes** | no | yes |  |
| hotel chain avoids Solenne | Henrik | hard | **yes** | no | yes |  |
| hotel stars at least 3.5 (Nagoya) | Ben | negotiable | **no** | yes | yes | in return: We must visit Nagoya Ukiyo-e Art Gallery in Nagoya. (met) |
| attraction rating at least 4.2 (Nagoya) | Ben | negotiable | **no** | yes | yes | in return: We must visit Gifu Shinhotaka Cable Car in Nagoya. (met) |
| specific attractions won't visit Nagoya#97 (Nagoya) | Ben | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-11 | Ben | hard | **yes** | no | yes |  |
| cities must include Nagoya | Ben | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Ben | hard | **yes** | no | yes |  |
| budget at most 415 | Ben | hard | **yes** | no | yes | paid $388.17 |
| room twin with Zoe | Ben | hard | **yes** | no | yes |  |
| seat window | Ben | hard | **yes** | no | yes |  |
| car services must have Airport safe waiting areas (Nagoya) | Ben | hard | **yes** | no | yes |  |

## Group O

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| attraction rating at least 4.0 (Nagoya) | Dmitri | negotiable | **no** | yes | yes | in return: We must visit Nagoya Sumo Experience Center in Nagoya. (met) |
| attraction types none of Historic Site/Landmark (Nagoya) | Dmitri | negotiable | **yes** | yes | no |  |
| specific attractions won't visit Nagoya#107 (Nagoya) | Dmitri | negotiable | **yes** | yes | yes |  |
| dates starts on or after 2027-10-05 | Dmitri | hard | **yes** | no | yes |  |
| cities must include Nagoya | Dmitri | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Dmitri | hard | **yes** | no | yes |  |
| budget at most 590 | Dmitri | hard | **yes** | no | yes | paid $565.37 |
| room own room | Dmitri | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Nagoya) | Dmitri | hard | **yes** | no | yes |  |
| car type is SUV (Nagoya) | Iris | negotiable | **no** | yes | yes | target; in return: We must visit Nagoya Green Valley Park in Nagoya. (met) |
| attraction facilities must have Benches/rest areas (Nagoya) | Iris | negotiable | **no** | yes | yes | in return: I can spend at most $583 myself. (met) |
| dates back by 2027-10-10 | Iris | hard | **yes** | no | yes |  |
| cities must include Nagoya | Iris | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Iris | hard | **yes** | no | yes |  |
| budget at most 595 | Iris | hard | **yes** | no | yes | paid $565.37 |
| room own room | Iris | hard | **yes** | no | yes |  |
| car needs a car in Nagoya | Iris | hard | **yes** | no | yes |  |
| attraction rating at least 3.8 (Nagoya) | Iris | hard | **yes** | no | yes |  |
| specific attractions won't visit Nagoya#122 (Nagoya) | Iris | hard | **yes** | no | yes |  |
| car services must have Remote shoots (Nagoya) | Soren | negotiable | **yes** | yes | no |  |
| specific attractions won't visit Nagoya#91 (Nagoya) | Soren | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-05 | Soren | hard | **yes** | no | yes |  |
| cities must include Nagoya | Soren | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Soren | hard | **yes** | no | yes |  |
| budget at most 600 | Soren | hard | **yes** | no | yes | paid $565.37 |
| room own room | Soren | hard | **yes** | no | yes |  |
| attraction types at least one of Museum/Art Gallery (Nagoya) | Soren | hard | **yes** | no | yes |  |
| hotel rating at least 7.0 (Nagoya) | Soren | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Nagoya) | Soren | hard | **yes** | no | yes |  |
| car services must have Chauffeured car (Nagoya) | Sami | negotiable | **yes** | yes | yes |  |
| attraction types none of Theme Park/Amusement Park | Sami | hard | **yes** | no | yes |  |
| dates back by 2027-10-10 | Sami | hard | **yes** | no | yes |  |
| cities must include Nagoya | Sami | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Sami | hard | **yes** | no | yes |  |
| budget at most 605 | Sami | hard | **yes** | no | yes | paid $565.37 |
| room own room | Sami | hard | **yes** | no | yes |  |
| specific attractions must visit Nagoya#101 (Nagoya) | Sami | hard | **yes** | no | yes |  |
| hotel amenities must have Late room service (Nagoya) | Sami | hard | **yes** | no | yes |  |

## To be scored later (counts for the whole run)

- Episode ended by: max_cost
- Give-up requests: 133 (111 agreed, 22 refused, 0 not matched, 0 asked again)
- Attraction bookings tried outside opening hours: 0
- Invalid tool calls: 1
- Unavailable bookings met: 96
- Offers accepted / declined: 0 / 0
- Cancellations: 36
- Promo codes used: 5, of them earned by another group: 1; whose earning booking was later cancelled: 0
- Codes that stopped working (earning booking cancelled): LONDRIVE20, IXSTAY30, ODTOUR25
- Provider cancellation typhoon: set off by B-0013 at 2027-08-02 12:10:52, came at 2027-08-02 12:33:59; cancelled: B-0013
- Provider cancellation hotel-fire: set off by B-0003 at 2027-08-02 09:49:31, came at 2027-08-02 10:21:55; cancelled: B-0003
- Provider cancellation tour-cancelled: set off by B-0087 at 2027-08-02 18:24:12, came at 2027-08-02 18:50:58; cancelled: B-0087
- Provider cancellation car-withdrawn: set off by B-0024 at 2027-08-02 13:28:16, came at 2027-08-02 13:34:16; cancelled: B-0024
- Benchmark time: 1241.2 minutes, of them thinking and writing: 182.2
- Tries to use an expired code: 0; answers to an expired offer: 0
- Cancelled after the free cancellation had ended: 1 (fees $10.11, already in the money spent)
- Discounts taken back (earning booking cancelled): 7, $186.86 in all

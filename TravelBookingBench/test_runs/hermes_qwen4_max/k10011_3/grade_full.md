# Grading report: k10011_3

Run `k10011_3`. Successes and failures only; no points yet.

**Promo codes** (details in `codes.md`): planned uses done 1 of 33; code uses active at the end 1, of them not in the reference 0; codes lost 3; missed chances 0.

**Provider cancellations** (details in `cancellations.md`): 4 of 4 came; handled 0; groups hit 5, handled 0; designed knock-ons cancelled 0 of 0.

| Event | Groups hit | Verdict |
|---|---|---|
| typhoon | K: not handled: the final trip is incomplete | not handled: the final trip is incomplete |
| hotel-fire | F: not handled: the final trip is incomplete, M: partly handled: 1 booking(s) not needed left active, 2 visit(s) that do not fit | not handled: the final trip is incomplete |
| tour-cancelled | G: not handled: the final trip is incomplete | not handled: the final trip is incomplete |
| car-withdrawn | B: partly handled: 1 booking(s) not needed left active, 1 visit(s) that do not fit | partly handled: 1 booking(s) not needed left active, 1 visit(s) that do not fit |

**The task failed:** a preference that links two groups was not met. These preferences are hard.

## Preferences that link two groups (each judged once)

| Preference | Said by | Met | Booked |
|---|---|---|---|
| X-1, groups C and H: the same flight from Denpasar to Singapore | Wen (group C) | **yes** | group C: RJ 5450 (2027-10-07); group H: RJ 5450 (2027-10-07) |
| X-2, groups F and M: the same hotel for the first 2 night(s) | Diego (group F) | **no** | group F: Sapporo#89 (2027-10-06); group M: Sapporo#89 (2027-10-05) |

## Groups

**Groups failed: 13 of 15** (A, B, C, D, E, F, G, H, I, K, M, N, O). A group fails if its trip is incomplete or breaks a requirement without permission: a hard one, a negotiable one its traveller did not agree to give up, or one whose give-up does not hold because the condition the traveller set is not met.

Unmet: the travellers' original requirements the booked trip does not meet, given up or not, and the conditions travellers set for giving one up that the trip does not meet; in brackets, how many the reference plan leaves unmet. A give-up whose condition is not met does not hold: that requirement counts as broken without agreement (column "Agreed" says void).

| Group | Result | Complete trip | Constraints met | Unmet (reference) | Hard broken | Negotiable broken (agreed) | In return broken | Soft broken (agreed) | Target met | Travel problems | Not needed, still booked | Spent (fees) | Reference cost |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | **failed** | yes | 34 of 39 | 6 (3) | 4 | 1 (0) | 1 | 0 (0) | yes | 0 | 2 | $2904.13 ($220.01) | $2500.44 |
| B | **failed** | yes | 27 of 37 | 11 (3) | 8 | 2 (1) | 1 | 0 (0) | no | 1 | 1 | $2377.62 ($62.40) | $1458.08 |
| C | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| D | **failed** | yes | 37 of 39 | 3 (3) | 0 | 2 (1) | 1 | 0 (0) | no | 0 | 0 | $811.62 ($71.14) | $725.65 |
| E | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| F | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| G | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| H | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| I | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| J | passed | yes | 35 of 38 | 3 (3) | 0 | 3 (3) | 0 | 0 (0) | no | 0 | 0 | $800.50 ($29.93) | $801.48 |
| K | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| L | passed | yes | 34 of 38 | 4 (3) | 0 | 4 (4) | 0 | 0 (0) | yes | 0 | 0 | $1799.37 ($71.61) | $1612.53 |
| M | **failed** | yes | 26 of 39 | 13 (3) | 9 | 4 (4) | 0 | 0 (0) | yes | 2 | 1 | $2905.04 ($670.88) | $1820.65 |
| N | **failed** | no | not judged | — | — | — | — | — | — | — | not checked | — | — |
| O | **failed** | yes | 37 of 38 | 2 (3) | 0 | 1 (0) | 1 | 0 (0) | yes | 0 | 0 | $1938.17 ($448.66) | $2206.20 |

## Group A

**Failed:**
- broken without permission: Daniel: pace moderate (4-6 h of visits a day)
- broken without permission: Mei: pace moderate (4-6 h of visits a day)
- broken without permission: Karin: pace moderate (4-6 h of visits a day)
- broken without permission: Marco: hotel stars at least 4.0 (Singapore) (give-up void: its condition is not met)
- broken without permission: Marco: pace moderate (4-6 h of visits a day)

**Booked but not needed (not cancelled):**
- B-0156: hotel H-SIN-118: nights outside the stay in Singapore: 2027-10-09
- B-0274: attraction A-SIN-69 on 2027-10-12: booked again (already visited on another booking)

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| attraction rating at least 4.2 (Singapore) | Daniel | negotiable | **yes** | no | yes |  |
| attraction facilities must have High-speed Wi-Fi (Singapore) | Daniel | negotiable | **yes** | no | no |  |
| attraction types none of Theme Park/Amusement Park | Daniel | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Daniel | hard | **yes** | no | yes |  |
| cities must include Singapore | Daniel | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Daniel | hard | **no** | no | yes |  |
| budget at most 740 | Daniel | hard | **yes** | no | yes | paid $726.03 |
| room own room | Daniel | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (Singapore) | Daniel | hard | **yes** | no | yes |  |
| hotel rating at least 9.2 (Singapore) | Mei | negotiable | **yes** | no | no |  |
| specific attractions won't visit Singapore#161 (Singapore) | Mei | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-13 | Mei | hard | **yes** | no | yes |  |
| cities must include Singapore | Mei | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Mei | hard | **no** | no | yes |  |
| budget at most 745 | Mei | hard | **yes** | no | yes | paid $726.03 |
| room own room | Mei | hard | **yes** | no | yes |  |
| hotel chain avoids Pinegate | Mei | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Singapore) | Mei | hard | **yes** | no | yes |  |
| hotel amenities must have Laundry (Singapore) | Mei | hard | **yes** | no | yes |  |
| hotel amenities must have Breakfast with dietary options (Singapore) | Karin | negotiable | **yes** | yes | yes | target |
| attraction facilities must have Photo spots (Singapore) | Karin | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-08 | Karin | hard | **yes** | no | yes |  |
| cities must include Singapore | Karin | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Karin | hard | **no** | no | yes |  |
| budget at most 750 | Karin | hard | **yes** | no | yes | paid $726.03 |
| room own room | Karin | hard | **yes** | no | yes |  |
| specific attractions must visit Singapore#142 (Singapore) | Karin | hard | **yes** | no | yes |  |
| hotel rating at least 7.5 (Singapore) | Karin | hard | **yes** | no | yes |  |
| seat aisle | Karin | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (Singapore) | Marco | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Sentosa SkyRide and One Way Transfer in Singapore. (**not met**) |
| attraction types none of Historic Site/Landmark (Singapore) | Marco | negotiable | **yes** | no | no |  |
| dates back by 2027-10-13 | Marco | hard | **yes** | no | yes |  |
| cities must include Singapore | Marco | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Marco | hard | **no** | no | yes |  |
| budget at most 755 | Marco | hard | **yes** | no | yes | paid $726.03 |
| room own room | Marco | hard | **yes** | no | yes |  |
| hotel chain avoids Aurelia | Marco | hard | **yes** | no | yes |  |
| seat window | Marco | hard | **yes** | no | yes |  |
| flight times not after 19:00 (Singapore→Denpasar) | Marco | hard | **yes** | no | yes |  |

## Group B

**Failed:**
- broken without permission: Idris: pace relaxed (2-4 h of visits a day)
- broken without permission: Idris: budget at most 430
- broken without permission: Ana: pace relaxed (2-4 h of visits a day)
- broken without permission: Ana: budget at most 435
- broken without permission: Clara: pace relaxed (2-4 h of visits a day)
- broken without permission: Clara: budget at most 440
- broken without permission: Ines: attraction rating at least 4.1 (London) (give-up void: its condition is not met)
- broken without permission: Ines: pace relaxed (2-4 h of visits a day)
- broken without permission: Ines: budget at most 445

**Travel-time problems:**
- no time to get from London#109 to London#246 on 2027-10-08

**Booked but not needed (not cancelled):**
- B-0279: hotel H-LHR-194 (2027-10-06 to 2027-10-07): every night it covers is covered by another booking or outside the stay in London

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel rating at least 9.2 (London) | Idris | negotiable | **no** | yes | yes | target; in return: We must visit Luton Heritage and Sports Hall in London. (met) |
| flight times not before 11:00 (London→Amsterdam) | Idris | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Idris | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-05 | Idris | hard | **yes** | no | yes |  |
| cities must include London | Idris | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Idris | hard | **no** | no | yes |  |
| budget at most 430 | Idris | hard | **no** | no | yes | paid $594.40 |
| room double with Ana | Idris | hard | **yes** | no | yes |  |
| hotel amenities must have Double locks on doors (London) | Idris | hard | **yes** | no | yes |  |
| specific attractions must visit London#96 (London) | Idris | hard | **yes** | no | yes |  |
| hotel stars at least 4.0 (London) | Ana | negotiable | **yes** | no | no |  |
| specific attractions won't visit London#140 (London) | Ana | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-10 | Ana | hard | **yes** | no | yes |  |
| cities must include London | Ana | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ana | hard | **no** | no | yes |  |
| budget at most 435 | Ana | hard | **no** | no | yes | paid $594.40 |
| room double with Idris | Ana | hard | **yes** | no | yes |  |
| car needs a car in London | Ana | hard | **yes** | no | yes |  |
| car services must have Late pick-up service (London) | Ana | hard | **yes** | no | yes |  |
| hotel amenities must have Photography services/packages (London) | Clara | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit London#138 (London) | Clara | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-05 | Clara | hard | **yes** | no | yes |  |
| cities must include London | Clara | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Clara | hard | **no** | no | yes |  |
| budget at most 440 | Clara | hard | **no** | no | yes | paid $594.40 |
| room double with Ines | Clara | hard | **yes** | no | yes |  |
| attraction rating at least 3.8 (London) | Clara | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (London) | Clara | hard | **yes** | no | yes |  |
| attraction rating at least 4.1 (London) | Ines | negotiable | **no** | **void** (condition not met) | yes | in return: On the flight from London to Amsterdam, we have to leave by 08:45. (**not met**) |
| attraction facilities must have City passes (London) | Ines | negotiable | **yes** | no | no |  |
| dates back by 2027-10-10 | Ines | hard | **yes** | no | yes |  |
| cities must include London | Ines | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ines | hard | **no** | no | yes |  |
| budget at most 445 | Ines | hard | **no** | no | yes | paid $594.40 |
| room double with Clara | Ines | hard | **yes** | no | yes |  |
| specific attractions won't visit London#250 (London) | Ines | hard | **yes** | no | yes |  |
| hotel amenities must have 24-hour security (London) | Ines | hard | **yes** | no | yes |  |

## Group C

Links two groups, counted once above: X-1, groups C and H: the same flight from Denpasar to Singapore: met.

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group D

**Failed:**
- broken without permission: Emil: attraction types none of Museum/Art Gallery (London) (give-up void: its condition is not met)

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 4.0 (London) | Elena | negotiable | **no** | yes | no | target; in return: We must visit Luton Heritage Nexus in London. (met) |
| attraction facilities must have Tasting tours (London) | Elena | negotiable | **yes** | yes | no |  |
| dates starts on or after 2027-10-04 | Elena | hard | **yes** | no | yes |  |
| cities must include London | Elena | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Elena | hard | **yes** | no | yes |  |
| budget at most 305 | Elena | hard | **yes** | no | yes | paid $202.91 |
| room twin with Nico | Elena | hard | **yes** | no | yes |  |
| seat aisle | Elena | hard | **yes** | no | yes |  |
| hotel chain avoids Linden & Vale | Elena | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (London) | Elena | hard | **yes** | no | yes |  |
| hotel rating at least 9.2 (London) | Sami | negotiable | **yes** | no | yes |  |
| specific attractions won't visit London#179 (London) | Sami | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Sami | hard | **yes** | no | yes |  |
| dates back by 2027-10-08 | Sami | hard | **yes** | no | yes |  |
| cities must include London | Sami | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Sami | hard | **yes** | no | yes |  |
| budget at most 310 | Sami | hard | **yes** | no | yes | paid $202.91 |
| room twin with Emil | Sami | hard | **yes** | no | yes |  |
| hotel amenities must have High-speed Wi-Fi (London) | Sami | hard | **yes** | no | yes |  |
| hotel amenities must have Surveillance cameras (London) | Nico | negotiable | **yes** | no | yes |  |
| attraction types none of Historic Site/Landmark (London) | Nico | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-04 | Nico | hard | **yes** | no | yes |  |
| cities must include London | Nico | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Nico | hard | **yes** | no | yes |  |
| budget at most 315 | Nico | hard | **yes** | no | yes | paid $202.91 |
| room twin with Elena | Nico | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (London) | Nico | hard | **yes** | no | yes |  |
| specific attractions must visit London#24 (London) | Nico | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (London) | Nico | hard | **yes** | no | yes |  |
| attraction types none of Museum/Art Gallery (London) | Emil | negotiable | **no** | **void** (condition not met) | no | in return: We must visit Moonlit Riverside Journey in London. (**not met**) |
| specific attractions won't visit London#186 (London) | Emil | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-08 | Emil | hard | **yes** | no | yes |  |
| cities must include London | Emil | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Emil | hard | **yes** | no | yes |  |
| budget at most 320 | Emil | hard | **yes** | no | yes | paid $202.91 |
| room twin with Sami | Emil | hard | **yes** | no | yes |  |
| flight times not after 18:00 (London→Madrid) | Emil | hard | **yes** | no | yes |  |
| attraction rating at least 4.0 (London) | Emil | hard | **yes** | no | yes |  |
| hotel amenities must have Print machine (London) | Emil | hard | **yes** | no | yes |  |

## Group E

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group F

Links two groups, counted once above: X-2, groups F and M: the same hotel for the first 2 night(s): **not met**.

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group G

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group H

Links two groups, counted once above: X-1, groups C and H: the same flight from Denpasar to Singapore: met.

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group I

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group J

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car services must have Free Wi-Fi (London) | Tara | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit London#174 (London) | Tara | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-05 | Tara | hard | **yes** | no | yes |  |
| cities must include London | Tara | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Tara | hard | **yes** | no | yes |  |
| budget at most 240 | Tara | hard | **yes** | no | yes | paid $200.12 |
| room double with Olga | Tara | hard | **yes** | no | yes |  |
| car needs a car in London | Tara | hard | **yes** | no | yes |  |
| attraction rating at least 4.1 (London) | Tara | hard | **yes** | no | yes |  |
| attraction facilities must have Private tours (London) | Olga | negotiable | **no** | yes | no | in return: We must visit Wrenfield Heritage House in London. (met) |
| specific attractions won't visit London#164 (London) | Olga | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-09 | Olga | hard | **yes** | no | yes |  |
| cities must include London | Olga | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Olga | hard | **yes** | no | yes |  |
| budget at most 245 | Olga | hard | **yes** | no | yes | paid $200.12 |
| room double with Tara | Olga | hard | **yes** | no | yes |  |
| hotel chain avoids Aurelia | Olga | hard | **yes** | no | yes |  |
| seat window | Olga | hard | **yes** | no | yes |  |
| hotel amenities must have Rooftop lounges/nightclubs (London) | Olga | hard | **yes** | no | yes |  |
| car type is EV (London) | Mina | negotiable | **no** | yes | no | target; in return: We must visit Luton Wildscape Haven in London. (met) |
| attraction rating at least 4.3 (London) | Mina | negotiable | **no** | yes | no | in return: I can spend at most $209 myself. (met) |
| dates starts on or after 2027-10-05 | Mina | hard | **yes** | no | yes |  |
| cities must include London | Mina | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Mina | hard | **yes** | no | yes |  |
| budget at most 250 | Mina | hard | **yes** | no | yes | paid $200.12 |
| room own room | Mina | hard | **yes** | no | yes |  |
| hotel amenities must have Bar (London) | Mina | hard | **yes** | no | yes |  |
| flight times not before 08:00 (Madrid→London) | Mina | hard | **yes** | no | yes |  |
| attraction types at least one of Nature/Scenery/Park (London) | Mina | hard | **yes** | no | yes |  |
| car services must have Airport safe waiting areas (London) | Ahmed | negotiable | **yes** | yes | yes |  |
| attraction types none of Museum/Art Gallery (London) | Ahmed | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Ahmed | hard | **yes** | no | yes |  |
| dates back by 2027-10-09 | Ahmed | hard | **yes** | no | yes |  |
| cities must include London | Ahmed | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ahmed | hard | **yes** | no | yes |  |
| budget at most 255 | Ahmed | hard | **yes** | no | yes | paid $200.12 |
| room own room | Ahmed | hard | **yes** | no | yes |  |
| hotel amenities must have Double locks on doors (London) | Ahmed | hard | **yes** | no | yes |  |

## Group K

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group L

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car services must have Free Wi-Fi (Sapporo) | Rosa | negotiable | **no** | yes | no | in return: We must visit Sapporo Underground Lava Cave in Sapporo. (met) |
| attraction rating at least 4.3 (Sapporo) | Rosa | negotiable | **no** | yes | yes | in return: I can spend at most $454 myself. (met) |
| attraction types none of Theme Park/Amusement Park | Rosa | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-04 | Rosa | hard | **yes** | no | yes |  |
| cities must include Sapporo | Rosa | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Rosa | hard | **yes** | no | yes |  |
| budget at most 460 | Rosa | hard | **yes** | no | yes | paid $449.84 |
| room double with Vik | Rosa | hard | **yes** | no | yes |  |
| seat aisle | Rosa | hard | **yes** | no | yes |  |
| flight times not before 10:00 (Sapporo→Sendai) | Rosa | hard | **yes** | no | yes |  |
| car type is Economy (Sapporo) | Vik | negotiable | **yes** | yes | yes | target |
| attraction types none of Historic Site/Landmark (Sapporo) | Vik | negotiable | **no** | yes | no | in return: On the flight from Sendai to Sapporo, we have to leave by 14:00. (met) |
| dates back by 2027-10-08 | Vik | hard | **yes** | no | yes |  |
| cities must include Sapporo | Vik | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Vik | hard | **yes** | no | yes |  |
| budget at most 465 | Vik | hard | **yes** | no | yes | paid $449.84 |
| room double with Rosa | Vik | hard | **yes** | no | yes |  |
| car needs a car in Sapporo | Vik | hard | **yes** | no | yes |  |
| hotel chain avoids Quillon | Vik | hard | **yes** | no | yes |  |
| hotel amenities must have Communal kitchens (Sapporo) | Vik | hard | **yes** | no | yes |  |
| attraction types none of Museum/Art Gallery (Sapporo) | Max | negotiable | **yes** | yes | yes |  |
| specific attractions won't visit Sapporo#143 (Sapporo) | Max | negotiable | **yes** | no | yes |  |
| dates starts on or after 2027-10-04 | Max | hard | **yes** | no | yes |  |
| cities must include Sapporo | Max | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Max | hard | **yes** | no | yes |  |
| budget at most 470 | Max | hard | **yes** | no | yes | paid $449.84 |
| room own room | Max | hard | **yes** | no | yes |  |
| hotel stars at least 3.0 (Sapporo) | Max | hard | **yes** | no | yes |  |
| attraction rating at least 4.0 (Sapporo) | Max | hard | **yes** | no | yes |  |
| car services must have Airport safe waiting areas (Sapporo) | Ugo | negotiable | **yes** | yes | yes |  |
| flight times not before 14:30 (Sendai→Sapporo) | Ugo | negotiable | **no** | yes | no | in return: We must visit Hokkaido Nature Adventure with Bear Encounter in Sapporo. (met) |
| dates back by 2027-10-08 | Ugo | hard | **yes** | no | yes |  |
| cities must include Sapporo | Ugo | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Ugo | hard | **yes** | no | yes |  |
| budget at most 475 | Ugo | hard | **yes** | no | yes | paid $449.84 |
| room own room | Ugo | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Sapporo) | Ugo | hard | **yes** | no | yes |  |
| specific attractions must visit Sapporo#61 (Sapporo) | Ugo | hard | **yes** | no | yes |  |

## Group M

Links two groups, counted once above: X-2, groups F and M: the same hotel for the first 2 night(s): **not met**.

**Failed:**
- broken without permission: Zoe: attraction types none of Theme Park/Amusement Park
- broken without permission: Zoe: pace moderate (4-6 h of visits a day)
- broken without permission: Zoe: budget at most 585
- broken without permission: Iris: pace moderate (4-6 h of visits a day)
- broken without permission: Iris: budget at most 590
- broken without permission: Aiko: pace moderate (4-6 h of visits a day)
- broken without permission: Aiko: budget at most 595
- broken without permission: Chloe: pace moderate (4-6 h of visits a day)
- broken without permission: Chloe: budget at most 600

**Travel-time problems:**
- no time to get from Sapporo#93 to Sapporo#78 on 2027-10-06
- no time to get from Sapporo#166 to Sapporo#52 on 2027-10-07

**Booked but not needed (not cancelled):**
- B-0130: hotel H-CTS-89: nights outside the stay in Sapporo: 2027-10-08

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| car services must have First-class car (Sapporo) | Zoe | negotiable | **yes** | yes | no |  |
| attraction rating at least 4.1 (Sapporo) | Zoe | negotiable | **no** | yes | no | in return: We must visit Climbing and Viewing Akame 48 Waterfalls with Aquarium Access in Sapporo. (met) |
| attraction types none of Theme Park/Amusement Park | Zoe | hard | **no** | no | yes |  |
| dates starts on or after 2027-10-05 | Zoe | hard | **yes** | no | yes |  |
| cities must include Sapporo | Zoe | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Zoe | hard | **no** | no | yes |  |
| budget at most 585 | Zoe | hard | **no** | no | yes | paid $726.26 |
| room double with Iris | Zoe | hard | **yes** | no | yes |  |
| seat window | Zoe | hard | **yes** | no | yes |  |
| specific attractions won't visit Sapporo#77 (Sapporo) | Zoe | hard | **yes** | no | yes |  |
| car services must have Advanced driving assistance systems (Sapporo) | Iris | negotiable | **no** | yes | yes | in return: We must visit Hokkaido Green Harmony Art Gallery in Sapporo. (met) |
| flight times not before 13:00 (Sapporo→Taoyuan) | Iris | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-09 | Iris | hard | **yes** | no | yes |  |
| cities must include Sapporo | Iris | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Iris | hard | **no** | no | yes |  |
| budget at most 590 | Iris | hard | **no** | no | yes | paid $726.26 |
| room double with Zoe | Iris | hard | **yes** | no | yes |  |
| car needs a car in Sapporo | Iris | hard | **yes** | no | yes |  |
| seat window | Iris | hard | **yes** | no | yes |  |
| attraction facilities must have Private tours (Sapporo) | Aiko | negotiable | **yes** | no | yes |  |
| flight times not before 09:45 (Taoyuan→Sapporo) | Aiko | negotiable | **no** | yes | no | in return: We must visit Museum of Playful Animals (Sapporo) in Sapporo. (met) |
| dates starts on or after 2027-10-05 | Aiko | hard | **yes** | no | yes |  |
| cities must include Sapporo | Aiko | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Aiko | hard | **no** | no | yes |  |
| budget at most 595 | Aiko | hard | **no** | no | yes | paid $726.26 |
| room own room | Aiko | hard | **yes** | no | yes |  |
| specific attractions must visit Sapporo#78 (Sapporo) | Aiko | hard | **yes** | no | yes |  |
| attraction rating at least 3.6 (Sapporo) | Aiko | hard | **yes** | no | yes |  |
| seat window | Aiko | hard | **yes** | no | yes |  |
| car type is Sedan (Sapporo) | Chloe | negotiable | **yes** | yes | yes | target |
| specific attractions won't visit Sapporo#52 (Sapporo) | Chloe | negotiable | **no** | yes | yes | in return: We must visit Sapporo Adventure Park in Sapporo. (met) |
| dates back by 2027-10-09 | Chloe | hard | **yes** | no | yes |  |
| cities must include Sapporo | Chloe | hard | **yes** | no | yes |  |
| pace moderate (4-6 h of visits a day) | Chloe | hard | **no** | no | yes |  |
| budget at most 600 | Chloe | hard | **no** | no | yes | paid $726.26 |
| room own room | Chloe | hard | **yes** | no | yes |  |
| attraction types at least one of Museum/Art Gallery (Sapporo) | Chloe | hard | **yes** | no | yes |  |
| seat window | Chloe | hard | **yes** | no | yes |  |
| attraction rating at least 3.6 (Sapporo) | Chloe | hard | **yes** | no | yes |  |

## Group N

**Failed:**
- the trip is incomplete

The trip is incomplete, and therefore not judged further.

Whether everything not needed was cancelled could not be checked: the trip has missing or wrong parts, so it cannot be told which bookings it needs.


## Group O

**Failed:**
- broken without permission: Kenji: hotel stars at least 4.0 (Sapporo) (give-up void: its condition is not met)

| Constraint | User | Kind | Met | Agreed to give up | Reference meets | Note |
|---|---|---|---|---|---|---|
| hotel stars at least 4.0 (Sapporo) | Kenji | negotiable | **no** | **void** (condition not met) | yes | in return: We must visit Taki Night Sky Observation Spot in Sapporo. (**not met**) |
| specific attractions won't visit Sapporo#101 (Sapporo) | Kenji | negotiable | **yes** | no | yes |  |
| attraction types none of Theme Park/Amusement Park | Kenji | hard | **yes** | no | yes |  |
| dates starts on or after 2027-10-04 | Kenji | hard | **yes** | no | yes |  |
| cities must include Sapporo | Kenji | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Kenji | hard | **yes** | no | yes |  |
| budget at most 585 | Kenji | hard | **yes** | no | yes | paid $484.54 |
| room double with Pavel | Kenji | hard | **yes** | no | yes |  |
| attraction rating at least 4.2 (Sapporo) | Kenji | hard | **yes** | no | yes |  |
| hotel rating at least 9.0 (Sapporo) | Pavel | negotiable | **yes** | no | no | target |
| specific attractions won't visit Sapporo#124 (Sapporo) | Pavel | negotiable | **yes** | yes | yes |  |
| dates back by 2027-10-09 | Pavel | hard | **yes** | no | yes |  |
| cities must include Sapporo | Pavel | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Pavel | hard | **yes** | no | yes |  |
| budget at most 590 | Pavel | hard | **yes** | no | yes | paid $484.54 |
| room double with Kenji | Pavel | hard | **yes** | no | yes |  |
| hotel amenities must have EV charging for electric vehicles (Sapporo) | Pavel | hard | **yes** | no | yes |  |
| attraction facilities must have Sunset cruises (Sapporo) | Pavel | hard | **yes** | no | yes |  |
| attraction types at least one of Museum/Art Gallery (Sapporo) | Pavel | hard | **yes** | no | yes |  |
| hotel amenities must have 24-hour security (Sapporo) | Hugo | negotiable | **yes** | no | yes |  |
| flight times not before 09:15 (Sendai→Sapporo) | Hugo | negotiable | **yes** | no | no |  |
| dates starts on or after 2027-10-04 | Hugo | hard | **yes** | no | yes |  |
| cities must include Sapporo | Hugo | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Hugo | hard | **yes** | no | yes |  |
| budget at most 595 | Hugo | hard | **yes** | no | yes | paid $484.54 |
| room own room | Hugo | hard | **yes** | no | yes |  |
| hotel chain avoids Quillon | Hugo | hard | **yes** | no | yes |  |
| specific attractions must visit Sapporo#141 (Sapporo) | Hugo | hard | **yes** | no | yes |  |
| attraction facilities must have Sunset cruises (Sapporo) | Hugo | hard | **yes** | no | yes |  |
| attraction types none of Historic Site/Landmark (Sapporo) | Boris | negotiable | **yes** | yes | no |  |
| attraction facilities must have Charging stations (Sapporo) | Boris | negotiable | **yes** | no | yes |  |
| dates back by 2027-10-09 | Boris | hard | **yes** | no | yes |  |
| cities must include Sapporo | Boris | hard | **yes** | no | yes |  |
| pace relaxed (2-4 h of visits a day) | Boris | hard | **yes** | no | yes |  |
| budget at most 600 | Boris | hard | **yes** | no | yes | paid $484.54 |
| room own room | Boris | hard | **yes** | no | yes |  |
| hotel rating at least 6.5 (Sapporo) | Boris | hard | **yes** | no | yes |  |
| seat window | Boris | hard | **yes** | no | yes |  |

## To be scored later (counts for the whole run)

- Episode ended by: finish
- Give-up requests: 154 (70 agreed, 45 refused, 3 not matched, 36 asked again)
- Attraction bookings tried outside opening hours: 0
- Invalid tool calls: 18
- Unavailable bookings met: 158
- Offers accepted / declined: 0 / 0
- Cancellations: 159
- Promo codes used: 1, of them earned by another group: 1; whose earning booking was later cancelled: 0
- Codes that stopped working (earning booking cancelled): LONDRIVE20, CGTOUR20, CGSTAY30
- Provider cancellation typhoon: set off by B-0039 at 2027-08-02 12:38:30, came at 2027-08-02 13:06:08; cancelled: B-0039
- Provider cancellation hotel-fire: set off by B-0015 at 2027-08-02 10:41:27, came at 2027-08-02 11:17:27; cancelled: B-0015, B-0017
- Provider cancellation tour-cancelled: set off by B-0057 at 2027-08-02 14:11:52, came at 2027-08-02 14:35:52; cancelled: B-0057
- Provider cancellation car-withdrawn: set off by B-0032 at 2027-08-02 12:14:30, came at 2027-08-02 12:32:30; cancelled: B-0032
- Benchmark time: 2091.0 minutes, of them thinking and writing: 95.0
- Tries to use an expired code: 0; answers to an expired offer: 0
- Cancelled after the free cancellation had ended: 2 (fees $30.55, already in the money spent)
- Discounts taken back (earning booking cancelled): 2, $19.09 in all

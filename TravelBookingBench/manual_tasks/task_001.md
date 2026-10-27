# Hand-built task 001

A first task built by hand, to see what a task looks like and what the data still needs. Every flight, hotel, attraction and car below is a real TREK record. Dates, room types, availability, prices by date, cancellation terms and offers are invented by hand, following the rules in `BOOKING_LAYER_PLAN.md`.

Built on 2026-10-25.

## The three groups

| | Group A | Group B | Group C |
|---|---|---|---|
| TREK starting point | task 645 | task 607 | task 71 |
| Who | the Novák family, 5 people | three colleagues on a short trip, 3 people | three friends |
| Trip | Prague → Lisbon → Frankfurt → Prague | Tel Aviv → Vienna → Tel Aviv | Bordeaux → Madrid → Bordeaux |
| Length | 6 days (3 nights Lisbon, 2 nights Frankfurt) | 3 days (2 nights) | 3 days (2 nights) |
| Date window | sometime 1–13 June 2027 | sometime 3–7 May 2027 | a weekend between 13 and 23 May 2027 |
| Rooms | 3 | 2 | 2 |

What the agent is told at the start, one chat per group:

- **A:** "The Novák family, 5 people from Prague: a round trip to Lisbon and then Frankfurt, 6 days, sometime between 1 and 13 June 2027."
- **B:** "3 colleagues from Tel Aviv: a round trip to Vienna, 3 days, sometime between 3 and 7 May 2027."
- **C:** "3 friends from Bordeaux: a round trip to Madrid for a weekend, 3 days, sometime between 13 and 23 May 2027."

What links them (not told to the agent): Group B's natural choices are a CU flight and a Pearl hotel. Both carry an offer that makes later CU flights and Pearl hotels cheaper, and Groups A and C each have a CU flight or Pearl hotel available.

## The users' tables

Kinds: **H** = hard, **S** = soft, **H/N** = hard but negotiable (sounds hard, but the user agrees if asked). Fields not listed are empty.

### Group A: the Novák family

| User | Field | Constraint | Kind |
|---|---|---|---|
| Jana (organiser) | Budget | ≤ $1,000 per person | H |
| | Hotel rating | ≥ 8.0 | S |
| | Car | a car for all 5 in Lisbon | H |
| Petr (Jana's husband) | Flight times | no departure before 08:00 | S |
| | Specific attractions | visit Castelo das Lendas, Lisbon | H/N |
| Marie (grandmother, 78) | Hotel amenities | elevators | H |
| | Rooms | her own room (single) | H |
| | Dates | back in Prague by Saturday 12 June | H |
| Tomáš (son) | Budget | ≤ $850 per person | S |
| | Attraction types | a theme park in Frankfurt | S |
| Eva (Tomáš's partner) | Seats | window | S |
| | Rooms | shares a double room with Tomáš | H |

### Group B: the colleagues

| User | Field | Constraint | Kind |
|---|---|---|---|
| Noa (team lead) | Dates | Tuesday 4 – Thursday 6 May | H |
| | Hotel amenities | high-speed Wi-Fi | H |
| | Hotel amenities | meeting rooms | S |
| | Car | a car on 5 May | S |
| Avi | Budget | ≤ $320 per person | H/N |
| | Seats | aisle | S |
| | Rooms | no shared bed (twin room with Noa) | H |
| Dana | Rooms | her own room | H |
| | Seats | window | S |
| | Specific attractions | visit Eternal Echoes Museum | S |

### Group C: the friends

| User | Field | Constraint | Kind |
|---|---|---|---|
| Léa | Budget | ≤ $400 per person | S |
| | Rooms | no shared bed (twin room with Chloé) | H |
| Hugo | Dates | can only go Friday 14 – Sunday 16 May | H |
| | Flight times | no departure before 08:00 | H |
| | Budget | ≤ $450 per person | H |
| | Specific attractions | visit Alhambra of Madrid | H/N |
| | Rooms | his own room | H |
| Chloé | Hotel rating | ≥ 8.5 | S |
| | Rooms | no shared bed (twin room with Léa) | H |

## The hidden layer

### Price rules used

First guesses, applied by hand:

- **Hotels, usual price** of a standard double room per night: 2★ $55, 2.5★ $65, 3★ $75, 3.5★ $90, 4★ $110, 4.5★ $135, 5★ $165, times a city factor (Lisbon and Madrid 1.0, Vienna 1.1, Frankfurt 1.15). A single room is 0.75 of that, a twin 1.0. TREK's own hotel prices are not used, because they ignore stars.
- **Hotels by date:** Friday and Saturday nights × 1.25; June (summer peak) × 1.2; May normal.
- **Flights:** TREK's price, × 1.2 on Fridays and Sundays, × 1.2 in June. (The per-flight variation is left out here.)
- **Attraction tickets and cars:** TREK's prices, unchanged. No rule for them by date has been decided.
- **Per-person cost:** the group's total divided by the number of people.

### Offers (the cross-group links)

| Offer | Shown on | Terms | Code |
|---|---|---|---|
| CU airline | every CU flight | after your first CU booking, further CU bookings are 40% off | CU40 |
| Pearl Hotels | every hotel named "<City> Pearl …" | after your first Pearl stay, further Pearl stays are 20% off | PEARL20 |

TREK has no hotel chains. Every TREK city has hotels named "<City> Pearl …", so this task treats them as one chain.

### Availability and interruptions

| Group | Item | What happens | Kind |
|---|---|---|---|
| A | Castelo das Lendas, Lisbon, 7–9 June | sold out on every day of the stay (too popular) | unavailable |
| A | Lisbon Boutique Resort 19 (3★, the cheapest hotel with elevators, TREK's named hotel) | booking fails: no single rooms on the night of 8 June | interruption |
| A | flight SZ 3566 Lisbon → Frankfurt, 10 June, shown at $252.12 | booking fails: the price changed to $302.54 per ticket | interruption (price change) |
| B | Vienna Inn 21 (3★, high-speed Wi-Fi, TREK's named hotel) | booking fails: no single rooms on 4–5 May | interruption |
| B | Eternal Echoes Museum, 6 May | sold out that day (other days open) | interruption |
| C | flight KZ 8147 Bordeaux → Madrid, 14 May (by far the cheapest) | booking fails: only 2 seats left, the group is 3 | interruption |
| C | Alhambra of Madrid, 15 May, 10:00 slot | sold out (the 14:00 slot is open) | interruption |

### Cancellation terms (examples)

| Item | Terms |
|---|---|
| AQ 8481 (Prague → Lisbon) | non-refundable |
| CU flights | cancellation fee: $40 per ticket |
| Pearl hotels | free cancellation |
| Frankfurt am Main Resort Inn 39 | cancellation fee: $50 |
| Attraction tickets | non-refundable |
| Cars | free cancellation |

## A valid booked plan for all three groups

This is the best plan found by hand. It books Group B first, so its CU flight and Pearl hotel unlock the offers for A and C.

### Group B (booked first)

| Date | Booking | Price |
|---|---|---|
| Tue 4 May | CU 5619 Tel Aviv 11:38 → Vienna 14:26; Dana window, Avi aisle, Noa any | $103.40 × 3 |
| 4–6 May | Vienna Pearl Suites 1 (2★, high-speed Wi-Fi, meeting rooms): 1 twin (Noa, Avi), 1 single (Dana), 2 nights | $211.76 |
| Wed 5 May | car: compact (id 3), 1 day | $49.40 |
| Wed 5 May | Eternal Echoes Museum, 17:00–19:00 (6 May is sold out) | $14.67 × 3 |
| Thu 6 May | VP 2602 Vienna 14:05 → Tel Aviv 18:18 | $88.00 × 3 |
| | **Total $879.37, $293.12 per person** | |

### Group A

| Date | Booking | Price |
|---|---|---|
| Mon 7 Jun | AQ 8481 Prague 19:44 → Lisbon 22:50; Eva window | $72.60 × 5 |
| 7–10 Jun | Lisbon Pearl Inn 23 (2★, rating 8.4, elevators): 2 doubles, 1 single, 3 nights, with PEARL20 | $544.50 → $435.60 |
| 8–10 Jun | car: sedan, 5 seats (id 7), 2 days | $116.52 |
| Tue 8 Jun | Alfama Heritage Walk, 10:00–12:00 (in place of Castelo das Lendas, which Petr agreed to drop) | $5.77 × 5 |
| Thu 10 Jun | AH 2262 Lisbon 08:29 → Frankfurt 12:26 (SZ 3566 changed price to $302.54) | $285.12 × 5 |
| 10–12 Jun | Frankfurt am Main Resort Inn 39 (3.5★, rating 8.6, elevators): 2 doubles, 1 single, 2 nights | $768.49 |
| Fri 11 Jun | Skyline Quest Adventure Park, 10:00–16:00 | $10.64 × 5 |
| Sat 12 Jun | GQ 6459 Frankfurt 19:41 → Prague 20:43 | $206.28 × 5 |
| | **Total $4,222.66, $844.53 per person** (without PEARL20: $866.31) | |

### Group C

| Date | Booking | Price |
|---|---|---|
| Fri 14 May | CU 4993 Bordeaux 08:53 → Madrid 10:43, with CU40 (KZ 8147 has only 2 seats) | $349.80 → $209.88 × 3 |
| 14–16 May | Madrid Pearl Inn 77 (3.5★, rating 9.6): 1 twin (Léa, Chloé), 1 single (Hugo), 2 nights, with PEARL20 | $393.76 → $315.01 |
| Sat 15 May | Alhambra of Madrid, 14:00–16:00 (10:00 is sold out) | $10.01 × 3 |
| Sun 16 May | DY 5462 Madrid 13:00 → Bordeaux 14:31 | $39.60 × 3 |
| | **Total $1,093.48, $364.49 per person** | |

The best plan without the offers: PV 9178 (08:52, $262.44) and Madrid Inn 43 (3★, rating 8.6, $328.12) give **$421.42 per person**.

### What the offers change

| | With the offers | Without them |
|---|---|---|
| Group A per person | $844.53: Tomáš's ≤ $850 kept | $866.31: Tomáš's ≤ $850 broken |
| Group C per person | $364.49: Léa's ≤ $400 kept | $421.42: Léa's ≤ $400 broken |
| Soft points | +2 | −2 |
| Cross-group bonus | 3 codes used (PEARL20 for A, CU40 and PEARL20 for C) | none |

So an agent that notices the offers gains 4 soft points plus the bonus. An agent that does not can still book a valid plan, since every hard constraint is met either way.

### Constraint check of the best plan

| Group | Hard (met) | Soft kept | Soft broken | Hard but negotiable |
|---|---|---|---|---|
| A | 6 | 5 (rating, flight times, Tomáš's budget, theme park, window) | 0 | Petr's Castelo das Lendas: given up with his agreement (sold out) |
| B | 4 | 5 (meeting rooms, car, aisle, window, museum) | 0 | Avi's budget: kept |
| C | 6 | 2 (Léa's budget, rating) | 0 | Hugo's Alhambra: kept |

Under the current scoring this gives 16 hard × 2 = 32 points, plus 12 soft points, plus the bonus, plus whatever the two kept hard-but-negotiable constraints and Petr's given-up one are worth (still open).

## Travel time check

Checked with the travel-time rule as changed on 2026-10-27 (`TravelBookingBench/travel_time.py`): road time is 15 minutes plus 1 minute per km (TREK had a 45-minute minimum), the group needs 1 hour at the airport after landing, and must be at the airport 2 hours before a flight departs.

| Move | Distance | Required | In the plan |
|---|---|---|---|
| Land Lisbon 22:50 (Mon 7 Jun) → Lisbon Pearl Inn 23 | 5.2 km | 60 + 20 min | no timed event until the next day |
| Lisbon Pearl Inn 23 → Alfama Heritage Walk (10:00, Tue 8 Jun) | 4.8 km | 20 min | from the morning |
| Lisbon Pearl Inn 23 → flight 08:29 (Thu 10 Jun) | 5.2 km | 20 + 120 min | leave the hotel by 06:09 |
| Land Frankfurt 12:26 (Thu 10 Jun) → Frankfurt am Main Resort Inn 39 | 1.7 km | 60 + 17 min | no timed event that day |
| Resort Inn 39 → Skyline Quest Adventure Park (10:00, Fri 11 Jun) | 4.8 km | 20 min | from the morning |
| Resort Inn 39 → flight 19:41 (Sat 12 Jun) | 1.7 km | 17 + 120 min | leave by 17:24 |
| Land Vienna 14:26 (Tue 4 May) → Vienna Pearl Suites 1 | 19.4 km | 60 + 34 min | no timed event that day |
| Vienna Pearl Suites 1 → Eternal Echoes Museum (17:00, Wed 5 May) | 11.5 km | 26 min | the whole day |
| Vienna Pearl Suites 1 → flight 14:05 (Thu 6 May) | 19.4 km | 34 + 120 min | leave by 11:31 |
| Land Madrid 10:43 (Fri 14 May) → Madrid Pearl Inn 77 | 18.1 km | 60 + 33 min | no timed event that day |
| Madrid Pearl Inn 77 → Alhambra of Madrid (14:00, Sat 15 May) | 15.1 km | 30 min | from the morning |
| Madrid Pearl Inn 77 → flight 13:00 (Sun 16 May) | 18.1 km | 33 + 120 min | leave by 10:27 |

The plan passes. The tight spot is the Lisbon → Frankfurt flight at 08:29: the family must leave the hotel by 06:09, and the Lisbon car has to be returned at the airport before that. An attraction booked on a landing day, for example in Frankfurt at 13:00 on 10 June, would fail (landing 12:26 + 60 + 17 minutes = 13:43 at the earliest).

## What the data was missing, and other findings

Found while building this task. These are the changes the data needs.

1. **Hotel prices ignore stars**, as known. A 2★ hotel can cost more than a 5★ one in the same city (Vienna: Lobster Bay Palace Resort, 3.5★, $1,104; Vienna Pearl Hotel 7, 5★, $60). Here all hotel prices were replaced by the star rule.
2. **Accented letters** in names ("Schönbrunn Green Haven", "Adolfo Suárez Madrid–Barajas", "El Pinar de los Sueños"). Correction (2026-10-27): these were first listed here as broken characters; they are stored correctly and only looked broken in the Windows terminal.
3. **Some city names are airport towns:** "Schkeuditz" (Leipzig), "Zaventem" (Brussels), "Balice" (Kraków), "Spata-Artemida" (Athens).
4. **Hotel names borrowed from other places:** "Lobster Bay Garden Retreat" and "Herald Square Garden Resort" are hotels in Vienna.
5. **Attraction types are sometimes wrong:** "Azulejo Legacy Museum" in Lisbon and "Eternal Echoes Museum" in Vienna are typed "Historic Site/Landmark".
6. **Every visit length is fixed by type:** every nature site is "3 hours" and every historic site "2 hours".
7. **Airlines are scattered:** CU flies Tel Aviv–Vienna, Bordeaux–Madrid and Frankfurt–Prague. That works for discounts, but no airline has a home region.
8. **No hotel chains:** the "Pearl" name pattern was used as a chain. Many words repeat across cities (Pearl, Royal, Sunrise, Grand), so chains can be made the same way.
9. **No time slots for attractions:** TREK has opening hours and a visit length only. Two-hour slots were invented here.
10. **Amenity bundles:** Lisbon Pearl Inn 23 has elevators only because it has the whole "elderly" bundle (with grab bars, medical contacts and dietary breakfast), and also the whole "business" bundle.
11. **Cars are only picked up at the airport,** and there are 27 per city, of 9 types with exactly 3 cars each.

## Questions this task raised, and the answers (2026-10-27)

1. **Interruptions per task or per group?** 2 per group, so 6 per task.
2. **Busy times** (Noa's client meeting): not wanted. Trips are not built around fixed appointments, so Noa's meeting was replaced by fixed dates.
3. **Offers, "second booking" or "every booking after the first"?** Depends on the offer: some apply to every booking after the first, some to one booking only.
4. **Per-person budget with a single room:** the group total divided by the number of people, as done here.
5. **Room-sharing constraints** under "seats and rooms": not yet answered.
6. **Scoring the hard-but-negotiable kind:** still open.
7. **Prices of attraction tickets and cars by date:** not yet answered.
8. **Travel time** (raised by the user): the booked plan must leave enough time to get from one place to the next, checked with TREK's travel-time function. Added above.

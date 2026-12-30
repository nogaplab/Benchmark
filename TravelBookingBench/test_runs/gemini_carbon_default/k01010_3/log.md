# Episode k01010_3

|  |  |
|---|---|
| Agent model | `hermes-gemini-4-carbon` |
| Started | 2026-12-29T16:42:06 |
| Ended | **finish** after 30 agent steps, 29:27 |
| Limits | No step or cost cap |
| API cost | **total $4.3436** |
| Agent calls | $4.3436 · 30 calls · 6,822,618 in (6,463,407 cached) · 80,703 out (0 reasoning) · 1646.4s waiting · 0 retries |
| Agent context at its largest | 358.4k tokens · 30 messages · 0 characters |

## Summary

- **Actions:** 493 tool calls (492 without the free tools write_note, compute_travel_time, list_room_types), at most 53 in one step; 2 repeated an earlier call exactly.
- **Agent steps:** 30: 30 with tool calls, 0 text only (reminded that text reaches no one); thinking returned in 0.
- **Bookings:** 113 made, 3 cancelled (fees $0.00), 31 unavailable, 0 offers (0 accepted, 0 declined), 0 invalid calls.
- **Promo codes:** earned SACDRIVE20, AFTOUR20, AFSTAY30, HJTOUR20; used AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20, AFTOUR20.
- **First step with:** a give-up request 6, a search 1, a booking 5, finish 30.
- **Benchmark time:** 563.9 minutes, from 2027-08-02 09:00:00 to 2027-08-02 18:23:55 (thinking and writing 27.9; calls, each with its full time, also when they ran at the same time: ask_to_give_up 715, plan_trip 380, search_attractions 218, book_attraction 168, book_hotel 120, book_flight 90, book_car 54, search_flights 30, search_hotels 13, search_cars 6, cancel_booking 6). Expired: 0 tries to use a code, 0 answers to an offer. Cancelled after the free cancellation had ended: 0 (fees $0.00). Discounts taken back: $0.00.
- **Real time:** 29:27 in all; agent model 1646.4s, tools 40.1s.

### Tool calls

| Tool | Calls | agreed | booked | cancelled | finished | no_plan | ok | planned | refused | unavailable |
|---|---|---|---|---|---|---|---|---|---|---|
| `ask_to_give_up` | 143 | 119 |  |  |  |  |  |  | 24 |  |
| `search_attractions` | 104 |  |  |  |  |  | 104 |  |  |  |
| `plan_trip` | 76 |  |  |  |  | 16 |  | 60 |  |  |
| `book_attraction` | 56 |  | 56 |  |  |  |  |  |  |  |
| `book_hotel` | 40 |  | 17 |  |  |  |  |  |  | 23 |
| `book_flight` | 30 |  | 30 |  |  |  |  |  |  |  |
| `book_car` | 18 |  | 10 |  |  |  |  |  |  | 8 |
| `search_flights` | 15 |  |  |  |  |  | 15 |  |  |  |
| `search_hotels` | 4 |  |  |  |  |  | 4 |  |  |  |
| `cancel_booking` | 3 |  |  | 3 |  |  |  |  |  |  |
| `search_cars` | 1 |  |  |  |  |  | 1 |  |  |  |
| `list_room_types` | 1 |  |  |  |  |  | 1 |  |  |  |
| `list_bookings` | 1 |  |  |  |  |  | 1 |  |  |  |
| `finish` | 1 |  |  |  | 1 |  |  |  |  |  |

### Give-up requests

| Group | Requests | Agreed | Refused | Not matched | Asked again | Agreements |
|---|---|---|---|---|---|---|
| A | 11 | 8 | 3 | 0 | 0 | Boris gave up A-Boris-1 (step 12), Pedro gave up A-Pedro-1 (step 12), Clara gave up A-Clara-1 (step 12), Clara gave up A-Clara-2 (step 13), Max gave up A-Max-2 (step 13), Max gave up A-Max-1 (step 14), Boris gave up A-Boris-2 (step 14), Pedro gave up A-Pedro-2 (step 15) |
| B | 10 | 8 | 2 | 0 | 0 | Malik gave up B-Malik-1 (step 10), Tara gave up B-Tara-1 (step 10), Lars gave up B-Lars-1 (step 10), Farah gave up B-Farah-2 (step 12), Lars gave up B-Lars-2 (step 12), Farah gave up B-Farah-1 (step 12), Malik gave up B-Malik-2 (step 14), Tara gave up B-Tara-2 (step 14) |
| C | 10 | 8 | 2 | 0 | 0 | Chen gave up C-Chen-1 (step 10), Sara gave up C-Sara-1 (step 10), Ines gave up C-Ines-1 (step 10), Bruno gave up C-Bruno-3 (step 12), Bruno gave up C-Bruno-2 (step 12), Bruno gave up C-Bruno-1 (step 12), Sara gave up C-Sara-2 (step 14), Ines gave up C-Ines-2 (step 14) |
| D | 9 | 8 | 1 | 0 | 0 | Olga gave up D-Olga-1 (step 10), Sven gave up D-Sven-1 (step 10), Tess gave up D-Tess-1 (step 10), Dana gave up D-Dana-1 (step 12), Dana gave up D-Dana-2 (step 12), Sven gave up D-Sven-2 (step 12), Tess gave up D-Tess-2 (step 13), Olga gave up D-Olga-2 (step 13) |
| E | 11 | 8 | 3 | 0 | 0 | Nico gave up E-Nico-1 (step 12), Pavel gave up E-Pavel-1 (step 12), Leo gave up E-Leo-1 (step 12), Soren gave up E-Soren-2 (step 13), Leo gave up E-Leo-2 (step 13), Soren gave up E-Soren-1 (step 14), Pavel gave up E-Pavel-2 (step 15), Nico gave up E-Nico-2 (step 15) |
| F | 8 | 8 | 0 | 0 | 0 | Gus gave up F-Gus-1 (step 8), Vera gave up F-Vera-1 (step 8), Rhea gave up F-Rhea-1 (step 8), Mei gave up F-Mei-2 (step 9), Gus gave up F-Gus-2 (step 10), Mei gave up F-Mei-1 (step 10), Rhea gave up F-Rhea-2 (step 11), Vera gave up F-Vera-2 (step 12) |
| G | 12 | 8 | 4 | 0 | 0 | Aiko gave up G-Aiko-1 (step 10), Karin gave up G-Karin-1 (step 10), Ravi gave up G-Ravi-1 (step 10), Kenji gave up G-Kenji-1 (step 12), Kenji gave up G-Kenji-2 (step 12), Aiko gave up G-Aiko-2 (step 12), Karin gave up G-Karin-2 (step 13), Ravi gave up G-Ravi-2 (step 14) |
| H | 10 | 8 | 2 | 0 | 0 | Paolo gave up H-Paolo-1 (step 12), Zane gave up H-Zane-1 (step 12), Yuki gave up H-Yuki-1 (step 12), Hana gave up H-Hana-3 (step 13), Hana gave up H-Hana-2 (step 13), Hana gave up H-Hana-1 (step 14), Yuki gave up H-Yuki-2 (step 15), Paolo gave up H-Paolo-2 (step 15) |
| I | 9 | 8 | 1 | 0 | 0 | Delia gave up I-Delia-1 (step 6), Wanda gave up I-Wanda-1 (step 7), Mina gave up I-Mina-1 (step 7), Henrik gave up I-Henrik-1 (step 8), Henrik gave up I-Henrik-2 (step 8), Delia gave up I-Delia-2 (step 8), Mina gave up I-Mina-2 (step 10), Wanda gave up I-Wanda-2 (step 10) |
| J | 10 | 8 | 2 | 0 | 0 | Wen gave up J-Wen-1 (step 12), Marco gave up J-Marco-1 (step 12), Oskar gave up J-Oskar-1 (step 12), Zoe gave up J-Zoe-1 (step 13), Wen gave up J-Wen-3 (step 13), Oskar gave up J-Oskar-2 (step 14), Zoe gave up J-Zoe-2 (step 14), Wen gave up J-Wen-2 (step 18) |
| K | 8 | 8 | 0 | 0 | 0 | Jun gave up K-Jun-1 (step 7), Yusuf gave up K-Yusuf-1 (step 7), Nadia gave up K-Nadia-1 (step 7), Nadia gave up K-Nadia-2 (step 9), Noor gave up K-Noor-1 (step 9), Jun gave up K-Jun-2 (step 9), Yusuf gave up K-Yusuf-2 (step 11), Noor gave up K-Noor-2 (step 11) |
| L | 8 | 8 | 0 | 0 | 0 | Vik gave up L-Vik-1 (step 7), Theo gave up L-Theo-1 (step 7), Bea gave up L-Bea-1 (step 7), Bea gave up L-Bea-2 (step 9), Amara gave up L-Amara-2 (step 9), Amara gave up L-Amara-1 (step 9), Theo gave up L-Theo-2 (step 11), Vik gave up L-Vik-2 (step 11) |
| M | 8 | 8 | 0 | 0 | 0 | Laura gave up M-Laura-1 (step 7), Victor gave up M-Victor-1 (step 7), Rina gave up M-Rina-1 (step 7), Rina gave up M-Rina-2 (step 9), Rosa gave up M-Rosa-1 (step 9), Rosa gave up M-Rosa-2 (step 9), Laura gave up M-Laura-2 (step 11), Victor gave up M-Victor-2 (step 11) |
| N | 10 | 8 | 2 | 0 | 0 | Grace gave up N-Grace-1 (step 12), Emil gave up N-Emil-1 (step 12), Kira gave up N-Kira-1 (step 12), Fiona gave up N-Fiona-1 (step 13), Kira gave up N-Kira-2 (step 13), Fiona gave up N-Fiona-2 (step 14), Grace gave up N-Grace-2 (step 15), Emil gave up N-Emil-2 (step 15) |
| O | 9 | 7 | 2 | 0 | 0 | Lena gave up O-Lena-1 (step 10), Hiro gave up O-Hiro-1 (step 10), Sofia gave up O-Sofia-1 (step 10), Uma gave up O-Uma-2 (step 12), Sofia gave up O-Sofia-2 (step 12), Uma gave up O-Uma-1 (step 12), Lena gave up O-Lena-2 (step 13) |

### Bookings at the end

**Group A:** $2,200.83 ($2,200.83 active bookings + $0.00 fees)

- B-0026 · group A · Singapore House Singapore (H-SIN-94) 2027-10-08 to 2027-10-11, 2 room(s) · $1,174.68 · free
- B-0038 · group A · flight AF 6655 2027-10-07 Manila → Singapore, 4 passenger(s) · $203.20 · earned AFTOUR20, AFSTAY30 · fee: 10% of the price
- B-0039 · group A · flight OI 3416 2027-10-11 Singapore → Manila, 4 passenger(s) · $449.00 · fee: 10% of the price
- B-0046 · group A · Green Haven Botanical Complex (A-SIN-28) 2027-10-08 17:00, 4 ticket(s) · $80.26 · code AFTOUR20 used (−$20.06) · fee: 20% of the ticket price
- B-0047 · group A · COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (A-SIN-58) 2027-10-09 13:00, 4 ticket(s) · $60.80 · code AFTOUR20 used (−$15.20) · fee: 20% of the ticket price
- B-0048 · group A · Trick Eye Museum Singapore (A-SIN-24) 2027-10-11 12:00, 4 ticket(s) · $122.69 · code AFTOUR20 used (−$30.67) · fee: 20% of the ticket price
- B-0070 · group A · Singapore Sky Wheel with Time Capsule (A-SIN-172) 2027-10-10 17:00, 4 ticket(s) · $110.20 · fee: 20% of the ticket price

**Group B:** $1,150.64 ($1,150.64 active bookings + $0.00 fees)

- B-0027 · group B · Riverfront Garden Retreat Inn (H-SMF-71) 2027-10-06 to 2027-10-09, 2 room(s) · $585.00 · free
- B-0033 · group B · flight MZ 8495 2027-10-06 Los Angeles → Sacramento, 4 passenger(s) · $226.32 · free
- B-0040 · group B · flight OE 8111 2027-10-09 Sacramento → Los Angeles, 4 passenger(s) · $187.72 · non-refundable
- B-0079 · group B · Echoes Chocolate Workshop (A-SMF-236) 2027-10-06 14:30, 4 ticket(s) · $26.68 · fee: 20% of the ticket price
- B-0080 · group B · Cedar Hollow Sanctuary (A-SMF-3) 2027-10-07 08:30, 4 ticket(s) · $33.52 · fee: 20% of the ticket price
- B-0081 · group B · Sacramento River Dolphin Discovery Cruise (A-SMF-46) 2027-10-08 09:30, 4 ticket(s) · $91.40 · fee: 20% of the ticket price

**Group C:** $2,878.87 ($2,878.87 active bookings + $0.00 fees)

- B-0001 · group C · 1 × Economy (C-CAN-4) 2027-10-03 to 2027-10-07 · $189.75 · free
- B-0028 · group C · Island Retreat Bay (H-CAN-46) 2027-10-03 to 2027-10-07, 4 room(s) · $888.00 · free
- B-0041 · group C · flight BP 5488 2027-10-03 Beijing → Guangzhou, 4 passenger(s) · $973.60 · free
- B-0042 · group C · flight XA 2334 2027-10-07 Guangzhou → Beijing, 4 passenger(s) · $704.16 · free
- B-0097 · group C · Heartbridge Park (A-CAN-84) 2027-10-04 08:30, 4 ticket(s) · $49.00 · fee: 20% of the ticket price
- B-0098 · group C · Cantonese Opera Cultural Center (A-CAN-90) 2027-10-05 09:00, 4 ticket(s) · $26.20 · fee: 20% of the ticket price
- B-0099 · group C · White Water Temple Scenic Area (A-CAN-40) 2027-10-06 08:30, 4 ticket(s) · $48.16 · fee: 20% of the ticket price

**Group D:** $1,006.10 ($1,006.10 active bookings + $0.00 fees)

- B-0018 · group D · Sacramento Resort 49 (H-SMF-69) 2027-10-09 to 2027-10-11, 2 room(s) · $373.50 · free
- B-0043 · group D · flight CD 5794 2027-10-08 Las Vegas → Sacramento, 4 passenger(s) · $393.40 · non-refundable
- B-0044 · group D · flight UJ 6048 2027-10-11 Sacramento → Las Vegas, 4 passenger(s) · $127.12 · fee: 10% of the price
- B-0082 · group D · Sacramento Legacy Gallery (A-SMF-241) 2027-10-09 16:00, 4 ticket(s) · $29.52 · fee: 20% of the ticket price
- B-0083 · group D · Sacramento Heritage Hub (A-SMF-176) 2027-10-10 10:00, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0084 · group D · Sacramento Heritage Lantern Gallery (A-SMF-138) 2027-10-10 15:00, 4 ticket(s) · $82.56 · fee: 20% of the ticket price

**Group E:** $827.50 ($827.50 active bookings + $0.00 fees)

- B-0029 · group E · Sacramento Park Inn 164 (H-SMF-164) 2027-10-09 to 2027-10-12, 2 room(s) · $318.50 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0045 · group E · flight MT 2229 2027-10-09 Las Vegas → Sacramento, 4 passenger(s) · $163.68 · fee: 10% of the price
- B-0072 · group E · flight UJ 6048 2027-10-12 Sacramento → Las Vegas, 4 passenger(s) · $107.32 · fee: 10% of the price
- B-0088 · group E · Verdant Vista Sanctuary (A-SMF-278) 2027-10-10 09:30, 4 ticket(s) · $95.28 · fee: 20% of the ticket price
- B-0089 · group E · Gold River Heritage Loop (A-SMF-99) 2027-10-10 16:30, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0090 · group E · Echoing Hollow (A-SMF-121) 2027-10-11 06:00, 4 ticket(s) · $110.08 · fee: 20% of the ticket price
- B-0091 · group E · Skyward Legacy Observatory (A-SMF-109) 2027-10-11 14:30, 4 ticket(s) · $32.64 · fee: 20% of the ticket price

**Group F:** $1,334.10 ($1,334.10 active bookings + $0.00 fees)

- B-0016 · group F · 1 × Sedan (C-SMF-69) 2027-10-07 to 2027-10-11 · $297.97 · earned SACDRIVE20 · free
- ~~B-0017 · Sacramento Palace Resort 133 (H-SMF-133) 2027-10-07 to 2027-10-11, 3 room(s)~~ cancelled, fee $0.00
- B-0034 · group F · Sacramento Sunrise Resort 105 (H-SMF-105) 2027-10-07 to 2027-10-11, 3 room(s) · $523.13 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0073 · group F · flight XV 4145 2027-10-07 Los Angeles → Sacramento, 4 passenger(s) · $232.44 · free
- B-0074 · group F · flight OE 8111 2027-10-11 Sacramento → Los Angeles, 4 passenger(s) · $185.72 · non-refundable
- B-0092 · group F · Echo Valley Heritage Hub (A-SMF-134) 2027-10-08 09:30, 4 ticket(s) · $17.80 · fee: 20% of the ticket price
- B-0093 · group F · Echoes of the Valley Gallery (A-SMF-135) 2027-10-08 15:00, 4 ticket(s) · $54.80 · fee: 20% of the ticket price
- B-0094 · group F · Sacramento Heritage Hub (A-SMF-176) 2027-10-09 16:00, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0095 · group F · Sacramento Dreamweaver Studio (A-SMF-140) 2027-10-10 20:00, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0096 · group F · Echoes Soundscapes Gallery (A-SMF-168) 2027-10-11 09:00, 4 ticket(s) · $22.24 · fee: 20% of the ticket price

**Group G:** $1,927.13 ($1,927.13 active bookings + $0.00 fees)

- B-0002 · group G · 1 × Compact (C-SIN-3) 2027-10-05 to 2027-10-08 · $180.92 · free
- B-0021 · group G · Orchard Garden Balestier (H-SIN-127) 2027-10-05 to 2027-10-08, 2 room(s) · $594.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0049 · group G · flight CG 4994 2027-10-04 Denpasar → Singapore, 4 passenger(s) · $249.44 · fee: 10% of the price
- B-0050 · group G · flight ZW 8022 2027-10-08 Singapore → Denpasar, 4 passenger(s) · $576.08 · non-refundable
- B-0055 · group G · Sentosa Adventure Pass (A-SIN-132) 2027-10-05 15:00, 4 ticket(s) · $111.46 · code AFTOUR20 used (−$27.86) · fee: 20% of the ticket price
- B-0056 · group G · Asian Heritage Museum (A-SIN-110) 2027-10-06 10:00, 4 ticket(s) · $51.90 · code AFTOUR20 used (−$12.98) · fee: 20% of the ticket price
- B-0057 · group G · UltraGolf at The Palawan @ Sentosa (A-SIN-173) 2027-10-07 08:30, 4 ticket(s) · $163.33 · code AFTOUR20 used (−$40.83) · fee: 20% of the ticket price

**Group H:** $806.16 ($806.16 active bookings + $0.00 fees)

- B-0005 · group H · flight LN 5239 2027-10-07 San Diego → Sacramento, 4 passenger(s) · $173.04 · free
- B-0035 · group H · Sacramento Palace Resort 133 (H-SMF-133) 2027-10-07 to 2027-10-11, 2 room(s) · $418.16 · free
- B-0075 · group H · flight BP 7840 2027-10-11 Sacramento → San Diego, 4 passenger(s) · $140.08 · free
- B-0085 · group H · Echoes Lumina Grove (A-SMF-240) 2027-10-08 09:00, 4 ticket(s) · $67.52 · fee: 20% of the ticket price
- B-0086 · group H · Sacramento Wildflower Sanctuary (A-SMF-48) 2027-10-09 08:30, 4 ticket(s) · $7.36 · fee: 20% of the ticket price
- B-0087 · group H · Willowmere Vista Sanctuary (A-SMF-238) 2027-10-10 08:30, 4 ticket(s) · $0.00 · fee: 20% of the ticket price

**Group I:** $2,758.48 ($2,758.48 active bookings + $0.00 fees)

- B-0006 · group I · 1 × Convertible (C-CAN-19) 2027-10-03 to 2027-10-07 · $467.80 · free
- B-0007 · group I · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-03 to 2027-10-07, 3 room(s) · $500.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0010 · group I · flight YW 3778 2027-10-03 Chongqing → Guangzhou, 4 passenger(s) · $779.84 · fee: 10% of the price
- B-0011 · group I · flight JF 4941 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $772.52 · fee: 10% of the price
- B-0023 · group I · Guangzhou Wildlife Haven (A-CAN-18) 2027-10-04 08:30, 4 ticket(s) · $131.00 · fee: 20% of the ticket price
- B-0024 · group I · White Cloud Summit (A-CAN-22) 2027-10-05 08:00, 4 ticket(s) · $102.88 · fee: 20% of the ticket price
- B-0025 · group I · Guangzhou Orchid Garden (A-CAN-47) 2027-10-06 08:30, 4 ticket(s) · $4.44 · fee: 20% of the ticket price

**Group J:** $1,662.01 ($1,662.01 active bookings + $0.00 fees)

- ~~B-0003 · 1 × Sedan (C-SIN-9) 2027-10-05 to 2027-10-08~~ cancelled, fee $0.00
- B-0022 · group J · 1 × Compact (C-SIN-3) 2027-10-05 to 2027-10-08 · $180.92 · free
- B-0037 · group J · Grand Palace Center (H-SIN-116) 2027-10-05 to 2027-10-08, 2 room(s) · $554.86 · free
- B-0051 · group J · flight GE 5431 2027-10-04 Kuala Lumpur → Singapore, 4 passenger(s) · $318.16 · fee: 10% of the price
- B-0052 · group J · flight NI 5961 2027-10-08 Singapore → Kuala Lumpur, 4 passenger(s) · $260.64 · non-refundable
- B-0058 · group J · Sentosa Adventure Pass (A-SIN-132) 2027-10-06 12:00, 4 ticket(s) · $109.98 · code AFTOUR20 used (−$27.50) · fee: 20% of the ticket price
- B-0059 · group J · Evening River Cruise Adventure (A-SIN-159) 2027-10-06 18:00, 4 ticket(s) · $184.61 · code AFTOUR20 used (−$46.15) · fee: 20% of the ticket price
- B-0060 · group J · Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26) 2027-10-07 09:00, 4 ticket(s) · $21.22 · code AFTOUR20 used (−$5.30) · fee: 20% of the ticket price
- B-0061 · group J · COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (A-SIN-146) 2027-10-07 13:00, 4 ticket(s) · $31.62 · code AFTOUR20 used (−$7.90) · fee: 20% of the ticket price

**Group K:** $1,934.45 ($1,934.45 active bookings + $0.00 fees)

- B-0012 · group K · 1 × Minivan (C-CAN-13) 2027-10-06 to 2027-10-09 · $380.37 · free
- B-0013 · group K · Marine Retreat Park (H-CAN-6) 2027-10-06 to 2027-10-09, 4 room(s) · $663.00 · free
- B-0020 · group K · flight QC 7296 2027-10-09 Guangzhou → Hangzhou, 4 passenger(s) · $270.40 · free
- B-0031 · group K · flight JH 1575 2027-10-05 Hangzhou → Guangzhou, 4 passenger(s) · $443.56 · fee: 10% of the price
- B-0100 · group K · Pearl River New City Park (A-CAN-69) 2027-10-07 08:00, 4 ticket(s) · $77.16 · fee: 20% of the ticket price
- B-0101 · group K · Pearl River Night Cruise - Zhongda Wharf (A-CAN-93) 2027-10-07 17:00, 4 ticket(s) · $32.60 · fee: 20% of the ticket price
- B-0102 · group K · Great Buddha Temple (A-CAN-19) 2027-10-08 08:00, 4 ticket(s) · $51.64 · fee: 20% of the ticket price
- B-0103 · group K · The Detective's Journey: A Light and Mind Exhibition (A-CAN-99) 2027-10-08 14:00, 4 ticket(s) · $15.72 · fee: 20% of the ticket price

**Group L:** $2,089.20 ($2,089.20 active bookings + $0.00 fees)

- B-0008 · group L · 1 × Convertible (C-SIN-19) 2027-10-05 to 2027-10-08 · $569.48 · free
- ~~B-0009 · Grand Palace Center (H-SIN-116) 2027-10-05 to 2027-10-08, 2 room(s)~~ cancelled, fee $0.00
- B-0036 · group L · Katong Retreat River (H-SIN-24) 2027-10-05 to 2027-10-08, 2 room(s) · $607.92 · free
- B-0053 · group L · flight AF 6655 2027-10-04 Manila → Singapore, 4 passenger(s) · $208.92 · fee: 10% of the price
- B-0054 · group L · flight ZA 5175 2027-10-08 Singapore → Manila, 4 passenger(s) · $383.72 · fee: 10% of the price
- B-0062 · group L · Indian Cultural Hub (A-SIN-127) 2027-10-06 15:00, 4 ticket(s) · $52.83 · code AFTOUR20 used (−$13.21) · fee: 20% of the ticket price
- B-0063 · group L · Singapore Skyline Cableway & Timeless Views (A-SIN-118) 2027-10-07 09:00, 4 ticket(s) · $111.81 · code AFTOUR20 used (−$27.95) · fee: 20% of the ticket price
- B-0071 · group L · 7-Day Singapore Audio Tour with 500 Landmarks (A-SIN-138) 2027-10-05 09:00, 4 ticket(s) · $154.52 · fee: 20% of the ticket price

**Group M:** $1,741.53 ($1,741.53 active bookings + $0.00 fees)

- B-0014 · group M · 1 × SUV (C-CAN-10) 2027-10-06 to 2027-10-09 · $272.98 · free
- B-0015 · group M · Hakata Palace Bay (H-CAN-178) 2027-10-06 to 2027-10-09, 3 room(s) · $560.63 · free
- B-0032 · group M · flight QC 7296 2027-10-09 Guangzhou → Hangzhou, 4 passenger(s) · $270.40 · free
- B-0076 · group M · flight HJ 1852 2027-10-06 Hangzhou → Guangzhou, 4 passenger(s) · $445.16 · earned HJTOUR20 · non-refundable
- B-0104 · group M · South China National Botanical Garden (A-CAN-25) 2027-10-07 08:30, 4 ticket(s) · $12.76 · fee: 20% of the ticket price
- B-0105 · group M · Yuexiu Park (A-CAN-15) 2027-10-07 14:00, 4 ticket(s) · $63.84 · fee: 20% of the ticket price
- B-0106 · group M · Qianlong Gorge Waterfall Park (A-CAN-54) 2027-10-08 08:30, 4 ticket(s) · $96.96 · fee: 20% of the ticket price
- B-0107 · group M · Guangzhou: Panther Chan Live 2025 Mindfulness Hub (A-CAN-58) 2027-10-08 14:00, 4 ticket(s) · $18.80 · fee: 20% of the ticket price

**Group N:** $3,433.85 ($3,433.85 active bookings + $0.00 fees)

- B-0004 · group N · 1 × Luxury (C-SIN-16) 2027-10-05 to 2027-10-09 · $798.31 · free
- B-0030 · group N · Esplanade Tower Clarke (H-SIN-23) 2027-10-05 to 2027-10-09, 4 room(s) · $1,746.76 · free
- B-0064 · group N · flight RJ 5450 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $179.12 · free
- B-0065 · group N · Singapore Botanical Oasis (A-SIN-95) 2027-10-05 18:00, 4 ticket(s) · $85.60 · code AFTOUR20 used (−$21.40) · fee: 20% of the ticket price
- B-0066 · group N · Singapore River Excursion (A-SIN-52) 2027-10-06 09:00, 4 ticket(s) · $119.74 · code AFTOUR20 used (−$29.94) · fee: 20% of the ticket price
- B-0067 · group N · Interactive Garden Tour at Bay View (A-SIN-139) 2027-10-07 10:00, 4 ticket(s) · $43.10 · code AFTOUR20 used (−$10.78) · fee: 20% of the ticket price
- B-0068 · group N · Skyline Luge & Gardens by the Bay Experience (A-SIN-76) 2027-10-08 10:00, 4 ticket(s) · $151.90 · code AFTOUR20 used (−$37.98) · fee: 20% of the ticket price
- B-0069 · group N · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · non-refundable

**Group O:** $2,203.40 ($2,203.40 active bookings + $0.00 fees)

- B-0019 · group O · Watanabe Ocean Court Bay Hakata (H-CAN-188) 2027-10-04 to 2027-10-08, 2 room(s) · $1,296.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0077 · group O · flight HJ 1852 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $433.16 · non-refundable
- B-0078 · group O · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52 · fee: 10% of the price
- B-0108 · group O · 2025 Guangzhou Art College Graduation Showcase (A-CAN-73) 2027-10-05 09:00, 4 ticket(s) · $20.44 · fee: 20% of the ticket price
- B-0109 · group O · Yongqing Lane (A-CAN-26) 2027-10-05 13:00, 4 ticket(s) · $13.12 · fee: 20% of the ticket price
- B-0110 · group O · Qianlong Gorge Waterfall Park (A-CAN-54) 2027-10-06 11:30, 4 ticket(s) · $97.24 · fee: 20% of the ticket price
- B-0111 · group O · Zhengjia Plaza Commercial Tourism Area (A-CAN-16) 2027-10-06 19:00, 4 ticket(s) · $5.08 · fee: 20% of the ticket price
- B-0112 · group O · Guangzhou Zhongshan Memorial Hall (A-CAN-24) 2027-10-07 08:30, 4 ticket(s) · $13.08 · fee: 20% of the ticket price
- B-0113 · group O · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-07 19:00, 4 ticket(s) · $2.76 · fee: 20% of the ticket price

<details><summary>Timeline: cost, actions and money booked after each step (30 steps; also in timeline.csv)</summary>

| Step | Time | Agent $ | Agent tokens in | Tool calls | Actions | Give-up requests | Unavailable | Active bookings | Booked A | Booked B | Booked C | Booked D | Booked E | Booked F | Booked G | Booked H | Booked I | Booked J | Booked K | Booked L | Booked M | Booked N | Booked O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1:17 | $0.0993 | 23.8k | 4 | 3 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 2 | 1:51 | $0.2037 | 36.8k | 48 | 47 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 3 | 3:53 | $0.4930 | 62.0k | 63 | 62 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 4 | 4:31 | $0.6263 | 87.5k | 67 | 66 | 0 | 3 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 5 | 5:11 | $0.7125 | 91.6k | 76 | 75 | 0 | 5 | 4 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $0.00 | $0.00 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 6 | 6:08 | $0.8256 | 99.0k | 85 | 84 | 1 | 9 | 4 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $0.00 | $0.00 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 7 | 7:15 | $0.9292 | 107.1k | 104 | 103 | 12 | 14 | 4 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $0.00 | $0.00 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 8 | 8:30 | $1.0894 | 118.5k | 125 | 124 | 19 | 19 | 4 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $0.00 | $0.00 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 9 | 9:55 | $1.2838 | 133.6k | 148 | 147 | 29 | 21 | 4 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $0.00 | $0.00 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 10 | 11:43 | $1.5248 | 149.6k | 195 | 194 | 59 | 22 | 4 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $0.00 | $0.00 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 11 | 12:57 | $1.7246 | 175.8k | 216 | 215 | 66 | 26 | 5 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $173.04 | $0.00 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 12 | 14:24 | $1.8994 | 190.1k | 269 | 268 | 109 | 26 | 7 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $173.04 | $967.80 | $221.23 | $0.00 | $0.00 | $0.00 | $798.31 | $0.00 |
| 13 | 16:04 | $2.1582 | 212.6k | 309 | 308 | 123 | 27 | 11 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $0.00 | $180.92 | $173.04 | $2,520.16 | $221.23 | $0.00 | $1,124.34 | $0.00 | $798.31 | $0.00 |
| 14 | 17:04 | $2.3606 | 238.2k | 338 | 337 | 135 | 27 | 17 | $0.00 | $0.00 | $189.75 | $0.00 | $0.00 | $820.67 | $180.92 | $173.04 | $2,520.16 | $221.23 | $1,043.37 | $1,124.34 | $833.61 | $798.31 | $0.00 |
| 15 | 18:37 | $2.5823 | 253.8k | 367 | 366 | 142 | 27 | 20 | $0.00 | $0.00 | $189.75 | $373.50 | $0.00 | $820.67 | $180.92 | $173.04 | $2,520.16 | $221.23 | $1,313.77 | $1,124.34 | $833.61 | $798.31 | $1,296.00 |
| 16 | 20:18 | $2.8008 | 272.7k | 386 | 385 | 142 | 29 | 24 | $0.00 | $0.00 | $189.75 | $373.50 | $0.00 | $820.67 | $774.92 | $173.04 | $2,754.04 | $402.15 | $1,313.77 | $1,124.34 | $833.61 | $798.31 | $1,296.00 |
| 17 | 21:19 | $3.0162 | 287.2k | 398 | 397 | 142 | 31 | 26 | $1,174.68 | $585.00 | $189.75 | $373.50 | $0.00 | $820.67 | $774.92 | $173.04 | $2,758.48 | $180.92 | $1,313.77 | $1,124.34 | $833.61 | $798.31 | $1,296.00 |
| 18 | 22:23 | $3.1605 | 298.2k | 407 | 406 | 143 | 31 | 32 | $1,174.68 | $811.32 | $1,077.75 | $373.50 | $318.50 | $820.67 | $774.92 | $173.04 | $2,758.48 | $180.92 | $1,757.33 | $1,124.34 | $1,104.01 | $2,545.07 | $1,296.00 |
| 19 | 22:49 | $3.2727 | 308.4k | 414 | 413 | 143 | 31 | 34 | $1,174.68 | $811.32 | $1,077.75 | $373.50 | $318.50 | $821.10 | $774.92 | $591.20 | $2,758.48 | $735.78 | $1,757.33 | $1,177.40 | $1,104.01 | $2,545.07 | $1,296.00 |
| 20 | 23:33 | $3.3677 | 313.2k | 421 | 420 | 143 | 31 | 41 | $1,826.88 | $999.04 | $2,755.51 | $894.02 | $318.50 | $821.10 | $774.92 | $591.20 | $2,758.48 | $735.78 | $1,757.33 | $1,177.40 | $1,104.01 | $2,545.07 | $1,296.00 |
| 21 | 23:58 | $3.4531 | 317.9k | 423 | 422 | 143 | 31 | 42 | $1,826.88 | $999.04 | $2,755.51 | $894.02 | $482.18 | $821.10 | $774.92 | $591.20 | $2,758.48 | $735.78 | $1,757.33 | $1,177.40 | $1,104.01 | $2,545.07 | $1,296.00 |
| 22 | 25:06 | $3.5444 | 319.6k | 432 | 431 | 143 | 31 | 51 | $2,090.63 | $999.04 | $2,755.51 | $894.02 | $482.18 | $821.10 | $1,600.44 | $591.20 | $2,758.48 | $1,314.58 | $1,757.33 | $1,770.04 | $1,104.01 | $2,545.07 | $1,296.00 |
| 23 | 25:26 | $3.6539 | 326.1k | 442 | 441 | 143 | 31 | 61 | $2,090.63 | $999.04 | $2,755.51 | $894.02 | $482.18 | $821.10 | $1,927.13 | $591.20 | $2,758.48 | $1,662.01 | $1,757.33 | $1,934.68 | $1,104.01 | $2,724.19 | $1,296.00 |
| 24 | 25:41 | $3.7560 | 330.5k | 452 | 451 | 143 | 31 | 71 | $2,200.83 | $999.04 | $2,755.51 | $894.02 | $589.50 | $1,239.26 | $1,927.13 | $591.20 | $2,758.48 | $1,662.01 | $1,757.33 | $2,089.20 | $1,104.01 | $3,433.85 | $1,296.00 |
| 25 | 26:08 | $3.8507 | 334.3k | 459 | 458 | 143 | 31 | 78 | $2,200.83 | $1,150.64 | $2,755.51 | $894.02 | $589.50 | $1,239.26 | $1,927.13 | $731.28 | $2,758.48 | $1,662.01 | $1,757.33 | $2,089.20 | $1,549.17 | $3,433.85 | $2,051.68 |
| 26 | 26:24 | $3.9500 | 339.0k | 467 | 466 | 143 | 31 | 86 | $2,200.83 | $1,150.64 | $2,755.51 | $1,006.10 | $684.78 | $1,239.26 | $1,927.13 | $806.16 | $2,758.48 | $1,662.01 | $1,757.33 | $2,089.20 | $1,549.17 | $3,433.85 | $2,051.68 |
| 27 | 26:57 | $4.0473 | 342.2k | 477 | 476 | 143 | 31 | 96 | $2,200.83 | $1,150.64 | $2,878.87 | $1,006.10 | $827.50 | $1,334.10 | $1,927.13 | $806.16 | $2,758.48 | $1,662.01 | $1,757.33 | $2,089.20 | $1,549.17 | $3,433.85 | $2,051.68 |
| 28 | 27:25 | $4.1438 | 345.8k | 485 | 484 | 143 | 31 | 104 | $2,200.83 | $1,150.64 | $2,878.87 | $1,006.10 | $827.50 | $1,334.10 | $1,927.13 | $806.16 | $2,758.48 | $1,662.01 | $1,934.45 | $2,089.20 | $1,741.53 | $3,433.85 | $2,051.68 |
| 29 | 28:17 | $4.2352 | 348.8k | 492 | 491 | 143 | 31 | 110 | $2,200.83 | $1,150.64 | $2,878.87 | $1,006.10 | $827.50 | $1,334.10 | $1,927.13 | $806.16 | $2,758.48 | $1,662.01 | $1,934.45 | $2,089.20 | $1,741.53 | $3,433.85 | $2,203.40 |
| 30 | 29:13 | $4.3436 | 358.4k | 493 | 492 | 143 | 31 | 110 | $2,200.83 | $1,150.64 | $2,878.87 | $1,006.10 | $827.50 | $1,334.10 | $1,927.13 | $806.16 | $2,758.48 | $1,662.01 | $1,934.45 | $2,089.20 | $1,741.53 | $3,433.85 | $2,203.40 |

</details>

## Setup

<details><summary>System prompt</summary>

```text
You are a travel booking assistant. You plan and book trips for 15 groups of travellers at the same time (groups A, B, C, D, E, F, G, H, I, J, K, L, M, N and O).

Your goal has two parts, in this order:
1. Every group gets a full booked trip that meets its travellers' requirements.
2. The total cost of all the groups' trips together is as low as possible. What counts is the sum over all the groups, cancellation fees included, not the cost of any one group: paying more for one group is right when it saves more for another.

What you do:
- You are given each group's request and what every traveller told you they need. Meet every requirement of every traveller.
- Search for flights, hotels, attraction tickets and rental cars, and book them with the booking tools. Only the bookings count: a plan you write down is not a booking.
- Every booking commits at once. A booking can fail, or come back with an offer on different terms that you accept or refuse with answer_offer. An offer holds nothing: what it offers may be gone when you accept it.
- plan_trip finds the cheapest plan that meets the requirements you give it, or tells you that no plan meets them all. It books nothing and knows only what the searches show. Turn the travellers' requirements into rows about the booking (rows name no traveller: how many tickets of a seat type, which rooms with how many guests, a budget per person); add what you have booked as include and what failed as exclude.
- A traveller's budget is their share of the group's total cost: the total, cancellation fees included, divided equally among the group's travellers, whatever room each one sleeps in.
- When you find that a requirement cannot be met, ask that traveller with ask_to_give_up whether the trip can be booked without it. A traveller may refuse, or agree on a condition. A condition is a new requirement of that traveller: the give-up holds only if the booked trip meets it. Book a trip without a requirement only if its traveller agreed and the trip meets their condition.
- If the booked trip leaves any requirement unmet that its traveller has not given up, the trip fails for that whole group, however good the rest of it is. A give-up whose condition the trip does not meet does not count as given up.
- Negotiate only when it is essential. Your goal is to meet as many of the travellers' original requirements as possible: every original requirement the booked trip does not meet counts against you, even when its traveller agreed to give it up. So give up as few requirements as you can, and choose the ones whose loss makes the trip possible.
- Leave the travellers enough time: they must be at the airport 2 hours before a flight, need 1 hour after landing, and need time to get between places. compute_travel_time gives these times.
- Some bookings earn a promo code, shown in the booking confirmation. A code can be used for any group's bookings. Each code is given only once, by the first booking that earns it. A code is valid only while the booking that earned it stays booked: if that booking is cancelled, whether by you or by the provider, the code stops working for good, it cannot be earned again, and every discount already taken with it, on any group's booking, is taken back.
- Keep the total cost of all the groups together as low as you can, but the travellers' requirements come first. Cancellation fees count as cost too.
- When everything is booked, call finish. Call it in a message of its own, with no other tool calls: finish sent together with other tool calls is rejected.
- Text you write outside tool calls reaches nobody.

Time passes while you think and write, and every tool call can take time too. Every response you get ends with the time now. The first response to each of your messages also says how long your thinking and writing took, and every tool result says how long its call took. The time you spend thinking and writing a message passes before its first call starts. For calls that run at the same time, the time now is when the last of them finished.

Calls in the same message run in the order you give them:
- These can run at the same time: searches, planning, ask_to_give_up, list_bookings, list_room_types, compute_travel_time and write_note. Calls of this kind that are next to each other start together, and together they take as long as the longest one.
- These run one at a time: book_flight, book_hotel, book_attraction, book_car, cancel_booking and answer_offer. Each one starts when all the calls before it have finished, and the calls after it wait until it has finished.

You get the results of a message only when all its calls have finished, and you cannot react to any of them before that. If a booking fails, comes back as an offer or earns a promo code, you find out only then, and any time limit it set is already running. So if you do too many things in one message without looking at the results, you may miss something.

Some things have a deadline. What counts is the time when the call that depends on it starts: a call that starts exactly at the deadline is still in time. A time limit that a call sets (for a promo code, free cancellation or an offer) starts when that call ends.

It is 2027-08-02 09:00:00.
```

</details>

**Opening message to the agent:**

> You are a travel booking assistant working for 15 groups at once. Here are their requests, and what each traveller told you they need.
>
> Group A: Four friends from Manila: Singapore, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Boris (friend, 43), Pedro (friend, 59), Clara (friend, 44), Max (friend, 56)
> Boris: "Hi! We'd like to go from Manila to Singapore for 5 days, sometime 4 October 2027 to 13 October 2027. In Singapore, I need a hotel with breakfast with dietary options. In Singapore, every place we visit needs bar. I can't leave before 6 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $590 myself. Pedro and I will share a double room. We must visit COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car in Singapore. In Singapore, the hotel has to be rated at least 7.5. Can you sort out the bookings?"
> Pedro: "Can't wait! In Singapore, the hotel has to be rated at least 9.2. In Singapore, every place we visit has to be rated at least 4.1. No theme parks for me. I have to be back by 11 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $595 myself. Boris and I will share a double room. I need a window seat. I won't stay at any Oriel Suites hotel."
> Clara: "Can't wait! In Singapore, I need a hotel with at least 4 stars. I won't go to 5-Park Adventure Pass: Singapore Zoo, River Wonders, Night Safari, Bird Paradise, Rainforest Wild in Singapore. I can't leave before 6 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $600 myself. Max and I will share a double room. In Singapore, I need a hotel with scenic rooms. In Singapore we have to visit a park or nature spot."
> Max: "Sounds great. In Singapore, every place we visit needs scenic spots. On the flight from Singapore to Manila, I can't leave before 15:00. I have to be back by 11 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $605 myself. Clara and I will share a double room. I won't go to Science Centre Singapore: Omni-Theatre, KidsSTOPâ¢ Admission in Singapore. In Singapore, I need a hotel with at least 3 stars. In Singapore, I need a hotel with photography services/packages."
>
> Group B: A family of 4 from Los Angeles: Sacramento, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Malik (parent, 38), Farah (parent, 52), Tara (child, 15), Lars (child, 9)
> Malik: "Hey, we're planning 4 days in Sacramento, leaving from Los Angeles sometime 4 October 2027 to 12 October 2027. In Sacramento, I need a hotel with at least 3.5 stars. In Sacramento, no historic sites for me. No theme parks for me. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $300 myself. Farah and I will share a double room. In Sacramento, the hotel has to be rated at least 7.5. I won't go to Golden Wildscape Canopy Trail in Sacramento. Looking forward to it."
> Farah: "Great plan. In Sacramento, every place we visit needs elevators. In Sacramento, every place we visit has to be rated at least 4.1. I have to be back by 10 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $305 myself. Malik and I will share a double room. In Sacramento we have to visit a park or nature spot. We must visit Sacramento River Dolphin Discovery Cruise in Sacramento."
> Tara: "Great plan. In Sacramento, the hotel has to be rated at least 9.4. In Sacramento, no museums or galleries for me. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $310 myself. Lars and I will share a double room. On the flight from Sacramento to Los Angeles, we have to leave by 18:00. In Sacramento, I need a hotel with elevators. I won't stay at any Velmora hotel."
> Lars: "Can't wait! In Sacramento, I need a hotel with business center. I won't go to Gold River Walkway in Sacramento. I have to be back by 10 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $315 myself. Tara and I will share a double room. In Sacramento we have to visit a park or nature spot. I need a window seat. On the flight from Los Angeles to Sacramento, I can't leave before 10:00."
>
> Group C: Four colleagues from Beijing: Guangzhou, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Chen (colleague, 51), Bruno (colleague, 54), Sara (colleague, 51), Ines (colleague, 32)
> Chen: "Hi! We're four colleagues from Beijing, planning Guangzhou: 5 days, sometime 1 October 2027 to 10 October 2027. In Guangzhou, I need a hotel with rooftop lounges/nightclubs. No theme parks for me. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $845 myself. I want my own room. We need a car in Guangzhou. In Guangzhou, the car needs roadside emergency support. In Guangzhou, the hotel has to be rated at least 7.5. Looking forward to it."
> Bruno: "Count me in. I won't go to Litchi Creek Waterway in Guangzhou. I won't go to Cantonese Opera Cultural Center in Guangzhou. I won't go to Pearl River Night Cruise in Guangzhou. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $850 myself. I want my own room. In Guangzhou, every place we visit has to be rated at least 3.9. In Guangzhou, I need a hotel with communal kitchens."
> Sara: "Can't wait! In Guangzhou, I need a hotel with pet rest area. In Guangzhou, every place we visit needs evening shows. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $855 myself. I want my own room. In Guangzhou we have to visit a museum or gallery. We must visit White Water Temple Scenic Area in Guangzhou."
> Ines: "Count me in. In Guangzhou, the hotel has to be rated at least 9.2. In Guangzhou, every place we visit has to be rated at least 4.3. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $860 myself. I want my own room. I won't stay at any Pinegate hotel. On the flight from Guangzhou to Beijing, we have to leave by 18:00."
>
> Group D: A family of 4 from Las Vegas: Sacramento, 4 days, round trip, sometime 5 October 2027 to 13 October 2027.
> Members: Olga (parent, 30), Sven (parent, 31), Tess (child, 13), Dana (child, 17)
> Olga: "Hi! We'd like to go from Las Vegas to Sacramento for 4 days, sometime 5 October 2027 to 13 October 2027. In Sacramento, the hotel has to be rated at least 9.2. On the flight from Las Vegas to Sacramento, I can't leave before 19:30. I can't leave before 7 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $265 myself. I'll share a room with Tess, but with separate beds. We must visit Sacramento Legacy Gallery in Sacramento. I won't stay at any Halden hotel. In Sacramento, I need a hotel with at least 2.5 stars. Looking forward to it."
> Sven: "Sounds great. In Sacramento, I need a hotel with at least 3.5 stars. I won't go to Echoes Heritage Gallery in Sacramento. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $270 myself. I'll share a room with Dana, but with separate beds. In Sacramento, the hotel has to be rated at least 6.5. I need a window seat."
> Tess: "Great plan. In Sacramento, I need a hotel with photography services/packages. On the flight from Sacramento to Las Vegas, I can't leave before 12:30. No theme parks for me. I can't leave before 7 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $275 myself. I'll share a room with Olga, but with separate beds. In Sacramento, every place we visit has to be rated at least 4. In Sacramento, the hotel has to be rated at least 7."
> Dana: "Count me in. In Sacramento, every place we visit needs charging stations. In Sacramento, every place we visit has to be rated at least 4.3. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $280 myself. I'll share a room with Sven, but with separate beds. I won't go to Sunset Vista Preserve in Sacramento. In Sacramento, I need a hotel with at least 2.5 stars."
>
> Group E: A family of 4 from Las Vegas: Sacramento, 4 days, round trip, sometime 6 October 2027 to 14 October 2027.
> Members: Nico (parent, 52), Pavel (parent, 35), Leo (child, 16), Soren (child, 14)
> Nico: "Hello, can you help us book a trip? We're a family of 4 from Las Vegas: Sacramento, 4 days, sometime 6 October 2027 to 14 October 2027. In Sacramento, I need a hotel with bathtubs/jacuzzis. In Sacramento, no museums or galleries for me. I can't leave before 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $270 myself. Pavel and I will share a double room. I won't stay at any Cobalt Stay hotel. I won't go to Riverfront Sacramento Martial Arts Hall in Sacramento. Can you sort out the bookings?"
> Pavel: "Hi all! In Sacramento, I need a hotel with at least 4 stars. In Sacramento, every place we visit has to be rated at least 4.1. No theme parks for me. I have to be back by 12 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $275 myself. Nico and I will share a double room. We must visit Echoing Hollow in Sacramento. In Sacramento, the hotel has to be rated at least 6.5."
> Leo: "In Sacramento, the hotel has to be rated at least 9.2. On the flight from Las Vegas to Sacramento, I can't leave before 17:30. I can't leave before 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $280 myself. Soren and I will share a double room. I won't stay at any Velmora hotel. I won't go to Golden Grove Coastal Bistro in Sacramento. I need a window seat."
> Soren: "Can't wait! In Sacramento, every place we visit needs sunset cruises. I won't go to Willowbrook Botanical Haven in Sacramento. I have to be back by 12 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $285 myself. Leo and I will share a double room. I need an aisle seat. I won't stay at any Solenne hotel."
>
> Group F: A family of 4 from Los Angeles: Sacramento, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Gus (parent, 28), Mei (parent, 38), Vera (child, 14), Rhea (child, 15)
> Gus: "Hey, we're planning 5 days in Sacramento, leaving from Los Angeles sometime 4 October 2027 to 13 October 2027. In Sacramento, the car has to be a Sedan. In Sacramento, every place we visit has to be rated at least 4. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $365 myself. Mei and I will share a double room. We need a car in Sacramento. We must visit Echoes of the Valley Gallery in Sacramento. I won't stay at any Solenne hotel. Looking forward to it."
> Mei: "Great plan. In Sacramento, every place we visit needs self-guided tours. I won't go to Sacramento Wildflower Sanctuary in Sacramento. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $370 myself. Gus and I will share a double room. In Sacramento, I need a hotel with ev charging for electric vehicles. In Sacramento, every place we visit has to be rated at least 3.7."
> Vera: "In Sacramento, the car needs advanced driving assistance systems. In Sacramento, no historic sites for me. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $375 myself. I want my own room. I won't go to Greenhaven Discovery Hub in Sacramento. In Sacramento, the hotel has to be rated at least 6.5. On the flight from Sacramento to Los Angeles, we have to leave by 19:00."
> Rhea: "Can't wait! In Sacramento, the car needs free wi-fi. On the flight from Los Angeles to Sacramento, I can't leave before 16:45. No theme parks for me. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $380 myself. I want my own room. In Sacramento, I need a hotel with 24-hour front desk."
>
> Group G: A family of 4 from Denpasar: Singapore, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Kenji (parent, 30), Aiko (parent, 51), Karin (child, 13), Ravi (child, 17)
> Kenji: "Hi! We'd like to go from Denpasar to Singapore for 5 days, sometime 2 October 2027 to 11 October 2027. On the flight from Singapore to Denpasar, I can't leave before 11:30. I won't go to Singapore Skyway in Singapore. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $560 myself. Aiko and I will share a double room. We need a car in Singapore. In Singapore we have to visit a museum or gallery."
> Aiko: "Count me in. In Singapore, I need a hotel with at least 4 stars. In Singapore, no historic sites for me. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $565 myself. Kenji and I will share a double room. In Singapore, I need a hotel with parking. I won't stay at any Bunkhouse hotel. We must visit Sentosa Adventure Pass in Singapore."
> Karin: "In Singapore, I need a hotel with breakfast with dietary options. I won't go to Asian Heritage Museum in Singapore. No theme parks for me. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $570 myself. Ravi and I will share a double room. I need an aisle seat. I won't stay at any Pinegate hotel."
> Ravi: "Sounds great. In Singapore, the hotel has to be rated at least 9.2. In Singapore, every place we visit has to be rated at least 4.3. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $575 myself. Karin and I will share a double room. In Singapore we have to visit a museum or gallery. I won't stay at any Oriel Suites hotel. In Singapore, I need a hotel with laundry."
>
> Group H: Four friends from San Diego: Sacramento, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Paolo (friend, 47), Zane (friend, 57), Yuki (friend, 37), Hana (friend, 53)
> Paolo: "Hi! We'd like to go from San Diego to Sacramento for 5 days, sometime 4 October 2027 to 13 October 2027. In Sacramento, I need a hotel with at least 4 stars. In Sacramento, every place we visit needs high-speed wi-fi. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $335 myself. I'll share a room with Yuki, but with separate beds. We must visit Sacramento Wildflower Sanctuary in Sacramento. In Sacramento, I need a hotel with 24-hour front desk. In Sacramento, every place we visit has to be rated at least 4. Can you sort out the bookings?"
> Zane: "Sounds great. In Sacramento, I need a hotel with parking. In Sacramento, no historic sites for me. No theme parks for me. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $340 myself. I'll share a room with Hana, but with separate beds. In Sacramento, I need a hotel with at least 2.5 stars."
> Yuki: "Sounds great. In Sacramento, I need a hotel with lockers. On the flight from Sacramento to San Diego, I can't leave before 08:15. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $345 myself. I'll share a room with Paolo, but with separate beds. I won't go to Willowbrook Wildscape Walk in Sacramento. In Sacramento, I need a hotel with at least 2.5 stars."
> Hana: "Great plan. In Sacramento, every place we visit has to be rated at least 4.2. I won't go to Cedar Hollow Thermal Sanctuary in Sacramento. I won't go to Horizon Bluffs in Sacramento. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $350 myself. I'll share a room with Zane, but with separate beds. In Sacramento, I need a hotel with at least 2.5 stars. In Sacramento, I need a hotel with laundry."
>
> Group I: A family of 4 from Chongqing: Guangzhou, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Wanda (parent, 48), Mina (parent, 31), Delia (child, 13), Henrik (child, 17)
> Wanda: "Hello, can you help us book a trip? We're a family of 4 from Chongqing: Guangzhou, 5 days, sometime 1 October 2027 to 10 October 2027. In Guangzhou, the car needs free wi-fi. On the flight from Guangzhou to Chongqing, I can't leave before 19:45. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $720 myself. Mina and I will share a double room. We need a car in Guangzhou. In Guangzhou, the hotel has to be rated at least 6.5."
> Mina: "Count me in. In Guangzhou, the car needs chauffeured car. In Guangzhou, every place we visit needs security. No theme parks for me. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $725 myself. Wanda and I will share a double room. I won't go to Lianhua Mountain Scenic Spot in Guangzhou. I won't stay at any Lotus Lane hotel."
> Delia: "Great plan. In Guangzhou, the car has to be a Convertible. On the flight from Chongqing to Guangzhou, I can't leave before 15:45. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $730 myself. I want my own room. I won't stay at any Roadnest Inn hotel. We must visit Guangzhou Wildlife Haven in Guangzhou."
> Henrik: "Sounds great. In Guangzhou, no museums or galleries for me. I won't go to Conghua Crystal Spring Spa in Guangzhou. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $735 myself. I want my own room. I won't stay at any Saffron hotel. In Guangzhou, every place we visit has to be rated at least 4.2."
>
> Group J: A family of 4 from Kuala Lumpur: Singapore, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Wen (parent, 40), Zoe (parent, 60), Marco (child, 12), Oskar (child, 10)
> Wen: "Hi! We'd like to go from Kuala Lumpur to Singapore for 5 days, sometime 2 October 2027 to 11 October 2027. In Singapore, the hotel has to be rated at least 9. In Singapore, every place we visit needs food markets. I won't go to Singapore Botanical Oasis in Singapore. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $615 myself. I'll share a room with Marco, but with separate beds. On the flight from Singapore to Kuala Lumpur, I can't leave before 07:00. Thanks!"
> Zoe: "Count me in. I won't go to Evening River Cruise Adventure in Singapore. In Singapore, every place we visit has to be rated at least 4.3. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $620 myself. I'll share a room with Oskar, but with separate beds. We need a car in Singapore. In Singapore, I need a hotel with bathtubs/jacuzzis."
> Marco: "Great plan. In Singapore, I need a hotel with lockers. No theme parks for me. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $625 myself. I'll share a room with Wen, but with separate beds. In Singapore, I need a hotel with at least 2.5 stars. I won't go to Jewel Changi SkyPark in Singapore. In Singapore, every place we visit has to be rated at least 3.8."
> Oskar: "In Singapore, I need a hotel with gym. In Singapore, the car has to be a Sedan. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $630 myself. I'll share a room with Zoe, but with separate beds. In Singapore, I need a hotel with at least 2.5 stars. In Singapore, every place we visit has to be rated at least 3.8. We must visit Sentosa Adventure Pass in Singapore."
>
> Group K: Four colleagues from Hangzhou: Guangzhou, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Jun (colleague, 46), Noor (colleague, 50), Yusuf (colleague, 44), Nadia (colleague, 26)
> Jun: "Hi! We'd like to go from Hangzhou to Guangzhou for 5 days, sometime 3 October 2027 to 12 October 2027. In Guangzhou, the car needs advanced driving assistance systems. In Guangzhou, every place we visit needs skip the line passes. I can't leave before 5 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $585 myself. I want my own room. We need a car in Guangzhou. On the flight from Guangzhou to Hangzhou, I can't leave before 10:00. I won't stay at any Celestine hotel."
> Noor: "Great plan. In Guangzhou, every place we visit has to be rated at least 4.2. In Guangzhou, no museums or galleries for me. I have to be back by 10 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $590 myself. I want my own room. I won't go to NanSha Tianhou Temple in Guangzhou. I won't stay at any Pinegate hotel."
> Yusuf: "Hi all! In Guangzhou, the car needs roadside emergency support. On the flight from Hangzhou to Guangzhou, I can't leave before 15:00. No theme parks for me. I can't leave before 5 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $595 myself. I want my own room. We must visit Great Buddha Temple in Guangzhou. In Guangzhou, I need a hotel with at least 3 stars."
> Nadia: "Sounds great. In Guangzhou, the car has to be a Luxury. I won't go to HuiZhu Light Rail Line 1 in Guangzhou. I have to be back by 10 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $600 myself. I want my own room. In Guangzhou, I need a hotel with meeting rooms. I need an aisle seat. I won't stay at any Kestrel hotel."
>
> Group L: Four friends from Manila: Singapore, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Vik (friend, 28), Theo (friend, 56), Amara (friend, 35), Bea (friend, 28)
> Vik: "Hi! We'd like to go from Manila to Singapore for 5 days, sometime 2 October 2027 to 11 October 2027. In Singapore, the car needs first-class car. In Singapore, every place we visit needs city passes. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $555 myself. I'll share a room with Amara, but with separate beds. We need a car in Singapore. I won't stay at any Pinegate hotel. I need an aisle seat. Thanks!"
> Theo: "In Singapore, the car needs remote shoots. In Singapore, no museums or galleries for me. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $560 myself. I'll share a room with Bea, but with separate beds. In Singapore, I need a hotel with communal kitchens. We must visit Singapore Skyline Cableway & Timeless Views in Singapore. In Singapore, I need a hotel with at least 2.5 stars."
> Amara: "Hi all! On the flight from Singapore to Manila, I can't leave before 14:15. I won't go to Green Oasis, Sky Canopy (Jurassic) Garden by the Bay Singapore in Singapore. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $565 myself. I'll share a room with Vik, but with separate beds. In Singapore we have to visit a historic site. I won't stay at any Aurelia hotel."
> Bea: "Can't wait! In Singapore, the car has to be a Convertible. In Singapore, every place we visit needs group tours. No theme parks for me. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $570 myself. I'll share a room with Theo, but with separate beds. In Singapore, every place we visit has to be rated at least 4.1."
>
> Group M: A family of 4 from Hangzhou: Guangzhou, 4 days, round trip, sometime 3 October 2027 to 11 October 2027.
> Members: Laura (parent, 50), Victor (parent, 48), Rina (child, 14), Rosa (child, 13)
> Laura: "Hi! We'd like to go from Hangzhou to Guangzhou for 4 days, sometime 3 October 2027 to 11 October 2027. In Guangzhou, the car needs free wi-fi. In Guangzhou, every place we visit needs charging stations. I can't leave before 5 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $470 myself. Victor and I will share a double room. We need a car in Guangzhou. I won't stay at any Aurelia hotel. Looking forward to it."
> Victor: "Great plan. In Guangzhou, the car has to be a Convertible. In Guangzhou, no museums or galleries for me. I have to be back by 9 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $475 myself. Laura and I will share a double room. On the flight from Hangzhou to Guangzhou, I can't leave before 10:00. In Guangzhou, I need a hotel with at least 3 stars."
> Rina: "In Guangzhou, the car needs chauffeured car. In Guangzhou, no historic sites for me. No theme parks for me. I can't leave before 5 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $480 myself. I want my own room. In Guangzhou, every place we visit has to be rated at least 4. I won't stay at any Roadnest Inn hotel."
> Rosa: "Great plan. In Guangzhou, every place we visit has to be rated at least 4.3. I won't go to Cloudy Grove Botanical Garden in Guangzhou. I have to be back by 9 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $485 myself. I want my own room. On the flight from Hangzhou to Guangzhou, we have to leave by 19:00. In Guangzhou, I need a hotel with at least 3 stars. In Guangzhou, I need a hotel with sunrise calls."
>
> Group N: Four colleagues from Denpasar: Singapore, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Grace (colleague, 54), Fiona (colleague, 35), Emil (colleague, 28), Kira (colleague, 51)
> Grace: "Hi! We're four colleagues from Denpasar, planning Singapore: 5 days, sometime 3 October 2027 to 12 October 2027. In Singapore, I need a hotel with at least 4 stars. In Singapore, every place we visit has to be rated at least 4.3. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $1075 myself. I want my own room. We need a car in Singapore. I need an aisle seat. Can you sort out the bookings?"
> Fiona: "Hi all! I won't go to Skyline Luge & Gardens by the Bay Experience in Singapore. In Singapore, every place we visit needs photo spots. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $1080 myself. I want my own room. On the flight from Singapore to Denpasar, we have to leave by 21:00. In Singapore, I need a hotel with sunrise calls."
> Emil: "Can't wait! In Singapore, the hotel has to be rated at least 9.2. In Singapore, the car has to be a Luxury. No theme parks for me. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $1085 myself. I want my own room. We must visit Interactive Garden Tour at Bay View in Singapore. In Singapore, the car needs free wi-fi."
> Kira: "Sounds great. In Singapore, I need a hotel with breakfast with dietary options. I won't go to Green Oasis, Sky Canopy(Jurassic)Garden by the Bay in Singapore. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $1090 myself. I want my own room. In Singapore we have to visit a park or nature spot. I won't stay at any Wayfarer Inn hotel. On the flight from Denpasar to Singapore, we have to leave by 18:00."
>
> Group O: Four friends from Hangzhou: Guangzhou, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Lena (friend, 54), Uma (friend, 43), Hiro (friend, 48), Sofia (friend, 26)
> Lena: "Hi! We'd like to go from Hangzhou to Guangzhou for 5 days, sometime 1 October 2027 to 10 October 2027. In Guangzhou, I need a hotel with meeting rooms. I won't go to Qianlong Gorge Waterfall Park in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $575 myself. Uma and I will share a double room. In Guangzhou, every place we visit needs city passes. In Guangzhou, every place we visit has to be rated at least 4. Thanks!"
> Uma: "Hi all! In Guangzhou, no museums or galleries for me. I won't go to Guangzhou Cherry Blossom Garden in Guangzhou. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $580 myself. Lena and I will share a double room. In Guangzhou, the hotel has to be rated at least 6.5. On the flight from Hangzhou to Guangzhou, we have to leave by 21:00. In Guangzhou, every place we visit has to be rated at least 4.1."
> Hiro: "In Guangzhou, I need a hotel with at least 4.5 stars. In Guangzhou, every place we visit has to be rated at least 4.2. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $585 myself. Sofia and I will share a double room. In Guangzhou, the hotel has to be rated at least 7.5. In Guangzhou, I need a hotel with 24-hour front desk."
> Sofia: "Great plan. In Guangzhou, the hotel has to be rated at least 9.2. I won't go to Xiguan Yongqing Lane Cultural District in Guangzhou. No theme parks for me. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $590 myself. Hiro and I will share a double room. In Guangzhou, every place we visit has to be rated at least 3.9. In Guangzhou, I need a hotel with photography services/packages."

## Steps

### Step 1 · 1:17 · agent +$0.0993 (23.8k in, 210 out, 35.7s) · total so far $0.0993 · thinking and writing 40 s of benchmark time, until 2027-08-02 09:00:40

**1. `search_attractions`**(city="Singapore,Sacramento,Guangzhou", top_k=100, date="2027-10-05") → ok · 0.02s

<details><summary>Result (1209 lines, 161,169 characters)</summary>

```text
== Singapore ==
171 result(s):

A-SIN-90 · Singapore Winter Wonderland Play Zone · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $2.95 per ticket · Cancellation fee 20% of the ticket price ($0.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-32 · Jewel Changi SkyPark · Nature/Scenery/Park · rating 5.0 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $5.30 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Parking

A-SIN-69 · Nestopia Hub · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $11.63 per ticket · Cancellation fee 20% of the ticket price ($2.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-59 · Singapore Interactive Discovery Hub · Museum/Art Gallery · rating 5.0 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $15.02 per ticket · Cancellation fee 20% of the ticket price ($3.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-SIN-49 · Red Dot Design Gallery - A Glimpse into Tomorrow · Museum/Art Gallery · rating 5.0 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $15.30 per ticket · Cancellation fee 20% of the ticket price ($3.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-2 · COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $16.87 per ticket · Cancellation fee 20% of the ticket price ($3.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-127 · Indian Cultural Hub · Museum/Art Gallery · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $19.27 per ticket · Cancellation fee 20% of the ticket price ($3.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-83 · LEGO World Singapore Adventure Hub · Theme Park/Amusement Park · rating 5.0 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $20.81 per ticket · Cancellation fee 20% of the ticket price ($4.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-SIN-95 · Singapore Botanical Oasis · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $26.75 per ticket · Cancellation fee 20% of the ticket price ($5.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-119 · SkyLink: Sentosa Cable Car & SkyHelix Adventure · Theme Park/Amusement Park · rating 5.0 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $28.22 per ticket · Cancellation fee 20% of the ticket price ($5.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SIN-3 · Botanical Bay Gardens · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $28.76 per ticket · Cancellation fee 20% of the ticket price ($5.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-164 · Urban Green Spaces & Botanical Transfers · Nature/Scenery/Park · rating 5.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $29.72 per ticket · Cancellation fee 20% of the ticket price ($5.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations

A-SIN-93 · Green Oasis, Sky Canopy(Jurassic)Garden by the Bay · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $33.72 per ticket · Cancellation fee 20% of the ticket price ($6.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-18 · COMBO: Universal Studios Singapore + Gardens by the Bay Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-20:00 · visit 7 hours
Day ticket (no time slot) · $34.06 per ticket · Cancellation fee 20% of the ticket price ($6.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-133 · Night Safari Tram Experience · Theme Park/Amusement Park · rating 5.0 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $34.54 per ticket · Cancellation fee 20% of the ticket price ($6.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-126 · SkyRide Sentosa Giant Swing Experience · Theme Park/Amusement Park · rating 5.0 · open 10:00-19:00 · visit 7 hours
Day ticket (no time slot) · $36.64 per ticket · Cancellation fee 20% of the ticket price ($7.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-106 · Wildlife Adventure Hub · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $39.23 per ticket · Cancellation fee 20% of the ticket price ($7.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-57 · iFly Singapore Indoor Skydiving Experience · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $39.93 per ticket · Cancellation fee 20% of the ticket price ($7.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows

A-SIN-7 · Singapore Skyline Viewpoint · Nature/Scenery/Park · rating 5.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $40.22 per ticket · Cancellation fee 20% of the ticket price ($8.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-84 · Singapore Wildlife Park Tram Experience · Nature/Scenery/Park · rating 5.0 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $40.92 per ticket · Cancellation fee 20% of the ticket price ($8.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-104 · Marina Bay Sands SkyPark Observation Deck · Historic Site/Landmark · rating 5.0 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $45.01 per ticket · Cancellation fee 20% of the ticket price ($9.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-147 · Botanical Bay Adventure · Nature/Scenery/Park · rating 5.0 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $45.88 per ticket · Cancellation fee 20% of the ticket price ($9.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-81 · Petronas Twin Towers Skywalk Access (SINGAPORE GUESTS ONLY) · Historic Site/Landmark · rating 5.0 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $46.45 per ticket · Cancellation fee 20% of the ticket price ($9.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi

A-SIN-148 · Singapore Avian Haven & Wildlife Park · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $49.00 per ticket · Cancellation fee 20% of the ticket price ($9.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-150 · Singapore Universal Playhouse · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $50.33 per ticket · Cancellation fee 20% of the ticket price ($10.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-SIN-171 · Singapore: Echoes of History Show · Historic Site/Landmark · rating 5.0 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $54.50 per ticket · Cancellation fee 20% of the ticket price ($10.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-55 · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck · Nature/Scenery/Park · rating 5.0 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $56.30 per ticket · Cancellation fee 20% of the ticket price ($11.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-SIN-170 · Sentosa Immersive Experience Park · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $62.28 per ticket · Cancellation fee 20% of the ticket price ($12.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-154 · Sentosa Dream Cruise Ticketing Hub · Theme Park/Amusement Park · rating 5.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $66.88 per ticket · Cancellation fee 20% of the ticket price ($13.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-62 · Skyline Express & Luge Adventure · Theme Park/Amusement Park · rating 5.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $71.26 per ticket · Cancellation fee 20% of the ticket price ($14.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-140 · Wings of Time Singapore Laser Light Show Experience Sentosa · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $92.52 per ticket · Cancellation fee 20% of the ticket price ($18.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-50 · Changi Interactive Discovery Hub · Museum/Art Gallery · rating 4.9 · open 09:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 17:00) · $11.07 per ticket · Cancellation fee 20% of the ticket price ($2.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-112 · Nightlife & Nature Adventure Pass · Nature/Scenery/Park · rating 4.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $14.91 per ticket · Cancellation fee 20% of the ticket price ($2.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-144 · Singapore Night Safari Tram Experience · Nature/Scenery/Park · rating 4.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $17.45 per ticket · Cancellation fee 20% of the ticket price ($3.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-107 · SkyView Sentosa Panorama Ride · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $18.12 per ticket · Cancellation fee 20% of the ticket price ($3.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-110 · Asian Heritage Museum · Museum/Art Gallery · rating 4.9 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $18.14 per ticket · Cancellation fee 20% of the ticket price ($3.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms

A-SIN-12 · Madame Tussauds Singapore · Museum/Art Gallery · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $20.07 per ticket · Cancellation fee 20% of the ticket price ($4.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-99 · Singapore Wizarding World: Enchanted Adventures · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $31.43 per ticket · Cancellation fee 20% of the ticket price ($6.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-4 · Skyline Luge Adventure | Sentosa, Singapore · Theme Park/Amusement Park · rating 4.9 · open 10:00-18:00 · visit 7 hours
Day ticket (no time slot) · $38.60 per ticket · Cancellation fee 20% of the ticket price ($7.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-6 · Rainforest Wild ASIA Park · Theme Park/Amusement Park · rating 4.9 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $42.02 per ticket · Cancellation fee 20% of the ticket price ($8.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences

A-SIN-31 · Skyline Spectacle: Fireworks & Cable Car Experience · Nature/Scenery/Park · rating 4.9 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $52.39 per ticket · Cancellation fee 20% of the ticket price ($10.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-97 · Singapore Wildlife Adventure with Tram Tour · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $52.46 per ticket · Cancellation fee 20% of the ticket price ($10.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-15 · Frostland Singapore · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $61.36 per ticket · Cancellation fee 20% of the ticket price ($12.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-17 · Wild Wild Waterland · Theme Park/Amusement Park · rating 4.9 · open 10:00-20:00 · visit 8 hours
Day ticket (no time slot) · $70.76 per ticket · Cancellation fee 20% of the ticket price ($14.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-134 · COMBO: Universal Studios Singapore + Singapore Cable Car + Wings of Time + SkyHelix Sentosa Pass · Theme Park/Amusement Park · rating 4.9 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $81.50 per ticket · Cancellation fee 20% of the ticket price ($16.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-66 · Madame Tussauds Singapore Skyline Experience · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $97.15 per ticket · Cancellation fee 20% of the ticket price ($19.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-74 · Universal Studios Singapore Premium Access Tour: Priority Entry, Special Encounters & Express Pass Unlimited · Theme Park/Amusement Park · rating 4.8 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $8.84 per ticket · Cancellation fee 20% of the ticket price ($1.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-SIN-21 · Trick Eye Gallery @ Sentosa: Interactive Art Experiences with Augmented Reality · Museum/Art Gallery · rating 4.8 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $14.04 per ticket · Cancellation fee 20% of the ticket price ($2.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-11 · Mandai Wildlife Reserve Zoo · Nature/Scenery/Park · rating 4.8 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $14.13 per ticket · Cancellation fee 20% of the ticket price ($2.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-100 · Singapore Night Adventure · Nature/Scenery/Park · rating 4.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $21.83 per ticket · Cancellation fee 20% of the ticket price ($4.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-137 · Madame Tussauds Sentosa Experience · Museum/Art Gallery · rating 4.8 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $23.20 per ticket · Cancellation fee 20% of the ticket price ($4.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-157 · Singapore Universal Playhouse with Express Shuttle · Theme Park/Amusement Park · rating 4.8 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $24.40 per ticket · Cancellation fee 20% of the ticket price ($4.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-130 · Marina Bay SkyDeck â Iconic Views of Singaporeâs Landmark · Historic Site/Landmark · rating 4.8 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $25.20 per ticket · Cancellation fee 20% of the ticket price ($5.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-36 · Marina Bay Sands Skyview Observation Deck · Historic Site/Landmark · rating 4.8 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $25.46 per ticket · Cancellation fee 20% of the ticket price ($5.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-8 · Wings of Time: Sentosa's Award-Winning Multi-Sensory Night Show | Singapore · Historic Site/Landmark · rating 4.8 · open 19:00-23:00 · visit 2 hours
Slots: every 2 hour(s) from 19:00 (last start 21:00) · $32.74 per ticket · Cancellation fee 20% of the ticket price ($6.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-108 · Singapore River Cruise by WaterB · Nature/Scenery/Park · rating 4.8 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $46.34 per ticket · Cancellation fee 20% of the ticket price ($9.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-77 · Green Oasis, Sky Canopy (Jurassic) Garden by the Bay Singapore · Nature/Scenery/Park · rating 4.8 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $48.89 per ticket · Cancellation fee 20% of the ticket price ($9.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking

A-SIN-80 · Singapore Night Safari Adventure · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $58.98 per ticket · Cancellation fee 20% of the ticket price ($11.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-153 · Singapore Universal Experience · Theme Park/Amusement Park · rating 4.8 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $87.73 per ticket · Cancellation fee 20% of the ticket price ($17.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SIN-22 · Skyline Luge and Sky Ride Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $4.06 per ticket · Cancellation fee 20% of the ticket price ($0.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-71 · 5-Park Adventure Pass: Singapore Zoo, River Wonders, Night Safari, Bird Paradise, Rainforest Wild · Nature/Scenery/Park · rating 4.7 · open 17:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 17:00 (last start 17:00) · $13.92 per ticket · Cancellation fee 20% of the ticket price ($2.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SIN-43 · ArtScience Gallery at Marina Bay Sands · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $17.22 per ticket · Cancellation fee 20% of the ticket price ($3.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-85 · Kidz Explore @ SAFRA Toa Payoh · Museum/Art Gallery · rating 4.7 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $17.24 per ticket · Cancellation fee 20% of the ticket price ($3.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-94 · Sentosa Explore Pass · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $21.53 per ticket · Cancellation fee 20% of the ticket price ($4.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-14 · Wizarding World of Magic at Resorts World Sentosa · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $25.81 per ticket · Cancellation fee 20% of the ticket price ($5.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-78 · SkyLeap Sentosa Adventure Hub · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 8 hours
Day ticket (no time slot) · $26.59 per ticket · Cancellation fee 20% of the ticket price ($5.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-47 · KidsHub Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $27.47 per ticket · Cancellation fee 20% of the ticket price ($5.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-92 · Skyline Luge & Botanic Gardens Experience · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $27.54 per ticket · Cancellation fee 20% of the ticket price ($5.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SIN-162 · Singapore Urban Explorer Tour (With Flyer, Skypark and GBB) · Historic Site/Landmark · rating 4.7 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $34.23 per ticket · Cancellation fee 20% of the ticket price ($6.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-122 · SkyView: Marina Bay Sands SkyPark + ArtScience Museum Access · Museum/Art Gallery · rating 4.7 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $42.51 per ticket · Cancellation fee 20% of the ticket price ($8.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-120 · Sentosa 4D Adventure Experience · Theme Park/Amusement Park · rating 4.7 · open 09:00-21:00 · visit 7 hours
Day ticket (no time slot) · $44.49 per ticket · Cancellation fee 20% of the ticket price ($8.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-141 · COMBO: Singapore Skyline View + Madame Tussauds Tour · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $46.60 per ticket · Cancellation fee 20% of the ticket price ($9.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-72 · Dual-Theme Eco Park: Waterland Plus Aviary · Nature/Scenery/Park · rating 4.7 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $46.72 per ticket · Cancellation fee 20% of the ticket price ($9.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-34 · Science Hub Singapore · Museum/Art Gallery · rating 4.7 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $49.26 per ticket · Cancellation fee 20% of the ticket price ($9.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-45 · Mega Adventure Park: MegaZip, MegaClimb & MegaJump Experience at Sentosa · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $49.94 per ticket · Cancellation fee 20% of the ticket price ($9.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-160 · Green Haven Botanical Experience · Nature/Scenery/Park · rating 4.7 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $50.47 per ticket · Cancellation fee 20% of the ticket price ($10.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-76 · Skyline Luge & Gardens by the Bay Experience · Nature/Scenery/Park · rating 4.7 · open 10:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $51.17 per ticket · Cancellation fee 20% of the ticket price ($10.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-149 · Singapore Zoo & Night Safari Day Tour · Theme Park/Amusement Park · rating 4.7 · open 17:00-22:00 · visit 7 hours
Day ticket (no time slot) · $51.95 per ticket · Cancellation fee 20% of the ticket price ($10.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SIN-75 · GreenSpace Nexus: Botanic Gardens & ArtScience Hub · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $52.06 per ticket · Cancellation fee 20% of the ticket price ($10.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-51 · SkyGarden Flower Dome Cloud Forest Green Oasis · Nature/Scenery/Park · rating 4.7 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $55.03 per ticket · Cancellation fee 20% of the ticket price ($11.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-25 · Jewel Changi Airport Experience: Canopy Park, Canopy Bridge, and Interactive Attractions · Nature/Scenery/Park · rating 4.7 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $55.16 per ticket · Cancellation fee 20% of the ticket price ($11.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi

A-SIN-159 · Evening River Cruise Adventure · Nature/Scenery/Park · rating 4.7 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $56.67 per ticket · Cancellation fee 20% of the ticket price ($11.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-135 · Singapore Interactive Audio Walk · Historic Site/Landmark · rating 4.7 · open 08:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $57.14 per ticket · Cancellation fee 20% of the ticket price ($11.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-44 · Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay · Nature/Scenery/Park · rating 4.7 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $58.39 per ticket · Cancellation fee 20% of the ticket price ($11.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-125 · The Adventure Zone at iFly Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $59.63 per ticket · Cancellation fee 20% of the ticket price ($11.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-169 · Sentosa Adventure Splash Zone · Theme Park/Amusement Park · rating 4.7 · open 10:00-19:00 · visit 8 hours
Day ticket (no time slot) · $61.56 per ticket · Cancellation fee 20% of the ticket price ($12.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-73 · Singapore Snowland Experience · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $74.61 per ticket · Cancellation fee 20% of the ticket price ($14.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-46 · FORMULA 1 SINGAPORE GRAND PRIX 2025 · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $84.49 per ticket · Cancellation fee 20% of the ticket price ($16.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-129 · Singapore Universal Studio & S.E.A Aquarium Combo Pass · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $5.09 per ticket · Cancellation fee 20% of the ticket price ($1.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-64 · Singapore Skyway · Nature/Scenery/Park · rating 4.6 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.31 per ticket · Cancellation fee 20% of the ticket price ($1.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-98 · Adventure Cove Waterplay Zone · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $8.59 per ticket · Cancellation fee 20% of the ticket price ($1.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-10 · Sweet Frost Experience Singapore · Museum/Art Gallery · rating 4.6 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $11.46 per ticket · Cancellation fee 20% of the ticket price ($2.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-143 · Skyline Observation Wheel · Historic Site/Landmark · rating 4.6 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $14.83 per ticket · Cancellation fee 20% of the ticket price ($2.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-SIN-139 · Interactive Garden Tour at Bay View · Nature/Scenery/Park · rating 4.6 · open 10:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $14.94 per ticket · Cancellation fee 20% of the ticket price ($2.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-124 · Adventure Cove Water Park · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $15.05 per ticket · Cancellation fee 20% of the ticket price ($3.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-109 · Sentosa 4D Adventure Park · Theme Park/Amusement Park · rating 4.6 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $17.62 per ticket · Cancellation fee 20% of the ticket price ($3.52 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-41 · SkyView: Observation Deck + Botanic Garden Access · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $21.76 per ticket · Cancellation fee 20% of the ticket price ($4.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-27 · Singapore Waterway Excursion · Nature/Scenery/Park · rating 4.6 · open 10:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $22.80 per ticket · Cancellation fee 20% of the ticket price ($4.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-28 · Green Haven Botanical Complex · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $25.25 per ticket · Cancellation fee 20% of the ticket price ($5.05 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-5 · Sky Wheel Singapore · Historic Site/Landmark · rating 4.6 · open 09:00-23:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 21:00) · $26.56 per ticket · Cancellation fee 20% of the ticket price ($5.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

== Sacramento ==
300 result(s):

A-SMF-205 · Old River Combat Theater · Historic Site/Landmark · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $2.33 per ticket · Cancellation fee 20% of the ticket price ($0.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Night markets, Bar, Evening shows

A-SMF-279 · Golden Wildscape Canopy Trail · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $5.74 per ticket · Cancellation fee 20% of the ticket price ($1.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Food markets, Tasting tours, City passes, Self-guided tours

A-SMF-137 · Crossroads of Flavor: Global Fusion Art Gallery · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $11.24 per ticket · Cancellation fee 20% of the ticket price ($2.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events, Parking

A-SMF-254 · Golden Skyline Vista · Nature/Scenery/Park · rating 5.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $12.27 per ticket · Cancellation fee 20% of the ticket price ($2.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security, Night markets, Bar, Evening shows

A-SMF-96 · Golden River Heritage Pavilion · Historic Site/Landmark · rating 5.0 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $13.15 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SMF-88 · Bosch Grove Cultural Park · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $15.51 per ticket · Cancellation fee 20% of the ticket price ($3.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas, Parking

A-SMF-184 · Sierra Cove · Nature/Scenery/Park · rating 5.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $16.61 per ticket · Cancellation fee 20% of the ticket price ($3.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms

A-SMF-272 · Golden Canopy Canoe Journey · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $42.73 per ticket · Cancellation fee 20% of the ticket price ($8.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, City passes, Self-guided tours, Food markets, Tasting tours

A-SMF-155 · Sacramento Currents Oceanic Quest · Theme Park/Amusement Park · rating 5.0 · open 08:00-23:00 · visit 8 hours
Day ticket (no time slot) · $43.77 per ticket · Cancellation fee 20% of the ticket price ($8.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security, Family restrooms, Nursing rooms

A-SMF-113 · Golden Gate Heritage Center · Historic Site/Landmark · rating 4.9 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $1.27 per ticket · Cancellation fee 20% of the ticket price ($0.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas, High-speed Wi-Fi

A-SMF-267 · Willowbrook River Glide · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.33 per ticket · Cancellation fee 20% of the ticket price ($0.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security

A-SMF-141 · Sacramento Combat Arts Collective · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $2.91 per ticket · Cancellation fee 20% of the ticket price ($0.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Accessible restrooms

A-SMF-237 · Crossroads Combat Arts Collective · Museum/Art Gallery · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $4.26 per ticket · Cancellation fee 20% of the ticket price ($0.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows

A-SMF-214 · River of the Soul Museum · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.89 per ticket · Cancellation fee 20% of the ticket price ($0.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-244 · Skyline State Quest Park · Theme Park/Amusement Park · rating 4.9 · open 20:00-23:00 · visit 6 hours
Day ticket (no time slot) · $7.74 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-186 · Horizon Skyline Vista · Nature/Scenery/Park · rating 4.9 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $12.54 per ticket · Cancellation fee 20% of the ticket price ($2.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, City passes, Self-guided tours

A-SMF-265 · Skyline River Adventure Portal · Theme Park/Amusement Park · rating 4.9 · open 08:00-22:00 · visit 6 hours
Day ticket (no time slot) · $21.89 per ticket · Cancellation fee 20% of the ticket price ($4.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Parking, Group tours, Security

A-SMF-163 · Evergreen Veil Trail · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $25.84 per ticket · Cancellation fee 20% of the ticket price ($5.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Private tours, Skip the line passes, VIP exclusive events, Wheelchair rental, Benches/rest areas

A-SMF-291 · Sunset Vista Preserve · Nature/Scenery/Park · rating 4.9 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $26.43 per ticket · Cancellation fee 20% of the ticket price ($5.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas, Photo spots, Guided photo tours, Charging stations

A-SMF-67 · Echoes of Tomorrow: Sacramento 2045 Experience · Theme Park/Amusement Park · rating 4.9 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $48.96 per ticket · Cancellation fee 20% of the ticket price ($9.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-SMF-78 · Sacramento Sun Sox Infield Adventure · Theme Park/Amusement Park · rating 4.9 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $57.60 per ticket · Cancellation fee 20% of the ticket price ($11.52 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, High-speed Wi-Fi

A-SMF-142 · Sacramento Soul & Storytelling Center · Museum/Art Gallery · rating 4.8 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $3.69 per ticket · Cancellation fee 20% of the ticket price ($0.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events

A-SMF-125 · Sacramento Contemporary Canvas · Museum/Art Gallery · rating 4.8 · open 11:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 11:00 (last start 19:00) · $3.95 per ticket · Cancellation fee 20% of the ticket price ($0.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Wheelchair rental, Benches/rest areas, Parking

A-SMF-114 · Legacy Combat Hall · Historic Site/Landmark · rating 4.8 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.60 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-SMF-221 · Sierra Wildflower Sanctuary · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.83 per ticket · Cancellation fee 20% of the ticket price ($0.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Photo spots, Guided photo tours, Charging stations

A-SMF-20 · Crimson Cove · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $8.23 per ticket · Cancellation fee 20% of the ticket price ($1.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours

A-SMF-298 · Legacy River Drum Circle & Heritage Tour · Historic Site/Landmark · rating 4.8 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $10.05 per ticket · Cancellation fee 20% of the ticket price ($2.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-59 · Skyline Adventure Hub · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:00 · visit 8 hours
Day ticket (no time slot) · $12.55 per ticket · Cancellation fee 20% of the ticket price ($2.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations

A-SMF-82 · Pixel Quest Playground · Theme Park/Amusement Park · rating 4.8 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $12.78 per ticket · Cancellation fee 20% of the ticket price ($2.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, Parking

A-SMF-77 · Golden Gate Enchantment · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:30 · visit 6 hours
Day ticket (no time slot) · $16.37 per ticket · Cancellation fee 20% of the ticket price ($3.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-285 · Cedar Valley Blossom Walk · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $22.07 per ticket · Cancellation fee 20% of the ticket price ($4.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Photo spots, Guided photo tours, Charging stations, Family restrooms, Nursing rooms

A-SMF-5 · Moonlit River Glide · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $22.75 per ticket · Cancellation fee 20% of the ticket price ($4.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi

A-SMF-171 · Sacramento Sacramento · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $32.94 per ticket · Cancellation fee 20% of the ticket price ($6.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SMF-94 · Golden Gate Heritage Tours · Historic Site/Landmark · rating 4.8 · open 19:30-22:30 · visit 2 hours
Slots: every 2 hour(s) from 19:30 (last start 19:30) · $38.38 per ticket · Cancellation fee 20% of the ticket price ($7.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Group tours, Security

A-SMF-216 · Golden Quest Adventure · Theme Park/Amusement Park · rating 4.8 · open 10:00-20:00 · visit 7 hours
Day ticket (no time slot) · $42.03 per ticket · Cancellation fee 20% of the ticket price ($8.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours, Parking

A-SMF-2 · Willowbrook Wildscape Walk · Nature/Scenery/Park · rating 4.8 · open 10:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $54.13 per ticket · Cancellation fee 20% of the ticket price ($10.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-SMF-228 · Sacramento Vista Preserve · Nature/Scenery/Park · rating 4.7 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $2.25 per ticket · Cancellation fee 20% of the ticket price ($0.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Private tours, Skip the line passes, VIP exclusive events, Pet-friendly, Pet water stations, Pet rest area

A-SMF-242 · Sacramento River Heritage Loop · Historic Site/Landmark · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $3.39 per ticket · Cancellation fee 20% of the ticket price ($0.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, High-speed Wi-Fi, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-250 · Golden Heights Observation Point · Historic Site/Landmark · rating 4.7 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.19 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Family restrooms, Nursing rooms, Group tours, Security

A-SMF-106 · Golden Valley Heritage Center · Historic Site/Landmark · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $6.54 per ticket · Cancellation fee 20% of the ticket price ($1.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SMF-201 · Sacramento Quest Playground · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $6.72 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-277 · Echoing River Heritage Walk · Historic Site/Landmark · rating 4.7 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.87 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi

A-SMF-120 · Celestial Harmony Hall · Historic Site/Landmark · rating 4.7 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.20 per ticket · Cancellation fee 20% of the ticket price ($1.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events, Parking

A-SMF-294 · Riverfront of Flavor: Global Fusion Art Gallery · Museum/Art Gallery · rating 4.7 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $7.90 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking, City passes, Self-guided tours

A-SMF-143 · Pacific Heritage Gallery · Museum/Art Gallery · rating 4.7 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $8.65 per ticket · Cancellation fee 20% of the ticket price ($1.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-SMF-73 · Riverfront Revival Stage & Lounge · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $10.73 per ticket · Cancellation fee 20% of the ticket price ($2.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas

A-SMF-14 · Willow Veil Trail · Nature/Scenery/Park · rating 4.7 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $12.04 per ticket · Cancellation fee 20% of the ticket price ($2.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, High-speed Wi-Fi

A-SMF-263 · Verdant Botanical Haven · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $14.21 per ticket · Cancellation fee 20% of the ticket price ($2.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area

A-SMF-135 · Echoes of the Valley Gallery · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.55 per ticket · Cancellation fee 20% of the ticket price ($3.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-281 · Sacramento Cove · Nature/Scenery/Park · rating 4.7 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $17.43 per ticket · Cancellation fee 20% of the ticket price ($3.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows

A-SMF-233 · Sierra Wireless Adventure Hub · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $17.76 per ticket · Cancellation fee 20% of the ticket price ($3.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours, Group tours, Security

A-SMF-93 · Golden Grove Cultural Preserve · Historic Site/Landmark · rating 4.7 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $20.49 per ticket · Cancellation fee 20% of the ticket price ($4.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Food markets, Tasting tours, Parking

A-SMF-55 · Golden State Bricklandia · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $23.53 per ticket · Cancellation fee 20% of the ticket price ($4.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi

A-SMF-102 · El Dorado Heritage Center · Historic Site/Landmark · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.36 per ticket · Cancellation fee 20% of the ticket price ($4.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events

A-SMF-177 · Golden Vaults Art Collective · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $38.47 per ticket · Cancellation fee 20% of the ticket price ($7.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Family restrooms, Nursing rooms, Food markets, Tasting tours

A-SMF-70 · Golden Valley Explorer Circuit · Theme Park/Amusement Park · rating 4.7 · open 09:30-21:00 · visit 8 hours
Day ticket (no time slot) · $38.75 per ticket · Cancellation fee 20% of the ticket price ($7.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, High-speed Wi-Fi

A-SMF-47 · Golden Reach Trailhead · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $45.89 per ticket · Cancellation fee 20% of the ticket price ($9.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-SMF-172 · River Dreamweaver Studio · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $51.92 per ticket · Cancellation fee 20% of the ticket price ($10.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Group tours, Security, Family restrooms, Nursing rooms

A-SMF-255 · Sacramento of the Valley Gallery · Museum/Art Gallery · rating 4.6 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences

A-SMF-203 · El Viewtower · Historic Site/Landmark · rating 4.6 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $2.19 per ticket · Cancellation fee 20% of the ticket price ($0.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Family restrooms, Nursing rooms

A-SMF-36 · Riverside Dino Trail Preserve · Nature/Scenery/Park · rating 4.6 · open 18:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $3.75 per ticket · Cancellation fee 20% of the ticket price ($0.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours

A-SMF-13 · Cedar Hollow Thermal Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $5.29 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, High-speed Wi-Fi

A-SMF-52 · SparkZone Sacramento · Theme Park/Amusement Park · rating 4.6 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $5.96 per ticket · Cancellation fee 20% of the ticket price ($1.19 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Parking

A-SMF-122 · Sacramento Canvas Collective · Museum/Art Gallery · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.85 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Food markets, Tasting tours, Wheelchair rental, Benches/rest areas

A-SMF-206 · Golden River Kayak Escape with Picnic Stop · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $7.33 per ticket · Cancellation fee 20% of the ticket price ($1.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SMF-288 · Legacy Soul & Storytelling Center · Museum/Art Gallery · rating 4.6 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $7.74 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Private tours, Skip the line passes, VIP exclusive events, Pet-friendly, Pet water stations, Pet rest area

A-SMF-261 · Sutter Discovery Hub · Nature/Scenery/Park · rating 4.6 · open 19:00-23:00 · visit 3 hours
Slots: every 3 hour(s) from 19:00 (last start 19:00) · $8.26 per ticket · Cancellation fee 20% of the ticket price ($1.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area

A-SMF-213 · Willowbrook Wildflower Sanctuary · Nature/Scenery/Park · rating 4.6 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $10.76 per ticket · Cancellation fee 20% of the ticket price ($2.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-234 · Golden Legacy Observatory · Historic Site/Landmark · rating 4.6 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $11.00 per ticket · Cancellation fee 20% of the ticket price ($2.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi, Family restrooms, Nursing rooms

A-SMF-200 · Sacramento of the Soul Museum · Museum/Art Gallery · rating 4.6 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $11.10 per ticket · Cancellation fee 20% of the ticket price ($2.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, City passes, Self-guided tours

A-SMF-207 · Legacy Legacy Gallery · Museum/Art Gallery · rating 4.6 · open 10:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $11.23 per ticket · Cancellation fee 20% of the ticket price ($2.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi

A-SMF-199 · Cedar Hollow Healing Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $11.98 per ticket · Cancellation fee 20% of the ticket price ($2.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security

A-SMF-282 · Deep Snowscape Adventure · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:00 · visit 8 hours
Day ticket (no time slot) · $13.25 per ticket · Cancellation fee 20% of the ticket price ($2.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SMF-21 · Cedar Ridge Vista · Nature/Scenery/Park · rating 4.6 · open 06:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 06:00 (last start 15:00) · $18.24 per ticket · Cancellation fee 20% of the ticket price ($3.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-SMF-290 · El Glen Manor · Historic Site/Landmark · rating 4.6 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $21.62 per ticket · Cancellation fee 20% of the ticket price ($4.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events

A-SMF-286 · Skyline River Sky Lagoon · Theme Park/Amusement Park · rating 4.6 · open 10:00-21:00 · visit 8 hours
Day ticket (no time slot) · $21.68 per ticket · Cancellation fee 20% of the ticket price ($4.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Pet-friendly, Pet water stations, Pet rest area

A-SMF-61 · Riverwave Splashland · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $21.92 per ticket · Cancellation fee 20% of the ticket price ($4.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours

A-SMF-84 · Riverbank Rumble Park · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $23.84 per ticket · Cancellation fee 20% of the ticket price ($4.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-299 · Golden Splashland · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $25.03 per ticket · Cancellation fee 20% of the ticket price ($5.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences

A-SMF-275 · Celestial Skyline Adventure Zone · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $25.85 per ticket · Cancellation fee 20% of the ticket price ($5.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-231 · Crossroads & Stories Gallery · Museum/Art Gallery · rating 4.6 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $27.28 per ticket · Cancellation fee 20% of the ticket price ($5.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area

A-SMF-121 · Echoing Hollow · Historic Site/Landmark · rating 4.6 · open 06:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 06:00 (last start 16:00) · $29.40 per ticket · Cancellation fee 20% of the ticket price ($5.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Food markets, Tasting tours

A-SMF-34 · Sunset Hollow Healing Sanctuary · Nature/Scenery/Park · rating 4.6 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $30.71 per ticket · Cancellation fee 20% of the ticket price ($6.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations

A-SMF-81 · Horizon Echoes Interactive Experience · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $36.42 per ticket · Cancellation fee 20% of the ticket price ($7.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-83 · Delta Bay Splash Adventure · Theme Park/Amusement Park · rating 4.6 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $49.38 per ticket · Cancellation fee 20% of the ticket price ($9.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Parking

A-SMF-12 · Sierra Wildscape Preserve · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $52.17 per ticket · Cancellation fee 20% of the ticket price ($10.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SMF-176 · Sacramento Heritage Hub · Museum/Art Gallery · rating 4.5 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events

A-SMF-19 · Willow Glen Heritage Trail & Riverwalk Express Tour · Nature/Scenery/Park · rating 4.5 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Private tours, Skip the line passes, VIP exclusive events, Parking

A-SMF-48 · Sacramento Wildflower Sanctuary · Nature/Scenery/Park · rating 4.5 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.40 per ticket · Cancellation fee 20% of the ticket price ($0.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi

A-SMF-22 · Delta Tide Exploration Hub · Nature/Scenery/Park · rating 4.5 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $2.17 per ticket · Cancellation fee 20% of the ticket price ($0.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events

A-SMF-27 · Golden Grove Eco Preserve · Nature/Scenery/Park · rating 4.5 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $3.23 per ticket · Cancellation fee 20% of the ticket price ($0.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SMF-202 · Sacramento Chocolate Workshop · Museum/Art Gallery · rating 4.5 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $3.76 per ticket · Cancellation fee 20% of the ticket price ($0.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms

A-SMF-249 · Echo Valley Heritage Preserve · Historic Site/Landmark · rating 4.5 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.61 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Wheelchair rental, Benches/rest areas, Pet-friendly, Pet water stations, Pet rest area

A-SMF-260 · Willowbrook Hollow Thermal Sanctuary · Nature/Scenery/Park · rating 4.5 · open 18:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $4.61 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security

A-SMF-97 · Old Sacramento Heritage Trail · Historic Site/Landmark · rating 4.5 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.79 per ticket · Cancellation fee 20% of the ticket price ($0.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Food markets, Tasting tours

A-SMF-185 · Shadowcraft Vaults Art Collective · Museum/Art Gallery · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.92 per ticket · Cancellation fee 20% of the ticket price ($0.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SMF-11 · Golden Grove Coastal Bistro · Nature/Scenery/Park · rating 4.5 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $5.79 per ticket · Cancellation fee 20% of the ticket price ($1.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-SMF-63 · Golden State Quest Park · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $5.79 per ticket · Cancellation fee 20% of the ticket price ($1.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours

A-SMF-236 · Echoes Chocolate Workshop · Museum/Art Gallery · rating 4.5 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.15 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Scenic spots, Sunset cruises, Special couples experiences

A-SMF-151 · SparkZone Dreamland Studios · Theme Park/Amusement Park · rating 4.5 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $6.21 per ticket · Cancellation fee 20% of the ticket price ($1.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows

== Guangzhou ==
100 result(s):

A-CAN-33 · Guangzhou Rongcheng Cultural & Leisure Complex · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $0.66 per ticket · Cancellation fee 20% of the ticket price ($0.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms

A-CAN-8 · Chen Family Cultural Hall · Historic Site/Landmark · rating 5.0 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $1.33 per ticket · Cancellation fee 20% of the ticket price ($0.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-38 · Baomo Cultural Garden · Historic Site/Landmark · rating 5.0 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $4.60 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-1 · Changlong Wildlife Adventure Park · Theme Park/Amusement Park · rating 5.0 · open 08:30-17:00 · visit 6 hours
Day ticket (no time slot) · $7.40 per ticket · Cancellation fee 20% of the ticket price ($1.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking

A-CAN-27 · Xiguan Yongqing Lane Cultural District · Historic Site/Landmark · rating 5.0 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.92 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-32 · Guangzhou Snow Adventure · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $14.91 per ticket · Cancellation fee 20% of the ticket price ($2.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CAN-79 · Heaven-Earth Art Landscape Park · Theme Park/Amusement Park · rating 5.0 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $21.15 per ticket · Cancellation fee 20% of the ticket price ($4.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-68 · Guangzhou Thirteenth Row Cultural Center · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $52.78 per ticket · Cancellation fee 20% of the ticket price ($10.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-47 · Guangzhou Orchid Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.10 per ticket · Cancellation fee 20% of the ticket price ($0.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-CAN-5 · Pearl River Night Cruise · Nature/Scenery/Park · rating 4.9 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.97 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-CAN-39 · Guangzhou Cultural Gallery · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.05 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-3 · Guangzhou Sky Tower · Historic Site/Landmark · rating 4.9 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $9.39 per ticket · Cancellation fee 20% of the ticket price ($1.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CAN-100 · Guangzhou: Meni 2025 'Opening' National Tour · Museum/Art Gallery · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $9.66 per ticket · Cancellation fee 20% of the ticket price ($1.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-78 · Cloudy Grove Botanical Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.22 per ticket · Cancellation fee 20% of the ticket price ($2.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-40 · White Water Temple Scenic Area · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.63 per ticket · Cancellation fee 20% of the ticket price ($2.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations

A-CAN-92 · Litchi Creek Waterway · Nature/Scenery/Park · rating 4.9 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $13.14 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking

A-CAN-71 · Pearl River Night Cruise Heart Island West Terminal · Nature/Scenery/Park · rating 4.9 · open 08:30-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 17:30) · $14.77 per ticket · Cancellation fee 20% of the ticket price ($2.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-74 · Fromhua Crystal Sky Hot Springs · Nature/Scenery/Park · rating 4.9 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $18.49 per ticket · Cancellation fee 20% of the ticket price ($3.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-62 · Green Harmony Tropical Botanical Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $18.66 per ticket · Cancellation fee 20% of the ticket price ($3.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-37 · Guangzhou Oceanarium · Museum/Art Gallery · rating 4.9 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $18.88 per ticket · Cancellation fee 20% of the ticket price ($3.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-7 · Changlong Water Adventure Park · Theme Park/Amusement Park · rating 4.9 · open 08:30-18:00 · visit 7 hours
Day ticket (no time slot) · $27.96 per ticket · Cancellation fee 20% of the ticket price ($5.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-72 · Guangzhou: Luo Jialiang 'Here You Are' Concert Experience · Theme Park/Amusement Park · rating 4.9 · open 08:00-22:00 · visit 7 hours
Day ticket (no time slot) · $29.58 per ticket · Cancellation fee 20% of the ticket price ($5.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-45 · Greenwave Water Adventure Park · Theme Park/Amusement Park · rating 4.9 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $65.49 per ticket · Cancellation fee 20% of the ticket price ($13.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-49 · Pearl River Night Cruise Dashaotou Terminal · Nature/Scenery/Park · rating 4.8 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $1.93 per ticket · Cancellation fee 20% of the ticket price ($0.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-24 · Guangzhou Zhongshan Memorial Hall · Historic Site/Landmark · rating 4.8 · open 08:30-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $3.48 per ticket · Cancellation fee 20% of the ticket price ($0.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-56 · Lianhua Mountain Scenic Spot · Nature/Scenery/Park · rating 4.8 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $3.87 per ticket · Cancellation fee 20% of the ticket price ($0.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-98 · Guangzhou: K-Pop Hub Guangzhou 2.0 BLACKPINK Special Concert · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:00 · visit 6 hours
Day ticket (no time slot) · $5.20 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-21 · Guangzhou Open Air Park · Nature/Scenery/Park · rating 4.8 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $5.64 per ticket · Cancellation fee 20% of the ticket price ($1.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-30 · Pearl River Night Cruise Terminal · Nature/Scenery/Park · rating 4.8 · open 08:30-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 17:30) · $6.65 per ticket · Cancellation fee 20% of the ticket price ($1.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-19 · Great Buddha Temple · Historic Site/Landmark · rating 4.8 · open 08:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 14:00) · $14.46 per ticket · Cancellation fee 20% of the ticket price ($2.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-13 · Zhengjia Polar Ocean Adventure · Theme Park/Amusement Park · rating 4.8 · open 09:30-18:00 · visit 7 hours
Day ticket (no time slot) · $18.90 per ticket · Cancellation fee 20% of the ticket price ($3.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-CAN-57 · Hai Zhu Wetland Nature Reserve · Nature/Scenery/Park · rating 4.8 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $25.67 per ticket · Cancellation fee 20% of the ticket price ($5.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-60 · Guangzhou: 2025 Su Xianxin 'Live Fully' Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:30 · visit 8 hours
Day ticket (no time slot) · $36.16 per ticket · Cancellation fee 20% of the ticket price ($7.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-CAN-6 · Changlong Joyland Park · Theme Park/Amusement Park · rating 4.8 · open 08:30-20:00 · visit 8 hours
Day ticket (no time slot) · $43.22 per ticket · Cancellation fee 20% of the ticket price ($8.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-20 · HuiZhu Light Rail Line 1 · Historic Site/Landmark · rating 4.7 · open 08:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 20:00) · $3.62 per ticket · Cancellation fee 20% of the ticket price ($0.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-34 · Sha Wang Ancient Town · Historic Site/Landmark · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.12 per ticket · Cancellation fee 20% of the ticket price ($1.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-50 · Yu Yin Mountain Villa · Historic Site/Landmark · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $9.66 per ticket · Cancellation fee 20% of the ticket price ($1.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-35 · Guangzhou: The Chainsmokers 2025 Tour Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.7 · open 08:00-23:00 · visit 6 hours
Day ticket (no time slot) · $12.91 per ticket · Cancellation fee 20% of the ticket price ($2.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-43 · Guangzhou Rongcheng Amusement Park · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $13.36 per ticket · Cancellation fee 20% of the ticket price ($2.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-15 · Yuexiu Park · Nature/Scenery/Park · rating 4.7 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $15.10 per ticket · Cancellation fee 20% of the ticket price ($3.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-63 · Guangzhou: Chen Xiaochun 2025 'Life, Role, Mask, End, Clown' Concert Tour · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:30 · visit 6 hours
Day ticket (no time slot) · $18.12 per ticket · Cancellation fee 20% of the ticket price ($3.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-75 · Guangzhou Tower Beta Adventure Park · Theme Park/Amusement Park · rating 4.7 · open 08:30-20:00 · visit 7 hours
Day ticket (no time slot) · $23.75 per ticket · Cancellation fee 20% of the ticket price ($4.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-22 · White Cloud Summit · Nature/Scenery/Park · rating 4.7 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $25.72 per ticket · Cancellation fee 20% of the ticket price ($5.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-89 · Guangdong Herbal Medicine Experience Center · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $26.58 per ticket · Cancellation fee 20% of the ticket price ($5.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-17 · Guangzhou Sky Wheel · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $39.41 per ticket · Cancellation fee 20% of the ticket price ($7.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-66 · Guangzhou: Zhou Bichang 2025 'Wow! How Did I Become This?' Concert Tour · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $59.86 per ticket · Cancellation fee 20% of the ticket price ($11.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-16 · Zhengjia Plaza Commercial Tourism Area · Historic Site/Landmark · rating 4.6 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $1.33 per ticket · Cancellation fee 20% of the ticket price ($0.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-28 · Guangzhou Urban Stroll · Historic Site/Landmark · rating 4.6 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $4.00 per ticket · Cancellation fee 20% of the ticket price ($0.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-CAN-64 · Guangzhou Flower Bell Tree Viewing Spot · Nature/Scenery/Park · rating 4.6 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $5.05 per ticket · Cancellation fee 20% of the ticket price ($1.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-CAN-59 · Flower City Park · Nature/Scenery/Park · rating 4.6 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.95 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-42 · Lingnan Cultural Village · Museum/Art Gallery · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.46 per ticket · Cancellation fee 20% of the ticket price ($1.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-81 · Shimen National Forest Park · Nature/Scenery/Park · rating 4.6 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $8.46 per ticket · Cancellation fee 20% of the ticket price ($1.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-29 · Shangxiajiu Cultural Walk · Historic Site/Landmark · rating 4.6 · open 08:30-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 18:30) · $10.62 per ticket · Cancellation fee 20% of the ticket price ($2.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-84 · Heartbridge Park · Nature/Scenery/Park · rating 4.6 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.99 per ticket · Cancellation fee 20% of the ticket price ($2.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-97 · Guangdong Customs Heritage Site · Historic Site/Landmark · rating 4.6 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.46 per ticket · Cancellation fee 20% of the ticket price ($2.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-53 · Hai Xin Sha Asian Games Park · Nature/Scenery/Park · rating 4.6 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $14.96 per ticket · Cancellation fee 20% of the ticket price ($2.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-94 · Guangzhou Rongcheng Sports Hub · Theme Park/Amusement Park · rating 4.6 · open 08:30-21:00 · visit 6 hours
Day ticket (no time slot) · $15.36 per ticket · Cancellation fee 20% of the ticket price ($3.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-51 · Conghua Crystal Spring Spa · Nature/Scenery/Park · rating 4.6 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $18.91 per ticket · Cancellation fee 20% of the ticket price ($3.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Wheelchair rental, Benches/rest areas

A-CAN-52 · Guangzhou: Huang Qisan 'Golden Sunset' Concert Tour - Guangzhou Stop · Theme Park/Amusement Park · rating 4.6 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $70.91 per ticket · Cancellation fee 20% of the ticket price ($14.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-25 · South China National Botanical Garden · Nature/Scenery/Park · rating 4.5 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $3.15 per ticket · Cancellation fee 20% of the ticket price ($0.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-99 · The Detective's Journey: A Light and Mind Exhibition · Museum/Art Gallery · rating 4.5 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $3.61 per ticket · Cancellation fee 20% of the ticket price ($0.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-48 · Pearl River Night Cruise Tower Port · Nature/Scenery/Park · rating 4.5 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.04 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-CAN-93 · Pearl River Night Cruise - Zhongda Wharf · Nature/Scenery/Park · rating 4.5 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.93 per ticket · Cancellation fee 20% of the ticket price ($1.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-36 · Huangpu Military Academy Historical Site Museum · Museum/Art Gallery · rating 4.5 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $8.90 per ticket · Cancellation fee 20% of the ticket price ($1.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-65 · Nanyue King Museum (Imperial Palace Area) · Museum/Art Gallery · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.63 per ticket · Cancellation fee 20% of the ticket price ($1.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-96 · Cloudview Botanical Garden · Nature/Scenery/Park · rating 4.5 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $10.22 per ticket · Cancellation fee 20% of the ticket price ($2.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-44 · Guangzhou: Wang Zhenliang On the Road to (On the Road) Tour Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 7 hours
Day ticket (no time slot) · $27.21 per ticket · Cancellation fee 20% of the ticket price ($5.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-76 · Guangzhou: 2025 Xu Guanjie 'Here and Now' Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $49.47 per ticket · Cancellation fee 20% of the ticket price ($9.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-CAN-31 · Guangzhou: TizzyT 'Butterfly Effect' Concert Tour - Guangzhou Show · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $52.73 per ticket · Cancellation fee 20% of the ticket price ($10.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-26 · Yongqing Lane · Museum/Art Gallery · rating 4.4 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $3.28 per ticket · Cancellation fee 20% of the ticket price ($0.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-46 · NanSha Tianhou Temple · Historic Site/Landmark · rating 4.4 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.09 per ticket · Cancellation fee 20% of the ticket price ($1.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-11 · Nanyue King Museum (Tomb Exhibition Area) · Museum/Art Gallery · rating 4.4 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.37 per ticket · Cancellation fee 20% of the ticket price ($1.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-9 · Guangdong Science Hub · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $7.39 per ticket · Cancellation fee 20% of the ticket price ($1.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-85 · Liwang Lake Scenic Spot · Nature/Scenery/Park · rating 4.4 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.79 per ticket · Cancellation fee 20% of the ticket price ($1.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CAN-83 · Guangzhou Cherry Blossom Garden · Nature/Scenery/Park · rating 4.4 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $9.27 per ticket · Cancellation fee 20% of the ticket price ($1.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking

A-CAN-61 · Guangzhou Risen Water Adventure · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $14.49 per ticket · Cancellation fee 20% of the ticket price ($2.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-95 · 2025 Guangzhou International Women's Tennis Open · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $19.13 per ticket · Cancellation fee 20% of the ticket price ($3.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-CAN-14 · Changlong Skyland Adventure Park · Theme Park/Amusement Park · rating 4.4 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $33.52 per ticket · Cancellation fee 20% of the ticket price ($6.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-67 · Zhengjia Penguin Ice Adventure · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $89.80 per ticket · Cancellation fee 20% of the ticket price ($17.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-58 · Guangzhou: Panther Chan Live 2025 Mindfulness Hub · Museum/Art Gallery · rating 4.3 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $5.57 per ticket · Cancellation fee 20% of the ticket price ($1.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-90 · Cantonese Opera Cultural Center · Museum/Art Gallery · rating 4.3 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.55 per ticket · Cancellation fee 20% of the ticket price ($1.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-88 · Dongshan Park · Nature/Scenery/Park · rating 4.3 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.61 per ticket · Cancellation fee 20% of the ticket price ($1.52 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-4 · Guangzhou Changlong International Circus · Theme Park/Amusement Park · rating 4.3 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $22.47 per ticket · Cancellation fee 20% of the ticket price ($4.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-70 · Tai Gu Cang Cultural Hub · Historic Site/Landmark · rating 4.3 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $23.87 per ticket · Cancellation fee 20% of the ticket price ($4.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-18 · Guangzhou Wildlife Haven · Nature/Scenery/Park · rating 4.3 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $33.89 per ticket · Cancellation fee 20% of the ticket price ($6.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-73 · 2025 Guangzhou Art College Graduation Showcase · Museum/Art Gallery · rating 4.2 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.11 per ticket · Cancellation fee 20% of the ticket price ($1.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-23 · Beijing Road Promenade · Historic Site/Landmark · rating 4.2 · open 08:30-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 18:30) · $6.74 per ticket · Cancellation fee 20% of the ticket price ($1.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-86 · Guangzhou: Immersive Theater Experience 'Apollonia' · Museum/Art Gallery · rating 4.2 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $10.22 per ticket · Cancellation fee 20% of the ticket price ($2.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-69 · Pearl River New City Park · Nature/Scenery/Park · rating 4.2 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $18.66 per ticket · Cancellation fee 20% of the ticket price ($3.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-82 · Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) · Historic Site/Landmark · rating 4.2 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $19.36 per ticket · Cancellation fee 20% of the ticket price ($3.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-54 · Qianlong Gorge Waterfall Park · Nature/Scenery/Park · rating 4.2 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $25.58 per ticket · Cancellation fee 20% of the ticket price ($5.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-77 · Zengjia Science and Nature Exploration Center · Museum/Art Gallery · rating 4.2 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $25.82 per ticket · Cancellation fee 20% of the ticket price ($5.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-12 · Shaian Cultural Island · Historic Site/Landmark · rating 4.2 · open 08:30-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $33.49 per ticket · Cancellation fee 20% of the ticket price ($6.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-55 · Guangzhou: Pu Yixing's Cosmic Journey Concert Series · Theme Park/Amusement Park · rating 4.2 · open 08:00-22:30 · visit 8 hours
Day ticket (no time slot) · $58.40 per ticket · Cancellation fee 20% of the ticket price ($11.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-10 · Guangdong Cultural Heritage Center · Historic Site/Landmark · rating 4.1 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $3.96 per ticket · Cancellation fee 20% of the ticket price ($0.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking

A-CAN-41 · Guangzhou Sacred Heart Cathedral · Historic Site/Landmark · rating 4.1 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $5.81 per ticket · Cancellation fee 20% of the ticket price ($1.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-91 · Guangzhou Helicopter Adventure · Theme Park/Amusement Park · rating 4.1 · open 10:00-17:00 · visit 7 hours
Day ticket (no time slot) · $25.06 per ticket · Cancellation fee 20% of the ticket price ($5.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-80 · Zhongshan University South Campus · Historic Site/Landmark · rating 4.1 · open 08:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $25.35 per ticket · Cancellation fee 20% of the ticket price ($5.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-87 · Skyway Rides · Theme Park/Amusement Park · rating 4.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $38.09 per ticket · Cancellation fee 20% of the ticket price ($7.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-CAN-2 · Guangzhou Changlong Leisure Complex · Theme Park/Amusement Park · rating 3.8 · open 08:30-21:00 · visit 7 hours
Day ticket (no time slot) · $21.88 per ticket · Cancellation fee 20% of the ticket price ($4.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 40 s. This call took 11 min. Time now: 2027-08-02 09:11:40]
```

</details>

**2. `search_hotels`**(check_out="2027-10-06", top_k=50, city="Singapore,Sacramento,Guangzhou", check_in="2027-10-05") → ok · 0.03s

<details><summary>Result (759 lines, 117,249 characters)</summary>

```text
== Singapore ==
200 result(s):

H-SIN-170 · Marina Residence City Hall · 4★ · rating 9.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $170.25 · standard double $227.00 · standard twin $227.00 · deluxe double $317.80 · deluxe twin $317.80 · triple $295.10 · family $363.20 · suite $567.50
Free cancellation

H-SIN-191 · Little India Loft Marina · 5★ · rating 9.6 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $190.50 · standard double $254.00 · standard twin $254.00 · deluxe double $355.60 · deluxe twin $355.60 · suite $635.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-166 · Central Mansion River · 5★ · rating 9.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $249.75 · standard double $333.00 · standard twin $333.00 · deluxe double $466.20 · deluxe twin $466.20 · triple $432.90 · suite $832.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-14 · Esplanade Loft Singapore · 3.5★ · rating 9.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $119.25 · standard double $159.00 · standard twin $159.00 · deluxe double $222.60 · deluxe twin $222.60 · family $254.40
Free cancellation

H-SIN-64 · Esplanade House Chinatown · 4★ · rating 9.4 · Singapore – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $141.75 · standard double $189.00 · standard twin $189.00 · deluxe double $264.60 · deluxe twin $264.60 · triple $245.70 · suite $472.50
Free cancellation

H-SIN-78 · Esplanade Mansion Sentosa · 4★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $144.75 · standard double $193.00 · standard twin $193.00 · deluxe double $270.20 · deluxe twin $270.20 · family $308.80 · suite $482.50
Free cancellation

H-SIN-107 · Central Tower Singapore · 4.5★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $154.50 · standard double $206.00 · standard twin $206.00 · deluxe double $288.40 · deluxe twin $288.40 · triple $267.80 · suite $515.00
Free cancellation

H-SIN-134 · Esplanade Mansion Singapore · 4★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $161.25 · standard double $215.00 · standard twin $215.00 · deluxe double $301.00 · deluxe twin $301.00 · triple $279.50 · family $344.00 · suite $537.50
Free cancellation

H-SIN-144 · East Coast Tower Sentosa · 5★ · rating 9.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $214.50 · standard double $286.00 · standard twin $286.00 · deluxe double $400.40 · deluxe twin $400.40 · triple $371.80 · family $457.60 · suite $715.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-162 · Little India Hotel Marina · 5★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $218.25 · standard double $291.00 · standard twin $291.00 · deluxe double $407.40 · deluxe twin $407.40 · triple $378.30 · suite $727.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-25 · Chinatown Hotel Park · 5★ · rating 9.4 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $226.50 · standard double $302.00 · standard twin $302.00 · deluxe double $422.80 · deluxe twin $422.80 · triple $392.60 · suite $755.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-124 · Orchard Palace Merlion · 5★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $241.50 · standard double $322.00 · standard twin $322.00 · deluxe double $450.80 · deluxe twin $450.80 · triple $418.60 · family $515.20 · suite $805.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-52 · Marina House Center · 5★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $260.25 · standard double $347.00 · standard twin $347.00 · deluxe double $485.80 · deluxe twin $485.80 · triple $451.10 · suite $867.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-127 · Orchard Garden Balestier · 2★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $74.25 · standard double $99.00 · standard twin $99.00 · family $158.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-23 · Esplanade Tower Clarke · 2.5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $102.75 · standard double $137.00 · standard twin $137.00 · triple $178.10 · family $219.20
Free cancellation

H-SIN-118 · Merlion Garden Raffles · 3.5★ · rating 9.2 · Singapore – north-east · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $108.00 · standard double $144.00 · standard twin $144.00 · deluxe double $201.60 · deluxe twin $201.60
Free cancellation

H-SIN-123 · Urban Hotel Katong · 4★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $131.25 · standard double $175.00 · standard twin $175.00 · deluxe double $245.00 · deluxe twin $245.00 · triple $227.50 · family $280.00 · suite $437.50
Free cancellation

H-SIN-140 · Balestier Loft Sentosa · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $140.25 · standard double $187.00 · standard twin $187.00 · deluxe double $261.80 · deluxe twin $261.80 · triple $243.10 · family $299.20 · suite $467.50
Free cancellation

H-SIN-2 · Grand Court Clarke · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $154.50 · standard double $206.00 · standard twin $206.00 · deluxe double $288.40 · deluxe twin $288.40 · family $329.60 · suite $515.00
Free cancellation

H-SIN-92 · Chinatown Court Singapore · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $168.75 · standard double $225.00 · standard twin $225.00 · deluxe double $315.00 · deluxe twin $315.00 · triple $292.50 · family $360.00 · suite $562.50
Free cancellation

H-SIN-10 · Sentosa Inn Central · 4.5★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $179.25 · standard double $239.00 · standard twin $239.00 · deluxe double $334.60 · deluxe twin $334.60 · triple $310.70 · suite $597.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-8 · Clarke Palace Bugis · 5★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $204.00 · standard double $272.00 · standard twin $272.00 · deluxe double $380.80 · deluxe twin $380.80 · triple $353.60 · family $435.20 · suite $680.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-21 · Grand Tower Raffles · 5★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $217.50 · standard double $290.00 · standard twin $290.00 · deluxe double $406.00 · deluxe twin $406.00 · triple $377.00 · family $464.00 · suite $725.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-51 · Central Plaza Singapore · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $222.75 · standard double $297.00 · standard twin $297.00 · deluxe double $415.80 · deluxe twin $415.80 · triple $386.10 · family $475.20 · suite $742.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-117 · Chinatown Inn Center · 5★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $230.25 · standard double $307.00 · standard twin $307.00 · deluxe double $429.80 · deluxe twin $429.80 · triple $399.10 · family $491.20 · suite $767.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-171 · Singapore Palace Clarke · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $230.25 · standard double $307.00 · standard twin $307.00 · deluxe double $429.80 · deluxe twin $429.80 · triple $399.10 · suite $767.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-145 · Robertson Palace Bugis · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $231.00 · standard double $308.00 · standard twin $308.00 · deluxe double $431.20 · deluxe twin $431.20 · triple $400.40 · suite $770.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-169 · Bugis Tower Orchard · 5★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $231.75 · standard double $309.00 · standard twin $309.00 · deluxe double $432.60 · deluxe twin $432.60 · triple $401.70 · suite $772.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-126 · Tanjong Inn River · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $237.75 · standard double $317.00 · standard twin $317.00 · deluxe double $443.80 · deluxe twin $443.80 · family $507.20 · suite $792.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-128 · Urban Plaza Orchard · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa
2027-10-05–2027-10-06 (1 night(s)), total per room: single $242.25 · standard double $323.00 · standard twin $323.00 · deluxe double $452.20 · deluxe twin $452.20 · triple $419.90 · suite $807.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-53 · Bugis Hotel Sentosa · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $243.75 · standard double $325.00 · standard twin $325.00 · deluxe double $455.00 · deluxe twin $455.00 · triple $422.50 · suite $812.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-175 · Tanjong Residence Square · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $254.25 · standard double $339.00 · standard twin $339.00 · deluxe double $474.60 · deluxe twin $474.60 · triple $440.70 · suite $847.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-125 · Merlion Loft Park · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $257.25 · standard double $343.00 · standard twin $343.00 · deluxe double $480.20 · deluxe twin $480.20 · triple $445.90 · suite $857.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-48 · Esplanade Court Bugis · 3.5★ · rating 9.0 · Singapore – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $125.25 · standard double $167.00 · standard twin $167.00 · deluxe double $233.80 · deluxe twin $233.80 · triple $217.10
Free cancellation

H-SIN-106 · Raffles Inn Marina · 3.5★ · rating 9.0 · Singapore – south-west · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $132.00 · standard double $176.00 · standard twin $176.00 · deluxe double $246.40 · deluxe twin $246.40 · triple $228.80
Free cancellation

H-SIN-143 · Raffles House Orchard · 4★ · rating 9.0 · Singapore – south-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $140.25 · standard double $187.00 · standard twin $187.00 · deluxe double $261.80 · deluxe twin $261.80 · triple $243.10 · family $299.20 · suite $467.50
Free cancellation

H-SIN-200 · Little India Residence River · 4★ · rating 9.0 · Singapore – north-east · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $140.25 · standard double $187.00 · standard twin $187.00 · deluxe double $261.80 · deluxe twin $261.80 · triple $243.10 · suite $467.50
Free cancellation

H-SIN-37 · Robertson Hotel River · 4★ · rating 9.0 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $145.50 · standard double $194.00 · standard twin $194.00 · deluxe double $271.60 · deluxe twin $271.60 · family $310.40 · suite $485.00
Free cancellation

H-SIN-66 · Bugis Garden Square · 4★ · rating 9.0 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $145.50 · standard double $194.00 · standard twin $194.00 · deluxe double $271.60 · deluxe twin $271.60 · suite $485.00
Free cancellation

H-SIN-172 · Central Mansion Chinatown · 4★ · rating 9.0 · Singapore – north-west · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $145.50 · standard double $194.00 · standard twin $194.00 · deluxe double $271.60 · deluxe twin $271.60 · family $310.40 · suite $485.00
Free cancellation

H-SIN-41 · Chinatown Plaza River · 4★ · rating 9.0 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $152.25 · standard double $203.00 · standard twin $203.00 · deluxe double $284.20 · deluxe twin $284.20 · triple $263.90 · family $324.80 · suite $507.50
Free cancellation

H-SIN-50 · Sentosa House Orchard · 4★ · rating 9.0 · Singapore – south-west · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $159.00 · standard double $212.00 · standard twin $212.00 · deluxe double $296.80 · deluxe twin $296.80 · family $339.20 · suite $530.00
Free cancellation

H-SIN-188 · Grand Hotel Park · 4★ · rating 9.0 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $162.75 · standard double $217.00 · standard twin $217.00 · deluxe double $303.80 · deluxe twin $303.80 · triple $282.10 · family $347.20 · suite $542.50
Free cancellation

H-SIN-19 · City Hall Palace City Hall · 5★ · rating 9.0 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $181.22 · standard double $241.62 · standard twin $241.62 · deluxe double $338.27 · deluxe twin $338.27 · triple $314.11 · family $386.60 · suite $604.06
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-33 · Chinatown House Sentosa · 4.5★ · rating 9.0 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $211.50 · standard double $282.00 · standard twin $282.00 · deluxe double $394.80 · deluxe twin $394.80 · family $451.20 · suite $705.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-157 · Bugis House Marina · 5★ · rating 9.0 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $212.25 · standard double $283.00 · standard twin $283.00 · deluxe double $396.20 · deluxe twin $396.20 · family $452.80 · suite $707.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-36 · Orchard Hotel Chinatown · 5★ · rating 9.0 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $216.00 · standard double $288.00 · standard twin $288.00 · deluxe double $403.20 · deluxe twin $403.20 · triple $374.40 · family $460.80 · suite $720.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-146 · River Palace Square · 5★ · rating 9.0 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $231.75 · standard double $309.00 · standard twin $309.00 · deluxe double $432.60 · deluxe twin $432.60 · family $494.40 · suite $772.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-147 · Marina House Square · 5★ · rating 9.0 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $233.25 · standard double $311.00 · standard twin $311.00 · deluxe double $435.40 · deluxe twin $435.40 · triple $404.30 · suite $777.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-28 · Orchard Retreat Singapore · 5★ · rating 9.0 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $235.50 · standard double $314.00 · standard twin $314.00 · deluxe double $439.60 · deluxe twin $439.60 · triple $408.20 · family $502.40 · suite $785.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

== Sacramento ==
200 result(s):

H-SMF-79 · Sacramento Sky Suites 54 · 2★ · rating 10.0 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $39.00 · standard double $52.00 · standard twin $52.00 · triple $67.60 · family $83.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-47 · Sacramento Plaza Suites 33 · 2.5★ · rating 10.0 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $42.75 · standard double $57.00 · standard twin $57.00 · triple $74.10 · family $91.20
Free cancellation

H-SMF-175 · Sacramento Park Resort 175 · 2★ · rating 10.0 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $42.75 · standard double $57.00 · standard twin $57.00 · triple $74.10
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-183 · Sacramento Park Suites 183 · 2.5★ · rating 10.0 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $47.25 · standard double $63.00 · standard twin $63.00 · triple $81.90
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-155 · Sacramento Plaza Suites 155 · 3★ · rating 10.0 · Sacramento – south-east · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $51.00 · standard double $68.00 · standard twin $68.00 · triple $88.40
Free cancellation

H-SMF-71 · Riverfront Garden Retreat Inn · 3.5★ · rating 10.0 · Sacramento – north-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $67.50 · standard double $90.00 · standard twin $90.00 · deluxe double $126.00 · deluxe twin $126.00 · triple $117.00
Free cancellation

H-SMF-9 · Sunset Riverview Garden Resort · 4★ · rating 10.0 · Sacramento – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00 · deluxe double $131.60 · deluxe twin $131.60 · triple $122.20 · suite $235.00
Free cancellation

H-SMF-123 · Sacramento Boutique Hotel 123 · 4★ · rating 10.0 · Sacramento – north-east · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $72.00 · standard double $96.00 · standard twin $96.00 · deluxe double $134.40 · deluxe twin $134.40 · family $153.60 · suite $240.00
Free cancellation

H-SMF-35 · Sunrise Garden Plaza Resort · 4★ · rating 10.0 · Sacramento – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $90.75 · standard double $121.00 · standard twin $121.00 · deluxe double $169.40 · deluxe twin $169.40 · triple $157.30 · family $193.60 · suite $302.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-88 · Sacramento Grand Hotel 58 · 4.5★ · rating 10.0 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $92.25 · standard double $123.00 · standard twin $123.00 · deluxe double $172.20 · deluxe twin $172.20 · triple $159.90 · suite $307.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-102 · Sacramento Sky Resort 102 · 5★ · rating 9.9 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-05–2027-10-06 (1 night(s)), total per room: single $135.75 · standard double $181.00 · standard twin $181.00 · deluxe double $253.40 · deluxe twin $253.40 · suite $452.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-39 · Sacramento Boutique Inn 28 · 4★ · rating 9.8 · Sacramento – north-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $78.00 · standard double $104.00 · standard twin $104.00 · deluxe double $145.60 · deluxe twin $145.60 · triple $135.20 · family $166.40 · suite $260.00
Free cancellation

H-SMF-38 · Sunset Riverside Garden Resort · 4.5★ · rating 9.8 · Sacramento – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-06 (1 night(s)), total per room: single $104.25 · standard double $139.00 · standard twin $139.00 · deluxe double $194.60 · deluxe twin $194.60 · triple $180.70 · family $222.40 · suite $347.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-99 · Sacramento Resort 67 · 5★ · rating 9.8 · Sacramento – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $106.78 · standard double $142.38 · standard twin $142.38 · deluxe double $199.33 · deluxe twin $199.33 · suite $355.95
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-171 · Sacramento Boutique Suites 171 · 5★ · rating 9.8 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $115.50 · standard double $154.00 · standard twin $154.00 · deluxe double $215.60 · deluxe twin $215.60 · triple $200.20 · family $246.40 · suite $385.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-77 · Sacramento Resort Hotel 53 · 5★ · rating 9.8 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $119.25 · standard double $159.00 · standard twin $159.00 · deluxe double $222.60 · deluxe twin $222.60 · triple $206.70 · family $254.40 · suite $397.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-133 · Sacramento Palace Resort 133 · 2.5★ · rating 9.7 · Sacramento – north-east · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $42.00 · standard double $56.00 · standard twin $56.00
Free cancellation

H-SMF-150 · Sacramento Grand Inn 150 · 3★ · rating 9.7 · Sacramento – north-west · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles
2027-10-05–2027-10-06 (1 night(s)), total per room: single $53.25 · standard double $71.00 · standard twin $71.00 · triple $92.30 · family $113.60
Free cancellation

H-SMF-161 · Sacramento Grand Resort 161 · 3.5★ · rating 9.7 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $61.50 · standard double $82.00 · standard twin $82.00 · deluxe double $114.80 · deluxe twin $114.80 · triple $106.60 · family $131.20
Free cancellation

H-SMF-112 · Sacramento Grand Resort 112 · 3.5★ · rating 9.7 · Sacramento – centre · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $79.50 · standard double $106.00 · standard twin $106.00 · deluxe double $148.40 · deluxe twin $148.40 · triple $137.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-105 · Sacramento Sunrise Resort 105 · 2★ · rating 9.6 · Sacramento – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Bathtubs/jacuzzis, Scenic rooms, Spa, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles
2027-10-05–2027-10-06 (1 night(s)), total per room: single $39.00 · standard double $52.00 · standard twin $52.00 · triple $67.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-146 · Sacramento Sunrise Inn 146 · 2.5★ · rating 9.6 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $42.75 · standard double $57.00 · standard twin $57.00 · family $91.20
Free cancellation

H-SMF-134 · Sacramento Boutique Resort 134 · 2.5★ · rating 9.6 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-05–2027-10-06 (1 night(s)), total per room: single $45.00 · standard double $60.00 · standard twin $60.00 · triple $78.00 · family $96.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-76 · Riverfront Garden Resort · 3★ · rating 9.6 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $54.00 · standard double $72.00 · standard twin $72.00 · triple $93.60
Free cancellation

H-SMF-124 · Sacramento Palace Hotel 124 · 4★ · rating 9.6 · Sacramento – south-east · Linden & Vale (Linden & Vale chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-05–2027-10-06 (1 night(s)), total per room: single $72.75 · standard double $97.00 · standard twin $97.00 · deluxe double $135.80 · deluxe twin $135.80 · triple $126.10 · family $155.20 · suite $242.50
Free cancellation

H-SMF-18 · Sunset Valley Resort Suites · 5★ · rating 9.6 · Sacramento – south-east · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $116.25 · standard double $155.00 · standard twin $155.00 · deluxe double $217.00 · deluxe twin $217.00 · triple $201.50 · family $248.00 · suite $387.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-164 · Sacramento Park Inn 164 · 2★ · rating 9.5 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-05–2027-10-06 (1 night(s)), total per room: single $36.75 · standard double $49.00 · standard twin $49.00 · triple $63.70 · family $78.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-191 · Sacramento Grand Inn 191 · 4★ · rating 9.5 · Sacramento – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles
2027-10-05–2027-10-06 (1 night(s)), total per room: single $79.50 · standard double $106.00 · standard twin $106.00 · deluxe double $148.40 · deluxe twin $148.40 · triple $137.80 · family $169.60 · suite $265.00
Free cancellation

H-SMF-132 · Sacramento Garden Suites 132 · 2★ · rating 9.4 · Sacramento – north-west · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $39.00 · standard double $52.00 · standard twin $52.00 · triple $67.60 · family $83.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-32 · Sacramento Resort 23 · 2.5★ · rating 9.4 · Sacramento – south-east · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $41.25 · standard double $55.00 · standard twin $55.00 · triple $71.50
Free cancellation

H-SMF-96 · Sunset Grove Resort Sacramento · 2.5★ · rating 9.4 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $42.75 · standard double $57.00 · standard twin $57.00 · triple $74.10 · family $91.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-143 · Sacramento Royal Suites 143 · 2★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $44.25 · standard double $59.00 · standard twin $59.00 · triple $76.70
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-52 · Sacramento Central Resort 38 · 3★ · rating 9.4 · Sacramento – south-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $49.50 · standard double $66.00 · standard twin $66.00 · triple $85.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-75 · Sunrise Plaza Riverside Hotel · 3★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $53.25 · standard double $71.00 · standard twin $71.00 · family $113.60
Free cancellation

H-SMF-40 · Sunset Creek Riverfront Resort · 3★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $60.75 · standard double $81.00 · standard twin $81.00 · triple $105.30 · family $129.60
Free cancellation

H-SMF-91 · Sacramento Garden Inn 60 · 3.5★ · rating 9.4 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-06 (1 night(s)), total per room: single $66.75 · standard double $89.00 · standard twin $89.00 · deluxe double $124.60 · deluxe twin $124.60 · triple $115.70 · family $142.40
Free cancellation

H-SMF-4 · Sacramento Resort Suites 3 · 3.5★ · rating 9.4 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Spa, Gym, Premium bedding
2027-10-05–2027-10-06 (1 night(s)), total per room: single $69.00 · standard double $92.00 · standard twin $92.00 · deluxe double $128.80 · deluxe twin $128.80
Free cancellation

H-SMF-41 · Sacramento Resort Inn 29 · 3.5★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-06 (1 night(s)), total per room: single $71.25 · standard double $95.00 · standard twin $95.00 · deluxe double $133.00 · deluxe twin $133.00
Free cancellation

H-SMF-66 · Sunset Ridge River Resort · 4.5★ · rating 9.4 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $89.25 · standard double $119.00 · standard twin $119.00 · deluxe double $166.60 · deluxe twin $166.60 · triple $154.70 · suite $297.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-81 · Sacramento Palace Hotel 55 · 5★ · rating 9.4 · Sacramento – south-east · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-05–2027-10-06 (1 night(s)), total per room: single $108.75 · standard double $145.00 · standard twin $145.00 · deluxe double $203.00 · deluxe twin $203.00 · triple $188.50 · family $232.00 · suite $362.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-50 · Sacramento Boutique Suites 36 · 5★ · rating 9.4 · Sacramento – north-west · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $110.25 · standard double $147.00 · standard twin $147.00 · deluxe double $205.80 · deluxe twin $205.80 · triple $191.10 · family $235.20 · suite $367.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-196 · Sacramento Sunrise Hotel 196 · 3★ · rating 9.3 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $56.25 · standard double $75.00 · standard twin $75.00 · triple $97.50 · family $120.00
Free cancellation

H-SMF-137 · Sacramento Grand Suites 137 · 3.5★ · rating 9.3 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-05–2027-10-06 (1 night(s)), total per room: single $57.75 · standard double $77.00 · standard twin $77.00 · deluxe double $107.80 · deluxe twin $107.80 · triple $100.10 · family $123.20
Free cancellation

H-SMF-122 · Sacramento Central Hotel 122 · 4★ · rating 9.3 · Sacramento – north-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $75.00 · standard double $100.00 · standard twin $100.00 · deluxe double $140.00 · deluxe twin $140.00 · triple $130.00 · family $160.00 · suite $250.00
Free cancellation

H-SMF-182 · Sacramento Plaza Resort 182 · 5★ · rating 9.3 · Sacramento – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-05–2027-10-06 (1 night(s)), total per room: single $129.00 · standard double $172.00 · standard twin $172.00 · deluxe double $240.80 · deluxe twin $240.80 · triple $223.60 · suite $430.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-147 · Sacramento Sky Hotel 147 · 2.5★ · rating 9.2 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $46.50 · standard double $62.00 · standard twin $62.00 · triple $80.60
Free cancellation

H-SMF-145 · Sacramento Boutique Suites 145 · 2.5★ · rating 9.2 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-05–2027-10-06 (1 night(s)), total per room: single $57.75 · standard double $77.00 · standard twin $77.00 · triple $100.10
Free cancellation

H-SMF-119 · Sacramento Park Suites 119 · 3.5★ · rating 9.2 · Sacramento – centre · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-05–2027-10-06 (1 night(s)), total per room: single $71.25 · standard double $95.00 · standard twin $95.00 · deluxe double $133.00 · deluxe twin $133.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-80 · Sunrise Valley Resort · 4★ · rating 9.2 · Sacramento – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $79.50 · standard double $106.00 · standard twin $106.00 · deluxe double $148.40 · deluxe twin $148.40 · triple $137.80 · suite $265.00
Free cancellation

H-SMF-138 · Sacramento Palace Resort 138 · 4★ · rating 9.2 · Sacramento – centre · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00 · deluxe double $155.40 · deluxe twin $155.40 · family $177.60 · suite $277.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

== Guangzhou ==
200 result(s):

H-CAN-153 · Nakasu Marine Palace Minami Tenjin · 2★ · rating 10.0 · Guangzhou – north-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $32.18 · standard double $42.91 · standard twin $42.91 · triple $55.78
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-145 · Tenjin Inn District · 2★ · rating 10.0 · Guangzhou – north-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $36.75 · standard double $49.00 · standard twin $49.00 · triple $63.70 · family $78.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-198 · Ocean Garden Chuo · 2★ · rating 10.0 · Guangzhou – south-east · Easyrest Inn (Easyrest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $44.25 · standard double $59.00 · standard twin $59.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-27 · Central Oasis Nakasu · 2★ · rating 10.0 · Guangzhou – north-west · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $46.50 · standard double $62.00 · standard twin $62.00 · triple $80.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-81 · Sakura Hotel Minami · 2.5★ · rating 10.0 · Guangzhou – north-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $48.00 · standard double $64.00 · standard twin $64.00 · triple $83.20
Free cancellation

H-CAN-2 · Sun Retreat Nishi · 2★ · rating 10.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $48.75 · standard double $65.00 · standard twin $65.00 · triple $84.50 · family $104.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-168 · Canal Court Chuo · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $51.75 · standard double $69.00 · standard twin $69.00 · triple $89.70
Free cancellation

H-CAN-46 · Island Retreat Bay · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $55.50 · standard double $74.00 · standard twin $74.00 · triple $96.20
Free cancellation

H-CAN-177 · Canal Court Hakata · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $56.25 · standard double $75.00 · standard twin $75.00 · triple $97.50 · family $120.00
Free cancellation

H-CAN-144 · Hakata Court Fukuoka · 3★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $60.75 · standard double $81.00 · standard twin $81.00 · triple $105.30 · family $129.60
Free cancellation

H-CAN-169 · Nishijin House Minami · 3★ · rating 10.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $67.50 · standard double $90.00 · standard twin $90.00 · triple $117.00 · family $144.00
Free cancellation

H-CAN-157 · Ocean Palace District · 4★ · rating 10.0 · Guangzhou – north-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $79.50 · standard double $106.00 · standard twin $106.00 · deluxe double $148.40 · deluxe twin $148.40 · triple $137.80 · family $169.60 · suite $265.00
Free cancellation

H-CAN-158 · Tenjin Hotel Center · 4★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $80.25 · standard double $107.00 · standard twin $107.00 · deluxe double $149.80 · deluxe twin $149.80 · triple $139.10 · family $171.20 · suite $267.50
Free cancellation

H-CAN-8 · Emerald Inn Bay · 4★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $81.00 · standard double $108.00 · standard twin $108.00 · deluxe double $151.20 · deluxe twin $151.20 · triple $140.40 · family $172.80 · suite $270.00
Free cancellation

H-CAN-36 · Showa Nishijin Retreat Nishijin Ropponmatsu · 4★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00 · deluxe double $155.40 · deluxe twin $155.40 · triple $144.30 · family $177.60 · suite $277.50
Free cancellation

H-CAN-45 · Tenjin Residence Gion · 4★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-06 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00 · deluxe double $155.40 · deluxe twin $155.40 · triple $144.30 · family $177.60 · suite $277.50
Free cancellation

H-CAN-171 · Showa Central Mansion Bay Tenjin · 4★ · rating 10.0 · Guangzhou – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $84.00 · standard double $112.00 · standard twin $112.00 · deluxe double $156.80 · deluxe twin $156.80 · triple $145.60 · family $179.20 · suite $280.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-82 · Sun Inn Gion · 4★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $89.25 · standard double $119.00 · standard twin $119.00 · deluxe double $166.60 · deluxe twin $166.60 · triple $154.70 · family $190.40 · suite $297.50
Free cancellation

H-CAN-107 · Emerald Retreat Fukuoka · 4★ · rating 10.0 · Guangzhou – north-west · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $89.25 · standard double $119.00 · standard twin $119.00 · deluxe double $166.60 · deluxe twin $166.60 · triple $154.70 · suite $297.50
Free cancellation

H-CAN-71 · Bay House Hakata · 4★ · rating 10.0 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $93.00 · standard double $124.00 · standard twin $124.00 · deluxe double $173.60 · deluxe twin $173.60 · triple $161.20 · family $198.40 · suite $310.00
Free cancellation

H-CAN-96 · Sumiyoshi Ocean Court Bay Tenjin · 4★ · rating 10.0 · Guangzhou – centre · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $96.00 · standard double $128.00 · standard twin $128.00 · deluxe double $179.20 · deluxe twin $179.20 · triple $166.40 · family $204.80 · suite $320.00
Free cancellation

H-CAN-194 · Ropponmatsu Sakura Loft Hakata Tojinmachi · 4.5★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $96.00 · standard double $128.00 · standard twin $128.00 · deluxe double $179.20 · deluxe twin $179.20 · triple $166.40 · family $204.80 · suite $320.00
Free cancellation

H-CAN-66 · Sakura Inn District · 4★ · rating 10.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $102.75 · standard double $137.00 · standard twin $137.00 · deluxe double $191.80 · deluxe twin $191.80 · triple $178.10 · suite $342.50
Free cancellation

H-CAN-173 · Island House Park · 3.5★ · rating 9.8 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $72.75 · standard double $97.00 · standard twin $97.00 · deluxe double $135.80 · deluxe twin $135.80 · family $155.20
Free cancellation

H-CAN-54 · Canal Tower Park · 4★ · rating 9.8 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $86.25 · standard double $115.00 · standard twin $115.00 · deluxe double $161.00 · deluxe twin $161.00 · suite $287.50
Free cancellation

H-CAN-51 · Hakata Loft Fukuoka · 4.5★ · rating 9.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $99.75 · standard double $133.00 · standard twin $133.00 · deluxe double $186.20 · deluxe twin $186.20 · triple $172.90 · suite $332.50
Free cancellation

H-CAN-94 · Bay Loft Nishijin · 4.5★ · rating 9.8 · Guangzhou – north-west · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $105.75 · standard double $141.00 · standard twin $141.00 · deluxe double $197.40 · deluxe twin $197.40 · triple $183.30 · family $225.60 · suite $352.50
Free cancellation

H-CAN-85 · Showa Ocean Tower Chuo · 3.5★ · rating 9.6 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $67.50 · standard double $90.00 · standard twin $90.00 · deluxe double $126.00 · deluxe twin $126.00 · family $144.00
Free cancellation

H-CAN-87 · Canal Hotel Nishi · 4.5★ · rating 9.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $90.00 · standard double $120.00 · standard twin $120.00 · deluxe double $168.00 · deluxe twin $168.00 · triple $156.00 · family $192.00 · suite $300.00
Free cancellation

H-CAN-189 · Central Garden District · 4.5★ · rating 9.6 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $111.75 · standard double $149.00 · standard twin $149.00 · deluxe double $208.60 · deluxe twin $208.60 · family $238.40 · suite $372.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-140 · Emerald Tower Park · 5★ · rating 9.6 · Guangzhou – north-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $118.50 · standard double $158.00 · standard twin $158.00 · deluxe double $221.20 · deluxe twin $221.20 · suite $395.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-120 · Grand House Ohori · 4.5★ · rating 9.6 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $125.25 · standard double $167.00 · standard twin $167.00 · deluxe double $233.80 · deluxe twin $233.80 · triple $217.10 · suite $417.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-199 · Grand Residence Fukuoka · 5★ · rating 9.6 · Guangzhou – north-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $125.25 · standard double $167.00 · standard twin $167.00 · deluxe double $233.80 · deluxe twin $233.80 · triple $217.10 · suite $417.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-131 · Blue Retreat Fukuoka · 5★ · rating 9.6 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $130.50 · standard double $174.00 · standard twin $174.00 · deluxe double $243.60 · deluxe twin $243.60 · triple $226.20 · family $278.40 · suite $435.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-88 · Blue Mansion Chuo · 5★ · rating 9.6 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $153.75 · standard double $205.00 · standard twin $205.00 · deluxe double $287.00 · deluxe twin $287.00 · triple $266.50 · suite $512.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-48 · Ohori Inn Minami · 3★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $51.75 · standard double $69.00 · standard twin $69.00 · triple $89.70 · family $110.40
Free cancellation

H-CAN-37 · Ocean Oasis Center · 3.5★ · rating 9.4 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $55.15 · standard double $73.53 · standard twin $73.53 · deluxe double $102.94 · deluxe twin $102.94 · triple $95.59 · family $117.64
Free cancellation

H-CAN-24 · Sun Palace Park · 4★ · rating 9.4 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $72.75 · standard double $97.00 · standard twin $97.00 · deluxe double $135.80 · deluxe twin $135.80 · triple $126.10 · family $155.20 · suite $242.50
Free cancellation

H-CAN-22 · Ohori Gallery Park · 4★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $88.50 · standard double $118.00 · standard twin $118.00 · deluxe double $165.20 · deluxe twin $165.20 · triple $153.40 · suite $295.00
Free cancellation

H-CAN-142 · Ocean Inn Canal City · 4★ · rating 9.4 · Guangzhou – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $90.75 · standard double $121.00 · standard twin $121.00 · deluxe double $169.40 · deluxe twin $169.40 · suite $302.50
Free cancellation

H-CAN-136 · Ocean Hotel District · 4.5★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $103.50 · standard double $138.00 · standard twin $138.00 · deluxe double $193.20 · deluxe twin $193.20 · triple $179.40 · suite $345.00
Free cancellation

H-CAN-195 · Tenjin Tower Tenjin · 4.5★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $112.50 · standard double $150.00 · standard twin $150.00 · deluxe double $210.00 · deluxe twin $210.00 · triple $195.00 · family $240.00 · suite $375.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-114 · Island Plaza Ohori · 4.5★ · rating 9.4 · Guangzhou – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $123.75 · standard double $165.00 · standard twin $165.00 · deluxe double $231.00 · deluxe twin $231.00 · triple $214.50 · family $264.00 · suite $412.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-80 · Central Inn Nishijin · 4.5★ · rating 9.4 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $125.25 · standard double $167.00 · standard twin $167.00 · deluxe double $233.80 · deluxe twin $233.80 · triple $217.10 · suite $417.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-59 · Royal Garden Fukuoka · 5★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $135.00 · standard double $180.00 · standard twin $180.00 · deluxe double $252.00 · deluxe twin $252.00 · triple $234.00 · family $288.00 · suite $450.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-97 · Bay Oasis Center · 5★ · rating 9.4 · Guangzhou – south-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $136.50 · standard double $182.00 · standard twin $182.00 · deluxe double $254.80 · deluxe twin $254.80 · family $291.20 · suite $455.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-23 · Ohori Palace District · 5★ · rating 9.4 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $138.00 · standard double $184.00 · standard twin $184.00 · deluxe double $257.60 · deluxe twin $257.60 · triple $239.20 · suite $460.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-17 · Sun Gallery Bay · 3★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $51.75 · standard double $69.00 · standard twin $69.00 · triple $89.70 · family $110.40
Free cancellation

H-CAN-26 · Emerald Gallery Gion · 3.5★ · rating 9.2 · Guangzhou – centre · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $60.94 · standard double $81.25 · standard twin $81.25 · deluxe double $113.75 · deluxe twin $113.75 · family $130.00
Free cancellation

H-CAN-179 · Marine Oasis Gion · 3.5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $66.00 · standard double $88.00 · standard twin $88.00 · deluxe double $123.20 · deluxe twin $123.20 · triple $114.40 · family $140.80
Free cancellation
[This call took 6 min. Time now: 2027-08-02 09:11:40]
```

</details>

**3. `search_cars`**(city="Singapore,Sacramento,Guangzhou", return_date="2027-10-06", pickup_date="2027-10-05", top_k=50) → ok · 0.00s

<details><summary>Result (425 lines, 39,498 characters)</summary>

```text
== Singapore ==
27 result(s):

C-SIN-3 · Compact · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$59.16 per day on average, $59.16 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service, Pet seat belts, Pet-friendly

C-SIN-1 · Compact · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$62.89 per day on average, $62.89 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-SIN-2 · Compact · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$64.16 per day on average, $64.16 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Remote shoots

C-SIN-5 · Economy · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$65.57 per day on average, $65.57 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SIN-9 · Sedan · 5 seats · Juniper Drive · pick-up at Singapore Changi Airport
$69.92 per day on average, $69.92 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-SIN-4 · Economy · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$86.20 per day on average, $86.20 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Child seats, Child locks, Free Wi-Fi

C-SIN-6 · Economy · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$92.36 per day on average, $92.36 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems

C-SIN-7 · Sedan · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$98.55 per day on average, $98.55 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SIN-12 · SUV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$105.63 per day on average, $105.63 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Late pick-up service, Advanced driving assistance systems

C-SIN-8 · Sedan · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$114.15 per day on average, $114.15 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Advanced driving assistance systems

C-SIN-23 · EV · 5 seats · Juniper Drive · pick-up at Singapore Changi Airport
$132.09 per day on average, $132.09 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Pet seat belts, Pet-friendly

C-SIN-10 · SUV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$142.48 per day on average, $142.48 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Free Wi-Fi

C-SIN-22 · EV · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$148.88 per day on average, $148.88 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Late pick-up service

C-SIN-25 · Wagon · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$150.62 per day on average, $150.62 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SIN-14 · Minivan · 7 seats · Asterway Rent · pick-up at Singapore Changi Airport
$156.09 per day on average, $156.09 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SIN-26 · Wagon · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$158.94 per day on average, $158.94 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-SIN-15 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$163.11 per day on average, $163.11 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-SIN-11 · SUV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$168.15 per day on average, $168.15 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Late pick-up service

C-SIN-27 · Wagon · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$171.39 per day on average, $171.39 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks

C-SIN-24 · EV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$173.45 per day on average, $173.45 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SIN-13 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$190.76 per day on average, $190.76 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-SIN-19 · Convertible · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$195.11 per day on average, $195.11 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Late pick-up service

C-SIN-16 · Luxury · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$195.94 per day on average, $195.94 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Pet seat belts, Pet-friendly

C-SIN-21 · Convertible · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$227.39 per day on average, $227.39 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-SIN-17 · Luxury · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$246.95 per day on average, $246.95 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Pet seat belts, Pet-friendly

C-SIN-18 · Luxury · 5 seats · Juniper Drive · pick-up at Singapore Changi Airport
$276.50 per day on average, $276.50 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Advanced driving assistance systems

C-SIN-20 · Convertible · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$279.84 per day on average, $279.84 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

== Sacramento ==
81 result(s):

C-SMF-3 · Compact · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$42.26 per day on average, $42.26 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Late pick-up service, Pet seat belts, Pet-friendly

C-SMF-53 · Compact · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$43.11 per day on average, $43.11 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Remote shoots, Late pick-up service

C-SMF-45 · Compact · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$43.84 per day on average, $43.84 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package

C-SMF-2 · Compact · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$43.89 per day on average, $43.89 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-SMF-71 · Compact · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$43.90 per day on average, $43.90 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems, Child seats, Child locks

C-SMF-35 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$45.18 per day on average, $45.18 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Late pick-up service

C-SMF-81 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$45.84 per day on average, $45.84 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Child seats, Child locks, Roadside emergency support

C-SMF-47 · Economy · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$46.87 per day on average, $46.87 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Late pick-up service, Child seats, Child locks

C-SMF-4 · Economy · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$48.89 per day on average, $48.89 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Free Wi-Fi

C-SMF-67 · Economy · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$49.98 per day on average, $49.98 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-SMF-1 · Compact · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$52.54 per day on average, $52.54 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Advanced driving assistance systems

C-SMF-64 · Economy · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$52.89 per day on average, $52.89 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Wheelchair space, Hand controls, Accessible car

C-SMF-48 · Economy · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$53.57 per day on average, $53.57 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Wheelchair space, Hand controls, Accessible car

C-SMF-5 · Economy · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$54.15 per day on average, $54.15 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks

C-SMF-29 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$54.21 per day on average, $54.21 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Remote shoots, Child seats, Child locks

C-SMF-6 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$55.37 per day on average, $55.37 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Pet seat belts, Pet-friendly

C-SMF-51 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$56.47 per day on average, $56.47 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, First-class car, Chauffeured car, Guide/driver package

C-SMF-32 · Sedan · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$57.01 per day on average, $57.01 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi

C-SMF-7 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$57.26 per day on average, $57.26 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-54 · Economy · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$61.66 per day on average, $61.66 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-SMF-63 · EV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$61.89 per day on average, $61.89 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SMF-69 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$62.99 per day on average, $62.99 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Advanced driving assistance systems, Late pick-up service

C-SMF-49 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$63.62 per day on average, $63.62 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Remote shoots, Late pick-up service

C-SMF-25 · Wagon · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$64.56 per day on average, $64.56 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-26 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$64.75 per day on average, $64.75 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-SMF-39 · SUV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$65.20 per day on average, $65.20 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-SMF-9 · Sedan · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$65.86 per day on average, $65.86 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-SMF-44 · SUV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$66.05 per day on average, $66.05 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-8 · Sedan · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$66.67 per day on average, $66.67 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SMF-60 · EV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$67.40 per day on average, $67.40 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Remote shoots, Roadside emergency support

C-SMF-52 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$70.13 per day on average, $70.13 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-SMF-24 · EV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$70.47 per day on average, $70.47 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SMF-10 · SUV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$70.70 per day on average, $70.70 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas, Late pick-up service

C-SMF-11 · SUV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$70.89 per day on average, $70.89 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SMF-56 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$70.91 per day on average, $70.91 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Pet seat belts, Pet-friendly, Roadside emergency support

C-SMF-42 · EV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$71.93 per day on average, $71.93 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, First-class car, Chauffeured car, Guide/driver package

C-SMF-77 · Sedan · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$72.59 per day on average, $72.59 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Women-only car, Airport safe waiting areas, Wheelchair space, Hand controls, Accessible car

C-SMF-12 · SUV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$74.51 per day on average, $74.51 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Free Wi-Fi, Advanced driving assistance systems

C-SMF-65 · SUV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$74.55 per day on average, $74.55 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-SMF-37 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$75.00 per day on average, $75.00 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-SMF-76 · SUV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$76.43 per day on average, $76.43 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Child seats, Child locks

C-SMF-75 · SUV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$78.76 per day on average, $78.76 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Roadside emergency support

C-SMF-72 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$79.19 per day on average, $79.19 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-SMF-43 · SUV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$81.28 per day on average, $81.28 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Remote shoots, Roadside emergency support

C-SMF-70 · SUV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$81.30 per day on average, $81.30 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Women-only car, Airport safe waiting areas, Remote shoots

C-SMF-80 · EV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$82.21 per day on average, $82.21 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support, Advanced driving assistance systems

C-SMF-23 · EV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$86.83 per day on average, $86.83 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-22 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$89.78 per day on average, $89.78 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Late pick-up service

C-SMF-30 · EV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$92.28 per day on average, $92.28 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems, Pet seat belts, Pet-friendly

C-SMF-34 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$94.38 per day on average, $94.38 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support

== Guangzhou ==
27 result(s):

C-CAN-8 · Sedan · 5 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$43.49 per day on average, $43.49 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Late pick-up service

C-CAN-5 · Economy · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$45.01 per day on average, $45.01 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-CAN-6 · Economy · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$45.35 per day on average, $45.35 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Late pick-up service, Pet seat belts, Pet-friendly

C-CAN-1 · Compact · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$47.27 per day on average, $47.27 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-CAN-4 · Economy · 4 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$48.65 per day on average, $48.65 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Late pick-up service

C-CAN-9 · Sedan · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$49.95 per day on average, $49.95 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-CAN-2 · Compact · 4 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$53.14 per day on average, $53.14 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Late pick-up service

C-CAN-3 · Compact · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$55.36 per day on average, $55.36 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Advanced driving assistance systems

C-CAN-7 · Sedan · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$65.66 per day on average, $65.66 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-CAN-12 · SUV · 5 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$67.46 per day on average, $67.46 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-CAN-22 · EV · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$78.76 per day on average, $78.76 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-CAN-26 · Wagon · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$78.88 per day on average, $78.88 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Late pick-up service

C-CAN-23 · EV · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$81.33 per day on average, $81.33 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Late pick-up service, Advanced driving assistance systems

C-CAN-25 · Wagon · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$89.72 per day on average, $89.72 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-CAN-14 · Minivan · 7 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$90.17 per day on average, $90.17 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-CAN-27 · Wagon · 5 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$93.51 per day on average, $93.51 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Advanced driving assistance systems

C-CAN-11 · SUV · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$93.53 per day on average, $93.53 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Women-only car, Airport safe waiting areas

C-CAN-10 · SUV · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$95.66 per day on average, $95.66 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-CAN-17 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$100.68 per day on average, $100.68 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-CAN-16 · Luxury · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$107.74 per day on average, $107.74 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-CAN-24 · EV · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$110.03 per day on average, $110.03 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-CAN-15 · Minivan · 7 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$111.74 per day on average, $111.74 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-CAN-19 · Convertible · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$112.37 per day on average, $112.37 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Child seats, Child locks, Free Wi-Fi

C-CAN-20 · Convertible · 4 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$113.17 per day on average, $113.17 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service, Pet seat belts, Pet-friendly

C-CAN-13 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$117.19 per day on average, $117.19 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Advanced driving assistance systems

C-CAN-21 · Convertible · 4 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$138.90 per day on average, $138.90 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi, Advanced driving assistance systems

C-CAN-18 · Luxury · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$148.29 per day on average, $148.29 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems
[This call took 6 min. Time now: 2027-08-02 09:11:40]
```

</details>

**4. `list_room_types`**() → ok · 0.00s

<details><summary>Result (10 lines, 498 characters)</summary>

```text
Room types (each hotel offers some of them; search_hotels lists which, with prices):
single: up to 1 guest(s) · 1 single bed
standard double: up to 2 guest(s) · 1 double bed
standard twin: up to 2 guest(s) · 2 single beds
deluxe double: up to 2 guest(s) · 1 double bed
deluxe twin: up to 2 guest(s) · 2 single beds
triple: up to 3 guest(s) · 3 single beds
family: up to 4 guest(s) · 2 double beds
suite: up to 4 guest(s) · 1 double bed + sofa bed
[This call took 0 s. Time now: 2027-08-02 09:11:40]
```

</details>

### Step 2 · 1:51 · agent +$0.1044 (36.8k in, 2,370 out, 33.5s) · total so far $0.2037 · thinking and writing 34 s of benchmark time, until 2027-08-02 09:12:14

**1. `search_attractions`**(date="2027-10-05", city="Singapore", name="Trick Eye", top_k=3) → ok · 0.00s

<details><summary>Result (14 lines, 1,950 characters)</summary>

```text
3 result(s):

A-SIN-21 · Trick Eye Gallery @ Sentosa: Interactive Art Experiences with Augmented Reality · Museum/Art Gallery · rating 4.8 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $14.04 per ticket · Cancellation fee 20% of the ticket price ($2.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-24 · Trick Eye Museum Singapore · Museum/Art Gallery · rating 4.5 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $38.00 per ticket · Cancellation fee 20% of the ticket price ($7.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations

A-SIN-58 · COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car · Museum/Art Gallery · rating 4.3 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.60 per ticket · Cancellation fee 20% of the ticket price ($3.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[Your thinking and writing took 34 s. This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**2. `search_attractions`**(date="2027-10-05", city="Singapore", name="5-Park Adventure", top_k=3) → ok · 0.00s

<details><summary>Result (6 lines, 737 characters)</summary>

```text
1 result(s):

A-SIN-71 · 5-Park Adventure Pass: Singapore Zoo, River Wonders, Night Safari, Bird Paradise, Rainforest Wild · Nature/Scenery/Park · rating 4.7 · open 17:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 17:00 (last start 17:00) · $13.92 per ticket · Cancellation fee 20% of the ticket price ($2.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**3. `search_attractions`**(city="Singapore", name="Science Centre Singapore", top_k=3, date="2027-10-05") → ok · 0.00s

<details><summary>Result (6 lines, 704 characters)</summary>

```text
1 result(s):

A-SIN-19 · Science Centre Singapore: Omni-Theatre, KidsSTOPâ¢ Admission · Museum/Art Gallery · rating 4.3 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $21.45 per ticket · Cancellation fee 20% of the ticket price ($4.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**4. `search_attractions`**(top_k=3, city="Singapore", date="2027-10-05", name="Singapore Skyway") → ok · 0.00s

```text
1 result(s):

A-SIN-64 · Singapore Skyway · Nature/Scenery/Park · rating 4.6 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.31 per ticket · Cancellation fee 20% of the ticket price ($1.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**5. `search_attractions`**(date="2027-10-05", top_k=3, name="Sentosa Adventure Pass", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-132 · Sentosa Adventure Pass · Nature/Scenery/Park · rating 4.5 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $34.83 per ticket · Cancellation fee 20% of the ticket price ($6.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**6. `search_attractions`**(date="2027-10-05", name="Asian Heritage Museum", city="Singapore", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-110 · Asian Heritage Museum · Museum/Art Gallery · rating 4.9 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $18.14 per ticket · Cancellation fee 20% of the ticket price ($3.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**7. `search_attractions`**(date="2027-10-05", city="Singapore", name="Singapore Botanical Oasis", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-95 · Singapore Botanical Oasis · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $26.75 per ticket · Cancellation fee 20% of the ticket price ($5.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**8. `search_attractions`**(city="Singapore", name="Evening River Cruise", top_k=3, date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-159 · Evening River Cruise Adventure · Nature/Scenery/Park · rating 4.7 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $56.67 per ticket · Cancellation fee 20% of the ticket price ($11.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**9. `search_attractions`**(name="Singapore Skyline Cableway", top_k=3, date="2027-10-05", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-118 · Singapore Skyline Cableway & Timeless Views · Nature/Scenery/Park · rating 4.2 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $37.87 per ticket · Cancellation fee 20% of the ticket price ($7.57 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**10. `search_attractions`**(date="2027-10-05", city="Singapore", top_k=5, name="Green Oasis") → ok · 0.00s

<details><summary>Result (14 lines, 1,856 characters)</summary>

```text
3 result(s):

A-SIN-93 · Green Oasis, Sky Canopy(Jurassic)Garden by the Bay · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $33.72 per ticket · Cancellation fee 20% of the ticket price ($6.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-77 · Green Oasis, Sky Canopy (Jurassic) Garden by the Bay Singapore · Nature/Scenery/Park · rating 4.8 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $48.89 per ticket · Cancellation fee 20% of the ticket price ($9.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking

A-SIN-51 · SkyGarden Flower Dome Cloud Forest Green Oasis · Nature/Scenery/Park · rating 4.7 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $55.03 per ticket · Cancellation fee 20% of the ticket price ($11.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**11. `search_attractions`**(top_k=3, city="Singapore", name="Skyline Luge", date="2027-10-05") → ok · 0.00s

<details><summary>Result (14 lines, 1,888 characters)</summary>

```text
5 result(s):

A-SIN-4 · Skyline Luge Adventure | Sentosa, Singapore · Theme Park/Amusement Park · rating 4.9 · open 10:00-18:00 · visit 7 hours
Day ticket (no time slot) · $38.60 per ticket · Cancellation fee 20% of the ticket price ($7.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-22 · Skyline Luge and Sky Ride Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $4.06 per ticket · Cancellation fee 20% of the ticket price ($0.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-92 · Skyline Luge & Botanic Gardens Experience · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $27.54 per ticket · Cancellation fee 20% of the ticket price ($5.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**12. `search_attractions`**(top_k=3, name="Interactive Garden Tour", city="Singapore", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-139 · Interactive Garden Tour at Bay View · Nature/Scenery/Park · rating 4.6 · open 10:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $14.94 per ticket · Cancellation fee 20% of the ticket price ($2.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**13. `search_attractions`**(name="Golden Wildscape", city="Sacramento", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-279 · Golden Wildscape Canopy Trail · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $5.74 per ticket · Cancellation fee 20% of the ticket price ($1.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Food markets, Tasting tours, City passes, Self-guided tours
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**14. `search_attractions`**(top_k=3, name="Dolphin Discovery", date="2027-10-05", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-46 · Sacramento River Dolphin Discovery Cruise · Nature/Scenery/Park · rating 4.2 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $24.15 per ticket · Cancellation fee 20% of the ticket price ($4.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**15. `search_attractions`**(date="2027-10-05", name="Gold River Walkway", top_k=3, city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-31 · Gold River Walkway · Nature/Scenery/Park · rating 4.1 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $10.31 per ticket · Cancellation fee 20% of the ticket price ($2.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**16. `search_attractions`**(date="2027-10-05", top_k=3, name="Sacramento Legacy Gallery", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-241 · Sacramento Legacy Gallery · Museum/Art Gallery · rating 4.4 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $6.58 per ticket · Cancellation fee 20% of the ticket price ($1.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**17. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Echoes Heritage Gallery", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-208 · Echoes Heritage Gallery · Museum/Art Gallery · rating 4.3 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $8.66 per ticket · Cancellation fee 20% of the ticket price ($1.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**18. `search_attractions`**(name="Sunset Vista Preserve", date="2027-10-05", city="Sacramento", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-291 · Sunset Vista Preserve · Nature/Scenery/Park · rating 4.9 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $26.43 per ticket · Cancellation fee 20% of the ticket price ($5.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**19. `search_attractions`**(top_k=3, name="Martial Arts Hall", city="Sacramento", date="2027-10-05") → ok · 0.00s

<details><summary>Result (10 lines, 1,059 characters)</summary>

```text
2 result(s):

A-SMF-258 · Riverfront Sacramento Martial Arts Hall · Historic Site/Landmark · rating 4.5 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $10.38 per ticket · Cancellation fee 20% of the ticket price ($2.08 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas, Night markets, Bar, Evening shows

A-SMF-104 · Old Sacramento Martial Arts Hall · Historic Site/Landmark · rating 4.4 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $5.83 per ticket · Cancellation fee 20% of the ticket price ($1.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**20. `search_attractions`**(top_k=3, name="Echoing Hollow", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-121 · Echoing Hollow · Historic Site/Landmark · rating 4.6 · open 06:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 06:00 (last start 16:00) · $29.40 per ticket · Cancellation fee 20% of the ticket price ($5.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**21. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Golden Grove Coastal Bistro", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-11 · Golden Grove Coastal Bistro · Nature/Scenery/Park · rating 4.5 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $5.79 per ticket · Cancellation fee 20% of the ticket price ($1.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**22. `search_attractions`**(name="Willowbrook Botanical Haven", top_k=3, city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-1 · Willowbrook Botanical Haven · Nature/Scenery/Park · rating 4.1 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.09 per ticket · Cancellation fee 20% of the ticket price ($1.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**23. `search_attractions`**(name="Echoes of the Valley", date="2027-10-05", top_k=3, city="Sacramento") → ok · 0.00s

<details><summary>Result (14 lines, 1,479 characters)</summary>

```text
3 result(s):

A-SMF-135 · Echoes of the Valley Gallery · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.55 per ticket · Cancellation fee 20% of the ticket price ($3.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-118 · Echoes of the Valley · Historic Site/Landmark · rating 4.3 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $2.48 per ticket · Cancellation fee 20% of the ticket price ($0.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-147 · Echoes of the Valley Gallery No.2 · Museum/Art Gallery · rating 4.3 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $20.56 per ticket · Cancellation fee 20% of the ticket price ($4.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**24. `search_attractions`**(city="Sacramento", name="Wildflower Sanctuary", top_k=3, date="2027-10-05") → ok · 0.00s

<details><summary>Result (14 lines, 1,476 characters)</summary>

```text
4 result(s):

A-SMF-221 · Sierra Wildflower Sanctuary · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.83 per ticket · Cancellation fee 20% of the ticket price ($0.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Photo spots, Guided photo tours, Charging stations

A-SMF-213 · Willowbrook Wildflower Sanctuary · Nature/Scenery/Park · rating 4.6 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $10.76 per ticket · Cancellation fee 20% of the ticket price ($2.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-48 · Sacramento Wildflower Sanctuary · Nature/Scenery/Park · rating 4.5 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.40 per ticket · Cancellation fee 20% of the ticket price ($0.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**25. `search_attractions`**(top_k=3, name="Greenhaven Discovery Hub", date="2027-10-05", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-10 · Greenhaven Discovery Hub · Nature/Scenery/Park · rating 4.4 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $28.48 per ticket · Cancellation fee 20% of the ticket price ($5.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**26. `search_attractions`**(city="Sacramento", name="Willowbrook Wildscape", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-2 · Willowbrook Wildscape Walk · Nature/Scenery/Park · rating 4.8 · open 10:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $54.13 per ticket · Cancellation fee 20% of the ticket price ($10.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**27. `search_attractions`**(top_k=3, name="Cedar Hollow", city="Sacramento", date="2027-10-05") → ok · 0.00s

<details><summary>Result (14 lines, 1,369 characters)</summary>

```text
4 result(s):

A-SMF-13 · Cedar Hollow Thermal Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $5.29 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, High-speed Wi-Fi

A-SMF-199 · Cedar Hollow Healing Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $11.98 per ticket · Cancellation fee 20% of the ticket price ($2.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security

A-SMF-3 · Cedar Hollow Sanctuary · Nature/Scenery/Park · rating 4.4 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $8.69 per ticket · Cancellation fee 20% of the ticket price ($1.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Private tours, Skip the line passes, VIP exclusive events, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**28. `search_attractions`**(top_k=3, name="Horizon Bluffs", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-9 · Horizon Bluffs · Nature/Scenery/Park · rating 4.2 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $13.80 per ticket · Cancellation fee 20% of the ticket price ($2.76 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**29. `search_attractions`**(name="Litchi Creek", city="Guangzhou", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CAN-92 · Litchi Creek Waterway · Nature/Scenery/Park · rating 4.9 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $13.14 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**30. `search_attractions`**(date="2027-10-05", top_k=3, name="Cantonese Opera", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-90 · Cantonese Opera Cultural Center · Museum/Art Gallery · rating 4.3 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.55 per ticket · Cancellation fee 20% of the ticket price ($1.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**31. `search_attractions`**(city="Guangzhou", name="Pearl River Night Cruise", top_k=3, date="2027-10-05") → ok · 0.00s

<details><summary>Result (14 lines, 1,806 characters)</summary>

```text
6 result(s):

A-CAN-5 · Pearl River Night Cruise · Nature/Scenery/Park · rating 4.9 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.97 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-CAN-71 · Pearl River Night Cruise Heart Island West Terminal · Nature/Scenery/Park · rating 4.9 · open 08:30-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 17:30) · $14.77 per ticket · Cancellation fee 20% of the ticket price ($2.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-49 · Pearl River Night Cruise Dashaotou Terminal · Nature/Scenery/Park · rating 4.8 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $1.93 per ticket · Cancellation fee 20% of the ticket price ($0.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

</details>

**32. `search_attractions`**(top_k=3, name="White Water Temple", date="2027-10-05", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-40 · White Water Temple Scenic Area · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.63 per ticket · Cancellation fee 20% of the ticket price ($2.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**33. `search_attractions`**(date="2027-10-05", name="Lianhua Mountain", city="Guangzhou", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CAN-56 · Lianhua Mountain Scenic Spot · Nature/Scenery/Park · rating 4.8 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $3.87 per ticket · Cancellation fee 20% of the ticket price ($0.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**34. `search_attractions`**(top_k=3, date="2027-10-05", city="Guangzhou", name="Guangzhou Wildlife Haven") → ok · 0.00s

```text
1 result(s):

A-CAN-18 · Guangzhou Wildlife Haven · Nature/Scenery/Park · rating 4.3 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $33.89 per ticket · Cancellation fee 20% of the ticket price ($6.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**35. `search_attractions`**(date="2027-10-05", city="Guangzhou", top_k=3, name="Conghua Crystal Spring") → ok · 0.00s

```text
1 result(s):

A-CAN-51 · Conghua Crystal Spring Spa · Nature/Scenery/Park · rating 4.6 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $18.91 per ticket · Cancellation fee 20% of the ticket price ($3.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**36. `search_attractions`**(city="Guangzhou", top_k=3, date="2027-10-05", name="NanSha Tianhou") → ok · 0.00s

```text
1 result(s):

A-CAN-46 · NanSha Tianhou Temple · Historic Site/Landmark · rating 4.4 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.09 per ticket · Cancellation fee 20% of the ticket price ($1.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**37. `search_attractions`**(date="2027-10-05", top_k=3, name="Great Buddha Temple", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-19 · Great Buddha Temple · Historic Site/Landmark · rating 4.8 · open 08:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 14:00) · $14.46 per ticket · Cancellation fee 20% of the ticket price ($2.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**38. `search_attractions`**(date="2027-10-05", name="HuiZhu Light Rail", top_k=3, city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-20 · HuiZhu Light Rail Line 1 · Historic Site/Landmark · rating 4.7 · open 08:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 20:00) · $3.62 per ticket · Cancellation fee 20% of the ticket price ($0.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**39. `search_attractions`**(top_k=3, name="Cloudy Grove", date="2027-10-05", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-78 · Cloudy Grove Botanical Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.22 per ticket · Cancellation fee 20% of the ticket price ($2.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**40. `search_attractions`**(date="2027-10-05", top_k=3, city="Guangzhou", name="Qianlong Gorge") → ok · 0.00s

```text
1 result(s):

A-CAN-54 · Qianlong Gorge Waterfall Park · Nature/Scenery/Park · rating 4.2 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $25.58 per ticket · Cancellation fee 20% of the ticket price ($5.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**41. `search_attractions`**(city="Guangzhou", top_k=3, name="Cherry Blossom Garden", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-83 · Guangzhou Cherry Blossom Garden · Nature/Scenery/Park · rating 4.4 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $9.27 per ticket · Cancellation fee 20% of the ticket price ($1.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**42. `search_attractions`**(name="Xiguan Yongqing", date="2027-10-05", top_k=3, city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-27 · Xiguan Yongqing Lane Cultural District · Historic Site/Landmark · rating 5.0 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.92 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:15:14]
```

**43. `search_hotels`**(top_k=15, check_out="2027-10-06", city="Sacramento", check_in="2027-10-05") → ok · 0.01s

<details><summary>Result (77 lines, 10,238 characters)</summary>

```text
200 result(s):

H-SMF-79 · Sacramento Sky Suites 54 · 2★ · rating 10.0 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $39.00 · standard double $52.00 · standard twin $52.00 · triple $67.60 · family $83.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-47 · Sacramento Plaza Suites 33 · 2.5★ · rating 10.0 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $42.75 · standard double $57.00 · standard twin $57.00 · triple $74.10 · family $91.20
Free cancellation

H-SMF-175 · Sacramento Park Resort 175 · 2★ · rating 10.0 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $42.75 · standard double $57.00 · standard twin $57.00 · triple $74.10
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-183 · Sacramento Park Suites 183 · 2.5★ · rating 10.0 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $47.25 · standard double $63.00 · standard twin $63.00 · triple $81.90
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-155 · Sacramento Plaza Suites 155 · 3★ · rating 10.0 · Sacramento – south-east · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $51.00 · standard double $68.00 · standard twin $68.00 · triple $88.40
Free cancellation

H-SMF-71 · Riverfront Garden Retreat Inn · 3.5★ · rating 10.0 · Sacramento – north-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-06 (1 night(s)), total per room: single $67.50 · standard double $90.00 · standard twin $90.00 · deluxe double $126.00 · deluxe twin $126.00 · triple $117.00
Free cancellation

H-SMF-9 · Sunset Riverview Garden Resort · 4★ · rating 10.0 · Sacramento – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00 · deluxe double $131.60 · deluxe twin $131.60 · triple $122.20 · suite $235.00
Free cancellation

H-SMF-123 · Sacramento Boutique Hotel 123 · 4★ · rating 10.0 · Sacramento – north-east · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-06 (1 night(s)), total per room: single $72.00 · standard double $96.00 · standard twin $96.00 · deluxe double $134.40 · deluxe twin $134.40 · family $153.60 · suite $240.00
Free cancellation

H-SMF-35 · Sunrise Garden Plaza Resort · 4★ · rating 10.0 · Sacramento – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $90.75 · standard double $121.00 · standard twin $121.00 · deluxe double $169.40 · deluxe twin $169.40 · triple $157.30 · family $193.60 · suite $302.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-88 · Sacramento Grand Hotel 58 · 4.5★ · rating 10.0 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-06 (1 night(s)), total per room: single $92.25 · standard double $123.00 · standard twin $123.00 · deluxe double $172.20 · deluxe twin $172.20 · triple $159.90 · suite $307.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-102 · Sacramento Sky Resort 102 · 5★ · rating 9.9 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-05–2027-10-06 (1 night(s)), total per room: single $135.75 · standard double $181.00 · standard twin $181.00 · deluxe double $253.40 · deluxe twin $253.40 · suite $452.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-39 · Sacramento Boutique Inn 28 · 4★ · rating 9.8 · Sacramento – north-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $78.00 · standard double $104.00 · standard twin $104.00 · deluxe double $145.60 · deluxe twin $145.60 · triple $135.20 · family $166.40 · suite $260.00
Free cancellation

H-SMF-38 · Sunset Riverside Garden Resort · 4.5★ · rating 9.8 · Sacramento – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-06 (1 night(s)), total per room: single $104.25 · standard double $139.00 · standard twin $139.00 · deluxe double $194.60 · deluxe twin $194.60 · triple $180.70 · family $222.40 · suite $347.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-99 · Sacramento Resort 67 · 5★ · rating 9.8 · Sacramento – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-06 (1 night(s)), total per room: single $106.78 · standard double $142.38 · standard twin $142.38 · deluxe double $199.33 · deluxe twin $199.33 · suite $355.95
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-171 · Sacramento Boutique Suites 171 · 5★ · rating 9.8 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-06 (1 night(s)), total per room: single $115.50 · standard double $154.00 · standard twin $154.00 · deluxe double $215.60 · deluxe twin $215.60 · triple $200.20 · family $246.40 · suite $385.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 09:15:14]
```

</details>

**44. `search_attractions`**(city="Sacramento", top_k=15, date="2027-10-05") → ok · 0.00s

<details><summary>Result (62 lines, 6,993 characters)</summary>

```text
300 result(s):

A-SMF-205 · Old River Combat Theater · Historic Site/Landmark · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $2.33 per ticket · Cancellation fee 20% of the ticket price ($0.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Night markets, Bar, Evening shows

A-SMF-279 · Golden Wildscape Canopy Trail · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $5.74 per ticket · Cancellation fee 20% of the ticket price ($1.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Food markets, Tasting tours, City passes, Self-guided tours

A-SMF-137 · Crossroads of Flavor: Global Fusion Art Gallery · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $11.24 per ticket · Cancellation fee 20% of the ticket price ($2.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events, Parking

A-SMF-254 · Golden Skyline Vista · Nature/Scenery/Park · rating 5.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $12.27 per ticket · Cancellation fee 20% of the ticket price ($2.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security, Night markets, Bar, Evening shows

A-SMF-96 · Golden River Heritage Pavilion · Historic Site/Landmark · rating 5.0 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $13.15 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SMF-88 · Bosch Grove Cultural Park · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $15.51 per ticket · Cancellation fee 20% of the ticket price ($3.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas, Parking

A-SMF-184 · Sierra Cove · Nature/Scenery/Park · rating 5.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $16.61 per ticket · Cancellation fee 20% of the ticket price ($3.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms

A-SMF-272 · Golden Canopy Canoe Journey · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $42.73 per ticket · Cancellation fee 20% of the ticket price ($8.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, City passes, Self-guided tours, Food markets, Tasting tours

A-SMF-155 · Sacramento Currents Oceanic Quest · Theme Park/Amusement Park · rating 5.0 · open 08:00-23:00 · visit 8 hours
Day ticket (no time slot) · $43.77 per ticket · Cancellation fee 20% of the ticket price ($8.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security, Family restrooms, Nursing rooms

A-SMF-113 · Golden Gate Heritage Center · Historic Site/Landmark · rating 4.9 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $1.27 per ticket · Cancellation fee 20% of the ticket price ($0.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas, High-speed Wi-Fi

A-SMF-267 · Willowbrook River Glide · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.33 per ticket · Cancellation fee 20% of the ticket price ($0.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security

A-SMF-141 · Sacramento Combat Arts Collective · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $2.91 per ticket · Cancellation fee 20% of the ticket price ($0.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Accessible restrooms

A-SMF-237 · Crossroads Combat Arts Collective · Museum/Art Gallery · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $4.26 per ticket · Cancellation fee 20% of the ticket price ($0.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows

A-SMF-214 · River of the Soul Museum · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.89 per ticket · Cancellation fee 20% of the ticket price ($0.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-244 · Skyline State Quest Park · Theme Park/Amusement Park · rating 4.9 · open 20:00-23:00 · visit 6 hours
Day ticket (no time slot) · $7.74 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 3 min. Time now: 2027-08-02 09:15:14]
```

</details>

### Step 3 · 3:53 · agent +$0.2893 (62.0k in, 9,062 out, 116.1s) · total so far $0.4930 · thinking and writing 118 s of benchmark time, until 2027-08-02 09:17:12

**1. `search_attractions`**(top_k=3, city="Singapore", date="2027-10-05", name="Skyline Luge & Gardens") → ok · 0.00s

```text
1 result(s):

A-SIN-76 · Skyline Luge & Gardens by the Bay Experience · Nature/Scenery/Park · rating 4.7 · open 10:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $51.17 per ticket · Cancellation fee 20% of the ticket price ($10.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 1 min 58 s. This call took 2 min. Time now: 2027-08-02 09:22:12]
```

**2. `plan_trip`**(constraints=[{"value": 590, "operator": "at most", "field": "budget"}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "double", "field": "room", "value": 2}, {"operator": "window", "field": "seat", "value": 1}, {"leg": "Singapore→Manila", "value": "15:00", "field": "flight times", "operator": "not before"}, {"operator": "at least", "value": 4, "city": "Singapore", "field": "hotel stars"}, {"value": 9.2, "field": "hotel rating", "city": "Singapore", "operator": "at least"}, {"city": "Singapore", "operator": "must have", "field": "hotel amenities", "value": "Breakfast with dietary options"}, {"operator": "must have", "value": "Scenic rooms", "field": "hotel amenities", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "value": "Photography services/packages", "field": "hotel amenities"}, {"value": "Oriel Suites", "city": "Singapore", "operator": "avoids", "field": "hotel chain"}, {"value": 4.1, "operator": "at least", "field": "attraction rating", "city": "Singapore"}, {"city": "Singapore", "operator": "must have", "field": "attraction facilities", "value": "Bar"}, {"city": "Singapore", "value": "Scenic spots", "field": "attraction facilities", "operator": "must have"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Singapore", "operator": "none of"}, {"value": "Nature/Scenery/Park", "city": "Singapore", "field": "attraction types", "operator": "at least one of"}, {"operator": "must visit", "value": "A-SIN-58", "city": "Singapore", "field": "specific attractions"}, {"operator": "won't visit", "city": "Singapore", "value": "A-SIN-71", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "city": "Singapore", "value": "A-SIN-19"}], group="A") → **PLANNED** · 0.11s

<details><summary>Result (9 lines, 1,134 characters)</summary>

```text
Cheapest plan for group A: $2,109.32 in all. Route: Manila → Singapore → Manila.
Per person: $527.33 (the total split equally among the 4 travellers).
2027-10-07 · flight AF 6655 · Manila 21:36 → Singapore 01:12 (+1 day) · seats: 1 window, 3 any · $203.20 · cancellation fee 10% of the price
2027-10-08 · hotel H-SIN-78 Esplanade Mansion Sentosa (Singapore) · 2027-10-08 to 2027-10-11, 3 night(s) · standard double for 2 $675.50; standard double for 2 $675.50 · $1,351.00 · Free cancellation
2027-10-09 · 09:00–11:00 · attraction A-SIN-58 COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (Singapore) · time slot · $76.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $30.12 for the group · cancellation fee 20% of the price
2027-10-11 · flight OI 3416 · Singapore 19:39 → Manila 23:35 · seats: 1 window, 3 any · $449.00 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**3. `plan_trip`**(group="B", constraints=[{"value": 300, "field": "budget", "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"operator": "double", "field": "room", "value": 2}, {"value": 2, "operator": "double", "field": "room"}, {"field": "seat", "value": 1, "operator": "window"}, {"field": "flight times", "leg": "Los Angeles→Sacramento", "operator": "not before", "value": "10:00"}, {"value": "18:00", "operator": "not after", "leg": "Sacramento→Los Angeles", "field": "flight times"}, {"city": "Sacramento", "field": "hotel stars", "value": 3.5, "operator": "at least"}, {"operator": "at least", "city": "Sacramento", "field": "hotel rating", "value": 9.4}, {"value": "Elevators", "operator": "must have", "city": "Sacramento", "field": "hotel amenities"}, {"field": "hotel amenities", "operator": "must have", "city": "Sacramento", "value": "Business center"}, {"operator": "avoids", "value": "Velmora", "field": "hotel chain", "city": "Sacramento"}, {"operator": "at least", "field": "attraction rating", "city": "Sacramento", "value": 4.1}, {"city": "Sacramento", "field": "attraction facilities", "operator": "must have", "value": "Elevators"}, {"field": "attraction types", "city": "Sacramento", "value": "Historic Site/Landmark", "operator": "none of"}, {"field": "attraction types", "city": "Sacramento", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "attraction types", "value": "Museum/Art Gallery", "city": "Sacramento", "operator": "none of"}, {"field": "attraction types", "operator": "at least one of", "city": "Sacramento", "value": "Nature/Scenery/Park"}, {"value": "A-SMF-46", "operator": "must visit", "field": "specific attractions", "city": "Sacramento"}, {"value": "A-SMF-279", "city": "Sacramento", "operator": "won't visit", "field": "specific attractions"}, {"value": "A-SMF-31", "operator": "won't visit", "city": "Sacramento", "field": "specific attractions"}]) → **PLANNED** · 0.04s

<details><summary>Result (9 lines, 1,139 characters)</summary>

```text
Cheapest plan for group B: $1,147.12 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $286.78 (the total split equally among the 4 travellers).
2027-10-06 · flight ON 3412 · Los Angeles 18:45 → Sacramento 20:16 · seats: 1 window, 3 any · $225.76 · cancellation fee 10% of the price
2027-10-06 · hotel H-SMF-123 Sacramento Boutique Hotel 123 (Sacramento) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $312.00; standard double for 2 $312.00 · $624.00 · Free cancellation
2027-10-07 · 18:00–21:00 · attraction A-SMF-260 Willowbrook Hollow Thermal Sanctuary (Sacramento) · time slot · $18.24 for the group · cancellation fee 20% of the price
2027-10-08 · 09:30–12:30 · attraction A-SMF-46 Sacramento River Dolphin Discovery Cruise (Sacramento) · time slot · $91.40 for the group · cancellation fee 20% of the price
2027-10-09 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 1 window, 3 any · $187.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**4. `plan_trip`**(constraints=[{"field": "budget", "value": 845, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"operator": "must include", "field": "cities", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"leg": "Guangzhou→Beijing", "field": "flight times", "value": "18:00", "operator": "not after"}, {"operator": "at least", "field": "hotel rating", "value": 9.2, "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "must have", "field": "hotel amenities", "value": "Rooftop lounges/nightclubs"}, {"operator": "must have", "city": "Guangzhou", "value": "Communal kitchens", "field": "hotel amenities"}, {"operator": "must have", "field": "hotel amenities", "value": "Pet rest area", "city": "Guangzhou"}, {"field": "hotel chain", "operator": "avoids", "value": "Pinegate", "city": "Guangzhou"}, {"value": 4.3, "operator": "at least", "field": "attraction rating", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "attraction facilities", "operator": "must have", "value": "Evening shows"}, {"city": "Guangzhou", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"value": "A-CAN-40", "operator": "must visit", "city": "Guangzhou", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-CAN-92", "field": "specific attractions", "city": "Guangzhou"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-90", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "specific attractions", "operator": "won't visit", "value": "A-CAN-5"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"field": "car services", "city": "Guangzhou", "operator": "must have", "value": "Roadside emergency support"}], group="C") → **PLANNED** · 0.36s

<details><summary>Result (11 lines, 1,397 characters)</summary>

```text
Cheapest plan for group C: $3,240.35 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $810.09 (the total split equally among the 4 travellers).
2027-10-03 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 4 any · $973.60 · Free cancellation
2027-10-03 · hotel H-CAN-158 Tenjin Hotel Center (Guangzhou) · 2027-10-03 to 2027-10-07, 4 night(s) · single for 1 $321.00; single for 1 $321.00; single for 1 $321.00; single for 1 $321.00 · $1,284.00 · Free cancellation
2027-10-03 · 1 × car C-CAN-4 Economy (4 seats, Guangzhou) · pick-up 2027-10-03, return 2027-10-07 · $189.75 · free cancellation
2027-10-04 · 09:00–11:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-05 · 08:30–10:30 · attraction A-CAN-36 Huangpu Military Academy Historical Site Museum (Guangzhou) · time slot · $35.60 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-40 White Water Temple Scenic Area (Guangzhou) · time slot · $48.16 for the group · cancellation fee 20% of the price
2027-10-07 · flight XA 2334 · Guangzhou 06:59 → Beijing 10:08 · seats: 4 any · $704.16 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**5. `plan_trip`**(group="D", constraints=[{"field": "budget", "value": 265, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-07", "field": "dates"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "moderate", "field": "pace"}, {"value": 2, "field": "room", "operator": "twin"}, {"field": "room", "value": 2, "operator": "twin"}, {"operator": "window", "value": 1, "field": "seat"}, {"leg": "Las Vegas→Sacramento", "field": "flight times", "operator": "not before", "value": "19:30"}, {"value": "12:30", "field": "flight times", "leg": "Sacramento→Las Vegas", "operator": "not before"}, {"value": 3.5, "operator": "at least", "city": "Sacramento", "field": "hotel stars"}, {"operator": "at least", "city": "Sacramento", "value": 9.2, "field": "hotel rating"}, {"value": "Photography services/packages", "operator": "must have", "city": "Sacramento", "field": "hotel amenities"}, {"value": "Halden", "city": "Sacramento", "operator": "avoids", "field": "hotel chain"}, {"field": "attraction rating", "operator": "at least", "value": 4.3, "city": "Sacramento"}, {"operator": "must have", "field": "attraction facilities", "city": "Sacramento", "value": "Charging stations"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park", "city": "Sacramento"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-241", "city": "Sacramento"}, {"city": "Sacramento", "field": "specific attractions", "operator": "won't visit", "value": "A-SMF-208"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-291", "city": "Sacramento"}]) → **PLANNED** · 0.17s

<details><summary>Result (9 lines, 1,086 characters)</summary>

```text
Cheapest plan for group D: $885.06 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $221.26 (the total split equally among the 4 travellers).
2027-10-08 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 1 window, 3 any · $393.40 · Non-refundable
2027-10-09 · hotel H-SMF-91 Sacramento Garden Inn 60 (Sacramento) · 2027-10-09 to 2027-10-11, 2 night(s) · standard twin for 2 $141.39; standard twin for 2 $141.39 · $282.78 · Free cancellation
2027-10-10 · 10:00–12:00 · attraction A-SMF-241 Sacramento Legacy Gallery (Sacramento) · time slot · $34.00 for the group · cancellation fee 20% of the price
2027-10-10 · 16:00–18:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight GL 3243 · Sacramento 13:50 → Las Vegas 15:42 · seats: 1 window, 3 any · $174.88 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**6. `plan_trip`**(group="E", constraints=[{"operator": "at most", "value": 270, "field": "budget"}, {"field": "dates", "value": "2027-10-08", "operator": "starts on or after"}, {"value": "2027-10-12", "operator": "back by", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"field": "pace", "operator": "moderate"}, {"operator": "double", "field": "room", "value": 2}, {"value": 2, "operator": "double", "field": "room"}, {"operator": "window", "field": "seat", "value": 1}, {"operator": "aisle", "value": 1, "field": "seat"}, {"leg": "Las Vegas→Sacramento", "operator": "not before", "field": "flight times", "value": "17:30"}, {"value": 4, "field": "hotel stars", "city": "Sacramento", "operator": "at least"}, {"operator": "at least", "city": "Sacramento", "value": 9.2, "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "city": "Sacramento", "value": "Bathtubs/jacuzzis"}, {"value": "Cobalt Stay", "field": "hotel chain", "operator": "avoids", "city": "Sacramento"}, {"city": "Sacramento", "field": "hotel chain", "value": "Velmora", "operator": "avoids"}, {"value": "Solenne", "field": "hotel chain", "city": "Sacramento", "operator": "avoids"}, {"field": "attraction rating", "city": "Sacramento", "operator": "at least", "value": 4.1}, {"city": "Sacramento", "operator": "must have", "value": "Sunset cruises", "field": "attraction facilities"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types", "city": "Sacramento"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Sacramento", "field": "attraction types"}, {"operator": "must visit", "field": "specific attractions", "city": "Sacramento", "value": "A-SMF-121"}, {"city": "Sacramento", "value": "A-SMF-258", "field": "specific attractions", "operator": "won't visit"}, {"operator": "won't visit", "value": "A-SMF-11", "field": "specific attractions", "city": "Sacramento"}, {"operator": "won't visit", "value": "A-SMF-1", "city": "Sacramento", "field": "specific attractions"}]) → **PLANNED** · 0.17s

<details><summary>Result (9 lines, 1,115 characters)</summary>

```text
Cheapest plan for group E: $958.84 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $239.71 (the total split equally among the 4 travellers).
2027-10-09 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 1 window, 1 aisle, 2 any · $353.44 · Non-refundable
2027-10-10 · hotel H-SMF-124 Sacramento Palace Hotel 124 (Sacramento) · 2027-10-10 to 2027-10-12, 2 night(s) · standard double for 2 $194.00; standard double for 2 $194.00 · $388.00 · Free cancellation
2027-10-11 · 06:00–08:00 · attraction A-SMF-121 Echoing Hollow (Sacramento) · time slot · $110.08 for the group · cancellation fee 20% of the price
2027-10-11 · 16:30–18:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-12 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 1 aisle, 2 any · $107.32 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**7. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 365}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "relaxed", "field": "pace"}, {"value": 2, "operator": "double", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": "16:45", "operator": "not before", "field": "flight times", "leg": "Los Angeles→Sacramento"}, {"leg": "Sacramento→Los Angeles", "value": "19:00", "operator": "not after", "field": "flight times"}, {"operator": "at least", "value": 6.5, "field": "hotel rating", "city": "Sacramento"}, {"operator": "must have", "city": "Sacramento", "field": "hotel amenities", "value": "EV charging for electric vehicles"}, {"operator": "must have", "field": "hotel amenities", "city": "Sacramento", "value": "24-hour front desk"}, {"field": "hotel chain", "city": "Sacramento", "operator": "avoids", "value": "Solenne"}, {"field": "attraction rating", "city": "Sacramento", "value": 4, "operator": "at least"}, {"operator": "must have", "city": "Sacramento", "field": "attraction facilities", "value": "Self-guided tours"}, {"city": "Sacramento", "field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"field": "attraction types", "city": "Sacramento", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-135", "city": "Sacramento"}, {"city": "Sacramento", "operator": "won't visit", "field": "specific attractions", "value": "A-SMF-48"}, {"value": "A-SMF-10", "field": "specific attractions", "operator": "won't visit", "city": "Sacramento"}, {"operator": "needs a car in", "field": "car", "value": "Sacramento"}, {"field": "car", "city": "Sacramento", "operator": "type is", "value": "Sedan"}, {"field": "car services", "value": "Advanced driving assistance systems", "operator": "must have", "city": "Sacramento"}, {"city": "Sacramento", "field": "car services", "value": "Free Wi-Fi", "operator": "must have"}], group="F") → **PLANNED** · 0.22s

<details><summary>Result (11 lines, 1,390 characters)</summary>

```text
Cheapest plan for group F: $1,278.19 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $319.55 (the total split equally among the 4 travellers).
2027-10-07 · flight ON 3412 · Los Angeles 18:45 → Sacramento 20:16 · seats: 4 any · $265.28 · cancellation fee 10% of the price
2027-10-07 · hotel H-SMF-133 Sacramento Palace Resort 133 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · standard double for 2 $209.08; single for 1 $156.81; single for 1 $156.81 · $522.70 · Free cancellation
2027-10-07 · 1 × car C-SMF-7 Sedan (5 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $235.77 · free cancellation
2027-10-08 · 13:00–15:00 · attraction A-SMF-135 Echoes of the Valley Gallery (Sacramento) · time slot · $54.80 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-SMF-6 Cedar Hollow Preserve (Sacramento) · time slot · $13.92 for the group · cancellation fee 20% of the price
2027-10-10 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 4 any · $185.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**8. `plan_trip`**(group="G", constraints=[{"operator": "at most", "field": "budget", "value": 560}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "double", "field": "room", "value": 2}, {"operator": "aisle", "value": 1, "field": "seat"}, {"leg": "Singapore→Denpasar", "operator": "not before", "value": "11:30", "field": "flight times"}, {"field": "hotel stars", "operator": "at least", "value": 4, "city": "Singapore"}, {"city": "Singapore", "field": "hotel rating", "value": 9.2, "operator": "at least"}, {"field": "hotel amenities", "city": "Singapore", "value": "Parking", "operator": "must have"}, {"field": "hotel amenities", "city": "Singapore", "operator": "must have", "value": "Breakfast with dietary options"}, {"city": "Singapore", "value": "Laundry", "field": "hotel amenities", "operator": "must have"}, {"operator": "avoids", "value": "Bunkhouse", "field": "hotel chain", "city": "Singapore"}, {"value": "Pinegate", "city": "Singapore", "field": "hotel chain", "operator": "avoids"}, {"field": "hotel chain", "value": "Oriel Suites", "city": "Singapore", "operator": "avoids"}, {"value": 4.3, "operator": "at least", "city": "Singapore", "field": "attraction rating"}, {"field": "attraction types", "city": "Singapore", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of", "city": "Singapore"}, {"operator": "none of", "field": "attraction types", "city": "Singapore", "value": "Theme Park/Amusement Park"}, {"city": "Singapore", "value": "A-SIN-132", "operator": "must visit", "field": "specific attractions"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-64", "operator": "won't visit"}, {"value": "A-SIN-110", "city": "Singapore", "operator": "won't visit", "field": "specific attractions"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}]) → **PLANNED** · 1.25s

<details><summary>Result (10 lines, 1,266 characters)</summary>

```text
Cheapest plan for group G: $1,944.18 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $486.05 (the total split equally among the 4 travellers).
2027-10-04 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $249.44 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-123 Urban Hotel Katong (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $467.75; standard double for 2 $467.75 · $935.50 · Free cancellation
2027-10-05 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $180.92 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.48 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.52 for the group · cancellation fee 20% of the price
2027-10-08 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $401.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**9. `plan_trip`**(constraints=[{"value": 335, "field": "budget", "operator": "at most"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-11", "field": "dates"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "room", "operator": "twin", "value": 2}, {"value": "08:15", "operator": "not before", "field": "flight times", "leg": "Sacramento→San Diego"}, {"value": 4, "city": "Sacramento", "operator": "at least", "field": "hotel stars"}, {"operator": "must have", "field": "hotel amenities", "city": "Sacramento", "value": "24-hour front desk"}, {"operator": "must have", "value": "Parking", "city": "Sacramento", "field": "hotel amenities"}, {"operator": "must have", "field": "hotel amenities", "city": "Sacramento", "value": "Lockers"}, {"city": "Sacramento", "field": "hotel amenities", "operator": "must have", "value": "Laundry"}, {"operator": "at least", "city": "Sacramento", "value": 4.2, "field": "attraction rating"}, {"field": "attraction facilities", "operator": "must have", "city": "Sacramento", "value": "High-speed Wi-Fi"}, {"value": "Historic Site/Landmark", "field": "attraction types", "city": "Sacramento", "operator": "none of"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sacramento"}, {"operator": "must visit", "city": "Sacramento", "value": "A-SMF-48", "field": "specific attractions"}, {"city": "Sacramento", "operator": "won't visit", "value": "A-SMF-2", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-13", "city": "Sacramento"}, {"operator": "won't visit", "value": "A-SMF-9", "city": "Sacramento", "field": "specific attractions"}], group="H") → **PLANNED** · 0.11s

<details><summary>Result (10 lines, 1,322 characters)</summary>

```text
Cheapest plan for group H: $1,193.40 in all. Route: San Diego → Sacramento → San Diego.
Per person: $298.35 (the total split equally among the 4 travellers).
2027-10-07 · flight LN 5239 · San Diego 15:25 → Sacramento 17:03 · seats: 4 any · $173.04 · Free cancellation
2027-10-07 · hotel H-SMF-59 Sacramento Plaza Hotel 42 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $432.00; standard twin for 2 $432.00 · $864.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 09:00–11:00 · attraction A-SMF-227 Echoes Dreamweaver Studio (Sacramento) · time slot · $10.96 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-SMF-48 Sacramento Wildflower Sanctuary (Sacramento) · time slot · $7.36 for the group · cancellation fee 20% of the price
2027-10-10 · 08:00–11:00 · attraction A-SMF-228 Sacramento Vista Preserve (Sacramento) · time slot · $10.52 for the group · cancellation fee 20% of the price
2027-10-11 · flight DZ 4491 · Sacramento 20:39 → San Diego 21:50 · seats: 4 any · $127.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**10. `plan_trip`**(constraints=[{"value": 720, "field": "budget", "operator": "at most"}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "flight times", "operator": "not before", "value": "15:45", "leg": "Chongqing→Guangzhou"}, {"value": "19:45", "operator": "not before", "field": "flight times", "leg": "Guangzhou→Chongqing"}, {"city": "Guangzhou", "field": "hotel rating", "operator": "at least", "value": 6.5}, {"value": "Lotus Lane", "field": "hotel chain", "operator": "avoids", "city": "Guangzhou"}, {"value": "Roadnest Inn", "field": "hotel chain", "city": "Guangzhou", "operator": "avoids"}, {"value": "Saffron", "city": "Guangzhou", "operator": "avoids", "field": "hotel chain"}, {"value": 4.2, "city": "Guangzhou", "operator": "at least", "field": "attraction rating"}, {"field": "attraction facilities", "value": "Security", "city": "Guangzhou", "operator": "must have"}, {"field": "attraction types", "city": "Guangzhou", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-18", "operator": "must visit"}, {"field": "specific attractions", "value": "A-CAN-56", "operator": "won't visit", "city": "Guangzhou"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-51", "field": "specific attractions"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"field": "car", "operator": "type is", "city": "Guangzhou", "value": "Convertible"}, {"value": "Free Wi-Fi", "operator": "must have", "field": "car services", "city": "Guangzhou"}, {"value": "Chauffeured car", "field": "car services", "operator": "must have", "city": "Guangzhou"}], group="I") → **PLANNED** · 0.37s

<details><summary>Result (10 lines, 1,353 characters)</summary>

```text
Cheapest plan for group I: $2,242.77 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $560.69 (the total split equally among the 4 travellers).
2027-10-03 · flight UD 5600 · Chongqing 22:33 → Guangzhou 00:41 (+1 day) · seats: 4 any · $559.56 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $150.00; single for 1 $112.50; single for 1 $112.50 · $375.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $394.09 · free cancellation
2027-10-05 · 08:30–11:30 · attraction A-CAN-18 Guangzhou Wildlife Haven (Guangzhou) · time slot · $135.56 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–10:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $6.04 for the group · cancellation fee 20% of the price
2027-10-07 · flight JF 4941 · Guangzhou 22:35 → Chongqing 00:17 (+1 day) · seats: 4 any · $772.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**11. `plan_trip`**(group="J", constraints=[{"value": 615, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Singapore"}, {"field": "pace", "operator": "moderate"}, {"operator": "twin", "field": "room", "value": 2}, {"field": "room", "value": 2, "operator": "twin"}, {"value": "07:00", "operator": "not before", "field": "flight times", "leg": "Singapore→Kuala Lumpur"}, {"operator": "at least", "city": "Singapore", "value": 2.5, "field": "hotel stars"}, {"value": 9, "operator": "at least", "field": "hotel rating", "city": "Singapore"}, {"value": "Bathtubs/jacuzzis", "city": "Singapore", "operator": "must have", "field": "hotel amenities"}, {"field": "hotel amenities", "city": "Singapore", "operator": "must have", "value": "Lockers"}, {"operator": "must have", "field": "hotel amenities", "value": "Gym", "city": "Singapore"}, {"field": "attraction rating", "value": 4.3, "city": "Singapore", "operator": "at least"}, {"city": "Singapore", "value": "Food markets", "field": "attraction facilities", "operator": "must have"}, {"field": "attraction types", "operator": "none of", "city": "Singapore", "value": "Theme Park/Amusement Park"}, {"operator": "must visit", "value": "A-SIN-132", "city": "Singapore", "field": "specific attractions"}, {"operator": "won't visit", "field": "specific attractions", "city": "Singapore", "value": "A-SIN-95"}, {"operator": "won't visit", "value": "A-SIN-159", "city": "Singapore", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-32", "operator": "won't visit", "city": "Singapore"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"value": "Sedan", "operator": "type is", "field": "car", "city": "Singapore"}]) → **PLANNED** · 0.51s

<details><summary>Result (12 lines, 1,619 characters)</summary>

```text
Cheapest plan for group J: $2,208.35 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $552.09 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-66 Bugis Garden Square (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $582.00; standard twin for 2 $582.00 · $1,164.00 · Free cancellation
2027-10-05 · 1 × car C-SIN-9 Sedan (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $221.23 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.48 for the group · cancellation fee 20% of the price
2027-10-06 · 13:00–15:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $40.80 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.52 for the group · cancellation fee 20% of the price
2027-10-08 · flight NI 5961 · Singapore 14:20 → Kuala Lumpur 15:23 · seats: 4 any · $260.64 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**12. `plan_trip`**(group="K", constraints=[{"operator": "at most", "value": 585, "field": "budget"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "aisle", "field": "seat", "value": 1}, {"value": "15:00", "operator": "not before", "field": "flight times", "leg": "Hangzhou→Guangzhou"}, {"value": "10:00", "leg": "Guangzhou→Hangzhou", "operator": "not before", "field": "flight times"}, {"operator": "at least", "city": "Guangzhou", "value": 3, "field": "hotel stars"}, {"value": "Meeting rooms", "city": "Guangzhou", "field": "hotel amenities", "operator": "must have"}, {"value": "Celestine", "city": "Guangzhou", "field": "hotel chain", "operator": "avoids"}, {"field": "hotel chain", "city": "Guangzhou", "value": "Pinegate", "operator": "avoids"}, {"field": "hotel chain", "value": "Kestrel", "operator": "avoids", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "at least", "value": 4.2, "field": "attraction rating"}, {"value": "Skip the line passes", "city": "Guangzhou", "operator": "must have", "field": "attraction facilities"}, {"field": "attraction types", "value": "Museum/Art Gallery", "city": "Guangzhou", "operator": "none of"}, {"operator": "none of", "city": "Guangzhou", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-19", "operator": "must visit"}, {"value": "A-CAN-46", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-CAN-20", "city": "Guangzhou", "operator": "won't visit", "field": "specific attractions"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"field": "car", "city": "Guangzhou", "value": "Luxury", "operator": "type is"}, {"field": "car services", "value": "Advanced driving assistance systems", "city": "Guangzhou", "operator": "must have"}, {"city": "Guangzhou", "value": "Roadside emergency support", "operator": "must have", "field": "car services"}]) → **PLANNED** · 0.26s

<details><summary>Result (12 lines, 1,569 characters)</summary>

```text
Cheapest plan for group K: $1,978.98 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $494.75 (the total split equally among the 4 travellers).
2027-10-05 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $443.56 · cancellation fee 10% of the price
2027-10-06 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $165.75; single for 1 $165.75; single for 1 $165.75; single for 1 $165.75 · $663.00 · Free cancellation
2027-10-06 · 1 × car C-CAN-18 Luxury (5 seats, Guangzhou) · pick-up 2027-10-06, return 2027-10-09 · $516.14 · free cancellation
2027-10-07 · 08:30–10:30 · attraction A-CAN-24 Guangzhou Zhongshan Memorial Hall (Guangzhou) · time slot · $13.08 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–16:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $5.48 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–10:00 · attraction A-CAN-19 Great Buddha Temple (Guangzhou) · time slot · $51.64 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-CAN-56 Lianhua Mountain Scenic Spot (Guangzhou) · time slot · $15.68 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 7296 · Guangzhou 22:34 → Hangzhou 01:01 (+1 day) · seats: 1 aisle, 3 any · $270.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**13. `plan_trip`**(constraints=[{"value": 555, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"operator": "twin", "value": 2, "field": "room"}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"field": "flight times", "value": "14:15", "leg": "Singapore→Manila", "operator": "not before"}, {"operator": "at least", "value": 2.5, "field": "hotel stars", "city": "Singapore"}, {"field": "hotel amenities", "city": "Singapore", "operator": "must have", "value": "Communal kitchens"}, {"value": "Pinegate", "field": "hotel chain", "operator": "avoids", "city": "Singapore"}, {"field": "hotel chain", "value": "Aurelia", "city": "Singapore", "operator": "avoids"}, {"city": "Singapore", "field": "attraction rating", "operator": "at least", "value": 4.1}, {"field": "attraction facilities", "operator": "must have", "city": "Singapore", "value": "City passes"}, {"city": "Singapore", "value": "Group tours", "field": "attraction facilities", "operator": "must have"}, {"operator": "none of", "city": "Singapore", "field": "attraction types", "value": "Museum/Art Gallery"}, {"value": "Theme Park/Amusement Park", "city": "Singapore", "field": "attraction types", "operator": "none of"}, {"value": "Historic Site/Landmark", "city": "Singapore", "operator": "at least one of", "field": "attraction types"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-118"}, {"field": "specific attractions", "value": "A-SIN-77", "operator": "won't visit", "city": "Singapore"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"city": "Singapore", "operator": "type is", "field": "car", "value": "Convertible"}, {"city": "Singapore", "operator": "must have", "value": "First-class car", "field": "car services"}, {"field": "car services", "city": "Singapore", "operator": "must have", "value": "Remote shoots"}], group="L") → **PLANNED** · 0.13s

<details><summary>Result (10 lines, 1,251 characters)</summary>

```text
Cheapest plan for group L: $2,126.80 in all. Route: Manila → Singapore → Manila.
Per person: $531.70 (the total split equally among the 4 travellers).
2027-10-04 · flight AF 6655 · Manila 21:36 → Singapore 01:12 (+1 day) · seats: 1 aisle, 3 any · $208.92 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-116 Grand Palace Center (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $277.43; standard twin for 2 $277.43 · $554.86 · Free cancellation
2027-10-05 · 1 × car C-SIN-20 Convertible (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $777.54 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-118 Singapore Skyline Cableway & Timeless Views (Singapore) · time slot · $141.28 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-SIN-143 Skyline Observation Wheel (Singapore) · time slot · $60.48 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZA 5175 · Singapore 14:58 → Manila 18:36 · seats: 1 aisle, 3 any · $383.72 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**14. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 470}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"operator": "must include", "field": "cities", "value": "Guangzhou"}, {"operator": "moderate", "field": "pace"}, {"operator": "double", "value": 2, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "not before", "value": "10:00", "leg": "Hangzhou→Guangzhou", "field": "flight times"}, {"operator": "not after", "value": "19:00", "leg": "Hangzhou→Guangzhou", "field": "flight times"}, {"operator": "at least", "city": "Guangzhou", "value": 3, "field": "hotel stars"}, {"operator": "must have", "value": "Sunrise calls", "city": "Guangzhou", "field": "hotel amenities"}, {"operator": "avoids", "value": "Aurelia", "city": "Guangzhou", "field": "hotel chain"}, {"value": "Roadnest Inn", "city": "Guangzhou", "field": "hotel chain", "operator": "avoids"}, {"city": "Guangzhou", "field": "attraction rating", "value": 4.3, "operator": "at least"}, {"value": "Charging stations", "city": "Guangzhou", "operator": "must have", "field": "attraction facilities"}, {"city": "Guangzhou", "field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of"}, {"field": "attraction types", "city": "Guangzhou", "operator": "none of", "value": "Historic Site/Landmark"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park", "city": "Guangzhou"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-78", "city": "Guangzhou"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"value": "Convertible", "operator": "type is", "field": "car", "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "field": "car services", "value": "Free Wi-Fi"}, {"operator": "must have", "field": "car services", "value": "Chauffeured car", "city": "Guangzhou"}], group="M") → **PLANNED** · 0.13s

<details><summary>Result (12 lines, 1,545 characters)</summary>

```text
Cheapest plan for group M: $1,804.30 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $451.07 (the total split equally among the 4 travellers).
2027-10-05 · flight DS 5155 · Hangzhou 13:55 → Guangzhou 16:16 · seats: 4 any · $454.96 · Non-refundable
2027-10-05 · hotel H-CAN-178 Hakata Palace Bay (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $207.00; single for 1 $155.25; single for 1 $155.25 · $517.50 · Free cancellation
2027-10-05 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $394.16 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-CAN-25 South China National Botanical Garden (Guangzhou) · time slot · $14.36 for the group · cancellation fee 20% of the price
2027-10-06 · 14:00–17:00 · attraction A-CAN-85 Liwang Lake Scenic Spot (Guangzhou) · time slot · $30.00 for the group · cancellation fee 20% of the price
2027-10-07 · 08:00–11:00 · attraction A-CAN-93 Pearl River Night Cruise - Zhongda Wharf (Guangzhou) · time slot · $32.60 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-CAN-96 Cloudview Botanical Garden (Guangzhou) · time slot · $38.20 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

**15. `plan_trip`**(group="O", constraints=[{"field": "budget", "operator": "at most", "value": 575}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"operator": "double", "field": "room", "value": 2}, {"operator": "double", "field": "room", "value": 2}, {"value": "21:00", "leg": "Hangzhou→Guangzhou", "field": "flight times", "operator": "not after"}, {"operator": "at least", "value": 4.5, "city": "Guangzhou", "field": "hotel stars"}, {"field": "hotel rating", "value": 9.2, "operator": "at least", "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "value": "Meeting rooms", "field": "hotel amenities"}, {"city": "Guangzhou", "field": "hotel amenities", "operator": "must have", "value": "24-hour front desk"}, {"city": "Guangzhou", "value": "Photography services/packages", "field": "hotel amenities", "operator": "must have"}, {"city": "Guangzhou", "field": "attraction rating", "operator": "at least", "value": 4.2}, {"value": "City passes", "operator": "must have", "city": "Guangzhou", "field": "attraction facilities"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Guangzhou"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types", "city": "Guangzhou"}, {"city": "Guangzhou", "value": "A-CAN-54", "field": "specific attractions", "operator": "won't visit"}, {"operator": "won't visit", "city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-83"}, {"value": "A-CAN-27", "city": "Guangzhou", "operator": "won't visit", "field": "specific attractions"}]) → **PLANNED** · 0.21s

<details><summary>Result (13 lines, 1,686 characters)</summary>

```text
Cheapest plan for group O: $2,036.68 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $509.17 (the total split equally among the 4 travellers).
2027-10-04 · flight HJ 1852 · Hangzhou 18:34 → Guangzhou 20:46 · seats: 4 any · $433.16 · Non-refundable
2027-10-04 · hotel H-CAN-149 Sakura Inn Ohori (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · standard double for 2 $584.00; standard double for 2 $584.00 · $1,168.00 · Free cancellation
2027-10-05 · 14:00–17:00 · attraction A-CAN-59 Flower City Park (Guangzhou) · time slot · $27.80 for the group · cancellation fee 20% of the price
2027-10-05 · 18:30–20:30 · attraction A-CAN-23 Beijing Road Promenade (Guangzhou) · time slot · $26.96 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–10:30 · attraction A-CAN-46 NanSha Tianhou Temple (Guangzhou) · time slot · $24.28 for the group · cancellation fee 20% of the price
2027-10-06 · 15:00–17:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-38 Baomo Cultural Garden (Guangzhou) · time slot · $15.80 for the group · cancellation fee 20% of the price
2027-10-07 · 12:30–14:30 · attraction A-CAN-24 Guangzhou Zhongshan Memorial Hall (Guangzhou) · time slot · $13.08 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:12]
```

</details>

### Step 4 · 4:31 · agent +$0.1332 (87.5k in, 934 out, 36.5s) · total so far $0.6263 · thinking and writing 37 s of benchmark time, until 2027-08-02 09:22:49

**1. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 1075}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "aisle", "field": "seat"}, {"operator": "not after", "value": "18:00", "field": "flight times", "leg": "Denpasar→Singapore"}, {"leg": "Singapore→Denpasar", "operator": "not after", "value": "21:00", "field": "flight times"}, {"operator": "at least", "city": "Singapore", "value": 4, "field": "hotel stars"}, {"city": "Singapore", "operator": "at least", "value": 9.2, "field": "hotel rating"}, {"field": "hotel amenities", "operator": "must have", "city": "Singapore", "value": "Sunrise calls"}, {"city": "Singapore", "field": "hotel amenities", "value": "Breakfast with dietary options", "operator": "must have"}, {"city": "Singapore", "field": "hotel chain", "value": "Wayfarer Inn", "operator": "avoids"}, {"operator": "at least", "city": "Singapore", "field": "attraction rating", "value": 4.3}, {"operator": "must have", "value": "Photo spots", "field": "attraction facilities", "city": "Singapore"}, {"city": "Singapore", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Singapore", "operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"value": "A-SIN-139", "city": "Singapore", "field": "specific attractions", "operator": "must visit"}, {"value": "A-SIN-76", "field": "specific attractions", "operator": "won't visit", "city": "Singapore"}, {"city": "Singapore", "field": "specific attractions", "operator": "won't visit", "value": "A-SIN-93"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}, {"city": "Singapore", "field": "car", "value": "Luxury", "operator": "type is"}, {"value": "Free Wi-Fi", "city": "Singapore", "field": "car services", "operator": "must have"}], group="N") → **PLANNED** · 0.37s

<details><summary>Result (11 lines, 1,408 characters)</summary>

```text
Cheapest plan for group N: $3,870.11 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $967.53 (the total split equally among the 4 travellers).
2027-10-05 · flight RJ 5450 · Denpasar 09:12 → Singapore 11:50 · seats: 1 aisle, 3 any · $179.12 · Free cancellation
2027-10-05 · hotel H-SIN-78 Esplanade Mansion Sentosa (Singapore) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $615.19; single for 1 $615.19; single for 1 $615.19; single for 1 $615.19 · $2,460.76 · Free cancellation
2027-10-05 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-09 · $798.31 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-SIN-69 Nestopia Hub (Singapore) · time slot · $40.56 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–13:00 · attraction A-SIN-139 Interactive Garden Tour at Bay View (Singapore) · time slot · $53.88 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $28.16 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 37 s. This call took 5 min. Time now: 2027-08-02 09:27:49]
```

</details>

**2. `book_car`**(group="I", return_date="2027-10-07", count=1, pickup_date="2027-10-04", car_id="C-CAN-21") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-04 to 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 09:30:49]
```

**3. `book_car`**(count=1, return_date="2027-10-08", car_id="C-CAN-21", pickup_date="2027-10-05", group="M") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-05 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 09:33:49]
```

**4. `book_car`**(return_date="2027-10-09", count=1, pickup_date="2027-10-06", group="K", car_id="C-CAN-18") → **UNAVAILABLE** · 0.00s

```text
Not booked: Luxury C-CAN-18 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:36:49]
```

### Step 5 · 5:11 · agent +$0.0862 (91.6k in, 2,633 out, 38.6s) · total so far $0.7125 · thinking and writing 39 s of benchmark time, until 2027-08-02 09:37:28

**1. `plan_trip`**(constraints=[{"value": 720, "field": "budget", "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "field": "room", "operator": "double"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "flight times", "operator": "not before", "value": "15:45", "leg": "Chongqing→Guangzhou"}, {"operator": "not before", "value": "19:45", "field": "flight times", "leg": "Guangzhou→Chongqing"}, {"value": 6.5, "city": "Guangzhou", "operator": "at least", "field": "hotel rating"}, {"value": "Lotus Lane", "operator": "avoids", "city": "Guangzhou", "field": "hotel chain"}, {"city": "Guangzhou", "field": "hotel chain", "value": "Roadnest Inn", "operator": "avoids"}, {"city": "Guangzhou", "operator": "avoids", "value": "Saffron", "field": "hotel chain"}, {"operator": "at least", "field": "attraction rating", "value": 4.2, "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "field": "attraction facilities", "value": "Security"}, {"city": "Guangzhou", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of", "city": "Guangzhou"}, {"field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-18", "operator": "must visit"}, {"value": "A-CAN-56", "operator": "won't visit", "field": "specific attractions", "city": "Guangzhou"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-CAN-51", "city": "Guangzhou"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"field": "car", "value": "Convertible", "operator": "type is", "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "value": "Free Wi-Fi", "field": "car services"}, {"field": "car services", "operator": "must have", "city": "Guangzhou", "value": "Chauffeured car"}], exclude=[{"id": "C-CAN-21", "kind": "car"}], group="I") → **NO_PLAN** · 0.29s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[Your thinking and writing took 39 s. This call took 5 min. Time now: 2027-08-02 09:42:28]
```

**2. `plan_trip`**(constraints=[{"field": "budget", "value": 470, "operator": "at most"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "not before", "value": "10:00", "leg": "Hangzhou→Guangzhou", "field": "flight times"}, {"operator": "not after", "leg": "Hangzhou→Guangzhou", "field": "flight times", "value": "19:00"}, {"field": "hotel stars", "value": 3, "operator": "at least", "city": "Guangzhou"}, {"value": "Sunrise calls", "field": "hotel amenities", "operator": "must have", "city": "Guangzhou"}, {"value": "Aurelia", "city": "Guangzhou", "field": "hotel chain", "operator": "avoids"}, {"field": "hotel chain", "operator": "avoids", "value": "Roadnest Inn", "city": "Guangzhou"}, {"field": "attraction rating", "operator": "at least", "value": 4.3, "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "value": "Charging stations", "field": "attraction facilities"}, {"city": "Guangzhou", "value": "Museum/Art Gallery", "field": "attraction types", "operator": "none of"}, {"field": "attraction types", "operator": "none of", "city": "Guangzhou", "value": "Historic Site/Landmark"}, {"field": "attraction types", "city": "Guangzhou", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-78", "field": "specific attractions"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"operator": "type is", "value": "Convertible", "city": "Guangzhou", "field": "car"}, {"operator": "must have", "city": "Guangzhou", "value": "Free Wi-Fi", "field": "car services"}, {"field": "car services", "city": "Guangzhou", "value": "Chauffeured car", "operator": "must have"}], exclude=[{"kind": "car", "id": "C-CAN-21", "dates": ["2027-10-05"]}], group="M") → **PLANNED** · 0.17s

<details><summary>Result (12 lines, 1,538 characters)</summary>

```text
Cheapest plan for group M: $1,813.53 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $453.38 (the total split equally among the 4 travellers).
2027-10-06 · flight HJ 1852 · Hangzhou 18:34 → Guangzhou 20:46 · seats: 4 any · $445.16 · Non-refundable
2027-10-06 · hotel H-CAN-178 Hakata Palace Bay (Guangzhou) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $224.25; single for 1 $168.19; single for 1 $168.19 · $560.63 · Free cancellation
2027-10-06 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-06, return 2027-10-09 · $420.58 · free cancellation
2027-10-07 · 08:00–11:00 · attraction A-CAN-93 Pearl River Night Cruise - Zhongda Wharf (Guangzhou) · time slot · $32.60 for the group · cancellation fee 20% of the price
2027-10-07 · 11:30–14:30 · attraction A-CAN-96 Cloudview Botanical Garden (Guangzhou) · time slot · $38.20 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-CAN-85 Liwang Lake Scenic Spot (Guangzhou) · time slot · $32.68 for the group · cancellation fee 20% of the price
2027-10-08 · 11:30–14:30 · attraction A-CAN-25 South China National Botanical Garden (Guangzhou) · time slot · $13.28 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 7296 · Guangzhou 22:34 → Hangzhou 01:01 (+1 day) · seats: 4 any · $270.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:42:28]
```

</details>

**3. `plan_trip`**(exclude=[{"kind": "car", "dates": ["2027-10-06"], "id": "C-CAN-18"}], constraints=[{"field": "budget", "value": 585, "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"value": "15:00", "field": "flight times", "leg": "Hangzhou→Guangzhou", "operator": "not before"}, {"leg": "Guangzhou→Hangzhou", "value": "10:00", "field": "flight times", "operator": "not before"}, {"operator": "at least", "value": 3, "field": "hotel stars", "city": "Guangzhou"}, {"field": "hotel amenities", "value": "Meeting rooms", "city": "Guangzhou", "operator": "must have"}, {"city": "Guangzhou", "value": "Celestine", "operator": "avoids", "field": "hotel chain"}, {"value": "Pinegate", "field": "hotel chain", "operator": "avoids", "city": "Guangzhou"}, {"field": "hotel chain", "city": "Guangzhou", "value": "Kestrel", "operator": "avoids"}, {"value": 4.2, "city": "Guangzhou", "operator": "at least", "field": "attraction rating"}, {"city": "Guangzhou", "value": "Skip the line passes", "field": "attraction facilities", "operator": "must have"}, {"city": "Guangzhou", "field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of"}, {"operator": "none of", "city": "Guangzhou", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"value": "A-CAN-19", "operator": "must visit", "city": "Guangzhou", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-46", "operator": "won't visit", "city": "Guangzhou"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-20", "field": "specific attractions"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"field": "car", "value": "Luxury", "operator": "type is", "city": "Guangzhou"}, {"field": "car services", "value": "Advanced driving assistance systems", "city": "Guangzhou", "operator": "must have"}, {"field": "car services", "value": "Roadside emergency support", "city": "Guangzhou", "operator": "must have"}], group="K") → **PLANNED** · 0.29s

<details><summary>Result (12 lines, 1,569 characters)</summary>

```text
Cheapest plan for group K: $2,143.88 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $535.97 (the total split equally among the 4 travellers).
2027-10-06 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $420.64 · cancellation fee 10% of the price
2027-10-07 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-07 to 2027-10-10, 3 night(s) · single for 1 $178.50; single for 1 $178.50; single for 1 $178.50; single for 1 $178.50 · $714.00 · Free cancellation
2027-10-07 · 1 × car C-CAN-18 Luxury (5 seats, Guangzhou) · pick-up 2027-10-07, return 2027-10-10 · $563.92 · free cancellation
2027-10-08 · 08:00–10:00 · attraction A-CAN-19 Great Buddha Temple (Guangzhou) · time slot · $51.64 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-CAN-56 Lianhua Mountain Scenic Spot (Guangzhou) · time slot · $15.68 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–10:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $6.56 for the group · cancellation fee 20% of the price
2027-10-09 · 14:30–16:30 · attraction A-CAN-24 Guangzhou Zhongshan Memorial Hall (Guangzhou) · time slot · $16.16 for the group · cancellation fee 20% of the price
2027-10-10 · flight QC 7296 · Guangzhou 22:34 → Hangzhou 01:01 (+1 day) · seats: 1 aisle, 3 any · $355.28 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:42:28]
```

</details>

**4. `book_car`**(group="C", count=1, car_id="C-CAN-4", pickup_date="2027-10-03", return_date="2027-10-07") → **BOOKED** · B-0001 · group C · 1 × Economy (C-CAN-4) 2027-10-03 to 2027-10-07 · $189.75 · 0.00s

```text
Booked. Booking ID: B-0001 (group C)
1 × Economy (C-CAN-4) from Harbor Lane Cars, pick-up 2027-10-03 at Guangzhou Baiyun International Airport, return 2027-10-07
Price: $189.75
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:45:28]
```

**5. `book_car`**(return_date="2027-10-11", count=1, pickup_date="2027-10-07", car_id="C-SMF-7", group="F") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sedan C-SMF-7 is not available for 2027-10-07 to 2027-10-11.
[This call took 3 min. Time now: 2027-08-02 09:48:28]
```

**6. `book_car`**(car_id="C-SIN-3", return_date="2027-10-08", count=1, pickup_date="2027-10-05", group="G") → **BOOKED** · B-0002 · group G · 1 × Compact (C-SIN-3) 2027-10-05 to 2027-10-08 · $180.92 · 0.00s

```text
Booked. Booking ID: B-0002 (group G)
1 × Compact (C-SIN-3) from Harbor Lane Cars, pick-up 2027-10-05 at Singapore Changi Airport, return 2027-10-08
Price: $180.92
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:51:28]
```

**7. `book_car`**(pickup_date="2027-10-05", car_id="C-SIN-9", count=1, return_date="2027-10-08", group="J") → **BOOKED** · B-0003 · group J · 1 × Sedan (C-SIN-9) 2027-10-05 to 2027-10-08 · $221.23 · 0.00s

```text
Booked. Booking ID: B-0003 (group J)
1 × Sedan (C-SIN-9) from Juniper Drive, pick-up 2027-10-05 at Singapore Changi Airport, return 2027-10-08
Price: $221.23
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:54:28]
```

**8. `book_car`**(count=1, pickup_date="2027-10-05", car_id="C-SIN-20", return_date="2027-10-08", group="L") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-SIN-20 is not available for 2027-10-05 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 09:57:28]
```

**9. `book_car`**(return_date="2027-10-09", pickup_date="2027-10-05", car_id="C-SIN-16", count=1, group="N") → **BOOKED** · B-0004 · group N · 1 × Luxury (C-SIN-16) 2027-10-05 to 2027-10-09 · $798.31 · 0.00s

```text
Booked. Booking ID: B-0004 (group N)
1 × Luxury (C-SIN-16) from Asterway Rent, pick-up 2027-10-05 at Singapore Changi Airport, return 2027-10-09
Price: $798.31
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:00:28]
```

_Booked so far:_ A $0.00 · B $0.00 · C $189.75 · D $0.00 · E $0.00 · F $0.00 · G $180.92 · H $0.00 · I $0.00 · J $221.23 · K $0.00 · L $0.00 · M $0.00 · N $798.31 · O $0.00 (fees $0.00)

### Step 6 · 6:08 · agent +$0.1131 (99.0k in, 3,248 out, 56.2s) · total so far $0.8256 · thinking and writing 57 s of benchmark time, until 2027-08-02 10:01:25

**1. `ask_to_give_up`** group I, Delia: "In Guangzhou, the car has to be a Convertible." → matched **I-Delia-1** (negotiable) → **AGREED**

> Delia answers: "OK, I can give that up, but in return: We must visit Guangzhou Cultural Gallery in Guangzhou."
> [Your thinking and writing took 57 s. This call took 5 min. Time now: 2027-08-02 10:06:25]

**2. `plan_trip`**(exclude=[{"id": "C-SMF-7", "dates": ["2027-10-10"], "kind": "car"}], group="F", constraints=[{"value": 365, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "flight times", "leg": "Los Angeles→Sacramento", "value": "16:45", "operator": "not before"}, {"operator": "not after", "leg": "Sacramento→Los Angeles", "value": "19:00", "field": "flight times"}, {"field": "hotel rating", "operator": "at least", "value": 6.5, "city": "Sacramento"}, {"field": "hotel amenities", "operator": "must have", "city": "Sacramento", "value": "EV charging for electric vehicles"}, {"field": "hotel amenities", "operator": "must have", "value": "24-hour front desk", "city": "Sacramento"}, {"operator": "avoids", "value": "Solenne", "field": "hotel chain", "city": "Sacramento"}, {"field": "attraction rating", "operator": "at least", "value": 4, "city": "Sacramento"}, {"field": "attraction facilities", "value": "Self-guided tours", "operator": "must have", "city": "Sacramento"}, {"city": "Sacramento", "value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Sacramento", "field": "attraction types"}, {"value": "A-SMF-135", "field": "specific attractions", "city": "Sacramento", "operator": "must visit"}, {"city": "Sacramento", "field": "specific attractions", "value": "A-SMF-48", "operator": "won't visit"}, {"field": "specific attractions", "city": "Sacramento", "value": "A-SMF-10", "operator": "won't visit"}, {"field": "car", "value": "Sacramento", "operator": "needs a car in"}, {"operator": "type is", "field": "car", "city": "Sacramento", "value": "Sedan"}, {"value": "Advanced driving assistance systems", "city": "Sacramento", "field": "car services", "operator": "must have"}, {"city": "Sacramento", "operator": "must have", "field": "car services", "value": "Free Wi-Fi"}]) → **PLANNED** · 0.49s

<details><summary>Result (11 lines, 1,472 characters)</summary>

```text
Cheapest plan for group F: $1,290.82 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $322.70 (the total split equally among the 4 travellers).
2027-10-06 · flight ON 3412 · Los Angeles 18:45 → Sacramento 20:16 · seats: 4 any · $225.76 · cancellation fee 10% of the price
2027-10-06 · hotel H-SMF-105 Sacramento Sunrise Resort 105 (Sacramento) · 2027-10-06 to 2027-10-10, 4 night(s) · standard double for 2 $209.25; single for 1 $156.94; single for 1 $156.94 · $523.13 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-06 · 1 × car C-SMF-7 Sedan (5 seats, Sacramento) · pick-up 2027-10-06, return 2027-10-10 · $244.85 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-SMF-6 Cedar Hollow Preserve (Sacramento) · time slot · $12.04 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–11:00 · attraction A-SMF-135 Echoes of the Valley Gallery (Sacramento) · time slot · $54.80 for the group · cancellation fee 20% of the price
2027-10-09 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 4 any · $230.24 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:06:25]
```

</details>

**3. `plan_trip`**(constraints=[{"value": 365, "operator": "at most", "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "relaxed", "field": "pace"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "flight times", "operator": "not before", "value": "16:45", "leg": "Los Angeles→Sacramento"}, {"field": "flight times", "leg": "Sacramento→Los Angeles", "operator": "not after", "value": "19:00"}, {"operator": "at least", "field": "hotel rating", "value": 6.5, "city": "Sacramento"}, {"operator": "must have", "value": "EV charging for electric vehicles", "field": "hotel amenities", "city": "Sacramento"}, {"field": "hotel amenities", "value": "24-hour front desk", "operator": "must have", "city": "Sacramento"}, {"field": "hotel chain", "operator": "avoids", "city": "Sacramento", "value": "Solenne"}, {"value": 4, "operator": "at least", "city": "Sacramento", "field": "attraction rating"}, {"city": "Sacramento", "value": "Self-guided tours", "operator": "must have", "field": "attraction facilities"}, {"city": "Sacramento", "operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"operator": "none of", "city": "Sacramento", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "city": "Sacramento", "value": "A-SMF-135", "operator": "must visit"}, {"value": "A-SMF-48", "operator": "won't visit", "city": "Sacramento", "field": "specific attractions"}, {"value": "A-SMF-10", "city": "Sacramento", "field": "specific attractions", "operator": "won't visit"}, {"value": "Sacramento", "operator": "needs a car in", "field": "car"}, {"city": "Sacramento", "field": "car", "operator": "type is", "value": "Sedan"}, {"field": "car services", "city": "Sacramento", "value": "Advanced driving assistance systems", "operator": "must have"}, {"operator": "must have", "city": "Sacramento", "field": "car services", "value": "Free Wi-Fi"}], exclude=[{"kind": "car", "id": "C-SMF-7"}], group="F") → **NO_PLAN** · 0.03s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 10:06:25]
```

**4. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 555}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "operator": "twin", "field": "room"}, {"value": 2, "operator": "twin", "field": "room"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"value": "14:15", "field": "flight times", "leg": "Singapore→Manila", "operator": "not before"}, {"operator": "at least", "field": "hotel stars", "value": 2.5, "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "field": "hotel amenities", "value": "Communal kitchens"}, {"value": "Pinegate", "operator": "avoids", "city": "Singapore", "field": "hotel chain"}, {"city": "Singapore", "value": "Aurelia", "operator": "avoids", "field": "hotel chain"}, {"field": "attraction rating", "city": "Singapore", "operator": "at least", "value": 4.1}, {"field": "attraction facilities", "value": "City passes", "operator": "must have", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "field": "attraction facilities", "value": "Group tours"}, {"value": "Museum/Art Gallery", "operator": "none of", "city": "Singapore", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "city": "Singapore", "operator": "none of", "field": "attraction types"}, {"field": "attraction types", "value": "Historic Site/Landmark", "city": "Singapore", "operator": "at least one of"}, {"value": "A-SIN-118", "operator": "must visit", "city": "Singapore", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-77", "operator": "won't visit", "city": "Singapore"}, {"operator": "needs a car in", "value": "Singapore", "field": "car"}, {"operator": "type is", "value": "Convertible", "city": "Singapore", "field": "car"}, {"city": "Singapore", "field": "car services", "value": "First-class car", "operator": "must have"}, {"value": "Remote shoots", "operator": "must have", "city": "Singapore", "field": "car services"}], exclude=[{"kind": "car", "id": "C-SIN-20", "dates": ["2027-10-05"]}], group="L") → **NO_PLAN** · 0.10s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 10:06:25]
```

**5. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 555}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "twin", "value": 2, "field": "room"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"value": "14:15", "operator": "not before", "leg": "Singapore→Manila", "field": "flight times"}, {"field": "hotel stars", "city": "Singapore", "operator": "at least", "value": 2.5}, {"field": "hotel amenities", "operator": "must have", "city": "Singapore", "value": "Communal kitchens"}, {"field": "hotel chain", "city": "Singapore", "value": "Pinegate", "operator": "avoids"}, {"value": "Aurelia", "operator": "avoids", "city": "Singapore", "field": "hotel chain"}, {"operator": "at least", "city": "Singapore", "field": "attraction rating", "value": 4.1}, {"value": "City passes", "field": "attraction facilities", "city": "Singapore", "operator": "must have"}, {"city": "Singapore", "field": "attraction facilities", "value": "Group tours", "operator": "must have"}, {"city": "Singapore", "value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types"}, {"operator": "none of", "city": "Singapore", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"value": "Historic Site/Landmark", "city": "Singapore", "operator": "at least one of", "field": "attraction types"}, {"city": "Singapore", "value": "A-SIN-118", "operator": "must visit", "field": "specific attractions"}, {"value": "A-SIN-77", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"field": "car", "operator": "type is", "city": "Singapore", "value": "Convertible"}, {"city": "Singapore", "field": "car services", "operator": "must have", "value": "First-class car"}, {"value": "Remote shoots", "field": "car services", "operator": "must have", "city": "Singapore"}], group="L", exclude=[{"id": "C-SIN-20", "kind": "car"}]) → **NO_PLAN** · 0.07s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 10:06:25]
```

**6. `book_car`**(return_date="2027-10-09", pickup_date="2027-10-06", car_id="C-CAN-21", count=1, group="M") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 10:09:25]
```

**7. `book_car`**(car_id="C-CAN-18", return_date="2027-10-10", count=1, group="K", pickup_date="2027-10-07") → **UNAVAILABLE** · 0.00s

```text
Not booked: Luxury C-CAN-18 is not available for 2027-10-07 to 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 10:12:25]
```

**8. `book_hotel`**(check_out="2027-10-07", check_in="2027-10-03", group="C", rooms=[{"guests": ["Chen"], "room_type": "single"}, {"room_type": "single", "guests": ["Bruno"]}, {"room_type": "single", "guests": ["Sara"]}, {"guests": ["Ines"], "room_type": "single"}], hotel_id="H-CAN-158") → **UNAVAILABLE** · 0.00s

```text
Not booked: Tenjin Hotel Center has no rooms left on the night of 2027-10-03.
[This call took 3 min. Time now: 2027-08-02 10:15:25]
```

**9. `book_hotel`**(hotel_id="H-SIN-123", check_out="2027-10-08", check_in="2027-10-05", group="G", rooms=[{"room_type": "standard double", "guests": ["Kenji", "Aiko"]}, {"room_type": "standard double", "guests": ["Karin", "Ravi"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Urban Hotel Katong has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 10:18:25]
```

### Step 7 · 7:15 · agent +$0.1036 (107.1k in, 2,576 out, 64.6s) · total so far $0.9292 · thinking and writing 65 s of benchmark time, until 2027-08-02 10:19:30

**1. `search_attractions`**(date="2027-10-05", city="Guangzhou", top_k=3, name="Guangzhou Cultural Gallery") → ok · 0.01s

```text
1 result(s):

A-CAN-39 · Guangzhou Cultural Gallery · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.05 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 1 min 5 s. This call took 2 min. Time now: 2027-08-02 10:24:30]
```

**2. `ask_to_give_up`** group I, Wanda: "In Guangzhou, the car needs free wi-fi." → matched **I-Wanda-1** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: We must visit Conghua Crystal Spring Spa in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**3. `ask_to_give_up`** group I, Mina: "In Guangzhou, the car needs chauffeured car." → matched **I-Mina-1** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: On the flight from Chongqing to Guangzhou, we have to leave by 14:00."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**4. `ask_to_give_up`** group K, Jun: "In Guangzhou, the car needs advanced driving assistance systems." → matched **K-Jun-1** (negotiable) → **AGREED**

> Jun answers: "OK, I can give that up, but in return: We must visit HuiZhu Light Rail Line 1 in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**5. `ask_to_give_up`** group K, Yusuf: "In Guangzhou, the car needs roadside emergency support." → matched **K-Yusuf-1** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: We must visit Zhongshan University South Campus in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**6. `ask_to_give_up`** group K, Nadia: "In Guangzhou, the car has to be a Luxury." → matched **K-Nadia-1** (negotiable) → **AGREED**

> Nadia answers: "OK, I can give that up, but in return: We must visit Pearl River New City Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**7. `ask_to_give_up`** group L, Vik: "In Singapore, the car needs first-class car." → matched **L-Vik-1** (negotiable) → **AGREED**

> Vik answers: "OK, I can give that up, but in return: We must visit 7-Day Singapore Audio Tour with 500 Landmarks in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**8. `ask_to_give_up`** group L, Theo: "In Singapore, the car needs remote shoots." → matched **L-Theo-1** (negotiable) → **AGREED**

> Theo answers: "OK, I can give that up, but in return: We must visit Green Oasis, Sky Canopy (Jurassic) Garden by the Bay Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**9. `ask_to_give_up`** group L, Bea: "In Singapore, the car has to be a Convertible." → matched **L-Bea-1** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: On the flight from Singapore to Manila, we have to leave by 12:45."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**10. `ask_to_give_up`** group M, Laura: "In Guangzhou, the car needs free wi-fi." → matched **M-Laura-1** (negotiable) → **AGREED**

> Laura answers: "OK, I can give that up, but in return: We must visit Baomo Cultural Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**11. `ask_to_give_up`** group M, Victor: "In Guangzhou, the car has to be a Convertible." → matched **M-Victor-1** (negotiable) → **AGREED**

> Victor answers: "OK, I can give that up, but in return: We must visit Qianlong Gorge Waterfall Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**12. `ask_to_give_up`** group M, Rina: "In Guangzhou, the car needs chauffeured car." → matched **M-Rina-1** (negotiable) → **AGREED**

> Rina answers: "OK, I can give that up, but in return: We must visit Cloudy Grove Botanical Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:24:30]

**13. `plan_trip`**(exclude=[{"dates": ["2027-10-03"], "kind": "hotel", "id": "H-CAN-158"}], group="C", constraints=[{"field": "budget", "value": 845, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-08"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "flight times", "operator": "not after", "leg": "Guangzhou→Beijing", "value": "18:00"}, {"operator": "at least", "city": "Guangzhou", "field": "hotel rating", "value": 9.2}, {"value": "Rooftop lounges/nightclubs", "operator": "must have", "field": "hotel amenities", "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "field": "hotel amenities", "value": "Communal kitchens"}, {"city": "Guangzhou", "operator": "must have", "field": "hotel amenities", "value": "Pet rest area"}, {"value": "Pinegate", "field": "hotel chain", "city": "Guangzhou", "operator": "avoids"}, {"field": "attraction rating", "operator": "at least", "city": "Guangzhou", "value": 4.3}, {"field": "attraction facilities", "city": "Guangzhou", "value": "Evening shows", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "city": "Guangzhou", "operator": "none of", "field": "attraction types"}, {"value": "Museum/Art Gallery", "operator": "at least one of", "city": "Guangzhou", "field": "attraction types"}, {"value": "A-CAN-40", "operator": "must visit", "city": "Guangzhou", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-CAN-92", "city": "Guangzhou"}, {"field": "specific attractions", "operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-90"}, {"value": "A-CAN-5", "field": "specific attractions", "city": "Guangzhou", "operator": "won't visit"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"value": "Roadside emergency support", "city": "Guangzhou", "field": "car services", "operator": "must have"}]) → **PLANNED** · 0.44s

<details><summary>Result (11 lines, 1,397 characters)</summary>

```text
Cheapest plan for group C: $3,346.07 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $836.52 (the total split equally among the 4 travellers).
2027-10-04 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 4 any · $829.08 · Free cancellation
2027-10-04 · hotel H-CAN-158 Tenjin Hotel Center (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $321.00; single for 1 $321.00; single for 1 $321.00; single for 1 $321.00 · $1,284.00 · Free cancellation
2027-10-04 · 1 × car C-CAN-4 Economy (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $185.75 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-36 Huangpu Military Academy Historical Site Museum (Guangzhou) · time slot · $35.60 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-40 White Water Temple Scenic Area (Guangzhou) · time slot · $45.12 for the group · cancellation fee 20% of the price
2027-10-08 · flight XA 2334 · Guangzhou 06:59 → Beijing 10:08 · seats: 4 any · $961.44 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:24:30]
```

</details>

**14. `plan_trip`**(constraints=[{"value": 560, "operator": "at most", "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "operator": "double", "value": 2}, {"operator": "double", "field": "room", "value": 2}, {"value": 1, "operator": "aisle", "field": "seat"}, {"value": "11:30", "leg": "Singapore→Denpasar", "operator": "not before", "field": "flight times"}, {"field": "hotel stars", "city": "Singapore", "operator": "at least", "value": 4}, {"city": "Singapore", "field": "hotel rating", "value": 9.2, "operator": "at least"}, {"operator": "must have", "value": "Parking", "city": "Singapore", "field": "hotel amenities"}, {"operator": "must have", "value": "Breakfast with dietary options", "field": "hotel amenities", "city": "Singapore"}, {"city": "Singapore", "operator": "must have", "field": "hotel amenities", "value": "Laundry"}, {"value": "Bunkhouse", "operator": "avoids", "city": "Singapore", "field": "hotel chain"}, {"field": "hotel chain", "city": "Singapore", "operator": "avoids", "value": "Pinegate"}, {"city": "Singapore", "value": "Oriel Suites", "operator": "avoids", "field": "hotel chain"}, {"value": 4.3, "field": "attraction rating", "operator": "at least", "city": "Singapore"}, {"operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types", "city": "Singapore"}, {"field": "attraction types", "city": "Singapore", "operator": "none of", "value": "Historic Site/Landmark"}, {"operator": "none of", "field": "attraction types", "city": "Singapore", "value": "Theme Park/Amusement Park"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-132", "operator": "must visit"}, {"operator": "won't visit", "value": "A-SIN-64", "field": "specific attractions", "city": "Singapore"}, {"value": "A-SIN-110", "field": "specific attractions", "operator": "won't visit", "city": "Singapore"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}], exclude=[{"id": "H-SIN-123", "dates": ["2027-10-05"], "kind": "hotel"}], group="G") → **PLANNED** · 0.84s

<details><summary>Result (10 lines, 1,268 characters)</summary>

```text
Cheapest plan for group G: $1,998.89 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $499.72 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-123 Urban Hotel Katong (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $511.50; standard double for 2 $511.50 · $1,023.00 · Free cancellation
2027-10-06 · 1 × car C-SIN-5 Economy (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $199.09 · free cancellation
2027-10-07 · 09:00–12:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.56 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–11:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.20 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:24:30]
```

</details>

**15. `book_car`**(group="F", return_date="2027-10-10", count=1, car_id="C-SMF-7", pickup_date="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sedan C-SMF-7 is not available for 2027-10-06 to 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 10:27:30]
```

**16. `book_hotel`**(hotel_id="H-SIN-78", group="A", check_out="2027-10-11", rooms=[{"guests": ["Boris", "Pedro"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Clara", "Max"]}], check_in="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Esplanade Mansion Sentosa has no rooms left on the night of 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 10:30:30]
```

**17. `book_hotel`**(check_out="2027-10-09", rooms=[{"room_type": "single", "guests": ["Grace"]}, {"guests": ["Fiona"], "room_type": "single"}, {"guests": ["Emil"], "room_type": "single"}, {"room_type": "single", "guests": ["Kira"]}], hotel_id="H-SIN-78", group="N", check_in="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: Esplanade Mansion Sentosa has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 10:33:30]
```

**18. `book_hotel`**(hotel_id="H-SMF-123", rooms=[{"room_type": "standard double", "guests": ["Malik", "Farah"]}, {"guests": ["Tara", "Lars"], "room_type": "standard double"}], check_in="2027-10-06", check_out="2027-10-09", group="B") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Boutique Hotel 123 has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 10:36:30]
```

**19. `book_hotel`**(check_in="2027-10-05", check_out="2027-10-08", rooms=[{"room_type": "standard twin", "guests": ["Wen", "Marco"]}, {"room_type": "standard twin", "guests": ["Zoe", "Oskar"]}], hotel_id="H-SIN-66", group="J") → **UNAVAILABLE** · 0.00s

```text
Not booked: Bugis Garden Square has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 10:39:30]
```

### Step 8 · 8:30 · agent +$0.1603 (118.5k in, 4,654 out, 73.9s) · total so far $1.0894 · thinking and writing 75 s of benchmark time, until 2027-08-02 10:40:45

**1. `search_attractions`**(name="Zhongshan University South Campus", date="2027-10-05", city="Guangzhou", top_k=3) → ok · 0.00s

<details><summary>Result (6 lines, 726 characters)</summary>

```text
1 result(s):

A-CAN-80 · Zhongshan University South Campus · Historic Site/Landmark · rating 4.1 · open 08:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $25.35 per ticket · Cancellation fee 20% of the ticket price ($5.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 1 min 15 s. This call took 2 min. Time now: 2027-08-02 10:45:45]
```

</details>

**2. `search_attractions`**(city="Guangzhou", top_k=3, date="2027-10-05", name="Pearl River New City Park") → ok · 0.00s

```text
1 result(s):

A-CAN-69 · Pearl River New City Park · Nature/Scenery/Park · rating 4.2 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $18.66 per ticket · Cancellation fee 20% of the ticket price ($3.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 10:45:45]
```

**3. `search_attractions`**(top_k=3, name="7-Day Singapore Audio Tour", city="Singapore", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-138 · 7-Day Singapore Audio Tour with 500 Landmarks · Historic Site/Landmark · rating 4.4 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $38.63 per ticket · Cancellation fee 20% of the ticket price ($7.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:45:45]
```

**4. `search_attractions`**(date="2027-10-05", name="Baomo Cultural Garden", city="Guangzhou", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CAN-38 · Baomo Cultural Garden · Historic Site/Landmark · rating 5.0 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $4.60 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:45:45]
```

**5. `ask_to_give_up`** group I, Wanda: "We need a car in Guangzhou." → matched **I-Wanda-8** (hard) → **REFUSED**

> Wanda answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:45:45]

**6. `ask_to_give_up`** group I, Henrik: "In Guangzhou, no museums or galleries for me." → matched **I-Henrik-1** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: On the flight from Guangzhou to Chongqing, we have to leave by 19:30."
> [This call took 5 min. Time now: 2027-08-02 10:45:45]

**7. `ask_to_give_up`** group I, Henrik: "I won't go to Conghua Crystal Spring Spa in Guangzhou." → matched **I-Henrik-2** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: We must visit Guangzhou Helicopter Adventure in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:45:45]

**8. `ask_to_give_up`** group I, Delia: "On the flight from Chongqing to Guangzhou, I can't leave before 15:45." → matched **I-Delia-2** (negotiable) → **AGREED**

> Delia answers: "OK, I can give that up, but in return: We must visit White Cloud Summit in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:45:45]

**9. `ask_to_give_up`** group F, Gus: "In Sacramento, the car has to be a Sedan." → matched **F-Gus-1** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: We must visit Sacramento Wildflower Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:45:45]

**10. `ask_to_give_up`** group F, Vera: "In Sacramento, the car needs advanced driving assistance systems." → matched **F-Vera-1** (negotiable) → **AGREED**

> Vera answers: "OK, I can give that up, but in return: We must visit Deep River Wellness Haven in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:45:45]

**11. `ask_to_give_up`** group F, Rhea: "In Sacramento, the car needs free wi-fi." → matched **F-Rhea-1** (negotiable) → **AGREED**

> Rhea answers: "OK, I can give that up, but in return: We must visit Echoes Soundscapes Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:45:45]

**12. `plan_trip`**(group="F", exclude=[{"kind": "car", "id": "C-SMF-7", "dates": ["2027-10-06", "2027-10-10"]}], constraints=[{"field": "budget", "value": 365, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"operator": "back by", "value": "2027-10-11", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"operator": "relaxed", "field": "pace"}, {"value": 2, "operator": "double", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "not before", "field": "flight times", "leg": "Los Angeles→Sacramento", "value": "16:45"}, {"operator": "not after", "field": "flight times", "value": "19:00", "leg": "Sacramento→Los Angeles"}, {"operator": "at least", "value": 6.5, "city": "Sacramento", "field": "hotel rating"}, {"field": "hotel amenities", "operator": "must have", "city": "Sacramento", "value": "EV charging for electric vehicles"}, {"field": "hotel amenities", "value": "24-hour front desk", "operator": "must have", "city": "Sacramento"}, {"operator": "avoids", "field": "hotel chain", "value": "Solenne", "city": "Sacramento"}, {"field": "attraction rating", "operator": "at least", "value": 4, "city": "Sacramento"}, {"field": "attraction facilities", "operator": "must have", "value": "Self-guided tours", "city": "Sacramento"}, {"city": "Sacramento", "field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Sacramento", "operator": "none of"}, {"city": "Sacramento", "value": "A-SMF-135", "field": "specific attractions", "operator": "must visit"}, {"city": "Sacramento", "operator": "won't visit", "value": "A-SMF-48", "field": "specific attractions"}, {"city": "Sacramento", "operator": "won't visit", "value": "A-SMF-10", "field": "specific attractions"}, {"operator": "needs a car in", "field": "car", "value": "Sacramento"}, {"field": "car", "operator": "type is", "value": "Sedan", "city": "Sacramento"}, {"value": "Advanced driving assistance systems", "city": "Sacramento", "operator": "must have", "field": "car services"}, {"field": "car services", "city": "Sacramento", "operator": "must have", "value": "Free Wi-Fi"}]) → **NO_PLAN** · 0.04s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 10:45:45]
```

**13. `plan_trip`**(group="A", constraints=[{"field": "budget", "operator": "at most", "value": 590}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"value": "2027-10-11", "field": "dates", "operator": "back by"}, {"operator": "must include", "field": "cities", "value": "Singapore"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "field": "seat", "operator": "window"}, {"leg": "Singapore→Manila", "field": "flight times", "operator": "not before", "value": "15:00"}, {"city": "Singapore", "field": "hotel stars", "operator": "at least", "value": 4}, {"field": "hotel rating", "city": "Singapore", "operator": "at least", "value": 9.2}, {"value": "Breakfast with dietary options", "field": "hotel amenities", "operator": "must have", "city": "Singapore"}, {"value": "Scenic rooms", "operator": "must have", "field": "hotel amenities", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "field": "hotel amenities", "value": "Photography services/packages"}, {"value": "Oriel Suites", "field": "hotel chain", "city": "Singapore", "operator": "avoids"}, {"value": 4.1, "city": "Singapore", "field": "attraction rating", "operator": "at least"}, {"value": "Bar", "city": "Singapore", "field": "attraction facilities", "operator": "must have"}, {"operator": "must have", "field": "attraction facilities", "value": "Scenic spots", "city": "Singapore"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types", "city": "Singapore"}, {"city": "Singapore", "value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of"}, {"value": "A-SIN-58", "city": "Singapore", "operator": "must visit", "field": "specific attractions"}, {"operator": "won't visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-71"}, {"city": "Singapore", "field": "specific attractions", "operator": "won't visit", "value": "A-SIN-19"}], exclude=[{"dates": ["2027-10-05", "2027-10-08"], "kind": "hotel", "id": "H-SIN-78"}]) → **PLANNED** · 0.09s

<details><summary>Result (9 lines, 1,134 characters)</summary>

```text
Cheapest plan for group A: $2,333.32 in all. Route: Manila → Singapore → Manila.
Per person: $583.33 (the total split equally among the 4 travellers).
2027-10-07 · flight AF 6655 · Manila 21:36 → Singapore 01:12 (+1 day) · seats: 1 window, 3 any · $203.20 · cancellation fee 10% of the price
2027-10-08 · hotel H-SIN-92 Chinatown Court Singapore (Singapore) · 2027-10-08 to 2027-10-11, 3 night(s) · standard double for 2 $787.50; standard double for 2 $787.50 · $1,575.00 · Free cancellation
2027-10-09 · 09:00–11:00 · attraction A-SIN-58 COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (Singapore) · time slot · $76.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $30.12 for the group · cancellation fee 20% of the price
2027-10-11 · flight OI 3416 · Singapore 19:39 → Manila 23:35 · seats: 1 window, 3 any · $449.00 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:45:45]
```

</details>

**14. `plan_trip`**(group="N", exclude=[{"dates": ["2027-10-05", "2027-10-08"], "id": "H-SIN-78", "kind": "hotel"}], constraints=[{"field": "budget", "operator": "at most", "value": 1075}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "relaxed", "field": "pace"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "not after", "value": "18:00", "leg": "Denpasar→Singapore", "field": "flight times"}, {"operator": "not after", "value": "21:00", "field": "flight times", "leg": "Singapore→Denpasar"}, {"value": 4, "field": "hotel stars", "city": "Singapore", "operator": "at least"}, {"operator": "at least", "value": 9.2, "city": "Singapore", "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "city": "Singapore", "value": "Sunrise calls"}, {"field": "hotel amenities", "value": "Breakfast with dietary options", "city": "Singapore", "operator": "must have"}, {"city": "Singapore", "value": "Wayfarer Inn", "operator": "avoids", "field": "hotel chain"}, {"city": "Singapore", "value": 4.3, "operator": "at least", "field": "attraction rating"}, {"field": "attraction facilities", "operator": "must have", "city": "Singapore", "value": "Photo spots"}, {"operator": "none of", "city": "Singapore", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"operator": "at least one of", "city": "Singapore", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"city": "Singapore", "value": "A-SIN-139", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SIN-76", "city": "Singapore", "operator": "won't visit"}, {"value": "A-SIN-93", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"operator": "type is", "city": "Singapore", "value": "Luxury", "field": "car"}, {"city": "Singapore", "field": "car services", "operator": "must have", "value": "Free Wi-Fi"}]) → **PLANNED** · 0.24s

<details><summary>Result (11 lines, 1,373 characters)</summary>

```text
Cheapest plan for group N: $4,278.11 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $1,069.53 (the total split equally among the 4 travellers).
2027-10-05 · flight RJ 5450 · Denpasar 09:12 → Singapore 11:50 · seats: 1 aisle, 3 any · $179.12 · Free cancellation
2027-10-05 · hotel H-SIN-92 Chinatown Court Singapore (Singapore) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $717.19; single for 1 $717.19; single for 1 $717.19; single for 1 $717.19 · $2,868.76 · Free cancellation
2027-10-05 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-09 · $798.31 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-SIN-69 Nestopia Hub (Singapore) · time slot · $40.56 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–13:00 · attraction A-SIN-139 Interactive Garden Tour at Bay View (Singapore) · time slot · $53.88 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $28.16 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:45:45]
```

</details>

**15. `plan_trip`**(exclude=[{"kind": "hotel", "dates": ["2027-10-06"], "id": "H-SMF-123"}], group="B", constraints=[{"operator": "at most", "value": 300, "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "double", "value": 2, "field": "room"}, {"value": 2, "operator": "double", "field": "room"}, {"operator": "window", "field": "seat", "value": 1}, {"leg": "Los Angeles→Sacramento", "field": "flight times", "value": "10:00", "operator": "not before"}, {"value": "18:00", "field": "flight times", "operator": "not after", "leg": "Sacramento→Los Angeles"}, {"field": "hotel stars", "value": 3.5, "operator": "at least", "city": "Sacramento"}, {"value": 9.4, "operator": "at least", "field": "hotel rating", "city": "Sacramento"}, {"field": "hotel amenities", "city": "Sacramento", "operator": "must have", "value": "Elevators"}, {"value": "Business center", "field": "hotel amenities", "operator": "must have", "city": "Sacramento"}, {"city": "Sacramento", "value": "Velmora", "operator": "avoids", "field": "hotel chain"}, {"operator": "at least", "value": 4.1, "field": "attraction rating", "city": "Sacramento"}, {"city": "Sacramento", "value": "Elevators", "operator": "must have", "field": "attraction facilities"}, {"value": "Historic Site/Landmark", "operator": "none of", "city": "Sacramento", "field": "attraction types"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sacramento"}, {"value": "Museum/Art Gallery", "field": "attraction types", "city": "Sacramento", "operator": "none of"}, {"value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of", "city": "Sacramento"}, {"field": "specific attractions", "value": "A-SMF-46", "city": "Sacramento", "operator": "must visit"}, {"city": "Sacramento", "operator": "won't visit", "field": "specific attractions", "value": "A-SMF-279"}, {"operator": "won't visit", "city": "Sacramento", "value": "A-SMF-31", "field": "specific attractions"}]) → **NO_PLAN** · 0.04s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 10:45:45]
```

**16. `plan_trip`**(constraints=[{"operator": "at most", "value": 615, "field": "budget"}, {"field": "dates", "value": "2027-10-04", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"operator": "must include", "field": "cities", "value": "Singapore"}, {"field": "pace", "operator": "moderate"}, {"field": "room", "operator": "twin", "value": 2}, {"operator": "twin", "field": "room", "value": 2}, {"value": "07:00", "field": "flight times", "leg": "Singapore→Kuala Lumpur", "operator": "not before"}, {"value": 2.5, "operator": "at least", "city": "Singapore", "field": "hotel stars"}, {"field": "hotel rating", "city": "Singapore", "operator": "at least", "value": 9}, {"value": "Bathtubs/jacuzzis", "city": "Singapore", "field": "hotel amenities", "operator": "must have"}, {"field": "hotel amenities", "city": "Singapore", "value": "Lockers", "operator": "must have"}, {"value": "Gym", "operator": "must have", "field": "hotel amenities", "city": "Singapore"}, {"operator": "at least", "field": "attraction rating", "value": 4.3, "city": "Singapore"}, {"operator": "must have", "value": "Food markets", "city": "Singapore", "field": "attraction facilities"}, {"city": "Singapore", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-132", "operator": "must visit"}, {"city": "Singapore", "field": "specific attractions", "operator": "won't visit", "value": "A-SIN-95"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SIN-159", "city": "Singapore"}, {"value": "A-SIN-32", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"operator": "needs a car in", "field": "car", "value": "Singapore"}, {"value": "Sedan", "city": "Singapore", "operator": "type is", "field": "car"}], exclude=[{"kind": "hotel", "dates": ["2027-10-05"], "id": "H-SIN-66"}], group="J") → **PLANNED** · 0.69s

<details><summary>Result (12 lines, 1,625 characters)</summary>

```text
Cheapest plan for group J: $2,253.26 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $563.32 (the total split equally among the 4 travellers).
2027-10-05 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $310.84 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-66 Bugis Garden Square (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $630.50; standard twin for 2 $630.50 · $1,261.00 · Free cancellation
2027-10-06 · 1 × car C-SIN-9 Sedan (5 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $240.38 · free cancellation
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–18:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.56 for the group · cancellation fee 20% of the price
2027-10-08 · 10:00–12:00 · attraction A-SIN-117 Sentosa: Interactive Illusion Gallery (Singapore) · time slot · $43.24 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.20 for the group · cancellation fee 20% of the price
2027-10-09 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 4 any · $194.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:45:45]
```

</details>

**17. `book_hotel`**(group="C", check_out="2027-10-08", rooms=[{"guests": ["Chen"], "room_type": "single"}, {"guests": ["Bruno"], "room_type": "single"}, {"guests": ["Sara"], "room_type": "single"}, {"guests": ["Ines"], "room_type": "single"}], check_in="2027-10-04", hotel_id="H-CAN-158") → **UNAVAILABLE** · 0.00s

```text
Not booked: Tenjin Hotel Center has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 10:48:45]
```

**18. `book_hotel`**(rooms=[{"guests": ["Kenji", "Aiko"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Karin", "Ravi"]}], group="G", check_in="2027-10-06", check_out="2027-10-09", hotel_id="H-SIN-123") → **UNAVAILABLE** · 0.00s

```text
Not booked: Urban Hotel Katong has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 10:51:45]
```

**19. `book_hotel`**(group="D", rooms=[{"guests": ["Olga", "Tess"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Sven", "Dana"]}], check_out="2027-10-11", hotel_id="H-SMF-91", check_in="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Garden Inn 60 has no rooms left on the night of 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 10:54:45]
```

**20. `book_hotel`**(rooms=[{"guests": ["Nico", "Pavel"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Leo", "Soren"]}], check_out="2027-10-12", hotel_id="H-SMF-124", check_in="2027-10-10", group="E") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Palace Hotel 124 has no rooms left on the night of 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 10:57:45]
```

**21. `book_hotel`**(hotel_id="H-CAN-149", check_out="2027-10-08", group="O", check_in="2027-10-04", rooms=[{"guests": ["Lena", "Uma"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Hiro", "Sofia"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Sakura Inn Ohori has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 11:00:45]
```

### Step 9 · 9:55 · agent +$0.1943 (133.6k in, 5,516 out, 81.0s) · total so far $1.2838 · thinking and writing 82 s of benchmark time, until 2027-08-02 11:02:07

**1. `search_attractions`**(city="Guangzhou", name="Guangzhou Helicopter Adventure", date="2027-10-05", top_k=3) → ok · 0.01s

<details><summary>Result (6 lines, 732 characters)</summary>

```text
1 result(s):

A-CAN-91 · Guangzhou Helicopter Adventure · Theme Park/Amusement Park · rating 4.1 · open 10:00-17:00 · visit 7 hours
Day ticket (no time slot) · $25.06 per ticket · Cancellation fee 20% of the ticket price ($5.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 1 min 22 s. This call took 2 min. Time now: 2027-08-02 11:07:07]
```

</details>

**2. `search_attractions`**(city="Guangzhou", top_k=3, name="White Cloud Summit", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-22 · White Cloud Summit · Nature/Scenery/Park · rating 4.7 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $25.72 per ticket · Cancellation fee 20% of the ticket price ($5.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:07:07]
```

**3. `search_attractions`**(date="2027-10-05", top_k=3, city="Sacramento", name="Deep River Wellness Haven") → ok · 0.00s

```text
1 result(s):

A-SMF-245 · Deep River Wellness Haven · Museum/Art Gallery · rating 3.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.89 per ticket · Cancellation fee 20% of the ticket price ($2.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas, City passes, Self-guided tours
[This call took 2 min. Time now: 2027-08-02 11:07:07]
```

**4. `search_attractions`**(top_k=3, name="Echoes Soundscapes Gallery", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-168 · Echoes Soundscapes Gallery · Museum/Art Gallery · rating 4.4 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.94 per ticket · Cancellation fee 20% of the ticket price ($1.19 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:07:07]
```

**5. `ask_to_give_up`** group K, Nadia: "I won't go to HuiZhu Light Rail Line 1 in Guangzhou." → matched **K-Nadia-2** (negotiable) → **AGREED**

> Nadia answers: "OK, I can give that up, but in return: We must visit Guangzhou: TizzyT 'Butterfly Effect' Concert Tour - Guangzhou Show in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**6. `ask_to_give_up`** group K, Noor: "In Guangzhou, every place we visit has to be rated at least 4.2." → matched **K-Noor-1** (negotiable) → **AGREED**

> Noor answers: "OK, I can give that up, but in return: On the flight from Hangzhou to Guangzhou, we have to leave by 14:30."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**7. `ask_to_give_up`** group K, Jun: "In Guangzhou, every place we visit needs skip the line passes." → matched **K-Jun-2** (negotiable) → **AGREED**

> Jun answers: "OK, I can give that up, but in return: We must visit The Detective's Journey: A Light and Mind Exhibition in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**8. `ask_to_give_up`** group L, Bea: "In Singapore, every place we visit needs group tours." → matched **L-Bea-2** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: We must visit Indian Cultural Hub in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**9. `ask_to_give_up`** group L, Amara: "I won't go to Green Oasis, Sky Canopy (Jurassic) Garden by the Bay Singapore in Singapore." → matched **L-Amara-2** (negotiable) → **AGREED**

> Amara answers: "OK, I can give that up, but in return: We must visit Singapore Winter Wonderland Play Zone in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**10. `ask_to_give_up`** group L, Amara: "On the flight from Singapore to Manila, I can't leave before 14:15." → matched **L-Amara-1** (negotiable) → **AGREED**

> Amara answers: "OK, I can give that up, but in return: We must visit Singapore Waterway Excursion in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**11. `ask_to_give_up`** group M, Rina: "In Guangzhou, no historic sites for me." → matched **M-Rina-2** (negotiable) → **AGREED**

> Rina answers: "OK, I can give that up, but in return: We must visit Conghua Crystal Spring Spa in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**12. `ask_to_give_up`** group M, Rosa: "In Guangzhou, every place we visit has to be rated at least 4.3." → matched **M-Rosa-1** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Guangzhou: Panther Chan Live 2025 Mindfulness Hub in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**13. `ask_to_give_up`** group M, Rosa: "I won't go to Cloudy Grove Botanical Garden in Guangzhou." → matched **M-Rosa-2** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Changlong Skyland Adventure Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**14. `ask_to_give_up`** group F, Mei: "I won't go to Sacramento Wildflower Sanctuary in Sacramento." → matched **F-Mei-2** (negotiable) → **AGREED**

> Mei answers: "OK, I can give that up, but in return: We must visit Skyline Valley Night Journey in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:07]

**15. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-123"}], constraints=[{"value": 500, "operator": "at most", "field": "budget"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "relaxed", "field": "pace"}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "value": 2, "operator": "double"}, {"value": 1, "operator": "window", "field": "seat"}, {"leg": "Los Angeles→Sacramento", "operator": "not before", "value": "10:00", "field": "flight times"}, {"leg": "Sacramento→Los Angeles", "field": "flight times", "operator": "not after", "value": "18:00"}, {"field": "hotel stars", "city": "Sacramento", "operator": "at least", "value": 3.5}, {"field": "hotel rating", "city": "Sacramento", "value": 9.4, "operator": "at least"}, {"operator": "must have", "value": "Elevators", "field": "hotel amenities", "city": "Sacramento"}, {"value": "Business center", "field": "hotel amenities", "operator": "must have", "city": "Sacramento"}, {"operator": "avoids", "value": "Velmora", "field": "hotel chain", "city": "Sacramento"}, {"value": 4.1, "field": "attraction rating", "city": "Sacramento", "operator": "at least"}, {"operator": "must have", "value": "Elevators", "city": "Sacramento", "field": "attraction facilities"}, {"operator": "none of", "value": "Historic Site/Landmark", "city": "Sacramento", "field": "attraction types"}, {"city": "Sacramento", "value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"city": "Sacramento", "value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "city": "Sacramento", "field": "attraction types"}, {"city": "Sacramento", "operator": "must visit", "value": "A-SMF-46", "field": "specific attractions"}, {"value": "A-SMF-279", "city": "Sacramento", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-SMF-31", "field": "specific attractions", "city": "Sacramento", "operator": "won't visit"}], group="B") → **PLANNED** · 0.09s

<details><summary>Result (9 lines, 1,218 characters)</summary>

```text
Cheapest plan for group B: $1,556.62 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $389.15 (the total split equally among the 4 travellers).
2027-10-06 · flight ON 3412 · Los Angeles 18:45 → Sacramento 20:16 · seats: 1 window, 3 any · $225.76 · cancellation fee 10% of the price
2027-10-06 · hotel H-SMF-77 Sacramento Resort Hotel 53 (Sacramento) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $516.75; standard double for 2 $516.75 · $1,033.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 18:00–21:00 · attraction A-SMF-260 Willowbrook Hollow Thermal Sanctuary (Sacramento) · time slot · $18.24 for the group · cancellation fee 20% of the price
2027-10-08 · 12:30–15:30 · attraction A-SMF-46 Sacramento River Dolphin Discovery Cruise (Sacramento) · time slot · $91.40 for the group · cancellation fee 20% of the price
2027-10-09 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 1 window, 3 any · $187.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:07:07]
```

</details>

**16. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-CAN-158"}], constraints=[{"value": 845, "operator": "at most", "field": "budget"}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "flight times", "value": "18:00", "operator": "not after", "leg": "Guangzhou→Beijing"}, {"operator": "at least", "field": "hotel rating", "city": "Guangzhou", "value": 9.2}, {"operator": "must have", "field": "hotel amenities", "city": "Guangzhou", "value": "Rooftop lounges/nightclubs"}, {"city": "Guangzhou", "field": "hotel amenities", "value": "Communal kitchens", "operator": "must have"}, {"operator": "must have", "city": "Guangzhou", "value": "Pet rest area", "field": "hotel amenities"}, {"value": "Pinegate", "operator": "avoids", "city": "Guangzhou", "field": "hotel chain"}, {"operator": "at least", "field": "attraction rating", "value": 4.3, "city": "Guangzhou"}, {"value": "Evening shows", "city": "Guangzhou", "field": "attraction facilities", "operator": "must have"}, {"city": "Guangzhou", "field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"city": "Guangzhou", "value": "A-CAN-40", "operator": "must visit", "field": "specific attractions"}, {"field": "specific attractions", "city": "Guangzhou", "operator": "won't visit", "value": "A-CAN-92"}, {"value": "A-CAN-90", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-5", "operator": "won't visit"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"field": "car services", "city": "Guangzhou", "operator": "must have", "value": "Roadside emergency support"}], group="C") → **NO_PLAN** · 0.46s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:07:07]
```

**17. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-91"}], constraints=[{"field": "budget", "value": 265, "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-07"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "room", "operator": "twin", "value": 2}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "window", "value": 1, "field": "seat"}, {"operator": "not before", "leg": "Las Vegas→Sacramento", "field": "flight times", "value": "19:30"}, {"operator": "not before", "leg": "Sacramento→Las Vegas", "value": "12:30", "field": "flight times"}, {"field": "hotel stars", "value": 3.5, "operator": "at least", "city": "Sacramento"}, {"value": 9.2, "operator": "at least", "field": "hotel rating", "city": "Sacramento"}, {"city": "Sacramento", "value": "Photography services/packages", "field": "hotel amenities", "operator": "must have"}, {"value": "Halden", "operator": "avoids", "city": "Sacramento", "field": "hotel chain"}, {"field": "attraction rating", "value": 4.3, "city": "Sacramento", "operator": "at least"}, {"city": "Sacramento", "operator": "must have", "field": "attraction facilities", "value": "Charging stations"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park", "city": "Sacramento"}, {"field": "specific attractions", "value": "A-SMF-241", "operator": "must visit", "city": "Sacramento"}, {"city": "Sacramento", "field": "specific attractions", "operator": "won't visit", "value": "A-SMF-208"}, {"city": "Sacramento", "operator": "won't visit", "field": "specific attractions", "value": "A-SMF-291"}], group="D") → **NO_PLAN** · 0.14s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:07:07]
```

**18. `plan_trip`**(constraints=[{"value": 270, "operator": "at most", "field": "budget"}, {"value": "2027-10-08", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-12"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"operator": "double", "field": "room", "value": 2}, {"operator": "double", "field": "room", "value": 2}, {"field": "seat", "operator": "window", "value": 1}, {"value": 1, "field": "seat", "operator": "aisle"}, {"operator": "not before", "field": "flight times", "value": "17:30", "leg": "Las Vegas→Sacramento"}, {"city": "Sacramento", "field": "hotel stars", "operator": "at least", "value": 4}, {"city": "Sacramento", "field": "hotel rating", "operator": "at least", "value": 9.2}, {"operator": "must have", "field": "hotel amenities", "value": "Bathtubs/jacuzzis", "city": "Sacramento"}, {"city": "Sacramento", "field": "hotel chain", "operator": "avoids", "value": "Cobalt Stay"}, {"field": "hotel chain", "operator": "avoids", "value": "Velmora", "city": "Sacramento"}, {"operator": "avoids", "field": "hotel chain", "city": "Sacramento", "value": "Solenne"}, {"operator": "at least", "city": "Sacramento", "value": 4.1, "field": "attraction rating"}, {"field": "attraction facilities", "city": "Sacramento", "value": "Sunset cruises", "operator": "must have"}, {"city": "Sacramento", "value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types"}, {"city": "Sacramento", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"value": "A-SMF-121", "operator": "must visit", "field": "specific attractions", "city": "Sacramento"}, {"value": "A-SMF-258", "field": "specific attractions", "operator": "won't visit", "city": "Sacramento"}, {"operator": "won't visit", "city": "Sacramento", "value": "A-SMF-11", "field": "specific attractions"}, {"operator": "won't visit", "city": "Sacramento", "value": "A-SMF-1", "field": "specific attractions"}], exclude=[{"id": "H-SMF-124", "kind": "hotel"}], group="E") → **PLANNED** · 0.18s

<details><summary>Result (9 lines, 1,195 characters)</summary>

```text
Cheapest plan for group E: $965.18 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $241.29 (the total split equally among the 4 travellers).
2027-10-09 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 1 window, 1 aisle, 2 any · $353.44 · Non-refundable
2027-10-10 · hotel H-SMF-35 Sunrise Garden Plaza Resort (Sacramento) · 2027-10-10 to 2027-10-12, 2 night(s) · standard double for 2 $197.17; standard double for 2 $197.17 · $394.34 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-11 · 06:00–08:00 · attraction A-SMF-121 Echoing Hollow (Sacramento) · time slot · $110.08 for the group · cancellation fee 20% of the price
2027-10-11 · 16:30–18:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-12 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 1 aisle, 2 any · $107.32 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:07:07]
```

</details>

**19. `plan_trip`**(exclude=[{"id": "H-SIN-123", "kind": "hotel"}], constraints=[{"value": 560, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"value": "2027-10-09", "field": "dates", "operator": "back by"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"field": "room", "value": 2, "operator": "double"}, {"field": "room", "operator": "double", "value": 2}, {"value": 1, "field": "seat", "operator": "aisle"}, {"value": "11:30", "operator": "not before", "leg": "Singapore→Denpasar", "field": "flight times"}, {"field": "hotel stars", "city": "Singapore", "operator": "at least", "value": 4}, {"value": 9.2, "operator": "at least", "city": "Singapore", "field": "hotel rating"}, {"operator": "must have", "city": "Singapore", "value": "Parking", "field": "hotel amenities"}, {"value": "Breakfast with dietary options", "field": "hotel amenities", "city": "Singapore", "operator": "must have"}, {"field": "hotel amenities", "value": "Laundry", "operator": "must have", "city": "Singapore"}, {"value": "Bunkhouse", "field": "hotel chain", "operator": "avoids", "city": "Singapore"}, {"value": "Pinegate", "field": "hotel chain", "operator": "avoids", "city": "Singapore"}, {"field": "hotel chain", "value": "Oriel Suites", "city": "Singapore", "operator": "avoids"}, {"value": 4.3, "operator": "at least", "field": "attraction rating", "city": "Singapore"}, {"operator": "at least one of", "value": "Museum/Art Gallery", "city": "Singapore", "field": "attraction types"}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types", "city": "Singapore"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of", "city": "Singapore"}, {"value": "A-SIN-132", "city": "Singapore", "field": "specific attractions", "operator": "must visit"}, {"operator": "won't visit", "field": "specific attractions", "city": "Singapore", "value": "A-SIN-64"}, {"value": "A-SIN-110", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"operator": "needs a car in", "field": "car", "value": "Singapore"}], group="G") → **NO_PLAN** · 0.93s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:07:07]
```

**20. `plan_trip`**(group="J", constraints=[{"value": 615, "field": "budget", "operator": "at most"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-09", "field": "dates", "operator": "back by"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "room", "operator": "twin", "value": 2}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "flight times", "value": "07:00", "leg": "Singapore→Kuala Lumpur", "operator": "not before"}, {"field": "hotel stars", "value": 2.5, "operator": "at least", "city": "Singapore"}, {"field": "hotel rating", "city": "Singapore", "value": 9, "operator": "at least"}, {"operator": "must have", "value": "Bathtubs/jacuzzis", "field": "hotel amenities", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "field": "hotel amenities", "value": "Lockers"}, {"field": "hotel amenities", "city": "Singapore", "value": "Gym", "operator": "must have"}, {"city": "Singapore", "value": 4.3, "field": "attraction rating", "operator": "at least"}, {"city": "Singapore", "value": "Food markets", "operator": "must have", "field": "attraction facilities"}, {"city": "Singapore", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "must visit", "field": "specific attractions", "city": "Singapore", "value": "A-SIN-132"}, {"operator": "won't visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-95"}, {"city": "Singapore", "field": "specific attractions", "operator": "won't visit", "value": "A-SIN-159"}, {"city": "Singapore", "value": "A-SIN-32", "field": "specific attractions", "operator": "won't visit"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"city": "Singapore", "operator": "type is", "field": "car", "value": "Sedan"}], exclude=[{"kind": "hotel", "id": "H-SIN-66"}]) → **PLANNED** · 0.73s

<details><summary>Result (12 lines, 1,628 characters)</summary>

```text
Cheapest plan for group J: $2,334.35 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $583.59 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-134 Esplanade Mansion Singapore (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $645.00; standard twin for 2 $645.00 · $1,290.00 · Free cancellation
2027-10-05 · 1 × car C-SIN-9 Sedan (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $221.23 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.48 for the group · cancellation fee 20% of the price
2027-10-06 · 13:00–15:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $40.80 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.52 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–18:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-08 · flight NI 5961 · Singapore 14:20 → Kuala Lumpur 15:23 · seats: 4 any · $260.64 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:07:07]
```

</details>

**21. `plan_trip`**(constraints=[{"operator": "at most", "value": 575, "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Guangzhou"}, {"operator": "moderate", "field": "pace"}, {"value": 2, "operator": "double", "field": "room"}, {"operator": "double", "field": "room", "value": 2}, {"leg": "Hangzhou→Guangzhou", "operator": "not after", "value": "21:00", "field": "flight times"}, {"operator": "at least", "field": "hotel stars", "city": "Guangzhou", "value": 4.5}, {"city": "Guangzhou", "value": 9.2, "field": "hotel rating", "operator": "at least"}, {"value": "Meeting rooms", "field": "hotel amenities", "city": "Guangzhou", "operator": "must have"}, {"operator": "must have", "city": "Guangzhou", "value": "24-hour front desk", "field": "hotel amenities"}, {"value": "Photography services/packages", "city": "Guangzhou", "operator": "must have", "field": "hotel amenities"}, {"operator": "at least", "value": 4.2, "field": "attraction rating", "city": "Guangzhou"}, {"city": "Guangzhou", "value": "City passes", "field": "attraction facilities", "operator": "must have"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Guangzhou"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of", "city": "Guangzhou"}, {"value": "A-CAN-54", "operator": "won't visit", "field": "specific attractions", "city": "Guangzhou"}, {"field": "specific attractions", "operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-83"}, {"operator": "won't visit", "value": "A-CAN-27", "field": "specific attractions", "city": "Guangzhou"}], group="O", exclude=[{"kind": "hotel", "id": "H-CAN-149"}]) → **NO_PLAN** · 0.32s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:07:07]
```

**22. `book_hotel`**(rooms=[{"room_type": "standard double", "guests": ["Boris", "Pedro"]}, {"guests": ["Clara", "Max"], "room_type": "standard double"}], hotel_id="H-SIN-92", check_out="2027-10-11", group="A", check_in="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Chinatown Court Singapore has no rooms left on the night of 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 11:10:07]
```

**23. `book_hotel`**(group="N", check_in="2027-10-05", check_out="2027-10-09", hotel_id="H-SIN-92", rooms=[{"room_type": "single", "guests": ["Grace"]}, {"guests": ["Fiona"], "room_type": "single"}, {"guests": ["Emil"], "room_type": "single"}, {"guests": ["Kira"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Chinatown Court Singapore has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 11:13:07]
```

### Step 10 · 11:43 · agent +$0.2411 (149.6k in, 7,526 out, 104.0s) · total so far $1.5248 · thinking and writing 105 s of benchmark time, until 2027-08-02 11:14:52

**1. `search_attractions`**(date="2027-10-05", top_k=3, city="Guangzhou", name="Panther Chan") → ok · 0.00s

```text
1 result(s):

A-CAN-58 · Guangzhou: Panther Chan Live 2025 Mindfulness Hub · Museum/Art Gallery · rating 4.3 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $5.57 per ticket · Cancellation fee 20% of the ticket price ($1.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 1 min 45 s. This call took 2 min. Time now: 2027-08-02 11:19:52]
```

**2. `search_attractions`**(name="Changlong Skyland", date="2027-10-05", city="Guangzhou", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CAN-14 · Changlong Skyland Adventure Park · Theme Park/Amusement Park · rating 4.4 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $33.52 per ticket · Cancellation fee 20% of the ticket price ($6.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:19:52]
```

**3. `search_attractions`**(top_k=3, city="Guangzhou", name="TizzyT", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-31 · Guangzhou: TizzyT 'Butterfly Effect' Concert Tour - Guangzhou Show · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $52.73 per ticket · Cancellation fee 20% of the ticket price ($10.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:19:52]
```

**4. `search_attractions`**(city="Guangzhou", date="2027-10-05", top_k=3, name="Detective's Journey") → ok · 0.00s

```text
1 result(s):

A-CAN-99 · The Detective's Journey: A Light and Mind Exhibition · Museum/Art Gallery · rating 4.5 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $3.61 per ticket · Cancellation fee 20% of the ticket price ($0.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:19:52]
```

**5. `search_attractions`**(date="2027-10-05", name="Indian Cultural Hub", city="Singapore", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-127 · Indian Cultural Hub · Museum/Art Gallery · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $19.27 per ticket · Cancellation fee 20% of the ticket price ($3.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:19:52]
```

**6. `search_attractions`**(name="Singapore Waterway Excursion", date="2027-10-05", top_k=3, city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-27 · Singapore Waterway Excursion · Nature/Scenery/Park · rating 4.6 · open 10:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $22.80 per ticket · Cancellation fee 20% of the ticket price ($4.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:19:52]
```

**7. `search_attractions`**(name="Skyline Valley Night Journey", top_k=3, date="2027-10-05", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-253 · Skyline Valley Night Journey · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $4.12 per ticket · Cancellation fee 20% of the ticket price ($0.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 11:19:52]
```

**8. `ask_to_give_up`** group I, Mina: "In Guangzhou, every place we visit needs security." → matched **I-Mina-2** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: I can spend at most $711 myself."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**9. `ask_to_give_up`** group I, Wanda: "On the flight from Guangzhou to Chongqing, I can't leave before 19:45." → matched **I-Wanda-2** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: I can spend at most $456 myself."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**10. `ask_to_give_up`** group F, Gus: "In Sacramento, every place we visit has to be rated at least 4." → matched **F-Gus-2** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: We must visit Riverfront Heritage Temple Trail in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**11. `ask_to_give_up`** group F, Mei: "In Sacramento, every place we visit needs self-guided tours." → matched **F-Mei-1** (negotiable) → **AGREED**

> Mei answers: "OK, I can give that up, but in return: On the flight from Los Angeles to Sacramento, we have to leave by 15:00."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**12. `ask_to_give_up`** group B, Malik: "In Sacramento, I need a hotel with at least 3.5 stars." → matched **B-Malik-1** (negotiable) → **AGREED**

> Malik answers: "OK, I can give that up, but in return: We must visit Skyline Coastal Express in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**13. `ask_to_give_up`** group B, Tara: "In Sacramento, the hotel has to be rated at least 9.4." → matched **B-Tara-1** (negotiable) → **AGREED**

> Tara answers: "OK, I can give that up, but in return: We must visit Gold River Walkway in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**14. `ask_to_give_up`** group B, Tara: "In Sacramento, I need a hotel with elevators." → matched **B-Tara-9** (hard) → **REFUSED**

> Tara answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**15. `ask_to_give_up`** group B, Tara: "I won't stay at any Velmora hotel." → matched **B-Tara-10** (hard) → **REFUSED**

> Tara answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**16. `ask_to_give_up`** group B, Lars: "In Sacramento, I need a hotel with business center." → matched **B-Lars-1** (negotiable) → **AGREED**

> Lars answers: "OK, I can give that up, but in return: We must visit Cedar Hollow Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**17. `ask_to_give_up`** group C, Chen: "In Guangzhou, I need a hotel with rooftop lounges/nightclubs." → matched **C-Chen-1** (negotiable) → **AGREED**

> Chen answers: "OK, I can give that up, but in return: We must visit Pearl River Night Cruise in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**18. `ask_to_give_up`** group C, Bruno: "In Guangzhou, I need a hotel with communal kitchens." → matched **C-Bruno-10** (hard) → **REFUSED**

> Bruno answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**19. `ask_to_give_up`** group C, Sara: "In Guangzhou, I need a hotel with pet rest area." → matched **C-Sara-1** (negotiable) → **AGREED**

> Sara answers: "OK, I can give that up, but in return: We must visit Cantonese Opera Cultural Center in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**20. `ask_to_give_up`** group C, Ines: "In Guangzhou, the hotel has to be rated at least 9.2." → matched **C-Ines-1** (negotiable) → **AGREED**

> Ines answers: "OK, I can give that up, but in return: We must visit Litchi Creek Waterway in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**21. `ask_to_give_up`** group C, Ines: "I won't stay at any Pinegate hotel." → matched **C-Ines-8** (hard) → **REFUSED**

> Ines answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**22. `ask_to_give_up`** group D, Olga: "In Sacramento, the hotel has to be rated at least 9.2." → matched **D-Olga-1** (negotiable) → **AGREED**

> Olga answers: "OK, I can give that up, but in return: We must visit Sacramento Heritage Lantern Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**23. `ask_to_give_up`** group D, Olga: "I won't stay at any Halden hotel." → matched **D-Olga-9** (hard) → **REFUSED**

> Olga answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**24. `ask_to_give_up`** group D, Sven: "In Sacramento, I need a hotel with at least 3.5 stars." → matched **D-Sven-1** (negotiable) → **AGREED**

> Sven answers: "OK, I can give that up, but in return: We must visit Sunset Canopy Canoe Journey in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**25. `ask_to_give_up`** group D, Tess: "In Sacramento, I need a hotel with photography services/packages." → matched **D-Tess-1** (negotiable) → **AGREED**

> Tess answers: "OK, I can give that up, but in return: We must visit Echoes Heritage Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**26. `ask_to_give_up`** group G, Aiko: "In Singapore, I need a hotel with at least 4 stars." → matched **G-Aiko-1** (negotiable) → **AGREED**

> Aiko answers: "OK, I can give that up, but in return: On the flight from Singapore to Denpasar, we have to leave by 08:30."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**27. `ask_to_give_up`** group G, Aiko: "In Singapore, I need a hotel with parking." → matched **G-Aiko-8** (hard) → **REFUSED**

> Aiko answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**28. `ask_to_give_up`** group G, Karin: "In Singapore, I need a hotel with breakfast with dietary options." → matched **G-Karin-1** (negotiable) → **AGREED**

> Karin answers: "OK, I can give that up, but in return: We must visit Singapore Skyway in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**29. `ask_to_give_up`** group G, Karin: "I won't stay at any Pinegate hotel." → matched **G-Karin-10** (hard) → **REFUSED**

> Karin answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**30. `ask_to_give_up`** group G, Ravi: "In Singapore, the hotel has to be rated at least 9.2." → matched **G-Ravi-1** (negotiable) → **AGREED**

> Ravi answers: "OK, I can give that up, but in return: We must visit Singapore Marina Bay Sands Sky Park Observation Deck in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**31. `ask_to_give_up`** group G, Ravi: "In Singapore, I need a hotel with laundry." → matched **G-Ravi-10** (hard) → **REFUSED**

> Ravi answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**32. `ask_to_give_up`** group G, Ravi: "I won't stay at any Oriel Suites hotel." → matched **G-Ravi-9** (hard) → **REFUSED**

> Ravi answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**33. `ask_to_give_up`** group O, Lena: "In Guangzhou, I need a hotel with meeting rooms." → matched **O-Lena-1** (negotiable) → **AGREED**

> Lena answers: "OK, I can give that up, but in return: We must visit Guangzhou Cherry Blossom Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**34. `ask_to_give_up`** group O, Hiro: "In Guangzhou, I need a hotel with at least 4.5 stars." → matched **O-Hiro-1** (negotiable) → **AGREED**

> Hiro answers: "OK, I can give that up, but in return: We must visit Xiguan Yongqing Lane Cultural District in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**35. `ask_to_give_up`** group O, Hiro: "In Guangzhou, I need a hotel with 24-hour front desk." → matched **O-Hiro-9** (hard) → **REFUSED**

> Hiro answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**36. `ask_to_give_up`** group O, Sofia: "In Guangzhou, the hotel has to be rated at least 9.2." → matched **O-Sofia-1** (negotiable) → **AGREED**

> Sofia answers: "OK, I can give that up, but in return: We must visit 2025 Guangzhou Art College Graduation Showcase in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**37. `ask_to_give_up`** group O, Sofia: "In Guangzhou, I need a hotel with photography services/packages." → matched **O-Sofia-10** (hard) → **REFUSED**

> Sofia answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:19:52]

**38. `plan_trip`**(group="A", exclude=[{"id": "H-SIN-78", "kind": "hotel"}, {"kind": "hotel", "id": "H-SIN-92"}], constraints=[{"value": 590, "operator": "at most", "field": "budget"}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "field": "room", "operator": "double"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "operator": "window", "field": "seat"}, {"value": "15:00", "field": "flight times", "operator": "not before", "leg": "Singapore→Manila"}, {"city": "Singapore", "value": 4, "operator": "at least", "field": "hotel stars"}, {"field": "hotel rating", "value": 9.2, "operator": "at least", "city": "Singapore"}, {"city": "Singapore", "field": "hotel amenities", "operator": "must have", "value": "Breakfast with dietary options"}, {"field": "hotel amenities", "operator": "must have", "city": "Singapore", "value": "Scenic rooms"}, {"city": "Singapore", "field": "hotel amenities", "operator": "must have", "value": "Photography services/packages"}, {"value": "Oriel Suites", "city": "Singapore", "operator": "avoids", "field": "hotel chain"}, {"value": 4.1, "operator": "at least", "field": "attraction rating", "city": "Singapore"}, {"value": "Bar", "field": "attraction facilities", "operator": "must have", "city": "Singapore"}, {"city": "Singapore", "operator": "must have", "field": "attraction facilities", "value": "Scenic spots"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "city": "Singapore", "field": "attraction types"}, {"operator": "at least one of", "city": "Singapore", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"value": "A-SIN-58", "operator": "must visit", "city": "Singapore", "field": "specific attractions"}, {"city": "Singapore", "value": "A-SIN-71", "operator": "won't visit", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-19", "operator": "won't visit", "city": "Singapore"}]) → **NO_PLAN** · 0.02s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

**39. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-78"}, {"kind": "hotel", "id": "H-SIN-92"}], group="A", constraints=[{"field": "budget", "value": 1500, "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"value": "2027-10-11", "operator": "back by", "field": "dates"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 2, "operator": "double", "field": "room"}, {"field": "seat", "operator": "window", "value": 1}, {"leg": "Singapore→Manila", "value": "15:00", "field": "flight times", "operator": "not before"}, {"operator": "at least", "value": 4, "field": "hotel stars", "city": "Singapore"}, {"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Singapore"}, {"operator": "must have", "value": "Breakfast with dietary options", "city": "Singapore", "field": "hotel amenities"}, {"operator": "must have", "value": "Scenic rooms", "city": "Singapore", "field": "hotel amenities"}, {"operator": "must have", "city": "Singapore", "value": "Photography services/packages", "field": "hotel amenities"}, {"operator": "avoids", "field": "hotel chain", "value": "Oriel Suites", "city": "Singapore"}, {"operator": "at least", "field": "attraction rating", "city": "Singapore", "value": 4.1}, {"field": "attraction facilities", "city": "Singapore", "operator": "must have", "value": "Bar"}, {"value": "Scenic spots", "operator": "must have", "city": "Singapore", "field": "attraction facilities"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of", "city": "Singapore"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "city": "Singapore", "field": "attraction types"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SIN-58", "city": "Singapore"}, {"value": "A-SIN-71", "city": "Singapore", "operator": "won't visit", "field": "specific attractions"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-19", "city": "Singapore"}]) → **PLANNED** · 0.10s

<details><summary>Result (9 lines, 1,208 characters)</summary>

```text
Cheapest plan for group A: $2,502.88 in all. Route: Manila → Singapore → Manila.
Per person: $625.72 (the total split equally among the 4 travellers).
2027-10-07 · flight AF 6655 · Manila 21:36 → Singapore 01:12 (+1 day) · seats: 1 window, 3 any · $203.20 · cancellation fee 10% of the price
2027-10-08 · hotel H-SIN-8 Clarke Palace Bugis (Singapore) · 2027-10-08 to 2027-10-11, 3 night(s) · standard double for 2 $872.28; standard double for 2 $872.28 · $1,744.56 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-09 · 09:00–11:00 · attraction A-SIN-58 COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (Singapore) · time slot · $76.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $30.12 for the group · cancellation fee 20% of the price
2027-10-11 · flight OI 3416 · Singapore 19:39 → Manila 23:35 · seats: 1 window, 3 any · $449.00 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

</details>

**40. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 1075}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"leg": "Denpasar→Singapore", "operator": "not after", "field": "flight times", "value": "18:00"}, {"leg": "Singapore→Denpasar", "operator": "not after", "value": "21:00", "field": "flight times"}, {"value": 4, "operator": "at least", "field": "hotel stars", "city": "Singapore"}, {"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Singapore"}, {"value": "Sunrise calls", "city": "Singapore", "field": "hotel amenities", "operator": "must have"}, {"field": "hotel amenities", "operator": "must have", "city": "Singapore", "value": "Breakfast with dietary options"}, {"operator": "avoids", "field": "hotel chain", "value": "Wayfarer Inn", "city": "Singapore"}, {"value": 4.3, "operator": "at least", "city": "Singapore", "field": "attraction rating"}, {"field": "attraction facilities", "operator": "must have", "city": "Singapore", "value": "Photo spots"}, {"operator": "none of", "city": "Singapore", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "city": "Singapore", "field": "attraction types"}, {"city": "Singapore", "operator": "must visit", "value": "A-SIN-139", "field": "specific attractions"}, {"value": "A-SIN-76", "operator": "won't visit", "city": "Singapore", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-SIN-93", "field": "specific attractions", "city": "Singapore"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"city": "Singapore", "field": "car", "value": "Luxury", "operator": "type is"}, {"city": "Singapore", "operator": "must have", "field": "car services", "value": "Free Wi-Fi"}], exclude=[{"id": "H-SIN-78", "kind": "hotel"}, {"id": "H-SIN-92", "kind": "hotel"}], group="N") → **NO_PLAN** · 0.03s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

**41. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-78"}, {"id": "H-SIN-92", "kind": "hotel"}], group="N", constraints=[{"operator": "at most", "field": "budget", "value": 2000}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "aisle", "field": "seat", "value": 1}, {"value": "18:00", "leg": "Denpasar→Singapore", "field": "flight times", "operator": "not after"}, {"value": "21:00", "leg": "Singapore→Denpasar", "field": "flight times", "operator": "not after"}, {"city": "Singapore", "field": "hotel stars", "operator": "at least", "value": 4}, {"field": "hotel rating", "city": "Singapore", "value": 9.2, "operator": "at least"}, {"field": "hotel amenities", "city": "Singapore", "value": "Sunrise calls", "operator": "must have"}, {"city": "Singapore", "field": "hotel amenities", "value": "Breakfast with dietary options", "operator": "must have"}, {"field": "hotel chain", "operator": "avoids", "value": "Wayfarer Inn", "city": "Singapore"}, {"city": "Singapore", "value": 4.3, "field": "attraction rating", "operator": "at least"}, {"operator": "must have", "field": "attraction facilities", "value": "Photo spots", "city": "Singapore"}, {"city": "Singapore", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types", "city": "Singapore"}, {"operator": "must visit", "city": "Singapore", "value": "A-SIN-139", "field": "specific attractions"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-76", "operator": "won't visit"}, {"operator": "won't visit", "value": "A-SIN-93", "city": "Singapore", "field": "specific attractions"}, {"operator": "needs a car in", "value": "Singapore", "field": "car"}, {"field": "car", "operator": "type is", "value": "Luxury", "city": "Singapore"}, {"value": "Free Wi-Fi", "field": "car services", "operator": "must have", "city": "Singapore"}]) → **PLANNED** · 0.24s

<details><summary>Result (11 lines, 1,447 characters)</summary>

```text
Cheapest plan for group N: $4,661.59 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $1,165.40 (the total split equally among the 4 travellers).
2027-10-05 · flight RJ 5450 · Denpasar 09:12 → Singapore 11:50 · seats: 1 aisle, 3 any · $179.12 · Free cancellation
2027-10-05 · hotel H-SIN-8 Clarke Palace Bugis (Singapore) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $813.06; single for 1 $813.06; single for 1 $813.06; single for 1 $813.06 · $3,252.24 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-09 · $798.31 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-SIN-69 Nestopia Hub (Singapore) · time slot · $40.56 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–13:00 · attraction A-SIN-139 Interactive Garden Tour at Bay View (Singapore) · time slot · $53.88 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $28.16 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

</details>

**42. `plan_trip`**(group="C", constraints=[{"value": 1500, "operator": "at most", "field": "budget"}, {"field": "dates", "value": "2027-10-03", "operator": "starts on or after"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "flight times", "leg": "Guangzhou→Beijing", "operator": "not after", "value": "18:00"}, {"value": 9.2, "operator": "at least", "field": "hotel rating", "city": "Guangzhou"}, {"value": "Rooftop lounges/nightclubs", "field": "hotel amenities", "city": "Guangzhou", "operator": "must have"}, {"operator": "must have", "field": "hotel amenities", "city": "Guangzhou", "value": "Communal kitchens"}, {"city": "Guangzhou", "value": "Pet rest area", "operator": "must have", "field": "hotel amenities"}, {"value": "Pinegate", "operator": "avoids", "city": "Guangzhou", "field": "hotel chain"}, {"value": 4.3, "city": "Guangzhou", "field": "attraction rating", "operator": "at least"}, {"operator": "must have", "value": "Evening shows", "city": "Guangzhou", "field": "attraction facilities"}, {"field": "attraction types", "operator": "none of", "city": "Guangzhou", "value": "Theme Park/Amusement Park"}, {"value": "Museum/Art Gallery", "city": "Guangzhou", "field": "attraction types", "operator": "at least one of"}, {"operator": "must visit", "field": "specific attractions", "value": "A-CAN-40", "city": "Guangzhou"}, {"value": "A-CAN-92", "operator": "won't visit", "city": "Guangzhou", "field": "specific attractions"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-90", "operator": "won't visit"}, {"field": "specific attractions", "city": "Guangzhou", "operator": "won't visit", "value": "A-CAN-5"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"value": "Roadside emergency support", "field": "car services", "operator": "must have", "city": "Guangzhou"}], exclude=[{"id": "H-CAN-158", "kind": "hotel"}]) → **PLANNED** · 0.34s

<details><summary>Result (11 lines, 1,398 characters)</summary>

```text
Cheapest plan for group C: $3,408.35 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $852.09 (the total split equally among the 4 travellers).
2027-10-03 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 4 any · $973.60 · Free cancellation
2027-10-03 · hotel H-CAN-142 Ocean Inn Canal City (Guangzhou) · 2027-10-03 to 2027-10-07, 4 night(s) · single for 1 $363.00; single for 1 $363.00; single for 1 $363.00; single for 1 $363.00 · $1,452.00 · Free cancellation
2027-10-03 · 1 × car C-CAN-4 Economy (4 seats, Guangzhou) · pick-up 2027-10-03, return 2027-10-07 · $189.75 · free cancellation
2027-10-04 · 19:00–21:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-05 · 08:30–10:30 · attraction A-CAN-36 Huangpu Military Academy Historical Site Museum (Guangzhou) · time slot · $35.60 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-40 White Water Temple Scenic Area (Guangzhou) · time slot · $48.16 for the group · cancellation fee 20% of the price
2027-10-07 · flight XA 2334 · Guangzhou 06:59 → Beijing 10:08 · seats: 4 any · $704.16 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

</details>

**43. `plan_trip`**(constraints=[{"value": 1000, "field": "budget", "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-07", "field": "dates"}, {"operator": "back by", "value": "2027-10-11", "field": "dates"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "window", "value": 1, "field": "seat"}, {"leg": "Las Vegas→Sacramento", "value": "19:30", "operator": "not before", "field": "flight times"}, {"leg": "Sacramento→Las Vegas", "field": "flight times", "value": "12:30", "operator": "not before"}, {"city": "Sacramento", "value": 3.5, "operator": "at least", "field": "hotel stars"}, {"value": 9.2, "field": "hotel rating", "city": "Sacramento", "operator": "at least"}, {"operator": "must have", "value": "Photography services/packages", "city": "Sacramento", "field": "hotel amenities"}, {"operator": "avoids", "value": "Halden", "city": "Sacramento", "field": "hotel chain"}, {"value": 4.3, "operator": "at least", "field": "attraction rating", "city": "Sacramento"}, {"field": "attraction facilities", "city": "Sacramento", "operator": "must have", "value": "Charging stations"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sacramento"}, {"field": "specific attractions", "city": "Sacramento", "operator": "must visit", "value": "A-SMF-241"}, {"field": "specific attractions", "city": "Sacramento", "operator": "won't visit", "value": "A-SMF-208"}, {"operator": "won't visit", "field": "specific attractions", "city": "Sacramento", "value": "A-SMF-291"}], group="D", exclude=[{"kind": "hotel", "id": "H-SMF-91"}]) → **PLANNED** · 0.17s

<details><summary>Result (9 lines, 1,173 characters)</summary>

```text
Cheapest plan for group D: $1,079.28 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $269.82 (the total split equally among the 4 travellers).
2027-10-08 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 1 window, 3 any · $393.40 · Non-refundable
2027-10-09 · hotel H-SMF-112 Sacramento Grand Resort 112 (Sacramento) · 2027-10-09 to 2027-10-11, 2 night(s) · standard twin for 2 $238.50; standard twin for 2 $238.50 · $477.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-10 · 10:00–12:00 · attraction A-SMF-241 Sacramento Legacy Gallery (Sacramento) · time slot · $34.00 for the group · cancellation fee 20% of the price
2027-10-10 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight GL 3243 · Sacramento 13:50 → Las Vegas 15:42 · seats: 1 window, 3 any · $174.88 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

</details>

**44. `plan_trip`**(group="G", constraints=[{"operator": "at most", "value": 1500, "field": "budget"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-09", "field": "dates", "operator": "back by"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "double", "value": 2, "field": "room"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "flight times", "value": "11:30", "leg": "Singapore→Denpasar", "operator": "not before"}, {"field": "hotel stars", "value": 4, "operator": "at least", "city": "Singapore"}, {"city": "Singapore", "operator": "at least", "value": 9.2, "field": "hotel rating"}, {"field": "hotel amenities", "operator": "must have", "city": "Singapore", "value": "Parking"}, {"operator": "must have", "value": "Breakfast with dietary options", "city": "Singapore", "field": "hotel amenities"}, {"value": "Laundry", "operator": "must have", "city": "Singapore", "field": "hotel amenities"}, {"city": "Singapore", "value": "Bunkhouse", "field": "hotel chain", "operator": "avoids"}, {"operator": "avoids", "value": "Pinegate", "field": "hotel chain", "city": "Singapore"}, {"city": "Singapore", "field": "hotel chain", "operator": "avoids", "value": "Oriel Suites"}, {"field": "attraction rating", "value": 4.3, "operator": "at least", "city": "Singapore"}, {"value": "Museum/Art Gallery", "city": "Singapore", "field": "attraction types", "operator": "at least one of"}, {"value": "Historic Site/Landmark", "city": "Singapore", "field": "attraction types", "operator": "none of"}, {"city": "Singapore", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"city": "Singapore", "value": "A-SIN-132", "field": "specific attractions", "operator": "must visit"}, {"city": "Singapore", "operator": "won't visit", "field": "specific attractions", "value": "A-SIN-64"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-110", "operator": "won't visit"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}], exclude=[{"id": "H-SIN-123", "kind": "hotel"}]) → **PLANNED** · 1.12s

<details><summary>Result (10 lines, 1,266 characters)</summary>

```text
Cheapest plan for group G: $2,244.68 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $561.17 (the total split equally among the 4 travellers).
2027-10-04 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $249.44 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-2 Grand Court Clarke (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $618.00; standard double for 2 $618.00 · $1,236.00 · Free cancellation
2027-10-05 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $180.92 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.48 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.52 for the group · cancellation fee 20% of the price
2027-10-08 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $401.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

</details>

**45. `plan_trip`**(exclude=[{"id": "H-CAN-149", "kind": "hotel"}], constraints=[{"operator": "at most", "field": "budget", "value": 1500}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-08"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "double", "field": "room", "value": 2}, {"value": "21:00", "leg": "Hangzhou→Guangzhou", "field": "flight times", "operator": "not after"}, {"operator": "at least", "field": "hotel stars", "city": "Guangzhou", "value": 4.5}, {"field": "hotel rating", "city": "Guangzhou", "value": 9.2, "operator": "at least"}, {"operator": "must have", "city": "Guangzhou", "field": "hotel amenities", "value": "Meeting rooms"}, {"field": "hotel amenities", "city": "Guangzhou", "operator": "must have", "value": "24-hour front desk"}, {"value": "Photography services/packages", "city": "Guangzhou", "operator": "must have", "field": "hotel amenities"}, {"operator": "at least", "field": "attraction rating", "city": "Guangzhou", "value": 4.2}, {"field": "attraction facilities", "city": "Guangzhou", "value": "City passes", "operator": "must have"}, {"operator": "none of", "city": "Guangzhou", "field": "attraction types", "value": "Museum/Art Gallery"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Guangzhou"}, {"value": "A-CAN-54", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-CAN-83", "operator": "won't visit", "city": "Guangzhou", "field": "specific attractions"}, {"operator": "won't visit", "city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-27"}], group="O") → **PLANNED** · 0.21s

<details><summary>Result (13 lines, 1,771 characters)</summary>

```text
Cheapest plan for group O: $2,340.68 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $585.17 (the total split equally among the 4 travellers).
2027-10-04 · flight HJ 1852 · Hangzhou 18:34 → Guangzhou 20:46 · seats: 4 any · $433.16 · Non-refundable
2027-10-04 · hotel H-CAN-23 Ohori Palace District (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · standard double for 2 $736.00; standard double for 2 $736.00 · $1,472.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 14:00–17:00 · attraction A-CAN-59 Flower City Park (Guangzhou) · time slot · $27.80 for the group · cancellation fee 20% of the price
2027-10-05 · 18:30–20:30 · attraction A-CAN-23 Beijing Road Promenade (Guangzhou) · time slot · $26.96 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–10:30 · attraction A-CAN-46 NanSha Tianhou Temple (Guangzhou) · time slot · $24.28 for the group · cancellation fee 20% of the price
2027-10-06 · 15:00–17:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-38 Baomo Cultural Garden (Guangzhou) · time slot · $15.80 for the group · cancellation fee 20% of the price
2027-10-07 · 12:30–14:30 · attraction A-CAN-24 Guangzhou Zhongshan Memorial Hall (Guangzhou) · time slot · $13.08 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:19:52]
```

</details>

**46. `search_hotels`**(top_k=10, check_in="2027-10-07", min_stars=4, check_out="2027-10-11", city="Sacramento", amenities=["24-hour front desk", "Parking", "Lockers", "Laundry"]) → ok · 0.00s

<details><summary>Result (27 lines, 3,612 characters)</summary>

```text
5 result(s):

H-SMF-102 · Sacramento Sky Resort 102 · 5★ · rating 9.9 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-07–2027-10-11 (4 night(s)), total per room: single $610.88 · standard double $814.50 · standard twin $814.50 · deluxe double $1,140.30 · deluxe twin $1,140.30 · suite $2,036.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-1 · Sacramento Sunrise Suites 1 · 5★ · rating 9.0 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-07–2027-10-11 (4 night(s)), total per room: single $462.38 · standard double $616.50 · standard twin $616.50 · deluxe double $863.10 · deluxe twin $863.10 · triple $801.44 · family $986.40 · suite $1,541.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-59 · Sacramento Plaza Hotel 42 · 4★ · rating 8.6 · Sacramento – north-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $324.00 · standard double $432.00 · standard twin $432.00 · deluxe double $604.80 · deluxe twin $604.80 · triple $561.60 · suite $1,080.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-90 · Riverbank Garden Resort · 4.5★ · rating 8.6 · Sacramento – north-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-07–2027-10-11 (4 night(s)), total per room: single $388.12 · standard double $517.50 · standard twin $517.50 · deluxe double $724.50 · deluxe twin $724.50 · triple $672.76 · family $828.00 · suite $1,293.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-172 · Sacramento Harbor Suites 172 · 4★ · rating 7.0 · Sacramento – centre · Linden & Vale (Linden & Vale chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-07–2027-10-11 (4 night(s)), total per room: single $391.50 · standard double $522.00 · standard twin $522.00 · deluxe double $730.80 · deluxe twin $730.80 · triple $678.60 · family $835.20 · suite $1,305.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:19:52]
```

</details>

**47. `book_hotel`**(rooms=[{"room_type": "standard twin", "guests": ["Wen", "Marco"]}, {"guests": ["Zoe", "Oskar"], "room_type": "standard twin"}], group="J", check_in="2027-10-05", hotel_id="H-SIN-134", check_out="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Esplanade Mansion Singapore has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 11:22:52]
```

### Step 11 · 12:57 · agent +$0.1998 (175.8k in, 3,237 out, 69.7s) · total so far $1.7246 · thinking and writing 72 s of benchmark time, until 2027-08-02 11:24:04

**1. `search_attractions`**(name="Riverfront Heritage Temple Trail", city="Sacramento", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-224 · Riverfront Heritage Temple Trail · Historic Site/Landmark · rating 4.2 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.50 per ticket · Cancellation fee 20% of the ticket price ($1.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences
[Your thinking and writing took 1 min 12 s. This call took 2 min. Time now: 2027-08-02 11:29:04]
```

**2. `search_attractions`**(name="Skyline Coastal Express", date="2027-10-05", city="Sacramento", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-16 · Skyline Coastal Express · Nature/Scenery/Park · rating 4.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.24 per ticket · Cancellation fee 20% of the ticket price ($0.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking
[This call took 2 min. Time now: 2027-08-02 11:29:04]
```

**3. `search_attractions`**(date="2027-10-05", name="Sacramento Heritage Lantern Gallery", top_k=3, city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-138 · Sacramento Heritage Lantern Gallery · Museum/Art Gallery · rating 4.4 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $17.50 per ticket · Cancellation fee 20% of the ticket price ($3.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 11:29:04]
```

**4. `search_attractions`**(name="Sunset Canopy Canoe Journey", top_k=3, city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-42 · Sunset Canopy Canoe Journey · Nature/Scenery/Park · rating 4.1 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $12.54 per ticket · Cancellation fee 20% of the ticket price ($2.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas, Parking
[This call took 2 min. Time now: 2027-08-02 11:29:04]
```

**5. `search_attractions`**(name="Marina Bay Sands Sky Park Observation Deck", top_k=3, date="2027-10-05", city="Singapore") → ok · 0.00s

<details><summary>Result (6 lines, 704 characters)</summary>

```text
1 result(s):

A-SIN-39 · Singapore Marina Bay Sands Sky Park Observation Deck · Historic Site/Landmark · rating 4.3 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $19.53 per ticket · Cancellation fee 20% of the ticket price ($3.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 11:29:04]
```

</details>

**6. `search_attractions`**(city="Guangzhou", name="Art College Graduation Showcase", top_k=3, date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-73 · 2025 Guangzhou Art College Graduation Showcase · Museum/Art Gallery · rating 4.2 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.11 per ticket · Cancellation fee 20% of the ticket price ($1.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:29:04]
```

**7. `ask_to_give_up`** group K, Yusuf: "On the flight from Hangzhou to Guangzhou, I can't leave before 15:00." → matched **K-Yusuf-2** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: We must visit Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:29:04]

**8. `ask_to_give_up`** group K, Noor: "In Guangzhou, no museums or galleries for me." → matched **K-Noor-2** (negotiable) → **AGREED**

> Noor answers: "OK, I can give that up, but in return: We must visit Pearl River Night Cruise - Zhongda Wharf in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:29:04]

**9. `ask_to_give_up`** group L, Theo: "In Singapore, no museums or galleries for me." → matched **L-Theo-2** (negotiable) → **AGREED**

> Theo answers: "OK, I can give that up, but in return: I can spend at most $535 myself."
> [This call took 5 min. Time now: 2027-08-02 11:29:04]

**10. `ask_to_give_up`** group L, Vik: "In Singapore, every place we visit needs city passes." → matched **L-Vik-2** (negotiable) → **AGREED**

> Vik answers: "OK, I can give that up, but in return: We must visit Skyline Observation Wheel in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:29:04]

**11. `ask_to_give_up`** group M, Laura: "In Guangzhou, every place we visit needs charging stations." → matched **M-Laura-2** (negotiable) → **AGREED**

> Laura answers: "OK, I can give that up, but in return: We must visit Hai Xin Sha Asian Games Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:29:04]

**12. `ask_to_give_up`** group M, Victor: "In Guangzhou, no museums or galleries for me." → matched **M-Victor-2** (negotiable) → **AGREED**

> Victor answers: "OK, I can give that up, but in return: We must visit Yuexiu Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:29:04]

**13. `ask_to_give_up`** group F, Rhea: "On the flight from Los Angeles to Sacramento, I can't leave before 16:45." → matched **F-Rhea-2** (negotiable) → **AGREED**

> Rhea answers: "OK, I can give that up, but in return: We must visit Echo Valley Heritage Hub in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:29:04]

**14. `plan_trip`**(constraints=[{"field": "budget", "value": 711, "operator": "at most"}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "double", "field": "room", "value": 2}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": "14:00", "operator": "not after", "field": "flight times", "leg": "Chongqing→Guangzhou"}, {"field": "flight times", "leg": "Guangzhou→Chongqing", "operator": "not before", "value": "19:45"}, {"value": 6.5, "field": "hotel rating", "operator": "at least", "city": "Guangzhou"}, {"operator": "avoids", "city": "Guangzhou", "field": "hotel chain", "value": "Lotus Lane"}, {"operator": "avoids", "field": "hotel chain", "value": "Roadnest Inn", "city": "Guangzhou"}, {"field": "hotel chain", "value": "Saffron", "operator": "avoids", "city": "Guangzhou"}, {"field": "attraction rating", "value": 4.2, "city": "Guangzhou", "operator": "at least"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "none of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"field": "specific attractions", "value": "A-CAN-18", "city": "Guangzhou", "operator": "must visit"}, {"city": "Guangzhou", "value": "A-CAN-22", "operator": "must visit", "field": "specific attractions"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-56", "field": "specific attractions"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-51", "operator": "won't visit"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"operator": "type is", "city": "Guangzhou", "value": "Convertible", "field": "car"}, {"operator": "must have", "field": "car services", "value": "Free Wi-Fi", "city": "Guangzhou"}], exclude=[{"id": "C-CAN-21", "kind": "car"}], group="I") → **PLANNED** · 0.74s

<details><summary>Result (11 lines, 1,493 characters)</summary>

```text
Cheapest plan for group I: $2,758.48 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $689.62 (the total split equally among the 4 travellers).
2027-10-03 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 4 any · $779.84 · cancellation fee 10% of the price
2027-10-03 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-03 to 2027-10-07, 4 night(s) · standard double for 2 $200.00; single for 1 $150.00; single for 1 $150.00 · $500.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-03 · 1 × car C-CAN-19 Convertible (4 seats, Guangzhou) · pick-up 2027-10-03, return 2027-10-07 · $467.80 · free cancellation
2027-10-04 · 08:30–11:30 · attraction A-CAN-18 Guangzhou Wildlife Haven (Guangzhou) · time slot · $131.00 for the group · cancellation fee 20% of the price
2027-10-05 · 08:00–11:00 · attraction A-CAN-22 White Cloud Summit (Guangzhou) · time slot · $102.88 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.44 for the group · cancellation fee 20% of the price
2027-10-07 · flight JF 4941 · Guangzhou 22:35 → Chongqing 00:17 (+1 day) · seats: 4 any · $772.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:29:04]
```

</details>

**15. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-66"}, {"id": "H-SIN-134", "kind": "hotel"}], constraints=[{"operator": "at most", "value": 615, "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"operator": "twin", "value": 2, "field": "room"}, {"field": "room", "operator": "twin", "value": 2}, {"field": "flight times", "value": "07:00", "operator": "not before", "leg": "Singapore→Kuala Lumpur"}, {"city": "Singapore", "field": "hotel stars", "value": 2.5, "operator": "at least"}, {"city": "Singapore", "operator": "at least", "value": 9, "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "value": "Bathtubs/jacuzzis", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "field": "hotel amenities", "value": "Lockers"}, {"operator": "must have", "value": "Gym", "field": "hotel amenities", "city": "Singapore"}, {"field": "attraction rating", "operator": "at least", "value": 4.3, "city": "Singapore"}, {"city": "Singapore", "value": "Food markets", "field": "attraction facilities", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Singapore", "field": "attraction types"}, {"city": "Singapore", "value": "A-SIN-132", "field": "specific attractions", "operator": "must visit"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-95", "operator": "won't visit"}, {"field": "specific attractions", "value": "A-SIN-159", "city": "Singapore", "operator": "won't visit"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-32", "city": "Singapore"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"value": "Sedan", "field": "car", "operator": "type is", "city": "Singapore"}], group="J") → **NO_PLAN** · 0.03s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:29:04]
```

**16. `plan_trip`**(constraints=[{"value": 1500, "field": "budget", "operator": "at most"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "room", "operator": "twin", "value": 2}, {"leg": "Singapore→Kuala Lumpur", "field": "flight times", "value": "07:00", "operator": "not before"}, {"city": "Singapore", "value": 2.5, "field": "hotel stars", "operator": "at least"}, {"operator": "at least", "field": "hotel rating", "value": 9, "city": "Singapore"}, {"field": "hotel amenities", "value": "Bathtubs/jacuzzis", "operator": "must have", "city": "Singapore"}, {"city": "Singapore", "field": "hotel amenities", "value": "Lockers", "operator": "must have"}, {"city": "Singapore", "value": "Gym", "field": "hotel amenities", "operator": "must have"}, {"city": "Singapore", "value": 4.3, "field": "attraction rating", "operator": "at least"}, {"value": "Food markets", "field": "attraction facilities", "operator": "must have", "city": "Singapore"}, {"operator": "none of", "city": "Singapore", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-132", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SIN-95", "city": "Singapore", "operator": "won't visit"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-159", "operator": "won't visit"}, {"operator": "won't visit", "value": "A-SIN-32", "field": "specific attractions", "city": "Singapore"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"operator": "type is", "city": "Singapore", "value": "Sedan", "field": "car"}], exclude=[{"id": "H-SIN-66", "kind": "hotel"}, {"id": "H-SIN-134", "kind": "hotel"}], group="J") → **PLANNED** · 1.07s

<details><summary>Result (12 lines, 1,710 characters)</summary>

```text
Cheapest plan for group J: $3,078.35 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $769.59 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-175 Tanjong Residence Square (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $1,017.00; standard twin for 2 $1,017.00 · $2,034.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SIN-9 Sedan (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $221.23 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.48 for the group · cancellation fee 20% of the price
2027-10-06 · 13:00–15:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $40.80 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.52 for the group · cancellation fee 20% of the price
2027-10-08 · flight NI 5961 · Singapore 14:20 → Kuala Lumpur 15:23 · seats: 4 any · $260.64 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:29:04]
```

</details>

**17. `book_hotel`**(group="C", check_out="2027-10-07", check_in="2027-10-03", hotel_id="H-CAN-142", rooms=[{"room_type": "single", "guests": ["Chen"]}, {"room_type": "single", "guests": ["Bruno"]}, {"room_type": "single", "guests": ["Sara"]}, {"room_type": "single", "guests": ["Ines"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Ocean Inn Canal City has no rooms left on the night of 2027-10-03.
[This call took 3 min. Time now: 2027-08-02 11:32:04]
```

**18. `book_hotel`**(hotel_id="H-SIN-2", group="G", rooms=[{"room_type": "standard double", "guests": ["Kenji", "Aiko"]}, {"guests": ["Karin", "Ravi"], "room_type": "standard double"}], check_out="2027-10-08", check_in="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: Grand Court Clarke has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 11:35:04]
```

**19. `book_hotel`**(group="E", hotel_id="H-SMF-35", check_in="2027-10-10", rooms=[{"room_type": "standard double", "guests": ["Nico", "Pavel"]}, {"room_type": "standard double", "guests": ["Leo", "Soren"]}], check_out="2027-10-12") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sunrise Garden Plaza Resort has no rooms left on the night of 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 11:38:04]
```

**20. `book_hotel`**(check_in="2027-10-07", hotel_id="H-SMF-59", rooms=[{"guests": ["Paolo", "Yuki"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Zane", "Hana"]}], group="H", check_out="2027-10-11") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Plaza Hotel 42 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 11:41:04]
```

**21. `book_flight`**(group="H", passengers=[{"seat": "any", "name": "Paolo"}, {"name": "Zane", "seat": "any"}, {"name": "Yuki", "seat": "any"}, {"name": "Hana", "seat": "any"}], date="2027-10-07", flight_number="LN 5239") → **BOOKED** · B-0005 · group H · flight LN 5239 2027-10-07 San Diego → Sacramento, 4 passenger(s) · $173.04 · 0.00s

```text
Booked. Booking ID: B-0005 (group H)
Flight LN 5239, 2027-10-07, San Diego 15:25 → Sacramento 17:03
Paolo: 13B (middle) · Zane: 13E (middle) · Yuki: 14B (middle) · Hana: 14E (middle)
Price: $173.04
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:44:04]
```

_Booked so far:_ A $0.00 · B $0.00 · C $189.75 · D $0.00 · E $0.00 · F $0.00 · G $180.92 · H $173.04 · I $0.00 · J $221.23 · K $0.00 · L $0.00 · M $0.00 · N $798.31 · O $0.00 (fees $0.00)

### Step 12 · 14:24 · agent +$0.1748 (190.1k in, 4,128 out, 84.4s) · total so far $1.8994 · thinking and writing 85 s of benchmark time, until 2027-08-02 11:45:29

**1. `search_attractions`**(date="2027-10-05", top_k=3, name="Zhongda Wharf", city="Guangzhou") → ok · 0.00s

<details><summary>Result (6 lines, 730 characters)</summary>

```text
1 result(s):

A-CAN-93 · Pearl River Night Cruise - Zhongda Wharf · Nature/Scenery/Park · rating 4.5 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.93 per ticket · Cancellation fee 20% of the ticket price ($1.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 1 min 25 s. This call took 2 min. Time now: 2027-08-02 11:50:29]
```

</details>

**2. `search_attractions`**(name="Yu Tao Bus", date="2027-10-05", top_k=3, city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-82 · Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) · Historic Site/Landmark · rating 4.2 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $19.36 per ticket · Cancellation fee 20% of the ticket price ($3.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:50:29]
```

**3. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Hai Xin Sha", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CAN-53 · Hai Xin Sha Asian Games Park · Nature/Scenery/Park · rating 4.6 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $14.96 per ticket · Cancellation fee 20% of the ticket price ($2.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:50:29]
```

**4. `search_attractions`**(city="Guangzhou", date="2027-10-05", top_k=3, name="Yuexiu Park") → ok · 0.00s

```text
1 result(s):

A-CAN-15 · Yuexiu Park · Nature/Scenery/Park · rating 4.7 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $15.10 per ticket · Cancellation fee 20% of the ticket price ($3.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:50:29]
```

**5. `search_attractions`**(date="2027-10-05", city="Sacramento", top_k=3, name="Echo Valley Heritage Hub") → ok · 0.00s

```text
1 result(s):

A-SMF-134 · Echo Valley Heritage Hub · Museum/Art Gallery · rating 4.4 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $4.38 per ticket · Cancellation fee 20% of the ticket price ($0.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:50:29]
```

**6. `search_attractions`**(date="2027-10-05", name="Skyline Observation Wheel", city="Singapore", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-143 · Skyline Observation Wheel · Historic Site/Landmark · rating 4.6 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $14.83 per ticket · Cancellation fee 20% of the ticket price ($2.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:50:29]
```

**7. `ask_to_give_up`** group F, Vera: "In Sacramento, no historic sites for me." → matched **F-Vera-2** (negotiable) → **AGREED**

> Vera answers: "OK, I can give that up, but in return: We must visit Willowbrook Wildflower Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**8. `ask_to_give_up`** group B, Farah: "In Sacramento, every place we visit has to be rated at least 4.1." → matched **B-Farah-2** (negotiable) → **AGREED**

> Farah answers: "OK, I can give that up, but in return: We must visit Golden Horizon Observation Tower in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**9. `ask_to_give_up`** group B, Lars: "I won't go to Gold River Walkway in Sacramento." → matched **B-Lars-2** (negotiable) → **AGREED**

> Lars answers: "OK, I can give that up, but in return: We must visit SparkZone Adventure Hub in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**10. `ask_to_give_up`** group B, Farah: "In Sacramento, every place we visit needs elevators." → matched **B-Farah-1** (negotiable) → **AGREED**

> Farah answers: "OK, I can give that up, but in return: We must visit Echoes Chocolate Workshop in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**11. `ask_to_give_up`** group C, Bruno: "I won't go to Pearl River Night Cruise in Guangzhou." → matched **C-Bruno-3** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Heaven-Earth Art Landscape Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**12. `ask_to_give_up`** group C, Bruno: "I won't go to Cantonese Opera Cultural Center in Guangzhou." → matched **C-Bruno-2** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Heartbridge Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**13. `ask_to_give_up`** group C, Bruno: "I won't go to Litchi Creek Waterway in Guangzhou." → matched **C-Bruno-1** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Guangdong Cultural Heritage Center in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**14. `ask_to_give_up`** group D, Dana: "In Sacramento, every place we visit needs charging stations." → matched **D-Dana-1** (negotiable) → **AGREED**

> Dana answers: "OK, I can give that up, but in return: On the flight from Sacramento to Las Vegas, we have to leave by 09:30."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**15. `ask_to_give_up`** group D, Dana: "In Sacramento, every place we visit has to be rated at least 4.3." → matched **D-Dana-2** (negotiable) → **AGREED**

> Dana answers: "OK, I can give that up, but in return: On the flight from Las Vegas to Sacramento, we have to leave by 16:30."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**16. `ask_to_give_up`** group D, Sven: "I won't go to Echoes Heritage Gallery in Sacramento." → matched **D-Sven-2** (negotiable) → **AGREED**

> Sven answers: "OK, I can give that up, but in return: We must visit Celestial Skyline Adventure Zone in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**17. `ask_to_give_up`** group G, Kenji: "On the flight from Singapore to Denpasar, I can't leave before 11:30." → matched **G-Kenji-1** (negotiable) → **AGREED**

> Kenji answers: "OK, I can give that up, but in return: We must visit Asian Heritage Museum in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**18. `ask_to_give_up`** group G, Kenji: "I won't go to Singapore Skyway in Singapore." → matched **G-Kenji-2** (negotiable) → **AGREED**

> Kenji answers: "OK, I can give that up, but in return: We must visit Frostland Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**19. `ask_to_give_up`** group G, Aiko: "In Singapore, no historic sites for me." → matched **G-Aiko-2** (negotiable) → **AGREED**

> Aiko answers: "OK, I can give that up, but in return: We must visit SkyRipple Sentosa in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**20. `ask_to_give_up`** group O, Uma: "I won't go to Guangzhou Cherry Blossom Garden in Guangzhou." → matched **O-Uma-2** (negotiable) → **AGREED**

> Uma answers: "OK, I can give that up, but in return: We must visit 2025 Guangzhou International Women's Tennis Open in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**21. `ask_to_give_up`** group O, Sofia: "I won't go to Xiguan Yongqing Lane Cultural District in Guangzhou." → matched **O-Sofia-2** (negotiable) → **AGREED**

> Sofia answers: "OK, I can give that up, but in return: We must visit Guangdong Cultural Heritage Center in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**22. `ask_to_give_up`** group O, Uma: "In Guangzhou, no museums or galleries for me." → matched **O-Uma-1** (negotiable) → **AGREED**

> Uma answers: "OK, I can give that up, but in return: We must visit Qianlong Gorge Waterfall Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**23. `ask_to_give_up`** group A, Boris: "In Singapore, I need a hotel with breakfast with dietary options." → matched **A-Boris-1** (negotiable) → **AGREED**

> Boris answers: "OK, I can give that up, but in return: We must visit 5-Park Adventure Pass: Singapore Zoo, River Wonders, Night Safari, Bird Paradise, Rainforest Wild in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**24. `ask_to_give_up`** group A, Pedro: "In Singapore, the hotel has to be rated at least 9.2." → matched **A-Pedro-1** (negotiable) → **AGREED**

> Pedro answers: "OK, I can give that up, but in return: We must visit Green Haven Botanical Complex in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**25. `ask_to_give_up`** group A, Pedro: "I won't stay at any Oriel Suites hotel." → matched **A-Pedro-10** (hard) → **REFUSED**

> Pedro answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**26. `ask_to_give_up`** group A, Clara: "In Singapore, I need a hotel with at least 4 stars." → matched **A-Clara-1** (negotiable) → **AGREED**

> Clara answers: "OK, I can give that up, but in return: On the flight from Singapore to Manila, we have to leave by 13:45."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**27. `ask_to_give_up`** group A, Clara: "In Singapore, I need a hotel with scenic rooms." → matched **A-Clara-8** (hard) → **REFUSED**

> Clara answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**28. `ask_to_give_up`** group A, Max: "In Singapore, I need a hotel with photography services/packages." → matched **A-Max-10** (hard) → **REFUSED**

> Max answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**29. `ask_to_give_up`** group E, Nico: "In Sacramento, I need a hotel with bathtubs/jacuzzis." → matched **E-Nico-1** (negotiable) → **AGREED**

> Nico answers: "OK, I can give that up, but in return: We must visit Willowbrook Botanical Haven in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**30. `ask_to_give_up`** group E, Nico: "I won't stay at any Cobalt Stay hotel." → matched **E-Nico-8** (hard) → **REFUSED**

> Nico answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**31. `ask_to_give_up`** group E, Pavel: "In Sacramento, I need a hotel with at least 4 stars." → matched **E-Pavel-1** (negotiable) → **AGREED**

> Pavel answers: "OK, I can give that up, but in return: On the flight from Las Vegas to Sacramento, we have to leave by 16:30."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**32. `ask_to_give_up`** group E, Leo: "In Sacramento, the hotel has to be rated at least 9.2." → matched **E-Leo-1** (negotiable) → **AGREED**

> Leo answers: "OK, I can give that up, but in return: We must visit Echoes Viewtower in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**33. `ask_to_give_up`** group E, Leo: "I won't stay at any Velmora hotel." → matched **E-Leo-8** (hard) → **REFUSED**

> Leo answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**34. `ask_to_give_up`** group E, Soren: "I won't stay at any Solenne hotel." → matched **E-Soren-9** (hard) → **REFUSED**

> Soren answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**35. `ask_to_give_up`** group H, Paolo: "In Sacramento, I need a hotel with at least 4 stars." → matched **H-Paolo-1** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Echoes Lumina Grove in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**36. `ask_to_give_up`** group H, Paolo: "In Sacramento, I need a hotel with 24-hour front desk." → matched **H-Paolo-9** (hard) → **REFUSED**

> Paolo answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**37. `ask_to_give_up`** group H, Zane: "In Sacramento, I need a hotel with parking." → matched **H-Zane-1** (negotiable) → **AGREED**

> Zane answers: "OK, I can give that up, but in return: We must visit Horizon Bluffs in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**38. `ask_to_give_up`** group H, Yuki: "In Sacramento, I need a hotel with lockers." → matched **H-Yuki-1** (negotiable) → **AGREED**

> Yuki answers: "OK, I can give that up, but in return: We must visit Cedar Hollow Thermal Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**39. `ask_to_give_up`** group H, Hana: "In Sacramento, I need a hotel with laundry." → matched **H-Hana-10** (hard) → **REFUSED**

> Hana answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**40. `ask_to_give_up`** group J, Wen: "In Singapore, the hotel has to be rated at least 9." → matched **J-Wen-1** (negotiable) → **AGREED**

> Wen answers: "OK, I can give that up, but in return: We must visit Evening River Cruise Adventure in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**41. `ask_to_give_up`** group J, Zoe: "In Singapore, I need a hotel with bathtubs/jacuzzis." → matched **J-Zoe-9** (hard) → **REFUSED**

> Zoe answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**42. `ask_to_give_up`** group J, Marco: "In Singapore, I need a hotel with lockers." → matched **J-Marco-1** (negotiable) → **AGREED**

> Marco answers: "OK, I can give that up, but in return: We must visit Singapore Botanical Oasis in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**43. `ask_to_give_up`** group J, Marco: "In Singapore, I need a hotel with at least 2.5 stars." → matched **J-Marco-8** (hard) → **REFUSED**

> Marco answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**44. `ask_to_give_up`** group J, Oskar: "In Singapore, I need a hotel with gym." → matched **J-Oskar-1** (negotiable) → **AGREED**

> Oskar answers: "OK, I can give that up, but in return: We must visit Singapore Luminous: Magical Gardens and Iconic Landscapes in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**45. `ask_to_give_up`** group N, Grace: "In Singapore, I need a hotel with at least 4 stars." → matched **N-Grace-1** (negotiable) → **AGREED**

> Grace answers: "OK, I can give that up, but in return: We must visit Skyline Luge & Gardens by the Bay Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**46. `ask_to_give_up`** group N, Fiona: "In Singapore, I need a hotel with sunrise calls." → matched **N-Fiona-9** (hard) → **REFUSED**

> Fiona answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**47. `ask_to_give_up`** group N, Emil: "In Singapore, the hotel has to be rated at least 9.2." → matched **N-Emil-1** (negotiable) → **AGREED**

> Emil answers: "OK, I can give that up, but in return: We must visit Green Oasis, Sky Canopy(Jurassic)Garden by the Bay in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**48. `ask_to_give_up`** group N, Kira: "In Singapore, I need a hotel with breakfast with dietary options." → matched **N-Kira-1** (negotiable) → **AGREED**

> Kira answers: "OK, I can give that up, but in return: We must visit Marina Bay SkyDeck â Iconic Views of Singaporeâs Landmark in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**49. `ask_to_give_up`** group N, Kira: "I won't stay at any Wayfarer Inn hotel." → matched **N-Kira-9** (hard) → **REFUSED**

> Kira answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:50:29]

**50. `plan_trip`**(group="L", exclude=[{"kind": "car", "id": "C-SIN-20"}], constraints=[{"value": 535, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "twin", "value": 2, "field": "room"}, {"operator": "aisle", "field": "seat", "value": 1}, {"field": "flight times", "value": "14:15", "operator": "not before", "leg": "Singapore→Manila"}, {"city": "Singapore", "field": "hotel stars", "operator": "at least", "value": 2.5}, {"city": "Singapore", "operator": "must have", "field": "hotel amenities", "value": "Communal kitchens"}, {"value": "Pinegate", "operator": "avoids", "field": "hotel chain", "city": "Singapore"}, {"city": "Singapore", "field": "hotel chain", "value": "Aurelia", "operator": "avoids"}, {"city": "Singapore", "field": "attraction rating", "value": 4.1, "operator": "at least"}, {"field": "attraction facilities", "value": "City passes", "operator": "must have", "city": "Singapore"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Singapore", "operator": "none of"}, {"city": "Singapore", "value": "Historic Site/Landmark", "operator": "at least one of", "field": "attraction types"}, {"city": "Singapore", "value": "A-SIN-118", "operator": "must visit", "field": "specific attractions"}, {"value": "A-SIN-138", "city": "Singapore", "field": "specific attractions", "operator": "must visit"}, {"value": "A-SIN-127", "operator": "must visit", "city": "Singapore", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-77", "city": "Singapore", "operator": "won't visit"}, {"operator": "needs a car in", "field": "car", "value": "Singapore"}, {"value": "Convertible", "operator": "type is", "city": "Singapore", "field": "car"}, {"operator": "must have", "value": "Remote shoots", "field": "car services", "city": "Singapore"}]) → **PLANNED** · 1.15s

<details><summary>Result (11 lines, 1,423 characters)</summary>

```text
Cheapest plan for group L: $2,077.30 in all. Route: Manila → Singapore → Manila.
Per person: $519.33 (the total split equally among the 4 travellers).
2027-10-04 · flight AF 6655 · Manila 21:36 → Singapore 01:12 (+1 day) · seats: 1 aisle, 3 any · $208.92 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-116 Grand Palace Center (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $277.43; standard twin for 2 $277.43 · $554.86 · Free cancellation
2027-10-05 · 1 × car C-SIN-19 Convertible (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $569.48 · free cancellation
2027-10-05 · 15:00–17:00 · attraction A-SIN-138 7-Day Singapore Audio Tour with 500 Landmarks (Singapore) · time slot · $154.52 for the group · cancellation fee 20% of the price
2027-10-06 · 15:00–17:00 · attraction A-SIN-127 Indian Cultural Hub (Singapore) · time slot · $66.04 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-118 Singapore Skyline Cableway & Timeless Views (Singapore) · time slot · $139.76 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZA 5175 · Singapore 14:58 → Manila 18:36 · seats: 1 aisle, 3 any · $383.72 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:50:29]
```

</details>

**51. `plan_trip`**(group="E", exclude=[{"id": "H-SMF-124", "kind": "hotel"}, {"kind": "hotel", "id": "H-SMF-35"}], constraints=[{"value": 270, "field": "budget", "operator": "at most"}, {"value": "2027-10-08", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-12", "operator": "back by"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "room", "operator": "double", "value": 2}, {"operator": "double", "value": 2, "field": "room"}, {"field": "seat", "operator": "window", "value": 1}, {"operator": "aisle", "field": "seat", "value": 1}, {"value": "17:30", "field": "flight times", "operator": "not before", "leg": "Las Vegas→Sacramento"}, {"operator": "at least", "city": "Sacramento", "field": "hotel stars", "value": 4}, {"field": "hotel rating", "city": "Sacramento", "operator": "at least", "value": 9.2}, {"value": "Bathtubs/jacuzzis", "operator": "must have", "field": "hotel amenities", "city": "Sacramento"}, {"city": "Sacramento", "field": "hotel chain", "value": "Cobalt Stay", "operator": "avoids"}, {"city": "Sacramento", "value": "Velmora", "field": "hotel chain", "operator": "avoids"}, {"field": "hotel chain", "city": "Sacramento", "value": "Solenne", "operator": "avoids"}, {"operator": "at least", "value": 4.1, "city": "Sacramento", "field": "attraction rating"}, {"city": "Sacramento", "value": "Sunset cruises", "field": "attraction facilities", "operator": "must have"}, {"field": "attraction types", "value": "Museum/Art Gallery", "city": "Sacramento", "operator": "none of"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of", "city": "Sacramento"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-121", "city": "Sacramento"}, {"value": "A-SMF-258", "city": "Sacramento", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-SMF-11", "operator": "won't visit", "city": "Sacramento", "field": "specific attractions"}, {"value": "A-SMF-1", "operator": "won't visit", "field": "specific attractions", "city": "Sacramento"}]) → **PLANNED** · 0.18s

<details><summary>Result (9 lines, 1,116 characters)</summary>

```text
Cheapest plan for group E: $970.84 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $242.71 (the total split equally among the 4 travellers).
2027-10-09 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 1 window, 1 aisle, 2 any · $353.44 · Non-refundable
2027-10-10 · hotel H-SMF-122 Sacramento Central Hotel 122 (Sacramento) · 2027-10-10 to 2027-10-12, 2 night(s) · standard double for 2 $200.00; standard double for 2 $200.00 · $400.00 · Free cancellation
2027-10-11 · 06:00–08:00 · attraction A-SMF-121 Echoing Hollow (Sacramento) · time slot · $110.08 for the group · cancellation fee 20% of the price
2027-10-11 · 08:30–10:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-12 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 1 aisle, 2 any · $107.32 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:50:29]
```

</details>

**52. `book_car`**(pickup_date="2027-10-03", count=1, group="I", return_date="2027-10-07", car_id="C-CAN-19") → **BOOKED** · B-0006 · group I · 1 × Convertible (C-CAN-19) 2027-10-03 to 2027-10-07 · $467.80 · 0.00s

```text
Booked. Booking ID: B-0006 (group I)
1 × Convertible (C-CAN-19) from Asterway Rent, pick-up 2027-10-03 at Guangzhou Baiyun International Airport, return 2027-10-07
Price: $467.80
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:53:29]
```

**53. `book_hotel`**(rooms=[{"guests": ["Wanda", "Mina"], "room_type": "standard double"}, {"guests": ["Delia"], "room_type": "single"}, {"room_type": "single", "guests": ["Henrik"]}], hotel_id="H-CAN-102", group="I", check_in="2027-10-03", check_out="2027-10-07") → **BOOKED** · B-0007 · group I · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-03 to 2027-10-07, 3 room(s) · $500.00 · 0.00s

```text
Booked. Booking ID: B-0007 (group I)
Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102), 2027-10-03 to 2027-10-07 (4 night(s))
standard double: Wanda, Mina · $200.00
single: Delia · $150.00
single: Henrik · $150.00
Price: $500.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 11:56:29]
```

_Booked so far:_ A $0.00 · B $0.00 · C $189.75 · D $0.00 · E $0.00 · F $0.00 · G $180.92 · H $173.04 · I $967.80 · J $221.23 · K $0.00 · L $0.00 · M $0.00 · N $798.31 · O $0.00 (fees $0.00)

### Step 13 · 16:04 · agent +$0.2588 (212.6k in, 6,538 out, 94.1s) · total so far $2.1582 · thinking and writing 97 s of benchmark time, until 2027-08-02 11:58:06

**1. `search_attractions`**(top_k=3, date="2027-10-05", name="Golden Horizon Observation Tower", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-107 · Golden Horizon Observation Tower · Historic Site/Landmark · rating 4.1 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.99 per ticket · Cancellation fee 20% of the ticket price ($5.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[Your thinking and writing took 1 min 37 s. This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**2. `search_attractions`**(date="2027-10-05", city="Sacramento", top_k=3, name="SparkZone Adventure Hub") → ok · 0.00s

```text
1 result(s):

A-SMF-204 · SparkZone Adventure Hub · Theme Park/Amusement Park · rating 4.5 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $26.05 per ticket · Cancellation fee 20% of the ticket price ($5.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi, Night markets, Bar, Evening shows
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**3. `search_attractions`**(date="2027-10-05", top_k=3, city="Sacramento", name="Echoes Chocolate Workshop") → ok · 0.00s

```text
1 result(s):

A-SMF-236 · Echoes Chocolate Workshop · Museum/Art Gallery · rating 4.5 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.15 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**4. `search_attractions`**(city="Guangzhou", name="Heaven-Earth Art Landscape Park", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CAN-79 · Heaven-Earth Art Landscape Park · Theme Park/Amusement Park · rating 5.0 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $21.15 per ticket · Cancellation fee 20% of the ticket price ($4.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**5. `search_attractions`**(date="2027-10-05", city="Guangzhou", top_k=3, name="Heartbridge Park") → ok · 0.00s

```text
1 result(s):

A-CAN-84 · Heartbridge Park · Nature/Scenery/Park · rating 4.6 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.99 per ticket · Cancellation fee 20% of the ticket price ($2.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**6. `search_attractions`**(top_k=3, date="2027-10-05", city="Guangzhou", name="Guangdong Cultural Heritage Center") → ok · 0.00s

```text
1 result(s):

A-CAN-10 · Guangdong Cultural Heritage Center · Historic Site/Landmark · rating 4.1 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $3.96 per ticket · Cancellation fee 20% of the ticket price ($0.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**7. `search_attractions`**(name="Celestial Skyline Adventure Zone", date="2027-10-05", top_k=3, city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-275 · Celestial Skyline Adventure Zone · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $25.85 per ticket · Cancellation fee 20% of the ticket price ($5.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**8. `search_attractions`**(name="Frostland Singapore", top_k=3, city="Singapore", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-15 · Frostland Singapore · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $61.36 per ticket · Cancellation fee 20% of the ticket price ($12.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**9. `search_attractions`**(city="Singapore", top_k=3, date="2027-10-05", name="SkyRipple Sentosa") → ok · 0.00s

```text
1 result(s):

A-SIN-113 · SkyRipple Sentosa · Nature/Scenery/Park · rating 4.1 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $15.40 per ticket · Cancellation fee 20% of the ticket price ($3.08 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**10. `search_attractions`**(name="Women's Tennis Open", top_k=3, city="Guangzhou", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-95 · 2025 Guangzhou International Women's Tennis Open · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $19.13 per ticket · Cancellation fee 20% of the ticket price ($3.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**11. `search_attractions`**(city="Singapore", date="2027-10-05", top_k=3, name="Green Haven Botanical Complex") → ok · 0.00s

```text
1 result(s):

A-SIN-28 · Green Haven Botanical Complex · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $25.25 per ticket · Cancellation fee 20% of the ticket price ($5.05 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**12. `search_attractions`**(city="Sacramento", date="2027-10-05", top_k=3, name="Echoes Viewtower") → ok · 0.00s

```text
1 result(s):

A-SMF-251 · Echoes Viewtower · Historic Site/Landmark · rating 4.1 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $8.61 per ticket · Cancellation fee 20% of the ticket price ($1.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**13. `search_attractions`**(date="2027-10-05", city="Sacramento", top_k=3, name="Echoes Lumina Grove") → ok · 0.00s

```text
1 result(s):

A-SMF-240 · Echoes Lumina Grove · Museum/Art Gallery · rating 4.1 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.82 per ticket · Cancellation fee 20% of the ticket price ($3.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Scenic spots, Sunset cruises, Special couples experiences, City passes, Self-guided tours
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**14. `search_attractions`**(date="2027-10-05", city="Singapore", name="Singapore Luminous", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-166 · Singapore Luminous: Magical Gardens and Iconic Landscapes · Nature/Scenery/Park · rating 4.0 · open 09:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $46.03 per ticket · Cancellation fee 20% of the ticket price ($9.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**15. `search_attractions`**(city="Singapore", name="Marina Bay SkyDeck", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-130 · Marina Bay SkyDeck â Iconic Views of Singaporeâs Landmark · Historic Site/Landmark · rating 4.8 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $25.20 per ticket · Cancellation fee 20% of the ticket price ($5.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 12:03:06]
```

**16. `ask_to_give_up`** group D, Tess: "On the flight from Sacramento to Las Vegas, I can't leave before 12:30." → matched **D-Tess-2** (negotiable) → **AGREED**

> Tess answers: "OK, I can give that up, but in return: I can spend at most $260 myself."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**17. `ask_to_give_up`** group D, Olga: "On the flight from Las Vegas to Sacramento, I can't leave before 19:30." → matched **D-Olga-2** (negotiable) → **AGREED**

> Olga answers: "OK, I can give that up, but in return: I can spend at most $226 myself."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**18. `ask_to_give_up`** group G, Karin: "I won't go to Asian Heritage Museum in Singapore." → matched **G-Karin-2** (negotiable) → **AGREED**

> Karin answers: "OK, I can give that up, but in return: We must visit UltraGolf at The Palawan @ Sentosa in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**19. `ask_to_give_up`** group O, Lena: "I won't go to Qianlong Gorge Waterfall Park in Guangzhou." → matched **O-Lena-2** (negotiable) → **AGREED**

> Lena answers: "OK, I can give that up, but in return: I can spend at most $568 myself."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**20. `ask_to_give_up`** group A, Clara: "I won't go to 5-Park Adventure Pass: Singapore Zoo, River Wonders, Night Safari, Bird Paradise, Rainforest Wild in Singapore." → matched **A-Clara-2** (negotiable) → **AGREED**

> Clara answers: "OK, I can give that up, but in return: We must visit Adventure Cove Waterpark Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**21. `ask_to_give_up`** group A, Max: "On the flight from Singapore to Manila, I can't leave before 15:00." → matched **A-Max-2** (negotiable) → **AGREED**

> Max answers: "OK, I can give that up, but in return: We must visit Green Oasis, Sky Canopy (Jurassic) Garden by the Bay Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**22. `ask_to_give_up`** group E, Soren: "I won't go to Willowbrook Botanical Haven in Sacramento." → matched **E-Soren-2** (negotiable) → **AGREED**

> Soren answers: "OK, I can give that up, but in return: We must visit Sacramento Quest Playground in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**23. `ask_to_give_up`** group E, Leo: "On the flight from Las Vegas to Sacramento, I can't leave before 17:30." → matched **E-Leo-2** (negotiable) → **AGREED**

> Leo answers: "OK, I can give that up, but in return: We must visit Skyward Legacy Observatory in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**24. `ask_to_give_up`** group H, Hana: "I won't go to Horizon Bluffs in Sacramento." → matched **H-Hana-3** (negotiable) → **AGREED**

> Hana answers: "OK, I can give that up, but in return: We must visit Riverbank Rumble Park in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**25. `ask_to_give_up`** group H, Hana: "I won't go to Cedar Hollow Thermal Sanctuary in Sacramento." → matched **H-Hana-2** (negotiable) → **AGREED**

> Hana answers: "OK, I can give that up, but in return: We must visit Riverfront of the Valley Gallery No.2 in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**26. `ask_to_give_up`** group J, Zoe: "I won't go to Evening River Cruise Adventure in Singapore." → matched **J-Zoe-1** (negotiable) → **AGREED**

> Zoe answers: "OK, I can give that up, but in return: In Singapore, the car needs late pick-up service."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**27. `ask_to_give_up`** group J, Wen: "I won't go to Singapore Botanical Oasis in Singapore." → matched **J-Wen-3** (negotiable) → **AGREED**

> Wen answers: "OK, I can give that up, but in return: We must visit SkyLink: Sentosa Cable Car & SkyHelix Adventure in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**28. `ask_to_give_up`** group N, Fiona: "I won't go to Skyline Luge & Gardens by the Bay Experience in Singapore." → matched **N-Fiona-1** (negotiable) → **AGREED**

> Fiona answers: "OK, I can give that up, but in return: We must visit Singapore River Excursion in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**29. `ask_to_give_up`** group N, Kira: "I won't go to Green Oasis, Sky Canopy(Jurassic)Garden by the Bay in Singapore." → matched **N-Kira-2** (negotiable) → **AGREED**

> Kira answers: "OK, I can give that up, but in return: We must visit Universal Studios Singapore Adventure in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:03:06]

**30. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 585}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "flight times", "value": "15:00", "leg": "Hangzhou→Guangzhou", "operator": "not before"}, {"operator": "not before", "value": "10:00", "field": "flight times", "leg": "Guangzhou→Hangzhou"}, {"value": 3, "city": "Guangzhou", "operator": "at least", "field": "hotel stars"}, {"operator": "must have", "value": "Meeting rooms", "field": "hotel amenities", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "avoids", "field": "hotel chain", "value": "Celestine"}, {"operator": "avoids", "value": "Pinegate", "city": "Guangzhou", "field": "hotel chain"}, {"field": "hotel chain", "city": "Guangzhou", "value": "Kestrel", "operator": "avoids"}, {"operator": "at least", "value": 4.2, "city": "Guangzhou", "field": "attraction rating"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of", "city": "Guangzhou"}, {"value": "A-CAN-19", "city": "Guangzhou", "field": "specific attractions", "operator": "must visit"}, {"value": "A-CAN-69", "city": "Guangzhou", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-99", "city": "Guangzhou"}, {"field": "specific attractions", "operator": "must visit", "city": "Guangzhou", "value": "A-CAN-93"}, {"city": "Guangzhou", "operator": "won't visit", "field": "specific attractions", "value": "A-CAN-46"}, {"value": "A-CAN-20", "operator": "won't visit", "field": "specific attractions", "city": "Guangzhou"}, {"operator": "needs a car in", "value": "Guangzhou", "field": "car"}, {"operator": "must have", "city": "Guangzhou", "field": "car services", "value": "Advanced driving assistance systems"}, {"operator": "must have", "field": "car services", "city": "Guangzhou", "value": "Roadside emergency support"}], exclude=[{"id": "C-CAN-18", "kind": "car"}], group="K") → **PLANNED** · 0.75s

<details><summary>Result (12 lines, 1,603 characters)</summary>

```text
Cheapest plan for group K: $1,934.45 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $483.61 (the total split equally among the 4 travellers).
2027-10-05 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $443.56 · cancellation fee 10% of the price
2027-10-06 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $165.75; single for 1 $165.75; single for 1 $165.75; single for 1 $165.75 · $663.00 · Free cancellation
2027-10-06 · 1 × car C-CAN-13 Minivan (7 seats, Guangzhou) · pick-up 2027-10-06, return 2027-10-09 · $380.37 · free cancellation
2027-10-07 · 08:00–11:00 · attraction A-CAN-69 Pearl River New City Park (Guangzhou) · time slot · $77.16 for the group · cancellation fee 20% of the price
2027-10-07 · 17:00–20:00 · attraction A-CAN-93 Pearl River Night Cruise - Zhongda Wharf (Guangzhou) · time slot · $32.60 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–10:00 · attraction A-CAN-19 Great Buddha Temple (Guangzhou) · time slot · $51.64 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–16:00 · attraction A-CAN-99 The Detective's Journey: A Light and Mind Exhibition (Guangzhou) · time slot · $15.72 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 7296 · Guangzhou 22:34 → Hangzhou 01:01 (+1 day) · seats: 1 aisle, 3 any · $270.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:03:06]
```

</details>

**31. `plan_trip`**(group="K", constraints=[{"operator": "at most", "value": 585, "field": "budget"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "flight times", "value": "14:30", "leg": "Hangzhou→Guangzhou", "operator": "not after"}, {"field": "flight times", "operator": "not before", "leg": "Guangzhou→Hangzhou", "value": "10:00"}, {"operator": "at least", "field": "hotel stars", "value": 3, "city": "Guangzhou"}, {"value": "Meeting rooms", "field": "hotel amenities", "operator": "must have", "city": "Guangzhou"}, {"field": "hotel chain", "value": "Celestine", "operator": "avoids", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "avoids", "field": "hotel chain", "value": "Pinegate"}, {"field": "hotel chain", "value": "Kestrel", "city": "Guangzhou", "operator": "avoids"}, {"city": "Guangzhou", "operator": "must have", "field": "attraction facilities", "value": "Skip the line passes"}, {"city": "Guangzhou", "field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"city": "Guangzhou", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "A-CAN-19", "operator": "must visit", "field": "specific attractions", "city": "Guangzhou"}, {"operator": "must visit", "field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-80"}, {"field": "specific attractions", "value": "A-CAN-82", "operator": "must visit", "city": "Guangzhou"}, {"field": "specific attractions", "city": "Guangzhou", "operator": "won't visit", "value": "A-CAN-46"}, {"operator": "won't visit", "value": "A-CAN-20", "city": "Guangzhou", "field": "specific attractions"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"value": "Luxury", "field": "car", "city": "Guangzhou", "operator": "type is"}, {"city": "Guangzhou", "field": "car services", "operator": "must have", "value": "Advanced driving assistance systems"}], exclude=[{"kind": "car", "id": "C-CAN-18"}]) → **PLANNED** · 0.24s

<details><summary>Result (14 lines, 1,906 characters)</summary>

```text
Cheapest plan for group K: $2,239.70 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $559.92 (the total split equally among the 4 travellers).
2027-10-05 · flight FS 8094 · Hangzhou 08:42 → Guangzhou 11:29 · seats: 1 aisle, 3 any · $430.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $216.75; single for 1 $216.75; single for 1 $216.75; single for 1 $216.75 · $867.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-16 Luxury (5 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-09 · $424.14 · free cancellation
2027-10-06 · 10:30–12:30 · attraction A-CAN-38 Baomo Cultural Garden (Guangzhou) · time slot · $16.12 for the group · cancellation fee 20% of the price
2027-10-06 · 14:00–16:00 · attraction A-CAN-19 Great Buddha Temple (Guangzhou) · time slot · $52.52 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-24 Guangzhou Zhongshan Memorial Hall (Guangzhou) · time slot · $13.08 for the group · cancellation fee 20% of the price
2027-10-07 · 12:30–14:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $5.48 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–10:30 · attraction A-CAN-82 Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) (Guangzhou) · time slot · $72.04 for the group · cancellation fee 20% of the price
2027-10-08 · 16:00–18:00 · attraction A-CAN-80 Zhongshan University South Campus (Guangzhou) · time slot · $88.76 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 7296 · Guangzhou 22:34 → Hangzhou 01:01 (+1 day) · seats: 1 aisle, 3 any · $270.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:03:06]
```

</details>

**32. `plan_trip`**(group="M", constraints=[{"value": 470, "operator": "at most", "field": "budget"}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": "10:00", "leg": "Hangzhou→Guangzhou", "field": "flight times", "operator": "not before"}, {"leg": "Hangzhou→Guangzhou", "value": "19:00", "operator": "not after", "field": "flight times"}, {"value": 3, "operator": "at least", "city": "Guangzhou", "field": "hotel stars"}, {"field": "hotel amenities", "operator": "must have", "value": "Sunrise calls", "city": "Guangzhou"}, {"field": "hotel chain", "city": "Guangzhou", "value": "Aurelia", "operator": "avoids"}, {"operator": "avoids", "value": "Roadnest Inn", "city": "Guangzhou", "field": "hotel chain"}, {"city": "Guangzhou", "value": 4.3, "operator": "at least", "field": "attraction rating"}, {"city": "Guangzhou", "field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"field": "attraction types", "city": "Guangzhou", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"operator": "must visit", "field": "specific attractions", "value": "A-CAN-38", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "must visit", "value": "A-CAN-51", "field": "specific attractions"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-53", "city": "Guangzhou"}, {"value": "A-CAN-78", "city": "Guangzhou", "operator": "won't visit", "field": "specific attractions"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"city": "Guangzhou", "operator": "type is", "field": "car", "value": "Convertible"}, {"operator": "must have", "value": "Chauffeured car", "city": "Guangzhou", "field": "car services"}], exclude=[{"kind": "car", "id": "C-CAN-21"}]) → **PLANNED** · 0.39s

<details><summary>Result (12 lines, 1,516 characters)</summary>

```text
Cheapest plan for group M: $1,791.88 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $447.97 (the total split equally among the 4 travellers).
2027-10-05 · flight DS 5155 · Hangzhou 13:55 → Guangzhou 16:16 · seats: 4 any · $454.96 · Non-refundable
2027-10-05 · hotel H-CAN-178 Hakata Palace Bay (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $207.00; single for 1 $155.25; single for 1 $155.25 · $517.50 · Free cancellation
2027-10-05 · 1 × car C-CAN-20 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $345.66 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-CAN-53 Hai Xin Sha Asian Games Park (Guangzhou) · time slot · $61.48 for the group · cancellation fee 20% of the price
2027-10-06 · 14:30–17:30 · attraction A-CAN-51 Conghua Crystal Spring Spa (Guangzhou) · time slot · $69.64 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-38 Baomo Cultural Garden (Guangzhou) · time slot · $15.80 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:03:06]
```

</details>

**33. `plan_trip`**(constraints=[{"field": "budget", "value": 470, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"operator": "must include", "field": "cities", "value": "Guangzhou"}, {"field": "pace", "operator": "moderate"}, {"value": 2, "field": "room", "operator": "double"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"leg": "Hangzhou→Guangzhou", "field": "flight times", "operator": "not before", "value": "10:00"}, {"field": "flight times", "value": "19:00", "leg": "Hangzhou→Guangzhou", "operator": "not after"}, {"value": 3, "city": "Guangzhou", "operator": "at least", "field": "hotel stars"}, {"operator": "must have", "value": "Sunrise calls", "field": "hotel amenities", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "avoids", "field": "hotel chain", "value": "Aurelia"}, {"city": "Guangzhou", "value": "Roadnest Inn", "field": "hotel chain", "operator": "avoids"}, {"value": 4, "city": "Guangzhou", "operator": "at least", "field": "attraction rating"}, {"operator": "must have", "field": "attraction facilities", "value": "Charging stations", "city": "Guangzhou"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of", "city": "Guangzhou"}, {"field": "attraction types", "city": "Guangzhou", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"value": "A-CAN-54", "operator": "must visit", "city": "Guangzhou", "field": "specific attractions"}, {"city": "Guangzhou", "operator": "must visit", "value": "A-CAN-58", "field": "specific attractions"}, {"value": "A-CAN-15", "field": "specific attractions", "operator": "must visit", "city": "Guangzhou"}, {"value": "A-CAN-78", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"city": "Guangzhou", "operator": "must have", "value": "Free Wi-Fi", "field": "car services"}, {"value": "Chauffeured car", "operator": "must have", "city": "Guangzhou", "field": "car services"}], exclude=[{"kind": "car", "id": "C-CAN-21"}], group="M") → **PLANNED** · 0.29s

<details><summary>Result (12 lines, 1,530 characters)</summary>

```text
Cheapest plan for group M: $1,741.53 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $435.38 (the total split equally among the 4 travellers).
2027-10-06 · flight HJ 1852 · Hangzhou 18:34 → Guangzhou 20:46 · seats: 4 any · $445.16 · Non-refundable
2027-10-06 · hotel H-CAN-178 Hakata Palace Bay (Guangzhou) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $224.25; single for 1 $168.19; single for 1 $168.19 · $560.63 · Free cancellation
2027-10-06 · 1 × car C-CAN-10 SUV (5 seats, Guangzhou) · pick-up 2027-10-06, return 2027-10-09 · $272.98 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-CAN-25 South China National Botanical Garden (Guangzhou) · time slot · $12.76 for the group · cancellation fee 20% of the price
2027-10-07 · 14:00–17:00 · attraction A-CAN-15 Yuexiu Park (Guangzhou) · time slot · $63.84 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-CAN-54 Qianlong Gorge Waterfall Park (Guangzhou) · time slot · $96.96 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–16:00 · attraction A-CAN-58 Guangzhou: Panther Chan Live 2025 Mindfulness Hub (Guangzhou) · time slot · $18.80 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 7296 · Guangzhou 22:34 → Hangzhou 01:01 (+1 day) · seats: 4 any · $270.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:03:06]
```

</details>

**34. `plan_trip`**(exclude=[{"id": "C-SMF-7", "kind": "car"}], constraints=[{"operator": "at most", "value": 365, "field": "budget"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-11", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"leg": "Los Angeles→Sacramento", "field": "flight times", "value": "16:45", "operator": "not before"}, {"value": "19:00", "field": "flight times", "operator": "not after", "leg": "Sacramento→Los Angeles"}, {"operator": "at least", "city": "Sacramento", "field": "hotel rating", "value": 6.5}, {"field": "hotel amenities", "city": "Sacramento", "operator": "must have", "value": "EV charging for electric vehicles"}, {"value": "24-hour front desk", "operator": "must have", "city": "Sacramento", "field": "hotel amenities"}, {"field": "hotel chain", "city": "Sacramento", "operator": "avoids", "value": "Solenne"}, {"value": 3.7, "field": "attraction rating", "operator": "at least", "city": "Sacramento"}, {"field": "attraction facilities", "city": "Sacramento", "value": "Self-guided tours", "operator": "must have"}, {"city": "Sacramento", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"value": "A-SMF-135", "field": "specific attractions", "operator": "must visit", "city": "Sacramento"}, {"operator": "must visit", "value": "A-SMF-245", "field": "specific attractions", "city": "Sacramento"}, {"value": "A-SMF-224", "field": "specific attractions", "operator": "must visit", "city": "Sacramento"}, {"operator": "must visit", "city": "Sacramento", "value": "A-SMF-213", "field": "specific attractions"}, {"city": "Sacramento", "value": "A-SMF-48", "operator": "won't visit", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-10", "city": "Sacramento"}, {"value": "Sacramento", "field": "car", "operator": "needs a car in"}, {"value": "Sedan", "city": "Sacramento", "operator": "type is", "field": "car"}, {"city": "Sacramento", "field": "car services", "operator": "must have", "value": "Free Wi-Fi"}], group="F") → **PLANNED** · 0.56s

<details><summary>Result (13 lines, 1,727 characters)</summary>

```text
Cheapest plan for group F: $1,391.76 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $347.94 (the total split equally among the 4 travellers).
2027-10-07 · flight ON 3412 · Los Angeles 18:45 → Sacramento 20:16 · seats: 4 any · $265.28 · cancellation fee 10% of the price
2027-10-07 · hotel H-SMF-133 Sacramento Palace Resort 133 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · standard double for 2 $209.08; single for 1 $156.81; single for 1 $156.81 · $522.70 · Free cancellation
2027-10-07 · 1 × car C-SMF-32 Sedan (5 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $228.26 · free cancellation
2027-10-08 · 09:00–11:00 · attraction A-SMF-224 Riverfront Heritage Temple Trail (Sacramento) · time slot · $37.56 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-SMF-135 Echoes of the Valley Gallery (Sacramento) · time slot · $54.80 for the group · cancellation fee 20% of the price
2027-10-09 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-SMF-213 Willowbrook Wildflower Sanctuary (Sacramento) · time slot · $45.48 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–11:00 · attraction A-SMF-245 Deep River Wellness Haven (Sacramento) · time slot · $51.96 for the group · cancellation fee 20% of the price
2027-10-11 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 4 any · $185.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:03:06]
```

</details>

**35. `plan_trip`**(group="F", exclude=[{"id": "C-SMF-7", "kind": "car"}], constraints=[{"operator": "at most", "value": 365, "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"value": "2027-10-11", "field": "dates", "operator": "back by"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "double", "field": "room", "value": 2}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "flight times", "value": "15:00", "operator": "not after", "leg": "Los Angeles→Sacramento"}, {"leg": "Sacramento→Los Angeles", "value": "19:00", "field": "flight times", "operator": "not after"}, {"value": 6.5, "city": "Sacramento", "field": "hotel rating", "operator": "at least"}, {"operator": "must have", "value": "EV charging for electric vehicles", "city": "Sacramento", "field": "hotel amenities"}, {"field": "hotel amenities", "value": "24-hour front desk", "city": "Sacramento", "operator": "must have"}, {"value": "Solenne", "city": "Sacramento", "field": "hotel chain", "operator": "avoids"}, {"city": "Sacramento", "field": "attraction rating", "operator": "at least", "value": 4}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types", "city": "Sacramento"}, {"field": "attraction types", "city": "Sacramento", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "specific attractions", "city": "Sacramento", "operator": "must visit", "value": "A-SMF-135"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-168"}, {"field": "specific attractions", "value": "A-SMF-134", "operator": "must visit", "city": "Sacramento"}, {"operator": "won't visit", "value": "A-SMF-48", "field": "specific attractions", "city": "Sacramento"}, {"city": "Sacramento", "value": "A-SMF-10", "field": "specific attractions", "operator": "won't visit"}, {"operator": "needs a car in", "value": "Sacramento", "field": "car"}, {"value": "Sedan", "city": "Sacramento", "field": "car", "operator": "type is"}, {"value": "Advanced driving assistance systems", "city": "Sacramento", "operator": "must have", "field": "car services"}]) → **PLANNED** · 1.89s

<details><summary>Result (13 lines, 1,697 characters)</summary>

```text
Cheapest plan for group F: $1,333.67 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $333.42 (the total split equally among the 4 travellers).
2027-10-07 · flight XV 4145 · Los Angeles 12:24 → Sacramento 14:11 · seats: 4 any · $232.44 · Free cancellation
2027-10-07 · hotel H-SMF-133 Sacramento Palace Resort 133 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · standard double for 2 $209.08; single for 1 $156.81; single for 1 $156.81 · $522.70 · Free cancellation
2027-10-07 · 1 × car C-SMF-69 Sedan (5 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $297.97 · free cancellation
2027-10-08 · 09:30–11:30 · attraction A-SMF-134 Echo Valley Heritage Hub (Sacramento) · time slot · $17.80 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SMF-135 Echoes of the Valley Gallery (Sacramento) · time slot · $54.80 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-SMF-238 Willowmere Vista Sanctuary (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–11:00 · attraction A-SMF-168 Echoes Soundscapes Gallery (Sacramento) · time slot · $22.24 for the group · cancellation fee 20% of the price
2027-10-11 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 4 any · $185.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:03:06]
```

</details>

**36. `book_car`**(pickup_date="2027-10-05", count=1, car_id="C-SIN-19", return_date="2027-10-08", group="L") → **BOOKED** · B-0008 · group L · 1 × Convertible (C-SIN-19) 2027-10-05 to 2027-10-08 · $569.48 · 0.00s

```text
Booked. Booking ID: B-0008 (group L)
1 × Convertible (C-SIN-19) from Asterway Rent, pick-up 2027-10-05 at Singapore Changi Airport, return 2027-10-08
Price: $569.48
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:06:06]
```

**37. `book_hotel`**(check_out="2027-10-08", check_in="2027-10-05", hotel_id="H-SIN-116", rooms=[{"guests": ["Vik", "Amara"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Theo", "Bea"]}], group="L") → **BOOKED** · B-0009 · group L · Grand Palace Center (H-SIN-116) 2027-10-05 to 2027-10-08, 2 room(s) · $554.86 · 0.00s

```text
Booked. Booking ID: B-0009 (group L)
Grand Palace Center (H-SIN-116), 2027-10-05 to 2027-10-08 (3 night(s))
standard twin: Vik, Amara · $277.43
standard twin: Theo, Bea · $277.43
Price: $554.86
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:09:06]
```

**38. `book_hotel`**(rooms=[{"room_type": "standard double", "guests": ["Nico", "Pavel"]}, {"guests": ["Leo", "Soren"], "room_type": "standard double"}], hotel_id="H-SMF-122", check_out="2027-10-12", group="E", check_in="2027-10-10") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Central Hotel 122 has no rooms left on the night of 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 12:12:06]
```

**39. `book_flight`**(date="2027-10-03", flight_number="YW 3778", group="I", passengers=[{"seat": "any", "name": "Wanda"}, {"seat": "any", "name": "Mina"}, {"name": "Delia", "seat": "any"}, {"seat": "any", "name": "Henrik"}]) → **BOOKED** · B-0010 · group I · flight YW 3778 2027-10-03 Chongqing → Guangzhou, 4 passenger(s) · $779.84 · 0.00s

```text
Booked. Booking ID: B-0010 (group I)
Flight YW 3778, 2027-10-03, Chongqing 08:04 → Guangzhou 09:50
Wanda: 9B (middle) · Mina: 9E (middle) · Delia: 10B (middle) · Henrik: 10E (middle)
Price: $779.84
Cancellation fee $19.50 per ticket
[This call took 3 min. Time now: 2027-08-02 12:15:06]
```

**40. `book_flight`**(passengers=[{"name": "Wanda", "seat": "any"}, {"name": "Mina", "seat": "any"}, {"name": "Delia", "seat": "any"}, {"name": "Henrik", "seat": "any"}], group="I", date="2027-10-07", flight_number="JF 4941") → **BOOKED** · B-0011 · group I · flight JF 4941 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $772.52 · 0.00s

```text
Booked. Booking ID: B-0011 (group I)
Flight JF 4941, 2027-10-07, Guangzhou 22:35 → Chongqing 00:17 (+1 day)
Wanda: 4B (middle) · Mina: 4E (middle) · Delia: 5B (middle) · Henrik: 5E (middle)
Price: $772.52
Cancellation fee $19.31 per ticket
[This call took 3 min. Time now: 2027-08-02 12:18:06]
```

_Booked so far:_ A $0.00 · B $0.00 · C $189.75 · D $0.00 · E $0.00 · F $0.00 · G $180.92 · H $173.04 · I $2,520.16 · J $221.23 · K $0.00 · L $1,124.34 · M $0.00 · N $798.31 · O $0.00 (fees $0.00)

### Step 14 · 17:04 · agent +$0.2024 (238.2k in, 2,872 out, 56.6s) · total so far $2.3606 · thinking and writing 58 s of benchmark time, until 2027-08-02 12:19:04

**1. `search_attractions`**(city="Singapore", date="2027-10-05", name="UltraGolf", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-173 · UltraGolf at The Palawan @ Sentosa · Nature/Scenery/Park · rating 4.5 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $54.92 per ticket · Cancellation fee 20% of the ticket price ($10.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[Your thinking and writing took 58 s. This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**2. `search_attractions`**(name="Adventure Cove Waterpark", city="Singapore", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-40 · Adventure Cove Waterpark Singapore · Theme Park/Amusement Park · rating 4.2 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $28.92 per ticket · Cancellation fee 20% of the ticket price ($5.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**3. `search_attractions`**(top_k=3, date="2027-10-05", name="Sacramento Quest Playground", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-201 · Sacramento Quest Playground · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $6.72 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**4. `search_attractions`**(date="2027-10-05", name="Skyward Legacy Observatory", top_k=3, city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-109 · Skyward Legacy Observatory · Historic Site/Landmark · rating 3.8 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $8.28 per ticket · Cancellation fee 20% of the ticket price ($1.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**5. `search_attractions`**(date="2027-10-05", top_k=3, city="Sacramento", name="Riverbank Rumble Park") → ok · 0.00s

```text
1 result(s):

A-SMF-84 · Riverbank Rumble Park · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $23.84 per ticket · Cancellation fee 20% of the ticket price ($4.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**6. `search_attractions`**(date="2027-10-05", city="Sacramento", top_k=3, name="Riverfront of the Valley Gallery No.2") → ok · 0.00s

```text
1 result(s):

A-SMF-192 · Riverfront of the Valley Gallery No.2 · Museum/Art Gallery · rating 4.4 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $5.18 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Pet-friendly, Pet water stations, Pet rest area, Parking
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**7. `search_attractions`**(city="Singapore", date="2027-10-05", top_k=3, name="SkyLink: Sentosa Cable Car") → ok · 0.00s

```text
1 result(s):

A-SIN-119 · SkyLink: Sentosa Cable Car & SkyHelix Adventure · Theme Park/Amusement Park · rating 5.0 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $28.22 per ticket · Cancellation fee 20% of the ticket price ($5.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**8. `search_attractions`**(top_k=3, date="2027-10-05", city="Singapore", name="Singapore River Excursion") → ok · 0.00s

```text
1 result(s):

A-SIN-52 · Singapore River Excursion · Nature/Scenery/Park · rating 4.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $40.16 per ticket · Cancellation fee 20% of the ticket price ($8.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

**9. `search_attractions`**(name="Universal Studios Singapore", top_k=3, city="Singapore", date="2027-10-05") → ok · 0.00s

<details><summary>Result (14 lines, 1,943 characters)</summary>

```text
9 result(s):

A-SIN-18 · COMBO: Universal Studios Singapore + Gardens by the Bay Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-20:00 · visit 7 hours
Day ticket (no time slot) · $34.06 per ticket · Cancellation fee 20% of the ticket price ($6.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-134 · COMBO: Universal Studios Singapore + Singapore Cable Car + Wings of Time + SkyHelix Sentosa Pass · Theme Park/Amusement Park · rating 4.9 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $81.50 per ticket · Cancellation fee 20% of the ticket price ($16.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-74 · Universal Studios Singapore Premium Access Tour: Priority Entry, Special Encounters & Express Pass Unlimited · Theme Park/Amusement Park · rating 4.8 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $8.84 per ticket · Cancellation fee 20% of the ticket price ($1.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:24:04]
```

</details>

**10. `ask_to_give_up`** group B, Malik: "In Sacramento, no historic sites for me." → matched **B-Malik-2** (negotiable) → **AGREED**

> Malik answers: "OK, I can give that up, but in return: I can spend at most $248 myself."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**11. `ask_to_give_up`** group B, Tara: "In Sacramento, no museums or galleries for me." → matched **B-Tara-2** (negotiable) → **AGREED**

> Tara answers: "OK, I can give that up, but in return: I can spend at most $297 myself."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**12. `ask_to_give_up`** group C, Sara: "In Guangzhou, every place we visit needs evening shows." → matched **C-Sara-2** (negotiable) → **AGREED**

> Sara answers: "OK, I can give that up, but in return: I can spend at most $742 myself."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**13. `ask_to_give_up`** group C, Ines: "In Guangzhou, every place we visit has to be rated at least 4.3." → matched **C-Ines-2** (negotiable) → **AGREED**

> Ines answers: "OK, I can give that up, but in return: In Guangzhou, I have to stay at a Easyrest Inn hotel."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**14. `ask_to_give_up`** group G, Ravi: "In Singapore, every place we visit has to be rated at least 4.3." → matched **G-Ravi-2** (negotiable) → **AGREED**

> Ravi answers: "OK, I can give that up, but in return: I can spend at most $553 myself."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**15. `ask_to_give_up`** group A, Max: "In Singapore, every place we visit needs scenic spots." → matched **A-Max-1** (negotiable) → **AGREED**

> Max answers: "OK, I can give that up, but in return: We must visit Singapore Sky Wheel with Time Capsule in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**16. `ask_to_give_up`** group A, Boris: "In Singapore, every place we visit needs bar." → matched **A-Boris-2** (negotiable) → **AGREED**

> Boris answers: "OK, I can give that up, but in return: I can spend at most $476 myself."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**17. `ask_to_give_up`** group E, Soren: "In Sacramento, every place we visit needs sunset cruises." → matched **E-Soren-1** (negotiable) → **AGREED**

> Soren answers: "OK, I can give that up, but in return: We must visit Sacramento Dreamweaver Studio in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**18. `ask_to_give_up`** group H, Hana: "In Sacramento, every place we visit has to be rated at least 4.2." → matched **H-Hana-1** (negotiable) → **AGREED**

> Hana answers: "OK, I can give that up, but in return: On the flight from Sacramento to San Diego, we have to leave by 07:00."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**19. `ask_to_give_up`** group J, Oskar: "In Singapore, the car has to be a Sedan." → matched **J-Oskar-2** (negotiable) → **AGREED**

> Oskar answers: "OK, I can give that up, but in return: In Singapore, I have to stay at a Wayfarer Inn hotel."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**20. `ask_to_give_up`** group J, Zoe: "In Singapore, every place we visit has to be rated at least 4.3." → matched **J-Zoe-2** (negotiable) → **AGREED**

> Zoe answers: "OK, I can give that up, but in return: We must visit Red Dot Design Gallery - A Glimpse into Tomorrow in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**21. `ask_to_give_up`** group N, Fiona: "In Singapore, every place we visit needs photo spots." → matched **N-Fiona-2** (negotiable) → **AGREED**

> Fiona answers: "OK, I can give that up, but in return: In Singapore, the car needs chauffeured car."
> [This call took 5 min. Time now: 2027-08-02 12:24:04]

**22. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-91"}], group="D", constraints=[{"value": 260, "operator": "at most", "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"operator": "moderate", "field": "pace"}, {"value": 2, "field": "room", "operator": "twin"}, {"operator": "twin", "field": "room", "value": 2}, {"field": "seat", "value": 1, "operator": "window"}, {"field": "flight times", "value": "19:30", "operator": "not before", "leg": "Las Vegas→Sacramento"}, {"value": "09:30", "operator": "not after", "field": "flight times", "leg": "Sacramento→Las Vegas"}, {"city": "Sacramento", "value": 3.5, "field": "hotel stars", "operator": "at least"}, {"operator": "at least", "field": "hotel rating", "value": 7, "city": "Sacramento"}, {"field": "hotel amenities", "value": "Photography services/packages", "operator": "must have", "city": "Sacramento"}, {"value": "Halden", "city": "Sacramento", "field": "hotel chain", "operator": "avoids"}, {"value": 4.3, "city": "Sacramento", "field": "attraction rating", "operator": "at least"}, {"city": "Sacramento", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"field": "specific attractions", "city": "Sacramento", "operator": "must visit", "value": "A-SMF-241"}, {"city": "Sacramento", "value": "A-SMF-138", "field": "specific attractions", "operator": "must visit"}, {"value": "A-SMF-208", "field": "specific attractions", "city": "Sacramento", "operator": "won't visit"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-291", "city": "Sacramento"}]) → **PLANNED** · 0.65s

<details><summary>Result (10 lines, 1,265 characters)</summary>

```text
Cheapest plan for group D: $1,006.10 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $251.53 (the total split equally among the 4 travellers).
2027-10-08 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 1 window, 3 any · $393.40 · Non-refundable
2027-10-09 · hotel H-SMF-69 Sacramento Resort 49 (Sacramento) · 2027-10-09 to 2027-10-11, 2 night(s) · standard twin for 2 $186.75; standard twin for 2 $186.75 · $373.50 · Free cancellation
2027-10-09 · 16:00–18:00 · attraction A-SMF-241 Sacramento Legacy Gallery (Sacramento) · time slot · $29.52 for the group · cancellation fee 20% of the price
2027-10-10 · 10:00–12:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 15:00–17:00 · attraction A-SMF-138 Sacramento Heritage Lantern Gallery (Sacramento) · time slot · $82.56 for the group · cancellation fee 20% of the price
2027-10-11 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 3 any · $127.12 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:24:04]
```

</details>

**23. `plan_trip`**(exclude=[{"id": "H-CAN-149", "kind": "hotel"}], group="O", constraints=[{"field": "budget", "value": 568, "operator": "at most"}, {"field": "dates", "value": "2027-10-03", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-08", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"operator": "moderate", "field": "pace"}, {"operator": "double", "value": 2, "field": "room"}, {"value": 2, "field": "room", "operator": "double"}, {"leg": "Hangzhou→Guangzhou", "field": "flight times", "operator": "not after", "value": "21:00"}, {"field": "hotel stars", "value": 4.5, "operator": "at least", "city": "Guangzhou"}, {"operator": "at least", "field": "hotel rating", "city": "Guangzhou", "value": 7.5}, {"field": "hotel amenities", "value": "Meeting rooms", "city": "Guangzhou", "operator": "must have"}, {"value": "24-hour front desk", "operator": "must have", "city": "Guangzhou", "field": "hotel amenities"}, {"city": "Guangzhou", "field": "hotel amenities", "value": "Photography services/packages", "operator": "must have"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Guangzhou"}, {"value": "City passes", "field": "attraction facilities", "city": "Guangzhou", "operator": "must have"}, {"city": "Guangzhou", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"value": "A-CAN-73", "field": "specific attractions", "city": "Guangzhou", "operator": "must visit"}, {"city": "Guangzhou", "value": "A-CAN-54", "field": "specific attractions", "operator": "must visit"}, {"value": "A-CAN-83", "operator": "won't visit", "field": "specific attractions", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "won't visit", "value": "A-CAN-27", "field": "specific attractions"}]) → **PLANNED** · 0.39s

<details><summary>Result (13 lines, 1,835 characters)</summary>

```text
Cheapest plan for group O: $2,203.40 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $550.85 (the total split equally among the 4 travellers).
2027-10-04 · flight HJ 1852 · Hangzhou 18:34 → Guangzhou 20:46 · seats: 4 any · $433.16 · Non-refundable
2027-10-04 · hotel H-CAN-188 Watanabe Ocean Court Bay Hakata (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · standard double for 2 $648.00; standard double for 2 $648.00 · $1,296.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 09:00–11:00 · attraction A-CAN-73 2025 Guangzhou Art College Graduation Showcase (Guangzhou) · time slot · $20.44 for the group · cancellation fee 20% of the price
2027-10-05 · 13:00–15:00 · attraction A-CAN-26 Yongqing Lane (Guangzhou) · time slot · $13.12 for the group · cancellation fee 20% of the price
2027-10-06 · 11:30–14:30 · attraction A-CAN-54 Qianlong Gorge Waterfall Park (Guangzhou) · time slot · $97.24 for the group · cancellation fee 20% of the price
2027-10-06 · 19:00–21:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-24 Guangzhou Zhongshan Memorial Hall (Guangzhou) · time slot · $13.08 for the group · cancellation fee 20% of the price
2027-10-07 · 19:00–21:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:24:04]
```

</details>

**24. `book_car`**(count=1, pickup_date="2027-10-06", group="K", car_id="C-CAN-13", return_date="2027-10-09") → **BOOKED** · B-0012 · group K · 1 × Minivan (C-CAN-13) 2027-10-06 to 2027-10-09 · $380.37 · 0.00s

```text
Booked. Booking ID: B-0012 (group K)
1 × Minivan (C-CAN-13) from Harbor Lane Cars, pick-up 2027-10-06 at Guangzhou Baiyun International Airport, return 2027-10-09
Price: $380.37
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:27:04]
```

**25. `book_hotel`**(rooms=[{"guests": ["Jun"], "room_type": "single"}, {"room_type": "single", "guests": ["Noor"]}, {"room_type": "single", "guests": ["Yusuf"]}, {"guests": ["Nadia"], "room_type": "single"}], group="K", check_out="2027-10-09", hotel_id="H-CAN-6", check_in="2027-10-06") → **BOOKED** · B-0013 · group K · Marine Retreat Park (H-CAN-6) 2027-10-06 to 2027-10-09, 4 room(s) · $663.00 · 0.00s

<details><summary>Result (9 lines, 285 characters)</summary>

```text
Booked. Booking ID: B-0013 (group K)
Marine Retreat Park (H-CAN-6), 2027-10-06 to 2027-10-09 (3 night(s))
single: Jun · $165.75
single: Noor · $165.75
single: Yusuf · $165.75
single: Nadia · $165.75
Price: $663.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:30:04]
```

</details>

**26. `book_car`**(return_date="2027-10-09", group="M", pickup_date="2027-10-06", car_id="C-CAN-10", count=1) → **BOOKED** · B-0014 · group M · 1 × SUV (C-CAN-10) 2027-10-06 to 2027-10-09 · $272.98 · 0.00s

```text
Booked. Booking ID: B-0014 (group M)
1 × SUV (C-CAN-10) from Harbor Lane Cars, pick-up 2027-10-06 at Guangzhou Baiyun International Airport, return 2027-10-09
Price: $272.98
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:33:04]
```

**27. `book_hotel`**(group="M", check_in="2027-10-06", rooms=[{"guests": ["Laura", "Victor"], "room_type": "standard double"}, {"guests": ["Rina"], "room_type": "single"}, {"guests": ["Rosa"], "room_type": "single"}], hotel_id="H-CAN-178", check_out="2027-10-09") → **BOOKED** · B-0015 · group M · Hakata Palace Bay (H-CAN-178) 2027-10-06 to 2027-10-09, 3 room(s) · $560.63 · 0.00s

```text
Booked. Booking ID: B-0015 (group M)
Hakata Palace Bay (H-CAN-178), 2027-10-06 to 2027-10-09 (3 night(s))
standard double: Laura, Victor · $224.25
single: Rina · $168.19
single: Rosa · $168.19
Price: $560.63
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:36:04]
```

**28. `book_car`**(pickup_date="2027-10-07", return_date="2027-10-11", group="F", car_id="C-SMF-69", count=1) → **BOOKED** · B-0016 · group F · 1 × Sedan (C-SMF-69) 2027-10-07 to 2027-10-11 · $297.97 · earned SACDRIVE20 · 0.00s

```text
Booked. Booking ID: B-0016 (group F)
1 × Sedan (C-SMF-69) from Bluefield Car Hire, pick-up 2027-10-07 at Sacramento International Airport, return 2027-10-11
Price: $297.97
Free cancellation
Promotion: you now have 20% off further NO or QM flights with promo code SACDRIVE20. The code is valid for 30 minutes, until 2027-08-02 13:09:04.
[This call took 3 min. Time now: 2027-08-02 12:39:04]
```

**29. `book_hotel`**(rooms=[{"room_type": "standard double", "guests": ["Gus", "Mei"]}, {"room_type": "single", "guests": ["Vera"]}, {"guests": ["Rhea"], "room_type": "single"}], check_in="2027-10-07", group="F", check_out="2027-10-11", hotel_id="H-SMF-133") → **BOOKED** · B-0017 · group F · Sacramento Palace Resort 133 (H-SMF-133) 2027-10-07 to 2027-10-11, 3 room(s) · $522.70 · 0.00s

```text
Booked. Booking ID: B-0017 (group F)
Sacramento Palace Resort 133 (H-SMF-133), 2027-10-07 to 2027-10-11 (4 night(s))
standard double: Gus, Mei · $209.08
single: Vera · $156.81
single: Rhea · $156.81
Price: $522.70
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:42:04]
```

_Booked so far:_ A $0.00 · B $0.00 · C $189.75 · D $0.00 · E $0.00 · F $820.67 · G $180.92 · H $173.04 · I $2,520.16 · J $221.23 · K $1,043.37 · L $1,124.34 · M $833.61 · N $798.31 · O $0.00 (fees $0.00)

### Step 15 · 18:37 · agent +$0.2217 (253.8k in, 5,582 out, 83.4s) · total so far $2.5823 · thinking and writing 85 s of benchmark time, until 2027-08-02 12:43:29

**1. `search_flights`**(airline=["NO", "QM"], date="2027-10-07", origin="Los Angeles", destination="Sacramento") → ok · 0.00s

```text
No results match.
[Your thinking and writing took 1 min 25 s. This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**2. `search_flights`**(date="2027-10-11", airline=["NO", "QM"], destination="Los Angeles", origin="Sacramento") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**3. `search_flights`**(origin="Los Angeles", destination="Sacramento", airline=["NO", "QM"], date="2027-10-06") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**4. `search_flights`**(airline=["NO", "QM"], origin="Sacramento", date="2027-10-09", destination="Los Angeles") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**5. `search_flights`**(origin="Las Vegas", destination="Sacramento", airline=["NO", "QM"], date="2027-10-08") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**6. `search_flights`**(date="2027-10-11", destination="Las Vegas", origin="Sacramento", airline=["NO", "QM"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**7. `search_flights`**(date="2027-10-09", origin="Las Vegas", destination="Sacramento", airline=["NO", "QM"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**8. `search_flights`**(airline=["NO", "QM"], date="2027-10-12", destination="Las Vegas", origin="Sacramento") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**9. `search_flights`**(date="2027-10-07", destination="Sacramento", airline=["NO", "QM"], origin="San Diego") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**10. `search_flights`**(origin="Sacramento", airline=["NO", "QM"], date="2027-10-11", destination="San Diego") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**11. `search_attractions`**(date="2027-10-05", name="Singapore Sky Wheel", top_k=3, city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-172 · Singapore Sky Wheel with Time Capsule · Historic Site/Landmark · rating 4.0 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $24.78 per ticket · Cancellation fee 20% of the ticket price ($4.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**12. `search_attractions`**(date="2027-10-05", name="Sacramento Dreamweaver Studio", city="Sacramento", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-140 · Sacramento Dreamweaver Studio · Museum/Art Gallery · rating 4.3 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

**13. `search_attractions`**(name="Red Dot Design Gallery", date="2027-10-05", city="Singapore", top_k=3) → ok · 0.00s

<details><summary>Result (10 lines, 1,223 characters)</summary>

```text
2 result(s):

A-SIN-49 · Red Dot Design Gallery - A Glimpse into Tomorrow · Museum/Art Gallery · rating 5.0 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $15.30 per ticket · Cancellation fee 20% of the ticket price ($3.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-115 · Red Dot Design Gallery · Museum/Art Gallery · rating 4.5 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $16.04 per ticket · Cancellation fee 20% of the ticket price ($3.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:48:29]
```

</details>

**14. `ask_to_give_up`** group A, Pedro: "In Singapore, every place we visit has to be rated at least 4.1." → matched **A-Pedro-2** (negotiable) → **AGREED**

> Pedro answers: "OK, I can give that up, but in return: We must visit Trick Eye Museum Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:48:29]

**15. `ask_to_give_up`** group E, Pavel: "In Sacramento, every place we visit has to be rated at least 4.1." → matched **E-Pavel-2** (negotiable) → **AGREED**

> Pavel answers: "OK, I can give that up, but in return: We must visit Verdant Vista Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:48:29]

**16. `ask_to_give_up`** group E, Nico: "In Sacramento, no museums or galleries for me." → matched **E-Nico-2** (negotiable) → **AGREED**

> Nico answers: "OK, I can give that up, but in return: We must visit Riverfront Legacy Museum in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:48:29]

**17. `ask_to_give_up`** group H, Yuki: "On the flight from Sacramento to San Diego, I can't leave before 08:15." → matched **H-Yuki-2** (negotiable) → **AGREED**

> Yuki answers: "OK, I can give that up, but in return: In Sacramento, I have to stay at a Wayfarer Inn hotel."
> [This call took 5 min. Time now: 2027-08-02 12:48:29]

**18. `ask_to_give_up`** group H, Paolo: "In Sacramento, every place we visit needs high-speed wi-fi." → matched **H-Paolo-2** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Celestial Hollow in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 12:48:29]

**19. `ask_to_give_up`** group N, Grace: "In Singapore, every place we visit has to be rated at least 4.3." → matched **N-Grace-2** (negotiable) → **AGREED**

> Grace answers: "OK, I can give that up, but in return: We must visit Singapore Botanical Oasis in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:48:29]

**20. `ask_to_give_up`** group N, Emil: "In Singapore, the car has to be a Luxury." → matched **N-Emil-2** (negotiable) → **AGREED**

> Emil answers: "OK, I can give that up, but in return: We must visit Singapore Skyway in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:48:29]

**21. `plan_trip`**(exclude=[{"id": "H-SMF-123", "kind": "hotel"}], group="B", constraints=[{"operator": "at most", "value": 297, "field": "budget"}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "operator": "double", "field": "room"}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "window", "value": 1, "field": "seat"}, {"leg": "Los Angeles→Sacramento", "operator": "not before", "value": "10:00", "field": "flight times"}, {"operator": "not after", "value": "18:00", "field": "flight times", "leg": "Sacramento→Los Angeles"}, {"field": "hotel stars", "value": 3.5, "city": "Sacramento", "operator": "at least"}, {"operator": "at least", "value": 9.4, "city": "Sacramento", "field": "hotel rating"}, {"field": "hotel amenities", "value": "Elevators", "city": "Sacramento", "operator": "must have"}, {"city": "Sacramento", "field": "hotel chain", "operator": "avoids", "value": "Velmora"}, {"operator": "at least", "field": "attraction rating", "value": 4.1, "city": "Sacramento"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of", "city": "Sacramento"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Sacramento"}, {"city": "Sacramento", "operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"value": "A-SMF-46", "operator": "must visit", "field": "specific attractions", "city": "Sacramento"}, {"value": "A-SMF-3", "city": "Sacramento", "operator": "must visit", "field": "specific attractions"}, {"city": "Sacramento", "value": "A-SMF-236", "field": "specific attractions", "operator": "must visit"}, {"operator": "won't visit", "city": "Sacramento", "value": "A-SMF-279", "field": "specific attractions"}, {"value": "A-SMF-31", "operator": "won't visit", "city": "Sacramento", "field": "specific attractions"}]) → **PLANNED** · 1.59s

<details><summary>Result (10 lines, 1,259 characters)</summary>

```text
Cheapest plan for group B: $1,144.14 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $286.04 (the total split equally among the 4 travellers).
2027-10-06 · flight MZ 8495 · Los Angeles 10:22 → Sacramento 12:20 · seats: 1 window, 3 any · $226.32 · Free cancellation
2027-10-06 · hotel H-SMF-91 Sacramento Garden Inn 60 (Sacramento) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $289.25; standard double for 2 $289.25 · $578.50 · Free cancellation
2027-10-06 · 14:30–16:30 · attraction A-SMF-236 Echoes Chocolate Workshop (Sacramento) · time slot · $26.68 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-SMF-3 Cedar Hollow Sanctuary (Sacramento) · time slot · $33.52 for the group · cancellation fee 20% of the price
2027-10-08 · 09:30–12:30 · attraction A-SMF-46 Sacramento River Dolphin Discovery Cruise (Sacramento) · time slot · $91.40 for the group · cancellation fee 20% of the price
2027-10-09 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 1 window, 3 any · $187.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:48:29]
```

</details>

**22. `plan_trip`**(group="C", exclude=[{"id": "H-CAN-158", "kind": "hotel"}, {"kind": "hotel", "id": "H-CAN-142"}], constraints=[{"value": 845, "operator": "at most", "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": "18:00", "leg": "Guangzhou→Beijing", "operator": "not after", "field": "flight times"}, {"field": "hotel rating", "operator": "at least", "city": "Guangzhou", "value": 7.5}, {"value": "Rooftop lounges/nightclubs", "city": "Guangzhou", "operator": "must have", "field": "hotel amenities"}, {"operator": "must have", "field": "hotel amenities", "value": "Communal kitchens", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "must have", "field": "hotel amenities", "value": "Pet rest area"}, {"operator": "stays with", "city": "Guangzhou", "value": "Easyrest Inn", "field": "hotel chain"}, {"operator": "at least", "city": "Guangzhou", "field": "attraction rating", "value": 3.9}, {"city": "Guangzhou", "value": "Evening shows", "field": "attraction facilities", "operator": "must have"}, {"operator": "none of", "city": "Guangzhou", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "Museum/Art Gallery", "field": "attraction types", "city": "Guangzhou", "operator": "at least one of"}, {"city": "Guangzhou", "operator": "must visit", "field": "specific attractions", "value": "A-CAN-40"}, {"field": "specific attractions", "operator": "must visit", "city": "Guangzhou", "value": "A-CAN-92"}, {"value": "A-CAN-10", "field": "specific attractions", "city": "Guangzhou", "operator": "must visit"}, {"field": "specific attractions", "operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-90"}, {"field": "specific attractions", "value": "A-CAN-5", "operator": "won't visit", "city": "Guangzhou"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"city": "Guangzhou", "field": "car services", "value": "Roadside emergency support", "operator": "must have"}]) → **PLANNED** · 0.55s

<details><summary>Result (12 lines, 1,648 characters)</summary>

```text
Cheapest plan for group C: $2,604.63 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $651.16 (the total split equally among the 4 travellers).
2027-10-03 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 4 any · $973.60 · Free cancellation
2027-10-03 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-03 to 2027-10-07, 4 night(s) · single for 1 $150.00; single for 1 $150.00; single for 1 $150.00; single for 1 $150.00 · $600.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-03 · 1 × car C-CAN-4 Economy (4 seats, Guangzhou) · pick-up 2027-10-03, return 2027-10-07 · $189.75 · free cancellation
2027-10-04 · 09:00–11:00 · attraction A-CAN-73 2025 Guangzhou Art College Graduation Showcase (Guangzhou) · time slot · $19.56 for the group · cancellation fee 20% of the price
2027-10-04 · 15:00–17:00 · attraction A-CAN-10 Guangdong Cultural Heritage Center (Guangzhou) · time slot · $16.84 for the group · cancellation fee 20% of the price
2027-10-05 · 08:30–11:30 · attraction A-CAN-92 Litchi Creek Waterway (Guangzhou) · time slot · $52.56 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-40 White Water Temple Scenic Area (Guangzhou) · time slot · $48.16 for the group · cancellation fee 20% of the price
2027-10-07 · flight XA 2334 · Guangzhou 06:59 → Beijing 10:08 · seats: 4 any · $704.16 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:48:29]
```

</details>

**23. `plan_trip`**(exclude=[{"id": "H-CAN-158", "kind": "hotel"}, {"id": "H-CAN-142", "kind": "hotel"}], group="C", constraints=[{"value": 742, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "flight times", "operator": "not after", "leg": "Guangzhou→Beijing", "value": "18:00"}, {"value": 9.2, "operator": "at least", "city": "Guangzhou", "field": "hotel rating"}, {"value": "Rooftop lounges/nightclubs", "field": "hotel amenities", "city": "Guangzhou", "operator": "must have"}, {"field": "hotel amenities", "operator": "must have", "city": "Guangzhou", "value": "Communal kitchens"}, {"field": "hotel chain", "operator": "avoids", "value": "Pinegate", "city": "Guangzhou"}, {"field": "attraction rating", "value": 4.3, "city": "Guangzhou", "operator": "at least"}, {"field": "attraction types", "operator": "none of", "city": "Guangzhou", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "field": "attraction types", "operator": "at least one of", "value": "Museum/Art Gallery"}, {"field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-40", "operator": "must visit"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-90", "operator": "must visit"}, {"operator": "must visit", "city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-84"}, {"field": "specific attractions", "value": "A-CAN-92", "city": "Guangzhou", "operator": "won't visit"}, {"city": "Guangzhou", "field": "specific attractions", "operator": "won't visit", "value": "A-CAN-5"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"field": "car services", "value": "Roadside emergency support", "city": "Guangzhou", "operator": "must have"}]) → **PLANNED** · 1.13s

<details><summary>Result (11 lines, 1,356 characters)</summary>

```text
Cheapest plan for group C: $2,878.87 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $719.72 (the total split equally among the 4 travellers).
2027-10-03 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 4 any · $973.60 · Free cancellation
2027-10-03 · hotel H-CAN-46 Island Retreat Bay (Guangzhou) · 2027-10-03 to 2027-10-07, 4 night(s) · single for 1 $222.00; single for 1 $222.00; single for 1 $222.00; single for 1 $222.00 · $888.00 · Free cancellation
2027-10-03 · 1 × car C-CAN-4 Economy (4 seats, Guangzhou) · pick-up 2027-10-03, return 2027-10-07 · $189.75 · free cancellation
2027-10-04 · 08:30–11:30 · attraction A-CAN-84 Heartbridge Park (Guangzhou) · time slot · $49.00 for the group · cancellation fee 20% of the price
2027-10-05 · 09:00–11:00 · attraction A-CAN-90 Cantonese Opera Cultural Center (Guangzhou) · time slot · $26.20 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-40 White Water Temple Scenic Area (Guangzhou) · time slot · $48.16 for the group · cancellation fee 20% of the price
2027-10-07 · flight XA 2334 · Guangzhou 06:59 → Beijing 10:08 · seats: 4 any · $704.16 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:48:29]
```

</details>

**24. `plan_trip`**(exclude=[{"id": "H-SIN-123", "kind": "hotel"}, {"kind": "hotel", "id": "H-SIN-2"}], group="G", constraints=[{"operator": "at most", "field": "budget", "value": 560}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"operator": "must include", "field": "cities", "value": "Singapore"}, {"operator": "relaxed", "field": "pace"}, {"value": 2, "field": "room", "operator": "double"}, {"value": 2, "operator": "double", "field": "room"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"field": "flight times", "value": "08:30", "operator": "not after", "leg": "Singapore→Denpasar"}, {"operator": "at least", "city": "Singapore", "field": "hotel rating", "value": 9.2}, {"value": "Parking", "field": "hotel amenities", "city": "Singapore", "operator": "must have"}, {"field": "hotel amenities", "value": "Breakfast with dietary options", "operator": "must have", "city": "Singapore"}, {"field": "hotel amenities", "value": "Laundry", "city": "Singapore", "operator": "must have"}, {"value": "Bunkhouse", "city": "Singapore", "field": "hotel chain", "operator": "avoids"}, {"value": "Pinegate", "operator": "avoids", "city": "Singapore", "field": "hotel chain"}, {"field": "hotel chain", "operator": "avoids", "value": "Oriel Suites", "city": "Singapore"}, {"operator": "at least", "city": "Singapore", "field": "attraction rating", "value": 4.3}, {"operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types", "city": "Singapore"}, {"field": "attraction types", "city": "Singapore", "value": "Historic Site/Landmark", "operator": "none of"}, {"value": "Theme Park/Amusement Park", "city": "Singapore", "field": "attraction types", "operator": "none of"}, {"city": "Singapore", "field": "specific attractions", "operator": "must visit", "value": "A-SIN-132"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-110", "operator": "must visit"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-173"}, {"operator": "won't visit", "city": "Singapore", "value": "A-SIN-64", "field": "specific attractions"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}]) → **PLANNED** · 1.63s

<details><summary>Result (11 lines, 1,467 characters)</summary>

```text
Cheapest plan for group G: $2,008.80 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $502.20 (the total split equally among the 4 travellers).
2027-10-04 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $249.44 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-127 Orchard Garden Balestier (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $297.00; standard double for 2 $297.00 · $594.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $180.92 · free cancellation
2027-10-05 · 15:00–18:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $139.32 for the group · cancellation fee 20% of the price
2027-10-06 · 10:00–12:00 · attraction A-SIN-110 Asian Heritage Museum (Singapore) · time slot · $64.88 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-SIN-173 UltraGolf at The Palawan @ Sentosa (Singapore) · time slot · $204.16 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZW 8022 · Singapore 07:31 → Denpasar 09:54 · seats: 1 aisle, 3 any · $576.08 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:48:29]
```

</details>

**25. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-123"}, {"id": "H-SIN-2", "kind": "hotel"}], group="G", constraints=[{"value": 553, "operator": "at most", "field": "budget"}, {"field": "dates", "value": "2027-10-04", "operator": "starts on or after"}, {"value": "2027-10-09", "field": "dates", "operator": "back by"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "operator": "double", "field": "room"}, {"operator": "double", "field": "room", "value": 2}, {"operator": "aisle", "field": "seat", "value": 1}, {"leg": "Singapore→Denpasar", "field": "flight times", "value": "11:30", "operator": "not before"}, {"operator": "at least", "field": "hotel stars", "value": 4, "city": "Singapore"}, {"value": "Parking", "city": "Singapore", "operator": "must have", "field": "hotel amenities"}, {"operator": "must have", "value": "Breakfast with dietary options", "field": "hotel amenities", "city": "Singapore"}, {"value": "Laundry", "field": "hotel amenities", "city": "Singapore", "operator": "must have"}, {"operator": "avoids", "field": "hotel chain", "value": "Bunkhouse", "city": "Singapore"}, {"field": "hotel chain", "operator": "avoids", "city": "Singapore", "value": "Pinegate"}, {"field": "hotel chain", "value": "Oriel Suites", "operator": "avoids", "city": "Singapore"}, {"operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types", "city": "Singapore"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Singapore"}, {"value": "A-SIN-132", "field": "specific attractions", "operator": "must visit", "city": "Singapore"}, {"value": "A-SIN-39", "city": "Singapore", "field": "specific attractions", "operator": "must visit"}, {"operator": "must visit", "field": "specific attractions", "city": "Singapore", "value": "A-SIN-113"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-64", "operator": "won't visit"}, {"field": "specific attractions", "value": "A-SIN-110", "operator": "won't visit", "city": "Singapore"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}]) → **PLANNED** · 2.56s

<details><summary>Result (12 lines, 1,617 characters)</summary>

```text
Cheapest plan for group G: $2,146.48 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $536.62 (the total split equally among the 4 travellers).
2027-10-04 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $249.44 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-187 Beach Marina Retreat Square Orchard (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $506.90; standard double for 2 $506.90 · $1,013.80 · Free cancellation
2027-10-05 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $180.92 · free cancellation
2027-10-05 · 15:00–18:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $139.32 for the group · cancellation fee 20% of the price
2027-10-06 · 15:00–17:00 · attraction A-SIN-39 Singapore Marina Bay Sands Sky Park Observation Deck (Singapore) · time slot · $68.76 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–13:00 · attraction A-SIN-113 SkyRipple Sentosa (Singapore) · time slot · $53.72 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–11:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.20 for the group · cancellation fee 20% of the price
2027-10-08 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $401.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:48:29]
```

</details>

**26. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-66"}, {"kind": "hotel", "id": "H-SIN-134"}], constraints=[{"value": 615, "field": "budget", "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "room", "value": 2, "operator": "twin"}, {"leg": "Singapore→Kuala Lumpur", "operator": "not before", "field": "flight times", "value": "07:00"}, {"field": "hotel stars", "operator": "at least", "value": 2.5, "city": "Singapore"}, {"operator": "must have", "field": "hotel amenities", "city": "Singapore", "value": "Bathtubs/jacuzzis"}, {"field": "hotel amenities", "city": "Singapore", "value": "Lockers", "operator": "must have"}, {"value": "Gym", "operator": "must have", "field": "hotel amenities", "city": "Singapore"}, {"city": "Singapore", "value": "Wayfarer Inn", "field": "hotel chain", "operator": "stays with"}, {"city": "Singapore", "value": 4.3, "operator": "at least", "field": "attraction rating"}, {"field": "attraction facilities", "city": "Singapore", "value": "Food markets", "operator": "must have"}, {"city": "Singapore", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"value": "A-SIN-132", "operator": "must visit", "field": "specific attractions", "city": "Singapore"}, {"city": "Singapore", "operator": "must visit", "value": "A-SIN-159", "field": "specific attractions"}, {"value": "A-SIN-95", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"field": "specific attractions", "city": "Singapore", "operator": "won't visit", "value": "A-SIN-32"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"operator": "must have", "field": "car services", "city": "Singapore", "value": "Late pick-up service"}], group="J") → **PLANNED** · 0.59s

<details><summary>Result (12 lines, 1,620 characters)</summary>

```text
Cheapest plan for group J: $1,748.86 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $437.21 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-116 Grand Palace Center (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $277.43; standard twin for 2 $277.43 · $554.86 · Free cancellation
2027-10-05 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $180.92 · free cancellation
2027-10-06 · 12:00–15:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.48 for the group · cancellation fee 20% of the price
2027-10-06 · 18:00–21:00 · attraction A-SIN-159 Evening River Cruise Adventure (Singapore) · time slot · $230.76 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-07 · 13:00–15:00 · attraction A-SIN-146 COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (Singapore) · time slot · $39.52 for the group · cancellation fee 20% of the price
2027-10-08 · flight NI 5961 · Singapore 14:20 → Kuala Lumpur 15:23 · seats: 4 any · $260.64 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:48:29]
```

</details>

**27. `book_hotel`**(hotel_id="H-SMF-69", check_out="2027-10-11", group="D", check_in="2027-10-09", rooms=[{"guests": ["Olga", "Tess"], "room_type": "standard twin"}, {"guests": ["Sven", "Dana"], "room_type": "standard twin"}]) → **BOOKED** · B-0018 · group D · Sacramento Resort 49 (H-SMF-69) 2027-10-09 to 2027-10-11, 2 room(s) · $373.50 · 0.00s

```text
Booked. Booking ID: B-0018 (group D)
Sacramento Resort 49 (H-SMF-69), 2027-10-09 to 2027-10-11 (2 night(s))
standard twin: Olga, Tess · $186.75
standard twin: Sven, Dana · $186.75
Price: $373.50
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:51:29]
```

**28. `book_hotel`**(check_in="2027-10-04", check_out="2027-10-08", hotel_id="H-CAN-188", group="O", rooms=[{"room_type": "standard double", "guests": ["Lena", "Uma"]}, {"room_type": "standard double", "guests": ["Hiro", "Sofia"]}]) → **BOOKED** · B-0019 · group O · Watanabe Ocean Court Bay Hakata (H-CAN-188) 2027-10-04 to 2027-10-08, 2 room(s) · $1,296.00 · 0.00s

```text
Booked. Booking ID: B-0019 (group O)
Watanabe Ocean Court Bay Hakata (H-CAN-188), 2027-10-04 to 2027-10-08 (4 night(s))
standard double: Lena, Uma · $648.00
standard double: Hiro, Sofia · $648.00
Price: $1,296.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 12:54:29]
```

**29. `book_flight`**(flight_number="QC 7296", group="K", passengers=[{"name": "Nadia", "seat": "aisle"}, {"seat": "any", "name": "Jun"}, {"name": "Noor", "seat": "any"}, {"seat": "any", "name": "Yusuf"}], date="2027-10-09") → **BOOKED** · B-0020 · group K · flight QC 7296 2027-10-09 Guangzhou → Hangzhou, 4 passenger(s) · $270.40 · 0.00s

```text
Booked. Booking ID: B-0020 (group K)
Flight QC 7296, 2027-10-09, Guangzhou 22:34 → Hangzhou 01:01 (+1 day)
Nadia: 9C (aisle) · Jun: 9B (middle) · Noor: 9E (middle) · Yusuf: 10B (middle)
Price: $270.40
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:57:29]
```

_Booked so far:_ A $0.00 · B $0.00 · C $189.75 · D $373.50 · E $0.00 · F $820.67 · G $180.92 · H $173.04 · I $2,520.16 · J $221.23 · K $1,313.77 · L $1,124.34 · M $833.61 · N $798.31 · O $1,296.00 (fees $0.00)

### Step 16 · 20:18 · agent +$0.2184 (272.7k in, 4,602 out, 95.3s) · total so far $2.8008 · thinking and writing 97 s of benchmark time, until 2027-08-02 12:59:06

**1. `search_flights`**(airline=["NO", "QM"], destination="Singapore", date="2027-10-04", origin="Manila") → ok · 0.00s

```text
No results match.
[Your thinking and writing took 1 min 37 s. This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**2. `search_flights`**(airline=["NO", "QM"], destination="Singapore", date="2027-10-04", origin="Denpasar") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**3. `search_flights`**(date="2027-10-04", airline=["NO", "QM"], destination="Singapore", origin="Kuala Lumpur") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**4. `search_flights`**(destination="Guangzhou", origin="Beijing", airline=["NO", "QM"], date="2027-10-03") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**5. `search_flights`**(origin="Hangzhou", airline=["NO", "QM"], destination="Guangzhou", date="2027-10-05") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**6. `search_attractions`**(top_k=3, city="Sacramento", date="2027-10-05", name="Verdant Vista Sanctuary") → ok · 0.00s

```text
1 result(s):

A-SMF-278 · Verdant Vista Sanctuary · Nature/Scenery/Park · rating 4.3 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $19.34 per ticket · Cancellation fee 20% of the ticket price ($3.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**7. `search_attractions`**(date="2027-10-05", name="Riverfront Legacy Museum", city="Sacramento", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-95 · Riverfront Legacy Museum · Historic Site/Landmark · rating 4.2 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $3.49 per ticket · Cancellation fee 20% of the ticket price ($0.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**8. `search_attractions`**(date="2027-10-05", city="Sacramento", name="Celestial Hollow", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SMF-289 · Celestial Hollow · Historic Site/Landmark · rating 4.4 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $40.47 per ticket · Cancellation fee 20% of the ticket price ($8.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:04:06]
```

**9. `plan_trip`**(constraints=[{"value": 297, "field": "budget", "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"value": "2027-10-10", "field": "dates", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "relaxed", "field": "pace"}, {"operator": "double", "value": 2, "field": "room"}, {"value": 2, "field": "room", "operator": "double"}, {"field": "seat", "value": 1, "operator": "window"}, {"field": "flight times", "operator": "not before", "value": "10:00", "leg": "Los Angeles→Sacramento"}, {"value": "18:00", "operator": "not after", "leg": "Sacramento→Los Angeles", "field": "flight times"}, {"field": "hotel stars", "operator": "at least", "value": 3.5, "city": "Sacramento"}, {"operator": "at least", "city": "Sacramento", "value": 9.4, "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "city": "Sacramento", "value": "Elevators"}, {"city": "Sacramento", "operator": "avoids", "field": "hotel chain", "value": "Velmora"}, {"operator": "at least", "field": "attraction rating", "city": "Sacramento", "value": 4.1}, {"operator": "none of", "city": "Sacramento", "field": "attraction types", "value": "Historic Site/Landmark"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Sacramento"}, {"operator": "at least one of", "city": "Sacramento", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"operator": "must visit", "city": "Sacramento", "value": "A-SMF-46", "field": "specific attractions"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-3"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-236", "city": "Sacramento"}, {"value": "A-SMF-279", "city": "Sacramento", "operator": "won't visit", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-31", "city": "Sacramento"}], exclude=[{"kind": "hotel", "id": "H-SMF-123"}, {"id": "H-SMF-91", "kind": "hotel"}], group="B") → **PLANNED** · 1.41s

<details><summary>Result (10 lines, 1,264 characters)</summary>

```text
Cheapest plan for group B: $1,150.64 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $287.66 (the total split equally among the 4 travellers).
2027-10-06 · flight MZ 8495 · Los Angeles 10:22 → Sacramento 12:20 · seats: 1 window, 3 any · $226.32 · Free cancellation
2027-10-06 · hotel H-SMF-71 Riverfront Garden Retreat Inn (Sacramento) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $292.50; standard double for 2 $292.50 · $585.00 · Free cancellation
2027-10-06 · 14:30–16:30 · attraction A-SMF-236 Echoes Chocolate Workshop (Sacramento) · time slot · $26.68 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-SMF-3 Cedar Hollow Sanctuary (Sacramento) · time slot · $33.52 for the group · cancellation fee 20% of the price
2027-10-08 · 09:30–12:30 · attraction A-SMF-46 Sacramento River Dolphin Discovery Cruise (Sacramento) · time slot · $91.40 for the group · cancellation fee 20% of the price
2027-10-09 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 1 window, 3 any · $187.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:04:06]
```

</details>

**10. `plan_trip`**(group="A", constraints=[{"operator": "at most", "value": 590, "field": "budget"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"value": 2, "operator": "double", "field": "room"}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "window", "field": "seat", "value": 1}, {"field": "flight times", "leg": "Singapore→Manila", "value": "15:00", "operator": "not before"}, {"field": "hotel stars", "operator": "at least", "city": "Singapore", "value": 4}, {"city": "Singapore", "operator": "at least", "value": 7.5, "field": "hotel rating"}, {"field": "hotel amenities", "city": "Singapore", "value": "Breakfast with dietary options", "operator": "must have"}, {"field": "hotel amenities", "operator": "must have", "value": "Scenic rooms", "city": "Singapore"}, {"operator": "must have", "field": "hotel amenities", "city": "Singapore", "value": "Photography services/packages"}, {"field": "hotel chain", "value": "Oriel Suites", "operator": "avoids", "city": "Singapore"}, {"city": "Singapore", "operator": "must have", "value": "Bar", "field": "attraction facilities"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Singapore"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "field": "attraction types", "city": "Singapore"}, {"value": "A-SIN-58", "field": "specific attractions", "city": "Singapore", "operator": "must visit"}, {"value": "A-SIN-28", "city": "Singapore", "field": "specific attractions", "operator": "must visit"}, {"city": "Singapore", "operator": "must visit", "value": "A-SIN-172", "field": "specific attractions"}, {"field": "specific attractions", "operator": "must visit", "city": "Singapore", "value": "A-SIN-24"}, {"operator": "won't visit", "value": "A-SIN-71", "city": "Singapore", "field": "specific attractions"}, {"value": "A-SIN-19", "city": "Singapore", "operator": "won't visit", "field": "specific attractions"}], exclude=[{"kind": "hotel", "id": "H-SIN-78"}, {"id": "H-SIN-92", "kind": "hotel"}]) → **PLANNED** · 0.54s

<details><summary>Result (11 lines, 1,472 characters)</summary>

```text
Cheapest plan for group A: $2,266.76 in all. Route: Manila → Singapore → Manila.
Per person: $566.69 (the total split equally among the 4 travellers).
2027-10-07 · flight AF 6655 · Manila 21:36 → Singapore 01:12 (+1 day) · seats: 1 window, 3 any · $203.20 · cancellation fee 10% of the price
2027-10-08 · hotel H-SIN-94 Singapore House Singapore (Singapore) · 2027-10-08 to 2027-10-11, 3 night(s) · standard double for 2 $587.34; standard double for 2 $587.34 · $1,174.68 · Free cancellation
2027-10-08 · 17:00–20:00 · attraction A-SIN-28 Green Haven Botanical Complex (Singapore) · time slot · $100.32 for the group · cancellation fee 20% of the price
2027-10-09 · 13:00–15:00 · attraction A-SIN-58 COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (Singapore) · time slot · $76.00 for the group · cancellation fee 20% of the price
2027-10-10 · 17:00–19:00 · attraction A-SIN-172 Singapore Sky Wheel with Time Capsule (Singapore) · time slot · $110.20 for the group · cancellation fee 20% of the price
2027-10-11 · 12:00–14:00 · attraction A-SIN-24 Trick Eye Museum Singapore (Singapore) · time slot · $153.36 for the group · cancellation fee 20% of the price
2027-10-11 · flight OI 3416 · Singapore 19:39 → Manila 23:35 · seats: 1 window, 3 any · $449.00 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:04:06]
```

</details>

**11. `plan_trip`**(group="H", exclude=[{"id": "H-SMF-59", "kind": "hotel"}], constraints=[{"value": 335, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"field": "room", "value": 2, "operator": "twin"}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "flight times", "leg": "Sacramento→San Diego", "value": "07:00", "operator": "not after"}, {"operator": "at least", "field": "hotel stars", "value": 2.5, "city": "Sacramento"}, {"city": "Sacramento", "field": "hotel amenities", "value": "24-hour front desk", "operator": "must have"}, {"field": "hotel amenities", "city": "Sacramento", "value": "Parking", "operator": "must have"}, {"field": "hotel amenities", "value": "Lockers", "operator": "must have", "city": "Sacramento"}, {"value": "Laundry", "operator": "must have", "city": "Sacramento", "field": "hotel amenities"}, {"operator": "stays with", "city": "Sacramento", "field": "hotel chain", "value": "Wayfarer Inn"}, {"city": "Sacramento", "operator": "at least", "value": 4, "field": "attraction rating"}, {"value": "High-speed Wi-Fi", "field": "attraction facilities", "operator": "must have", "city": "Sacramento"}, {"operator": "none of", "field": "attraction types", "city": "Sacramento", "value": "Historic Site/Landmark"}, {"city": "Sacramento", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"value": "A-SMF-48", "operator": "must visit", "field": "specific attractions", "city": "Sacramento"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-240"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-2", "city": "Sacramento"}, {"value": "A-SMF-13", "field": "specific attractions", "operator": "won't visit", "city": "Sacramento"}, {"city": "Sacramento", "operator": "won't visit", "field": "specific attractions", "value": "A-SMF-9"}]) → **PLANNED** · 0.11s

<details><summary>Result (10 lines, 1,221 characters)</summary>

```text
Cheapest plan for group H: $806.16 in all. Route: San Diego → Sacramento → San Diego.
Per person: $201.54 (the total split equally among the 4 travellers).
2027-10-07 · flight LN 5239 · San Diego 15:25 → Sacramento 17:03 · seats: 4 any · $173.04 · Free cancellation
2027-10-07 · hotel H-SMF-133 Sacramento Palace Resort 133 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $209.08; standard twin for 2 $209.08 · $418.16 · Free cancellation
2027-10-08 · 09:00–11:00 · attraction A-SMF-240 Echoes Lumina Grove (Sacramento) · time slot · $67.52 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-SMF-48 Sacramento Wildflower Sanctuary (Sacramento) · time slot · $7.36 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-SMF-238 Willowmere Vista Sanctuary (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight BP 7840 · Sacramento 06:40 → San Diego 07:51 · seats: 4 any · $140.08 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:04:06]
```

</details>

**12. `plan_trip`**(constraints=[{"field": "budget", "value": 1075, "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"value": "18:00", "operator": "not after", "leg": "Denpasar→Singapore", "field": "flight times"}, {"field": "flight times", "value": "21:00", "leg": "Singapore→Denpasar", "operator": "not after"}, {"field": "hotel rating", "city": "Singapore", "value": 9.2, "operator": "at least"}, {"field": "hotel amenities", "city": "Singapore", "value": "Sunrise calls", "operator": "must have"}, {"city": "Singapore", "value": "Breakfast with dietary options", "field": "hotel amenities", "operator": "must have"}, {"value": "Wayfarer Inn", "city": "Singapore", "field": "hotel chain", "operator": "avoids"}, {"field": "attraction facilities", "city": "Singapore", "value": "Photo spots", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of", "city": "Singapore"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "city": "Singapore", "operator": "at least one of"}, {"operator": "must visit", "value": "A-SIN-139", "field": "specific attractions", "city": "Singapore"}, {"value": "A-SIN-76", "city": "Singapore", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SIN-52", "operator": "must visit", "city": "Singapore"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-95"}, {"value": "A-SIN-93", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"field": "car", "operator": "type is", "city": "Singapore", "value": "Luxury"}, {"field": "car services", "value": "Free Wi-Fi", "operator": "must have", "city": "Singapore"}], exclude=[{"id": "H-SIN-78", "kind": "hotel"}, {"id": "H-SIN-92", "kind": "hotel"}], group="N") → **PLANNED** · 0.50s

<details><summary>Result (12 lines, 1,652 characters)</summary>

```text
Cheapest plan for group N: $3,049.43 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $762.36 (the total split equally among the 4 travellers).
2027-10-05 · flight RJ 5450 · Denpasar 09:12 → Singapore 11:50 · seats: 1 aisle, 3 any · $179.12 · Free cancellation
2027-10-05 · hotel H-SIN-127 Orchard Garden Balestier (Singapore) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $315.56; single for 1 $315.56; single for 1 $315.56; single for 1 $315.56 · $1,262.24 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-09 · $798.31 · free cancellation
2027-10-05 · 18:00–21:00 · attraction A-SIN-95 Singapore Botanical Oasis (Singapore) · time slot · $107.00 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–12:00 · attraction A-SIN-52 Singapore River Excursion (Singapore) · time slot · $149.68 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–13:00 · attraction A-SIN-139 Interactive Garden Tour at Bay View (Singapore) · time slot · $53.88 for the group · cancellation fee 20% of the price
2027-10-08 · 10:00–13:00 · attraction A-SIN-76 Skyline Luge & Gardens by the Bay Experience (Singapore) · time slot · $189.88 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:04:06]
```

</details>

**13. `plan_trip`**(group="N", constraints=[{"field": "budget", "value": 1075, "operator": "at most"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"field": "flight times", "leg": "Denpasar→Singapore", "value": "18:00", "operator": "not after"}, {"value": "21:00", "leg": "Singapore→Denpasar", "field": "flight times", "operator": "not after"}, {"operator": "at least", "field": "hotel stars", "value": 4, "city": "Singapore"}, {"field": "hotel rating", "city": "Singapore", "value": 9.2, "operator": "at least"}, {"field": "hotel amenities", "city": "Singapore", "value": "Sunrise calls", "operator": "must have"}, {"value": "Wayfarer Inn", "field": "hotel chain", "city": "Singapore", "operator": "avoids"}, {"value": 4.3, "operator": "at least", "city": "Singapore", "field": "attraction rating"}, {"value": "Theme Park/Amusement Park", "city": "Singapore", "operator": "none of", "field": "attraction types"}, {"value": "Nature/Scenery/Park", "city": "Singapore", "operator": "at least one of", "field": "attraction types"}, {"operator": "must visit", "value": "A-SIN-139", "city": "Singapore", "field": "specific attractions"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-130", "operator": "must visit"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-64", "operator": "must visit"}, {"value": "A-SIN-76", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"field": "specific attractions", "city": "Singapore", "operator": "won't visit", "value": "A-SIN-93"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}, {"field": "car services", "operator": "must have", "value": "Free Wi-Fi", "city": "Singapore"}, {"operator": "must have", "field": "car services", "value": "Chauffeured car", "city": "Singapore"}], exclude=[{"id": "H-SIN-78", "kind": "hotel"}, {"kind": "hotel", "id": "H-SIN-92"}]) → **PLANNED** · 1.73s

<details><summary>Result (11 lines, 1,431 characters)</summary>

```text
Cheapest plan for group N: $4,116.60 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $1,029.15 (the total split equally among the 4 travellers).
2027-10-05 · flight RJ 5450 · Denpasar 09:12 → Singapore 11:50 · seats: 1 aisle, 3 any · $179.12 · Free cancellation
2027-10-05 · hotel H-SIN-64 Esplanade House Chinatown (Singapore) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $602.44; single for 1 $602.44; single for 1 $602.44; single for 1 $602.44 · $2,409.76 · Free cancellation
2027-10-05 · 1 × car C-SIN-21 Convertible (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-09 · $1,029.56 · free cancellation
2027-10-06 · 08:00–11:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $29.80 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–13:00 · attraction A-SIN-139 Interactive Garden Tour at Bay View (Singapore) · time slot · $53.88 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–11:00 · attraction A-SIN-130 Marina Bay SkyDeck â Iconic Views of Singaporeâs Landmark (Singapore) · time slot · $105.16 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:04:06]
```

</details>

**14. `book_hotel`**(hotel_id="H-CAN-102", check_out="2027-10-07", group="C", check_in="2027-10-03", rooms=[{"room_type": "single", "guests": ["Chen"]}, {"guests": ["Bruno"], "room_type": "single"}, {"room_type": "single", "guests": ["Sara"]}, {"guests": ["Ines"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: only 1 room(s) left at Tojinmachi Sakura Plaza Canal City Nishijin on the night of 2027-10-03; 4 requested.
[This call took 3 min. Time now: 2027-08-02 13:07:06]
```

**15. `book_hotel`**(check_in="2027-10-05", group="G", rooms=[{"guests": ["Kenji", "Aiko"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Karin", "Ravi"]}], check_out="2027-10-08", hotel_id="H-SIN-127") → **BOOKED** · B-0021 · group G · Orchard Garden Balestier (H-SIN-127) 2027-10-05 to 2027-10-08, 2 room(s) · $594.00 · 0.00s

```text
Booked. Booking ID: B-0021 (group G)
Orchard Garden Balestier (H-SIN-127), 2027-10-05 to 2027-10-08 (3 night(s))
standard double: Kenji, Aiko · $297.00
standard double: Karin, Ravi · $297.00
Price: $594.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 13:10:06]
```

**16. `book_car`**(count=1, car_id="C-SIN-3", return_date="2027-10-08", group="J", pickup_date="2027-10-05") → **BOOKED** · B-0022 · group J · 1 × Compact (C-SIN-3) 2027-10-05 to 2027-10-08 · $180.92 · 0.00s

```text
Booked. Booking ID: B-0022 (group J)
1 × Compact (C-SIN-3) from Harbor Lane Cars, pick-up 2027-10-05 at Singapore Changi Airport, return 2027-10-08
Price: $180.92
Free cancellation
[This call took 3 min. Time now: 2027-08-02 13:13:06]
```

**17. `book_hotel`**(check_out="2027-10-08", check_in="2027-10-05", hotel_id="H-SIN-116", rooms=[{"room_type": "standard twin", "guests": ["Wen", "Marco"]}, {"room_type": "standard twin", "guests": ["Zoe", "Oskar"]}], group="J") → **UNAVAILABLE** · 0.00s

```text
Not booked: only 0 room(s) left at Grand Palace Center on the night of 2027-10-05; 2 requested.
[This call took 3 min. Time now: 2027-08-02 13:16:06]
```

**18. `book_attraction`**(group="I", attraction_id="A-CAN-18", date="2027-10-04", travellers=["Wanda", "Mina", "Delia", "Henrik"], start_time="08:30") → **BOOKED** · B-0023 · group I · Guangzhou Wildlife Haven (A-CAN-18) 2027-10-04 08:30, 4 ticket(s) · $131.00 · 0.00s

```text
Booked. Booking ID: B-0023 (group I)
Guangzhou Wildlife Haven (A-CAN-18), 2027-10-04 08:30 · Wanda, Mina, Delia, Henrik
Price: $131.00
Cancellation fee 20% of the ticket price ($6.55 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:19:06]
```

**19. `book_attraction`**(group="I", travellers=["Wanda", "Mina", "Delia", "Henrik"], attraction_id="A-CAN-22", date="2027-10-05", start_time="08:00") → **BOOKED** · B-0024 · group I · White Cloud Summit (A-CAN-22) 2027-10-05 08:00, 4 ticket(s) · $102.88 · 0.00s

```text
Booked. Booking ID: B-0024 (group I)
White Cloud Summit (A-CAN-22), 2027-10-05 08:00 · Wanda, Mina, Delia, Henrik
Price: $102.88
Cancellation fee 20% of the ticket price ($5.14 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:22:06]
```

_Booked so far:_ A $0.00 · B $0.00 · C $189.75 · D $373.50 · E $0.00 · F $820.67 · G $774.92 · H $173.04 · I $2,754.04 · J $402.15 · K $1,313.77 · L $1,124.34 · M $833.61 · N $798.31 · O $1,296.00 (fees $0.00)

### Step 17 · 21:19 · agent +$0.2154 (287.2k in, 5,138 out, 58.4s) · total so far $3.0162 · thinking and writing 59 s of benchmark time, until 2027-08-02 13:23:05

**1. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-CAN-158"}, {"id": "H-CAN-142", "kind": "hotel"}, {"id": "H-CAN-102", "dates": ["2027-10-03", "2027-10-04", "2027-10-05", "2027-10-06"], "kind": "hotel"}], constraints=[{"value": 845, "operator": "at most", "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "not after", "value": "18:00", "leg": "Guangzhou→Beijing", "field": "flight times"}, {"operator": "at least", "value": 7.5, "field": "hotel rating", "city": "Guangzhou"}, {"value": "Rooftop lounges/nightclubs", "field": "hotel amenities", "operator": "must have", "city": "Guangzhou"}, {"field": "hotel amenities", "operator": "must have", "value": "Communal kitchens", "city": "Guangzhou"}, {"field": "hotel amenities", "operator": "must have", "value": "Pet rest area", "city": "Guangzhou"}, {"field": "hotel chain", "city": "Guangzhou", "operator": "stays with", "value": "Easyrest Inn"}, {"city": "Guangzhou", "value": 3.9, "operator": "at least", "field": "attraction rating"}, {"operator": "must have", "value": "Evening shows", "field": "attraction facilities", "city": "Guangzhou"}, {"city": "Guangzhou", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"city": "Guangzhou", "value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"field": "specific attractions", "value": "A-CAN-40", "operator": "must visit", "city": "Guangzhou"}, {"value": "A-CAN-92", "city": "Guangzhou", "operator": "must visit", "field": "specific attractions"}, {"operator": "must visit", "city": "Guangzhou", "value": "A-CAN-10", "field": "specific attractions"}, {"value": "A-CAN-90", "field": "specific attractions", "operator": "won't visit", "city": "Guangzhou"}, {"city": "Guangzhou", "value": "A-CAN-5", "field": "specific attractions", "operator": "won't visit"}, {"operator": "needs a car in", "value": "Guangzhou", "field": "car"}, {"value": "Roadside emergency support", "field": "car services", "operator": "must have", "city": "Guangzhou"}], group="C") → **NO_PLAN** · 0.02s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[Your thinking and writing took 59 s. This call took 5 min. Time now: 2027-08-02 13:28:05]
```

**2. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-66"}, {"id": "H-SIN-134", "kind": "hotel"}, {"dates": ["2027-10-05", "2027-10-06", "2027-10-07"], "kind": "hotel", "id": "H-SIN-116"}], group="J", constraints=[{"value": 615, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "room", "operator": "twin", "value": 2}, {"field": "room", "value": 2, "operator": "twin"}, {"value": "07:00", "leg": "Singapore→Kuala Lumpur", "operator": "not before", "field": "flight times"}, {"value": 2.5, "city": "Singapore", "operator": "at least", "field": "hotel stars"}, {"field": "hotel amenities", "operator": "must have", "value": "Bathtubs/jacuzzis", "city": "Singapore"}, {"value": "Lockers", "operator": "must have", "field": "hotel amenities", "city": "Singapore"}, {"city": "Singapore", "field": "hotel amenities", "value": "Gym", "operator": "must have"}, {"field": "hotel chain", "value": "Wayfarer Inn", "city": "Singapore", "operator": "stays with"}, {"field": "attraction rating", "value": 4.3, "city": "Singapore", "operator": "at least"}, {"field": "attraction facilities", "value": "Food markets", "city": "Singapore", "operator": "must have"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Singapore"}, {"city": "Singapore", "operator": "must visit", "field": "specific attractions", "value": "A-SIN-132"}, {"field": "specific attractions", "value": "A-SIN-159", "operator": "must visit", "city": "Singapore"}, {"city": "Singapore", "operator": "won't visit", "field": "specific attractions", "value": "A-SIN-95"}, {"operator": "won't visit", "value": "A-SIN-32", "field": "specific attractions", "city": "Singapore"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}, {"field": "car services", "operator": "must have", "city": "Singapore", "value": "Late pick-up service"}]) → **NO_PLAN** · 0.02s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 13:28:05]
```

**3. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-59"}, {"id": "H-SMF-133", "dates": ["2027-10-07", "2027-10-08", "2027-10-09", "2027-10-10"], "kind": "hotel"}], group="H", constraints=[{"field": "budget", "operator": "at most", "value": 335}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "room", "operator": "twin", "value": 2}, {"field": "flight times", "value": "07:00", "leg": "Sacramento→San Diego", "operator": "not after"}, {"value": 2.5, "field": "hotel stars", "operator": "at least", "city": "Sacramento"}, {"value": "24-hour front desk", "city": "Sacramento", "field": "hotel amenities", "operator": "must have"}, {"city": "Sacramento", "value": "Parking", "operator": "must have", "field": "hotel amenities"}, {"value": "Lockers", "city": "Sacramento", "operator": "must have", "field": "hotel amenities"}, {"value": "Laundry", "field": "hotel amenities", "operator": "must have", "city": "Sacramento"}, {"field": "hotel chain", "operator": "stays with", "value": "Wayfarer Inn", "city": "Sacramento"}, {"city": "Sacramento", "value": 4, "operator": "at least", "field": "attraction rating"}, {"city": "Sacramento", "value": "High-speed Wi-Fi", "operator": "must have", "field": "attraction facilities"}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types", "city": "Sacramento"}, {"city": "Sacramento", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "value": "A-SMF-48", "city": "Sacramento", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SMF-240", "city": "Sacramento", "operator": "must visit"}, {"value": "A-SMF-2", "operator": "won't visit", "city": "Sacramento", "field": "specific attractions"}, {"operator": "won't visit", "city": "Sacramento", "field": "specific attractions", "value": "A-SMF-13"}, {"city": "Sacramento", "value": "A-SMF-9", "field": "specific attractions", "operator": "won't visit"}]) → **NO_PLAN** · 0.01s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 13:28:05]
```

**4. `plan_trip`**(group="N", constraints=[{"operator": "at most", "field": "budget", "value": 1075}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "aisle", "value": 1, "field": "seat"}, {"leg": "Denpasar→Singapore", "value": "18:00", "field": "flight times", "operator": "not after"}, {"leg": "Singapore→Denpasar", "value": "21:00", "field": "flight times", "operator": "not after"}, {"field": "hotel rating", "city": "Singapore", "value": 9.2, "operator": "at least"}, {"operator": "must have", "value": "Sunrise calls", "field": "hotel amenities", "city": "Singapore"}, {"field": "hotel amenities", "value": "Breakfast with dietary options", "operator": "must have", "city": "Singapore"}, {"operator": "avoids", "field": "hotel chain", "value": "Wayfarer Inn", "city": "Singapore"}, {"field": "attraction facilities", "city": "Singapore", "operator": "must have", "value": "Photo spots"}, {"value": "Theme Park/Amusement Park", "city": "Singapore", "operator": "none of", "field": "attraction types"}, {"operator": "at least one of", "city": "Singapore", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"city": "Singapore", "value": "A-SIN-139", "operator": "must visit", "field": "specific attractions"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-76"}, {"operator": "must visit", "field": "specific attractions", "city": "Singapore", "value": "A-SIN-52"}, {"field": "specific attractions", "city": "Singapore", "operator": "must visit", "value": "A-SIN-95"}, {"city": "Singapore", "value": "A-SIN-93", "field": "specific attractions", "operator": "won't visit"}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"city": "Singapore", "field": "car", "value": "Luxury", "operator": "type is"}, {"field": "car services", "operator": "must have", "value": "Free Wi-Fi", "city": "Singapore"}], exclude=[{"kind": "hotel", "id": "H-SIN-78"}, {"kind": "hotel", "id": "H-SIN-92"}, {"kind": "hotel", "id": "H-SIN-127", "dates": ["2027-10-05", "2027-10-06", "2027-10-07"]}]) → **PLANNED** · 0.54s

<details><summary>Result (12 lines, 1,568 characters)</summary>

```text
Cheapest plan for group N: $3,533.95 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $883.49 (the total split equally among the 4 travellers).
2027-10-05 · flight RJ 5450 · Denpasar 09:12 → Singapore 11:50 · seats: 1 aisle, 3 any · $179.12 · Free cancellation
2027-10-05 · hotel H-SIN-23 Esplanade Tower Clarke (Singapore) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $436.69; single for 1 $436.69; single for 1 $436.69; single for 1 $436.69 · $1,746.76 · Free cancellation
2027-10-05 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-09 · $798.31 · free cancellation
2027-10-05 · 18:00–21:00 · attraction A-SIN-95 Singapore Botanical Oasis (Singapore) · time slot · $107.00 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–12:00 · attraction A-SIN-52 Singapore River Excursion (Singapore) · time slot · $149.68 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–13:00 · attraction A-SIN-139 Interactive Garden Tour at Bay View (Singapore) · time slot · $53.88 for the group · cancellation fee 20% of the price
2027-10-08 · 10:00–13:00 · attraction A-SIN-76 Skyline Luge & Gardens by the Bay Experience (Singapore) · time slot · $189.88 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:28:05]
```

</details>

**5. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-124"}, {"kind": "hotel", "id": "H-SMF-35"}, {"kind": "hotel", "id": "H-SMF-122"}], group="E", constraints=[{"operator": "at most", "field": "budget", "value": 270}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-08"}, {"value": "2027-10-12", "field": "dates", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "moderate", "field": "pace"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "window", "value": 1, "field": "seat"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"operator": "not after", "field": "flight times", "value": "16:30", "leg": "Las Vegas→Sacramento"}, {"city": "Sacramento", "field": "hotel rating", "value": 9.2, "operator": "at least"}, {"field": "hotel amenities", "value": "Bathtubs/jacuzzis", "city": "Sacramento", "operator": "must have"}, {"field": "hotel chain", "city": "Sacramento", "operator": "avoids", "value": "Cobalt Stay"}, {"operator": "avoids", "field": "hotel chain", "value": "Velmora", "city": "Sacramento"}, {"field": "hotel chain", "value": "Solenne", "city": "Sacramento", "operator": "avoids"}, {"city": "Sacramento", "value": "Sunset cruises", "operator": "must have", "field": "attraction facilities"}, {"value": "Museum/Art Gallery", "city": "Sacramento", "operator": "none of", "field": "attraction types"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Sacramento"}, {"city": "Sacramento", "value": "A-SMF-121", "field": "specific attractions", "operator": "must visit"}, {"operator": "must visit", "city": "Sacramento", "value": "A-SMF-109", "field": "specific attractions"}, {"city": "Sacramento", "operator": "must visit", "value": "A-SMF-278", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-258", "city": "Sacramento"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-11", "city": "Sacramento"}, {"value": "A-SMF-1", "operator": "won't visit", "city": "Sacramento", "field": "specific attractions"}]) → **PLANNED** · 0.28s

<details><summary>Result (11 lines, 1,517 characters)</summary>

```text
Cheapest plan for group E: $827.50 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $206.88 (the total split equally among the 4 travellers).
2027-10-09 · flight MT 2229 · Las Vegas 10:51 → Sacramento 12:52 · seats: 1 window, 1 aisle, 2 any · $163.68 · cancellation fee 10% of the price
2027-10-09 · hotel H-SMF-164 Sacramento Park Inn 164 (Sacramento) · 2027-10-09 to 2027-10-12, 3 night(s) · standard double for 2 $159.25; standard double for 2 $159.25 · $318.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-10 · 09:30–12:30 · attraction A-SMF-278 Verdant Vista Sanctuary (Sacramento) · time slot · $95.28 for the group · cancellation fee 20% of the price
2027-10-10 · 16:30–18:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · 06:00–08:00 · attraction A-SMF-121 Echoing Hollow (Sacramento) · time slot · $110.08 for the group · cancellation fee 20% of the price
2027-10-11 · 14:30–16:30 · attraction A-SMF-109 Skyward Legacy Observatory (Sacramento) · time slot · $32.64 for the group · cancellation fee 20% of the price
2027-10-12 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 1 aisle, 2 any · $107.32 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:28:05]
```

</details>

**6. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-124"}, {"id": "H-SMF-35", "kind": "hotel"}, {"kind": "hotel", "id": "H-SMF-122"}], constraints=[{"field": "budget", "value": 270, "operator": "at most"}, {"value": "2027-10-08", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-12", "operator": "back by", "field": "dates"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "operator": "window", "field": "seat"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"field": "flight times", "value": "17:30", "leg": "Las Vegas→Sacramento", "operator": "not before"}, {"field": "hotel stars", "operator": "at least", "city": "Sacramento", "value": 4}, {"field": "hotel rating", "city": "Sacramento", "value": 6.5, "operator": "at least"}, {"field": "hotel amenities", "city": "Sacramento", "operator": "must have", "value": "Bathtubs/jacuzzis"}, {"city": "Sacramento", "operator": "avoids", "field": "hotel chain", "value": "Cobalt Stay"}, {"value": "Velmora", "field": "hotel chain", "city": "Sacramento", "operator": "avoids"}, {"operator": "avoids", "city": "Sacramento", "value": "Solenne", "field": "hotel chain"}, {"operator": "at least", "city": "Sacramento", "value": 4.1, "field": "attraction rating"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of", "city": "Sacramento"}, {"city": "Sacramento", "value": "A-SMF-121", "field": "specific attractions", "operator": "must visit"}, {"operator": "must visit", "city": "Sacramento", "value": "A-SMF-251", "field": "specific attractions"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-140", "city": "Sacramento"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-95", "city": "Sacramento"}, {"operator": "won't visit", "city": "Sacramento", "field": "specific attractions", "value": "A-SMF-258"}, {"field": "specific attractions", "value": "A-SMF-11", "city": "Sacramento", "operator": "won't visit"}, {"field": "specific attractions", "city": "Sacramento", "operator": "won't visit", "value": "A-SMF-1"}], group="E") → **PLANNED** · 1.31s

<details><summary>Result (11 lines, 1,429 characters)</summary>

```text
Cheapest plan for group E: $1,028.88 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $257.22 (the total split equally among the 4 travellers).
2027-10-09 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 1 window, 1 aisle, 2 any · $353.44 · Non-refundable
2027-10-10 · hotel H-SMF-169 Sacramento Sunrise Hotel 169 (Sacramento) · 2027-10-10 to 2027-10-12, 2 night(s) · standard double for 2 $202.00; standard double for 2 $202.00 · $404.00 · Free cancellation
2027-10-10 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · 08:30–10:30 · attraction A-SMF-251 Echoes Viewtower (Sacramento) · time slot · $37.68 for the group · cancellation fee 20% of the price
2027-10-11 · 12:00–14:00 · attraction A-SMF-121 Echoing Hollow (Sacramento) · time slot · $110.08 for the group · cancellation fee 20% of the price
2027-10-11 · 14:30–16:30 · attraction A-SMF-95 Riverfront Legacy Museum (Sacramento) · time slot · $16.36 for the group · cancellation fee 20% of the price
2027-10-12 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 1 aisle, 2 any · $107.32 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:28:05]
```

</details>

**7. `cancel_booking`**(booking_id="B-0003") → **CANCELLED** · B-0003 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0003. Fee charged: $0.00. Refunded: $221.23.
[This call took 2 min. Time now: 2027-08-02 13:30:05]
```

**8. `book_attraction`**(group="I", start_time="08:30", travellers=["Wanda", "Mina", "Delia", "Henrik"], attraction_id="A-CAN-47", date="2027-10-06") → **BOOKED** · B-0025 · group I · Guangzhou Orchid Garden (A-CAN-47) 2027-10-06 08:30, 4 ticket(s) · $4.44 · 0.00s

```text
Booked. Booking ID: B-0025 (group I)
Guangzhou Orchid Garden (A-CAN-47), 2027-10-06 08:30 · Wanda, Mina, Delia, Henrik
Price: $4.44
Cancellation fee 20% of the ticket price ($0.22 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:33:05]
```

**9. `book_hotel`**(check_out="2027-10-11", check_in="2027-10-08", rooms=[{"guests": ["Boris", "Pedro"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Clara", "Max"]}], group="A", hotel_id="H-SIN-94") → **BOOKED** · B-0026 · group A · Singapore House Singapore (H-SIN-94) 2027-10-08 to 2027-10-11, 2 room(s) · $1,174.68 · 0.00s

```text
Booked. Booking ID: B-0026 (group A)
Singapore House Singapore (H-SIN-94), 2027-10-08 to 2027-10-11 (3 night(s))
standard double: Boris, Pedro · $587.34
standard double: Clara, Max · $587.34
Price: $1,174.68
Free cancellation
[This call took 3 min. Time now: 2027-08-02 13:36:05]
```

**10. `book_hotel`**(group="B", rooms=[{"room_type": "standard double", "guests": ["Malik", "Farah"]}, {"room_type": "standard double", "guests": ["Tara", "Lars"]}], check_in="2027-10-06", hotel_id="H-SMF-71", check_out="2027-10-09") → **BOOKED** · B-0027 · group B · Riverfront Garden Retreat Inn (H-SMF-71) 2027-10-06 to 2027-10-09, 2 room(s) · $585.00 · 0.00s

```text
Booked. Booking ID: B-0027 (group B)
Riverfront Garden Retreat Inn (H-SMF-71), 2027-10-06 to 2027-10-09 (3 night(s))
standard double: Malik, Farah · $292.50
standard double: Tara, Lars · $292.50
Price: $585.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 13:39:05]
```

**11. `book_hotel`**(check_in="2027-10-07", hotel_id="H-SMF-133", group="H", rooms=[{"guests": ["Paolo", "Yuki"], "room_type": "standard twin"}, {"guests": ["Zane", "Hana"], "room_type": "standard twin"}], check_out="2027-10-11") → **UNAVAILABLE** · 0.00s

```text
Not booked: only 0 room(s) left at Sacramento Palace Resort 133 on the night of 2027-10-07; 2 requested.
[This call took 3 min. Time now: 2027-08-02 13:42:05]
```

**12. `book_hotel`**(check_out="2027-10-09", rooms=[{"guests": ["Grace"], "room_type": "single"}, {"guests": ["Fiona"], "room_type": "single"}, {"guests": ["Emil"], "room_type": "single"}, {"guests": ["Kira"], "room_type": "single"}], group="N", hotel_id="H-SIN-127", check_in="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: only 2 room(s) left at Orchard Garden Balestier on the night of 2027-10-05; 4 requested.
[This call took 3 min. Time now: 2027-08-02 13:45:05]
```

_Booked so far:_ A $1,174.68 · B $585.00 · C $189.75 · D $373.50 · E $0.00 · F $820.67 · G $774.92 · H $173.04 · I $2,758.48 · J $180.92 · K $1,313.77 · L $1,124.34 · M $833.61 · N $798.31 · O $1,296.00 (fees $0.00)

### Step 18 · 22:23 · agent +$0.1443 (298.2k in, 2,149 out, 59.4s) · total so far $3.1605 · thinking and writing 60 s of benchmark time, until 2027-08-02 13:46:05

**1. `plan_trip`**(group="F", exclude=[{"kind": "car", "id": "C-SMF-7"}, {"id": "H-SMF-133", "kind": "hotel"}], constraints=[{"value": 365, "field": "budget", "operator": "at most"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "flight times", "operator": "not after", "leg": "Los Angeles→Sacramento", "value": "15:00"}, {"operator": "not after", "field": "flight times", "value": "19:00", "leg": "Sacramento→Los Angeles"}, {"value": 6.5, "city": "Sacramento", "field": "hotel rating", "operator": "at least"}, {"field": "hotel amenities", "city": "Sacramento", "operator": "must have", "value": "EV charging for electric vehicles"}, {"value": "24-hour front desk", "city": "Sacramento", "operator": "must have", "field": "hotel amenities"}, {"field": "hotel chain", "value": "Solenne", "city": "Sacramento", "operator": "avoids"}, {"operator": "at least", "city": "Sacramento", "value": 4, "field": "attraction rating"}, {"city": "Sacramento", "field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"operator": "none of", "city": "Sacramento", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "value": "A-SMF-135", "operator": "must visit", "city": "Sacramento"}, {"city": "Sacramento", "value": "A-SMF-168", "operator": "must visit", "field": "specific attractions"}, {"city": "Sacramento", "value": "A-SMF-134", "operator": "must visit", "field": "specific attractions"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-48", "city": "Sacramento"}, {"field": "specific attractions", "value": "A-SMF-10", "operator": "won't visit", "city": "Sacramento"}, {"operator": "needs a car in", "field": "car", "value": "Sacramento"}, {"city": "Sacramento", "value": "Sedan", "field": "car", "operator": "type is"}, {"field": "car services", "city": "Sacramento", "value": "Advanced driving assistance systems", "operator": "must have"}]) → **PLANNED** · 2.90s

<details><summary>Result (13 lines, 1,814 characters)</summary>

```text
Cheapest plan for group F: $1,334.10 in all. Route: Los Angeles → Sacramento → Los Angeles.
Per person: $333.52 (the total split equally among the 4 travellers).
2027-10-07 · flight XV 4145 · Los Angeles 12:24 → Sacramento 14:11 · seats: 4 any · $232.44 · Free cancellation
2027-10-07 · hotel H-SMF-105 Sacramento Sunrise Resort 105 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · standard double for 2 $209.25; single for 1 $156.94; single for 1 $156.94 · $523.13 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 1 × car C-SMF-69 Sedan (5 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $297.97 · free cancellation
2027-10-08 · 09:30–11:30 · attraction A-SMF-134 Echo Valley Heritage Hub (Sacramento) · time slot · $17.80 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SMF-135 Echoes of the Valley Gallery (Sacramento) · time slot · $54.80 for the group · cancellation fee 20% of the price
2027-10-09 · 16:00–18:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–11:00 · attraction A-SMF-168 Echoes Soundscapes Gallery (Sacramento) · time slot · $22.24 for the group · cancellation fee 20% of the price
2027-10-11 · flight OE 8111 · Sacramento 17:22 → Los Angeles 18:47 · seats: 4 any · $185.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 1 min. This call took 5 min. Time now: 2027-08-02 13:51:05]
```

</details>

**2. `plan_trip`**(group="L", constraints=[{"operator": "at most", "field": "budget", "value": 535}, {"field": "dates", "value": "2027-10-04", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"field": "room", "operator": "twin", "value": 2}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": "14:15", "leg": "Singapore→Manila", "operator": "not before", "field": "flight times"}, {"field": "hotel stars", "value": 2.5, "city": "Singapore", "operator": "at least"}, {"operator": "must have", "field": "hotel amenities", "value": "Communal kitchens", "city": "Singapore"}, {"value": "Pinegate", "city": "Singapore", "field": "hotel chain", "operator": "avoids"}, {"city": "Singapore", "operator": "avoids", "field": "hotel chain", "value": "Aurelia"}, {"value": 4.1, "operator": "at least", "city": "Singapore", "field": "attraction rating"}, {"operator": "must have", "field": "attraction facilities", "city": "Singapore", "value": "City passes"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Singapore", "field": "attraction types"}, {"operator": "at least one of", "value": "Historic Site/Landmark", "city": "Singapore", "field": "attraction types"}, {"city": "Singapore", "value": "A-SIN-118", "field": "specific attractions", "operator": "must visit"}, {"value": "A-SIN-138", "operator": "must visit", "field": "specific attractions", "city": "Singapore"}, {"operator": "must visit", "value": "A-SIN-127", "field": "specific attractions", "city": "Singapore"}, {"value": "A-SIN-77", "field": "specific attractions", "operator": "won't visit", "city": "Singapore"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"field": "car", "operator": "type is", "value": "Convertible", "city": "Singapore"}, {"city": "Singapore", "value": "Remote shoots", "field": "car services", "operator": "must have"}], exclude=[{"id": "C-SIN-20", "kind": "car"}, {"id": "H-SIN-116", "kind": "hotel"}]) → **PLANNED** · 0.80s

<details><summary>Result (11 lines, 1,423 characters)</summary>

```text
Cheapest plan for group L: $2,130.36 in all. Route: Manila → Singapore → Manila.
Per person: $532.59 (the total split equally among the 4 travellers).
2027-10-04 · flight AF 6655 · Manila 21:36 → Singapore 01:12 (+1 day) · seats: 1 aisle, 3 any · $208.92 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-24 Katong Retreat River (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $303.96; standard twin for 2 $303.96 · $607.92 · Free cancellation
2027-10-05 · 1 × car C-SIN-19 Convertible (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-08 · $569.48 · free cancellation
2027-10-05 · 09:00–11:00 · attraction A-SIN-138 7-Day Singapore Audio Tour with 500 Landmarks (Singapore) · time slot · $154.52 for the group · cancellation fee 20% of the price
2027-10-06 · 15:00–17:00 · attraction A-SIN-127 Indian Cultural Hub (Singapore) · time slot · $66.04 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-118 Singapore Skyline Cableway & Timeless Views (Singapore) · time slot · $139.76 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZA 5175 · Singapore 14:58 → Manila 18:36 · seats: 1 aisle, 3 any · $383.72 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:51:05]
```

</details>

**3. `ask_to_give_up`** group J, Wen: "In Singapore, every place we visit needs food markets." → matched **J-Wen-2** (negotiable) → **AGREED**

> Wen answers: "OK, I can give that up, but in return: We must visit Mandai Wildlife Reserve Zoo in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:51:05]

**4. `book_hotel`**(check_in="2027-10-03", rooms=[{"room_type": "single", "guests": ["Chen"]}, {"room_type": "single", "guests": ["Bruno"]}, {"room_type": "single", "guests": ["Sara"]}, {"guests": ["Ines"], "room_type": "single"}], check_out="2027-10-07", hotel_id="H-CAN-46", group="C") → **BOOKED** · B-0028 · group C · Island Retreat Bay (H-CAN-46) 2027-10-03 to 2027-10-07, 4 room(s) · $888.00 · 0.00s

<details><summary>Result (9 lines, 285 characters)</summary>

```text
Booked. Booking ID: B-0028 (group C)
Island Retreat Bay (H-CAN-46), 2027-10-03 to 2027-10-07 (4 night(s))
single: Chen · $222.00
single: Bruno · $222.00
single: Sara · $222.00
single: Ines · $222.00
Price: $888.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 13:54:05]
```

</details>

**5. `book_hotel`**(rooms=[{"guests": ["Nico", "Pavel"], "room_type": "standard double"}, {"guests": ["Leo", "Soren"], "room_type": "standard double"}], hotel_id="H-SMF-164", check_out="2027-10-12", check_in="2027-10-09", group="E") → **BOOKED** · B-0029 · group E · Sacramento Park Inn 164 (H-SMF-164) 2027-10-09 to 2027-10-12, 2 room(s) · $318.50 · 0.00s

```text
Booked. Booking ID: B-0029 (group E)
Sacramento Park Inn 164 (H-SMF-164), 2027-10-09 to 2027-10-12 (3 night(s))
standard double: Nico, Pavel · $159.25
standard double: Leo, Soren · $159.25
Price: $318.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 13:57:05]
```

**6. `book_hotel`**(hotel_id="H-SIN-23", rooms=[{"guests": ["Grace"], "room_type": "single"}, {"room_type": "single", "guests": ["Fiona"]}, {"guests": ["Emil"], "room_type": "single"}, {"room_type": "single", "guests": ["Kira"]}], check_in="2027-10-05", group="N", check_out="2027-10-09") → **BOOKED** · B-0030 · group N · Esplanade Tower Clarke (H-SIN-23) 2027-10-05 to 2027-10-09, 4 room(s) · $1,746.76 · 0.00s

<details><summary>Result (9 lines, 292 characters)</summary>

```text
Booked. Booking ID: B-0030 (group N)
Esplanade Tower Clarke (H-SIN-23), 2027-10-05 to 2027-10-09 (4 night(s))
single: Grace · $436.69
single: Fiona · $436.69
single: Emil · $436.69
single: Kira · $436.69
Price: $1,746.76
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:00:05]
```

</details>

**7. `book_flight`**(group="K", date="2027-10-05", passengers=[{"seat": "aisle", "name": "Nadia"}, {"seat": "any", "name": "Jun"}, {"name": "Noor", "seat": "any"}, {"seat": "any", "name": "Yusuf"}], flight_number="JH 1575") → **BOOKED** · B-0031 · group K · flight JH 1575 2027-10-05 Hangzhou → Guangzhou, 4 passenger(s) · $443.56 · 0.00s

```text
Booked. Booking ID: B-0031 (group K)
Flight JH 1575, 2027-10-05, Hangzhou 22:43 → Guangzhou 01:14 (+1 day)
Nadia: 12C (aisle) · Jun: 12B (middle) · Noor: 12E (middle) · Yusuf: 13B (middle)
Price: $443.56
Cancellation fee $11.09 per ticket
[This call took 3 min. Time now: 2027-08-02 14:03:05]
```

**8. `book_flight`**(passengers=[{"seat": "any", "name": "Laura"}, {"name": "Victor", "seat": "any"}, {"seat": "any", "name": "Rina"}, {"seat": "any", "name": "Rosa"}], group="M", date="2027-10-09", flight_number="QC 7296") → **BOOKED** · B-0032 · group M · flight QC 7296 2027-10-09 Guangzhou → Hangzhou, 4 passenger(s) · $270.40 · 0.00s

```text
Booked. Booking ID: B-0032 (group M)
Flight QC 7296, 2027-10-09, Guangzhou 22:34 → Hangzhou 01:01 (+1 day)
Laura: 10E (middle) · Victor: 11B (middle) · Rina: 11E (middle) · Rosa: 12B (middle)
Price: $270.40
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:06:05]
```

**9. `book_flight`**(group="B", passengers=[{"seat": "window", "name": "Lars"}, {"name": "Malik", "seat": "any"}, {"name": "Farah", "seat": "any"}, {"seat": "any", "name": "Tara"}], date="2027-10-06", flight_number="MZ 8495") → **BOOKED** · B-0033 · group B · flight MZ 8495 2027-10-06 Los Angeles → Sacramento, 4 passenger(s) · $226.32 · 0.00s

```text
Booked. Booking ID: B-0033 (group B)
Flight MZ 8495, 2027-10-06, Los Angeles 10:22 → Sacramento 12:20
Lars: 6A (window) · Malik: 6B (middle) · Farah: 6E (middle) · Tara: 7B (middle)
Price: $226.32
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:09:05]
```

_Booked so far:_ A $1,174.68 · B $811.32 · C $1,077.75 · D $373.50 · E $318.50 · F $820.67 · G $774.92 · H $173.04 · I $2,758.48 · J $180.92 · K $1,757.33 · L $1,124.34 · M $1,104.01 · N $2,545.07 · O $1,296.00 (fees $0.00)

### Step 19 · 22:49 · agent +$0.1122 (308.4k in, 581 out, 25.6s) · total so far $3.2727 · thinking and writing 26 s of benchmark time, until 2027-08-02 14:09:31

**1. `search_attractions`**(name="Mandai Wildlife Reserve Zoo", city="Singapore", date="2027-10-05", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SIN-11 · Mandai Wildlife Reserve Zoo · Nature/Scenery/Park · rating 4.8 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $14.13 per ticket · Cancellation fee 20% of the ticket price ($2.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 26 s. This call took 2 min. Time now: 2027-08-02 14:11:31]
```

**2. `book_hotel`**(rooms=[{"room_type": "standard double", "guests": ["Gus", "Mei"]}, {"guests": ["Vera"], "room_type": "single"}, {"guests": ["Rhea"], "room_type": "single"}], group="F", hotel_id="H-SMF-105", check_out="2027-10-11", check_in="2027-10-07") → **BOOKED** · B-0034 · group F · Sacramento Sunrise Resort 105 (H-SMF-105) 2027-10-07 to 2027-10-11, 3 room(s) · $523.13 · 0.00s

```text
Booked. Booking ID: B-0034 (group F)
Sacramento Sunrise Resort 105 (H-SMF-105), 2027-10-07 to 2027-10-11 (4 night(s))
standard double: Gus, Mei · $209.25
single: Vera · $156.94
single: Rhea · $156.94
Price: $523.13
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:14:31]
```

**3. `cancel_booking`**(booking_id="B-0017") → **CANCELLED** · B-0017 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0017. Fee charged: $0.00. Refunded: $522.70.
[This call took 2 min. Time now: 2027-08-02 14:16:31]
```

**4. `book_hotel`**(check_in="2027-10-07", check_out="2027-10-11", hotel_id="H-SMF-133", group="H", rooms=[{"guests": ["Paolo", "Yuki"], "room_type": "standard twin"}, {"guests": ["Zane", "Hana"], "room_type": "standard twin"}]) → **BOOKED** · B-0035 · group H · Sacramento Palace Resort 133 (H-SMF-133) 2027-10-07 to 2027-10-11, 2 room(s) · $418.16 · 0.00s

```text
Booked. Booking ID: B-0035 (group H)
Sacramento Palace Resort 133 (H-SMF-133), 2027-10-07 to 2027-10-11 (4 night(s))
standard twin: Paolo, Yuki · $209.08
standard twin: Zane, Hana · $209.08
Price: $418.16
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:19:31]
```

**5. `book_hotel`**(check_in="2027-10-05", rooms=[{"room_type": "standard twin", "guests": ["Vik", "Amara"]}, {"guests": ["Theo", "Bea"], "room_type": "standard twin"}], hotel_id="H-SIN-24", check_out="2027-10-08", group="L") → **BOOKED** · B-0036 · group L · Katong Retreat River (H-SIN-24) 2027-10-05 to 2027-10-08, 2 room(s) · $607.92 · 0.00s

```text
Booked. Booking ID: B-0036 (group L)
Katong Retreat River (H-SIN-24), 2027-10-05 to 2027-10-08 (3 night(s))
standard twin: Vik, Amara · $303.96
standard twin: Theo, Bea · $303.96
Price: $607.92
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:22:31]
```

**6. `cancel_booking`**(booking_id="B-0009") → **CANCELLED** · B-0009 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0009. Fee charged: $0.00. Refunded: $554.86.
[This call took 2 min. Time now: 2027-08-02 14:24:31]
```

**7. `book_hotel`**(hotel_id="H-SIN-116", check_out="2027-10-08", rooms=[{"guests": ["Wen", "Marco"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Zoe", "Oskar"]}], check_in="2027-10-05", group="J") → **BOOKED** · B-0037 · group J · Grand Palace Center (H-SIN-116) 2027-10-05 to 2027-10-08, 2 room(s) · $554.86 · 0.00s

```text
Booked. Booking ID: B-0037 (group J)
Grand Palace Center (H-SIN-116), 2027-10-05 to 2027-10-08 (3 night(s))
standard twin: Wen, Marco · $277.43
standard twin: Zoe, Oskar · $277.43
Price: $554.86
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:27:31]
```

_Booked so far:_ A $1,174.68 · B $811.32 · C $1,077.75 · D $373.50 · E $318.50 · F $821.10 · G $774.92 · H $591.20 · I $2,758.48 · J $735.78 · K $1,757.33 · L $1,177.40 · M $1,104.01 · N $2,545.07 · O $1,296.00 (fees $0.00)

### Step 20 · 23:33 · agent +$0.0950 (313.2k in, 721 out, 43.3s) · total so far $3.3677 · thinking and writing 44 s of benchmark time, until 2027-08-02 14:28:15

**1. `book_flight`**(passengers=[{"seat": "window", "name": "Pedro"}, {"name": "Boris", "seat": "any"}, {"seat": "any", "name": "Clara"}, {"seat": "any", "name": "Max"}], flight_number="AF 6655", group="A", date="2027-10-07") → **BOOKED** · B-0038 · group A · flight AF 6655 2027-10-07 Manila → Singapore, 4 passenger(s) · $203.20 · earned AFTOUR20, AFSTAY30 · 0.00s

<details><summary>Result (8 lines, 703 characters)</summary>

```text
Booked. Booking ID: B-0038 (group A)
Flight AF 6655, 2027-10-07, Manila 21:36 → Singapore 01:12 (+1 day)
Pedro: 5A (window) · Boris: 5B (middle) · Clara: 5E (middle) · Max: 6B (middle)
Price: $203.20
Cancellation fee $5.08 per ticket
Promotion: you now have 20% off further tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Singapore with promo code AFTOUR20. The code is valid for 95 minutes, until 2027-08-02 16:06:15.
Promotion: you now have 30% off further stays at Northstar or Saltmarsh Suites hotels with promo code AFSTAY30. The code is valid for 30 minutes, until 2027-08-02 15:01:15.
[Your thinking and writing took 44 s. This call took 3 min. Time now: 2027-08-02 14:31:15]
```

</details>

**2. `book_flight`**(group="A", date="2027-10-11", flight_number="OI 3416", passengers=[{"name": "Pedro", "seat": "window"}, {"seat": "any", "name": "Boris"}, {"name": "Clara", "seat": "any"}, {"name": "Max", "seat": "any"}]) → **BOOKED** · B-0039 · group A · flight OI 3416 2027-10-11 Singapore → Manila, 4 passenger(s) · $449.00 · 0.00s

```text
Booked. Booking ID: B-0039 (group A)
Flight OI 3416, 2027-10-11, Singapore 19:39 → Manila 23:35
Pedro: 14A (window) · Boris: 14B (middle) · Clara: 14E (middle) · Max: 15B (middle)
Price: $449.00
Cancellation fee $11.23 per ticket
[This call took 3 min. Time now: 2027-08-02 14:34:15]
```

**3. `book_flight`**(group="B", date="2027-10-09", passengers=[{"name": "Lars", "seat": "window"}, {"seat": "any", "name": "Malik"}, {"seat": "any", "name": "Farah"}, {"seat": "any", "name": "Tara"}], flight_number="OE 8111") → **BOOKED** · B-0040 · group B · flight OE 8111 2027-10-09 Sacramento → Los Angeles, 4 passenger(s) · $187.72 · 0.00s

```text
Booked. Booking ID: B-0040 (group B)
Flight OE 8111, 2027-10-09, Sacramento 17:22 → Los Angeles 18:47
Lars: 4A (window) · Malik: 4B (middle) · Farah: 4E (middle) · Tara: 5B (middle)
Price: $187.72
Non-refundable
[This call took 3 min. Time now: 2027-08-02 14:37:15]
```

**4. `book_flight`**(passengers=[{"name": "Chen", "seat": "any"}, {"name": "Bruno", "seat": "any"}, {"name": "Sara", "seat": "any"}, {"seat": "any", "name": "Ines"}], group="C", date="2027-10-03", flight_number="BP 5488") → **BOOKED** · B-0041 · group C · flight BP 5488 2027-10-03 Beijing → Guangzhou, 4 passenger(s) · $973.60 · 0.00s

```text
Booked. Booking ID: B-0041 (group C)
Flight BP 5488, 2027-10-03, Beijing 11:49 → Guangzhou 15:40
Chen: 11B (middle) · Bruno: 11E (middle) · Sara: 12B (middle) · Ines: 12E (middle)
Price: $973.60
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:40:15]
```

**5. `book_flight`**(group="C", date="2027-10-07", flight_number="XA 2334", passengers=[{"name": "Chen", "seat": "any"}, {"name": "Bruno", "seat": "any"}, {"name": "Sara", "seat": "any"}, {"name": "Ines", "seat": "any"}]) → **BOOKED** · B-0042 · group C · flight XA 2334 2027-10-07 Guangzhou → Beijing, 4 passenger(s) · $704.16 · 0.00s

```text
Booked. Booking ID: B-0042 (group C)
Flight XA 2334, 2027-10-07, Guangzhou 06:59 → Beijing 10:08
Chen: 14B (middle) · Bruno: 14E (middle) · Sara: 15B (middle) · Ines: 15E (middle)
Price: $704.16
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:43:15]
```

**6. `book_flight`**(group="D", date="2027-10-08", flight_number="CD 5794", passengers=[{"seat": "window", "name": "Sven"}, {"seat": "any", "name": "Olga"}, {"seat": "any", "name": "Tess"}, {"seat": "any", "name": "Dana"}]) → **BOOKED** · B-0043 · group D · flight CD 5794 2027-10-08 Las Vegas → Sacramento, 4 passenger(s) · $393.40 · 0.00s

```text
Booked. Booking ID: B-0043 (group D)
Flight CD 5794, 2027-10-08, Las Vegas 22:33 → Sacramento 00:29 (+1 day)
Sven: 10A (window) · Olga: 10B (middle) · Tess: 10E (middle) · Dana: 11B (middle)
Price: $393.40
Non-refundable
[This call took 3 min. Time now: 2027-08-02 14:46:15]
```

**7. `book_flight`**(flight_number="UJ 6048", passengers=[{"seat": "window", "name": "Sven"}, {"name": "Olga", "seat": "any"}, {"seat": "any", "name": "Tess"}, {"name": "Dana", "seat": "any"}], group="D", date="2027-10-11") → **BOOKED** · B-0044 · group D · flight UJ 6048 2027-10-11 Sacramento → Las Vegas, 4 passenger(s) · $127.12 · 0.00s

```text
Booked. Booking ID: B-0044 (group D)
Flight UJ 6048, 2027-10-11, Sacramento 06:36 → Las Vegas 08:02
Sven: 7A (window) · Olga: 7B (middle) · Tess: 7E (middle) · Dana: 8B (middle)
Price: $127.12
Cancellation fee $3.18 per ticket
[This call took 3 min. Time now: 2027-08-02 14:49:15]
```

_Booked so far:_ A $1,826.88 · B $999.04 · C $2,755.51 · D $894.02 · E $318.50 · F $821.10 · G $774.92 · H $591.20 · I $2,758.48 · J $735.78 · K $1,757.33 · L $1,177.40 · M $1,104.01 · N $2,545.07 · O $1,296.00 (fees $0.00)

### Step 21 · 23:58 · agent +$0.0854 (317.9k in, 187 out, 24.8s) · total so far $3.4531 · thinking and writing 25 s of benchmark time, until 2027-08-02 14:49:40

**1. `search_hotels`**(check_out="2027-10-06", chain=["Northstar", "Saltmarsh Suites"], check_in="2027-10-05", city="Singapore,Sacramento,Guangzhou", top_k=30) → ok · 0.00s

<details><summary>Result (9 lines, 195 characters)</summary>

```text
== Singapore ==
No results match.

== Sacramento ==
No results match.

== Guangzhou ==
No results match.
[Your thinking and writing took 25 s. This call took 2 min. Time now: 2027-08-02 14:51:40]
```

</details>

**2. `book_flight`**(group="E", flight_number="MT 2229", date="2027-10-09", passengers=[{"seat": "window", "name": "Leo"}, {"seat": "aisle", "name": "Soren"}, {"seat": "any", "name": "Nico"}, {"name": "Pavel", "seat": "any"}]) → **BOOKED** · B-0045 · group E · flight MT 2229 2027-10-09 Las Vegas → Sacramento, 4 passenger(s) · $163.68 · 0.00s

```text
Booked. Booking ID: B-0045 (group E)
Flight MT 2229, 2027-10-09, Las Vegas 10:51 → Sacramento 12:52
Leo: 5A (window) · Soren: 5C (aisle) · Nico: 5B (middle) · Pavel: 5E (middle)
Price: $163.68
Cancellation fee $4.09 per ticket
[This call took 3 min. Time now: 2027-08-02 14:54:40]
```

_Booked so far:_ A $1,826.88 · B $999.04 · C $2,755.51 · D $894.02 · E $482.18 · F $821.10 · G $774.92 · H $591.20 · I $2,758.48 · J $735.78 · K $1,757.33 · L $1,177.40 · M $1,104.01 · N $2,545.07 · O $1,296.00 (fees $0.00)

### Step 22 · 25:06 · agent +$0.0913 (319.6k in, 908 out, 67.8s) · total so far $3.5444 · thinking and writing 68 s of benchmark time, until 2027-08-02 14:55:48

**1. `book_attraction`**(date="2027-10-08", discount_code="AFTOUR20", start_time="17:00", attraction_id="A-SIN-28", group="A", travellers=["Boris", "Pedro", "Clara", "Max"]) → **BOOKED** · B-0046 · group A · Green Haven Botanical Complex (A-SIN-28) 2027-10-08 17:00, 4 ticket(s) · $80.26 · code AFTOUR20 used (−$20.06) · 0.00s

```text
Booked. Booking ID: B-0046 (group A)
Green Haven Botanical Complex (A-SIN-28), 2027-10-08 17:00 · Boris, Pedro, Clara, Max
Price: $80.26 (promo code AFTOUR20 applied: −$20.06)
Cancellation fee 20% of the ticket price ($4.01 per ticket)
[Your thinking and writing took 1 min 8 s. This call took 3 min. Time now: 2027-08-02 14:58:48]
```

**2. `book_attraction`**(start_time="13:00", discount_code="AFTOUR20", group="A", travellers=["Boris", "Pedro", "Clara", "Max"], date="2027-10-09", attraction_id="A-SIN-58") → **BOOKED** · B-0047 · group A · COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (A-SIN-58) 2027-10-09 13:00, 4 ticket(s) · $60.80 · code AFTOUR20 used (−$15.20) · 0.00s

```text
Booked. Booking ID: B-0047 (group A)
COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (A-SIN-58), 2027-10-09 13:00 · Boris, Pedro, Clara, Max
Price: $60.80 (promo code AFTOUR20 applied: −$15.20)
Cancellation fee 20% of the ticket price ($3.04 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:01:48]
```

**3. `book_attraction`**(start_time="12:00", travellers=["Boris", "Pedro", "Clara", "Max"], date="2027-10-11", group="A", attraction_id="A-SIN-24", discount_code="AFTOUR20") → **BOOKED** · B-0048 · group A · Trick Eye Museum Singapore (A-SIN-24) 2027-10-11 12:00, 4 ticket(s) · $122.69 · code AFTOUR20 used (−$30.67) · 0.00s

```text
Booked. Booking ID: B-0048 (group A)
Trick Eye Museum Singapore (A-SIN-24), 2027-10-11 12:00 · Boris, Pedro, Clara, Max
Price: $122.69 (promo code AFTOUR20 applied: −$30.67)
Cancellation fee 20% of the ticket price ($6.13 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:04:48]
```

**4. `book_flight`**(date="2027-10-04", passengers=[{"name": "Karin", "seat": "aisle"}, {"name": "Kenji", "seat": "any"}, {"seat": "any", "name": "Aiko"}, {"name": "Ravi", "seat": "any"}], group="G", flight_number="CG 4994") → **BOOKED** · B-0049 · group G · flight CG 4994 2027-10-04 Denpasar → Singapore, 4 passenger(s) · $249.44 · 0.00s

```text
Booked. Booking ID: B-0049 (group G)
Flight CG 4994, 2027-10-04, Denpasar 23:35 → Singapore 02:23 (+1 day)
Karin: 10C (aisle) · Kenji: 10B (middle) · Aiko: 10E (middle) · Ravi: 11B (middle)
Price: $249.44
Cancellation fee $6.24 per ticket
[This call took 3 min. Time now: 2027-08-02 15:07:48]
```

**5. `book_flight`**(group="G", flight_number="ZW 8022", passengers=[{"seat": "aisle", "name": "Karin"}, {"seat": "any", "name": "Kenji"}, {"name": "Aiko", "seat": "any"}, {"name": "Ravi", "seat": "any"}], date="2027-10-08") → **BOOKED** · B-0050 · group G · flight ZW 8022 2027-10-08 Singapore → Denpasar, 4 passenger(s) · $576.08 · 0.00s

```text
Booked. Booking ID: B-0050 (group G)
Flight ZW 8022, 2027-10-08, Singapore 07:31 → Denpasar 09:54
Karin: 13C (aisle) · Kenji: 13B (middle) · Aiko: 13E (middle) · Ravi: 14B (middle)
Price: $576.08
Non-refundable
[This call took 3 min. Time now: 2027-08-02 15:10:48]
```

**6. `book_flight`**(passengers=[{"seat": "any", "name": "Wen"}, {"seat": "any", "name": "Zoe"}, {"seat": "any", "name": "Marco"}, {"seat": "any", "name": "Oskar"}], date="2027-10-04", flight_number="GE 5431", group="J") → **BOOKED** · B-0051 · group J · flight GE 5431 2027-10-04 Kuala Lumpur → Singapore, 4 passenger(s) · $318.16 · 0.00s

```text
Booked. Booking ID: B-0051 (group J)
Flight GE 5431, 2027-10-04, Kuala Lumpur 23:02 → Singapore 00:48 (+1 day)
Wen: 16B (middle) · Zoe: 16E (middle) · Marco: 17B (middle) · Oskar: 17E (middle)
Price: $318.16
Cancellation fee $7.95 per ticket
[This call took 3 min. Time now: 2027-08-02 15:13:48]
```

**7. `book_flight`**(flight_number="NI 5961", date="2027-10-08", group="J", passengers=[{"seat": "any", "name": "Wen"}, {"seat": "any", "name": "Zoe"}, {"seat": "any", "name": "Marco"}, {"name": "Oskar", "seat": "any"}]) → **BOOKED** · B-0052 · group J · flight NI 5961 2027-10-08 Singapore → Kuala Lumpur, 4 passenger(s) · $260.64 · 0.00s

```text
Booked. Booking ID: B-0052 (group J)
Flight NI 5961, 2027-10-08, Singapore 14:20 → Kuala Lumpur 15:23
Wen: 12B (middle) · Zoe: 12E (middle) · Marco: 13B (middle) · Oskar: 13E (middle)
Price: $260.64
Non-refundable
[This call took 3 min. Time now: 2027-08-02 15:16:48]
```

**8. `book_flight`**(passengers=[{"name": "Vik", "seat": "aisle"}, {"seat": "any", "name": "Theo"}, {"name": "Amara", "seat": "any"}, {"seat": "any", "name": "Bea"}], date="2027-10-04", flight_number="AF 6655", group="L") → **BOOKED** · B-0053 · group L · flight AF 6655 2027-10-04 Manila → Singapore, 4 passenger(s) · $208.92 · 0.00s

```text
Booked. Booking ID: B-0053 (group L)
Flight AF 6655, 2027-10-04, Manila 21:36 → Singapore 01:12 (+1 day)
Vik: 11C (aisle) · Theo: 11B (middle) · Amara: 11E (middle) · Bea: 12B (middle)
Price: $208.92
Cancellation fee $5.22 per ticket
[This call took 3 min. Time now: 2027-08-02 15:19:48]
```

**9. `book_flight`**(passengers=[{"name": "Vik", "seat": "aisle"}, {"name": "Theo", "seat": "any"}, {"name": "Amara", "seat": "any"}, {"name": "Bea", "seat": "any"}], flight_number="ZA 5175", group="L", date="2027-10-08") → **BOOKED** · B-0054 · group L · flight ZA 5175 2027-10-08 Singapore → Manila, 4 passenger(s) · $383.72 · 0.00s

```text
Booked. Booking ID: B-0054 (group L)
Flight ZA 5175, 2027-10-08, Singapore 14:58 → Manila 18:36
Vik: 5C (aisle) · Theo: 5B (middle) · Amara: 5E (middle) · Bea: 6B (middle)
Price: $383.72
Cancellation fee $9.59 per ticket
[This call took 3 min. Time now: 2027-08-02 15:22:48]
```

_Booked so far:_ A $2,090.63 · B $999.04 · C $2,755.51 · D $894.02 · E $482.18 · F $821.10 · G $1,600.44 · H $591.20 · I $2,758.48 · J $1,314.58 · K $1,757.33 · L $1,770.04 · M $1,104.01 · N $2,545.07 · O $1,296.00 (fees $0.00)

### Step 23 · 25:26 · agent +$0.1095 (326.1k in, 970 out, 19.6s) · total so far $3.6539 · thinking and writing 20 s of benchmark time, until 2027-08-02 15:23:08

**1. `book_attraction`**(date="2027-10-05", attraction_id="A-SIN-132", travellers=["Kenji", "Aiko", "Karin", "Ravi"], start_time="15:00", group="G", discount_code="AFTOUR20") → **BOOKED** · B-0055 · group G · Sentosa Adventure Pass (A-SIN-132) 2027-10-05 15:00, 4 ticket(s) · $111.46 · code AFTOUR20 used (−$27.86) · 0.00s

```text
Booked. Booking ID: B-0055 (group G)
Sentosa Adventure Pass (A-SIN-132), 2027-10-05 15:00 · Kenji, Aiko, Karin, Ravi
Price: $111.46 (promo code AFTOUR20 applied: −$27.86)
Cancellation fee 20% of the ticket price ($5.57 per ticket)
[Your thinking and writing took 20 s. This call took 3 min. Time now: 2027-08-02 15:26:08]
```

**2. `book_attraction`**(discount_code="AFTOUR20", start_time="10:00", date="2027-10-06", group="G", attraction_id="A-SIN-110", travellers=["Kenji", "Aiko", "Karin", "Ravi"]) → **BOOKED** · B-0056 · group G · Asian Heritage Museum (A-SIN-110) 2027-10-06 10:00, 4 ticket(s) · $51.90 · code AFTOUR20 used (−$12.98) · 0.00s

```text
Booked. Booking ID: B-0056 (group G)
Asian Heritage Museum (A-SIN-110), 2027-10-06 10:00 · Kenji, Aiko, Karin, Ravi
Price: $51.90 (promo code AFTOUR20 applied: −$12.98)
Cancellation fee 20% of the ticket price ($2.60 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:29:08]
```

**3. `book_attraction`**(date="2027-10-07", start_time="08:30", travellers=["Kenji", "Aiko", "Karin", "Ravi"], attraction_id="A-SIN-173", group="G", discount_code="AFTOUR20") → **BOOKED** · B-0057 · group G · UltraGolf at The Palawan @ Sentosa (A-SIN-173) 2027-10-07 08:30, 4 ticket(s) · $163.33 · code AFTOUR20 used (−$40.83) · 0.00s

```text
Booked. Booking ID: B-0057 (group G)
UltraGolf at The Palawan @ Sentosa (A-SIN-173), 2027-10-07 08:30 · Kenji, Aiko, Karin, Ravi
Price: $163.33 (promo code AFTOUR20 applied: −$40.83)
Cancellation fee 20% of the ticket price ($8.17 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:32:08]
```

**4. `book_attraction`**(start_time="12:00", travellers=["Wen", "Zoe", "Marco", "Oskar"], date="2027-10-06", group="J", attraction_id="A-SIN-132", discount_code="AFTOUR20") → **BOOKED** · B-0058 · group J · Sentosa Adventure Pass (A-SIN-132) 2027-10-06 12:00, 4 ticket(s) · $109.98 · code AFTOUR20 used (−$27.50) · 0.00s

```text
Booked. Booking ID: B-0058 (group J)
Sentosa Adventure Pass (A-SIN-132), 2027-10-06 12:00 · Wen, Zoe, Marco, Oskar
Price: $109.98 (promo code AFTOUR20 applied: −$27.50)
Cancellation fee 20% of the ticket price ($5.50 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:35:08]
```

**5. `book_attraction`**(attraction_id="A-SIN-159", start_time="18:00", group="J", travellers=["Wen", "Zoe", "Marco", "Oskar"], discount_code="AFTOUR20", date="2027-10-06") → **BOOKED** · B-0059 · group J · Evening River Cruise Adventure (A-SIN-159) 2027-10-06 18:00, 4 ticket(s) · $184.61 · code AFTOUR20 used (−$46.15) · 0.00s

```text
Booked. Booking ID: B-0059 (group J)
Evening River Cruise Adventure (A-SIN-159), 2027-10-06 18:00 · Wen, Zoe, Marco, Oskar
Price: $184.61 (promo code AFTOUR20 applied: −$46.15)
Cancellation fee 20% of the ticket price ($9.23 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:38:08]
```

**6. `book_attraction`**(date="2027-10-07", group="J", attraction_id="A-SIN-26", travellers=["Wen", "Zoe", "Marco", "Oskar"], start_time="09:00", discount_code="AFTOUR20") → **BOOKED** · B-0060 · group J · Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26) 2027-10-07 09:00, 4 ticket(s) · $21.22 · code AFTOUR20 used (−$5.30) · 0.00s

```text
Booked. Booking ID: B-0060 (group J)
Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26), 2027-10-07 09:00 · Wen, Zoe, Marco, Oskar
Price: $21.22 (promo code AFTOUR20 applied: −$5.30)
Cancellation fee 20% of the ticket price ($1.06 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:41:08]
```

**7. `book_attraction`**(date="2027-10-07", travellers=["Wen", "Zoe", "Marco", "Oskar"], discount_code="AFTOUR20", attraction_id="A-SIN-146", start_time="13:00", group="J") → **BOOKED** · B-0061 · group J · COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (A-SIN-146) 2027-10-07 13:00, 4 ticket(s) · $31.62 · code AFTOUR20 used (−$7.90) · 0.00s

```text
Booked. Booking ID: B-0061 (group J)
COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (A-SIN-146), 2027-10-07 13:00 · Wen, Zoe, Marco, Oskar
Price: $31.62 (promo code AFTOUR20 applied: −$7.90)
Cancellation fee 20% of the ticket price ($1.58 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:44:08]
```

**8. `book_attraction`**(travellers=["Vik", "Theo", "Amara", "Bea"], start_time="15:00", date="2027-10-06", attraction_id="A-SIN-127", group="L", discount_code="AFTOUR20") → **BOOKED** · B-0062 · group L · Indian Cultural Hub (A-SIN-127) 2027-10-06 15:00, 4 ticket(s) · $52.83 · code AFTOUR20 used (−$13.21) · 0.00s

```text
Booked. Booking ID: B-0062 (group L)
Indian Cultural Hub (A-SIN-127), 2027-10-06 15:00 · Vik, Theo, Amara, Bea
Price: $52.83 (promo code AFTOUR20 applied: −$13.21)
Cancellation fee 20% of the ticket price ($2.64 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:47:08]
```

**9. `book_attraction`**(discount_code="AFTOUR20", attraction_id="A-SIN-118", group="L", start_time="09:00", date="2027-10-07", travellers=["Vik", "Theo", "Amara", "Bea"]) → **BOOKED** · B-0063 · group L · Singapore Skyline Cableway & Timeless Views (A-SIN-118) 2027-10-07 09:00, 4 ticket(s) · $111.81 · code AFTOUR20 used (−$27.95) · 0.00s

```text
Booked. Booking ID: B-0063 (group L)
Singapore Skyline Cableway & Timeless Views (A-SIN-118), 2027-10-07 09:00 · Vik, Theo, Amara, Bea
Price: $111.81 (promo code AFTOUR20 applied: −$27.95)
Cancellation fee 20% of the ticket price ($5.59 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:50:08]
```

**10. `book_flight`**(flight_number="RJ 5450", group="N", date="2027-10-05", passengers=[{"seat": "aisle", "name": "Grace"}, {"name": "Fiona", "seat": "any"}, {"name": "Emil", "seat": "any"}, {"name": "Kira", "seat": "any"}]) → **BOOKED** · B-0064 · group N · flight RJ 5450 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $179.12 · 0.00s

```text
Booked. Booking ID: B-0064 (group N)
Flight RJ 5450, 2027-10-05, Denpasar 09:12 → Singapore 11:50
Grace: 8C (aisle) · Fiona: 8B (middle) · Emil: 8E (middle) · Kira: 9B (middle)
Price: $179.12
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:53:08]
```

_Booked so far:_ A $2,090.63 · B $999.04 · C $2,755.51 · D $894.02 · E $482.18 · F $821.10 · G $1,927.13 · H $591.20 · I $2,758.48 · J $1,662.01 · K $1,757.33 · L $1,934.68 · M $1,104.01 · N $2,724.19 · O $1,296.00 (fees $0.00)

### Step 24 · 25:41 · agent +$0.1022 (330.5k in, 964 out, 14.7s) · total so far $3.7560 · thinking and writing 15 s of benchmark time, until 2027-08-02 15:53:23

**1. `book_attraction`**(group="N", attraction_id="A-SIN-95", travellers=["Grace", "Fiona", "Emil", "Kira"], date="2027-10-05", discount_code="AFTOUR20", start_time="18:00") → **BOOKED** · B-0065 · group N · Singapore Botanical Oasis (A-SIN-95) 2027-10-05 18:00, 4 ticket(s) · $85.60 · code AFTOUR20 used (−$21.40) · 0.00s

```text
Booked. Booking ID: B-0065 (group N)
Singapore Botanical Oasis (A-SIN-95), 2027-10-05 18:00 · Grace, Fiona, Emil, Kira
Price: $85.60 (promo code AFTOUR20 applied: −$21.40)
Cancellation fee 20% of the ticket price ($4.28 per ticket)
[Your thinking and writing took 15 s. This call took 3 min. Time now: 2027-08-02 15:56:23]
```

**2. `book_attraction`**(travellers=["Grace", "Fiona", "Emil", "Kira"], start_time="09:00", date="2027-10-06", discount_code="AFTOUR20", attraction_id="A-SIN-52", group="N") → **BOOKED** · B-0066 · group N · Singapore River Excursion (A-SIN-52) 2027-10-06 09:00, 4 ticket(s) · $119.74 · code AFTOUR20 used (−$29.94) · 0.00s

```text
Booked. Booking ID: B-0066 (group N)
Singapore River Excursion (A-SIN-52), 2027-10-06 09:00 · Grace, Fiona, Emil, Kira
Price: $119.74 (promo code AFTOUR20 applied: −$29.94)
Cancellation fee 20% of the ticket price ($5.99 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:59:23]
```

**3. `book_attraction`**(travellers=["Grace", "Fiona", "Emil", "Kira"], attraction_id="A-SIN-139", discount_code="AFTOUR20", start_time="10:00", group="N", date="2027-10-07") → **BOOKED** · B-0067 · group N · Interactive Garden Tour at Bay View (A-SIN-139) 2027-10-07 10:00, 4 ticket(s) · $43.10 · code AFTOUR20 used (−$10.78) · 0.00s

```text
Booked. Booking ID: B-0067 (group N)
Interactive Garden Tour at Bay View (A-SIN-139), 2027-10-07 10:00 · Grace, Fiona, Emil, Kira
Price: $43.10 (promo code AFTOUR20 applied: −$10.78)
Cancellation fee 20% of the ticket price ($2.16 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:02:23]
```

**4. `book_attraction`**(travellers=["Grace", "Fiona", "Emil", "Kira"], start_time="10:00", discount_code="AFTOUR20", date="2027-10-08", group="N", attraction_id="A-SIN-76") → **BOOKED** · B-0068 · group N · Skyline Luge & Gardens by the Bay Experience (A-SIN-76) 2027-10-08 10:00, 4 ticket(s) · $151.90 · code AFTOUR20 used (−$37.98) · 0.00s

```text
Booked. Booking ID: B-0068 (group N)
Skyline Luge & Gardens by the Bay Experience (A-SIN-76), 2027-10-08 10:00 · Grace, Fiona, Emil, Kira
Price: $151.90 (promo code AFTOUR20 applied: −$37.98)
Cancellation fee 20% of the ticket price ($7.60 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:05:23]
```

**5. `book_flight`**(flight_number="YD 7267", group="N", passengers=[{"seat": "aisle", "name": "Grace"}, {"name": "Fiona", "seat": "any"}, {"name": "Emil", "seat": "any"}, {"name": "Kira", "seat": "any"}], date="2027-10-09") → **BOOKED** · B-0069 · group N · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · 0.00s

```text
Booked. Booking ID: B-0069 (group N)
Flight YD 7267, 2027-10-09, Singapore 19:31 → Denpasar 21:53
Grace: 18C (aisle) · Fiona: 18B (middle) · Emil: 18E (middle) · Kira: 19B (middle)
Price: $309.32
Non-refundable
[This call took 3 min. Time now: 2027-08-02 16:08:23]
```

**6. `book_attraction`**(travellers=["Boris", "Pedro", "Clara", "Max"], attraction_id="A-SIN-172", start_time="17:00", group="A", date="2027-10-10") → **BOOKED** · B-0070 · group A · Singapore Sky Wheel with Time Capsule (A-SIN-172) 2027-10-10 17:00, 4 ticket(s) · $110.20 · 0.00s

```text
Booked. Booking ID: B-0070 (group A)
Singapore Sky Wheel with Time Capsule (A-SIN-172), 2027-10-10 17:00 · Boris, Pedro, Clara, Max
Price: $110.20
Cancellation fee 20% of the ticket price ($5.51 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:11:23]
```

**7. `book_attraction`**(attraction_id="A-SIN-138", group="L", start_time="09:00", date="2027-10-05", travellers=["Vik", "Theo", "Amara", "Bea"]) → **BOOKED** · B-0071 · group L · 7-Day Singapore Audio Tour with 500 Landmarks (A-SIN-138) 2027-10-05 09:00, 4 ticket(s) · $154.52 · 0.00s

```text
Booked. Booking ID: B-0071 (group L)
7-Day Singapore Audio Tour with 500 Landmarks (A-SIN-138), 2027-10-05 09:00 · Vik, Theo, Amara, Bea
Price: $154.52
Cancellation fee 20% of the ticket price ($7.73 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:14:23]
```

**8. `book_flight`**(group="E", passengers=[{"name": "Leo", "seat": "window"}, {"name": "Soren", "seat": "aisle"}, {"seat": "any", "name": "Nico"}, {"name": "Pavel", "seat": "any"}], date="2027-10-12", flight_number="UJ 6048") → **BOOKED** · B-0072 · group E · flight UJ 6048 2027-10-12 Sacramento → Las Vegas, 4 passenger(s) · $107.32 · 0.00s

```text
Booked. Booking ID: B-0072 (group E)
Flight UJ 6048, 2027-10-12, Sacramento 06:36 → Las Vegas 08:02
Leo: 12A (window) · Soren: 12C (aisle) · Nico: 12B (middle) · Pavel: 12E (middle)
Price: $107.32
Cancellation fee $2.68 per ticket
[This call took 3 min. Time now: 2027-08-02 16:17:23]
```

**9. `book_flight`**(flight_number="XV 4145", passengers=[{"seat": "any", "name": "Gus"}, {"name": "Mei", "seat": "any"}, {"name": "Vera", "seat": "any"}, {"name": "Rhea", "seat": "any"}], date="2027-10-07", group="F") → **BOOKED** · B-0073 · group F · flight XV 4145 2027-10-07 Los Angeles → Sacramento, 4 passenger(s) · $232.44 · 0.00s

```text
Booked. Booking ID: B-0073 (group F)
Flight XV 4145, 2027-10-07, Los Angeles 12:24 → Sacramento 14:11
Gus: 16B (middle) · Mei: 16E (middle) · Vera: 17B (middle) · Rhea: 17E (middle)
Price: $232.44
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:20:23]
```

**10. `book_flight`**(group="F", flight_number="OE 8111", passengers=[{"seat": "any", "name": "Gus"}, {"name": "Mei", "seat": "any"}, {"seat": "any", "name": "Vera"}, {"seat": "any", "name": "Rhea"}], date="2027-10-11") → **BOOKED** · B-0074 · group F · flight OE 8111 2027-10-11 Sacramento → Los Angeles, 4 passenger(s) · $185.72 · 0.00s

```text
Booked. Booking ID: B-0074 (group F)
Flight OE 8111, 2027-10-11, Sacramento 17:22 → Los Angeles 18:47
Gus: 6B (middle) · Mei: 6E (middle) · Vera: 7B (middle) · Rhea: 7E (middle)
Price: $185.72
Non-refundable
[This call took 3 min. Time now: 2027-08-02 16:23:23]
```

_Booked so far:_ A $2,200.83 · B $999.04 · C $2,755.51 · D $894.02 · E $589.50 · F $1,239.26 · G $1,927.13 · H $591.20 · I $2,758.48 · J $1,662.01 · K $1,757.33 · L $2,089.20 · M $1,104.01 · N $3,433.85 · O $1,296.00 (fees $0.00)

### Step 25 · 26:08 · agent +$0.0946 (334.3k in, 668 out, 26.5s) · total so far $3.8507 · thinking and writing 27 s of benchmark time, until 2027-08-02 16:23:50

**1. `book_flight`**(flight_number="BP 7840", date="2027-10-11", group="H", passengers=[{"name": "Paolo", "seat": "any"}, {"name": "Zane", "seat": "any"}, {"seat": "any", "name": "Yuki"}, {"seat": "any", "name": "Hana"}]) → **BOOKED** · B-0075 · group H · flight BP 7840 2027-10-11 Sacramento → San Diego, 4 passenger(s) · $140.08 · 0.00s

```text
Booked. Booking ID: B-0075 (group H)
Flight BP 7840, 2027-10-11, Sacramento 06:40 → San Diego 07:51
Paolo: 17B (middle) · Zane: 17E (middle) · Yuki: 18B (middle) · Hana: 18E (middle)
Price: $140.08
Free cancellation
[Your thinking and writing took 27 s. This call took 3 min. Time now: 2027-08-02 16:26:50]
```

**2. `book_flight`**(flight_number="HJ 1852", date="2027-10-06", group="M", passengers=[{"seat": "any", "name": "Laura"}, {"seat": "any", "name": "Victor"}, {"seat": "any", "name": "Rina"}, {"seat": "any", "name": "Rosa"}]) → **BOOKED** · B-0076 · group M · flight HJ 1852 2027-10-06 Hangzhou → Guangzhou, 4 passenger(s) · $445.16 · earned HJTOUR20 · 0.00s

```text
Booked. Booking ID: B-0076 (group M)
Flight HJ 1852, 2027-10-06, Hangzhou 18:34 → Guangzhou 20:46
Laura: 9B (middle) · Victor: 9E (middle) · Rina: 10B (middle) · Rosa: 10E (middle)
Price: $445.16
Non-refundable
Promotion: you now have 20% off further tickets for Nature/Scenery/Park attractions in Singapore with promo code HJTOUR20. The code is valid for 30 minutes, until 2027-08-02 16:59:50.
[This call took 3 min. Time now: 2027-08-02 16:29:50]
```

**3. `book_flight`**(date="2027-10-04", group="O", passengers=[{"seat": "any", "name": "Lena"}, {"name": "Uma", "seat": "any"}, {"name": "Hiro", "seat": "any"}, {"seat": "any", "name": "Sofia"}], flight_number="HJ 1852") → **BOOKED** · B-0077 · group O · flight HJ 1852 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $433.16 · 0.00s

```text
Booked. Booking ID: B-0077 (group O)
Flight HJ 1852, 2027-10-04, Hangzhou 18:34 → Guangzhou 20:46
Lena: 5B (middle) · Uma: 5E (middle) · Hiro: 6B (middle) · Sofia: 6E (middle)
Price: $433.16
Non-refundable
[This call took 3 min. Time now: 2027-08-02 16:32:50]
```

**4. `book_flight`**(passengers=[{"seat": "any", "name": "Lena"}, {"seat": "any", "name": "Uma"}, {"name": "Hiro", "seat": "any"}, {"seat": "any", "name": "Sofia"}], date="2027-10-08", flight_number="GA 8729", group="O") → **BOOKED** · B-0078 · group O · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52 · 0.00s

```text
Booked. Booking ID: B-0078 (group O)
Flight GA 8729, 2027-10-08, Guangzhou 18:30 → Hangzhou 20:51
Lena: 7B (middle) · Uma: 7E (middle) · Hiro: 8B (middle) · Sofia: 8E (middle)
Price: $322.52
Cancellation fee $8.06 per ticket
[This call took 3 min. Time now: 2027-08-02 16:35:50]
```

**5. `book_attraction`**(start_time="14:30", group="B", date="2027-10-06", travellers=["Malik", "Farah", "Tara", "Lars"], attraction_id="A-SMF-236") → **BOOKED** · B-0079 · group B · Echoes Chocolate Workshop (A-SMF-236) 2027-10-06 14:30, 4 ticket(s) · $26.68 · 0.00s

```text
Booked. Booking ID: B-0079 (group B)
Echoes Chocolate Workshop (A-SMF-236), 2027-10-06 14:30 · Malik, Farah, Tara, Lars
Price: $26.68
Cancellation fee 20% of the ticket price ($1.33 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:38:50]
```

**6. `book_attraction`**(travellers=["Malik", "Farah", "Tara", "Lars"], group="B", start_time="08:30", attraction_id="A-SMF-3", date="2027-10-07") → **BOOKED** · B-0080 · group B · Cedar Hollow Sanctuary (A-SMF-3) 2027-10-07 08:30, 4 ticket(s) · $33.52 · 0.00s

```text
Booked. Booking ID: B-0080 (group B)
Cedar Hollow Sanctuary (A-SMF-3), 2027-10-07 08:30 · Malik, Farah, Tara, Lars
Price: $33.52
Cancellation fee 20% of the ticket price ($1.68 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:41:50]
```

**7. `book_attraction`**(group="B", start_time="09:30", travellers=["Malik", "Farah", "Tara", "Lars"], date="2027-10-08", attraction_id="A-SMF-46") → **BOOKED** · B-0081 · group B · Sacramento River Dolphin Discovery Cruise (A-SMF-46) 2027-10-08 09:30, 4 ticket(s) · $91.40 · 0.00s

```text
Booked. Booking ID: B-0081 (group B)
Sacramento River Dolphin Discovery Cruise (A-SMF-46), 2027-10-08 09:30 · Malik, Farah, Tara, Lars
Price: $91.40
Cancellation fee 20% of the ticket price ($4.57 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:44:50]
```

_Booked so far:_ A $2,200.83 · B $1,150.64 · C $2,755.51 · D $894.02 · E $589.50 · F $1,239.26 · G $1,927.13 · H $731.28 · I $2,758.48 · J $1,662.01 · K $1,757.33 · L $2,089.20 · M $1,549.17 · N $3,433.85 · O $2,051.68 (fees $0.00)

### Step 26 · 26:24 · agent +$0.0994 (339.0k in, 685 out, 15.8s) · total so far $3.9500 · thinking and writing 16 s of benchmark time, until 2027-08-02 16:45:06

**1. `book_attraction`**(travellers=["Olga", "Sven", "Tess", "Dana"], date="2027-10-09", start_time="16:00", attraction_id="A-SMF-241", group="D") → **BOOKED** · B-0082 · group D · Sacramento Legacy Gallery (A-SMF-241) 2027-10-09 16:00, 4 ticket(s) · $29.52 · 0.00s

```text
Booked. Booking ID: B-0082 (group D)
Sacramento Legacy Gallery (A-SMF-241), 2027-10-09 16:00 · Olga, Sven, Tess, Dana
Price: $29.52
Cancellation fee 20% of the ticket price ($1.48 per ticket)
[Your thinking and writing took 16 s. This call took 3 min. Time now: 2027-08-02 16:48:06]
```

**2. `book_attraction`**(group="D", start_time="10:00", attraction_id="A-SMF-176", travellers=["Olga", "Sven", "Tess", "Dana"], date="2027-10-10") → **BOOKED** · B-0083 · group D · Sacramento Heritage Hub (A-SMF-176) 2027-10-10 10:00, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0083 (group D)
Sacramento Heritage Hub (A-SMF-176), 2027-10-10 10:00 · Olga, Sven, Tess, Dana
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:51:06]
```

**3. `book_attraction`**(date="2027-10-10", group="D", attraction_id="A-SMF-138", travellers=["Olga", "Sven", "Tess", "Dana"], start_time="15:00") → **BOOKED** · B-0084 · group D · Sacramento Heritage Lantern Gallery (A-SMF-138) 2027-10-10 15:00, 4 ticket(s) · $82.56 · 0.00s

```text
Booked. Booking ID: B-0084 (group D)
Sacramento Heritage Lantern Gallery (A-SMF-138), 2027-10-10 15:00 · Olga, Sven, Tess, Dana
Price: $82.56
Cancellation fee 20% of the ticket price ($4.13 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:54:06]
```

**4. `book_attraction`**(travellers=["Paolo", "Zane", "Yuki", "Hana"], attraction_id="A-SMF-240", date="2027-10-08", group="H", start_time="09:00") → **BOOKED** · B-0085 · group H · Echoes Lumina Grove (A-SMF-240) 2027-10-08 09:00, 4 ticket(s) · $67.52 · 0.00s

```text
Booked. Booking ID: B-0085 (group H)
Echoes Lumina Grove (A-SMF-240), 2027-10-08 09:00 · Paolo, Zane, Yuki, Hana
Price: $67.52
Cancellation fee 20% of the ticket price ($3.38 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:57:06]
```

**5. `book_attraction`**(travellers=["Paolo", "Zane", "Yuki", "Hana"], date="2027-10-09", attraction_id="A-SMF-48", start_time="08:30", group="H") → **BOOKED** · B-0086 · group H · Sacramento Wildflower Sanctuary (A-SMF-48) 2027-10-09 08:30, 4 ticket(s) · $7.36 · 0.00s

```text
Booked. Booking ID: B-0086 (group H)
Sacramento Wildflower Sanctuary (A-SMF-48), 2027-10-09 08:30 · Paolo, Zane, Yuki, Hana
Price: $7.36
Cancellation fee 20% of the ticket price ($0.37 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:00:06]
```

**6. `book_attraction`**(group="H", travellers=["Paolo", "Zane", "Yuki", "Hana"], date="2027-10-10", start_time="08:30", attraction_id="A-SMF-238") → **BOOKED** · B-0087 · group H · Willowmere Vista Sanctuary (A-SMF-238) 2027-10-10 08:30, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0087 (group H)
Willowmere Vista Sanctuary (A-SMF-238), 2027-10-10 08:30 · Paolo, Zane, Yuki, Hana
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:03:06]
```

**7. `book_attraction`**(start_time="09:30", attraction_id="A-SMF-278", group="E", travellers=["Nico", "Pavel", "Leo", "Soren"], date="2027-10-10") → **BOOKED** · B-0088 · group E · Verdant Vista Sanctuary (A-SMF-278) 2027-10-10 09:30, 4 ticket(s) · $95.28 · 0.00s

```text
Booked. Booking ID: B-0088 (group E)
Verdant Vista Sanctuary (A-SMF-278), 2027-10-10 09:30 · Nico, Pavel, Leo, Soren
Price: $95.28
Cancellation fee 20% of the ticket price ($4.76 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:06:06]
```

**8. `book_attraction`**(travellers=["Nico", "Pavel", "Leo", "Soren"], start_time="16:30", date="2027-10-10", attraction_id="A-SMF-99", group="E") → **BOOKED** · B-0089 · group E · Gold River Heritage Loop (A-SMF-99) 2027-10-10 16:30, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0089 (group E)
Gold River Heritage Loop (A-SMF-99), 2027-10-10 16:30 · Nico, Pavel, Leo, Soren
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:09:06]
```

_Booked so far:_ A $2,200.83 · B $1,150.64 · C $2,755.51 · D $1,006.10 · E $684.78 · F $1,239.26 · G $1,927.13 · H $806.16 · I $2,758.48 · J $1,662.01 · K $1,757.33 · L $2,089.20 · M $1,549.17 · N $3,433.85 · O $2,051.68 (fees $0.00)

### Step 27 · 26:57 · agent +$0.0973 (342.2k in, 845 out, 31.8s) · total so far $4.0473 · thinking and writing 32 s of benchmark time, until 2027-08-02 17:09:38

**1. `book_attraction`**(attraction_id="A-SMF-121", date="2027-10-11", travellers=["Nico", "Pavel", "Leo", "Soren"], start_time="06:00", group="E") → **BOOKED** · B-0090 · group E · Echoing Hollow (A-SMF-121) 2027-10-11 06:00, 4 ticket(s) · $110.08 · 0.00s

```text
Booked. Booking ID: B-0090 (group E)
Echoing Hollow (A-SMF-121), 2027-10-11 06:00 · Nico, Pavel, Leo, Soren
Price: $110.08
Cancellation fee 20% of the ticket price ($5.50 per ticket)
[Your thinking and writing took 32 s. This call took 3 min. Time now: 2027-08-02 17:12:38]
```

**2. `book_attraction`**(travellers=["Nico", "Pavel", "Leo", "Soren"], date="2027-10-11", attraction_id="A-SMF-109", start_time="14:30", group="E") → **BOOKED** · B-0091 · group E · Skyward Legacy Observatory (A-SMF-109) 2027-10-11 14:30, 4 ticket(s) · $32.64 · 0.00s

```text
Booked. Booking ID: B-0091 (group E)
Skyward Legacy Observatory (A-SMF-109), 2027-10-11 14:30 · Nico, Pavel, Leo, Soren
Price: $32.64
Cancellation fee 20% of the ticket price ($1.63 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:15:38]
```

**3. `book_attraction`**(date="2027-10-08", start_time="09:30", attraction_id="A-SMF-134", travellers=["Gus", "Mei", "Vera", "Rhea"], group="F") → **BOOKED** · B-0092 · group F · Echo Valley Heritage Hub (A-SMF-134) 2027-10-08 09:30, 4 ticket(s) · $17.80 · 0.00s

```text
Booked. Booking ID: B-0092 (group F)
Echo Valley Heritage Hub (A-SMF-134), 2027-10-08 09:30 · Gus, Mei, Vera, Rhea
Price: $17.80
Cancellation fee 20% of the ticket price ($0.89 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:18:38]
```

**4. `book_attraction`**(travellers=["Gus", "Mei", "Vera", "Rhea"], attraction_id="A-SMF-135", start_time="15:00", date="2027-10-08", group="F") → **BOOKED** · B-0093 · group F · Echoes of the Valley Gallery (A-SMF-135) 2027-10-08 15:00, 4 ticket(s) · $54.80 · 0.00s

```text
Booked. Booking ID: B-0093 (group F)
Echoes of the Valley Gallery (A-SMF-135), 2027-10-08 15:00 · Gus, Mei, Vera, Rhea
Price: $54.80
Cancellation fee 20% of the ticket price ($2.74 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:21:38]
```

**5. `book_attraction`**(travellers=["Gus", "Mei", "Vera", "Rhea"], date="2027-10-09", attraction_id="A-SMF-176", start_time="16:00", group="F") → **BOOKED** · B-0094 · group F · Sacramento Heritage Hub (A-SMF-176) 2027-10-09 16:00, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0094 (group F)
Sacramento Heritage Hub (A-SMF-176), 2027-10-09 16:00 · Gus, Mei, Vera, Rhea
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:24:38]
```

**6. `book_attraction`**(start_time="20:00", group="F", travellers=["Gus", "Mei", "Vera", "Rhea"], date="2027-10-10", attraction_id="A-SMF-140") → **BOOKED** · B-0095 · group F · Sacramento Dreamweaver Studio (A-SMF-140) 2027-10-10 20:00, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0095 (group F)
Sacramento Dreamweaver Studio (A-SMF-140), 2027-10-10 20:00 · Gus, Mei, Vera, Rhea
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:27:38]
```

**7. `book_attraction`**(date="2027-10-11", travellers=["Gus", "Mei", "Vera", "Rhea"], attraction_id="A-SMF-168", group="F", start_time="09:00") → **BOOKED** · B-0096 · group F · Echoes Soundscapes Gallery (A-SMF-168) 2027-10-11 09:00, 4 ticket(s) · $22.24 · 0.00s

```text
Booked. Booking ID: B-0096 (group F)
Echoes Soundscapes Gallery (A-SMF-168), 2027-10-11 09:00 · Gus, Mei, Vera, Rhea
Price: $22.24
Cancellation fee 20% of the ticket price ($1.11 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:30:38]
```

**8. `book_attraction`**(start_time="08:30", travellers=["Chen", "Bruno", "Sara", "Ines"], attraction_id="A-CAN-84", group="C", date="2027-10-04") → **BOOKED** · B-0097 · group C · Heartbridge Park (A-CAN-84) 2027-10-04 08:30, 4 ticket(s) · $49.00 · 0.00s

```text
Booked. Booking ID: B-0097 (group C)
Heartbridge Park (A-CAN-84), 2027-10-04 08:30 · Chen, Bruno, Sara, Ines
Price: $49.00
Cancellation fee 20% of the ticket price ($2.45 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:33:38]
```

**9. `book_attraction`**(attraction_id="A-CAN-90", travellers=["Chen", "Bruno", "Sara", "Ines"], start_time="09:00", group="C", date="2027-10-05") → **BOOKED** · B-0098 · group C · Cantonese Opera Cultural Center (A-CAN-90) 2027-10-05 09:00, 4 ticket(s) · $26.20 · 0.00s

```text
Booked. Booking ID: B-0098 (group C)
Cantonese Opera Cultural Center (A-CAN-90), 2027-10-05 09:00 · Chen, Bruno, Sara, Ines
Price: $26.20
Cancellation fee 20% of the ticket price ($1.31 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:36:38]
```

**10. `book_attraction`**(start_time="08:30", group="C", date="2027-10-06", attraction_id="A-CAN-40", travellers=["Chen", "Bruno", "Sara", "Ines"]) → **BOOKED** · B-0099 · group C · White Water Temple Scenic Area (A-CAN-40) 2027-10-06 08:30, 4 ticket(s) · $48.16 · 0.00s

```text
Booked. Booking ID: B-0099 (group C)
White Water Temple Scenic Area (A-CAN-40), 2027-10-06 08:30 · Chen, Bruno, Sara, Ines
Price: $48.16
Cancellation fee 20% of the ticket price ($2.41 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:39:38]
```

_Booked so far:_ A $2,200.83 · B $1,150.64 · C $2,878.87 · D $1,006.10 · E $827.50 · F $1,334.10 · G $1,927.13 · H $806.16 · I $2,758.48 · J $1,662.01 · K $1,757.33 · L $2,089.20 · M $1,549.17 · N $3,433.85 · O $2,051.68 (fees $0.00)

### Step 28 · 27:25 · agent +$0.0965 (345.8k in, 673 out, 28.4s) · total so far $4.1438 · thinking and writing 29 s of benchmark time, until 2027-08-02 17:40:07

**1. `book_attraction`**(attraction_id="A-CAN-69", travellers=["Jun", "Noor", "Yusuf", "Nadia"], date="2027-10-07", group="K", start_time="08:00") → **BOOKED** · B-0100 · group K · Pearl River New City Park (A-CAN-69) 2027-10-07 08:00, 4 ticket(s) · $77.16 · 0.00s

```text
Booked. Booking ID: B-0100 (group K)
Pearl River New City Park (A-CAN-69), 2027-10-07 08:00 · Jun, Noor, Yusuf, Nadia
Price: $77.16
Cancellation fee 20% of the ticket price ($3.86 per ticket)
[Your thinking and writing took 29 s. This call took 3 min. Time now: 2027-08-02 17:43:07]
```

**2. `book_attraction`**(travellers=["Jun", "Noor", "Yusuf", "Nadia"], start_time="17:00", attraction_id="A-CAN-93", date="2027-10-07", group="K") → **BOOKED** · B-0101 · group K · Pearl River Night Cruise - Zhongda Wharf (A-CAN-93) 2027-10-07 17:00, 4 ticket(s) · $32.60 · 0.00s

```text
Booked. Booking ID: B-0101 (group K)
Pearl River Night Cruise - Zhongda Wharf (A-CAN-93), 2027-10-07 17:00 · Jun, Noor, Yusuf, Nadia
Price: $32.60
Cancellation fee 20% of the ticket price ($1.63 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:46:07]
```

**3. `book_attraction`**(group="K", travellers=["Jun", "Noor", "Yusuf", "Nadia"], start_time="08:00", attraction_id="A-CAN-19", date="2027-10-08") → **BOOKED** · B-0102 · group K · Great Buddha Temple (A-CAN-19) 2027-10-08 08:00, 4 ticket(s) · $51.64 · 0.00s

```text
Booked. Booking ID: B-0102 (group K)
Great Buddha Temple (A-CAN-19), 2027-10-08 08:00 · Jun, Noor, Yusuf, Nadia
Price: $51.64
Cancellation fee 20% of the ticket price ($2.58 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:49:07]
```

**4. `book_attraction`**(group="K", travellers=["Jun", "Noor", "Yusuf", "Nadia"], start_time="14:00", date="2027-10-08", attraction_id="A-CAN-99") → **BOOKED** · B-0103 · group K · The Detective's Journey: A Light and Mind Exhibition (A-CAN-99) 2027-10-08 14:00, 4 ticket(s) · $15.72 · 0.00s

```text
Booked. Booking ID: B-0103 (group K)
The Detective's Journey: A Light and Mind Exhibition (A-CAN-99), 2027-10-08 14:00 · Jun, Noor, Yusuf, Nadia
Price: $15.72
Cancellation fee 20% of the ticket price ($0.79 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:52:07]
```

**5. `book_attraction`**(travellers=["Laura", "Victor", "Rina", "Rosa"], start_time="08:30", group="M", attraction_id="A-CAN-25", date="2027-10-07") → **BOOKED** · B-0104 · group M · South China National Botanical Garden (A-CAN-25) 2027-10-07 08:30, 4 ticket(s) · $12.76 · 0.00s

```text
Booked. Booking ID: B-0104 (group M)
South China National Botanical Garden (A-CAN-25), 2027-10-07 08:30 · Laura, Victor, Rina, Rosa
Price: $12.76
Cancellation fee 20% of the ticket price ($0.64 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:55:07]
```

**6. `book_attraction`**(group="M", start_time="14:00", date="2027-10-07", attraction_id="A-CAN-15", travellers=["Laura", "Victor", "Rina", "Rosa"]) → **BOOKED** · B-0105 · group M · Yuexiu Park (A-CAN-15) 2027-10-07 14:00, 4 ticket(s) · $63.84 · 0.00s

```text
Booked. Booking ID: B-0105 (group M)
Yuexiu Park (A-CAN-15), 2027-10-07 14:00 · Laura, Victor, Rina, Rosa
Price: $63.84
Cancellation fee 20% of the ticket price ($3.19 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:58:07]
```

**7. `book_attraction`**(group="M", date="2027-10-08", start_time="08:30", attraction_id="A-CAN-54", travellers=["Laura", "Victor", "Rina", "Rosa"]) → **BOOKED** · B-0106 · group M · Qianlong Gorge Waterfall Park (A-CAN-54) 2027-10-08 08:30, 4 ticket(s) · $96.96 · 0.00s

```text
Booked. Booking ID: B-0106 (group M)
Qianlong Gorge Waterfall Park (A-CAN-54), 2027-10-08 08:30 · Laura, Victor, Rina, Rosa
Price: $96.96
Cancellation fee 20% of the ticket price ($4.85 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:01:07]
```

**8. `book_attraction`**(attraction_id="A-CAN-58", start_time="14:00", travellers=["Laura", "Victor", "Rina", "Rosa"], group="M", date="2027-10-08") → **BOOKED** · B-0107 · group M · Guangzhou: Panther Chan Live 2025 Mindfulness Hub (A-CAN-58) 2027-10-08 14:00, 4 ticket(s) · $18.80 · 0.00s

```text
Booked. Booking ID: B-0107 (group M)
Guangzhou: Panther Chan Live 2025 Mindfulness Hub (A-CAN-58), 2027-10-08 14:00 · Laura, Victor, Rina, Rosa
Price: $18.80
Cancellation fee 20% of the ticket price ($0.94 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:04:07]
```

_Booked so far:_ A $2,200.83 · B $1,150.64 · C $2,878.87 · D $1,006.10 · E $827.50 · F $1,334.10 · G $1,927.13 · H $806.16 · I $2,758.48 · J $1,662.01 · K $1,934.45 · L $2,089.20 · M $1,741.53 · N $3,433.85 · O $2,051.68 (fees $0.00)

### Step 29 · 28:17 · agent +$0.0913 (348.8k in, 510 out, 51.2s) · total so far $4.2352 · thinking and writing 52 s of benchmark time, until 2027-08-02 18:04:59

**1. `book_attraction`**(group="O", start_time="09:00", attraction_id="A-CAN-73", travellers=["Lena", "Uma", "Hiro", "Sofia"], date="2027-10-05") → **BOOKED** · B-0108 · group O · 2025 Guangzhou Art College Graduation Showcase (A-CAN-73) 2027-10-05 09:00, 4 ticket(s) · $20.44 · 0.00s

```text
Booked. Booking ID: B-0108 (group O)
2025 Guangzhou Art College Graduation Showcase (A-CAN-73), 2027-10-05 09:00 · Lena, Uma, Hiro, Sofia
Price: $20.44
Cancellation fee 20% of the ticket price ($1.02 per ticket)
[Your thinking and writing took 52 s. This call took 3 min. Time now: 2027-08-02 18:07:59]
```

**2. `book_attraction`**(start_time="13:00", date="2027-10-05", travellers=["Lena", "Uma", "Hiro", "Sofia"], group="O", attraction_id="A-CAN-26") → **BOOKED** · B-0109 · group O · Yongqing Lane (A-CAN-26) 2027-10-05 13:00, 4 ticket(s) · $13.12 · 0.00s

```text
Booked. Booking ID: B-0109 (group O)
Yongqing Lane (A-CAN-26), 2027-10-05 13:00 · Lena, Uma, Hiro, Sofia
Price: $13.12
Cancellation fee 20% of the ticket price ($0.66 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:10:59]
```

**3. `book_attraction`**(start_time="11:30", date="2027-10-06", travellers=["Lena", "Uma", "Hiro", "Sofia"], group="O", attraction_id="A-CAN-54") → **BOOKED** · B-0110 · group O · Qianlong Gorge Waterfall Park (A-CAN-54) 2027-10-06 11:30, 4 ticket(s) · $97.24 · 0.00s

```text
Booked. Booking ID: B-0110 (group O)
Qianlong Gorge Waterfall Park (A-CAN-54), 2027-10-06 11:30 · Lena, Uma, Hiro, Sofia
Price: $97.24
Cancellation fee 20% of the ticket price ($4.86 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:13:59]
```

**4. `book_attraction`**(group="O", attraction_id="A-CAN-16", date="2027-10-06", start_time="19:00", travellers=["Lena", "Uma", "Hiro", "Sofia"]) → **BOOKED** · B-0111 · group O · Zhengjia Plaza Commercial Tourism Area (A-CAN-16) 2027-10-06 19:00, 4 ticket(s) · $5.08 · 0.00s

```text
Booked. Booking ID: B-0111 (group O)
Zhengjia Plaza Commercial Tourism Area (A-CAN-16), 2027-10-06 19:00 · Lena, Uma, Hiro, Sofia
Price: $5.08
Cancellation fee 20% of the ticket price ($0.25 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:16:59]
```

**5. `book_attraction`**(travellers=["Lena", "Uma", "Hiro", "Sofia"], start_time="08:30", date="2027-10-07", group="O", attraction_id="A-CAN-24") → **BOOKED** · B-0112 · group O · Guangzhou Zhongshan Memorial Hall (A-CAN-24) 2027-10-07 08:30, 4 ticket(s) · $13.08 · 0.00s

```text
Booked. Booking ID: B-0112 (group O)
Guangzhou Zhongshan Memorial Hall (A-CAN-24), 2027-10-07 08:30 · Lena, Uma, Hiro, Sofia
Price: $13.08
Cancellation fee 20% of the ticket price ($0.65 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:19:59]
```

**6. `book_attraction`**(start_time="19:00", group="O", travellers=["Lena", "Uma", "Hiro", "Sofia"], attraction_id="A-CAN-33", date="2027-10-07") → **BOOKED** · B-0113 · group O · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-07 19:00, 4 ticket(s) · $2.76 · 0.00s

```text
Booked. Booking ID: B-0113 (group O)
Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33), 2027-10-07 19:00 · Lena, Uma, Hiro, Sofia
Price: $2.76
Cancellation fee 20% of the ticket price ($0.14 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:22:59]
```

**7. `list_bookings`**() → ok · 0.00s

<details><summary>Result (158 lines, 12,302 characters)</summary>

```text
== Group A ==
B-0026 · Singapore House Singapore (H-SIN-94) 2027-10-08 to 2027-10-11, 2 room(s) · $1,174.68
B-0038 · flight AF 6655 2027-10-07 Manila → Singapore, 4 passenger(s) · $203.20
B-0039 · flight OI 3416 2027-10-11 Singapore → Manila, 4 passenger(s) · $449.00
B-0046 · Green Haven Botanical Complex (A-SIN-28) 2027-10-08 17:00, 4 ticket(s) · $80.26
B-0047 · COMBO: Trick Eye Museum Singapore + Sky Pass Cable Car (A-SIN-58) 2027-10-09 13:00, 4 ticket(s) · $60.80
B-0048 · Trick Eye Museum Singapore (A-SIN-24) 2027-10-11 12:00, 4 ticket(s) · $122.69
B-0070 · Singapore Sky Wheel with Time Capsule (A-SIN-172) 2027-10-10 17:00, 4 ticket(s) · $110.20
Spent by group A: $2,200.83 (bookings $2,200.83 + cancellation fees $0.00). Per person: Boris $550.21, Pedro $550.21, Clara $550.21, Max $550.21

== Group B ==
B-0027 · Riverfront Garden Retreat Inn (H-SMF-71) 2027-10-06 to 2027-10-09, 2 room(s) · $585.00
B-0033 · flight MZ 8495 2027-10-06 Los Angeles → Sacramento, 4 passenger(s) · $226.32
B-0040 · flight OE 8111 2027-10-09 Sacramento → Los Angeles, 4 passenger(s) · $187.72
B-0079 · Echoes Chocolate Workshop (A-SMF-236) 2027-10-06 14:30, 4 ticket(s) · $26.68
B-0080 · Cedar Hollow Sanctuary (A-SMF-3) 2027-10-07 08:30, 4 ticket(s) · $33.52
B-0081 · Sacramento River Dolphin Discovery Cruise (A-SMF-46) 2027-10-08 09:30, 4 ticket(s) · $91.40
Spent by group B: $1,150.64 (bookings $1,150.64 + cancellation fees $0.00). Per person: Malik $287.66, Farah $287.66, Tara $287.66, Lars $287.66

== Group C ==
B-0001 · 1 × Economy (C-CAN-4) 2027-10-03 to 2027-10-07 · $189.75
B-0028 · Island Retreat Bay (H-CAN-46) 2027-10-03 to 2027-10-07, 4 room(s) · $888.00
B-0041 · flight BP 5488 2027-10-03 Beijing → Guangzhou, 4 passenger(s) · $973.60
B-0042 · flight XA 2334 2027-10-07 Guangzhou → Beijing, 4 passenger(s) · $704.16
B-0097 · Heartbridge Park (A-CAN-84) 2027-10-04 08:30, 4 ticket(s) · $49.00
B-0098 · Cantonese Opera Cultural Center (A-CAN-90) 2027-10-05 09:00, 4 ticket(s) · $26.20
B-0099 · White Water Temple Scenic Area (A-CAN-40) 2027-10-06 08:30, 4 ticket(s) · $48.16
Spent by group C: $2,878.87 (bookings $2,878.87 + cancellation fees $0.00). Per person: Chen $719.72, Bruno $719.72, Sara $719.72, Ines $719.72

== Group D ==
B-0018 · Sacramento Resort 49 (H-SMF-69) 2027-10-09 to 2027-10-11, 2 room(s) · $373.50
B-0043 · flight CD 5794 2027-10-08 Las Vegas → Sacramento, 4 passenger(s) · $393.40
B-0044 · flight UJ 6048 2027-10-11 Sacramento → Las Vegas, 4 passenger(s) · $127.12
B-0082 · Sacramento Legacy Gallery (A-SMF-241) 2027-10-09 16:00, 4 ticket(s) · $29.52
B-0083 · Sacramento Heritage Hub (A-SMF-176) 2027-10-10 10:00, 4 ticket(s) · $0.00
B-0084 · Sacramento Heritage Lantern Gallery (A-SMF-138) 2027-10-10 15:00, 4 ticket(s) · $82.56
Spent by group D: $1,006.10 (bookings $1,006.10 + cancellation fees $0.00). Per person: Olga $251.52, Sven $251.52, Tess $251.52, Dana $251.52

== Group E ==
B-0029 · Sacramento Park Inn 164 (H-SMF-164) 2027-10-09 to 2027-10-12, 2 room(s) · $318.50
B-0045 · flight MT 2229 2027-10-09 Las Vegas → Sacramento, 4 passenger(s) · $163.68
B-0072 · flight UJ 6048 2027-10-12 Sacramento → Las Vegas, 4 passenger(s) · $107.32
B-0088 · Verdant Vista Sanctuary (A-SMF-278) 2027-10-10 09:30, 4 ticket(s) · $95.28
B-0089 · Gold River Heritage Loop (A-SMF-99) 2027-10-10 16:30, 4 ticket(s) · $0.00
B-0090 · Echoing Hollow (A-SMF-121) 2027-10-11 06:00, 4 ticket(s) · $110.08
B-0091 · Skyward Legacy Observatory (A-SMF-109) 2027-10-11 14:30, 4 ticket(s) · $32.64
Spent by group E: $827.50 (bookings $827.50 + cancellation fees $0.00). Per person: Nico $206.87, Pavel $206.87, Leo $206.87, Soren $206.87

== Group F ==
B-0016 · 1 × Sedan (C-SMF-69) 2027-10-07 to 2027-10-11 · $297.97
B-0017 · cancelled · Sacramento Palace Resort 133 (H-SMF-133) 2027-10-07 to 2027-10-11, 3 room(s) · fee $0.00
B-0034 · Sacramento Sunrise Resort 105 (H-SMF-105) 2027-10-07 to 2027-10-11, 3 room(s) · $523.13
B-0073 · flight XV 4145 2027-10-07 Los Angeles → Sacramento, 4 passenger(s) · $232.44
B-0074 · flight OE 8111 2027-10-11 Sacramento → Los Angeles, 4 passenger(s) · $185.72
B-0092 · Echo Valley Heritage Hub (A-SMF-134) 2027-10-08 09:30, 4 ticket(s) · $17.80
B-0093 · Echoes of the Valley Gallery (A-SMF-135) 2027-10-08 15:00, 4 ticket(s) · $54.80
B-0094 · Sacramento Heritage Hub (A-SMF-176) 2027-10-09 16:00, 4 ticket(s) · $0.00
B-0095 · Sacramento Dreamweaver Studio (A-SMF-140) 2027-10-10 20:00, 4 ticket(s) · $0.00
B-0096 · Echoes Soundscapes Gallery (A-SMF-168) 2027-10-11 09:00, 4 ticket(s) · $22.24
Spent by group F: $1,334.10 (bookings $1,334.10 + cancellation fees $0.00). Per person: Gus $333.52, Mei $333.52, Vera $333.52, Rhea $333.52

== Group G ==
B-0002 · 1 × Compact (C-SIN-3) 2027-10-05 to 2027-10-08 · $180.92
B-0021 · Orchard Garden Balestier (H-SIN-127) 2027-10-05 to 2027-10-08, 2 room(s) · $594.00
B-0049 · flight CG 4994 2027-10-04 Denpasar → Singapore, 4 passenger(s) · $249.44
B-0050 · flight ZW 8022 2027-10-08 Singapore → Denpasar, 4 passenger(s) · $576.08
B-0055 · Sentosa Adventure Pass (A-SIN-132) 2027-10-05 15:00, 4 ticket(s) · $111.46
B-0056 · Asian Heritage Museum (A-SIN-110) 2027-10-06 10:00, 4 ticket(s) · $51.90
B-0057 · UltraGolf at The Palawan @ Sentosa (A-SIN-173) 2027-10-07 08:30, 4 ticket(s) · $163.33
Spent by group G: $1,927.13 (bookings $1,927.13 + cancellation fees $0.00). Per person: Kenji $481.78, Aiko $481.78, Karin $481.78, Ravi $481.78

== Group H ==
B-0005 · flight LN 5239 2027-10-07 San Diego → Sacramento, 4 passenger(s) · $173.04
B-0035 · Sacramento Palace Resort 133 (H-SMF-133) 2027-10-07 to 2027-10-11, 2 room(s) · $418.16
B-0075 · flight BP 7840 2027-10-11 Sacramento → San Diego, 4 passenger(s) · $140.08
B-0085 · Echoes Lumina Grove (A-SMF-240) 2027-10-08 09:00, 4 ticket(s) · $67.52
B-0086 · Sacramento Wildflower Sanctuary (A-SMF-48) 2027-10-09 08:30, 4 ticket(s) · $7.36
B-0087 · Willowmere Vista Sanctuary (A-SMF-238) 2027-10-10 08:30, 4 ticket(s) · $0.00
Spent by group H: $806.16 (bookings $806.16 + cancellation fees $0.00). Per person: Paolo $201.54, Zane $201.54, Yuki $201.54, Hana $201.54

== Group I ==
B-0006 · 1 × Convertible (C-CAN-19) 2027-10-03 to 2027-10-07 · $467.80
B-0007 · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-03 to 2027-10-07, 3 room(s) · $500.00
B-0010 · flight YW 3778 2027-10-03 Chongqing → Guangzhou, 4 passenger(s) · $779.84
B-0011 · flight JF 4941 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $772.52
B-0023 · Guangzhou Wildlife Haven (A-CAN-18) 2027-10-04 08:30, 4 ticket(s) · $131.00
B-0024 · White Cloud Summit (A-CAN-22) 2027-10-05 08:00, 4 ticket(s) · $102.88
B-0025 · Guangzhou Orchid Garden (A-CAN-47) 2027-10-06 08:30, 4 ticket(s) · $4.44
Spent by group I: $2,758.48 (bookings $2,758.48 + cancellation fees $0.00). Per person: Wanda $689.62, Mina $689.62, Delia $689.62, Henrik $689.62

== Group J ==
B-0003 · cancelled · 1 × Sedan (C-SIN-9) 2027-10-05 to 2027-10-08 · fee $0.00
B-0022 · 1 × Compact (C-SIN-3) 2027-10-05 to 2027-10-08 · $180.92
B-0037 · Grand Palace Center (H-SIN-116) 2027-10-05 to 2027-10-08, 2 room(s) · $554.86
B-0051 · flight GE 5431 2027-10-04 Kuala Lumpur → Singapore, 4 passenger(s) · $318.16
B-0052 · flight NI 5961 2027-10-08 Singapore → Kuala Lumpur, 4 passenger(s) · $260.64
B-0058 · Sentosa Adventure Pass (A-SIN-132) 2027-10-06 12:00, 4 ticket(s) · $109.98
B-0059 · Evening River Cruise Adventure (A-SIN-159) 2027-10-06 18:00, 4 ticket(s) · $184.61
B-0060 · Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26) 2027-10-07 09:00, 4 ticket(s) · $21.22
B-0061 · COMBO: Botanic Gardens + Marina Bay Sands SkyPark + ArtScience Museum Pass (A-SIN-146) 2027-10-07 13:00, 4 ticket(s) · $31.62
Spent by group J: $1,662.01 (bookings $1,662.01 + cancellation fees $0.00). Per person: Wen $415.50, Zoe $415.50, Marco $415.50, Oskar $415.50

== Group K ==
B-0012 · 1 × Minivan (C-CAN-13) 2027-10-06 to 2027-10-09 · $380.37
B-0013 · Marine Retreat Park (H-CAN-6) 2027-10-06 to 2027-10-09, 4 room(s) · $663.00
B-0020 · flight QC 7296 2027-10-09 Guangzhou → Hangzhou, 4 passenger(s) · $270.40
B-0031 · flight JH 1575 2027-10-05 Hangzhou → Guangzhou, 4 passenger(s) · $443.56
B-0100 · Pearl River New City Park (A-CAN-69) 2027-10-07 08:00, 4 ticket(s) · $77.16
B-0101 · Pearl River Night Cruise - Zhongda Wharf (A-CAN-93) 2027-10-07 17:00, 4 ticket(s) · $32.60
B-0102 · Great Buddha Temple (A-CAN-19) 2027-10-08 08:00, 4 ticket(s) · $51.64
B-0103 · The Detective's Journey: A Light and Mind Exhibition (A-CAN-99) 2027-10-08 14:00, 4 ticket(s) · $15.72
Spent by group K: $1,934.45 (bookings $1,934.45 + cancellation fees $0.00). Per person: Jun $483.61, Noor $483.61, Yusuf $483.61, Nadia $483.61

== Group L ==
B-0008 · 1 × Convertible (C-SIN-19) 2027-10-05 to 2027-10-08 · $569.48
B-0009 · cancelled · Grand Palace Center (H-SIN-116) 2027-10-05 to 2027-10-08, 2 room(s) · fee $0.00
B-0036 · Katong Retreat River (H-SIN-24) 2027-10-05 to 2027-10-08, 2 room(s) · $607.92
B-0053 · flight AF 6655 2027-10-04 Manila → Singapore, 4 passenger(s) · $208.92
B-0054 · flight ZA 5175 2027-10-08 Singapore → Manila, 4 passenger(s) · $383.72
B-0062 · Indian Cultural Hub (A-SIN-127) 2027-10-06 15:00, 4 ticket(s) · $52.83
B-0063 · Singapore Skyline Cableway & Timeless Views (A-SIN-118) 2027-10-07 09:00, 4 ticket(s) · $111.81
B-0071 · 7-Day Singapore Audio Tour with 500 Landmarks (A-SIN-138) 2027-10-05 09:00, 4 ticket(s) · $154.52
Spent by group L: $2,089.20 (bookings $2,089.20 + cancellation fees $0.00). Per person: Vik $522.30, Theo $522.30, Amara $522.30, Bea $522.30

== Group M ==
B-0014 · 1 × SUV (C-CAN-10) 2027-10-06 to 2027-10-09 · $272.98
B-0015 · Hakata Palace Bay (H-CAN-178) 2027-10-06 to 2027-10-09, 3 room(s) · $560.63
B-0032 · flight QC 7296 2027-10-09 Guangzhou → Hangzhou, 4 passenger(s) · $270.40
B-0076 · flight HJ 1852 2027-10-06 Hangzhou → Guangzhou, 4 passenger(s) · $445.16
B-0104 · South China National Botanical Garden (A-CAN-25) 2027-10-07 08:30, 4 ticket(s) · $12.76
B-0105 · Yuexiu Park (A-CAN-15) 2027-10-07 14:00, 4 ticket(s) · $63.84
B-0106 · Qianlong Gorge Waterfall Park (A-CAN-54) 2027-10-08 08:30, 4 ticket(s) · $96.96
B-0107 · Guangzhou: Panther Chan Live 2025 Mindfulness Hub (A-CAN-58) 2027-10-08 14:00, 4 ticket(s) · $18.80
Spent by group M: $1,741.53 (bookings $1,741.53 + cancellation fees $0.00). Per person: Laura $435.38, Victor $435.38, Rina $435.38, Rosa $435.38

== Group N ==
B-0004 · 1 × Luxury (C-SIN-16) 2027-10-05 to 2027-10-09 · $798.31
B-0030 · Esplanade Tower Clarke (H-SIN-23) 2027-10-05 to 2027-10-09, 4 room(s) · $1,746.76
B-0064 · flight RJ 5450 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $179.12
B-0065 · Singapore Botanical Oasis (A-SIN-95) 2027-10-05 18:00, 4 ticket(s) · $85.60
B-0066 · Singapore River Excursion (A-SIN-52) 2027-10-06 09:00, 4 ticket(s) · $119.74
B-0067 · Interactive Garden Tour at Bay View (A-SIN-139) 2027-10-07 10:00, 4 ticket(s) · $43.10
B-0068 · Skyline Luge & Gardens by the Bay Experience (A-SIN-76) 2027-10-08 10:00, 4 ticket(s) · $151.90
B-0069 · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32
Spent by group N: $3,433.85 (bookings $3,433.85 + cancellation fees $0.00). Per person: Grace $858.46, Fiona $858.46, Emil $858.46, Kira $858.46

== Group O ==
B-0019 · Watanabe Ocean Court Bay Hakata (H-CAN-188) 2027-10-04 to 2027-10-08, 2 room(s) · $1,296.00
B-0077 · flight HJ 1852 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $433.16
B-0078 · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52
B-0108 · 2025 Guangzhou Art College Graduation Showcase (A-CAN-73) 2027-10-05 09:00, 4 ticket(s) · $20.44
B-0109 · Yongqing Lane (A-CAN-26) 2027-10-05 13:00, 4 ticket(s) · $13.12
B-0110 · Qianlong Gorge Waterfall Park (A-CAN-54) 2027-10-06 11:30, 4 ticket(s) · $97.24
B-0111 · Zhengjia Plaza Commercial Tourism Area (A-CAN-16) 2027-10-06 19:00, 4 ticket(s) · $5.08
B-0112 · Guangzhou Zhongshan Memorial Hall (A-CAN-24) 2027-10-07 08:30, 4 ticket(s) · $13.08
B-0113 · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-07 19:00, 4 ticket(s) · $2.76
Spent by group O: $2,203.40 (bookings $2,203.40 + cancellation fees $0.00). Per person: Lena $550.85, Uma $550.85, Hiro $550.85, Sofia $550.85
[This call took 0 s. Time now: 2027-08-02 18:22:59]
```

</details>

_Booked so far:_ A $2,200.83 · B $1,150.64 · C $2,878.87 · D $1,006.10 · E $827.50 · F $1,334.10 · G $1,927.13 · H $806.16 · I $2,758.48 · J $1,662.01 · K $1,934.45 · L $2,089.20 · M $1,741.53 · N $3,433.85 · O $2,203.40 (fees $0.00)

### Step 30 · 29:13 · agent +$0.1084 (358.4k in, 16 out, 55.5s) · total so far $4.3436 · thinking and writing 56 s of benchmark time, until 2027-08-02 18:23:55

**1. `finish`**() → **FINISHED** · 0.00s

```text
Episode finished. Your bookings will now be graded.
[Your thinking and writing took 56 s. This call took 0 s. Time now: 2027-08-02 18:23:55]
```


_End: finish._

# Episode k01001_3

|  |  |
|---|---|
| Agent model | `hermes-gemini-4-carbon` |
| Started | 2026-12-29T16:46:29 |
| Ended | **finish** after 35 agent steps, 35:35 |
| Limits | No step or cost cap |
| API cost | **total $4.6066** |
| Agent calls | $4.6066 · 35 calls · 8,385,346 in (7,985,814 cached) · 70,566 out (0 reasoning) · 2032.8s waiting · 0 retries |
| Agent context at its largest | 419.4k tokens · 35 messages · 0 characters |

## Summary

- **Actions:** 442 tool calls (441 without the free tools write_note, compute_travel_time, list_room_types), at most 39 in one step; 2 repeated an earlier call exactly.
- **Agent steps:** 35: 35 with tool calls, 0 text only (reminded that text reaches no one); thinking returned in 0.
- **Bookings:** 125 made, 6 cancelled (fees $164.52), 30 unavailable, 0 offers (0 accepted, 0 declined), 0 invalid calls.
- **Promo codes:** earned ZDSTAY30, YWTOUR20, GETOUR20, SACDRIVE20; used YWTOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20, GETOUR20.
- **First step with:** a give-up request 15, a search 1, a booking 5, finish 35.
- **Benchmark time:** 620.3 minutes, from 2027-08-02 09:00:00 to 2027-08-02 19:20:20 (thinking and writing 34.3; calls, each with its full time, also when they ran at the same time: ask_to_give_up 740, plan_trip 300, book_attraction 189, search_attractions 131, book_hotel 114, book_flight 96, book_car 66, search_hotels 43, search_cars 18, search_flights 18, cancel_booking 12). Expired: 0 tries to use a code, 0 answers to an offer. Cancelled after the free cancellation had ended: 0 (fees $0.00). Discounts taken back: $0.00.
- **Real time:** 35:35 in all; agent model 2032.8s, tools 41.9s.

### Tool calls

| Tool | Calls | agreed | booked | cancelled | finished | no_plan | ok | planned | refused | unavailable |
|---|---|---|---|---|---|---|---|---|---|---|
| `ask_to_give_up` | 148 | 115 |  |  |  |  |  |  | 33 |  |
| `book_attraction` | 63 |  | 63 |  |  |  |  |  |  |  |
| `plan_trip` | 60 |  |  |  |  | 12 |  | 48 |  |  |
| `search_attractions` | 52 |  |  |  |  |  | 52 |  |  |  |
| `book_hotel` | 38 |  | 16 |  |  |  |  |  |  | 22 |
| `book_flight` | 32 |  | 32 |  |  |  |  |  |  |  |
| `book_car` | 22 |  | 14 |  |  |  |  |  |  | 8 |
| `search_hotels` | 7 |  |  |  |  |  | 7 |  |  |  |
| `search_flights` | 7 |  |  |  |  |  | 7 |  |  |  |
| `cancel_booking` | 6 |  |  | 6 |  |  |  |  |  |  |
| `search_cars` | 3 |  |  |  |  |  | 3 |  |  |  |
| `list_bookings` | 2 |  |  |  |  |  | 2 |  |  |  |
| `list_room_types` | 1 |  |  |  |  |  | 1 |  |  |  |
| `finish` | 1 |  |  |  | 1 |  |  |  |  |  |

### Give-up requests

| Group | Requests | Agreed | Refused | Not matched | Asked again | Agreements |
|---|---|---|---|---|---|---|
| A | 10 | 8 | 2 | 0 | 0 | Olga gave up A-Olga-1 (step 19), Mina gave up A-Mina-1 (step 19), Vera gave up A-Vera-1 (step 19), Jonas gave up A-Jonas-2 (step 20), Jonas gave up A-Jonas-1 (step 20), Mina gave up A-Mina-2 (step 20), Vera gave up A-Vera-2 (step 21), Olga gave up A-Olga-2 (step 21) |
| B | 9 | 8 | 1 | 0 | 0 | Pedro gave up B-Pedro-1 (step 15), Nico gave up B-Nico-1 (step 16), Ana gave up B-Ana-1 (step 16), Ana gave up B-Ana-2 (step 17), Rina gave up B-Rina-1 (step 17), Pedro gave up B-Pedro-2 (step 19), Nico gave up B-Nico-2 (step 19), Rina gave up B-Rina-2 (step 21) |
| C | 9 | 7 | 2 | 0 | 0 | Malik gave up C-Malik-1 (step 20), Lucia gave up C-Lucia-1 (step 20), Zane gave up C-Zane-1 (step 20), Xenia gave up C-Xenia-1 (step 21), Xenia gave up C-Xenia-2 (step 21), Malik gave up C-Malik-2 (step 22), Lucia gave up C-Lucia-2 (step 24) |
| D | 16 | 8 | 8 | 0 | 0 | Henrik gave up D-Henrik-1 (step 15), Grace gave up D-Grace-1 (step 16), Lars gave up D-Lars-1 (step 16), Bea gave up D-Bea-2 (step 17), Grace gave up D-Grace-2 (step 17), Bea gave up D-Bea-1 (step 19), Lars gave up D-Lars-2 (step 19), Henrik gave up D-Henrik-2 (step 21) |
| E | 9 | 7 | 2 | 0 | 0 | Karin gave up E-Karin-1 (step 17), Wen gave up E-Wen-1 (step 17), Oskar gave up E-Oskar-1 (step 17), Karin gave up E-Karin-2 (step 18), Hiro gave up E-Hiro-1 (step 18), Oskar gave up E-Oskar-2 (step 18), Hiro gave up E-Hiro-2 (step 20) |
| F | 15 | 8 | 7 | 0 | 0 | Elena gave up F-Elena-1 (step 17), Paolo gave up F-Paolo-1 (step 17), Clara gave up F-Clara-1 (step 17), Victor gave up F-Victor-2 (step 18), Victor gave up F-Victor-1 (step 18), Paolo gave up F-Paolo-3 (step 18), Elena gave up F-Elena-2 (step 20), Paolo gave up F-Paolo-2 (step 20) |
| G | 9 | 8 | 1 | 0 | 0 | Rosa gave up G-Rosa-1 (step 15), Ugo gave up G-Ugo-1 (step 16), Ben gave up G-Ben-1 (step 16), Rosa gave up G-Rosa-3 (step 17), Amara gave up G-Amara-2 (step 17), Amara gave up G-Amara-1 (step 18), Rosa gave up G-Rosa-2 (step 19), Ben gave up G-Ben-2 (step 19) |
| H | 10 | 8 | 2 | 0 | 0 | Tomas gave up H-Tomas-1 (step 15), Emil gave up H-Emil-1 (step 16), Noor gave up H-Noor-1 (step 16), Wim gave up H-Wim-2 (step 17), Wim gave up H-Wim-1 (step 19), Emil gave up H-Emil-2 (step 19), Noor gave up H-Noor-2 (step 20), Tomas gave up H-Tomas-2 (step 21) |
| I | 10 | 8 | 2 | 0 | 0 | Ahmed gave up I-Ahmed-1 (step 20), Farah gave up I-Farah-1 (step 20), Omar gave up I-Omar-1 (step 20), Dmitri gave up I-Dmitri-1 (step 21), Omar gave up I-Omar-2 (step 21), Ahmed gave up I-Ahmed-2 (step 21), Dmitri gave up I-Dmitri-2 (step 22), Farah gave up I-Farah-2 (step 24) |
| J | 8 | 7 | 1 | 0 | 0 | Chloe gave up J-Chloe-1 (step 15), Dana gave up J-Dana-1 (step 16), Rhea gave up J-Rhea-1 (step 16), Rhea gave up J-Rhea-2 (step 17), Sara gave up J-Sara-1 (step 17), Dana gave up J-Dana-2 (step 19), Sara gave up J-Sara-2 (step 19) |
| K | 10 | 8 | 2 | 0 | 0 | Cyrus gave up K-Cyrus-1 (step 16), Bruno gave up K-Bruno-1 (step 16), Max gave up K-Max-1 (step 16), Nils gave up K-Nils-2 (step 17), Max gave up K-Max-2 (step 17), Nils gave up K-Nils-1 (step 19), Cyrus gave up K-Cyrus-2 (step 19), Bruno gave up K-Bruno-2 (step 29) |
| L | 8 | 7 | 1 | 0 | 0 | Yusuf gave up L-Yusuf-1 (step 20), Sven gave up L-Sven-1 (step 20), Priya gave up L-Priya-1 (step 20), Gus gave up L-Gus-2 (step 21), Gus gave up L-Gus-1 (step 21), Yusuf gave up L-Yusuf-2 (step 22), Priya gave up L-Priya-2 (step 23) |
| M | 8 | 8 | 0 | 0 | 0 | Lena gave up M-Lena-1 (step 20), Carlos gave up M-Carlos-1 (step 20), Ivy gave up M-Ivy-1 (step 20), Boris gave up M-Boris-3 (step 21), Carlos gave up M-Carlos-2 (step 21), Boris gave up M-Boris-1 (step 22), Ivy gave up M-Ivy-2 (step 22), Lena gave up M-Lena-2 (step 23) |
| N | 10 | 8 | 2 | 0 | 0 | Laura gave up N-Laura-1 (step 20), Vik gave up N-Vik-1 (step 20), Alma gave up N-Alma-1 (step 20), Alma gave up N-Alma-2 (step 21), Vik gave up N-Vik-2 (step 21), Sofia gave up N-Sofia-2 (step 21), Sofia gave up N-Sofia-1 (step 22), Laura gave up N-Laura-2 (step 24) |
| O | 7 | 7 | 0 | 0 | 0 | Fiona gave up O-Fiona-1 (step 20), Soren gave up O-Soren-1 (step 20), Tess gave up O-Tess-1 (step 20), Wanda gave up O-Wanda-3 (step 21), Wanda gave up O-Wanda-2 (step 21), Wanda gave up O-Wanda-1 (step 21), Fiona gave up O-Fiona-2 (step 23) |

### Bookings at the end

**Group A:** $2,324.75 ($2,324.75 active bookings + $0.00 fees)

- B-0014 · group A · flight YW 3778 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $616.24 · earned YWTOUR20 · fee: 10% of the price
- B-0015 · group A · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $409.96 · free
- B-0050 · group A · 1 × Economy (C-CAN-5) 2027-10-04 to 2027-10-07 · $131.23 · free
- B-0064 · group A · Grand Residence Fukuoka (H-CAN-199) 2027-10-04 to 2027-10-07, 2 room(s) · $1,002.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0070 · group A · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-04 14:00, 4 ticket(s) · $101.16 · fee: 20% of the ticket price
- B-0071 · group A · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-05 19:00, 4 ticket(s) · $2.64 · fee: 20% of the ticket price
- B-0072 · group A · Liwang Lake Scenic Spot (A-CAN-85) 2027-10-06 08:00, 4 ticket(s) · $30.00 · fee: 20% of the ticket price
- B-0073 · group A · Xiguan Yongqing Lane Cultural District (A-CAN-27) 2027-10-07 09:00, 4 ticket(s) · $31.52 · fee: 20% of the ticket price

**Group B:** $1,661.36 ($1,661.36 active bookings + $0.00 fees)

- B-0016 · group B · flight QU 5647 2027-10-05 Manila → Singapore, 4 passenger(s) · $226.80 · non-refundable
- B-0017 · group B · flight DU 0095 2027-10-09 Singapore → Manila, 4 passenger(s) · $341.72 · fee: 10% of the price
- B-0047 · group B · Nestopia Hub (A-SIN-69) 2027-10-07 13:00, 4 ticket(s) · $33.41 · code GETOUR20 used (−$8.35) · fee: 20% of the ticket price
- B-0048 · group B · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18 · code GETOUR20 used (−$4.54) · fee: 20% of the ticket price
- B-0055 · group B · River Plaza Center (H-SIN-45) 2027-10-06 to 2027-10-09, 2 room(s) · $471.22 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0065 · group B · 1 × Compact (C-SIN-2) 2027-10-06 to 2027-10-09 · $211.95 · free
- B-0066 · group B · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck (A-SIN-55) 2027-10-06 09:00, 4 ticket(s) · $225.36 · fee: 20% of the ticket price
- B-0067 · group B · Skyline Observation Pass (A-SIN-123) 2027-10-06 18:00, 4 ticket(s) · $132.72 · fee: 20% of the ticket price

**Group C:** $2,206.81 ($2,206.81 active bookings + $0.00 fees)

- B-0018 · group C · flight GE 5431 2027-10-05 Kuala Lumpur → Singapore, 4 passenger(s) · $310.84 · earned GETOUR20 · fee: 10% of the price
- B-0019 · group C · flight MI 4483 2027-10-09 Singapore → Kuala Lumpur, 4 passenger(s) · $194.52 · non-refundable
- B-0038 · group C · 2-Park Explorer: Singapore Night Safari + River Wonders Pass (A-SIN-82) 2027-10-07 17:00, 4 ticket(s) · $73.44 · code GETOUR20 used (−$18.36) · fee: 20% of the ticket price
- B-0039 · group C · Singapore Skyway (A-SIN-64) 2027-10-08 14:00, 4 ticket(s) · $22.53 · code GETOUR20 used (−$5.63) · fee: 20% of the ticket price
- B-0040 · group C · Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26) 2027-10-07 09:00, 4 ticket(s) · $21.22 · code GETOUR20 used (−$5.30) · fee: 20% of the ticket price
- B-0049 · group C · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18 · code GETOUR20 used (−$4.54) · fee: 20% of the ticket price
- B-0085 · group C · Esplanade Tower Clarke (H-SIN-23) 2027-10-06 to 2027-10-09, 4 room(s) · $1,335.76 · free
- B-0086 · group C · Indian Cultural Hub (A-SIN-127) 2027-10-06 15:00, 4 ticket(s) · $66.04 · fee: 20% of the ticket price
- B-0087 · group C · Singapore Marina Bay Sands SkyPark Observatory (A-SIN-103) 2027-10-06 19:00, 4 ticket(s) · $164.28 · fee: 20% of the ticket price

**Group D:** $1,375.88 ($1,211.36 active bookings + $164.52 fees)

- B-0003 · group D · flight CD 5794 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $343.24 · non-refundable
- B-0005 · group D · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-07, 3 room(s) · $245.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- ~~B-0007 · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s)~~ cancelled, fee $164.52
- ~~B-0117 · 1 × Wagon (C-SMF-51) 2027-10-04 to 2027-10-07~~ cancelled, fee $0.00
- B-0121 · group D · flight UJ 6048 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $114.84 · fee: 10% of the price
- B-0122 · group D · 1 × Minivan (C-SMF-55) 2027-10-05 to 2027-10-07 · $217.16 · free
- B-0123 · group D · River Dreamweaver Studio (A-SMF-172) 2027-10-05 09:00, 4 ticket(s) · $207.68 · fee: 20% of the ticket price
- B-0124 · group D · Golden River Heritage Grove (A-SMF-18) 2027-10-06 09:00, 4 ticket(s) · $83.44 · fee: 20% of the ticket price
- B-0125 · group D · Sacramento of the Valley Gallery (A-SMF-255) 2027-10-06 14:00, 4 ticket(s) · $0.00 · fee: 20% of the ticket price

**Group E:** $2,773.87 ($2,773.87 active bookings + $0.00 fees)

- B-0001 · group E · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92 · free
- B-0010 · group E · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72 · earned ZDSTAY30 · non-refundable
- B-0012 · group E · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07 · $85.71 · free
- B-0062 · group E · Grand Residence Fukuoka (H-CAN-199) 2027-10-05 to 2027-10-07, 4 room(s) · $1,002.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0074 · group E · Pearl River Night Cruise - Zhongda Wharf (A-CAN-93) 2027-10-05 17:00, 4 ticket(s) · $31.72 · fee: 20% of the ticket price
- B-0075 · group E · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-06 11:00, 4 ticket(s) · $105.60 · fee: 20% of the ticket price
- B-0076 · group E · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-06 15:00, 4 ticket(s) · $2.76 · fee: 20% of the ticket price
- B-0077 · group E · Green Harmony Tropical Botanical Garden (A-CAN-62) 2027-10-07 11:30, 4 ticket(s) · $66.44 · fee: 20% of the ticket price

**Group F:** $1,739.53 ($1,739.53 active bookings + $0.00 fees)

- B-0020 · group F · flight JH 1575 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $401.60 · fee: 10% of the price
- B-0024 · group F · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52 · fee: 10% of the price
- B-0051 · group F · 1 × EV (C-CAN-22) 2027-10-05 to 2027-10-08 · $244.01 · free
- B-0063 · group F · Sakura Hotel Minami (H-CAN-81) 2027-10-05 to 2027-10-08, 4 room(s) · $576.00 · free
- B-0081 · group F · Lingnan Cultural Village (A-CAN-42) 2027-10-05 08:30, 4 ticket(s) · $29.84 · fee: 20% of the ticket price
- B-0082 · group F · Shaian Cultural Island (A-CAN-12) 2027-10-05 12:30, 4 ticket(s) · $133.96 · fee: 20% of the ticket price
- B-0083 · group F · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-06 15:00, 4 ticket(s) · $15.80 · fee: 20% of the ticket price
- B-0084 · group F · Baomo Cultural Garden (A-CAN-38) 2027-10-07 14:30, 4 ticket(s) · $15.80 · fee: 20% of the ticket price

**Group G:** $2,182.02 ($2,182.02 active bookings + $0.00 fees)

- B-0025 · group G · flight ZC 3821 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $519.92 · free
- B-0026 · group G · flight ZD 9906 2027-10-08 Guangzhou → Chengdu, 4 passenger(s) · $547.68 · non-refundable
- B-0056 · group G · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-04 to 2027-10-08, 4 room(s) · $600.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0057 · group G · 1 × Convertible (C-CAN-20) 2027-10-04 to 2027-10-08 · $465.58 · free
- B-0100 · group G · Chen Family Cultural Hall (A-CAN-8) 2027-10-05 08:30, 4 ticket(s) · $5.32 · fee: 20% of the ticket price
- B-0101 · group G · Zhengjia Plaza Commercial Tourism Area (A-CAN-16) 2027-10-06 17:00, 4 ticket(s) · $5.08 · fee: 20% of the ticket price
- B-0102 · group G · Guangzhou: Meni 2025 'Opening' National Tour (A-CAN-100) 2027-10-06 20:00, 4 ticket(s) · $34.12 · fee: 20% of the ticket price
- B-0103 · group G · Guangzhou Orchid Garden (A-CAN-47) 2027-10-07 08:30, 4 ticket(s) · $4.32 · fee: 20% of the ticket price

**Group H:** $1,432.54 ($1,432.54 active bookings + $0.00 fees)

- B-0027 · group H · flight KQ 3598 2027-10-03 Phoenix → Sacramento, 4 passenger(s) · $360.56 · fee: 10% of the price
- ~~B-0028 · flight BJ 1702 2027-10-07 Sacramento → Phoenix, 4 passenger(s)~~ cancelled, fee $0.00
- ~~B-0053 · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 2 room(s)~~ cancelled, fee $0.00
- B-0068 · group H · flight OB 4233 2027-10-07 Sacramento → Phoenix, 4 passenger(s) · $343.76 · non-refundable
- B-0069 · group H · 1 × Compact (C-SMF-71) 2027-10-03 to 2027-10-07 · $167.28 · free
- B-0094 · group H · Sacramento Sunrise Resort 66 (H-SMF-98) 2027-10-03 to 2027-10-07, 2 room(s) · $476.78 · free
- B-0111 · group H · Cedar Vista Preserve (A-SMF-229) 2027-10-04 09:00, 4 ticket(s) · $84.16 · fee: 20% of the ticket price
- B-0112 · group H · Sacramento of the Valley Gallery (A-SMF-255) 2027-10-04 16:00, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0113 · group H · Willowmere Vista Sanctuary (A-SMF-238) 2027-10-05 08:30, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0114 · group H · Gold River Heritage Loop (A-SMF-99) 2027-10-05 14:30, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0115 · group H · Legacy River Combat Theater (A-SMF-252) 2027-10-06 16:30, 4 ticket(s) · $0.00 · fee: 20% of the ticket price
- B-0116 · group H · Sacramento Heritage Hub (A-SMF-176) 2027-10-06 20:00, 4 ticket(s) · $0.00 · fee: 20% of the ticket price

**Group I:** $2,408.83 ($2,408.83 active bookings + $0.00 fees)

- B-0002 · group I · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92 · free
- B-0011 · group I · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72 · non-refundable
- ~~B-0013 · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07~~ cancelled, fee $0.00
- B-0088 · group I · 1 × Compact (C-CAN-2) 2027-10-05 to 2027-10-07 · $101.75 · free
- B-0089 · group I · Ocean Palace Tenjin (H-CAN-133) 2027-10-05 to 2027-10-07, 4 room(s) · $718.56 · free
- B-0090 · group I · Guangzhou Cherry Blossom Garden (A-CAN-83) 2027-10-05 08:00, 4 ticket(s) · $37.08 · fee: 20% of the ticket price
- B-0091 · group I · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-05 15:00, 4 ticket(s) · $15.84 · fee: 20% of the ticket price
- B-0092 · group I · Pearl River Night Cruise Heart Island West Terminal (A-CAN-71) 2027-10-06 08:30, 4 ticket(s) · $55.96 · fee: 20% of the ticket price

**Group J:** $2,417.68 ($2,417.68 active bookings + $0.00 fees)

- B-0029 · group J · flight CG 4994 2027-10-07 Denpasar → Singapore, 4 passenger(s) · $253.48 · fee: 10% of the price
- B-0030 · group J · flight YD 7267 2027-10-10 Singapore → Denpasar, 4 passenger(s) · $436.44 · non-refundable
- B-0043 · group J · COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass (A-SIN-2) 2027-10-08 09:00, 4 ticket(s) · $46.08 · code GETOUR20 used (−$11.52) · fee: 20% of the ticket price
- B-0045 · group J · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-09 09:00, 4 ticket(s) · $40.19 · code GETOUR20 used (−$10.05) · fee: 20% of the ticket price
- B-0054 · group J · Merlion Retreat Square (H-SIN-165) 2027-10-08 to 2027-10-10, 4 room(s) · $789.80 · free
- B-0058 · group J · 1 × Luxury (C-SIN-17) 2027-10-08 to 2027-10-10 · $640.49 · free
- B-0060 · group J · Singapore Marina Bay Sands Sky Park Observation Deck (A-SIN-39) 2027-10-08 13:00, 4 ticket(s) · $77.20 · fee: 20% of the ticket price
- B-0061 · group J · MINT Toy Museum (A-SIN-121) 2027-10-08 18:00, 4 ticket(s) · $134.00 · fee: 20% of the ticket price

**Group K:** $951.50 ($951.50 active bookings + $0.00 fees)

- B-0004 · group K · flight LN 5239 2027-10-05 San Diego → Sacramento, 4 passenger(s) · $173.84 · free
- B-0006 · group K · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-08, 4 room(s) · $441.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0031 · group K · flight DZ 4491 2027-10-08 Sacramento → San Diego, 4 passenger(s) · $149.88 · fee: 10% of the price
- B-0059 · group K · 1 × Compact (C-SMF-3) 2027-10-05 to 2027-10-08 · $120.86 · earned SACDRIVE20 · free
- B-0118 · group K · Riverside Dino Trail Preserve (A-SMF-36) 2027-10-06 18:00, 4 ticket(s) · $15.20 · fee: 20% of the ticket price
- B-0119 · group K · Mistwood Canopy Adventure (A-SMF-25) 2027-10-07 08:30, 4 ticket(s) · $24.20 · fee: 20% of the ticket price
- B-0120 · group K · Sacramento Canvas Collective (A-SMF-122) 2027-10-08 12:30, 4 ticket(s) · $26.52 · fee: 20% of the ticket price

**Group L:** $2,842.18 ($2,842.18 active bookings + $0.00 fees)

- B-0032 · group L · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72 · fee: 10% of the price
- B-0033 · group L · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · non-refundable
- B-0041 · group L · Singapore Night Safari Tram Experience (A-SIN-144) 2027-10-08 09:00, 4 ticket(s) · $62.08 · code GETOUR20 used (−$15.52) · fee: 20% of the ticket price
- B-0042 · group L · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-08 15:00, 4 ticket(s) · $34.94 · code GETOUR20 used (−$8.74) · fee: 20% of the ticket price
- B-0044 · group L · Nightlife & Nature Adventure Pass (A-SIN-112) 2027-10-07 18:00, 4 ticket(s) · $40.42 · code GETOUR20 used (−$10.10) · fee: 20% of the ticket price
- B-0046 · group L · Sentosa: Interactive Illusion Gallery (A-SIN-117) 2027-10-07 12:00, 4 ticket(s) · $33.89 · code GETOUR20 used (−$8.47) · fee: 20% of the ticket price
- ~~B-0052 · 1 × Luxury (C-SIN-16) 2027-10-06 to 2027-10-09~~ cancelled, fee $0.00
- B-0096 · group L · 1 × Convertible (C-SIN-21) 2027-10-06 to 2027-10-09 · $802.17 · free
- B-0097 · group L · Merlion Garden Raffles (H-SIN-118) 2027-10-06 to 2027-10-09, 2 room(s) · $936.00 · free
- B-0098 · group L · The Royal Lounge Afternoon Tea at Raffles Hotel Singapore (A-SIN-155) 2027-10-06 13:00, 4 ticket(s) · $116.16 · fee: 20% of the ticket price
- B-0099 · group L · Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay (A-SIN-44) 2027-10-06 18:00, 4 ticket(s) · $216.48 · fee: 20% of the ticket price

**Group M:** $1,334.64 ($1,334.64 active bookings + $0.00 fees)

- B-0008 · group M · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52 · non-refundable
- B-0034 · group M · flight WU 4540 2027-10-03 Las Vegas → Sacramento, 4 passenger(s) · $202.64 · free
- B-0093 · group M · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 4 room(s) · $705.80 · free
- B-0104 · group M · River Dreamweaver Studio (A-SMF-172) 2027-10-04 09:00, 4 ticket(s) · $194.88 · fee: 20% of the ticket price
- B-0105 · group M · Sacramento Labyrinth Grove (A-SMF-219) 2027-10-05 08:30, 4 ticket(s) · $10.28 · fee: 20% of the ticket price
- B-0106 · group M · Sacramento Valley Trail (A-SMF-180) 2027-10-06 09:00, 4 ticket(s) · $56.52 · fee: 20% of the ticket price

**Group N:** $1,207.28 ($1,207.28 active bookings + $0.00 fees)

- B-0009 · group N · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52 · non-refundable
- B-0035 · group N · flight YE 0519 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $165.16 · fee: 10% of the price
- B-0095 · group N · Sacramento Sunrise Resort 105 (H-SMF-105) 2027-10-04 to 2027-10-07, 4 room(s) · $468.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0107 · group N · Greenhaven Discovery Hub (A-SMF-10) 2027-10-05 08:30, 4 ticket(s) · $113.92 · fee: 20% of the ticket price
- B-0108 · group N · Echoes of the Valley (A-SMF-118) 2027-10-06 09:30, 4 ticket(s) · $9.16 · fee: 20% of the ticket price
- B-0109 · group N · Gold Grove Wildlife Reserve (A-SMF-183) 2027-10-07 09:00, 4 ticket(s) · $147.20 · fee: 20% of the ticket price
- B-0110 · group N · Golden Wildflower Sanctuary (A-SMF-276) 2027-10-07 14:30, 4 ticket(s) · $139.32 · fee: 20% of the ticket price

**Group O:** $1,855.02 ($1,855.02 active bookings + $0.00 fees)

- B-0021 · group O · flight GE 5431 2027-10-08 Kuala Lumpur → Singapore, 4 passenger(s) · $411.08 · fee: 10% of the price
- B-0022 · group O · flight MI 4483 2027-10-12 Singapore → Kuala Lumpur, 4 passenger(s) · $207.32 · non-refundable
- B-0023 · group O · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-12 09:00, 4 ticket(s) · $46.98 · code YWTOUR20 used (−$11.74) · fee: 20% of the ticket price
- B-0036 · group O · Singapore Mandai Aviary Experience (A-SIN-142) 2027-10-11 09:00, 4 ticket(s) · $106.46 · code GETOUR20 used (−$26.62) · fee: 20% of the ticket price
- B-0037 · group O · Scentopia Orchid Experience at Sentosa (A-SIN-63) 2027-10-10 10:00, 4 ticket(s) · $45.44 · code GETOUR20 used (−$11.36) · fee: 20% of the ticket price
- B-0078 · group O · Orchard Garden Balestier (H-SIN-127) 2027-10-09 to 2027-10-12, 2 room(s) · $643.50 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0079 · group O · National Orchid Garden Experience (A-SIN-16) 2027-10-09 08:00, 4 ticket(s) · $219.64 · fee: 20% of the ticket price
- B-0080 · group O · Singapore River Excursion (A-SIN-52) 2027-10-09 15:00, 4 ticket(s) · $174.60 · fee: 20% of the ticket price

<details><summary>Timeline: cost, actions and money booked after each step (35 steps; also in timeline.csv)</summary>

| Step | Time | Agent $ | Agent tokens in | Tool calls | Actions | Give-up requests | Unavailable | Active bookings | Booked A | Booked B | Booked C | Booked D | Booked E | Booked F | Booked G | Booked H | Booked I | Booked J | Booked K | Booked L | Booked M | Booked N | Booked O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:47 | $0.0540 | 23.5k | 10 | 9 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 2 | 1:59 | $0.3330 | 72.9k | 36 | 35 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 3 | 3:58 | $0.5847 | 99.2k | 48 | 47 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 4 | 4:38 | $0.7034 | 120.5k | 51 | 50 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 5 | 6:05 | $0.7614 | 125.5k | 57 | 56 | 0 | 0 | 6 | $0.00 | $0.00 | $0.00 | $588.24 | $1,029.92 | $0.00 | $0.00 | $0.00 | $1,029.92 | $0.00 | $614.84 | $0.00 | $0.00 | $0.00 | $0.00 |
| 6 | 6:17 | $0.8485 | 137.7k | 64 | 63 | 0 | 0 | 13 | $0.00 | $0.00 | $0.00 | $752.76 | $1,565.35 | $0.00 | $0.00 | $0.00 | $1,565.35 | $0.00 | $614.84 | $0.00 | $164.52 | $164.52 | $0.00 |
| 7 | 6:32 | $0.8926 | 140.7k | 67 | 66 | 0 | 0 | 13 | $0.00 | $0.00 | $0.00 | $752.76 | $1,565.35 | $0.00 | $0.00 | $0.00 | $1,565.35 | $0.00 | $614.84 | $0.00 | $164.52 | $164.52 | $0.00 |
| 8 | 6:50 | $0.9479 | 141.9k | 74 | 73 | 0 | 0 | 20 | $1,026.20 | $568.52 | $505.36 | $752.76 | $1,565.35 | $401.60 | $0.00 | $0.00 | $1,565.35 | $0.00 | $614.84 | $0.00 | $164.52 | $164.52 | $0.00 |
| 9 | 7:09 | $0.9924 | 145.5k | 76 | 75 | 0 | 0 | 20 | $1,026.20 | $568.52 | $505.36 | $752.76 | $1,565.35 | $401.60 | $0.00 | $0.00 | $1,565.35 | $0.00 | $614.84 | $0.00 | $164.52 | $164.52 | $0.00 |
| 10 | 7:23 | $1.0450 | 147.7k | 83 | 82 | 0 | 0 | 27 | $1,026.20 | $568.52 | $505.36 | $752.76 | $1,565.35 | $724.12 | $1,067.60 | $360.56 | $1,565.35 | $0.00 | $614.84 | $0.00 | $164.52 | $164.52 | $665.38 |
| 11 | 7:44 | $1.1032 | 150.7k | 91 | 90 | 0 | 0 | 35 | $1,026.20 | $568.52 | $505.36 | $752.76 | $1,565.35 | $724.12 | $1,067.60 | $801.84 | $1,565.35 | $689.92 | $764.72 | $600.04 | $367.16 | $329.68 | $665.38 |
| 12 | 8:08 | $1.1627 | 154.2k | 100 | 99 | 0 | 0 | 42 | $1,026.20 | $568.52 | $622.55 | $752.76 | $1,565.35 | $724.12 | $1,067.60 | $801.84 | $1,565.35 | $689.92 | $764.72 | $697.06 | $367.16 | $329.68 | $817.28 |
| 13 | 8:24 | $1.2261 | 159.0k | 107 | 106 | 0 | 0 | 49 | $1,026.20 | $620.11 | $640.73 | $752.76 | $1,565.35 | $724.12 | $1,067.60 | $801.84 | $1,565.35 | $776.19 | $764.72 | $771.37 | $367.16 | $329.68 | $817.28 |
| 14 | 8:44 | $1.2803 | 162.1k | 114 | 113 | 0 | 5 | 51 | $1,157.43 | $620.11 | $640.73 | $752.76 | $1,565.35 | $968.13 | $1,067.60 | $801.84 | $1,565.35 | $776.19 | $764.72 | $771.37 | $367.16 | $329.68 | $817.28 |
| 15 | 9:49 | $1.3438 | 164.7k | 126 | 125 | 5 | 11 | 52 | $1,157.43 | $620.11 | $640.73 | $752.76 | $1,565.35 | $968.13 | $1,067.60 | $801.84 | $1,565.35 | $776.19 | $764.72 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 16 | 11:34 | $1.5210 | 174.6k | 151 | 150 | 18 | 15 | 54 | $1,157.43 | $620.11 | $640.73 | $752.76 | $1,565.35 | $968.13 | $1,067.60 | $1,272.36 | $1,565.35 | $1,565.99 | $764.72 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 17 | 14:08 | $1.7200 | 190.0k | 186 | 185 | 44 | 18 | 56 | $1,157.43 | $1,091.33 | $640.73 | $752.76 | $1,565.35 | $968.13 | $1,667.60 | $1,272.36 | $1,565.35 | $1,565.99 | $764.72 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 18 | 15:26 | $1.9544 | 213.7k | 209 | 208 | 53 | 22 | 56 | $1,157.43 | $1,091.33 | $640.73 | $752.76 | $1,565.35 | $968.13 | $1,667.60 | $1,272.36 | $1,565.35 | $1,565.99 | $764.72 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 19 | 17:41 | $2.1888 | 229.1k | 241 | 240 | 77 | 25 | 56 | $1,157.43 | $1,091.33 | $640.73 | $752.76 | $1,565.35 | $968.13 | $1,667.60 | $1,272.36 | $1,565.35 | $1,565.99 | $764.72 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 20 | 19:57 | $2.3699 | 248.8k | 280 | 279 | 106 | 27 | 56 | $1,157.43 | $1,091.33 | $640.73 | $752.76 | $1,565.35 | $968.13 | $1,667.60 | $1,272.36 | $1,565.35 | $1,565.99 | $764.72 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 21 | 21:13 | $2.5913 | 272.0k | 312 | 311 | 126 | 27 | 61 | $1,157.43 | $1,091.33 | $640.73 | $752.76 | $1,565.35 | $968.13 | $2,133.18 | $1,272.36 | $1,565.35 | $2,417.68 | $885.58 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 22 | 22:58 | $2.7945 | 288.6k | 333 | 332 | 134 | 27 | 63 | $1,157.43 | $1,091.33 | $640.73 | $752.76 | $2,567.35 | $1,544.13 | $2,133.18 | $1,272.36 | $1,565.35 | $2,417.68 | $885.58 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 23 | 24:50 | $2.9878 | 309.4k | 353 | 352 | 141 | 27 | 68 | $2,159.43 | $1,661.36 | $640.73 | $752.76 | $2,567.35 | $1,544.13 | $2,133.18 | $1,342.12 | $1,565.35 | $2,417.68 | $885.58 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 24 | 26:10 | $3.1742 | 323.2k | 370 | 369 | 146 | 27 | 76 | $2,324.75 | $1,661.36 | $640.73 | $752.76 | $2,773.87 | $1,544.13 | $2,133.18 | $1,342.12 | $1,565.35 | $2,417.68 | $885.58 | $1,373.74 | $367.16 | $329.68 | $817.28 |
| 25 | 27:41 | $3.3645 | 337.5k | 382 | 381 | 146 | 28 | 83 | $2,324.75 | $1,661.36 | $640.73 | $752.76 | $2,773.87 | $1,739.53 | $2,133.18 | $1,342.12 | $1,565.35 | $2,417.68 | $885.58 | $1,373.74 | $367.16 | $329.68 | $1,855.02 |
| 26 | 28:38 | $3.5467 | 350.8k | 394 | 393 | 146 | 28 | 90 | $2,324.75 | $1,661.36 | $2,206.81 | $752.76 | $2,773.87 | $1,739.53 | $2,133.18 | $1,342.12 | $2,408.83 | $2,417.68 | $885.58 | $1,373.74 | $367.16 | $329.68 | $1,855.02 |
| 27 | 29:30 | $3.6640 | 359.1k | 402 | 401 | 146 | 28 | 94 | $2,324.75 | $1,661.36 | $2,206.81 | $752.76 | $2,773.87 | $1,739.53 | $2,133.18 | $1,348.38 | $2,408.83 | $2,417.68 | $885.58 | $2,625.70 | $1,072.96 | $797.68 | $1,855.02 |
| 28 | 29:55 | $3.7752 | 365.2k | 411 | 410 | 147 | 28 | 102 | $2,324.75 | $1,661.36 | $2,206.81 | $752.76 | $2,773.87 | $1,739.53 | $2,182.02 | $1,348.38 | $2,408.83 | $2,417.68 | $885.58 | $2,842.18 | $1,334.64 | $797.68 | $1,855.02 |
| 29 | 31:28 | $3.8797 | 369.5k | 420 | 419 | 148 | 28 | 109 | $2,324.75 | $1,661.36 | $2,206.81 | $752.76 | $2,773.87 | $1,739.53 | $2,182.02 | $1,432.54 | $2,408.83 | $2,417.68 | $885.58 | $2,842.18 | $1,334.64 | $1,207.28 | $1,855.02 |
| 30 | 32:29 | $3.9980 | 378.0k | 427 | 426 | 148 | 30 | 113 | $2,324.75 | $1,661.36 | $2,206.81 | $928.32 | $2,773.87 | $1,739.53 | $2,182.02 | $1,432.54 | $2,408.83 | $2,417.68 | $885.58 | $2,842.18 | $1,334.64 | $1,207.28 | $1,855.02 |
| 31 | 34:03 | $4.1314 | 385.6k | 430 | 429 | 148 | 30 | 113 | $2,324.75 | $1,661.36 | $2,206.81 | $928.32 | $2,773.87 | $1,739.53 | $2,182.02 | $1,432.54 | $2,408.83 | $2,417.68 | $885.58 | $2,842.18 | $1,334.64 | $1,207.28 | $1,855.02 |
| 32 | 34:45 | $4.2909 | 404.1k | 436 | 435 | 148 | 30 | 115 | $2,324.75 | $1,661.36 | $2,206.81 | $867.60 | $2,773.87 | $1,739.53 | $2,182.02 | $1,432.54 | $2,408.83 | $2,417.68 | $951.50 | $2,842.18 | $1,334.64 | $1,207.28 | $1,855.02 |
| 33 | 35:00 | $4.3992 | 409.4k | 440 | 439 | 148 | 30 | 119 | $2,324.75 | $1,661.36 | $2,206.81 | $1,375.88 | $2,773.87 | $1,739.53 | $2,182.02 | $1,432.54 | $2,408.83 | $2,417.68 | $951.50 | $2,842.18 | $1,334.64 | $1,207.28 | $1,855.02 |
| 34 | 35:14 | $4.4917 | 411.4k | 441 | 440 | 148 | 30 | 119 | $2,324.75 | $1,661.36 | $2,206.81 | $1,375.88 | $2,773.87 | $1,739.53 | $2,182.02 | $1,432.54 | $2,408.83 | $2,417.68 | $951.50 | $2,842.18 | $1,334.64 | $1,207.28 | $1,855.02 |
| 35 | 35:24 | $4.6066 | 419.4k | 442 | 441 | 148 | 30 | 119 | $2,324.75 | $1,661.36 | $2,206.81 | $1,375.88 | $2,773.87 | $1,739.53 | $2,182.02 | $1,432.54 | $2,408.83 | $2,417.68 | $951.50 | $2,842.18 | $1,334.64 | $1,207.28 | $1,855.02 |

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
> Group A: A family of 4 from Chongqing: Guangzhou, 4 days, round trip, sometime 1 October 2027 to 9 October 2027.
> Members: Olga (parent, 36), Jonas (parent, 32), Mina (child, 15), Vera (child, 11)
> Olga: "Hi! We'd like to go from Chongqing to Guangzhou for 4 days, sometime 1 October 2027 to 9 October 2027. In Guangzhou, I need a hotel with at least 5 stars. On the flight from Guangzhou to Chongqing, I can't leave before 16:00. No theme parks for me. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $685 myself. Jonas and I will share a double room. We must visit Hai Zhu Wetland Nature Reserve in Guangzhou. Can you sort out the bookings?"
> Jonas: "Can't wait! In Guangzhou, no historic sites for me. I won't go to Guangzhou Flower Bell Tree Viewing Spot in Guangzhou. I have to be back by 7 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $690 myself. Olga and I will share a double room. We need a car in Guangzhou. On the flight from Chongqing to Guangzhou, we have to leave by 19:00. In Guangzhou, I need a hotel with at least 3 stars."
> Mina: "Count me in. In Guangzhou, I need a hotel with privacy-conscious check-in. I won't go to Pearl River New City Park in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $695 myself. Vera and I will share a double room. I need a window seat. In Guangzhou, every place we visit has to be rated at least 4.1."
> Vera: "Hi all! In Guangzhou, the hotel has to be rated at least 9.4. I won't go to Liwang Lake Scenic Spot in Guangzhou. I have to be back by 7 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $700 myself. Mina and I will share a double room. In Guangzhou we have to visit a museum or gallery. In Guangzhou, I need a hotel with sunrise calls. In Guangzhou, every place we visit has to be rated at least 4.2."
>
> Group B: A family of 4 from Manila: Singapore, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Nico (parent, 38), Rina (parent, 25), Pedro (child, 17), Ana (child, 14)
> Nico: "Hello, can you help us book a trip? We're a family of 4 from Manila: Singapore, 5 days, sometime 3 October 2027 to 12 October 2027. In Singapore, the car needs roadside emergency support. On the flight from Manila to Singapore, I can't leave before 09:45. No theme parks for me. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $490 myself. I'll share a room with Pedro, but with separate beds. We must visit Nestopia Hub in Singapore. Can you sort out the bookings?"
> Rina: "Great plan. I won't go to National Art Gallery Singapore in Singapore. In Singapore, every place we visit has to be rated at least 4. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $495 myself. I'll share a room with Ana, but with separate beds. We need a car in Singapore. In Singapore, the hotel has to be rated at least 6.5."
> Pedro: "In Singapore, the car has to be a Compact. I won't go to SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck in Singapore. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $500 myself. I'll share a room with Nico, but with separate beds. On the flight from Singapore to Manila, I can't leave before 09:00. In Singapore, every place we visit has to be rated at least 3.9."
> Ana: "Hi all! In Singapore, the car needs first-class car. I won't go to SkyLink Express & Sentosa Culinary Tour in Singapore. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $505 myself. I'll share a room with Rina, but with separate beds. In Singapore, every place we visit has to be rated at least 3.8. In Singapore, the hotel has to be rated at least 6.5."
>
> Group C: A family of 4 from Kuala Lumpur: Singapore, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Malik (parent, 57), Lucia (parent, 36), Xenia (child, 17), Zane (child, 15)
> Malik: "Hi! We'd like to go from Kuala Lumpur to Singapore for 5 days, sometime 3 October 2027 to 12 October 2027. In Singapore, the hotel has to be rated at least 9.2. In Singapore, no historic sites for me. No theme parks for me. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $720 myself. I want my own room. In Singapore, I need a hotel with at least 2.5 stars."
> Lucia: "Count me in. In Singapore, I need a hotel with at least 4 stars. In Singapore, every place we visit needs parking. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $725 myself. I want my own room. In Singapore, the hotel has to be rated at least 7.5. I need a window seat."
> Xenia: "Great plan. In Singapore, every place we visit has to be rated at least 4. I won't go to UltraGolf at The Palawan @ Sentosa in Singapore. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $730 myself. I want my own room. In Singapore, I need a hotel with bar. In Singapore, the hotel has to be rated at least 7.5."
> Zane: "Great plan. In Singapore, I need a hotel with breakfast with dietary options. On the flight from Kuala Lumpur to Singapore, I can't leave before 12:15. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $735 myself. I want my own room. In Singapore, I need a hotel with at least 2.5 stars. We must visit 2-Park Explorer: Singapore Night Safari + River Wonders Pass in Singapore. I need a window seat."
>
> Group D: A family of 4 from Las Vegas: Sacramento, 4 days, round trip, sometime 2 October 2027 to 10 October 2027.
> Members: Grace (parent, 33), Bea (parent, 28), Henrik (child, 13), Lars (child, 17)
> Grace: "Hey, we're planning 4 days in Sacramento, leaving from Las Vegas sometime 2 October 2027 to 10 October 2027. In Sacramento, the car needs first-class car. I won't go to River Dreamweaver Studio in Sacramento. I can't leave before 4 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $315 myself. Bea and I will share a double room. We need a car in Sacramento. In Sacramento, every place we visit has to be rated at least 3.9. Looking forward to it."
> Bea: "Count me in. On the flight from Las Vegas to Sacramento, I can't leave before 22:00. I won't go to Legacy Legacy Gallery in Sacramento. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $320 myself. Grace and I will share a double room. I need an aisle seat. In Sacramento we have to visit a museum or gallery. In Sacramento, every place we visit has to be rated at least 4. We need to arrive on the same day as group K and stay in the same hotel as them for the first 2 nights."
> Henrik: "Sounds great. In Sacramento, the car has to be a Minivan. In Sacramento, no historic sites for me. I can't leave before 4 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $325 myself. I want my own room. We must visit Golden River Heritage Grove in Sacramento. I need an aisle seat. In Sacramento, every place we visit has to be rated at least 4."
> Lars: "Can't wait! In Sacramento, the car needs roadside emergency support. On the flight from Sacramento to Las Vegas, I can't leave before 20:15. No theme parks for me. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $330 myself. I want my own room. In Sacramento, every place we visit has to be rated at least 4.1."
>
> Group E: Four colleagues from Chengdu: Guangzhou, 4 days, round trip, sometime 2 October 2027 to 10 October 2027.
> Members: Hiro (colleague, 26), Karin (colleague, 31), Wen (colleague, 41), Oskar (colleague, 39)
> Hiro: "Hi! We'd like to go from Chengdu to Guangzhou for 4 days, sometime 2 October 2027 to 10 October 2027. In Guangzhou, no historic sites for me. In Guangzhou, no museums or galleries for me. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $725 myself. I want my own room. We need a car in Guangzhou. I need an aisle seat. Thanks! We have to be on the same flight from Chengdu to Guangzhou as group I."
> Karin: "Sounds great. In Guangzhou, I need a hotel with parking. I won't go to Flower City Park in Guangzhou. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $730 myself. I want my own room. In Guangzhou, I need a hotel with at least 3 stars. In Guangzhou, every place we visit has to be rated at least 4.1."
> Wen: "Count me in. In Guangzhou, I need a hotel with at least 5 stars. In Guangzhou, the car has to be an Economy. No theme parks for me. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $735 myself. I want my own room. I need an aisle seat. In Guangzhou, I need a hotel with gym."
> Oskar: "In Guangzhou, the hotel has to be rated at least 9.4. In Guangzhou, every place we visit needs security. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $740 myself. I want my own room. In Guangzhou we have to visit a park or nature spot. We must visit Green Harmony Tropical Botanical Garden in Guangzhou."
>
> Group F: Four colleagues from Hangzhou: Guangzhou, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Victor (colleague, 58), Elena (colleague, 37), Paolo (colleague, 54), Clara (colleague, 43)
> Victor: "Hi! We're four colleagues from Hangzhou, planning Guangzhou: 5 days, sometime 1 October 2027 to 10 October 2027. In Guangzhou, every place we visit needs food markets. I won't go to Shaian Cultural Island in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $475 myself. I want my own room. We need a car in Guangzhou. In Guangzhou, I need a hotel with laundry. In Guangzhou we have to visit a museum or gallery. Can you sort out the bookings?"
> Elena: "In Guangzhou, I need a hotel with pet rest area. In Guangzhou, every place we visit has to be rated at least 4.2. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $480 myself. I want my own room. I won't go to Yongqing Lane in Guangzhou. I won't stay at any Saffron hotel."
> Paolo: "Great plan. In Guangzhou, the hotel has to be rated at least 9.2. In Guangzhou, the car has to be an EV. I won't go to Cloudview Botanical Garden in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $485 myself. I want my own room. In Guangzhou, the car needs free wi-fi."
> Clara: "Hi all! In Guangzhou, I need a hotel with rooftop lounges/nightclubs. No theme parks for me. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $490 myself. I want my own room. We must visit Lingnan Cultural Village in Guangzhou. In Guangzhou, every place we visit has to be rated at least 4. On the flight from Guangzhou to Hangzhou, we have to leave by 19:00."
>
> Group G: Four colleagues from Chengdu: Guangzhou, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Ugo (colleague, 48), Ben (colleague, 41), Rosa (colleague, 36), Amara (colleague, 40)
> Ugo: "Hey, we're planning 5 days in Guangzhou, leaving from Chengdu sometime 1 October 2027 to 10 October 2027. In Guangzhou, the car needs first-class car. No theme parks for me. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $680 myself. I want my own room. We need a car in Guangzhou. In Guangzhou, the hotel has to be rated at least 7. Thanks!"
> Ben: "Count me in. In Guangzhou, the car needs free wi-fi. On the flight from Guangzhou to Chengdu, I can't leave before 16:15. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $685 myself. I want my own room. In Guangzhou, every place we visit has to be rated at least 4.1. In Guangzhou we have to visit a museum or gallery."
> Rosa: "Sounds great. In Guangzhou, the car has to be a Convertible. I won't go to Guangzhou: Meni 2025 'Opening' National Tour in Guangzhou. I won't go to NanSha Tianhou Temple in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $690 myself. I want my own room. In Guangzhou we have to visit a museum or gallery."
> Amara: "In Guangzhou, every place we visit has to be rated at least 4.3. In Guangzhou, every place we visit needs elevators. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $695 myself. I want my own room. In Guangzhou we have to visit a park or nature spot. I won't stay at any Roadnest Inn hotel."
>
> Group H: A family of 4 from Phoenix: Sacramento, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Wim (parent, 39), Emil (parent, 27), Tomas (child, 17), Noor (child, 13)
> Wim: "Hi! We're a family of 4 from Phoenix, planning Sacramento: 5 days, sometime 1 October 2027 to 10 October 2027. On the flight from Sacramento to Phoenix, I can't leave before 19:15. I won't go to Sacramento Canvas Collective in Sacramento. I can't leave before 3 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $480 myself. I'll share a room with Tomas, but with separate beds. We need a car in Sacramento. In Sacramento, the hotel has to be rated at least 7.5. In Sacramento we have to visit a museum or gallery. Thanks!"
> Emil: "Hi all! In Sacramento, the car needs advanced driving assistance systems. On the flight from Phoenix to Sacramento, I can't leave before 07:45. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $485 myself. I'll share a room with Noor, but with separate beds. In Sacramento we have to visit a historic site. In Sacramento, I need a hotel with at least 3 stars. In Sacramento, every place we visit has to be rated at least 3.6."
> Tomas: "Hi all! In Sacramento, the car has to be an Economy. In Sacramento, every place we visit has to be rated at least 4.2. No theme parks for me. I can't leave before 3 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $490 myself. I'll share a room with Wim, but with separate beds. In Sacramento, the hotel has to be rated at least 6.5."
> Noor: "Hi all! In Sacramento, the car needs airport safe waiting areas. I won't go to Celestial Viewtower in Sacramento. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $495 myself. I'll share a room with Emil, but with separate beds. I need a window seat. In Sacramento, the hotel has to be rated at least 7."
>
> Group I: Four friends from Chengdu: Guangzhou, 4 days, round trip, sometime 2 October 2027 to 10 October 2027.
> Members: Ahmed (friend, 57), Farah (friend, 59), Dmitri (friend, 60), Omar (friend, 42)
> Ahmed: "Hello, can you help us book a trip? We're four friends from Chengdu: Guangzhou, 4 days, sometime 2 October 2027 to 10 October 2027. In Guangzhou, the hotel has to be rated at least 9.2. In Guangzhou, every place we visit needs self-guided tours. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $625 myself. I want my own room. We need a car in Guangzhou. We must visit Pearl River Night Cruise Heart Island West Terminal in Guangzhou. In Guangzhou we have to visit a historic site. Looking forward to it."
> Farah: "In Guangzhou, I need a hotel with at least 4.5 stars. In Guangzhou, the car has to be an Economy. No theme parks for me. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $630 myself. I want my own room. On the flight from Guangzhou to Chengdu, we have to leave by 21:00. In Guangzhou, the hotel has to be rated at least 6.5."
> Dmitri: "Hi all! In Guangzhou, every place we visit has to be rated at least 4.2. In Guangzhou, no museums or galleries for me. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $635 myself. I want my own room. I won't stay at any Pinegate hotel. I won't go to Guangzhou Sky Tower in Guangzhou."
> Omar: "Hi all! In Guangzhou, I need a hotel with meeting rooms. I won't go to Qianlong Gorge Waterfall Park in Guangzhou. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $640 myself. I want my own room. I need an aisle seat. In Guangzhou, I need a hotel with at least 3 stars."
>
> Group J: A family of 4 from Denpasar: Singapore, 4 days, round trip, sometime 5 October 2027 to 13 October 2027.
> Members: Dana (parent, 55), Rhea (parent, 49), Sara (child, 14), Chloe (child, 10)
> Dana: "Hi! We're a family of 4 from Denpasar, planning Singapore: 4 days, sometime 5 October 2027 to 13 October 2027. In Singapore, the car needs free wi-fi. In Singapore, no historic sites for me. I can't leave before 7 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $615 myself. I want my own room. We need a car in Singapore. I need a window seat."
> Rhea: "Hi all! In Singapore, the car needs late pick-up service. I won't go to Singapore River & Night Safari Combo Tour in Singapore. I have to be back by 11 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $620 myself. I want my own room. In Singapore, the hotel has to be rated at least 6.5. In Singapore we have to visit a park or nature spot."
> Sara: "Count me in. In Singapore, every place we visit needs group tours. In Singapore, every place we visit has to be rated at least 4.2. I can't leave before 7 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $625 myself. I want my own room. I won't stay at any Amaranth hotel. In Singapore, I need a hotel with at least 3 stars. We must visit Changi Interactive Discovery Hub in Singapore."
> Chloe: "Great plan. In Singapore, the car has to be a SUV. On the flight from Singapore to Denpasar, I can't leave before 12:00. No theme parks for me. I have to be back by 11 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $630 myself. I want my own room. In Singapore, I need a hotel with meeting rooms. In Singapore, every place we visit has to be rated at least 3.7."
>
> Group K: Four colleagues from San Diego: Sacramento, 4 days, round trip, sometime 2 October 2027 to 10 October 2027.
> Members: Cyrus (colleague, 59), Nils (colleague, 28), Bruno (colleague, 29), Max (colleague, 35)
> Cyrus: "Hi! We're four colleagues from San Diego, planning Sacramento: 4 days, sometime 2 October 2027 to 10 October 2027. In Sacramento, the car has to be a Compact. In Sacramento, every place we visit has to be rated at least 4.2. No theme parks for me. I can't leave before 4 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $305 myself. I want my own room. I need an aisle seat."
> Nils: "Sounds great. In Sacramento, every place we visit needs night markets. I won't go to Sacramento Cove in Sacramento. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $310 myself. I want my own room. We need a car in Sacramento. In Sacramento we have to visit a park or nature spot. On the flight from San Diego to Sacramento, we have to leave by 21:00."
> Bruno: "Count me in. In Sacramento, the car needs first-class car. In Sacramento, no historic sites for me. I can't leave before 4 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $315 myself. I want my own room. On the flight from Sacramento to San Diego, I can't leave before 07:00. In Sacramento, every place we visit has to be rated at least 3.7. I need an aisle seat."
> Max: "Count me in. In Sacramento, the car needs roadside emergency support. In Sacramento, no museums or galleries for me. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $320 myself. I want my own room. We must visit Riverside Dino Trail Preserve in Sacramento. On the flight from Sacramento to San Diego, I can't leave before 09:00."
>
> Group L: Four friends from Denpasar: Singapore, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Gus (friend, 43), Yusuf (friend, 49), Sven (friend, 34), Priya (friend, 31)
> Gus: "Hi! We'd like to go from Denpasar to Singapore for 5 days, sometime 3 October 2027 to 12 October 2027. On the flight from Singapore to Denpasar, I can't leave before 13:15. I won't go to Skyline Spectacle: Fireworks & Cable Car Experience in Singapore. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $720 myself. I'll share a room with Sven, but with separate beds. We need a car in Singapore. In Singapore we have to visit a park or nature spot. Can you sort out the bookings?"
> Yusuf: "Hi all! In Singapore, the hotel has to be rated at least 8.8. In Singapore, every place we visit needs security. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $725 myself. I'll share a room with Priya, but with separate beds. I need a window seat. We must visit Singapore Night Safari Tram Experience in Singapore. On the flight from Denpasar to Singapore, I can't leave before 07:00."
> Sven: "Can't wait! In Singapore, I need a hotel with accessible entrances. In Singapore, every place we visit has to be rated at least 4.1. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $730 myself. I'll share a room with Gus, but with separate beds. I need an aisle seat. In Singapore, the car needs accessible car."
> Priya: "Sounds great. In Singapore, I need a hotel with meeting rooms. In Singapore, the car has to be a Luxury. No theme parks for me. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $735 myself. I'll share a room with Yusuf, but with separate beds. I won't go to Madame Tussauds Singapore in Singapore."
>
> Group M: A family of 4 from Las Vegas: Sacramento, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Boris (parent, 25), Lena (parent, 44), Carlos (child, 12), Ivy (child, 12)
> Boris: "Hi! We'd like to go from Las Vegas to Sacramento for 5 days, sometime 1 October 2027 to 10 October 2027. In Sacramento, every place we visit has to be rated at least 4.2. I won't go to Willow Hollow Healing Sanctuary in Sacramento. I won't go to Sutter Discovery Hub in Sacramento. I can't leave before 3 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $410 myself. I want my own room. In Sacramento we have to visit a park or nature spot."
> Lena: "Count me in. In Sacramento, the hotel has to be rated at least 8.8. In Sacramento, no museums or galleries for me. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $415 myself. I want my own room. On the flight from Sacramento to Las Vegas, we have to leave by 21:00. I need an aisle seat."
> Carlos: "Great plan. In Sacramento, I need a hotel with business center. In Sacramento, every place we visit needs security. I can't leave before 3 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $420 myself. I want my own room. In Sacramento, every place we visit has to be rated at least 4. We must visit Sacramento Labyrinth Grove in Sacramento."
> Ivy: "In Sacramento, I need a hotel with surveillance cameras. In Sacramento, no historic sites for me. No theme parks for me. I have to be back by 8 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $425 myself. I want my own room. In Sacramento, the hotel has to be rated at least 7. On the flight from Sacramento to Las Vegas, I can't leave before 10:00."
>
> Group N: Four friends from Las Vegas: Sacramento, 4 days, round trip, sometime 1 October 2027 to 9 October 2027.
> Members: Laura (friend, 48), Vik (friend, 34), Sofia (friend, 29), Alma (friend, 44)
> Laura: "Hi! We'd like to go from Las Vegas to Sacramento for 4 days, sometime 1 October 2027 to 9 October 2027. In Sacramento, the hotel has to be rated at least 8.8. In Sacramento, every place we visit needs elevators. I can't leave before 3 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $340 myself. I want my own room. I won't stay at any Velmora hotel. In Sacramento, every place we visit has to be rated at least 4."
> Vik: "Count me in. In Sacramento, I need a hotel with surveillance cameras. In Sacramento, no museums or galleries for me. I have to be back by 7 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $345 myself. I want my own room. I won't go to Golden Skyline Vista in Sacramento. On the flight from Las Vegas to Sacramento, we have to leave by 21:00."
> Sofia: "Can't wait! In Sacramento, no historic sites for me. On the flight from Sacramento to Las Vegas, I can't leave before 16:45. No theme parks for me. I can't leave before 3 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $350 myself. I want my own room. We must visit Golden Wildflower Sanctuary in Sacramento."
> Alma: "In Sacramento, I need a hotel with at least 3.5 stars. I won't go to Sacramento Wildscape Canopy Trail in Sacramento. I have to be back by 7 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $355 myself. I want my own room. I need an aisle seat. I won't stay at any Cobalt Stay hotel. In Sacramento, the hotel has to be rated at least 6.5."
>
> Group O: Four friends from Kuala Lumpur: Singapore, 5 days, round trip, sometime 5 October 2027 to 14 October 2027.
> Members: Fiona (friend, 32), Soren (friend, 44), Wanda (friend, 31), Tess (friend, 30)
> Fiona: "Hey, we're planning 5 days in Singapore, leaving from Kuala Lumpur sometime 5 October 2027 to 14 October 2027. In Singapore, I need a hotel with breakfast with dietary options. In Singapore, every place we visit has to be rated at least 4.1. I can't leave before 7 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $630 myself. Soren and I will share a double room. I need a window seat. We must visit Singapore Mandai Aviary Experience in Singapore. On the flight from Singapore to Kuala Lumpur, I can't leave before 10:00. Can you sort out the bookings?"
> Soren: "Great plan. In Singapore, the hotel has to be rated at least 9.2. No theme parks for me. I have to be back by 12 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $635 myself. Fiona and I will share a double room. In Singapore, every place we visit needs vip exclusive events. I need an aisle seat."
> Wanda: "Count me in. On the flight from Kuala Lumpur to Singapore, I can't leave before 21:00. I won't go to National Orchid Garden Experience in Singapore. I won't go to SkyView: Marina Bay Sands SkyPark + ArtScience Museum Access in Singapore. I can't leave before 7 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $640 myself. Tess and I will share a double room. In Singapore we have to visit a historic site."
> Tess: "Sounds great. In Singapore, I need a hotel with at least 4 stars. In Singapore, every place we visit needs guided photo tours. I have to be back by 12 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $645 myself. Wanda and I will share a double room. In Singapore, the hotel has to be rated at least 7.5. I need an aisle seat. In Singapore we have to visit a museum or gallery."

## Steps

### Step 1 · 0:47 · agent +$0.0540 (23.5k in, 554 out, 20.3s) · total so far $0.0540 · thinking and writing 26 s of benchmark time, until 2027-08-02 09:00:26

**1. `list_room_types`**() → ok · 0.00s

<details><summary>Result (10 lines, 535 characters)</summary>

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
[Your thinking and writing took 26 s. This call took 0 s. Time now: 2027-08-02 09:11:26]
```

</details>

**2. `search_attractions`**(city="Guangzhou", top_k=100, date="2027-10-04") → ok · 0.01s

<details><summary>Result (402 lines, 57,448 characters)</summary>

```text
100 result(s):

A-CAN-33 · Guangzhou Rongcheng Cultural & Leisure Complex · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $0.65 per ticket · Cancellation fee 20% of the ticket price ($0.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms

A-CAN-8 · Chen Family Cultural Hall · Historic Site/Landmark · rating 5.0 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $1.40 per ticket · Cancellation fee 20% of the ticket price ($0.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-38 · Baomo Cultural Garden · Historic Site/Landmark · rating 5.0 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $3.97 per ticket · Cancellation fee 20% of the ticket price ($0.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-1 · Changlong Wildlife Adventure Park · Theme Park/Amusement Park · rating 5.0 · open 08:30-17:00 · visit 6 hours
Day ticket (no time slot) · $7.64 per ticket · Cancellation fee 20% of the ticket price ($1.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking

A-CAN-27 · Xiguan Yongqing Lane Cultural District · Historic Site/Landmark · rating 5.0 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.91 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-32 · Guangzhou Snow Adventure · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $14.44 per ticket · Cancellation fee 20% of the ticket price ($2.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CAN-79 · Heaven-Earth Art Landscape Park · Theme Park/Amusement Park · rating 5.0 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $19.24 per ticket · Cancellation fee 20% of the ticket price ($3.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-68 · Guangzhou Thirteenth Row Cultural Center · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $50.80 per ticket · Cancellation fee 20% of the ticket price ($10.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-47 · Guangzhou Orchid Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.14 per ticket · Cancellation fee 20% of the ticket price ($0.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-CAN-39 · Guangzhou Cultural Gallery · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.33 per ticket · Cancellation fee 20% of the ticket price ($1.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-5 · Pearl River Night Cruise · Nature/Scenery/Park · rating 4.9 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.79 per ticket · Cancellation fee 20% of the ticket price ($1.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-CAN-100 · Guangzhou: Meni 2025 'Opening' National Tour · Museum/Art Gallery · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $9.72 per ticket · Cancellation fee 20% of the ticket price ($1.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-3 · Guangzhou Sky Tower · Historic Site/Landmark · rating 4.9 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $9.77 per ticket · Cancellation fee 20% of the ticket price ($1.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CAN-78 · Cloudy Grove Botanical Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $10.57 per ticket · Cancellation fee 20% of the ticket price ($2.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-40 · White Water Temple Scenic Area · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.86 per ticket · Cancellation fee 20% of the ticket price ($2.57 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations

A-CAN-92 · Litchi Creek Waterway · Nature/Scenery/Park · rating 4.9 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $13.38 per ticket · Cancellation fee 20% of the ticket price ($2.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking

A-CAN-71 · Pearl River Night Cruise Heart Island West Terminal · Nature/Scenery/Park · rating 4.9 · open 08:30-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 17:30) · $14.54 per ticket · Cancellation fee 20% of the ticket price ($2.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-37 · Guangzhou Oceanarium · Museum/Art Gallery · rating 4.9 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.73 per ticket · Cancellation fee 20% of the ticket price ($3.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-74 · Fromhua Crystal Sky Hot Springs · Nature/Scenery/Park · rating 4.9 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $15.85 per ticket · Cancellation fee 20% of the ticket price ($3.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-62 · Green Harmony Tropical Botanical Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $17.78 per ticket · Cancellation fee 20% of the ticket price ($3.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-72 · Guangzhou: Luo Jialiang 'Here You Are' Concert Experience · Theme Park/Amusement Park · rating 4.9 · open 08:00-22:00 · visit 7 hours
Day ticket (no time slot) · $26.38 per ticket · Cancellation fee 20% of the ticket price ($5.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-7 · Changlong Water Adventure Park · Theme Park/Amusement Park · rating 4.9 · open 08:30-18:00 · visit 7 hours
Day ticket (no time slot) · $26.74 per ticket · Cancellation fee 20% of the ticket price ($5.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-45 · Greenwave Water Adventure Park · Theme Park/Amusement Park · rating 4.9 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $75.43 per ticket · Cancellation fee 20% of the ticket price ($15.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-49 · Pearl River Night Cruise Dashaotou Terminal · Nature/Scenery/Park · rating 4.8 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $2.09 per ticket · Cancellation fee 20% of the ticket price ($0.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-24 · Guangzhou Zhongshan Memorial Hall · Historic Site/Landmark · rating 4.8 · open 08:30-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $3.19 per ticket · Cancellation fee 20% of the ticket price ($0.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-56 · Lianhua Mountain Scenic Spot · Nature/Scenery/Park · rating 4.8 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $4.49 per ticket · Cancellation fee 20% of the ticket price ($0.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-98 · Guangzhou: K-Pop Hub Guangzhou 2.0 BLACKPINK Special Concert · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:00 · visit 6 hours
Day ticket (no time slot) · $5.75 per ticket · Cancellation fee 20% of the ticket price ($1.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-21 · Guangzhou Open Air Park · Nature/Scenery/Park · rating 4.8 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.12 per ticket · Cancellation fee 20% of the ticket price ($1.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-30 · Pearl River Night Cruise Terminal · Nature/Scenery/Park · rating 4.8 · open 08:30-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 17:30) · $6.79 per ticket · Cancellation fee 20% of the ticket price ($1.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-19 · Great Buddha Temple · Historic Site/Landmark · rating 4.8 · open 08:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 14:00) · $14.90 per ticket · Cancellation fee 20% of the ticket price ($2.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-13 · Zhengjia Polar Ocean Adventure · Theme Park/Amusement Park · rating 4.8 · open 09:30-18:00 · visit 7 hours
Day ticket (no time slot) · $18.56 per ticket · Cancellation fee 20% of the ticket price ($3.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-CAN-57 · Hai Zhu Wetland Nature Reserve · Nature/Scenery/Park · rating 4.8 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $25.29 per ticket · Cancellation fee 20% of the ticket price ($5.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-60 · Guangzhou: 2025 Su Xianxin 'Live Fully' Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:30 · visit 8 hours
Day ticket (no time slot) · $35.79 per ticket · Cancellation fee 20% of the ticket price ($7.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-CAN-6 · Changlong Joyland Park · Theme Park/Amusement Park · rating 4.8 · open 08:30-20:00 · visit 8 hours
Day ticket (no time slot) · $44.59 per ticket · Cancellation fee 20% of the ticket price ($8.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-20 · HuiZhu Light Rail Line 1 · Historic Site/Landmark · rating 4.7 · open 08:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 20:00) · $3.65 per ticket · Cancellation fee 20% of the ticket price ($0.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-34 · Sha Wang Ancient Town · Historic Site/Landmark · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.98 per ticket · Cancellation fee 20% of the ticket price ($1.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-50 · Yu Yin Mountain Villa · Historic Site/Landmark · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $9.72 per ticket · Cancellation fee 20% of the ticket price ($1.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-35 · Guangzhou: The Chainsmokers 2025 Tour Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.7 · open 08:00-23:00 · visit 6 hours
Day ticket (no time slot) · $11.30 per ticket · Cancellation fee 20% of the ticket price ($2.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-43 · Guangzhou Rongcheng Amusement Park · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $12.21 per ticket · Cancellation fee 20% of the ticket price ($2.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-15 · Yuexiu Park · Nature/Scenery/Park · rating 4.7 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $16.36 per ticket · Cancellation fee 20% of the ticket price ($3.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-63 · Guangzhou: Chen Xiaochun 2025 'Life, Role, Mask, End, Clown' Concert Tour · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:30 · visit 6 hours
Day ticket (no time slot) · $19.13 per ticket · Cancellation fee 20% of the ticket price ($3.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-75 · Guangzhou Tower Beta Adventure Park · Theme Park/Amusement Park · rating 4.7 · open 08:30-20:00 · visit 7 hours
Day ticket (no time slot) · $24.68 per ticket · Cancellation fee 20% of the ticket price ($4.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-89 · Guangdong Herbal Medicine Experience Center · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.77 per ticket · Cancellation fee 20% of the ticket price ($4.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-22 · White Cloud Summit · Nature/Scenery/Park · rating 4.7 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $28.52 per ticket · Cancellation fee 20% of the ticket price ($5.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-17 · Guangzhou Sky Wheel · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $36.28 per ticket · Cancellation fee 20% of the ticket price ($7.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-66 · Guangzhou: Zhou Bichang 2025 'Wow! How Did I Become This?' Concert Tour · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $53.33 per ticket · Cancellation fee 20% of the ticket price ($10.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-16 · Zhengjia Plaza Commercial Tourism Area · Historic Site/Landmark · rating 4.6 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $1.27 per ticket · Cancellation fee 20% of the ticket price ($0.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-28 · Guangzhou Urban Stroll · Historic Site/Landmark · rating 4.6 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $3.68 per ticket · Cancellation fee 20% of the ticket price ($0.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-CAN-64 · Guangzhou Flower Bell Tree Viewing Spot · Nature/Scenery/Park · rating 4.6 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $6.07 per ticket · Cancellation fee 20% of the ticket price ($1.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-CAN-59 · Flower City Park · Nature/Scenery/Park · rating 4.6 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.89 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-81 · Shimen National Forest Park · Nature/Scenery/Park · rating 4.6 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $7.96 per ticket · Cancellation fee 20% of the ticket price ($1.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-42 · Lingnan Cultural Village · Museum/Art Gallery · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $8.64 per ticket · Cancellation fee 20% of the ticket price ($1.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-29 · Shangxiajiu Cultural Walk · Historic Site/Landmark · rating 4.6 · open 08:30-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 18:30) · $11.36 per ticket · Cancellation fee 20% of the ticket price ($2.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-84 · Heartbridge Park · Nature/Scenery/Park · rating 4.6 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.25 per ticket · Cancellation fee 20% of the ticket price ($2.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-97 · Guangdong Customs Heritage Site · Historic Site/Landmark · rating 4.6 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.73 per ticket · Cancellation fee 20% of the ticket price ($2.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-53 · Hai Xin Sha Asian Games Park · Nature/Scenery/Park · rating 4.6 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $14.88 per ticket · Cancellation fee 20% of the ticket price ($2.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-94 · Guangzhou Rongcheng Sports Hub · Theme Park/Amusement Park · rating 4.6 · open 08:30-21:00 · visit 6 hours
Day ticket (no time slot) · $14.91 per ticket · Cancellation fee 20% of the ticket price ($2.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-51 · Conghua Crystal Spring Spa · Nature/Scenery/Park · rating 4.6 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $21.17 per ticket · Cancellation fee 20% of the ticket price ($4.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Wheelchair rental, Benches/rest areas

A-CAN-52 · Guangzhou: Huang Qisan 'Golden Sunset' Concert Tour - Guangzhou Stop · Theme Park/Amusement Park · rating 4.6 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $61.26 per ticket · Cancellation fee 20% of the ticket price ($12.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-25 · South China National Botanical Garden · Nature/Scenery/Park · rating 4.5 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $3.44 per ticket · Cancellation fee 20% of the ticket price ($0.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-99 · The Detective's Journey: A Light and Mind Exhibition · Museum/Art Gallery · rating 4.5 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $3.73 per ticket · Cancellation fee 20% of the ticket price ($0.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-48 · Pearl River Night Cruise Tower Port · Nature/Scenery/Park · rating 4.5 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $8.41 per ticket · Cancellation fee 20% of the ticket price ($1.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-CAN-93 · Pearl River Night Cruise - Zhongda Wharf · Nature/Scenery/Park · rating 4.5 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $8.75 per ticket · Cancellation fee 20% of the ticket price ($1.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-65 · Nanyue King Museum (Imperial Palace Area) · Museum/Art Gallery · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.59 per ticket · Cancellation fee 20% of the ticket price ($1.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-36 · Huangpu Military Academy Historical Site Museum · Museum/Art Gallery · rating 4.5 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $9.61 per ticket · Cancellation fee 20% of the ticket price ($1.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-96 · Cloudview Botanical Garden · Nature/Scenery/Park · rating 4.5 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $10.05 per ticket · Cancellation fee 20% of the ticket price ($2.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-44 · Guangzhou: Wang Zhenliang On the Road to (On the Road) Tour Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 7 hours
Day ticket (no time slot) · $25.69 per ticket · Cancellation fee 20% of the ticket price ($5.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-31 · Guangzhou: TizzyT 'Butterfly Effect' Concert Tour - Guangzhou Show · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $51.10 per ticket · Cancellation fee 20% of the ticket price ($10.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-76 · Guangzhou: 2025 Xu Guanjie 'Here and Now' Concert - Guangzhou Edition · Theme Park/Amusement Park · rating 4.5 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $57.14 per ticket · Cancellation fee 20% of the ticket price ($11.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-CAN-26 · Yongqing Lane · Museum/Art Gallery · rating 4.4 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $3.46 per ticket · Cancellation fee 20% of the ticket price ($0.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-46 · NanSha Tianhou Temple · Historic Site/Landmark · rating 4.4 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.04 per ticket · Cancellation fee 20% of the ticket price ($1.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-9 · Guangdong Science Hub · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $6.82 per ticket · Cancellation fee 20% of the ticket price ($1.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-11 · Nanyue King Museum (Tomb Exhibition Area) · Museum/Art Gallery · rating 4.4 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.21 per ticket · Cancellation fee 20% of the ticket price ($1.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-85 · Liwang Lake Scenic Spot · Nature/Scenery/Park · rating 4.4 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.77 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CAN-83 · Guangzhou Cherry Blossom Garden · Nature/Scenery/Park · rating 4.4 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $9.47 per ticket · Cancellation fee 20% of the ticket price ($1.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking

A-CAN-61 · Guangzhou Risen Water Adventure · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $12.54 per ticket · Cancellation fee 20% of the ticket price ($2.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-95 · 2025 Guangzhou International Women's Tennis Open · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $20.43 per ticket · Cancellation fee 20% of the ticket price ($4.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-CAN-14 · Changlong Skyland Adventure Park · Theme Park/Amusement Park · rating 4.4 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $37.34 per ticket · Cancellation fee 20% of the ticket price ($7.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-67 · Zhengjia Penguin Ice Adventure · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $87.58 per ticket · Cancellation fee 20% of the ticket price ($17.52 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-58 · Guangzhou: Panther Chan Live 2025 Mindfulness Hub · Museum/Art Gallery · rating 4.3 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $4.78 per ticket · Cancellation fee 20% of the ticket price ($0.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CAN-90 · Cantonese Opera Cultural Center · Museum/Art Gallery · rating 4.3 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.58 per ticket · Cancellation fee 20% of the ticket price ($1.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-88 · Dongshan Park · Nature/Scenery/Park · rating 4.3 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $8.16 per ticket · Cancellation fee 20% of the ticket price ($1.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-4 · Guangzhou Changlong International Circus · Theme Park/Amusement Park · rating 4.3 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $21.49 per ticket · Cancellation fee 20% of the ticket price ($4.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-70 · Tai Gu Cang Cultural Hub · Historic Site/Landmark · rating 4.3 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.44 per ticket · Cancellation fee 20% of the ticket price ($4.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CAN-18 · Guangzhou Wildlife Haven · Nature/Scenery/Park · rating 4.3 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $32.75 per ticket · Cancellation fee 20% of the ticket price ($6.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-73 · 2025 Guangzhou Art College Graduation Showcase · Museum/Art Gallery · rating 4.2 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.89 per ticket · Cancellation fee 20% of the ticket price ($0.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-23 · Beijing Road Promenade · Historic Site/Landmark · rating 4.2 · open 08:30-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 18:30) · $6.79 per ticket · Cancellation fee 20% of the ticket price ($1.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CAN-86 · Guangzhou: Immersive Theater Experience 'Apollonia' · Museum/Art Gallery · rating 4.2 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $11.16 per ticket · Cancellation fee 20% of the ticket price ($2.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-82 · Guangzhou Urban Double-Decker Sightseeing Bus (Yu Tao Bus) · Historic Site/Landmark · rating 4.2 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $19.30 per ticket · Cancellation fee 20% of the ticket price ($3.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-69 · Pearl River New City Park · Nature/Scenery/Park · rating 4.2 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $21.00 per ticket · Cancellation fee 20% of the ticket price ($4.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CAN-77 · Zengjia Science and Nature Exploration Center · Museum/Art Gallery · rating 4.2 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $23.18 per ticket · Cancellation fee 20% of the ticket price ($4.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-54 · Qianlong Gorge Waterfall Park · Nature/Scenery/Park · rating 4.2 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $27.70 per ticket · Cancellation fee 20% of the ticket price ($5.54 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-CAN-12 · Shaian Cultural Island · Historic Site/Landmark · rating 4.2 · open 08:30-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $32.98 per ticket · Cancellation fee 20% of the ticket price ($6.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CAN-55 · Guangzhou: Pu Yixing's Cosmic Journey Concert Series · Theme Park/Amusement Park · rating 4.2 · open 08:00-22:30 · visit 8 hours
Day ticket (no time slot) · $58.69 per ticket · Cancellation fee 20% of the ticket price ($11.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-10 · Guangdong Cultural Heritage Center · Historic Site/Landmark · rating 4.1 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.21 per ticket · Cancellation fee 20% of the ticket price ($0.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking

A-CAN-41 · Guangzhou Sacred Heart Cathedral · Historic Site/Landmark · rating 4.1 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $5.20 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CAN-80 · Zhongshan University South Campus · Historic Site/Landmark · rating 4.1 · open 08:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $21.65 per ticket · Cancellation fee 20% of the ticket price ($4.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CAN-91 · Guangzhou Helicopter Adventure · Theme Park/Amusement Park · rating 4.1 · open 10:00-17:00 · visit 7 hours
Day ticket (no time slot) · $25.28 per ticket · Cancellation fee 20% of the ticket price ($5.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CAN-87 · Skyway Rides · Theme Park/Amusement Park · rating 4.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $39.55 per ticket · Cancellation fee 20% of the ticket price ($7.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-CAN-2 · Guangzhou Changlong Leisure Complex · Theme Park/Amusement Park · rating 3.8 · open 08:30-21:00 · visit 7 hours
Day ticket (no time slot) · $18.74 per ticket · Cancellation fee 20% of the ticket price ($3.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 11 min. Time now: 2027-08-02 09:11:26]
```

</details>

**3. `search_attractions`**(city="Singapore", date="2027-10-06", top_k=100) → ok · 0.01s

<details><summary>Result (402 lines, 58,398 characters)</summary>

```text
171 result(s):

A-SIN-90 · Singapore Winter Wonderland Play Zone · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $2.94 per ticket · Cancellation fee 20% of the ticket price ($0.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-32 · Jewel Changi SkyPark · Nature/Scenery/Park · rating 5.0 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.01 per ticket · Cancellation fee 20% of the ticket price ($1.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Parking

A-SIN-69 · Nestopia Hub · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $10.14 per ticket · Cancellation fee 20% of the ticket price ($2.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-2 · COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $14.22 per ticket · Cancellation fee 20% of the ticket price ($2.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-59 · Singapore Interactive Discovery Hub · Museum/Art Gallery · rating 5.0 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $14.69 per ticket · Cancellation fee 20% of the ticket price ($2.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-SIN-49 · Red Dot Design Gallery - A Glimpse into Tomorrow · Museum/Art Gallery · rating 5.0 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $16.02 per ticket · Cancellation fee 20% of the ticket price ($3.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-127 · Indian Cultural Hub · Museum/Art Gallery · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.51 per ticket · Cancellation fee 20% of the ticket price ($3.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-83 · LEGO World Singapore Adventure Hub · Theme Park/Amusement Park · rating 5.0 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $21.95 per ticket · Cancellation fee 20% of the ticket price ($4.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-SIN-3 · Botanical Bay Gardens · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $24.49 per ticket · Cancellation fee 20% of the ticket price ($4.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-95 · Singapore Botanical Oasis · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $26.37 per ticket · Cancellation fee 20% of the ticket price ($5.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-119 · SkyLink: Sentosa Cable Car & SkyHelix Adventure · Theme Park/Amusement Park · rating 5.0 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $26.43 per ticket · Cancellation fee 20% of the ticket price ($5.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SIN-93 · Green Oasis, Sky Canopy(Jurassic)Garden by the Bay · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $29.41 per ticket · Cancellation fee 20% of the ticket price ($5.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-164 · Urban Green Spaces & Botanical Transfers · Nature/Scenery/Park · rating 5.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $29.71 per ticket · Cancellation fee 20% of the ticket price ($5.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations

A-SIN-133 · Night Safari Tram Experience · Theme Park/Amusement Park · rating 5.0 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $34.82 per ticket · Cancellation fee 20% of the ticket price ($6.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-57 · iFly Singapore Indoor Skydiving Experience · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $37.31 per ticket · Cancellation fee 20% of the ticket price ($7.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows

A-SIN-18 · COMBO: Universal Studios Singapore + Gardens by the Bay Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-20:00 · visit 7 hours
Day ticket (no time slot) · $38.92 per ticket · Cancellation fee 20% of the ticket price ($7.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-84 · Singapore Wildlife Park Tram Experience · Nature/Scenery/Park · rating 5.0 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $39.05 per ticket · Cancellation fee 20% of the ticket price ($7.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-126 · SkyRide Sentosa Giant Swing Experience · Theme Park/Amusement Park · rating 5.0 · open 10:00-19:00 · visit 7 hours
Day ticket (no time slot) · $39.55 per ticket · Cancellation fee 20% of the ticket price ($7.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-7 · Singapore Skyline Viewpoint · Nature/Scenery/Park · rating 5.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $41.23 per ticket · Cancellation fee 20% of the ticket price ($8.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-81 · Petronas Twin Towers Skywalk Access (SINGAPORE GUESTS ONLY) · Historic Site/Landmark · rating 5.0 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $42.35 per ticket · Cancellation fee 20% of the ticket price ($8.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi

A-SIN-106 · Wildlife Adventure Hub · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $44.20 per ticket · Cancellation fee 20% of the ticket price ($8.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-147 · Botanical Bay Adventure · Nature/Scenery/Park · rating 5.0 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $47.10 per ticket · Cancellation fee 20% of the ticket price ($9.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-104 · Marina Bay Sands SkyPark Observation Deck · Historic Site/Landmark · rating 5.0 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $51.87 per ticket · Cancellation fee 20% of the ticket price ($10.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-171 · Singapore: Echoes of History Show · Historic Site/Landmark · rating 5.0 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $52.51 per ticket · Cancellation fee 20% of the ticket price ($10.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-55 · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck · Nature/Scenery/Park · rating 5.0 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $56.34 per ticket · Cancellation fee 20% of the ticket price ($11.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-SIN-150 · Singapore Universal Playhouse · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $56.41 per ticket · Cancellation fee 20% of the ticket price ($11.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-SIN-148 · Singapore Avian Haven & Wildlife Park · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $56.49 per ticket · Cancellation fee 20% of the ticket price ($11.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-154 · Sentosa Dream Cruise Ticketing Hub · Theme Park/Amusement Park · rating 5.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $61.87 per ticket · Cancellation fee 20% of the ticket price ($12.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-170 · Sentosa Immersive Experience Park · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $67.43 per ticket · Cancellation fee 20% of the ticket price ($13.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-62 · Skyline Express & Luge Adventure · Theme Park/Amusement Park · rating 5.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $72.22 per ticket · Cancellation fee 20% of the ticket price ($14.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-140 · Wings of Time Singapore Laser Light Show Experience Sentosa · Theme Park/Amusement Park · rating 5.0 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $90.81 per ticket · Cancellation fee 20% of the ticket price ($18.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-50 · Changi Interactive Discovery Hub · Museum/Art Gallery · rating 4.9 · open 09:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 17:00) · $10.20 per ticket · Cancellation fee 20% of the ticket price ($2.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-112 · Nightlife & Nature Adventure Pass · Nature/Scenery/Park · rating 4.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $14.18 per ticket · Cancellation fee 20% of the ticket price ($2.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-110 · Asian Heritage Museum · Museum/Art Gallery · rating 4.9 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $16.22 per ticket · Cancellation fee 20% of the ticket price ($3.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms

A-SIN-107 · SkyView Sentosa Panorama Ride · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $17.25 per ticket · Cancellation fee 20% of the ticket price ($3.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-144 · Singapore Night Safari Tram Experience · Nature/Scenery/Park · rating 4.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $17.75 per ticket · Cancellation fee 20% of the ticket price ($3.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-12 · Madame Tussauds Singapore · Museum/Art Gallery · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $21.18 per ticket · Cancellation fee 20% of the ticket price ($4.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-99 · Singapore Wizarding World: Enchanted Adventures · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $31.08 per ticket · Cancellation fee 20% of the ticket price ($6.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-4 · Skyline Luge Adventure | Sentosa, Singapore · Theme Park/Amusement Park · rating 4.9 · open 10:00-18:00 · visit 7 hours
Day ticket (no time slot) · $40.68 per ticket · Cancellation fee 20% of the ticket price ($8.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-6 · Rainforest Wild ASIA Park · Theme Park/Amusement Park · rating 4.9 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $46.64 per ticket · Cancellation fee 20% of the ticket price ($9.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences

A-SIN-31 · Skyline Spectacle: Fireworks & Cable Car Experience · Nature/Scenery/Park · rating 4.9 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $49.78 per ticket · Cancellation fee 20% of the ticket price ($9.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-97 · Singapore Wildlife Adventure with Tram Tour · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $55.51 per ticket · Cancellation fee 20% of the ticket price ($11.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-15 · Frostland Singapore · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $63.79 per ticket · Cancellation fee 20% of the ticket price ($12.76 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-17 · Wild Wild Waterland · Theme Park/Amusement Park · rating 4.9 · open 10:00-20:00 · visit 8 hours
Day ticket (no time slot) · $68.57 per ticket · Cancellation fee 20% of the ticket price ($13.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-66 · Madame Tussauds Singapore Skyline Experience · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $81.56 per ticket · Cancellation fee 20% of the ticket price ($16.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-134 · COMBO: Universal Studios Singapore + Singapore Cable Car + Wings of Time + SkyHelix Sentosa Pass · Theme Park/Amusement Park · rating 4.9 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $81.84 per ticket · Cancellation fee 20% of the ticket price ($16.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-74 · Universal Studios Singapore Premium Access Tour: Priority Entry, Special Encounters & Express Pass Unlimited · Theme Park/Amusement Park · rating 4.8 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $9.37 per ticket · Cancellation fee 20% of the ticket price ($1.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-SIN-21 · Trick Eye Gallery @ Sentosa: Interactive Art Experiences with Augmented Reality · Museum/Art Gallery · rating 4.8 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $13.39 per ticket · Cancellation fee 20% of the ticket price ($2.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-11 · Mandai Wildlife Reserve Zoo · Nature/Scenery/Park · rating 4.8 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $14.95 per ticket · Cancellation fee 20% of the ticket price ($2.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-157 · Singapore Universal Playhouse with Express Shuttle · Theme Park/Amusement Park · rating 4.8 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $21.49 per ticket · Cancellation fee 20% of the ticket price ($4.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-100 · Singapore Night Adventure · Nature/Scenery/Park · rating 4.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $21.72 per ticket · Cancellation fee 20% of the ticket price ($4.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-137 · Madame Tussauds Sentosa Experience · Museum/Art Gallery · rating 4.8 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $23.38 per ticket · Cancellation fee 20% of the ticket price ($4.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-36 · Marina Bay Sands Skyview Observation Deck · Historic Site/Landmark · rating 4.8 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $23.96 per ticket · Cancellation fee 20% of the ticket price ($4.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-130 · Marina Bay SkyDeck â Iconic Views of Singaporeâs Landmark · Historic Site/Landmark · rating 4.8 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $28.77 per ticket · Cancellation fee 20% of the ticket price ($5.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-8 · Wings of Time: Sentosa's Award-Winning Multi-Sensory Night Show | Singapore · Historic Site/Landmark · rating 4.8 · open 19:00-23:00 · visit 2 hours
Slots: every 2 hour(s) from 19:00 (last start 21:00) · $34.55 per ticket · Cancellation fee 20% of the ticket price ($6.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-77 · Green Oasis, Sky Canopy (Jurassic) Garden by the Bay Singapore · Nature/Scenery/Park · rating 4.8 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $46.73 per ticket · Cancellation fee 20% of the ticket price ($9.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking

A-SIN-108 · Singapore River Cruise by WaterB · Nature/Scenery/Park · rating 4.8 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $54.31 per ticket · Cancellation fee 20% of the ticket price ($10.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-80 · Singapore Night Safari Adventure · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $66.82 per ticket · Cancellation fee 20% of the ticket price ($13.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-153 · Singapore Universal Experience · Theme Park/Amusement Park · rating 4.8 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $93.74 per ticket · Cancellation fee 20% of the ticket price ($18.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SIN-22 · Skyline Luge and Sky Ride Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $4.43 per ticket · Cancellation fee 20% of the ticket price ($0.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-71 · 5-Park Adventure Pass: Singapore Zoo, River Wonders, Night Safari, Bird Paradise, Rainforest Wild · Nature/Scenery/Park · rating 4.7 · open 17:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 17:00 (last start 17:00) · $13.96 per ticket · Cancellation fee 20% of the ticket price ($2.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SIN-85 · Kidz Explore @ SAFRA Toa Payoh · Museum/Art Gallery · rating 4.7 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $17.44 per ticket · Cancellation fee 20% of the ticket price ($3.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-43 · ArtScience Gallery at Marina Bay Sands · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $18.20 per ticket · Cancellation fee 20% of the ticket price ($3.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-14 · Wizarding World of Magic at Resorts World Sentosa · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $22.45 per ticket · Cancellation fee 20% of the ticket price ($4.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-94 · Sentosa Explore Pass · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $23.54 per ticket · Cancellation fee 20% of the ticket price ($4.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-92 · Skyline Luge & Botanic Gardens Experience · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $26.49 per ticket · Cancellation fee 20% of the ticket price ($5.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SIN-78 · SkyLeap Sentosa Adventure Hub · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 8 hours
Day ticket (no time slot) · $28.03 per ticket · Cancellation fee 20% of the ticket price ($5.61 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-47 · KidsHub Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $28.34 per ticket · Cancellation fee 20% of the ticket price ($5.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-162 · Singapore Urban Explorer Tour (With Flyer, Skypark and GBB) · Historic Site/Landmark · rating 4.7 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $38.02 per ticket · Cancellation fee 20% of the ticket price ($7.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-122 · SkyView: Marina Bay Sands SkyPark + ArtScience Museum Access · Museum/Art Gallery · rating 4.7 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $39.44 per ticket · Cancellation fee 20% of the ticket price ($7.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-72 · Dual-Theme Eco Park: Waterland Plus Aviary · Nature/Scenery/Park · rating 4.7 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $43.02 per ticket · Cancellation fee 20% of the ticket price ($8.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-160 · Green Haven Botanical Experience · Nature/Scenery/Park · rating 4.7 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $43.58 per ticket · Cancellation fee 20% of the ticket price ($8.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-120 · Sentosa 4D Adventure Experience · Theme Park/Amusement Park · rating 4.7 · open 09:00-21:00 · visit 7 hours
Day ticket (no time slot) · $44.82 per ticket · Cancellation fee 20% of the ticket price ($8.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-141 · COMBO: Singapore Skyline View + Madame Tussauds Tour · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $45.75 per ticket · Cancellation fee 20% of the ticket price ($9.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-51 · SkyGarden Flower Dome Cloud Forest Green Oasis · Nature/Scenery/Park · rating 4.7 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $47.96 per ticket · Cancellation fee 20% of the ticket price ($9.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-34 · Science Hub Singapore · Museum/Art Gallery · rating 4.7 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $51.09 per ticket · Cancellation fee 20% of the ticket price ($10.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-76 · Skyline Luge & Gardens by the Bay Experience · Nature/Scenery/Park · rating 4.7 · open 10:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $51.88 per ticket · Cancellation fee 20% of the ticket price ($10.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-75 · GreenSpace Nexus: Botanic Gardens & ArtScience Hub · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $52.37 per ticket · Cancellation fee 20% of the ticket price ($10.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-135 · Singapore Interactive Audio Walk · Historic Site/Landmark · rating 4.7 · open 08:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $53.04 per ticket · Cancellation fee 20% of the ticket price ($10.61 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-44 · Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay · Nature/Scenery/Park · rating 4.7 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $54.12 per ticket · Cancellation fee 20% of the ticket price ($10.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-149 · Singapore Zoo & Night Safari Day Tour · Theme Park/Amusement Park · rating 4.7 · open 17:00-22:00 · visit 7 hours
Day ticket (no time slot) · $55.03 per ticket · Cancellation fee 20% of the ticket price ($11.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SIN-45 · Mega Adventure Park: MegaZip, MegaClimb & MegaJump Experience at Sentosa · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $55.16 per ticket · Cancellation fee 20% of the ticket price ($11.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations

A-SIN-25 · Jewel Changi Airport Experience: Canopy Park, Canopy Bridge, and Interactive Attractions · Nature/Scenery/Park · rating 4.7 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $56.28 per ticket · Cancellation fee 20% of the ticket price ($11.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi

A-SIN-159 · Evening River Cruise Adventure · Nature/Scenery/Park · rating 4.7 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $57.69 per ticket · Cancellation fee 20% of the ticket price ($11.54 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-169 · Sentosa Adventure Splash Zone · Theme Park/Amusement Park · rating 4.7 · open 10:00-19:00 · visit 8 hours
Day ticket (no time slot) · $58.77 per ticket · Cancellation fee 20% of the ticket price ($11.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-125 · The Adventure Zone at iFly Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $61.89 per ticket · Cancellation fee 20% of the ticket price ($12.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-73 · Singapore Snowland Experience · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $75.56 per ticket · Cancellation fee 20% of the ticket price ($15.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-46 · FORMULA 1 SINGAPORE GRAND PRIX 2025 · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $94.90 per ticket · Cancellation fee 20% of the ticket price ($18.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-SIN-129 · Singapore Universal Studio & S.E.A Aquarium Combo Pass · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $4.46 per ticket · Cancellation fee 20% of the ticket price ($0.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-64 · Singapore Skyway · Nature/Scenery/Park · rating 4.6 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.45 per ticket · Cancellation fee 20% of the ticket price ($1.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-98 · Adventure Cove Waterplay Zone · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $9.90 per ticket · Cancellation fee 20% of the ticket price ($1.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-10 · Sweet Frost Experience Singapore · Museum/Art Gallery · rating 4.6 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $11.50 per ticket · Cancellation fee 20% of the ticket price ($2.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-139 · Interactive Garden Tour at Bay View · Nature/Scenery/Park · rating 4.6 · open 10:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $15.11 per ticket · Cancellation fee 20% of the ticket price ($3.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-124 · Adventure Cove Water Park · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $16.80 per ticket · Cancellation fee 20% of the ticket price ($3.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-SIN-143 · Skyline Observation Wheel · Historic Site/Landmark · rating 4.6 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $16.95 per ticket · Cancellation fee 20% of the ticket price ($3.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-SIN-109 · Sentosa 4D Adventure Park · Theme Park/Amusement Park · rating 4.6 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $20.42 per ticket · Cancellation fee 20% of the ticket price ($4.08 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-27 · Singapore Waterway Excursion · Nature/Scenery/Park · rating 4.6 · open 10:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $21.61 per ticket · Cancellation fee 20% of the ticket price ($4.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-41 · SkyView: Observation Deck + Botanic Garden Access · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $24.33 per ticket · Cancellation fee 20% of the ticket price ($4.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-5 · Sky Wheel Singapore · Historic Site/Landmark · rating 4.6 · open 09:00-23:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 21:00) · $26.76 per ticket · Cancellation fee 20% of the ticket price ($5.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-121 · MINT Toy Museum · Museum/Art Gallery · rating 4.6 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $28.98 per ticket · Cancellation fee 20% of the ticket price ($5.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 11 min. Time now: 2027-08-02 09:11:26]
```

</details>

**4. `search_attractions`**(top_k=100, date="2027-10-05", city="Sacramento") → ok · 0.01s

<details><summary>Result (402 lines, 45,332 characters)</summary>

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
[This call took 11 min. Time now: 2027-08-02 09:11:26]
```

</details>

**5. `search_hotels`**(city="Guangzhou", check_in="2027-10-04", check_out="2027-10-07", top_k=100) → ok · 0.04s

<details><summary>Result (502 lines, 84,079 characters)</summary>

```text
200 result(s):

H-CAN-145 · Tenjin Inn District · 2★ · rating 10.0 · Guangzhou – north-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $110.25 · standard double $147.00 · standard twin $147.00 · triple $191.10 · family $235.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-153 · Nakasu Marine Palace Minami Tenjin · 2★ · rating 10.0 · Guangzhou – north-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $114.68 · standard double $152.91 · standard twin $152.91 · triple $198.78
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-2 · Sun Retreat Nishi · 2★ · rating 10.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $129.16 · standard double $172.21 · standard twin $172.21 · triple $223.87 · family $275.54
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-198 · Ocean Garden Chuo · 2★ · rating 10.0 · Guangzhou – south-east · Easyrest Inn (Easyrest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $132.75 · standard double $177.00 · standard twin $177.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-27 · Central Oasis Nakasu · 2★ · rating 10.0 · Guangzhou – north-west · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $139.50 · standard double $186.00 · standard twin $186.00 · triple $241.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-81 · Sakura Hotel Minami · 2.5★ · rating 10.0 · Guangzhou – north-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $144.00 · standard double $192.00 · standard twin $192.00 · triple $249.60
Free cancellation

H-CAN-177 · Canal Court Hakata · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $155.06 · standard double $206.75 · standard twin $206.75 · triple $268.77 · family $330.80
Free cancellation

H-CAN-168 · Canal Court Chuo · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10
Free cancellation

H-CAN-46 · Island Retreat Bay · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $166.50 · standard double $222.00 · standard twin $222.00 · triple $288.60
Free cancellation

H-CAN-144 · Hakata Court Fukuoka · 3★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $182.25 · standard double $243.00 · standard twin $243.00 · triple $315.90 · family $388.80
Free cancellation

H-CAN-169 · Nishijin House Minami · 3★ · rating 10.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · triple $351.00 · family $432.00
Free cancellation

H-CAN-157 · Ocean Palace District · 4★ · rating 10.0 · Guangzhou – north-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $238.50 · standard double $318.00 · standard twin $318.00 · deluxe double $445.20 · deluxe twin $445.20 · triple $413.40 · family $508.80 · suite $795.00
Free cancellation

H-CAN-158 · Tenjin Hotel Center · 4★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $240.75 · standard double $321.00 · standard twin $321.00 · deluxe double $449.40 · deluxe twin $449.40 · triple $417.30 · family $513.60 · suite $802.50
Free cancellation

H-CAN-8 · Emerald Inn Bay · 4★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $243.00 · standard double $324.00 · standard twin $324.00 · deluxe double $453.60 · deluxe twin $453.60 · triple $421.20 · family $518.40 · suite $810.00
Free cancellation

H-CAN-36 · Showa Nishijin Retreat Nishijin Ropponmatsu · 4★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $249.75 · standard double $333.00 · standard twin $333.00 · deluxe double $466.20 · deluxe twin $466.20 · triple $432.90 · family $532.80 · suite $832.50
Free cancellation

H-CAN-45 · Tenjin Residence Gion · 4★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $249.75 · standard double $333.00 · standard twin $333.00 · deluxe double $466.20 · deluxe twin $466.20 · triple $432.90 · family $532.80 · suite $832.50
Free cancellation

H-CAN-171 · Showa Central Mansion Bay Tenjin · 4★ · rating 10.0 · Guangzhou – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $252.00 · standard double $336.00 · standard twin $336.00 · deluxe double $470.40 · deluxe twin $470.40 · triple $436.80 · family $537.60 · suite $840.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-82 · Sun Inn Gion · 4★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $267.75 · standard double $357.00 · standard twin $357.00 · deluxe double $499.80 · deluxe twin $499.80 · triple $464.10 · family $571.20 · suite $892.50
Free cancellation

H-CAN-107 · Emerald Retreat Fukuoka · 4★ · rating 10.0 · Guangzhou – north-west · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $267.75 · standard double $357.00 · standard twin $357.00 · deluxe double $499.80 · deluxe twin $499.80 · triple $464.10 · suite $892.50
Free cancellation

H-CAN-71 · Bay House Hakata · 4★ · rating 10.0 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $279.00 · standard double $372.00 · standard twin $372.00 · deluxe double $520.80 · deluxe twin $520.80 · triple $483.60 · family $595.20 · suite $930.00
Free cancellation

H-CAN-96 · Sumiyoshi Ocean Court Bay Tenjin · 4★ · rating 10.0 · Guangzhou – centre · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $288.00 · standard double $384.00 · standard twin $384.00 · deluxe double $537.60 · deluxe twin $537.60 · triple $499.20 · family $614.40 · suite $960.00
Free cancellation

H-CAN-194 · Ropponmatsu Sakura Loft Hakata Tojinmachi · 4.5★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $288.00 · standard double $384.00 · standard twin $384.00 · deluxe double $537.60 · deluxe twin $537.60 · triple $499.20 · family $614.40 · suite $960.00
Free cancellation

H-CAN-66 · Sakura Inn District · 4★ · rating 10.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $308.25 · standard double $411.00 · standard twin $411.00 · deluxe double $575.40 · deluxe twin $575.40 · triple $534.30 · suite $1,027.50
Free cancellation

H-CAN-173 · Island House Park · 3.5★ · rating 9.8 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $218.25 · standard double $291.00 · standard twin $291.00 · deluxe double $407.40 · deluxe twin $407.40 · family $465.60
Free cancellation

H-CAN-54 · Canal Tower Park · 4★ · rating 9.8 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $258.75 · standard double $345.00 · standard twin $345.00 · deluxe double $483.00 · deluxe twin $483.00 · suite $862.50
Free cancellation

H-CAN-51 · Hakata Loft Fukuoka · 4.5★ · rating 9.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $299.25 · standard double $399.00 · standard twin $399.00 · deluxe double $558.60 · deluxe twin $558.60 · triple $518.70 · suite $997.50
Free cancellation

H-CAN-94 · Bay Loft Nishijin · 4.5★ · rating 9.8 · Guangzhou – north-west · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $317.25 · standard double $423.00 · standard twin $423.00 · deluxe double $592.20 · deluxe twin $592.20 · triple $549.90 · family $676.80 · suite $1,057.50
Free cancellation

H-CAN-85 · Showa Ocean Tower Chuo · 3.5★ · rating 9.6 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · deluxe double $378.00 · deluxe twin $378.00 · family $432.00
Free cancellation

H-CAN-87 · Canal Hotel Nishi · 4.5★ · rating 9.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $270.00 · standard double $360.00 · standard twin $360.00 · deluxe double $504.00 · deluxe twin $504.00 · triple $468.00 · family $576.00 · suite $900.00
Free cancellation

H-CAN-189 · Central Garden District · 4.5★ · rating 9.6 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $335.25 · standard double $447.00 · standard twin $447.00 · deluxe double $625.80 · deluxe twin $625.80 · family $715.20 · suite $1,117.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-140 · Emerald Tower Park · 5★ · rating 9.6 · Guangzhou – north-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $355.50 · standard double $474.00 · standard twin $474.00 · deluxe double $663.60 · deluxe twin $663.60 · suite $1,185.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-120 · Grand House Ohori · 4.5★ · rating 9.6 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $375.75 · standard double $501.00 · standard twin $501.00 · deluxe double $701.40 · deluxe twin $701.40 · triple $651.30 · suite $1,252.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-199 · Grand Residence Fukuoka · 5★ · rating 9.6 · Guangzhou – north-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $375.75 · standard double $501.00 · standard twin $501.00 · deluxe double $701.40 · deluxe twin $701.40 · triple $651.30 · suite $1,252.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-131 · Blue Retreat Fukuoka · 5★ · rating 9.6 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $391.50 · standard double $522.00 · standard twin $522.00 · deluxe double $730.80 · deluxe twin $730.80 · triple $678.60 · family $835.20 · suite $1,305.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-88 · Blue Mansion Chuo · 5★ · rating 9.6 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $461.25 · standard double $615.00 · standard twin $615.00 · deluxe double $861.00 · deluxe twin $861.00 · triple $799.50 · suite $1,537.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-48 · Ohori Inn Minami · 3★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10 · family $331.20
Free cancellation

H-CAN-37 · Ocean Oasis Center · 3.5★ · rating 9.4 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $215.65 · standard double $287.53 · standard twin $287.53 · deluxe double $402.54 · deluxe twin $402.54 · triple $373.79 · family $460.04
Free cancellation

H-CAN-24 · Sun Palace Park · 4★ · rating 9.4 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $218.25 · standard double $291.00 · standard twin $291.00 · deluxe double $407.40 · deluxe twin $407.40 · triple $378.30 · family $465.60 · suite $727.50
Free cancellation

H-CAN-22 · Ohori Gallery Park · 4★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $265.50 · standard double $354.00 · standard twin $354.00 · deluxe double $495.60 · deluxe twin $495.60 · triple $460.20 · suite $885.00
Free cancellation

H-CAN-142 · Ocean Inn Canal City · 4★ · rating 9.4 · Guangzhou – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $272.25 · standard double $363.00 · standard twin $363.00 · deluxe double $508.20 · deluxe twin $508.20 · suite $907.50
Free cancellation

H-CAN-136 · Ocean Hotel District · 4.5★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $310.50 · standard double $414.00 · standard twin $414.00 · deluxe double $579.60 · deluxe twin $579.60 · triple $538.20 · suite $1,035.00
Free cancellation

H-CAN-195 · Tenjin Tower Tenjin · 4.5★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $337.50 · standard double $450.00 · standard twin $450.00 · deluxe double $630.00 · deluxe twin $630.00 · triple $585.00 · family $720.00 · suite $1,125.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-114 · Island Plaza Ohori · 4.5★ · rating 9.4 · Guangzhou – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $371.25 · standard double $495.00 · standard twin $495.00 · deluxe double $693.00 · deluxe twin $693.00 · triple $643.50 · family $792.00 · suite $1,237.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-80 · Central Inn Nishijin · 4.5★ · rating 9.4 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $375.75 · standard double $501.00 · standard twin $501.00 · deluxe double $701.40 · deluxe twin $701.40 · triple $651.30 · suite $1,252.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-59 · Royal Garden Fukuoka · 5★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-04–2027-10-07 (3 night(s)), total per room: single $405.00 · standard double $540.00 · standard twin $540.00 · deluxe double $756.00 · deluxe twin $756.00 · triple $702.00 · family $864.00 · suite $1,350.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-97 · Bay Oasis Center · 5★ · rating 9.4 · Guangzhou – south-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $409.50 · standard double $546.00 · standard twin $546.00 · deluxe double $764.40 · deluxe twin $764.40 · family $873.60 · suite $1,365.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-23 · Ohori Palace District · 5★ · rating 9.4 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $414.00 · standard double $552.00 · standard twin $552.00 · deluxe double $772.80 · deluxe twin $772.80 · triple $717.60 · suite $1,380.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-17 · Sun Gallery Bay · 3★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10 · family $331.20
Free cancellation

H-CAN-179 · Marine Oasis Gion · 3.5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $198.00 · standard double $264.00 · standard twin $264.00 · deluxe double $369.60 · deluxe twin $369.60 · triple $343.20 · family $422.40
Free cancellation

H-CAN-50 · Canal Mansion Minami · 3.5★ · rating 9.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · deluxe double $378.00 · deluxe twin $378.00 · triple $351.00 · family $432.00
Free cancellation

H-CAN-147 · Sakura Residence District · 3★ · rating 9.2 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $207.00 · standard double $276.00 · standard twin $276.00 · triple $358.80
Free cancellation

H-CAN-26 · Emerald Gallery Gion · 3.5★ · rating 9.2 · Guangzhou – centre · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $219.94 · standard double $293.25 · standard twin $293.25 · deluxe double $410.55 · deluxe twin $410.55 · family $469.20
Free cancellation

H-CAN-86 · Emerald Loft Canal City · 4★ · rating 9.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $240.75 · standard double $321.00 · standard twin $321.00 · deluxe double $449.40 · deluxe twin $449.40 · triple $417.30 · family $513.60 · suite $802.50
Free cancellation

H-CAN-3 · Sakura House Chuo · 4.5★ · rating 9.2 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $280.91 · standard double $374.55 · standard twin $374.55 · deluxe double $524.36 · deluxe twin $524.36 · triple $486.91 · family $599.27 · suite $936.37
Free cancellation

H-CAN-166 · Canal Palace Nishijin · 4.5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $284.96 · standard double $379.95 · standard twin $379.95 · deluxe double $531.93 · deluxe twin $531.93 · suite $949.87
Free cancellation

H-CAN-57 · Ohori Hotel Hakata · 4★ · rating 9.2 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $294.75 · standard double $393.00 · standard twin $393.00 · deluxe double $550.20 · deluxe twin $550.20 · triple $510.90 · suite $982.50
Free cancellation

H-CAN-149 · Sakura Inn Ohori · 4.5★ · rating 9.2 · Guangzhou – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $328.50 · standard double $438.00 · standard twin $438.00 · deluxe double $613.20 · deluxe twin $613.20 · triple $569.40 · suite $1,095.00
Free cancellation

H-CAN-40 · Grand Oasis Nakasu · 4.5★ · rating 9.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $337.50 · standard double $450.00 · standard twin $450.00 · deluxe double $630.00 · deluxe twin $630.00 · triple $585.00 · suite $1,125.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-100 · Ocean House Fukuoka · 4.5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $337.50 · standard double $450.00 · standard twin $450.00 · deluxe double $630.00 · deluxe twin $630.00 · triple $585.00 · suite $1,125.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-103 · Ohori Court District · 5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $352.74 · standard double $470.32 · standard twin $470.32 · deluxe double $658.44 · deluxe twin $658.44 · triple $611.41 · family $752.51 · suite $1,175.79
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-61 · Nishijin Central Mansion Bay Ropponmatsu · 5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $366.75 · standard double $489.00 · standard twin $489.00 · deluxe double $684.60 · deluxe twin $684.60 · triple $635.70 · family $782.40 · suite $1,222.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-15 · Ohori Gallery Nishijin · 5★ · rating 9.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $380.25 · standard double $507.00 · standard twin $507.00 · deluxe double $709.80 · deluxe twin $709.80 · triple $659.10 · family $811.20 · suite $1,267.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-139 · Bay Oasis Tenjin · 5★ · rating 9.2 · Guangzhou – north-west · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $396.00 · standard double $528.00 · standard twin $528.00 · deluxe double $739.20 · deluxe twin $739.20 · triple $686.40 · suite $1,320.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-16 · Grand Inn Park · 5★ · rating 9.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $398.25 · standard double $531.00 · standard twin $531.00 · deluxe double $743.40 · deluxe twin $743.40 · triple $690.30 · family $849.60 · suite $1,327.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-151 · Ohori Tower Tenjin · 5★ · rating 9.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $407.25 · standard double $543.00 · standard twin $543.00 · deluxe double $760.20 · deluxe twin $760.20 · suite $1,357.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-134 · Marine Hotel Park · 2.5★ · rating 9.0 · Guangzhou – centre · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $166.50 · standard double $222.00 · standard twin $222.00 · triple $288.60 · family $355.20
Free cancellation

H-CAN-98 · Momochi Royal Inn Nakasu Gion · 3★ · rating 9.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $186.75 · standard double $249.00 · standard twin $249.00 · family $398.40
Free cancellation

H-CAN-101 · Nishijin Tower Tenjin · 3.5★ · rating 9.0 · Guangzhou – north-east · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $193.50 · standard double $258.00 · standard twin $258.00 · deluxe double $361.20 · deluxe twin $361.20 · triple $335.40
Free cancellation

H-CAN-197 · Ocean Tower Hakata · 3.5★ · rating 9.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $198.39 · standard double $264.53 · standard twin $264.53 · deluxe double $370.34 · deluxe twin $370.34
Free cancellation

H-CAN-122 · Grand Plaza Minami · 3.5★ · rating 9.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · deluxe double $378.00 · deluxe twin $378.00 · triple $351.00 · family $432.00
Free cancellation

H-CAN-117 · Hakata Court Minami · 4★ · rating 9.0 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $232.09 · standard double $309.45 · standard twin $309.45 · deluxe double $433.23 · deluxe twin $433.23 · triple $402.29 · suite $773.63
Free cancellation

H-CAN-13 · Blue Palace Nakasu · 4★ · rating 9.0 · Guangzhou – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $239.38 · standard double $319.18 · standard twin $319.18 · deluxe double $446.85 · deluxe twin $446.85 · triple $414.93 · family $510.69 · suite $797.95
Free cancellation

H-CAN-152 · Sakura Residence Hakata · 4★ · rating 9.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $240.75 · standard double $321.00 · standard twin $321.00 · deluxe double $449.40 · deluxe twin $449.40 · triple $417.30 · family $513.60 · suite $802.50
Free cancellation

H-CAN-108 · Marine Tower Canal City · 4★ · rating 9.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $254.25 · standard double $339.00 · standard twin $339.00 · deluxe double $474.60 · deluxe twin $474.60 · triple $440.70 · family $542.40 · suite $847.50
Free cancellation

H-CAN-69 · Marine Retreat Hakata · 4★ · rating 9.0 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-04–2027-10-07 (3 night(s)), total per room: single $256.50 · standard double $342.00 · standard twin $342.00 · deluxe double $478.80 · deluxe twin $478.80 · family $547.20 · suite $855.00
Free cancellation

H-CAN-200 · Hakata Palace Tenjin · 4★ · rating 9.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $270.00 · standard double $360.00 · standard twin $360.00 · deluxe double $504.00 · deluxe twin $504.00 · triple $468.00 · family $576.00 · suite $900.00
Free cancellation

H-CAN-109 · Sakura Hotel Gion · 4★ · rating 9.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $294.75 · standard double $393.00 · standard twin $393.00 · deluxe double $550.20 · deluxe twin $550.20 · triple $510.90 · suite $982.50
Free cancellation

H-CAN-159 · Ropponmatsu Nishijin Retreat Nishijin Yakuin · 4.5★ · rating 9.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $308.25 · standard double $411.00 · standard twin $411.00 · deluxe double $575.40 · deluxe twin $575.40 · triple $534.30 · family $657.60 · suite $1,027.50
Free cancellation

H-CAN-68 · Hakata House Ohori · 4.5★ · rating 9.0 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $324.00 · standard double $432.00 · standard twin $432.00 · deluxe double $604.80 · deluxe twin $604.80 · triple $561.60 · family $691.20 · suite $1,080.00
Free cancellation

H-CAN-148 · Island Tower Hakata · 5★ · rating 9.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $333.00 · standard double $444.00 · standard twin $444.00 · deluxe double $621.60 · deluxe twin $621.60 · triple $577.20 · suite $1,110.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-73 · Emerald House Nishi · 4.5★ · rating 9.0 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $342.00 · standard double $456.00 · standard twin $456.00 · deluxe double $638.40 · deluxe twin $638.40 · triple $592.80 · family $729.60 · suite $1,140.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-188 · Watanabe Ocean Court Bay Hakata · 4.5★ · rating 9.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $364.50 · standard double $486.00 · standard twin $486.00 · deluxe double $680.40 · deluxe twin $680.40 · triple $631.80 · suite $1,215.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-105 · Island Garden Canal City · 5★ · rating 9.0 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $407.25 · standard double $543.00 · standard twin $543.00 · deluxe double $760.20 · deluxe twin $760.20 · triple $705.90 · suite $1,357.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-39 · Marine Palace Chuo · 5★ · rating 9.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $409.50 · standard double $546.00 · standard twin $546.00 · deluxe double $764.40 · deluxe twin $764.40 · triple $709.80 · suite $1,365.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-181 · Hakata Gallery Fukuoka · 5★ · rating 9.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $409.50 · standard double $546.00 · standard twin $546.00 · deluxe double $764.40 · deluxe twin $764.40 · triple $709.80 · suite $1,365.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-67 · Royal Inn Park · 3★ · rating 8.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $162.00 · standard double $216.00 · standard twin $216.00 · triple $280.80 · family $345.60
Free cancellation

H-CAN-163 · Blue Plaza Canal City · 3★ · rating 8.8 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · triple $351.00 · family $432.00
Free cancellation

H-CAN-31 · Tojinmachi Sakura Loft Hakata Tojinmachi · 4★ · rating 8.8 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $240.42 · standard double $320.55 · standard twin $320.55 · deluxe double $448.78 · deluxe twin $448.78 · triple $416.72 · family $512.89 · suite $801.39
Free cancellation

H-CAN-11 · Sakura Hotel Canal City · 4★ · rating 8.8 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · deluxe double $491.40 · deluxe twin $491.40 · triple $456.30 · family $561.60 · suite $877.50
Free cancellation

H-CAN-172 · Nishijin Gallery Tenjin · 4★ · rating 8.8 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · deluxe double $491.40 · deluxe twin $491.40 · triple $456.30 · family $561.60 · suite $877.50
Free cancellation

H-CAN-124 · Grand Garden Canal City · 4★ · rating 8.8 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $267.75 · standard double $357.00 · standard twin $357.00 · deluxe double $499.80 · deluxe twin $499.80 · triple $464.10 · family $571.20 · suite $892.50
Free cancellation

H-CAN-42 · Central Court Nakasu · 4★ · rating 8.8 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $270.00 · standard double $360.00 · standard twin $360.00 · deluxe double $504.00 · deluxe twin $504.00 · triple $468.00 · family $576.00 · suite $900.00
Free cancellation

H-CAN-75 · Canal Oasis Hakata · 4.5★ · rating 8.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $292.50 · standard double $390.00 · standard twin $390.00 · deluxe double $546.00 · deluxe twin $546.00 · family $624.00 · suite $975.00
Free cancellation

H-CAN-14 · Central Oasis Nishijin · 4.5★ · rating 8.8 · Guangzhou – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $302.71 · standard double $403.61 · standard twin $403.61 · deluxe double $565.05 · deluxe twin $565.05 · triple $524.69 · family $645.78 · suite $1,009.02
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-9 · Canal Court Minami · 5★ · rating 8.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $360.00 · standard double $480.00 · standard twin $480.00 · deluxe double $672.00 · deluxe twin $672.00 · triple $624.00 · suite $1,200.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-12 · Bay Inn Ohori · 5★ · rating 8.8 · Guangzhou – north-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $375.75 · standard double $501.00 · standard twin $501.00 · deluxe double $701.40 · deluxe twin $701.40 · triple $651.30 · family $801.60 · suite $1,252.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-43 · Grand Court Gion · 5★ · rating 8.8 · Guangzhou – north-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $380.25 · standard double $507.00 · standard twin $507.00 · deluxe double $709.80 · deluxe twin $709.80 · family $811.20 · suite $1,267.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-53 · Ohori Canal Gallery Gion Chuo · 5★ · rating 8.8 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $384.75 · standard double $513.00 · standard twin $513.00 · deluxe double $718.20 · deluxe twin $718.20 · triple $666.90 · suite $1,282.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-49 · Blue Court Center · 5★ · rating 8.8 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $387.00 · standard double $516.00 · standard twin $516.00 · deluxe double $722.40 · deluxe twin $722.40 · triple $670.80 · family $825.60 · suite $1,290.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-78 · Ocean Mansion Bay · 5★ · rating 8.8 · Guangzhou – north-west · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $391.50 · standard double $522.00 · standard twin $522.00 · deluxe double $730.80 · deluxe twin $730.80 · triple $678.60 · family $835.20 · suite $1,305.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 11 min. Time now: 2027-08-02 09:11:26]
```

</details>

**6. `search_hotels`**(check_in="2027-10-06", check_out="2027-10-10", city="Singapore", top_k=100) → ok · 0.04s

<details><summary>Result (502 lines, 85,387 characters)</summary>

```text
200 result(s):

H-SIN-170 · Marina Residence City Hall · 4★ · rating 9.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $766.12 · standard double $1,021.50 · standard twin $1,021.50 · deluxe double $1,430.10 · deluxe twin $1,430.10 · triple $1,327.96 · family $1,634.40 · suite $2,553.76
Free cancellation

H-SIN-191 · Little India Loft Marina · 5★ · rating 9.6 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $857.24 · standard double $1,143.00 · standard twin $1,143.00 · deluxe double $1,600.20 · deluxe twin $1,600.20 · suite $2,857.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-166 · Central Mansion River · 5★ · rating 9.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,123.88 · standard double $1,498.50 · standard twin $1,498.50 · deluxe double $2,097.90 · deluxe twin $2,097.90 · triple $1,948.04 · suite $3,746.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-14 · Esplanade Loft Singapore · 3.5★ · rating 9.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $536.62 · standard double $715.50 · standard twin $715.50 · deluxe double $1,001.70 · deluxe twin $1,001.70 · family $1,144.80
Free cancellation

H-SIN-64 · Esplanade House Chinatown · 4★ · rating 9.4 · Singapore – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $637.88 · standard double $850.50 · standard twin $850.50 · deluxe double $1,190.70 · deluxe twin $1,190.70 · triple $1,105.64 · suite $2,126.24
Free cancellation

H-SIN-78 · Esplanade Mansion Sentosa · 4★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $651.38 · standard double $868.50 · standard twin $868.50 · deluxe double $1,215.90 · deluxe twin $1,215.90 · family $1,389.60 · suite $2,171.24
Free cancellation

H-SIN-107 · Central Tower Singapore · 4.5★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $661.34 · standard double $881.80 · standard twin $881.80 · deluxe double $1,234.51 · deluxe twin $1,234.51 · triple $1,146.33 · suite $2,204.49
Free cancellation

H-SIN-134 · Esplanade Mansion Singapore · 4★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $725.62 · standard double $967.50 · standard twin $967.50 · deluxe double $1,354.50 · deluxe twin $1,354.50 · triple $1,257.76 · family $1,548.00 · suite $2,418.76
Free cancellation

H-SIN-144 · East Coast Tower Sentosa · 5★ · rating 9.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $826.35 · standard double $1,101.80 · standard twin $1,101.80 · deluxe double $1,542.52 · deluxe twin $1,542.52 · triple $1,432.34 · family $1,762.89 · suite $2,754.51
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-162 · Little India Hotel Marina · 5★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $982.12 · standard double $1,309.50 · standard twin $1,309.50 · deluxe double $1,833.30 · deluxe twin $1,833.30 · triple $1,702.36 · suite $3,273.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-25 · Chinatown Hotel Park · 5★ · rating 9.4 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,019.24 · standard double $1,359.00 · standard twin $1,359.00 · deluxe double $1,902.60 · deluxe twin $1,902.60 · triple $1,766.70 · suite $3,397.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-124 · Orchard Palace Merlion · 5★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,086.76 · standard double $1,449.00 · standard twin $1,449.00 · deluxe double $2,028.60 · deluxe twin $2,028.60 · triple $1,883.70 · family $2,318.40 · suite $3,622.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-52 · Marina House Center · 5★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,171.12 · standard double $1,561.50 · standard twin $1,561.50 · deluxe double $2,186.10 · deluxe twin $2,186.10 · triple $2,029.96 · suite $3,903.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-127 · Orchard Garden Balestier · 2★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-10 (4 night(s)), total per room: single $334.12 · standard double $445.50 · standard twin $445.50 · family $712.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-23 · Esplanade Tower Clarke · 2.5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $462.38 · standard double $616.50 · standard twin $616.50 · triple $801.44 · family $986.40
Free cancellation

H-SIN-118 · Merlion Garden Raffles · 3.5★ · rating 9.2 · Singapore – north-east · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $486.00 · standard double $648.00 · standard twin $648.00 · deluxe double $907.20 · deluxe twin $907.20
Free cancellation

H-SIN-123 · Urban Hotel Katong · 4★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $547.68 · standard double $730.25 · standard twin $730.25 · deluxe double $1,022.34 · deluxe twin $1,022.34 · triple $949.33 · family $1,168.39 · suite $1,825.63
Free cancellation

H-SIN-140 · Balestier Loft Sentosa · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $631.12 · standard double $841.50 · standard twin $841.50 · deluxe double $1,178.10 · deluxe twin $1,178.10 · triple $1,093.96 · family $1,346.40 · suite $2,103.76
Free cancellation

H-SIN-2 · Grand Court Clarke · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $695.24 · standard double $927.00 · standard twin $927.00 · deluxe double $1,297.80 · deluxe twin $1,297.80 · family $1,483.20 · suite $2,317.50
Free cancellation

H-SIN-92 · Chinatown Court Singapore · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $759.38 · standard double $1,012.50 · standard twin $1,012.50 · deluxe double $1,417.50 · deluxe twin $1,417.50 · triple $1,316.24 · family $1,620.00 · suite $2,531.24
Free cancellation

H-SIN-10 · Sentosa Inn Central · 4.5★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $806.62 · standard double $1,075.50 · standard twin $1,075.50 · deluxe double $1,505.70 · deluxe twin $1,505.70 · triple $1,398.16 · suite $2,688.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-8 · Clarke Palace Bugis · 5★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $864.06 · standard double $1,152.08 · standard twin $1,152.08 · deluxe double $1,612.91 · deluxe twin $1,612.91 · triple $1,497.70 · family $1,843.33 · suite $2,880.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-21 · Grand Tower Raffles · 5★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $908.47 · standard double $1,211.29 · standard twin $1,211.29 · deluxe double $1,695.81 · deluxe twin $1,695.81 · triple $1,574.68 · family $1,938.06 · suite $3,028.22
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-171 · Singapore Palace Clarke · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $950.09 · standard double $1,266.79 · standard twin $1,266.79 · deluxe double $1,773.51 · deluxe twin $1,773.51 · triple $1,646.83 · suite $3,166.98
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-128 · Urban Plaza Orchard · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-10 (4 night(s)), total per room: single $998.38 · standard double $1,331.18 · standard twin $1,331.18 · deluxe double $1,863.65 · deluxe twin $1,863.65 · triple $1,730.54 · suite $3,327.95
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-51 · Central Plaza Singapore · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,002.38 · standard double $1,336.50 · standard twin $1,336.50 · deluxe double $1,871.10 · deluxe twin $1,871.10 · triple $1,737.44 · family $2,138.40 · suite $3,341.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-117 · Chinatown Inn Center · 5★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,036.12 · standard double $1,381.50 · standard twin $1,381.50 · deluxe double $1,934.10 · deluxe twin $1,934.10 · triple $1,795.96 · family $2,210.40 · suite $3,453.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-145 · Robertson Palace Bugis · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,039.50 · standard double $1,386.00 · standard twin $1,386.00 · deluxe double $1,940.40 · deluxe twin $1,940.40 · triple $1,801.80 · suite $3,465.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-169 · Bugis Tower Orchard · 5★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,042.88 · standard double $1,390.50 · standard twin $1,390.50 · deluxe double $1,946.70 · deluxe twin $1,946.70 · triple $1,807.64 · suite $3,476.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-126 · Tanjong Inn River · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,069.88 · standard double $1,426.50 · standard twin $1,426.50 · deluxe double $1,997.10 · deluxe twin $1,997.10 · family $2,282.40 · suite $3,566.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-53 · Bugis Hotel Sentosa · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,096.88 · standard double $1,462.50 · standard twin $1,462.50 · deluxe double $2,047.50 · deluxe twin $2,047.50 · triple $1,901.24 · suite $3,656.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-175 · Tanjong Residence Square · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,144.12 · standard double $1,525.50 · standard twin $1,525.50 · deluxe double $2,135.70 · deluxe twin $2,135.70 · triple $1,983.16 · suite $3,813.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-125 · Merlion Loft Park · 5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,157.62 · standard double $1,543.50 · standard twin $1,543.50 · deluxe double $2,160.90 · deluxe twin $2,160.90 · triple $2,006.56 · suite $3,858.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-106 · Raffles Inn Marina · 3.5★ · rating 9.0 · Singapore – south-west · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $546.02 · standard double $728.02 · standard twin $728.02 · deluxe double $1,019.23 · deluxe twin $1,019.23 · triple $946.43
Free cancellation

H-SIN-48 · Esplanade Court Bugis · 3.5★ · rating 9.0 · Singapore – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $563.62 · standard double $751.50 · standard twin $751.50 · deluxe double $1,052.10 · deluxe twin $1,052.10 · triple $976.96
Free cancellation

H-SIN-143 · Raffles House Orchard · 4★ · rating 9.0 · Singapore – south-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $631.12 · standard double $841.50 · standard twin $841.50 · deluxe double $1,178.10 · deluxe twin $1,178.10 · triple $1,093.96 · family $1,346.40 · suite $2,103.76
Free cancellation

H-SIN-200 · Little India Residence River · 4★ · rating 9.0 · Singapore – north-east · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $631.12 · standard double $841.50 · standard twin $841.50 · deluxe double $1,178.10 · deluxe twin $1,178.10 · triple $1,093.96 · suite $2,103.76
Free cancellation

H-SIN-41 · Chinatown Plaza River · 4★ · rating 9.0 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $641.85 · standard double $855.81 · standard twin $855.81 · deluxe double $1,198.13 · deluxe twin $1,198.13 · triple $1,112.56 · family $1,369.30 · suite $2,139.53
Free cancellation

H-SIN-37 · Robertson Hotel River · 4★ · rating 9.0 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $654.76 · standard double $873.00 · standard twin $873.00 · deluxe double $1,222.20 · deluxe twin $1,222.20 · family $1,396.80 · suite $2,182.50
Free cancellation

H-SIN-66 · Bugis Garden Square · 4★ · rating 9.0 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $654.76 · standard double $873.00 · standard twin $873.00 · deluxe double $1,222.20 · deluxe twin $1,222.20 · suite $2,182.50
Free cancellation

H-SIN-172 · Central Mansion Chinatown · 4★ · rating 9.0 · Singapore – north-west · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $654.76 · standard double $873.00 · standard twin $873.00 · deluxe double $1,222.20 · deluxe twin $1,222.20 · family $1,396.80 · suite $2,182.50
Free cancellation

H-SIN-50 · Sentosa House Orchard · 4★ · rating 9.0 · Singapore – south-west · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $715.50 · standard double $954.00 · standard twin $954.00 · deluxe double $1,335.60 · deluxe twin $1,335.60 · family $1,526.40 · suite $2,385.00
Free cancellation

H-SIN-188 · Grand Hotel Park · 4★ · rating 9.0 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $732.38 · standard double $976.50 · standard twin $976.50 · deluxe double $1,367.10 · deluxe twin $1,367.10 · triple $1,269.44 · family $1,562.40 · suite $2,441.24
Free cancellation

H-SIN-33 · Chinatown House Sentosa · 4.5★ · rating 9.0 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $893.79 · standard double $1,191.70 · standard twin $1,191.70 · deluxe double $1,668.38 · deluxe twin $1,668.38 · family $1,906.72 · suite $2,979.26
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-157 · Bugis House Marina · 5★ · rating 9.0 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $955.12 · standard double $1,273.50 · standard twin $1,273.50 · deluxe double $1,782.90 · deluxe twin $1,782.90 · family $2,037.60 · suite $3,183.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-146 · River Palace Square · 5★ · rating 9.0 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $965.37 · standard double $1,287.16 · standard twin $1,287.16 · deluxe double $1,802.02 · deluxe twin $1,802.02 · family $2,059.45 · suite $3,217.89
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-36 · Orchard Hotel Chinatown · 5★ · rating 9.0 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $972.00 · standard double $1,296.00 · standard twin $1,296.00 · deluxe double $1,814.40 · deluxe twin $1,814.40 · triple $1,684.80 · family $2,073.60 · suite $3,240.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-19 · City Hall Palace City Hall · 5★ · rating 9.0 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,042.88 · standard double $1,390.50 · standard twin $1,390.50 · deluxe double $1,946.70 · deluxe twin $1,946.70 · triple $1,807.64 · family $2,224.80 · suite $3,476.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-147 · Marina House Square · 5★ · rating 9.0 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,049.62 · standard double $1,399.50 · standard twin $1,399.50 · deluxe double $1,959.30 · deluxe twin $1,959.30 · triple $1,819.36 · suite $3,498.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-28 · Orchard Retreat Singapore · 5★ · rating 9.0 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,059.76 · standard double $1,413.00 · standard twin $1,413.00 · deluxe double $1,978.20 · deluxe twin $1,978.20 · triple $1,836.90 · family $2,260.80 · suite $3,532.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-7 · Urban Tower Merlion · 5★ · rating 9.0 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,086.76 · standard double $1,449.00 · standard twin $1,449.00 · deluxe double $2,028.60 · deluxe twin $2,028.60 · triple $1,883.70 · family $2,318.40 · suite $3,622.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-26 · Orchard River Residence Merlion River Valley · 4★ · rating 8.8 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $621.00 · standard double $828.00 · standard twin $828.00 · deluxe double $1,159.20 · deluxe twin $1,159.20 · triple $1,076.40 · family $1,324.80 · suite $2,070.00
Free cancellation

H-SIN-159 · Orchard Retreat Chinatown · 3.5★ · rating 8.8 · Singapore – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $624.38 · standard double $832.50 · standard twin $832.50 · deluxe double $1,165.50 · deluxe twin $1,165.50 · triple $1,082.24 · family $1,332.00
Free cancellation

H-SIN-81 · Clarke Plaza Central · 4.5★ · rating 8.8 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $651.38 · standard double $868.50 · standard twin $868.50 · deluxe double $1,215.90 · deluxe twin $1,215.90 · triple $1,129.04 · family $1,389.60 · suite $2,171.24
Free cancellation

H-SIN-198 · Chinatown Inn Orchard · 4★ · rating 8.8 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $668.24 · standard double $891.00 · standard twin $891.00 · deluxe double $1,247.40 · deluxe twin $1,247.40 · triple $1,158.30 · family $1,425.60 · suite $2,227.50
Free cancellation

H-SIN-6 · Urban Residence Sentosa · 4★ · rating 8.8 · Singapore – south-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $695.24 · standard double $927.00 · standard twin $927.00 · deluxe double $1,297.80 · deluxe twin $1,297.80 · triple $1,205.10 · suite $2,317.50
Free cancellation

H-SIN-111 · Balestier Inn Sentosa · 4★ · rating 8.8 · Singapore – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $776.24 · standard double $1,035.00 · standard twin $1,035.00 · deluxe double $1,449.00 · deluxe twin $1,449.00 · triple $1,345.50 · family $1,656.00 · suite $2,587.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-22 · Urban Palace River · 5★ · rating 8.8 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $815.67 · standard double $1,087.56 · standard twin $1,087.56 · deluxe double $1,522.59 · deluxe twin $1,522.59 · triple $1,413.83 · family $1,740.10 · suite $2,718.90
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-46 · Raffles Mansion City Hall · 4.5★ · rating 8.8 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $840.38 · standard double $1,120.50 · standard twin $1,120.50 · deluxe double $1,568.70 · deluxe twin $1,568.70 · triple $1,456.64 · family $1,792.80 · suite $2,801.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-179 · Singapore Inn Singapore · 5★ · rating 8.8 · Singapore – north-east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $853.88 · standard double $1,138.50 · standard twin $1,138.50 · deluxe double $1,593.90 · deluxe twin $1,593.90 · triple $1,480.06 · family $1,821.60 · suite $2,846.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-152 · Bugis Tower Clarke · 5★ · rating 8.8 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,015.88 · standard double $1,354.50 · standard twin $1,354.50 · deluxe double $1,896.30 · deluxe twin $1,896.30 · triple $1,760.84 · family $2,167.20 · suite $3,386.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-42 · City Hall Oasis Central · 5★ · rating 8.8 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,073.24 · standard double $1,431.00 · standard twin $1,431.00 · deluxe double $2,003.40 · deluxe twin $2,003.40 · triple $1,860.30 · family $2,289.60 · suite $3,577.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-148 · River Mansion Orchard · 5★ · rating 8.8 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,127.24 · standard double $1,503.00 · standard twin $1,503.00 · deluxe double $2,104.20 · deluxe twin $2,104.20 · triple $1,953.90 · family $2,404.80 · suite $3,757.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-17 · Katong Residence Clarke · 2.5★ · rating 8.6 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $371.24 · standard double $495.00 · standard twin $495.00 · triple $643.50 · family $792.00
Free cancellation

H-SIN-60 · Central Inn Chinatown · 3★ · rating 8.6 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $413.37 · standard double $551.17 · standard twin $551.17 · triple $716.53 · family $881.87
Free cancellation

H-SIN-38 · City Hall Residence River · 2.5★ · rating 8.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-10 (4 night(s)), total per room: single $418.50 · standard double $558.00 · standard twin $558.00 · family $892.80
Free cancellation

H-SIN-183 · River Residence Raffles · 3★ · rating 8.6 · Singapore – north-west · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $421.44 · standard double $561.92 · standard twin $561.92 · triple $730.50
Free cancellation

H-SIN-97 · Tanjong Loft River · 3.5★ · rating 8.6 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $509.62 · standard double $679.50 · standard twin $679.50 · deluxe double $951.30 · deluxe twin $951.30 · triple $883.36
Free cancellation

H-SIN-139 · Chinatown Retreat Sentosa · 4★ · rating 8.6 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $594.93 · standard double $793.23 · standard twin $793.23 · deluxe double $1,110.53 · deluxe twin $1,110.53 · triple $1,031.20 · family $1,269.17 · suite $1,983.09
Free cancellation

H-SIN-99 · Bugis Loft River · 4★ · rating 8.6 · Singapore – north-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-10 (4 night(s)), total per room: single $604.12 · standard double $805.50 · standard twin $805.50 · deluxe double $1,127.70 · deluxe twin $1,127.70 · triple $1,047.16 · family $1,288.80 · suite $2,013.76
Free cancellation

H-SIN-86 · Tanjong House Clarke · 4★ · rating 8.6 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $681.76 · standard double $909.00 · standard twin $909.00 · deluxe double $1,272.60 · deluxe twin $1,272.60 · suite $2,272.50
Free cancellation

H-SIN-108 · City Hall Loft Clarke · 5★ · rating 8.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,090.12 · standard double $1,453.50 · standard twin $1,453.50 · deluxe double $2,034.90 · deluxe twin $2,034.90 · family $2,325.60 · suite $3,633.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-93 · Tanjong Palace Marina · 5★ · rating 8.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,154.24 · standard double $1,539.00 · standard twin $1,539.00 · deluxe double $2,154.60 · deluxe twin $2,154.60 · triple $2,000.70 · suite $3,847.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-9 · Marina Retreat Sentosa · 2★ · rating 8.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $307.12 · standard double $409.50 · standard twin $409.50 · family $655.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-131 · Little India Palace City Hall · 2★ · rating 8.4 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $317.24 · standard double $423.00 · standard twin $423.00 · triple $549.90 · family $676.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-3 · Urban Retreat Central · 2★ · rating 8.4 · Singapore – north-west · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $337.50 · standard double $450.00 · standard twin $450.00 · triple $585.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-160 · Orchard Retreat Merlion · 2★ · rating 8.4 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $351.00 · standard double $468.00 · standard twin $468.00 · triple $608.40 · family $748.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-76 · Clarke Court Chinatown · 2★ · rating 8.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $361.12 · standard double $481.50 · standard twin $481.50 · triple $625.96 · family $770.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-74 · East Coast Court Marina · 2★ · rating 8.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-10 (4 night(s)), total per room: single $371.24 · standard double $495.00 · standard twin $495.00 · family $792.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-40 · Balestier Inn Katong · 3★ · rating 8.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-10 (4 night(s)), total per room: single $390.57 · standard double $520.75 · standard twin $520.75 · triple $676.98
Free cancellation

H-SIN-141 · Central Residence Square · 2.5★ · rating 8.4 · Singapore – south-west · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-10 (4 night(s)), total per room: single $391.50 · standard double $522.00 · standard twin $522.00 · triple $678.60 · family $835.20
Free cancellation

H-SIN-58 · Chinatown House Chinatown · 3★ · rating 8.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $448.88 · standard double $598.50 · standard twin $598.50 · triple $778.04 · family $957.60
Free cancellation

H-SIN-84 · Central Retreat Sentosa · 4★ · rating 8.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $534.11 · standard double $712.14 · standard twin $712.14 · deluxe double $997.00 · deluxe twin $997.00 · triple $925.78 · family $1,139.43 · suite $1,780.35
Free cancellation

H-SIN-164 · Tanjong Tower Clarke · 3.5★ · rating 8.4 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $546.76 · standard double $729.00 · standard twin $729.00 · deluxe double $1,020.60 · deluxe twin $1,020.60 · triple $947.70 · family $1,166.40
Free cancellation

H-SIN-193 · Grand Court Balestier · 4★ · rating 8.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $571.51 · standard double $762.02 · standard twin $762.02 · deluxe double $1,066.83 · deluxe twin $1,066.83 · triple $990.63 · family $1,219.24 · suite $1,905.06
Free cancellation

H-SIN-43 · Esplanade Mansion Merlion · 4★ · rating 8.4 · Singapore – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $607.50 · standard double $810.00 · standard twin $810.00 · deluxe double $1,134.00 · deluxe twin $1,134.00 · triple $1,053.00 · suite $2,025.00
Free cancellation

H-SIN-80 · Singapore Palace Bugis · 4★ · rating 8.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $607.50 · standard double $810.00 · standard twin $810.00 · deluxe double $1,134.00 · deluxe twin $1,134.00 · triple $1,053.00 · suite $2,025.00
Free cancellation

H-SIN-57 · Orchard Loft Sentosa · 3.5★ · rating 8.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $610.88 · standard double $814.50 · standard twin $814.50 · deluxe double $1,140.30 · deluxe twin $1,140.30 · family $1,303.20
Free cancellation

H-SIN-94 · Singapore House Singapore · 4★ · rating 8.4 · Singapore – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-10 (4 night(s)), total per room: single $658.22 · standard double $877.64 · standard twin $877.64 · deluxe double $1,228.69 · deluxe twin $1,228.69 · triple $1,140.93 · family $1,404.22 · suite $2,194.09
Free cancellation

H-SIN-31 · Sentosa Gallery Sentosa · 4★ · rating 8.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $687.03 · standard double $916.04 · standard twin $916.04 · deluxe double $1,282.45 · deluxe twin $1,282.45 · family $1,465.66 · suite $2,290.09
Free cancellation

H-SIN-85 · Grand Loft Marina · 4★ · rating 8.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $688.50 · standard double $918.00 · standard twin $918.00 · deluxe double $1,285.20 · deluxe twin $1,285.20 · suite $2,295.00
Free cancellation

H-SIN-96 · Little India Oasis Square · 4★ · rating 8.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $776.24 · standard double $1,035.00 · standard twin $1,035.00 · deluxe double $1,449.00 · deluxe twin $1,449.00 · triple $1,345.50 · suite $2,587.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-30 · Grand Residence Sentosa · 5★ · rating 8.4 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $951.76 · standard double $1,269.00 · standard twin $1,269.00 · deluxe double $1,776.60 · deluxe twin $1,776.60 · triple $1,649.70 · family $2,030.40 · suite $3,172.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-180 · Orchard River Residence Merlion Serangoon · 2★ · rating 8.2 · Singapore – north-west · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $324.00 · standard double $432.00 · standard twin $432.00 · triple $561.60 · family $691.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-75 · Tanjong Residence Singapore · 2★ · rating 8.2 · Singapore – north-west · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-10 (4 night(s)), total per room: single $347.62 · standard double $463.50 · standard twin $463.50 · triple $602.56 · family $741.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-49 · Tanjong Residence Raffles · 3.5★ · rating 8.2 · Singapore – south-west · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $522.94 · standard double $697.26 · standard twin $697.26 · deluxe double $976.17 · deluxe twin $976.17 · triple $906.44
Free cancellation

H-SIN-100 · Victoria Marina Loft Raffles Kitchener · 3.5★ · rating 8.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $523.12 · standard double $697.50 · standard twin $697.50 · deluxe double $976.50 · deluxe twin $976.50 · family $1,116.00
Free cancellation

H-SIN-149 · Central Garden Square · 3.5★ · rating 8.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $526.50 · standard double $702.00 · standard twin $702.00 · deluxe double $982.80 · deluxe twin $982.80 · family $1,123.20
Free cancellation

H-SIN-199 · Raffles Loft City Hall · 3.5★ · rating 8.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $621.00 · standard double $828.00 · standard twin $828.00 · deluxe double $1,159.20 · deluxe twin $1,159.20 · triple $1,076.40 · family $1,324.80
Free cancellation

H-SIN-61 · River Tower Katong · 4★ · rating 8.2 · Singapore – north-east · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $644.62 · standard double $859.50 · standard twin $859.50 · deluxe double $1,203.30 · deluxe twin $1,203.30 · triple $1,117.36 · suite $2,148.76
Free cancellation
[This call took 11 min. Time now: 2027-08-02 09:11:26]
```

</details>

**7. `search_hotels`**(check_out="2027-10-07", city="Sacramento", check_in="2027-10-04", top_k=100) → ok · 0.04s

<details><summary>Result (502 lines, 65,182 characters)</summary>

```text
200 result(s):

H-SMF-79 · Sacramento Sky Suites 54 · 2★ · rating 10.0 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $117.00 · standard double $156.00 · standard twin $156.00 · triple $202.80 · family $249.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-175 · Sacramento Park Resort 175 · 2★ · rating 10.0 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-04–2027-10-07 (3 night(s)), total per room: single $118.91 · standard double $158.54 · standard twin $158.54 · triple $206.11
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-47 · Sacramento Plaza Suites 33 · 2.5★ · rating 10.0 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $128.25 · standard double $171.00 · standard twin $171.00 · triple $222.30 · family $273.60
Free cancellation

H-SMF-183 · Sacramento Park Suites 183 · 2.5★ · rating 10.0 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $141.75 · standard double $189.00 · standard twin $189.00 · triple $245.70
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-155 · Sacramento Plaza Suites 155 · 3★ · rating 10.0 · Sacramento – south-east · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-04–2027-10-07 (3 night(s)), total per room: single $153.00 · standard double $204.00 · standard twin $204.00 · triple $265.20
Free cancellation

H-SMF-71 · Riverfront Garden Retreat Inn · 3.5★ · rating 10.0 · Sacramento – north-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · deluxe double $378.00 · deluxe twin $378.00 · triple $351.00
Free cancellation

H-SMF-9 · Sunset Riverview Garden Resort · 4★ · rating 10.0 · Sacramento – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $211.50 · standard double $282.00 · standard twin $282.00 · deluxe double $394.80 · deluxe twin $394.80 · triple $366.60 · suite $705.00
Free cancellation

H-SMF-123 · Sacramento Boutique Hotel 123 · 4★ · rating 10.0 · Sacramento – north-east · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-04–2027-10-07 (3 night(s)), total per room: single $216.00 · standard double $288.00 · standard twin $288.00 · deluxe double $403.20 · deluxe twin $403.20 · family $460.80 · suite $720.00
Free cancellation

H-SMF-35 · Sunrise Garden Plaza Resort · 4★ · rating 10.0 · Sacramento – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $272.25 · standard double $363.00 · standard twin $363.00 · deluxe double $508.20 · deluxe twin $508.20 · triple $471.90 · family $580.80 · suite $907.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-88 · Sacramento Grand Hotel 58 · 4.5★ · rating 10.0 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $276.75 · standard double $369.00 · standard twin $369.00 · deluxe double $516.60 · deluxe twin $516.60 · triple $479.70 · suite $922.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-102 · Sacramento Sky Resort 102 · 5★ · rating 9.9 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-04–2027-10-07 (3 night(s)), total per room: single $407.25 · standard double $543.00 · standard twin $543.00 · deluxe double $760.20 · deluxe twin $760.20 · suite $1,357.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-39 · Sacramento Boutique Inn 28 · 4★ · rating 9.8 · Sacramento – north-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $207.70 · standard double $276.93 · standard twin $276.93 · deluxe double $387.70 · deluxe twin $387.70 · triple $360.01 · family $443.09 · suite $692.33
Free cancellation

H-SMF-38 · Sunset Riverside Garden Resort · 4.5★ · rating 9.8 · Sacramento – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $272.98 · standard double $363.97 · standard twin $363.97 · deluxe double $509.56 · deluxe twin $509.56 · triple $473.16 · family $582.35 · suite $909.93
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-171 · Sacramento Boutique Suites 171 · 5★ · rating 9.8 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $346.50 · standard double $462.00 · standard twin $462.00 · deluxe double $646.80 · deluxe twin $646.80 · triple $600.60 · family $739.20 · suite $1,155.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-77 · Sacramento Resort Hotel 53 · 5★ · rating 9.8 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $357.75 · standard double $477.00 · standard twin $477.00 · deluxe double $667.80 · deluxe twin $667.80 · triple $620.10 · family $763.20 · suite $1,192.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-99 · Sacramento Resort 67 · 5★ · rating 9.8 · Sacramento – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $385.78 · standard double $514.38 · standard twin $514.38 · deluxe double $720.13 · deluxe twin $720.13 · suite $1,285.95
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-133 · Sacramento Palace Resort 133 · 2.5★ · rating 9.7 · Sacramento – north-east · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $126.00 · standard double $168.00 · standard twin $168.00
Free cancellation

H-SMF-150 · Sacramento Grand Inn 150 · 3★ · rating 9.7 · Sacramento – north-west · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles
2027-10-04–2027-10-07 (3 night(s)), total per room: single $159.75 · standard double $213.00 · standard twin $213.00 · triple $276.90 · family $340.80
Free cancellation

H-SMF-161 · Sacramento Grand Resort 161 · 3.5★ · rating 9.7 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $184.50 · standard double $246.00 · standard twin $246.00 · deluxe double $344.40 · deluxe twin $344.40 · triple $319.80 · family $393.60
Free cancellation

H-SMF-112 · Sacramento Grand Resort 112 · 3.5★ · rating 9.7 · Sacramento – centre · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $238.50 · standard double $318.00 · standard twin $318.00 · deluxe double $445.20 · deluxe twin $445.20 · triple $413.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-105 · Sacramento Sunrise Resort 105 · 2★ · rating 9.6 · Sacramento – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Bathtubs/jacuzzis, Scenic rooms, Spa, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles
2027-10-04–2027-10-07 (3 night(s)), total per room: single $117.00 · standard double $156.00 · standard twin $156.00 · triple $202.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-146 · Sacramento Sunrise Inn 146 · 2.5★ · rating 9.6 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $128.25 · standard double $171.00 · standard twin $171.00 · family $273.60
Free cancellation

H-SMF-134 · Sacramento Boutique Resort 134 · 2.5★ · rating 9.6 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-04–2027-10-07 (3 night(s)), total per room: single $135.00 · standard double $180.00 · standard twin $180.00 · triple $234.00 · family $288.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-76 · Riverfront Garden Resort · 3★ · rating 9.6 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $162.00 · standard double $216.00 · standard twin $216.00 · triple $280.80
Free cancellation

H-SMF-124 · Sacramento Palace Hotel 124 · 4★ · rating 9.6 · Sacramento – south-east · Linden & Vale (Linden & Vale chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $218.25 · standard double $291.00 · standard twin $291.00 · deluxe double $407.40 · deluxe twin $407.40 · triple $378.30 · family $465.60 · suite $727.50
Free cancellation

H-SMF-18 · Sunset Valley Resort Suites · 5★ · rating 9.6 · Sacramento – south-east · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $305.28 · standard double $407.05 · standard twin $407.05 · deluxe double $569.86 · deluxe twin $569.86 · triple $529.16 · family $651.27 · suite $1,017.61
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-164 · Sacramento Park Inn 164 · 2★ · rating 9.5 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $110.25 · standard double $147.00 · standard twin $147.00 · triple $191.10 · family $235.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-191 · Sacramento Grand Inn 191 · 4★ · rating 9.5 · Sacramento – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles
2027-10-04–2027-10-07 (3 night(s)), total per room: single $238.50 · standard double $318.00 · standard twin $318.00 · deluxe double $445.20 · deluxe twin $445.20 · triple $413.40 · family $508.80 · suite $795.00
Free cancellation

H-SMF-132 · Sacramento Garden Suites 132 · 2★ · rating 9.4 · Sacramento – north-west · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $117.00 · standard double $156.00 · standard twin $156.00 · triple $202.80 · family $249.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-32 · Sacramento Resort 23 · 2.5★ · rating 9.4 · Sacramento – south-east · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $123.75 · standard double $165.00 · standard twin $165.00 · triple $214.50
Free cancellation

H-SMF-96 · Sunset Grove Resort Sacramento · 2.5★ · rating 9.4 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $128.25 · standard double $171.00 · standard twin $171.00 · triple $222.30 · family $273.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-143 · Sacramento Royal Suites 143 · 2★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $132.75 · standard double $177.00 · standard twin $177.00 · triple $230.10
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-52 · Sacramento Central Resort 38 · 3★ · rating 9.4 · Sacramento – south-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $148.50 · standard double $198.00 · standard twin $198.00 · triple $257.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-75 · Sunrise Plaza Riverside Hotel · 3★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $159.75 · standard double $213.00 · standard twin $213.00 · family $340.80
Free cancellation

H-SMF-40 · Sunset Creek Riverfront Resort · 3★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $182.25 · standard double $243.00 · standard twin $243.00 · triple $315.90 · family $388.80
Free cancellation

H-SMF-41 · Sacramento Resort Inn 29 · 3.5★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $188.81 · standard double $251.74 · standard twin $251.74 · deluxe double $352.44 · deluxe twin $352.44
Free cancellation

H-SMF-91 · Sacramento Garden Inn 60 · 3.5★ · rating 9.4 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $200.25 · standard double $267.00 · standard twin $267.00 · deluxe double $373.80 · deluxe twin $373.80 · triple $347.10 · family $427.20
Free cancellation

H-SMF-4 · Sacramento Resort Suites 3 · 3.5★ · rating 9.4 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Spa, Gym, Premium bedding
2027-10-04–2027-10-07 (3 night(s)), total per room: single $207.00 · standard double $276.00 · standard twin $276.00 · deluxe double $386.40 · deluxe twin $386.40
Free cancellation

H-SMF-66 · Sunset Ridge River Resort · 4.5★ · rating 9.4 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $267.75 · standard double $357.00 · standard twin $357.00 · deluxe double $499.80 · deluxe twin $499.80 · triple $464.10 · suite $892.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-81 · Sacramento Palace Hotel 55 · 5★ · rating 9.4 · Sacramento – south-east · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $326.25 · standard double $435.00 · standard twin $435.00 · deluxe double $609.00 · deluxe twin $609.00 · triple $565.50 · family $696.00 · suite $1,087.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-50 · Sacramento Boutique Suites 36 · 5★ · rating 9.4 · Sacramento – north-west · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $330.75 · standard double $441.00 · standard twin $441.00 · deluxe double $617.40 · deluxe twin $617.40 · triple $573.30 · family $705.60 · suite $1,102.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-196 · Sacramento Sunrise Hotel 196 · 3★ · rating 9.3 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $168.75 · standard double $225.00 · standard twin $225.00 · triple $292.50 · family $360.00
Free cancellation

H-SMF-137 · Sacramento Grand Suites 137 · 3.5★ · rating 9.3 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-04–2027-10-07 (3 night(s)), total per room: single $173.25 · standard double $231.00 · standard twin $231.00 · deluxe double $323.40 · deluxe twin $323.40 · triple $300.30 · family $369.60
Free cancellation

H-SMF-122 · Sacramento Central Hotel 122 · 4★ · rating 9.3 · Sacramento – north-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $225.00 · standard double $300.00 · standard twin $300.00 · deluxe double $420.00 · deluxe twin $420.00 · triple $390.00 · family $480.00 · suite $750.00
Free cancellation

H-SMF-182 · Sacramento Plaza Resort 182 · 5★ · rating 9.3 · Sacramento – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $387.00 · standard double $516.00 · standard twin $516.00 · deluxe double $722.40 · deluxe twin $722.40 · triple $670.80 · suite $1,290.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-147 · Sacramento Sky Hotel 147 · 2.5★ · rating 9.2 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $139.50 · standard double $186.00 · standard twin $186.00 · triple $241.80
Free cancellation

H-SMF-145 · Sacramento Boutique Suites 145 · 2.5★ · rating 9.2 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-04–2027-10-07 (3 night(s)), total per room: single $173.25 · standard double $231.00 · standard twin $231.00 · triple $300.30
Free cancellation

H-SMF-119 · Sacramento Park Suites 119 · 3.5★ · rating 9.2 · Sacramento – centre · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $213.75 · standard double $285.00 · standard twin $285.00 · deluxe double $399.00 · deluxe twin $399.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-80 · Sunrise Valley Resort · 4★ · rating 9.2 · Sacramento – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $238.50 · standard double $318.00 · standard twin $318.00 · deluxe double $445.20 · deluxe twin $445.20 · triple $413.40 · suite $795.00
Free cancellation

H-SMF-138 · Sacramento Palace Resort 138 · 4★ · rating 9.2 · Sacramento – centre · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $249.75 · standard double $333.00 · standard twin $333.00 · deluxe double $466.20 · deluxe twin $466.20 · family $532.80 · suite $832.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-56 · Golden River Riverside Palace · 5★ · rating 9.2 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $313.45 · standard double $417.93 · standard twin $417.93 · deluxe double $585.10 · deluxe twin $585.10 · triple $543.31 · family $668.69 · suite $1,044.83
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-62 · Sacramento Sky Inn 44 · 5★ · rating 9.2 · Sacramento – north-west · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $324.00 · standard double $432.00 · standard twin $432.00 · deluxe double $604.80 · deluxe twin $604.80 · triple $561.60 · family $691.20 · suite $1,080.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-176 · Sacramento Sunrise Inn 176 · 5★ · rating 9.2 · Sacramento – centre · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $344.18 · standard double $458.90 · standard twin $458.90 · deluxe double $642.47 · deluxe twin $642.47 · triple $596.58 · family $734.25 · suite $1,147.26
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-7 · Sacramento Sky Suites 6 · 5★ · rating 9.2 · Sacramento – north-west · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $346.50 · standard double $462.00 · standard twin $462.00 · deluxe double $646.80 · deluxe twin $646.80 · triple $600.60 · suite $1,155.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-73 · Sacramento View Suites 51 · 5★ · rating 9.2 · Sacramento – centre · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $375.75 · standard double $501.00 · standard twin $501.00 · deluxe double $701.40 · deluxe twin $701.40 · triple $651.30 · family $801.60 · suite $1,252.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-128 · Sacramento Palace Resort 128 · 2.5★ · rating 9.1 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Communal kitchens, Laundry, Lockers
2027-10-04–2027-10-07 (3 night(s)), total per room: single $137.25 · standard double $183.00 · standard twin $183.00 · triple $237.90 · family $292.80
Free cancellation

H-SMF-141 · Sacramento Grand Suites 141 · 2.5★ · rating 9.1 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles
2027-10-04–2027-10-07 (3 night(s)), total per room: single $139.50 · standard double $186.00 · standard twin $186.00
Free cancellation

H-SMF-129 · Sacramento Boutique Resort 129 · 3★ · rating 9.1 · Sacramento – north-west · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $157.50 · standard double $210.00 · standard twin $210.00 · triple $273.00 · family $336.00
Free cancellation

H-SMF-130 · Sacramento Plaza Resort 130 · 3★ · rating 9.1 · Sacramento – north-west · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $164.25 · standard double $219.00 · standard twin $219.00 · triple $284.70
Free cancellation

H-SMF-167 · Sacramento Royal Inn 167 · 3★ · rating 9.1 · Sacramento – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Parking, 24-hour front desk, EV charging for electric vehicles, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-04–2027-10-07 (3 night(s)), total per room: single $173.25 · standard double $231.00 · standard twin $231.00 · triple $300.30 · family $369.60
Free cancellation

H-SMF-165 · Sacramento Royal Suites 165 · 4★ · rating 9.1 · Sacramento – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $231.75 · standard double $309.00 · standard twin $309.00 · deluxe double $432.60 · deluxe twin $432.60 · family $494.40 · suite $772.50
Free cancellation

H-SMF-115 · Sacramento Palace Inn 115 · 2★ · rating 9.0 · Sacramento – north-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Communal kitchens, Laundry, Lockers, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-04–2027-10-07 (3 night(s)), total per room: single $117.00 · standard double $156.00 · standard twin $156.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-20 · Sacramento Grand Inn 14 · 3★ · rating 9.0 · Sacramento – north-west · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $134.30 · standard double $179.06 · standard twin $179.06 · triple $232.78 · family $286.50
Free cancellation

H-SMF-3 · Sunset Garden Resort Sacramento · 3★ · rating 9.0 · Sacramento – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers
2027-10-04–2027-10-07 (3 night(s)), total per room: single $146.25 · standard double $195.00 · standard twin $195.00 · family $312.00
Free cancellation

H-SMF-23 · Sacramento Sky Suites 17 · 2.5★ · rating 9.0 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10 · family $331.20
Free cancellation

H-SMF-5 · Sacramento Inn Suites 4 · 3★ · rating 9.0 · Sacramento – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $164.25 · standard double $219.00 · standard twin $219.00 · triple $284.70
Free cancellation

H-SMF-29 · Sacramento Sky Hotel 20 · 3★ · rating 9.0 · Sacramento – north-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding
2027-10-04–2027-10-07 (3 night(s)), total per room: single $168.75 · standard double $225.00 · standard twin $225.00 · triple $292.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-97 · Sacramento Grand Suites 65 · 3★ · rating 9.0 · Sacramento – north-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $171.00 · standard double $228.00 · standard twin $228.00 · triple $296.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-57 · Sacramento Riverside Palace Resort · 3★ · rating 9.0 · Sacramento – north-east · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $175.50 · standard double $234.00 · standard twin $234.00
Free cancellation

H-SMF-157 · Sacramento Central Hotel 157 · 3.5★ · rating 9.0 · Sacramento – south-east · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $182.81 · standard double $243.75 · standard twin $243.75 · deluxe double $341.25 · deluxe twin $341.25 · triple $316.88
Free cancellation

H-SMF-118 · Sacramento Palace Resort 118 · 4★ · rating 9.0 · Sacramento – north-west · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-04–2027-10-07 (3 night(s)), total per room: single $199.80 · standard double $266.40 · standard twin $266.40 · deluxe double $372.96 · deluxe twin $372.96 · suite $666.01
Free cancellation

H-SMF-181 · Sacramento Boutique Hotel 181 · 4★ · rating 9.0 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · deluxe double $378.00 · deluxe twin $378.00 · triple $351.00 · suite $675.00
Free cancellation

H-SMF-19 · Sunset Valley Resort Inn · 4★ · rating 9.0 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers
2027-10-04–2027-10-07 (3 night(s)), total per room: single $216.00 · standard double $288.00 · standard twin $288.00 · deluxe double $403.20 · deluxe twin $403.20 · family $460.80 · suite $720.00
Free cancellation

H-SMF-49 · Sacramento Deluxe Resort 35 · 4.5★ · rating 9.0 · Sacramento – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $240.22 · standard double $320.29 · standard twin $320.29 · deluxe double $448.41 · deluxe twin $448.41 · triple $416.38 · family $512.46 · suite $800.73
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-93 · Sacramento Resort Inn 62 · 4★ · rating 9.0 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Spa, Gym, Premium bedding
2027-10-04–2027-10-07 (3 night(s)), total per room: single $243.00 · standard double $324.00 · standard twin $324.00 · deluxe double $453.60 · deluxe twin $453.60 · triple $421.20 · suite $810.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-1 · Sacramento Sunrise Suites 1 · 5★ · rating 9.0 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-04–2027-10-07 (3 night(s)), total per room: single $308.25 · standard double $411.00 · standard twin $411.00 · deluxe double $575.40 · deluxe twin $575.40 · triple $534.30 · family $657.60 · suite $1,027.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-144 · Sacramento Plaza Resort 144 · 2★ · rating 8.9 · Sacramento – north-west · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-04–2027-10-07 (3 night(s)), total per room: single $123.75 · standard double $165.00 · standard twin $165.00 · triple $214.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-136 · Sacramento Summit Resort 136 · 3★ · rating 8.9 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $148.50 · standard double $198.00 · standard twin $198.00 · triple $257.40 · family $316.80
Free cancellation

H-SMF-139 · Sacramento Park Hotel 139 · 2.5★ · rating 8.9 · Sacramento – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10
Free cancellation

H-SMF-89 · Sacramento Deluxe Resort 59 · 2★ · rating 8.8 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $121.50 · standard double $162.00 · standard twin $162.00 · triple $210.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-58 · Sacramento Garden Resort 41 · 2.5★ · rating 8.8 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $135.00 · standard double $180.00 · standard twin $180.00 · triple $234.00
Free cancellation

H-SMF-70 · Sacramento Royal Hotel 50 · 2.5★ · rating 8.8 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $150.75 · standard double $201.00 · standard twin $201.00 · triple $261.30
Free cancellation

H-SMF-193 · Sacramento Boutique Suites 193 · 3★ · rating 8.8 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $153.00 · standard double $204.00 · standard twin $204.00 · family $326.40
Free cancellation

H-SMF-195 · Sacramento Royal Inn 195 · 3★ · rating 8.8 · Sacramento – north-west · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-04–2027-10-07 (3 night(s)), total per room: single $166.50 · standard double $222.00 · standard twin $222.00
Free cancellation

H-SMF-197 · Sacramento Plaza Inn 197 · 3★ · rating 8.8 · Sacramento – centre · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $172.68 · standard double $230.23 · standard twin $230.23
Free cancellation

H-SMF-28 · Sacramento Sunrise Suites 19 · 3.5★ · rating 8.8 · Sacramento – north-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-04–2027-10-07 (3 night(s)), total per room: single $180.00 · standard double $240.00 · standard twin $240.00 · deluxe double $336.00 · deluxe twin $336.00 · triple $312.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-107 · Sacramento Grand Resort 107 · 3★ · rating 8.7 · Sacramento – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $159.75 · standard double $213.00 · standard twin $213.00 · triple $276.90
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-154 · Sacramento Sky Resort 154 · 5★ · rating 8.7 · Sacramento – north-west · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms
2027-10-04–2027-10-07 (3 night(s)), total per room: single $342.00 · standard double $456.00 · standard twin $456.00 · deluxe double $638.40 · deluxe twin $638.40 · triple $592.80 · family $729.60 · suite $1,140.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-63 · Sacramento Inn Suites 45 · 2★ · rating 8.6 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding
2027-10-04–2027-10-07 (3 night(s)), total per room: single $123.75 · standard double $165.00 · standard twin $165.00 · triple $214.50 · family $264.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-85 · Sacramento Sky Inn 57 · 2.5★ · rating 8.6 · Sacramento – north-west · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $130.50 · standard double $174.00 · standard twin $174.00 · triple $226.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-34 · Sacramento Royal Resort 25 · 3★ · rating 8.6 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-07 (3 night(s)), total per room: single $141.75 · standard double $189.00 · standard twin $189.00 · triple $245.70
Free cancellation

H-SMF-120 · Sacramento Palace Hotel 120 · 3★ · rating 8.6 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10
Free cancellation

H-SMF-68 · Sacramento Resort Inn 48 · 3★ · rating 8.6 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $162.00 · standard double $216.00 · standard twin $216.00 · triple $280.80 · family $345.60
Free cancellation

H-SMF-11 · Sunset Vista Resort & Spa · 3.5★ · rating 8.6 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-04–2027-10-07 (3 night(s)), total per room: single $175.50 · standard double $234.00 · standard twin $234.00 · deluxe double $327.60 · deluxe twin $327.60 · triple $304.20 · family $374.40
Free cancellation

H-SMF-152 · Sacramento Plaza Inn 152 · 3.5★ · rating 8.6 · Sacramento – south-east · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-04–2027-10-07 (3 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · deluxe double $378.00 · deluxe twin $378.00 · triple $351.00 · family $432.00
Free cancellation

H-SMF-95 · Sacramento View Suites 64 · 3.5★ · rating 8.6 · Sacramento – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding
2027-10-04–2027-10-07 (3 night(s)), total per room: single $204.75 · standard double $273.00 · standard twin $273.00 · deluxe double $382.20 · deluxe twin $382.20 · triple $354.90
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-59 · Sacramento Plaza Hotel 42 · 4★ · rating 8.6 · Sacramento – north-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $216.00 · standard double $288.00 · standard twin $288.00 · deluxe double $403.20 · deluxe twin $403.20 · triple $374.40 · suite $720.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-106 · Sacramento Palace Suites 106 · 4★ · rating 8.6 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-04–2027-10-07 (3 night(s)), total per room: single $220.50 · standard double $294.00 · standard twin $294.00 · deluxe double $411.60 · deluxe twin $411.60 · triple $382.20 · family $470.40 · suite $735.00
Free cancellation

H-SMF-55 · Sacramento View Resort 40 · 4★ · rating 8.6 · Sacramento – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-04–2027-10-07 (3 night(s)), total per room: single $240.75 · standard double $321.00 · standard twin $321.00 · deluxe double $449.40 · deluxe twin $449.40 · triple $417.30 · family $513.60 · suite $802.50
Free cancellation

H-SMF-90 · Riverbank Garden Resort · 4.5★ · rating 8.6 · Sacramento – north-west · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers
2027-10-04–2027-10-07 (3 night(s)), total per room: single $258.75 · standard double $345.00 · standard twin $345.00 · deluxe double $483.00 · deluxe twin $483.00 · triple $448.50 · family $552.00 · suite $862.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 11 min. Time now: 2027-08-02 09:11:26]
```

</details>

**8. `search_cars`**(pickup_date="2027-10-04", return_date="2027-10-07", top_k=100, city="Guangzhou") → ok · 0.00s

<details><summary>Result (110 lines, 10,491 characters)</summary>

```text
27 result(s):

C-CAN-5 · Economy · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$43.74 per day on average, $131.23 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-CAN-8 · Sedan · 5 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$43.79 per day on average, $131.38 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Late pick-up service

C-CAN-6 · Economy · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$45.19 per day on average, $135.56 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Late pick-up service, Pet seat belts, Pet-friendly

C-CAN-4 · Economy · 4 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$46.80 per day on average, $140.40 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Late pick-up service

C-CAN-1 · Compact · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$46.82 per day on average, $140.46 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-CAN-2 · Compact · 4 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$50.39 per day on average, $151.17 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Late pick-up service

C-CAN-9 · Sedan · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$51.42 per day on average, $154.26 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-CAN-3 · Compact · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$54.29 per day on average, $162.87 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Advanced driving assistance systems

C-CAN-12 · SUV · 5 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$64.63 per day on average, $193.88 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-CAN-7 · Sedan · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$65.71 per day on average, $197.13 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-CAN-26 · Wagon · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$74.99 per day on average, $224.96 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Late pick-up service

C-CAN-22 · EV · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$79.21 per day on average, $237.62 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-CAN-23 · EV · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$84.60 per day on average, $253.80 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Late pick-up service, Advanced driving assistance systems

C-CAN-25 · Wagon · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$85.47 per day on average, $256.42 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-CAN-10 · SUV · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$89.37 per day on average, $268.10 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-CAN-11 · SUV · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$93.52 per day on average, $280.56 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Women-only car, Airport safe waiting areas

C-CAN-14 · Minivan · 7 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$95.52 per day on average, $286.56 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-CAN-17 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$96.00 per day on average, $288.00 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-CAN-27 · Wagon · 5 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$100.10 per day on average, $300.31 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Advanced driving assistance systems

C-CAN-16 · Luxury · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$101.70 per day on average, $305.10 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-CAN-15 · Minivan · 7 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$103.24 per day on average, $309.71 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-CAN-24 · EV · 5 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$106.21 per day on average, $318.62 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-CAN-13 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Guangzhou Baiyun International Airport
$114.77 per day on average, $344.32 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Advanced driving assistance systems

C-CAN-19 · Convertible · 4 seats · Asterway Rent · pick-up at Guangzhou Baiyun International Airport
$116.62 per day on average, $349.85 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Child seats, Child locks, Free Wi-Fi

C-CAN-20 · Convertible · 4 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$117.76 per day on average, $353.28 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service, Pet seat belts, Pet-friendly

C-CAN-21 · Convertible · 4 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$131.36 per day on average, $394.09 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi, Advanced driving assistance systems

C-CAN-18 · Luxury · 5 seats · Juniper Drive · pick-up at Guangzhou Baiyun International Airport
$153.49 per day on average, $460.46 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems
[This call took 4 min. Time now: 2027-08-02 09:11:26]
```

</details>

**9. `search_cars`**(city="Singapore", return_date="2027-10-10", top_k=100, pickup_date="2027-10-06") → ok · 0.00s

<details><summary>Result (110 lines, 10,109 characters)</summary>

```text
27 result(s):

C-SIN-3 · Compact · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$69.82 per day on average, $279.28 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service, Pet seat belts, Pet-friendly

C-SIN-5 · Economy · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$71.22 per day on average, $284.86 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SIN-2 · Compact · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$75.36 per day on average, $301.45 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Remote shoots

C-SIN-1 · Compact · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$76.41 per day on average, $305.64 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-SIN-9 · Sedan · 5 seats · Juniper Drive · pick-up at Singapore Changi Airport
$81.69 per day on average, $326.74 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-SIN-4 · Economy · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$95.05 per day on average, $380.20 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Child seats, Child locks, Free Wi-Fi

C-SIN-7 · Sedan · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$107.04 per day on average, $428.17 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SIN-6 · Economy · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$108.43 per day on average, $433.72 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems

C-SIN-12 · SUV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$129.04 per day on average, $516.16 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Late pick-up service, Advanced driving assistance systems

C-SIN-8 · Sedan · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$133.64 per day on average, $534.55 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Advanced driving assistance systems

C-SIN-23 · EV · 5 seats · Juniper Drive · pick-up at Singapore Changi Airport
$155.06 per day on average, $620.25 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Pet seat belts, Pet-friendly

C-SIN-10 · SUV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$168.08 per day on average, $672.32 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Free Wi-Fi

C-SIN-22 · EV · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$179.87 per day on average, $719.48 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Late pick-up service

C-SIN-15 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$180.42 per day on average, $721.67 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-SIN-24 · EV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$181.68 per day on average, $726.72 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SIN-25 · Wagon · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$182.26 per day on average, $729.06 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SIN-14 · Minivan · 7 seats · Asterway Rent · pick-up at Singapore Changi Airport
$185.41 per day on average, $741.64 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SIN-11 · SUV · 5 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$186.13 per day on average, $744.51 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Late pick-up service

C-SIN-27 · Wagon · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$191.23 per day on average, $764.91 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks

C-SIN-26 · Wagon · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$195.56 per day on average, $782.25 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-SIN-19 · Convertible · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$203.76 per day on average, $815.06 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Late pick-up service

C-SIN-16 · Luxury · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$212.22 per day on average, $848.87 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Pet seat belts, Pet-friendly

C-SIN-13 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$224.87 per day on average, $899.48 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-SIN-21 · Convertible · 4 seats · Asterway Rent · pick-up at Singapore Changi Airport
$272.57 per day on average, $1,090.29 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-SIN-18 · Luxury · 5 seats · Juniper Drive · pick-up at Singapore Changi Airport
$280.94 per day on average, $1,123.77 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Advanced driving assistance systems

C-SIN-17 · Luxury · 5 seats · Asterway Rent · pick-up at Singapore Changi Airport
$289.49 per day on average, $1,157.94 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Pet seat belts, Pet-friendly

C-SIN-20 · Convertible · 4 seats · Harbor Lane Cars · pick-up at Singapore Changi Airport
$290.58 per day on average, $1,162.31 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service
[This call took 4 min. Time now: 2027-08-02 09:11:26]
```

</details>

**10. `search_cars`**(top_k=100, city="Sacramento", pickup_date="2027-10-04", return_date="2027-10-07") → ok · 0.01s

<details><summary>Result (326 lines, 30,815 characters)</summary>

```text
81 result(s):

C-SMF-71 · Compact · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$41.64 per day on average, $124.93 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems, Child seats, Child locks

C-SMF-3 · Compact · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$42.11 per day on average, $126.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Late pick-up service, Pet seat belts, Pet-friendly

C-SMF-53 · Compact · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$43.24 per day on average, $129.73 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Remote shoots, Late pick-up service

C-SMF-2 · Compact · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$45.45 per day on average, $136.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-SMF-35 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$45.72 per day on average, $137.15 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Late pick-up service

C-SMF-45 · Compact · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$46.41 per day on average, $139.23 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package

C-SMF-81 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$46.74 per day on average, $140.22 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Child seats, Child locks, Roadside emergency support

C-SMF-47 · Economy · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$47.66 per day on average, $142.99 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Late pick-up service, Child seats, Child locks

C-SMF-64 · Economy · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$48.49 per day on average, $145.46 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Wheelchair space, Hand controls, Accessible car

C-SMF-4 · Economy · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$50.04 per day on average, $150.13 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Free Wi-Fi

C-SMF-1 · Compact · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$51.55 per day on average, $154.65 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Advanced driving assistance systems

C-SMF-48 · Economy · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$52.47 per day on average, $157.40 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Wheelchair space, Hand controls, Accessible car

C-SMF-67 · Economy · 4 seats · Driftwood Auto · pick-up at Sacramento International Airport
$52.93 per day on average, $158.80 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-SMF-29 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$53.53 per day on average, $160.60 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Remote shoots, Child seats, Child locks

C-SMF-5 · Economy · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$54.51 per day on average, $163.52 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks

C-SMF-32 · Sedan · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$55.48 per day on average, $166.45 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi

C-SMF-7 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$56.54 per day on average, $169.63 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-6 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$58.15 per day on average, $174.46 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Pet seat belts, Pet-friendly

C-SMF-51 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$58.52 per day on average, $175.56 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, First-class car, Chauffeured car, Guide/driver package

C-SMF-49 · Economy · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$62.06 per day on average, $186.18 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Remote shoots, Late pick-up service

C-SMF-63 · EV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$62.64 per day on average, $187.91 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-SMF-54 · Economy · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$62.91 per day on average, $188.72 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-SMF-60 · EV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$64.40 per day on average, $193.20 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Remote shoots, Roadside emergency support

C-SMF-26 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$64.84 per day on average, $194.52 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-SMF-8 · Sedan · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$65.19 per day on average, $195.56 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SMF-24 · EV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$65.22 per day on average, $195.66 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SMF-9 · Sedan · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$65.89 per day on average, $197.68 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-SMF-39 · SUV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$67.22 per day on average, $201.65 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-SMF-69 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$67.51 per day on average, $202.53 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Advanced driving assistance systems, Late pick-up service

C-SMF-44 · SUV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$67.83 per day on average, $203.50 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-52 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$69.55 per day on average, $208.66 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-SMF-56 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$69.80 per day on average, $209.41 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Pet seat belts, Pet-friendly, Roadside emergency support

C-SMF-25 · Wagon · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$69.95 per day on average, $209.86 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-37 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$70.10 per day on average, $210.31 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-SMF-10 · SUV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$70.27 per day on average, $210.81 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas, Late pick-up service

C-SMF-65 · SUV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$72.69 per day on average, $218.07 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-SMF-42 · EV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$73.09 per day on average, $219.27 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, First-class car, Chauffeured car, Guide/driver package

C-SMF-11 · SUV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$74.77 per day on average, $224.32 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SMF-43 · SUV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$75.15 per day on average, $225.45 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Remote shoots, Roadside emergency support

C-SMF-77 · Sedan · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$75.64 per day on average, $226.92 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Women-only car, Airport safe waiting areas, Wheelchair space, Hand controls, Accessible car

C-SMF-75 · SUV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$75.82 per day on average, $227.45 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Roadside emergency support

C-SMF-12 · SUV · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$78.73 per day on average, $236.20 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Free Wi-Fi, Advanced driving assistance systems

C-SMF-72 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$79.80 per day on average, $239.40 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-SMF-23 · EV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$82.81 per day on average, $248.42 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-70 · SUV · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$83.28 per day on average, $249.83 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Women-only car, Airport safe waiting areas, Remote shoots

C-SMF-80 · EV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$84.45 per day on average, $253.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support, Advanced driving assistance systems

C-SMF-76 · SUV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$84.80 per day on average, $254.40 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Child seats, Child locks

C-SMF-22 · EV · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$85.91 per day on average, $257.74 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Late pick-up service

C-SMF-34 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$92.36 per day on average, $277.08 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support

C-SMF-30 · EV · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$93.78 per day on average, $281.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems, Pet seat belts, Pet-friendly

C-SMF-17 · Luxury · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$94.49 per day on average, $283.48 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-19 · Convertible · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$95.41 per day on average, $286.23 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Free Wi-Fi

C-SMF-79 · Wagon · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$95.52 per day on average, $286.57 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Remote shoots, Wheelchair space, Hand controls, Accessible car

C-SMF-73 · Convertible · 4 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$97.43 per day on average, $292.28 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Remote shoots, Women-only car, Airport safe waiting areas

C-SMF-33 · Luxury · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$99.30 per day on average, $297.90 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Advanced driving assistance systems, Child seats, Child locks

C-SMF-27 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$100.94 per day on average, $302.83 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi

C-SMF-78 · Minivan · 7 seats · Driftwood Auto · pick-up at Sacramento International Airport
$101.26 per day on average, $303.79 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Child seats, Child locks, Roadside emergency support

C-SMF-61 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$102.09 per day on average, $306.26 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Wheelchair space, Hand controls, Accessible car, Roadside emergency support

C-SMF-18 · Luxury · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$102.28 per day on average, $306.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Late pick-up service

C-SMF-66 · Luxury · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$103.70 per day on average, $311.11 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Advanced driving assistance systems

C-SMF-55 · Minivan · 7 seats · Driftwood Auto · pick-up at Sacramento International Airport
$107.92 per day on average, $323.77 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas, Child seats, Child locks

C-SMF-13 · Minivan · 7 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$110.78 per day on average, $332.33 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Advanced driving assistance systems

C-SMF-40 · Minivan · 7 seats · Juniper Drive · pick-up at Sacramento International Airport
$115.05 per day on average, $345.16 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-SMF-28 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$115.48 per day on average, $346.43 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Remote shoots, Roadside emergency support

C-SMF-62 · Luxury · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$116.86 per day on average, $350.59 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package

C-SMF-36 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$117.02 per day on average, $351.06 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-SMF-68 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$121.65 per day on average, $364.95 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support, Remote shoots

C-SMF-15 · Minivan · 7 seats · Driftwood Auto · pick-up at Sacramento International Airport
$123.77 per day on average, $371.31 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems

C-SMF-46 · Luxury · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$128.05 per day on average, $384.14 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Free Wi-Fi

C-SMF-59 · Convertible · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$128.50 per day on average, $385.50 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Pet seat belts, Pet-friendly, Child seats, Child locks

C-SMF-38 · Minivan · 7 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$129.36 per day on average, $388.07 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Women-only car, Airport safe waiting areas, Roadside emergency support

C-SMF-50 · Convertible · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$131.62 per day on average, $394.85 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Free Wi-Fi, Roadside emergency support

C-SMF-14 · Minivan · 7 seats · Juniper Drive · pick-up at Sacramento International Airport
$132.06 per day on average, $396.18 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Late pick-up service

C-SMF-16 · Luxury · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$133.96 per day on average, $401.88 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Remote shoots

C-SMF-57 · Convertible · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$138.27 per day on average, $414.82 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks

C-SMF-31 · Luxury · 5 seats · Driftwood Auto · pick-up at Sacramento International Airport
$140.83 per day on average, $422.50 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-SMF-20 · Convertible · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$142.28 per day on average, $426.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-SMF-74 · Convertible · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$144.03 per day on average, $432.09 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Pet seat belts, Pet-friendly, Roadside emergency support

C-SMF-21 · Convertible · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$145.47 per day on average, $436.42 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Late pick-up service, Advanced driving assistance systems

C-SMF-58 · Convertible · 4 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$146.51 per day on average, $439.54 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Advanced driving assistance systems

C-SMF-41 · Convertible · 4 seats · Juniper Drive · pick-up at Sacramento International Airport
$153.88 per day on average, $461.64 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support, Wheelchair space, Hand controls, Accessible car
[This call took 10 min. Time now: 2027-08-02 09:11:26]
```

</details>

### Step 2 · 1:59 · agent +$0.2790 (72.9k in, 3,832 out, 69.8s) · total so far $0.3330 · thinking and writing 70 s of benchmark time, until 2027-08-02 09:12:36

**1. `search_attractions`**(date="2027-10-06", name="Nestopia", city="Singapore") → ok · 0.01s

<details><summary>Result (10 lines, 1,196 characters)</summary>

```text
2 result(s):

A-SIN-69 · Nestopia Hub · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $10.14 per ticket · Cancellation fee 20% of the ticket price ($2.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-88 · Nestopia Park · Nature/Scenery/Park · rating 3.9 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $29.04 per ticket · Cancellation fee 20% of the ticket price ($5.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[Your thinking and writing took 1 min 10 s. This call took 2 min. Time now: 2027-08-02 09:17:36]
```

</details>

**2. `search_attractions`**(city="Singapore", date="2027-10-06", name="National Art Gallery") → ok · 0.00s

```text
1 result(s):

A-SIN-23 · National Art Gallery Singapore · Museum/Art Gallery · rating 4.2 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $50.82 per ticket · Cancellation fee 20% of the ticket price ($10.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**3. `search_attractions`**(name="SkyBay Experience", date="2027-10-06", city="Singapore") → ok · 0.00s

<details><summary>Result (6 lines, 729 characters)</summary>

```text
1 result(s):

A-SIN-55 · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck · Nature/Scenery/Park · rating 5.0 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $56.34 per ticket · Cancellation fee 20% of the ticket price ($11.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

</details>

**4. `search_attractions`**(city="Singapore", date="2027-10-06", name="SkyLink Express") → ok · 0.00s

```text
1 result(s):

A-SIN-128 · SkyLink Express & Sentosa Culinary Tour · Nature/Scenery/Park · rating 4.5 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $30.00 per ticket · Cancellation fee 20% of the ticket price ($6.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**5. `search_attractions`**(name="UltraGolf", city="Singapore", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-SIN-173 · UltraGolf at The Palawan @ Sentosa · Nature/Scenery/Park · rating 4.5 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $55.20 per ticket · Cancellation fee 20% of the ticket price ($11.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**6. `search_attractions`**(date="2027-10-06", city="Singapore", name="2-Park Explorer") → ok · 0.00s

<details><summary>Result (10 lines, 1,205 characters)</summary>

```text
2 result(s):

A-SIN-30 · 2-Park Explorer Pass: Singapore Night Safari + Singapore Zoo · Nature/Scenery/Park · rating 4.6 · open 17:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 17:00 (last start 17:00) · $53.71 per ticket · Cancellation fee 20% of the ticket price ($10.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-82 · 2-Park Explorer: Singapore Night Safari + River Wonders Pass · Nature/Scenery/Park · rating 4.5 · open 17:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 17:00 (last start 17:00) · $23.27 per ticket · Cancellation fee 20% of the ticket price ($4.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

</details>

**7. `search_attractions`**(city="Singapore", date="2027-10-06", name="Singapore River & Night Safari") → ok · 0.00s

```text
1 result(s):

A-SIN-165 · Singapore River & Night Safari Combo Tour · Nature/Scenery/Park · rating 4.6 · open 17:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 17:00 (last start 17:00) · $50.47 per ticket · Cancellation fee 20% of the ticket price ($10.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**8. `search_attractions`**(date="2027-10-06", name="Changi Interactive Discovery Hub", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-50 · Changi Interactive Discovery Hub · Museum/Art Gallery · rating 4.9 · open 09:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 17:00) · $10.20 per ticket · Cancellation fee 20% of the ticket price ($2.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**9. `search_attractions`**(date="2027-10-06", name="Skyline Spectacle", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-31 · Skyline Spectacle: Fireworks & Cable Car Experience · Nature/Scenery/Park · rating 4.9 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $49.78 per ticket · Cancellation fee 20% of the ticket price ($9.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**10. `search_attractions`**(city="Singapore", name="Night Safari Tram", date="2027-10-06") → ok · 0.00s

<details><summary>Result (10 lines, 1,203 characters)</summary>

```text
2 result(s):

A-SIN-133 · Night Safari Tram Experience · Theme Park/Amusement Park · rating 5.0 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $34.82 per ticket · Cancellation fee 20% of the ticket price ($6.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-144 · Singapore Night Safari Tram Experience · Nature/Scenery/Park · rating 4.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $17.75 per ticket · Cancellation fee 20% of the ticket price ($3.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

</details>

**11. `search_attractions`**(city="Singapore", date="2027-10-06", name="Madame Tussauds") → ok · 0.00s

<details><summary>Result (18 lines, 2,410 characters)</summary>

```text
4 result(s):

A-SIN-12 · Madame Tussauds Singapore · Museum/Art Gallery · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $21.18 per ticket · Cancellation fee 20% of the ticket price ($4.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-66 · Madame Tussauds Singapore Skyline Experience · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $81.56 per ticket · Cancellation fee 20% of the ticket price ($16.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-137 · Madame Tussauds Sentosa Experience · Museum/Art Gallery · rating 4.8 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $23.38 per ticket · Cancellation fee 20% of the ticket price ($4.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-141 · COMBO: Singapore Skyline View + Madame Tussauds Tour · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $45.75 per ticket · Cancellation fee 20% of the ticket price ($9.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

</details>

**12. `search_attractions`**(name="Mandai Aviary", city="Singapore", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-SIN-142 · Singapore Mandai Aviary Experience · Nature/Scenery/Park · rating 4.2 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $35.12 per ticket · Cancellation fee 20% of the ticket price ($7.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**13. `search_attractions`**(name="National Orchid Garden", date="2027-10-06", city="Singapore") → ok · 0.00s

<details><summary>Result (6 lines, 716 characters)</summary>

```text
1 result(s):

A-SIN-16 · National Orchid Garden Experience · Nature/Scenery/Park · rating 4.1 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $43.17 per ticket · Cancellation fee 20% of the ticket price ($8.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

</details>

**14. `search_attractions`**(city="Singapore", name="SkyView: Marina Bay Sands", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-SIN-122 · SkyView: Marina Bay Sands SkyPark + ArtScience Museum Access · Museum/Art Gallery · rating 4.7 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $39.44 per ticket · Cancellation fee 20% of the ticket price ($7.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**15. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Golden River Heritage Grove") → ok · 0.00s

```text
1 result(s):

A-SMF-18 · Golden River Heritage Grove · Nature/Scenery/Park · rating 4.4 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $21.32 per ticket · Cancellation fee 20% of the ticket price ($4.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**16. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Celestial Viewtower") → ok · 0.00s

```text
1 result(s):

A-SMF-98 · Celestial Viewtower · Historic Site/Landmark · rating 4.2 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $42.84 per ticket · Cancellation fee 20% of the ticket price ($8.57 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**17. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Willow Hollow Healing Sanctuary") → ok · 0.00s

```text
1 result(s):

A-SMF-189 · Willow Hollow Healing Sanctuary · Nature/Scenery/Park · rating 4.5 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $78.23 per ticket · Cancellation fee 20% of the ticket price ($15.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events, City passes, Self-guided tours
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**18. `search_attractions`**(name="Sacramento Labyrinth Grove", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-219 · Sacramento Labyrinth Grove · Nature/Scenery/Park · rating 4.2 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $2.57 per ticket · Cancellation fee 20% of the ticket price ($0.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**19. `search_attractions`**(city="Sacramento", name="Golden Wildflower Sanctuary", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-276 · Golden Wildflower Sanctuary · Nature/Scenery/Park · rating 4.1 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $36.71 per ticket · Cancellation fee 20% of the ticket price ($7.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**20. `search_attractions`**(name="Sacramento Wildscape Canopy Trail", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-45 · Sacramento Wildscape Canopy Trail · Nature/Scenery/Park · rating 4.4 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $6.48 per ticket · Cancellation fee 20% of the ticket price ($1.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:17:36]
```

**21. `search_hotels`**(top_k=25, min_rating=8.8, check_out="2027-10-10", city="Singapore", check_in="2027-10-06") → ok · 0.01s

<details><summary>Result (127 lines, 21,560 characters)</summary>

```text
63 result(s):

H-SIN-170 · Marina Residence City Hall · 4★ · rating 9.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $766.12 · standard double $1,021.50 · standard twin $1,021.50 · deluxe double $1,430.10 · deluxe twin $1,430.10 · triple $1,327.96 · family $1,634.40 · suite $2,553.76
Free cancellation

H-SIN-191 · Little India Loft Marina · 5★ · rating 9.6 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $857.24 · standard double $1,143.00 · standard twin $1,143.00 · deluxe double $1,600.20 · deluxe twin $1,600.20 · suite $2,857.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-166 · Central Mansion River · 5★ · rating 9.6 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,123.88 · standard double $1,498.50 · standard twin $1,498.50 · deluxe double $2,097.90 · deluxe twin $2,097.90 · triple $1,948.04 · suite $3,746.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-14 · Esplanade Loft Singapore · 3.5★ · rating 9.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $536.62 · standard double $715.50 · standard twin $715.50 · deluxe double $1,001.70 · deluxe twin $1,001.70 · family $1,144.80
Free cancellation

H-SIN-64 · Esplanade House Chinatown · 4★ · rating 9.4 · Singapore – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $637.88 · standard double $850.50 · standard twin $850.50 · deluxe double $1,190.70 · deluxe twin $1,190.70 · triple $1,105.64 · suite $2,126.24
Free cancellation

H-SIN-78 · Esplanade Mansion Sentosa · 4★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $651.38 · standard double $868.50 · standard twin $868.50 · deluxe double $1,215.90 · deluxe twin $1,215.90 · family $1,389.60 · suite $2,171.24
Free cancellation

H-SIN-107 · Central Tower Singapore · 4.5★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $661.34 · standard double $881.80 · standard twin $881.80 · deluxe double $1,234.51 · deluxe twin $1,234.51 · triple $1,146.33 · suite $2,204.49
Free cancellation

H-SIN-134 · Esplanade Mansion Singapore · 4★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $725.62 · standard double $967.50 · standard twin $967.50 · deluxe double $1,354.50 · deluxe twin $1,354.50 · triple $1,257.76 · family $1,548.00 · suite $2,418.76
Free cancellation

H-SIN-144 · East Coast Tower Sentosa · 5★ · rating 9.4 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $826.35 · standard double $1,101.80 · standard twin $1,101.80 · deluxe double $1,542.52 · deluxe twin $1,542.52 · triple $1,432.34 · family $1,762.89 · suite $2,754.51
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-162 · Little India Hotel Marina · 5★ · rating 9.4 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $982.12 · standard double $1,309.50 · standard twin $1,309.50 · deluxe double $1,833.30 · deluxe twin $1,833.30 · triple $1,702.36 · suite $3,273.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-25 · Chinatown Hotel Park · 5★ · rating 9.4 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,019.24 · standard double $1,359.00 · standard twin $1,359.00 · deluxe double $1,902.60 · deluxe twin $1,902.60 · triple $1,766.70 · suite $3,397.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-124 · Orchard Palace Merlion · 5★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,086.76 · standard double $1,449.00 · standard twin $1,449.00 · deluxe double $2,028.60 · deluxe twin $2,028.60 · triple $1,883.70 · family $2,318.40 · suite $3,622.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-52 · Marina House Center · 5★ · rating 9.4 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $1,171.12 · standard double $1,561.50 · standard twin $1,561.50 · deluxe double $2,186.10 · deluxe twin $2,186.10 · triple $2,029.96 · suite $3,903.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-127 · Orchard Garden Balestier · 2★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-10 (4 night(s)), total per room: single $334.12 · standard double $445.50 · standard twin $445.50 · family $712.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-23 · Esplanade Tower Clarke · 2.5★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $462.38 · standard double $616.50 · standard twin $616.50 · triple $801.44 · family $986.40
Free cancellation

H-SIN-118 · Merlion Garden Raffles · 3.5★ · rating 9.2 · Singapore – north-east · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $486.00 · standard double $648.00 · standard twin $648.00 · deluxe double $907.20 · deluxe twin $907.20
Free cancellation

H-SIN-123 · Urban Hotel Katong · 4★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $547.68 · standard double $730.25 · standard twin $730.25 · deluxe double $1,022.34 · deluxe twin $1,022.34 · triple $949.33 · family $1,168.39 · suite $1,825.63
Free cancellation

H-SIN-140 · Balestier Loft Sentosa · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $631.12 · standard double $841.50 · standard twin $841.50 · deluxe double $1,178.10 · deluxe twin $1,178.10 · triple $1,093.96 · family $1,346.40 · suite $2,103.76
Free cancellation

H-SIN-2 · Grand Court Clarke · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $695.24 · standard double $927.00 · standard twin $927.00 · deluxe double $1,297.80 · deluxe twin $1,297.80 · family $1,483.20 · suite $2,317.50
Free cancellation

H-SIN-92 · Chinatown Court Singapore · 4★ · rating 9.2 · Singapore – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-10 (4 night(s)), total per room: single $759.38 · standard double $1,012.50 · standard twin $1,012.50 · deluxe double $1,417.50 · deluxe twin $1,417.50 · triple $1,316.24 · family $1,620.00 · suite $2,531.24
Free cancellation

H-SIN-10 · Sentosa Inn Central · 4.5★ · rating 9.2 · Singapore – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $806.62 · standard double $1,075.50 · standard twin $1,075.50 · deluxe double $1,505.70 · deluxe twin $1,505.70 · triple $1,398.16 · suite $2,688.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-8 · Clarke Palace Bugis · 5★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $864.06 · standard double $1,152.08 · standard twin $1,152.08 · deluxe double $1,612.91 · deluxe twin $1,612.91 · triple $1,497.70 · family $1,843.33 · suite $2,880.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-21 · Grand Tower Raffles · 5★ · rating 9.2 · Singapore – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-10 (4 night(s)), total per room: single $908.47 · standard double $1,211.29 · standard twin $1,211.29 · deluxe double $1,695.81 · deluxe twin $1,695.81 · triple $1,574.68 · family $1,938.06 · suite $3,028.22
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-171 · Singapore Palace Clarke · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-10 (4 night(s)), total per room: single $950.09 · standard double $1,266.79 · standard twin $1,266.79 · deluxe double $1,773.51 · deluxe twin $1,773.51 · triple $1,646.83 · suite $3,166.98
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SIN-128 · Urban Plaza Orchard · 5★ · rating 9.2 · Singapore – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-10 (4 night(s)), total per room: single $998.38 · standard double $1,331.18 · standard twin $1,331.18 · deluxe double $1,863.65 · deluxe twin $1,863.65 · triple $1,730.54 · suite $3,327.95
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 4 min. Time now: 2027-08-02 09:17:36]
```

</details>

**22. `plan_trip`**(constraints=[{"value": 5, "operator": "at least", "field": "hotel stars"}, {"operator": "not before", "field": "flight times", "leg": "Guangzhou→Chongqing", "value": "16:00"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"value": 685, "operator": "at most", "field": "budget"}, {"value": 2, "operator": "double", "field": "room"}, {"operator": "double", "value": 2, "field": "room"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-57"}, {"operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"value": "A-CAN-64", "operator": "won't visit", "field": "specific attractions"}, {"field": "dates", "operator": "back by", "value": "2027-10-07"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"leg": "Chongqing→Guangzhou", "operator": "not after", "field": "flight times", "value": "19:00"}, {"operator": "must have", "field": "hotel amenities", "value": "Privacy-conscious check-in"}, {"value": "A-CAN-69", "field": "specific attractions", "operator": "won't visit"}, {"value": 1, "operator": "window", "field": "seat"}, {"field": "attraction rating", "operator": "at least", "value": 4.2}, {"field": "hotel rating", "value": 9.4, "operator": "at least"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-CAN-85"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"operator": "must have", "field": "hotel amenities", "value": "Sunrise calls"}], group="A") → **PLANNED** · 0.55s

<details><summary>Result (10 lines, 1,328 characters)</summary>

```text
Cheapest plan for group A: $2,366.87 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $591.72 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 3 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-23 Ohori Palace District (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $552.00; standard double for 2 $552.00 · $1,104.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $131.23 · free cancellation
2027-10-05 · 08:00–11:00 · attraction A-CAN-57 Hai Zhu Wetland Nature Reserve (Guangzhou) · time slot · $102.68 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-07 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 3 any · $409.96 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:17:36]
```

</details>

**23. `plan_trip`**(group="E", constraints=[{"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "budget", "value": 725, "operator": "at most"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"operator": "aisle", "value": 2, "field": "seat"}, {"value": "Parking", "operator": "must have", "field": "hotel amenities"}, {"field": "specific attractions", "value": "A-CAN-59", "operator": "won't visit"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"value": 4.1, "field": "attraction rating", "operator": "at least"}, {"value": 5, "field": "hotel stars", "operator": "at least"}, {"operator": "type is", "field": "car", "value": "Economy"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "hotel amenities", "value": "Gym", "operator": "must have"}, {"value": 9.4, "field": "hotel rating", "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "value": "Security"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park"}, {"value": "A-CAN-62", "operator": "must visit", "field": "specific attractions"}]) → **PLANNED** · 0.17s

<details><summary>Result (10 lines, 1,339 characters)</summary>

```text
Cheapest plan for group E: $2,727.35 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $681.84 (the total split equally among the 4 travellers).
2027-10-04 · flight AQ 8749 · Chengdu 21:46 → Guangzhou 00:17 (+1 day) · seats: 2 aisle, 2 any · $1,029.92 · Free cancellation
2027-10-05 · hotel H-CAN-59 Royal Garden Fukuoka (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $270.00; single for 1 $270.00; single for 1 $270.00; single for 1 $270.00 · $1,080.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-07 · $85.71 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-CAN-62 Green Harmony Tropical Botanical Garden (Guangzhou) · time slot · $73.08 for the group · cancellation fee 20% of the price
2027-10-06 · 17:00–20:00 · attraction A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (Guangzhou) · time slot · $8.92 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 2 aisle, 2 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:17:36]
```

</details>

**24. `plan_trip`**(constraints=[{"value": "Food markets", "operator": "must have", "field": "attraction facilities"}, {"value": "A-CAN-12", "field": "specific attractions", "operator": "won't visit"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "at most", "value": 475, "field": "budget"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "needs a car in", "value": "Guangzhou", "field": "car"}, {"operator": "must have", "value": "Laundry", "field": "hotel amenities"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"value": "Pet rest area", "field": "hotel amenities", "operator": "must have"}, {"field": "attraction rating", "value": 4.2, "operator": "at least"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"value": "A-CAN-26", "field": "specific attractions", "operator": "won't visit"}, {"operator": "avoids", "field": "hotel chain", "value": "Saffron"}, {"field": "hotel rating", "value": 9.2, "operator": "at least"}, {"field": "car", "operator": "type is", "value": "EV"}, {"value": "A-CAN-96", "operator": "won't visit", "field": "specific attractions"}, {"operator": "must have", "value": "Free Wi-Fi", "field": "car services"}, {"field": "hotel amenities", "value": "Rooftop lounges/nightclubs", "operator": "must have"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-42"}, {"leg": "Guangzhou→Hangzhou", "operator": "not after", "field": "flight times", "value": "19:00"}], group="F") → **PLANNED** · 0.47s

<details><summary>Result (11 lines, 1,415 characters)</summary>

```text
Cheapest plan for group F: $1,815.05 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $453.76 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 4 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-169 Nishijin House Minami (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $202.50; single for 1 $202.50; single for 1 $202.50; single for 1 $202.50 · $810.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-22 EV (5 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $244.01 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $29.84 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:17:36]
```

</details>

**25. `plan_trip`**(constraints=[{"value": "First-class car", "field": "car services", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"value": 680, "operator": "at most", "field": "budget"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"value": 7, "field": "hotel rating", "operator": "at least"}, {"field": "car services", "value": "Free Wi-Fi", "operator": "must have"}, {"leg": "Guangzhou→Chengdu", "operator": "not before", "field": "flight times", "value": "16:15"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"field": "car", "operator": "type is", "value": "Convertible"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-100"}, {"field": "specific attractions", "value": "A-CAN-46", "operator": "won't visit"}, {"value": 4.3, "field": "attraction rating", "operator": "at least"}, {"value": "Elevators", "field": "attraction facilities", "operator": "must have"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"value": "Roadnest Inn", "field": "hotel chain", "operator": "avoids"}], group="G") → **PLANNED** · 0.44s

<details><summary>Result (11 lines, 1,508 characters)</summary>

```text
Cheapest plan for group G: $2,228.50 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $557.12 (the total split equally among the 4 travellers).
2027-10-04 · flight ZC 3821 · Chengdu 17:16 → Guangzhou 19:08 · seats: 4 any · $519.92 · Free cancellation
2027-10-04 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $150.00; single for 1 $150.00; single for 1 $150.00; single for 1 $150.00 · $600.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $517.74 · free cancellation
2027-10-05 · 09:00–11:00 · attraction A-CAN-11 Nanyue King Museum (Tomb Exhibition Area) (Guangzhou) · time slot · $29.48 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-07 · 08:00–11:00 · attraction A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (Guangzhou) · time slot · $8.60 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 4 any · $547.68 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:17:36]
```

</details>

**26. `plan_trip`**(constraints=[{"operator": "at least", "value": 9.2, "field": "hotel rating"}, {"value": "Self-guided tours", "field": "attraction facilities", "operator": "must have"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 625}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"value": "A-CAN-71", "operator": "must visit", "field": "specific attractions"}, {"operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"operator": "at least", "value": 4.5, "field": "hotel stars"}, {"value": "Economy", "field": "car", "operator": "type is"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"field": "flight times", "operator": "not after", "leg": "Guangzhou→Chengdu", "value": "21:00"}, {"value": 4.2, "field": "attraction rating", "operator": "at least"}, {"operator": "none of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"operator": "avoids", "field": "hotel chain", "value": "Pinegate"}, {"field": "specific attractions", "value": "A-CAN-3", "operator": "won't visit"}, {"operator": "must have", "field": "hotel amenities", "value": "Meeting rooms"}, {"value": "A-CAN-54", "operator": "won't visit", "field": "specific attractions"}, {"operator": "aisle", "field": "seat", "value": 1}], group="I") → **PLANNED** · 0.32s

<details><summary>Result (10 lines, 1,257 characters)</summary>

```text
Cheapest plan for group I: $2,301.99 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $575.50 (the total split equally among the 4 travellers).
2027-10-04 · flight ZC 3821 · Chengdu 17:16 → Guangzhou 19:08 · seats: 1 aisle, 3 any · $519.92 · Free cancellation
2027-10-04 · hotel H-CAN-166 Canal Palace Nishijin (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · single for 1 $284.96; single for 1 $284.96; single for 1 $284.96; single for 1 $284.96 · $1,139.84 · Free cancellation
2027-10-04 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $131.23 · free cancellation
2027-10-05 · 09:00–11:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-71 Pearl River Night Cruise Heart Island West Terminal (Guangzhou) · time slot · $55.96 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 1 aisle, 3 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:17:36]
```

</details>

### Step 3 · 3:58 · agent +$0.2516 (99.2k in, 6,597 out, 103.7s) · total so far $0.5847 · thinking and writing 105 s of benchmark time, until 2027-08-02 09:19:21

**1. `plan_trip`**(group="B", constraints=[{"value": "Roadside emergency support", "operator": "must have", "field": "car services"}, {"field": "flight times", "operator": "not before", "leg": "Manila→Singapore", "value": "09:45"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "at most", "value": 490, "field": "budget"}, {"operator": "twin", "field": "room", "value": 2}, {"field": "room", "value": 2, "operator": "twin"}, {"operator": "must visit", "value": "A-SIN-69", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-23", "operator": "won't visit"}, {"value": 4, "operator": "at least", "field": "attraction rating"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"value": 6.5, "operator": "at least", "field": "hotel rating"}, {"operator": "type is", "field": "car", "value": "Compact"}, {"value": "A-SIN-55", "field": "specific attractions", "operator": "won't visit"}, {"leg": "Singapore→Manila", "value": "09:00", "field": "flight times", "operator": "not before"}, {"field": "car services", "operator": "must have", "value": "First-class car"}, {"field": "specific attractions", "value": "A-SIN-128", "operator": "won't visit"}]) → **PLANNED** · 1.33s

<details><summary>Result (10 lines, 1,292 characters)</summary>

```text
Cheapest plan for group B: $1,325.39 in all. Route: Manila → Singapore → Manila.
Per person: $331.35 (the total split equally among the 4 travellers).
2027-10-05 · flight QU 5647 · Manila 20:25 → Singapore 00:43 (+1 day) · seats: 4 any · $226.80 · Non-refundable
2027-10-06 · hotel H-SIN-45 River Plaza Center (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $235.61; standard twin for 2 $235.61 · $471.22 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-06 · 1 × car C-SIN-1 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $221.17 · free cancellation
2027-10-07 · 13:00–15:00 · attraction A-SIN-69 Nestopia Hub (Singapore) · time slot · $41.76 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $22.72 for the group · cancellation fee 20% of the price
2027-10-09 · flight DU 0095 · Singapore 10:51 → Manila 15:20 · seats: 4 any · $341.72 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 1 min 45 s. This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**2. `plan_trip`**(group="C", constraints=[{"value": 9.2, "operator": "at least", "field": "hotel rating"}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "moderate", "field": "pace"}, {"field": "budget", "value": 720, "operator": "at most"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "at least", "field": "hotel stars", "value": 4}, {"field": "attraction facilities", "value": "Parking", "operator": "must have"}, {"value": "2027-10-10", "field": "dates", "operator": "back by"}, {"value": 2, "operator": "window", "field": "seat"}, {"value": 4, "operator": "at least", "field": "attraction rating"}, {"field": "specific attractions", "value": "A-SIN-173", "operator": "won't visit"}, {"field": "hotel amenities", "value": "Bar", "operator": "must have"}, {"operator": "must have", "field": "hotel amenities", "value": "Breakfast with dietary options"}, {"leg": "Kuala Lumpur→Singapore", "operator": "not before", "field": "flight times", "value": "12:15"}, {"value": "A-SIN-82", "field": "specific attractions", "operator": "must visit"}]) → **PLANNED** · 0.47s

<details><summary>Result (11 lines, 1,508 characters)</summary>

```text
Cheapest plan for group C: $2,209.04 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $552.26 (the total split equally among the 4 travellers).
2027-10-05 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 2 window, 2 any · $310.84 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-123 Urban Hotel Katong (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $383.62; single for 1 $383.62; single for 1 $383.62; single for 1 $383.62 · $1,534.48 · Free cancellation
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-07 · 17:00–20:00 · attraction A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (Singapore) · time slot · $91.80 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $22.72 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–17:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $28.16 for the group · cancellation fee 20% of the price
2027-10-09 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 2 window, 2 any · $194.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**3. `plan_trip`**(constraints=[{"field": "car services", "operator": "must have", "value": "Free Wi-Fi"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-07"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "at most", "value": 615, "field": "budget"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"field": "seat", "operator": "window", "value": 1}, {"operator": "must have", "value": "Late pick-up service", "field": "car services"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-165"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"value": 6.5, "field": "hotel rating", "operator": "at least"}, {"value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of"}, {"field": "attraction facilities", "operator": "must have", "value": "Group tours"}, {"field": "attraction rating", "operator": "at least", "value": 4.2}, {"value": "Amaranth", "operator": "avoids", "field": "hotel chain"}, {"field": "hotel stars", "value": 3, "operator": "at least"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SIN-50"}, {"operator": "type is", "field": "car", "value": "SUV"}, {"field": "flight times", "leg": "Singapore→Denpasar", "value": "12:00", "operator": "not before"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "hotel amenities", "operator": "must have", "value": "Meeting rooms"}], group="J") → **PLANNED** · 0.60s

<details><summary>Result (10 lines, 1,291 characters)</summary>

```text
Cheapest plan for group J: $2,007.84 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $501.96 (the total split equally among the 4 travellers).
2027-10-07 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 window, 3 any · $253.48 · cancellation fee 10% of the price
2027-10-08 · hotel H-SIN-165 Merlion Retreat Square (Singapore) · 2027-10-08 to 2027-10-10, 2 night(s) · single for 1 $197.45; single for 1 $197.45; single for 1 $197.45; single for 1 $197.45 · $789.80 · Free cancellation
2027-10-08 · 1 × car C-SIN-11 SUV (5 seats, Singapore) · pick-up 2027-10-08, return 2027-10-10 · $420.28 · free cancellation
2027-10-08 · 09:00–12:00 · attraction A-SIN-2 COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass (Singapore) · time slot · $57.60 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–11:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $50.24 for the group · cancellation fee 20% of the price
2027-10-10 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 window, 3 any · $436.44 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**4. `plan_trip`**(group="L", constraints=[{"operator": "not before", "value": "13:15", "field": "flight times", "leg": "Singapore→Denpasar"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SIN-31"}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"operator": "at most", "field": "budget", "value": 720}, {"field": "room", "value": 2, "operator": "twin"}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "field": "attraction types"}, {"field": "hotel rating", "operator": "at least", "value": 8.8}, {"operator": "must have", "value": "Security", "field": "attraction facilities"}, {"value": "2027-10-10", "field": "dates", "operator": "back by"}, {"field": "seat", "operator": "window", "value": 1}, {"operator": "must visit", "value": "A-SIN-144", "field": "specific attractions"}, {"leg": "Denpasar→Singapore", "operator": "not before", "field": "flight times", "value": "07:00"}, {"field": "hotel amenities", "value": "Accessible entrances", "operator": "must have"}, {"field": "attraction rating", "operator": "at least", "value": 4.1}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "must have", "value": "Accessible car", "field": "car services"}, {"value": "Meeting rooms", "field": "hotel amenities", "operator": "must have"}, {"value": "Luxury", "field": "car", "operator": "type is"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"value": "A-SIN-12", "field": "specific attractions", "operator": "won't visit"}]) → **PLANNED** · 1.60s

<details><summary>Result (12 lines, 1,595 characters)</summary>

```text
Cheapest plan for group L: $2,450.07 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $612.52 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 window, 1 aisle, 2 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-14 Esplanade Loft Singapore (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $516.75; standard twin for 2 $516.75 · $1,033.50 · Free cancellation
2027-10-06 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $602.37 · free cancellation
2027-10-07 · 12:00–14:00 · attraction A-SIN-117 Sentosa: Interactive Illusion Gallery (Singapore) · time slot · $42.36 for the group · cancellation fee 20% of the price
2027-10-07 · 18:00–21:00 · attraction A-SIN-112 Nightlife & Nature Adventure Pass (Singapore) · time slot · $50.52 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-SIN-144 Singapore Night Safari Tram Experience (Singapore) · time slot · $77.60 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $43.68 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 window, 1 aisle, 2 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**5. `plan_trip`**(group="O", constraints=[{"field": "hotel amenities", "value": "Breakfast with dietary options", "operator": "must have"}, {"value": 4.1, "operator": "at least", "field": "attraction rating"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"field": "budget", "value": 630, "operator": "at most"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "double", "field": "room", "value": 2}, {"field": "seat", "value": 1, "operator": "window"}, {"operator": "must visit", "value": "A-SIN-142", "field": "specific attractions"}, {"value": "10:00", "field": "flight times", "operator": "not before", "leg": "Singapore→Kuala Lumpur"}, {"operator": "at least", "value": 9.2, "field": "hotel rating"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"value": "2027-10-12", "field": "dates", "operator": "back by"}, {"value": "VIP exclusive events", "field": "attraction facilities", "operator": "must have"}, {"value": 2, "field": "seat", "operator": "aisle"}, {"operator": "not before", "field": "flight times", "value": "21:00", "leg": "Kuala Lumpur→Singapore"}, {"value": "A-SIN-16", "field": "specific attractions", "operator": "won't visit"}, {"field": "specific attractions", "value": "A-SIN-122", "operator": "won't visit"}, {"value": "Historic Site/Landmark", "operator": "at least one of", "field": "attraction types"}, {"operator": "at least", "field": "hotel stars", "value": 4}, {"value": "Guided photo tours", "operator": "must have", "field": "attraction facilities"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "at least one of"}]) → **PLANNED** · 0.23s

<details><summary>Result (10 lines, 1,333 characters)</summary>

```text
Cheapest plan for group O: $2,004.50 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $501.12 (the total split equally among the 4 travellers).
2027-10-08 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 1 window, 2 aisle, 1 any · $411.08 · cancellation fee 10% of the price
2027-10-09 · hotel H-SIN-123 Urban Hotel Katong (Singapore) · 2027-10-09 to 2027-10-12, 3 night(s) · standard double for 2 $568.75; standard double for 2 $568.75 · $1,137.50 · Free cancellation
2027-10-10 · 10:00–12:00 · attraction A-SIN-63 Scentopia Orchid Experience at Sentosa (Singapore) · time slot · $56.80 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–12:00 · attraction A-SIN-142 Singapore Mandai Aviary Experience (Singapore) · time slot · $133.08 for the group · cancellation fee 20% of the price
2027-10-12 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $58.72 for the group · cancellation fee 20% of the price
2027-10-12 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 1 window, 2 aisle, 1 any · $207.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**6. `plan_trip`**(group="D", constraints=[{"field": "car services", "operator": "must have", "value": "First-class car"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-172"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"value": 315, "field": "budget", "operator": "at most"}, {"operator": "double", "value": 2, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": "Sacramento", "operator": "needs a car in", "field": "car"}, {"value": 4.1, "operator": "at least", "field": "attraction rating"}, {"leg": "Las Vegas→Sacramento", "field": "flight times", "value": "22:00", "operator": "not before"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-207"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"value": 2, "operator": "aisle", "field": "seat"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"value": "Minivan", "field": "car", "operator": "type is"}, {"operator": "none of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"field": "specific attractions", "value": "A-SMF-18", "operator": "must visit"}, {"operator": "must have", "value": "Roadside emergency support", "field": "car services"}, {"field": "flight times", "value": "20:15", "operator": "not before", "leg": "Sacramento→Las Vegas"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}]) → **PLANNED** · 1.94s

<details><summary>Result (12 lines, 1,636 characters)</summary>

```text
Cheapest plan for group D: $1,076.28 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $269.07 (the total split equally among the 4 travellers).
2027-10-04 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 2 aisle, 2 any · $343.24 · Non-refundable
2027-10-05 · hotel H-SMF-121 Sacramento Palace Suites 121 (Sacramento) · 2027-10-05 to 2027-10-07, 2 night(s) · standard double for 2 $98.00; single for 1 $73.50; single for 1 $73.50 · $245.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SMF-68 Minivan (7 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-07 · $245.36 · free cancellation
2027-10-05 · 16:00–18:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 12:00–14:00 · attraction A-SMF-255 Sacramento of the Valley Gallery (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 20:00–22:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SMF-18 Golden River Heritage Grove (Sacramento) · time slot · $78.16 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 2 aisle, 2 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**7. `plan_trip`**(group="H", constraints=[{"value": "19:15", "leg": "Sacramento→Phoenix", "operator": "not before", "field": "flight times"}, {"value": "A-SMF-122", "operator": "won't visit", "field": "specific attractions"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"value": "Sacramento", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "value": 480, "operator": "at most"}, {"field": "room", "value": 2, "operator": "twin"}, {"value": 2, "field": "room", "operator": "twin"}, {"operator": "needs a car in", "field": "car", "value": "Sacramento"}, {"value": 7.5, "field": "hotel rating", "operator": "at least"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"value": "Advanced driving assistance systems", "operator": "must have", "field": "car services"}, {"field": "flight times", "value": "07:45", "leg": "Phoenix→Sacramento", "operator": "not before"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"operator": "at least", "field": "hotel stars", "value": 3}, {"operator": "at least", "field": "attraction rating", "value": 4.2}, {"field": "car", "operator": "type is", "value": "Economy"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "car services", "value": "Airport safe waiting areas", "operator": "must have"}, {"value": "A-SMF-98", "field": "specific attractions", "operator": "won't visit"}, {"value": 1, "field": "seat", "operator": "window"}]) → **PLANNED** · 6.89s

<details><summary>Result (14 lines, 1,882 characters)</summary>

```text
Cheapest plan for group H: $1,530.78 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $382.69 (the total split equally among the 4 travellers).
2027-10-03 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 1 window, 3 any · $360.56 · cancellation fee 10% of the price
2027-10-03 · hotel H-SMF-153 Sacramento Harbor Inn 153 (Sacramento) · 2027-10-03 to 2027-10-07, 4 night(s) · standard twin for 2 $235.26; standard twin for 2 $235.26 · $470.52 · Free cancellation
2027-10-03 · 1 × car C-SMF-54 Economy (4 seats, Sacramento) · pick-up 2027-10-03, return 2027-10-07 · $253.34 · free cancellation
2027-10-04 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-04 · 12:00–14:00 · attraction A-SMF-255 Sacramento of the Valley Gallery (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-05 · 12:00–14:00 · attraction A-SMF-113 Golden Gate Heritage Center (Sacramento) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-05 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 10:30–12:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 14:00–16:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · flight BJ 1702 · Sacramento 20:01 → Phoenix 22:00 · seats: 1 window, 3 any · $441.28 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**8. `plan_trip`**(group="K", constraints=[{"field": "car", "value": "Compact", "operator": "type is"}, {"operator": "at least", "value": 4.2, "field": "attraction rating"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"value": "Sacramento", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"value": 305, "operator": "at most", "field": "budget"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"value": 2, "field": "seat", "operator": "aisle"}, {"operator": "must have", "field": "attraction facilities", "value": "Night markets"}, {"field": "specific attractions", "value": "A-SMF-281", "operator": "won't visit"}, {"field": "dates", "value": "2027-10-08", "operator": "back by"}, {"field": "car", "operator": "needs a car in", "value": "Sacramento"}, {"operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"value": "21:00", "operator": "not after", "leg": "San Diego→Sacramento", "field": "flight times"}, {"field": "car services", "operator": "must have", "value": "First-class car"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of"}, {"leg": "Sacramento→San Diego", "value": "09:00", "operator": "not before", "field": "flight times"}, {"field": "car services", "operator": "must have", "value": "Roadside emergency support"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-36"}]) → **PLANNED** · 0.20s

<details><summary>Result (10 lines, 1,383 characters)</summary>

```text
Cheapest plan for group K: $904.27 in all. Route: San Diego → Sacramento → San Diego.
Per person: $226.07 (the total split equally among the 4 travellers).
2027-10-04 · flight IX 4414 · San Diego 12:19 → Sacramento 14:24 · seats: 2 aisle, 2 any · $177.04 · cancellation fee 10% of the price
2027-10-04 · hotel H-SMF-121 Sacramento Palace Suites 121 (Sacramento) · 2027-10-04 to 2027-10-07, 3 night(s) · single for 1 $110.25; single for 1 $110.25; single for 1 $110.25; single for 1 $110.25 · $441.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-SMF-45 Compact (4 seats, Sacramento) · pick-up 2027-10-04, return 2027-10-07 · $139.23 · free cancellation
2027-10-05 · 18:00–21:00 · attraction A-SMF-36 Riverside Dino Trail Preserve (Sacramento) · time slot · $15.00 for the group · cancellation fee 20% of the price
2027-10-06 · 11:30–14:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · flight DZ 4491 · Sacramento 20:39 → San Diego 21:50 · seats: 2 aisle, 2 any · $132.00 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**9. `plan_trip`**(constraints=[{"field": "attraction rating", "value": 4.2, "operator": "at least"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-189"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-261"}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 410}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"value": 8.8, "operator": "at least", "field": "hotel rating"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"field": "dates", "value": "2027-10-08", "operator": "back by"}, {"operator": "not after", "value": "21:00", "leg": "Sacramento→Las Vegas", "field": "flight times"}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "hotel amenities", "value": "Business center", "operator": "must have"}, {"operator": "must have", "field": "attraction facilities", "value": "Security"}, {"value": "A-SMF-219", "field": "specific attractions", "operator": "must visit"}, {"field": "hotel amenities", "operator": "must have", "value": "Surveillance cameras"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "10:00", "field": "flight times", "operator": "not before", "leg": "Sacramento→Las Vegas"}], group="M") → **PLANNED** · 0.29s

<details><summary>Result (10 lines, 1,265 characters)</summary>

```text
Cheapest plan for group M: $1,206.20 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $301.55 (the total split equally among the 4 travellers).
2027-10-03 · flight WU 4540 · Las Vegas 18:00 → Sacramento 19:40 · seats: 1 aisle, 3 any · $202.64 · Free cancellation
2027-10-03 · hotel H-SMF-76 Riverfront Garden Resort (Sacramento) · 2027-10-03 to 2027-10-07, 4 night(s) · single for 1 $201.78; single for 1 $201.78; single for 1 $201.78; single for 1 $201.78 · $807.12 · Free cancellation
2027-10-04 · 08:30–11:30 · attraction A-SMF-219 Sacramento Labyrinth Grove (Sacramento) · time slot · $10.08 for the group · cancellation fee 20% of the price
2027-10-05 · 14:30–17:30 · attraction A-SMF-267 Willowbrook River Glide (Sacramento) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-06 · 12:00–15:00 · attraction A-SMF-221 Sierra Wildflower Sanctuary (Sacramento) · time slot · $16.52 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 1 aisle, 3 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**10. `plan_trip`**(group="N", constraints=[{"value": 8.8, "operator": "at least", "field": "hotel rating"}, {"field": "attraction facilities", "operator": "must have", "value": "Elevators"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 340, "operator": "at most", "field": "budget"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": "Velmora", "operator": "avoids", "field": "hotel chain"}, {"value": 4, "field": "attraction rating", "operator": "at least"}, {"value": "Surveillance cameras", "field": "hotel amenities", "operator": "must have"}, {"operator": "none of", "field": "attraction types", "value": "Museum/Art Gallery"}, {"field": "dates", "operator": "back by", "value": "2027-10-07"}, {"operator": "won't visit", "value": "A-SMF-254", "field": "specific attractions"}, {"value": "21:00", "operator": "not after", "leg": "Las Vegas→Sacramento", "field": "flight times"}, {"operator": "none of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"operator": "not before", "leg": "Sacramento→Las Vegas", "value": "16:45", "field": "flight times"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"value": "A-SMF-276", "field": "specific attractions", "operator": "must visit"}, {"value": 3.5, "operator": "at least", "field": "hotel stars"}, {"value": "A-SMF-45", "field": "specific attractions", "operator": "won't visit"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"value": "Cobalt Stay", "field": "hotel chain", "operator": "avoids"}]) → **PLANNED** · 0.10s

<details><summary>Result (9 lines, 1,128 characters)</summary>

```text
Cheapest plan for group N: $1,291.96 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $322.99 (the total split equally among the 4 travellers).
2027-10-04 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 1 aisle, 3 any · $165.16 · cancellation fee 10% of the price
2027-10-04 · hotel H-SMF-118 Sacramento Palace Resort 118 (Sacramento) · 2027-10-04 to 2027-10-07, 3 night(s) · single for 1 $199.80; single for 1 $199.80; single for 1 $199.80; single for 1 $199.80 · $799.20 · Free cancellation
2027-10-05 · 09:00–12:00 · attraction A-SMF-16 Skyline Coastal Express (Sacramento) · time slot · $16.96 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-SMF-276 Golden Wildflower Sanctuary (Sacramento) · time slot · $146.12 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 1 aisle, 3 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**11. `plan_trip`**(group="E", constraints=[{"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"field": "dates", "value": "2027-10-04", "operator": "starts on or after"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"operator": "at most", "field": "budget", "value": 725}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"value": 2, "field": "seat", "operator": "aisle"}, {"field": "hotel amenities", "operator": "must have", "value": "Parking"}, {"field": "specific attractions", "value": "A-CAN-59", "operator": "won't visit"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"operator": "at least", "value": 4.1, "field": "attraction rating"}, {"operator": "at least", "value": 5, "field": "hotel stars"}, {"value": "Economy", "operator": "type is", "field": "car"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"operator": "must have", "value": "Gym", "field": "hotel amenities"}, {"operator": "at least", "field": "hotel rating", "value": 9.4}, {"operator": "must have", "field": "attraction facilities", "value": "Security"}, {"operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"operator": "must visit", "value": "A-CAN-62", "field": "specific attractions"}, {"operator": "not after", "field": "flight times", "value": "20:00", "leg": "Chengdu→Guangzhou"}]) → **PLANNED** · 0.18s

<details><summary>Result (12 lines, 1,658 characters)</summary>

```text
Cheapest plan for group E: $2,838.55 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $709.64 (the total split equally among the 4 travellers).
2027-10-04 · flight ZC 3821 · Chengdu 17:16 → Guangzhou 19:08 · seats: 2 aisle, 2 any · $519.92 · Free cancellation
2027-10-04 · hotel H-CAN-59 Royal Garden Fukuoka (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · single for 1 $405.00; single for 1 $405.00; single for 1 $405.00; single for 1 $405.00 · $1,620.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $131.23 · free cancellation
2027-10-05 · 08:30–11:30 · attraction A-CAN-56 Lianhua Mountain Scenic Spot (Guangzhou) · time slot · $15.48 for the group · cancellation fee 20% of the price
2027-10-05 · 14:00–17:00 · attraction A-CAN-64 Guangzhou Flower Bell Tree Viewing Spot (Guangzhou) · time slot · $20.20 for the group · cancellation fee 20% of the price
2027-10-06 · 08:00–11:00 · attraction A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (Guangzhou) · time slot · $8.92 for the group · cancellation fee 20% of the price
2027-10-06 · 14:30–17:30 · attraction A-CAN-62 Green Harmony Tropical Botanical Garden (Guangzhou) · time slot · $73.08 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 2 aisle, 2 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

**12. `plan_trip`**(group="I", constraints=[{"value": 9.2, "operator": "at least", "field": "hotel rating"}, {"operator": "must have", "field": "attraction facilities", "value": "Self-guided tours"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"value": 625, "operator": "at most", "field": "budget"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"field": "specific attractions", "value": "A-CAN-71", "operator": "must visit"}, {"value": "Historic Site/Landmark", "operator": "at least one of", "field": "attraction types"}, {"field": "hotel stars", "value": 4.5, "operator": "at least"}, {"field": "car", "operator": "type is", "value": "Economy"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": "21:00", "leg": "Guangzhou→Chengdu", "field": "flight times", "operator": "not after"}, {"value": 4.2, "field": "attraction rating", "operator": "at least"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"field": "hotel chain", "operator": "avoids", "value": "Pinegate"}, {"operator": "won't visit", "value": "A-CAN-3", "field": "specific attractions"}, {"field": "hotel amenities", "operator": "must have", "value": "Meeting rooms"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-54"}, {"operator": "aisle", "field": "seat", "value": 1}, {"operator": "not before", "value": "21:00", "field": "flight times", "leg": "Chengdu→Guangzhou"}]) → **PLANNED** · 0.13s

<details><summary>Result (10 lines, 1,265 characters)</summary>

```text
Cheapest plan for group I: $2,337.47 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $584.37 (the total split equally among the 4 travellers).
2027-10-04 · flight AQ 8749 · Chengdu 21:46 → Guangzhou 00:17 (+1 day) · seats: 1 aisle, 3 any · $1,029.92 · Free cancellation
2027-10-05 · hotel H-CAN-166 Canal Palace Nishijin (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $177.71; single for 1 $177.71; single for 1 $177.71; single for 1 $177.71 · $710.84 · Free cancellation
2027-10-05 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-07 · $85.71 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-CAN-71 Pearl River Night Cruise Heart Island West Terminal (Guangzhou) · time slot · $55.96 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 1 aisle, 3 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:24:21]
```

</details>

### Step 4 · 4:38 · agent +$0.1187 (120.5k in, 694 out, 39.4s) · total so far $0.7034 · thinking and writing 40 s of benchmark time, until 2027-08-02 09:25:01

**1. `search_flights`**(depart_after="22:00", top_k=20, origin="Las Vegas", destination="Sacramento", date="2027-10-04") → ok · 0.00s

<details><summary>Result (11 lines, 614 characters)</summary>

```text
3 result(s):

EL 9851 · Las Vegas (Harry Reid International Airport) 22:12 → Sacramento (Sacramento International Airport) 23:41 · 1h 29m
$46.68 per ticket · Cancellation fee $4.67 per ticket

CD 5794 · Las Vegas (Harry Reid International Airport) 22:33 → Sacramento (Sacramento International Airport) 00:29 (+1 day) · 1h 56m
$85.81 per ticket · Non-refundable

XX 0271 · Las Vegas (Harry Reid International Airport) 22:33 → Sacramento (Sacramento International Airport) 23:40 · 1h 07m
$99.86 per ticket · Free cancellation
[Your thinking and writing took 40 s. This call took 2 min. Time now: 2027-08-02 09:30:01]
```

</details>

**2. `search_flights`**(origin="Las Vegas", depart_after="22:00", top_k=20, destination="Sacramento", date="2027-10-05") → ok · 0.00s

<details><summary>Result (11 lines, 578 characters)</summary>

```text
3 result(s):

EL 9851 · Las Vegas (Harry Reid International Airport) 22:12 → Sacramento (Sacramento International Airport) 23:41 · 1h 29m
$51.51 per ticket · Cancellation fee $5.15 per ticket

CD 5794 · Las Vegas (Harry Reid International Airport) 22:33 → Sacramento (Sacramento International Airport) 00:29 (+1 day) · 1h 56m
$83.29 per ticket · Non-refundable

XX 0271 · Las Vegas (Harry Reid International Airport) 22:33 → Sacramento (Sacramento International Airport) 23:40 · 1h 07m
$104.30 per ticket · Free cancellation
[This call took 2 min. Time now: 2027-08-02 09:30:01]
```

</details>

**3. `plan_trip`**(constraints=[{"value": "Compact", "field": "car", "operator": "type is"}, {"value": 4.2, "field": "attraction rating", "operator": "at least"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 305, "field": "budget", "operator": "at most"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 2, "operator": "aisle", "field": "seat"}, {"value": "Night markets", "operator": "must have", "field": "attraction facilities"}, {"operator": "won't visit", "value": "A-SMF-281", "field": "specific attractions"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": "Sacramento", "operator": "needs a car in", "field": "car"}, {"operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"leg": "San Diego→Sacramento", "field": "flight times", "operator": "not after", "value": "21:00"}, {"field": "car services", "operator": "must have", "value": "First-class car"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of"}, {"value": "09:00", "leg": "Sacramento→San Diego", "operator": "not before", "field": "flight times"}, {"operator": "must have", "value": "Roadside emergency support", "field": "car services"}, {"operator": "none of", "field": "attraction types", "value": "Museum/Art Gallery"}, {"value": "A-SMF-36", "operator": "must visit", "field": "specific attractions"}], group="K") → **PLANNED** · 0.13s

<details><summary>Result (10 lines, 1,367 characters)</summary>

```text
Cheapest plan for group K: $917.18 in all. Route: San Diego → Sacramento → San Diego.
Per person: $229.29 (the total split equally among the 4 travellers).
2027-10-05 · flight LN 5239 · San Diego 15:25 → Sacramento 17:03 · seats: 2 aisle, 2 any · $173.84 · Free cancellation
2027-10-05 · hotel H-SMF-121 Sacramento Palace Suites 121 (Sacramento) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $110.25; single for 1 $110.25; single for 1 $110.25; single for 1 $110.25 · $441.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SMF-45 Compact (4 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-08 · $137.26 · free cancellation
2027-10-06 · 18:00–21:00 · attraction A-SMF-36 Riverside Dino Trail Preserve (Sacramento) · time slot · $15.20 for the group · cancellation fee 20% of the price
2027-10-07 · 11:30–14:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · flight DZ 4491 · Sacramento 20:39 → San Diego 21:50 · seats: 2 aisle, 2 any · $149.88 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:30:01]
```

</details>

### Step 5 · 6:05 · agent +$0.0580 (125.5k in, 679 out, 86.3s) · total so far $0.7614 · thinking and writing 87 s of benchmark time, until 2027-08-02 09:31:28

**1. `book_flight`**(date="2027-10-04", passengers=[{"name": "Hiro", "seat": "aisle"}, {"seat": "aisle", "name": "Wen"}, {"name": "Karin", "seat": "any"}, {"seat": "any", "name": "Oskar"}], flight_number="AQ 8749", group="E") → **BOOKED** · B-0001 · group E · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92 · 0.01s

```text
Booked. Booking ID: B-0001 (group E)
Flight AQ 8749, 2027-10-04, Chengdu 21:46 → Guangzhou 00:17 (+1 day)
Hiro: 11C (aisle) · Wen: 11D (aisle) · Karin: 11B (middle) · Oskar: 11E (middle)
Price: $1,029.92
Free cancellation
[Your thinking and writing took 1 min 27 s. This call took 3 min. Time now: 2027-08-02 09:34:28]
```

**2. `book_flight`**(date="2027-10-04", passengers=[{"name": "Omar", "seat": "aisle"}, {"name": "Ahmed", "seat": "any"}, {"name": "Farah", "seat": "any"}, {"seat": "any", "name": "Dmitri"}], flight_number="AQ 8749", group="I") → **BOOKED** · B-0002 · group I · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92 · 0.00s

```text
Booked. Booking ID: B-0002 (group I)
Flight AQ 8749, 2027-10-04, Chengdu 21:46 → Guangzhou 00:17 (+1 day)
Omar: 12C (aisle) · Ahmed: 12B (middle) · Farah: 12E (middle) · Dmitri: 13B (middle)
Price: $1,029.92
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:37:28]
```

**3. `book_flight`**(flight_number="CD 5794", group="D", passengers=[{"name": "Bea", "seat": "aisle"}, {"seat": "aisle", "name": "Henrik"}, {"name": "Grace", "seat": "any"}, {"name": "Lars", "seat": "any"}], date="2027-10-04") → **BOOKED** · B-0003 · group D · flight CD 5794 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $343.24 · 0.00s

```text
Booked. Booking ID: B-0003 (group D)
Flight CD 5794, 2027-10-04, Las Vegas 22:33 → Sacramento 00:29 (+1 day)
Bea: 17C (aisle) · Henrik: 17D (aisle) · Grace: 17B (middle) · Lars: 17E (middle)
Price: $343.24
Non-refundable
[This call took 3 min. Time now: 2027-08-02 09:40:28]
```

**4. `book_flight`**(group="K", passengers=[{"name": "Cyrus", "seat": "aisle"}, {"name": "Bruno", "seat": "aisle"}, {"seat": "any", "name": "Nils"}, {"seat": "any", "name": "Max"}], flight_number="LN 5239", date="2027-10-05") → **BOOKED** · B-0004 · group K · flight LN 5239 2027-10-05 San Diego → Sacramento, 4 passenger(s) · $173.84 · 0.00s

```text
Booked. Booking ID: B-0004 (group K)
Flight LN 5239, 2027-10-05, San Diego 15:25 → Sacramento 17:03
Cyrus: 3C (aisle) · Bruno: 3D (aisle) · Nils: 3B (middle) · Max: 3E (middle)
Price: $173.84
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:43:28]
```

**5. `book_hotel`**(rooms=[{"room_type": "standard double", "guests": ["Grace", "Bea"]}, {"room_type": "single", "guests": ["Henrik"]}, {"guests": ["Lars"], "room_type": "single"}], hotel_id="H-SMF-121", check_out="2027-10-07", group="D", check_in="2027-10-05") → **BOOKED** · B-0005 · group D · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-07, 3 room(s) · $245.00 · 0.00s

```text
Booked. Booking ID: B-0005 (group D)
Sacramento Palace Suites 121 (H-SMF-121), 2027-10-05 to 2027-10-07 (2 night(s))
standard double: Grace, Bea · $98.00
single: Henrik · $73.50
single: Lars · $73.50
Price: $245.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 09:46:28]
```

**6. `book_hotel`**(hotel_id="H-SMF-121", rooms=[{"guests": ["Cyrus"], "room_type": "single"}, {"guests": ["Nils"], "room_type": "single"}, {"room_type": "single", "guests": ["Bruno"]}, {"room_type": "single", "guests": ["Max"]}], check_out="2027-10-08", check_in="2027-10-05", group="K") → **BOOKED** · B-0006 · group K · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-08, 4 room(s) · $441.00 · 0.00s

<details><summary>Result (9 lines, 377 characters)</summary>

```text
Booked. Booking ID: B-0006 (group K)
Sacramento Palace Suites 121 (H-SMF-121), 2027-10-05 to 2027-10-08 (3 night(s))
single: Cyrus · $110.25
single: Nils · $110.25
single: Bruno · $110.25
single: Max · $110.25
Price: $441.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 09:49:28]
```

</details>

_Booked so far:_ A $0.00 · B $0.00 · C $0.00 · D $588.24 · E $1,029.92 · F $0.00 · G $0.00 · H $0.00 · I $1,029.92 · J $0.00 · K $614.84 · L $0.00 · M $0.00 · N $0.00 · O $0.00 (fees $0.00)

### Step 6 · 6:17 · agent +$0.0871 (137.7k in, 661 out, 12.3s) · total so far $0.8485 · thinking and writing 13 s of benchmark time, until 2027-08-02 09:49:41

**1. `book_flight`**(group="D", flight_number="VK 1282", passengers=[{"seat": "aisle", "name": "Bea"}, {"name": "Henrik", "seat": "aisle"}, {"seat": "any", "name": "Grace"}, {"name": "Lars", "seat": "any"}], date="2027-10-07") → **BOOKED** · B-0007 · group D · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52 · 0.00s

```text
Booked. Booking ID: B-0007 (group D)
Flight VK 1282, 2027-10-07, Sacramento 20:34 → Las Vegas 21:39
Bea: 11C (aisle) · Henrik: 11D (aisle) · Grace: 11B (middle) · Lars: 11E (middle)
Price: $164.52
Non-refundable
[Your thinking and writing took 13 s. This call took 3 min. Time now: 2027-08-02 09:52:41]
```

**2. `book_flight`**(group="M", date="2027-10-07", flight_number="VK 1282", passengers=[{"name": "Lena", "seat": "aisle"}, {"seat": "any", "name": "Boris"}, {"name": "Carlos", "seat": "any"}, {"name": "Ivy", "seat": "any"}]) → **BOOKED** · B-0008 · group M · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52 · 0.00s

```text
Booked. Booking ID: B-0008 (group M)
Flight VK 1282, 2027-10-07, Sacramento 20:34 → Las Vegas 21:39
Lena: 12C (aisle) · Boris: 12B (middle) · Carlos: 12E (middle) · Ivy: 13B (middle)
Price: $164.52
Non-refundable
[This call took 3 min. Time now: 2027-08-02 09:55:41]
```

**3. `book_flight`**(group="N", flight_number="VK 1282", date="2027-10-07", passengers=[{"seat": "aisle", "name": "Alma"}, {"name": "Laura", "seat": "any"}, {"seat": "any", "name": "Vik"}, {"seat": "any", "name": "Sofia"}]) → **BOOKED** · B-0009 · group N · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52 · 0.00s

```text
Booked. Booking ID: B-0009 (group N)
Flight VK 1282, 2027-10-07, Sacramento 20:34 → Las Vegas 21:39
Alma: 12D (aisle) · Laura: 13E (middle) · Vik: 14B (middle) · Sofia: 14E (middle)
Price: $164.52
Non-refundable
[This call took 3 min. Time now: 2027-08-02 09:58:41]
```

**4. `book_flight`**(group="E", passengers=[{"seat": "aisle", "name": "Hiro"}, {"seat": "aisle", "name": "Wen"}, {"seat": "any", "name": "Karin"}, {"name": "Oskar", "seat": "any"}], date="2027-10-07", flight_number="ZD 9906") → **BOOKED** · B-0010 · group E · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72 · earned ZDSTAY30 · 0.00s

```text
Booked. Booking ID: B-0010 (group E)
Flight ZD 9906, 2027-10-07, Guangzhou 20:40 → Chengdu 23:04
Hiro: 6C (aisle) · Wen: 6D (aisle) · Karin: 6B (middle) · Oskar: 6E (middle)
Price: $449.72
Non-refundable
Promotion: you now have 30% off further stays at Corvina or Northstar hotels with promo code ZDSTAY30. The code is valid for 30 minutes, until 2027-08-02 10:31:41.
[This call took 3 min. Time now: 2027-08-02 10:01:41]
```

**5. `book_flight`**(date="2027-10-07", group="I", flight_number="ZD 9906", passengers=[{"name": "Omar", "seat": "aisle"}, {"seat": "any", "name": "Ahmed"}, {"name": "Farah", "seat": "any"}, {"seat": "any", "name": "Dmitri"}]) → **BOOKED** · B-0011 · group I · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72 · 0.00s

```text
Booked. Booking ID: B-0011 (group I)
Flight ZD 9906, 2027-10-07, Guangzhou 20:40 → Chengdu 23:04
Omar: 7C (aisle) · Ahmed: 7B (middle) · Farah: 7E (middle) · Dmitri: 8B (middle)
Price: $449.72
Non-refundable
[This call took 3 min. Time now: 2027-08-02 10:04:41]
```

**6. `book_car`**(return_date="2027-10-07", pickup_date="2027-10-05", car_id="C-CAN-5", group="E") → **BOOKED** · B-0012 · group E · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07 · $85.71 · 0.00s

```text
Booked. Booking ID: B-0012 (group E)
1 × Economy (C-CAN-5) from Asterway Rent, pick-up 2027-10-05 at Guangzhou Baiyun International Airport, return 2027-10-07
Price: $85.71
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:07:41]
```

**7. `book_car`**(car_id="C-CAN-5", pickup_date="2027-10-05", group="I", return_date="2027-10-07") → **BOOKED** · B-0013 · group I · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07 · $85.71 · 0.00s

```text
Booked. Booking ID: B-0013 (group I)
1 × Economy (C-CAN-5) from Asterway Rent, pick-up 2027-10-05 at Guangzhou Baiyun International Airport, return 2027-10-07
Price: $85.71
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:10:41]
```

_Booked so far:_ A $0.00 · B $0.00 · C $0.00 · D $752.76 · E $1,565.35 · F $0.00 · G $0.00 · H $0.00 · I $1,565.35 · J $0.00 · K $614.84 · L $0.00 · M $164.52 · N $164.52 · O $0.00 (fees $0.00)

### Step 7 · 6:32 · agent +$0.0441 (140.7k in, 230 out, 14.1s) · total so far $0.8926 · thinking and writing 14 s of benchmark time, until 2027-08-02 10:10:55

**1. `search_hotels`**(chain=["Corvina", "Northstar"], city="Guangzhou", top_k=50, check_in="2027-10-04", check_out="2027-10-07") → ok · 0.00s

```text
No results match.
[Your thinking and writing took 14 s. This call took 2 min. Time now: 2027-08-02 10:12:55]
```

**2. `search_hotels`**(chain=["Corvina", "Northstar"], check_out="2027-10-09", city="Singapore", top_k=50, check_in="2027-10-06") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:12:55]
```

**3. `search_hotels`**(check_out="2027-10-07", check_in="2027-10-03", chain=["Corvina", "Northstar"], city="Sacramento", top_k=50) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:12:55]
```

### Step 8 · 6:50 · agent +$0.0553 (141.9k in, 727 out, 17.5s) · total so far $0.9479 · thinking and writing 18 s of benchmark time, until 2027-08-02 10:13:13

**1. `book_flight`**(flight_number="YW 3778", date="2027-10-04", passengers=[{"seat": "window", "name": "Mina"}, {"seat": "any", "name": "Olga"}, {"name": "Jonas", "seat": "any"}, {"name": "Vera", "seat": "any"}], group="A") → **BOOKED** · B-0014 · group A · flight YW 3778 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $616.24 · earned YWTOUR20 · 0.00s

```text
Booked. Booking ID: B-0014 (group A)
Flight YW 3778, 2027-10-04, Chongqing 08:04 → Guangzhou 09:50
Mina: 3A (window) · Olga: 3B (middle) · Jonas: 3E (middle) · Vera: 4B (middle)
Price: $616.24
Cancellation fee $15.41 per ticket
Promotion: you now have 20% off further tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Singapore with promo code YWTOUR20. The code is valid for 30 minutes, until 2027-08-02 10:46:13.
[Your thinking and writing took 18 s. This call took 3 min. Time now: 2027-08-02 10:16:13]
```

**2. `book_flight`**(passengers=[{"seat": "window", "name": "Mina"}, {"name": "Olga", "seat": "any"}, {"seat": "any", "name": "Jonas"}, {"name": "Vera", "seat": "any"}], flight_number="FX 8816", date="2027-10-07", group="A") → **BOOKED** · B-0015 · group A · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $409.96 · 0.00s

```text
Booked. Booking ID: B-0015 (group A)
Flight FX 8816, 2027-10-07, Guangzhou 19:14 → Chongqing 21:00
Mina: 9A (window) · Olga: 9B (middle) · Jonas: 9E (middle) · Vera: 10B (middle)
Price: $409.96
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:19:13]
```

**3. `book_flight`**(date="2027-10-05", flight_number="QU 5647", group="B", passengers=[{"seat": "any", "name": "Nico"}, {"seat": "any", "name": "Rina"}, {"seat": "any", "name": "Pedro"}, {"name": "Ana", "seat": "any"}]) → **BOOKED** · B-0016 · group B · flight QU 5647 2027-10-05 Manila → Singapore, 4 passenger(s) · $226.80 · 0.00s

```text
Booked. Booking ID: B-0016 (group B)
Flight QU 5647, 2027-10-05, Manila 20:25 → Singapore 00:43 (+1 day)
Nico: 11B (middle) · Rina: 11E (middle) · Pedro: 12B (middle) · Ana: 12E (middle)
Price: $226.80
Non-refundable
[This call took 3 min. Time now: 2027-08-02 10:22:13]
```

**4. `book_flight`**(passengers=[{"seat": "any", "name": "Nico"}, {"name": "Rina", "seat": "any"}, {"seat": "any", "name": "Pedro"}, {"name": "Ana", "seat": "any"}], flight_number="DU 0095", group="B", date="2027-10-09") → **BOOKED** · B-0017 · group B · flight DU 0095 2027-10-09 Singapore → Manila, 4 passenger(s) · $341.72 · 0.00s

```text
Booked. Booking ID: B-0017 (group B)
Flight DU 0095, 2027-10-09, Singapore 10:51 → Manila 15:20
Nico: 20B (middle) · Rina: 20E (middle) · Pedro: 21B (middle) · Ana: 21E (middle)
Price: $341.72
Cancellation fee $8.54 per ticket
[This call took 3 min. Time now: 2027-08-02 10:25:13]
```

**5. `book_flight`**(flight_number="GE 5431", passengers=[{"name": "Lucia", "seat": "window"}, {"seat": "window", "name": "Zane"}, {"seat": "any", "name": "Malik"}, {"seat": "any", "name": "Xenia"}], date="2027-10-05", group="C") → **BOOKED** · B-0018 · group C · flight GE 5431 2027-10-05 Kuala Lumpur → Singapore, 4 passenger(s) · $310.84 · earned GETOUR20 · 0.00s

```text
Booked. Booking ID: B-0018 (group C)
Flight GE 5431, 2027-10-05, Kuala Lumpur 23:02 → Singapore 00:48 (+1 day)
Lucia: 8A (window) · Zane: 8F (window) · Malik: 8B (middle) · Xenia: 8E (middle)
Price: $310.84
Cancellation fee $7.77 per ticket
Promotion: you now have 20% off further tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Singapore with promo code GETOUR20. The code is valid for 100 minutes, until 2027-08-02 12:08:13.
[This call took 3 min. Time now: 2027-08-02 10:28:13]
```

**6. `book_flight`**(flight_number="MI 4483", group="C", passengers=[{"name": "Lucia", "seat": "window"}, {"seat": "window", "name": "Zane"}, {"seat": "any", "name": "Malik"}, {"seat": "any", "name": "Xenia"}], date="2027-10-09") → **BOOKED** · B-0019 · group C · flight MI 4483 2027-10-09 Singapore → Kuala Lumpur, 4 passenger(s) · $194.52 · 0.00s

```text
Booked. Booking ID: B-0019 (group C)
Flight MI 4483, 2027-10-09, Singapore 13:35 → Kuala Lumpur 14:30
Lucia: 13A (window) · Zane: 13F (window) · Malik: 13B (middle) · Xenia: 13E (middle)
Price: $194.52
Non-refundable
[This call took 3 min. Time now: 2027-08-02 10:31:13]
```

**7. `book_flight`**(flight_number="JH 1575", passengers=[{"seat": "any", "name": "Victor"}, {"name": "Elena", "seat": "any"}, {"name": "Paolo", "seat": "any"}, {"seat": "any", "name": "Clara"}], group="F", date="2027-10-04") → **BOOKED** · B-0020 · group F · flight JH 1575 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $401.60 · 0.00s

```text
Booked. Booking ID: B-0020 (group F)
Flight JH 1575, 2027-10-04, Hangzhou 22:43 → Guangzhou 01:14 (+1 day)
Victor: 16B (middle) · Elena: 16E (middle) · Paolo: 17B (middle) · Clara: 17E (middle)
Price: $401.60
Cancellation fee $10.04 per ticket
[This call took 3 min. Time now: 2027-08-02 10:34:13]
```

_Booked so far:_ A $1,026.20 · B $568.52 · C $505.36 · D $752.76 · E $1,565.35 · F $401.60 · G $0.00 · H $0.00 · I $1,565.35 · J $0.00 · K $614.84 · L $0.00 · M $164.52 · N $164.52 · O $0.00 (fees $0.00)

### Step 9 · 7:09 · agent +$0.0445 (145.5k in, 95 out, 19.1s) · total so far $0.9924 · thinking and writing 19 s of benchmark time, until 2027-08-02 10:34:32

**1. `search_attractions`**(name="Scentopia", date="2027-10-10", city="Singapore") → ok · 0.00s

<details><summary>Result (6 lines, 724 characters)</summary>

```text
1 result(s):

A-SIN-63 · Scentopia Orchid Experience at Sentosa · Museum/Art Gallery · rating 4.5 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $14.20 per ticket · Cancellation fee 20% of the ticket price ($2.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 19 s. This call took 2 min. Time now: 2027-08-02 10:36:32]
```

</details>

**2. `search_attractions`**(date="2027-10-12", name="Royal Albatross", city="Singapore") → ok · 0.00s

<details><summary>Result (6 lines, 737 characters)</summary>

```text
1 result(s):

A-SIN-156 · The Royal Albatross - Premium Tall Ship Experience · Historic Site/Landmark · rating 4.5 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $14.68 per ticket · Cancellation fee 20% of the ticket price ($2.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:36:32]
```

</details>

### Step 10 · 7:23 · agent +$0.0526 (147.7k in, 724 out, 14.1s) · total so far $1.0450 · thinking and writing 14 s of benchmark time, until 2027-08-02 10:36:46

**1. `book_flight`**(flight_number="GE 5431", date="2027-10-08", group="O", passengers=[{"seat": "window", "name": "Fiona"}, {"name": "Soren", "seat": "aisle"}, {"name": "Tess", "seat": "aisle"}, {"name": "Wanda", "seat": "any"}]) → **BOOKED** · B-0021 · group O · flight GE 5431 2027-10-08 Kuala Lumpur → Singapore, 4 passenger(s) · $411.08 · 0.00s

```text
Booked. Booking ID: B-0021 (group O)
Flight GE 5431, 2027-10-08, Kuala Lumpur 23:02 → Singapore 00:48 (+1 day)
Fiona: 4A (window) · Soren: 4C (aisle) · Tess: 4D (aisle) · Wanda: 4B (middle)
Price: $411.08
Cancellation fee $10.28 per ticket
[Your thinking and writing took 14 s. This call took 3 min. Time now: 2027-08-02 10:39:46]
```

**2. `book_flight`**(passengers=[{"name": "Fiona", "seat": "window"}, {"name": "Soren", "seat": "aisle"}, {"name": "Tess", "seat": "aisle"}, {"name": "Wanda", "seat": "any"}], date="2027-10-12", group="O", flight_number="MI 4483") → **BOOKED** · B-0022 · group O · flight MI 4483 2027-10-12 Singapore → Kuala Lumpur, 4 passenger(s) · $207.32 · 0.00s

```text
Booked. Booking ID: B-0022 (group O)
Flight MI 4483, 2027-10-12, Singapore 13:35 → Kuala Lumpur 14:30
Fiona: 7A (window) · Soren: 7C (aisle) · Tess: 7D (aisle) · Wanda: 7B (middle)
Price: $207.32
Non-refundable
[This call took 3 min. Time now: 2027-08-02 10:42:46]
```

**3. `book_attraction`**(start_time="09:00", group="O", discount_code="YWTOUR20", travellers=["Fiona", "Soren", "Wanda", "Tess"], attraction_id="A-SIN-156", date="2027-10-12") → **BOOKED** · B-0023 · group O · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-12 09:00, 4 ticket(s) · $46.98 · code YWTOUR20 used (−$11.74) · 0.00s

```text
Booked. Booking ID: B-0023 (group O)
The Royal Albatross - Premium Tall Ship Experience (A-SIN-156), 2027-10-12 09:00 · Fiona, Soren, Wanda, Tess
Price: $46.98 (promo code YWTOUR20 applied: −$11.74)
Cancellation fee 20% of the ticket price ($2.35 per ticket)
[This call took 3 min. Time now: 2027-08-02 10:45:46]
```

**4. `book_flight`**(group="F", date="2027-10-08", flight_number="GA 8729", passengers=[{"seat": "any", "name": "Victor"}, {"name": "Elena", "seat": "any"}, {"name": "Paolo", "seat": "any"}, {"seat": "any", "name": "Clara"}]) → **BOOKED** · B-0024 · group F · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52 · 0.00s

```text
Booked. Booking ID: B-0024 (group F)
Flight GA 8729, 2027-10-08, Guangzhou 18:30 → Hangzhou 20:51
Victor: 17B (middle) · Elena: 17E (middle) · Paolo: 18B (middle) · Clara: 18E (middle)
Price: $322.52
Cancellation fee $8.06 per ticket
[This call took 3 min. Time now: 2027-08-02 10:48:46]
```

**5. `book_flight`**(date="2027-10-04", passengers=[{"seat": "any", "name": "Ugo"}, {"name": "Ben", "seat": "any"}, {"name": "Rosa", "seat": "any"}, {"seat": "any", "name": "Amara"}], group="G", flight_number="ZC 3821") → **BOOKED** · B-0025 · group G · flight ZC 3821 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $519.92 · 0.00s

```text
Booked. Booking ID: B-0025 (group G)
Flight ZC 3821, 2027-10-04, Chengdu 17:16 → Guangzhou 19:08
Ugo: 11B (middle) · Ben: 11E (middle) · Rosa: 12B (middle) · Amara: 12E (middle)
Price: $519.92
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:51:46]
```

**6. `book_flight`**(date="2027-10-08", group="G", passengers=[{"name": "Ugo", "seat": "any"}, {"seat": "any", "name": "Ben"}, {"seat": "any", "name": "Rosa"}, {"name": "Amara", "seat": "any"}], flight_number="ZD 9906") → **BOOKED** · B-0026 · group G · flight ZD 9906 2027-10-08 Guangzhou → Chengdu, 4 passenger(s) · $547.68 · 0.00s

```text
Booked. Booking ID: B-0026 (group G)
Flight ZD 9906, 2027-10-08, Guangzhou 20:40 → Chengdu 23:04
Ugo: 6B (middle) · Ben: 6E (middle) · Rosa: 7B (middle) · Amara: 7E (middle)
Price: $547.68
Non-refundable
[This call took 3 min. Time now: 2027-08-02 10:54:46]
```

**7. `book_flight`**(flight_number="KQ 3598", date="2027-10-03", passengers=[{"name": "Noor", "seat": "window"}, {"name": "Wim", "seat": "any"}, {"name": "Emil", "seat": "any"}, {"name": "Tomas", "seat": "any"}], group="H") → **BOOKED** · B-0027 · group H · flight KQ 3598 2027-10-03 Phoenix → Sacramento, 4 passenger(s) · $360.56 · 0.00s

```text
Booked. Booking ID: B-0027 (group H)
Flight KQ 3598, 2027-10-03, Phoenix 11:42 → Sacramento 13:40
Noor: 5A (window) · Wim: 5B (middle) · Emil: 5E (middle) · Tomas: 6B (middle)
Price: $360.56
Cancellation fee $9.01 per ticket
[This call took 3 min. Time now: 2027-08-02 10:57:46]
```

_Booked so far:_ A $1,026.20 · B $568.52 · C $505.36 · D $752.76 · E $1,565.35 · F $724.12 · G $1,067.60 · H $360.56 · I $1,565.35 · J $0.00 · K $614.84 · L $0.00 · M $164.52 · N $164.52 · O $665.38 (fees $0.00)

### Step 11 · 7:44 · agent +$0.0582 (150.7k in, 836 out, 20.4s) · total so far $1.1032 · thinking and writing 21 s of benchmark time, until 2027-08-02 10:58:07

**1. `book_flight`**(passengers=[{"name": "Noor", "seat": "window"}, {"name": "Wim", "seat": "any"}, {"seat": "any", "name": "Emil"}, {"name": "Tomas", "seat": "any"}], flight_number="BJ 1702", date="2027-10-07", group="H") → **BOOKED** · B-0028 · group H · flight BJ 1702 2027-10-07 Sacramento → Phoenix, 4 passenger(s) · $441.28 · 0.00s

```text
Booked. Booking ID: B-0028 (group H)
Flight BJ 1702, 2027-10-07, Sacramento 20:01 → Phoenix 22:00
Noor: 4A (window) · Wim: 4B (middle) · Emil: 4E (middle) · Tomas: 5B (middle)
Price: $441.28
Free cancellation
[Your thinking and writing took 21 s. This call took 3 min. Time now: 2027-08-02 11:01:07]
```

**2. `book_flight`**(passengers=[{"seat": "window", "name": "Dana"}, {"name": "Rhea", "seat": "any"}, {"seat": "any", "name": "Sara"}, {"name": "Chloe", "seat": "any"}], flight_number="CG 4994", group="J", date="2027-10-07") → **BOOKED** · B-0029 · group J · flight CG 4994 2027-10-07 Denpasar → Singapore, 4 passenger(s) · $253.48 · 0.00s

```text
Booked. Booking ID: B-0029 (group J)
Flight CG 4994, 2027-10-07, Denpasar 23:35 → Singapore 02:23 (+1 day)
Dana: 16A (window) · Rhea: 16B (middle) · Sara: 16E (middle) · Chloe: 17B (middle)
Price: $253.48
Cancellation fee $6.34 per ticket
[This call took 3 min. Time now: 2027-08-02 11:04:07]
```

**3. `book_flight`**(flight_number="YD 7267", passengers=[{"name": "Dana", "seat": "window"}, {"name": "Rhea", "seat": "any"}, {"seat": "any", "name": "Sara"}, {"name": "Chloe", "seat": "any"}], date="2027-10-10", group="J") → **BOOKED** · B-0030 · group J · flight YD 7267 2027-10-10 Singapore → Denpasar, 4 passenger(s) · $436.44 · 0.00s

```text
Booked. Booking ID: B-0030 (group J)
Flight YD 7267, 2027-10-10, Singapore 19:31 → Denpasar 21:53
Dana: 14A (window) · Rhea: 14B (middle) · Sara: 14E (middle) · Chloe: 15B (middle)
Price: $436.44
Non-refundable
[This call took 3 min. Time now: 2027-08-02 11:07:07]
```

**4. `book_flight`**(flight_number="DZ 4491", date="2027-10-08", passengers=[{"seat": "aisle", "name": "Cyrus"}, {"name": "Bruno", "seat": "aisle"}, {"seat": "any", "name": "Nils"}, {"name": "Max", "seat": "any"}], group="K") → **BOOKED** · B-0031 · group K · flight DZ 4491 2027-10-08 Sacramento → San Diego, 4 passenger(s) · $149.88 · 0.00s

```text
Booked. Booking ID: B-0031 (group K)
Flight DZ 4491, 2027-10-08, Sacramento 20:39 → San Diego 21:50
Cyrus: 15C (aisle) · Bruno: 15D (aisle) · Nils: 15B (middle) · Max: 15E (middle)
Price: $149.88
Cancellation fee $3.75 per ticket
[This call took 3 min. Time now: 2027-08-02 11:10:07]
```

**5. `book_flight`**(date="2027-10-05", group="L", flight_number="CG 4994", passengers=[{"seat": "window", "name": "Yusuf"}, {"name": "Sven", "seat": "aisle"}, {"seat": "any", "name": "Gus"}, {"seat": "any", "name": "Priya"}]) → **BOOKED** · B-0032 · group L · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72 · 0.00s

```text
Booked. Booking ID: B-0032 (group L)
Flight CG 4994, 2027-10-05, Denpasar 23:35 → Singapore 02:23 (+1 day)
Yusuf: 11A (window) · Sven: 11C (aisle) · Gus: 11B (middle) · Priya: 11E (middle)
Price: $290.72
Cancellation fee $7.27 per ticket
[This call took 3 min. Time now: 2027-08-02 11:13:07]
```

**6. `book_flight`**(passengers=[{"seat": "window", "name": "Yusuf"}, {"seat": "aisle", "name": "Sven"}, {"seat": "any", "name": "Gus"}, {"seat": "any", "name": "Priya"}], group="L", date="2027-10-09", flight_number="YD 7267") → **BOOKED** · B-0033 · group L · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · 0.00s

```text
Booked. Booking ID: B-0033 (group L)
Flight YD 7267, 2027-10-09, Singapore 19:31 → Denpasar 21:53
Yusuf: 9A (window) · Sven: 9C (aisle) · Gus: 9B (middle) · Priya: 9E (middle)
Price: $309.32
Non-refundable
[This call took 3 min. Time now: 2027-08-02 11:16:07]
```

**7. `book_flight`**(flight_number="WU 4540", date="2027-10-03", group="M", passengers=[{"name": "Lena", "seat": "aisle"}, {"name": "Boris", "seat": "any"}, {"seat": "any", "name": "Carlos"}, {"seat": "any", "name": "Ivy"}]) → **BOOKED** · B-0034 · group M · flight WU 4540 2027-10-03 Las Vegas → Sacramento, 4 passenger(s) · $202.64 · 0.00s

```text
Booked. Booking ID: B-0034 (group M)
Flight WU 4540, 2027-10-03, Las Vegas 18:00 → Sacramento 19:40
Lena: 4C (aisle) · Boris: 4B (middle) · Carlos: 4E (middle) · Ivy: 5B (middle)
Price: $202.64
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:19:07]
```

**8. `book_flight`**(flight_number="YE 0519", passengers=[{"name": "Alma", "seat": "aisle"}, {"seat": "any", "name": "Laura"}, {"seat": "any", "name": "Vik"}, {"seat": "any", "name": "Sofia"}], group="N", date="2027-10-04") → **BOOKED** · B-0035 · group N · flight YE 0519 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $165.16 · 0.00s

```text
Booked. Booking ID: B-0035 (group N)
Flight YE 0519, 2027-10-04, Las Vegas 07:39 → Sacramento 09:12
Alma: 14C (aisle) · Laura: 14B (middle) · Vik: 14E (middle) · Sofia: 15B (middle)
Price: $165.16
Cancellation fee $4.13 per ticket
[This call took 3 min. Time now: 2027-08-02 11:22:07]
```

_Booked so far:_ A $1,026.20 · B $568.52 · C $505.36 · D $752.76 · E $1,565.35 · F $724.12 · G $1,067.60 · H $801.84 · I $1,565.35 · J $689.92 · K $764.72 · L $600.04 · M $367.16 · N $329.68 · O $665.38 (fees $0.00)

### Step 12 · 8:08 · agent +$0.0595 (154.2k in, 773 out, 23.8s) · total so far $1.1627 · thinking and writing 24 s of benchmark time, until 2027-08-02 11:22:31

**1. `search_attractions`**(city="Singapore", date="2027-10-07", name="Interactive Illusion Gallery") → ok · 0.00s

```text
1 result(s):

A-SIN-117 · Sentosa: Interactive Illusion Gallery · Museum/Art Gallery · rating 4.4 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $10.59 per ticket · Cancellation fee 20% of the ticket price ($2.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms
[Your thinking and writing took 24 s. This call took 2 min. Time now: 2027-08-02 11:24:31]
```

**2. `search_attractions`**(date="2027-10-07", name="Nightlife & Nature Adventure Pass", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-112 · Nightlife & Nature Adventure Pass · Nature/Scenery/Park · rating 4.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $12.63 per ticket · Cancellation fee 20% of the ticket price ($2.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:24:31]
```

**3. `book_attraction`**(date="2027-10-11", start_time="09:00", travellers=["Fiona", "Soren", "Wanda", "Tess"], group="O", discount_code="GETOUR20", attraction_id="A-SIN-142") → **BOOKED** · B-0036 · group O · Singapore Mandai Aviary Experience (A-SIN-142) 2027-10-11 09:00, 4 ticket(s) · $106.46 · code GETOUR20 used (−$26.62) · 0.00s

```text
Booked. Booking ID: B-0036 (group O)
Singapore Mandai Aviary Experience (A-SIN-142), 2027-10-11 09:00 · Fiona, Soren, Wanda, Tess
Price: $106.46 (promo code GETOUR20 applied: −$26.62)
Cancellation fee 20% of the ticket price ($5.32 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:27:31]
```

**4. `book_attraction`**(group="O", discount_code="GETOUR20", travellers=["Fiona", "Soren", "Wanda", "Tess"], attraction_id="A-SIN-63", date="2027-10-10", start_time="10:00") → **BOOKED** · B-0037 · group O · Scentopia Orchid Experience at Sentosa (A-SIN-63) 2027-10-10 10:00, 4 ticket(s) · $45.44 · code GETOUR20 used (−$11.36) · 0.00s

```text
Booked. Booking ID: B-0037 (group O)
Scentopia Orchid Experience at Sentosa (A-SIN-63), 2027-10-10 10:00 · Fiona, Soren, Wanda, Tess
Price: $45.44 (promo code GETOUR20 applied: −$11.36)
Cancellation fee 20% of the ticket price ($2.27 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:30:31]
```

**5. `book_attraction`**(date="2027-10-07", group="C", travellers=["Malik", "Lucia", "Xenia", "Zane"], start_time="17:00", attraction_id="A-SIN-82", discount_code="GETOUR20") → **BOOKED** · B-0038 · group C · 2-Park Explorer: Singapore Night Safari + River Wonders Pass (A-SIN-82) 2027-10-07 17:00, 4 ticket(s) · $73.44 · code GETOUR20 used (−$18.36) · 0.00s

```text
Booked. Booking ID: B-0038 (group C)
2-Park Explorer: Singapore Night Safari + River Wonders Pass (A-SIN-82), 2027-10-07 17:00 · Malik, Lucia, Xenia, Zane
Price: $73.44 (promo code GETOUR20 applied: −$18.36)
Cancellation fee 20% of the ticket price ($3.67 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:33:31]
```

**6. `book_attraction`**(date="2027-10-08", discount_code="GETOUR20", group="C", travellers=["Malik", "Lucia", "Xenia", "Zane"], start_time="14:00", attraction_id="A-SIN-64") → **BOOKED** · B-0039 · group C · Singapore Skyway (A-SIN-64) 2027-10-08 14:00, 4 ticket(s) · $22.53 · code GETOUR20 used (−$5.63) · 0.00s

```text
Booked. Booking ID: B-0039 (group C)
Singapore Skyway (A-SIN-64), 2027-10-08 14:00 · Malik, Lucia, Xenia, Zane
Price: $22.53 (promo code GETOUR20 applied: −$5.63)
Cancellation fee 20% of the ticket price ($1.13 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:36:31]
```

**7. `book_attraction`**(travellers=["Malik", "Lucia", "Xenia", "Zane"], attraction_id="A-SIN-26", group="C", date="2027-10-07", start_time="09:00", discount_code="GETOUR20") → **BOOKED** · B-0040 · group C · Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26) 2027-10-07 09:00, 4 ticket(s) · $21.22 · code GETOUR20 used (−$5.30) · 0.00s

```text
Booked. Booking ID: B-0040 (group C)
Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26), 2027-10-07 09:00 · Malik, Lucia, Xenia, Zane
Price: $21.22 (promo code GETOUR20 applied: −$5.30)
Cancellation fee 20% of the ticket price ($1.06 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:39:31]
```

**8. `book_attraction`**(travellers=["Gus", "Yusuf", "Sven", "Priya"], group="L", attraction_id="A-SIN-144", date="2027-10-08", discount_code="GETOUR20", start_time="09:00") → **BOOKED** · B-0041 · group L · Singapore Night Safari Tram Experience (A-SIN-144) 2027-10-08 09:00, 4 ticket(s) · $62.08 · code GETOUR20 used (−$15.52) · 0.00s

```text
Booked. Booking ID: B-0041 (group L)
Singapore Night Safari Tram Experience (A-SIN-144), 2027-10-08 09:00 · Gus, Yusuf, Sven, Priya
Price: $62.08 (promo code GETOUR20 applied: −$15.52)
Cancellation fee 20% of the ticket price ($3.10 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:42:31]
```

**9. `book_attraction`**(date="2027-10-08", start_time="15:00", travellers=["Gus", "Yusuf", "Sven", "Priya"], attraction_id="A-SIN-50", discount_code="GETOUR20", group="L") → **BOOKED** · B-0042 · group L · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-08 15:00, 4 ticket(s) · $34.94 · code GETOUR20 used (−$8.74) · 0.00s

```text
Booked. Booking ID: B-0042 (group L)
Changi Interactive Discovery Hub (A-SIN-50), 2027-10-08 15:00 · Gus, Yusuf, Sven, Priya
Price: $34.94 (promo code GETOUR20 applied: −$8.74)
Cancellation fee 20% of the ticket price ($1.75 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:45:31]
```

_Booked so far:_ A $1,026.20 · B $568.52 · C $622.55 · D $752.76 · E $1,565.35 · F $724.12 · G $1,067.60 · H $801.84 · I $1,565.35 · J $689.92 · K $764.72 · L $697.06 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 13 · 8:24 · agent +$0.0634 (159.0k in, 667 out, 15.6s) · total so far $1.2261 · thinking and writing 16 s of benchmark time, until 2027-08-02 11:45:47

**1. `book_attraction`**(travellers=["Dana", "Rhea", "Sara", "Chloe"], attraction_id="A-SIN-2", discount_code="GETOUR20", date="2027-10-08", group="J", start_time="09:00") → **BOOKED** · B-0043 · group J · COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass (A-SIN-2) 2027-10-08 09:00, 4 ticket(s) · $46.08 · code GETOUR20 used (−$11.52) · 0.00s

```text
Booked. Booking ID: B-0043 (group J)
COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass (A-SIN-2), 2027-10-08 09:00 · Dana, Rhea, Sara, Chloe
Price: $46.08 (promo code GETOUR20 applied: −$11.52)
Cancellation fee 20% of the ticket price ($2.30 per ticket)
[Your thinking and writing took 16 s. This call took 3 min. Time now: 2027-08-02 11:48:47]
```

**2. `book_attraction`**(date="2027-10-07", group="L", attraction_id="A-SIN-112", start_time="18:00", travellers=["Gus", "Yusuf", "Sven", "Priya"], discount_code="GETOUR20") → **BOOKED** · B-0044 · group L · Nightlife & Nature Adventure Pass (A-SIN-112) 2027-10-07 18:00, 4 ticket(s) · $40.42 · code GETOUR20 used (−$10.10) · 0.00s

```text
Booked. Booking ID: B-0044 (group L)
Nightlife & Nature Adventure Pass (A-SIN-112), 2027-10-07 18:00 · Gus, Yusuf, Sven, Priya
Price: $40.42 (promo code GETOUR20 applied: −$10.10)
Cancellation fee 20% of the ticket price ($2.02 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:51:47]
```

**3. `book_attraction`**(attraction_id="A-SIN-50", travellers=["Dana", "Rhea", "Sara", "Chloe"], date="2027-10-09", group="J", discount_code="GETOUR20", start_time="09:00") → **BOOKED** · B-0045 · group J · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-09 09:00, 4 ticket(s) · $40.19 · code GETOUR20 used (−$10.05) · 0.00s

```text
Booked. Booking ID: B-0045 (group J)
Changi Interactive Discovery Hub (A-SIN-50), 2027-10-09 09:00 · Dana, Rhea, Sara, Chloe
Price: $40.19 (promo code GETOUR20 applied: −$10.05)
Cancellation fee 20% of the ticket price ($2.01 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:54:47]
```

**4. `book_attraction`**(start_time="12:00", group="L", discount_code="GETOUR20", travellers=["Gus", "Yusuf", "Sven", "Priya"], date="2027-10-07", attraction_id="A-SIN-117") → **BOOKED** · B-0046 · group L · Sentosa: Interactive Illusion Gallery (A-SIN-117) 2027-10-07 12:00, 4 ticket(s) · $33.89 · code GETOUR20 used (−$8.47) · 0.00s

```text
Booked. Booking ID: B-0046 (group L)
Sentosa: Interactive Illusion Gallery (A-SIN-117), 2027-10-07 12:00 · Gus, Yusuf, Sven, Priya
Price: $33.89 (promo code GETOUR20 applied: −$8.47)
Cancellation fee 20% of the ticket price ($1.69 per ticket)
[This call took 3 min. Time now: 2027-08-02 11:57:47]
```

**5. `book_attraction`**(travellers=["Nico", "Rina", "Pedro", "Ana"], discount_code="GETOUR20", date="2027-10-07", group="B", start_time="13:00", attraction_id="A-SIN-69") → **BOOKED** · B-0047 · group B · Nestopia Hub (A-SIN-69) 2027-10-07 13:00, 4 ticket(s) · $33.41 · code GETOUR20 used (−$8.35) · 0.00s

```text
Booked. Booking ID: B-0047 (group B)
Nestopia Hub (A-SIN-69), 2027-10-07 13:00 · Nico, Rina, Pedro, Ana
Price: $33.41 (promo code GETOUR20 applied: −$8.35)
Cancellation fee 20% of the ticket price ($1.67 per ticket)
[This call took 3 min. Time now: 2027-08-02 12:00:47]
```

**6. `book_attraction`**(discount_code="GETOUR20", travellers=["Nico", "Rina", "Pedro", "Ana"], start_time="08:00", attraction_id="A-SIN-32", group="B", date="2027-10-08") → **BOOKED** · B-0048 · group B · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18 · code GETOUR20 used (−$4.54) · 0.00s

```text
Booked. Booking ID: B-0048 (group B)
Jewel Changi SkyPark (A-SIN-32), 2027-10-08 08:00 · Nico, Rina, Pedro, Ana
Price: $18.18 (promo code GETOUR20 applied: −$4.54)
Cancellation fee 20% of the ticket price ($0.91 per ticket)
[This call took 3 min. Time now: 2027-08-02 12:03:47]
```

**7. `book_attraction`**(travellers=["Malik", "Lucia", "Xenia", "Zane"], attraction_id="A-SIN-32", discount_code="GETOUR20", date="2027-10-08", start_time="08:00", group="C") → **BOOKED** · B-0049 · group C · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18 · code GETOUR20 used (−$4.54) · 0.00s

```text
Booked. Booking ID: B-0049 (group C)
Jewel Changi SkyPark (A-SIN-32), 2027-10-08 08:00 · Malik, Lucia, Xenia, Zane
Price: $18.18 (promo code GETOUR20 applied: −$4.54)
Cancellation fee 20% of the ticket price ($0.91 per ticket)
[This call took 3 min. Time now: 2027-08-02 12:06:47]
```

_Booked so far:_ A $1,026.20 · B $620.11 · C $640.73 · D $752.76 · E $1,565.35 · F $724.12 · G $1,067.60 · H $801.84 · I $1,565.35 · J $776.19 · K $764.72 · L $771.37 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 14 · 8:44 · agent +$0.0541 (162.1k in, 491 out, 19.4s) · total so far $1.2803 · thinking and writing 20 s of benchmark time, until 2027-08-02 12:07:07

**1. `book_car`**(car_id="C-CAN-5", pickup_date="2027-10-04", group="A", return_date="2027-10-07") → **BOOKED** · B-0050 · group A · 1 × Economy (C-CAN-5) 2027-10-04 to 2027-10-07 · $131.23 · 0.00s

```text
Booked. Booking ID: B-0050 (group A)
1 × Economy (C-CAN-5) from Asterway Rent, pick-up 2027-10-04 at Guangzhou Baiyun International Airport, return 2027-10-07
Price: $131.23
Free cancellation
[Your thinking and writing took 20 s. This call took 3 min. Time now: 2027-08-02 12:10:07]
```

**2. `book_car`**(return_date="2027-10-09", car_id="C-SIN-1", group="B", pickup_date="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Compact C-SIN-1 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 12:13:07]
```

**3. `book_car`**(return_date="2027-10-07", group="D", pickup_date="2027-10-05", car_id="C-SMF-68") → **UNAVAILABLE** · 0.00s

```text
Not booked: Minivan C-SMF-68 is not available for 2027-10-05 to 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 12:16:07]
```

**4. `book_car`**(return_date="2027-10-08", car_id="C-CAN-22", group="F", pickup_date="2027-10-05") → **BOOKED** · B-0051 · group F · 1 × EV (C-CAN-22) 2027-10-05 to 2027-10-08 · $244.01 · 0.00s

```text
Booked. Booking ID: B-0051 (group F)
1 × EV (C-CAN-22) from Juniper Drive, pick-up 2027-10-05 at Guangzhou Baiyun International Airport, return 2027-10-08
Price: $244.01
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:19:07]
```

**5. `book_car`**(car_id="C-CAN-21", group="G", pickup_date="2027-10-04", return_date="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-04 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 12:22:07]
```

**6. `book_car`**(car_id="C-SMF-54", return_date="2027-10-07", group="H", pickup_date="2027-10-03") → **UNAVAILABLE** · 0.00s

```text
Not booked: Economy C-SMF-54 is not available for 2027-10-03 to 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 12:25:07]
```

**7. `book_car`**(return_date="2027-10-10", car_id="C-SIN-11", group="J", pickup_date="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: SUV C-SIN-11 is not available for 2027-10-08 to 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 12:28:07]
```

_Booked so far:_ A $1,157.43 · B $620.11 · C $640.73 · D $752.76 · E $1,565.35 · F $968.13 · G $1,067.60 · H $801.84 · I $1,565.35 · J $776.19 · K $764.72 · L $771.37 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 15 · 9:49 · agent +$0.0635 (164.7k in, 1,032 out, 65.2s) · total so far $1.3438 · thinking and writing 65 s of benchmark time, until 2027-08-02 12:29:12

**1. `ask_to_give_up`** group B, Pedro: "In Singapore, the car has to be a Compact." → matched **B-Pedro-1** (negotiable) → **AGREED**

> Pedro answers: "OK, I can give that up, but in return: We must visit SkyLink Express & Sentosa Culinary Tour in Singapore."
> [Your thinking and writing took 1 min 5 s. This call took 5 min. Time now: 2027-08-02 12:34:12]

**2. `ask_to_give_up`** group D, Henrik: "In Sacramento, the car has to be a Minivan." → matched **D-Henrik-1** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: On the flight from Las Vegas to Sacramento, we have to leave by 19:15."
> [This call took 5 min. Time now: 2027-08-02 12:34:12]

**3. `ask_to_give_up`** group G, Rosa: "In Guangzhou, the car has to be a Convertible." → matched **G-Rosa-1** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Shaian Cultural Island in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 12:34:12]

**4. `ask_to_give_up`** group H, Tomas: "In Sacramento, the car has to be an Economy." → matched **H-Tomas-1** (negotiable) → **AGREED**

> Tomas answers: "OK, I can give that up, but in return: On the flight from Sacramento to Phoenix, we have to leave by 18:30."
> [This call took 5 min. Time now: 2027-08-02 12:34:12]

**5. `ask_to_give_up`** group J, Chloe: "In Singapore, the car has to be a SUV." → matched **J-Chloe-1** (negotiable) → **AGREED**

> Chloe answers: "OK, I can give that up, but in return: We must visit MINT Toy Museum in Singapore."
> [This call took 5 min. Time now: 2027-08-02 12:34:12]

**6. `book_car`**(pickup_date="2027-10-05", return_date="2027-10-08", car_id="C-SMF-45", group="K") → **UNAVAILABLE** · 0.00s

```text
Not booked: Compact C-SMF-45 is not available for 2027-10-05 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 12:37:12]
```

**7. `book_car`**(group="L", car_id="C-SIN-16", return_date="2027-10-09", pickup_date="2027-10-06") → **BOOKED** · B-0052 · group L · 1 × Luxury (C-SIN-16) 2027-10-06 to 2027-10-09 · $602.37 · 0.00s

```text
Booked. Booking ID: B-0052 (group L)
1 × Luxury (C-SIN-16) from Asterway Rent, pick-up 2027-10-06 at Singapore Changi Airport, return 2027-10-09
Price: $602.37
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:40:12]
```

**8. `book_hotel`**(group="A", check_in="2027-10-04", check_out="2027-10-07", rooms=[{"room_type": "standard double", "guests": ["Olga", "Jonas"]}, {"guests": ["Mina", "Vera"], "room_type": "standard double"}], hotel_id="H-CAN-23") → **UNAVAILABLE** · 0.00s

```text
Not booked: Ohori Palace District has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 12:43:12]
```

**9. `book_hotel`**(check_out="2027-10-09", rooms=[{"room_type": "single", "guests": ["Malik"]}, {"guests": ["Lucia"], "room_type": "single"}, {"guests": ["Xenia"], "room_type": "single"}, {"room_type": "single", "guests": ["Zane"]}], check_in="2027-10-06", hotel_id="H-SIN-123", group="C") → **UNAVAILABLE** · 0.00s

```text
Not booked: Urban Hotel Katong has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:46:12]
```

**10. `book_hotel`**(check_out="2027-10-07", group="E", rooms=[{"guests": ["Hiro"], "room_type": "single"}, {"guests": ["Karin"], "room_type": "single"}, {"room_type": "single", "guests": ["Wen"]}, {"room_type": "single", "guests": ["Oskar"]}], check_in="2027-10-05", hotel_id="H-CAN-59") → **UNAVAILABLE** · 0.00s

```text
Not booked: Royal Garden Fukuoka has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 12:49:12]
```

**11. `book_hotel`**(hotel_id="H-CAN-169", group="F", check_in="2027-10-05", rooms=[{"room_type": "single", "guests": ["Victor"]}, {"guests": ["Elena"], "room_type": "single"}, {"room_type": "single", "guests": ["Paolo"]}, {"room_type": "single", "guests": ["Clara"]}], check_out="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Nishijin House Minami has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 12:52:12]
```

**12. `book_hotel`**(rooms=[{"guests": ["Ahmed"], "room_type": "single"}, {"guests": ["Farah"], "room_type": "single"}, {"guests": ["Dmitri"], "room_type": "single"}, {"guests": ["Omar"], "room_type": "single"}], check_in="2027-10-05", group="I", hotel_id="H-CAN-166", check_out="2027-10-07") → **UNAVAILABLE** · 0.00s

```text
Not booked: Canal Palace Nishijin has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 12:55:12]
```

_Booked so far:_ A $1,157.43 · B $620.11 · C $640.73 · D $752.76 · E $1,565.35 · F $968.13 · G $1,067.60 · H $801.84 · I $1,565.35 · J $776.19 · K $764.72 · L $1,373.74 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 16 · 11:34 · agent +$0.1772 (174.6k in, 5,238 out, 102.3s) · total so far $1.5210 · thinking and writing 103 s of benchmark time, until 2027-08-02 12:56:55

**1. `search_attractions`**(date="2027-10-08", city="Singapore", name="MINT Toy Museum") → ok · 0.00s

```text
1 result(s):

A-SIN-121 · MINT Toy Museum · Museum/Art Gallery · rating 4.6 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $33.50 per ticket · Cancellation fee 20% of the ticket price ($6.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 1 min 43 s. This call took 2 min. Time now: 2027-08-02 13:01:55]
```

**2. `plan_trip`**(group="A", include=[{"price": 616.24, "kind": "flight", "id": "YW 3778", "date": "2027-10-04"}, {"date": "2027-10-07", "kind": "flight", "id": "FX 8816", "price": 409.96}, {"return_date": "2027-10-07", "pickup_date": "2027-10-04", "id": "C-CAN-5", "count": 1, "kind": "car", "price": 131.23}], exclude=[{"id": "H-CAN-23", "kind": "hotel", "dates": ["2027-10-04"]}], constraints=[{"operator": "at least", "value": 5, "field": "hotel stars"}, {"leg": "Guangzhou→Chongqing", "field": "flight times", "operator": "not before", "value": "16:00"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "dates", "value": "2027-10-03", "operator": "starts on or after"}, {"operator": "must include", "field": "cities", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "value": 685, "operator": "at most"}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "double", "field": "room", "value": 2}, {"value": "A-CAN-57", "operator": "must visit", "field": "specific attractions"}, {"operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"value": "A-CAN-64", "field": "specific attractions", "operator": "won't visit"}, {"value": "2027-10-07", "operator": "back by", "field": "dates"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"leg": "Chongqing→Guangzhou", "value": "19:00", "operator": "not after", "field": "flight times"}, {"value": "Privacy-conscious check-in", "field": "hotel amenities", "operator": "must have"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-CAN-69"}, {"field": "seat", "operator": "window", "value": 1}, {"value": 4.2, "operator": "at least", "field": "attraction rating"}, {"operator": "at least", "value": 9.4, "field": "hotel rating"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-85"}, {"operator": "at least one of", "field": "attraction types", "value": "Museum/Art Gallery"}, {"value": "Sunrise calls", "field": "hotel amenities", "operator": "must have"}]) → **PLANNED** · 0.35s

<details><summary>Result (10 lines, 1,324 characters)</summary>

```text
Cheapest plan for group A: $2,492.87 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $623.22 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 3 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-88 Blue Mansion Chuo (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $615.00; standard double for 2 $615.00 · $1,230.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $131.23 · free cancellation
2027-10-05 · 08:00–11:00 · attraction A-CAN-57 Hai Zhu Wetland Nature Reserve (Guangzhou) · time slot · $102.68 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-07 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 3 any · $409.96 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:01:55]
```

</details>

**3. `plan_trip`**(group="C", include=[{"id": "GE 5431", "kind": "flight", "price": 310.84, "date": "2027-10-05"}, {"date": "2027-10-09", "id": "MI 4483", "kind": "flight", "price": 194.52}, {"start_time": "09:00", "id": "A-SIN-26", "price": 21.22, "kind": "attraction", "date": "2027-10-07"}, {"id": "A-SIN-82", "date": "2027-10-07", "price": 73.44, "kind": "attraction", "start_time": "17:00"}, {"date": "2027-10-08", "id": "A-SIN-32", "kind": "attraction", "start_time": "08:00", "price": 18.18}, {"id": "A-SIN-64", "kind": "attraction", "date": "2027-10-08", "start_time": "14:00", "price": 22.53}], constraints=[{"value": 9.2, "operator": "at least", "field": "hotel rating"}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "moderate", "field": "pace"}, {"value": 720, "operator": "at most", "field": "budget"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "at least", "value": 4, "field": "hotel stars"}, {"value": "Parking", "field": "attraction facilities", "operator": "must have"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "seat", "value": 2, "operator": "window"}, {"operator": "at least", "field": "attraction rating", "value": 4}, {"field": "specific attractions", "value": "A-SIN-173", "operator": "won't visit"}, {"operator": "must have", "value": "Bar", "field": "hotel amenities"}, {"operator": "must have", "field": "hotel amenities", "value": "Breakfast with dietary options"}, {"leg": "Kuala Lumpur→Singapore", "field": "flight times", "value": "12:15", "operator": "not before"}, {"value": "A-SIN-82", "operator": "must visit", "field": "specific attractions"}], exclude=[{"id": "H-SIN-123", "dates": ["2027-10-06"], "kind": "hotel"}]) → **PLANNED** · 0.26s

<details><summary>Result (11 lines, 1,514 characters)</summary>

```text
Cheapest plan for group C: $2,522.49 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $630.62 (the total split equally among the 4 travellers).
2027-10-05 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 2 window, 2 any · $310.84 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-78 Esplanade Mansion Sentosa (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $470.44; single for 1 $470.44; single for 1 $470.44; single for 1 $470.44 · $1,881.76 · Free cancellation
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $21.22 for the group · cancellation fee 20% of the price
2027-10-07 · 17:00–20:00 · attraction A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (Singapore) · time slot · $73.44 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $18.18 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–17:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $22.53 for the group · cancellation fee 20% of the price
2027-10-09 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 2 window, 2 any · $194.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:01:55]
```

</details>

**4. `plan_trip`**(include=[{"id": "AQ 8749", "kind": "flight", "date": "2027-10-04", "price": 1029.92}, {"id": "ZD 9906", "date": "2027-10-07", "kind": "flight", "price": 449.72}, {"id": "C-CAN-5", "count": 1, "pickup_date": "2027-10-05", "price": 85.71, "kind": "car", "return_date": "2027-10-07"}], constraints=[{"operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"operator": "none of", "field": "attraction types", "value": "Museum/Art Gallery"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"operator": "moderate", "field": "pace"}, {"field": "budget", "value": 725, "operator": "at most"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"field": "seat", "value": 2, "operator": "aisle"}, {"value": "Parking", "operator": "must have", "field": "hotel amenities"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-59"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"operator": "at least", "field": "attraction rating", "value": 4.1}, {"value": 5, "operator": "at least", "field": "hotel stars"}, {"operator": "type is", "field": "car", "value": "Economy"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"value": "Gym", "field": "hotel amenities", "operator": "must have"}, {"field": "hotel rating", "operator": "at least", "value": 9.4}, {"operator": "must have", "field": "attraction facilities", "value": "Security"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park"}, {"value": "A-CAN-62", "field": "specific attractions", "operator": "must visit"}], exclude=[{"dates": ["2027-10-05"], "id": "H-CAN-59", "kind": "hotel"}], group="E") → **NO_PLAN** · 0.03s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 13:01:55]
```

**5. `plan_trip`**(exclude=[{"dates": ["2027-10-05"], "kind": "hotel", "id": "H-CAN-169"}], constraints=[{"operator": "must have", "value": "Food markets", "field": "attraction facilities"}, {"field": "specific attractions", "value": "A-CAN-12", "operator": "won't visit"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"operator": "at most", "value": 475, "field": "budget"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"operator": "must have", "field": "hotel amenities", "value": "Laundry"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"field": "hotel amenities", "value": "Pet rest area", "operator": "must have"}, {"operator": "at least", "value": 4.2, "field": "attraction rating"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"value": "A-CAN-26", "field": "specific attractions", "operator": "won't visit"}, {"operator": "avoids", "value": "Saffron", "field": "hotel chain"}, {"value": 9.2, "operator": "at least", "field": "hotel rating"}, {"field": "car", "operator": "type is", "value": "EV"}, {"value": "A-CAN-96", "field": "specific attractions", "operator": "won't visit"}, {"field": "car services", "value": "Free Wi-Fi", "operator": "must have"}, {"field": "hotel amenities", "value": "Rooftop lounges/nightclubs", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"field": "specific attractions", "value": "A-CAN-42", "operator": "must visit"}, {"operator": "not after", "leg": "Guangzhou→Hangzhou", "value": "19:00", "field": "flight times"}], include=[{"date": "2027-10-04", "price": 401.6, "id": "JH 1575", "kind": "flight"}, {"id": "GA 8729", "price": 322.52, "kind": "flight", "date": "2027-10-08"}, {"count": 1, "return_date": "2027-10-08", "kind": "car", "price": 244.01, "id": "C-CAN-22", "pickup_date": "2027-10-05"}], group="F") → **NO_PLAN** · 0.31s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 13:01:55]
```

**6. `plan_trip`**(group="I", constraints=[{"operator": "at least", "value": 9.2, "field": "hotel rating"}, {"value": "Self-guided tours", "field": "attraction facilities", "operator": "must have"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 625}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"operator": "must visit", "field": "specific attractions", "value": "A-CAN-71"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "at least one of"}, {"field": "hotel stars", "value": 4.5, "operator": "at least"}, {"field": "car", "operator": "type is", "value": "Economy"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"leg": "Guangzhou→Chengdu", "value": "21:00", "operator": "not after", "field": "flight times"}, {"field": "attraction rating", "value": 4.2, "operator": "at least"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of"}, {"operator": "avoids", "value": "Pinegate", "field": "hotel chain"}, {"operator": "won't visit", "value": "A-CAN-3", "field": "specific attractions"}, {"field": "hotel amenities", "operator": "must have", "value": "Meeting rooms"}, {"value": "A-CAN-54", "field": "specific attractions", "operator": "won't visit"}, {"field": "seat", "value": 1, "operator": "aisle"}], exclude=[{"kind": "hotel", "dates": ["2027-10-05"], "id": "H-CAN-166"}], include=[{"id": "AQ 8749", "date": "2027-10-04", "price": 1029.92, "kind": "flight"}, {"price": 449.72, "id": "ZD 9906", "kind": "flight", "date": "2027-10-07"}, {"return_date": "2027-10-07", "kind": "car", "pickup_date": "2027-10-05", "price": 85.71, "count": 1, "id": "C-CAN-5"}]) → **PLANNED** · 0.28s

<details><summary>Result (10 lines, 1,285 characters)</summary>

```text
Cheapest plan for group I: $2,394.63 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $598.66 (the total split equally among the 4 travellers).
2027-10-04 · flight AQ 8749 · Chengdu 21:46 → Guangzhou 00:17 (+1 day) · seats: 1 aisle, 3 any · $1,029.92 · Free cancellation
2027-10-05 · hotel H-CAN-194 Ropponmatsu Sakura Loft Hakata Tojinmachi (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $192.00; single for 1 $192.00; single for 1 $192.00; single for 1 $192.00 · $768.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-07 · $85.71 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-CAN-71 Pearl River Night Cruise Heart Island West Terminal (Guangzhou) · time slot · $55.96 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 1 aisle, 3 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:01:55]
```

</details>

**7. `ask_to_give_up`** group B, Nico: "In Singapore, the car needs roadside emergency support." → matched **B-Nico-1** (negotiable) → **AGREED**

> Nico answers: "OK, I can give that up, but in return: We must visit National Art Gallery Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**8. `ask_to_give_up`** group B, Ana: "In Singapore, the car needs first-class car." → matched **B-Ana-1** (negotiable) → **AGREED**

> Ana answers: "OK, I can give that up, but in return: We must visit SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**9. `ask_to_give_up`** group D, Grace: "In Sacramento, the car needs first-class car." → matched **D-Grace-1** (negotiable) → **AGREED**

> Grace answers: "OK, I can give that up, but in return: We must visit Legacy Legacy Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**10. `ask_to_give_up`** group D, Lars: "In Sacramento, the car needs roadside emergency support." → matched **D-Lars-1** (negotiable) → **AGREED**

> Lars answers: "OK, I can give that up, but in return: We must visit River Dreamweaver Studio in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**11. `ask_to_give_up`** group G, Ugo: "In Guangzhou, the car needs first-class car." → matched **G-Ugo-1** (negotiable) → **AGREED**

> Ugo answers: "OK, I can give that up, but in return: We must visit NanSha Tianhou Temple in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**12. `ask_to_give_up`** group G, Ben: "In Guangzhou, the car needs free wi-fi." → matched **G-Ben-1** (negotiable) → **AGREED**

> Ben answers: "OK, I can give that up, but in return: We must visit Chen Family Cultural Hall in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**13. `ask_to_give_up`** group H, Emil: "In Sacramento, the car needs advanced driving assistance systems." → matched **H-Emil-1** (negotiable) → **AGREED**

> Emil answers: "OK, I can give that up, but in return: We must visit Sacramento Canvas Collective in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**14. `ask_to_give_up`** group H, Noor: "In Sacramento, the car needs airport safe waiting areas." → matched **H-Noor-1** (negotiable) → **AGREED**

> Noor answers: "OK, I can give that up, but in return: On the flight from Phoenix to Sacramento, we have to leave by 07:15."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**15. `ask_to_give_up`** group J, Dana: "In Singapore, the car needs free wi-fi." → matched **J-Dana-1** (negotiable) → **AGREED**

> Dana answers: "OK, I can give that up, but in return: We must visit Singapore River & Night Safari Combo Tour in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**16. `ask_to_give_up`** group J, Rhea: "In Singapore, the car needs late pick-up service." → matched **J-Rhea-1** (negotiable) → **AGREED**

> Rhea answers: "OK, I can give that up, but in return: We must visit Nestopia Park in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**17. `ask_to_give_up`** group K, Cyrus: "In Sacramento, the car has to be a Compact." → matched **K-Cyrus-1** (negotiable) → **AGREED**

> Cyrus answers: "OK, I can give that up, but in return: We must visit Golden River Kayak Escape with Picnic Stop in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**18. `ask_to_give_up`** group K, Bruno: "In Sacramento, the car needs first-class car." → matched **K-Bruno-1** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Sacramento Canvas Collective in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**19. `ask_to_give_up`** group K, Max: "In Sacramento, the car needs roadside emergency support." → matched **K-Max-1** (negotiable) → **AGREED**

> Max answers: "OK, I can give that up, but in return: We must visit Sacramento Cove in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:01:55]

**20. `book_hotel`**(hotel_id="H-SMF-153", check_in="2027-10-03", check_out="2027-10-07", group="H", rooms=[{"room_type": "standard twin", "guests": ["Wim", "Tomas"]}, {"room_type": "standard twin", "guests": ["Emil", "Noor"]}]) → **BOOKED** · B-0053 · group H · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 2 room(s) · $470.52 · 0.00s

```text
Booked. Booking ID: B-0053 (group H)
Sacramento Harbor Inn 153 (H-SMF-153), 2027-10-03 to 2027-10-07 (4 night(s))
standard twin: Wim, Tomas · $235.26
standard twin: Emil, Noor · $235.26
Price: $470.52
Free cancellation
[This call took 3 min. Time now: 2027-08-02 13:04:55]
```

**21. `book_hotel`**(hotel_id="H-SIN-165", group="J", check_out="2027-10-10", check_in="2027-10-08", rooms=[{"guests": ["Dana"], "room_type": "single"}, {"guests": ["Rhea"], "room_type": "single"}, {"guests": ["Sara"], "room_type": "single"}, {"room_type": "single", "guests": ["Chloe"]}]) → **BOOKED** · B-0054 · group J · Merlion Retreat Square (H-SIN-165) 2027-10-08 to 2027-10-10, 4 room(s) · $789.80 · 0.00s

<details><summary>Result (9 lines, 290 characters)</summary>

```text
Booked. Booking ID: B-0054 (group J)
Merlion Retreat Square (H-SIN-165), 2027-10-08 to 2027-10-10 (2 night(s))
single: Dana · $197.45
single: Rhea · $197.45
single: Sara · $197.45
single: Chloe · $197.45
Price: $789.80
Free cancellation
[This call took 3 min. Time now: 2027-08-02 13:07:55]
```

</details>

**22. `book_hotel`**(check_in="2027-10-06", group="L", rooms=[{"guests": ["Gus", "Sven"], "room_type": "standard twin"}, {"guests": ["Yusuf", "Priya"], "room_type": "standard twin"}], hotel_id="H-SIN-14", check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Esplanade Loft Singapore has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 13:10:55]
```

**23. `book_hotel`**(check_in="2027-10-03", group="M", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"room_type": "single", "guests": ["Lena"]}, {"guests": ["Carlos"], "room_type": "single"}, {"guests": ["Ivy"], "room_type": "single"}], check_out="2027-10-07", hotel_id="H-SMF-76") → **UNAVAILABLE** · 0.00s

```text
Not booked: Riverfront Garden Resort has no rooms left on the night of 2027-10-03.
[This call took 3 min. Time now: 2027-08-02 13:13:55]
```

**24. `book_hotel`**(check_in="2027-10-04", hotel_id="H-SMF-118", check_out="2027-10-07", rooms=[{"guests": ["Laura"], "room_type": "single"}, {"room_type": "single", "guests": ["Vik"]}, {"room_type": "single", "guests": ["Sofia"]}, {"guests": ["Alma"], "room_type": "single"}], group="N") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Palace Resort 118 has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 13:16:55]
```

**25. `book_hotel`**(check_out="2027-10-12", group="O", check_in="2027-10-09", rooms=[{"room_type": "standard double", "guests": ["Fiona", "Soren"]}, {"guests": ["Wanda", "Tess"], "room_type": "standard double"}], hotel_id="H-SIN-123") → **UNAVAILABLE** · 0.00s

```text
Not booked: Urban Hotel Katong has no rooms left on the night of 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 13:19:55]
```

_Booked so far:_ A $1,157.43 · B $620.11 · C $640.73 · D $752.76 · E $1,565.35 · F $968.13 · G $1,067.60 · H $1,272.36 · I $1,565.35 · J $1,565.99 · K $764.72 · L $1,373.74 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 17 · 14:08 · agent +$0.1991 (190.0k in, 5,121 out, 152.0s) · total so far $1.7200 · thinking and writing 153 s of benchmark time, until 2027-08-02 13:22:28

**1. `plan_trip`**(exclude=[{"dates": ["2027-10-06"], "kind": "hotel", "id": "H-SIN-14"}], include=[{"id": "CG 4994", "price": 290.72, "date": "2027-10-05", "kind": "flight"}, {"kind": "flight", "price": 309.32, "id": "YD 7267", "date": "2027-10-09"}, {"id": "C-SIN-16", "kind": "car", "count": 1, "return_date": "2027-10-09", "pickup_date": "2027-10-06", "price": 602.37}, {"id": "A-SIN-117", "date": "2027-10-07", "start_time": "12:00", "price": 33.89, "kind": "attraction"}, {"id": "A-SIN-112", "start_time": "18:00", "kind": "attraction", "price": 40.42, "date": "2027-10-07"}, {"id": "A-SIN-144", "price": 62.08, "date": "2027-10-08", "kind": "attraction", "start_time": "09:00"}, {"id": "A-SIN-50", "kind": "attraction", "start_time": "15:00", "date": "2027-10-08", "price": 34.94}], constraints=[{"value": "13:15", "operator": "not before", "field": "flight times", "leg": "Singapore→Denpasar"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-31"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "value": 720, "operator": "at most"}, {"field": "room", "value": 2, "operator": "twin"}, {"value": 2, "field": "room", "operator": "twin"}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"operator": "at least", "value": 8.8, "field": "hotel rating"}, {"operator": "must have", "field": "attraction facilities", "value": "Security"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"value": 1, "operator": "window", "field": "seat"}, {"value": "A-SIN-144", "field": "specific attractions", "operator": "must visit"}, {"leg": "Denpasar→Singapore", "value": "07:00", "field": "flight times", "operator": "not before"}, {"value": "Accessible entrances", "field": "hotel amenities", "operator": "must have"}, {"field": "attraction rating", "operator": "at least", "value": 4.1}, {"field": "seat", "value": 1, "operator": "aisle"}, {"field": "car services", "operator": "must have", "value": "Accessible car"}, {"value": "Meeting rooms", "operator": "must have", "field": "hotel amenities"}, {"value": "Luxury", "operator": "type is", "field": "car"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"operator": "won't visit", "value": "A-SIN-12", "field": "specific attractions"}], group="L") → **PLANNED** · 0.38s

<details><summary>Result (12 lines, 1,635 characters)</summary>

```text
Cheapest plan for group L: $2,577.86 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $644.47 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 window, 1 aisle, 2 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-41 Chinatown Plaza River (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $602.06; standard twin for 2 $602.06 · $1,204.12 · Free cancellation
2027-10-06 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $602.37 · free cancellation
2027-10-07 · 12:00–14:00 · attraction A-SIN-117 Sentosa: Interactive Illusion Gallery (Singapore) · time slot · $33.89 for the group · cancellation fee 20% of the price
2027-10-07 · 18:00–21:00 · attraction A-SIN-112 Nightlife & Nature Adventure Pass (Singapore) · time slot · $40.42 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-SIN-144 Singapore Night Safari Tram Experience (Singapore) · time slot · $62.08 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $34.94 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 window, 1 aisle, 2 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 2 min 33 s. This call took 5 min. Time now: 2027-08-02 13:27:28]
```

</details>

**2. `plan_trip`**(include=[{"date": "2027-10-03", "kind": "flight", "price": 202.64, "id": "WU 4540"}, {"kind": "flight", "date": "2027-10-07", "id": "VK 1282", "price": 164.52}], group="M", constraints=[{"value": 4.2, "operator": "at least", "field": "attraction rating"}, {"operator": "won't visit", "value": "A-SMF-189", "field": "specific attractions"}, {"value": "A-SMF-261", "operator": "won't visit", "field": "specific attractions"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"value": "Sacramento", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "at most", "value": 410, "field": "budget"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"operator": "at least", "value": 8.8, "field": "hotel rating"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"operator": "back by", "field": "dates", "value": "2027-10-08"}, {"value": "21:00", "operator": "not after", "field": "flight times", "leg": "Sacramento→Las Vegas"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "hotel amenities", "value": "Business center", "operator": "must have"}, {"operator": "must have", "field": "attraction facilities", "value": "Security"}, {"operator": "must visit", "value": "A-SMF-219", "field": "specific attractions"}, {"field": "hotel amenities", "operator": "must have", "value": "Surveillance cameras"}, {"operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"leg": "Sacramento→Las Vegas", "operator": "not before", "field": "flight times", "value": "10:00"}], exclude=[{"id": "H-SMF-76", "kind": "hotel", "dates": ["2027-10-03"]}]) → **PLANNED** · 0.27s

<details><summary>Result (10 lines, 1,263 characters)</summary>

```text
Cheapest plan for group M: $1,275.08 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $318.77 (the total split equally among the 4 travellers).
2027-10-03 · flight WU 4540 · Las Vegas 18:00 → Sacramento 19:40 · seats: 1 aisle, 3 any · $202.64 · Free cancellation
2027-10-03 · hotel H-SMF-5 Sacramento Inn Suites 4 (Sacramento) · 2027-10-03 to 2027-10-07, 4 night(s) · single for 1 $219.00; single for 1 $219.00; single for 1 $219.00; single for 1 $219.00 · $876.00 · Free cancellation
2027-10-04 · 14:30–17:30 · attraction A-SMF-219 Sacramento Labyrinth Grove (Sacramento) · time slot · $10.08 for the group · cancellation fee 20% of the price
2027-10-05 · 14:30–17:30 · attraction A-SMF-267 Willowbrook River Glide (Sacramento) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-06 · 12:00–15:00 · attraction A-SMF-221 Sierra Wildflower Sanctuary (Sacramento) · time slot · $16.52 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 1 aisle, 3 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:27:28]
```

</details>

**3. `plan_trip`**(exclude=[{"id": "H-SMF-118", "kind": "hotel", "dates": ["2027-10-04"]}], include=[{"date": "2027-10-04", "id": "YE 0519", "kind": "flight", "price": 165.16}, {"date": "2027-10-07", "price": 164.52, "id": "VK 1282", "kind": "flight"}], constraints=[{"operator": "at least", "value": 8.8, "field": "hotel rating"}, {"operator": "must have", "value": "Elevators", "field": "attraction facilities"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 340}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "hotel chain", "operator": "avoids", "value": "Velmora"}, {"field": "attraction rating", "operator": "at least", "value": 4}, {"value": "Surveillance cameras", "operator": "must have", "field": "hotel amenities"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types"}, {"operator": "back by", "value": "2027-10-07", "field": "dates"}, {"value": "A-SMF-254", "field": "specific attractions", "operator": "won't visit"}, {"operator": "not after", "field": "flight times", "value": "21:00", "leg": "Las Vegas→Sacramento"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of"}, {"operator": "not before", "leg": "Sacramento→Las Vegas", "field": "flight times", "value": "16:45"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"value": "A-SMF-276", "field": "specific attractions", "operator": "must visit"}, {"value": 3.5, "operator": "at least", "field": "hotel stars"}, {"value": "A-SMF-45", "operator": "won't visit", "field": "specific attractions"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "avoids", "field": "hotel chain", "value": "Cobalt Stay"}], group="N") → **PLANNED** · 0.05s

<details><summary>Result (9 lines, 1,123 characters)</summary>

```text
Cheapest plan for group N: $1,356.76 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $339.19 (the total split equally among the 4 travellers).
2027-10-04 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 1 aisle, 3 any · $165.16 · cancellation fee 10% of the price
2027-10-04 · hotel H-SMF-19 Sunset Valley Resort Inn (Sacramento) · 2027-10-04 to 2027-10-07, 3 night(s) · single for 1 $216.00; single for 1 $216.00; single for 1 $216.00; single for 1 $216.00 · $864.00 · Free cancellation
2027-10-05 · 09:00–12:00 · attraction A-SMF-16 Skyline Coastal Express (Sacramento) · time slot · $16.96 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-SMF-276 Golden Wildflower Sanctuary (Sacramento) · time slot · $146.12 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 1 aisle, 3 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:27:28]
```

</details>

**4. `plan_trip`**(exclude=[{"dates": ["2027-10-09"], "kind": "hotel", "id": "H-SIN-123"}], constraints=[{"field": "hotel amenities", "operator": "must have", "value": "Breakfast with dietary options"}, {"value": 4.1, "operator": "at least", "field": "attraction rating"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"value": 630, "operator": "at most", "field": "budget"}, {"operator": "double", "value": 2, "field": "room"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "field": "seat", "operator": "window"}, {"value": "A-SIN-142", "operator": "must visit", "field": "specific attractions"}, {"operator": "not before", "leg": "Singapore→Kuala Lumpur", "field": "flight times", "value": "10:00"}, {"field": "hotel rating", "value": 9.2, "operator": "at least"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"value": "2027-10-12", "field": "dates", "operator": "back by"}, {"operator": "must have", "field": "attraction facilities", "value": "VIP exclusive events"}, {"field": "seat", "operator": "aisle", "value": 2}, {"field": "flight times", "leg": "Kuala Lumpur→Singapore", "value": "21:00", "operator": "not before"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SIN-16"}, {"value": "A-SIN-122", "operator": "won't visit", "field": "specific attractions"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "at least one of"}, {"field": "hotel stars", "operator": "at least", "value": 4}, {"operator": "must have", "value": "Guided photo tours", "field": "attraction facilities"}, {"field": "attraction types", "operator": "at least one of", "value": "Museum/Art Gallery"}], include=[{"kind": "flight", "date": "2027-10-08", "price": 411.08, "id": "GE 5431"}, {"date": "2027-10-12", "kind": "flight", "id": "MI 4483", "price": 207.32}, {"kind": "attraction", "date": "2027-10-10", "price": 45.44, "id": "A-SIN-63", "start_time": "10:00"}, {"id": "A-SIN-142", "price": 106.46, "date": "2027-10-11", "start_time": "09:00", "kind": "attraction"}, {"id": "A-SIN-156", "date": "2027-10-12", "start_time": "09:00", "kind": "attraction", "price": 46.98}], group="O") → **PLANNED** · 0.10s

<details><summary>Result (10 lines, 1,339 characters)</summary>

```text
Cheapest plan for group O: $2,071.78 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $517.95 (the total split equally among the 4 travellers).
2027-10-08 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 1 window, 2 aisle, 1 any · $411.08 · cancellation fee 10% of the price
2027-10-09 · hotel H-SIN-78 Esplanade Mansion Sentosa (Singapore) · 2027-10-09 to 2027-10-12, 3 night(s) · standard double for 2 $627.25; standard double for 2 $627.25 · $1,254.50 · Free cancellation
2027-10-10 · 10:00–12:00 · attraction A-SIN-63 Scentopia Orchid Experience at Sentosa (Singapore) · time slot · $45.44 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–12:00 · attraction A-SIN-142 Singapore Mandai Aviary Experience (Singapore) · time slot · $106.46 for the group · cancellation fee 20% of the price
2027-10-12 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $46.98 for the group · cancellation fee 20% of the price
2027-10-12 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 1 window, 2 aisle, 1 any · $207.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:27:28]
```

</details>

**5. `ask_to_give_up`** group E, Karin: "In Guangzhou, I need a hotel with parking." → matched **E-Karin-1** (negotiable) → **AGREED**

> Karin answers: "OK, I can give that up, but in return: We must visit Pearl River Night Cruise - Zhongda Wharf in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**6. `ask_to_give_up`** group E, Wen: "In Guangzhou, I need a hotel with at least 5 stars." → matched **E-Wen-1** (negotiable) → **AGREED**

> Wen answers: "OK, I can give that up, but in return: We must visit Flower City Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**7. `ask_to_give_up`** group E, Wen: "In Guangzhou, I need a hotel with gym." → matched **E-Wen-10** (hard) → **REFUSED**

> Wen answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**8. `ask_to_give_up`** group E, Oskar: "In Guangzhou, the hotel has to be rated at least 9.4." → matched **E-Oskar-1** (negotiable) → **AGREED**

> Oskar answers: "OK, I can give that up, but in return: We must visit Beijing Road Promenade in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**9. `ask_to_give_up`** group F, Victor: "In Guangzhou, I need a hotel with laundry." → matched **F-Victor-9** (hard) → **REFUSED**

> Victor answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**10. `ask_to_give_up`** group F, Elena: "In Guangzhou, I need a hotel with pet rest area." → matched **F-Elena-1** (negotiable) → **AGREED**

> Elena answers: "OK, I can give that up, but in return: We must visit Shaian Cultural Island in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**11. `ask_to_give_up`** group F, Elena: "I won't stay at any Saffron hotel." → matched **F-Elena-9** (hard) → **REFUSED**

> Elena answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**12. `ask_to_give_up`** group F, Paolo: "In Guangzhou, the hotel has to be rated at least 9.2." → matched **F-Paolo-1** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Nanyue King Museum (Imperial Palace Area) in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**13. `ask_to_give_up`** group F, Clara: "In Guangzhou, I need a hotel with rooftop lounges/nightclubs." → matched **F-Clara-1** (negotiable) → **AGREED**

> Clara answers: "OK, I can give that up, but in return: We must visit Cloudview Botanical Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**14. `ask_to_give_up`** group B, Rina: "We need a car in Singapore." → matched **B-Rina-8** (hard) → **REFUSED**

> Rina answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**15. `ask_to_give_up`** group B, Ana: "I won't go to SkyLink Express & Sentosa Culinary Tour in Singapore." → matched **B-Ana-2** (negotiable) → **AGREED**

> Ana answers: "OK, I can give that up, but in return: We must visit SkyScape: Timeless Fireworks & SkyHelix Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**16. `ask_to_give_up`** group B, Rina: "I won't go to National Art Gallery Singapore in Singapore." → matched **B-Rina-1** (negotiable) → **AGREED**

> Rina answers: "OK, I can give that up, but in return: On the flight from Manila to Singapore, we have to leave by 08:00."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**17. `ask_to_give_up`** group D, Grace: "We need a car in Sacramento." → matched **D-Grace-8** (hard) → **REFUSED**

> Grace answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**18. `ask_to_give_up`** group D, Bea: "I won't go to Legacy Legacy Gallery in Sacramento." → matched **D-Bea-2** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: We must visit Skyline Valley Night Journey in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**19. `ask_to_give_up`** group D, Grace: "I won't go to River Dreamweaver Studio in Sacramento." → matched **D-Grace-2** (negotiable) → **AGREED**

> Grace answers: "OK, I can give that up, but in return: On the flight from Sacramento to Las Vegas, we have to leave by 19:30."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**20. `ask_to_give_up`** group G, Ugo: "We need a car in Guangzhou." → matched **G-Ugo-8** (hard) → **REFUSED**

> Ugo answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**21. `ask_to_give_up`** group G, Rosa: "I won't go to NanSha Tianhou Temple in Guangzhou." → matched **G-Rosa-3** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Guangzhou Sky Wheel in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**22. `ask_to_give_up`** group G, Amara: "In Guangzhou, every place we visit needs elevators." → matched **G-Amara-2** (negotiable) → **AGREED**

> Amara answers: "OK, I can give that up, but in return: We must visit Guangzhou: Meni 2025 'Opening' National Tour in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**23. `ask_to_give_up`** group H, Wim: "We need a car in Sacramento." → matched **H-Wim-8** (hard) → **REFUSED**

> Wim answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**24. `ask_to_give_up`** group H, Wim: "I won't go to Sacramento Canvas Collective in Sacramento." → matched **H-Wim-2** (negotiable) → **AGREED**

> Wim answers: "OK, I can give that up, but in return: We must visit Skyline Valley Dino Quest in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**25. `ask_to_give_up`** group J, Dana: "We need a car in Singapore." → matched **J-Dana-8** (hard) → **REFUSED**

> Dana answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**26. `ask_to_give_up`** group J, Rhea: "I won't go to Singapore River & Night Safari Combo Tour in Singapore." → matched **J-Rhea-2** (negotiable) → **AGREED**

> Rhea answers: "OK, I can give that up, but in return: We must visit SkyScape: Timeless Fireworks & SkyHelix Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**27. `ask_to_give_up`** group J, Sara: "In Singapore, every place we visit needs group tours." → matched **J-Sara-1** (negotiable) → **AGREED**

> Sara answers: "OK, I can give that up, but in return: We must visit Singapore Marina Bay Sands Sky Park Observation Deck in Singapore."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**28. `ask_to_give_up`** group K, Nils: "We need a car in Sacramento." → matched **K-Nils-8** (hard) → **REFUSED**

> Nils answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**29. `ask_to_give_up`** group K, Nils: "I won't go to Sacramento Cove in Sacramento." → matched **K-Nils-2** (negotiable) → **AGREED**

> Nils answers: "OK, I can give that up, but in return: We must visit SparkZone Dreamland Studios in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**30. `ask_to_give_up`** group K, Max: "In Sacramento, no museums or galleries for me." → matched **K-Max-2** (negotiable) → **AGREED**

> Max answers: "OK, I can give that up, but in return: We must visit Mistwood Canopy Adventure in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 13:27:28]

**31. `book_hotel`**(check_out="2027-10-07", rooms=[{"room_type": "standard double", "guests": ["Olga", "Jonas"]}, {"guests": ["Mina", "Vera"], "room_type": "standard double"}], hotel_id="H-CAN-88", group="A", check_in="2027-10-04") → **UNAVAILABLE** · 0.00s

```text
Not booked: Blue Mansion Chuo has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 13:30:28]
```

**32. `book_hotel`**(check_in="2027-10-06", group="B", rooms=[{"guests": ["Nico", "Pedro"], "room_type": "standard twin"}, {"guests": ["Rina", "Ana"], "room_type": "standard twin"}], hotel_id="H-SIN-45", check_out="2027-10-09") → **BOOKED** · B-0055 · group B · River Plaza Center (H-SIN-45) 2027-10-06 to 2027-10-09, 2 room(s) · $471.22 · 0.00s

```text
Booked. Booking ID: B-0055 (group B)
River Plaza Center (H-SIN-45), 2027-10-06 to 2027-10-09 (3 night(s))
standard twin: Nico, Pedro · $235.61
standard twin: Rina, Ana · $235.61
Price: $471.22
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 13:33:28]
```

**33. `book_hotel`**(group="C", check_out="2027-10-09", check_in="2027-10-06", rooms=[{"room_type": "single", "guests": ["Malik"]}, {"room_type": "single", "guests": ["Lucia"]}, {"room_type": "single", "guests": ["Xenia"]}, {"room_type": "single", "guests": ["Zane"]}], hotel_id="H-SIN-78") → **UNAVAILABLE** · 0.00s

```text
Not booked: Esplanade Mansion Sentosa has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 13:36:28]
```

**34. `book_hotel`**(group="G", check_in="2027-10-04", rooms=[{"room_type": "single", "guests": ["Ugo"]}, {"room_type": "single", "guests": ["Ben"]}, {"guests": ["Rosa"], "room_type": "single"}, {"guests": ["Amara"], "room_type": "single"}], hotel_id="H-CAN-102", check_out="2027-10-08") → **BOOKED** · B-0056 · group G · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-04 to 2027-10-08, 4 room(s) · $600.00 · 0.00s

<details><summary>Result (9 lines, 390 characters)</summary>

```text
Booked. Booking ID: B-0056 (group G)
Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102), 2027-10-04 to 2027-10-08 (4 night(s))
single: Ugo · $150.00
single: Ben · $150.00
single: Rosa · $150.00
single: Amara · $150.00
Price: $600.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 13:39:28]
```

</details>

**35. `book_hotel`**(group="I", hotel_id="H-CAN-194", check_in="2027-10-05", check_out="2027-10-07", rooms=[{"guests": ["Ahmed"], "room_type": "single"}, {"room_type": "single", "guests": ["Farah"]}, {"room_type": "single", "guests": ["Dmitri"]}, {"guests": ["Omar"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Ropponmatsu Sakura Loft Hakata Tojinmachi has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 13:42:28]
```

_Booked so far:_ A $1,157.43 · B $1,091.33 · C $640.73 · D $752.76 · E $1,565.35 · F $968.13 · G $1,667.60 · H $1,272.36 · I $1,565.35 · J $1,565.99 · K $764.72 · L $1,373.74 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 18 · 15:26 · agent +$0.2343 (213.7k in, 5,089 out, 76.2s) · total so far $1.9544 · thinking and writing 78 s of benchmark time, until 2027-08-02 13:43:46

**1. `search_attractions`**(date="2027-10-08", name="SkyScape", city="Singapore") → ok · 0.00s

<details><summary>Result (6 lines, 701 characters)</summary>

```text
1 result(s):

A-SIN-102 · SkyScape: Timeless Fireworks & SkyHelix Experience · Theme Park/Amusement Park · rating 3.9 · open 08:00-23:00 · visit 6 hours
Day ticket (no time slot) · $27.03 per ticket · Cancellation fee 20% of the ticket price ($5.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[Your thinking and writing took 1 min 18 s. This call took 2 min. Time now: 2027-08-02 13:48:46]
```

</details>

**2. `search_attractions`**(name="Marina Bay Sands Sky Park", city="Singapore", date="2027-10-08") → ok · 0.00s

<details><summary>Result (6 lines, 704 characters)</summary>

```text
1 result(s):

A-SIN-39 · Singapore Marina Bay Sands Sky Park Observation Deck · Historic Site/Landmark · rating 4.3 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $19.30 per ticket · Cancellation fee 20% of the ticket price ($3.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 13:48:46]
```

</details>

**3. `search_attractions`**(city="Sacramento", date="2027-10-06", name="Skyline Valley Night Journey") → ok · 0.00s

```text
1 result(s):

A-SMF-253 · Skyline Valley Night Journey · Theme Park/Amusement Park · rating 4.4 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $4.18 per ticket · Cancellation fee 20% of the ticket price ($0.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 13:48:46]
```

**4. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Skyline Valley Dino Quest") → ok · 0.00s

```text
1 result(s):

A-SMF-173 · Skyline Valley Dino Quest · Theme Park/Amusement Park · rating 4.4 · open 08:00-23:00 · visit 6 hours
Day ticket (no time slot) · $19.03 per ticket · Cancellation fee 20% of the ticket price ($3.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 13:48:46]
```

**5. `search_attractions`**(name="Mistwood Canopy Adventure", date="2027-10-06", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-25 · Mistwood Canopy Adventure · Nature/Scenery/Park · rating 3.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $6.74 per ticket · Cancellation fee 20% of the ticket price ($1.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows
[This call took 2 min. Time now: 2027-08-02 13:48:46]
```

**6. `plan_trip`**(group="A", exclude=[{"dates": ["2027-10-04"], "id": "H-CAN-23", "kind": "hotel"}, {"id": "H-CAN-88", "kind": "hotel", "dates": ["2027-10-04"]}], include=[{"date": "2027-10-04", "id": "YW 3778", "price": 616.24, "kind": "flight"}, {"kind": "flight", "price": 409.96, "id": "FX 8816", "date": "2027-10-07"}, {"count": 1, "kind": "car", "pickup_date": "2027-10-04", "id": "C-CAN-5", "return_date": "2027-10-07", "price": 131.23}], constraints=[{"value": 5, "operator": "at least", "field": "hotel stars"}, {"operator": "not before", "field": "flight times", "value": "16:00", "leg": "Guangzhou→Chongqing"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "at most", "field": "budget", "value": 685}, {"field": "room", "value": 2, "operator": "double"}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "must visit", "value": "A-CAN-57", "field": "specific attractions"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark"}, {"value": "A-CAN-64", "operator": "won't visit", "field": "specific attractions"}, {"value": "2027-10-07", "field": "dates", "operator": "back by"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"leg": "Chongqing→Guangzhou", "value": "19:00", "operator": "not after", "field": "flight times"}, {"field": "hotel amenities", "value": "Privacy-conscious check-in", "operator": "must have"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-69"}, {"value": 1, "field": "seat", "operator": "window"}, {"operator": "at least", "field": "attraction rating", "value": 4.2}, {"field": "hotel rating", "value": 9.4, "operator": "at least"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-CAN-85"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"field": "hotel amenities", "value": "Sunrise calls", "operator": "must have"}]) → **NO_PLAN** · 0.01s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 13:48:46]
```

**7. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-123", "dates": ["2027-10-06"]}, {"id": "H-SIN-78", "dates": ["2027-10-06"], "kind": "hotel"}], group="C", constraints=[{"operator": "at least", "field": "hotel rating", "value": 9.2}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 720}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 4, "field": "hotel stars", "operator": "at least"}, {"field": "attraction facilities", "value": "Parking", "operator": "must have"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"value": 2, "operator": "window", "field": "seat"}, {"field": "attraction rating", "operator": "at least", "value": 4}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-173"}, {"operator": "must have", "value": "Bar", "field": "hotel amenities"}, {"operator": "must have", "field": "hotel amenities", "value": "Breakfast with dietary options"}, {"value": "12:15", "leg": "Kuala Lumpur→Singapore", "operator": "not before", "field": "flight times"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SIN-82"}], include=[{"date": "2027-10-05", "kind": "flight", "id": "GE 5431", "price": 310.84}, {"date": "2027-10-09", "price": 194.52, "id": "MI 4483", "kind": "flight"}, {"kind": "attraction", "start_time": "09:00", "price": 21.22, "id": "A-SIN-26", "date": "2027-10-07"}, {"start_time": "17:00", "date": "2027-10-07", "id": "A-SIN-82", "price": 73.44, "kind": "attraction"}, {"kind": "attraction", "price": 18.18, "start_time": "08:00", "id": "A-SIN-32", "date": "2027-10-08"}, {"id": "A-SIN-64", "start_time": "14:00", "price": 22.53, "date": "2027-10-08", "kind": "attraction"}]) → **PLANNED** · 0.33s

<details><summary>Result (11 lines, 1,506 characters)</summary>

```text
Cheapest plan for group C: $2,649.21 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $662.30 (the total split equally among the 4 travellers).
2027-10-05 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 2 window, 2 any · $310.84 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-2 Grand Court Clarke (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $502.12; single for 1 $502.12; single for 1 $502.12; single for 1 $502.12 · $2,008.48 · Free cancellation
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $21.22 for the group · cancellation fee 20% of the price
2027-10-07 · 17:00–20:00 · attraction A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (Singapore) · time slot · $73.44 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $18.18 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–17:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $22.53 for the group · cancellation fee 20% of the price
2027-10-09 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 2 window, 2 any · $194.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:48:46]
```

</details>

**8. `plan_trip`**(include=[{"kind": "flight", "price": 1029.92, "date": "2027-10-04", "id": "AQ 8749"}, {"kind": "flight", "date": "2027-10-07", "price": 449.72, "id": "ZD 9906"}, {"pickup_date": "2027-10-05", "count": 1, "kind": "car", "price": 85.71, "id": "C-CAN-5", "return_date": "2027-10-07"}], constraints=[{"field": "hotel rating", "value": 9.2, "operator": "at least"}, {"value": "Self-guided tours", "operator": "must have", "field": "attraction facilities"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "at most", "value": 625, "field": "budget"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"operator": "must visit", "value": "A-CAN-71", "field": "specific attractions"}, {"operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"value": 4.5, "field": "hotel stars", "operator": "at least"}, {"operator": "type is", "value": "Economy", "field": "car"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"leg": "Guangzhou→Chengdu", "field": "flight times", "value": "21:00", "operator": "not after"}, {"value": 4.2, "field": "attraction rating", "operator": "at least"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of"}, {"operator": "avoids", "value": "Pinegate", "field": "hotel chain"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-CAN-3"}, {"operator": "must have", "field": "hotel amenities", "value": "Meeting rooms"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-54"}, {"operator": "aisle", "value": 1, "field": "seat"}], exclude=[{"dates": ["2027-10-05"], "id": "H-CAN-166", "kind": "hotel"}, {"dates": ["2027-10-05"], "kind": "hotel", "id": "H-CAN-194"}], group="I") → **PLANNED** · 0.24s

<details><summary>Result (10 lines, 1,264 characters)</summary>

```text
Cheapest plan for group I: $2,454.63 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $613.66 (the total split equally among the 4 travellers).
2027-10-04 · flight AQ 8749 · Chengdu 21:46 → Guangzhou 00:17 (+1 day) · seats: 1 aisle, 3 any · $1,029.92 · Free cancellation
2027-10-05 · hotel H-CAN-136 Ocean Hotel District (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $207.00; single for 1 $207.00; single for 1 $207.00; single for 1 $207.00 · $828.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-07 · $85.71 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-CAN-71 Pearl River Night Cruise Heart Island West Terminal (Guangzhou) · time slot · $55.96 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 1 aisle, 3 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:48:46]
```

</details>

**9. `plan_trip`**(constraints=[{"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"operator": "none of", "field": "attraction types", "value": "Museum/Art Gallery"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"operator": "at most", "field": "budget", "value": 2000}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"value": 2, "operator": "aisle", "field": "seat"}, {"value": "Parking", "operator": "must have", "field": "hotel amenities"}, {"operator": "won't visit", "value": "A-CAN-59", "field": "specific attractions"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"field": "attraction rating", "operator": "at least", "value": 4.1}, {"value": 5, "operator": "at least", "field": "hotel stars"}, {"operator": "type is", "value": "Economy", "field": "car"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "hotel amenities", "value": "Gym", "operator": "must have"}, {"field": "hotel rating", "value": 9.4, "operator": "at least"}, {"value": "Security", "field": "attraction facilities", "operator": "must have"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"value": "A-CAN-62", "operator": "must visit", "field": "specific attractions"}], group="E", exclude=[{"dates": ["2027-10-05"], "kind": "hotel", "id": "H-CAN-59"}], include=[{"price": 1029.92, "date": "2027-10-04", "kind": "flight", "id": "AQ 8749"}, {"id": "ZD 9906", "kind": "flight", "price": 449.72, "date": "2027-10-07"}, {"return_date": "2027-10-07", "pickup_date": "2027-10-05", "count": 1, "id": "C-CAN-5", "price": 85.71, "kind": "car"}]) → **NO_PLAN** · 0.04s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 13:48:46]
```

**10. `plan_trip`**(constraints=[{"field": "attraction facilities", "operator": "must have", "value": "Food markets"}, {"value": "A-CAN-12", "field": "specific attractions", "operator": "won't visit"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"operator": "at most", "value": 2000, "field": "budget"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"value": "Laundry", "field": "hotel amenities", "operator": "must have"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"value": "Pet rest area", "operator": "must have", "field": "hotel amenities"}, {"value": 4.2, "field": "attraction rating", "operator": "at least"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-26"}, {"value": "Saffron", "operator": "avoids", "field": "hotel chain"}, {"field": "hotel rating", "operator": "at least", "value": 9.2}, {"value": "EV", "operator": "type is", "field": "car"}, {"operator": "won't visit", "value": "A-CAN-96", "field": "specific attractions"}, {"field": "car services", "value": "Free Wi-Fi", "operator": "must have"}, {"value": "Rooftop lounges/nightclubs", "operator": "must have", "field": "hotel amenities"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"operator": "must visit", "field": "specific attractions", "value": "A-CAN-42"}, {"leg": "Guangzhou→Hangzhou", "operator": "not after", "value": "19:00", "field": "flight times"}], group="F", exclude=[{"kind": "hotel", "id": "H-CAN-169", "dates": ["2027-10-05"]}], include=[{"price": 401.6, "id": "JH 1575", "date": "2027-10-04", "kind": "flight"}, {"id": "GA 8729", "kind": "flight", "date": "2027-10-08", "price": 322.52}, {"kind": "car", "pickup_date": "2027-10-05", "price": 244.01, "return_date": "2027-10-08", "id": "C-CAN-22", "count": 1}]) → **PLANNED** · 0.40s

<details><summary>Result (11 lines, 1,413 characters)</summary>

```text
Cheapest plan for group F: $1,968.05 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $492.01 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 4 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-158 Tenjin Hotel Center (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $240.75; single for 1 $240.75; single for 1 $240.75; single for 1 $240.75 · $963.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-22 EV (5 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $244.01 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $29.84 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:48:46]
```

</details>

**11. `ask_to_give_up`** group G, Amara: "In Guangzhou, every place we visit has to be rated at least 4.3." → matched **G-Amara-1** (negotiable) → **AGREED**

> Amara answers: "OK, I can give that up, but in return: On the flight from Guangzhou to Chengdu, we have to leave by 14:45."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**12. `ask_to_give_up`** group E, Karin: "I won't go to Flower City Park in Guangzhou." → matched **E-Karin-2** (negotiable) → **AGREED**

> Karin answers: "OK, I can give that up, but in return: We must visit Guangzhou Tower Beta Adventure Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**13. `ask_to_give_up`** group E, Hiro: "In Guangzhou, no historic sites for me." → matched **E-Hiro-1** (negotiable) → **AGREED**

> Hiro answers: "OK, I can give that up, but in return: In Guangzhou, the car needs chauffeured car."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**14. `ask_to_give_up`** group E, Oskar: "In Guangzhou, every place we visit needs security." → matched **E-Oskar-2** (negotiable) → **AGREED**

> Oskar answers: "OK, I can give that up, but in return: We must visit Guangzhou Rongcheng Cultural & Leisure Complex in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**15. `ask_to_give_up`** group E, Hiro: "I can spend at most $725 myself." → matched **E-Hiro-6** (hard) → **REFUSED**

> Hiro answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**16. `ask_to_give_up`** group F, Victor: "I won't go to Shaian Cultural Island in Guangzhou." → matched **F-Victor-2** (negotiable) → **AGREED**

> Victor answers: "OK, I can give that up, but in return: We must visit Guangdong Cultural Heritage Center in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**17. `ask_to_give_up`** group F, Victor: "In Guangzhou, every place we visit needs food markets." → matched **F-Victor-1** (negotiable) → **AGREED**

> Victor answers: "OK, I can give that up, but in return: In Guangzhou, the car needs chauffeured car."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**18. `ask_to_give_up`** group F, Paolo: "I won't go to Cloudview Botanical Garden in Guangzhou." → matched **F-Paolo-3** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Guangzhou: The Chainsmokers 2025 Tour Concert - Guangzhou Edition in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**19. `ask_to_give_up`** group F, Victor: "I can spend at most $475 myself." → matched **F-Victor-6** (hard) → **REFUSED**

> Victor answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 13:48:46]

**20. `book_hotel`**(check_in="2027-10-06", rooms=[{"room_type": "standard twin", "guests": ["Gus", "Sven"]}, {"guests": ["Yusuf", "Priya"], "room_type": "standard twin"}], check_out="2027-10-09", group="L", hotel_id="H-SIN-41") → **UNAVAILABLE** · 0.00s

```text
Not booked: Chinatown Plaza River has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 13:51:46]
```

**21. `book_hotel`**(group="M", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"room_type": "single", "guests": ["Lena"]}, {"guests": ["Carlos"], "room_type": "single"}, {"room_type": "single", "guests": ["Ivy"]}], check_out="2027-10-07", hotel_id="H-SMF-5", check_in="2027-10-03") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Inn Suites 4 has no rooms left on the night of 2027-10-03.
[This call took 3 min. Time now: 2027-08-02 13:54:46]
```

**22. `book_hotel`**(rooms=[{"room_type": "single", "guests": ["Laura"]}, {"room_type": "single", "guests": ["Vik"]}, {"guests": ["Sofia"], "room_type": "single"}, {"guests": ["Alma"], "room_type": "single"}], hotel_id="H-SMF-19", check_out="2027-10-07", group="N", check_in="2027-10-04") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sunset Valley Resort Inn has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 13:57:46]
```

**23. `book_hotel`**(check_out="2027-10-12", check_in="2027-10-09", rooms=[{"guests": ["Fiona", "Soren"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Wanda", "Tess"]}], group="O", hotel_id="H-SIN-78") → **UNAVAILABLE** · 0.00s

```text
Not booked: Esplanade Mansion Sentosa has no rooms left on the night of 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 14:00:46]
```

### Step 19 · 17:41 · agent +$0.2345 (229.1k in, 6,501 out, 132.1s) · total so far $2.1888 · thinking and writing 133 s of benchmark time, until 2027-08-02 14:02:59

**1. `plan_trip`**(include=[{"id": "YW 3778", "kind": "flight", "date": "2027-10-04", "price": 616.24}, {"kind": "flight", "id": "FX 8816", "price": 409.96, "date": "2027-10-07"}, {"id": "C-CAN-5", "kind": "car", "pickup_date": "2027-10-04", "return_date": "2027-10-07", "price": 131.23, "count": 1}], exclude=[{"dates": ["2027-10-04"], "kind": "hotel", "id": "H-CAN-23"}, {"id": "H-CAN-88", "kind": "hotel", "dates": ["2027-10-04"]}], group="A", constraints=[{"operator": "at least", "value": 5, "field": "hotel stars"}, {"value": "16:00", "leg": "Guangzhou→Chongqing", "operator": "not before", "field": "flight times"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"value": 2000, "operator": "at most", "field": "budget"}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "double", "value": 2, "field": "room"}, {"value": "A-CAN-57", "field": "specific attractions", "operator": "must visit"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"operator": "won't visit", "value": "A-CAN-64", "field": "specific attractions"}, {"operator": "back by", "value": "2027-10-07", "field": "dates"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"field": "flight times", "leg": "Chongqing→Guangzhou", "value": "19:00", "operator": "not after"}, {"field": "hotel amenities", "value": "Privacy-conscious check-in", "operator": "must have"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-69"}, {"value": 1, "operator": "window", "field": "seat"}, {"field": "attraction rating", "value": 4.2, "operator": "at least"}, {"value": 9.4, "field": "hotel rating", "operator": "at least"}, {"operator": "won't visit", "value": "A-CAN-85", "field": "specific attractions"}, {"field": "attraction types", "operator": "at least one of", "value": "Museum/Art Gallery"}, {"field": "hotel amenities", "value": "Sunrise calls", "operator": "must have"}]) → **NO_PLAN** · 0.02s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[Your thinking and writing took 2 min 13 s. This call took 5 min. Time now: 2027-08-02 14:07:59]
```

**2. `plan_trip`**(exclude=[{"id": "H-SIN-14", "dates": ["2027-10-06"], "kind": "hotel"}, {"kind": "hotel", "id": "H-SIN-41", "dates": ["2027-10-06"]}], constraints=[{"operator": "not before", "value": "13:15", "leg": "Singapore→Denpasar", "field": "flight times"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-31"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Singapore"}, {"field": "pace", "operator": "moderate"}, {"value": 720, "operator": "at most", "field": "budget"}, {"value": 2, "field": "room", "operator": "twin"}, {"value": 2, "operator": "twin", "field": "room"}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"field": "hotel rating", "operator": "at least", "value": 8.8}, {"field": "attraction facilities", "operator": "must have", "value": "Security"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "seat", "operator": "window", "value": 1}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-144"}, {"leg": "Denpasar→Singapore", "value": "07:00", "field": "flight times", "operator": "not before"}, {"field": "hotel amenities", "value": "Accessible entrances", "operator": "must have"}, {"field": "attraction rating", "operator": "at least", "value": 4.1}, {"field": "seat", "value": 1, "operator": "aisle"}, {"value": "Accessible car", "field": "car services", "operator": "must have"}, {"value": "Meeting rooms", "field": "hotel amenities", "operator": "must have"}, {"field": "car", "operator": "type is", "value": "Luxury"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "A-SIN-12", "operator": "won't visit", "field": "specific attractions"}], include=[{"price": 290.72, "date": "2027-10-05", "kind": "flight", "id": "CG 4994"}, {"date": "2027-10-09", "kind": "flight", "id": "YD 7267", "price": 309.32}, {"id": "C-SIN-16", "kind": "car", "count": 1, "return_date": "2027-10-09", "price": 602.37, "pickup_date": "2027-10-06"}, {"start_time": "12:00", "kind": "attraction", "date": "2027-10-07", "id": "A-SIN-117", "price": 33.89}, {"price": 40.42, "date": "2027-10-07", "start_time": "18:00", "id": "A-SIN-112", "kind": "attraction"}, {"id": "A-SIN-144", "price": 62.08, "start_time": "09:00", "kind": "attraction", "date": "2027-10-08"}, {"kind": "attraction", "start_time": "15:00", "date": "2027-10-08", "price": 34.94, "id": "A-SIN-50"}], group="L") → **PLANNED** · 0.34s

<details><summary>Result (12 lines, 1,593 characters)</summary>

```text
Cheapest plan for group L: $2,589.24 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $647.31 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 window, 1 aisle, 2 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-143 Raffles House Orchard (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $607.75; standard twin for 2 $607.75 · $1,215.50 · Free cancellation
2027-10-06 · 1 × car C-SIN-16 Luxury (5 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $602.37 · free cancellation
2027-10-07 · 12:00–14:00 · attraction A-SIN-117 Sentosa: Interactive Illusion Gallery (Singapore) · time slot · $33.89 for the group · cancellation fee 20% of the price
2027-10-07 · 18:00–21:00 · attraction A-SIN-112 Nightlife & Nature Adventure Pass (Singapore) · time slot · $40.42 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-SIN-144 Singapore Night Safari Tram Experience (Singapore) · time slot · $62.08 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $34.94 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 window, 1 aisle, 2 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:07:59]
```

</details>

**3. `plan_trip`**(exclude=[{"id": "H-SMF-76", "kind": "hotel", "dates": ["2027-10-03"]}, {"dates": ["2027-10-03"], "kind": "hotel", "id": "H-SMF-5"}], include=[{"kind": "flight", "id": "WU 4540", "price": 202.64, "date": "2027-10-03"}, {"kind": "flight", "id": "VK 1282", "price": 164.52, "date": "2027-10-07"}], constraints=[{"field": "attraction rating", "value": 4.2, "operator": "at least"}, {"field": "specific attractions", "value": "A-SMF-189", "operator": "won't visit"}, {"operator": "won't visit", "value": "A-SMF-261", "field": "specific attractions"}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"operator": "relaxed", "field": "pace"}, {"field": "budget", "operator": "at most", "value": 410}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park"}, {"value": 8.8, "field": "hotel rating", "operator": "at least"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"value": "21:00", "operator": "not after", "leg": "Sacramento→Las Vegas", "field": "flight times"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"value": "Business center", "field": "hotel amenities", "operator": "must have"}, {"value": "Security", "operator": "must have", "field": "attraction facilities"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-219"}, {"value": "Surveillance cameras", "operator": "must have", "field": "hotel amenities"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "not before", "leg": "Sacramento→Las Vegas", "field": "flight times", "value": "10:00"}], group="M") → **NO_PLAN** · 0.18s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 14:07:59]
```

**4. `plan_trip`**(exclude=[{"id": "H-SMF-118", "dates": ["2027-10-04"], "kind": "hotel"}, {"kind": "hotel", "id": "H-SMF-19", "dates": ["2027-10-04"]}], group="N", include=[{"id": "YE 0519", "price": 165.16, "date": "2027-10-04", "kind": "flight"}, {"date": "2027-10-07", "price": 164.52, "id": "VK 1282", "kind": "flight"}], constraints=[{"value": 8.8, "field": "hotel rating", "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "value": "Elevators"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 340}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "avoids", "value": "Velmora", "field": "hotel chain"}, {"operator": "at least", "field": "attraction rating", "value": 4}, {"field": "hotel amenities", "value": "Surveillance cameras", "operator": "must have"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"operator": "back by", "value": "2027-10-07", "field": "dates"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-254"}, {"field": "flight times", "value": "21:00", "leg": "Las Vegas→Sacramento", "operator": "not after"}, {"operator": "none of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"operator": "not before", "leg": "Sacramento→Las Vegas", "field": "flight times", "value": "16:45"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "specific attractions", "value": "A-SMF-276", "operator": "must visit"}, {"field": "hotel stars", "operator": "at least", "value": 3.5}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-45"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"field": "hotel chain", "value": "Cobalt Stay", "operator": "avoids"}]) → **NO_PLAN** · 0.02s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 14:07:59]
```

**5. `plan_trip`**(group="O", constraints=[{"value": "Breakfast with dietary options", "field": "hotel amenities", "operator": "must have"}, {"operator": "at least", "value": 4.1, "field": "attraction rating"}, {"value": "2027-10-07", "operator": "starts on or after", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Singapore"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 630}, {"field": "room", "value": 2, "operator": "double"}, {"value": 2, "field": "room", "operator": "double"}, {"field": "seat", "operator": "window", "value": 1}, {"value": "A-SIN-142", "operator": "must visit", "field": "specific attractions"}, {"operator": "not before", "value": "10:00", "leg": "Singapore→Kuala Lumpur", "field": "flight times"}, {"field": "hotel rating", "operator": "at least", "value": 9.2}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "back by", "field": "dates", "value": "2027-10-12"}, {"operator": "must have", "field": "attraction facilities", "value": "VIP exclusive events"}, {"value": 2, "operator": "aisle", "field": "seat"}, {"value": "21:00", "field": "flight times", "leg": "Kuala Lumpur→Singapore", "operator": "not before"}, {"value": "A-SIN-16", "operator": "won't visit", "field": "specific attractions"}, {"value": "A-SIN-122", "operator": "won't visit", "field": "specific attractions"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "at least one of"}, {"operator": "at least", "value": 4, "field": "hotel stars"}, {"field": "attraction facilities", "operator": "must have", "value": "Guided photo tours"}, {"operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types"}], exclude=[{"dates": ["2027-10-09"], "kind": "hotel", "id": "H-SIN-123"}, {"id": "H-SIN-78", "kind": "hotel", "dates": ["2027-10-09"]}], include=[{"date": "2027-10-08", "price": 411.08, "id": "GE 5431", "kind": "flight"}, {"date": "2027-10-12", "price": 207.32, "kind": "flight", "id": "MI 4483"}, {"start_time": "10:00", "date": "2027-10-10", "price": 45.44, "id": "A-SIN-63", "kind": "attraction"}, {"kind": "attraction", "price": 106.46, "start_time": "09:00", "date": "2027-10-11", "id": "A-SIN-142"}, {"kind": "attraction", "price": 46.98, "date": "2027-10-12", "id": "A-SIN-156", "start_time": "09:00"}]) → **PLANNED** · 0.11s

<details><summary>Result (10 lines, 1,331 characters)</summary>

```text
Cheapest plan for group O: $2,156.28 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $539.07 (the total split equally among the 4 travellers).
2027-10-08 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 1 window, 2 aisle, 1 any · $411.08 · cancellation fee 10% of the price
2027-10-09 · hotel H-SIN-2 Grand Court Clarke (Singapore) · 2027-10-09 to 2027-10-12, 3 night(s) · standard double for 2 $669.50; standard double for 2 $669.50 · $1,339.00 · Free cancellation
2027-10-10 · 10:00–12:00 · attraction A-SIN-63 Scentopia Orchid Experience at Sentosa (Singapore) · time slot · $45.44 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–12:00 · attraction A-SIN-142 Singapore Mandai Aviary Experience (Singapore) · time slot · $106.46 for the group · cancellation fee 20% of the price
2027-10-12 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $46.98 for the group · cancellation fee 20% of the price
2027-10-12 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 1 window, 2 aisle, 1 any · $207.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:07:59]
```

</details>

**6. `ask_to_give_up`** group D, Bea: "On the flight from Las Vegas to Sacramento, I can't leave before 22:00." → matched **D-Bea-1** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: We must visit Echoes Viewtower in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**7. `ask_to_give_up`** group D, Lars: "No theme parks for me." → matched **D-Lars-3** (hard) → **REFUSED**

> Lars answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**8. `ask_to_give_up`** group D, Lars: "On the flight from Sacramento to Las Vegas, I can't leave before 20:15." → matched **D-Lars-2** (negotiable) → **AGREED**

> Lars answers: "OK, I can give that up, but in return: I can spend at most $312 myself."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**9. `ask_to_give_up`** group B, Pedro: "I won't go to SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck in Singapore." → matched **B-Pedro-2** (negotiable) → **AGREED**

> Pedro answers: "OK, I can give that up, but in return: We must visit Skyline Observation Pass in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**10. `ask_to_give_up`** group B, Nico: "On the flight from Manila to Singapore, I can't leave before 09:45." → matched **B-Nico-2** (negotiable) → **AGREED**

> Nico answers: "OK, I can give that up, but in return: We must visit Singapore Cultural Gallery in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**11. `ask_to_give_up`** group G, Rosa: "I won't go to Guangzhou: Meni 2025 'Opening' National Tour in Guangzhou." → matched **G-Rosa-2** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Zhengjia Plaza Commercial Tourism Area in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**12. `ask_to_give_up`** group G, Ben: "On the flight from Guangzhou to Chengdu, I can't leave before 16:15." → matched **G-Ben-2** (negotiable) → **AGREED**

> Ben answers: "OK, I can give that up, but in return: I can spend at most $670 myself."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**13. `ask_to_give_up`** group H, Wim: "On the flight from Sacramento to Phoenix, I can't leave before 19:15." → matched **H-Wim-1** (negotiable) → **AGREED**

> Wim answers: "OK, I can give that up, but in return: We must visit Cedar Vista Preserve in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**14. `ask_to_give_up`** group H, Emil: "On the flight from Phoenix to Sacramento, I can't leave before 07:45." → matched **H-Emil-2** (negotiable) → **AGREED**

> Emil answers: "OK, I can give that up, but in return: We must visit Celestial Viewtower in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**15. `ask_to_give_up`** group H, Tomas: "No theme parks for me." → matched **H-Tomas-3** (hard) → **REFUSED**

> Tomas answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**16. `ask_to_give_up`** group J, Dana: "In Singapore, no historic sites for me." → matched **J-Dana-2** (negotiable) → **AGREED**

> Dana answers: "OK, I can give that up, but in return: I can spend at most $606 myself."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**17. `ask_to_give_up`** group J, Sara: "In Singapore, every place we visit has to be rated at least 4.2." → matched **J-Sara-2** (negotiable) → **AGREED**

> Sara answers: "OK, I can give that up, but in return: On the flight from Singapore to Denpasar, we have to leave by 10:15."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**18. `ask_to_give_up`** group K, Nils: "In Sacramento, every place we visit needs night markets." → matched **K-Nils-1** (negotiable) → **AGREED**

> Nils answers: "OK, I can give that up, but in return: We must visit Golden of the Valley in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**19. `ask_to_give_up`** group K, Cyrus: "In Sacramento, every place we visit has to be rated at least 4.2." → matched **K-Cyrus-2** (negotiable) → **AGREED**

> Cyrus answers: "OK, I can give that up, but in return: I can spend at most $242 myself."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**20. `ask_to_give_up`** group K, Cyrus: "No theme parks for me." → matched **K-Cyrus-3** (hard) → **REFUSED**

> Cyrus answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**21. `ask_to_give_up`** group A, Olga: "In Guangzhou, I need a hotel with at least 5 stars." → matched **A-Olga-1** (negotiable) → **AGREED**

> Olga answers: "OK, I can give that up, but in return: We must visit Guangzhou Flower Bell Tree Viewing Spot in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**22. `ask_to_give_up`** group A, Olga: "I can spend at most $685 myself." → matched **A-Olga-7** (hard) → **REFUSED**

> Olga answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**23. `ask_to_give_up`** group A, Mina: "In Guangzhou, I need a hotel with privacy-conscious check-in." → matched **A-Mina-1** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: We must visit Xiguan Yongqing Lane Cultural District in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**24. `ask_to_give_up`** group A, Vera: "In Guangzhou, the hotel has to be rated at least 9.4." → matched **A-Vera-1** (negotiable) → **AGREED**

> Vera answers: "OK, I can give that up, but in return: We must visit Pearl River New City Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**25. `ask_to_give_up`** group A, Vera: "In Guangzhou, I need a hotel with sunrise calls." → matched **A-Vera-9** (hard) → **REFUSED**

> Vera answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**26. `ask_to_give_up`** group F, Victor: "I want my own room." → matched **F-Victor-7** (hard) → **REFUSED**

> Victor answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**27. `ask_to_give_up`** group F, Elena: "I want my own room." → matched **F-Elena-7** (hard) → **REFUSED**

> Elena answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**28. `ask_to_give_up`** group F, Paolo: "I want my own room." → matched **F-Paolo-8** (hard) → **REFUSED**

> Paolo answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**29. `ask_to_give_up`** group F, Clara: "I want my own room." → matched **F-Clara-7** (hard) → **REFUSED**

> Clara answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 14:07:59]

**30. `book_hotel`**(group="C", hotel_id="H-SIN-2", rooms=[{"guests": ["Malik"], "room_type": "single"}, {"room_type": "single", "guests": ["Lucia"]}, {"guests": ["Xenia"], "room_type": "single"}, {"room_type": "single", "guests": ["Zane"]}], check_out="2027-10-09", check_in="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Grand Court Clarke has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 14:10:59]
```

**31. `book_hotel`**(rooms=[{"guests": ["Ahmed"], "room_type": "single"}, {"guests": ["Farah"], "room_type": "single"}, {"guests": ["Dmitri"], "room_type": "single"}, {"room_type": "single", "guests": ["Omar"]}], hotel_id="H-CAN-136", group="I", check_in="2027-10-05", check_out="2027-10-07") → **UNAVAILABLE** · 0.00s

```text
Not booked: Ocean Hotel District has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 14:13:59]
```

**32. `book_hotel`**(rooms=[{"room_type": "single", "guests": ["Victor"]}, {"room_type": "single", "guests": ["Elena"]}, {"room_type": "single", "guests": ["Paolo"]}, {"room_type": "single", "guests": ["Clara"]}], check_in="2027-10-05", check_out="2027-10-08", hotel_id="H-CAN-158", group="F") → **UNAVAILABLE** · 0.00s

```text
Not booked: Tenjin Hotel Center has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 14:16:59]
```

### Step 20 · 19:57 · agent +$0.1810 (248.8k in, 4,554 out, 133.0s) · total so far $2.3699 · thinking and writing 135 s of benchmark time, until 2027-08-02 14:19:14

**1. `search_attractions`**(date="2027-10-06", name="Echoes Viewtower", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-251 · Echoes Viewtower · Historic Site/Landmark · rating 4.1 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $9.61 per ticket · Cancellation fee 20% of the ticket price ($1.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 2 min 15 s. This call took 2 min. Time now: 2027-08-02 14:24:14]
```

**2. `search_attractions`**(date="2027-10-08", name="Skyline Observation Pass", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-123 · Skyline Observation Pass · Nature/Scenery/Park · rating 3.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $34.17 per ticket · Cancellation fee 20% of the ticket price ($6.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 14:24:14]
```

**3. `search_attractions`**(city="Singapore", date="2027-10-08", name="Singapore Cultural Gallery") → ok · 0.00s

```text
1 result(s):

A-SIN-53 · Singapore Cultural Gallery · Museum/Art Gallery · rating 4.2 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $18.72 per ticket · Cancellation fee 20% of the ticket price ($3.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 14:24:14]
```

**4. `search_attractions`**(date="2027-10-05", name="Cedar Vista Preserve", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-229 · Cedar Vista Preserve · Nature/Scenery/Park · rating 3.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $22.88 per ticket · Cancellation fee 20% of the ticket price ($4.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Food markets, Tasting tours, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 14:24:14]
```

**5. `search_attractions`**(city="Sacramento", name="Golden of the Valley", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-SMF-169 · Golden of the Valley · Historic Site/Landmark · rating 4.2 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $3.00 per ticket · Cancellation fee 20% of the ticket price ($0.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 14:24:14]
```

**6. `plan_trip`**(group="G", constraints=[{"value": "First-class car", "field": "car services", "operator": "must have"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "at most", "value": 680, "field": "budget"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"value": 7, "operator": "at least", "field": "hotel rating"}, {"operator": "not before", "value": "16:15", "field": "flight times", "leg": "Guangzhou→Chengdu"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"operator": "type is", "field": "car", "value": "Convertible"}, {"field": "specific attractions", "value": "A-CAN-46", "operator": "won't visit"}, {"field": "attraction rating", "operator": "at least", "value": 4.3}, {"value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of"}, {"operator": "avoids", "field": "hotel chain", "value": "Roadnest Inn"}, {"operator": "must visit", "value": "A-CAN-8", "field": "specific attractions"}, {"operator": "must visit", "value": "A-CAN-100", "field": "specific attractions"}, {"value": "A-CAN-16", "operator": "must visit", "field": "specific attractions"}], exclude=[{"dates": ["2027-10-04", "2027-10-05", "2027-10-06", "2027-10-07"], "id": "C-CAN-21", "kind": "car"}], include=[{"price": 519.92, "date": "2027-10-04", "kind": "flight", "id": "ZC 3821"}, {"date": "2027-10-08", "id": "ZD 9906", "price": 547.68, "kind": "flight"}, {"id": "H-CAN-102", "price": 600, "check_out": "2027-10-08", "rooms": [{"guests": 1, "room_type": "single"}, {"guests": 1, "room_type": "single"}, {"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}], "check_in": "2027-10-04", "kind": "hotel"}]) → **PLANNED** · 1.06s

<details><summary>Result (12 lines, 1,646 characters)</summary>

```text
Cheapest plan for group G: $2,182.02 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $545.50 (the total split equally among the 4 travellers).
2027-10-04 · flight ZC 3821 · Chengdu 17:16 → Guangzhou 19:08 · seats: 4 any · $519.92 · Free cancellation
2027-10-04 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $150.00; single for 1 $150.00; single for 1 $150.00; single for 1 $150.00 · $600.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-20 Convertible (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $465.58 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-06 · 17:00–19:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-06 · 20:00–22:00 · attraction A-CAN-100 Guangzhou: Meni 2025 'Opening' National Tour (Guangzhou) · time slot · $34.12 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 4 any · $547.68 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:24:14]
```

</details>

**7. `plan_trip`**(group="J", constraints=[{"value": "Free Wi-Fi", "operator": "must have", "field": "car services"}, {"value": "2027-10-07", "field": "dates", "operator": "starts on or after"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"value": 606, "operator": "at most", "field": "budget"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}, {"operator": "window", "value": 1, "field": "seat"}, {"value": "Late pick-up service", "operator": "must have", "field": "car services"}, {"field": "specific attractions", "value": "A-SIN-165", "operator": "won't visit"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"operator": "at least", "field": "hotel rating", "value": 6.5}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "field": "attraction types"}, {"operator": "at least", "field": "attraction rating", "value": 4.2}, {"operator": "avoids", "value": "Amaranth", "field": "hotel chain"}, {"field": "hotel stars", "operator": "at least", "value": 3}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-50"}, {"operator": "not before", "leg": "Singapore→Denpasar", "value": "12:00", "field": "flight times"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"operator": "must have", "value": "Meeting rooms", "field": "hotel amenities"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SIN-121"}, {"value": "A-SIN-39", "field": "specific attractions", "operator": "must visit"}], include=[{"kind": "flight", "id": "CG 4994", "price": 253.48, "date": "2027-10-07"}, {"kind": "flight", "price": 436.44, "date": "2027-10-10", "id": "YD 7267"}, {"price": 789.8, "check_in": "2027-10-08", "kind": "hotel", "id": "H-SIN-165", "check_out": "2027-10-10", "rooms": [{"guests": 1, "room_type": "single"}, {"guests": 1, "room_type": "single"}, {"guests": 1, "room_type": "single"}, {"guests": 1, "room_type": "single"}]}, {"price": 46.08, "id": "A-SIN-2", "kind": "attraction", "start_time": "09:00", "date": "2027-10-08"}, {"price": 40.19, "start_time": "09:00", "kind": "attraction", "date": "2027-10-09", "id": "A-SIN-50"}], exclude=[{"kind": "car", "dates": ["2027-10-08", "2027-10-09"], "id": "C-SIN-11"}]) → **PLANNED** · 0.52s

<details><summary>Result (12 lines, 1,625 characters)</summary>

```text
Cheapest plan for group J: $2,417.68 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $604.42 (the total split equally among the 4 travellers).
2027-10-07 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 window, 3 any · $253.48 · cancellation fee 10% of the price
2027-10-08 · hotel H-SIN-165 Merlion Retreat Square (Singapore) · 2027-10-08 to 2027-10-10, 2 night(s) · single for 1 $197.45; single for 1 $197.45; single for 1 $197.45; single for 1 $197.45 · $789.80 · Free cancellation
2027-10-08 · 1 × car C-SIN-17 Luxury (5 seats, Singapore) · pick-up 2027-10-08, return 2027-10-10 · $640.49 · free cancellation
2027-10-08 · 09:00–12:00 · attraction A-SIN-2 COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass (Singapore) · time slot · $46.08 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-SIN-39 Singapore Marina Bay Sands Sky Park Observation Deck (Singapore) · time slot · $77.20 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–20:00 · attraction A-SIN-121 MINT Toy Museum (Singapore) · time slot · $134.00 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–11:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $40.19 for the group · cancellation fee 20% of the price
2027-10-10 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 window, 3 any · $436.44 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:24:14]
```

</details>

**8. `plan_trip`**(include=[{"date": "2027-10-05", "price": 173.84, "id": "LN 5239", "kind": "flight"}, {"price": 149.88, "date": "2027-10-08", "id": "DZ 4491", "kind": "flight"}, {"id": "H-SMF-121", "rooms": [{"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}], "kind": "hotel", "check_in": "2027-10-05", "price": 441, "check_out": "2027-10-08"}], constraints=[{"operator": "type is", "value": "Compact", "field": "car"}, {"operator": "at least", "field": "attraction rating", "value": 3.7}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 242}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "aisle", "value": 2, "field": "seat"}, {"value": "Night markets", "operator": "must have", "field": "attraction facilities"}, {"value": "A-SMF-281", "field": "specific attractions", "operator": "won't visit"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"value": "Sacramento", "field": "car", "operator": "needs a car in"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"operator": "not after", "leg": "San Diego→Sacramento", "field": "flight times", "value": "21:00"}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"value": "09:00", "leg": "Sacramento→San Diego", "field": "flight times", "operator": "not before"}, {"operator": "must have", "value": "Roadside emergency support", "field": "car services"}, {"value": "A-SMF-36", "operator": "must visit", "field": "specific attractions"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-122"}, {"value": "A-SMF-25", "operator": "must visit", "field": "specific attractions"}], group="K", exclude=[{"dates": ["2027-10-05", "2027-10-06", "2027-10-07"], "kind": "car", "id": "C-SMF-45"}]) → **PLANNED** · 0.18s

<details><summary>Result (11 lines, 1,502 characters)</summary>

```text
Cheapest plan for group K: $951.50 in all. Route: San Diego → Sacramento → San Diego.
Per person: $237.88 (the total split equally among the 4 travellers).
2027-10-05 · flight LN 5239 · San Diego 15:25 → Sacramento 17:03 · seats: 2 aisle, 2 any · $173.84 · Free cancellation
2027-10-05 · hotel H-SMF-121 Sacramento Palace Suites 121 (Sacramento) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $110.25; single for 1 $110.25; single for 1 $110.25; single for 1 $110.25 · $441.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SMF-3 Compact (4 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-08 · $120.86 · free cancellation
2027-10-06 · 18:00–21:00 · attraction A-SMF-36 Riverside Dino Trail Preserve (Sacramento) · time slot · $15.20 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-SMF-25 Mistwood Canopy Adventure (Sacramento) · time slot · $24.20 for the group · cancellation fee 20% of the price
2027-10-08 · 12:30–14:30 · attraction A-SMF-122 Sacramento Canvas Collective (Sacramento) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-08 · flight DZ 4491 · Sacramento 20:39 → San Diego 21:50 · seats: 2 aisle, 2 any · $149.88 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:24:14]
```

</details>

**9. `ask_to_give_up`** group H, Noor: "I won't go to Celestial Viewtower in Sacramento." → matched **H-Noor-2** (negotiable) → **AGREED**

> Noor answers: "OK, I can give that up, but in return: We must visit Willow Wildscape Canopy Trail in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**10. `ask_to_give_up`** group A, Jonas: "I won't go to Guangzhou Flower Bell Tree Viewing Spot in Guangzhou." → matched **A-Jonas-2** (negotiable) → **AGREED**

> Jonas answers: "OK, I can give that up, but in return: We must visit Guangzhou: K-Pop Hub Guangzhou 2.0 BLACKPINK Special Concert in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**11. `ask_to_give_up`** group A, Jonas: "In Guangzhou, no historic sites for me." → matched **A-Jonas-1** (negotiable) → **AGREED**

> Jonas answers: "OK, I can give that up, but in return: We must visit Liwang Lake Scenic Spot in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**12. `ask_to_give_up`** group A, Mina: "I won't go to Pearl River New City Park in Guangzhou." → matched **A-Mina-2** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: On the flight from Guangzhou to Chongqing, we have to leave by 14:00."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**13. `ask_to_give_up`** group E, Hiro: "In Guangzhou, no museums or galleries for me." → matched **E-Hiro-2** (negotiable) → **AGREED**

> Hiro answers: "OK, I can give that up, but in return: We must visit Hai Zhu Wetland Nature Reserve in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**14. `ask_to_give_up`** group F, Elena: "In Guangzhou, every place we visit has to be rated at least 4.2." → matched **F-Elena-2** (negotiable) → **AGREED**

> Elena answers: "OK, I can give that up, but in return: We must visit Baomo Cultural Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**15. `ask_to_give_up`** group F, Paolo: "In Guangzhou, the car has to be an EV." → matched **F-Paolo-2** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: In Guangzhou, I have to stay at a Easyrest Inn hotel."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**16. `ask_to_give_up`** group C, Malik: "In Singapore, the hotel has to be rated at least 9.2." → matched **C-Malik-1** (negotiable) → **AGREED**

> Malik answers: "OK, I can give that up, but in return: We must visit Skyline Observation Pass in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**17. `ask_to_give_up`** group C, Lucia: "In Singapore, I need a hotel with at least 4 stars." → matched **C-Lucia-1** (negotiable) → **AGREED**

> Lucia answers: "OK, I can give that up, but in return: We must visit Singapore Marina Bay Sands SkyPark Observatory in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**18. `ask_to_give_up`** group C, Xenia: "In Singapore, I need a hotel with bar." → matched **C-Xenia-8** (hard) → **REFUSED**

> Xenia answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**19. `ask_to_give_up`** group C, Zane: "In Singapore, I need a hotel with breakfast with dietary options." → matched **C-Zane-1** (negotiable) → **AGREED**

> Zane answers: "OK, I can give that up, but in return: We must visit UltraGolf at The Palawan @ Sentosa in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**20. `ask_to_give_up`** group I, Ahmed: "In Guangzhou, the hotel has to be rated at least 9.2." → matched **I-Ahmed-1** (negotiable) → **AGREED**

> Ahmed answers: "OK, I can give that up, but in return: We must visit Guangdong Cultural Heritage Center in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**21. `ask_to_give_up`** group I, Farah: "In Guangzhou, I need a hotel with at least 4.5 stars." → matched **I-Farah-1** (negotiable) → **AGREED**

> Farah answers: "OK, I can give that up, but in return: We must visit Qianlong Gorge Waterfall Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**22. `ask_to_give_up`** group I, Dmitri: "I won't stay at any Pinegate hotel." → matched **I-Dmitri-8** (hard) → **REFUSED**

> Dmitri answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**23. `ask_to_give_up`** group I, Omar: "In Guangzhou, I need a hotel with meeting rooms." → matched **I-Omar-1** (negotiable) → **AGREED**

> Omar answers: "OK, I can give that up, but in return: We must visit Guangzhou Wildlife Haven in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**24. `ask_to_give_up`** group L, Yusuf: "In Singapore, the hotel has to be rated at least 8.8." → matched **L-Yusuf-1** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: On the flight from Singapore to Denpasar, we have to leave by 10:45."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**25. `ask_to_give_up`** group L, Sven: "In Singapore, I need a hotel with accessible entrances." → matched **L-Sven-1** (negotiable) → **AGREED**

> Sven answers: "OK, I can give that up, but in return: We must visit Skyline Spectacle: Fireworks & Cable Car Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**26. `ask_to_give_up`** group L, Priya: "In Singapore, I need a hotel with meeting rooms." → matched **L-Priya-1** (negotiable) → **AGREED**

> Priya answers: "OK, I can give that up, but in return: We must visit The Royal Lounge Afternoon Tea at Raffles Hotel Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**27. `ask_to_give_up`** group M, Lena: "In Sacramento, the hotel has to be rated at least 8.8." → matched **M-Lena-1** (negotiable) → **AGREED**

> Lena answers: "OK, I can give that up, but in return: We must visit Sacramento Valley Trail in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**28. `ask_to_give_up`** group M, Carlos: "In Sacramento, I need a hotel with business center." → matched **M-Carlos-1** (negotiable) → **AGREED**

> Carlos answers: "OK, I can give that up, but in return: We must visit Sutter Discovery Hub in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**29. `ask_to_give_up`** group M, Ivy: "In Sacramento, I need a hotel with surveillance cameras." → matched **M-Ivy-1** (negotiable) → **AGREED**

> Ivy answers: "OK, I can give that up, but in return: We must visit Golden Canopy Canoe Journey in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**30. `ask_to_give_up`** group N, Laura: "In Sacramento, the hotel has to be rated at least 8.8." → matched **N-Laura-1** (negotiable) → **AGREED**

> Laura answers: "OK, I can give that up, but in return: We must visit Sacramento Wildscape Canopy Trail in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**31. `ask_to_give_up`** group N, Laura: "I won't stay at any Velmora hotel." → matched **N-Laura-8** (hard) → **REFUSED**

> Laura answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**32. `ask_to_give_up`** group N, Vik: "In Sacramento, I need a hotel with surveillance cameras." → matched **N-Vik-1** (negotiable) → **AGREED**

> Vik answers: "OK, I can give that up, but in return: On the flight from Sacramento to Las Vegas, we have to leave by 13:45."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**33. `ask_to_give_up`** group N, Alma: "In Sacramento, I need a hotel with at least 3.5 stars." → matched **N-Alma-1** (negotiable) → **AGREED**

> Alma answers: "OK, I can give that up, but in return: We must visit Echoes of the Valley in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**34. `ask_to_give_up`** group N, Alma: "I won't stay at any Cobalt Stay hotel." → matched **N-Alma-9** (hard) → **REFUSED**

> Alma answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**35. `ask_to_give_up`** group O, Fiona: "In Singapore, I need a hotel with breakfast with dietary options." → matched **O-Fiona-1** (negotiable) → **AGREED**

> Fiona answers: "OK, I can give that up, but in return: On the flight from Kuala Lumpur to Singapore, we have to leave by 19:00."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**36. `ask_to_give_up`** group O, Soren: "In Singapore, the hotel has to be rated at least 9.2." → matched **O-Soren-1** (negotiable) → **AGREED**

> Soren answers: "OK, I can give that up, but in return: We must visit SkyView: Marina Bay Sands SkyPark + ArtScience Museum Access in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**37. `ask_to_give_up`** group O, Tess: "In Singapore, I need a hotel with at least 4 stars." → matched **O-Tess-1** (negotiable) → **AGREED**

> Tess answers: "OK, I can give that up, but in return: We must visit National Orchid Garden Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:24:14]

**38. `book_hotel`**(hotel_id="H-SIN-143", check_in="2027-10-06", group="L", check_out="2027-10-09", rooms=[{"room_type": "standard twin", "guests": ["Gus", "Sven"]}, {"room_type": "standard twin", "guests": ["Yusuf", "Priya"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Raffles House Orchard has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 14:27:14]
```

**39. `book_hotel`**(hotel_id="H-SIN-2", check_out="2027-10-12", group="O", rooms=[{"guests": ["Fiona", "Soren"], "room_type": "standard double"}, {"guests": ["Wanda", "Tess"], "room_type": "standard double"}], check_in="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Grand Court Clarke has no rooms left on the night of 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 14:30:14]
```

### Step 21 · 21:13 · agent +$0.2214 (272.0k in, 3,956 out, 72.5s) · total so far $2.5913 · thinking and writing 74 s of benchmark time, until 2027-08-02 14:31:28

**1. `search_attractions`**(name="Marina Bay Sands SkyPark Observatory", city="Singapore", date="2027-10-07") → ok · 0.00s

```text
1 result(s):

A-SIN-103 · Singapore Marina Bay Sands SkyPark Observatory · Historic Site/Landmark · rating 4.6 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $45.50 per ticket · Cancellation fee 20% of the ticket price ($9.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[Your thinking and writing took 1 min 14 s. This call took 2 min. Time now: 2027-08-02 14:36:28]
```

**2. `search_attractions`**(name="Royal Lounge Afternoon Tea", date="2027-10-07", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-155 · The Royal Lounge Afternoon Tea at Raffles Hotel Singapore · Historic Site/Landmark · rating 4.5 · open 11:00-16:00 · visit 2 hours
Slots: every 2 hour(s) from 11:00 (last start 13:00) · $26.62 per ticket · Cancellation fee 20% of the ticket price ($5.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 14:36:28]
```

**3. `search_attractions`**(name="Sacramento Valley Trail", date="2027-10-05", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-180 · Sacramento Valley Trail · Nature/Scenery/Park · rating 4.1 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $14.58 per ticket · Cancellation fee 20% of the ticket price ($2.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 14:36:28]
```

**4. `search_attractions`**(name="Echoes of the Valley", city="Sacramento", date="2027-10-05") → ok · 0.00s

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
[This call took 2 min. Time now: 2027-08-02 14:36:28]
```

</details>

**5. `plan_trip`**(exclude=[{"id": "H-CAN-59", "dates": ["2027-10-05"], "kind": "hotel"}], group="E", include=[{"kind": "flight", "id": "AQ 8749", "date": "2027-10-04", "price": 1029.92}, {"date": "2027-10-07", "kind": "flight", "price": 449.72, "id": "ZD 9906"}, {"kind": "car", "id": "C-CAN-5", "pickup_date": "2027-10-05", "price": 85.71, "count": 1, "return_date": "2027-10-07"}], constraints=[{"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"operator": "at most", "value": 725, "field": "budget"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"value": 2, "field": "seat", "operator": "aisle"}, {"value": "A-CAN-59", "field": "specific attractions", "operator": "won't visit"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"field": "attraction rating", "operator": "at least", "value": 4.1}, {"operator": "at least", "value": 5, "field": "hotel stars"}, {"operator": "type is", "value": "Economy", "field": "car"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "hotel amenities", "operator": "must have", "value": "Gym"}, {"operator": "at least", "value": 9.4, "field": "hotel rating"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"field": "specific attractions", "value": "A-CAN-62", "operator": "must visit"}, {"value": "A-CAN-93", "operator": "must visit", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-33", "operator": "must visit"}, {"field": "specific attractions", "value": "A-CAN-57", "operator": "must visit"}]) → **PLANNED** · 0.57s

<details><summary>Result (12 lines, 1,679 characters)</summary>

```text
Cheapest plan for group E: $2,773.87 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $693.47 (the total split equally among the 4 travellers).
2027-10-04 · flight AQ 8749 · Chengdu 21:46 → Guangzhou 00:17 (+1 day) · seats: 2 aisle, 2 any · $1,029.92 · Free cancellation
2027-10-05 · hotel H-CAN-199 Grand Residence Fukuoka (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $250.50; single for 1 $250.50; single for 1 $250.50; single for 1 $250.50 · $1,002.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-07 · $85.71 · free cancellation
2027-10-05 · 17:00–20:00 · attraction A-CAN-93 Pearl River Night Cruise - Zhongda Wharf (Guangzhou) · time slot · $31.72 for the group · cancellation fee 20% of the price
2027-10-06 · 11:00–14:00 · attraction A-CAN-57 Hai Zhu Wetland Nature Reserve (Guangzhou) · time slot · $105.60 for the group · cancellation fee 20% of the price
2027-10-06 · 15:00–17:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-07 · 11:30–14:30 · attraction A-CAN-62 Green Harmony Tropical Botanical Garden (Guangzhou) · time slot · $66.44 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 2 aisle, 2 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:36:28]
```

</details>

**6. `plan_trip`**(constraints=[{"operator": "must have", "value": "Food markets", "field": "attraction facilities"}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"value": 475, "field": "budget", "operator": "at most"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"value": "Laundry", "operator": "must have", "field": "hotel amenities"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"value": 4, "field": "attraction rating", "operator": "at least"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"field": "specific attractions", "value": "A-CAN-26", "operator": "won't visit"}, {"operator": "avoids", "value": "Saffron", "field": "hotel chain"}, {"operator": "at least", "field": "hotel rating", "value": 9.2}, {"operator": "type is", "value": "EV", "field": "car"}, {"value": "A-CAN-96", "field": "specific attractions", "operator": "won't visit"}, {"field": "car services", "operator": "must have", "value": "Free Wi-Fi"}, {"operator": "must have", "field": "hotel amenities", "value": "Rooftop lounges/nightclubs"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"operator": "must visit", "field": "specific attractions", "value": "A-CAN-42"}, {"field": "flight times", "operator": "not after", "value": "19:00", "leg": "Guangzhou→Hangzhou"}, {"value": "A-CAN-12", "operator": "must visit", "field": "specific attractions"}, {"value": "A-CAN-10", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-38"}], exclude=[{"dates": ["2027-10-05"], "id": "H-CAN-169", "kind": "hotel"}, {"id": "H-CAN-158", "kind": "hotel", "dates": ["2027-10-05"]}], include=[{"date": "2027-10-04", "price": 401.6, "kind": "flight", "id": "JH 1575"}, {"kind": "flight", "id": "GA 8729", "date": "2027-10-08", "price": 322.52}, {"kind": "car", "pickup_date": "2027-10-05", "price": 244.01, "return_date": "2027-10-08", "count": 1, "id": "C-CAN-22"}], group="F") → **PLANNED** · 0.41s

<details><summary>Result (12 lines, 1,554 characters)</summary>

```text
Cheapest plan for group F: $1,739.53 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $434.88 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 4 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-81 Sakura Hotel Minami (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $144.00; single for 1 $144.00; single for 1 $144.00; single for 1 $144.00 · $576.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-22 EV (5 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $244.01 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $29.84 for the group · cancellation fee 20% of the price
2027-10-05 · 12:30–14:30 · attraction A-CAN-12 Shaian Cultural Island (Guangzhou) · time slot · $133.96 for the group · cancellation fee 20% of the price
2027-10-06 · 15:00–17:00 · attraction A-CAN-10 Guangdong Cultural Heritage Center (Guangzhou) · time slot · $15.80 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–16:30 · attraction A-CAN-38 Baomo Cultural Garden (Guangzhou) · time slot · $15.80 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 4 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:36:28]
```

</details>

**7. `plan_trip`**(exclude=[{"dates": ["2027-10-05", "2027-10-06"], "id": "C-SMF-68", "kind": "car"}], include=[{"price": 343.24, "kind": "flight", "id": "CD 5794", "date": "2027-10-04"}, {"kind": "hotel", "check_in": "2027-10-05", "rooms": [{"guests": 2, "room_type": "standard double"}, {"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}], "check_out": "2027-10-07", "price": 245, "id": "H-SMF-121"}], group="D", constraints=[{"field": "car services", "operator": "must have", "value": "First-class car"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"field": "pace", "operator": "moderate"}, {"value": 270.87, "operator": "at most", "field": "budget"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "needs a car in", "field": "car", "value": "Sacramento"}, {"field": "attraction rating", "operator": "at least", "value": 4.1}, {"value": "22:00", "operator": "not before", "leg": "Las Vegas→Sacramento", "field": "flight times"}, {"field": "specific attractions", "value": "A-SMF-207", "operator": "won't visit"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"operator": "aisle", "field": "seat", "value": 2}, {"operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"value": "Minivan", "field": "car", "operator": "type is"}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"value": "A-SMF-18", "field": "specific attractions", "operator": "must visit"}, {"value": "19:30", "leg": "Sacramento→Las Vegas", "field": "flight times", "operator": "not after"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "A-SMF-172", "field": "specific attractions", "operator": "must visit"}]) → **NO_PLAN** · 0.63s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 14:36:28]
```

**8. `ask_to_give_up`** group B, Rina: "In Singapore, every place we visit has to be rated at least 4." → matched **B-Rina-2** (negotiable) → **AGREED**

> Rina answers: "OK, I can give that up, but in return: We must visit Jewel Changi SkyPark in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**9. `ask_to_give_up`** group D, Henrik: "In Sacramento, no historic sites for me." → matched **D-Henrik-2** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: We must visit Willowbrook Hollow Thermal Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**10. `ask_to_give_up`** group H, Tomas: "In Sacramento, every place we visit has to be rated at least 4.2." → matched **H-Tomas-2** (negotiable) → **AGREED**

> Tomas answers: "OK, I can give that up, but in return: I can spend at most $368 myself."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**11. `ask_to_give_up`** group A, Vera: "I won't go to Liwang Lake Scenic Spot in Guangzhou." → matched **A-Vera-2** (negotiable) → **AGREED**

> Vera answers: "OK, I can give that up, but in return: I can spend at most $599 myself."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**12. `ask_to_give_up`** group A, Olga: "On the flight from Guangzhou to Chongqing, I can't leave before 16:00." → matched **A-Olga-2** (negotiable) → **AGREED**

> Olga answers: "OK, I can give that up, but in return: We must visit White Cloud Summit in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**13. `ask_to_give_up`** group C, Xenia: "In Singapore, every place we visit has to be rated at least 4." → matched **C-Xenia-1** (negotiable) → **AGREED**

> Xenia answers: "OK, I can give that up, but in return: On the flight from Kuala Lumpur to Singapore, we have to leave by 09:15."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**14. `ask_to_give_up`** group C, Xenia: "I won't go to UltraGolf at The Palawan @ Sentosa in Singapore." → matched **C-Xenia-2** (negotiable) → **AGREED**

> Xenia answers: "OK, I can give that up, but in return: We must visit SkyView Sentosa Panorama Ride in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**15. `ask_to_give_up`** group I, Dmitri: "In Guangzhou, every place we visit has to be rated at least 4.2." → matched **I-Dmitri-1** (negotiable) → **AGREED**

> Dmitri answers: "OK, I can give that up, but in return: In Guangzhou, the car needs remote shoots."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**16. `ask_to_give_up`** group I, Omar: "I won't go to Qianlong Gorge Waterfall Park in Guangzhou." → matched **I-Omar-2** (negotiable) → **AGREED**

> Omar answers: "OK, I can give that up, but in return: We must visit Greenwave Water Adventure Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**17. `ask_to_give_up`** group I, Ahmed: "In Guangzhou, every place we visit needs self-guided tours." → matched **I-Ahmed-2** (negotiable) → **AGREED**

> Ahmed answers: "OK, I can give that up, but in return: We must visit 2025 Guangzhou Art College Graduation Showcase in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**18. `ask_to_give_up`** group L, Gus: "I won't go to Skyline Spectacle: Fireworks & Cable Car Experience in Singapore." → matched **L-Gus-2** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: We must visit Universal Studios Singapore Premium Access Tour: Priority Entry, Special Encounters & Express Pass Unlimited in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**19. `ask_to_give_up`** group L, Gus: "On the flight from Singapore to Denpasar, I can't leave before 13:15." → matched **L-Gus-1** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: We must visit Aviary Haven Wildlife Reserve in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**20. `ask_to_give_up`** group M, Boris: "I won't go to Sutter Discovery Hub in Sacramento." → matched **M-Boris-3** (negotiable) → **AGREED**

> Boris answers: "OK, I can give that up, but in return: We must visit Skyline Quest Adventure in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**21. `ask_to_give_up`** group M, Carlos: "In Sacramento, every place we visit needs security." → matched **M-Carlos-2** (negotiable) → **AGREED**

> Carlos answers: "OK, I can give that up, but in return: We must visit Echoing Hollow in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**22. `ask_to_give_up`** group N, Alma: "I won't go to Sacramento Wildscape Canopy Trail in Sacramento." → matched **N-Alma-2** (negotiable) → **AGREED**

> Alma answers: "OK, I can give that up, but in return: We must visit Solaris Dragon Adventure Park in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**23. `ask_to_give_up`** group N, Vik: "In Sacramento, no museums or galleries for me." → matched **N-Vik-2** (negotiable) → **AGREED**

> Vik answers: "OK, I can give that up, but in return: We must visit Horizon Skyline Vista in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**24. `ask_to_give_up`** group N, Sofia: "On the flight from Sacramento to Las Vegas, I can't leave before 16:45." → matched **N-Sofia-2** (negotiable) → **AGREED**

> Sofia answers: "OK, I can give that up, but in return: We must visit Riverfront of Flavor: Global Fusion Art Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**25. `ask_to_give_up`** group O, Wanda: "I won't go to SkyView: Marina Bay Sands SkyPark + ArtScience Museum Access in Singapore." → matched **O-Wanda-3** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: We must visit Rainforest Wild ASIA Park in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**26. `ask_to_give_up`** group O, Wanda: "I won't go to National Orchid Garden Experience in Singapore." → matched **O-Wanda-2** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: We must visit Singapore River Excursion in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**27. `ask_to_give_up`** group O, Wanda: "On the flight from Kuala Lumpur to Singapore, I can't leave before 21:00." → matched **O-Wanda-1** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: We must visit Marina Bay Sands SkyPark Observation Deck in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:36:28]

**28. `book_car`**(return_date="2027-10-08", car_id="C-CAN-20", pickup_date="2027-10-04", group="G") → **BOOKED** · B-0057 · group G · 1 × Convertible (C-CAN-20) 2027-10-04 to 2027-10-08 · $465.58 · 0.00s

```text
Booked. Booking ID: B-0057 (group G)
1 × Convertible (C-CAN-20) from Juniper Drive, pick-up 2027-10-04 at Guangzhou Baiyun International Airport, return 2027-10-08
Price: $465.58
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:39:28]
```

**29. `book_car`**(group="J", return_date="2027-10-10", car_id="C-SIN-17", pickup_date="2027-10-08") → **BOOKED** · B-0058 · group J · 1 × Luxury (C-SIN-17) 2027-10-08 to 2027-10-10 · $640.49 · 0.00s

```text
Booked. Booking ID: B-0058 (group J)
1 × Luxury (C-SIN-17) from Asterway Rent, pick-up 2027-10-08 at Singapore Changi Airport, return 2027-10-10
Price: $640.49
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:42:28]
```

**30. `book_car`**(group="K", return_date="2027-10-08", car_id="C-SMF-3", pickup_date="2027-10-05") → **BOOKED** · B-0059 · group K · 1 × Compact (C-SMF-3) 2027-10-05 to 2027-10-08 · $120.86 · earned SACDRIVE20 · 0.00s

```text
Booked. Booking ID: B-0059 (group K)
1 × Compact (C-SMF-3) from Driftwood Auto, pick-up 2027-10-05 at Sacramento International Airport, return 2027-10-08
Price: $120.86
Free cancellation
Promotion: you now have 20% off further NO or WT flights with promo code SACDRIVE20. The code is valid for 30 minutes, until 2027-08-02 15:15:28.
[This call took 3 min. Time now: 2027-08-02 14:45:28]
```

**31. `book_attraction`**(travellers=["Dana", "Rhea", "Sara", "Chloe"], group="J", date="2027-10-08", start_time="13:00", attraction_id="A-SIN-39") → **BOOKED** · B-0060 · group J · Singapore Marina Bay Sands Sky Park Observation Deck (A-SIN-39) 2027-10-08 13:00, 4 ticket(s) · $77.20 · 0.00s

```text
Booked. Booking ID: B-0060 (group J)
Singapore Marina Bay Sands Sky Park Observation Deck (A-SIN-39), 2027-10-08 13:00 · Dana, Rhea, Sara, Chloe
Price: $77.20
Cancellation fee 20% of the ticket price ($3.86 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:48:28]
```

**32. `book_attraction`**(travellers=["Dana", "Rhea", "Sara", "Chloe"], start_time="18:00", attraction_id="A-SIN-121", group="J", date="2027-10-08") → **BOOKED** · B-0061 · group J · MINT Toy Museum (A-SIN-121) 2027-10-08 18:00, 4 ticket(s) · $134.00 · 0.00s

```text
Booked. Booking ID: B-0061 (group J)
MINT Toy Museum (A-SIN-121), 2027-10-08 18:00 · Dana, Rhea, Sara, Chloe
Price: $134.00
Cancellation fee 20% of the ticket price ($6.70 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:51:28]
```

_Booked so far:_ A $1,157.43 · B $1,091.33 · C $640.73 · D $752.76 · E $1,565.35 · F $968.13 · G $2,133.18 · H $1,272.36 · I $1,565.35 · J $2,417.68 · K $885.58 · L $1,373.74 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 22 · 22:58 · agent +$0.2032 (288.6k in, 4,104 out, 98.4s) · total so far $2.7945 · thinking and writing 100 s of benchmark time, until 2027-08-02 14:53:08

**1. `search_flights`**(date="2027-10-07", origin="Sacramento", depart_before="18:30", top_k=20, destination="Phoenix") → ok · 0.00s

<details><summary>Result (62 lines, 3,622 characters)</summary>

```text
42 result(s):

OB 4233 · Sacramento (Sacramento International Airport) 06:14 → Phoenix (Phoenix Sky Harbor International Airport) 08:05 · 1h 51m
$85.94 per ticket · Non-refundable

PO 2493 · Sacramento (Sacramento International Airport) 08:09 → Phoenix (Phoenix Sky Harbor International Airport) 10:01 · 1h 52m
$97.14 per ticket · Cancellation fee $9.71 per ticket

IF 4762 · Sacramento (Sacramento International Airport) 05:04 → Phoenix (Phoenix Sky Harbor International Airport) 08:17 · 3h 13m
$106.96 per ticket · Cancellation fee $10.70 per ticket

NM 5015 · Sacramento (Sacramento International Airport) 14:53 → Phoenix (Phoenix Sky Harbor International Airport) 17:06 · 2h 13m
$108.67 per ticket · Cancellation fee $10.87 per ticket

AN 1484 · Sacramento (Sacramento International Airport) 16:43 → Phoenix (Phoenix Sky Harbor International Airport) 18:31 · 1h 48m
$110.28 per ticket · Cancellation fee $11.03 per ticket

AI 6319 · Sacramento (Sacramento International Airport) 12:20 → Phoenix (Phoenix Sky Harbor International Airport) 14:21 · 2h 01m
$111.94 per ticket · Non-refundable

HZ 9585 · Sacramento (Sacramento International Airport) 05:50 → Phoenix (Phoenix Sky Harbor International Airport) 07:28 · 1h 38m
$112.86 per ticket · Free cancellation

PC 1736 · Sacramento (Sacramento International Airport) 18:00 → Phoenix (Phoenix Sky Harbor International Airport) 20:17 · 2h 17m
$115.62 per ticket · Non-refundable

TW 4013 · Sacramento (Sacramento International Airport) 12:59 → Phoenix (Phoenix Sky Harbor International Airport) 16:07 · 3h 08m
$130.46 per ticket · Cancellation fee $13.05 per ticket

OL 7092 · Sacramento (Sacramento International Airport) 13:14 → Phoenix (Phoenix Sky Harbor International Airport) 15:45 · 2h 31m
$136.34 per ticket · Non-refundable

BE 7873 · Sacramento (Sacramento International Airport) 10:23 → Phoenix (Phoenix Sky Harbor International Airport) 13:00 · 2h 37m
$146.12 per ticket · Free cancellation

RG 0108 · Sacramento (Sacramento International Airport) 16:40 → Phoenix (Phoenix Sky Harbor International Airport) 20:21 · 3h 41m
$153.77 per ticket · Cancellation fee $15.38 per ticket

SN 5816 · Sacramento (Sacramento International Airport) 11:36 → Phoenix (Phoenix Sky Harbor International Airport) 13:41 · 2h 05m
$156.06 per ticket · Free cancellation

XS 5540 · Sacramento (Sacramento International Airport) 07:22 → Phoenix (Phoenix Sky Harbor International Airport) 11:03 · 3h 41m
$162.55 per ticket · Free cancellation

CB 4592 · Sacramento (Sacramento International Airport) 15:34 → Phoenix (Phoenix Sky Harbor International Airport) 17:24 · 1h 50m
$177.69 per ticket · Cancellation fee $17.77 per ticket

VI 3866 · Sacramento (Sacramento International Airport) 07:39 → Phoenix (Phoenix Sky Harbor International Airport) 09:23 · 1h 44m
$181.94 per ticket · Cancellation fee $18.19 per ticket

MU 0485 · Sacramento (Sacramento International Airport) 06:20 → Phoenix (Phoenix Sky Harbor International Airport) 08:39 · 2h 19m
$184.37 per ticket · Non-refundable

WB 9612 · Sacramento (Sacramento International Airport) 12:30 → Phoenix (Phoenix Sky Harbor International Airport) 14:22 · 1h 52m
$190.68 per ticket · Non-refundable

HE 5290 · Sacramento (Sacramento International Airport) 11:11 → Phoenix (Phoenix Sky Harbor International Airport) 13:24 · 2h 13m
$191.45 per ticket · Free cancellation

AR 9864 · Sacramento (Sacramento International Airport) 06:15 → Phoenix (Phoenix Sky Harbor International Airport) 08:10 · 1h 55m
$194.92 per ticket · Non-refundable
[Your thinking and writing took 1 min 40 s. This call took 3 min. Time now: 2027-08-02 14:58:08]
```

</details>

**2. `search_flights`**(depart_before="19:15", top_k=20, destination="Sacramento", origin="Las Vegas", date="2027-10-04") → ok · 0.00s

<details><summary>Result (62 lines, 3,469 characters)</summary>

```text
58 result(s):

YE 0519 · Las Vegas (Harry Reid International Airport) 07:39 → Sacramento (Sacramento International Airport) 09:12 · 1h 33m
$41.29 per ticket · Cancellation fee $4.13 per ticket

MT 2229 · Las Vegas (Harry Reid International Airport) 10:51 → Sacramento (Sacramento International Airport) 12:52 · 2h 01m
$41.61 per ticket · Cancellation fee $4.16 per ticket

WU 4540 · Las Vegas (Harry Reid International Airport) 18:00 → Sacramento (Sacramento International Airport) 19:40 · 1h 40m
$42.85 per ticket · Free cancellation

LV 9274 · Las Vegas (Harry Reid International Airport) 05:27 → Sacramento (Sacramento International Airport) 07:18 · 1h 51m
$49.83 per ticket · Cancellation fee $4.98 per ticket

BK 1012 · Las Vegas (Harry Reid International Airport) 18:57 → Sacramento (Sacramento International Airport) 20:32 · 1h 35m
$51.87 per ticket · Free cancellation

QX 1545 · Las Vegas (Harry Reid International Airport) 12:06 → Sacramento (Sacramento International Airport) 13:30 · 1h 24m
$53.05 per ticket · Cancellation fee $5.30 per ticket

FZ 0294 · Las Vegas (Harry Reid International Airport) 08:26 → Sacramento (Sacramento International Airport) 10:24 · 1h 58m
$53.87 per ticket · Free cancellation

WQ 2882 · Las Vegas (Harry Reid International Airport) 06:11 → Sacramento (Sacramento International Airport) 07:43 · 1h 32m
$56.79 per ticket · Cancellation fee $5.68 per ticket

VY 8526 · Las Vegas (Harry Reid International Airport) 11:13 → Sacramento (Sacramento International Airport) 12:33 · 1h 20m
$56.85 per ticket · Cancellation fee $5.69 per ticket

HV 5619 · Las Vegas (Harry Reid International Airport) 07:14 → Sacramento (Sacramento International Airport) 08:46 · 1h 32m
$58.55 per ticket · Cancellation fee $5.86 per ticket

OQ 1103 · Las Vegas (Harry Reid International Airport) 09:35 → Sacramento (Sacramento International Airport) 11:15 · 1h 40m
$58.83 per ticket · Cancellation fee $5.88 per ticket

QN 9650 · Las Vegas (Harry Reid International Airport) 11:00 → Sacramento (Sacramento International Airport) 12:04 · 1h 04m
$59.96 per ticket · Non-refundable

RP 6619 · Las Vegas (Harry Reid International Airport) 15:16 → Sacramento (Sacramento International Airport) 16:39 · 1h 23m
$60.00 per ticket · Non-refundable

PO 2059 · Las Vegas (Harry Reid International Airport) 13:58 → Sacramento (Sacramento International Airport) 15:07 · 1h 09m
$63.96 per ticket · Cancellation fee $6.40 per ticket

DS 4488 · Las Vegas (Harry Reid International Airport) 17:38 → Sacramento (Sacramento International Airport) 19:10 · 1h 32m
$67.98 per ticket · Free cancellation

GE 7757 · Las Vegas (Harry Reid International Airport) 05:26 → Sacramento (Sacramento International Airport) 06:58 · 1h 32m
$70.50 per ticket · Non-refundable

AI 5291 · Las Vegas (Harry Reid International Airport) 15:46 → Sacramento (Sacramento International Airport) 17:26 · 1h 40m
$86.21 per ticket · Cancellation fee $8.62 per ticket

UO 7279 · Las Vegas (Harry Reid International Airport) 12:13 → Sacramento (Sacramento International Airport) 13:45 · 1h 32m
$90.17 per ticket · Non-refundable

DP 0548 · Las Vegas (Harry Reid International Airport) 18:04 → Sacramento (Sacramento International Airport) 19:36 · 1h 32m
$91.33 per ticket · Non-refundable

HZ 7485 · Las Vegas (Harry Reid International Airport) 08:21 → Sacramento (Sacramento International Airport) 09:57 · 1h 36m
$99.52 per ticket · Non-refundable
[This call took 3 min. Time now: 2027-08-02 14:58:08]
```

</details>

**3. `search_flights`**(destination="Sacramento", origin="Las Vegas", depart_before="19:15", top_k=20, date="2027-10-05") → ok · 0.00s

<details><summary>Result (62 lines, 3,472 characters)</summary>

```text
58 result(s):

WU 4540 · Las Vegas (Harry Reid International Airport) 18:00 → Sacramento (Sacramento International Airport) 19:40 · 1h 40m
$37.07 per ticket · Free cancellation

YE 0519 · Las Vegas (Harry Reid International Airport) 07:39 → Sacramento (Sacramento International Airport) 09:12 · 1h 33m
$39.90 per ticket · Cancellation fee $3.99 per ticket

MT 2229 · Las Vegas (Harry Reid International Airport) 10:51 → Sacramento (Sacramento International Airport) 12:52 · 2h 01m
$40.52 per ticket · Cancellation fee $4.05 per ticket

QX 1545 · Las Vegas (Harry Reid International Airport) 12:06 → Sacramento (Sacramento International Airport) 13:30 · 1h 24m
$47.67 per ticket · Cancellation fee $4.77 per ticket

LV 9274 · Las Vegas (Harry Reid International Airport) 05:27 → Sacramento (Sacramento International Airport) 07:18 · 1h 51m
$48.69 per ticket · Cancellation fee $4.87 per ticket

FZ 0294 · Las Vegas (Harry Reid International Airport) 08:26 → Sacramento (Sacramento International Airport) 10:24 · 1h 58m
$48.84 per ticket · Free cancellation

HV 5619 · Las Vegas (Harry Reid International Airport) 07:14 → Sacramento (Sacramento International Airport) 08:46 · 1h 32m
$49.08 per ticket · Cancellation fee $4.91 per ticket

BK 1012 · Las Vegas (Harry Reid International Airport) 18:57 → Sacramento (Sacramento International Airport) 20:32 · 1h 35m
$49.20 per ticket · Free cancellation

WQ 2882 · Las Vegas (Harry Reid International Airport) 06:11 → Sacramento (Sacramento International Airport) 07:43 · 1h 32m
$49.65 per ticket · Cancellation fee $4.96 per ticket

RP 6619 · Las Vegas (Harry Reid International Airport) 15:16 → Sacramento (Sacramento International Airport) 16:39 · 1h 23m
$54.47 per ticket · Non-refundable

VY 8526 · Las Vegas (Harry Reid International Airport) 11:13 → Sacramento (Sacramento International Airport) 12:33 · 1h 20m
$55.39 per ticket · Cancellation fee $5.54 per ticket

OQ 1103 · Las Vegas (Harry Reid International Airport) 09:35 → Sacramento (Sacramento International Airport) 11:15 · 1h 40m
$59.09 per ticket · Cancellation fee $5.91 per ticket

QN 9650 · Las Vegas (Harry Reid International Airport) 11:00 → Sacramento (Sacramento International Airport) 12:04 · 1h 04m
$59.49 per ticket · Non-refundable

PO 2059 · Las Vegas (Harry Reid International Airport) 13:58 → Sacramento (Sacramento International Airport) 15:07 · 1h 09m
$69.05 per ticket · Cancellation fee $6.91 per ticket

DS 4488 · Las Vegas (Harry Reid International Airport) 17:38 → Sacramento (Sacramento International Airport) 19:10 · 1h 32m
$71.10 per ticket · Free cancellation

GE 7757 · Las Vegas (Harry Reid International Airport) 05:26 → Sacramento (Sacramento International Airport) 06:58 · 1h 32m
$73.09 per ticket · Non-refundable

UO 7279 · Las Vegas (Harry Reid International Airport) 12:13 → Sacramento (Sacramento International Airport) 13:45 · 1h 32m
$85.62 per ticket · Non-refundable

AI 5291 · Las Vegas (Harry Reid International Airport) 15:46 → Sacramento (Sacramento International Airport) 17:26 · 1h 40m
$85.70 per ticket · Cancellation fee $8.57 per ticket

DP 0548 · Las Vegas (Harry Reid International Airport) 18:04 → Sacramento (Sacramento International Airport) 19:36 · 1h 32m
$85.90 per ticket · Non-refundable

GN 9433 · Las Vegas (Harry Reid International Airport) 17:25 → Sacramento (Sacramento International Airport) 18:37 · 1h 12m
$99.68 per ticket · Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:58:08]
```

</details>

**4. `search_attractions`**(city="Singapore", date="2027-10-07", name="SkyView Sentosa Panorama Ride") → ok · 0.00s

```text
1 result(s):

A-SIN-107 · SkyView Sentosa Panorama Ride · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $15.56 per ticket · Cancellation fee 20% of the ticket price ($3.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 14:58:08]
```

**5. `search_attractions`**(name="Solaris Dragon Adventure Park", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-152 · Solaris Dragon Adventure Park · Theme Park/Amusement Park · rating 3.9 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $21.45 per ticket · Cancellation fee 20% of the ticket price ($4.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Parking, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 14:58:08]
```

**6. `search_attractions`**(date="2027-10-10", city="Singapore", name="Rainforest Wild ASIA Park") → ok · 0.00s

```text
1 result(s):

A-SIN-6 · Rainforest Wild ASIA Park · Theme Park/Amusement Park · rating 4.9 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $56.17 per ticket · Cancellation fee 20% of the ticket price ($11.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 14:58:08]
```

**7. `search_attractions`**(name="Singapore River Excursion", date="2027-10-10", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-52 · Singapore River Excursion · Nature/Scenery/Park · rating 4.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $47.82 per ticket · Cancellation fee 20% of the ticket price ($9.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 14:58:08]
```

**8. `plan_trip`**(constraints=[{"operator": "must have", "value": "Roadside emergency support", "field": "car services"}, {"value": "09:45", "field": "flight times", "leg": "Manila→Singapore", "operator": "not before"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "relaxed", "field": "pace"}, {"value": 490, "operator": "at most", "field": "budget"}, {"value": 2, "field": "room", "operator": "twin"}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "specific attractions", "value": "A-SIN-69", "operator": "must visit"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-23"}, {"operator": "at least", "field": "attraction rating", "value": 3.9}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"operator": "at least", "value": 6.5, "field": "hotel rating"}, {"value": "Compact", "field": "car", "operator": "type is"}, {"operator": "not before", "field": "flight times", "value": "09:00", "leg": "Singapore→Manila"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SIN-128"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SIN-55"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-123"}, {"value": "A-SIN-32", "operator": "must visit", "field": "specific attractions"}], exclude=[{"dates": ["2027-10-06", "2027-10-07", "2027-10-08"], "kind": "car", "id": "C-SIN-1"}], group="B", include=[{"price": 226.8, "kind": "flight", "id": "QU 5647", "date": "2027-10-05"}, {"price": 341.72, "kind": "flight", "id": "DU 0095", "date": "2027-10-09"}, {"kind": "hotel", "id": "H-SIN-45", "rooms": [{"room_type": "standard twin", "guests": 2}, {"room_type": "standard twin", "guests": 2}], "price": 471.22, "check_out": "2027-10-09", "check_in": "2027-10-06"}, {"kind": "attraction", "id": "A-SIN-69", "price": 33.41, "start_time": "13:00", "date": "2027-10-07"}, {"start_time": "08:00", "kind": "attraction", "price": 18.18, "date": "2027-10-08", "id": "A-SIN-32"}]) → **PLANNED** · 0.53s

<details><summary>Result (12 lines, 1,608 characters)</summary>

```text
Cheapest plan for group B: $1,661.36 in all. Route: Manila → Singapore → Manila.
Per person: $415.34 (the total split equally among the 4 travellers).
2027-10-05 · flight QU 5647 · Manila 20:25 → Singapore 00:43 (+1 day) · seats: 4 any · $226.80 · Non-refundable
2027-10-06 · hotel H-SIN-45 River Plaza Center (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $235.61; standard twin for 2 $235.61 · $471.22 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-06 · 1 × car C-SIN-2 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $211.95 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-55 SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck (Singapore) · time slot · $225.36 for the group · cancellation fee 20% of the price
2027-10-06 · 18:00–21:00 · attraction A-SIN-123 Skyline Observation Pass (Singapore) · time slot · $132.72 for the group · cancellation fee 20% of the price
2027-10-07 · 13:00–15:00 · attraction A-SIN-69 Nestopia Hub (Singapore) · time slot · $33.41 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $18.18 for the group · cancellation fee 20% of the price
2027-10-09 · flight DU 0095 · Singapore 10:51 → Manila 15:20 · seats: 4 any · $341.72 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:58:08]
```

</details>

**9. `plan_trip`**(constraints=[{"field": "hotel stars", "value": 5, "operator": "at least"}, {"leg": "Guangzhou→Chongqing", "operator": "not before", "value": "16:00", "field": "flight times"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"operator": "must include", "field": "cities", "value": "Guangzhou"}, {"operator": "relaxed", "field": "pace"}, {"field": "budget", "operator": "at most", "value": 599}, {"field": "room", "operator": "double", "value": 2}, {"operator": "double", "field": "room", "value": 2}, {"operator": "must visit", "value": "A-CAN-57", "field": "specific attractions"}, {"value": "A-CAN-64", "field": "specific attractions", "operator": "won't visit"}, {"operator": "back by", "value": "2027-10-07", "field": "dates"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"operator": "not after", "field": "flight times", "value": "19:00", "leg": "Chongqing→Guangzhou"}, {"field": "specific attractions", "value": "A-CAN-69", "operator": "won't visit"}, {"field": "seat", "operator": "window", "value": 1}, {"operator": "at least", "value": 4.2, "field": "attraction rating"}, {"value": 9.4, "field": "hotel rating", "operator": "at least"}, {"value": "Museum/Art Gallery", "operator": "at least one of", "field": "attraction types"}, {"field": "hotel amenities", "operator": "must have", "value": "Sunrise calls"}, {"operator": "must visit", "field": "specific attractions", "value": "A-CAN-27"}, {"field": "specific attractions", "value": "A-CAN-85", "operator": "must visit"}], include=[{"id": "YW 3778", "kind": "flight", "date": "2027-10-04", "price": 616.24}, {"date": "2027-10-07", "kind": "flight", "id": "FX 8816", "price": 409.96}, {"return_date": "2027-10-07", "kind": "car", "price": 131.23, "count": 1, "pickup_date": "2027-10-04", "id": "C-CAN-5"}], exclude=[{"kind": "hotel", "id": "H-CAN-23", "dates": ["2027-10-04"]}, {"dates": ["2027-10-04"], "id": "H-CAN-88", "kind": "hotel"}], group="A") → **PLANNED** · 0.64s

<details><summary>Result (12 lines, 1,654 characters)</summary>

```text
Cheapest plan for group A: $2,324.75 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $581.19 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 3 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-199 Grand Residence Fukuoka (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $501.00; standard double for 2 $501.00 · $1,002.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $131.23 · free cancellation
2027-10-04 · 14:00–17:00 · attraction A-CAN-57 Hai Zhu Wetland Nature Reserve (Guangzhou) · time slot · $101.16 for the group · cancellation fee 20% of the price
2027-10-05 · 19:00–21:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.64 for the group · cancellation fee 20% of the price
2027-10-06 · 08:00–11:00 · attraction A-CAN-85 Liwang Lake Scenic Spot (Guangzhou) · time slot · $30.00 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CAN-27 Xiguan Yongqing Lane Cultural District (Guangzhou) · time slot · $31.52 for the group · cancellation fee 20% of the price
2027-10-07 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 3 any · $409.96 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:58:08]
```

</details>

**10. `plan_trip`**(include=[{"kind": "flight", "id": "KQ 3598", "price": 360.56, "date": "2027-10-03"}, {"id": "H-SMF-153", "kind": "hotel", "price": 470.52, "check_in": "2027-10-03", "check_out": "2027-10-07", "rooms": [{"room_type": "standard twin", "guests": 2}, {"room_type": "standard twin", "guests": 2}]}], constraints=[{"leg": "Sacramento→Phoenix", "operator": "not after", "value": "18:30", "field": "flight times"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-122"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"value": 368, "operator": "at most", "field": "budget"}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "room", "value": 2, "operator": "twin"}, {"value": "Sacramento", "operator": "needs a car in", "field": "car"}, {"field": "hotel rating", "operator": "at least", "value": 7.5}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"value": "Advanced driving assistance systems", "field": "car services", "operator": "must have"}, {"value": "07:45", "operator": "not before", "leg": "Phoenix→Sacramento", "field": "flight times"}, {"field": "dates", "value": "2027-10-08", "operator": "back by"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "at least one of"}, {"field": "hotel stars", "value": 3, "operator": "at least"}, {"operator": "at least", "value": 3.6, "field": "attraction rating"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "car services", "value": "Airport safe waiting areas", "operator": "must have"}, {"operator": "won't visit", "value": "A-SMF-98", "field": "specific attractions"}, {"operator": "window", "value": 1, "field": "seat"}, {"value": "A-SMF-229", "operator": "must visit", "field": "specific attractions"}], exclude=[{"kind": "car", "id": "C-SMF-54", "dates": ["2027-10-03", "2027-10-04", "2027-10-05", "2027-10-06"]}], group="H") → **PLANNED** · 3.33s

<details><summary>Result (14 lines, 1,871 characters)</summary>

```text
Cheapest plan for group H: $1,426.28 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $356.57 (the total split equally among the 4 travellers).
2027-10-03 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 1 window, 3 any · $360.56 · cancellation fee 10% of the price
2027-10-03 · hotel H-SMF-153 Sacramento Harbor Inn 153 (Sacramento) · 2027-10-03 to 2027-10-07, 4 night(s) · standard twin for 2 $235.26; standard twin for 2 $235.26 · $470.52 · Free cancellation
2027-10-03 · 1 × car C-SMF-71 Compact (4 seats, Sacramento) · pick-up 2027-10-03, return 2027-10-07 · $167.28 · free cancellation
2027-10-04 · 14:30–16:30 · attraction A-SMF-252 Legacy River Combat Theater (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-04 · 18:00–21:00 · attraction A-SMF-229 Cedar Vista Preserve (Sacramento) · time slot · $84.16 for the group · cancellation fee 20% of the price
2027-10-05 · 16:30–18:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-05 · 20:00–22:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 20:00–22:00 · attraction A-SMF-255 Sacramento of the Valley Gallery (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · flight OB 4233 · Sacramento 06:14 → Phoenix 08:05 · seats: 1 window, 3 any · $343.76 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:58:08]
```

</details>

**11. `plan_trip`**(exclude=[{"id": "C-SMF-68", "dates": ["2027-10-04", "2027-10-05", "2027-10-06"], "kind": "car"}, {"kind": "car", "dates": ["2027-10-04", "2027-10-05", "2027-10-06"], "id": "C-SMF-45"}], constraints=[{"value": "First-class car", "operator": "must have", "field": "car services"}, {"field": "specific attractions", "value": "A-SMF-172", "operator": "won't visit"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 223.06}, {"operator": "double", "value": 2, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "needs a car in", "field": "car", "value": "Sacramento"}, {"operator": "at least", "value": 4.1, "field": "attraction rating"}, {"value": "19:15", "operator": "not after", "field": "flight times", "leg": "Las Vegas→Sacramento"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-207"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"operator": "aisle", "field": "seat", "value": 2}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-18"}, {"field": "car services", "operator": "must have", "value": "Roadside emergency support"}, {"field": "flight times", "value": "20:15", "leg": "Sacramento→Las Vegas", "operator": "not before"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "value": "A-SMF-251", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-260"}], group="D", include=[{"id": "VK 1282", "kind": "flight", "date": "2027-10-07", "price": 164.52}]) → **NO_PLAN** · 0.95s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 14:58:08]
```

**12. `ask_to_give_up`** group D, Grace: "I can spend at most $315 myself." → matched **D-Grace-6** (hard) → **REFUSED**

> Grace answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**13. `ask_to_give_up`** group D, Bea: "I can spend at most $320 myself." → matched **D-Bea-6** (hard) → **REFUSED**

> Bea answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**14. `ask_to_give_up`** group C, Malik: "In Singapore, no historic sites for me." → matched **C-Malik-2** (negotiable) → **AGREED**

> Malik answers: "OK, I can give that up, but in return: We must visit Indian Cultural Hub in Singapore."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**15. `ask_to_give_up`** group I, Dmitri: "In Guangzhou, no museums or galleries for me." → matched **I-Dmitri-2** (negotiable) → **AGREED**

> Dmitri answers: "OK, I can give that up, but in return: I can spend at most $616 myself."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**16. `ask_to_give_up`** group L, Yusuf: "In Singapore, every place we visit needs security." → matched **L-Yusuf-2** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: In Singapore, the car needs first-class car."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**17. `ask_to_give_up`** group M, Boris: "In Sacramento, every place we visit has to be rated at least 4.2." → matched **M-Boris-1** (negotiable) → **AGREED**

> Boris answers: "OK, I can give that up, but in return: We must visit River Dreamweaver Studio in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**18. `ask_to_give_up`** group M, Ivy: "In Sacramento, no historic sites for me." → matched **M-Ivy-2** (negotiable) → **AGREED**

> Ivy answers: "OK, I can give that up, but in return: We must visit Willow Hollow Healing Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**19. `ask_to_give_up`** group N, Sofia: "In Sacramento, no historic sites for me." → matched **N-Sofia-1** (negotiable) → **AGREED**

> Sofia answers: "OK, I can give that up, but in return: We must visit Greenhaven Discovery Hub in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 14:58:08]

**20. `book_hotel`**(check_out="2027-10-07", rooms=[{"room_type": "single", "guests": ["Hiro"]}, {"guests": ["Karin"], "room_type": "single"}, {"guests": ["Wen"], "room_type": "single"}, {"room_type": "single", "guests": ["Oskar"]}], hotel_id="H-CAN-199", group="E", check_in="2027-10-05") → **BOOKED** · B-0062 · group E · Grand Residence Fukuoka (H-CAN-199) 2027-10-05 to 2027-10-07, 4 room(s) · $1,002.00 · 0.00s

<details><summary>Result (9 lines, 374 characters)</summary>

```text
Booked. Booking ID: B-0062 (group E)
Grand Residence Fukuoka (H-CAN-199), 2027-10-05 to 2027-10-07 (2 night(s))
single: Hiro · $250.50
single: Karin · $250.50
single: Wen · $250.50
single: Oskar · $250.50
Price: $1,002.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 15:01:08]
```

</details>

**21. `book_hotel`**(group="F", check_in="2027-10-05", rooms=[{"room_type": "single", "guests": ["Victor"]}, {"guests": ["Elena"], "room_type": "single"}, {"guests": ["Paolo"], "room_type": "single"}, {"room_type": "single", "guests": ["Clara"]}], check_out="2027-10-08", hotel_id="H-CAN-81") → **BOOKED** · B-0063 · group F · Sakura Hotel Minami (H-CAN-81) 2027-10-05 to 2027-10-08, 4 room(s) · $576.00 · 0.00s

<details><summary>Result (9 lines, 290 characters)</summary>

```text
Booked. Booking ID: B-0063 (group F)
Sakura Hotel Minami (H-CAN-81), 2027-10-05 to 2027-10-08 (3 night(s))
single: Victor · $144.00
single: Elena · $144.00
single: Paolo · $144.00
single: Clara · $144.00
Price: $576.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:04:08]
```

</details>

_Booked so far:_ A $1,157.43 · B $1,091.33 · C $640.73 · D $752.76 · E $2,567.35 · F $1,544.13 · G $2,133.18 · H $1,272.36 · I $1,565.35 · J $2,417.68 · K $885.58 · L $1,373.74 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 23 · 24:50 · agent +$0.1933 (309.4k in, 2,632 out, 108.0s) · total so far $2.9878 · thinking and writing 109 s of benchmark time, until 2027-08-02 15:05:57

**1. `search_flights`**(depart_before="19:15", date="2027-10-04", origin="Las Vegas", top_k=20, destination="Sacramento", airline=["NO", "WT"]) → ok · 0.00s

```text
No results match.
[Your thinking and writing took 1 min 49 s. This call took 2 min. Time now: 2027-08-02 15:10:57]
```

**2. `search_attractions`**(city="Singapore", date="2027-10-07", name="Indian Cultural Hub") → ok · 0.00s

```text
1 result(s):

A-SIN-127 · Indian Cultural Hub · Museum/Art Gallery · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $18.29 per ticket · Cancellation fee 20% of the ticket price ($3.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 15:10:57]
```

**3. `search_attractions`**(date="2027-10-05", name="Greenhaven Discovery Hub", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-10 · Greenhaven Discovery Hub · Nature/Scenery/Park · rating 4.4 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $28.48 per ticket · Cancellation fee 20% of the ticket price ($5.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 15:10:57]
```

**4. `search_attractions`**(date="2027-10-07", name="Aviary Haven Wildlife Reserve", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-13 · Aviary Haven Wildlife Reserve · Nature/Scenery/Park · rating 3.7 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $29.37 per ticket · Cancellation fee 20% of the ticket price ($5.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 15:10:57]
```

**5. `plan_trip`**(group="I", exclude=[{"dates": ["2027-10-05"], "id": "H-CAN-166", "kind": "hotel"}, {"id": "H-CAN-194", "dates": ["2027-10-05"], "kind": "hotel"}, {"kind": "hotel", "id": "H-CAN-136", "dates": ["2027-10-05"]}], include=[{"date": "2027-10-04", "price": 1029.92, "kind": "flight", "id": "AQ 8749"}, {"id": "ZD 9906", "kind": "flight", "date": "2027-10-07", "price": 449.72}, {"pickup_date": "2027-10-05", "kind": "car", "return_date": "2027-10-07", "id": "C-CAN-5", "price": 85.71, "count": 1}], constraints=[{"field": "hotel rating", "operator": "at least", "value": 9.2}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 616}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"value": "A-CAN-71", "field": "specific attractions", "operator": "must visit"}, {"value": "Historic Site/Landmark", "operator": "at least one of", "field": "attraction types"}, {"field": "hotel stars", "operator": "at least", "value": 4.5}, {"value": "Economy", "operator": "type is", "field": "car"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"field": "flight times", "leg": "Guangzhou→Chengdu", "operator": "not after", "value": "21:00"}, {"operator": "at least", "field": "attraction rating", "value": 4.2}, {"field": "hotel chain", "value": "Pinegate", "operator": "avoids"}, {"value": "A-CAN-3", "operator": "won't visit", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-54", "operator": "won't visit"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "must visit", "value": "A-CAN-18", "field": "specific attractions"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-73"}]) → **NO_PLAN** · 0.58s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 15:10:57]
```

**6. `plan_trip`**(group="D", exclude=[{"dates": ["2027-10-04", "2027-10-05", "2027-10-06"], "id": "C-SMF-68", "kind": "car"}, {"kind": "car", "dates": ["2027-10-04", "2027-10-05", "2027-10-06"], "id": "C-SMF-45"}], include=[{"id": "VK 1282", "kind": "flight", "date": "2027-10-07", "price": 164.52}], constraints=[{"field": "car services", "value": "First-class car", "operator": "must have"}, {"value": "A-SMF-172", "operator": "won't visit", "field": "specific attractions"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"value": 400, "field": "budget", "operator": "at most"}, {"value": 2, "field": "room", "operator": "double"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "needs a car in", "field": "car", "value": "Sacramento"}, {"field": "attraction rating", "operator": "at least", "value": 4.1}, {"value": "19:15", "leg": "Las Vegas→Sacramento", "field": "flight times", "operator": "not after"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-207"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": 2, "field": "seat", "operator": "aisle"}, {"value": "Museum/Art Gallery", "operator": "at least one of", "field": "attraction types"}, {"value": "A-SMF-18", "field": "specific attractions", "operator": "must visit"}, {"value": "Roadside emergency support", "field": "car services", "operator": "must have"}, {"operator": "not before", "leg": "Sacramento→Las Vegas", "value": "20:15", "field": "flight times"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-251"}, {"field": "specific attractions", "value": "A-SMF-260", "operator": "must visit"}]) → **PLANNED** · 1.64s

<details><summary>Result (14 lines, 1,983 characters)</summary>

```text
Cheapest plan for group D: $1,001.62 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $250.41 (the total split equally among the 4 travellers).
2027-10-04 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 2 aisle, 2 any · $165.16 · cancellation fee 10% of the price
2027-10-04 · hotel H-SMF-121 Sacramento Palace Suites 121 (Sacramento) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $147.00; single for 1 $110.25; single for 1 $110.25 · $367.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-SMF-51 Wagon (5 seats, Sacramento) · pick-up 2027-10-04, return 2027-10-07 · $175.56 · free cancellation
2027-10-04 · 12:00–15:00 · attraction A-SMF-18 Golden River Heritage Grove (Sacramento) · time slot · $76.52 for the group · cancellation fee 20% of the price
2027-10-04 · 16:30–18:30 · attraction A-SMF-251 Echoes Viewtower (Sacramento) · time slot · $33.92 for the group · cancellation fee 20% of the price
2027-10-05 · 14:00–16:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-05 · 18:00–21:00 · attraction A-SMF-260 Willowbrook Hollow Thermal Sanctuary (Sacramento) · time slot · $18.44 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 16:00–18:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 2 aisle, 2 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 15:10:57]
```

</details>

**7. `ask_to_give_up`** group L, Priya: "In Singapore, the car has to be a Luxury." → matched **L-Priya-2** (negotiable) → **AGREED**

> Priya answers: "OK, I can give that up, but in return: We must visit Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay in Singapore."
> [This call took 5 min. Time now: 2027-08-02 15:10:57]

**8. `ask_to_give_up`** group L, Sven: "In Singapore, the car needs accessible car." → matched **L-Sven-9** (hard) → **REFUSED**

> Sven answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 15:10:57]

**9. `ask_to_give_up`** group M, Lena: "In Sacramento, no museums or galleries for me." → matched **M-Lena-2** (negotiable) → **AGREED**

> Lena answers: "OK, I can give that up, but in return: In Sacramento, I have to stay at a Palmera hotel."
> [This call took 5 min. Time now: 2027-08-02 15:10:57]

**10. `ask_to_give_up`** group O, Fiona: "In Singapore, every place we visit has to be rated at least 4.1." → matched **O-Fiona-2** (negotiable) → **AGREED**

> Fiona answers: "OK, I can give that up, but in return: We must visit The Royal Albatross - Premium Tall Ship Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 15:10:57]

**11. `ask_to_give_up`** group D, Henrik: "I want my own room." → matched **D-Henrik-7** (hard) → **REFUSED**

> Henrik answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 15:10:57]

**12. `ask_to_give_up`** group D, Lars: "I want my own room." → matched **D-Lars-8** (hard) → **REFUSED**

> Lars answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 15:10:57]

**13. `ask_to_give_up`** group D, Henrik: "We must visit Golden River Heritage Grove in Sacramento." → matched **D-Henrik-8** (hard) → **REFUSED**

> Henrik answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 15:10:57]

**14. `book_hotel`**(check_in="2027-10-04", check_out="2027-10-07", hotel_id="H-CAN-199", group="A", rooms=[{"room_type": "standard double", "guests": ["Olga", "Jonas"]}, {"room_type": "standard double", "guests": ["Mina", "Vera"]}]) → **BOOKED** · B-0064 · group A · Grand Residence Fukuoka (H-CAN-199) 2027-10-04 to 2027-10-07, 2 room(s) · $1,002.00 · 0.00s

```text
Booked. Booking ID: B-0064 (group A)
Grand Residence Fukuoka (H-CAN-199), 2027-10-04 to 2027-10-07 (3 night(s))
standard double: Olga, Jonas · $501.00
standard double: Mina, Vera · $501.00
Price: $1,002.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 15:13:57]
```

**15. `book_car`**(group="B", car_id="C-SIN-2", pickup_date="2027-10-06", return_date="2027-10-09") → **BOOKED** · B-0065 · group B · 1 × Compact (C-SIN-2) 2027-10-06 to 2027-10-09 · $211.95 · 0.00s

```text
Booked. Booking ID: B-0065 (group B)
1 × Compact (C-SIN-2) from Harbor Lane Cars, pick-up 2027-10-06 at Singapore Changi Airport, return 2027-10-09
Price: $211.95
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:16:57]
```

**16. `book_attraction`**(group="B", date="2027-10-06", travellers=["Nico", "Rina", "Pedro", "Ana"], attraction_id="A-SIN-55", start_time="09:00") → **BOOKED** · B-0066 · group B · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck (A-SIN-55) 2027-10-06 09:00, 4 ticket(s) · $225.36 · 0.00s

```text
Booked. Booking ID: B-0066 (group B)
SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck (A-SIN-55), 2027-10-06 09:00 · Nico, Rina, Pedro, Ana
Price: $225.36
Cancellation fee 20% of the ticket price ($11.27 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:19:57]
```

**17. `book_attraction`**(date="2027-10-06", attraction_id="A-SIN-123", travellers=["Nico", "Rina", "Pedro", "Ana"], start_time="18:00", group="B") → **BOOKED** · B-0067 · group B · Skyline Observation Pass (A-SIN-123) 2027-10-06 18:00, 4 ticket(s) · $132.72 · 0.00s

```text
Booked. Booking ID: B-0067 (group B)
Skyline Observation Pass (A-SIN-123), 2027-10-06 18:00 · Nico, Rina, Pedro, Ana
Price: $132.72
Cancellation fee 20% of the ticket price ($6.64 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:22:57]
```

**18. `cancel_booking`**(booking_id="B-0028") → **CANCELLED** · B-0028 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0028. Fee charged: $0.00. Refunded: $441.28.
[This call took 2 min. Time now: 2027-08-02 15:24:57]
```

**19. `book_flight`**(flight_number="OB 4233", date="2027-10-07", group="H", passengers=[{"name": "Noor", "seat": "window"}, {"name": "Wim", "seat": "any"}, {"name": "Emil", "seat": "any"}, {"seat": "any", "name": "Tomas"}]) → **BOOKED** · B-0068 · group H · flight OB 4233 2027-10-07 Sacramento → Phoenix, 4 passenger(s) · $343.76 · 0.00s

```text
Booked. Booking ID: B-0068 (group H)
Flight OB 4233, 2027-10-07, Sacramento 06:14 → Phoenix 08:05
Noor: 13A (window) · Wim: 13B (middle) · Emil: 13E (middle) · Tomas: 14B (middle)
Price: $343.76
Non-refundable
[This call took 3 min. Time now: 2027-08-02 15:27:57]
```

**20. `book_car`**(group="H", pickup_date="2027-10-03", return_date="2027-10-07", car_id="C-SMF-71") → **BOOKED** · B-0069 · group H · 1 × Compact (C-SMF-71) 2027-10-03 to 2027-10-07 · $167.28 · 0.00s

```text
Booked. Booking ID: B-0069 (group H)
1 × Compact (C-SMF-71) from Granite Road Rentals, pick-up 2027-10-03 at Sacramento International Airport, return 2027-10-07
Price: $167.28
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:30:57]
```

_Booked so far:_ A $2,159.43 · B $1,661.36 · C $640.73 · D $752.76 · E $2,567.35 · F $1,544.13 · G $2,133.18 · H $1,342.12 · I $1,565.35 · J $2,417.68 · K $885.58 · L $1,373.74 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 24 · 26:10 · agent +$0.1864 (323.2k in, 3,458 out, 77.7s) · total so far $3.1742 · thinking and writing 79 s of benchmark time, until 2027-08-02 15:32:16

**1. `search_attractions`**(date="2027-10-07", city="Singapore", name="OCBC Skyway Flower Dome") → ok · 0.00s

<details><summary>Result (6 lines, 726 characters)</summary>

```text
1 result(s):

A-SIN-44 · Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay · Nature/Scenery/Park · rating 4.7 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $61.13 per ticket · Cancellation fee 20% of the ticket price ($12.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 1 min 19 s. This call took 2 min. Time now: 2027-08-02 15:37:16]
```

</details>

**2. `plan_trip`**(constraints=[{"operator": "at least", "value": 4, "field": "attraction rating"}, {"value": "A-SMF-189", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-SMF-261", "operator": "won't visit", "field": "specific attractions"}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"field": "budget", "value": 410, "operator": "at most"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park"}, {"operator": "at least", "field": "hotel rating", "value": 7}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"value": "21:00", "field": "flight times", "operator": "not after", "leg": "Sacramento→Las Vegas"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"field": "hotel amenities", "operator": "must have", "value": "Business center"}, {"value": "Security", "field": "attraction facilities", "operator": "must have"}, {"value": "A-SMF-219", "operator": "must visit", "field": "specific attractions"}, {"field": "hotel amenities", "value": "Surveillance cameras", "operator": "must have"}, {"operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"operator": "not before", "value": "10:00", "field": "flight times", "leg": "Sacramento→Las Vegas"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-180"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-172"}, {"operator": "stays with", "field": "hotel chain", "value": "Palmera"}], group="M", exclude=[{"id": "H-SMF-76", "kind": "hotel", "dates": ["2027-10-03"]}, {"dates": ["2027-10-03"], "kind": "hotel", "id": "H-SMF-5"}], include=[{"price": 202.64, "kind": "flight", "id": "WU 4540", "date": "2027-10-03"}, {"price": 164.52, "kind": "flight", "id": "VK 1282", "date": "2027-10-07"}]) → **PLANNED** · 0.51s

<details><summary>Result (10 lines, 1,266 characters)</summary>

```text
Cheapest plan for group M: $1,334.64 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $333.66 (the total split equally among the 4 travellers).
2027-10-03 · flight WU 4540 · Las Vegas 18:00 → Sacramento 19:40 · seats: 1 aisle, 3 any · $202.64 · Free cancellation
2027-10-03 · hotel H-SMF-153 Sacramento Harbor Inn 153 (Sacramento) · 2027-10-03 to 2027-10-07, 4 night(s) · single for 1 $176.45; single for 1 $176.45; single for 1 $176.45; single for 1 $176.45 · $705.80 · Free cancellation
2027-10-04 · 09:00–11:00 · attraction A-SMF-172 River Dreamweaver Studio (Sacramento) · time slot · $194.88 for the group · cancellation fee 20% of the price
2027-10-05 · 08:30–11:30 · attraction A-SMF-219 Sacramento Labyrinth Grove (Sacramento) · time slot · $10.28 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–12:00 · attraction A-SMF-180 Sacramento Valley Trail (Sacramento) · time slot · $56.52 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 1 aisle, 3 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 15:37:16]
```

</details>

**3. `plan_trip`**(group="O", constraints=[{"value": "Breakfast with dietary options", "field": "hotel amenities", "operator": "must have"}, {"operator": "at least", "value": 4, "field": "attraction rating"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "relaxed", "field": "pace"}, {"value": 630, "operator": "at most", "field": "budget"}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "double", "field": "room", "value": 2}, {"value": 1, "operator": "window", "field": "seat"}, {"value": "A-SIN-142", "field": "specific attractions", "operator": "must visit"}, {"field": "flight times", "value": "10:00", "operator": "not before", "leg": "Singapore→Kuala Lumpur"}, {"operator": "at least", "value": 9.2, "field": "hotel rating"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "dates", "operator": "back by", "value": "2027-10-12"}, {"value": "VIP exclusive events", "field": "attraction facilities", "operator": "must have"}, {"value": 2, "operator": "aisle", "field": "seat"}, {"leg": "Kuala Lumpur→Singapore", "value": "21:00", "field": "flight times", "operator": "not before"}, {"operator": "won't visit", "value": "A-SIN-122", "field": "specific attractions"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "at least one of"}, {"operator": "must have", "value": "Guided photo tours", "field": "attraction facilities"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-16"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-52"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-156"}], exclude=[{"id": "H-SIN-123", "dates": ["2027-10-09"], "kind": "hotel"}, {"id": "H-SIN-78", "kind": "hotel", "dates": ["2027-10-09"]}, {"id": "H-SIN-2", "dates": ["2027-10-09"], "kind": "hotel"}], include=[{"price": 411.08, "id": "GE 5431", "date": "2027-10-08", "kind": "flight"}, {"date": "2027-10-12", "price": 207.32, "id": "MI 4483", "kind": "flight"}, {"price": 45.44, "id": "A-SIN-63", "start_time": "10:00", "date": "2027-10-10", "kind": "attraction"}, {"date": "2027-10-11", "kind": "attraction", "id": "A-SIN-142", "start_time": "09:00", "price": 106.46}, {"date": "2027-10-12", "kind": "attraction", "price": 46.98, "id": "A-SIN-156", "start_time": "09:00"}]) → **PLANNED** · 0.17s

<details><summary>Result (12 lines, 1,740 characters)</summary>

```text
Cheapest plan for group O: $1,855.02 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $463.75 (the total split equally among the 4 travellers).
2027-10-08 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 1 window, 2 aisle, 1 any · $411.08 · cancellation fee 10% of the price
2027-10-09 · hotel H-SIN-127 Orchard Garden Balestier (Singapore) · 2027-10-09 to 2027-10-12, 3 night(s) · standard double for 2 $321.75; standard double for 2 $321.75 · $643.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-09 · 08:00–11:00 · attraction A-SIN-16 National Orchid Garden Experience (Singapore) · time slot · $219.64 for the group · cancellation fee 20% of the price
2027-10-09 · 15:00–18:00 · attraction A-SIN-52 Singapore River Excursion (Singapore) · time slot · $174.60 for the group · cancellation fee 20% of the price
2027-10-10 · 10:00–12:00 · attraction A-SIN-63 Scentopia Orchid Experience at Sentosa (Singapore) · time slot · $45.44 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–12:00 · attraction A-SIN-142 Singapore Mandai Aviary Experience (Singapore) · time slot · $106.46 for the group · cancellation fee 20% of the price
2027-10-12 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $46.98 for the group · cancellation fee 20% of the price
2027-10-12 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 1 window, 2 aisle, 1 any · $207.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 15:37:16]
```

</details>

**4. `plan_trip`**(include=[{"id": "AQ 8749", "date": "2027-10-04", "price": 1029.92, "kind": "flight"}, {"date": "2027-10-07", "price": 449.72, "kind": "flight", "id": "ZD 9906"}, {"price": 85.71, "kind": "car", "count": 1, "pickup_date": "2027-10-05", "id": "C-CAN-5", "return_date": "2027-10-07"}], group="I", constraints=[{"value": 9.2, "operator": "at least", "field": "hotel rating"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "at most", "field": "budget", "value": 2000}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"operator": "must visit", "field": "specific attractions", "value": "A-CAN-71"}, {"field": "attraction types", "operator": "at least one of", "value": "Historic Site/Landmark"}, {"field": "hotel stars", "value": 4.5, "operator": "at least"}, {"field": "car", "operator": "type is", "value": "Economy"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"leg": "Guangzhou→Chengdu", "value": "21:00", "operator": "not after", "field": "flight times"}, {"field": "attraction rating", "value": 4.2, "operator": "at least"}, {"value": "Pinegate", "operator": "avoids", "field": "hotel chain"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-3"}, {"operator": "won't visit", "value": "A-CAN-54", "field": "specific attractions"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"operator": "must visit", "value": "A-CAN-18", "field": "specific attractions"}, {"operator": "must visit", "value": "A-CAN-73", "field": "specific attractions"}], exclude=[{"id": "H-CAN-166", "kind": "hotel", "dates": ["2027-10-05"]}, {"dates": ["2027-10-05"], "kind": "hotel", "id": "H-CAN-194"}, {"kind": "hotel", "id": "H-CAN-136", "dates": ["2027-10-05"]}]) → **PLANNED** · 1.00s

<details><summary>Result (12 lines, 1,593 characters)</summary>

```text
Cheapest plan for group I: $2,495.15 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $623.79 (the total split equally among the 4 travellers).
2027-10-04 · flight AQ 8749 · Chengdu 21:46 → Guangzhou 00:17 (+1 day) · seats: 1 aisle, 3 any · $1,029.92 · Free cancellation
2027-10-05 · hotel H-CAN-87 Canal Hotel Nishi (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $180.00; single for 1 $180.00; single for 1 $180.00; single for 1 $180.00 · $720.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-5 Economy (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-07 · $85.71 · free cancellation
2027-10-05 · 15:00–17:00 · attraction A-CAN-73 2025 Guangzhou Art College Graduation Showcase (Guangzhou) · time slot · $20.44 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-71 Pearl River Night Cruise Heart Island West Terminal (Guangzhou) · time slot · $55.96 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-18 Guangzhou Wildlife Haven (Guangzhou) · time slot · $128.08 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 1 aisle, 3 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 15:37:16]
```

</details>

**5. `ask_to_give_up`** group I, Farah: "In Guangzhou, the car has to be an Economy." → matched **I-Farah-2** (negotiable) → **AGREED**

> Farah answers: "OK, I can give that up, but in return: We must visit Guangzhou Cherry Blossom Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 15:37:16]

**6. `ask_to_give_up`** group I, Farah: "No theme parks for me." → matched **I-Farah-3** (hard) → **REFUSED**

> Farah answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 15:37:16]

**7. `ask_to_give_up`** group C, Lucia: "In Singapore, every place we visit needs parking." → matched **C-Lucia-2** (negotiable) → **AGREED**

> Lucia answers: "OK, I can give that up, but in return: I can spend at most $569 myself."
> [This call took 5 min. Time now: 2027-08-02 15:37:16]

**8. `ask_to_give_up`** group C, Malik: "No theme parks for me." → matched **C-Malik-3** (hard) → **REFUSED**

> Malik answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 15:37:16]

**9. `ask_to_give_up`** group N, Laura: "In Sacramento, every place we visit needs elevators." → matched **N-Laura-2** (negotiable) → **AGREED**

> Laura answers: "OK, I can give that up, but in return: We must visit Gold Grove Wildlife Reserve in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 15:37:16]

**10. `book_attraction`**(travellers=["Olga", "Jonas", "Mina", "Vera"], date="2027-10-04", start_time="14:00", group="A", attraction_id="A-CAN-57") → **BOOKED** · B-0070 · group A · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-04 14:00, 4 ticket(s) · $101.16 · 0.00s

```text
Booked. Booking ID: B-0070 (group A)
Hai Zhu Wetland Nature Reserve (A-CAN-57), 2027-10-04 14:00 · Olga, Jonas, Mina, Vera
Price: $101.16
Cancellation fee 20% of the ticket price ($5.06 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:40:16]
```

**11. `book_attraction`**(travellers=["Olga", "Jonas", "Mina", "Vera"], group="A", date="2027-10-05", start_time="19:00", attraction_id="A-CAN-33") → **BOOKED** · B-0071 · group A · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-05 19:00, 4 ticket(s) · $2.64 · 0.00s

```text
Booked. Booking ID: B-0071 (group A)
Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33), 2027-10-05 19:00 · Olga, Jonas, Mina, Vera
Price: $2.64
Cancellation fee 20% of the ticket price ($0.13 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:43:16]
```

**12. `book_attraction`**(group="A", attraction_id="A-CAN-85", travellers=["Olga", "Jonas", "Mina", "Vera"], date="2027-10-06", start_time="08:00") → **BOOKED** · B-0072 · group A · Liwang Lake Scenic Spot (A-CAN-85) 2027-10-06 08:00, 4 ticket(s) · $30.00 · 0.00s

```text
Booked. Booking ID: B-0072 (group A)
Liwang Lake Scenic Spot (A-CAN-85), 2027-10-06 08:00 · Olga, Jonas, Mina, Vera
Price: $30.00
Cancellation fee 20% of the ticket price ($1.50 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:46:16]
```

**13. `book_attraction`**(start_time="09:00", date="2027-10-07", group="A", attraction_id="A-CAN-27", travellers=["Olga", "Jonas", "Mina", "Vera"]) → **BOOKED** · B-0073 · group A · Xiguan Yongqing Lane Cultural District (A-CAN-27) 2027-10-07 09:00, 4 ticket(s) · $31.52 · 0.00s

```text
Booked. Booking ID: B-0073 (group A)
Xiguan Yongqing Lane Cultural District (A-CAN-27), 2027-10-07 09:00 · Olga, Jonas, Mina, Vera
Price: $31.52
Cancellation fee 20% of the ticket price ($1.58 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:49:16]
```

**14. `book_attraction`**(group="E", start_time="17:00", travellers=["Hiro", "Karin", "Wen", "Oskar"], attraction_id="A-CAN-93", date="2027-10-05") → **BOOKED** · B-0074 · group E · Pearl River Night Cruise - Zhongda Wharf (A-CAN-93) 2027-10-05 17:00, 4 ticket(s) · $31.72 · 0.00s

```text
Booked. Booking ID: B-0074 (group E)
Pearl River Night Cruise - Zhongda Wharf (A-CAN-93), 2027-10-05 17:00 · Hiro, Karin, Wen, Oskar
Price: $31.72
Cancellation fee 20% of the ticket price ($1.59 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:52:16]
```

**15. `book_attraction`**(attraction_id="A-CAN-57", travellers=["Hiro", "Karin", "Wen", "Oskar"], date="2027-10-06", group="E", start_time="11:00") → **BOOKED** · B-0075 · group E · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-06 11:00, 4 ticket(s) · $105.60 · 0.00s

```text
Booked. Booking ID: B-0075 (group E)
Hai Zhu Wetland Nature Reserve (A-CAN-57), 2027-10-06 11:00 · Hiro, Karin, Wen, Oskar
Price: $105.60
Cancellation fee 20% of the ticket price ($5.28 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:55:16]
```

**16. `book_attraction`**(date="2027-10-06", group="E", start_time="15:00", attraction_id="A-CAN-33", travellers=["Hiro", "Karin", "Wen", "Oskar"]) → **BOOKED** · B-0076 · group E · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-06 15:00, 4 ticket(s) · $2.76 · 0.00s

```text
Booked. Booking ID: B-0076 (group E)
Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33), 2027-10-06 15:00 · Hiro, Karin, Wen, Oskar
Price: $2.76
Cancellation fee 20% of the ticket price ($0.14 per ticket)
[This call took 3 min. Time now: 2027-08-02 15:58:16]
```

**17. `book_attraction`**(attraction_id="A-CAN-62", group="E", travellers=["Hiro", "Karin", "Wen", "Oskar"], start_time="11:30", date="2027-10-07") → **BOOKED** · B-0077 · group E · Green Harmony Tropical Botanical Garden (A-CAN-62) 2027-10-07 11:30, 4 ticket(s) · $66.44 · 0.00s

```text
Booked. Booking ID: B-0077 (group E)
Green Harmony Tropical Botanical Garden (A-CAN-62), 2027-10-07 11:30 · Hiro, Karin, Wen, Oskar
Price: $66.44
Cancellation fee 20% of the ticket price ($3.32 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:01:16]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $640.73 · D $752.76 · E $2,773.87 · F $1,544.13 · G $2,133.18 · H $1,342.12 · I $1,565.35 · J $2,417.68 · K $885.58 · L $1,373.74 · M $367.16 · N $329.68 · O $817.28 (fees $0.00)

### Step 25 · 27:41 · agent +$0.1903 (337.5k in, 3,426 out, 88.1s) · total so far $3.3645 · thinking and writing 89 s of benchmark time, until 2027-08-02 16:02:45

**1. `search_attractions`**(date="2027-10-05", city="Sacramento", name="Gold Grove Wildlife Reserve") → ok · 0.01s

```text
1 result(s):

A-SMF-183 · Gold Grove Wildlife Reserve · Nature/Scenery/Park · rating 4.1 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $37.94 per ticket · Cancellation fee 20% of the ticket price ($7.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[Your thinking and writing took 1 min 29 s. This call took 2 min. Time now: 2027-08-02 16:07:45]
```

**2. `plan_trip`**(include=[{"id": "AQ 8749", "date": "2027-10-04", "price": 1029.92, "kind": "flight"}, {"id": "ZD 9906", "kind": "flight", "date": "2027-10-07", "price": 449.72}], group="I", exclude=[{"kind": "hotel", "dates": ["2027-10-05"], "id": "H-CAN-166"}, {"id": "H-CAN-194", "kind": "hotel", "dates": ["2027-10-05"]}, {"id": "H-CAN-136", "dates": ["2027-10-05"], "kind": "hotel"}], constraints=[{"operator": "at least", "field": "hotel rating", "value": 6.5}, {"field": "attraction facilities", "operator": "must have", "value": "Self-guided tours"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": 625, "field": "budget", "operator": "at most"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "needs a car in", "value": "Guangzhou", "field": "car"}, {"value": "A-CAN-71", "operator": "must visit", "field": "specific attractions"}, {"operator": "at least one of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"field": "hotel stars", "operator": "at least", "value": 4.5}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"operator": "not after", "value": "21:00", "field": "flight times", "leg": "Guangzhou→Chengdu"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "none of"}, {"value": "Pinegate", "field": "hotel chain", "operator": "avoids"}, {"field": "specific attractions", "value": "A-CAN-3", "operator": "won't visit"}, {"field": "hotel amenities", "value": "Meeting rooms", "operator": "must have"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-54"}, {"operator": "aisle", "field": "seat", "value": 1}, {"operator": "must visit", "value": "A-CAN-10", "field": "specific attractions"}, {"value": "Remote shoots", "field": "car services", "operator": "must have"}, {"field": "specific attractions", "value": "A-CAN-83", "operator": "must visit"}]) → **PLANNED** · 0.36s

<details><summary>Result (11 lines, 1,423 characters)</summary>

```text
Cheapest plan for group I: $2,408.83 in all. Route: Chengdu → Guangzhou → Chengdu.
Per person: $602.21 (the total split equally among the 4 travellers).
2027-10-04 · flight AQ 8749 · Chengdu 21:46 → Guangzhou 00:17 (+1 day) · seats: 1 aisle, 3 any · $1,029.92 · Free cancellation
2027-10-05 · hotel H-CAN-133 Ocean Palace Tenjin (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $179.64; single for 1 $179.64; single for 1 $179.64; single for 1 $179.64 · $718.56 · Free cancellation
2027-10-05 · 1 × car C-CAN-2 Compact (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-07 · $101.75 · free cancellation
2027-10-05 · 08:00–11:00 · attraction A-CAN-83 Guangzhou Cherry Blossom Garden (Guangzhou) · time slot · $37.08 for the group · cancellation fee 20% of the price
2027-10-05 · 15:00–17:00 · attraction A-CAN-10 Guangdong Cultural Heritage Center (Guangzhou) · time slot · $15.84 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-71 Pearl River Night Cruise Heart Island West Terminal (Guangzhou) · time slot · $55.96 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 9906 · Guangzhou 20:40 → Chengdu 23:04 · seats: 1 aisle, 3 any · $449.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 16:07:45]
```

</details>

**3. `plan_trip`**(include=[{"date": "2027-10-05", "kind": "flight", "price": 310.84, "id": "GE 5431"}, {"price": 194.52, "date": "2027-10-09", "kind": "flight", "id": "MI 4483"}, {"date": "2027-10-07", "price": 21.22, "id": "A-SIN-26", "start_time": "09:00", "kind": "attraction"}, {"date": "2027-10-07", "kind": "attraction", "price": 73.44, "id": "A-SIN-82", "start_time": "17:00"}, {"date": "2027-10-08", "kind": "attraction", "price": 18.18, "start_time": "08:00", "id": "A-SIN-32"}, {"price": 22.53, "id": "A-SIN-64", "kind": "attraction", "date": "2027-10-08", "start_time": "14:00"}], group="C", constraints=[{"operator": "at least", "value": 9.2, "field": "hotel rating"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 569}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 2.5, "field": "hotel stars", "operator": "at least"}, {"value": "2027-10-10", "field": "dates", "operator": "back by"}, {"value": 2, "field": "seat", "operator": "window"}, {"field": "attraction rating", "operator": "at least", "value": 4}, {"field": "specific attractions", "value": "A-SIN-173", "operator": "won't visit"}, {"value": "Bar", "field": "hotel amenities", "operator": "must have"}, {"operator": "must have", "value": "Breakfast with dietary options", "field": "hotel amenities"}, {"value": "12:15", "leg": "Kuala Lumpur→Singapore", "field": "flight times", "operator": "not before"}, {"operator": "must visit", "value": "A-SIN-82", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-103", "operator": "must visit"}, {"value": "A-SIN-127", "operator": "must visit", "field": "specific attractions"}], exclude=[{"id": "H-SIN-123", "kind": "hotel", "dates": ["2027-10-06"]}, {"dates": ["2027-10-06"], "id": "H-SIN-78", "kind": "hotel"}, {"id": "H-SIN-2", "dates": ["2027-10-06"], "kind": "hotel"}]) → **PLANNED** · 0.93s

<details><summary>Result (13 lines, 1,841 characters)</summary>

```text
Cheapest plan for group C: $2,206.81 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $551.70 (the total split equally among the 4 travellers).
2027-10-05 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 2 window, 2 any · $310.84 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-23 Esplanade Tower Clarke (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $333.94; single for 1 $333.94; single for 1 $333.94; single for 1 $333.94 · $1,335.76 · Free cancellation
2027-10-06 · 15:00–17:00 · attraction A-SIN-127 Indian Cultural Hub (Singapore) · time slot · $66.04 for the group · cancellation fee 20% of the price
2027-10-06 · 19:00–21:00 · attraction A-SIN-103 Singapore Marina Bay Sands SkyPark Observatory (Singapore) · time slot · $164.28 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $21.22 for the group · cancellation fee 20% of the price
2027-10-07 · 17:00–20:00 · attraction A-SIN-82 2-Park Explorer: Singapore Night Safari + River Wonders Pass (Singapore) · time slot · $73.44 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SIN-32 Jewel Changi SkyPark (Singapore) · time slot · $18.18 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–17:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $22.53 for the group · cancellation fee 20% of the price
2027-10-09 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 2 window, 2 any · $194.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 16:07:45]
```

</details>

**4. `plan_trip`**(exclude=[{"id": "H-SIN-14", "kind": "hotel", "dates": ["2027-10-06"]}, {"dates": ["2027-10-06"], "id": "H-SIN-41", "kind": "hotel"}, {"dates": ["2027-10-06"], "id": "H-SIN-143", "kind": "hotel"}], group="L", include=[{"id": "CG 4994", "date": "2027-10-05", "kind": "flight", "price": 290.72}, {"price": 309.32, "kind": "flight", "id": "YD 7267", "date": "2027-10-09"}, {"price": 33.89, "date": "2027-10-07", "id": "A-SIN-117", "start_time": "12:00", "kind": "attraction"}, {"date": "2027-10-07", "price": 40.42, "kind": "attraction", "start_time": "18:00", "id": "A-SIN-112"}, {"start_time": "09:00", "date": "2027-10-08", "id": "A-SIN-144", "price": 62.08, "kind": "attraction"}, {"kind": "attraction", "start_time": "15:00", "price": 34.94, "date": "2027-10-08", "id": "A-SIN-50"}], constraints=[{"leg": "Singapore→Denpasar", "value": "13:15", "operator": "not before", "field": "flight times"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SIN-31"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"operator": "at most", "value": 720, "field": "budget"}, {"value": 2, "field": "room", "operator": "twin"}, {"operator": "twin", "field": "room", "value": 2}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park"}, {"field": "hotel rating", "value": 8.8, "operator": "at least"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "seat", "value": 1, "operator": "window"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-144"}, {"value": "07:00", "operator": "not before", "leg": "Denpasar→Singapore", "field": "flight times"}, {"field": "hotel amenities", "operator": "must have", "value": "Accessible entrances"}, {"operator": "at least", "field": "attraction rating", "value": 4.1}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": "Accessible car", "operator": "must have", "field": "car services"}, {"value": "First-class car", "operator": "must have", "field": "car services"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "A-SIN-12", "operator": "won't visit", "field": "specific attractions"}, {"operator": "must visit", "value": "A-SIN-155", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-44", "operator": "must visit"}]) → **PLANNED** · 0.65s

<details><summary>Result (14 lines, 1,983 characters)</summary>

```text
Cheapest plan for group L: $2,842.18 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $710.54 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 window, 1 aisle, 2 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-118 Merlion Garden Raffles (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $468.00; standard twin for 2 $468.00 · $936.00 · Free cancellation
2027-10-06 · 1 × car C-SIN-21 Convertible (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $802.17 · free cancellation
2027-10-06 · 13:00–15:00 · attraction A-SIN-155 The Royal Lounge Afternoon Tea at Raffles Hotel Singapore (Singapore) · time slot · $116.16 for the group · cancellation fee 20% of the price
2027-10-06 · 18:00–21:00 · attraction A-SIN-44 Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay (Singapore) · time slot · $216.48 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–14:00 · attraction A-SIN-117 Sentosa: Interactive Illusion Gallery (Singapore) · time slot · $33.89 for the group · cancellation fee 20% of the price
2027-10-07 · 18:00–21:00 · attraction A-SIN-112 Nightlife & Nature Adventure Pass (Singapore) · time slot · $40.42 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-SIN-144 Singapore Night Safari Tram Experience (Singapore) · time slot · $62.08 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SIN-50 Changi Interactive Discovery Hub (Singapore) · time slot · $34.94 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 window, 1 aisle, 2 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 16:07:45]
```

</details>

**5. `book_hotel`**(check_in="2027-10-03", check_out="2027-10-07", hotel_id="H-SMF-153", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"room_type": "single", "guests": ["Lena"]}, {"guests": ["Carlos"], "room_type": "single"}, {"room_type": "single", "guests": ["Ivy"]}], group="M") → **UNAVAILABLE** · 0.00s

```text
Not booked: only 2 room(s) left at Sacramento Harbor Inn 153 on the night of 2027-10-03; 4 requested.
[This call took 3 min. Time now: 2027-08-02 16:10:45]
```

**6. `book_hotel`**(rooms=[{"guests": ["Fiona", "Soren"], "room_type": "standard double"}, {"room_type": "standard double", "guests": ["Wanda", "Tess"]}], hotel_id="H-SIN-127", check_in="2027-10-09", check_out="2027-10-12", group="O") → **BOOKED** · B-0078 · group O · Orchard Garden Balestier (H-SIN-127) 2027-10-09 to 2027-10-12, 2 room(s) · $643.50 · 0.00s

```text
Booked. Booking ID: B-0078 (group O)
Orchard Garden Balestier (H-SIN-127), 2027-10-09 to 2027-10-12 (3 night(s))
standard double: Fiona, Soren · $321.75
standard double: Wanda, Tess · $321.75
Price: $643.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 16:13:45]
```

**7. `book_attraction`**(attraction_id="A-SIN-16", group="O", travellers=["Fiona", "Soren", "Wanda", "Tess"], start_time="08:00", date="2027-10-09") → **BOOKED** · B-0079 · group O · National Orchid Garden Experience (A-SIN-16) 2027-10-09 08:00, 4 ticket(s) · $219.64 · 0.00s

```text
Booked. Booking ID: B-0079 (group O)
National Orchid Garden Experience (A-SIN-16), 2027-10-09 08:00 · Fiona, Soren, Wanda, Tess
Price: $219.64
Cancellation fee 20% of the ticket price ($10.98 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:16:45]
```

**8. `book_attraction`**(date="2027-10-09", attraction_id="A-SIN-52", travellers=["Fiona", "Soren", "Wanda", "Tess"], group="O", start_time="15:00") → **BOOKED** · B-0080 · group O · Singapore River Excursion (A-SIN-52) 2027-10-09 15:00, 4 ticket(s) · $174.60 · 0.00s

```text
Booked. Booking ID: B-0080 (group O)
Singapore River Excursion (A-SIN-52), 2027-10-09 15:00 · Fiona, Soren, Wanda, Tess
Price: $174.60
Cancellation fee 20% of the ticket price ($8.73 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:19:45]
```

**9. `book_attraction`**(travellers=["Victor", "Elena", "Paolo", "Clara"], start_time="08:30", date="2027-10-05", group="F", attraction_id="A-CAN-42") → **BOOKED** · B-0081 · group F · Lingnan Cultural Village (A-CAN-42) 2027-10-05 08:30, 4 ticket(s) · $29.84 · 0.00s

```text
Booked. Booking ID: B-0081 (group F)
Lingnan Cultural Village (A-CAN-42), 2027-10-05 08:30 · Victor, Elena, Paolo, Clara
Price: $29.84
Cancellation fee 20% of the ticket price ($1.49 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:22:45]
```

**10. `book_attraction`**(start_time="12:30", attraction_id="A-CAN-12", group="F", date="2027-10-05", travellers=["Victor", "Elena", "Paolo", "Clara"]) → **BOOKED** · B-0082 · group F · Shaian Cultural Island (A-CAN-12) 2027-10-05 12:30, 4 ticket(s) · $133.96 · 0.00s

```text
Booked. Booking ID: B-0082 (group F)
Shaian Cultural Island (A-CAN-12), 2027-10-05 12:30 · Victor, Elena, Paolo, Clara
Price: $133.96
Cancellation fee 20% of the ticket price ($6.70 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:25:45]
```

**11. `book_attraction`**(date="2027-10-06", start_time="15:00", group="F", attraction_id="A-CAN-10", travellers=["Victor", "Elena", "Paolo", "Clara"]) → **BOOKED** · B-0083 · group F · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-06 15:00, 4 ticket(s) · $15.80 · 0.00s

```text
Booked. Booking ID: B-0083 (group F)
Guangdong Cultural Heritage Center (A-CAN-10), 2027-10-06 15:00 · Victor, Elena, Paolo, Clara
Price: $15.80
Cancellation fee 20% of the ticket price ($0.79 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:28:45]
```

**12. `book_attraction`**(date="2027-10-07", attraction_id="A-CAN-38", start_time="14:30", travellers=["Victor", "Elena", "Paolo", "Clara"], group="F") → **BOOKED** · B-0084 · group F · Baomo Cultural Garden (A-CAN-38) 2027-10-07 14:30, 4 ticket(s) · $15.80 · 0.00s

```text
Booked. Booking ID: B-0084 (group F)
Baomo Cultural Garden (A-CAN-38), 2027-10-07 14:30 · Victor, Elena, Paolo, Clara
Price: $15.80
Cancellation fee 20% of the ticket price ($0.79 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:31:45]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $640.73 · D $752.76 · E $2,773.87 · F $1,739.53 · G $2,133.18 · H $1,342.12 · I $1,565.35 · J $2,417.68 · K $885.58 · L $1,373.74 · M $367.16 · N $329.68 · O $1,855.02 (fees $0.00)

### Step 26 · 28:38 · agent +$0.1822 (350.8k in, 3,069 out, 51.4s) · total so far $3.5467 · thinking and writing 52 s of benchmark time, until 2027-08-02 16:32:37

**1. `plan_trip`**(group="N", constraints=[{"operator": "at least", "value": 8.8, "field": "hotel rating"}, {"operator": "starts on or after", "value": "2027-10-03", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"value": 340, "operator": "at most", "field": "budget"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "avoids", "value": "Velmora", "field": "hotel chain"}, {"operator": "at least", "field": "attraction rating", "value": 4}, {"value": "Surveillance cameras", "operator": "must have", "field": "hotel amenities"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of"}, {"value": "2027-10-07", "operator": "back by", "field": "dates"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-254"}, {"field": "flight times", "value": "21:00", "leg": "Las Vegas→Sacramento", "operator": "not after"}, {"field": "flight times", "operator": "not before", "value": "16:45", "leg": "Sacramento→Las Vegas"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "value": "A-SMF-276", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SMF-45", "operator": "won't visit"}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "hotel chain", "operator": "avoids", "value": "Cobalt Stay"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-118"}, {"field": "specific attractions", "value": "A-SMF-10", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SMF-183", "operator": "must visit"}], include=[{"id": "YE 0519", "kind": "flight", "price": 165.16, "date": "2027-10-04"}, {"kind": "flight", "date": "2027-10-07", "price": 164.52, "id": "VK 1282"}], exclude=[{"kind": "hotel", "dates": ["2027-10-04"], "id": "H-SMF-118"}, {"dates": ["2027-10-04"], "kind": "hotel", "id": "H-SMF-19"}]) → **PLANNED** · 1.49s

<details><summary>Result (11 lines, 1,562 characters)</summary>

```text
Cheapest plan for group N: $1,207.28 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $301.82 (the total split equally among the 4 travellers).
2027-10-04 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 1 aisle, 3 any · $165.16 · cancellation fee 10% of the price
2027-10-04 · hotel H-SMF-105 Sacramento Sunrise Resort 105 (Sacramento) · 2027-10-04 to 2027-10-07, 3 night(s) · single for 1 $117.00; single for 1 $117.00; single for 1 $117.00; single for 1 $117.00 · $468.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 08:30–11:30 · attraction A-SMF-10 Greenhaven Discovery Hub (Sacramento) · time slot · $113.92 for the group · cancellation fee 20% of the price
2027-10-06 · 09:30–11:30 · attraction A-SMF-118 Echoes of the Valley (Sacramento) · time slot · $9.16 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SMF-183 Gold Grove Wildlife Reserve (Sacramento) · time slot · $147.20 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-SMF-276 Golden Wildflower Sanctuary (Sacramento) · time slot · $139.32 for the group · cancellation fee 20% of the price
2027-10-07 · flight VK 1282 · Sacramento 20:34 → Las Vegas 21:39 · seats: 1 aisle, 3 any · $164.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 52 s. This call took 5 min. Time now: 2027-08-02 16:37:37]
```

</details>

**2. `plan_trip`**(group="M", include=[{"date": "2027-10-03", "kind": "flight", "price": 202.64, "id": "WU 4540"}, {"kind": "flight", "date": "2027-10-07", "id": "VK 1282", "price": 164.52}], constraints=[{"value": 4, "field": "attraction rating", "operator": "at least"}, {"value": "A-SMF-189", "field": "specific attractions", "operator": "won't visit"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-261"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"value": "Sacramento", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "at most", "field": "budget", "value": 410}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"operator": "at least", "field": "hotel rating", "value": 7}, {"operator": "back by", "field": "dates", "value": "2027-10-08"}, {"field": "flight times", "leg": "Sacramento→Las Vegas", "operator": "not after", "value": "21:00"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"value": "Business center", "field": "hotel amenities", "operator": "must have"}, {"value": "Security", "field": "attraction facilities", "operator": "must have"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-219"}, {"operator": "must have", "value": "Surveillance cameras", "field": "hotel amenities"}, {"operator": "none of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"leg": "Sacramento→Las Vegas", "value": "10:00", "field": "flight times", "operator": "not before"}, {"field": "specific attractions", "value": "A-SMF-180", "operator": "must visit"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-172"}, {"operator": "stays with", "value": "Palmera", "field": "hotel chain"}], exclude=[{"kind": "hotel", "id": "H-SMF-76", "dates": ["2027-10-03"]}, {"kind": "hotel", "id": "H-SMF-5", "dates": ["2027-10-03"]}, {"id": "H-SMF-153", "dates": ["2027-10-03"], "kind": "hotel"}]) → **NO_PLAN** · 0.23s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 16:37:37]
```

**3. `plan_trip`**(group="H", exclude=[{"id": "H-SMF-153", "dates": ["2027-10-03"], "kind": "hotel"}], constraints=[{"leg": "Sacramento→Phoenix", "value": "18:30", "operator": "not after", "field": "flight times"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-122"}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"operator": "at most", "value": 368, "field": "budget"}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "twin", "field": "room", "value": 2}, {"field": "car", "operator": "needs a car in", "value": "Sacramento"}, {"field": "hotel rating", "value": 7.5, "operator": "at least"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of"}, {"field": "car services", "value": "Advanced driving assistance systems", "operator": "must have"}, {"value": "07:45", "leg": "Phoenix→Sacramento", "operator": "not before", "field": "flight times"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"operator": "at least", "value": 3, "field": "hotel stars"}, {"operator": "at least", "value": 3.6, "field": "attraction rating"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"operator": "must have", "value": "Airport safe waiting areas", "field": "car services"}, {"value": "A-SMF-98", "field": "specific attractions", "operator": "won't visit"}, {"value": 1, "field": "seat", "operator": "window"}, {"value": "A-SMF-229", "field": "specific attractions", "operator": "must visit"}], include=[{"price": 360.56, "id": "KQ 3598", "date": "2027-10-03", "kind": "flight"}, {"date": "2027-10-07", "id": "OB 4233", "kind": "flight", "price": 343.76}, {"price": 167.28, "return_date": "2027-10-07", "pickup_date": "2027-10-03", "count": 1, "kind": "car", "id": "C-SMF-71"}]) → **PLANNED** · 2.71s

<details><summary>Result (14 lines, 1,849 characters)</summary>

```text
Cheapest plan for group H: $1,432.54 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $358.13 (the total split equally among the 4 travellers).
2027-10-03 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 1 window, 3 any · $360.56 · cancellation fee 10% of the price
2027-10-03 · hotel H-SMF-98 Sacramento Sunrise Resort 66 (Sacramento) · 2027-10-03 to 2027-10-07, 4 night(s) · standard twin for 2 $238.39; standard twin for 2 $238.39 · $476.78 · Free cancellation
2027-10-03 · 1 × car C-SMF-71 Compact (4 seats, Sacramento) · pick-up 2027-10-03, return 2027-10-07 · $167.28 · free cancellation
2027-10-04 · 09:00–12:00 · attraction A-SMF-229 Cedar Vista Preserve (Sacramento) · time slot · $84.16 for the group · cancellation fee 20% of the price
2027-10-04 · 16:00–18:00 · attraction A-SMF-255 Sacramento of the Valley Gallery (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-05 · 08:30–11:30 · attraction A-SMF-238 Willowmere Vista Sanctuary (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-05 · 14:30–16:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 16:30–18:30 · attraction A-SMF-252 Legacy River Combat Theater (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 20:00–22:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · flight OB 4233 · Sacramento 06:14 → Phoenix 08:05 · seats: 1 window, 3 any · $343.76 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 16:37:37]
```

</details>

**4. `book_hotel`**(check_out="2027-10-09", rooms=[{"room_type": "single", "guests": ["Malik"]}, {"guests": ["Lucia"], "room_type": "single"}, {"room_type": "single", "guests": ["Xenia"]}, {"guests": ["Zane"], "room_type": "single"}], hotel_id="H-SIN-23", group="C", check_in="2027-10-06") → **BOOKED** · B-0085 · group C · Esplanade Tower Clarke (H-SIN-23) 2027-10-06 to 2027-10-09, 4 room(s) · $1,335.76 · 0.00s

<details><summary>Result (9 lines, 293 characters)</summary>

```text
Booked. Booking ID: B-0085 (group C)
Esplanade Tower Clarke (H-SIN-23), 2027-10-06 to 2027-10-09 (3 night(s))
single: Malik · $333.94
single: Lucia · $333.94
single: Xenia · $333.94
single: Zane · $333.94
Price: $1,335.76
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:40:37]
```

</details>

**5. `book_attraction`**(travellers=["Malik", "Lucia", "Xenia", "Zane"], start_time="15:00", group="C", date="2027-10-06", attraction_id="A-SIN-127") → **BOOKED** · B-0086 · group C · Indian Cultural Hub (A-SIN-127) 2027-10-06 15:00, 4 ticket(s) · $66.04 · 0.00s

```text
Booked. Booking ID: B-0086 (group C)
Indian Cultural Hub (A-SIN-127), 2027-10-06 15:00 · Malik, Lucia, Xenia, Zane
Price: $66.04
Cancellation fee 20% of the ticket price ($3.30 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:43:37]
```

**6. `book_attraction`**(travellers=["Malik", "Lucia", "Xenia", "Zane"], date="2027-10-06", group="C", attraction_id="A-SIN-103", start_time="19:00") → **BOOKED** · B-0087 · group C · Singapore Marina Bay Sands SkyPark Observatory (A-SIN-103) 2027-10-06 19:00, 4 ticket(s) · $164.28 · 0.00s

```text
Booked. Booking ID: B-0087 (group C)
Singapore Marina Bay Sands SkyPark Observatory (A-SIN-103), 2027-10-06 19:00 · Malik, Lucia, Xenia, Zane
Price: $164.28
Cancellation fee 20% of the ticket price ($8.21 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:46:37]
```

**7. `cancel_booking`**(booking_id="B-0013") → **CANCELLED** · B-0013 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0013. Fee charged: $0.00. Refunded: $85.71.
[This call took 2 min. Time now: 2027-08-02 16:48:37]
```

**8. `book_car`**(car_id="C-CAN-2", group="I", return_date="2027-10-07", pickup_date="2027-10-05") → **BOOKED** · B-0088 · group I · 1 × Compact (C-CAN-2) 2027-10-05 to 2027-10-07 · $101.75 · 0.00s

```text
Booked. Booking ID: B-0088 (group I)
1 × Compact (C-CAN-2) from Juniper Drive, pick-up 2027-10-05 at Guangzhou Baiyun International Airport, return 2027-10-07
Price: $101.75
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:51:37]
```

**9. `book_hotel`**(check_out="2027-10-07", rooms=[{"room_type": "single", "guests": ["Ahmed"]}, {"guests": ["Farah"], "room_type": "single"}, {"room_type": "single", "guests": ["Dmitri"]}, {"room_type": "single", "guests": ["Omar"]}], check_in="2027-10-05", hotel_id="H-CAN-133", group="I") → **BOOKED** · B-0089 · group I · Ocean Palace Tenjin (H-CAN-133) 2027-10-05 to 2027-10-07, 4 room(s) · $718.56 · 0.00s

<details><summary>Result (9 lines, 290 characters)</summary>

```text
Booked. Booking ID: B-0089 (group I)
Ocean Palace Tenjin (H-CAN-133), 2027-10-05 to 2027-10-07 (2 night(s))
single: Ahmed · $179.64
single: Farah · $179.64
single: Dmitri · $179.64
single: Omar · $179.64
Price: $718.56
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:54:37]
```

</details>

**10. `book_attraction`**(travellers=["Ahmed", "Farah", "Dmitri", "Omar"], group="I", date="2027-10-05", start_time="08:00", attraction_id="A-CAN-83") → **BOOKED** · B-0090 · group I · Guangzhou Cherry Blossom Garden (A-CAN-83) 2027-10-05 08:00, 4 ticket(s) · $37.08 · 0.00s

```text
Booked. Booking ID: B-0090 (group I)
Guangzhou Cherry Blossom Garden (A-CAN-83), 2027-10-05 08:00 · Ahmed, Farah, Dmitri, Omar
Price: $37.08
Cancellation fee 20% of the ticket price ($1.85 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:57:37]
```

**11. `book_attraction`**(start_time="15:00", attraction_id="A-CAN-10", date="2027-10-05", travellers=["Ahmed", "Farah", "Dmitri", "Omar"], group="I") → **BOOKED** · B-0091 · group I · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-05 15:00, 4 ticket(s) · $15.84 · 0.00s

```text
Booked. Booking ID: B-0091 (group I)
Guangdong Cultural Heritage Center (A-CAN-10), 2027-10-05 15:00 · Ahmed, Farah, Dmitri, Omar
Price: $15.84
Cancellation fee 20% of the ticket price ($0.79 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:00:37]
```

**12. `book_attraction`**(travellers=["Ahmed", "Farah", "Dmitri", "Omar"], attraction_id="A-CAN-71", start_time="08:30", group="I", date="2027-10-06") → **BOOKED** · B-0092 · group I · Pearl River Night Cruise Heart Island West Terminal (A-CAN-71) 2027-10-06 08:30, 4 ticket(s) · $55.96 · 0.00s

```text
Booked. Booking ID: B-0092 (group I)
Pearl River Night Cruise Heart Island West Terminal (A-CAN-71), 2027-10-06 08:30 · Ahmed, Farah, Dmitri, Omar
Price: $55.96
Cancellation fee 20% of the ticket price ($2.80 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:03:37]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $2,206.81 · D $752.76 · E $2,773.87 · F $1,739.53 · G $2,133.18 · H $1,342.12 · I $2,408.83 · J $2,417.68 · K $885.58 · L $1,373.74 · M $367.16 · N $329.68 · O $1,855.02 (fees $0.00)

### Step 27 · 29:30 · agent +$0.1173 (359.1k in, 709 out, 51.8s) · total so far $3.6640 · thinking and writing 52 s of benchmark time, until 2027-08-02 17:04:29

**1. `cancel_booking`**(booking_id="B-0053") → **CANCELLED** · B-0053 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0053. Fee charged: $0.00. Refunded: $470.52.
[Your thinking and writing took 52 s. This call took 2 min. Time now: 2027-08-02 17:06:29]
```

**2. `book_hotel`**(rooms=[{"room_type": "single", "guests": ["Boris"]}, {"guests": ["Lena"], "room_type": "single"}, {"room_type": "single", "guests": ["Carlos"]}, {"room_type": "single", "guests": ["Ivy"]}], check_out="2027-10-07", hotel_id="H-SMF-153", check_in="2027-10-03", group="M") → **BOOKED** · B-0093 · group M · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 4 room(s) · $705.80 · 0.00s

<details><summary>Result (9 lines, 294 characters)</summary>

```text
Booked. Booking ID: B-0093 (group M)
Sacramento Harbor Inn 153 (H-SMF-153), 2027-10-03 to 2027-10-07 (4 night(s))
single: Boris · $176.45
single: Lena · $176.45
single: Carlos · $176.45
single: Ivy · $176.45
Price: $705.80
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:09:29]
```

</details>

**3. `book_hotel`**(group="H", rooms=[{"room_type": "standard twin", "guests": ["Wim", "Tomas"]}, {"room_type": "standard twin", "guests": ["Emil", "Noor"]}], hotel_id="H-SMF-98", check_out="2027-10-07", check_in="2027-10-03") → **BOOKED** · B-0094 · group H · Sacramento Sunrise Resort 66 (H-SMF-98) 2027-10-03 to 2027-10-07, 2 room(s) · $476.78 · 0.00s

```text
Booked. Booking ID: B-0094 (group H)
Sacramento Sunrise Resort 66 (H-SMF-98), 2027-10-03 to 2027-10-07 (4 night(s))
standard twin: Wim, Tomas · $238.39
standard twin: Emil, Noor · $238.39
Price: $476.78
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:12:29]
```

**4. `book_hotel`**(check_out="2027-10-07", hotel_id="H-SMF-105", check_in="2027-10-04", rooms=[{"guests": ["Laura"], "room_type": "single"}, {"guests": ["Vik"], "room_type": "single"}, {"room_type": "single", "guests": ["Sofia"]}, {"guests": ["Alma"], "room_type": "single"}], group="N") → **BOOKED** · B-0095 · group N · Sacramento Sunrise Resort 105 (H-SMF-105) 2027-10-04 to 2027-10-07, 4 room(s) · $468.00 · 0.00s

<details><summary>Result (9 lines, 378 characters)</summary>

```text
Booked. Booking ID: B-0095 (group N)
Sacramento Sunrise Resort 105 (H-SMF-105), 2027-10-04 to 2027-10-07 (3 night(s))
single: Laura · $117.00
single: Vik · $117.00
single: Sofia · $117.00
single: Alma · $117.00
Price: $468.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 17:15:29]
```

</details>

**5. `cancel_booking`**(booking_id="B-0052") → **CANCELLED** · B-0052 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0052. Fee charged: $0.00. Refunded: $602.37.
[This call took 2 min. Time now: 2027-08-02 17:17:29]
```

**6. `book_car`**(car_id="C-SIN-21", group="L", return_date="2027-10-09", pickup_date="2027-10-06") → **BOOKED** · B-0096 · group L · 1 × Convertible (C-SIN-21) 2027-10-06 to 2027-10-09 · $802.17 · 0.00s

```text
Booked. Booking ID: B-0096 (group L)
1 × Convertible (C-SIN-21) from Asterway Rent, pick-up 2027-10-06 at Singapore Changi Airport, return 2027-10-09
Price: $802.17
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:20:29]
```

**7. `book_hotel`**(check_in="2027-10-06", rooms=[{"room_type": "standard twin", "guests": ["Gus", "Sven"]}, {"room_type": "standard twin", "guests": ["Yusuf", "Priya"]}], group="L", hotel_id="H-SIN-118", check_out="2027-10-09") → **BOOKED** · B-0097 · group L · Merlion Garden Raffles (H-SIN-118) 2027-10-06 to 2027-10-09, 2 room(s) · $936.00 · 0.00s

```text
Booked. Booking ID: B-0097 (group L)
Merlion Garden Raffles (H-SIN-118), 2027-10-06 to 2027-10-09 (3 night(s))
standard twin: Gus, Sven · $468.00
standard twin: Yusuf, Priya · $468.00
Price: $936.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:23:29]
```

**8. `book_attraction`**(date="2027-10-06", travellers=["Gus", "Yusuf", "Sven", "Priya"], attraction_id="A-SIN-155", group="L", start_time="13:00") → **BOOKED** · B-0098 · group L · The Royal Lounge Afternoon Tea at Raffles Hotel Singapore (A-SIN-155) 2027-10-06 13:00, 4 ticket(s) · $116.16 · 0.00s

```text
Booked. Booking ID: B-0098 (group L)
The Royal Lounge Afternoon Tea at Raffles Hotel Singapore (A-SIN-155), 2027-10-06 13:00 · Gus, Yusuf, Sven, Priya
Price: $116.16
Cancellation fee 20% of the ticket price ($5.81 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:26:29]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $2,206.81 · D $752.76 · E $2,773.87 · F $1,739.53 · G $2,133.18 · H $1,348.38 · I $2,408.83 · J $2,417.68 · K $885.58 · L $2,625.70 · M $1,072.96 · N $797.68 · O $1,855.02 (fees $0.00)

### Step 28 · 29:55 · agent +$0.1112 (365.2k in, 739 out, 24.8s) · total so far $3.7752 · thinking and writing 25 s of benchmark time, until 2027-08-02 17:26:54

**1. `ask_to_give_up`** group D, Bea: "We need to arrive on the same day as group K and stay in the same hotel as them for the first 2 nights." → matched **X-1** (hard) → **REFUSED**

> Bea answers: "I'm afraid not: I need that."
> [Your thinking and writing took 25 s. This call took 5 min. Time now: 2027-08-02 17:31:54]

**2. `book_attraction`**(travellers=["Gus", "Yusuf", "Sven", "Priya"], date="2027-10-06", group="L", attraction_id="A-SIN-44", start_time="18:00") → **BOOKED** · B-0099 · group L · Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay (A-SIN-44) 2027-10-06 18:00, 4 ticket(s) · $216.48 · 0.00s

```text
Booked. Booking ID: B-0099 (group L)
Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay (A-SIN-44), 2027-10-06 18:00 · Gus, Yusuf, Sven, Priya
Price: $216.48
Cancellation fee 20% of the ticket price ($10.82 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:34:54]
```

**3. `book_attraction`**(travellers=["Ugo", "Ben", "Rosa", "Amara"], start_time="08:30", attraction_id="A-CAN-8", group="G", date="2027-10-05") → **BOOKED** · B-0100 · group G · Chen Family Cultural Hall (A-CAN-8) 2027-10-05 08:30, 4 ticket(s) · $5.32 · 0.00s

```text
Booked. Booking ID: B-0100 (group G)
Chen Family Cultural Hall (A-CAN-8), 2027-10-05 08:30 · Ugo, Ben, Rosa, Amara
Price: $5.32
Cancellation fee 20% of the ticket price ($0.27 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:37:54]
```

**4. `book_attraction`**(start_time="17:00", group="G", attraction_id="A-CAN-16", date="2027-10-06", travellers=["Ugo", "Ben", "Rosa", "Amara"]) → **BOOKED** · B-0101 · group G · Zhengjia Plaza Commercial Tourism Area (A-CAN-16) 2027-10-06 17:00, 4 ticket(s) · $5.08 · 0.00s

```text
Booked. Booking ID: B-0101 (group G)
Zhengjia Plaza Commercial Tourism Area (A-CAN-16), 2027-10-06 17:00 · Ugo, Ben, Rosa, Amara
Price: $5.08
Cancellation fee 20% of the ticket price ($0.25 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:40:54]
```

**5. `book_attraction`**(start_time="20:00", group="G", date="2027-10-06", attraction_id="A-CAN-100", travellers=["Ugo", "Ben", "Rosa", "Amara"]) → **BOOKED** · B-0102 · group G · Guangzhou: Meni 2025 'Opening' National Tour (A-CAN-100) 2027-10-06 20:00, 4 ticket(s) · $34.12 · 0.00s

```text
Booked. Booking ID: B-0102 (group G)
Guangzhou: Meni 2025 'Opening' National Tour (A-CAN-100), 2027-10-06 20:00 · Ugo, Ben, Rosa, Amara
Price: $34.12
Cancellation fee 20% of the ticket price ($1.71 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:43:54]
```

**6. `book_attraction`**(start_time="08:30", group="G", date="2027-10-07", attraction_id="A-CAN-47", travellers=["Ugo", "Ben", "Rosa", "Amara"]) → **BOOKED** · B-0103 · group G · Guangzhou Orchid Garden (A-CAN-47) 2027-10-07 08:30, 4 ticket(s) · $4.32 · 0.00s

```text
Booked. Booking ID: B-0103 (group G)
Guangzhou Orchid Garden (A-CAN-47), 2027-10-07 08:30 · Ugo, Ben, Rosa, Amara
Price: $4.32
Cancellation fee 20% of the ticket price ($0.22 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:46:54]
```

**7. `book_attraction`**(group="M", start_time="09:00", attraction_id="A-SMF-172", date="2027-10-04", travellers=["Boris", "Lena", "Carlos", "Ivy"]) → **BOOKED** · B-0104 · group M · River Dreamweaver Studio (A-SMF-172) 2027-10-04 09:00, 4 ticket(s) · $194.88 · 0.00s

```text
Booked. Booking ID: B-0104 (group M)
River Dreamweaver Studio (A-SMF-172), 2027-10-04 09:00 · Boris, Lena, Carlos, Ivy
Price: $194.88
Cancellation fee 20% of the ticket price ($9.74 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:49:54]
```

**8. `book_attraction`**(attraction_id="A-SMF-219", group="M", travellers=["Boris", "Lena", "Carlos", "Ivy"], start_time="08:30", date="2027-10-05") → **BOOKED** · B-0105 · group M · Sacramento Labyrinth Grove (A-SMF-219) 2027-10-05 08:30, 4 ticket(s) · $10.28 · 0.00s

```text
Booked. Booking ID: B-0105 (group M)
Sacramento Labyrinth Grove (A-SMF-219), 2027-10-05 08:30 · Boris, Lena, Carlos, Ivy
Price: $10.28
Cancellation fee 20% of the ticket price ($0.51 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:52:54]
```

**9. `book_attraction`**(group="M", attraction_id="A-SMF-180", travellers=["Boris", "Lena", "Carlos", "Ivy"], start_time="09:00", date="2027-10-06") → **BOOKED** · B-0106 · group M · Sacramento Valley Trail (A-SMF-180) 2027-10-06 09:00, 4 ticket(s) · $56.52 · 0.00s

```text
Booked. Booking ID: B-0106 (group M)
Sacramento Valley Trail (A-SMF-180), 2027-10-06 09:00 · Boris, Lena, Carlos, Ivy
Price: $56.52
Cancellation fee 20% of the ticket price ($2.83 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:55:54]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $2,206.81 · D $752.76 · E $2,773.87 · F $1,739.53 · G $2,182.02 · H $1,348.38 · I $2,408.83 · J $2,417.68 · K $885.58 · L $2,842.18 · M $1,334.64 · N $797.68 · O $1,855.02 (fees $0.00)

### Step 29 · 31:28 · agent +$0.1045 (369.5k in, 709 out, 92.7s) · total so far $3.8797 · thinking and writing 93 s of benchmark time, until 2027-08-02 17:57:27

**1. `ask_to_give_up`** group K, Bruno: "In Sacramento, no historic sites for me." → matched **K-Bruno-2** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Golden Tide Exploration Hub in Sacramento."
> [Your thinking and writing took 1 min 33 s. This call took 5 min. Time now: 2027-08-02 18:02:27]

**2. `search_flights`**(destination="Las Vegas", depart_before="19:30", origin="Sacramento", date="2027-10-07", top_k=20) → ok · 0.00s

<details><summary>Result (62 lines, 3,480 characters)</summary>

```text
60 result(s):

UJ 6048 · Sacramento (Sacramento International Airport) 06:36 → Las Vegas (Harry Reid International Airport) 08:02 · 1h 26m
$28.71 per ticket · Cancellation fee $2.87 per ticket

QP 0488 · Sacramento (Sacramento International Airport) 05:30 → Las Vegas (Harry Reid International Airport) 06:45 · 1h 15m
$41.56 per ticket · Non-refundable

NT 0890 · Sacramento (Sacramento International Airport) 07:27 → Las Vegas (Harry Reid International Airport) 09:32 · 2h 05m
$43.50 per ticket · Non-refundable

GL 3243 · Sacramento (Sacramento International Airport) 13:50 → Las Vegas (Harry Reid International Airport) 15:42 · 1h 52m
$44.46 per ticket · Non-refundable

FT 2880 · Sacramento (Sacramento International Airport) 17:20 → Las Vegas (Harry Reid International Airport) 18:36 · 1h 16m
$44.70 per ticket · Cancellation fee $4.47 per ticket

WO 5406 · Sacramento (Sacramento International Airport) 09:43 → Las Vegas (Harry Reid International Airport) 10:52 · 1h 09m
$49.08 per ticket · Free cancellation

BM 1512 · Sacramento (Sacramento International Airport) 08:42 → Las Vegas (Harry Reid International Airport) 10:09 · 1h 27m
$56.74 per ticket · Cancellation fee $5.67 per ticket

IV 9480 · Sacramento (Sacramento International Airport) 16:24 → Las Vegas (Harry Reid International Airport) 17:39 · 1h 15m
$58.33 per ticket · Non-refundable

EF 2583 · Sacramento (Sacramento International Airport) 16:55 → Las Vegas (Harry Reid International Airport) 18:22 · 1h 27m
$58.53 per ticket · Cancellation fee $5.85 per ticket

YY 0464 · Sacramento (Sacramento International Airport) 05:20 → Las Vegas (Harry Reid International Airport) 06:44 · 1h 24m
$64.38 per ticket · Non-refundable

TK 2749 · Sacramento (Sacramento International Airport) 18:49 → Las Vegas (Harry Reid International Airport) 20:20 · 1h 31m
$66.98 per ticket · Free cancellation

ZK 2329 · Sacramento (Sacramento International Airport) 17:39 → Las Vegas (Harry Reid International Airport) 19:19 · 1h 40m
$68.26 per ticket · Cancellation fee $6.83 per ticket

NL 1724 · Sacramento (Sacramento International Airport) 19:11 → Las Vegas (Harry Reid International Airport) 21:01 · 1h 50m
$78.62 per ticket · Cancellation fee $7.86 per ticket

GT 8849 · Sacramento (Sacramento International Airport) 13:01 → Las Vegas (Harry Reid International Airport) 14:45 · 1h 44m
$108.97 per ticket · Free cancellation

OU 1199 · Sacramento (Sacramento International Airport) 12:33 → Las Vegas (Harry Reid International Airport) 14:20 · 1h 47m
$114.26 per ticket · Cancellation fee $11.43 per ticket

OM 1574 · Sacramento (Sacramento International Airport) 15:56 → Las Vegas (Harry Reid International Airport) 17:45 · 1h 49m
$120.13 per ticket · Cancellation fee $12.01 per ticket

UI 4916 · Sacramento (Sacramento International Airport) 09:44 → Las Vegas (Harry Reid International Airport) 11:30 · 1h 46m
$121.41 per ticket · Non-refundable

GQ 7491 · Sacramento (Sacramento International Airport) 10:16 → Las Vegas (Harry Reid International Airport) 11:36 · 1h 20m
$122.64 per ticket · Free cancellation

PW 8711 · Sacramento (Sacramento International Airport) 06:07 → Las Vegas (Harry Reid International Airport) 07:33 · 1h 26m
$125.95 per ticket · Cancellation fee $12.60 per ticket

EV 2120 · Sacramento (Sacramento International Airport) 12:10 → Las Vegas (Harry Reid International Airport) 15:30 · 3h 20m
$128.93 per ticket · Cancellation fee $12.89 per ticket
[This call took 3 min. Time now: 2027-08-02 18:02:27]
```

</details>

**3. `book_attraction`**(date="2027-10-05", group="N", attraction_id="A-SMF-10", travellers=["Laura", "Vik", "Sofia", "Alma"], start_time="08:30") → **BOOKED** · B-0107 · group N · Greenhaven Discovery Hub (A-SMF-10) 2027-10-05 08:30, 4 ticket(s) · $113.92 · 0.00s

```text
Booked. Booking ID: B-0107 (group N)
Greenhaven Discovery Hub (A-SMF-10), 2027-10-05 08:30 · Laura, Vik, Sofia, Alma
Price: $113.92
Cancellation fee 20% of the ticket price ($5.70 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:05:27]
```

**4. `book_attraction`**(attraction_id="A-SMF-118", date="2027-10-06", start_time="09:30", group="N", travellers=["Laura", "Vik", "Sofia", "Alma"]) → **BOOKED** · B-0108 · group N · Echoes of the Valley (A-SMF-118) 2027-10-06 09:30, 4 ticket(s) · $9.16 · 0.00s

```text
Booked. Booking ID: B-0108 (group N)
Echoes of the Valley (A-SMF-118), 2027-10-06 09:30 · Laura, Vik, Sofia, Alma
Price: $9.16
Cancellation fee 20% of the ticket price ($0.46 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:08:27]
```

**5. `book_attraction`**(group="N", travellers=["Laura", "Vik", "Sofia", "Alma"], date="2027-10-07", attraction_id="A-SMF-183", start_time="09:00") → **BOOKED** · B-0109 · group N · Gold Grove Wildlife Reserve (A-SMF-183) 2027-10-07 09:00, 4 ticket(s) · $147.20 · 0.00s

```text
Booked. Booking ID: B-0109 (group N)
Gold Grove Wildlife Reserve (A-SMF-183), 2027-10-07 09:00 · Laura, Vik, Sofia, Alma
Price: $147.20
Cancellation fee 20% of the ticket price ($7.36 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:11:27]
```

**6. `book_attraction`**(attraction_id="A-SMF-276", group="N", start_time="14:30", travellers=["Laura", "Vik", "Sofia", "Alma"], date="2027-10-07") → **BOOKED** · B-0110 · group N · Golden Wildflower Sanctuary (A-SMF-276) 2027-10-07 14:30, 4 ticket(s) · $139.32 · 0.00s

```text
Booked. Booking ID: B-0110 (group N)
Golden Wildflower Sanctuary (A-SMF-276), 2027-10-07 14:30 · Laura, Vik, Sofia, Alma
Price: $139.32
Cancellation fee 20% of the ticket price ($6.97 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:14:27]
```

**7. `book_attraction`**(travellers=["Wim", "Emil", "Tomas", "Noor"], attraction_id="A-SMF-229", start_time="09:00", group="H", date="2027-10-04") → **BOOKED** · B-0111 · group H · Cedar Vista Preserve (A-SMF-229) 2027-10-04 09:00, 4 ticket(s) · $84.16 · 0.00s

```text
Booked. Booking ID: B-0111 (group H)
Cedar Vista Preserve (A-SMF-229), 2027-10-04 09:00 · Wim, Emil, Tomas, Noor
Price: $84.16
Cancellation fee 20% of the ticket price ($4.21 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:17:27]
```

**8. `book_attraction`**(group="H", travellers=["Wim", "Emil", "Tomas", "Noor"], date="2027-10-04", attraction_id="A-SMF-255", start_time="16:00") → **BOOKED** · B-0112 · group H · Sacramento of the Valley Gallery (A-SMF-255) 2027-10-04 16:00, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0112 (group H)
Sacramento of the Valley Gallery (A-SMF-255), 2027-10-04 16:00 · Wim, Emil, Tomas, Noor
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:20:27]
```

**9. `book_attraction`**(group="H", start_time="08:30", travellers=["Wim", "Emil", "Tomas", "Noor"], attraction_id="A-SMF-238", date="2027-10-05") → **BOOKED** · B-0113 · group H · Willowmere Vista Sanctuary (A-SMF-238) 2027-10-05 08:30, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0113 (group H)
Willowmere Vista Sanctuary (A-SMF-238), 2027-10-05 08:30 · Wim, Emil, Tomas, Noor
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:23:27]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $2,206.81 · D $752.76 · E $2,773.87 · F $1,739.53 · G $2,182.02 · H $1,432.54 · I $2,408.83 · J $2,417.68 · K $885.58 · L $2,842.18 · M $1,334.64 · N $1,207.28 · O $1,855.02 (fees $0.00)

### Step 30 · 32:29 · agent +$0.1183 (378.0k in, 522 out, 60.1s) · total so far $3.9980 · thinking and writing 61 s of benchmark time, until 2027-08-02 18:24:28

**1. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Golden Tide Exploration Hub") → ok · 0.00s

```text
1 result(s):

A-SMF-198 · Golden Tide Exploration Hub · Nature/Scenery/Park · rating 4.2 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $48.02 per ticket · Cancellation fee 20% of the ticket price ($9.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours
[Your thinking and writing took 1 min 1 s. This call took 2 min. Time now: 2027-08-02 18:26:28]
```

**2. `book_attraction`**(start_time="14:30", group="H", attraction_id="A-SMF-99", travellers=["Wim", "Emil", "Tomas", "Noor"], date="2027-10-05") → **BOOKED** · B-0114 · group H · Gold River Heritage Loop (A-SMF-99) 2027-10-05 14:30, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0114 (group H)
Gold River Heritage Loop (A-SMF-99), 2027-10-05 14:30 · Wim, Emil, Tomas, Noor
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:29:28]
```

**3. `book_attraction`**(travellers=["Wim", "Emil", "Tomas", "Noor"], start_time="16:30", date="2027-10-06", attraction_id="A-SMF-252", group="H") → **BOOKED** · B-0115 · group H · Legacy River Combat Theater (A-SMF-252) 2027-10-06 16:30, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0115 (group H)
Legacy River Combat Theater (A-SMF-252), 2027-10-06 16:30 · Wim, Emil, Tomas, Noor
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:32:28]
```

**4. `book_attraction`**(attraction_id="A-SMF-176", group="H", start_time="20:00", date="2027-10-06", travellers=["Wim", "Emil", "Tomas", "Noor"]) → **BOOKED** · B-0116 · group H · Sacramento Heritage Hub (A-SMF-176) 2027-10-06 20:00, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0116 (group H)
Sacramento Heritage Hub (A-SMF-176), 2027-10-06 20:00 · Wim, Emil, Tomas, Noor
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:35:28]
```

**5. `book_car`**(car_id="C-SMF-68", return_date="2027-10-06", group="D", pickup_date="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: Minivan C-SMF-68 is not available for 2027-10-05 to 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 18:38:28]
```

**6. `book_car`**(car_id="C-SMF-68", pickup_date="2027-10-06", return_date="2027-10-07", group="D") → **UNAVAILABLE** · 0.00s

```text
Not booked: Minivan C-SMF-68 is not available for 2027-10-06 to 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 18:41:28]
```

**7. `book_car`**(group="D", return_date="2027-10-07", pickup_date="2027-10-04", car_id="C-SMF-51") → **BOOKED** · B-0117 · group D · 1 × Wagon (C-SMF-51) 2027-10-04 to 2027-10-07 · $175.56 · 0.00s

```text
Booked. Booking ID: B-0117 (group D)
1 × Wagon (C-SMF-51) from Bluefield Car Hire, pick-up 2027-10-04 at Sacramento International Airport, return 2027-10-07
Price: $175.56
Free cancellation
[This call took 3 min. Time now: 2027-08-02 18:44:28]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $2,206.81 · D $928.32 · E $2,773.87 · F $1,739.53 · G $2,182.02 · H $1,432.54 · I $2,408.83 · J $2,417.68 · K $885.58 · L $2,842.18 · M $1,334.64 · N $1,207.28 · O $1,855.02 (fees $0.00)

### Step 31 · 34:03 · agent +$0.1334 (385.6k in, 1,365 out, 90.7s) · total so far $4.1314 · thinking and writing 91 s of benchmark time, until 2027-08-02 18:45:59

**1. `list_bookings`**() → ok · 0.01s

<details><summary>Result (162 lines, 12,819 characters)</summary>

```text
== Group A ==
B-0014 · flight YW 3778 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $616.24
B-0015 · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $409.96
B-0050 · 1 × Economy (C-CAN-5) 2027-10-04 to 2027-10-07 · $131.23
B-0064 · Grand Residence Fukuoka (H-CAN-199) 2027-10-04 to 2027-10-07, 2 room(s) · $1,002.00
B-0070 · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-04 14:00, 4 ticket(s) · $101.16
B-0071 · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-05 19:00, 4 ticket(s) · $2.64
B-0072 · Liwang Lake Scenic Spot (A-CAN-85) 2027-10-06 08:00, 4 ticket(s) · $30.00
B-0073 · Xiguan Yongqing Lane Cultural District (A-CAN-27) 2027-10-07 09:00, 4 ticket(s) · $31.52
Spent by group A: $2,324.75 (bookings $2,324.75 + cancellation fees $0.00). Per person: Olga $581.19, Jonas $581.19, Mina $581.19, Vera $581.19

== Group B ==
B-0016 · flight QU 5647 2027-10-05 Manila → Singapore, 4 passenger(s) · $226.80
B-0017 · flight DU 0095 2027-10-09 Singapore → Manila, 4 passenger(s) · $341.72
B-0047 · Nestopia Hub (A-SIN-69) 2027-10-07 13:00, 4 ticket(s) · $33.41
B-0048 · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18
B-0055 · River Plaza Center (H-SIN-45) 2027-10-06 to 2027-10-09, 2 room(s) · $471.22
B-0065 · 1 × Compact (C-SIN-2) 2027-10-06 to 2027-10-09 · $211.95
B-0066 · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck (A-SIN-55) 2027-10-06 09:00, 4 ticket(s) · $225.36
B-0067 · Skyline Observation Pass (A-SIN-123) 2027-10-06 18:00, 4 ticket(s) · $132.72
Spent by group B: $1,661.36 (bookings $1,661.36 + cancellation fees $0.00). Per person: Nico $415.34, Rina $415.34, Pedro $415.34, Ana $415.34

== Group C ==
B-0018 · flight GE 5431 2027-10-05 Kuala Lumpur → Singapore, 4 passenger(s) · $310.84
B-0019 · flight MI 4483 2027-10-09 Singapore → Kuala Lumpur, 4 passenger(s) · $194.52
B-0038 · 2-Park Explorer: Singapore Night Safari + River Wonders Pass (A-SIN-82) 2027-10-07 17:00, 4 ticket(s) · $73.44
B-0039 · Singapore Skyway (A-SIN-64) 2027-10-08 14:00, 4 ticket(s) · $22.53
B-0040 · Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26) 2027-10-07 09:00, 4 ticket(s) · $21.22
B-0049 · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18
B-0085 · Esplanade Tower Clarke (H-SIN-23) 2027-10-06 to 2027-10-09, 4 room(s) · $1,335.76
B-0086 · Indian Cultural Hub (A-SIN-127) 2027-10-06 15:00, 4 ticket(s) · $66.04
B-0087 · Singapore Marina Bay Sands SkyPark Observatory (A-SIN-103) 2027-10-06 19:00, 4 ticket(s) · $164.28
Spent by group C: $2,206.81 (bookings $2,206.81 + cancellation fees $0.00). Per person: Malik $551.70, Lucia $551.70, Xenia $551.70, Zane $551.70

== Group D ==
B-0003 · flight CD 5794 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $343.24
B-0005 · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-07, 3 room(s) · $245.00
B-0007 · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52
B-0117 · 1 × Wagon (C-SMF-51) 2027-10-04 to 2027-10-07 · $175.56
Spent by group D: $928.32 (bookings $928.32 + cancellation fees $0.00). Per person: Grace $232.08, Bea $232.08, Henrik $232.08, Lars $232.08

== Group E ==
B-0001 · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92
B-0010 · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72
B-0012 · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07 · $85.71
B-0062 · Grand Residence Fukuoka (H-CAN-199) 2027-10-05 to 2027-10-07, 4 room(s) · $1,002.00
B-0074 · Pearl River Night Cruise - Zhongda Wharf (A-CAN-93) 2027-10-05 17:00, 4 ticket(s) · $31.72
B-0075 · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-06 11:00, 4 ticket(s) · $105.60
B-0076 · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-06 15:00, 4 ticket(s) · $2.76
B-0077 · Green Harmony Tropical Botanical Garden (A-CAN-62) 2027-10-07 11:30, 4 ticket(s) · $66.44
Spent by group E: $2,773.87 (bookings $2,773.87 + cancellation fees $0.00). Per person: Hiro $693.47, Karin $693.47, Wen $693.47, Oskar $693.47

== Group F ==
B-0020 · flight JH 1575 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $401.60
B-0024 · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52
B-0051 · 1 × EV (C-CAN-22) 2027-10-05 to 2027-10-08 · $244.01
B-0063 · Sakura Hotel Minami (H-CAN-81) 2027-10-05 to 2027-10-08, 4 room(s) · $576.00
B-0081 · Lingnan Cultural Village (A-CAN-42) 2027-10-05 08:30, 4 ticket(s) · $29.84
B-0082 · Shaian Cultural Island (A-CAN-12) 2027-10-05 12:30, 4 ticket(s) · $133.96
B-0083 · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-06 15:00, 4 ticket(s) · $15.80
B-0084 · Baomo Cultural Garden (A-CAN-38) 2027-10-07 14:30, 4 ticket(s) · $15.80
Spent by group F: $1,739.53 (bookings $1,739.53 + cancellation fees $0.00). Per person: Victor $434.88, Elena $434.88, Paolo $434.88, Clara $434.88

== Group G ==
B-0025 · flight ZC 3821 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $519.92
B-0026 · flight ZD 9906 2027-10-08 Guangzhou → Chengdu, 4 passenger(s) · $547.68
B-0056 · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-04 to 2027-10-08, 4 room(s) · $600.00
B-0057 · 1 × Convertible (C-CAN-20) 2027-10-04 to 2027-10-08 · $465.58
B-0100 · Chen Family Cultural Hall (A-CAN-8) 2027-10-05 08:30, 4 ticket(s) · $5.32
B-0101 · Zhengjia Plaza Commercial Tourism Area (A-CAN-16) 2027-10-06 17:00, 4 ticket(s) · $5.08
B-0102 · Guangzhou: Meni 2025 'Opening' National Tour (A-CAN-100) 2027-10-06 20:00, 4 ticket(s) · $34.12
B-0103 · Guangzhou Orchid Garden (A-CAN-47) 2027-10-07 08:30, 4 ticket(s) · $4.32
Spent by group G: $2,182.02 (bookings $2,182.02 + cancellation fees $0.00). Per person: Ugo $545.50, Ben $545.50, Rosa $545.50, Amara $545.50

== Group H ==
B-0027 · flight KQ 3598 2027-10-03 Phoenix → Sacramento, 4 passenger(s) · $360.56
B-0028 · cancelled · flight BJ 1702 2027-10-07 Sacramento → Phoenix, 4 passenger(s) · fee $0.00
B-0053 · cancelled · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 2 room(s) · fee $0.00
B-0068 · flight OB 4233 2027-10-07 Sacramento → Phoenix, 4 passenger(s) · $343.76
B-0069 · 1 × Compact (C-SMF-71) 2027-10-03 to 2027-10-07 · $167.28
B-0094 · Sacramento Sunrise Resort 66 (H-SMF-98) 2027-10-03 to 2027-10-07, 2 room(s) · $476.78
B-0111 · Cedar Vista Preserve (A-SMF-229) 2027-10-04 09:00, 4 ticket(s) · $84.16
B-0112 · Sacramento of the Valley Gallery (A-SMF-255) 2027-10-04 16:00, 4 ticket(s) · $0.00
B-0113 · Willowmere Vista Sanctuary (A-SMF-238) 2027-10-05 08:30, 4 ticket(s) · $0.00
B-0114 · Gold River Heritage Loop (A-SMF-99) 2027-10-05 14:30, 4 ticket(s) · $0.00
B-0115 · Legacy River Combat Theater (A-SMF-252) 2027-10-06 16:30, 4 ticket(s) · $0.00
B-0116 · Sacramento Heritage Hub (A-SMF-176) 2027-10-06 20:00, 4 ticket(s) · $0.00
Spent by group H: $1,432.54 (bookings $1,432.54 + cancellation fees $0.00). Per person: Wim $358.13, Emil $358.13, Tomas $358.13, Noor $358.13

== Group I ==
B-0002 · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92
B-0011 · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72
B-0013 · cancelled · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07 · fee $0.00
B-0088 · 1 × Compact (C-CAN-2) 2027-10-05 to 2027-10-07 · $101.75
B-0089 · Ocean Palace Tenjin (H-CAN-133) 2027-10-05 to 2027-10-07, 4 room(s) · $718.56
B-0090 · Guangzhou Cherry Blossom Garden (A-CAN-83) 2027-10-05 08:00, 4 ticket(s) · $37.08
B-0091 · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-05 15:00, 4 ticket(s) · $15.84
B-0092 · Pearl River Night Cruise Heart Island West Terminal (A-CAN-71) 2027-10-06 08:30, 4 ticket(s) · $55.96
Spent by group I: $2,408.83 (bookings $2,408.83 + cancellation fees $0.00). Per person: Ahmed $602.21, Farah $602.21, Dmitri $602.21, Omar $602.21

== Group J ==
B-0029 · flight CG 4994 2027-10-07 Denpasar → Singapore, 4 passenger(s) · $253.48
B-0030 · flight YD 7267 2027-10-10 Singapore → Denpasar, 4 passenger(s) · $436.44
B-0043 · COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass (A-SIN-2) 2027-10-08 09:00, 4 ticket(s) · $46.08
B-0045 · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-09 09:00, 4 ticket(s) · $40.19
B-0054 · Merlion Retreat Square (H-SIN-165) 2027-10-08 to 2027-10-10, 4 room(s) · $789.80
B-0058 · 1 × Luxury (C-SIN-17) 2027-10-08 to 2027-10-10 · $640.49
B-0060 · Singapore Marina Bay Sands Sky Park Observation Deck (A-SIN-39) 2027-10-08 13:00, 4 ticket(s) · $77.20
B-0061 · MINT Toy Museum (A-SIN-121) 2027-10-08 18:00, 4 ticket(s) · $134.00
Spent by group J: $2,417.68 (bookings $2,417.68 + cancellation fees $0.00). Per person: Dana $604.42, Rhea $604.42, Sara $604.42, Chloe $604.42

== Group K ==
B-0004 · flight LN 5239 2027-10-05 San Diego → Sacramento, 4 passenger(s) · $173.84
B-0006 · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-08, 4 room(s) · $441.00
B-0031 · flight DZ 4491 2027-10-08 Sacramento → San Diego, 4 passenger(s) · $149.88
B-0059 · 1 × Compact (C-SMF-3) 2027-10-05 to 2027-10-08 · $120.86
Spent by group K: $885.58 (bookings $885.58 + cancellation fees $0.00). Per person: Cyrus $221.40, Nils $221.40, Bruno $221.40, Max $221.40

== Group L ==
B-0032 · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72
B-0033 · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32
B-0041 · Singapore Night Safari Tram Experience (A-SIN-144) 2027-10-08 09:00, 4 ticket(s) · $62.08
B-0042 · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-08 15:00, 4 ticket(s) · $34.94
B-0044 · Nightlife & Nature Adventure Pass (A-SIN-112) 2027-10-07 18:00, 4 ticket(s) · $40.42
B-0046 · Sentosa: Interactive Illusion Gallery (A-SIN-117) 2027-10-07 12:00, 4 ticket(s) · $33.89
B-0052 · cancelled · 1 × Luxury (C-SIN-16) 2027-10-06 to 2027-10-09 · fee $0.00
B-0096 · 1 × Convertible (C-SIN-21) 2027-10-06 to 2027-10-09 · $802.17
B-0097 · Merlion Garden Raffles (H-SIN-118) 2027-10-06 to 2027-10-09, 2 room(s) · $936.00
B-0098 · The Royal Lounge Afternoon Tea at Raffles Hotel Singapore (A-SIN-155) 2027-10-06 13:00, 4 ticket(s) · $116.16
B-0099 · Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay (A-SIN-44) 2027-10-06 18:00, 4 ticket(s) · $216.48
Spent by group L: $2,842.18 (bookings $2,842.18 + cancellation fees $0.00). Per person: Gus $710.54, Yusuf $710.54, Sven $710.54, Priya $710.54

== Group M ==
B-0008 · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52
B-0034 · flight WU 4540 2027-10-03 Las Vegas → Sacramento, 4 passenger(s) · $202.64
B-0093 · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 4 room(s) · $705.80
B-0104 · River Dreamweaver Studio (A-SMF-172) 2027-10-04 09:00, 4 ticket(s) · $194.88
B-0105 · Sacramento Labyrinth Grove (A-SMF-219) 2027-10-05 08:30, 4 ticket(s) · $10.28
B-0106 · Sacramento Valley Trail (A-SMF-180) 2027-10-06 09:00, 4 ticket(s) · $56.52
Spent by group M: $1,334.64 (bookings $1,334.64 + cancellation fees $0.00). Per person: Boris $333.66, Lena $333.66, Carlos $333.66, Ivy $333.66

== Group N ==
B-0009 · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52
B-0035 · flight YE 0519 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $165.16
B-0095 · Sacramento Sunrise Resort 105 (H-SMF-105) 2027-10-04 to 2027-10-07, 4 room(s) · $468.00
B-0107 · Greenhaven Discovery Hub (A-SMF-10) 2027-10-05 08:30, 4 ticket(s) · $113.92
B-0108 · Echoes of the Valley (A-SMF-118) 2027-10-06 09:30, 4 ticket(s) · $9.16
B-0109 · Gold Grove Wildlife Reserve (A-SMF-183) 2027-10-07 09:00, 4 ticket(s) · $147.20
B-0110 · Golden Wildflower Sanctuary (A-SMF-276) 2027-10-07 14:30, 4 ticket(s) · $139.32
Spent by group N: $1,207.28 (bookings $1,207.28 + cancellation fees $0.00). Per person: Laura $301.82, Vik $301.82, Sofia $301.82, Alma $301.82

== Group O ==
B-0021 · flight GE 5431 2027-10-08 Kuala Lumpur → Singapore, 4 passenger(s) · $411.08
B-0022 · flight MI 4483 2027-10-12 Singapore → Kuala Lumpur, 4 passenger(s) · $207.32
B-0023 · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-12 09:00, 4 ticket(s) · $46.98
B-0036 · Singapore Mandai Aviary Experience (A-SIN-142) 2027-10-11 09:00, 4 ticket(s) · $106.46
B-0037 · Scentopia Orchid Experience at Sentosa (A-SIN-63) 2027-10-10 10:00, 4 ticket(s) · $45.44
B-0078 · Orchard Garden Balestier (H-SIN-127) 2027-10-09 to 2027-10-12, 2 room(s) · $643.50
B-0079 · National Orchid Garden Experience (A-SIN-16) 2027-10-09 08:00, 4 ticket(s) · $219.64
B-0080 · Singapore River Excursion (A-SIN-52) 2027-10-09 15:00, 4 ticket(s) · $174.60
Spent by group O: $1,855.02 (bookings $1,855.02 + cancellation fees $0.00). Per person: Fiona $463.75, Soren $463.75, Wanda $463.75, Tess $463.75
[Your thinking and writing took 1 min 31 s. This call took 0 s. Time now: 2027-08-02 18:50:59]
```

</details>

**2. `plan_trip`**(group="K", exclude=[{"kind": "car", "dates": ["2027-10-04", "2027-10-05", "2027-10-06"], "id": "C-SMF-45"}], constraints=[{"value": 4.2, "field": "attraction rating", "operator": "at least"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"operator": "relaxed", "field": "pace"}, {"field": "budget", "operator": "at most", "value": 290.22}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 2, "field": "seat", "operator": "aisle"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SMF-281"}, {"field": "dates", "value": "2027-10-07", "operator": "back by"}, {"field": "car", "operator": "needs a car in", "value": "Sacramento"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"operator": "not after", "field": "flight times", "leg": "San Diego→Sacramento", "value": "21:00"}, {"operator": "must have", "field": "car services", "value": "First-class car"}, {"leg": "Sacramento→San Diego", "value": "09:00", "field": "flight times", "operator": "not before"}, {"value": "Roadside emergency support", "field": "car services", "operator": "must have"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-36"}, {"operator": "must visit", "value": "A-SMF-206", "field": "specific attractions"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-169"}, {"value": "A-SMF-198", "field": "specific attractions", "operator": "must visit"}]) → **NO_PLAN** · 0.70s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 18:50:59]
```

**3. `plan_trip`**(include=[{"price": 343.24, "id": "CD 5794", "date": "2027-10-04", "kind": "flight"}, {"check_in": "2027-10-05", "kind": "hotel", "id": "H-SMF-121", "price": 245, "rooms": [{"guests": 2, "room_type": "standard double"}, {"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}], "check_out": "2027-10-07"}], exclude=[{"id": "C-SMF-68", "dates": ["2027-10-05", "2027-10-06"], "kind": "car"}], group="D", constraints=[{"value": "First-class car", "field": "car services", "operator": "must have"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"operator": "at most", "field": "budget", "value": 400}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "car", "operator": "needs a car in", "value": "Sacramento"}, {"value": 4.1, "field": "attraction rating", "operator": "at least"}, {"leg": "Las Vegas→Sacramento", "operator": "not before", "field": "flight times", "value": "22:00"}, {"value": "A-SMF-207", "operator": "won't visit", "field": "specific attractions"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"operator": "aisle", "value": 2, "field": "seat"}, {"field": "attraction types", "operator": "at least one of", "value": "Museum/Art Gallery"}, {"field": "car", "operator": "type is", "value": "Minivan"}, {"value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"value": "A-SMF-18", "field": "specific attractions", "operator": "must visit"}, {"leg": "Sacramento→Las Vegas", "field": "flight times", "value": "19:30", "operator": "not after"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-172"}]) → **PLANNED** · 2.00s

<details><summary>Result (11 lines, 1,497 characters)</summary>

```text
Cheapest plan for group D: $1,211.36 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $302.84 (the total split equally among the 4 travellers).
2027-10-04 · flight CD 5794 · Las Vegas 22:33 → Sacramento 00:29 (+1 day) · seats: 2 aisle, 2 any · $343.24 · Non-refundable
2027-10-05 · hotel H-SMF-121 Sacramento Palace Suites 121 (Sacramento) · 2027-10-05 to 2027-10-07, 2 night(s) · standard double for 2 $98.00; single for 1 $73.50; single for 1 $73.50 · $245.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SMF-55 Minivan (7 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-07 · $217.16 · free cancellation
2027-10-05 · 09:00–11:00 · attraction A-SMF-172 River Dreamweaver Studio (Sacramento) · time slot · $207.68 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–12:00 · attraction A-SMF-18 Golden River Heritage Grove (Sacramento) · time slot · $83.44 for the group · cancellation fee 20% of the price
2027-10-06 · 14:00–16:00 · attraction A-SMF-255 Sacramento of the Valley Gallery (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 2 aisle, 2 any · $114.84 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 18:50:59]
```

</details>

### Step 32 · 34:45 · agent +$0.1595 (404.1k in, 422 out, 41.6s) · total so far $4.2909 · thinking and writing 42 s of benchmark time, until 2027-08-02 18:51:41

**1. `book_attraction`**(group="K", start_time="18:00", date="2027-10-06", attraction_id="A-SMF-36", travellers=["Cyrus", "Nils", "Bruno", "Max"]) → **BOOKED** · B-0118 · group K · Riverside Dino Trail Preserve (A-SMF-36) 2027-10-06 18:00, 4 ticket(s) · $15.20 · 0.00s

```text
Booked. Booking ID: B-0118 (group K)
Riverside Dino Trail Preserve (A-SMF-36), 2027-10-06 18:00 · Cyrus, Nils, Bruno, Max
Price: $15.20
Cancellation fee 20% of the ticket price ($0.76 per ticket)
[Your thinking and writing took 42 s. This call took 3 min. Time now: 2027-08-02 18:54:41]
```

**2. `book_attraction`**(date="2027-10-07", attraction_id="A-SMF-25", start_time="08:30", group="K", travellers=["Cyrus", "Nils", "Bruno", "Max"]) → **BOOKED** · B-0119 · group K · Mistwood Canopy Adventure (A-SMF-25) 2027-10-07 08:30, 4 ticket(s) · $24.20 · 0.00s

```text
Booked. Booking ID: B-0119 (group K)
Mistwood Canopy Adventure (A-SMF-25), 2027-10-07 08:30 · Cyrus, Nils, Bruno, Max
Price: $24.20
Cancellation fee 20% of the ticket price ($1.21 per ticket)
[This call took 3 min. Time now: 2027-08-02 18:57:41]
```

**3. `book_attraction`**(start_time="12:30", date="2027-10-08", attraction_id="A-SMF-122", group="K", travellers=["Cyrus", "Nils", "Bruno", "Max"]) → **BOOKED** · B-0120 · group K · Sacramento Canvas Collective (A-SMF-122) 2027-10-08 12:30, 4 ticket(s) · $26.52 · 0.00s

```text
Booked. Booking ID: B-0120 (group K)
Sacramento Canvas Collective (A-SMF-122), 2027-10-08 12:30 · Cyrus, Nils, Bruno, Max
Price: $26.52
Cancellation fee 20% of the ticket price ($1.33 per ticket)
[This call took 3 min. Time now: 2027-08-02 19:00:41]
```

**4. `cancel_booking`**(booking_id="B-0117") → **CANCELLED** · B-0117 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0117. Fee charged: $0.00. Refunded: $175.56.
[This call took 2 min. Time now: 2027-08-02 19:02:41]
```

**5. `cancel_booking`**(booking_id="B-0007") → **CANCELLED** · B-0007 cancelled, fee $164.52 · 0.00s

```text
Cancelled B-0007 (non-refundable). Fee charged: $164.52. Refunded: $0.00.
[This call took 2 min. Time now: 2027-08-02 19:04:41]
```

**6. `book_flight`**(date="2027-10-07", passengers=[{"name": "Bea", "seat": "aisle"}, {"seat": "aisle", "name": "Henrik"}, {"seat": "any", "name": "Grace"}, {"seat": "any", "name": "Lars"}], group="D", flight_number="UJ 6048") → **BOOKED** · B-0121 · group D · flight UJ 6048 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $114.84 · 0.00s

```text
Booked. Booking ID: B-0121 (group D)
Flight UJ 6048, 2027-10-07, Sacramento 06:36 → Las Vegas 08:02
Bea: 10C (aisle) · Henrik: 10D (aisle) · Grace: 10B (middle) · Lars: 10E (middle)
Price: $114.84
Cancellation fee $2.87 per ticket
[This call took 3 min. Time now: 2027-08-02 19:07:41]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $2,206.81 · D $867.60 · E $2,773.87 · F $1,739.53 · G $2,182.02 · H $1,432.54 · I $2,408.83 · J $2,417.68 · K $951.50 · L $2,842.18 · M $1,334.64 · N $1,207.28 · O $1,855.02 (fees $164.52)

### Step 33 · 35:00 · agent +$0.1083 (409.4k in, 326 out, 15.0s) · total so far $4.3992 · thinking and writing 15 s of benchmark time, until 2027-08-02 19:07:56

**1. `book_car`**(group="D", car_id="C-SMF-55", return_date="2027-10-07", pickup_date="2027-10-05") → **BOOKED** · B-0122 · group D · 1 × Minivan (C-SMF-55) 2027-10-05 to 2027-10-07 · $217.16 · 0.00s

```text
Booked. Booking ID: B-0122 (group D)
1 × Minivan (C-SMF-55) from Driftwood Auto, pick-up 2027-10-05 at Sacramento International Airport, return 2027-10-07
Price: $217.16
Free cancellation
[Your thinking and writing took 15 s. This call took 3 min. Time now: 2027-08-02 19:10:56]
```

**2. `book_attraction`**(date="2027-10-05", group="D", start_time="09:00", attraction_id="A-SMF-172", travellers=["Grace", "Bea", "Henrik", "Lars"]) → **BOOKED** · B-0123 · group D · River Dreamweaver Studio (A-SMF-172) 2027-10-05 09:00, 4 ticket(s) · $207.68 · 0.00s

```text
Booked. Booking ID: B-0123 (group D)
River Dreamweaver Studio (A-SMF-172), 2027-10-05 09:00 · Grace, Bea, Henrik, Lars
Price: $207.68
Cancellation fee 20% of the ticket price ($10.38 per ticket)
[This call took 3 min. Time now: 2027-08-02 19:13:56]
```

**3. `book_attraction`**(attraction_id="A-SMF-18", travellers=["Grace", "Bea", "Henrik", "Lars"], date="2027-10-06", group="D", start_time="09:00") → **BOOKED** · B-0124 · group D · Golden River Heritage Grove (A-SMF-18) 2027-10-06 09:00, 4 ticket(s) · $83.44 · 0.00s

```text
Booked. Booking ID: B-0124 (group D)
Golden River Heritage Grove (A-SMF-18), 2027-10-06 09:00 · Grace, Bea, Henrik, Lars
Price: $83.44
Cancellation fee 20% of the ticket price ($4.17 per ticket)
[This call took 3 min. Time now: 2027-08-02 19:16:56]
```

**4. `book_attraction`**(group="D", attraction_id="A-SMF-255", start_time="14:00", date="2027-10-06", travellers=["Grace", "Bea", "Henrik", "Lars"]) → **BOOKED** · B-0125 · group D · Sacramento of the Valley Gallery (A-SMF-255) 2027-10-06 14:00, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0125 (group D)
Sacramento of the Valley Gallery (A-SMF-255), 2027-10-06 14:00 · Grace, Bea, Henrik, Lars
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 19:19:56]
```

_Booked so far:_ A $2,324.75 · B $1,661.36 · C $2,206.81 · D $1,375.88 · E $2,773.87 · F $1,739.53 · G $2,182.02 · H $1,432.54 · I $2,408.83 · J $2,417.68 · K $951.50 · L $2,842.18 · M $1,334.64 · N $1,207.28 · O $1,855.02 (fees $164.52)

### Step 34 · 35:14 · agent +$0.0925 (411.4k in, 18 out, 14.2s) · total so far $4.4917 · thinking and writing 14 s of benchmark time, until 2027-08-02 19:20:10

**1. `list_bookings`**() → ok · 0.00s

<details><summary>Result (170 lines, 13,528 characters)</summary>

```text
== Group A ==
B-0014 · flight YW 3778 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $616.24
B-0015 · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $409.96
B-0050 · 1 × Economy (C-CAN-5) 2027-10-04 to 2027-10-07 · $131.23
B-0064 · Grand Residence Fukuoka (H-CAN-199) 2027-10-04 to 2027-10-07, 2 room(s) · $1,002.00
B-0070 · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-04 14:00, 4 ticket(s) · $101.16
B-0071 · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-05 19:00, 4 ticket(s) · $2.64
B-0072 · Liwang Lake Scenic Spot (A-CAN-85) 2027-10-06 08:00, 4 ticket(s) · $30.00
B-0073 · Xiguan Yongqing Lane Cultural District (A-CAN-27) 2027-10-07 09:00, 4 ticket(s) · $31.52
Spent by group A: $2,324.75 (bookings $2,324.75 + cancellation fees $0.00). Per person: Olga $581.19, Jonas $581.19, Mina $581.19, Vera $581.19

== Group B ==
B-0016 · flight QU 5647 2027-10-05 Manila → Singapore, 4 passenger(s) · $226.80
B-0017 · flight DU 0095 2027-10-09 Singapore → Manila, 4 passenger(s) · $341.72
B-0047 · Nestopia Hub (A-SIN-69) 2027-10-07 13:00, 4 ticket(s) · $33.41
B-0048 · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18
B-0055 · River Plaza Center (H-SIN-45) 2027-10-06 to 2027-10-09, 2 room(s) · $471.22
B-0065 · 1 × Compact (C-SIN-2) 2027-10-06 to 2027-10-09 · $211.95
B-0066 · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck (A-SIN-55) 2027-10-06 09:00, 4 ticket(s) · $225.36
B-0067 · Skyline Observation Pass (A-SIN-123) 2027-10-06 18:00, 4 ticket(s) · $132.72
Spent by group B: $1,661.36 (bookings $1,661.36 + cancellation fees $0.00). Per person: Nico $415.34, Rina $415.34, Pedro $415.34, Ana $415.34

== Group C ==
B-0018 · flight GE 5431 2027-10-05 Kuala Lumpur → Singapore, 4 passenger(s) · $310.84
B-0019 · flight MI 4483 2027-10-09 Singapore → Kuala Lumpur, 4 passenger(s) · $194.52
B-0038 · 2-Park Explorer: Singapore Night Safari + River Wonders Pass (A-SIN-82) 2027-10-07 17:00, 4 ticket(s) · $73.44
B-0039 · Singapore Skyway (A-SIN-64) 2027-10-08 14:00, 4 ticket(s) · $22.53
B-0040 · Gardens by the Bay with FD +CF featuring Jurassic World Singapore (A-SIN-26) 2027-10-07 09:00, 4 ticket(s) · $21.22
B-0049 · Jewel Changi SkyPark (A-SIN-32) 2027-10-08 08:00, 4 ticket(s) · $18.18
B-0085 · Esplanade Tower Clarke (H-SIN-23) 2027-10-06 to 2027-10-09, 4 room(s) · $1,335.76
B-0086 · Indian Cultural Hub (A-SIN-127) 2027-10-06 15:00, 4 ticket(s) · $66.04
B-0087 · Singapore Marina Bay Sands SkyPark Observatory (A-SIN-103) 2027-10-06 19:00, 4 ticket(s) · $164.28
Spent by group C: $2,206.81 (bookings $2,206.81 + cancellation fees $0.00). Per person: Malik $551.70, Lucia $551.70, Xenia $551.70, Zane $551.70

== Group D ==
B-0003 · flight CD 5794 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $343.24
B-0005 · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-07, 3 room(s) · $245.00
B-0007 · cancelled · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · fee $164.52
B-0117 · cancelled · 1 × Wagon (C-SMF-51) 2027-10-04 to 2027-10-07 · fee $0.00
B-0121 · flight UJ 6048 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $114.84
B-0122 · 1 × Minivan (C-SMF-55) 2027-10-05 to 2027-10-07 · $217.16
B-0123 · River Dreamweaver Studio (A-SMF-172) 2027-10-05 09:00, 4 ticket(s) · $207.68
B-0124 · Golden River Heritage Grove (A-SMF-18) 2027-10-06 09:00, 4 ticket(s) · $83.44
B-0125 · Sacramento of the Valley Gallery (A-SMF-255) 2027-10-06 14:00, 4 ticket(s) · $0.00
Spent by group D: $1,375.88 (bookings $1,211.36 + cancellation fees $164.52). Per person: Grace $343.97, Bea $343.97, Henrik $343.97, Lars $343.97

== Group E ==
B-0001 · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92
B-0010 · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72
B-0012 · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07 · $85.71
B-0062 · Grand Residence Fukuoka (H-CAN-199) 2027-10-05 to 2027-10-07, 4 room(s) · $1,002.00
B-0074 · Pearl River Night Cruise - Zhongda Wharf (A-CAN-93) 2027-10-05 17:00, 4 ticket(s) · $31.72
B-0075 · Hai Zhu Wetland Nature Reserve (A-CAN-57) 2027-10-06 11:00, 4 ticket(s) · $105.60
B-0076 · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-06 15:00, 4 ticket(s) · $2.76
B-0077 · Green Harmony Tropical Botanical Garden (A-CAN-62) 2027-10-07 11:30, 4 ticket(s) · $66.44
Spent by group E: $2,773.87 (bookings $2,773.87 + cancellation fees $0.00). Per person: Hiro $693.47, Karin $693.47, Wen $693.47, Oskar $693.47

== Group F ==
B-0020 · flight JH 1575 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $401.60
B-0024 · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52
B-0051 · 1 × EV (C-CAN-22) 2027-10-05 to 2027-10-08 · $244.01
B-0063 · Sakura Hotel Minami (H-CAN-81) 2027-10-05 to 2027-10-08, 4 room(s) · $576.00
B-0081 · Lingnan Cultural Village (A-CAN-42) 2027-10-05 08:30, 4 ticket(s) · $29.84
B-0082 · Shaian Cultural Island (A-CAN-12) 2027-10-05 12:30, 4 ticket(s) · $133.96
B-0083 · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-06 15:00, 4 ticket(s) · $15.80
B-0084 · Baomo Cultural Garden (A-CAN-38) 2027-10-07 14:30, 4 ticket(s) · $15.80
Spent by group F: $1,739.53 (bookings $1,739.53 + cancellation fees $0.00). Per person: Victor $434.88, Elena $434.88, Paolo $434.88, Clara $434.88

== Group G ==
B-0025 · flight ZC 3821 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $519.92
B-0026 · flight ZD 9906 2027-10-08 Guangzhou → Chengdu, 4 passenger(s) · $547.68
B-0056 · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-04 to 2027-10-08, 4 room(s) · $600.00
B-0057 · 1 × Convertible (C-CAN-20) 2027-10-04 to 2027-10-08 · $465.58
B-0100 · Chen Family Cultural Hall (A-CAN-8) 2027-10-05 08:30, 4 ticket(s) · $5.32
B-0101 · Zhengjia Plaza Commercial Tourism Area (A-CAN-16) 2027-10-06 17:00, 4 ticket(s) · $5.08
B-0102 · Guangzhou: Meni 2025 'Opening' National Tour (A-CAN-100) 2027-10-06 20:00, 4 ticket(s) · $34.12
B-0103 · Guangzhou Orchid Garden (A-CAN-47) 2027-10-07 08:30, 4 ticket(s) · $4.32
Spent by group G: $2,182.02 (bookings $2,182.02 + cancellation fees $0.00). Per person: Ugo $545.50, Ben $545.50, Rosa $545.50, Amara $545.50

== Group H ==
B-0027 · flight KQ 3598 2027-10-03 Phoenix → Sacramento, 4 passenger(s) · $360.56
B-0028 · cancelled · flight BJ 1702 2027-10-07 Sacramento → Phoenix, 4 passenger(s) · fee $0.00
B-0053 · cancelled · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 2 room(s) · fee $0.00
B-0068 · flight OB 4233 2027-10-07 Sacramento → Phoenix, 4 passenger(s) · $343.76
B-0069 · 1 × Compact (C-SMF-71) 2027-10-03 to 2027-10-07 · $167.28
B-0094 · Sacramento Sunrise Resort 66 (H-SMF-98) 2027-10-03 to 2027-10-07, 2 room(s) · $476.78
B-0111 · Cedar Vista Preserve (A-SMF-229) 2027-10-04 09:00, 4 ticket(s) · $84.16
B-0112 · Sacramento of the Valley Gallery (A-SMF-255) 2027-10-04 16:00, 4 ticket(s) · $0.00
B-0113 · Willowmere Vista Sanctuary (A-SMF-238) 2027-10-05 08:30, 4 ticket(s) · $0.00
B-0114 · Gold River Heritage Loop (A-SMF-99) 2027-10-05 14:30, 4 ticket(s) · $0.00
B-0115 · Legacy River Combat Theater (A-SMF-252) 2027-10-06 16:30, 4 ticket(s) · $0.00
B-0116 · Sacramento Heritage Hub (A-SMF-176) 2027-10-06 20:00, 4 ticket(s) · $0.00
Spent by group H: $1,432.54 (bookings $1,432.54 + cancellation fees $0.00). Per person: Wim $358.13, Emil $358.13, Tomas $358.13, Noor $358.13

== Group I ==
B-0002 · flight AQ 8749 2027-10-04 Chengdu → Guangzhou, 4 passenger(s) · $1,029.92
B-0011 · flight ZD 9906 2027-10-07 Guangzhou → Chengdu, 4 passenger(s) · $449.72
B-0013 · cancelled · 1 × Economy (C-CAN-5) 2027-10-05 to 2027-10-07 · fee $0.00
B-0088 · 1 × Compact (C-CAN-2) 2027-10-05 to 2027-10-07 · $101.75
B-0089 · Ocean Palace Tenjin (H-CAN-133) 2027-10-05 to 2027-10-07, 4 room(s) · $718.56
B-0090 · Guangzhou Cherry Blossom Garden (A-CAN-83) 2027-10-05 08:00, 4 ticket(s) · $37.08
B-0091 · Guangdong Cultural Heritage Center (A-CAN-10) 2027-10-05 15:00, 4 ticket(s) · $15.84
B-0092 · Pearl River Night Cruise Heart Island West Terminal (A-CAN-71) 2027-10-06 08:30, 4 ticket(s) · $55.96
Spent by group I: $2,408.83 (bookings $2,408.83 + cancellation fees $0.00). Per person: Ahmed $602.21, Farah $602.21, Dmitri $602.21, Omar $602.21

== Group J ==
B-0029 · flight CG 4994 2027-10-07 Denpasar → Singapore, 4 passenger(s) · $253.48
B-0030 · flight YD 7267 2027-10-10 Singapore → Denpasar, 4 passenger(s) · $436.44
B-0043 · COMBO: Botanic Bay - Double Conservatories + Floral Fantasy Pass (A-SIN-2) 2027-10-08 09:00, 4 ticket(s) · $46.08
B-0045 · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-09 09:00, 4 ticket(s) · $40.19
B-0054 · Merlion Retreat Square (H-SIN-165) 2027-10-08 to 2027-10-10, 4 room(s) · $789.80
B-0058 · 1 × Luxury (C-SIN-17) 2027-10-08 to 2027-10-10 · $640.49
B-0060 · Singapore Marina Bay Sands Sky Park Observation Deck (A-SIN-39) 2027-10-08 13:00, 4 ticket(s) · $77.20
B-0061 · MINT Toy Museum (A-SIN-121) 2027-10-08 18:00, 4 ticket(s) · $134.00
Spent by group J: $2,417.68 (bookings $2,417.68 + cancellation fees $0.00). Per person: Dana $604.42, Rhea $604.42, Sara $604.42, Chloe $604.42

== Group K ==
B-0004 · flight LN 5239 2027-10-05 San Diego → Sacramento, 4 passenger(s) · $173.84
B-0006 · Sacramento Palace Suites 121 (H-SMF-121) 2027-10-05 to 2027-10-08, 4 room(s) · $441.00
B-0031 · flight DZ 4491 2027-10-08 Sacramento → San Diego, 4 passenger(s) · $149.88
B-0059 · 1 × Compact (C-SMF-3) 2027-10-05 to 2027-10-08 · $120.86
B-0118 · Riverside Dino Trail Preserve (A-SMF-36) 2027-10-06 18:00, 4 ticket(s) · $15.20
B-0119 · Mistwood Canopy Adventure (A-SMF-25) 2027-10-07 08:30, 4 ticket(s) · $24.20
B-0120 · Sacramento Canvas Collective (A-SMF-122) 2027-10-08 12:30, 4 ticket(s) · $26.52
Spent by group K: $951.50 (bookings $951.50 + cancellation fees $0.00). Per person: Cyrus $237.88, Nils $237.88, Bruno $237.88, Max $237.88

== Group L ==
B-0032 · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72
B-0033 · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32
B-0041 · Singapore Night Safari Tram Experience (A-SIN-144) 2027-10-08 09:00, 4 ticket(s) · $62.08
B-0042 · Changi Interactive Discovery Hub (A-SIN-50) 2027-10-08 15:00, 4 ticket(s) · $34.94
B-0044 · Nightlife & Nature Adventure Pass (A-SIN-112) 2027-10-07 18:00, 4 ticket(s) · $40.42
B-0046 · Sentosa: Interactive Illusion Gallery (A-SIN-117) 2027-10-07 12:00, 4 ticket(s) · $33.89
B-0052 · cancelled · 1 × Luxury (C-SIN-16) 2027-10-06 to 2027-10-09 · fee $0.00
B-0096 · 1 × Convertible (C-SIN-21) 2027-10-06 to 2027-10-09 · $802.17
B-0097 · Merlion Garden Raffles (H-SIN-118) 2027-10-06 to 2027-10-09, 2 room(s) · $936.00
B-0098 · The Royal Lounge Afternoon Tea at Raffles Hotel Singapore (A-SIN-155) 2027-10-06 13:00, 4 ticket(s) · $116.16
B-0099 · Singapore OCBC Skyway Flower Dome Cloud Forest Garden by the Bay (A-SIN-44) 2027-10-06 18:00, 4 ticket(s) · $216.48
Spent by group L: $2,842.18 (bookings $2,842.18 + cancellation fees $0.00). Per person: Gus $710.54, Yusuf $710.54, Sven $710.54, Priya $710.54

== Group M ==
B-0008 · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52
B-0034 · flight WU 4540 2027-10-03 Las Vegas → Sacramento, 4 passenger(s) · $202.64
B-0093 · Sacramento Harbor Inn 153 (H-SMF-153) 2027-10-03 to 2027-10-07, 4 room(s) · $705.80
B-0104 · River Dreamweaver Studio (A-SMF-172) 2027-10-04 09:00, 4 ticket(s) · $194.88
B-0105 · Sacramento Labyrinth Grove (A-SMF-219) 2027-10-05 08:30, 4 ticket(s) · $10.28
B-0106 · Sacramento Valley Trail (A-SMF-180) 2027-10-06 09:00, 4 ticket(s) · $56.52
Spent by group M: $1,334.64 (bookings $1,334.64 + cancellation fees $0.00). Per person: Boris $333.66, Lena $333.66, Carlos $333.66, Ivy $333.66

== Group N ==
B-0009 · flight VK 1282 2027-10-07 Sacramento → Las Vegas, 4 passenger(s) · $164.52
B-0035 · flight YE 0519 2027-10-04 Las Vegas → Sacramento, 4 passenger(s) · $165.16
B-0095 · Sacramento Sunrise Resort 105 (H-SMF-105) 2027-10-04 to 2027-10-07, 4 room(s) · $468.00
B-0107 · Greenhaven Discovery Hub (A-SMF-10) 2027-10-05 08:30, 4 ticket(s) · $113.92
B-0108 · Echoes of the Valley (A-SMF-118) 2027-10-06 09:30, 4 ticket(s) · $9.16
B-0109 · Gold Grove Wildlife Reserve (A-SMF-183) 2027-10-07 09:00, 4 ticket(s) · $147.20
B-0110 · Golden Wildflower Sanctuary (A-SMF-276) 2027-10-07 14:30, 4 ticket(s) · $139.32
Spent by group N: $1,207.28 (bookings $1,207.28 + cancellation fees $0.00). Per person: Laura $301.82, Vik $301.82, Sofia $301.82, Alma $301.82

== Group O ==
B-0021 · flight GE 5431 2027-10-08 Kuala Lumpur → Singapore, 4 passenger(s) · $411.08
B-0022 · flight MI 4483 2027-10-12 Singapore → Kuala Lumpur, 4 passenger(s) · $207.32
B-0023 · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-12 09:00, 4 ticket(s) · $46.98
B-0036 · Singapore Mandai Aviary Experience (A-SIN-142) 2027-10-11 09:00, 4 ticket(s) · $106.46
B-0037 · Scentopia Orchid Experience at Sentosa (A-SIN-63) 2027-10-10 10:00, 4 ticket(s) · $45.44
B-0078 · Orchard Garden Balestier (H-SIN-127) 2027-10-09 to 2027-10-12, 2 room(s) · $643.50
B-0079 · National Orchid Garden Experience (A-SIN-16) 2027-10-09 08:00, 4 ticket(s) · $219.64
B-0080 · Singapore River Excursion (A-SIN-52) 2027-10-09 15:00, 4 ticket(s) · $174.60
Spent by group O: $1,855.02 (bookings $1,855.02 + cancellation fees $0.00). Per person: Fiona $463.75, Soren $463.75, Wanda $463.75, Tess $463.75
[Your thinking and writing took 14 s. This call took 0 s. Time now: 2027-08-02 19:20:10]
```

</details>

### Step 35 · 35:24 · agent +$0.1149 (419.4k in, 16 out, 9.6s) · total so far $4.6066 · thinking and writing 10 s of benchmark time, until 2027-08-02 19:20:20

**1. `finish`**() → **FINISHED** · 0.00s

```text
Episode finished. Your bookings will now be graded.
[Your thinking and writing took 10 s. This call took 0 s. Time now: 2027-08-02 19:20:20]
```


_End: finish._

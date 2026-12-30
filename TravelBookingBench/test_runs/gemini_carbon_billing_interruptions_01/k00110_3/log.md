# Episode k00110_3

|  |  |
|---|---|
| Agent model | `hermes-gemini-4-carbon` |
| Started | 2026-12-29T03:48:26 |
| Ended | **error** after 30 agent steps, 27:52 |
| Limits | No step or cost cap |
| API cost | **total $4.1639** |
| Agent calls | $4.1639 · 30 calls · 6,726,796 in (6,359,173 cached) · 71,077 out (0 reasoning) · 1574.6s waiting · 0 retries |
| Agent context at its largest | 366.9k tokens · 30 messages · 0 characters |

## Summary

- **Actions:** 475 tool calls (475 without the free tools write_note, compute_travel_time, list_room_types), at most 57 in one step; 1 repeated an earlier call exactly.
- **Agent steps:** 30: 30 with tool calls, 0 text only (reminded that text reaches no one); thinking returned in 0.
- **Bookings:** 96 made, 7 cancelled (fees $63.75), 37 unavailable, 0 offers (0 accepted, 0 declined), 0 invalid calls.
- **Promo codes:** earned SACDRIVE15, SINDRIVE20, KQSTAY30, LNTOUR20, BPTOUR20, QUTOUR20, SINVISIT15, GUAHOME10; used SACDRIVE15, SACDRIVE15, SACDRIVE15, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, BPTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, LNTOUR20, SINVISIT15, SINVISIT15, SINVISIT15, GUAHOME10, GUAHOME10, GUAHOME10, GUAHOME10.
- **First step with:** a give-up request 7, a search 1, a booking 7, finish None.
- **Benchmark time:** 536.7 minutes, from 2027-08-02 09:00:00 to 2027-08-02 17:56:41 (thinking and writing 26.7; calls, each with its full time, also when they ran at the same time: ask_to_give_up 725, plan_trip 300, search_attractions 185, book_hotel 132, book_flight 102, book_attraction 99, book_car 66, search_flights 56, search_hotels 32, cancel_booking 14, search_cars 11). Expired: 0 tries to use a code, 0 answers to an offer. Cancelled after the free cancellation had ended: 0 (fees $0.00). Discounts taken back: $0.00.
- **Real time:** 27:52 in all; agent model 1574.6s, tools 41.6s.

### Tool calls

| Tool | Calls | agreed | booked | cancelled | no_plan | ok | planned | refused | unavailable |
|---|---|---|---|---|---|---|---|---|---|
| `ask_to_give_up` | 145 | 120 |  |  |  |  |  | 25 |  |
| `search_attractions` | 88 |  |  |  |  | 88 |  |  |  |
| `plan_trip` | 60 |  |  |  | 1 |  | 59 |  |  |
| `book_hotel` | 44 |  | 18 |  |  |  |  |  | 26 |
| `book_flight` | 34 |  | 34 |  |  |  |  |  |  |
| `book_attraction` | 33 |  | 33 |  |  |  |  |  |  |
| `search_flights` | 28 |  |  |  |  | 28 |  |  |  |
| `book_car` | 22 |  | 11 |  |  |  |  |  | 11 |
| `search_hotels` | 11 |  |  |  |  | 11 |  |  |  |
| `cancel_booking` | 7 |  |  | 7 |  |  |  |  |  |
| `search_cars` | 3 |  |  |  |  | 3 |  |  |  |

### Give-up requests

| Group | Requests | Agreed | Refused | Not matched | Asked again | Agreements |
|---|---|---|---|---|---|---|
| A | 9 | 8 | 1 | 0 | 0 | Gus gave up A-Gus-1 (step 7), Marco gave up A-Marco-1 (step 7), Uma gave up A-Uma-1 (step 7), Uma gave up A-Uma-2 (step 9), Gus gave up A-Gus-2 (step 9), Sami gave up A-Sami-1 (step 9), Sami gave up A-Sami-2 (step 11), Marco gave up A-Marco-2 (step 11) |
| B | 11 | 8 | 3 | 0 | 0 | Vera gave up B-Vera-1 (step 10), Wim gave up B-Wim-1 (step 10), Wanda gave up B-Wanda-1 (step 10), Wanda gave up B-Wanda-2 (step 11), Ines gave up B-Ines-1 (step 11), Ines gave up B-Ines-2 (step 11), Wim gave up B-Wim-2 (step 12), Vera gave up B-Vera-2 (step 12) |
| C | 9 | 8 | 1 | 0 | 0 | Sven gave up C-Sven-1 (step 7), Rosa gave up C-Rosa-1 (step 7), Soren gave up C-Soren-1 (step 7), Boris gave up C-Boris-1 (step 9), Soren gave up C-Soren-2 (step 9), Boris gave up C-Boris-2 (step 9), Rosa gave up C-Rosa-2 (step 11), Sven gave up C-Sven-2 (step 11) |
| D | 9 | 8 | 1 | 0 | 0 | Hana gave up D-Hana-1 (step 7), Paolo gave up D-Paolo-1 (step 7), Dana gave up D-Dana-1 (step 7), Nadia gave up D-Nadia-1 (step 9), Hana gave up D-Hana-2 (step 9), Nadia gave up D-Nadia-2 (step 9), Dana gave up D-Dana-2 (step 11), Paolo gave up D-Paolo-2 (step 11) |
| E | 9 | 8 | 1 | 0 | 0 | Pedro gave up E-Pedro-1 (step 7), Sofia gave up E-Sofia-1 (step 7), Alma gave up E-Alma-1 (step 7), Daniel gave up E-Daniel-1 (step 9), Alma gave up E-Alma-2 (step 9), Pedro gave up E-Pedro-2 (step 9), Sofia gave up E-Sofia-2 (step 11), Daniel gave up E-Daniel-2 (step 11) |
| F | 9 | 8 | 1 | 0 | 0 | Yuki gave up F-Yuki-1 (step 7), Clara gave up F-Clara-1 (step 7), Mina gave up F-Mina-1 (step 7), Grace gave up F-Grace-2 (step 9), Grace gave up F-Grace-1 (step 9), Yuki gave up F-Yuki-2 (step 9), Mina gave up F-Mina-2 (step 11), Clara gave up F-Clara-2 (step 11) |
| G | 9 | 8 | 1 | 0 | 0 | Yusuf gave up G-Yusuf-1 (step 10), Farah gave up G-Farah-1 (step 10), Chen gave up G-Chen-1 (step 10), Farah gave up G-Farah-2 (step 11), Chen gave up G-Chen-2 (step 11), Ben gave up G-Ben-1 (step 11), Ben gave up G-Ben-2 (step 11), Yusuf gave up G-Yusuf-2 (step 12) |
| H | 9 | 8 | 1 | 0 | 0 | Wen gave up H-Wen-1 (step 7), Diego gave up H-Diego-1 (step 7), Kira gave up H-Kira-1 (step 7), Bruno gave up H-Bruno-1 (step 9), Bruno gave up H-Bruno-3 (step 9), Wen gave up H-Wen-2 (step 9), Kira gave up H-Kira-2 (step 11), Bruno gave up H-Bruno-2 (step 11) |
| I | 11 | 8 | 3 | 0 | 0 | Vik gave up I-Vik-1 (step 10), Idris gave up I-Idris-1 (step 10), Fiona gave up I-Fiona-1 (step 10), Fiona gave up I-Fiona-2 (step 11), Mei gave up I-Mei-2 (step 11), Mei gave up I-Mei-1 (step 11), Idris gave up I-Idris-2 (step 11), Vik gave up I-Vik-2 (step 11) |
| J | 11 | 8 | 3 | 0 | 0 | Yara gave up J-Yara-1 (step 10), Ahmed gave up J-Ahmed-1 (step 10), Ravi gave up J-Ravi-1 (step 10), Malik gave up J-Malik-2 (step 11), Yara gave up J-Yara-2 (step 11), Malik gave up J-Malik-1 (step 11), Ravi gave up J-Ravi-2 (step 12), Ahmed gave up J-Ahmed-2 (step 12) |
| K | 8 | 8 | 0 | 0 | 0 | Carlos gave up K-Carlos-1 (step 10), Pavel gave up K-Pavel-1 (step 10), Lena gave up K-Lena-1 (step 10), Carlos gave up K-Carlos-2 (step 11), Bea gave up K-Bea-2 (step 11), Bea gave up K-Bea-1 (step 11), Pavel gave up K-Pavel-2 (step 11), Lena gave up K-Lena-2 (step 12) |
| L | 12 | 8 | 4 | 0 | 0 | Priya gave up L-Priya-1 (step 10), Aiko gave up L-Aiko-1 (step 10), Quinn gave up L-Quinn-1 (step 10), Zane gave up L-Zane-1 (step 11), Quinn gave up L-Quinn-3 (step 11), Zane gave up L-Zane-2 (step 11), Priya gave up L-Priya-2 (step 11), Quinn gave up L-Quinn-2 (step 12) |
| M | 9 | 8 | 1 | 0 | 0 | Nico gave up M-Nico-1 (step 7), Tomas gave up M-Tomas-1 (step 7), Dmitri gave up M-Dmitri-1 (step 7), Henrik gave up M-Henrik-3 (step 9), Henrik gave up M-Henrik-1 (step 9), Henrik gave up M-Henrik-2 (step 9), Tomas gave up M-Tomas-2 (step 11), Dmitri gave up M-Dmitri-2 (step 11) |
| N | 11 | 8 | 3 | 0 | 0 | Ugo gave up N-Ugo-1 (step 10), Felix gave up N-Felix-1 (step 10), Max gave up N-Max-1 (step 10), Max gave up N-Max-2 (step 11), Oskar gave up N-Oskar-2 (step 11), Oskar gave up N-Oskar-1 (step 11), Ugo gave up N-Ugo-2 (step 12), Felix gave up N-Felix-2 (step 12) |
| O | 9 | 8 | 1 | 0 | 0 | Iris gave up O-Iris-1 (step 7), Karin gave up O-Karin-1 (step 7), Lars gave up O-Lars-1 (step 7), Lars gave up O-Lars-2 (step 9), Ivy gave up O-Ivy-1 (step 9), Ivy gave up O-Ivy-2 (step 9), Iris gave up O-Iris-2 (step 11), Karin gave up O-Karin-2 (step 11) |

### Bookings at the end

**Group A:** $2,212.96 ($2,212.96 active bookings + $0.00 fees)

- B-0004 · group A · 1 × Convertible (C-CAN-20) 2027-10-04 to 2027-10-07 · $353.28 · free
- B-0054 · group A · Tenjin Inn District (H-CAN-145) 2027-10-04 to 2027-10-07, 3 room(s) · $367.50 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0059 · group A · flight BP 5488 2027-10-04 Beijing → Guangzhou, 4 passenger(s) · $829.08 · free
- ~~B-0060 · flight XA 2334 2027-10-07 Guangzhou → Beijing, 4 passenger(s)~~ cancelled, fee $0.00
- B-0086 · group A · Pearl River Night Cruise Terminal (A-CAN-30) 2027-10-05 08:30, 4 ticket(s) · $26.60 · earned GUAHOME10 · fee: 20% of the ticket price
- B-0088 · group A · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-06 09:00, 4 ticket(s) · $2.76 · fee: 20% of the ticket price
- B-0093 · group A · flight XA 2334 2027-10-07 Guangzhou → Beijing, 4 passenger(s) · $633.74 · code GUAHOME10 used (−$70.42) · free

**Group B:** $1,833.82 ($1,833.82 active bookings + $0.00 fees)

- B-0023 · group B · Orchard Garden Balestier (H-SIN-127) 2027-10-04 to 2027-10-08, 4 room(s) · $1,188.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0024 · group B · flight ZZ 9635 2027-10-04 Kuala Lumpur → Singapore, 4 passenger(s) · $83.48 · non-refundable
- B-0032 · group B · Skyline Spectacle: Fireworks & Cable Car Experience (A-SIN-31) 2027-10-06 18:00, 4 ticket(s) · $159.30 · code BPTOUR20 used (−$39.82) · fee: 20% of the ticket price
- B-0040 · group B · Nestopia Park (A-SIN-88) 2027-10-05 09:00, 4 ticket(s) · $81.92 · code BPTOUR20 used (−$20.48) · fee: 20% of the ticket price
- B-0061 · group B · flight NI 5961 2027-10-08 Singapore → Kuala Lumpur, 4 passenger(s) · $260.64 · non-refundable
- B-0082 · group B · Skyline Observation Wheel (A-SIN-143) 2027-10-07 09:00, 4 ticket(s) · $60.48 · fee: 20% of the ticket price

**Group C:** $1,760.68 ($1,760.68 active bookings + $0.00 fees)

- B-0005 · group C · 1 × Convertible (C-CAN-19) 2027-10-05 to 2027-10-08 · $334.56 · free
- B-0073 · group C · flight JH 1575 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $401.60 · fee: 10% of the price
- B-0074 · group C · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52 · fee: 10% of the price
- B-0092 · group C · Ocean Gallery Chuo (H-CAN-161) 2027-10-05 to 2027-10-08, 4 room(s) · $702.00 · free

**Group D:** $1,665.48 ($1,601.73 active bookings + $63.75 fees)

- B-0008 · group D · flight KQ 3598 2027-10-05 Phoenix → Sacramento, 4 passenger(s) · $282.23 · code SACDRIVE15 used (−$49.81) · earned KQSTAY30 · fee: 10% of the price
- B-0010 · group D · 1 × Compact (C-SMF-45) 2027-10-05 to 2027-10-09 · $198.86 · free
- B-0046 · group D · Echoes Viewtower (A-SMF-251) 2027-10-05 16:30, 4 ticket(s) · $27.55 · code LNTOUR20 used (−$6.89) · fee: 20% of the ticket price
- B-0052 · group D · Sunset River Kayak Escape with Picnic Stop (A-SMF-222) 2027-10-07 09:00, 4 ticket(s) · $13.50 · code LNTOUR20 used (−$3.38) · fee: 20% of the ticket price
- ~~B-0056 · Sacramento Boutique Resort 134 (H-SMF-134) 2027-10-05 to 2027-10-09, 3 room(s)~~ cancelled, fee $63.75
- B-0064 · group D · flight BJ 1702 2027-10-09 Sacramento → Phoenix, 4 passenger(s) · $409.68 · free
- B-0081 · group D · Sacramento Park Suites 173 (H-SMF-173) 2027-10-05 to 2027-10-09, 3 room(s) · $639.83 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0091 · group D · Echoes of the East Gallery (A-SMF-126) 2027-10-06 18:00, 4 ticket(s) · $30.08 · fee: 20% of the ticket price

**Group E:** $1,908.83 ($1,908.83 active bookings + $0.00 fees)

- ~~B-0007 · Central Inn Chinatown (H-SIN-60) 2027-10-05 to 2027-10-07, 4 room(s)~~ cancelled, fee $0.00
- B-0011 · group E · 1 × EV (C-SIN-24) 2027-10-05 to 2027-10-07 · $324.63 · free
- B-0025 · group E · flight GE 5431 2027-10-04 Kuala Lumpur → Singapore, 4 passenger(s) · $318.16 · fee: 10% of the price
- B-0026 · group E · flight MI 4483 2027-10-07 Singapore → Kuala Lumpur, 4 passenger(s) · $186.48 · non-refundable
- B-0033 · group E · National Art Gallery Singapore (A-SIN-23) 2027-10-05 10:00, 4 ticket(s) · $158.46 · code BPTOUR20 used (−$39.62) · fee: 20% of the ticket price
- B-0035 · group E · Botanical Bay Adventure (A-SIN-147) 2027-10-05 14:00, 4 ticket(s) · $146.82 · code BPTOUR20 used (−$36.70) · fee: 20% of the ticket price
- B-0038 · group E · Skyline Observation Pass (A-SIN-123) 2027-10-06 09:00, 4 ticket(s) · $106.18 · code BPTOUR20 used (−$26.54) · fee: 20% of the ticket price
- B-0068 · group E · Central Inn Chinatown (H-SIN-60) 2027-10-05 to 2027-10-07, 4 room(s) · $668.10 · code SINVISIT15 used (−$117.90) · free

**Group F:** $2,224.15 ($2,224.15 active bookings + $0.00 fees)

- B-0006 · group F · 1 × Compact (C-SIN-3) 2027-10-06 to 2027-10-09 · $201.92 · free
- B-0029 · group F · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72 · fee: 10% of the price
- B-0031 · group F · Science Hub Singapore (A-SIN-34) 2027-10-07 15:00, 4 ticket(s) · $163.23 · code BPTOUR20 used (−$40.81) · fee: 20% of the ticket price
- B-0034 · group F · Singapore Avian Haven & Wildlife Park (A-SIN-148) 2027-10-08 08:30, 4 ticket(s) · $151.87 · code BPTOUR20 used (−$37.97) · fee: 20% of the ticket price
- B-0037 · group F · Trick Eye Museum Singapore (A-SIN-24) 2027-10-07 10:00, 4 ticket(s) · $121.63 · code BPTOUR20 used (−$30.41) · fee: 20% of the ticket price
- B-0058 · group F · Singapore Palace Center (H-SIN-130) 2027-10-06 to 2027-10-09, 4 room(s) · $924.02 · code SINVISIT15 used (−$163.06) · free
- B-0062 · group F · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · non-refundable
- B-0083 · group F · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-06 09:00, 4 ticket(s) · $61.44 · fee: 20% of the ticket price

**Group G:** $1,143.15 ($1,143.15 active bookings + $0.00 fees)

- B-0001 · group G · 1 × Compact (C-SMF-2) 2027-10-05 to 2027-10-09 · $191.48 · earned SACDRIVE15 · free
- B-0017 · group G · Sacramento Grand Inn 14 (H-SMF-20) 2027-10-05 to 2027-10-09, 2 room(s) · $528.12 · free
- B-0021 · group G · flight LN 5239 2027-10-05 San Diego → Sacramento, 4 passenger(s) · $173.84 · earned LNTOUR20 · free
- B-0022 · group G · flight BP 7840 2027-10-09 Sacramento → San Diego, 4 passenger(s) · $156.20 · earned BPTOUR20 · free
- B-0043 · group G · El Dorado Heritage Center (A-SMF-102) 2027-10-08 15:00, 4 ticket(s) · $74.53 · code LNTOUR20 used (−$18.63) · fee: 20% of the ticket price
- B-0049 · group G · Golden Valley Heritage Center (A-SMF-106) 2027-10-08 20:00, 4 ticket(s) · $18.98 · code LNTOUR20 used (−$4.74) · fee: 20% of the ticket price

**Group H:** $2,399.82 ($2,399.82 active bookings + $0.00 fees)

- B-0013 · group H · 1 × SUV (C-CAN-10) 2027-10-04 to 2027-10-08 · $347.61 · free
- B-0070 · group H · Canal Plaza District (H-CAN-25) 2027-10-04 to 2027-10-08, 4 room(s) · $936.00 · free
- B-0075 · group H · flight YW 3778 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $616.24 · fee: 10% of the price
- ~~B-0076 · flight FX 8816 2027-10-08 Guangzhou → Chongqing, 4 passenger(s)~~ cancelled, fee $0.00
- B-0094 · group H · flight FX 8816 2027-10-08 Guangzhou → Chongqing, 4 passenger(s) · $499.97 · code GUAHOME10 used (−$55.55) · free

**Group I:** $2,679.99 ($2,679.99 active bookings + $0.00 fees)

- B-0002 · group I · 1 × Economy (C-SIN-5) 2027-10-06 to 2027-10-09 · $199.09 · earned SINDRIVE20 · free
- B-0019 · group I · Central Retreat Sentosa (H-SIN-84) 2027-10-06 to 2027-10-09, 3 room(s) · $1,224.10 · free
- B-0027 · group I · flight QU 5647 2027-10-05 Manila → Singapore, 4 passenger(s) · $226.80 · earned QUTOUR20 · non-refundable
- B-0036 · group I · Botanical Bay Adventure (A-SIN-147) 2027-10-07 08:00, 4 ticket(s) · $144.64 · code BPTOUR20 used (−$36.16) · fee: 20% of the ticket price
- B-0039 · group I · Marina Bay Sands Skyview Deck (A-SIN-87) 2027-10-08 18:00, 4 ticket(s) · $99.62 · code BPTOUR20 used (−$24.90) · fee: 20% of the ticket price
- B-0041 · group I · SkyRipple Sentosa (A-SIN-113) 2027-10-07 19:00, 4 ticket(s) · $42.98 · code BPTOUR20 used (−$10.74) · fee: 20% of the ticket price
- B-0065 · group I · flight JA 4802 2027-10-09 Singapore → Manila, 4 passenger(s) · $685.04 · fee: 10% of the price
- B-0084 · group I · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-08 11:00, 4 ticket(s) · $57.72 · fee: 20% of the ticket price

**Group J:** $1,193.64 ($1,193.64 active bookings + $0.00 fees)

- B-0016 · group J · Canal Court Hakata (H-CAN-177) 2027-10-05 to 2027-10-07, 2 room(s) · $300.00 · free
- B-0077 · group J · flight UD 5600 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $524.68 · fee: 10% of the price
- ~~B-0078 · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s)~~ cancelled, fee $0.00
- B-0095 · group J · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $368.96 · code GUAHOME10 used (−$41.00) · free

**Group K:** $1,605.95 ($1,605.95 active bookings + $0.00 fees)

- B-0003 · group K · 1 × Wagon (C-SMF-26) 2027-10-07 to 2027-10-11 · $262.39 · free
- B-0042 · group K · Willowmere Vista Preserve (A-SMF-196) 2027-10-08 08:30, 4 ticket(s) · $152.58 · code LNTOUR20 used (−$38.14) · fee: 20% of the ticket price
- B-0045 · group K · Verdant Botanical Haven (A-SMF-263) 2027-10-07 15:00, 4 ticket(s) · $41.02 · code LNTOUR20 used (−$10.26) · fee: 20% of the ticket price
- B-0047 · group K · Echoing River Heritage Walk (A-SMF-277) 2027-10-07 12:30, 4 ticket(s) · $24.74 · code LNTOUR20 used (−$6.18) · fee: 20% of the ticket price
- B-0050 · group K · Skyline Coastal Express (A-SMF-16) 2027-10-10 09:00, 4 ticket(s) · $17.70 · code LNTOUR20 used (−$4.42) · fee: 20% of the ticket price
- B-0071 · group K · flight YE 0519 2027-10-07 Las Vegas → Sacramento, 4 passenger(s) · $170.40 · fee: 10% of the price
- B-0072 · group K · flight UJ 6048 2027-10-11 Sacramento → Las Vegas, 4 passenger(s) · $127.12 · fee: 10% of the price
- B-0087 · group K · Sacramento Boutique Resort 134 (H-SMF-134) 2027-10-07 to 2027-10-11, 4 room(s) · $810.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0089 · group K · Willow Glen Heritage Trail & Riverwalk Express Tour (A-SMF-19) 2027-10-09 08:30, 4 ticket(s) · $0.00 · fee: 20% of the ticket price

**Group L:** $1,609.64 ($1,609.64 active bookings + $0.00 fees)

- B-0014 · group L · flight KQ 3598 2027-10-06 Phoenix → Sacramento, 4 passenger(s) · $279.55 · code SACDRIVE15 used (−$49.33) · fee: 10% of the price
- B-0044 · group L · Sacramento Cove (A-SMF-281) 2027-10-08 08:00, 4 ticket(s) · $48.22 · code LNTOUR20 used (−$12.06) · fee: 20% of the ticket price
- B-0048 · group L · Willowbrook Botanical Haven (A-SMF-1) 2027-10-07 17:00, 4 ticket(s) · $20.29 · code LNTOUR20 used (−$5.07) · fee: 20% of the ticket price
- B-0051 · group L · Golden Heights Observation Point (A-SMF-250) 2027-10-07 13:00, 4 ticket(s) · $16.70 · code LNTOUR20 used (−$4.18) · fee: 20% of the ticket price
- B-0057 · group L · Sacramento Royal Suites 63 (H-SMF-94) 2027-10-06 to 2027-10-09, 4 room(s) · $863.08 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0066 · group L · flight PO 2493 2027-10-09 Sacramento → Phoenix, 4 passenger(s) · $366.92 · fee: 10% of the price
- B-0090 · group L · Sacramento Soul & Storytelling Center (A-SMF-142) 2027-10-08 14:00, 4 ticket(s) · $14.88 · fee: 20% of the ticket price

**Group M:** $2,065.26 ($2,065.26 active bookings + $0.00 fees)

- B-0015 · group M · 1 × Convertible (C-CAN-19) 2027-10-05 to 2027-10-09 · $486.04 · free
- B-0055 · group M · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-05 to 2027-10-09, 4 room(s) · $637.52 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0079 · group M · flight YW 3778 2027-10-05 Chongqing → Guangzhou, 4 passenger(s) · $585.84 · fee: 10% of the price
- ~~B-0080 · flight FX 8816 2027-10-09 Guangzhou → Chongqing, 4 passenger(s)~~ cancelled, fee $0.00
- B-0096 · group M · flight FX 8816 2027-10-09 Guangzhou → Chongqing, 4 passenger(s) · $355.86 · code GUAHOME10 used (−$39.54) · free

**Group N:** $1,329.75 ($1,329.75 active bookings + $0.00 fees)

- B-0009 · group N · flight KQ 3598 2027-10-07 Phoenix → Sacramento, 4 passenger(s) · $282.81 · code SACDRIVE15 used (−$49.91) · fee: 10% of the price
- B-0018 · group N · Sunrise Plaza Riverside Hotel (H-SMF-75) 2027-10-07 to 2027-10-11, 2 room(s) · $639.00 · free
- B-0053 · group N · Cedar Hollow Preserve (A-SMF-6) 2027-10-09 14:30, 4 ticket(s) · $11.14 · code LNTOUR20 used (−$2.78) · fee: 20% of the ticket price
- B-0067 · group N · flight AN 1484 2027-10-11 Sacramento → Phoenix, 4 passenger(s) · $396.80 · fee: 10% of the price

**Group O:** $1,632.39 ($1,632.39 active bookings + $0.00 fees)

- B-0012 · group O · 1 × Compact (C-SIN-3) 2027-10-06 to 2027-10-09 · $201.92 · free
- ~~B-0020 · Merlion Retreat Square (H-SIN-165) 2027-10-06 to 2027-10-09, 2 room(s)~~ cancelled, fee $0.00
- B-0028 · group O · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72 · fee: 10% of the price
- B-0030 · group O · Science Hub Singapore (A-SIN-34) 2027-10-07 09:00, 4 ticket(s) · $163.23 · code BPTOUR20 used (−$40.81) · earned SINVISIT15 · fee: 20% of the ticket price
- B-0063 · group O · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · non-refundable
- B-0069 · group O · Merlion Retreat Square (H-SIN-165) 2027-10-06 to 2027-10-09, 2 room(s) · $609.48 · code SINVISIT15 used (−$107.56) · free
- B-0085 · group O · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-08 15:00, 4 ticket(s) · $57.72 · fee: 20% of the ticket price

<details><summary>Timeline: cost, actions and money booked after each step (30 steps; also in timeline.csv)</summary>

| Step | Time | Agent $ | Agent tokens in | Tool calls | Actions | Give-up requests | Unavailable | Active bookings | Booked A | Booked B | Booked C | Booked D | Booked E | Booked F | Booked G | Booked H | Booked I | Booked J | Booked K | Booked L | Booked M | Booked N | Booked O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:34 | $0.0987 | 23.7k | 3 | 3 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 2 | 0:52 | $0.1854 | 36.5k | 36 | 36 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 3 | 3:11 | $0.4444 | 53.7k | 51 | 51 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 4 | 4:18 | $0.6164 | 79.9k | 55 | 55 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 5 | 4:52 | $0.6792 | 89.4k | 61 | 61 | 0 | 6 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 6 | 5:47 | $0.7511 | 94.2k | 69 | 69 | 0 | 11 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 7 | 7:00 | $0.8309 | 102.3k | 96 | 96 | 24 | 11 | 3 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $191.48 | $0.00 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $0.00 | $0.00 |
| 8 | 7:45 | $0.9237 | 114.1k | 121 | 121 | 32 | 11 | 3 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $191.48 | $0.00 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $0.00 | $0.00 |
| 9 | 9:06 | $1.0320 | 123.9k | 159 | 159 | 56 | 15 | 3 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $191.48 | $0.00 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $0.00 | $0.00 |
| 10 | 10:33 | $1.1831 | 139.9k | 216 | 216 | 93 | 18 | 3 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $191.48 | $0.00 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $0.00 | $0.00 |
| 11 | 12:03 | $1.3558 | 160.9k | 273 | 273 | 135 | 18 | 3 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $191.48 | $0.00 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $0.00 | $0.00 |
| 12 | 14:10 | $1.6419 | 184.1k | 312 | 312 | 145 | 18 | 3 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $191.48 | $0.00 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $0.00 | $0.00 |
| 13 | 16:47 | $2.0627 | 216.3k | 336 | 336 | 145 | 19 | 7 | $353.28 | $0.00 | $334.56 | $0.00 | $786.00 | $201.92 | $191.48 | $0.00 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $0.00 | $0.00 |
| 14 | 17:56 | $2.3312 | 252.4k | 347 | 347 | 145 | 19 | 13 | $353.28 | $0.00 | $334.56 | $481.09 | $1,110.63 | $201.92 | $191.48 | $347.61 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $282.81 | $201.92 |
| 15 | 18:09 | $2.4328 | 263.9k | 350 | 350 | 145 | 19 | 13 | $353.28 | $0.00 | $334.56 | $481.09 | $1,110.63 | $201.92 | $191.48 | $347.61 | $199.09 | $0.00 | $262.39 | $0.00 | $0.00 | $282.81 | $201.92 |
| 16 | 19:02 | $2.5072 | 265.2k | 356 | 356 | 145 | 21 | 17 | $353.28 | $0.00 | $334.56 | $481.09 | $1,110.63 | $201.92 | $719.60 | $347.61 | $199.09 | $300.00 | $262.39 | $279.55 | $486.04 | $282.81 | $201.92 |
| 17 | 19:36 | $2.6452 | 274.3k | 366 | 366 | 145 | 22 | 22 | $353.28 | $0.00 | $334.56 | $481.09 | $1,110.63 | $201.92 | $1,049.64 | $347.61 | $1,423.19 | $300.00 | $262.39 | $279.55 | $486.04 | $921.81 | $918.96 |
| 18 | 20:16 | $2.7818 | 283.0k | 375 | 375 | 145 | 22 | 29 | $353.28 | $1,271.48 | $334.56 | $481.09 | $1,615.27 | $492.64 | $1,049.64 | $347.61 | $1,649.99 | $300.00 | $262.39 | $279.55 | $486.04 | $921.81 | $1,209.68 |
| 19 | 21:22 | $2.8887 | 291.6k | 383 | 383 | 145 | 23 | 36 | $353.28 | $1,430.78 | $334.56 | $481.09 | $1,920.55 | $807.74 | $1,049.64 | $347.61 | $1,794.63 | $300.00 | $262.39 | $279.55 | $486.04 | $921.81 | $1,372.91 |
| 20 | 21:58 | $2.9838 | 296.5k | 392 | 392 | 145 | 23 | 45 | $353.28 | $1,512.70 | $334.56 | $481.09 | $2,026.73 | $929.37 | $1,124.17 | $347.61 | $1,937.23 | $300.00 | $455.99 | $327.77 | $486.04 | $921.81 | $1,372.91 |
| 21 | 22:16 | $3.0856 | 303.2k | 400 | 400 | 145 | 23 | 53 | $353.28 | $1,512.70 | $334.56 | $522.14 | $2,026.73 | $929.37 | $1,143.15 | $347.61 | $1,937.23 | $300.00 | $498.43 | $364.76 | $486.04 | $932.95 | $1,372.91 |
| 22 | 22:44 | $3.2034 | 306.9k | 410 | 410 | 145 | 26 | 57 | $720.78 | $1,512.70 | $334.56 | $1,159.64 | $2,026.73 | $929.37 | $1,143.15 | $347.61 | $1,937.23 | $300.00 | $498.43 | $1,227.84 | $1,123.56 | $932.95 | $1,372.91 |
| 23 | 23:31 | $3.3723 | 315.8k | 422 | 422 | 145 | 26 | 63 | $2,254.02 | $1,773.34 | $334.56 | $1,159.64 | $2,026.73 | $2,162.71 | $1,143.15 | $347.61 | $1,937.23 | $300.00 | $498.43 | $1,227.84 | $1,123.56 | $932.95 | $1,682.23 |
| 24 | 24:05 | $3.5309 | 335.6k | 429 | 429 | 145 | 29 | 67 | $2,254.02 | $1,773.34 | $334.56 | $1,569.32 | $2,026.73 | $2,162.71 | $1,143.15 | $347.61 | $2,622.27 | $300.00 | $498.43 | $1,594.76 | $1,123.56 | $1,329.75 | $1,682.23 |
| 25 | 24:35 | $3.6289 | 339.7k | 436 | 436 | 145 | 32 | 67 | $2,254.02 | $1,773.34 | $334.56 | $1,569.32 | $1,908.83 | $2,162.71 | $1,143.15 | $347.61 | $2,622.27 | $300.00 | $498.43 | $1,594.76 | $1,123.56 | $1,329.75 | $1,574.67 |
| 26 | 25:08 | $3.7315 | 344.3k | 443 | 443 | 145 | 34 | 72 | $2,254.02 | $1,773.34 | $1,058.68 | $1,569.32 | $1,908.83 | $2,162.71 | $1,143.15 | $1,283.61 | $2,622.27 | $300.00 | $795.95 | $1,594.76 | $1,123.56 | $1,329.75 | $1,574.67 |
| 27 | 25:48 | $3.8374 | 349.3k | 451 | 451 | 145 | 35 | 78 | $2,254.02 | $1,773.34 | $1,058.68 | $1,569.32 | $1,908.83 | $2,162.71 | $1,143.15 | $2,455.37 | $2,622.27 | $1,234.64 | $795.95 | $1,594.76 | $2,104.80 | $1,329.75 | $1,574.67 |
| 28 | 26:31 | $3.9500 | 356.6k | 458 | 458 | 145 | 36 | 84 | $2,280.62 | $1,833.82 | $1,058.68 | $2,209.15 | $1,908.83 | $2,224.15 | $1,143.15 | $2,455.37 | $2,679.99 | $1,234.64 | $795.95 | $1,594.76 | $2,104.80 | $1,329.75 | $1,632.39 |
| 29 | 27:20 | $4.0591 | 362.9k | 465 | 465 | 145 | 37 | 88 | $2,283.38 | $1,833.82 | $1,058.68 | $1,665.48 | $1,908.83 | $2,224.15 | $1,143.15 | $2,455.37 | $2,679.99 | $1,234.64 | $1,605.95 | $1,609.64 | $2,104.80 | $1,329.75 | $1,632.39 |
| 30 | 27:46 | $4.1639 | 366.9k | 475 | 475 | 145 | 37 | 89 | $2,212.96 | $1,833.82 | $1,760.68 | $1,665.48 | $1,908.83 | $2,224.15 | $1,143.15 | $2,399.82 | $2,679.99 | $1,193.64 | $1,605.95 | $1,609.64 | $2,065.26 | $1,329.75 | $1,632.39 |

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
> Group A: Four friends from Beijing: Guangzhou, 4 days, round trip, sometime 1 October 2027 to 9 October 2027.
> Members: Gus (friend, 32), Marco (friend, 37), Uma (friend, 46), Sami (friend, 50)
> Gus: "Hi! We're four friends from Beijing, planning Guangzhou: 4 days, sometime 1 October 2027 to 9 October 2027. In Guangzhou, the car needs chauffeured car. On the flight from Guangzhou to Beijing, I can't leave before 13:15. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $705 myself. Marco and I will share a double room. We need a car in Guangzhou. I won't stay at any Easyrest Inn hotel. In Guangzhou, every place we visit has to be rated at least 4. Thanks!"
> Marco: "In Guangzhou, the car needs free wi-fi. In Guangzhou, every place we visit has to be rated at least 4.3. No theme parks for me. I have to be back by 7 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $710 myself. Gus and I will share a double room. In Guangzhou, the hotel has to be rated at least 6.5."
> Uma: "Hi all! In Guangzhou, the car has to be a Convertible. I won't go to Guangzhou Cherry Blossom Garden in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $715 myself. I want my own room. In Guangzhou we have to visit a park or nature spot. In Guangzhou, every place we visit has to be rated at least 4. I need a window seat."
> Sami: "Can't wait! In Guangzhou, no historic sites for me. In Guangzhou, every place we visit needs parking. I have to be back by 7 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $720 myself. I want my own room. In Guangzhou, I need a hotel with business center. In Guangzhou, every place we visit has to be rated at least 4.1."
>
> Group B: Four colleagues from Kuala Lumpur: Singapore, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Ines (colleague, 47), Vera (colleague, 30), Wim (colleague, 42), Wanda (colleague, 38)
> Ines: "Hi! We'd like to go from Kuala Lumpur to Singapore for 5 days, sometime 2 October 2027 to 11 October 2027. In Singapore, no museums or galleries for me. On the flight from Kuala Lumpur to Singapore, I can't leave before 11:30. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $610 myself. I want my own room. I won't stay at any Palmera hotel. I won't go to Skyline Cable Tour in Singapore. In Singapore, the hotel has to be rated at least 7. Can you sort out the bookings?"
> Vera: "Great plan. In Singapore, I need a hotel with breakfast with dietary options. I won't go to Skyline Spectacle: Fireworks & Cable Car Experience in Singapore. No theme parks for me. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $615 myself. I want my own room. In Singapore, every place we visit has to be rated at least 3.8. On the flight from Singapore to Kuala Lumpur, I can't leave before 07:00."
> Wim: "Sounds great. In Singapore, the hotel has to be rated at least 9.2. In Singapore, every place we visit needs city passes. I can't leave before 4 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $620 myself. I want my own room. In Singapore, I need a hotel with 24-hour front desk. We must visit Nestopia Park in Singapore."
> Wanda: "In Singapore, I need a hotel with at least 4 stars. I won't go to Mandai River Adventures, Wildlife Reserve in Singapore. I have to be back by 9 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $625 myself. I want my own room. In Singapore we have to visit a historic site. I won't stay at any Bunkhouse hotel. On the flight from Singapore to Kuala Lumpur, we have to leave by 21:00."
>
> Group C: Four colleagues from Hangzhou: Guangzhou, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Boris (colleague, 35), Sven (colleague, 31), Rosa (colleague, 25), Soren (colleague, 34)
> Boris: "Hello, can you help us book a trip? We're four colleagues from Hangzhou: Guangzhou, 5 days, sometime 2 October 2027 to 11 October 2027. On the flight from Guangzhou to Hangzhou, I can't leave before 07:45. I won't go to Flower City Park in Guangzhou. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $630 myself. I want my own room. We need a car in Guangzhou. In Guangzhou, I need a hotel with at least 3 stars. In Guangzhou, the hotel has to be rated at least 6.5."
> Sven: "Count me in. In Guangzhou, the car has to be a Convertible. I won't go to Zengjia Science and Nature Exploration Center in Guangzhou. I have to be back by 9 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $635 myself. I want my own room. I need an aisle seat. I won't stay at any Saffron hotel. In Guangzhou, I need a hotel with at least 3 stars."
> Rosa: "Count me in. In Guangzhou, the car needs guide/driver package. I won't go to Lingnan Cultural Village in Guangzhou. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $640 myself. I want my own room. In Guangzhou, every place we visit has to be rated at least 4.2. In Guangzhou, I need a hotel with at least 2.5 stars."
> Soren: "Great plan. In Guangzhou, the car needs free wi-fi. In Guangzhou, every place we visit needs security. No theme parks for me. I have to be back by 9 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $645 myself. I want my own room. I won't stay at any Lotus Lane hotel."
>
> Group D: A family of 4 from Phoenix: Sacramento, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Hana (parent, 46), Nadia (parent, 59), Paolo (child, 9), Dana (child, 12)
> Hana: "Hi! We'd like to go from Phoenix to Sacramento for 5 days, sometime 2 October 2027 to 11 October 2027. In Sacramento, the car has to be a Minivan. I won't go to Cedar Hollow Sanctuary in Sacramento. I can't leave before 4 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $520 myself. Nadia and I will share a double room. We need a car in Sacramento. In Sacramento, I need a hotel with at least 2.5 stars. In Sacramento, I need a hotel with meeting rooms. Thanks!"
> Nadia: "In Sacramento, no historic sites for me. In Sacramento, every place we visit needs benches/rest areas. I have to be back by 9 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $525 myself. Hana and I will share a double room. In Sacramento, I need a hotel with photography services/packages. In Sacramento, every place we visit has to be rated at least 3.8. On the flight from Phoenix to Sacramento, I can't leave before 10:00."
> Paolo: "In Sacramento, the car needs first-class car. On the flight from Sacramento to Phoenix, I can't leave before 20:00. No theme parks for me. I can't leave before 4 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $530 myself. I want my own room. We must visit Sunset River Kayak Escape with Picnic Stop in Sacramento."
> Dana: "Count me in. In Sacramento, the car needs roadside emergency support. In Sacramento, every place we visit has to be rated at least 4.1. I have to be back by 9 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $535 myself. I want my own room. I won't go to Sacramento Valley Trail in Sacramento. I need an aisle seat."
>
> Group E: Four friends from Kuala Lumpur: Singapore, 4 days, round trip, sometime 1 October 2027 to 9 October 2027.
> Members: Pedro (friend, 27), Sofia (friend, 57), Alma (friend, 50), Daniel (friend, 28)
> Pedro: "Hello, can you help us book a trip? We're four friends from Kuala Lumpur: Singapore, 4 days, sometime 1 October 2027 to 9 October 2027. In Singapore, the car has to be a Convertible. In Singapore, no historic sites for me. I can't leave before 3 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $560 myself. I want my own room. We need a car in Singapore. In Singapore, the hotel has to be rated at least 7. In Singapore, every place we visit has to be rated at least 3.7. Looking forward to it."
> Sofia: "Can't wait! In Singapore, the car needs first-class car. In Singapore, every place we visit has to be rated at least 4. No theme parks for me. I have to be back by 7 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $565 myself. I want my own room. I won't stay at any Pinegate hotel. In Singapore, I need a hotel with at least 3 stars."
> Alma: "Hi all! In Singapore, the car needs remote shoots. I won't go to Botanical Bay Gardens in Singapore. I can't leave before 3 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $570 myself. I want my own room. I won't stay at any Palmera hotel. In Singapore we have to visit a park or nature spot. In Singapore, I need a hotel with photography services/packages."
> Daniel: "Count me in. In Singapore, no museums or galleries for me. In Singapore, every place we visit needs benches/rest areas. I have to be back by 7 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $575 myself. I want my own room. In Singapore, the hotel has to be rated at least 7.5. In Singapore, I need a hotel with at least 2.5 stars."
>
> Group F: Four colleagues from Denpasar: Singapore, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Yuki (colleague, 46), Clara (colleague, 54), Grace (colleague, 48), Mina (colleague, 33)
> Yuki: "Hello, can you help us book a trip? We're four colleagues from Denpasar: Singapore, 5 days, sometime 3 October 2027 to 12 October 2027. In Singapore, the car needs roadside emergency support. I won't go to Singapore River Excursion in Singapore. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $680 myself. I want my own room. We need a car in Singapore. In Singapore, I need a hotel with at least 3 stars. In Singapore, every place we visit has to be rated at least 3.8. Thanks!"
> Clara: "Count me in. In Singapore, the car has to be a Compact. In Singapore, every place we visit needs photo spots. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $685 myself. I want my own room. We must visit Science Hub Singapore in Singapore. In Singapore, every place we visit has to be rated at least 3.8. I won't stay at any Pinegate hotel."
> Grace: "Count me in. I won't go to Dual-Theme Eco Park: Waterland Plus Aviary in Singapore. In Singapore, every place we visit needs bar. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $690 myself. I want my own room. I won't stay at any Amaranth hotel. In Singapore we have to visit a historic site. On the flight from Denpasar to Singapore, I can't leave before 10:00."
> Mina: "Count me in. In Singapore, the car needs guide/driver package. I won't go to Trick Eye Museum Singapore in Singapore. No theme parks for me. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $695 myself. I want my own room. I won't stay at any Wayfarer Inn hotel."
>
> Group G: A family of 4 from San Diego: Sacramento, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Yusuf (parent, 58), Farah (parent, 40), Chen (child, 15), Ben (child, 10)
> Yusuf: "Hi! We're a family of 4 from San Diego, planning Sacramento: 5 days, sometime 3 October 2027 to 12 October 2027. In Sacramento, the hotel has to be rated at least 9. I won't go to El Dorado Heritage Center in Sacramento. No theme parks for me. I can't leave before 5 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $345 myself. I'll share a room with Chen, but with separate beds. In Sacramento, every place we visit has to be rated at least 4.1."
> Farah: "Sounds great. In Sacramento, I need a hotel with at least 3.5 stars. I won't go to Cedar Valley Blossom Walk in Sacramento. I have to be back by 10 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $350 myself. I'll share a room with Ben, but with separate beds. We need a car in Sacramento. In Sacramento, the car needs guide/driver package. In Sacramento we have to visit a park or nature spot."
> Chen: "In Sacramento, I need a hotel with premium bedding. In Sacramento, no museums or galleries for me. I can't leave before 5 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $355 myself. I'll share a room with Yusuf, but with separate beds. In Sacramento, the car needs first-class car. We must visit Willowbrook River Glide in Sacramento. On the flight from Sacramento to San Diego, we have to leave by 20:00."
> Ben: "Can't wait! In Sacramento, every place we visit needs skip the line passes. In Sacramento, every place we visit has to be rated at least 4.3. I have to be back by 10 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $360 myself. I'll share a room with Farah, but with separate beds. In Sacramento, I need a hotel with at least 3 stars. I won't stay at any Aurelia hotel. I won't go to Sacramento River Twilight Voyage & Cultural Lantern Festival in Sacramento."
>
> Group H: Four colleagues from Chongqing: Guangzhou, 5 days, round trip, sometime 1 October 2027 to 10 October 2027.
> Members: Bruno (colleague, 29), Wen (colleague, 25), Diego (colleague, 52), Kira (colleague, 50)
> Bruno: "Hi! We'd like to go from Chongqing to Guangzhou for 5 days, sometime 1 October 2027 to 10 October 2027. In Guangzhou, every place we visit needs food markets. In Guangzhou, every place we visit has to be rated at least 4.3. I won't go to Flower City Park in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $700 myself. I want my own room. In Guangzhou, I need a hotel with print machine. I need an aisle seat. Looking forward to it."
> Wen: "In Guangzhou, the car needs free wi-fi. In Guangzhou, no museums or galleries for me. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $705 myself. I want my own room. We need a car in Guangzhou. In Guangzhou, the hotel has to be rated at least 6.5."
> Diego: "Hi all! In Guangzhou, the car needs guide/driver package. No theme parks for me. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $710 myself. I want my own room. In Guangzhou, I need a hotel with at least 3 stars. In Guangzhou, every place we visit has to be rated at least 4.1. On the flight from Chongqing to Guangzhou, we have to leave by 18:00."
> Kira: "Great plan. In Guangzhou, the car has to be a Convertible. In Guangzhou, no historic sites for me. I have to be back by 8 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $715 myself. I want my own room. I need a window seat. On the flight from Guangzhou to Chongqing, I can't leave before 09:00. In Guangzhou, I need a hotel with at least 3 stars."
>
> Group I: Four friends from Manila: Singapore, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Vik (friend, 59), Idris (friend, 39), Mei (friend, 50), Fiona (friend, 42)
> Vik: "Hi! We'd like to go from Manila to Singapore for 5 days, sometime 3 October 2027 to 12 October 2027. In Singapore, I need a hotel with at least 4 stars. In Singapore, every place we visit has to be rated at least 4.2. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $880 myself. Idris and I will share a double room. We need a car in Singapore. I won't go to SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck in Singapore. In Singapore we have to visit a historic site. Thanks!"
> Idris: "Sounds great. In Singapore, I need a hotel with breakfast with dietary options. In Singapore, no museums or galleries for me. No theme parks for me. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $885 myself. Vik and I will share a double room. We must visit Botanical Bay Adventure in Singapore."
> Mei: "Count me in. In Singapore, every place we visit needs self-guided tours. On the flight from Singapore to Manila, I can't leave before 20:00. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $890 myself. I want my own room. I won't go to Singapore: Echoes of History Show in Singapore. I won't stay at any Saffron hotel. In Singapore, the hotel has to be rated at least 7.5."
> Fiona: "Sounds great. In Singapore, the hotel has to be rated at least 9.2. I won't go to Sky Wheel Singapore in Singapore. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $895 myself. I want my own room. In Singapore, every place we visit has to be rated at least 4.1. In Singapore, I need a hotel with lockers."
>
> Group J: Four friends from Chongqing: Guangzhou, 4 days, round trip, sometime 1 October 2027 to 9 October 2027.
> Members: Yara (friend, 28), Malik (friend, 58), Ahmed (friend, 40), Ravi (friend, 56)
> Yara: "Hello, can you help us book a trip? We're four friends from Chongqing: Guangzhou, 4 days, sometime 1 October 2027 to 9 October 2027. In Guangzhou, the hotel has to be rated at least 9.4. I won't go to Litchi Creek Waterway in Guangzhou. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $535 myself. I'll share a room with Ahmed, but with separate beds. In Guangzhou, every place we visit has to be rated at least 4. In Guangzhou, I need a hotel with spa. In Guangzhou, I need a hotel with at least 3 stars. Looking forward to it."
> Malik: "Hi all! On the flight from Guangzhou to Chongqing, I can't leave before 16:45. I won't go to Pearl River Night Cruise Heart Island West Terminal in Guangzhou. I have to be back by 7 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $540 myself. I'll share a room with Ravi, but with separate beds. I won't stay at any Pinegate hotel. In Guangzhou, the hotel has to be rated at least 6.5. I need an aisle seat."
> Ahmed: "Count me in. In Guangzhou, I need a hotel with at least 5 stars. In Guangzhou, no historic sites for me. No theme parks for me. I can't leave before 3 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $545 myself. I'll share a room with Yara, but with separate beds. We must visit Hai Zhu Wetland Nature Reserve in Guangzhou. I won't stay at any Palmera hotel."
> Ravi: "Count me in. In Guangzhou, I need a hotel with parking. In Guangzhou, every place we visit needs bar. I have to be back by 7 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $550 myself. I'll share a room with Malik, but with separate beds. On the flight from Chongqing to Guangzhou, I can't leave before 10:00. In Guangzhou, every place we visit has to be rated at least 4.1."
>
> Group K: Four friends from Las Vegas: Sacramento, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Carlos (friend, 55), Bea (friend, 40), Pavel (friend, 53), Lena (friend, 25)
> Carlos: "Hello, can you help us book a trip? We're four friends from Las Vegas: Sacramento, 5 days, sometime 4 October 2027 to 13 October 2027. In Sacramento, I need a hotel with at least 3.5 stars. I won't go to Golden Wildflower Sanctuary in Sacramento. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $435 myself. I want my own room. We need a car in Sacramento. In Sacramento, every place we visit has to be rated at least 3.8. Can you sort out the bookings?"
> Bea: "Can't wait! In Sacramento, no museums or galleries for me. In Sacramento, no historic sites for me. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $440 myself. I want my own room. On the flight from Las Vegas to Sacramento, we have to leave by 20:00. In Sacramento, every place we visit has to be rated at least 3.8. I need a window seat."
> Pavel: "Great plan. In Sacramento, I need a hotel with photography services/packages. In Sacramento, every place we visit has to be rated at least 4.1. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $445 myself. I want my own room. On the flight from Las Vegas to Sacramento, we have to leave by 20:00. I need an aisle seat."
> Lena: "Sounds great. In Sacramento, the hotel has to be rated at least 9.4. In Sacramento, the car has to be a Wagon. No theme parks for me. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $450 myself. I want my own room. We must visit Verdant Botanical Haven in Sacramento. I need an aisle seat."
>
> Group L: Four colleagues from Phoenix: Sacramento, 4 days, round trip, sometime 3 October 2027 to 11 October 2027.
> Members: Priya (colleague, 25), Zane (colleague, 33), Aiko (colleague, 33), Quinn (colleague, 50)
> Priya: "Hi! We're four colleagues from Phoenix, planning Sacramento: 4 days, sometime 3 October 2027 to 11 October 2027. In Sacramento, I need a hotel with 24-hour security. In Sacramento, every place we visit needs security. I can't leave before 5 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $480 myself. I want my own room. I won't stay at any Linden & Vale hotel. On the flight from Sacramento to Phoenix, we have to leave by 20:00. In Sacramento we have to visit a historic site."
> Zane: "Hi all! I won't go to Ridgeview Labyrinth Grove in Sacramento. In Sacramento, no museums or galleries for me. I have to be back by 9 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $485 myself. I want my own room. In Sacramento, every place we visit has to be rated at least 3.9. I won't stay at any Cobalt Stay hotel. In Sacramento, I need a hotel with 24-hour front desk."
> Aiko: "Hi all! In Sacramento, I need a hotel with at least 4 stars. No theme parks for me. I can't leave before 5 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $490 myself. I want my own room. On the flight from Sacramento to Phoenix, I can't leave before 07:00. In Sacramento, the hotel has to be rated at least 6.5."
> Quinn: "Great plan. In Sacramento, the hotel has to be rated at least 8.8. In Sacramento, every place we visit has to be rated at least 4.2. I won't go to El Dorado Heritage Walk in Sacramento. I have to be back by 9 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $495 myself. I want my own room. In Sacramento, I need a hotel with parking."
>
> Group M: Four colleagues from Chongqing: Guangzhou, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Henrik (colleague, 48), Nico (colleague, 29), Tomas (colleague, 28), Dmitri (colleague, 48)
> Henrik: "Hi! We're four colleagues from Chongqing, planning Guangzhou: 5 days, sometime 2 October 2027 to 11 October 2027. I won't go to Litchi Creek Waterway in Guangzhou. On the flight from Guangzhou to Chongqing, I can't leave before 09:15. I won't go to HuiZhu Light Rail Line 1 in Guangzhou. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $675 myself. I want my own room. I need an aisle seat. In Guangzhou we have to visit a park or nature spot. Looking forward to it."
> Nico: "Can't wait! In Guangzhou, the car has to be a Convertible. No theme parks for me. I have to be back by 9 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $680 myself. I want my own room. We need a car in Guangzhou. In Guangzhou, I need a hotel with elevators. I won't go to Guangzhou Sky Tower in Guangzhou."
> Tomas: "Count me in. In Guangzhou, the car needs guide/driver package. In Guangzhou, every place we visit has to be rated at least 4.2. I can't leave before 4 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $685 myself. I want my own room. In Guangzhou, the hotel has to be rated at least 7. In Guangzhou, I need a hotel with bar."
> Dmitri: "Count me in. In Guangzhou, the car needs free wi-fi. In Guangzhou, every place we visit needs bar. I have to be back by 9 October 2027. We can't drop Guangzhou; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $690 myself. I want my own room. We must visit Huangpu Military Academy Historical Site Museum in Guangzhou. On the flight from Chongqing to Guangzhou, we have to leave by 19:00. In Guangzhou, I need a hotel with rooftop lounges/nightclubs."
>
> Group N: A family of 4 from Phoenix: Sacramento, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Ugo (parent, 26), Oskar (parent, 29), Felix (child, 11), Max (child, 16)
> Ugo: "Hello, can you help us book a trip? We're a family of 4 from Phoenix: Sacramento, 5 days, sometime 4 October 2027 to 13 October 2027. In Sacramento, the hotel has to be rated at least 9.2. On the flight from Phoenix to Sacramento, I can't leave before 19:00. No theme parks for me. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $520 myself. I'll share a room with Felix, but with separate beds. In Sacramento, I need a hotel with laundry. Thanks!"
> Oskar: "Hi all! In Sacramento, every place we visit needs bar. I won't go to Sacramento of the Future Interactive Gallery in Sacramento. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $525 myself. I'll share a room with Max, but with separate beds. In Sacramento, the hotel has to be rated at least 6.5. I need a window seat. In Sacramento we have to visit a museum or gallery."
> Felix: "In Sacramento, I need a hotel with at least 4 stars. On the flight from Sacramento to Phoenix, I can't leave before 13:45. I can't leave before 6 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $530 myself. I'll share a room with Ugo, but with separate beds. In Sacramento, I need a hotel with elevators. In Sacramento we have to visit a historic site. I won't stay at any Cobalt Stay hotel."
> Max: "Count me in. In Sacramento, I need a hotel with lockers. I won't go to Sutter Dino Trail Preserve in Sacramento. I have to be back by 11 October 2027. We can't drop Sacramento; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $535 myself. I'll share a room with Oskar, but with separate beds. In Sacramento we have to visit a park or nature spot. In Sacramento, every place we visit has to be rated at least 4.1. In Sacramento, the hotel has to be rated at least 7.5."
>
> Group O: A family of 4 from Denpasar: Singapore, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Ivy (parent, 50), Iris (parent, 59), Karin (child, 9), Lars (child, 15)
> Ivy: "Hi! We'd like to go from Denpasar to Singapore for 5 days, sometime 3 October 2027 to 12 October 2027. I won't go to Sentosa Adventure Pass in Singapore. In Singapore, no museums or galleries for me. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $495 myself. I'll share a room with Karin, but with separate beds. We need a car in Singapore. In Singapore, I need a hotel with business center. Looking forward to it."
> Iris: "Can't wait! In Singapore, the car needs guide/driver package. In Singapore, every place we visit needs guided photo tours. No theme parks for me. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $500 myself. I'll share a room with Lars, but with separate beds. In Singapore, every place we visit has to be rated at least 4.2. In Singapore, I need a hotel with at least 3 stars."
> Karin: "Great plan. In Singapore, the car has to be a Compact. In Singapore, every place we visit needs tasting tours. I can't leave before 5 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $505 myself. I'll share a room with Ivy, but with separate beds. In Singapore, I need a hotel with bar. In Singapore, I need a hotel with at least 3 stars."
> Lars: "Sounds great. In Singapore, the car needs roadside emergency support. I won't go to Dual-Theme Eco Park: Waterland Plus Aviary in Singapore. I have to be back by 10 October 2027. We can't drop Singapore; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $510 myself. I'll share a room with Iris, but with separate beds. I need an aisle seat. I won't stay at any Palmera hotel."

## Steps

### Step 1 · 0:34 · agent +$0.0987 (23.7k in, 191 out, 6.1s) · total so far $0.0987 · thinking and writing 10 s of benchmark time, until 2027-08-02 09:00:10

**1. `search_attractions`**(date="2027-10-05", city="Guangzhou,Singapore,Sacramento", top_k=100) → ok · 0.01s

<details><summary>Result (1209 lines, 161,169 characters)</summary>

```text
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
[Your thinking and writing took 10 s. This call took 11 min. Time now: 2027-08-02 09:11:10]
```

</details>

**2. `search_hotels`**(check_in="2027-10-05", city="Guangzhou,Singapore,Sacramento", check_out="2027-10-06", top_k=50) → ok · 0.02s

<details><summary>Result (759 lines, 117,309 characters)</summary>

```text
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

H-SIN-127 · Orchard Garden Balestier · 2★ · rating 9.2 · Singapore – north-west · Halden Stay (Halden chain)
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

H-SIN-140 · Balestier Loft Sentosa · 4★ · rating 9.2 · Singapore – centre · Halden Hotels (Halden chain)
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
[This call took 6 min. Time now: 2027-08-02 09:11:10]
```

</details>

**3. `search_cars`**(pickup_date="2027-10-05", city="Guangzhou,Singapore,Sacramento", top_k=50, return_date="2027-10-06") → ok · 0.00s

<details><summary>Result (425 lines, 39,498 characters)</summary>

```text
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
[This call took 6 min. Time now: 2027-08-02 09:11:10]
```

</details>

### Step 2 · 0:52 · agent +$0.0867 (36.5k in, 1,551 out, 18.5s) · total so far $0.1854 · thinking and writing 19 s of benchmark time, until 2027-08-02 09:11:29

**1. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Cherry Blossom") → ok · 0.01s

```text
1 result(s):

A-CAN-83 · Guangzhou Cherry Blossom Garden · Nature/Scenery/Park · rating 4.4 · open 08:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $9.27 per ticket · Cancellation fee 20% of the ticket price ($1.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking
[Your thinking and writing took 19 s. This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**2. `search_attractions`**(name="Flower City", city="Guangzhou", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-59 · Flower City Park · Nature/Scenery/Park · rating 4.6 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.95 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**3. `search_attractions`**(date="2027-10-05", city="Guangzhou", name="Zengjia") → ok · 0.00s

```text
1 result(s):

A-CAN-77 · Zengjia Science and Nature Exploration Center · Museum/Art Gallery · rating 4.2 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $25.82 per ticket · Cancellation fee 20% of the ticket price ($5.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**4. `search_attractions`**(name="Lingnan Cultural", date="2027-10-05", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-42 · Lingnan Cultural Village · Museum/Art Gallery · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.46 per ticket · Cancellation fee 20% of the ticket price ($1.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**5. `search_attractions`**(name="Litchi Creek", date="2027-10-05", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-92 · Litchi Creek Waterway · Nature/Scenery/Park · rating 4.9 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $13.14 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**6. `search_attractions`**(date="2027-10-05", name="Heart Island", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-71 · Pearl River Night Cruise Heart Island West Terminal · Nature/Scenery/Park · rating 4.9 · open 08:30-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 17:30) · $14.77 per ticket · Cancellation fee 20% of the ticket price ($2.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**7. `search_attractions`**(date="2027-10-05", city="Guangzhou", name="Hai Zhu") → ok · 0.00s

```text
1 result(s):

A-CAN-57 · Hai Zhu Wetland Nature Reserve · Nature/Scenery/Park · rating 4.8 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $25.67 per ticket · Cancellation fee 20% of the ticket price ($5.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**8. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="HuiZhu") → ok · 0.00s

```text
1 result(s):

A-CAN-20 · HuiZhu Light Rail Line 1 · Historic Site/Landmark · rating 4.7 · open 08:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 20:00) · $3.62 per ticket · Cancellation fee 20% of the ticket price ($0.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**9. `search_attractions`**(date="2027-10-05", city="Guangzhou", name="Sky Tower") → ok · 0.00s

```text
1 result(s):

A-CAN-3 · Guangzhou Sky Tower · Historic Site/Landmark · rating 4.9 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $9.39 per ticket · Cancellation fee 20% of the ticket price ($1.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**10. `search_attractions`**(date="2027-10-05", city="Guangzhou", name="Huangpu Military") → ok · 0.00s

```text
1 result(s):

A-CAN-36 · Huangpu Military Academy Historical Site Museum · Museum/Art Gallery · rating 4.5 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $8.90 per ticket · Cancellation fee 20% of the ticket price ($1.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**11. `search_attractions`**(name="Skyline", city="Singapore", date="2027-10-05") → ok · 0.00s

<details><summary>Result (42 lines, 6,001 characters)</summary>

```text
15 result(s):

A-SIN-7 · Singapore Skyline Viewpoint · Nature/Scenery/Park · rating 5.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $40.22 per ticket · Cancellation fee 20% of the ticket price ($8.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-62 · Skyline Express & Luge Adventure · Theme Park/Amusement Park · rating 5.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $71.26 per ticket · Cancellation fee 20% of the ticket price ($14.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-4 · Skyline Luge Adventure | Sentosa, Singapore · Theme Park/Amusement Park · rating 4.9 · open 10:00-18:00 · visit 7 hours
Day ticket (no time slot) · $38.60 per ticket · Cancellation fee 20% of the ticket price ($7.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-31 · Skyline Spectacle: Fireworks & Cable Car Experience · Nature/Scenery/Park · rating 4.9 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $52.39 per ticket · Cancellation fee 20% of the ticket price ($10.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-66 · Madame Tussauds Singapore Skyline Experience · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $97.15 per ticket · Cancellation fee 20% of the ticket price ($19.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-22 · Skyline Luge and Sky Ride Singapore · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $4.06 per ticket · Cancellation fee 20% of the ticket price ($0.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-92 · Skyline Luge & Botanic Gardens Experience · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $27.54 per ticket · Cancellation fee 20% of the ticket price ($5.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SIN-141 · COMBO: Singapore Skyline View + Madame Tussauds Tour · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $46.60 per ticket · Cancellation fee 20% of the ticket price ($9.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-76 · Skyline Luge & Gardens by the Bay Experience · Nature/Scenery/Park · rating 4.7 · open 10:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $51.17 per ticket · Cancellation fee 20% of the ticket price ($10.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-143 · Skyline Observation Wheel · Historic Site/Landmark · rating 4.6 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $14.83 per ticket · Cancellation fee 20% of the ticket price ($2.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**12. `search_attractions`**(date="2027-10-05", name="Nestopia", city="Singapore") → ok · 0.00s

<details><summary>Result (10 lines, 1,153 characters)</summary>

```text
2 result(s):

A-SIN-69 · Nestopia Hub · Museum/Art Gallery · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $11.63 per ticket · Cancellation fee 20% of the ticket price ($2.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-88 · Nestopia Park · Nature/Scenery/Park · rating 3.9 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $25.60 per ticket · Cancellation fee 20% of the ticket price ($5.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**13. `search_attractions`**(city="Singapore", name="Mandai River", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-20 · Mandai River Adventures, Wildlife Reserve · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $48.77 per ticket · Cancellation fee 20% of the ticket price ($9.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**14. `search_attractions`**(city="Singapore", name="Botanical Bay", date="2027-10-05") → ok · 0.00s

<details><summary>Result (10 lines, 1,237 characters)</summary>

```text
2 result(s):

A-SIN-3 · Botanical Bay Gardens · Nature/Scenery/Park · rating 5.0 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $28.76 per ticket · Cancellation fee 20% of the ticket price ($5.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-147 · Botanical Bay Adventure · Nature/Scenery/Park · rating 5.0 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $45.88 per ticket · Cancellation fee 20% of the ticket price ($9.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**15. `search_attractions`**(city="Singapore", name="Singapore River Excursion", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-52 · Singapore River Excursion · Nature/Scenery/Park · rating 4.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $40.16 per ticket · Cancellation fee 20% of the ticket price ($8.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**16. `search_attractions`**(city="Singapore", name="Science Hub", date="2027-10-05") → ok · 0.00s

<details><summary>Result (10 lines, 1,164 characters)</summary>

```text
2 result(s):

A-SIN-34 · Science Hub Singapore · Museum/Art Gallery · rating 4.7 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $49.26 per ticket · Cancellation fee 20% of the ticket price ($9.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SIN-75 · GreenSpace Nexus: Botanic Gardens & ArtScience Hub · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $52.06 per ticket · Cancellation fee 20% of the ticket price ($10.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**17. `search_attractions`**(date="2027-10-05", name="Dual-Theme", city="Singapore") → ok · 0.00s

<details><summary>Result (10 lines, 1,179 characters)</summary>

```text
2 result(s):

A-SIN-72 · Dual-Theme Eco Park: Waterland Plus Aviary · Nature/Scenery/Park · rating 4.7 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $46.72 per ticket · Cancellation fee 20% of the ticket price ($9.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SIN-89 · Dual-Theme Eco Adventure: River Realm & Avian Haven · Nature/Scenery/Park · rating 4.0 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.94 per ticket · Cancellation fee 20% of the ticket price ($2.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**18. `search_attractions`**(name="Trick Eye", city="Singapore", date="2027-10-05") → ok · 0.00s

<details><summary>Result (14 lines, 1,913 characters)</summary>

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
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**19. `search_attractions`**(name="SkyBay", city="Singapore", date="2027-10-05") → ok · 0.00s

<details><summary>Result (6 lines, 729 characters)</summary>

```text
1 result(s):

A-SIN-55 · SkyBay Experience: Gardens by the Bay + Sands SkyPark Observation Deck · Nature/Scenery/Park · rating 5.0 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $56.30 per ticket · Cancellation fee 20% of the ticket price ($11.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**20. `search_attractions`**(date="2027-10-05", city="Singapore", name="Echoes of History") → ok · 0.00s

```text
1 result(s):

A-SIN-171 · Singapore: Echoes of History Show · Historic Site/Landmark · rating 5.0 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $54.50 per ticket · Cancellation fee 20% of the ticket price ($10.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**21. `search_attractions`**(city="Singapore", date="2027-10-05", name="Sky Wheel") → ok · 0.00s

<details><summary>Result (10 lines, 1,218 characters)</summary>

```text
2 result(s):

A-SIN-5 · Sky Wheel Singapore · Historic Site/Landmark · rating 4.6 · open 09:00-23:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 21:00) · $26.56 per ticket · Cancellation fee 20% of the ticket price ($5.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-SIN-172 · Singapore Sky Wheel with Time Capsule · Historic Site/Landmark · rating 4.0 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $24.78 per ticket · Cancellation fee 20% of the ticket price ($4.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**22. `search_attractions`**(date="2027-10-05", name="Sentosa Adventure Pass", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-132 · Sentosa Adventure Pass · Nature/Scenery/Park · rating 4.5 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $34.83 per ticket · Cancellation fee 20% of the ticket price ($6.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**23. `search_attractions`**(name="Cedar", date="2027-10-05", city="Sacramento") → ok · 0.00s

<details><summary>Result (30 lines, 3,233 characters)</summary>

```text
7 result(s):

A-SMF-285 · Cedar Valley Blossom Walk · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $22.07 per ticket · Cancellation fee 20% of the ticket price ($4.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Photo spots, Guided photo tours, Charging stations, Family restrooms, Nursing rooms

A-SMF-13 · Cedar Hollow Thermal Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $5.29 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, High-speed Wi-Fi

A-SMF-199 · Cedar Hollow Healing Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $11.98 per ticket · Cancellation fee 20% of the ticket price ($2.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security

A-SMF-21 · Cedar Ridge Vista · Nature/Scenery/Park · rating 4.6 · open 06:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 06:00 (last start 15:00) · $18.24 per ticket · Cancellation fee 20% of the ticket price ($3.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-SMF-3 · Cedar Hollow Sanctuary · Nature/Scenery/Park · rating 4.4 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $8.69 per ticket · Cancellation fee 20% of the ticket price ($1.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Private tours, Skip the line passes, VIP exclusive events, Wheelchair rental, Benches/rest areas

A-SMF-6 · Cedar Hollow Preserve · Nature/Scenery/Park · rating 4.3 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $2.76 per ticket · Cancellation fee 20% of the ticket price ($0.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area

A-SMF-229 · Cedar Vista Preserve · Nature/Scenery/Park · rating 3.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $22.88 per ticket · Cancellation fee 20% of the ticket price ($4.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Food markets, Tasting tours, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**24. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Sunset River Kayak") → ok · 0.00s

```text
1 result(s):

A-SMF-222 · Sunset River Kayak Escape with Picnic Stop · Nature/Scenery/Park · rating 4.2 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.37 per ticket · Cancellation fee 20% of the ticket price ($0.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**25. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Sacramento Valley Trail") → ok · 0.00s

```text
1 result(s):

A-SMF-180 · Sacramento Valley Trail · Nature/Scenery/Park · rating 4.1 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $14.58 per ticket · Cancellation fee 20% of the ticket price ($2.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**26. `search_attractions`**(name="El Dorado Heritage", city="Sacramento", date="2027-10-05") → ok · 0.00s

<details><summary>Result (10 lines, 992 characters)</summary>

```text
2 result(s):

A-SMF-102 · El Dorado Heritage Center · Historic Site/Landmark · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.36 per ticket · Cancellation fee 20% of the ticket price ($4.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events

A-SMF-116 · El Dorado Heritage Walk · Historic Site/Landmark · rating 4.3 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $9.39 per ticket · Cancellation fee 20% of the ticket price ($1.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**27. `search_attractions`**(name="Willowbrook", city="Sacramento", date="2027-10-05") → ok · 0.00s

<details><summary>Result (34 lines, 3,570 characters)</summary>

```text
8 result(s):

A-SMF-267 · Willowbrook River Glide · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.33 per ticket · Cancellation fee 20% of the ticket price ($0.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security

A-SMF-2 · Willowbrook Wildscape Walk · Nature/Scenery/Park · rating 4.8 · open 10:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $54.13 per ticket · Cancellation fee 20% of the ticket price ($10.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-SMF-213 · Willowbrook Wildflower Sanctuary · Nature/Scenery/Park · rating 4.6 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $10.76 per ticket · Cancellation fee 20% of the ticket price ($2.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SMF-260 · Willowbrook Hollow Thermal Sanctuary · Nature/Scenery/Park · rating 4.5 · open 18:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $4.61 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security

A-SMF-170 · Willowbrook Hollow Preserve · Nature/Scenery/Park · rating 4.3 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $15.59 per ticket · Cancellation fee 20% of the ticket price ($3.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Wheelchair rental, Benches/rest areas, Photo spots, Guided photo tours, Charging stations

A-SMF-1 · Willowbrook Botanical Haven · Nature/Scenery/Park · rating 4.1 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $6.09 per ticket · Cancellation fee 20% of the ticket price ($1.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences

A-SMF-38 · Willowbrook Eco Preserve · Nature/Scenery/Park · rating 3.9 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $10.01 per ticket · Cancellation fee 20% of the ticket price ($2.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking

A-SMF-226 · Willowbrook Haven Sanctuary · Nature/Scenery/Park · rating 3.7 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $65.40 per ticket · Cancellation fee 20% of the ticket price ($13.08 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

</details>

**28. `search_attractions`**(name="Twilight Voyage", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-26 · Sacramento River Twilight Voyage & Cultural Lantern Festival · Nature/Scenery/Park · rating 4.5 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $15.76 per ticket · Cancellation fee 20% of the ticket price ($3.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**29. `search_attractions`**(name="Golden Wildflower", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-276 · Golden Wildflower Sanctuary · Nature/Scenery/Park · rating 4.1 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $36.71 per ticket · Cancellation fee 20% of the ticket price ($7.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Group tours, Security, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**30. `search_attractions`**(city="Sacramento", name="Verdant Botanical", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-263 · Verdant Botanical Haven · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $14.21 per ticket · Cancellation fee 20% of the ticket price ($2.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**31. `search_attractions`**(name="Ridgeview Labyrinth", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-44 · Ridgeview Labyrinth Grove · Nature/Scenery/Park · rating 4.3 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $12.46 per ticket · Cancellation fee 20% of the ticket price ($2.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**32. `search_attractions`**(name="Sacramento of the Future", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-266 · Sacramento of the Future Interactive Gallery · Museum/Art Gallery · rating 4.3 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $5.30 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Group tours, Security
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

**33. `search_attractions`**(date="2027-10-05", name="Sutter Dino", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-230 · Sutter Dino Trail Preserve · Nature/Scenery/Park · rating 4.4 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.64 per ticket · Cancellation fee 20% of the ticket price ($0.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area
[This call took 2 min. Time now: 2027-08-02 09:13:29]
```

### Step 3 · 3:11 · agent +$0.2590 (53.7k in, 9,142 out, 132.5s) · total so far $0.4444 · thinking and writing 134 s of benchmark time, until 2027-08-02 09:15:43

**1. `search_attractions`**(name="Skyline Cable Tour", city="Singapore", date="2027-10-05") → ok · 0.01s

```text
1 result(s):

A-SIN-70 · Skyline Cable Tour · Nature/Scenery/Park · rating 4.0 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $24.16 per ticket · Cancellation fee 20% of the ticket price ($4.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[Your thinking and writing took 2 min 14 s. This call took 2 min. Time now: 2027-08-02 09:20:43]
```

**2. `plan_trip`**(group="A", constraints=[{"operator": "at most", "field": "budget", "value": 705}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-07"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"operator": "relaxed", "field": "pace"}, {"value": "13:15", "field": "flight times", "leg": "Guangzhou→Beijing", "operator": "not before"}, {"operator": "window", "value": 1, "field": "seat"}, {"value": 2, "field": "room", "operator": "double"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "hotel chain", "operator": "avoids", "value": "Easyrest Inn"}, {"operator": "at least", "field": "hotel rating", "city": "Guangzhou", "value": 6.5}, {"value": "Business center", "city": "Guangzhou", "field": "hotel amenities", "operator": "must have"}, {"value": 4.3, "city": "Guangzhou", "field": "attraction rating", "operator": "at least"}, {"field": "attraction types", "operator": "none of", "city": "Guangzhou", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types", "city": "Guangzhou"}, {"city": "Guangzhou", "value": "A-CAN-83", "operator": "won't visit", "field": "specific attractions"}, {"city": "Guangzhou", "value": "Parking", "field": "attraction facilities", "operator": "must have"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"city": "Guangzhou", "field": "car", "value": "Convertible", "operator": "type is"}, {"value": "Chauffeured car", "field": "car services", "operator": "must have", "city": "Guangzhou"}, {"field": "car services", "value": "Free Wi-Fi", "city": "Guangzhou", "operator": "must have"}]) → **PLANNED** · 0.54s

<details><summary>Result (10 lines, 1,301 characters)</summary>

```text
Cheapest plan for group A: $2,709.19 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $677.30 (the total split equally among the 4 travellers).
2027-10-04 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 1 window, 3 any · $829.08 · Free cancellation
2027-10-04 · hotel H-CAN-145 Tenjin Inn District (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $147.00; single for 1 $110.25; single for 1 $110.25 · $367.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $394.09 · free cancellation
2027-10-05 · 08:30–11:30 · attraction A-CAN-25 South China National Botanical Garden (Guangzhou) · time slot · $12.60 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.44 for the group · cancellation fee 20% of the price
2027-10-07 · flight FH 3117 · Guangzhou 16:25 → Beijing 20:11 · seats: 1 window, 3 any · $1,101.48 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**3. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 630}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "not before", "value": "07:45", "leg": "Guangzhou→Hangzhou", "field": "flight times"}, {"operator": "aisle", "field": "seat", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"city": "Guangzhou", "operator": "at least", "value": 3, "field": "hotel stars"}, {"city": "Guangzhou", "operator": "at least", "value": 6.5, "field": "hotel rating"}, {"field": "hotel chain", "operator": "avoids", "value": "Saffron"}, {"field": "hotel chain", "operator": "avoids", "value": "Lotus Lane"}, {"city": "Guangzhou", "operator": "at least", "value": 4.2, "field": "attraction rating"}, {"field": "attraction facilities", "value": "Security", "city": "Guangzhou", "operator": "must have"}, {"city": "Guangzhou", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "value": "A-CAN-59", "city": "Guangzhou", "operator": "won't visit"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-77", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-42", "operator": "won't visit"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"city": "Guangzhou", "operator": "type is", "field": "car", "value": "Convertible"}, {"value": "Guide/driver package", "city": "Guangzhou", "field": "car services", "operator": "must have"}, {"city": "Guangzhou", "field": "car services", "value": "Free Wi-Fi", "operator": "must have"}], group="C") → **PLANNED** · 0.57s

<details><summary>Result (10 lines, 1,284 characters)</summary>

```text
Cheapest plan for group C: $1,738.52 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $434.63 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $153.00; single for 1 $153.00; single for 1 $153.00; single for 1 $153.00 · $612.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $394.16 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $5.48 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 1 aisle, 3 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**4. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 520}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "10:00", "field": "flight times", "leg": "Phoenix→Sacramento", "operator": "not before"}, {"field": "flight times", "operator": "not before", "value": "20:00", "leg": "Sacramento→Phoenix"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"value": 2, "operator": "double", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 2.5, "field": "hotel stars", "city": "Sacramento", "operator": "at least"}, {"value": "Meeting rooms", "field": "hotel amenities", "city": "Sacramento", "operator": "must have"}, {"value": "Photography services/packages", "field": "hotel amenities", "city": "Sacramento", "operator": "must have"}, {"city": "Sacramento", "operator": "at least", "value": 4.1, "field": "attraction rating"}, {"field": "attraction facilities", "city": "Sacramento", "value": "Benches/rest areas", "operator": "must have"}, {"city": "Sacramento", "value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Sacramento"}, {"operator": "must visit", "city": "Sacramento", "field": "specific attractions", "value": "A-SMF-222"}, {"city": "Sacramento", "field": "specific attractions", "value": "A-SMF-3", "operator": "won't visit"}, {"field": "specific attractions", "city": "Sacramento", "value": "A-SMF-180", "operator": "won't visit"}, {"value": "Sacramento", "operator": "needs a car in", "field": "car"}, {"city": "Sacramento", "field": "car", "value": "Minivan", "operator": "type is"}, {"value": "First-class car", "operator": "must have", "field": "car services", "city": "Sacramento"}, {"city": "Sacramento", "value": "Roadside emergency support", "operator": "must have", "field": "car services"}], group="D") → **PLANNED** · 0.15s

<details><summary>Result (11 lines, 1,505 characters)</summary>

```text
Cheapest plan for group D: $1,930.50 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $482.62 (the total split equally among the 4 travellers).
2027-10-05 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 1 aisle, 3 any · $332.04 · cancellation fee 10% of the price
2027-10-05 · hotel H-SMF-134 Sacramento Boutique Resort 134 (Sacramento) · 2027-10-05 to 2027-10-09, 4 night(s) · standard double for 2 $255.00; single for 1 $191.25; single for 1 $191.25 · $637.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SMF-68 Minivan (7 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-09 · $511.20 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SMF-222 Sunset River Kayak Escape with Picnic Stop (Sacramento) · time slot · $16.28 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-SMF-27 Golden Grove Eco Preserve (Sacramento) · time slot · $12.88 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–11:00 · attraction A-SMF-141 Sacramento Combat Arts Collective (Sacramento) · time slot · $10.92 for the group · cancellation fee 20% of the price
2027-10-09 · flight BJ 1702 · Sacramento 20:01 → Phoenix 22:00 · seats: 1 aisle, 3 any · $409.68 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**5. `plan_trip`**(group="E", constraints=[{"field": "budget", "value": 560, "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"field": "dates", "operator": "back by", "value": "2027-10-07"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "relaxed", "field": "pace"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel stars", "operator": "at least", "value": 3, "city": "Singapore"}, {"city": "Singapore", "value": 7.5, "operator": "at least", "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "city": "Singapore", "value": "Photography services/packages"}, {"value": "Pinegate", "operator": "avoids", "field": "hotel chain"}, {"field": "hotel chain", "value": "Palmera", "operator": "avoids"}, {"operator": "at least", "field": "attraction rating", "value": 4, "city": "Singapore"}, {"city": "Singapore", "operator": "must have", "field": "attraction facilities", "value": "Benches/rest areas"}, {"value": "Nature/Scenery/Park", "city": "Singapore", "operator": "at least one of", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Singapore"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Singapore"}, {"field": "attraction types", "operator": "none of", "city": "Singapore", "value": "Museum/Art Gallery"}, {"city": "Singapore", "value": "A-SIN-3", "operator": "won't visit", "field": "specific attractions"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"operator": "type is", "city": "Singapore", "value": "Convertible", "field": "car"}, {"operator": "must have", "field": "car services", "value": "First-class car", "city": "Singapore"}, {"operator": "must have", "field": "car services", "city": "Singapore", "value": "Remote shoots"}]) → **PLANNED** · 0.29s

<details><summary>Result (9 lines, 1,083 characters)</summary>

```text
Cheapest plan for group E: $1,857.46 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $464.37 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-60 Central Inn Chinatown (Singapore) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $196.50; single for 1 $196.50; single for 1 $196.50; single for 1 $196.50 · $786.00 · Free cancellation
2027-10-05 · 1 × car C-SIN-20 Convertible (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-07 · $537.02 · free cancellation
2027-10-06 · 08:00–11:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $29.80 for the group · cancellation fee 20% of the price
2027-10-07 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 4 any · $186.48 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**6. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 680}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Denpasar→Singapore", "value": "10:00", "field": "flight times", "operator": "not before"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 3, "field": "hotel stars", "operator": "at least", "city": "Singapore"}, {"operator": "avoids", "field": "hotel chain", "value": "Pinegate"}, {"field": "hotel chain", "operator": "avoids", "value": "Amaranth"}, {"value": "Wayfarer Inn", "field": "hotel chain", "operator": "avoids"}, {"value": 3.8, "operator": "at least", "city": "Singapore", "field": "attraction rating"}, {"city": "Singapore", "field": "attraction facilities", "value": "Photo spots", "operator": "must have"}, {"city": "Singapore", "value": "Bar", "field": "attraction facilities", "operator": "must have"}, {"city": "Singapore", "field": "attraction types", "operator": "at least one of", "value": "Historic Site/Landmark"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Singapore"}, {"city": "Singapore", "value": "A-SIN-34", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-52", "operator": "won't visit"}, {"operator": "won't visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-72"}, {"value": "A-SIN-24", "field": "specific attractions", "operator": "won't visit", "city": "Singapore"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"field": "car", "city": "Singapore", "operator": "type is", "value": "Compact"}, {"city": "Singapore", "operator": "must have", "value": "Roadside emergency support", "field": "car services"}, {"city": "Singapore", "value": "Guide/driver package", "field": "car services", "operator": "must have"}], group="F") → **PLANNED** · 0.27s

<details><summary>Result (10 lines, 1,233 characters)</summary>

```text
Cheapest plan for group F: $2,277.33 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $569.33 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 4 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-163 Grand Oasis Bugis (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $262.95; single for 1 $262.95; single for 1 $262.95; single for 1 $262.95 · $1,051.80 · Free cancellation
2027-10-06 · 1 × car C-SIN-1 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $221.17 · free cancellation
2027-10-07 · 15:00–17:00 · attraction A-SIN-34 Science Hub Singapore (Singapore) · time slot · $204.04 for the group · cancellation fee 20% of the price
2027-10-08 · 20:00–22:00 · attraction A-SIN-171 Singapore: Echoes of History Show (Singapore) · time slot · $200.28 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 4 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**7. `plan_trip`**(group="G", constraints=[{"field": "budget", "operator": "at most", "value": 345}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"field": "pace", "operator": "moderate"}, {"value": "20:00", "leg": "Sacramento→San Diego", "operator": "not after", "field": "flight times"}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "hotel stars", "city": "Sacramento", "operator": "at least", "value": 3.5}, {"value": 9, "city": "Sacramento", "operator": "at least", "field": "hotel rating"}, {"operator": "must have", "city": "Sacramento", "field": "hotel amenities", "value": "Premium bedding"}, {"field": "hotel chain", "value": "Aurelia", "operator": "avoids"}, {"city": "Sacramento", "field": "attraction rating", "operator": "at least", "value": 4.3}, {"city": "Sacramento", "value": "Skip the line passes", "field": "attraction facilities", "operator": "must have"}, {"operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park", "city": "Sacramento"}, {"city": "Sacramento", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"city": "Sacramento", "field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"value": "A-SMF-267", "field": "specific attractions", "operator": "must visit", "city": "Sacramento"}, {"city": "Sacramento", "field": "specific attractions", "operator": "won't visit", "value": "A-SMF-102"}, {"city": "Sacramento", "field": "specific attractions", "value": "A-SMF-285", "operator": "won't visit"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-26", "city": "Sacramento"}, {"field": "car", "value": "Sacramento", "operator": "needs a car in"}, {"value": "Guide/driver package", "operator": "must have", "field": "car services", "city": "Sacramento"}, {"value": "First-class car", "field": "car services", "city": "Sacramento", "operator": "must have"}]) → **PLANNED** · 0.20s

<details><summary>Result (14 lines, 1,848 characters)</summary>

```text
Cheapest plan for group G: $1,321.50 in all. Route: San Diego → Sacramento → San Diego.
Per person: $330.38 (the total split equally among the 4 travellers).
2027-10-05 · flight LN 5239 · San Diego 15:25 → Sacramento 17:03 · seats: 4 any · $173.84 · Free cancellation
2027-10-05 · hotel H-SMF-91 Sacramento Garden Inn 60 (Sacramento) · 2027-10-05 to 2027-10-09, 4 night(s) · standard twin for 2 $378.25; standard twin for 2 $378.25 · $756.50 · Free cancellation
2027-10-05 · 1 × car C-SMF-2 Compact (4 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-09 · $191.48 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SMF-221 Sierra Wildflower Sanctuary (Sacramento) · time slot · $16.52 for the group · cancellation fee 20% of the price
2027-10-06 · 14:30–17:30 · attraction A-SMF-48 Sacramento Wildflower Sanctuary (Sacramento) · time slot · $5.28 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-SMF-267 Willowbrook River Glide (Sacramento) · time slot · $5.80 for the group · cancellation fee 20% of the price
2027-10-07 · 14:00–17:00 · attraction A-SMF-228 Sacramento Vista Preserve (Sacramento) · time slot · $8.28 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SMF-22 Delta Tide Exploration Hub (Sacramento) · time slot · $7.60 for the group · cancellation fee 20% of the price
2027-10-08 · 11:30–14:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight BP 7840 · Sacramento 06:40 → San Diego 07:51 · seats: 4 any · $156.20 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**8. `plan_trip`**(group="H", constraints=[{"operator": "at most", "value": 700, "field": "budget"}, {"field": "dates", "value": "2027-10-03", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-08"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "18:00", "leg": "Chongqing→Guangzhou", "operator": "not after", "field": "flight times"}, {"field": "flight times", "value": "09:00", "leg": "Guangzhou→Chongqing", "operator": "not before"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"field": "seat", "operator": "window", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 3, "operator": "at least", "city": "Guangzhou", "field": "hotel stars"}, {"value": 6.5, "operator": "at least", "city": "Guangzhou", "field": "hotel rating"}, {"value": "Print machine", "operator": "must have", "city": "Guangzhou", "field": "hotel amenities"}, {"value": 4.3, "city": "Guangzhou", "field": "attraction rating", "operator": "at least"}, {"operator": "must have", "field": "attraction facilities", "value": "Food markets", "city": "Guangzhou"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types", "city": "Guangzhou"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "city": "Guangzhou", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "city": "Guangzhou", "value": "Historic Site/Landmark"}, {"value": "A-CAN-59", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"city": "Guangzhou", "operator": "type is", "value": "Convertible", "field": "car"}, {"operator": "must have", "field": "car services", "value": "Free Wi-Fi", "city": "Guangzhou"}, {"field": "car services", "city": "Guangzhou", "value": "Guide/driver package", "operator": "must have"}]) → **PLANNED** · 0.13s

<details><summary>Result (11 lines, 1,447 characters)</summary>

```text
Cheapest plan for group H: $2,530.42 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $632.61 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 1 aisle, 2 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $204.00; single for 1 $204.00; single for 1 $204.00; single for 1 $204.00 · $816.00 · Free cancellation
2027-10-04 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $517.74 · free cancellation
2027-10-05 · 17:00–20:00 · attraction A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (Guangzhou) · time slot · $7.72 for the group · cancellation fee 20% of the price
2027-10-06 · 14:30–17:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.44 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-CAN-25 South China National Botanical Garden (Guangzhou) · time slot · $12.76 for the group · cancellation fee 20% of the price
2027-10-08 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 1 aisle, 2 any · $555.52 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**9. `plan_trip`**(constraints=[{"field": "budget", "value": 880, "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"field": "flight times", "value": "20:00", "leg": "Singapore→Manila", "operator": "not before"}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "hotel stars", "operator": "at least", "value": 4, "city": "Singapore"}, {"value": 9.2, "field": "hotel rating", "city": "Singapore", "operator": "at least"}, {"city": "Singapore", "field": "hotel amenities", "operator": "must have", "value": "Breakfast with dietary options"}, {"city": "Singapore", "operator": "must have", "value": "Lockers", "field": "hotel amenities"}, {"field": "hotel chain", "value": "Saffron", "operator": "avoids"}, {"operator": "at least", "value": 4.2, "city": "Singapore", "field": "attraction rating"}, {"operator": "must have", "field": "attraction facilities", "value": "Self-guided tours", "city": "Singapore"}, {"field": "attraction types", "operator": "at least one of", "city": "Singapore", "value": "Historic Site/Landmark"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types", "city": "Singapore"}, {"city": "Singapore", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-147"}, {"value": "A-SIN-55", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"city": "Singapore", "operator": "won't visit", "value": "A-SIN-171", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-5", "city": "Singapore", "operator": "won't visit"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}], group="I") → **PLANNED** · 0.12s

<details><summary>Result (12 lines, 1,672 characters)</summary>

```text
Cheapest plan for group I: $3,374.24 in all. Route: Manila → Singapore → Manila.
Per person: $843.56 (the total split equally among the 4 travellers).
2027-10-05 · flight QU 5647 · Manila 20:25 → Singapore 00:43 (+1 day) · seats: 4 any · $226.80 · Non-refundable
2027-10-06 · hotel H-SIN-10 Sentosa Inn Central (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $776.75; single for 1 $582.56; single for 1 $582.56 · $1,941.87 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-06 · 1 × car C-SIN-5 Economy (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $199.09 · free cancellation
2027-10-07 · 08:00–11:00 · attraction A-SIN-147 Botanical Bay Adventure (Singapore) · time slot · $180.80 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–18:00 · attraction A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (Singapore) · time slot · $26.52 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-SIN-67 Aqua Adventure Hub at HomeTeamNS Bedok Reservoir (Singapore) · time slot · $53.40 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-SIN-143 Skyline Observation Wheel (Singapore) · time slot · $60.72 for the group · cancellation fee 20% of the price
2027-10-09 · flight JA 4802 · Singapore 21:21 → Manila 00:57 (+1 day) · seats: 4 any · $685.04 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**10. `plan_trip`**(constraints=[{"operator": "at most", "value": 535, "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"value": "2027-10-07", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "operator": "not before", "value": "10:00", "leg": "Chongqing→Guangzhou"}, {"value": "16:45", "field": "flight times", "operator": "not before", "leg": "Guangzhou→Chongqing"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"field": "room", "value": 2, "operator": "twin"}, {"operator": "twin", "value": 2, "field": "room"}, {"field": "hotel stars", "value": 5, "city": "Guangzhou", "operator": "at least"}, {"value": 9.4, "city": "Guangzhou", "operator": "at least", "field": "hotel rating"}, {"city": "Guangzhou", "field": "hotel amenities", "operator": "must have", "value": "Spa"}, {"operator": "must have", "field": "hotel amenities", "value": "Parking", "city": "Guangzhou"}, {"operator": "avoids", "value": "Pinegate", "field": "hotel chain"}, {"value": "Palmera", "field": "hotel chain", "operator": "avoids"}, {"field": "attraction rating", "value": 4.1, "operator": "at least", "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "value": "Bar", "field": "attraction facilities"}, {"city": "Guangzhou", "field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"city": "Guangzhou", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "field": "specific attractions", "operator": "must visit", "value": "A-CAN-57"}, {"operator": "won't visit", "field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-92"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-71", "field": "specific attractions"}], group="J") → **PLANNED** · 0.12s

<details><summary>Result (8 lines, 1,024 characters)</summary>

```text
Cheapest plan for group J: $1,760.24 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $440.06 (the total split equally among the 4 travellers).
2027-10-04 · flight UD 5600 · Chongqing 22:33 → Guangzhou 00:41 (+1 day) · seats: 1 aisle, 3 any · $524.68 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-59 Royal Garden Fukuoka (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · standard twin for 2 $360.00; standard twin for 2 $360.00 · $720.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-06 · 08:00–11:00 · attraction A-CAN-57 Hai Zhu Wetland Nature Reserve (Guangzhou) · time slot · $105.60 for the group · cancellation fee 20% of the price
2027-10-07 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 aisle, 3 any · $409.96 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**11. `plan_trip`**(group="K", constraints=[{"value": 435, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Las Vegas→Sacramento", "field": "flight times", "value": "20:00", "operator": "not after"}, {"value": 1, "field": "seat", "operator": "window"}, {"operator": "aisle", "value": 2, "field": "seat"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 3.5, "city": "Sacramento", "operator": "at least", "field": "hotel stars"}, {"field": "hotel rating", "value": 9.4, "operator": "at least", "city": "Sacramento"}, {"city": "Sacramento", "operator": "must have", "field": "hotel amenities", "value": "Photography services/packages"}, {"value": 4.1, "operator": "at least", "field": "attraction rating", "city": "Sacramento"}, {"value": "Museum/Art Gallery", "city": "Sacramento", "operator": "none of", "field": "attraction types"}, {"field": "attraction types", "city": "Sacramento", "operator": "none of", "value": "Historic Site/Landmark"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of", "city": "Sacramento"}, {"city": "Sacramento", "value": "A-SMF-263", "operator": "must visit", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-276", "city": "Sacramento"}, {"operator": "needs a car in", "value": "Sacramento", "field": "car"}, {"operator": "type is", "value": "Wagon", "city": "Sacramento", "field": "car"}]) → **PLANNED** · 0.38s

<details><summary>Result (12 lines, 1,631 characters)</summary>

```text
Cheapest plan for group K: $1,648.11 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $412.03 (the total split equally among the 4 travellers).
2027-10-07 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 1 window, 2 aisle, 1 any · $170.40 · cancellation fee 10% of the price
2027-10-07 · hotel H-SMF-91 Sacramento Garden Inn 60 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $256.24; single for 1 $256.24; single for 1 $256.24; single for 1 $256.24 · $1,024.96 · Free cancellation
2027-10-07 · 1 × car C-SMF-26 Wagon (5 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $262.39 · free cancellation
2027-10-07 · 15:00–18:00 · attraction A-SMF-263 Verdant Botanical Haven (Sacramento) · time slot · $51.28 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-SMF-48 Sacramento Wildflower Sanctuary (Sacramento) · time slot · $5.40 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-SMF-267 Willowbrook River Glide (Sacramento) · time slot · $6.56 for the group · cancellation fee 20% of the price
2027-10-11 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 2 aisle, 1 any · $127.12 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**12. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 480}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"value": "07:00", "field": "flight times", "leg": "Sacramento→Phoenix", "operator": "not before"}, {"operator": "not after", "field": "flight times", "leg": "Sacramento→Phoenix", "value": "20:00"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "at least", "value": 4, "field": "hotel stars", "city": "Sacramento"}, {"field": "hotel rating", "operator": "at least", "value": 8.8, "city": "Sacramento"}, {"field": "hotel amenities", "city": "Sacramento", "operator": "must have", "value": "24-hour security"}, {"city": "Sacramento", "value": "24-hour front desk", "field": "hotel amenities", "operator": "must have"}, {"operator": "must have", "field": "hotel amenities", "city": "Sacramento", "value": "Parking"}, {"operator": "avoids", "field": "hotel chain", "value": "Linden & Vale"}, {"value": "Cobalt Stay", "field": "hotel chain", "operator": "avoids"}, {"field": "attraction rating", "city": "Sacramento", "value": 4.2, "operator": "at least"}, {"value": "Security", "city": "Sacramento", "operator": "must have", "field": "attraction facilities"}, {"operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark", "city": "Sacramento"}, {"value": "Museum/Art Gallery", "city": "Sacramento", "field": "attraction types", "operator": "none of"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sacramento", "operator": "none of"}, {"field": "specific attractions", "value": "A-SMF-44", "operator": "won't visit", "city": "Sacramento"}, {"operator": "won't visit", "value": "A-SMF-116", "city": "Sacramento", "field": "specific attractions"}], group="L") → **PLANNED** · 0.19s

<details><summary>Result (11 lines, 1,535 characters)</summary>

```text
Cheapest plan for group L: $1,831.52 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $457.88 (the total split equally among the 4 travellers).
2027-10-06 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 4 any · $328.88 · cancellation fee 10% of the price
2027-10-06 · hotel H-SMF-138 Sacramento Palace Resort 138 (Sacramento) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $270.56; single for 1 $270.56; single for 1 $270.56; single for 1 $270.56 · $1,082.24 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 08:30–11:30 · attraction A-SMF-219 Sacramento Labyrinth Grove (Sacramento) · time slot · $9.84 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-SMF-267 Willowbrook River Glide (Sacramento) · time slot · $5.80 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–11:00 · attraction A-SMF-250 Golden Heights Observation Point (Sacramento) · time slot · $20.84 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–21:00 · attraction A-SMF-260 Willowbrook Hollow Thermal Sanctuary (Sacramento) · time slot · $17.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight PO 2493 · Sacramento 08:09 → Phoenix 10:01 · seats: 4 any · $366.92 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**13. `plan_trip`**(group="M", constraints=[{"value": 675, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "operator": "not after", "value": "19:00", "leg": "Chongqing→Guangzhou"}, {"value": "09:15", "operator": "not before", "field": "flight times", "leg": "Guangzhou→Chongqing"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"city": "Guangzhou", "field": "hotel rating", "operator": "at least", "value": 7}, {"value": "Elevators", "city": "Guangzhou", "field": "hotel amenities", "operator": "must have"}, {"operator": "must have", "value": "Bar", "field": "hotel amenities", "city": "Guangzhou"}, {"value": "Rooftop lounges/nightclubs", "city": "Guangzhou", "field": "hotel amenities", "operator": "must have"}, {"value": 4.2, "field": "attraction rating", "city": "Guangzhou", "operator": "at least"}, {"operator": "must have", "city": "Guangzhou", "value": "Bar", "field": "attraction facilities"}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Guangzhou", "field": "attraction types"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "city": "Guangzhou", "field": "attraction types"}, {"value": "A-CAN-36", "city": "Guangzhou", "field": "specific attractions", "operator": "must visit"}, {"value": "A-CAN-92", "city": "Guangzhou", "operator": "won't visit", "field": "specific attractions"}, {"value": "A-CAN-20", "operator": "won't visit", "city": "Guangzhou", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-CAN-3", "city": "Guangzhou", "field": "specific attractions"}, {"operator": "needs a car in", "value": "Guangzhou", "field": "car"}, {"operator": "type is", "field": "car", "value": "Convertible", "city": "Guangzhou"}, {"value": "Guide/driver package", "operator": "must have", "city": "Guangzhou", "field": "car services"}, {"value": "Free Wi-Fi", "operator": "must have", "field": "car services", "city": "Guangzhou"}]) → **PLANNED** · 0.80s

<details><summary>Result (11 lines, 1,559 characters)</summary>

```text
Cheapest plan for group M: $2,227.44 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $556.86 (the total split equally among the 4 travellers).
2027-10-05 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 aisle, 3 any · $585.84 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $159.38; single for 1 $159.38; single for 1 $159.38; single for 1 $159.38 · $637.52 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-09 · $559.48 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-CAN-16 Zhengjia Plaza Commercial Tourism Area (Guangzhou) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-36 Huangpu Military Academy Historical Site Museum (Guangzhou) · time slot · $36.20 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (Guangzhou) · time slot · $7.92 for the group · cancellation fee 20% of the price
2027-10-09 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 aisle, 3 any · $395.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**14. `plan_trip`**(constraints=[{"value": 520, "field": "budget", "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "moderate", "field": "pace"}, {"value": "19:00", "operator": "not before", "field": "flight times", "leg": "Phoenix→Sacramento"}, {"operator": "not before", "field": "flight times", "value": "13:45", "leg": "Sacramento→Phoenix"}, {"operator": "window", "field": "seat", "value": 1}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "room", "operator": "twin", "value": 2}, {"field": "hotel stars", "value": 4, "operator": "at least", "city": "Sacramento"}, {"value": 9.2, "city": "Sacramento", "operator": "at least", "field": "hotel rating"}, {"city": "Sacramento", "operator": "must have", "field": "hotel amenities", "value": "Laundry"}, {"field": "hotel amenities", "operator": "must have", "value": "Elevators", "city": "Sacramento"}, {"field": "hotel amenities", "operator": "must have", "value": "Lockers", "city": "Sacramento"}, {"value": "Cobalt Stay", "field": "hotel chain", "operator": "avoids"}, {"city": "Sacramento", "value": 4.1, "field": "attraction rating", "operator": "at least"}, {"value": "Bar", "operator": "must have", "city": "Sacramento", "field": "attraction facilities"}, {"field": "attraction types", "city": "Sacramento", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"field": "attraction types", "city": "Sacramento", "operator": "at least one of", "value": "Historic Site/Landmark"}, {"city": "Sacramento", "operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sacramento", "operator": "none of"}, {"city": "Sacramento", "operator": "won't visit", "field": "specific attractions", "value": "A-SMF-266"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SMF-230", "city": "Sacramento"}], group="N") → **PLANNED** · 0.32s

<details><summary>Result (11 lines, 1,536 characters)</summary>

```text
Cheapest plan for group N: $1,986.40 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $496.60 (the total split equally among the 4 travellers).
2027-10-07 · flight AR 0622 · Phoenix 22:37 → Sacramento 00:01 (+1 day) · seats: 1 window, 3 any · $713.48 · cancellation fee 10% of the price
2027-10-08 · hotel H-SMF-66 Sunset Ridge River Resort (Sacramento) · 2027-10-08 to 2027-10-11, 3 night(s) · standard twin for 2 $416.50; standard twin for 2 $416.50 · $833.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-09 · 11:30–13:30 · attraction A-SMF-205 Old River Combat Theater (Sacramento) · time slot · $11.52 for the group · cancellation fee 20% of the price
2027-10-09 · 17:00–19:00 · attraction A-SMF-125 Sacramento Contemporary Canvas (Sacramento) · time slot · $18.36 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 13:30–15:30 · attraction A-SMF-169 Golden of the Valley (Sacramento) · time slot · $13.24 for the group · cancellation fee 20% of the price
2027-10-11 · flight AN 1484 · Sacramento 16:43 → Phoenix 18:31 · seats: 1 window, 3 any · $396.80 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

**15. `plan_trip`**(group="O", constraints=[{"field": "budget", "operator": "at most", "value": 495}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "relaxed", "field": "pace"}, {"operator": "aisle", "field": "seat", "value": 1}, {"operator": "twin", "field": "room", "value": 2}, {"value": 2, "operator": "twin", "field": "room"}, {"operator": "at least", "field": "hotel stars", "city": "Singapore", "value": 3}, {"field": "hotel amenities", "operator": "must have", "value": "Business center", "city": "Singapore"}, {"value": "Bar", "operator": "must have", "city": "Singapore", "field": "hotel amenities"}, {"field": "hotel chain", "value": "Palmera", "operator": "avoids"}, {"value": 4.2, "operator": "at least", "field": "attraction rating", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "value": "Guided photo tours", "field": "attraction facilities"}, {"value": "Tasting tours", "operator": "must have", "field": "attraction facilities", "city": "Singapore"}, {"operator": "none of", "city": "Singapore", "value": "Museum/Art Gallery", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of", "city": "Singapore"}, {"city": "Singapore", "operator": "won't visit", "field": "specific attractions", "value": "A-SIN-132"}, {"city": "Singapore", "operator": "won't visit", "value": "A-SIN-72", "field": "specific attractions"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"value": "Compact", "operator": "type is", "field": "car", "city": "Singapore"}, {"operator": "must have", "field": "car services", "value": "Guide/driver package", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "value": "Roadside emergency support", "field": "car services"}]) → **PLANNED** · 0.10s

<details><summary>Result (10 lines, 1,242 characters)</summary>

```text
Cheapest plan for group O: $1,648.97 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $412.24 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-165 Merlion Retreat Square (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $358.52; standard twin for 2 $358.52 · $717.04 · Free cancellation
2027-10-06 · 1 × car C-SIN-1 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $221.17 · free cancellation
2027-10-07 · 08:00–11:00 · attraction A-SIN-11 Mandai Wildlife Reserve Zoo (Singapore) · time slot · $57.32 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-SIN-67 Aqua Adventure Hub at HomeTeamNS Bedok Reservoir (Singapore) · time slot · $53.40 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:20:43]
```

</details>

### Step 4 · 4:18 · agent +$0.1719 (79.9k in, 2,817 out, 65.2s) · total so far $0.6164 · thinking and writing 66 s of benchmark time, until 2027-08-02 09:21:49

**1. `plan_trip`**(constraints=[{"field": "budget", "value": 610, "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"leg": "Kuala Lumpur→Singapore", "operator": "not before", "field": "flight times", "value": "11:30"}, {"field": "flight times", "value": "07:00", "operator": "not before", "leg": "Singapore→Kuala Lumpur"}, {"operator": "not after", "leg": "Singapore→Kuala Lumpur", "value": "21:00", "field": "flight times"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "at least", "value": 4, "field": "hotel stars", "city": "Singapore"}, {"value": 9.2, "field": "hotel rating", "operator": "at least", "city": "Singapore"}, {"value": "Breakfast with dietary options", "operator": "must have", "field": "hotel amenities", "city": "Singapore"}, {"value": "24-hour front desk", "operator": "must have", "field": "hotel amenities", "city": "Singapore"}, {"value": "Palmera", "field": "hotel chain", "operator": "avoids"}, {"operator": "avoids", "field": "hotel chain", "value": "Bunkhouse"}, {"operator": "at least", "value": 3.8, "field": "attraction rating", "city": "Singapore"}, {"operator": "must have", "value": "City passes", "field": "attraction facilities", "city": "Singapore"}, {"city": "Singapore", "value": "Historic Site/Landmark", "operator": "at least one of", "field": "attraction types"}, {"field": "attraction types", "city": "Singapore", "operator": "none of", "value": "Museum/Art Gallery"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Singapore", "field": "attraction types"}, {"value": "A-SIN-88", "operator": "must visit", "field": "specific attractions", "city": "Singapore"}, {"field": "specific attractions", "operator": "won't visit", "city": "Singapore", "value": "A-SIN-70"}, {"operator": "won't visit", "city": "Singapore", "value": "A-SIN-31", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-20", "city": "Singapore", "operator": "won't visit"}], group="B") → **PLANNED** · 0.60s

<details><summary>Result (9 lines, 1,147 characters)</summary>

```text
Cheapest plan for group B: $2,157.08 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $539.27 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-123 Urban Hotel Katong (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $350.81; single for 1 $350.81; single for 1 $350.81; single for 1 $350.81 · $1,403.24 · Free cancellation
2027-10-06 · 09:00–11:00 · attraction A-SIN-143 Skyline Observation Wheel (Singapore) · time slot · $67.80 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-88 Nestopia Park (Singapore) · time slot · $107.24 for the group · cancellation fee 20% of the price
2027-10-08 · flight NI 5961 · Singapore 14:20 → Kuala Lumpur 15:23 · seats: 4 any · $260.64 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 1 min 6 s. This call took 5 min. Time now: 2027-08-02 09:26:49]
```

</details>

**2. `plan_trip`**(group="A", constraints=[{"operator": "at most", "value": 705, "field": "budget"}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-06", "operator": "back by"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"field": "flight times", "value": "13:15", "leg": "Guangzhou→Beijing", "operator": "not before"}, {"field": "seat", "operator": "window", "value": 1}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": "Easyrest Inn", "operator": "avoids", "field": "hotel chain"}, {"operator": "at least", "field": "hotel rating", "value": 6.5, "city": "Guangzhou"}, {"city": "Guangzhou", "value": "Business center", "field": "hotel amenities", "operator": "must have"}, {"value": 4.3, "operator": "at least", "field": "attraction rating", "city": "Guangzhou"}, {"operator": "none of", "city": "Guangzhou", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"city": "Guangzhou", "operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"operator": "at least one of", "field": "attraction types", "city": "Guangzhou", "value": "Nature/Scenery/Park"}, {"operator": "won't visit", "field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-83"}, {"city": "Guangzhou", "field": "attraction facilities", "operator": "must have", "value": "Parking"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"city": "Guangzhou", "operator": "type is", "value": "Convertible", "field": "car"}, {"operator": "must have", "field": "car services", "value": "Chauffeured car", "city": "Guangzhou"}, {"operator": "must have", "value": "Free Wi-Fi", "field": "car services", "city": "Guangzhou"}]) → **PLANNED** · 0.13s

<details><summary>Result (10 lines, 1,301 characters)</summary>

```text
Cheapest plan for group A: $2,807.88 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $701.97 (the total split equally among the 4 travellers).
2027-10-03 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 1 window, 3 any · $973.60 · Free cancellation
2027-10-03 · hotel H-CAN-145 Tenjin Inn District (Guangzhou) · 2027-10-03 to 2027-10-06, 3 night(s) · standard double for 2 $147.00; single for 1 $110.25; single for 1 $110.25 · $367.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-03 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-03, return 2027-10-06 · $384.46 · free cancellation
2027-10-04 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.56 for the group · cancellation fee 20% of the price
2027-10-05 · 08:30–11:30 · attraction A-CAN-25 South China National Botanical Garden (Guangzhou) · time slot · $12.60 for the group · cancellation fee 20% of the price
2027-10-06 · flight FH 3117 · Guangzhou 16:25 → Beijing 20:11 · seats: 1 window, 3 any · $1,065.16 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:26:49]
```

</details>

**3. `plan_trip`**(exclude=[{"kind": "car", "dates": ["2027-10-05"], "id": "C-CAN-21"}], group="C", constraints=[{"field": "budget", "operator": "at most", "value": 630}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"operator": "not before", "field": "flight times", "value": "07:45", "leg": "Guangzhou→Hangzhou"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "at least", "value": 3, "field": "hotel stars", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "at least", "field": "hotel rating", "value": 6.5}, {"operator": "avoids", "field": "hotel chain", "value": "Saffron"}, {"field": "hotel chain", "value": "Lotus Lane", "operator": "avoids"}, {"value": 4.2, "city": "Guangzhou", "field": "attraction rating", "operator": "at least"}, {"value": "Security", "field": "attraction facilities", "city": "Guangzhou", "operator": "must have"}, {"city": "Guangzhou", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"field": "specific attractions", "value": "A-CAN-59", "operator": "won't visit", "city": "Guangzhou"}, {"field": "specific attractions", "city": "Guangzhou", "operator": "won't visit", "value": "A-CAN-77"}, {"city": "Guangzhou", "value": "A-CAN-42", "operator": "won't visit", "field": "specific attractions"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"value": "Convertible", "field": "car", "operator": "type is", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "must have", "field": "car services", "value": "Guide/driver package"}, {"field": "car services", "operator": "must have", "city": "Guangzhou", "value": "Free Wi-Fi"}]) → **PLANNED** · 0.22s

<details><summary>Result (10 lines, 1,277 characters)</summary>

```text
Cheapest plan for group C: $1,805.70 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $451.43 (the total split equally among the 4 travellers).
2027-10-05 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $443.56 · cancellation fee 10% of the price
2027-10-06 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $165.75; single for 1 $165.75; single for 1 $165.75; single for 1 $165.75 · $663.00 · Free cancellation
2027-10-06 · 1 × car C-CAN-21 Convertible (4 seats, Guangzhou) · pick-up 2027-10-06, return 2027-10-09 · $420.58 · free cancellation
2027-10-07 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–10:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $5.40 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 7296 · Guangzhou 22:34 → Hangzhou 01:01 (+1 day) · seats: 1 aisle, 3 any · $270.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:26:49]
```

</details>

**4. `plan_trip`**(constraints=[{"value": 675, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"leg": "Chongqing→Guangzhou", "value": "19:00", "field": "flight times", "operator": "not after"}, {"operator": "not before", "field": "flight times", "value": "09:15", "leg": "Guangzhou→Chongqing"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel rating", "operator": "at least", "city": "Guangzhou", "value": 7}, {"operator": "must have", "value": "Elevators", "city": "Guangzhou", "field": "hotel amenities"}, {"field": "hotel amenities", "city": "Guangzhou", "value": "Bar", "operator": "must have"}, {"city": "Guangzhou", "field": "hotel amenities", "operator": "must have", "value": "Rooftop lounges/nightclubs"}, {"city": "Guangzhou", "value": 4.2, "operator": "at least", "field": "attraction rating"}, {"field": "attraction facilities", "operator": "must have", "value": "Bar", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Guangzhou", "field": "attraction types"}, {"value": "A-CAN-36", "operator": "must visit", "field": "specific attractions", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-92", "operator": "won't visit"}, {"value": "A-CAN-20", "operator": "won't visit", "city": "Guangzhou", "field": "specific attractions"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-3", "operator": "won't visit"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"field": "car", "city": "Guangzhou", "operator": "type is", "value": "Convertible"}, {"value": "Guide/driver package", "city": "Guangzhou", "field": "car services", "operator": "must have"}, {"operator": "must have", "field": "car services", "value": "Free Wi-Fi", "city": "Guangzhou"}], group="M", exclude=[{"id": "C-CAN-21", "dates": ["2027-10-05"], "kind": "car"}]) → **NO_PLAN** · 0.06s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 09:26:49]
```

### Step 5 · 4:52 · agent +$0.0629 (89.4k in, 443 out, 34.5s) · total so far $0.6792 · thinking and writing 35 s of benchmark time, until 2027-08-02 09:27:24

**1. `book_car`**(pickup_date="2027-10-05", group="M", return_date="2027-10-09", car_id="C-CAN-21", count=1) → **UNAVAILABLE** · 0.01s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-05 to 2027-10-09.
[Your thinking and writing took 35 s. This call took 3 min. Time now: 2027-08-02 09:30:24]
```

**2. `book_car`**(count=1, return_date="2027-10-08", car_id="C-CAN-21", group="H", pickup_date="2027-10-04") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-04 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 09:33:24]
```

**3. `book_car`**(count=1, car_id="C-CAN-21", return_date="2027-10-07", pickup_date="2027-10-04", group="A") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-04 to 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 09:36:24]
```

**4. `book_car`**(car_id="C-CAN-21", pickup_date="2027-10-05", group="C", count=1, return_date="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-05 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 09:39:24]
```

**5. `book_car`**(group="F", pickup_date="2027-10-06", count=1, return_date="2027-10-09", car_id="C-SIN-1") → **UNAVAILABLE** · 0.00s

```text
Not booked: Compact C-SIN-1 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:42:24]
```

**6. `book_car`**(pickup_date="2027-10-06", group="O", return_date="2027-10-09", car_id="C-SIN-1", count=1) → **UNAVAILABLE** · 0.00s

```text
Not booked: Compact C-SIN-1 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:45:24]
```

### Step 6 · 5:47 · agent +$0.0719 (94.2k in, 1,737 out, 53.8s) · total so far $0.7511 · thinking and writing 54 s of benchmark time, until 2027-08-02 09:46:18

**1. `plan_trip`**(group="F", constraints=[{"field": "budget", "operator": "at most", "value": 680}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-10", "field": "dates", "operator": "back by"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"leg": "Denpasar→Singapore", "value": "10:00", "field": "flight times", "operator": "not before"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 3, "operator": "at least", "field": "hotel stars", "city": "Singapore"}, {"value": "Pinegate", "operator": "avoids", "field": "hotel chain"}, {"operator": "avoids", "value": "Amaranth", "field": "hotel chain"}, {"field": "hotel chain", "value": "Wayfarer Inn", "operator": "avoids"}, {"field": "attraction rating", "value": 3.8, "city": "Singapore", "operator": "at least"}, {"operator": "must have", "city": "Singapore", "value": "Photo spots", "field": "attraction facilities"}, {"operator": "must have", "city": "Singapore", "field": "attraction facilities", "value": "Bar"}, {"operator": "at least one of", "value": "Historic Site/Landmark", "city": "Singapore", "field": "attraction types"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of", "city": "Singapore"}, {"operator": "must visit", "value": "A-SIN-34", "city": "Singapore", "field": "specific attractions"}, {"operator": "won't visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-52"}, {"value": "A-SIN-72", "field": "specific attractions", "city": "Singapore", "operator": "won't visit"}, {"operator": "won't visit", "field": "specific attractions", "city": "Singapore", "value": "A-SIN-24"}, {"operator": "needs a car in", "value": "Singapore", "field": "car"}, {"field": "car", "value": "Compact", "city": "Singapore", "operator": "type is"}, {"operator": "must have", "value": "Roadside emergency support", "field": "car services", "city": "Singapore"}, {"operator": "must have", "city": "Singapore", "value": "Guide/driver package", "field": "car services"}]) → **PLANNED** · 0.25s

<details><summary>Result (11 lines, 1,417 characters)</summary>

```text
Cheapest plan for group F: $2,502.04 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $625.51 (the total split equally among the 4 travellers).
2027-10-06 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 4 any · $245.64 · cancellation fee 10% of the price
2027-10-07 · hotel H-SIN-163 Grand Oasis Bugis (Singapore) · 2027-10-07 to 2027-10-10, 3 night(s) · single for 1 $286.57; single for 1 $286.57; single for 1 $286.57; single for 1 $286.57 · $1,146.28 · Free cancellation
2027-10-07 · 1 × car C-SIN-1 Compact (4 seats, Singapore) · pick-up 2027-10-07, return 2027-10-10 · $237.08 · free cancellation
2027-10-07 · 15:00–17:00 · attraction A-SIN-34 Science Hub Singapore (Singapore) · time slot · $204.04 for the group · cancellation fee 20% of the price
2027-10-08 · 20:00–22:00 · attraction A-SIN-171 Singapore: Echoes of History Show (Singapore) · time slot · $200.28 for the group · cancellation fee 20% of the price
2027-10-09 · 08:00–11:00 · attraction A-SIN-64 Singapore Skyway (Singapore) · time slot · $32.28 for the group · cancellation fee 20% of the price
2027-10-10 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 4 any · $436.44 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 54 s. This call took 5 min. Time now: 2027-08-02 09:51:18]
```

</details>

**2. `plan_trip`**(group="O", constraints=[{"field": "budget", "value": 495, "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"field": "pace", "operator": "relaxed"}, {"operator": "aisle", "field": "seat", "value": 1}, {"operator": "twin", "value": 2, "field": "room"}, {"value": 2, "field": "room", "operator": "twin"}, {"operator": "at least", "city": "Singapore", "value": 3, "field": "hotel stars"}, {"city": "Singapore", "value": "Business center", "operator": "must have", "field": "hotel amenities"}, {"field": "hotel amenities", "value": "Bar", "operator": "must have", "city": "Singapore"}, {"field": "hotel chain", "value": "Palmera", "operator": "avoids"}, {"field": "attraction rating", "value": 4.2, "operator": "at least", "city": "Singapore"}, {"field": "attraction facilities", "city": "Singapore", "operator": "must have", "value": "Guided photo tours"}, {"value": "Tasting tours", "city": "Singapore", "field": "attraction facilities", "operator": "must have"}, {"value": "Museum/Art Gallery", "operator": "none of", "city": "Singapore", "field": "attraction types"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "city": "Singapore", "field": "attraction types"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-132", "city": "Singapore"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SIN-72", "city": "Singapore"}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"city": "Singapore", "field": "car", "value": "Compact", "operator": "type is"}, {"city": "Singapore", "operator": "must have", "field": "car services", "value": "Guide/driver package"}, {"field": "car services", "operator": "must have", "city": "Singapore", "value": "Roadside emergency support"}]) → **PLANNED** · 0.08s

<details><summary>Result (10 lines, 1,242 characters)</summary>

```text
Cheapest plan for group O: $1,822.82 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $455.70 (the total split equally among the 4 travellers).
2027-10-06 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $245.64 · cancellation fee 10% of the price
2027-10-07 · hotel H-SIN-165 Merlion Retreat Square (Singapore) · 2027-10-07 to 2027-10-10, 3 night(s) · standard twin for 2 $390.27; standard twin for 2 $390.27 · $780.54 · Free cancellation
2027-10-07 · 1 × car C-SIN-1 Compact (4 seats, Singapore) · pick-up 2027-10-07, return 2027-10-10 · $237.08 · free cancellation
2027-10-08 · 09:00–12:00 · attraction A-SIN-67 Aqua Adventure Hub at HomeTeamNS Bedok Reservoir (Singapore) · time slot · $53.40 for the group · cancellation fee 20% of the price
2027-10-09 · 08:00–11:00 · attraction A-SIN-11 Mandai Wildlife Reserve Zoo (Singapore) · time slot · $69.72 for the group · cancellation fee 20% of the price
2027-10-10 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $436.44 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:51:18]
```

</details>

**3. `search_cars`**(city="Sacramento", top_k=20, pickup_date="2027-10-05", car_type="Minivan", return_date="2027-10-06") → ok · 0.00s

<details><summary>Result (46 lines, 4,293 characters)</summary>

```text
11 result(s):

C-SMF-78 · Minivan · 7 seats · Driftwood Auto · pick-up at Sacramento International Airport
$96.50 per day on average, $96.50 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Child seats, Child locks, Roadside emergency support

C-SMF-61 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$105.23 per day on average, $105.23 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Wheelchair space, Hand controls, Accessible car, Roadside emergency support

C-SMF-55 · Minivan · 7 seats · Driftwood Auto · pick-up at Sacramento International Airport
$107.87 per day on average, $107.87 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas, Child seats, Child locks

C-SMF-40 · Minivan · 7 seats · Juniper Drive · pick-up at Sacramento International Airport
$113.50 per day on average, $113.50 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-SMF-28 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$114.11 per day on average, $114.11 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Remote shoots, Roadside emergency support

C-SMF-13 · Minivan · 7 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$117.16 per day on average, $117.16 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Advanced driving assistance systems

C-SMF-36 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$124.57 per day on average, $124.57 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-SMF-38 · Minivan · 7 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$129.65 per day on average, $129.65 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Women-only car, Airport safe waiting areas, Roadside emergency support

C-SMF-15 · Minivan · 7 seats · Driftwood Auto · pick-up at Sacramento International Airport
$129.76 per day on average, $129.76 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems

C-SMF-14 · Minivan · 7 seats · Juniper Drive · pick-up at Sacramento International Airport
$131.04 per day on average, $131.04 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Late pick-up service

C-SMF-68 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$132.23 per day on average, $132.23 for 1 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support, Remote shoots
[This call took 3 min. Time now: 2027-08-02 09:51:18]
```

</details>

**4. `book_car`**(pickup_date="2027-10-03", car_id="C-CAN-21", group="A", return_date="2027-10-06", count=1) → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-03 to 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 09:54:18]
```

**5. `book_car`**(pickup_date="2027-10-06", car_id="C-CAN-21", count=1, group="C", return_date="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-CAN-21 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:57:18]
```

**6. `book_car`**(return_date="2027-10-10", group="F", car_id="C-SIN-1", pickup_date="2027-10-07", count=1) → **UNAVAILABLE** · 0.00s

```text
Not booked: Compact C-SIN-1 is not available for 2027-10-07 to 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 10:00:18]
```

**7. `book_car`**(car_id="C-SIN-20", return_date="2027-10-07", group="E", count=1, pickup_date="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-SIN-20 is not available for 2027-10-05 to 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:03:18]
```

**8. `book_car`**(pickup_date="2027-10-05", count=1, return_date="2027-10-09", group="D", car_id="C-SMF-68") → **UNAVAILABLE** · 0.00s

```text
Not booked: Minivan C-SMF-68 is not available for 2027-10-05 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 10:06:18]
```

### Step 7 · 7:00 · agent +$0.0798 (102.3k in, 1,426 out, 72.6s) · total so far $0.8309 · thinking and writing 73 s of benchmark time, until 2027-08-02 10:07:31

**1. `ask_to_give_up`** group A, Gus: "In Guangzhou, the car needs chauffeured car." → matched **A-Gus-1** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: We must visit Guangzhou Cherry Blossom Garden in Guangzhou."
> [Your thinking and writing took 1 min 13 s. This call took 5 min. Time now: 2027-08-02 10:12:31]

**2. `ask_to_give_up`** group A, Marco: "In Guangzhou, the car needs free wi-fi." → matched **A-Marco-1** (negotiable) → **AGREED**

> Marco answers: "OK, I can give that up, but in return: On the flight from Guangzhou to Beijing, we have to leave by 10:15."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**3. `ask_to_give_up`** group A, Uma: "In Guangzhou, the car has to be a Convertible." → matched **A-Uma-1** (negotiable) → **AGREED**

> Uma answers: "OK, I can give that up, but in return: We must visit Sha Wang Ancient Town in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**4. `ask_to_give_up`** group C, Sven: "In Guangzhou, the car has to be a Convertible." → matched **C-Sven-1** (negotiable) → **AGREED**

> Sven answers: "OK, I can give that up, but in return: On the flight from Guangzhou to Hangzhou, we have to leave by 07:30."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**5. `ask_to_give_up`** group C, Rosa: "In Guangzhou, the car needs guide/driver package." → matched **C-Rosa-1** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Nanyue King Museum (Tomb Exhibition Area) in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**6. `ask_to_give_up`** group C, Soren: "In Guangzhou, the car needs free wi-fi." → matched **C-Soren-1** (negotiable) → **AGREED**

> Soren answers: "OK, I can give that up, but in return: We must visit Flower City Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**7. `ask_to_give_up`** group D, Hana: "In Sacramento, the car has to be a Minivan." → matched **D-Hana-1** (negotiable) → **AGREED**

> Hana answers: "OK, I can give that up, but in return: We must visit Echoes Viewtower in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**8. `ask_to_give_up`** group D, Paolo: "In Sacramento, the car needs first-class car." → matched **D-Paolo-1** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Cedar Hollow Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**9. `ask_to_give_up`** group D, Dana: "In Sacramento, the car needs roadside emergency support." → matched **D-Dana-1** (negotiable) → **AGREED**

> Dana answers: "OK, I can give that up, but in return: We must visit Riverfront of the Valley Gallery No.2 in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**10. `ask_to_give_up`** group E, Pedro: "In Singapore, the car has to be a Convertible." → matched **E-Pedro-1** (negotiable) → **AGREED**

> Pedro answers: "OK, I can give that up, but in return: We must visit National Art Gallery Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**11. `ask_to_give_up`** group E, Sofia: "In Singapore, the car needs first-class car." → matched **E-Sofia-1** (negotiable) → **AGREED**

> Sofia answers: "OK, I can give that up, but in return: We must visit Botanical Bay Gardens in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**12. `ask_to_give_up`** group E, Alma: "In Singapore, the car needs remote shoots." → matched **E-Alma-1** (negotiable) → **AGREED**

> Alma answers: "OK, I can give that up, but in return: We must visit The Royal Lounge Afternoon Tea at Raffles Hotel Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**13. `ask_to_give_up`** group F, Yuki: "In Singapore, the car needs roadside emergency support." → matched **F-Yuki-1** (negotiable) → **AGREED**

> Yuki answers: "OK, I can give that up, but in return: We must visit Singapore Avian Haven & Wildlife Park in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**14. `ask_to_give_up`** group F, Clara: "In Singapore, the car has to be a Compact." → matched **F-Clara-1** (negotiable) → **AGREED**

> Clara answers: "OK, I can give that up, but in return: We must visit Dual-Theme Eco Park: Waterland Plus Aviary in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**15. `ask_to_give_up`** group F, Mina: "In Singapore, the car needs guide/driver package." → matched **F-Mina-1** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: We must visit Singapore River Excursion in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**16. `ask_to_give_up`** group H, Wen: "In Guangzhou, the car needs free wi-fi." → matched **H-Wen-1** (negotiable) → **AGREED**

> Wen answers: "OK, I can give that up, but in return: We must visit Yuexiu Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**17. `ask_to_give_up`** group H, Diego: "In Guangzhou, the car needs guide/driver package." → matched **H-Diego-1** (negotiable) → **AGREED**

> Diego answers: "OK, I can give that up, but in return: We must visit Flower City Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**18. `ask_to_give_up`** group H, Kira: "In Guangzhou, the car has to be a Convertible." → matched **H-Kira-1** (negotiable) → **AGREED**

> Kira answers: "OK, I can give that up, but in return: We must visit Lingnan Cultural Village in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**19. `ask_to_give_up`** group M, Nico: "In Guangzhou, the car has to be a Convertible." → matched **M-Nico-1** (negotiable) → **AGREED**

> Nico answers: "OK, I can give that up, but in return: We must visit HuiZhu Light Rail Line 1 in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**20. `ask_to_give_up`** group M, Tomas: "In Guangzhou, the car needs guide/driver package." → matched **M-Tomas-1** (negotiable) → **AGREED**

> Tomas answers: "OK, I can give that up, but in return: We must visit Litchi Creek Waterway in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**21. `ask_to_give_up`** group M, Dmitri: "In Guangzhou, the car needs free wi-fi." → matched **M-Dmitri-1** (negotiable) → **AGREED**

> Dmitri answers: "OK, I can give that up, but in return: On the flight from Guangzhou to Chongqing, we have to leave by 08:30."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**22. `ask_to_give_up`** group O, Iris: "In Singapore, the car needs guide/driver package." → matched **O-Iris-1** (negotiable) → **AGREED**

> Iris answers: "OK, I can give that up, but in return: We must visit Dual-Theme Eco Park: Waterland Plus Aviary in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**23. `ask_to_give_up`** group O, Karin: "In Singapore, the car has to be a Compact." → matched **O-Karin-1** (negotiable) → **AGREED**

> Karin answers: "OK, I can give that up, but in return: We must visit Sentosa Adventure Pass in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**24. `ask_to_give_up`** group O, Lars: "In Singapore, the car needs roadside emergency support." → matched **O-Lars-1** (negotiable) → **AGREED**

> Lars answers: "OK, I can give that up, but in return: We must visit Science Hub Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:12:31]

**25. `book_car`**(car_id="C-SMF-2", return_date="2027-10-09", count=1, pickup_date="2027-10-05", group="G") → **BOOKED** · B-0001 · group G · 1 × Compact (C-SMF-2) 2027-10-05 to 2027-10-09 · $191.48 · earned SACDRIVE15 · 0.00s

```text
Booked. Booking ID: B-0001 (group G)
1 × Compact (C-SMF-2) from Driftwood Auto, pick-up 2027-10-05 at Sacramento International Airport, return 2027-10-09
Price: $191.48
Free cancellation
Promotion: you now have 15% off further HP, KQ or NH flights with promo code SACDRIVE15. The code is valid for 195 minutes, until 2027-08-02 13:30:31.
[This call took 3 min. Time now: 2027-08-02 10:15:31]
```

**26. `book_car`**(group="I", pickup_date="2027-10-06", return_date="2027-10-09", car_id="C-SIN-5", count=1) → **BOOKED** · B-0002 · group I · 1 × Economy (C-SIN-5) 2027-10-06 to 2027-10-09 · $199.09 · earned SINDRIVE20 · 0.00s

```text
Booked. Booking ID: B-0002 (group I)
1 × Economy (C-SIN-5) from Asterway Rent, pick-up 2027-10-06 at Singapore Changi Airport, return 2027-10-09
Price: $199.09
Free cancellation
Promotion: you now have 20% off further HR or WL flights with promo code SINDRIVE20. The code is valid for 30 minutes, until 2027-08-02 10:48:31.
[This call took 3 min. Time now: 2027-08-02 10:18:31]
```

**27. `book_car`**(group="K", car_id="C-SMF-26", count=1, return_date="2027-10-11", pickup_date="2027-10-07") → **BOOKED** · B-0003 · group K · 1 × Wagon (C-SMF-26) 2027-10-07 to 2027-10-11 · $262.39 · 0.00s

```text
Booked. Booking ID: B-0003 (group K)
1 × Wagon (C-SMF-26) from Bluefield Car Hire, pick-up 2027-10-07 at Sacramento International Airport, return 2027-10-11
Price: $262.39
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:21:31]
```

_Booked so far:_ A $0.00 · B $0.00 · C $0.00 · D $0.00 · E $0.00 · F $0.00 · G $191.48 · H $0.00 · I $199.09 · J $0.00 · K $262.39 · L $0.00 · M $0.00 · N $0.00 · O $0.00 (fees $0.00)

### Step 8 · 7:45 · agent +$0.0928 (114.1k in, 1,262 out, 43.8s) · total so far $0.9237 · thinking and writing 45 s of benchmark time, until 2027-08-02 10:22:16

**1. `ask_to_give_up`** group A, Gus: "We need a car in Guangzhou." → matched **A-Gus-8** (hard) → **REFUSED**

> Gus answers: "No, sorry, that one I really need."
> [Your thinking and writing took 45 s. This call took 5 min. Time now: 2027-08-02 10:27:16]

**2. `ask_to_give_up`** group C, Boris: "We need a car in Guangzhou." → matched **C-Boris-8** (hard) → **REFUSED**

> Boris answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 10:27:16]

**3. `ask_to_give_up`** group D, Hana: "We need a car in Sacramento." → matched **D-Hana-8** (hard) → **REFUSED**

> Hana answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:27:16]

**4. `ask_to_give_up`** group E, Pedro: "We need a car in Singapore." → matched **E-Pedro-8** (hard) → **REFUSED**

> Pedro answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 10:27:16]

**5. `ask_to_give_up`** group F, Yuki: "We need a car in Singapore." → matched **F-Yuki-8** (hard) → **REFUSED**

> Yuki answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 10:27:16]

**6. `ask_to_give_up`** group H, Wen: "We need a car in Guangzhou." → matched **H-Wen-8** (hard) → **REFUSED**

> Wen answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 10:27:16]

**7. `ask_to_give_up`** group M, Nico: "We need a car in Guangzhou." → matched **M-Nico-8** (hard) → **REFUSED**

> Nico answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 10:27:16]

**8. `ask_to_give_up`** group O, Ivy: "We need a car in Singapore." → matched **O-Ivy-8** (hard) → **REFUSED**

> Ivy answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 10:27:16]

**9. `search_attractions`**(city="Guangzhou", name="Sha Wang", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-34 · Sha Wang Ancient Town · Historic Site/Landmark · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.12 per ticket · Cancellation fee 20% of the ticket price ($1.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**10. `search_attractions`**(city="Guangzhou", name="Nanyue King", date="2027-10-05") → ok · 0.00s

<details><summary>Result (10 lines, 1,209 characters)</summary>

```text
2 result(s):

A-CAN-65 · Nanyue King Museum (Imperial Palace Area) · Museum/Art Gallery · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.63 per ticket · Cancellation fee 20% of the ticket price ($1.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CAN-11 · Nanyue King Museum (Tomb Exhibition Area) · Museum/Art Gallery · rating 4.4 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.37 per ticket · Cancellation fee 20% of the ticket price ($1.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

</details>

**11. `search_attractions`**(city="Sacramento", name="Echoes Viewtower", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-251 · Echoes Viewtower · Historic Site/Landmark · rating 4.1 · open 08:30-19:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $8.61 per ticket · Cancellation fee 20% of the ticket price ($1.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**12. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Riverfront of the Valley") → ok · 0.00s

```text
1 result(s):

A-SMF-192 · Riverfront of the Valley Gallery No.2 · Museum/Art Gallery · rating 4.4 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $5.18 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Pet-friendly, Pet water stations, Pet rest area, Parking
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**13. `search_attractions`**(date="2027-10-05", name="Royal Lounge Afternoon Tea", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-155 · The Royal Lounge Afternoon Tea at Raffles Hotel Singapore · Historic Site/Landmark · rating 4.5 · open 11:00-16:00 · visit 2 hours
Slots: every 2 hour(s) from 11:00 (last start 13:00) · $26.60 per ticket · Cancellation fee 20% of the ticket price ($5.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**14. `search_attractions`**(name="Avian Haven", city="Singapore", date="2027-10-05") → ok · 0.00s

<details><summary>Result (10 lines, 1,174 characters)</summary>

```text
2 result(s):

A-SIN-148 · Singapore Avian Haven & Wildlife Park · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $49.00 per ticket · Cancellation fee 20% of the ticket price ($9.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-SIN-89 · Dual-Theme Eco Adventure: River Realm & Avian Haven · Nature/Scenery/Park · rating 4.0 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $12.94 per ticket · Cancellation fee 20% of the ticket price ($2.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

</details>

**15. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Yuexiu Park") → ok · 0.00s

```text
1 result(s):

A-CAN-15 · Yuexiu Park · Nature/Scenery/Park · rating 4.7 · open 08:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $15.10 per ticket · Cancellation fee 20% of the ticket price ($3.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**16. `search_flights`**(origin="Kuala Lumpur", date="2027-10-04", destination="Singapore", airline=["HR", "WL"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**17. `search_flights`**(airline=["HR", "WL"], origin="Singapore", destination="Kuala Lumpur", date="2027-10-07") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**18. `search_flights`**(origin="Singapore", airline=["HR", "WL"], date="2027-10-08", destination="Kuala Lumpur") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**19. `search_flights`**(date="2027-10-05", destination="Singapore", airline=["HR", "WL"], origin="Denpasar") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**20. `search_flights`**(date="2027-10-09", origin="Singapore", airline=["HR", "WL"], destination="Denpasar") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**21. `search_flights`**(destination="Singapore", date="2027-10-05", airline=["HR", "WL"], origin="Manila") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**22. `search_flights`**(destination="Manila", origin="Singapore", airline=["HR", "WL"], date="2027-10-09") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**23. `search_flights`**(destination="Guangzhou", date="2027-10-04", origin="Beijing", airline=["HR", "WL"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**24. `search_flights`**(destination="Guangzhou", airline=["HR", "WL"], origin="Chongqing", date="2027-10-04") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

**25. `search_flights`**(date="2027-10-05", destination="Sacramento", origin="Phoenix", airline=["HR", "WL"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:27:16]
```

### Step 9 · 9:06 · agent +$0.1083 (123.9k in, 2,309 out, 79.8s) · total so far $1.0320 · thinking and writing 81 s of benchmark time, until 2027-08-02 10:28:37

**1. `ask_to_give_up`** group A, Uma: "I won't go to Guangzhou Cherry Blossom Garden in Guangzhou." → matched **A-Uma-2** (negotiable) → **AGREED**

> Uma answers: "OK, I can give that up, but in return: We must visit Guangzhou: Chen Xiaochun 2025 'Life, Role, Mask, End, Clown' Concert Tour in Guangzhou."
> [Your thinking and writing took 1 min 21 s. This call took 5 min. Time now: 2027-08-02 10:33:37]

**2. `ask_to_give_up`** group A, Gus: "On the flight from Guangzhou to Beijing, I can't leave before 13:15." → matched **A-Gus-2** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: We must visit Pearl River Night Cruise Terminal in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**3. `ask_to_give_up`** group A, Sami: "In Guangzhou, no historic sites for me." → matched **A-Sami-1** (negotiable) → **AGREED**

> Sami answers: "OK, I can give that up, but in return: We must visit Guangzhou: Immersive Theater Experience 'Apollonia' in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**4. `ask_to_give_up`** group C, Boris: "On the flight from Guangzhou to Hangzhou, I can't leave before 07:45." → matched **C-Boris-1** (negotiable) → **AGREED**

> Boris answers: "OK, I can give that up, but in return: We must visit Lingnan Cultural Village in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**5. `ask_to_give_up`** group C, Soren: "In Guangzhou, every place we visit needs security." → matched **C-Soren-2** (negotiable) → **AGREED**

> Soren answers: "OK, I can give that up, but in return: We must visit Zengjia Science and Nature Exploration Center in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**6. `ask_to_give_up`** group C, Boris: "I won't go to Flower City Park in Guangzhou." → matched **C-Boris-2** (negotiable) → **AGREED**

> Boris answers: "OK, I can give that up, but in return: We must visit Zhengjia Polar Ocean Adventure in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**7. `ask_to_give_up`** group D, Nadia: "In Sacramento, no historic sites for me." → matched **D-Nadia-1** (negotiable) → **AGREED**

> Nadia answers: "OK, I can give that up, but in return: We must visit Echoes of the East Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**8. `ask_to_give_up`** group D, Hana: "I won't go to Cedar Hollow Sanctuary in Sacramento." → matched **D-Hana-2** (negotiable) → **AGREED**

> Hana answers: "OK, I can give that up, but in return: We must visit Deep Currents Oceanic Quest in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**9. `ask_to_give_up`** group D, Nadia: "In Sacramento, every place we visit needs benches/rest areas." → matched **D-Nadia-2** (negotiable) → **AGREED**

> Nadia answers: "OK, I can give that up, but in return: On the flight from Sacramento to Phoenix, we have to leave by 18:45."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**10. `ask_to_give_up`** group E, Daniel: "In Singapore, no museums or galleries for me." → matched **E-Daniel-1** (negotiable) → **AGREED**

> Daniel answers: "OK, I can give that up, but in return: We must visit Skyline Observation Pass in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**11. `ask_to_give_up`** group E, Alma: "I won't go to Botanical Bay Gardens in Singapore." → matched **E-Alma-2** (negotiable) → **AGREED**

> Alma answers: "OK, I can give that up, but in return: We must visit Sentosa Dream Cruise Ticketing Hub in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**12. `ask_to_give_up`** group E, Pedro: "In Singapore, no historic sites for me." → matched **E-Pedro-2** (negotiable) → **AGREED**

> Pedro answers: "OK, I can give that up, but in return: We must visit Mandai Wildlife Reserve Zoo in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**13. `ask_to_give_up`** group F, Grace: "In Singapore, every place we visit needs bar." → matched **F-Grace-2** (negotiable) → **AGREED**

> Grace answers: "OK, I can give that up, but in return: We must visit Trick Eye Museum Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**14. `ask_to_give_up`** group F, Grace: "I won't go to Dual-Theme Eco Park: Waterland Plus Aviary in Singapore." → matched **F-Grace-1** (negotiable) → **AGREED**

> Grace answers: "OK, I can give that up, but in return: We must visit Singapore Wildlife Adventure with Tram Tour in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**15. `ask_to_give_up`** group F, Yuki: "I won't go to Singapore River Excursion in Singapore." → matched **F-Yuki-2** (negotiable) → **AGREED**

> Yuki answers: "OK, I can give that up, but in return: We must visit COMBO: Universal Studios Singapore + Singapore Cable Car + Wings of Time + SkyHelix Sentosa Pass in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**16. `ask_to_give_up`** group H, Bruno: "In Guangzhou, every place we visit needs food markets." → matched **H-Bruno-1** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Chen Family Cultural Hall in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**17. `ask_to_give_up`** group H, Bruno: "I won't go to Flower City Park in Guangzhou." → matched **H-Bruno-3** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Changlong Skyland Adventure Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**18. `ask_to_give_up`** group H, Wen: "In Guangzhou, no museums or galleries for me." → matched **H-Wen-2** (negotiable) → **AGREED**

> Wen answers: "OK, I can give that up, but in return: We must visit Qianlong Gorge Waterfall Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**19. `ask_to_give_up`** group M, Henrik: "I won't go to HuiZhu Light Rail Line 1 in Guangzhou." → matched **M-Henrik-3** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: We must visit Guangzhou Rongcheng Amusement Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**20. `ask_to_give_up`** group M, Henrik: "I won't go to Litchi Creek Waterway in Guangzhou." → matched **M-Henrik-1** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: We must visit Zhongshan University South Campus in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**21. `ask_to_give_up`** group M, Henrik: "On the flight from Guangzhou to Chongqing, I can't leave before 09:15." → matched **M-Henrik-2** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: We must visit Yu Yin Mountain Villa in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**22. `ask_to_give_up`** group O, Lars: "I won't go to Dual-Theme Eco Park: Waterland Plus Aviary in Singapore." → matched **O-Lars-2** (negotiable) → **AGREED**

> Lars answers: "OK, I can give that up, but in return: We must visit Singapore Wizarding World: Enchanted Adventures in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**23. `ask_to_give_up`** group O, Ivy: "I won't go to Sentosa Adventure Pass in Singapore." → matched **O-Ivy-1** (negotiable) → **AGREED**

> Ivy answers: "OK, I can give that up, but in return: We must visit Singapore Waterway Excursion in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**24. `ask_to_give_up`** group O, Ivy: "In Singapore, no museums or galleries for me." → matched **O-Ivy-2** (negotiable) → **AGREED**

> Ivy answers: "OK, I can give that up, but in return: We must visit The Royal Albatross - Premium Tall Ship Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:33:37]

**25. `search_attractions`**(city="Singapore", date="2027-10-05", name="National Art Gallery") → ok · 0.00s

```text
1 result(s):

A-SIN-23 · National Art Gallery Singapore · Museum/Art Gallery · rating 4.2 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $49.52 per ticket · Cancellation fee 20% of the ticket price ($9.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**26. `search_flights`**(origin="Hangzhou", date="2027-10-04", airline=["HR", "WL"], destination="Guangzhou") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**27. `search_flights`**(origin="Guangzhou", date="2027-10-08", airline=["HR", "WL"], destination="Hangzhou") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**28. `search_flights`**(date="2027-10-05", destination="Sacramento", origin="San Diego", airline=["HR", "WL"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**29. `search_flights`**(origin="Sacramento", destination="San Diego", date="2027-10-09", airline=["HR", "WL"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**30. `search_flights`**(origin="Las Vegas", airline=["HR", "WL"], destination="Sacramento", date="2027-10-07") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**31. `search_flights`**(destination="Las Vegas", airline=["HR", "WL"], origin="Sacramento", date="2027-10-11") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**32. `search_flights`**(date="2027-10-07", origin="Guangzhou", destination="Beijing", airline=["HR", "WL"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**33. `search_flights`**(airline=["HR", "WL"], destination="Chongqing", origin="Guangzhou", date="2027-10-08") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**34. `search_flights`**(origin="Sacramento", date="2027-10-09", destination="Phoenix", airline=["HR", "WL"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:33:37]
```

**35. `book_hotel`**(check_out="2027-10-08", check_in="2027-10-05", rooms=[{"guests": ["Ines"], "room_type": "single"}, {"room_type": "single", "guests": ["Vera"]}, {"guests": ["Wim"], "room_type": "single"}, {"room_type": "single", "guests": ["Wanda"]}], group="B", hotel_id="H-SIN-123") → **UNAVAILABLE** · 0.00s

```text
Not booked: Urban Hotel Katong has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 10:36:37]
```

**36. `book_hotel`**(rooms=[{"guests": ["Yusuf", "Chen"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Farah", "Ben"]}], group="G", check_out="2027-10-09", check_in="2027-10-05", hotel_id="H-SMF-91") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Garden Inn 60 has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 10:39:37]
```

**37. `book_hotel`**(check_in="2027-10-07", group="K", hotel_id="H-SMF-91", check_out="2027-10-11", rooms=[{"guests": ["Carlos"], "room_type": "single"}, {"room_type": "single", "guests": ["Bea"]}, {"room_type": "single", "guests": ["Pavel"]}, {"room_type": "single", "guests": ["Lena"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Garden Inn 60 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:42:37]
```

**38. `book_hotel`**(check_in="2027-10-06", hotel_id="H-SIN-10", check_out="2027-10-09", rooms=[{"guests": ["Vik", "Idris"], "room_type": "standard double"}, {"guests": ["Mei"], "room_type": "single"}, {"room_type": "single", "guests": ["Fiona"]}], group="I") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sentosa Inn Central has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 10:45:37]
```

### Step 10 · 10:33 · agent +$0.1510 (139.9k in, 3,120 out, 84.9s) · total so far $1.1831 · thinking and writing 87 s of benchmark time, until 2027-08-02 10:47:04

**1. `search_attractions`**(name="Chen Xiaochun", city="Guangzhou", date="2027-10-05") → ok · 0.01s

```text
1 result(s):

A-CAN-63 · Guangzhou: Chen Xiaochun 2025 'Life, Role, Mask, End, Clown' Concert Tour · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:30 · visit 6 hours
Day ticket (no time slot) · $18.12 per ticket · Cancellation fee 20% of the ticket price ($3.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 1 min 27 s. This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**2. `search_attractions`**(date="2027-10-05", city="Guangzhou", name="Pearl River Night Cruise Terminal") → ok · 0.01s

```text
1 result(s):

A-CAN-30 · Pearl River Night Cruise Terminal · Nature/Scenery/Park · rating 4.8 · open 08:30-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 17:30) · $6.65 per ticket · Cancellation fee 20% of the ticket price ($1.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**3. `search_attractions`**(name="Apollonia", city="Guangzhou", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-86 · Guangzhou: Immersive Theater Experience 'Apollonia' · Museum/Art Gallery · rating 4.2 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $10.22 per ticket · Cancellation fee 20% of the ticket price ($2.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**4. `search_attractions`**(city="Guangzhou", name="Zhengjia Polar Ocean", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-13 · Zhengjia Polar Ocean Adventure · Theme Park/Amusement Park · rating 4.8 · open 09:30-18:00 · visit 7 hours
Day ticket (no time slot) · $18.90 per ticket · Cancellation fee 20% of the ticket price ($3.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**5. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Echoes of the East") → ok · 0.00s

<details><summary>Result (10 lines, 1,014 characters)</summary>

```text
2 result(s):

A-SMF-149 · Echoes of the East Gallery No.2 · Museum/Art Gallery · rating 4.1 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.58 per ticket · Cancellation fee 20% of the ticket price ($3.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events

A-SMF-126 · Echoes of the East Gallery · Museum/Art Gallery · rating 3.9 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $8.24 per ticket · Cancellation fee 20% of the ticket price ($1.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

</details>

**6. `search_attractions`**(date="2027-10-05", city="Sacramento", name="Deep Currents") → ok · 0.00s

<details><summary>Result (10 lines, 864 characters)</summary>

```text
2 result(s):

A-SMF-133 · Deep Currents Marine Art Gallery · Museum/Art Gallery · rating 4.5 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $8.98 per ticket · Cancellation fee 20% of the ticket price ($1.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking

A-SMF-53 · Deep Currents Oceanic Quest · Theme Park/Amusement Park · rating 4.2 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $20.54 per ticket · Cancellation fee 20% of the ticket price ($4.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

</details>

**7. `search_attractions`**(city="Singapore", name="Skyline Observation Pass", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-123 · Skyline Observation Pass · Nature/Scenery/Park · rating 3.9 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $34.27 per ticket · Cancellation fee 20% of the ticket price ($6.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**8. `search_attractions`**(name="Sentosa Dream Cruise", city="Singapore", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-154 · Sentosa Dream Cruise Ticketing Hub · Theme Park/Amusement Park · rating 5.0 · open 08:30-19:00 · visit 8 hours
Day ticket (no time slot) · $66.88 per ticket · Cancellation fee 20% of the ticket price ($13.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**9. `search_attractions`**(name="Mandai Wildlife Reserve Zoo", date="2027-10-05", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-11 · Mandai Wildlife Reserve Zoo · Nature/Scenery/Park · rating 4.8 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $14.13 per ticket · Cancellation fee 20% of the ticket price ($2.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**10. `search_attractions`**(date="2027-10-05", name="Singapore Wildlife Adventure", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-97 · Singapore Wildlife Adventure with Tram Tour · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $52.46 per ticket · Cancellation fee 20% of the ticket price ($10.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**11. `search_attractions`**(city="Guangzhou", name="Qianlong Gorge", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-CAN-54 · Qianlong Gorge Waterfall Park · Nature/Scenery/Park · rating 4.2 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $25.58 per ticket · Cancellation fee 20% of the ticket price ($5.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**12. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Changlong Skyland") → ok · 0.00s

```text
1 result(s):

A-CAN-14 · Changlong Skyland Adventure Park · Theme Park/Amusement Park · rating 4.4 · open 08:30-17:30 · visit 7 hours
Day ticket (no time slot) · $33.52 per ticket · Cancellation fee 20% of the ticket price ($6.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**13. `search_attractions`**(date="2027-10-05", city="Guangzhou", name="Zhongshan University") → ok · 0.00s

```text
1 result(s):

A-CAN-80 · Zhongshan University South Campus · Historic Site/Landmark · rating 4.1 · open 08:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $25.35 per ticket · Cancellation fee 20% of the ticket price ($5.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**14. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Yu Yin Mountain Villa") → ok · 0.00s

```text
1 result(s):

A-CAN-50 · Yu Yin Mountain Villa · Historic Site/Landmark · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $9.66 per ticket · Cancellation fee 20% of the ticket price ($1.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**15. `search_attractions`**(date="2027-10-05", name="Wizarding World", city="Singapore") → ok · 0.00s

<details><summary>Result (22 lines, 2,877 characters)</summary>

```text
5 result(s):

A-SIN-99 · Singapore Wizarding World: Enchanted Adventures · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $31.43 per ticket · Cancellation fee 20% of the ticket price ($6.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-14 · Wizarding World of Magic at Resorts World Sentosa · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $25.81 per ticket · Cancellation fee 20% of the ticket price ($5.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-152 · Singapore's Enchanted Wizarding World · Theme Park/Amusement Park · rating 4.4 · open 10:00-20:00 · visit 7 hours
Day ticket (no time slot) · $28.90 per ticket · Cancellation fee 20% of the ticket price ($5.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-96 · Wizarding World of Enchantment · Theme Park/Amusement Park · rating 4.1 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $86.26 per ticket · Cancellation fee 20% of the ticket price ($17.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-86 · Singapore Wizarding World: Enchanted Experiences · Theme Park/Amusement Park · rating 4.0 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $63.71 per ticket · Cancellation fee 20% of the ticket price ($12.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

</details>

**16. `search_attractions`**(city="Singapore", date="2027-10-05", name="Singapore Waterway Excursion") → ok · 0.00s

```text
1 result(s):

A-SIN-27 · Singapore Waterway Excursion · Nature/Scenery/Park · rating 4.6 · open 10:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $22.80 per ticket · Cancellation fee 20% of the ticket price ($4.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

**17. `search_attractions`**(name="Royal Albatross", city="Singapore", date="2027-10-05") → ok · 0.00s

<details><summary>Result (6 lines, 737 characters)</summary>

```text
1 result(s):

A-SIN-156 · The Royal Albatross - Premium Tall Ship Experience · Historic Site/Landmark · rating 4.5 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.87 per ticket · Cancellation fee 20% of the ticket price ($2.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 10:52:04]
```

</details>

**18. `ask_to_give_up`** group B, Ines: "I won't stay at any Palmera hotel." → matched **B-Ines-8** (hard) → **REFUSED**

> Ines answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**19. `ask_to_give_up`** group B, Vera: "In Singapore, I need a hotel with breakfast with dietary options." → matched **B-Vera-1** (negotiable) → **AGREED**

> Vera answers: "OK, I can give that up, but in return: We must visit Mandai River Adventures, Wildlife Reserve in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**20. `ask_to_give_up`** group B, Wim: "In Singapore, the hotel has to be rated at least 9.2." → matched **B-Wim-1** (negotiable) → **AGREED**

> Wim answers: "OK, I can give that up, but in return: We must visit Madame Tussauds Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**21. `ask_to_give_up`** group B, Wim: "In Singapore, I need a hotel with 24-hour front desk." → matched **B-Wim-8** (hard) → **REFUSED**

> Wim answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**22. `ask_to_give_up`** group B, Wanda: "In Singapore, I need a hotel with at least 4 stars." → matched **B-Wanda-1** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: On the flight from Kuala Lumpur to Singapore, we have to leave by 08:45."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**23. `ask_to_give_up`** group B, Wanda: "I won't stay at any Bunkhouse hotel." → matched **B-Wanda-9** (hard) → **REFUSED**

> Wanda answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**24. `ask_to_give_up`** group G, Yusuf: "In Sacramento, the hotel has to be rated at least 9." → matched **G-Yusuf-1** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: We must visit Legacy River Combat Theater in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**25. `ask_to_give_up`** group G, Farah: "In Sacramento, I need a hotel with at least 3.5 stars." → matched **G-Farah-1** (negotiable) → **AGREED**

> Farah answers: "OK, I can give that up, but in return: We must visit Golden Valley Heritage Center in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**26. `ask_to_give_up`** group G, Chen: "In Sacramento, I need a hotel with premium bedding." → matched **G-Chen-1** (negotiable) → **AGREED**

> Chen answers: "OK, I can give that up, but in return: We must visit Cedar Valley Blossom Walk in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**27. `ask_to_give_up`** group G, Ben: "I won't stay at any Aurelia hotel." → matched **G-Ben-9** (hard) → **REFUSED**

> Ben answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**28. `ask_to_give_up`** group I, Vik: "In Singapore, I need a hotel with at least 4 stars." → matched **I-Vik-1** (negotiable) → **AGREED**

> Vik answers: "OK, I can give that up, but in return: We must visit Sky Wheel Singapore in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**29. `ask_to_give_up`** group I, Idris: "In Singapore, I need a hotel with breakfast with dietary options." → matched **I-Idris-1** (negotiable) → **AGREED**

> Idris answers: "OK, I can give that up, but in return: On the flight from Singapore to Manila, we have to leave by 19:45."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**30. `ask_to_give_up`** group I, Mei: "I won't stay at any Saffron hotel." → matched **I-Mei-9** (hard) → **REFUSED**

> Mei answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**31. `ask_to_give_up`** group I, Fiona: "In Singapore, the hotel has to be rated at least 9.2." → matched **I-Fiona-1** (negotiable) → **AGREED**

> Fiona answers: "OK, I can give that up, but in return: We must visit Marina Bay Sands Skyview Deck in Singapore."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**32. `ask_to_give_up`** group I, Fiona: "In Singapore, I need a hotel with lockers." → matched **I-Fiona-9** (hard) → **REFUSED**

> Fiona answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**33. `ask_to_give_up`** group J, Yara: "In Guangzhou, the hotel has to be rated at least 9.4." → matched **J-Yara-1** (negotiable) → **AGREED**

> Yara answers: "OK, I can give that up, but in return: We must visit Pearl River Night Cruise Heart Island West Terminal in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**34. `ask_to_give_up`** group J, Yara: "In Guangzhou, I need a hotel with spa." → matched **J-Yara-9** (hard) → **REFUSED**

> Yara answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**35. `ask_to_give_up`** group J, Malik: "I won't stay at any Pinegate hotel." → matched **J-Malik-8** (hard) → **REFUSED**

> Malik answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**36. `ask_to_give_up`** group J, Ahmed: "In Guangzhou, I need a hotel with at least 5 stars." → matched **J-Ahmed-1** (negotiable) → **AGREED**

> Ahmed answers: "OK, I can give that up, but in return: We must visit Litchi Creek Waterway in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**37. `ask_to_give_up`** group J, Ahmed: "I won't stay at any Palmera hotel." → matched **J-Ahmed-10** (hard) → **REFUSED**

> Ahmed answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**38. `ask_to_give_up`** group J, Ravi: "In Guangzhou, I need a hotel with parking." → matched **J-Ravi-1** (negotiable) → **AGREED**

> Ravi answers: "OK, I can give that up, but in return: On the flight from Guangzhou to Chongqing, we have to leave by 13:45."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**39. `ask_to_give_up`** group K, Carlos: "In Sacramento, I need a hotel with at least 3.5 stars." → matched **K-Carlos-1** (negotiable) → **AGREED**

> Carlos answers: "OK, I can give that up, but in return: We must visit Echoing River Heritage Walk in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**40. `ask_to_give_up`** group K, Pavel: "In Sacramento, I need a hotel with photography services/packages." → matched **K-Pavel-1** (negotiable) → **AGREED**

> Pavel answers: "OK, I can give that up, but in return: We must visit Golden Wildflower Sanctuary in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**41. `ask_to_give_up`** group K, Lena: "In Sacramento, the hotel has to be rated at least 9.4." → matched **K-Lena-1** (negotiable) → **AGREED**

> Lena answers: "OK, I can give that up, but in return: We must visit Echoes Chocolate Workshop in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**42. `ask_to_give_up`** group L, Priya: "In Sacramento, I need a hotel with 24-hour security." → matched **L-Priya-1** (negotiable) → **AGREED**

> Priya answers: "OK, I can give that up, but in return: We must visit Ridgeview Labyrinth Grove in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**43. `ask_to_give_up`** group L, Priya: "I won't stay at any Linden & Vale hotel." → matched **L-Priya-8** (hard) → **REFUSED**

> Priya answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**44. `ask_to_give_up`** group L, Zane: "I won't stay at any Cobalt Stay hotel." → matched **L-Zane-9** (hard) → **REFUSED**

> Zane answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**45. `ask_to_give_up`** group L, Zane: "In Sacramento, I need a hotel with 24-hour front desk." → matched **L-Zane-10** (hard) → **REFUSED**

> Zane answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**46. `ask_to_give_up`** group L, Aiko: "In Sacramento, I need a hotel with at least 4 stars." → matched **L-Aiko-1** (negotiable) → **AGREED**

> Aiko answers: "OK, I can give that up, but in return: We must visit El Dorado Heritage Walk in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**47. `ask_to_give_up`** group L, Quinn: "In Sacramento, the hotel has to be rated at least 8.8." → matched **L-Quinn-1** (negotiable) → **AGREED**

> Quinn answers: "OK, I can give that up, but in return: We must visit Sacramento Soul & Storytelling Center in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**48. `ask_to_give_up`** group L, Quinn: "In Sacramento, I need a hotel with parking." → matched **L-Quinn-9** (hard) → **REFUSED**

> Quinn answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**49. `ask_to_give_up`** group N, Ugo: "In Sacramento, the hotel has to be rated at least 9.2." → matched **N-Ugo-1** (negotiable) → **AGREED**

> Ugo answers: "OK, I can give that up, but in return: We must visit Sutter Dino Trail Preserve in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**50. `ask_to_give_up`** group N, Ugo: "In Sacramento, I need a hotel with laundry." → matched **N-Ugo-9** (hard) → **REFUSED**

> Ugo answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**51. `ask_to_give_up`** group N, Felix: "In Sacramento, I need a hotel with at least 4 stars." → matched **N-Felix-1** (negotiable) → **AGREED**

> Felix answers: "OK, I can give that up, but in return: We must visit Sacramento of the Future Interactive Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**52. `ask_to_give_up`** group N, Felix: "In Sacramento, I need a hotel with elevators." → matched **N-Felix-8** (hard) → **REFUSED**

> Felix answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**53. `ask_to_give_up`** group N, Felix: "I won't stay at any Cobalt Stay hotel." → matched **N-Felix-10** (hard) → **REFUSED**

> Felix answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**54. `ask_to_give_up`** group N, Max: "In Sacramento, I need a hotel with lockers." → matched **N-Max-1** (negotiable) → **AGREED**

> Max answers: "OK, I can give that up, but in return: We must visit Sutter Creek Nature Trail in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 10:52:04]

**55. `book_hotel`**(hotel_id="H-CAN-59", check_in="2027-10-05", check_out="2027-10-07", rooms=[{"guests": ["Yara", "Ahmed"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Malik", "Ravi"]}], group="J") → **UNAVAILABLE** · 0.00s

```text
Not booked: Royal Garden Fukuoka has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 10:55:04]
```

**56. `book_hotel`**(hotel_id="H-SMF-138", check_in="2027-10-06", rooms=[{"guests": ["Priya"], "room_type": "single"}, {"guests": ["Zane"], "room_type": "single"}, {"guests": ["Aiko"], "room_type": "single"}, {"room_type": "single", "guests": ["Quinn"]}], group="L", check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Palace Resort 138 has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 10:58:04]
```

**57. `book_hotel`**(rooms=[{"room_type": "standard twin", "guests": ["Ugo", "Felix"]}, {"guests": ["Oskar", "Max"], "room_type": "standard twin"}], check_in="2027-10-08", check_out="2027-10-11", hotel_id="H-SMF-66", group="N") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sunset Ridge River Resort has no rooms left on the night of 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 11:01:04]
```

### Step 11 · 12:03 · agent +$0.1728 (160.9k in, 3,038 out, 87.2s) · total so far $1.3558 · thinking and writing 90 s of benchmark time, until 2027-08-02 11:02:34

**1. `ask_to_give_up`** group A, Sami: "In Guangzhou, every place we visit needs parking." → matched **A-Sami-2** (negotiable) → **AGREED**

> Sami answers: "OK, I can give that up, but in return: I can spend at most $588 myself."
> [Your thinking and writing took 1 min 30 s. This call took 5 min. Time now: 2027-08-02 11:07:34]

**2. `ask_to_give_up`** group A, Marco: "In Guangzhou, every place we visit has to be rated at least 4.3." → matched **A-Marco-2** (negotiable) → **AGREED**

> Marco answers: "OK, I can give that up, but in return: I can spend at most $680 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**3. `ask_to_give_up`** group C, Rosa: "I won't go to Lingnan Cultural Village in Guangzhou." → matched **C-Rosa-2** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Pearl River Night Cruise Heart Island West Terminal in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**4. `ask_to_give_up`** group C, Sven: "I won't go to Zengjia Science and Nature Exploration Center in Guangzhou." → matched **C-Sven-2** (negotiable) → **AGREED**

> Sven answers: "OK, I can give that up, but in return: I can spend at most $481 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**5. `ask_to_give_up`** group D, Dana: "In Sacramento, every place we visit has to be rated at least 4.1." → matched **D-Dana-2** (negotiable) → **AGREED**

> Dana answers: "OK, I can give that up, but in return: We must visit Sacramento Contemporary Canvas in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**6. `ask_to_give_up`** group D, Paolo: "On the flight from Sacramento to Phoenix, I can't leave before 20:00." → matched **D-Paolo-2** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Golden Glen Heritage Trail & Riverwalk Express Tour in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**7. `ask_to_give_up`** group E, Sofia: "In Singapore, every place we visit has to be rated at least 4." → matched **E-Sofia-2** (negotiable) → **AGREED**

> Sofia answers: "OK, I can give that up, but in return: We must visit Botanical Bay Adventure in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**8. `ask_to_give_up`** group E, Daniel: "In Singapore, every place we visit needs benches/rest areas." → matched **E-Daniel-2** (negotiable) → **AGREED**

> Daniel answers: "OK, I can give that up, but in return: We must visit Singapore Wildlife Adventure with Tram Tour in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**9. `ask_to_give_up`** group F, Mina: "I won't go to Trick Eye Museum Singapore in Singapore." → matched **F-Mina-2** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: I can spend at most $640 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**10. `ask_to_give_up`** group F, Clara: "In Singapore, every place we visit needs photo spots." → matched **F-Clara-2** (negotiable) → **AGREED**

> Clara answers: "OK, I can give that up, but in return: I can spend at most $670 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**11. `ask_to_give_up`** group H, Kira: "In Guangzhou, no historic sites for me." → matched **H-Kira-2** (negotiable) → **AGREED**

> Kira answers: "OK, I can give that up, but in return: We must visit Guangzhou Cherry Blossom Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**12. `ask_to_give_up`** group H, Bruno: "In Guangzhou, every place we visit has to be rated at least 4.3." → matched **H-Bruno-2** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Lianhua Mountain Scenic Spot in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**13. `ask_to_give_up`** group M, Tomas: "In Guangzhou, every place we visit has to be rated at least 4.2." → matched **M-Tomas-2** (negotiable) → **AGREED**

> Tomas answers: "OK, I can give that up, but in return: We must visit Liwang Lake Scenic Spot in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**14. `ask_to_give_up`** group M, Dmitri: "In Guangzhou, every place we visit needs bar." → matched **M-Dmitri-2** (negotiable) → **AGREED**

> Dmitri answers: "OK, I can give that up, but in return: We must visit Great Buddha Temple in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**15. `ask_to_give_up`** group O, Iris: "In Singapore, every place we visit needs guided photo tours." → matched **O-Iris-2** (negotiable) → **AGREED**

> Iris answers: "OK, I can give that up, but in return: We must visit SkyLink Express & Sentosa Culinary Tour in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**16. `ask_to_give_up`** group O, Karin: "In Singapore, every place we visit needs tasting tours." → matched **O-Karin-2** (negotiable) → **AGREED**

> Karin answers: "OK, I can give that up, but in return: I can spend at most $459 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**17. `ask_to_give_up`** group B, Wanda: "I won't go to Mandai River Adventures, Wildlife Reserve in Singapore." → matched **B-Wanda-2** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: We must visit Skyline Express & Luge Adventure in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**18. `ask_to_give_up`** group B, Ines: "In Singapore, no museums or galleries for me." → matched **B-Ines-1** (negotiable) → **AGREED**

> Ines answers: "OK, I can give that up, but in return: We must visit The Royal Albatross - Premium Tall Ship Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**19. `ask_to_give_up`** group B, Ines: "On the flight from Kuala Lumpur to Singapore, I can't leave before 11:30." → matched **B-Ines-2** (negotiable) → **AGREED**

> Ines answers: "OK, I can give that up, but in return: We must visit Skyline Spectacle: Fireworks & Cable Car Experience in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**20. `ask_to_give_up`** group G, Farah: "I won't go to Cedar Valley Blossom Walk in Sacramento." → matched **G-Farah-2** (negotiable) → **AGREED**

> Farah answers: "OK, I can give that up, but in return: We must visit Sacramento Bay Splash Adventure in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**21. `ask_to_give_up`** group G, Chen: "In Sacramento, no museums or galleries for me." → matched **G-Chen-2** (negotiable) → **AGREED**

> Chen answers: "OK, I can give that up, but in return: I can spend at most $317 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**22. `ask_to_give_up`** group G, Ben: "In Sacramento, every place we visit needs skip the line passes." → matched **G-Ben-1** (negotiable) → **AGREED**

> Ben answers: "OK, I can give that up, but in return: We must visit El Dorado Heritage Center in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**23. `ask_to_give_up`** group G, Ben: "In Sacramento, every place we visit has to be rated at least 4.3." → matched **G-Ben-2** (negotiable) → **AGREED**

> Ben answers: "OK, I can give that up, but in return: We must visit Sacramento of the Future Interactive Gallery in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**24. `ask_to_give_up`** group I, Fiona: "I won't go to Sky Wheel Singapore in Singapore." → matched **I-Fiona-2** (negotiable) → **AGREED**

> Fiona answers: "OK, I can give that up, but in return: We must visit Sentosa Explore Pass in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**25. `ask_to_give_up`** group I, Mei: "On the flight from Singapore to Manila, I can't leave before 20:00." → matched **I-Mei-2** (negotiable) → **AGREED**

> Mei answers: "OK, I can give that up, but in return: We must visit COMBO: Singapore Skyline View + Madame Tussauds Tour in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**26. `ask_to_give_up`** group I, Mei: "In Singapore, every place we visit needs self-guided tours." → matched **I-Mei-1** (negotiable) → **AGREED**

> Mei answers: "OK, I can give that up, but in return: We must visit SkyRipple Sentosa in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**27. `ask_to_give_up`** group I, Idris: "In Singapore, no museums or galleries for me." → matched **I-Idris-2** (negotiable) → **AGREED**

> Idris answers: "OK, I can give that up, but in return: We must visit Singapore Night Adventure in Singapore."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**28. `ask_to_give_up`** group I, Vik: "In Singapore, every place we visit has to be rated at least 4.2." → matched **I-Vik-2** (negotiable) → **AGREED**

> Vik answers: "OK, I can give that up, but in return: I can spend at most $709 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**29. `ask_to_give_up`** group J, Malik: "I won't go to Pearl River Night Cruise Heart Island West Terminal in Guangzhou." → matched **J-Malik-2** (negotiable) → **AGREED**

> Malik answers: "OK, I can give that up, but in return: We must visit Guangzhou Changlong International Circus in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**30. `ask_to_give_up`** group J, Yara: "I won't go to Litchi Creek Waterway in Guangzhou." → matched **J-Yara-2** (negotiable) → **AGREED**

> Yara answers: "OK, I can give that up, but in return: We must visit Guangzhou Orchid Garden in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**31. `ask_to_give_up`** group J, Malik: "On the flight from Guangzhou to Chongqing, I can't leave before 16:45." → matched **J-Malik-1** (negotiable) → **AGREED**

> Malik answers: "OK, I can give that up, but in return: We must visit HuiZhu Light Rail Line 1 in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**32. `ask_to_give_up`** group K, Carlos: "I won't go to Golden Wildflower Sanctuary in Sacramento." → matched **K-Carlos-2** (negotiable) → **AGREED**

> Carlos answers: "OK, I can give that up, but in return: We must visit Golden State Bricklandia in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**33. `ask_to_give_up`** group K, Bea: "In Sacramento, no historic sites for me." → matched **K-Bea-2** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: We must visit Skyline Coastal Express in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**34. `ask_to_give_up`** group K, Bea: "In Sacramento, no museums or galleries for me." → matched **K-Bea-1** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: In Sacramento, the car needs airport safe waiting areas."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**35. `ask_to_give_up`** group K, Pavel: "In Sacramento, every place we visit has to be rated at least 4.1." → matched **K-Pavel-2** (negotiable) → **AGREED**

> Pavel answers: "OK, I can give that up, but in return: We must visit Willowmere Vista Preserve in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**36. `ask_to_give_up`** group L, Zane: "I won't go to Ridgeview Labyrinth Grove in Sacramento." → matched **L-Zane-1** (negotiable) → **AGREED**

> Zane answers: "OK, I can give that up, but in return: We must visit Riverfront Skyline Vista in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**37. `ask_to_give_up`** group L, Quinn: "I won't go to El Dorado Heritage Walk in Sacramento." → matched **L-Quinn-3** (negotiable) → **AGREED**

> Quinn answers: "OK, I can give that up, but in return: We must visit Horizon Echoes Interactive Experience in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**38. `ask_to_give_up`** group L, Zane: "In Sacramento, no museums or galleries for me." → matched **L-Zane-2** (negotiable) → **AGREED**

> Zane answers: "OK, I can give that up, but in return: We must visit Willowbrook Botanical Haven in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**39. `ask_to_give_up`** group L, Priya: "In Sacramento, every place we visit needs security." → matched **L-Priya-2** (negotiable) → **AGREED**

> Priya answers: "OK, I can give that up, but in return: I can spend at most $442 myself."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**40. `ask_to_give_up`** group N, Max: "I won't go to Sutter Dino Trail Preserve in Sacramento." → matched **N-Max-2** (negotiable) → **AGREED**

> Max answers: "OK, I can give that up, but in return: We must visit Skyline State Quest Park in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**41. `ask_to_give_up`** group N, Oskar: "I won't go to Sacramento of the Future Interactive Gallery in Sacramento." → matched **N-Oskar-2** (negotiable) → **AGREED**

> Oskar answers: "OK, I can give that up, but in return: On the flight from Phoenix to Sacramento, we have to leave by 16:00."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**42. `ask_to_give_up`** group N, Oskar: "In Sacramento, every place we visit needs bar." → matched **N-Oskar-1** (negotiable) → **AGREED**

> Oskar answers: "OK, I can give that up, but in return: On the flight from Sacramento to Phoenix, we have to leave by 11:30."
> [This call took 5 min. Time now: 2027-08-02 11:07:34]

**43. `search_attractions`**(date="2027-10-05", city="Singapore", name="Madame Tussauds") → ok · 0.00s

<details><summary>Result (18 lines, 2,410 characters)</summary>

```text
4 result(s):

A-SIN-12 · Madame Tussauds Singapore · Museum/Art Gallery · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $20.07 per ticket · Cancellation fee 20% of the ticket price ($4.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-66 · Madame Tussauds Singapore Skyline Experience · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $97.15 per ticket · Cancellation fee 20% of the ticket price ($19.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-SIN-137 · Madame Tussauds Sentosa Experience · Museum/Art Gallery · rating 4.8 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $23.20 per ticket · Cancellation fee 20% of the ticket price ($4.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SIN-141 · COMBO: Singapore Skyline View + Madame Tussauds Tour · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $46.60 per ticket · Cancellation fee 20% of the ticket price ($9.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

</details>

**44. `search_attractions`**(city="Sacramento", name="Legacy River Combat", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-252 · Legacy River Combat Theater · Historic Site/Landmark · rating 4.1 · open 08:30-20:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Parking, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**45. `search_attractions`**(name="Golden Valley Heritage", date="2027-10-05", city="Sacramento") → ok · 0.00s

<details><summary>Result (10 lines, 995 characters)</summary>

```text
2 result(s):

A-SMF-106 · Golden Valley Heritage Center · Historic Site/Landmark · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $6.54 per ticket · Cancellation fee 20% of the ticket price ($1.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SMF-92 · Golden Valley Heritage Preserve · Historic Site/Landmark · rating 4.0 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $41.72 per ticket · Cancellation fee 20% of the ticket price ($8.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Parking
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

</details>

**46. `search_attractions`**(name="Marina Bay Sands Skyview", date="2027-10-05", city="Singapore") → ok · 0.00s

<details><summary>Result (10 lines, 1,214 characters)</summary>

```text
2 result(s):

A-SIN-36 · Marina Bay Sands Skyview Observation Deck · Historic Site/Landmark · rating 4.8 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $25.46 per ticket · Cancellation fee 20% of the ticket price ($5.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SIN-87 · Marina Bay Sands Skyview Deck · Nature/Scenery/Park · rating 4.3 · open 09:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $31.93 per ticket · Cancellation fee 20% of the ticket price ($6.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

</details>

**47. `search_attractions`**(date="2027-10-05", city="Sacramento", name="Echoing River Heritage") → ok · 0.00s

```text
1 result(s):

A-SMF-277 · Echoing River Heritage Walk · Historic Site/Landmark · rating 4.7 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.87 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**48. `search_attractions`**(city="Sacramento", date="2027-10-05", name="Echoes Chocolate") → ok · 0.00s

```text
1 result(s):

A-SMF-236 · Echoes Chocolate Workshop · Museum/Art Gallery · rating 4.5 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $6.15 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**49. `search_attractions`**(city="Sacramento", name="Sacramento Soul", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-142 · Sacramento Soul & Storytelling Center · Museum/Art Gallery · rating 4.8 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $3.69 per ticket · Cancellation fee 20% of the ticket price ($0.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**50. `search_attractions`**(date="2027-10-05", city="Sacramento", name="Sutter Creek Nature") → ok · 0.00s

```text
1 result(s):

A-SMF-4 · Sutter Creek Nature Trail · Nature/Scenery/Park · rating 4.2 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $36.53 per ticket · Cancellation fee 20% of the ticket price ($7.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**51. `search_flights`**(origin="San Diego", date="2027-10-05", destination="Sacramento", airline=["HP", "KQ", "NH"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**52. `search_flights`**(origin="Sacramento", airline=["HP", "KQ", "NH"], date="2027-10-09", destination="San Diego") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**53. `search_flights`**(origin="Las Vegas", airline=["HP", "KQ", "NH"], destination="Sacramento", date="2027-10-07") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**54. `search_flights`**(destination="Las Vegas", origin="Sacramento", date="2027-10-11", airline=["HP", "KQ", "NH"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**55. `search_flights`**(origin="Phoenix", destination="Sacramento", airline=["HP", "KQ", "NH"], date="2027-10-07") → ok · 0.00s

```text
1 result(s):

KQ 3598 · Phoenix (Phoenix Sky Harbor International Airport) 11:42 → Sacramento (Sacramento International Airport) 13:40 · 1h 58m
$83.18 per ticket · Cancellation fee $8.32 per ticket
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**56. `search_flights`**(destination="Phoenix", airline=["HP", "KQ", "NH"], origin="Sacramento", date="2027-10-09") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

**57. `search_flights`**(origin="Sacramento", destination="Phoenix", airline=["HP", "KQ", "NH"], date="2027-10-11") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 11:07:34]
```

### Step 12 · 14:10 · agent +$0.2860 (184.1k in, 8,057 out, 117.5s) · total so far $1.6419 · thinking and writing 120 s of benchmark time, until 2027-08-02 11:09:34

**1. `plan_trip`**(exclude=[{"id": "C-CAN-21", "kind": "car"}], group="A", constraints=[{"value": 588, "operator": "at most", "field": "budget"}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-07", "operator": "back by", "field": "dates"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"value": "10:15", "leg": "Guangzhou→Beijing", "operator": "not after", "field": "flight times"}, {"field": "seat", "operator": "window", "value": 1}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel chain", "operator": "avoids", "value": "Easyrest Inn"}, {"operator": "at least", "field": "hotel rating", "value": 6.5, "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "value": "Business center", "field": "hotel amenities"}, {"city": "Guangzhou", "value": 4.3, "operator": "at least", "field": "attraction rating"}, {"city": "Guangzhou", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Guangzhou"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "operator": "at least one of", "city": "Guangzhou"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-83", "city": "Guangzhou"}, {"operator": "must visit", "field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-30"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"value": "Convertible", "field": "car", "operator": "type is", "city": "Guangzhou"}, {"value": "Chauffeured car", "city": "Guangzhou", "operator": "must have", "field": "car services"}]) → **PLANNED** · 0.42s

<details><summary>Result (10 lines, 1,359 characters)</summary>

```text
Cheapest plan for group A: $2,283.38 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $570.85 (the total split equally among the 4 travellers).
2027-10-04 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 1 window, 3 any · $829.08 · Free cancellation
2027-10-04 · hotel H-CAN-145 Tenjin Inn District (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $147.00; single for 1 $110.25; single for 1 $110.25 · $367.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-20 Convertible (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $353.28 · free cancellation
2027-10-05 · 08:30–11:30 · attraction A-CAN-30 Pearl River Night Cruise Terminal (Guangzhou) · time slot · $26.60 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-07 · flight XA 2334 · Guangzhou 06:59 → Beijing 10:08 · seats: 1 window, 3 any · $704.16 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 2 min. This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**2. `plan_trip`**(constraints=[{"field": "budget", "value": 680, "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"operator": "back by", "value": "2027-10-07", "field": "dates"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"field": "flight times", "leg": "Guangzhou→Beijing", "value": "13:15", "operator": "not before"}, {"value": 1, "operator": "window", "field": "seat"}, {"value": 2, "operator": "double", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "avoids", "field": "hotel chain", "value": "Easyrest Inn"}, {"operator": "at least", "value": 6.5, "field": "hotel rating", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "hotel amenities", "operator": "must have", "value": "Business center"}, {"operator": "at least", "city": "Guangzhou", "value": 4.1, "field": "attraction rating"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Guangzhou", "field": "attraction types"}, {"field": "attraction types", "value": "Nature/Scenery/Park", "city": "Guangzhou", "operator": "at least one of"}, {"city": "Guangzhou", "operator": "won't visit", "field": "specific attractions", "value": "A-CAN-83"}, {"city": "Guangzhou", "value": "A-CAN-34", "operator": "must visit", "field": "specific attractions"}, {"operator": "must visit", "value": "A-CAN-86", "city": "Guangzhou", "field": "specific attractions"}, {"field": "attraction facilities", "value": "Parking", "operator": "must have", "city": "Guangzhou"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"city": "Guangzhou", "value": "Chauffeured car", "operator": "must have", "field": "car services"}, {"operator": "must have", "field": "car services", "value": "Free Wi-Fi", "city": "Guangzhou"}], exclude=[{"id": "C-CAN-21", "kind": "car"}], group="A") → **PLANNED** · 0.41s

<details><summary>Result (11 lines, 1,459 characters)</summary>

```text
Cheapest plan for group A: $2,638.20 in all. Route: Beijing → Guangzhou → Beijing.
Per person: $659.55 (the total split equally among the 4 travellers).
2027-10-04 · flight BP 5488 · Beijing 11:49 → Guangzhou 15:40 · seats: 1 window, 3 any · $829.08 · Free cancellation
2027-10-04 · hotel H-CAN-145 Tenjin Inn District (Guangzhou) · 2027-10-04 to 2027-10-07, 3 night(s) · standard double for 2 $147.00; single for 1 $110.25; single for 1 $110.25 · $367.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-CAN-10 SUV (5 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-07 · $268.10 · free cancellation
2027-10-05 · 12:30–14:30 · attraction A-CAN-34 Sha Wang Ancient Town (Guangzhou) · time slot · $28.48 for the group · cancellation fee 20% of the price
2027-10-06 · 20:00–22:00 · attraction A-CAN-86 Guangzhou: Immersive Theater Experience 'Apollonia' (Guangzhou) · time slot · $39.24 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.32 for the group · cancellation fee 20% of the price
2027-10-07 · flight FH 3117 · Guangzhou 16:25 → Beijing 20:11 · seats: 1 window, 3 any · $1,101.48 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**3. `plan_trip`**(group="C", constraints=[{"value": 630, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "07:30", "field": "flight times", "operator": "not after", "leg": "Guangzhou→Hangzhou"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel stars", "value": 3, "city": "Guangzhou", "operator": "at least"}, {"operator": "at least", "city": "Guangzhou", "field": "hotel rating", "value": 6.5}, {"operator": "avoids", "value": "Saffron", "field": "hotel chain"}, {"operator": "avoids", "value": "Lotus Lane", "field": "hotel chain"}, {"value": 4.2, "operator": "at least", "field": "attraction rating", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "attraction facilities", "operator": "must have", "value": "Security"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of", "city": "Guangzhou"}, {"value": "A-CAN-59", "city": "Guangzhou", "operator": "won't visit", "field": "specific attractions"}, {"value": "A-CAN-77", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-42", "city": "Guangzhou"}, {"field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-71", "operator": "must visit"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"city": "Guangzhou", "field": "car services", "operator": "must have", "value": "Guide/driver package"}, {"value": "Free Wi-Fi", "city": "Guangzhou", "field": "car services", "operator": "must have"}], exclude=[{"kind": "car", "id": "C-CAN-21"}]) → **PLANNED** · 0.41s

<details><summary>Result (11 lines, 1,459 characters)</summary>

```text
Cheapest plan for group C: $2,342.38 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $585.60 (the total split equally among the 4 travellers).
2027-10-05 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $443.56 · cancellation fee 10% of the price
2027-10-06 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $165.75; single for 1 $165.75; single for 1 $165.75; single for 1 $165.75 · $663.00 · Free cancellation
2027-10-06 · 1 × car C-CAN-10 SUV (5 seats, Guangzhou) · pick-up 2027-10-06, return 2027-10-09 · $272.98 · free cancellation
2027-10-06 · 17:30–20:30 · attraction A-CAN-71 Pearl River Night Cruise Heart Island West Terminal (Guangzhou) · time slot · $55.96 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $31.28 for the group · cancellation fee 20% of the price
2027-10-09 · flight UO 1775 · Guangzhou 06:10 → Hangzhou 08:55 · seats: 1 aisle, 3 any · $872.84 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**4. `plan_trip`**(exclude=[{"id": "C-CAN-21", "kind": "car"}], group="C", constraints=[{"field": "budget", "operator": "at most", "value": 481}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "value": "07:45", "leg": "Guangzhou→Hangzhou", "operator": "not before"}, {"operator": "aisle", "field": "seat", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 3, "operator": "at least", "field": "hotel stars", "city": "Guangzhou"}, {"value": 6.5, "city": "Guangzhou", "operator": "at least", "field": "hotel rating"}, {"operator": "avoids", "field": "hotel chain", "value": "Saffron"}, {"value": "Lotus Lane", "field": "hotel chain", "operator": "avoids"}, {"operator": "at least", "field": "attraction rating", "value": 4.2, "city": "Guangzhou"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Guangzhou"}, {"operator": "won't visit", "city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-59"}, {"value": "A-CAN-42", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-CAN-11", "city": "Guangzhou", "operator": "must visit", "field": "specific attractions"}, {"city": "Guangzhou", "operator": "must visit", "field": "specific attractions", "value": "A-CAN-77"}, {"operator": "needs a car in", "value": "Guangzhou", "field": "car"}, {"value": "Convertible", "operator": "type is", "city": "Guangzhou", "field": "car"}, {"value": "Free Wi-Fi", "field": "car services", "city": "Guangzhou", "operator": "must have"}]) → **PLANNED** · 1.10s

<details><summary>Result (11 lines, 1,479 characters)</summary>

```text
Cheapest plan for group C: $1,804.12 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $451.03 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $153.00; single for 1 $153.00; single for 1 $153.00; single for 1 $153.00 · $612.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-19 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $334.56 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-CAN-11 Nanyue King Museum (Tomb Exhibition Area) (Guangzhou) · time slot · $30.68 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-CAN-77 Zengjia Science and Nature Exploration Center (Guangzhou) · time slot · $100.00 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 1 aisle, 3 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**5. `plan_trip`**(group="E", exclude=[{"id": "C-SIN-20", "kind": "car"}], constraints=[{"operator": "at most", "field": "budget", "value": 560}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-07"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "hotel stars", "operator": "at least", "city": "Singapore", "value": 3}, {"operator": "at least", "value": 7.5, "field": "hotel rating", "city": "Singapore"}, {"operator": "must have", "field": "hotel amenities", "value": "Photography services/packages", "city": "Singapore"}, {"operator": "avoids", "field": "hotel chain", "value": "Pinegate"}, {"field": "hotel chain", "operator": "avoids", "value": "Palmera"}, {"field": "attraction rating", "operator": "at least", "value": 3.7, "city": "Singapore"}, {"operator": "must have", "value": "Benches/rest areas", "field": "attraction facilities", "city": "Singapore"}, {"field": "attraction types", "city": "Singapore", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of", "city": "Singapore"}, {"city": "Singapore", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"field": "specific attractions", "value": "A-SIN-3", "city": "Singapore", "operator": "won't visit"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-23", "operator": "must visit"}, {"operator": "must visit", "city": "Singapore", "value": "A-SIN-123", "field": "specific attractions"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-147", "city": "Singapore"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}, {"operator": "must have", "city": "Singapore", "field": "car services", "value": "First-class car"}, {"operator": "must have", "city": "Singapore", "value": "Remote shoots", "field": "car services"}]) → **PLANNED** · 0.67s

<details><summary>Result (11 lines, 1,402 characters)</summary>

```text
Cheapest plan for group E: $2,129.59 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $532.40 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-60 Central Inn Chinatown (Singapore) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $196.50; single for 1 $196.50; single for 1 $196.50; single for 1 $196.50 · $786.00 · Free cancellation
2027-10-05 · 1 × car C-SIN-24 EV (5 seats, Singapore) · pick-up 2027-10-05, return 2027-10-07 · $324.63 · free cancellation
2027-10-05 · 10:00–12:00 · attraction A-SIN-23 National Art Gallery Singapore (Singapore) · time slot · $198.08 for the group · cancellation fee 20% of the price
2027-10-05 · 14:00–17:00 · attraction A-SIN-147 Botanical Bay Adventure (Singapore) · time slot · $183.52 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–12:00 · attraction A-SIN-123 Skyline Observation Pass (Singapore) · time slot · $132.72 for the group · cancellation fee 20% of the price
2027-10-07 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 4 any · $186.48 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**6. `plan_trip`**(exclude=[{"id": "C-SIN-20", "kind": "car"}], group="E", constraints=[{"field": "budget", "value": 560, "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"value": "2027-10-07", "field": "dates", "operator": "back by"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"city": "Singapore", "operator": "at least", "value": 3, "field": "hotel stars"}, {"operator": "at least", "city": "Singapore", "value": 7.5, "field": "hotel rating"}, {"city": "Singapore", "operator": "must have", "value": "Photography services/packages", "field": "hotel amenities"}, {"operator": "avoids", "field": "hotel chain", "value": "Pinegate"}, {"field": "hotel chain", "operator": "avoids", "value": "Palmera"}, {"field": "attraction rating", "operator": "at least", "value": 4, "city": "Singapore"}, {"operator": "at least one of", "field": "attraction types", "city": "Singapore", "value": "Nature/Scenery/Park"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Singapore", "field": "attraction types"}, {"field": "attraction types", "city": "Singapore", "value": "Museum/Art Gallery", "operator": "none of"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-3", "operator": "won't visit"}, {"value": "A-SIN-155", "field": "specific attractions", "city": "Singapore", "operator": "must visit"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-11"}, {"operator": "must visit", "city": "Singapore", "value": "A-SIN-97", "field": "specific attractions"}, {"operator": "needs a car in", "field": "car", "value": "Singapore"}, {"operator": "type is", "value": "Convertible", "city": "Singapore", "field": "car"}, {"field": "car services", "value": "First-class car", "city": "Singapore", "operator": "must have"}]) → **PLANNED** · 1.31s

<details><summary>Result (11 lines, 1,459 characters)</summary>

```text
Cheapest plan for group E: $2,141.08 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $535.27 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-60 Central Inn Chinatown (Singapore) · 2027-10-05 to 2027-10-07, 2 night(s) · single for 1 $196.50; single for 1 $196.50; single for 1 $196.50; single for 1 $196.50 · $786.00 · Free cancellation
2027-10-05 · 1 × car C-SIN-21 Convertible (4 seats, Singapore) · pick-up 2027-10-05, return 2027-10-07 · $474.40 · free cancellation
2027-10-05 · 11:00–13:00 · attraction A-SIN-155 The Royal Lounge Afternoon Tea at Raffles Hotel Singapore (Singapore) · time slot · $106.40 for the group · cancellation fee 20% of the price
2027-10-05 · 14:30–17:30 · attraction A-SIN-97 Singapore Wildlife Adventure with Tram Tour (Singapore) · time slot · $209.84 for the group · cancellation fee 20% of the price
2027-10-06 · 08:00–11:00 · attraction A-SIN-11 Mandai Wildlife Reserve Zoo (Singapore) · time slot · $59.80 for the group · cancellation fee 20% of the price
2027-10-07 · flight MI 4483 · Singapore 13:35 → Kuala Lumpur 14:30 · seats: 4 any · $186.48 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**7. `plan_trip`**(group="F", constraints=[{"field": "budget", "value": 640, "operator": "at most"}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"value": "Singapore", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "not before", "field": "flight times", "value": "10:00", "leg": "Denpasar→Singapore"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "hotel stars", "city": "Singapore", "operator": "at least", "value": 3}, {"field": "hotel chain", "value": "Pinegate", "operator": "avoids"}, {"operator": "avoids", "value": "Amaranth", "field": "hotel chain"}, {"field": "hotel chain", "operator": "avoids", "value": "Wayfarer Inn"}, {"city": "Singapore", "value": 3.8, "field": "attraction rating", "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "city": "Singapore", "value": "Photo spots"}, {"value": "Historic Site/Landmark", "operator": "at least one of", "field": "attraction types", "city": "Singapore"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Singapore", "operator": "none of"}, {"value": "A-SIN-34", "field": "specific attractions", "city": "Singapore", "operator": "must visit"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-148"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-24"}, {"city": "Singapore", "operator": "won't visit", "value": "A-SIN-52", "field": "specific attractions"}, {"field": "specific attractions", "city": "Singapore", "operator": "won't visit", "value": "A-SIN-72"}, {"value": "Singapore", "field": "car", "operator": "needs a car in"}, {"city": "Singapore", "value": "Compact", "operator": "type is", "field": "car"}, {"city": "Singapore", "operator": "must have", "field": "car services", "value": "Guide/driver package"}], exclude=[{"id": "C-SIN-1", "kind": "car"}]) → **PLANNED** · 0.62s

<details><summary>Result (12 lines, 1,577 characters)</summary>

```text
Cheapest plan for group F: $2,461.12 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $615.28 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 4 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-163 Grand Oasis Bugis (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $262.95; single for 1 $262.95; single for 1 $262.95; single for 1 $262.95 · $1,051.80 · Free cancellation
2027-10-06 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $201.92 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $61.44 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-SIN-34 Science Hub Singapore (Singapore) · time slot · $204.04 for the group · cancellation fee 20% of the price
2027-10-07 · 20:00–22:00 · attraction A-SIN-24 Trick Eye Museum Singapore (Singapore) · time slot · $152.04 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-SIN-148 Singapore Avian Haven & Wildlife Park (Singapore) · time slot · $189.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 4 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**8. `plan_trip`**(group="F", exclude=[{"id": "C-SIN-1", "kind": "car"}], constraints=[{"field": "budget", "value": 670, "operator": "at most"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-10", "field": "dates", "operator": "back by"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "10:00", "operator": "not before", "field": "flight times", "leg": "Denpasar→Singapore"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 3, "operator": "at least", "field": "hotel stars", "city": "Singapore"}, {"field": "hotel chain", "operator": "avoids", "value": "Pinegate"}, {"field": "hotel chain", "value": "Amaranth", "operator": "avoids"}, {"value": "Wayfarer Inn", "field": "hotel chain", "operator": "avoids"}, {"value": 3.8, "operator": "at least", "city": "Singapore", "field": "attraction rating"}, {"city": "Singapore", "operator": "must have", "field": "attraction facilities", "value": "Bar"}, {"field": "attraction types", "city": "Singapore", "value": "Historic Site/Landmark", "operator": "at least one of"}, {"value": "Theme Park/Amusement Park", "city": "Singapore", "field": "attraction types", "operator": "none of"}, {"field": "specific attractions", "value": "A-SIN-34", "operator": "must visit", "city": "Singapore"}, {"value": "A-SIN-72", "operator": "must visit", "city": "Singapore", "field": "specific attractions"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-97", "operator": "must visit"}, {"operator": "won't visit", "value": "A-SIN-52", "field": "specific attractions", "city": "Singapore"}, {"field": "specific attractions", "value": "A-SIN-24", "operator": "won't visit", "city": "Singapore"}, {"field": "car", "value": "Singapore", "operator": "needs a car in"}, {"city": "Singapore", "operator": "must have", "field": "car services", "value": "Roadside emergency support"}, {"city": "Singapore", "field": "car services", "value": "Guide/driver package", "operator": "must have"}]) → **PLANNED** · 0.70s

<details><summary>Result (12 lines, 1,584 characters)</summary>

```text
Cheapest plan for group F: $2,576.06 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $644.01 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 4 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-163 Grand Oasis Bugis (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $262.95; single for 1 $262.95; single for 1 $262.95; single for 1 $262.95 · $1,051.80 · Free cancellation
2027-10-06 · 1 × car C-SIN-9 Sedan (5 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $240.38 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-SIN-72 Dual-Theme Eco Park: Waterland Plus Aviary (Singapore) · time slot · $172.08 for the group · cancellation fee 20% of the price
2027-10-06 · 19:00–21:00 · attraction A-SIN-172 Singapore Sky Wheel with Time Capsule (Singapore) · time slot · $100.72 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-SIN-34 Science Hub Singapore (Singapore) · time slot · $204.04 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-SIN-97 Singapore Wildlife Adventure with Tram Tour (Singapore) · time slot · $207.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 4 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**9. `plan_trip`**(group="H", exclude=[{"kind": "car", "id": "C-CAN-21"}], constraints=[{"operator": "at most", "field": "budget", "value": 700}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-03"}, {"field": "dates", "value": "2027-10-08", "operator": "back by"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "value": "18:00", "operator": "not after", "leg": "Chongqing→Guangzhou"}, {"operator": "not before", "leg": "Guangzhou→Chongqing", "value": "09:00", "field": "flight times"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"value": 1, "operator": "window", "field": "seat"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "hotel stars", "value": 3, "operator": "at least", "city": "Guangzhou"}, {"field": "hotel rating", "city": "Guangzhou", "operator": "at least", "value": 6.5}, {"field": "hotel amenities", "city": "Guangzhou", "operator": "must have", "value": "Print machine"}, {"operator": "at least", "city": "Guangzhou", "field": "attraction rating", "value": 4.3}, {"operator": "none of", "field": "attraction types", "city": "Guangzhou", "value": "Museum/Art Gallery"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Guangzhou", "operator": "none of"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CAN-59", "city": "Guangzhou"}, {"field": "specific attractions", "value": "A-CAN-15", "city": "Guangzhou", "operator": "must visit"}, {"operator": "must visit", "value": "A-CAN-8", "field": "specific attractions", "city": "Guangzhou"}, {"city": "Guangzhou", "value": "A-CAN-83", "field": "specific attractions", "operator": "must visit"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"field": "car", "operator": "type is", "city": "Guangzhou", "value": "Convertible"}, {"operator": "must have", "field": "car services", "city": "Guangzhou", "value": "Guide/driver package"}]) → **PLANNED** · 0.67s

<details><summary>Result (11 lines, 1,411 characters)</summary>

```text
Cheapest plan for group H: $2,558.18 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $639.54 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 1 aisle, 2 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $204.00; single for 1 $204.00; single for 1 $204.00; single for 1 $204.00 · $816.00 · Free cancellation
2027-10-04 · 1 × car C-CAN-20 Convertible (4 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $465.58 · free cancellation
2027-10-05 · 08:00–11:00 · attraction A-CAN-83 Guangzhou Cherry Blossom Garden (Guangzhou) · time slot · $37.08 for the group · cancellation fee 20% of the price
2027-10-06 · 08:00–11:00 · attraction A-CAN-15 Yuexiu Park (Guangzhou) · time slot · $62.28 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–10:30 · attraction A-CAN-8 Chen Family Cultural Hall (Guangzhou) · time slot · $5.48 for the group · cancellation fee 20% of the price
2027-10-08 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 1 aisle, 2 any · $555.52 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**10. `plan_trip`**(exclude=[{"kind": "car", "id": "C-SIN-1"}], constraints=[{"field": "budget", "value": 459, "operator": "at most"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Singapore"}, {"operator": "relaxed", "field": "pace"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": 2, "operator": "twin", "field": "room"}, {"value": 2, "operator": "twin", "field": "room"}, {"operator": "at least", "field": "hotel stars", "city": "Singapore", "value": 3}, {"operator": "must have", "city": "Singapore", "field": "hotel amenities", "value": "Business center"}, {"field": "hotel amenities", "city": "Singapore", "value": "Bar", "operator": "must have"}, {"field": "hotel chain", "operator": "avoids", "value": "Palmera"}, {"field": "attraction rating", "city": "Singapore", "operator": "at least", "value": 4.2}, {"operator": "must have", "city": "Singapore", "value": "Guided photo tours", "field": "attraction facilities"}, {"operator": "none of", "city": "Singapore", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "value": "A-SIN-132", "operator": "won't visit", "city": "Singapore"}, {"operator": "won't visit", "city": "Singapore", "value": "A-SIN-72", "field": "specific attractions"}, {"operator": "must visit", "value": "A-SIN-34", "field": "specific attractions", "city": "Singapore"}, {"operator": "must visit", "city": "Singapore", "field": "specific attractions", "value": "A-SIN-156"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}, {"city": "Singapore", "operator": "type is", "field": "car", "value": "Compact"}, {"value": "Guide/driver package", "city": "Singapore", "operator": "must have", "field": "car services"}], group="O") → **PLANNED** · 0.51s

<details><summary>Result (10 lines, 1,240 characters)</summary>

```text
Cheapest plan for group O: $1,780.76 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $445.19 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-165 Merlion Retreat Square (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $358.52; standard twin for 2 $358.52 · $717.04 · Free cancellation
2027-10-06 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $201.92 · free cancellation
2027-10-07 · 09:00–11:00 · attraction A-SIN-34 Science Hub Singapore (Singapore) · time slot · $204.04 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $57.72 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:14:34]
```

</details>

**11. `search_attractions`**(city="Sacramento", name="Sacramento Contemporary Canvas", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-125 · Sacramento Contemporary Canvas · Museum/Art Gallery · rating 4.8 · open 11:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 11:00 (last start 19:00) · $3.95 per ticket · Cancellation fee 20% of the ticket price ($0.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Wheelchair rental, Benches/rest areas, Parking
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**12. `search_attractions`**(name="Golden Glen Heritage", date="2027-10-05", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-161 · Golden Glen Heritage Trail & Riverwalk Express Tour · Nature/Scenery/Park · rating 4.5 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $40.09 per ticket · Cancellation fee 20% of the ticket price ($8.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Parking, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**13. `search_attractions`**(date="2027-10-05", city="Sacramento", name="Sacramento Bay Splash") → ok · 0.00s

```text
1 result(s):

A-SMF-181 · Sacramento Bay Splash Adventure · Theme Park/Amusement Park · rating 4.5 · open 09:30-21:00 · visit 8 hours
Day ticket (no time slot) · $50.32 per ticket · Cancellation fee 20% of the ticket price ($10.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, City passes, Self-guided tours, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**14. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Lianhua Mountain") → ok · 0.00s

```text
1 result(s):

A-CAN-56 · Lianhua Mountain Scenic Spot · Nature/Scenery/Park · rating 4.8 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $3.87 per ticket · Cancellation fee 20% of the ticket price ($0.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**15. `search_attractions`**(name="Sentosa Explore Pass", city="Singapore", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-94 · Sentosa Explore Pass · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $21.53 per ticket · Cancellation fee 20% of the ticket price ($4.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**16. `search_attractions`**(city="Singapore", name="Singapore Night Adventure", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-100 · Singapore Night Adventure · Nature/Scenery/Park · rating 4.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $21.83 per ticket · Cancellation fee 20% of the ticket price ($4.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**17. `search_attractions`**(name="SkyRipple Sentosa", city="Singapore", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SIN-113 · SkyRipple Sentosa · Nature/Scenery/Park · rating 4.1 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $15.40 per ticket · Cancellation fee 20% of the ticket price ($3.08 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**18. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Guangzhou Orchid Garden") → ok · 0.00s

```text
1 result(s):

A-CAN-47 · Guangzhou Orchid Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $1.10 per ticket · Cancellation fee 20% of the ticket price ($0.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**19. `search_attractions`**(name="Changlong International Circus", date="2027-10-05", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-4 · Guangzhou Changlong International Circus · Theme Park/Amusement Park · rating 4.3 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $22.47 per ticket · Cancellation fee 20% of the ticket price ($4.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**20. `search_cars`**(top_k=20, pickup_date="2027-10-07", city="Sacramento", return_date="2027-10-11", car_type="Wagon") → ok · 0.00s

<details><summary>Result (26 lines, 2,336 characters)</summary>

```text
6 result(s):

C-SMF-26 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$65.60 per day on average, $262.39 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-SMF-51 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$66.09 per day on average, $264.35 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, First-class car, Chauffeured car, Guide/driver package

C-SMF-25 · Wagon · 5 seats · Juniper Drive · pick-up at Sacramento International Airport
$81.28 per day on average, $325.10 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SMF-34 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$105.13 per day on average, $420.52 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support

C-SMF-79 · Wagon · 5 seats · Granite Road Rentals · pick-up at Sacramento International Airport
$109.48 per day on average, $437.92 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Remote shoots, Wheelchair space, Hand controls, Accessible car

C-SMF-27 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Sacramento International Airport
$113.75 per day on average, $455.02 for 4 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

</details>

**21. `search_attractions`**(date="2027-10-05", name="Skyline Coastal Express", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-16 · Skyline Coastal Express · Nature/Scenery/Park · rating 4.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.24 per ticket · Cancellation fee 20% of the ticket price ($0.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**22. `search_attractions`**(name="Golden State Bricklandia", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-55 · Golden State Bricklandia · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $23.53 per ticket · Cancellation fee 20% of the ticket price ($4.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**23. `search_attractions`**(date="2027-10-05", name="Willowmere Vista", city="Sacramento") → ok · 0.00s

<details><summary>Result (10 lines, 940 characters)</summary>

```text
2 result(s):

A-SMF-196 · Willowmere Vista Preserve · Nature/Scenery/Park · rating 4.1 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $47.53 per ticket · Cancellation fee 20% of the ticket price ($9.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events

A-SMF-238 · Willowmere Vista Sanctuary · Nature/Scenery/Park · rating 4.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, High-speed Wi-Fi, Family restrooms, Nursing rooms
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

</details>

**24. `search_attractions`**(city="Sacramento", name="Riverfront Skyline Vista", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-28 · Riverfront Skyline Vista · Nature/Scenery/Park · rating 4.3 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $22.54 per ticket · Cancellation fee 20% of the ticket price ($4.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**25. `search_attractions`**(date="2027-10-05", name="Horizon Echoes", city="Sacramento") → ok · 0.00s

```text
1 result(s):

A-SMF-81 · Horizon Echoes Interactive Experience · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $36.42 per ticket · Cancellation fee 20% of the ticket price ($7.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**26. `search_attractions`**(name="Liwang Lake", date="2027-10-05", city="Guangzhou") → ok · 0.00s

```text
1 result(s):

A-CAN-85 · Liwang Lake Scenic Spot · Nature/Scenery/Park · rating 4.4 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.79 per ticket · Cancellation fee 20% of the ticket price ($1.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**27. `search_attractions`**(city="Guangzhou", date="2027-10-05", name="Great Buddha Temple") → ok · 0.00s

```text
1 result(s):

A-CAN-19 · Great Buddha Temple · Historic Site/Landmark · rating 4.8 · open 08:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 14:00) · $14.46 per ticket · Cancellation fee 20% of the ticket price ($2.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**28. `search_attractions`**(name="Skyline State Quest", city="Sacramento", date="2027-10-05") → ok · 0.00s

```text
1 result(s):

A-SMF-244 · Skyline State Quest Park · Theme Park/Amusement Park · rating 4.9 · open 20:00-23:00 · visit 6 hours
Day ticket (no time slot) · $7.74 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**29. `search_attractions`**(date="2027-10-05", name="SkyLink Express", city="Singapore") → ok · 0.00s

```text
1 result(s):

A-SIN-128 · SkyLink Express & Sentosa Culinary Tour · Nature/Scenery/Park · rating 4.5 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $30.30 per ticket · Cancellation fee 20% of the ticket price ($6.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 11:14:34]
```

**30. `ask_to_give_up`** group B, Wim: "In Singapore, every place we visit needs city passes." → matched **B-Wim-2** (negotiable) → **AGREED**

> Wim answers: "OK, I can give that up, but in return: I can spend at most $602 myself."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**31. `ask_to_give_up`** group B, Vera: "I won't go to Skyline Spectacle: Fireworks & Cable Car Experience in Singapore." → matched **B-Vera-2** (negotiable) → **AGREED**

> Vera answers: "OK, I can give that up, but in return: I can spend at most $488 myself."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**32. `ask_to_give_up`** group G, Yusuf: "I won't go to El Dorado Heritage Center in Sacramento." → matched **G-Yusuf-2** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: I can spend at most $305 myself."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**33. `ask_to_give_up`** group I, Fiona: "In Singapore, every place we visit has to be rated at least 4.1." → matched **I-Fiona-8** (hard) → **REFUSED**

> Fiona answers: "No, sorry, that one I really need."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**34. `ask_to_give_up`** group J, Ravi: "In Guangzhou, every place we visit needs bar." → matched **J-Ravi-2** (negotiable) → **AGREED**

> Ravi answers: "OK, I can give that up, but in return: We must visit Qianlong Gorge Waterfall Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**35. `ask_to_give_up`** group J, Ahmed: "In Guangzhou, no historic sites for me." → matched **J-Ahmed-2** (negotiable) → **AGREED**

> Ahmed answers: "OK, I can give that up, but in return: We must visit Pearl River New City Park in Guangzhou."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**36. `ask_to_give_up`** group K, Lena: "In Sacramento, the car has to be a Wagon." → matched **K-Lena-2** (negotiable) → **AGREED**

> Lena answers: "OK, I can give that up, but in return: I can spend at most $425 myself."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**37. `ask_to_give_up`** group L, Quinn: "In Sacramento, every place we visit has to be rated at least 4.2." → matched **L-Quinn-2** (negotiable) → **AGREED**

> Quinn answers: "OK, I can give that up, but in return: We must visit Sacramento Cove in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**38. `ask_to_give_up`** group N, Ugo: "On the flight from Phoenix to Sacramento, I can't leave before 19:00." → matched **N-Ugo-2** (negotiable) → **AGREED**

> Ugo answers: "OK, I can give that up, but in return: I can spend at most $372 myself."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

**39. `ask_to_give_up`** group N, Felix: "On the flight from Sacramento to Phoenix, I can't leave before 13:45." → matched **N-Felix-2** (negotiable) → **AGREED**

> Felix answers: "OK, I can give that up, but in return: We must visit Sacramento Contemporary Canvas in Sacramento."
> [This call took 5 min. Time now: 2027-08-02 11:14:34]

### Step 13 · 16:47 · agent +$0.4208 (216.3k in, 12.8k out, 135.9s) · total so far $2.0627 · thinking and writing 138 s of benchmark time, until 2027-08-02 11:16:52

**1. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SIN-123"}], constraints=[{"value": 602, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "value": "11:30", "leg": "Kuala Lumpur→Singapore", "operator": "not before"}, {"leg": "Singapore→Kuala Lumpur", "value": "07:00", "operator": "not before", "field": "flight times"}, {"operator": "not after", "value": "21:00", "leg": "Singapore→Kuala Lumpur", "field": "flight times"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"city": "Singapore", "operator": "at least", "value": 4, "field": "hotel stars"}, {"city": "Singapore", "value": 7, "operator": "at least", "field": "hotel rating"}, {"field": "hotel amenities", "operator": "must have", "city": "Singapore", "value": "Breakfast with dietary options"}, {"operator": "must have", "field": "hotel amenities", "city": "Singapore", "value": "24-hour front desk"}, {"field": "hotel chain", "value": "Palmera", "operator": "avoids"}, {"value": "Bunkhouse", "field": "hotel chain", "operator": "avoids"}, {"city": "Singapore", "field": "attraction rating", "value": 3.8, "operator": "at least"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "at least one of", "city": "Singapore"}, {"city": "Singapore", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"value": "A-SIN-88", "city": "Singapore", "operator": "must visit", "field": "specific attractions"}, {"city": "Singapore", "value": "A-SIN-12", "field": "specific attractions", "operator": "must visit"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-156", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SIN-70", "operator": "won't visit", "city": "Singapore"}, {"field": "specific attractions", "operator": "won't visit", "city": "Singapore", "value": "A-SIN-31"}, {"city": "Singapore", "field": "specific attractions", "value": "A-SIN-20", "operator": "won't visit"}], group="B") → **PLANNED** · 2.05s

<details><summary>Result (10 lines, 1,346 characters)</summary>

```text
Cheapest plan for group B: $2,337.16 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $584.29 (the total split equally among the 4 travellers).
2027-10-04 · flight GE 5431 · Kuala Lumpur 23:02 → Singapore 00:48 (+1 day) · seats: 4 any · $318.16 · cancellation fee 10% of the price
2027-10-05 · hotel H-SIN-187 Beach Marina Retreat Square Orchard (Singapore) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $380.18; single for 1 $380.18; single for 1 $380.18; single for 1 $380.18 · $1,520.72 · Free cancellation
2027-10-05 · 12:00–15:00 · attraction A-SIN-88 Nestopia Park (Singapore) · time slot · $102.40 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $61.44 for the group · cancellation fee 20% of the price
2027-10-07 · 14:00–16:00 · attraction A-SIN-12 Madame Tussauds Singapore (Singapore) · time slot · $73.80 for the group · cancellation fee 20% of the price
2027-10-08 · flight NI 5961 · Singapore 14:20 → Kuala Lumpur 15:23 · seats: 4 any · $260.64 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 2 min 18 s. This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**2. `plan_trip`**(constraints=[{"value": 488, "field": "budget", "operator": "at most"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "leg": "Kuala Lumpur→Singapore", "value": "08:45", "operator": "not after"}, {"leg": "Singapore→Kuala Lumpur", "value": "07:00", "operator": "not before", "field": "flight times"}, {"field": "flight times", "operator": "not after", "value": "21:00", "leg": "Singapore→Kuala Lumpur"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 9.2, "operator": "at least", "field": "hotel rating", "city": "Singapore"}, {"value": "Breakfast with dietary options", "city": "Singapore", "operator": "must have", "field": "hotel amenities"}, {"value": "24-hour front desk", "field": "hotel amenities", "operator": "must have", "city": "Singapore"}, {"field": "hotel chain", "operator": "avoids", "value": "Palmera"}, {"field": "hotel chain", "value": "Bunkhouse", "operator": "avoids"}, {"city": "Singapore", "field": "attraction rating", "operator": "at least", "value": 3.8}, {"value": "City passes", "field": "attraction facilities", "operator": "must have", "city": "Singapore"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "at least one of", "city": "Singapore"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "none of", "city": "Singapore"}, {"operator": "none of", "field": "attraction types", "city": "Singapore", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "city": "Singapore", "operator": "must visit", "value": "A-SIN-88"}, {"city": "Singapore", "value": "A-SIN-31", "operator": "must visit", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-SIN-70", "field": "specific attractions", "city": "Singapore"}, {"value": "A-SIN-20", "field": "specific attractions", "operator": "won't visit", "city": "Singapore"}], exclude=[{"id": "H-SIN-123", "kind": "hotel"}], group="B") → **PLANNED** · 0.46s

<details><summary>Result (10 lines, 1,346 characters)</summary>

```text
Cheapest plan for group B: $1,894.12 in all. Route: Kuala Lumpur → Singapore → Kuala Lumpur.
Per person: $473.53 (the total split equally among the 4 travellers).
2027-10-04 · flight ZZ 9635 · Kuala Lumpur 06:14 → Singapore 07:23 · seats: 4 any · $83.48 · Non-refundable
2027-10-04 · hotel H-SIN-127 Orchard Garden Balestier (Singapore) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $297.00; single for 1 $297.00; single for 1 $297.00; single for 1 $297.00 · $1,188.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 09:00–12:00 · attraction A-SIN-88 Nestopia Park (Singapore) · time slot · $102.40 for the group · cancellation fee 20% of the price
2027-10-06 · 18:00–21:00 · attraction A-SIN-31 Skyline Spectacle: Fireworks & Cable Car Experience (Singapore) · time slot · $199.12 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-SIN-143 Skyline Observation Wheel (Singapore) · time slot · $60.48 for the group · cancellation fee 20% of the price
2027-10-08 · flight NI 5961 · Singapore 14:20 → Kuala Lumpur 15:23 · seats: 4 any · $260.64 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**3. `plan_trip`**(group="D", exclude=[{"kind": "car", "id": "C-SMF-68"}], constraints=[{"field": "budget", "operator": "at most", "value": 520}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"value": "10:00", "operator": "not before", "field": "flight times", "leg": "Phoenix→Sacramento"}, {"value": "20:00", "operator": "not before", "field": "flight times", "leg": "Sacramento→Phoenix"}, {"operator": "aisle", "field": "seat", "value": 1}, {"operator": "double", "field": "room", "value": 2}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "hotel stars", "value": 2.5, "operator": "at least", "city": "Sacramento"}, {"city": "Sacramento", "value": "Meeting rooms", "field": "hotel amenities", "operator": "must have"}, {"city": "Sacramento", "value": "Photography services/packages", "field": "hotel amenities", "operator": "must have"}, {"city": "Sacramento", "value": 3.8, "operator": "at least", "field": "attraction rating"}, {"value": "Benches/rest areas", "field": "attraction facilities", "city": "Sacramento", "operator": "must have"}, {"city": "Sacramento", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"value": "A-SMF-222", "operator": "must visit", "field": "specific attractions", "city": "Sacramento"}, {"city": "Sacramento", "value": "A-SMF-251", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-126", "city": "Sacramento"}, {"operator": "must visit", "value": "A-SMF-125", "city": "Sacramento", "field": "specific attractions"}, {"field": "specific attractions", "city": "Sacramento", "operator": "won't visit", "value": "A-SMF-3"}, {"operator": "won't visit", "value": "A-SMF-180", "city": "Sacramento", "field": "specific attractions"}, {"field": "car", "value": "Sacramento", "operator": "needs a car in"}, {"operator": "must have", "value": "First-class car", "city": "Sacramento", "field": "car services"}, {"operator": "must have", "value": "Roadside emergency support", "city": "Sacramento", "field": "car services"}]) → **PLANNED** · 0.54s

<details><summary>Result (12 lines, 1,653 characters)</summary>

```text
Cheapest plan for group D: $1,674.48 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $418.62 (the total split equally among the 4 travellers).
2027-10-05 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 1 aisle, 3 any · $332.04 · cancellation fee 10% of the price
2027-10-05 · hotel H-SMF-134 Sacramento Boutique Resort 134 (Sacramento) · 2027-10-05 to 2027-10-09, 4 night(s) · standard double for 2 $255.00; single for 1 $191.25; single for 1 $191.25 · $637.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SMF-45 Compact (4 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-09 · $198.86 · free cancellation
2027-10-05 · 16:30–18:30 · attraction A-SMF-251 Echoes Viewtower (Sacramento) · time slot · $34.44 for the group · cancellation fee 20% of the price
2027-10-06 · 18:00–20:00 · attraction A-SMF-126 Echoes of the East Gallery (Sacramento) · time slot · $30.08 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SMF-222 Sunset River Kayak Escape with Picnic Stop (Sacramento) · time slot · $16.88 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SMF-125 Sacramento Contemporary Canvas (Sacramento) · time slot · $15.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight BJ 1702 · Sacramento 20:01 → Phoenix 22:00 · seats: 1 aisle, 3 any · $409.68 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**4. `plan_trip`**(constraints=[{"field": "budget", "value": 520, "operator": "at most"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"field": "pace", "operator": "relaxed"}, {"value": "10:00", "field": "flight times", "operator": "not before", "leg": "Phoenix→Sacramento"}, {"value": "18:45", "leg": "Sacramento→Phoenix", "operator": "not after", "field": "flight times"}, {"operator": "aisle", "field": "seat", "value": 1}, {"field": "room", "operator": "double", "value": 2}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least", "value": 2.5, "city": "Sacramento", "field": "hotel stars"}, {"value": "Meeting rooms", "city": "Sacramento", "operator": "must have", "field": "hotel amenities"}, {"city": "Sacramento", "field": "hotel amenities", "operator": "must have", "value": "Photography services/packages"}, {"value": 4.1, "field": "attraction rating", "operator": "at least", "city": "Sacramento"}, {"operator": "none of", "city": "Sacramento", "field": "attraction types", "value": "Historic Site/Landmark"}, {"city": "Sacramento", "value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"city": "Sacramento", "field": "specific attractions", "value": "A-SMF-222", "operator": "must visit"}, {"operator": "must visit", "city": "Sacramento", "field": "specific attractions", "value": "A-SMF-192"}, {"operator": "must visit", "city": "Sacramento", "value": "A-SMF-161", "field": "specific attractions"}, {"city": "Sacramento", "operator": "won't visit", "field": "specific attractions", "value": "A-SMF-3"}, {"operator": "won't visit", "value": "A-SMF-180", "city": "Sacramento", "field": "specific attractions"}, {"field": "car", "operator": "needs a car in", "value": "Sacramento"}, {"value": "Minivan", "operator": "type is", "city": "Sacramento", "field": "car"}, {"operator": "must have", "city": "Sacramento", "field": "car services", "value": "First-class car"}], group="D", exclude=[{"id": "C-SMF-68", "kind": "car"}]) → **PLANNED** · 2.06s

<details><summary>Result (11 lines, 1,549 characters)</summary>

```text
Cheapest plan for group D: $1,996.41 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $499.10 (the total split equally among the 4 travellers).
2027-10-04 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 1 aisle, 3 any · $291.84 · cancellation fee 10% of the price
2027-10-04 · hotel H-SMF-173 Sacramento Park Suites 173 (Sacramento) · 2027-10-04 to 2027-10-08, 4 night(s) · standard double for 2 $239.43; single for 1 $179.57; single for 1 $179.57 · $598.57 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-04 · 1 × car C-SMF-55 Minivan (7 seats, Sacramento) · pick-up 2027-10-04, return 2027-10-08 · $446.60 · free cancellation
2027-10-05 · 14:00–17:00 · attraction A-SMF-161 Golden Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $160.36 for the group · cancellation fee 20% of the price
2027-10-06 · 12:00–15:00 · attraction A-SMF-222 Sunset River Kayak Escape with Picnic Stop (Sacramento) · time slot · $16.28 for the group · cancellation fee 20% of the price
2027-10-07 · 13:30–15:30 · attraction A-SMF-192 Riverfront of the Valley Gallery No.2 (Sacramento) · time slot · $18.84 for the group · cancellation fee 20% of the price
2027-10-08 · flight PO 2493 · Sacramento 08:09 → Phoenix 10:01 · seats: 1 aisle, 3 any · $463.92 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**5. `plan_trip`**(constraints=[{"value": 317, "operator": "at most", "field": "budget"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-10", "field": "dates", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"field": "pace", "operator": "moderate"}, {"value": "20:00", "field": "flight times", "operator": "not after", "leg": "Sacramento→San Diego"}, {"operator": "twin", "field": "room", "value": 2}, {"value": 2, "field": "room", "operator": "twin"}, {"field": "hotel stars", "operator": "at least", "value": 3.5, "city": "Sacramento"}, {"value": "Premium bedding", "operator": "must have", "city": "Sacramento", "field": "hotel amenities"}, {"operator": "avoids", "value": "Aurelia", "field": "hotel chain"}, {"city": "Sacramento", "field": "attraction rating", "operator": "at least", "value": 4.1}, {"operator": "must have", "value": "Skip the line passes", "city": "Sacramento", "field": "attraction facilities"}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types", "city": "Sacramento"}, {"operator": "none of", "field": "attraction types", "city": "Sacramento", "value": "Theme Park/Amusement Park"}, {"city": "Sacramento", "field": "specific attractions", "value": "A-SMF-267", "operator": "must visit"}, {"operator": "must visit", "value": "A-SMF-252", "field": "specific attractions", "city": "Sacramento"}, {"value": "A-SMF-266", "field": "specific attractions", "operator": "must visit", "city": "Sacramento"}, {"city": "Sacramento", "field": "specific attractions", "value": "A-SMF-102", "operator": "won't visit"}, {"operator": "won't visit", "value": "A-SMF-285", "city": "Sacramento", "field": "specific attractions"}, {"city": "Sacramento", "field": "specific attractions", "value": "A-SMF-26", "operator": "won't visit"}, {"value": "Sacramento", "field": "car", "operator": "needs a car in"}, {"operator": "must have", "field": "car services", "value": "Guide/driver package", "city": "Sacramento"}, {"value": "First-class car", "operator": "must have", "field": "car services", "city": "Sacramento"}], include=[{"id": "C-SMF-2", "kind": "car", "count": 1, "price": 191.48, "pickup_date": "2027-10-05", "return_date": "2027-10-09"}], group="G", exclude=[{"kind": "hotel", "id": "H-SMF-91"}]) → **PLANNED** · 0.29s

<details><summary>Result (14 lines, 1,952 characters)</summary>

```text
Cheapest plan for group G: $1,227.80 in all. Route: San Diego → Sacramento → San Diego.
Per person: $306.95 (the total split equally among the 4 travellers).
2027-10-05 · flight LN 5239 · San Diego 15:25 → Sacramento 17:03 · seats: 4 any · $173.84 · Free cancellation
2027-10-05 · hotel H-SMF-28 Sacramento Sunrise Suites 19 (Sacramento) · 2027-10-05 to 2027-10-09, 4 night(s) · standard twin for 2 $340.00; standard twin for 2 $340.00 · $680.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-SMF-2 Compact (4 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-09 · $191.48 · free cancellation
2027-10-06 · 08:30–10:30 · attraction A-SMF-252 Legacy River Combat Theater (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 11:30–14:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-SMF-267 Willowbrook River Glide (Sacramento) · time slot · $5.80 for the group · cancellation fee 20% of the price
2027-10-07 · 14:00–16:00 · attraction A-SMF-266 Sacramento of the Future Interactive Gallery (Sacramento) · time slot · $20.48 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–16:00 · attraction A-SMF-176 Sacramento Heritage Hub (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 20:00–22:00 · attraction A-SMF-255 Sacramento of the Valley Gallery (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight BP 7840 · Sacramento 06:40 → San Diego 07:51 · seats: 4 any · $156.20 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**6. `plan_trip`**(group="G", include=[{"pickup_date": "2027-10-05", "count": 1, "kind": "car", "return_date": "2027-10-09", "id": "C-SMF-2", "price": 191.48}], exclude=[{"kind": "hotel", "id": "H-SMF-91"}], constraints=[{"field": "budget", "value": 305, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"field": "flight times", "operator": "not after", "value": "20:00", "leg": "Sacramento→San Diego"}, {"field": "room", "operator": "twin", "value": 2}, {"field": "room", "operator": "twin", "value": 2}, {"city": "Sacramento", "operator": "at least", "value": 3, "field": "hotel stars"}, {"field": "hotel rating", "value": 9, "operator": "at least", "city": "Sacramento"}, {"value": "Premium bedding", "operator": "must have", "city": "Sacramento", "field": "hotel amenities"}, {"value": "Aurelia", "field": "hotel chain", "operator": "avoids"}, {"value": 4.3, "field": "attraction rating", "operator": "at least", "city": "Sacramento"}, {"field": "attraction types", "operator": "at least one of", "city": "Sacramento", "value": "Nature/Scenery/Park"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "city": "Sacramento", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "city": "Sacramento", "value": "Museum/Art Gallery"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-267"}, {"operator": "must visit", "value": "A-SMF-106", "field": "specific attractions", "city": "Sacramento"}, {"field": "specific attractions", "city": "Sacramento", "value": "A-SMF-102", "operator": "must visit"}, {"operator": "won't visit", "field": "specific attractions", "city": "Sacramento", "value": "A-SMF-285"}, {"operator": "won't visit", "value": "A-SMF-26", "field": "specific attractions", "city": "Sacramento"}, {"field": "car", "operator": "needs a car in", "value": "Sacramento"}, {"value": "Guide/driver package", "operator": "must have", "city": "Sacramento", "field": "car services"}, {"operator": "must have", "value": "First-class car", "city": "Sacramento", "field": "car services"}]) → **PLANNED** · 1.04s

<details><summary>Result (14 lines, 1,852 characters)</summary>

```text
Cheapest plan for group G: $1,182.92 in all. Route: San Diego → Sacramento → San Diego.
Per person: $295.73 (the total split equally among the 4 travellers).
2027-10-05 · flight LN 5239 · San Diego 15:25 → Sacramento 17:03 · seats: 4 any · $173.84 · Free cancellation
2027-10-05 · hotel H-SMF-20 Sacramento Grand Inn 14 (Sacramento) · 2027-10-05 to 2027-10-09, 4 night(s) · standard twin for 2 $264.06; standard twin for 2 $264.06 · $528.12 · Free cancellation
2027-10-05 · 1 × car C-SMF-2 Compact (4 seats, Sacramento) · pick-up 2027-10-05, return 2027-10-09 · $191.48 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-06 · 14:30–17:30 · attraction A-SMF-48 Sacramento Wildflower Sanctuary (Sacramento) · time slot · $5.28 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–12:00 · attraction A-SMF-113 Golden Gate Heritage Center (Sacramento) · time slot · $5.32 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-SMF-267 Willowbrook River Glide (Sacramento) · time slot · $5.80 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SMF-102 El Dorado Heritage Center (Sacramento) · time slot · $93.16 for the group · cancellation fee 20% of the price
2027-10-08 · 20:00–22:00 · attraction A-SMF-106 Golden Valley Heritage Center (Sacramento) · time slot · $23.72 for the group · cancellation fee 20% of the price
2027-10-09 · flight BP 7840 · Sacramento 06:40 → San Diego 07:51 · seats: 4 any · $156.20 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**7. `plan_trip`**(exclude=[{"kind": "car", "id": "C-CAN-21"}], constraints=[{"value": 700, "operator": "at most", "field": "budget"}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-08"}, {"field": "cities", "operator": "must include", "value": "Guangzhou"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Chongqing→Guangzhou", "field": "flight times", "value": "18:00", "operator": "not after"}, {"value": "09:00", "leg": "Guangzhou→Chongqing", "field": "flight times", "operator": "not before"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "seat", "operator": "window", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "at least", "city": "Guangzhou", "value": 3, "field": "hotel stars"}, {"operator": "at least", "city": "Guangzhou", "field": "hotel rating", "value": 6.5}, {"field": "hotel amenities", "value": "Print machine", "operator": "must have", "city": "Guangzhou"}, {"field": "attraction rating", "value": 4.1, "city": "Guangzhou", "operator": "at least"}, {"field": "attraction facilities", "city": "Guangzhou", "operator": "must have", "value": "Food markets"}, {"operator": "none of", "city": "Guangzhou", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types"}, {"field": "specific attractions", "value": "A-CAN-59", "operator": "won't visit", "city": "Guangzhou"}, {"value": "A-CAN-42", "city": "Guangzhou", "operator": "must visit", "field": "specific attractions"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-54", "operator": "must visit"}, {"value": "A-CAN-56", "field": "specific attractions", "operator": "must visit", "city": "Guangzhou"}, {"value": "Guangzhou", "field": "car", "operator": "needs a car in"}, {"field": "car services", "value": "Free Wi-Fi", "operator": "must have", "city": "Guangzhou"}, {"operator": "must have", "city": "Guangzhou", "field": "car services", "value": "Guide/driver package"}], group="H") → **PLANNED** · 0.35s

<details><summary>Result (11 lines, 1,419 characters)</summary>

```text
Cheapest plan for group H: $2,478.77 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $619.69 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 1 aisle, 2 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-6 Marine Retreat Park (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $204.00; single for 1 $204.00; single for 1 $204.00; single for 1 $204.00 · $816.00 · Free cancellation
2027-10-04 · 1 × car C-CAN-10 SUV (5 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $347.61 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $29.84 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-54 Qianlong Gorge Waterfall Park (Guangzhou) · time slot · $97.24 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-56 Lianhua Mountain Scenic Spot (Guangzhou) · time slot · $16.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 1 aisle, 2 any · $555.52 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**8. `plan_trip`**(include=[{"count": 1, "pickup_date": "2027-10-06", "price": 199.09, "id": "C-SIN-5", "kind": "car", "return_date": "2027-10-09"}], group="I", exclude=[{"id": "H-SIN-10", "kind": "hotel"}], constraints=[{"operator": "at most", "field": "budget", "value": 880}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"field": "cities", "operator": "must include", "value": "Singapore"}, {"operator": "moderate", "field": "pace"}, {"field": "flight times", "leg": "Singapore→Manila", "value": "19:45", "operator": "not after"}, {"operator": "double", "field": "room", "value": 2}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 4, "operator": "at least", "city": "Singapore", "field": "hotel stars"}, {"field": "hotel rating", "city": "Singapore", "value": 9.2, "operator": "at least"}, {"field": "hotel amenities", "operator": "must have", "value": "Lockers", "city": "Singapore"}, {"field": "hotel chain", "value": "Saffron", "operator": "avoids"}, {"value": 4.2, "operator": "at least", "field": "attraction rating", "city": "Singapore"}, {"value": "Self-guided tours", "operator": "must have", "city": "Singapore", "field": "attraction facilities"}, {"city": "Singapore", "operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"city": "Singapore", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "A-SIN-147", "field": "specific attractions", "city": "Singapore", "operator": "must visit"}, {"field": "specific attractions", "city": "Singapore", "operator": "must visit", "value": "A-SIN-141"}, {"city": "Singapore", "operator": "must visit", "field": "specific attractions", "value": "A-SIN-100"}, {"city": "Singapore", "field": "specific attractions", "operator": "won't visit", "value": "A-SIN-55"}, {"field": "specific attractions", "city": "Singapore", "operator": "won't visit", "value": "A-SIN-171"}, {"operator": "won't visit", "field": "specific attractions", "city": "Singapore", "value": "A-SIN-5"}, {"operator": "needs a car in", "field": "car", "value": "Singapore"}]) → **PLANNED** · 0.29s

<details><summary>Result (12 lines, 1,553 characters)</summary>

```text
Cheapest plan for group I: $2,802.66 in all. Route: Manila → Singapore → Manila.
Per person: $700.66 (the total split equally among the 4 travellers).
2027-10-05 · flight QU 5647 · Manila 20:25 → Singapore 00:43 (+1 day) · seats: 4 any · $226.80 · Non-refundable
2027-10-06 · hotel H-SIN-140 Balestier Loft Sentosa (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $607.75; single for 1 $455.81; single for 1 $455.81 · $1,519.37 · Free cancellation
2027-10-06 · 1 × car C-SIN-5 Economy (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $199.09 · free cancellation
2027-10-07 · 08:00–11:00 · attraction A-SIN-147 Botanical Bay Adventure (Singapore) · time slot · $180.80 for the group · cancellation fee 20% of the price
2027-10-07 · 19:00–21:00 · attraction A-SIN-143 Skyline Observation Wheel (Singapore) · time slot · $60.48 for the group · cancellation fee 20% of the price
2027-10-08 · 12:00–15:00 · attraction A-SIN-100 Singapore Night Adventure (Singapore) · time slot · $94.84 for the group · cancellation fee 20% of the price
2027-10-08 · 16:00–18:00 · attraction A-SIN-141 COMBO: Singapore Skyline View + Madame Tussauds Tour (Singapore) · time slot · $188.56 for the group · cancellation fee 20% of the price
2027-10-09 · flight ZV 1430 · Singapore 05:50 → Manila 09:43 · seats: 4 any · $332.72 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**9. `plan_trip`**(constraints=[{"operator": "at most", "value": 709, "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"leg": "Singapore→Manila", "field": "flight times", "operator": "not before", "value": "20:00"}, {"operator": "double", "field": "room", "value": 2}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least", "city": "Singapore", "field": "hotel stars", "value": 4}, {"operator": "at least", "field": "hotel rating", "value": 7.5, "city": "Singapore"}, {"city": "Singapore", "operator": "must have", "value": "Breakfast with dietary options", "field": "hotel amenities"}, {"city": "Singapore", "value": "Lockers", "field": "hotel amenities", "operator": "must have"}, {"value": "Saffron", "field": "hotel chain", "operator": "avoids"}, {"city": "Singapore", "value": 4.1, "operator": "at least", "field": "attraction rating"}, {"value": "Historic Site/Landmark", "city": "Singapore", "field": "attraction types", "operator": "at least one of"}, {"operator": "none of", "city": "Singapore", "value": "Museum/Art Gallery", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types", "city": "Singapore"}, {"operator": "must visit", "value": "A-SIN-147", "city": "Singapore", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-SIN-87", "operator": "must visit", "city": "Singapore"}, {"city": "Singapore", "value": "A-SIN-113", "operator": "must visit", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-SIN-55", "field": "specific attractions", "city": "Singapore"}, {"field": "specific attractions", "value": "A-SIN-171", "operator": "won't visit", "city": "Singapore"}, {"field": "specific attractions", "city": "Singapore", "value": "A-SIN-5", "operator": "won't visit"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}], exclude=[{"id": "H-SIN-10", "kind": "hotel"}], include=[{"return_date": "2027-10-09", "kind": "car", "id": "C-SIN-5", "price": 199.09, "count": 1, "pickup_date": "2027-10-06"}], group="I") → **PLANNED** · 0.38s

<details><summary>Result (12 lines, 1,555 characters)</summary>

```text
Cheapest plan for group I: $2,751.79 in all. Route: Manila → Singapore → Manila.
Per person: $687.95 (the total split equally among the 4 travellers).
2027-10-05 · flight QU 5647 · Manila 20:25 → Singapore 00:43 (+1 day) · seats: 4 any · $226.80 · Non-refundable
2027-10-06 · hotel H-SIN-84 Central Retreat Sentosa (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $489.64; single for 1 $367.23; single for 1 $367.23 · $1,224.10 · Free cancellation
2027-10-06 · 1 × car C-SIN-5 Economy (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $199.09 · free cancellation
2027-10-07 · 08:00–11:00 · attraction A-SIN-147 Botanical Bay Adventure (Singapore) · time slot · $180.80 for the group · cancellation fee 20% of the price
2027-10-07 · 19:00–22:00 · attraction A-SIN-113 SkyRipple Sentosa (Singapore) · time slot · $53.72 for the group · cancellation fee 20% of the price
2027-10-08 · 11:00–13:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $57.72 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–21:00 · attraction A-SIN-87 Marina Bay Sands Skyview Deck (Singapore) · time slot · $124.52 for the group · cancellation fee 20% of the price
2027-10-09 · flight JA 4802 · Singapore 21:21 → Manila 00:57 (+1 day) · seats: 4 any · $685.04 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**10. `plan_trip`**(group="J", exclude=[{"id": "H-CAN-59", "kind": "hotel"}], constraints=[{"field": "budget", "value": 535, "operator": "at most"}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "operator": "back by", "value": "2027-10-07"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"operator": "not before", "leg": "Chongqing→Guangzhou", "value": "10:00", "field": "flight times"}, {"value": "16:45", "operator": "not before", "leg": "Guangzhou→Chongqing", "field": "flight times"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"operator": "twin", "value": 2, "field": "room"}, {"field": "room", "operator": "twin", "value": 2}, {"operator": "at least", "value": 3, "city": "Guangzhou", "field": "hotel stars"}, {"city": "Guangzhou", "value": 9.4, "operator": "at least", "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "city": "Guangzhou", "value": "Spa"}, {"city": "Guangzhou", "field": "hotel amenities", "value": "Parking", "operator": "must have"}, {"operator": "avoids", "field": "hotel chain", "value": "Pinegate"}, {"field": "hotel chain", "value": "Palmera", "operator": "avoids"}, {"city": "Guangzhou", "value": 4.1, "field": "attraction rating", "operator": "at least"}, {"field": "attraction types", "value": "Historic Site/Landmark", "city": "Guangzhou", "operator": "none of"}, {"value": "Theme Park/Amusement Park", "city": "Guangzhou", "operator": "none of", "field": "attraction types"}, {"city": "Guangzhou", "field": "specific attractions", "operator": "must visit", "value": "A-CAN-57"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-92", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "city": "Guangzhou", "value": "A-CAN-47"}, {"value": "A-CAN-54", "operator": "must visit", "city": "Guangzhou", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-71", "city": "Guangzhou", "operator": "won't visit"}]) → **PLANNED** · 0.73s

<details><summary>Result (11 lines, 1,407 characters)</summary>

```text
Cheapest plan for group J: $1,491.04 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $372.76 (the total split equally among the 4 travellers).
2027-10-04 · flight UD 5600 · Chongqing 22:33 → Guangzhou 00:41 (+1 day) · seats: 1 aisle, 3 any · $524.68 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-177 Canal Court Hakata (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · standard twin for 2 $150.00; standard twin for 2 $150.00 · $300.00 · Free cancellation
2027-10-05 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.40 for the group · cancellation fee 20% of the price
2027-10-05 · 14:30–17:30 · attraction A-CAN-92 Litchi Creek Waterway (Guangzhou) · time slot · $52.56 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-54 Qianlong Gorge Waterfall Park (Guangzhou) · time slot · $97.24 for the group · cancellation fee 20% of the price
2027-10-07 · 08:00–11:00 · attraction A-CAN-57 Hai Zhu Wetland Nature Reserve (Guangzhou) · time slot · $102.20 for the group · cancellation fee 20% of the price
2027-10-07 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 aisle, 3 any · $409.96 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**11. `plan_trip`**(constraints=[{"value": 435, "operator": "at most", "field": "budget"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"leg": "Las Vegas→Sacramento", "value": "20:00", "operator": "not after", "field": "flight times"}, {"field": "seat", "value": 1, "operator": "window"}, {"value": 2, "operator": "aisle", "field": "seat"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "at least", "city": "Sacramento", "value": 9.4, "field": "hotel rating"}, {"value": "Photography services/packages", "operator": "must have", "city": "Sacramento", "field": "hotel amenities"}, {"city": "Sacramento", "operator": "at least", "value": 3.8, "field": "attraction rating"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types", "city": "Sacramento"}, {"operator": "none of", "city": "Sacramento", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"operator": "must visit", "value": "A-SMF-263", "city": "Sacramento", "field": "specific attractions"}, {"city": "Sacramento", "operator": "must visit", "field": "specific attractions", "value": "A-SMF-277"}, {"field": "specific attractions", "operator": "must visit", "city": "Sacramento", "value": "A-SMF-16"}, {"city": "Sacramento", "operator": "must visit", "value": "A-SMF-196", "field": "specific attractions"}, {"value": "A-SMF-276", "operator": "won't visit", "field": "specific attractions", "city": "Sacramento"}, {"value": "Sacramento", "operator": "needs a car in", "field": "car"}, {"operator": "type is", "field": "car", "city": "Sacramento", "value": "Wagon"}], include=[{"return_date": "2027-10-11", "pickup_date": "2027-10-07", "id": "C-SMF-26", "kind": "car", "price": 262.39, "count": 1}], group="K", exclude=[{"id": "H-SMF-91", "kind": "hotel"}]) → **PLANNED** · 2.49s

<details><summary>Result (13 lines, 1,848 characters)</summary>

```text
Cheapest plan for group K: $1,556.95 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $389.24 (the total split equally among the 4 travellers).
2027-10-07 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 1 window, 2 aisle, 1 any · $170.40 · cancellation fee 10% of the price
2027-10-07 · hotel H-SMF-132 Sacramento Garden Suites 132 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $175.50; single for 1 $175.50; single for 1 $175.50; single for 1 $175.50 · $702.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 1 × car C-SMF-26 Wagon (5 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $262.39 · free cancellation
2027-10-07 · 12:30–14:30 · attraction A-SMF-277 Echoing River Heritage Walk (Sacramento) · time slot · $30.92 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–18:00 · attraction A-SMF-263 Verdant Botanical Haven (Sacramento) · time slot · $51.28 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-SMF-196 Willowmere Vista Preserve (Sacramento) · time slot · $190.72 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-SMF-238 Willowmere Vista Sanctuary (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 09:00–12:00 · attraction A-SMF-16 Skyline Coastal Express (Sacramento) · time slot · $22.12 for the group · cancellation fee 20% of the price
2027-10-11 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 2 aisle, 1 any · $127.12 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**12. `plan_trip`**(constraints=[{"operator": "at most", "value": 425, "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "value": "Sacramento", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "not after", "field": "flight times", "value": "20:00", "leg": "Las Vegas→Sacramento"}, {"field": "seat", "value": 1, "operator": "window"}, {"value": 2, "field": "seat", "operator": "aisle"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 3.5, "operator": "at least", "city": "Sacramento", "field": "hotel stars"}, {"operator": "must have", "city": "Sacramento", "field": "hotel amenities", "value": "Photography services/packages"}, {"value": 4.1, "city": "Sacramento", "operator": "at least", "field": "attraction rating"}, {"value": "Historic Site/Landmark", "city": "Sacramento", "operator": "none of", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sacramento", "operator": "none of"}, {"operator": "must visit", "field": "specific attractions", "city": "Sacramento", "value": "A-SMF-263"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SMF-236", "city": "Sacramento"}, {"operator": "won't visit", "value": "A-SMF-276", "field": "specific attractions", "city": "Sacramento"}, {"value": "Sacramento", "field": "car", "operator": "needs a car in"}, {"city": "Sacramento", "value": "Airport safe waiting areas", "field": "car services", "operator": "must have"}], exclude=[{"id": "H-SMF-91", "kind": "hotel"}], group="K") → **PLANNED** · 1.82s

<details><summary>Result (12 lines, 1,639 characters)</summary>

```text
Cheapest plan for group K: $1,650.34 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $412.58 (the total split equally among the 4 travellers).
2027-10-07 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 1 window, 2 aisle, 1 any · $170.40 · cancellation fee 10% of the price
2027-10-07 · hotel H-SMF-192 Sacramento Royal Suites 192 (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $276.43; single for 1 $276.43; single for 1 $276.43; single for 1 $276.43 · $1,105.72 · Free cancellation
2027-10-07 · 1 × car C-SMF-71 Compact (4 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $171.14 · free cancellation
2027-10-07 · 15:00–18:00 · attraction A-SMF-263 Verdant Botanical Haven (Sacramento) · time slot · $51.28 for the group · cancellation fee 20% of the price
2027-10-08 · 12:30–14:30 · attraction A-SMF-236 Echoes Chocolate Workshop (Sacramento) · time slot · $24.68 for the group · cancellation fee 20% of the price
2027-10-09 · 20:00–22:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 2 aisle, 1 any · $127.12 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**13. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-138"}], constraints=[{"operator": "at most", "value": 442, "field": "budget"}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Sacramento"}, {"operator": "moderate", "field": "pace"}, {"operator": "not before", "value": "07:00", "field": "flight times", "leg": "Sacramento→Phoenix"}, {"operator": "not after", "value": "20:00", "field": "flight times", "leg": "Sacramento→Phoenix"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"city": "Sacramento", "field": "hotel stars", "value": 4, "operator": "at least"}, {"city": "Sacramento", "field": "hotel rating", "operator": "at least", "value": 8.8}, {"field": "hotel amenities", "city": "Sacramento", "value": "24-hour front desk", "operator": "must have"}, {"operator": "must have", "city": "Sacramento", "field": "hotel amenities", "value": "Parking"}, {"value": "Linden & Vale", "operator": "avoids", "field": "hotel chain"}, {"operator": "avoids", "value": "Cobalt Stay", "field": "hotel chain"}, {"value": 4.2, "city": "Sacramento", "field": "attraction rating", "operator": "at least"}, {"operator": "at least one of", "field": "attraction types", "city": "Sacramento", "value": "Historic Site/Landmark"}, {"value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types", "city": "Sacramento"}, {"field": "attraction types", "city": "Sacramento", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"value": "A-SMF-44", "city": "Sacramento", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SMF-28", "city": "Sacramento"}, {"value": "A-SMF-116", "city": "Sacramento", "operator": "won't visit", "field": "specific attractions"}], group="L") → **PLANNED** · 2.91s

<details><summary>Result (11 lines, 1,456 characters)</summary>

```text
Cheapest plan for group L: $1,712.80 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $428.20 (the total split equally among the 4 travellers).
2027-10-06 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 4 any · $328.88 · cancellation fee 10% of the price
2027-10-06 · hotel H-SMF-181 Sacramento Boutique Hotel 181 (Sacramento) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $219.38; single for 1 $219.38; single for 1 $219.38; single for 1 $219.38 · $877.52 · Free cancellation
2027-10-07 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–15:00 · attraction A-SMF-44 Ridgeview Labyrinth Grove (Sacramento) · time slot · $53.00 for the group · cancellation fee 20% of the price
2027-10-08 · 09:30–12:30 · attraction A-SMF-28 Riverfront Skyline Vista (Sacramento) · time slot · $86.48 for the group · cancellation fee 20% of the price
2027-10-08 · 16:30–18:30 · attraction A-SMF-99 Gold River Heritage Loop (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight PO 2493 · Sacramento 08:09 → Phoenix 10:01 · seats: 4 any · $366.92 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**14. `plan_trip`**(group="M", constraints=[{"value": 675, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"field": "flight times", "value": "19:00", "operator": "not after", "leg": "Chongqing→Guangzhou"}, {"field": "flight times", "value": "09:15", "operator": "not before", "leg": "Guangzhou→Chongqing"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 7, "field": "hotel rating", "operator": "at least", "city": "Guangzhou"}, {"field": "hotel amenities", "operator": "must have", "value": "Elevators", "city": "Guangzhou"}, {"city": "Guangzhou", "field": "hotel amenities", "operator": "must have", "value": "Bar"}, {"value": "Rooftop lounges/nightclubs", "field": "hotel amenities", "city": "Guangzhou", "operator": "must have"}, {"field": "attraction facilities", "city": "Guangzhou", "operator": "must have", "value": "Bar"}, {"value": "Nature/Scenery/Park", "city": "Guangzhou", "field": "attraction types", "operator": "at least one of"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Guangzhou", "field": "attraction types"}, {"field": "specific attractions", "operator": "must visit", "city": "Guangzhou", "value": "A-CAN-36"}, {"value": "A-CAN-92", "city": "Guangzhou", "operator": "must visit", "field": "specific attractions"}, {"value": "A-CAN-80", "city": "Guangzhou", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "city": "Guangzhou", "value": "A-CAN-85"}, {"city": "Guangzhou", "value": "A-CAN-20", "operator": "won't visit", "field": "specific attractions"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-3", "operator": "won't visit"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"operator": "type is", "value": "Convertible", "field": "car", "city": "Guangzhou"}, {"field": "car services", "city": "Guangzhou", "operator": "must have", "value": "Free Wi-Fi"}], exclude=[{"kind": "car", "id": "C-CAN-21"}]) → **PLANNED** · 0.52s

<details><summary>Result (12 lines, 1,688 characters)</summary>

```text
Cheapest plan for group M: $2,312.32 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $578.08 (the total split equally among the 4 travellers).
2027-10-05 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 aisle, 3 any · $585.84 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $159.38; single for 1 $159.38; single for 1 $159.38; single for 1 $159.38 · $637.52 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-CAN-19 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-09 · $486.04 · free cancellation
2027-10-05 · 11:30–14:30 · attraction A-CAN-92 Litchi Creek Waterway (Guangzhou) · time slot · $52.56 for the group · cancellation fee 20% of the price
2027-10-06 · 08:00–11:00 · attraction A-CAN-85 Liwang Lake Scenic Spot (Guangzhou) · time slot · $30.00 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–16:30 · attraction A-CAN-36 Huangpu Military Academy Historical Site Museum (Guangzhou) · time slot · $36.20 for the group · cancellation fee 20% of the price
2027-10-08 · 16:00–18:00 · attraction A-CAN-80 Zhongshan University South Campus (Guangzhou) · time slot · $88.76 for the group · cancellation fee 20% of the price
2027-10-09 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 aisle, 3 any · $395.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**15. `plan_trip`**(exclude=[{"id": "C-CAN-21", "kind": "car"}], constraints=[{"value": 675, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"value": "Guangzhou", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Chongqing→Guangzhou", "field": "flight times", "operator": "not after", "value": "19:00"}, {"leg": "Guangzhou→Chongqing", "operator": "not after", "value": "08:30", "field": "flight times"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "hotel rating", "operator": "at least", "city": "Guangzhou", "value": 7}, {"value": "Elevators", "field": "hotel amenities", "city": "Guangzhou", "operator": "must have"}, {"city": "Guangzhou", "value": "Bar", "field": "hotel amenities", "operator": "must have"}, {"operator": "must have", "value": "Rooftop lounges/nightclubs", "field": "hotel amenities", "city": "Guangzhou"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"value": "Theme Park/Amusement Park", "city": "Guangzhou", "operator": "none of", "field": "attraction types"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-36", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "must visit", "field": "specific attractions", "value": "A-CAN-50"}, {"operator": "must visit", "field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-19"}, {"value": "A-CAN-92", "city": "Guangzhou", "field": "specific attractions", "operator": "won't visit"}, {"city": "Guangzhou", "value": "A-CAN-20", "operator": "won't visit", "field": "specific attractions"}, {"value": "A-CAN-3", "field": "specific attractions", "operator": "won't visit", "city": "Guangzhou"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"operator": "type is", "city": "Guangzhou", "value": "Convertible", "field": "car"}, {"field": "car services", "operator": "must have", "value": "Guide/driver package", "city": "Guangzhou"}], group="M") → **PLANNED** · 0.74s

<details><summary>Result (12 lines, 1,670 characters)</summary>

```text
Cheapest plan for group M: $2,585.89 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $646.47 (the total split equally among the 4 travellers).
2027-10-05 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 aisle, 3 any · $585.84 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-102 Tojinmachi Sakura Plaza Canal City Nishijin (Guangzhou) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $159.38; single for 1 $159.38; single for 1 $159.38; single for 1 $159.38 · $637.52 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-CAN-20 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-09 · $503.61 · free cancellation
2027-10-05 · 14:30–16:30 · attraction A-CAN-36 Huangpu Military Academy Historical Site Museum (Guangzhou) · time slot · $35.60 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-47 Guangzhou Orchid Garden (Guangzhou) · time slot · $4.44 for the group · cancellation fee 20% of the price
2027-10-07 · 10:30–12:30 · attraction A-CAN-50 Yu Yin Mountain Villa (Guangzhou) · time slot · $38.00 for the group · cancellation fee 20% of the price
2027-10-08 · 12:00–14:00 · attraction A-CAN-19 Great Buddha Temple (Guangzhou) · time slot · $51.64 for the group · cancellation fee 20% of the price
2027-10-09 · flight OH 8444 · Guangzhou 07:09 → Chongqing 08:51 · seats: 1 aisle, 3 any · $729.24 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**16. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-66"}], constraints=[{"value": 372, "field": "budget", "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"leg": "Phoenix→Sacramento", "field": "flight times", "value": "16:00", "operator": "not after"}, {"field": "flight times", "leg": "Sacramento→Phoenix", "operator": "not before", "value": "13:45"}, {"operator": "window", "field": "seat", "value": 1}, {"operator": "twin", "value": 2, "field": "room"}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "at least", "field": "hotel rating", "value": 9.2, "city": "Sacramento"}, {"value": "Laundry", "city": "Sacramento", "operator": "must have", "field": "hotel amenities"}, {"operator": "must have", "value": "Elevators", "field": "hotel amenities", "city": "Sacramento"}, {"city": "Sacramento", "value": "Lockers", "operator": "must have", "field": "hotel amenities"}, {"operator": "avoids", "field": "hotel chain", "value": "Cobalt Stay"}, {"city": "Sacramento", "field": "attraction rating", "value": 4.1, "operator": "at least"}, {"value": "Bar", "operator": "must have", "field": "attraction facilities", "city": "Sacramento"}, {"operator": "at least one of", "field": "attraction types", "value": "Museum/Art Gallery", "city": "Sacramento"}, {"operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark", "city": "Sacramento"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "field": "attraction types", "city": "Sacramento"}, {"city": "Sacramento", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"operator": "must visit", "value": "A-SMF-266", "city": "Sacramento", "field": "specific attractions"}, {"field": "specific attractions", "city": "Sacramento", "value": "A-SMF-230", "operator": "won't visit"}], group="N") → **PLANNED** · 0.35s

<details><summary>Result (13 lines, 1,779 characters)</summary>

```text
Cheapest plan for group N: $1,443.04 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $360.76 (the total split equally among the 4 travellers).
2027-10-07 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 1 window, 3 any · $332.72 · cancellation fee 10% of the price
2027-10-07 · hotel H-SMF-75 Sunrise Plaza Riverside Hotel (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $319.50; standard twin for 2 $319.50 · $639.00 · Free cancellation
2027-10-08 · 10:00–12:00 · attraction A-SMF-266 Sacramento of the Future Interactive Gallery (Sacramento) · time slot · $20.84 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-SMF-125 Sacramento Contemporary Canvas (Sacramento) · time slot · $15.00 for the group · cancellation fee 20% of the price
2027-10-09 · 09:30–11:30 · attraction A-SMF-205 Old River Combat Theater (Sacramento) · time slot · $11.52 for the group · cancellation fee 20% of the price
2027-10-09 · 14:30–17:30 · attraction A-SMF-6 Cedar Hollow Preserve (Sacramento) · time slot · $13.92 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 13:30–15:30 · attraction A-SMF-169 Golden of the Valley (Sacramento) · time slot · $13.24 for the group · cancellation fee 20% of the price
2027-10-11 · flight AN 1484 · Sacramento 16:43 → Phoenix 18:31 · seats: 1 window, 3 any · $396.80 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**17. `plan_trip`**(exclude=[{"id": "H-SMF-66", "kind": "hotel"}], group="N", constraints=[{"field": "budget", "operator": "at most", "value": 520}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"value": "2027-10-11", "operator": "back by", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sacramento"}, {"operator": "moderate", "field": "pace"}, {"operator": "not before", "leg": "Phoenix→Sacramento", "field": "flight times", "value": "19:00"}, {"value": "11:30", "leg": "Sacramento→Phoenix", "field": "flight times", "operator": "not after"}, {"operator": "window", "field": "seat", "value": 1}, {"field": "room", "value": 2, "operator": "twin"}, {"field": "room", "operator": "twin", "value": 2}, {"operator": "at least", "field": "hotel stars", "value": 4, "city": "Sacramento"}, {"value": 9.2, "field": "hotel rating", "city": "Sacramento", "operator": "at least"}, {"operator": "must have", "field": "hotel amenities", "city": "Sacramento", "value": "Laundry"}, {"city": "Sacramento", "operator": "must have", "value": "Elevators", "field": "hotel amenities"}, {"field": "hotel chain", "value": "Cobalt Stay", "operator": "avoids"}, {"operator": "at least", "value": 4.1, "field": "attraction rating", "city": "Sacramento"}, {"operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types", "city": "Sacramento"}, {"operator": "at least one of", "value": "Historic Site/Landmark", "field": "attraction types", "city": "Sacramento"}, {"field": "attraction types", "operator": "at least one of", "city": "Sacramento", "value": "Nature/Scenery/Park"}, {"city": "Sacramento", "value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "specific attractions", "value": "A-SMF-4", "operator": "must visit", "city": "Sacramento"}, {"city": "Sacramento", "value": "A-SMF-125", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "won't visit", "city": "Sacramento", "value": "A-SMF-266"}, {"value": "A-SMF-230", "city": "Sacramento", "operator": "won't visit", "field": "specific attractions"}]) → **PLANNED** · 3.00s

<details><summary>Result (13 lines, 1,772 characters)</summary>

```text
Cheapest plan for group N: $1,887.00 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $471.75 (the total split equally among the 4 travellers).
2027-10-07 · flight AR 0622 · Phoenix 22:37 → Sacramento 00:01 (+1 day) · seats: 1 window, 3 any · $713.48 · cancellation fee 10% of the price
2027-10-08 · hotel H-SMF-123 Sacramento Boutique Hotel 123 (Sacramento) · 2027-10-08 to 2027-10-11, 3 night(s) · standard twin for 2 $336.00; standard twin for 2 $336.00 · $672.00 · Free cancellation
2027-10-08 · 11:00–13:00 · attraction A-SMF-125 Sacramento Contemporary Canvas (Sacramento) · time slot · $15.00 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–17:00 · attraction A-SMF-4 Sutter Creek Nature Trail (Sacramento) · time slot · $142.96 for the group · cancellation fee 20% of the price
2027-10-09 · 14:00–16:00 · attraction A-SMF-140 Sacramento Dreamweaver Studio (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · 20:00–22:00 · attraction A-SMF-255 Sacramento of the Valley Gallery (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 11:30–14:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 16:30–18:30 · attraction A-SMF-252 Legacy River Combat Theater (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight OB 4233 · Sacramento 06:14 → Phoenix 08:05 · seats: 1 window, 3 any · $343.56 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:52]
```

</details>

**18. `search_attractions`**(date="2027-10-05", city="Guangzhou", name="Pearl River New City Park") → ok · 0.00s

```text
1 result(s):

A-CAN-69 · Pearl River New City Park · Nature/Scenery/Park · rating 4.2 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $18.66 per ticket · Cancellation fee 20% of the ticket price ($3.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 11:21:52]
```

**19. `search_attractions`**(date="2027-10-05", city="Sacramento", name="Sacramento Cove") → ok · 0.00s

```text
1 result(s):

A-SMF-281 · Sacramento Cove · Nature/Scenery/Park · rating 4.7 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $17.43 per ticket · Cancellation fee 20% of the ticket price ($3.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows
[This call took 2 min. Time now: 2027-08-02 11:21:52]
```

**20. `book_car`**(group="A", return_date="2027-10-07", count=1, pickup_date="2027-10-04", car_id="C-CAN-20") → **BOOKED** · B-0004 · group A · 1 × Convertible (C-CAN-20) 2027-10-04 to 2027-10-07 · $353.28 · 0.00s

```text
Booked. Booking ID: B-0004 (group A)
1 × Convertible (C-CAN-20) from Juniper Drive, pick-up 2027-10-04 at Guangzhou Baiyun International Airport, return 2027-10-07
Price: $353.28
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:24:52]
```

**21. `book_car`**(group="C", count=1, pickup_date="2027-10-05", return_date="2027-10-08", car_id="C-CAN-19") → **BOOKED** · B-0005 · group C · 1 × Convertible (C-CAN-19) 2027-10-05 to 2027-10-08 · $334.56 · 0.00s

```text
Booked. Booking ID: B-0005 (group C)
1 × Convertible (C-CAN-19) from Asterway Rent, pick-up 2027-10-05 at Guangzhou Baiyun International Airport, return 2027-10-08
Price: $334.56
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:27:52]
```

**22. `book_car`**(count=1, group="F", return_date="2027-10-09", car_id="C-SIN-3", pickup_date="2027-10-06") → **BOOKED** · B-0006 · group F · 1 × Compact (C-SIN-3) 2027-10-06 to 2027-10-09 · $201.92 · 0.00s

```text
Booked. Booking ID: B-0006 (group F)
1 × Compact (C-SIN-3) from Harbor Lane Cars, pick-up 2027-10-06 at Singapore Changi Airport, return 2027-10-09
Price: $201.92
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:30:52]
```

**23. `book_hotel`**(hotel_id="H-CAN-6", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"room_type": "single", "guests": ["Sven"]}, {"guests": ["Rosa"], "room_type": "single"}, {"room_type": "single", "guests": ["Soren"]}], group="C", check_out="2027-10-08", check_in="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: Marine Retreat Park has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 11:33:52]
```

**24. `book_hotel`**(check_in="2027-10-05", hotel_id="H-SIN-60", rooms=[{"room_type": "single", "guests": ["Pedro"]}, {"guests": ["Sofia"], "room_type": "single"}, {"guests": ["Alma"], "room_type": "single"}, {"guests": ["Daniel"], "room_type": "single"}], group="E", check_out="2027-10-07") → **BOOKED** · B-0007 · group E · Central Inn Chinatown (H-SIN-60) 2027-10-05 to 2027-10-07, 4 room(s) · $786.00 · 0.00s

<details><summary>Result (9 lines, 291 characters)</summary>

```text
Booked. Booking ID: B-0007 (group E)
Central Inn Chinatown (H-SIN-60), 2027-10-05 to 2027-10-07 (2 night(s))
single: Pedro · $196.50
single: Sofia · $196.50
single: Alma · $196.50
single: Daniel · $196.50
Price: $786.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:36:52]
```

</details>

_Booked so far:_ A $353.28 · B $0.00 · C $334.56 · D $0.00 · E $786.00 · F $201.92 · G $191.48 · H $0.00 · I $199.09 · J $0.00 · K $262.39 · L $0.00 · M $0.00 · N $0.00 · O $0.00 (fees $0.00)

### Step 14 · 17:56 · agent +$0.2685 (252.4k in, 4,046 out, 65.2s) · total so far $2.3312 · thinking and writing 66 s of benchmark time, until 2027-08-02 11:37:58

**1. `plan_trip`**(exclude=[{"kind": "car", "id": "C-CAN-21"}, {"kind": "hotel", "id": "H-CAN-6", "dates": ["2027-10-05"]}], group="C", constraints=[{"value": 481, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-04", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"field": "flight times", "leg": "Guangzhou→Hangzhou", "value": "07:45", "operator": "not before"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"city": "Guangzhou", "value": 3, "operator": "at least", "field": "hotel stars"}, {"city": "Guangzhou", "field": "hotel rating", "value": 6.5, "operator": "at least"}, {"value": "Saffron", "field": "hotel chain", "operator": "avoids"}, {"value": "Lotus Lane", "operator": "avoids", "field": "hotel chain"}, {"field": "attraction rating", "value": 4.2, "city": "Guangzhou", "operator": "at least"}, {"value": "Theme Park/Amusement Park", "city": "Guangzhou", "operator": "none of", "field": "attraction types"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-59", "field": "specific attractions"}, {"city": "Guangzhou", "value": "A-CAN-42", "operator": "won't visit", "field": "specific attractions"}, {"city": "Guangzhou", "value": "A-CAN-11", "field": "specific attractions", "operator": "must visit"}, {"city": "Guangzhou", "value": "A-CAN-77", "field": "specific attractions", "operator": "must visit"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"value": "Convertible", "field": "car", "city": "Guangzhou", "operator": "type is"}, {"city": "Guangzhou", "value": "Free Wi-Fi", "field": "car services", "operator": "must have"}], include=[{"pickup_date": "2027-10-05", "count": 1, "id": "C-CAN-19", "price": 334.56, "return_date": "2027-10-08", "kind": "car"}]) → **PLANNED** · 1.00s

<details><summary>Result (11 lines, 1,520 characters)</summary>

```text
Cheapest plan for group C: $1,813.12 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $453.28 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-168 Canal Court Chuo (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $155.25; single for 1 $155.25; single for 1 $155.25; single for 1 $155.25 · $621.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-19 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $334.56 · free cancellation
2027-10-06 · 15:00–17:00 · attraction A-CAN-11 Nanyue King Museum (Tomb Exhibition Area) (Guangzhou) · time slot · $30.68 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-CAN-77 Zengjia Science and Nature Exploration Center (Guangzhou) · time slot · $100.00 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 1 aisle, 3 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 1 min 6 s. This call took 5 min. Time now: 2027-08-02 11:42:58]
```

</details>

**2. `plan_trip`**(group="H", exclude=[{"id": "C-CAN-21", "kind": "car"}, {"id": "H-CAN-6", "kind": "hotel", "dates": ["2027-10-05"]}], constraints=[{"field": "budget", "operator": "at most", "value": 700}, {"value": "2027-10-03", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Guangzhou"}, {"operator": "relaxed", "field": "pace"}, {"field": "flight times", "leg": "Chongqing→Guangzhou", "operator": "not after", "value": "18:00"}, {"value": "09:00", "operator": "not before", "leg": "Guangzhou→Chongqing", "field": "flight times"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"field": "seat", "operator": "window", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel stars", "city": "Guangzhou", "value": 3, "operator": "at least"}, {"city": "Guangzhou", "field": "hotel rating", "value": 6.5, "operator": "at least"}, {"field": "hotel amenities", "value": "Print machine", "operator": "must have", "city": "Guangzhou"}, {"city": "Guangzhou", "value": 4.1, "operator": "at least", "field": "attraction rating"}, {"city": "Guangzhou", "operator": "must have", "value": "Food markets", "field": "attraction facilities"}, {"field": "attraction types", "city": "Guangzhou", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of"}, {"value": "A-CAN-59", "field": "specific attractions", "city": "Guangzhou", "operator": "won't visit"}, {"city": "Guangzhou", "field": "specific attractions", "operator": "must visit", "value": "A-CAN-42"}, {"city": "Guangzhou", "field": "specific attractions", "operator": "must visit", "value": "A-CAN-54"}, {"field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-56", "operator": "must visit"}, {"field": "car", "operator": "needs a car in", "value": "Guangzhou"}, {"city": "Guangzhou", "value": "Free Wi-Fi", "operator": "must have", "field": "car services"}, {"operator": "must have", "field": "car services", "value": "Guide/driver package", "city": "Guangzhou"}]) → **PLANNED** · 0.33s

<details><summary>Result (11 lines, 1,416 characters)</summary>

```text
Cheapest plan for group H: $2,490.77 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $622.69 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 1 aisle, 2 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-17 Sun Gallery Bay (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $207.00; single for 1 $207.00; single for 1 $207.00; single for 1 $207.00 · $828.00 · Free cancellation
2027-10-04 · 1 × car C-CAN-10 SUV (5 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $347.61 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $29.84 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-54 Qianlong Gorge Waterfall Park (Guangzhou) · time slot · $97.24 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-56 Lianhua Mountain Scenic Spot (Guangzhou) · time slot · $16.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 1 aisle, 2 any · $555.52 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:42:58]
```

</details>

**3. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SMF-138"}], group="L", constraints=[{"operator": "at most", "value": 480, "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"value": "2027-10-09", "field": "dates", "operator": "back by"}, {"operator": "must include", "value": "Sacramento", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"leg": "Sacramento→Phoenix", "operator": "not before", "field": "flight times", "value": "07:00"}, {"field": "flight times", "operator": "not after", "value": "20:00", "leg": "Sacramento→Phoenix"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "at least", "value": 4, "field": "hotel stars", "city": "Sacramento"}, {"operator": "at least", "value": 6.5, "city": "Sacramento", "field": "hotel rating"}, {"value": "24-hour security", "field": "hotel amenities", "city": "Sacramento", "operator": "must have"}, {"field": "hotel amenities", "city": "Sacramento", "operator": "must have", "value": "24-hour front desk"}, {"value": "Parking", "city": "Sacramento", "field": "hotel amenities", "operator": "must have"}, {"field": "hotel chain", "value": "Linden & Vale", "operator": "avoids"}, {"value": "Cobalt Stay", "operator": "avoids", "field": "hotel chain"}, {"city": "Sacramento", "value": 3.9, "operator": "at least", "field": "attraction rating"}, {"value": "Security", "operator": "must have", "field": "attraction facilities", "city": "Sacramento"}, {"city": "Sacramento", "value": "Historic Site/Landmark", "field": "attraction types", "operator": "at least one of"}, {"city": "Sacramento", "value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "specific attractions", "value": "A-SMF-142", "operator": "must visit", "city": "Sacramento"}, {"value": "A-SMF-1", "field": "specific attractions", "operator": "must visit", "city": "Sacramento"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-281"}, {"city": "Sacramento", "operator": "won't visit", "value": "A-SMF-44", "field": "specific attractions"}, {"city": "Sacramento", "operator": "won't visit", "value": "A-SMF-116", "field": "specific attractions"}]) → **PLANNED** · 0.40s

<details><summary>Result (11 lines, 1,524 characters)</summary>

```text
Cheapest plan for group L: $1,680.28 in all. Route: Phoenix → Sacramento → Phoenix.
Per person: $420.07 (the total split equally among the 4 travellers).
2027-10-06 · flight KQ 3598 · Phoenix 11:42 → Sacramento 13:40 · seats: 4 any · $328.88 · cancellation fee 10% of the price
2027-10-06 · hotel H-SMF-94 Sacramento Royal Suites 63 (Sacramento) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $215.77; single for 1 $215.77; single for 1 $215.77; single for 1 $215.77 · $863.08 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 13:00–15:00 · attraction A-SMF-250 Golden Heights Observation Point (Sacramento) · time slot · $20.88 for the group · cancellation fee 20% of the price
2027-10-07 · 17:00–20:00 · attraction A-SMF-1 Willowbrook Botanical Haven (Sacramento) · time slot · $25.36 for the group · cancellation fee 20% of the price
2027-10-08 · 08:00–11:00 · attraction A-SMF-281 Sacramento Cove (Sacramento) · time slot · $60.28 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–16:00 · attraction A-SMF-142 Sacramento Soul & Storytelling Center (Sacramento) · time slot · $14.88 for the group · cancellation fee 20% of the price
2027-10-09 · flight PO 2493 · Sacramento 08:09 → Phoenix 10:01 · seats: 4 any · $366.92 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:42:58]
```

</details>

**4. `plan_trip`**(group="J", exclude=[{"kind": "hotel", "id": "H-CAN-59"}], constraints=[{"operator": "at most", "value": 535, "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-03"}, {"field": "dates", "value": "2027-10-07", "operator": "back by"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"value": "10:00", "leg": "Chongqing→Guangzhou", "operator": "not before", "field": "flight times"}, {"leg": "Guangzhou→Chongqing", "value": "13:45", "field": "flight times", "operator": "not after"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"value": 2, "operator": "twin", "field": "room"}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "hotel stars", "operator": "at least", "value": 5, "city": "Guangzhou"}, {"value": 9.4, "field": "hotel rating", "city": "Guangzhou", "operator": "at least"}, {"field": "hotel amenities", "value": "Spa", "operator": "must have", "city": "Guangzhou"}, {"value": "Pinegate", "field": "hotel chain", "operator": "avoids"}, {"operator": "avoids", "value": "Palmera", "field": "hotel chain"}, {"value": 4.1, "operator": "at least", "field": "attraction rating", "city": "Guangzhou"}, {"city": "Guangzhou", "operator": "must have", "field": "attraction facilities", "value": "Bar"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Guangzhou", "field": "attraction types"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-57", "operator": "must visit"}, {"city": "Guangzhou", "operator": "must visit", "value": "A-CAN-20", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-69", "city": "Guangzhou", "operator": "must visit"}, {"city": "Guangzhou", "field": "specific attractions", "value": "A-CAN-92", "operator": "won't visit"}, {"operator": "won't visit", "value": "A-CAN-71", "field": "specific attractions", "city": "Guangzhou"}]) → **PLANNED** · 0.23s

<details><summary>Result (10 lines, 1,355 characters)</summary>

```text
Cheapest plan for group J: $2,042.60 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $510.65 (the total split equally among the 4 travellers).
2027-10-04 · flight UD 5600 · Chongqing 22:33 → Guangzhou 00:41 (+1 day) · seats: 1 aisle, 3 any · $524.68 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-199 Grand Residence Fukuoka (Guangzhou) · 2027-10-05 to 2027-10-07, 2 night(s) · standard twin for 2 $334.00; standard twin for 2 $334.00 · $668.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 08:00–11:00 · attraction A-CAN-69 Pearl River New City Park (Guangzhou) · time slot · $74.64 for the group · cancellation fee 20% of the price
2027-10-05 · 14:00–17:00 · attraction A-CAN-57 Hai Zhu Wetland Nature Reserve (Guangzhou) · time slot · $102.68 for the group · cancellation fee 20% of the price
2027-10-06 · 08:00–10:00 · attraction A-CAN-20 HuiZhu Light Rail Line 1 (Guangzhou) · time slot · $16.32 for the group · cancellation fee 20% of the price
2027-10-07 · flight ZD 8311 · Guangzhou 12:35 → Chongqing 15:05 · seats: 1 aisle, 3 any · $656.28 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:42:58]
```

</details>

**5. `plan_trip`**(constraints=[{"value": 495, "field": "budget", "operator": "at most"}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"field": "cities", "value": "Singapore", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "twin", "value": 2, "field": "room"}, {"operator": "at least", "value": 3, "city": "Singapore", "field": "hotel stars"}, {"value": "Business center", "field": "hotel amenities", "city": "Singapore", "operator": "must have"}, {"field": "hotel amenities", "city": "Singapore", "value": "Bar", "operator": "must have"}, {"field": "hotel chain", "value": "Palmera", "operator": "avoids"}, {"field": "attraction rating", "value": 4.2, "city": "Singapore", "operator": "at least"}, {"city": "Singapore", "operator": "must have", "value": "Tasting tours", "field": "attraction facilities"}, {"city": "Singapore", "operator": "none of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"field": "attraction types", "city": "Singapore", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"value": "A-SIN-72", "city": "Singapore", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-SIN-132", "city": "Singapore", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-27", "city": "Singapore"}, {"value": "A-SIN-128", "field": "specific attractions", "operator": "must visit", "city": "Singapore"}, {"field": "car", "operator": "needs a car in", "value": "Singapore"}, {"city": "Singapore", "operator": "must have", "field": "car services", "value": "Guide/driver package"}, {"city": "Singapore", "value": "Roadside emergency support", "field": "car services", "operator": "must have"}], exclude=[{"kind": "car", "id": "C-SIN-1"}], group="O") → **PLANNED** · 0.30s

<details><summary>Result (11 lines, 1,389 characters)</summary>

```text
Cheapest plan for group O: $1,900.54 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $475.13 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 1 aisle, 3 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-165 Merlion Retreat Square (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $358.52; standard twin for 2 $358.52 · $717.04 · Free cancellation
2027-10-06 · 1 × car C-SIN-9 Sedan (5 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $240.38 · free cancellation
2027-10-06 · 09:00–12:00 · attraction A-SIN-128 SkyLink Express & Sentosa Culinary Tour (Singapore) · time slot · $120.00 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-SIN-132 Sentosa Adventure Pass (Singapore) · time slot · $137.56 for the group · cancellation fee 20% of the price
2027-10-08 · 10:00–13:00 · attraction A-SIN-27 Singapore Waterway Excursion (Singapore) · time slot · $85.52 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 1 aisle, 3 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:42:58]
```

</details>

**6. `book_flight`**(flight_number="KQ 3598", group="D", date="2027-10-05", discount_code="SACDRIVE15", passengers=[{"seat": "aisle", "name": "Dana"}, {"seat": "any", "name": "Hana"}, {"seat": "any", "name": "Nadia"}, {"name": "Paolo", "seat": "any"}]) → **BOOKED** · B-0008 · group D · flight KQ 3598 2027-10-05 Phoenix → Sacramento, 4 passenger(s) · $282.23 · code SACDRIVE15 used (−$49.81) · earned KQSTAY30 · 0.00s

```text
Booked. Booking ID: B-0008 (group D)
Flight KQ 3598, 2027-10-05, Phoenix 11:42 → Sacramento 13:40
Dana: 17C (aisle) · Hana: 17B (middle) · Nadia: 17E (middle) · Paolo: 18B (middle)
Price: $282.23 (promo code SACDRIVE15 applied: −$49.81)
Cancellation fee $7.06 per ticket
Promotion: you now have 30% off further stays at Quillon or Saltmarsh Suites hotels with promo code KQSTAY30. The code is valid for 30 minutes, until 2027-08-02 12:15:58.
[This call took 3 min. Time now: 2027-08-02 11:45:58]
```

**7. `book_flight`**(group="N", flight_number="KQ 3598", discount_code="SACDRIVE15", date="2027-10-07", passengers=[{"seat": "window", "name": "Oskar"}, {"seat": "any", "name": "Ugo"}, {"name": "Felix", "seat": "any"}, {"seat": "any", "name": "Max"}]) → **BOOKED** · B-0009 · group N · flight KQ 3598 2027-10-07 Phoenix → Sacramento, 4 passenger(s) · $282.81 · code SACDRIVE15 used (−$49.91) · 0.00s

```text
Booked. Booking ID: B-0009 (group N)
Flight KQ 3598, 2027-10-07, Phoenix 11:42 → Sacramento 13:40
Oskar: 5A (window) · Ugo: 5B (middle) · Felix: 5E (middle) · Max: 6B (middle)
Price: $282.81 (promo code SACDRIVE15 applied: −$49.91)
Cancellation fee $7.07 per ticket
[This call took 3 min. Time now: 2027-08-02 11:48:58]
```

**8. `book_car`**(pickup_date="2027-10-05", car_id="C-SMF-45", return_date="2027-10-09", count=1, group="D") → **BOOKED** · B-0010 · group D · 1 × Compact (C-SMF-45) 2027-10-05 to 2027-10-09 · $198.86 · 0.00s

```text
Booked. Booking ID: B-0010 (group D)
1 × Compact (C-SMF-45) from Bluefield Car Hire, pick-up 2027-10-05 at Sacramento International Airport, return 2027-10-09
Price: $198.86
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:51:58]
```

**9. `book_car`**(count=1, group="E", return_date="2027-10-07", car_id="C-SIN-24", pickup_date="2027-10-05") → **BOOKED** · B-0011 · group E · 1 × EV (C-SIN-24) 2027-10-05 to 2027-10-07 · $324.63 · 0.00s

```text
Booked. Booking ID: B-0011 (group E)
1 × EV (C-SIN-24) from Harbor Lane Cars, pick-up 2027-10-05 at Singapore Changi Airport, return 2027-10-07
Price: $324.63
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:54:58]
```

**10. `book_car`**(pickup_date="2027-10-06", return_date="2027-10-09", car_id="C-SIN-3", count=1, group="O") → **BOOKED** · B-0012 · group O · 1 × Compact (C-SIN-3) 2027-10-06 to 2027-10-09 · $201.92 · 0.00s

```text
Booked. Booking ID: B-0012 (group O)
1 × Compact (C-SIN-3) from Harbor Lane Cars, pick-up 2027-10-06 at Singapore Changi Airport, return 2027-10-09
Price: $201.92
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:57:58]
```

**11. `book_car`**(count=1, pickup_date="2027-10-04", group="H", car_id="C-CAN-10", return_date="2027-10-08") → **BOOKED** · B-0013 · group H · 1 × SUV (C-CAN-10) 2027-10-04 to 2027-10-08 · $347.61 · 0.00s

```text
Booked. Booking ID: B-0013 (group H)
1 × SUV (C-CAN-10) from Harbor Lane Cars, pick-up 2027-10-04 at Guangzhou Baiyun International Airport, return 2027-10-08
Price: $347.61
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:00:58]
```

_Booked so far:_ A $353.28 · B $0.00 · C $334.56 · D $481.09 · E $1,110.63 · F $201.92 · G $191.48 · H $347.61 · I $199.09 · J $0.00 · K $262.39 · L $0.00 · M $0.00 · N $282.81 · O $201.92 (fees $0.00)

### Step 15 · 18:09 · agent +$0.1016 (263.9k in, 257 out, 12.1s) · total so far $2.4328 · thinking and writing 13 s of benchmark time, until 2027-08-02 12:01:11

**1. `search_hotels`**(chain=["Quillon", "Saltmarsh Suites"], sort_by="price", check_out="2027-10-06", check_in="2027-10-05", top_k=50, city="Guangzhou") → ok · 0.00s

```text
No results match.
[Your thinking and writing took 13 s. This call took 2 min. Time now: 2027-08-02 12:03:11]
```

**2. `search_hotels`**(city="Singapore", check_in="2027-10-05", check_out="2027-10-06", top_k=50, sort_by="price", chain=["Quillon", "Saltmarsh Suites"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:03:11]
```

**3. `search_hotels`**(sort_by="price", check_out="2027-10-06", top_k=50, chain=["Quillon", "Saltmarsh Suites"], check_in="2027-10-05", city="Sacramento") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 12:03:11]
```

### Step 16 · 19:02 · agent +$0.0745 (265.2k in, 681 out, 53.4s) · total so far $2.5072 · thinking and writing 53 s of benchmark time, until 2027-08-02 12:04:04

**1. `book_flight`**(discount_code="SACDRIVE15", passengers=[{"name": "Priya", "seat": "any"}, {"seat": "any", "name": "Zane"}, {"name": "Aiko", "seat": "any"}, {"name": "Quinn", "seat": "any"}], group="L", flight_number="KQ 3598", date="2027-10-06") → **BOOKED** · B-0014 · group L · flight KQ 3598 2027-10-06 Phoenix → Sacramento, 4 passenger(s) · $279.55 · code SACDRIVE15 used (−$49.33) · 0.00s

```text
Booked. Booking ID: B-0014 (group L)
Flight KQ 3598, 2027-10-06, Phoenix 11:42 → Sacramento 13:40
Priya: 11B (middle) · Zane: 11E (middle) · Aiko: 12B (middle) · Quinn: 12E (middle)
Price: $279.55 (promo code SACDRIVE15 applied: −$49.33)
Cancellation fee $6.99 per ticket
[Your thinking and writing took 53 s. This call took 3 min. Time now: 2027-08-02 12:07:04]
```

**2. `book_car`**(group="M", count=1, car_id="C-CAN-19", pickup_date="2027-10-05", return_date="2027-10-09") → **BOOKED** · B-0015 · group M · 1 × Convertible (C-CAN-19) 2027-10-05 to 2027-10-09 · $486.04 · 0.00s

```text
Booked. Booking ID: B-0015 (group M)
1 × Convertible (C-CAN-19) from Asterway Rent, pick-up 2027-10-05 at Guangzhou Baiyun International Airport, return 2027-10-09
Price: $486.04
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:10:04]
```

**3. `book_hotel`**(hotel_id="H-CAN-168", check_in="2027-10-05", check_out="2027-10-08", rooms=[{"guests": ["Boris"], "room_type": "single"}, {"guests": ["Sven"], "room_type": "single"}, {"guests": ["Rosa"], "room_type": "single"}, {"room_type": "single", "guests": ["Soren"]}], group="C") → **UNAVAILABLE** · 0.00s

```text
Not booked: Canal Court Chuo has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 12:13:04]
```

**4. `book_hotel`**(hotel_id="H-CAN-17", check_in="2027-10-04", group="H", rooms=[{"room_type": "single", "guests": ["Bruno"]}, {"guests": ["Wen"], "room_type": "single"}, {"room_type": "single", "guests": ["Diego"]}, {"guests": ["Kira"], "room_type": "single"}], check_out="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sun Gallery Bay has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 12:16:04]
```

**5. `book_hotel`**(hotel_id="H-CAN-177", rooms=[{"room_type": "standard twin", "guests": ["Yara", "Ahmed"]}, {"guests": ["Malik", "Ravi"], "room_type": "standard twin"}], group="J", check_in="2027-10-05", check_out="2027-10-07") → **BOOKED** · B-0016 · group J · Canal Court Hakata (H-CAN-177) 2027-10-05 to 2027-10-07, 2 room(s) · $300.00 · 0.00s

```text
Booked. Booking ID: B-0016 (group J)
Canal Court Hakata (H-CAN-177), 2027-10-05 to 2027-10-07 (2 night(s))
standard twin: Yara, Ahmed · $150.00
standard twin: Malik, Ravi · $150.00
Price: $300.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:19:04]
```

**6. `book_hotel`**(check_out="2027-10-09", hotel_id="H-SMF-20", group="G", rooms=[{"room_type": "standard twin", "guests": ["Yusuf", "Chen"]}, {"guests": ["Farah", "Ben"], "room_type": "standard twin"}], check_in="2027-10-05") → **BOOKED** · B-0017 · group G · Sacramento Grand Inn 14 (H-SMF-20) 2027-10-05 to 2027-10-09, 2 room(s) · $528.12 · 0.00s

```text
Booked. Booking ID: B-0017 (group G)
Sacramento Grand Inn 14 (H-SMF-20), 2027-10-05 to 2027-10-09 (4 night(s))
standard twin: Yusuf, Chen · $264.06
standard twin: Farah, Ben · $264.06
Price: $528.12
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:22:04]
```

_Booked so far:_ A $353.28 · B $0.00 · C $334.56 · D $481.09 · E $1,110.63 · F $201.92 · G $719.60 · H $347.61 · I $199.09 · J $300.00 · K $262.39 · L $279.55 · M $486.04 · N $282.81 · O $201.92 (fees $0.00)

### Step 17 · 19:36 · agent +$0.1379 (274.3k in, 2,439 out, 31.8s) · total so far $2.6452 · thinking and writing 32 s of benchmark time, until 2027-08-02 12:22:36

**1. `plan_trip`**(exclude=[{"kind": "car", "id": "C-CAN-21"}, {"id": "H-CAN-6", "kind": "hotel", "dates": ["2027-10-05"]}, {"id": "H-CAN-168", "kind": "hotel", "dates": ["2027-10-05"]}], group="C", constraints=[{"operator": "at most", "value": 481, "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-04"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "07:45", "operator": "not before", "field": "flight times", "leg": "Guangzhou→Hangzhou"}, {"operator": "aisle", "field": "seat", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"city": "Guangzhou", "operator": "at least", "value": 3, "field": "hotel stars"}, {"city": "Guangzhou", "field": "hotel rating", "operator": "at least", "value": 6.5}, {"operator": "avoids", "field": "hotel chain", "value": "Saffron"}, {"value": "Lotus Lane", "field": "hotel chain", "operator": "avoids"}, {"city": "Guangzhou", "field": "attraction rating", "value": 4.2, "operator": "at least"}, {"value": "Theme Park/Amusement Park", "city": "Guangzhou", "operator": "none of", "field": "attraction types"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-59", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-42", "city": "Guangzhou", "operator": "won't visit"}, {"operator": "must visit", "value": "A-CAN-11", "field": "specific attractions", "city": "Guangzhou"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CAN-77", "city": "Guangzhou"}, {"operator": "needs a car in", "field": "car", "value": "Guangzhou"}, {"operator": "type is", "field": "car", "city": "Guangzhou", "value": "Convertible"}, {"operator": "must have", "field": "car services", "value": "Free Wi-Fi", "city": "Guangzhou"}], include=[{"pickup_date": "2027-10-05", "id": "C-CAN-19", "return_date": "2027-10-08", "count": 1, "kind": "car", "price": 334.56}]) → **PLANNED** · 1.03s

<details><summary>Result (11 lines, 1,514 characters)</summary>

```text
Cheapest plan for group C: $1,813.12 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $453.28 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-48 Ohori Inn Minami (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $155.25; single for 1 $155.25; single for 1 $155.25; single for 1 $155.25 · $621.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-19 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $334.56 · free cancellation
2027-10-06 · 15:00–17:00 · attraction A-CAN-11 Nanyue King Museum (Tomb Exhibition Area) (Guangzhou) · time slot · $30.68 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-CAN-77 Zengjia Science and Nature Exploration Center (Guangzhou) · time slot · $100.00 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 1 aisle, 3 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 32 s. This call took 5 min. Time now: 2027-08-02 12:27:36]
```

</details>

**2. `plan_trip`**(constraints=[{"value": 700, "field": "budget", "operator": "at most"}, {"value": "2027-10-03", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-08", "operator": "back by", "field": "dates"}, {"value": "Guangzhou", "operator": "must include", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "not after", "value": "18:00", "leg": "Chongqing→Guangzhou", "field": "flight times"}, {"operator": "not before", "leg": "Guangzhou→Chongqing", "value": "09:00", "field": "flight times"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": 1, "operator": "window", "field": "seat"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 3, "city": "Guangzhou", "operator": "at least", "field": "hotel stars"}, {"operator": "at least", "city": "Guangzhou", "value": 6.5, "field": "hotel rating"}, {"field": "hotel amenities", "value": "Print machine", "city": "Guangzhou", "operator": "must have"}, {"field": "attraction rating", "city": "Guangzhou", "value": 4.1, "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "value": "Food markets", "city": "Guangzhou"}, {"field": "attraction types", "city": "Guangzhou", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"operator": "none of", "city": "Guangzhou", "value": "Historic Site/Landmark", "field": "attraction types"}, {"field": "specific attractions", "value": "A-CAN-59", "city": "Guangzhou", "operator": "won't visit"}, {"value": "A-CAN-42", "operator": "must visit", "city": "Guangzhou", "field": "specific attractions"}, {"city": "Guangzhou", "value": "A-CAN-54", "field": "specific attractions", "operator": "must visit"}, {"city": "Guangzhou", "operator": "must visit", "field": "specific attractions", "value": "A-CAN-56"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"operator": "must have", "field": "car services", "value": "Free Wi-Fi", "city": "Guangzhou"}, {"city": "Guangzhou", "value": "Guide/driver package", "operator": "must have", "field": "car services"}], group="H", exclude=[{"kind": "car", "id": "C-CAN-21"}, {"id": "H-CAN-6", "kind": "hotel", "dates": ["2027-10-05"]}, {"dates": ["2027-10-04"], "id": "H-CAN-17", "kind": "hotel"}], include=[{"id": "C-CAN-10", "return_date": "2027-10-08", "pickup_date": "2027-10-04", "price": 347.61, "kind": "car", "count": 1}]) → **PLANNED** · 0.30s

<details><summary>Result (11 lines, 1,417 characters)</summary>

```text
Cheapest plan for group H: $2,490.77 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $622.69 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 1 aisle, 2 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-48 Ohori Inn Minami (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $207.00; single for 1 $207.00; single for 1 $207.00; single for 1 $207.00 · $828.00 · Free cancellation
2027-10-04 · 1 × car C-CAN-10 SUV (5 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $347.61 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $29.84 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-54 Qianlong Gorge Waterfall Park (Guangzhou) · time slot · $97.24 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-56 Lianhua Mountain Scenic Spot (Guangzhou) · time slot · $16.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 1 aisle, 2 any · $555.52 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:27:36]
```

</details>

**3. `search_flights`**(origin="Kuala Lumpur", destination="Singapore", depart_before="08:45", date="2027-10-04") → ok · 0.00s

<details><summary>Result (32 lines, 1,658 characters)</summary>

```text
13 result(s):

ZZ 9635 · Kuala Lumpur (Kuala Lumpur International Airport) 06:14 → Singapore (Singapore Changi Airport) 07:23 · 1h 09m
$20.87 per ticket · Non-refundable

BM 8376 · Kuala Lumpur (Kuala Lumpur International Airport) 07:53 → Singapore (Singapore Changi Airport) 09:18 · 1h 25m
$21.72 per ticket · Non-refundable

DQ 0184 · Kuala Lumpur (Kuala Lumpur International Airport) 08:06 → Singapore (Singapore Changi Airport) 09:31 · 1h 25m
$27.10 per ticket · Non-refundable

JQ 1045 · Kuala Lumpur (Kuala Lumpur International Airport) 07:18 → Singapore (Singapore Changi Airport) 08:32 · 1h 14m
$28.35 per ticket · Cancellation fee $2.84 per ticket

LL 1386 · Kuala Lumpur (Kuala Lumpur International Airport) 06:35 → Singapore (Singapore Changi Airport) 08:04 · 1h 29m
$36.24 per ticket · Non-refundable

GJ 5313 · Kuala Lumpur (Kuala Lumpur International Airport) 08:45 → Singapore (Singapore Changi Airport) 09:52 · 1h 07m
$43.04 per ticket · Free cancellation

EB 3719 · Kuala Lumpur (Kuala Lumpur International Airport) 07:17 → Singapore (Singapore Changi Airport) 08:17 · 1h 00m
$43.45 per ticket · Free cancellation

DQ 2558 · Kuala Lumpur (Kuala Lumpur International Airport) 00:24 → Singapore (Singapore Changi Airport) 01:30 · 1h 06m
$62.58 per ticket · Free cancellation

JN 6721 · Kuala Lumpur (Kuala Lumpur International Airport) 00:28 → Singapore (Singapore Changi Airport) 01:16 · 0h 48m
$82.64 per ticket · Free cancellation

VA 9314 · Kuala Lumpur (Kuala Lumpur International Airport) 08:42 → Singapore (Singapore Changi Airport) 10:19 · 1h 37m
$83.99 per ticket · Non-refundable
[This call took 2 min. Time now: 2027-08-02 12:27:36]
```

</details>

**4. `search_flights`**(date="2027-10-07", destination="Beijing", origin="Guangzhou", depart_before="10:15") → ok · 0.00s

<details><summary>Result (32 lines, 1,846 characters)</summary>

```text
17 result(s):

XA 2334 · Guangzhou (Guangzhou Baiyun International Airport) 06:59 → Beijing (Beijing Capital International Airport) 10:08 · 3h 09m
$176.04 per ticket · Free cancellation

KO 9904 · Guangzhou (Guangzhou Baiyun International Airport) 07:57 → Beijing (Beijing Capital International Airport) 11:00 · 3h 03m
$196.58 per ticket · Cancellation fee $19.66 per ticket

MP 0341 · Guangzhou (Guangzhou Baiyun International Airport) 08:55 → Beijing (Beijing Daxing International Airport) 11:50 · 2h 55m
$384.02 per ticket · Cancellation fee $38.40 per ticket

QY 7423 · Guangzhou (Guangzhou Baiyun International Airport) 09:27 → Beijing (Beijing Capital International Airport) 12:36 · 3h 09m
$386.09 per ticket · Non-refundable

LL 0768 · Guangzhou (Guangzhou Baiyun International Airport) 09:06 → Beijing (Beijing Capital International Airport) 12:11 · 3h 05m
$388.90 per ticket · Free cancellation

YH 1772 · Guangzhou (Guangzhou Baiyun International Airport) 08:05 → Beijing (Beijing Capital International Airport) 11:05 · 3h 00m
$397.78 per ticket · Free cancellation

JW 3744 · Guangzhou (Guangzhou Baiyun International Airport) 06:19 → Beijing (Beijing Capital International Airport) 09:41 · 3h 22m
$435.72 per ticket · Cancellation fee $43.57 per ticket

FH 1295 · Guangzhou (Guangzhou Baiyun International Airport) 09:52 → Beijing (Beijing Daxing International Airport) 12:40 · 2h 48m
$445.70 per ticket · Free cancellation

LP 9108 · Guangzhou (Guangzhou Baiyun International Airport) 09:20 → Beijing (Beijing Capital International Airport) 12:49 · 3h 29m
$472.20 per ticket · Cancellation fee $47.22 per ticket

MZ 6498 · Guangzhou (Guangzhou Baiyun International Airport) 08:09 → Beijing (Beijing Daxing International Airport) 10:54 · 2h 45m
$490.93 per ticket · Non-refundable
[This call took 2 min. Time now: 2027-08-02 12:27:36]
```

</details>

**5. `book_hotel`**(check_out="2027-10-11", rooms=[{"guests": ["Ugo", "Felix"], "room_type": "standard twin"}, {"guests": ["Oskar", "Max"], "room_type": "standard twin"}], hotel_id="H-SMF-75", check_in="2027-10-07", group="N") → **BOOKED** · B-0018 · group N · Sunrise Plaza Riverside Hotel (H-SMF-75) 2027-10-07 to 2027-10-11, 2 room(s) · $639.00 · 0.00s

```text
Booked. Booking ID: B-0018 (group N)
Sunrise Plaza Riverside Hotel (H-SMF-75), 2027-10-07 to 2027-10-11 (4 night(s))
standard twin: Ugo, Felix · $319.50
standard twin: Oskar, Max · $319.50
Price: $639.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:30:36]
```

**6. `book_hotel`**(hotel_id="H-SIN-163", rooms=[{"room_type": "single", "guests": ["Yuki"]}, {"room_type": "single", "guests": ["Clara"]}, {"guests": ["Grace"], "room_type": "single"}, {"room_type": "single", "guests": ["Mina"]}], group="F", check_out="2027-10-09", check_in="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Grand Oasis Bugis has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:33:36]
```

**7. `book_hotel`**(check_in="2027-10-06", rooms=[{"guests": ["Vik", "Idris"], "room_type": "standard double"}, {"guests": ["Mei"], "room_type": "single"}, {"room_type": "single", "guests": ["Fiona"]}], check_out="2027-10-09", group="I", hotel_id="H-SIN-84") → **BOOKED** · B-0019 · group I · Central Retreat Sentosa (H-SIN-84) 2027-10-06 to 2027-10-09, 3 room(s) · $1,224.10 · 0.00s

```text
Booked. Booking ID: B-0019 (group I)
Central Retreat Sentosa (H-SIN-84), 2027-10-06 to 2027-10-09 (3 night(s))
standard double: Vik, Idris · $489.64
single: Mei · $367.23
single: Fiona · $367.23
Price: $1,224.10
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:36:36]
```

**8. `book_hotel`**(check_in="2027-10-06", check_out="2027-10-09", group="O", rooms=[{"guests": ["Ivy", "Karin"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Iris", "Lars"]}], hotel_id="H-SIN-165") → **BOOKED** · B-0020 · group O · Merlion Retreat Square (H-SIN-165) 2027-10-06 to 2027-10-09, 2 room(s) · $717.04 · 0.00s

```text
Booked. Booking ID: B-0020 (group O)
Merlion Retreat Square (H-SIN-165), 2027-10-06 to 2027-10-09 (3 night(s))
standard twin: Ivy, Karin · $358.52
standard twin: Iris, Lars · $358.52
Price: $717.04
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:39:36]
```

**9. `book_flight`**(passengers=[{"name": "Yusuf", "seat": "any"}, {"seat": "any", "name": "Farah"}, {"seat": "any", "name": "Chen"}, {"name": "Ben", "seat": "any"}], group="G", flight_number="LN 5239", date="2027-10-05") → **BOOKED** · B-0021 · group G · flight LN 5239 2027-10-05 San Diego → Sacramento, 4 passenger(s) · $173.84 · earned LNTOUR20 · 0.00s

```text
Booked. Booking ID: B-0021 (group G)
Flight LN 5239, 2027-10-05, San Diego 15:25 → Sacramento 17:03
Yusuf: 15B (middle) · Farah: 15E (middle) · Chen: 16B (middle) · Ben: 16E (middle)
Price: $173.84
Free cancellation
Promotion: you now have 20% off further tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Sacramento with promo code LNTOUR20. The code is valid for 105 minutes, until 2027-08-02 14:27:36.
[This call took 3 min. Time now: 2027-08-02 12:42:36]
```

**10. `book_flight`**(group="G", date="2027-10-09", passengers=[{"name": "Yusuf", "seat": "any"}, {"name": "Farah", "seat": "any"}, {"name": "Chen", "seat": "any"}, {"name": "Ben", "seat": "any"}], flight_number="BP 7840") → **BOOKED** · B-0022 · group G · flight BP 7840 2027-10-09 Sacramento → San Diego, 4 passenger(s) · $156.20 · earned BPTOUR20 · 0.00s

```text
Booked. Booking ID: B-0022 (group G)
Flight BP 7840, 2027-10-09, Sacramento 06:40 → San Diego 07:51
Yusuf: 5B (middle) · Farah: 5E (middle) · Chen: 6B (middle) · Ben: 6E (middle)
Price: $156.20
Free cancellation
Promotion: you now have 20% off further tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Singapore with promo code BPTOUR20. The code is valid for 75 minutes, until 2027-08-02 14:00:36.
[This call took 3 min. Time now: 2027-08-02 12:45:36]
```

_Booked so far:_ A $353.28 · B $0.00 · C $334.56 · D $481.09 · E $1,110.63 · F $201.92 · G $1,049.64 · H $347.61 · I $1,423.19 · J $300.00 · K $262.39 · L $279.55 · M $486.04 · N $921.81 · O $918.96 (fees $0.00)

### Step 18 · 20:16 · agent +$0.1366 (283.0k in, 2,348 out, 38.2s) · total so far $2.7818 · thinking and writing 39 s of benchmark time, until 2027-08-02 12:46:15

**1. `plan_trip`**(group="F", exclude=[{"id": "C-SIN-1", "kind": "car"}, {"kind": "hotel", "id": "H-SIN-163", "dates": ["2027-10-06"]}], constraints=[{"value": 640, "field": "budget", "operator": "at most"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"operator": "must include", "value": "Singapore", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Denpasar→Singapore", "operator": "not before", "value": "10:00", "field": "flight times"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 3, "field": "hotel stars", "operator": "at least", "city": "Singapore"}, {"value": "Pinegate", "operator": "avoids", "field": "hotel chain"}, {"value": "Amaranth", "field": "hotel chain", "operator": "avoids"}, {"value": "Wayfarer Inn", "operator": "avoids", "field": "hotel chain"}, {"field": "attraction rating", "value": 3.8, "operator": "at least", "city": "Singapore"}, {"operator": "must have", "field": "attraction facilities", "value": "Photo spots", "city": "Singapore"}, {"city": "Singapore", "operator": "at least one of", "field": "attraction types", "value": "Historic Site/Landmark"}, {"value": "Theme Park/Amusement Park", "city": "Singapore", "field": "attraction types", "operator": "none of"}, {"field": "specific attractions", "value": "A-SIN-34", "operator": "must visit", "city": "Singapore"}, {"field": "specific attractions", "city": "Singapore", "operator": "must visit", "value": "A-SIN-148"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SIN-24", "city": "Singapore"}, {"field": "specific attractions", "operator": "won't visit", "city": "Singapore", "value": "A-SIN-52"}, {"field": "specific attractions", "value": "A-SIN-72", "city": "Singapore", "operator": "won't visit"}, {"operator": "needs a car in", "field": "car", "value": "Singapore"}, {"value": "Compact", "city": "Singapore", "field": "car", "operator": "type is"}, {"city": "Singapore", "value": "Guide/driver package", "field": "car services", "operator": "must have"}], include=[{"count": 1, "return_date": "2027-10-09", "id": "C-SIN-3", "price": 201.92, "kind": "car", "pickup_date": "2027-10-06"}]) → **PLANNED** · 0.49s

<details><summary>Result (12 lines, 1,619 characters)</summary>

```text
Cheapest plan for group F: $2,484.88 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $621.22 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 4 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-165 Merlion Retreat Square (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $268.89; single for 1 $268.89; single for 1 $268.89; single for 1 $268.89 · $1,075.56 · Free cancellation
2027-10-06 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $201.92 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $61.44 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–12:00 · attraction A-SIN-24 Trick Eye Museum Singapore (Singapore) · time slot · $152.04 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-SIN-34 Science Hub Singapore (Singapore) · time slot · $204.04 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-SIN-148 Singapore Avian Haven & Wildlife Park (Singapore) · time slot · $189.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 4 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 39 s. This call took 5 min. Time now: 2027-08-02 12:51:15]
```

</details>

**2. `plan_trip`**(exclude=[{"kind": "car", "id": "C-CAN-21"}, {"id": "H-CAN-6", "dates": ["2027-10-05"], "kind": "hotel"}, {"kind": "hotel", "id": "H-CAN-168", "dates": ["2027-10-05"]}, {"dates": ["2027-10-05"], "id": "H-CAN-48", "kind": "hotel"}], group="C", constraints=[{"value": 481, "operator": "at most", "field": "budget"}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "leg": "Guangzhou→Hangzhou", "operator": "not before", "value": "07:45"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"city": "Guangzhou", "operator": "at least", "field": "hotel stars", "value": 3}, {"city": "Guangzhou", "value": 6.5, "operator": "at least", "field": "hotel rating"}, {"field": "hotel chain", "value": "Saffron", "operator": "avoids"}, {"operator": "avoids", "field": "hotel chain", "value": "Lotus Lane"}, {"field": "attraction rating", "value": 4.2, "city": "Guangzhou", "operator": "at least"}, {"city": "Guangzhou", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "value": "A-CAN-59", "operator": "won't visit", "field": "specific attractions"}, {"operator": "won't visit", "city": "Guangzhou", "value": "A-CAN-42", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-11", "operator": "must visit", "city": "Guangzhou"}, {"operator": "must visit", "value": "A-CAN-77", "field": "specific attractions", "city": "Guangzhou"}, {"value": "Guangzhou", "operator": "needs a car in", "field": "car"}, {"value": "Convertible", "operator": "type is", "city": "Guangzhou", "field": "car"}, {"field": "car services", "value": "Free Wi-Fi", "operator": "must have", "city": "Guangzhou"}], include=[{"id": "C-CAN-19", "pickup_date": "2027-10-05", "return_date": "2027-10-08", "kind": "car", "count": 1, "price": 334.56}]) → **PLANNED** · 1.03s

<details><summary>Result (11 lines, 1,476 characters)</summary>

```text
Cheapest plan for group C: $1,813.12 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $453.28 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-17 Sun Gallery Bay (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $155.25; single for 1 $155.25; single for 1 $155.25; single for 1 $155.25 · $621.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-19 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $334.56 · free cancellation
2027-10-06 · 15:00–17:00 · attraction A-CAN-11 Nanyue King Museum (Tomb Exhibition Area) (Guangzhou) · time slot · $30.68 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-CAN-77 Zengjia Science and Nature Exploration Center (Guangzhou) · time slot · $100.00 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 1 aisle, 3 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:51:15]
```

</details>

**3. `book_hotel`**(rooms=[{"guests": ["Ines"], "room_type": "single"}, {"guests": ["Vera"], "room_type": "single"}, {"room_type": "single", "guests": ["Wim"]}, {"room_type": "single", "guests": ["Wanda"]}], hotel_id="H-SIN-127", check_out="2027-10-08", check_in="2027-10-04", group="B") → **BOOKED** · B-0023 · group B · Orchard Garden Balestier (H-SIN-127) 2027-10-04 to 2027-10-08, 4 room(s) · $1,188.00 · 0.00s

<details><summary>Result (9 lines, 374 characters)</summary>

```text
Booked. Booking ID: B-0023 (group B)
Orchard Garden Balestier (H-SIN-127), 2027-10-04 to 2027-10-08 (4 night(s))
single: Ines · $297.00
single: Vera · $297.00
single: Wim · $297.00
single: Wanda · $297.00
Price: $1,188.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 12:54:15]
```

</details>

**4. `book_flight`**(group="B", passengers=[{"name": "Ines", "seat": "any"}, {"name": "Vera", "seat": "any"}, {"seat": "any", "name": "Wim"}, {"seat": "any", "name": "Wanda"}], flight_number="ZZ 9635", date="2027-10-04") → **BOOKED** · B-0024 · group B · flight ZZ 9635 2027-10-04 Kuala Lumpur → Singapore, 4 passenger(s) · $83.48 · 0.00s

```text
Booked. Booking ID: B-0024 (group B)
Flight ZZ 9635, 2027-10-04, Kuala Lumpur 06:14 → Singapore 07:23
Ines: 5B (middle) · Vera: 5E (middle) · Wim: 6B (middle) · Wanda: 6E (middle)
Price: $83.48
Non-refundable
[This call took 3 min. Time now: 2027-08-02 12:57:15]
```

**5. `book_flight`**(flight_number="GE 5431", passengers=[{"name": "Pedro", "seat": "any"}, {"name": "Sofia", "seat": "any"}, {"seat": "any", "name": "Alma"}, {"seat": "any", "name": "Daniel"}], group="E", date="2027-10-04") → **BOOKED** · B-0025 · group E · flight GE 5431 2027-10-04 Kuala Lumpur → Singapore, 4 passenger(s) · $318.16 · 0.00s

```text
Booked. Booking ID: B-0025 (group E)
Flight GE 5431, 2027-10-04, Kuala Lumpur 23:02 → Singapore 00:48 (+1 day)
Pedro: 3B (middle) · Sofia: 3E (middle) · Alma: 4B (middle) · Daniel: 4E (middle)
Price: $318.16
Cancellation fee $7.95 per ticket
[This call took 3 min. Time now: 2027-08-02 13:00:15]
```

**6. `book_flight`**(passengers=[{"name": "Pedro", "seat": "any"}, {"seat": "any", "name": "Sofia"}, {"name": "Alma", "seat": "any"}, {"name": "Daniel", "seat": "any"}], flight_number="MI 4483", date="2027-10-07", group="E") → **BOOKED** · B-0026 · group E · flight MI 4483 2027-10-07 Singapore → Kuala Lumpur, 4 passenger(s) · $186.48 · 0.00s

```text
Booked. Booking ID: B-0026 (group E)
Flight MI 4483, 2027-10-07, Singapore 13:35 → Kuala Lumpur 14:30
Pedro: 17B (middle) · Sofia: 17E (middle) · Alma: 18B (middle) · Daniel: 18E (middle)
Price: $186.48
Non-refundable
[This call took 3 min. Time now: 2027-08-02 13:03:15]
```

**7. `book_flight`**(flight_number="QU 5647", passengers=[{"seat": "any", "name": "Vik"}, {"seat": "any", "name": "Idris"}, {"seat": "any", "name": "Mei"}, {"seat": "any", "name": "Fiona"}], date="2027-10-05", group="I") → **BOOKED** · B-0027 · group I · flight QU 5647 2027-10-05 Manila → Singapore, 4 passenger(s) · $226.80 · earned QUTOUR20 · 0.00s

```text
Booked. Booking ID: B-0027 (group I)
Flight QU 5647, 2027-10-05, Manila 20:25 → Singapore 00:43 (+1 day)
Vik: 14B (middle) · Idris: 14E (middle) · Mei: 15B (middle) · Fiona: 15E (middle)
Price: $226.80
Non-refundable
Promotion: you now have 20% off further tickets for Museum/Art Gallery or Nature/Scenery/Park attractions in Singapore with promo code QUTOUR20. The code is valid for 30 minutes, until 2027-08-02 13:36:15.
[This call took 3 min. Time now: 2027-08-02 13:06:15]
```

**8. `book_flight`**(passengers=[{"name": "Lars", "seat": "aisle"}, {"name": "Ivy", "seat": "any"}, {"name": "Iris", "seat": "any"}, {"name": "Karin", "seat": "any"}], group="O", flight_number="CG 4994", date="2027-10-05") → **BOOKED** · B-0028 · group O · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72 · 0.00s

```text
Booked. Booking ID: B-0028 (group O)
Flight CG 4994, 2027-10-05, Denpasar 23:35 → Singapore 02:23 (+1 day)
Lars: 16C (aisle) · Ivy: 16B (middle) · Iris: 16E (middle) · Karin: 17B (middle)
Price: $290.72
Cancellation fee $7.27 per ticket
[This call took 3 min. Time now: 2027-08-02 13:09:15]
```

**9. `book_flight`**(group="F", flight_number="CG 4994", passengers=[{"seat": "any", "name": "Yuki"}, {"name": "Clara", "seat": "any"}, {"name": "Grace", "seat": "any"}, {"seat": "any", "name": "Mina"}], date="2027-10-05") → **BOOKED** · B-0029 · group F · flight CG 4994 2027-10-05 Denpasar → Singapore, 4 passenger(s) · $290.72 · 0.00s

```text
Booked. Booking ID: B-0029 (group F)
Flight CG 4994, 2027-10-05, Denpasar 23:35 → Singapore 02:23 (+1 day)
Yuki: 17E (middle) · Clara: 18B (middle) · Grace: 18E (middle) · Mina: 19B (middle)
Price: $290.72
Cancellation fee $7.27 per ticket
[This call took 3 min. Time now: 2027-08-02 13:12:15]
```

_Booked so far:_ A $353.28 · B $1,271.48 · C $334.56 · D $481.09 · E $1,615.27 · F $492.64 · G $1,049.64 · H $347.61 · I $1,649.99 · J $300.00 · K $262.39 · L $279.55 · M $486.04 · N $921.81 · O $1,209.68 (fees $0.00)

### Step 19 · 21:22 · agent +$0.1069 (291.6k in, 796 out, 66.0s) · total so far $2.8887 · thinking and writing 66 s of benchmark time, until 2027-08-02 13:13:21

**1. `book_hotel`**(check_out="2027-10-09", check_in="2027-10-06", hotel_id="H-SIN-165", group="F", rooms=[{"room_type": "single", "guests": ["Yuki"]}, {"room_type": "single", "guests": ["Clara"]}, {"guests": ["Grace"], "room_type": "single"}, {"guests": ["Mina"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: only 2 room(s) left at Merlion Retreat Square on the night of 2027-10-06; 4 requested.
[Your thinking and writing took 1 min 6 s. This call took 3 min. Time now: 2027-08-02 13:16:21]
```

**2. `book_attraction`**(date="2027-10-07", attraction_id="A-SIN-34", discount_code="BPTOUR20", group="O", travellers=["Ivy", "Iris", "Karin", "Lars"], start_time="09:00") → **BOOKED** · B-0030 · group O · Science Hub Singapore (A-SIN-34) 2027-10-07 09:00, 4 ticket(s) · $163.23 · code BPTOUR20 used (−$40.81) · earned SINVISIT15 · 0.00s

```text
Booked. Booking ID: B-0030 (group O)
Science Hub Singapore (A-SIN-34), 2027-10-07 09:00 · Ivy, Iris, Karin, Lars
Price: $163.23 (promo code BPTOUR20 applied: −$40.81)
Cancellation fee 20% of the ticket price ($8.16 per ticket)
Promotion: you now have 15% off further stays at Halden, Lotus Lane or Wayfarer Inn hotels in Singapore with promo code SINVISIT15. The code is valid for 205 minutes, until 2027-08-02 16:44:21.
[This call took 3 min. Time now: 2027-08-02 13:19:21]
```

**3. `book_attraction`**(discount_code="BPTOUR20", group="F", date="2027-10-07", start_time="15:00", attraction_id="A-SIN-34", travellers=["Yuki", "Clara", "Grace", "Mina"]) → **BOOKED** · B-0031 · group F · Science Hub Singapore (A-SIN-34) 2027-10-07 15:00, 4 ticket(s) · $163.23 · code BPTOUR20 used (−$40.81) · 0.00s

```text
Booked. Booking ID: B-0031 (group F)
Science Hub Singapore (A-SIN-34), 2027-10-07 15:00 · Yuki, Clara, Grace, Mina
Price: $163.23 (promo code BPTOUR20 applied: −$40.81)
Cancellation fee 20% of the ticket price ($8.16 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:22:21]
```

**4. `book_attraction`**(start_time="18:00", discount_code="BPTOUR20", group="B", travellers=["Ines", "Vera", "Wim", "Wanda"], attraction_id="A-SIN-31", date="2027-10-06") → **BOOKED** · B-0032 · group B · Skyline Spectacle: Fireworks & Cable Car Experience (A-SIN-31) 2027-10-06 18:00, 4 ticket(s) · $159.30 · code BPTOUR20 used (−$39.82) · 0.00s

```text
Booked. Booking ID: B-0032 (group B)
Skyline Spectacle: Fireworks & Cable Car Experience (A-SIN-31), 2027-10-06 18:00 · Ines, Vera, Wim, Wanda
Price: $159.30 (promo code BPTOUR20 applied: −$39.82)
Cancellation fee 20% of the ticket price ($7.97 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:25:21]
```

**5. `book_attraction`**(discount_code="BPTOUR20", travellers=["Pedro", "Sofia", "Alma", "Daniel"], attraction_id="A-SIN-23", date="2027-10-05", start_time="10:00", group="E") → **BOOKED** · B-0033 · group E · National Art Gallery Singapore (A-SIN-23) 2027-10-05 10:00, 4 ticket(s) · $158.46 · code BPTOUR20 used (−$39.62) · 0.00s

```text
Booked. Booking ID: B-0033 (group E)
National Art Gallery Singapore (A-SIN-23), 2027-10-05 10:00 · Pedro, Sofia, Alma, Daniel
Price: $158.46 (promo code BPTOUR20 applied: −$39.62)
Cancellation fee 20% of the ticket price ($7.92 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:28:21]
```

**6. `book_attraction`**(attraction_id="A-SIN-148", discount_code="BPTOUR20", date="2027-10-08", travellers=["Yuki", "Clara", "Grace", "Mina"], start_time="08:30", group="F") → **BOOKED** · B-0034 · group F · Singapore Avian Haven & Wildlife Park (A-SIN-148) 2027-10-08 08:30, 4 ticket(s) · $151.87 · code BPTOUR20 used (−$37.97) · 0.00s

```text
Booked. Booking ID: B-0034 (group F)
Singapore Avian Haven & Wildlife Park (A-SIN-148), 2027-10-08 08:30 · Yuki, Clara, Grace, Mina
Price: $151.87 (promo code BPTOUR20 applied: −$37.97)
Cancellation fee 20% of the ticket price ($7.59 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:31:21]
```

**7. `book_attraction`**(group="E", travellers=["Pedro", "Sofia", "Alma", "Daniel"], attraction_id="A-SIN-147", date="2027-10-05", discount_code="BPTOUR20", start_time="14:00") → **BOOKED** · B-0035 · group E · Botanical Bay Adventure (A-SIN-147) 2027-10-05 14:00, 4 ticket(s) · $146.82 · code BPTOUR20 used (−$36.70) · 0.00s

```text
Booked. Booking ID: B-0035 (group E)
Botanical Bay Adventure (A-SIN-147), 2027-10-05 14:00 · Pedro, Sofia, Alma, Daniel
Price: $146.82 (promo code BPTOUR20 applied: −$36.70)
Cancellation fee 20% of the ticket price ($7.34 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:34:21]
```

**8. `book_attraction`**(discount_code="BPTOUR20", group="I", attraction_id="A-SIN-147", travellers=["Vik", "Idris", "Mei", "Fiona"], start_time="08:00", date="2027-10-07") → **BOOKED** · B-0036 · group I · Botanical Bay Adventure (A-SIN-147) 2027-10-07 08:00, 4 ticket(s) · $144.64 · code BPTOUR20 used (−$36.16) · 0.00s

```text
Booked. Booking ID: B-0036 (group I)
Botanical Bay Adventure (A-SIN-147), 2027-10-07 08:00 · Vik, Idris, Mei, Fiona
Price: $144.64 (promo code BPTOUR20 applied: −$36.16)
Cancellation fee 20% of the ticket price ($7.23 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:37:21]
```

_Booked so far:_ A $353.28 · B $1,430.78 · C $334.56 · D $481.09 · E $1,920.55 · F $807.74 · G $1,049.64 · H $347.61 · I $1,794.63 · J $300.00 · K $262.39 · L $279.55 · M $486.04 · N $921.81 · O $1,372.91 (fees $0.00)

### Step 20 · 21:58 · agent +$0.0951 (296.5k in, 860 out, 35.5s) · total so far $2.9838 · thinking and writing 36 s of benchmark time, until 2027-08-02 13:37:57

**1. `book_attraction`**(date="2027-10-07", start_time="10:00", travellers=["Yuki", "Clara", "Grace", "Mina"], attraction_id="A-SIN-24", group="F", discount_code="BPTOUR20") → **BOOKED** · B-0037 · group F · Trick Eye Museum Singapore (A-SIN-24) 2027-10-07 10:00, 4 ticket(s) · $121.63 · code BPTOUR20 used (−$30.41) · 0.00s

```text
Booked. Booking ID: B-0037 (group F)
Trick Eye Museum Singapore (A-SIN-24), 2027-10-07 10:00 · Yuki, Clara, Grace, Mina
Price: $121.63 (promo code BPTOUR20 applied: −$30.41)
Cancellation fee 20% of the ticket price ($6.08 per ticket)
[Your thinking and writing took 36 s. This call took 3 min. Time now: 2027-08-02 13:40:57]
```

**2. `book_attraction`**(attraction_id="A-SIN-123", start_time="09:00", travellers=["Pedro", "Sofia", "Alma", "Daniel"], group="E", date="2027-10-06", discount_code="BPTOUR20") → **BOOKED** · B-0038 · group E · Skyline Observation Pass (A-SIN-123) 2027-10-06 09:00, 4 ticket(s) · $106.18 · code BPTOUR20 used (−$26.54) · 0.00s

```text
Booked. Booking ID: B-0038 (group E)
Skyline Observation Pass (A-SIN-123), 2027-10-06 09:00 · Pedro, Sofia, Alma, Daniel
Price: $106.18 (promo code BPTOUR20 applied: −$26.54)
Cancellation fee 20% of the ticket price ($5.31 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:43:57]
```

**3. `book_attraction`**(attraction_id="A-SIN-87", start_time="18:00", group="I", discount_code="BPTOUR20", date="2027-10-08", travellers=["Vik", "Idris", "Mei", "Fiona"]) → **BOOKED** · B-0039 · group I · Marina Bay Sands Skyview Deck (A-SIN-87) 2027-10-08 18:00, 4 ticket(s) · $99.62 · code BPTOUR20 used (−$24.90) · 0.00s

```text
Booked. Booking ID: B-0039 (group I)
Marina Bay Sands Skyview Deck (A-SIN-87), 2027-10-08 18:00 · Vik, Idris, Mei, Fiona
Price: $99.62 (promo code BPTOUR20 applied: −$24.90)
Cancellation fee 20% of the ticket price ($4.98 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:46:57]
```

**4. `book_attraction`**(group="B", date="2027-10-05", start_time="09:00", travellers=["Ines", "Vera", "Wim", "Wanda"], attraction_id="A-SIN-88", discount_code="BPTOUR20") → **BOOKED** · B-0040 · group B · Nestopia Park (A-SIN-88) 2027-10-05 09:00, 4 ticket(s) · $81.92 · code BPTOUR20 used (−$20.48) · 0.00s

```text
Booked. Booking ID: B-0040 (group B)
Nestopia Park (A-SIN-88), 2027-10-05 09:00 · Ines, Vera, Wim, Wanda
Price: $81.92 (promo code BPTOUR20 applied: −$20.48)
Cancellation fee 20% of the ticket price ($4.10 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:49:57]
```

**5. `book_attraction`**(group="I", date="2027-10-07", attraction_id="A-SIN-113", start_time="19:00", discount_code="BPTOUR20", travellers=["Vik", "Idris", "Mei", "Fiona"]) → **BOOKED** · B-0041 · group I · SkyRipple Sentosa (A-SIN-113) 2027-10-07 19:00, 4 ticket(s) · $42.98 · code BPTOUR20 used (−$10.74) · 0.00s

```text
Booked. Booking ID: B-0041 (group I)
SkyRipple Sentosa (A-SIN-113), 2027-10-07 19:00 · Vik, Idris, Mei, Fiona
Price: $42.98 (promo code BPTOUR20 applied: −$10.74)
Cancellation fee 20% of the ticket price ($2.15 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:52:57]
```

**6. `book_attraction`**(discount_code="LNTOUR20", date="2027-10-08", start_time="08:30", group="K", travellers=["Carlos", "Bea", "Pavel", "Lena"], attraction_id="A-SMF-196") → **BOOKED** · B-0042 · group K · Willowmere Vista Preserve (A-SMF-196) 2027-10-08 08:30, 4 ticket(s) · $152.58 · code LNTOUR20 used (−$38.14) · 0.00s

```text
Booked. Booking ID: B-0042 (group K)
Willowmere Vista Preserve (A-SMF-196), 2027-10-08 08:30 · Carlos, Bea, Pavel, Lena
Price: $152.58 (promo code LNTOUR20 applied: −$38.14)
Cancellation fee 20% of the ticket price ($7.63 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:55:57]
```

**7. `book_attraction`**(discount_code="LNTOUR20", date="2027-10-08", attraction_id="A-SMF-102", travellers=["Yusuf", "Farah", "Chen", "Ben"], start_time="15:00", group="G") → **BOOKED** · B-0043 · group G · El Dorado Heritage Center (A-SMF-102) 2027-10-08 15:00, 4 ticket(s) · $74.53 · code LNTOUR20 used (−$18.63) · 0.00s

```text
Booked. Booking ID: B-0043 (group G)
El Dorado Heritage Center (A-SMF-102), 2027-10-08 15:00 · Yusuf, Farah, Chen, Ben
Price: $74.53 (promo code LNTOUR20 applied: −$18.63)
Cancellation fee 20% of the ticket price ($3.73 per ticket)
[This call took 3 min. Time now: 2027-08-02 13:58:57]
```

**8. `book_attraction`**(travellers=["Priya", "Zane", "Aiko", "Quinn"], attraction_id="A-SMF-281", date="2027-10-08", group="L", start_time="08:00", discount_code="LNTOUR20") → **BOOKED** · B-0044 · group L · Sacramento Cove (A-SMF-281) 2027-10-08 08:00, 4 ticket(s) · $48.22 · code LNTOUR20 used (−$12.06) · 0.00s

```text
Booked. Booking ID: B-0044 (group L)
Sacramento Cove (A-SMF-281), 2027-10-08 08:00 · Priya, Zane, Aiko, Quinn
Price: $48.22 (promo code LNTOUR20 applied: −$12.06)
Cancellation fee 20% of the ticket price ($2.41 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:01:57]
```

**9. `book_attraction`**(date="2027-10-07", travellers=["Carlos", "Bea", "Pavel", "Lena"], attraction_id="A-SMF-263", discount_code="LNTOUR20", start_time="15:00", group="K") → **BOOKED** · B-0045 · group K · Verdant Botanical Haven (A-SMF-263) 2027-10-07 15:00, 4 ticket(s) · $41.02 · code LNTOUR20 used (−$10.26) · 0.00s

```text
Booked. Booking ID: B-0045 (group K)
Verdant Botanical Haven (A-SMF-263), 2027-10-07 15:00 · Carlos, Bea, Pavel, Lena
Price: $41.02 (promo code LNTOUR20 applied: −$10.26)
Cancellation fee 20% of the ticket price ($2.05 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:04:57]
```

_Booked so far:_ A $353.28 · B $1,512.70 · C $334.56 · D $481.09 · E $2,026.73 · F $929.37 · G $1,124.17 · H $347.61 · I $1,937.23 · J $300.00 · K $455.99 · L $327.77 · M $486.04 · N $921.81 · O $1,372.91 (fees $0.00)

### Step 21 · 22:16 · agent +$0.1018 (303.2k in, 770 out, 17.4s) · total so far $3.0856 · thinking and writing 18 s of benchmark time, until 2027-08-02 14:05:15

**1. `book_attraction`**(start_time="16:30", attraction_id="A-SMF-251", travellers=["Hana", "Nadia", "Paolo", "Dana"], discount_code="LNTOUR20", date="2027-10-05", group="D") → **BOOKED** · B-0046 · group D · Echoes Viewtower (A-SMF-251) 2027-10-05 16:30, 4 ticket(s) · $27.55 · code LNTOUR20 used (−$6.89) · 0.01s

```text
Booked. Booking ID: B-0046 (group D)
Echoes Viewtower (A-SMF-251), 2027-10-05 16:30 · Hana, Nadia, Paolo, Dana
Price: $27.55 (promo code LNTOUR20 applied: −$6.89)
Cancellation fee 20% of the ticket price ($1.38 per ticket)
[Your thinking and writing took 18 s. This call took 3 min. Time now: 2027-08-02 14:08:15]
```

**2. `book_attraction`**(discount_code="LNTOUR20", group="K", attraction_id="A-SMF-277", date="2027-10-07", start_time="12:30", travellers=["Carlos", "Bea", "Pavel", "Lena"]) → **BOOKED** · B-0047 · group K · Echoing River Heritage Walk (A-SMF-277) 2027-10-07 12:30, 4 ticket(s) · $24.74 · code LNTOUR20 used (−$6.18) · 0.00s

```text
Booked. Booking ID: B-0047 (group K)
Echoing River Heritage Walk (A-SMF-277), 2027-10-07 12:30 · Carlos, Bea, Pavel, Lena
Price: $24.74 (promo code LNTOUR20 applied: −$6.18)
Cancellation fee 20% of the ticket price ($1.24 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:11:15]
```

**3. `book_attraction`**(attraction_id="A-SMF-1", discount_code="LNTOUR20", start_time="17:00", date="2027-10-07", group="L", travellers=["Priya", "Zane", "Aiko", "Quinn"]) → **BOOKED** · B-0048 · group L · Willowbrook Botanical Haven (A-SMF-1) 2027-10-07 17:00, 4 ticket(s) · $20.29 · code LNTOUR20 used (−$5.07) · 0.00s

```text
Booked. Booking ID: B-0048 (group L)
Willowbrook Botanical Haven (A-SMF-1), 2027-10-07 17:00 · Priya, Zane, Aiko, Quinn
Price: $20.29 (promo code LNTOUR20 applied: −$5.07)
Cancellation fee 20% of the ticket price ($1.01 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:14:15]
```

**4. `book_attraction`**(date="2027-10-08", start_time="20:00", group="G", attraction_id="A-SMF-106", travellers=["Yusuf", "Farah", "Chen", "Ben"], discount_code="LNTOUR20") → **BOOKED** · B-0049 · group G · Golden Valley Heritage Center (A-SMF-106) 2027-10-08 20:00, 4 ticket(s) · $18.98 · code LNTOUR20 used (−$4.74) · 0.00s

```text
Booked. Booking ID: B-0049 (group G)
Golden Valley Heritage Center (A-SMF-106), 2027-10-08 20:00 · Yusuf, Farah, Chen, Ben
Price: $18.98 (promo code LNTOUR20 applied: −$4.74)
Cancellation fee 20% of the ticket price ($0.95 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:17:15]
```

**5. `book_attraction`**(group="K", travellers=["Carlos", "Bea", "Pavel", "Lena"], start_time="09:00", attraction_id="A-SMF-16", discount_code="LNTOUR20", date="2027-10-10") → **BOOKED** · B-0050 · group K · Skyline Coastal Express (A-SMF-16) 2027-10-10 09:00, 4 ticket(s) · $17.70 · code LNTOUR20 used (−$4.42) · 0.00s

```text
Booked. Booking ID: B-0050 (group K)
Skyline Coastal Express (A-SMF-16), 2027-10-10 09:00 · Carlos, Bea, Pavel, Lena
Price: $17.70 (promo code LNTOUR20 applied: −$4.42)
Cancellation fee 20% of the ticket price ($0.89 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:20:15]
```

**6. `book_attraction`**(travellers=["Priya", "Zane", "Aiko", "Quinn"], discount_code="LNTOUR20", start_time="13:00", attraction_id="A-SMF-250", group="L", date="2027-10-07") → **BOOKED** · B-0051 · group L · Golden Heights Observation Point (A-SMF-250) 2027-10-07 13:00, 4 ticket(s) · $16.70 · code LNTOUR20 used (−$4.18) · 0.00s

```text
Booked. Booking ID: B-0051 (group L)
Golden Heights Observation Point (A-SMF-250), 2027-10-07 13:00 · Priya, Zane, Aiko, Quinn
Price: $16.70 (promo code LNTOUR20 applied: −$4.18)
Cancellation fee 20% of the ticket price ($0.83 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:23:15]
```

**7. `book_attraction`**(date="2027-10-07", start_time="09:00", discount_code="LNTOUR20", travellers=["Hana", "Nadia", "Paolo", "Dana"], attraction_id="A-SMF-222", group="D") → **BOOKED** · B-0052 · group D · Sunset River Kayak Escape with Picnic Stop (A-SMF-222) 2027-10-07 09:00, 4 ticket(s) · $13.50 · code LNTOUR20 used (−$3.38) · 0.00s

```text
Booked. Booking ID: B-0052 (group D)
Sunset River Kayak Escape with Picnic Stop (A-SMF-222), 2027-10-07 09:00 · Hana, Nadia, Paolo, Dana
Price: $13.50 (promo code LNTOUR20 applied: −$3.38)
Cancellation fee 20% of the ticket price ($0.68 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:26:15]
```

**8. `book_attraction`**(attraction_id="A-SMF-6", group="N", travellers=["Ugo", "Oskar", "Felix", "Max"], start_time="14:30", date="2027-10-09", discount_code="LNTOUR20") → **BOOKED** · B-0053 · group N · Cedar Hollow Preserve (A-SMF-6) 2027-10-09 14:30, 4 ticket(s) · $11.14 · code LNTOUR20 used (−$2.78) · 0.00s

```text
Booked. Booking ID: B-0053 (group N)
Cedar Hollow Preserve (A-SMF-6), 2027-10-09 14:30 · Ugo, Oskar, Felix, Max
Price: $11.14 (promo code LNTOUR20 applied: −$2.78)
Cancellation fee 20% of the ticket price ($0.56 per ticket)
[This call took 3 min. Time now: 2027-08-02 14:29:15]
```

_Booked so far:_ A $353.28 · B $1,512.70 · C $334.56 · D $522.14 · E $2,026.73 · F $929.37 · G $1,143.15 · H $347.61 · I $1,937.23 · J $300.00 · K $498.43 · L $364.76 · M $486.04 · N $932.95 · O $1,372.91 (fees $0.00)

### Step 22 · 22:44 · agent +$0.1179 (306.9k in, 2,132 out, 27.0s) · total so far $3.2034 · thinking and writing 27 s of benchmark time, until 2027-08-02 14:29:42

**1. `plan_trip`**(exclude=[{"id": "C-SIN-1", "kind": "car"}, {"id": "H-SIN-163", "dates": ["2027-10-06"], "kind": "hotel"}, {"kind": "hotel", "id": "H-SIN-165", "dates": ["2027-10-06"]}], group="F", constraints=[{"value": 640, "field": "budget", "operator": "at most"}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"value": "Singapore", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "operator": "not before", "leg": "Denpasar→Singapore", "value": "10:00"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel stars", "value": 3, "operator": "at least", "city": "Singapore"}, {"value": "Pinegate", "operator": "avoids", "field": "hotel chain"}, {"operator": "avoids", "value": "Amaranth", "field": "hotel chain"}, {"operator": "avoids", "field": "hotel chain", "value": "Wayfarer Inn"}, {"city": "Singapore", "value": 3.8, "field": "attraction rating", "operator": "at least"}, {"city": "Singapore", "field": "attraction facilities", "operator": "must have", "value": "Photo spots"}, {"value": "Historic Site/Landmark", "operator": "at least one of", "field": "attraction types", "city": "Singapore"}, {"city": "Singapore", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"operator": "must visit", "value": "A-SIN-34", "field": "specific attractions", "city": "Singapore"}, {"field": "specific attractions", "value": "A-SIN-148", "city": "Singapore", "operator": "must visit"}, {"operator": "must visit", "city": "Singapore", "value": "A-SIN-24", "field": "specific attractions"}, {"field": "specific attractions", "operator": "won't visit", "city": "Singapore", "value": "A-SIN-52"}, {"value": "A-SIN-72", "operator": "won't visit", "field": "specific attractions", "city": "Singapore"}, {"value": "Singapore", "operator": "needs a car in", "field": "car"}, {"field": "car", "operator": "type is", "value": "Compact", "city": "Singapore"}, {"value": "Guide/driver package", "operator": "must have", "field": "car services", "city": "Singapore"}], include=[{"kind": "flight", "date": "2027-10-05", "price": 290.72, "id": "CG 4994"}, {"id": "C-SIN-3", "return_date": "2027-10-09", "count": 1, "pickup_date": "2027-10-06", "kind": "car", "price": 201.92}, {"id": "A-SIN-24", "kind": "attraction", "start_time": "10:00", "price": 121.63, "date": "2027-10-07"}, {"kind": "attraction", "start_time": "15:00", "id": "A-SIN-34", "price": 163.23, "date": "2027-10-07"}, {"kind": "attraction", "start_time": "08:30", "id": "A-SIN-148", "price": 151.87, "date": "2027-10-08"}]) → **PLANNED** · 0.40s

<details><summary>Result (12 lines, 1,620 characters)</summary>

```text
Cheapest plan for group F: $2,387.21 in all. Route: Denpasar → Singapore → Denpasar.
Per person: $596.80 (the total split equally among the 4 travellers).
2027-10-05 · flight CG 4994 · Denpasar 23:35 → Singapore 02:23 (+1 day) · seats: 4 any · $290.72 · cancellation fee 10% of the price
2027-10-06 · hotel H-SIN-130 Singapore Palace Center (Singapore) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $271.77; single for 1 $271.77; single for 1 $271.77; single for 1 $271.77 · $1,087.08 · Free cancellation
2027-10-06 · 1 × car C-SIN-3 Compact (4 seats, Singapore) · pick-up 2027-10-06, return 2027-10-09 · $201.92 · free cancellation
2027-10-06 · 09:00–11:00 · attraction A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (Singapore) · time slot · $61.44 for the group · cancellation fee 20% of the price
2027-10-07 · 10:00–12:00 · attraction A-SIN-24 Trick Eye Museum Singapore (Singapore) · time slot · $121.63 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-SIN-34 Science Hub Singapore (Singapore) · time slot · $163.23 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-SIN-148 Singapore Avian Haven & Wildlife Park (Singapore) · time slot · $151.87 for the group · cancellation fee 20% of the price
2027-10-09 · flight YD 7267 · Singapore 19:31 → Denpasar 21:53 · seats: 4 any · $309.32 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 27 s. This call took 5 min. Time now: 2027-08-02 14:34:42]
```

</details>

**2. `search_hotels`**(min_stars=3, top_k=30, sort_by="price", check_out="2027-10-09", check_in="2027-10-06", city="Singapore", chain=["Halden", "Lotus Lane", "Wayfarer Inn"]) → ok · 0.00s

<details><summary>Result (37 lines, 5,938 characters)</summary>

```text
7 result(s):

H-SIN-165 · Merlion Retreat Square · 3★ · rating 6.8 · Singapore – north-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $268.89 · standard double $358.52 · standard twin $358.52 · triple $466.07
Free cancellation

H-SIN-130 · Singapore Palace Center · 3★ · rating 7.6 · Singapore – centre · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $271.77 · standard double $362.36 · standard twin $362.36 · family $579.78
Free cancellation

H-SIN-60 · Central Inn Chinatown · 3★ · rating 8.6 · Singapore – north-east · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $290.56 · standard double $387.42 · standard twin $387.42 · triple $503.65 · family $619.87
Free cancellation

H-SIN-39 · Sentosa Tower Merlion · 3★ · rating 6.8 · Singapore – north-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $309.56 · standard double $412.75 · standard twin $412.75 · triple $536.58 · family $660.40
Free cancellation

H-SIN-189 · Orchard Hotel Square · 3★ · rating 6.4 · Singapore – centre · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $323.21 · standard double $430.95 · standard twin $430.95 · triple $560.23 · family $689.52
Free cancellation

H-SIN-140 · Balestier Loft Sentosa · 4★ · rating 9.2 · Singapore – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $455.81 · standard double $607.75 · standard twin $607.75 · deluxe double $850.85 · deluxe twin $850.85 · triple $790.08 · family $972.40 · suite $1,519.38
Free cancellation

H-SIN-179 · Singapore Inn Singapore · 5★ · rating 8.8 · Singapore – north-east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $616.69 · standard double $822.25 · standard twin $822.25 · deluxe double $1,151.15 · deluxe twin $1,151.15 · triple $1,068.93 · family $1,315.60 · suite $2,055.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 14:34:42]
```

</details>

**3. `search_hotels`**(check_out="2027-10-07", top_k=20, sort_by="price", chain=["Halden", "Lotus Lane", "Wayfarer Inn"], check_in="2027-10-05", city="Singapore", min_stars=3, min_rating=7.5) → ok · 0.00s

<details><summary>Result (22 lines, 3,554 characters)</summary>

```text
4 result(s):

H-SIN-130 · Singapore Palace Center · 3★ · rating 7.6 · Singapore – centre · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-07 (2 night(s)), total per room: single $195.00 · standard double $260.00 · standard twin $260.00 · family $416.00
Free cancellation

H-SIN-60 · Central Inn Chinatown · 3★ · rating 8.6 · Singapore – north-east · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-07 (2 night(s)), total per room: single $196.50 · standard double $262.00 · standard twin $262.00 · triple $340.60 · family $419.20
Free cancellation

H-SIN-140 · Balestier Loft Sentosa · 4★ · rating 9.2 · Singapore – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-07 (2 night(s)), total per room: single $280.50 · standard double $374.00 · standard twin $374.00 · deluxe double $523.60 · deluxe twin $523.60 · triple $486.20 · family $598.40 · suite $935.00
Free cancellation

H-SIN-179 · Singapore Inn Singapore · 5★ · rating 8.8 · Singapore – north-east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-07 (2 night(s)), total per room: single $379.50 · standard double $506.00 · standard twin $506.00 · deluxe double $708.40 · deluxe twin $708.40 · triple $657.80 · family $809.60 · suite $1,265.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 14:34:42]
```

</details>

**4. `book_hotel`**(hotel_id="H-CAN-145", group="A", check_in="2027-10-04", check_out="2027-10-07", rooms=[{"guests": ["Gus", "Marco"], "room_type": "standard double"}, {"guests": ["Uma"], "room_type": "single"}, {"guests": ["Sami"], "room_type": "single"}]) → **BOOKED** · B-0054 · group A · Tenjin Inn District (H-CAN-145) 2027-10-04 to 2027-10-07, 3 room(s) · $367.50 · 0.00s

```text
Booked. Booking ID: B-0054 (group A)
Tenjin Inn District (H-CAN-145), 2027-10-04 to 2027-10-07 (3 night(s))
standard double: Gus, Marco · $147.00
single: Uma · $110.25
single: Sami · $110.25
Price: $367.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:37:42]
```

**5. `book_hotel`**(group="H", hotel_id="H-CAN-48", check_out="2027-10-08", check_in="2027-10-04", rooms=[{"guests": ["Bruno"], "room_type": "single"}, {"guests": ["Wen"], "room_type": "single"}, {"guests": ["Diego"], "room_type": "single"}, {"room_type": "single", "guests": ["Kira"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Ohori Inn Minami has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 14:40:42]
```

**6. `book_hotel`**(check_out="2027-10-08", check_in="2027-10-05", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"room_type": "single", "guests": ["Sven"]}, {"room_type": "single", "guests": ["Rosa"]}, {"room_type": "single", "guests": ["Soren"]}], hotel_id="H-CAN-17", group="C") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sun Gallery Bay has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 14:43:42]
```

**7. `book_hotel`**(group="M", check_out="2027-10-09", hotel_id="H-CAN-102", rooms=[{"guests": ["Henrik"], "room_type": "single"}, {"room_type": "single", "guests": ["Nico"]}, {"guests": ["Tomas"], "room_type": "single"}, {"room_type": "single", "guests": ["Dmitri"]}], check_in="2027-10-05") → **BOOKED** · B-0055 · group M · Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102) 2027-10-05 to 2027-10-09, 4 room(s) · $637.52 · 0.00s

<details><summary>Result (9 lines, 396 characters)</summary>

```text
Booked. Booking ID: B-0055 (group M)
Tojinmachi Sakura Plaza Canal City Nishijin (H-CAN-102), 2027-10-05 to 2027-10-09 (4 night(s))
single: Henrik · $159.38
single: Nico · $159.38
single: Tomas · $159.38
single: Dmitri · $159.38
Price: $637.52
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:46:42]
```

</details>

**8. `book_hotel`**(group="D", hotel_id="H-SMF-134", rooms=[{"guests": ["Hana", "Nadia"], "room_type": "standard double"}, {"room_type": "single", "guests": ["Paolo"]}, {"guests": ["Dana"], "room_type": "single"}], check_in="2027-10-05", check_out="2027-10-09") → **BOOKED** · B-0056 · group D · Sacramento Boutique Resort 134 (H-SMF-134) 2027-10-05 to 2027-10-09, 3 room(s) · $637.50 · 0.00s

```text
Booked. Booking ID: B-0056 (group D)
Sacramento Boutique Resort 134 (H-SMF-134), 2027-10-05 to 2027-10-09 (4 night(s))
standard double: Hana, Nadia · $255.00
single: Paolo · $191.25
single: Dana · $191.25
Price: $637.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:49:42]
```

**9. `book_hotel`**(rooms=[{"guests": ["Carlos"], "room_type": "single"}, {"guests": ["Bea"], "room_type": "single"}, {"room_type": "single", "guests": ["Pavel"]}, {"room_type": "single", "guests": ["Lena"]}], hotel_id="H-SMF-132", group="K", check_out="2027-10-11", check_in="2027-10-07") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Garden Suites 132 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 14:52:42]
```

**10. `book_hotel`**(check_in="2027-10-06", group="L", rooms=[{"room_type": "single", "guests": ["Priya"]}, {"room_type": "single", "guests": ["Zane"]}, {"guests": ["Aiko"], "room_type": "single"}, {"guests": ["Quinn"], "room_type": "single"}], check_out="2027-10-09", hotel_id="H-SMF-94") → **BOOKED** · B-0057 · group L · Sacramento Royal Suites 63 (H-SMF-94) 2027-10-06 to 2027-10-09, 4 room(s) · $863.08 · 0.00s

<details><summary>Result (9 lines, 375 characters)</summary>

```text
Booked. Booking ID: B-0057 (group L)
Sacramento Royal Suites 63 (H-SMF-94), 2027-10-06 to 2027-10-09 (3 night(s))
single: Priya · $215.77
single: Zane · $215.77
single: Aiko · $215.77
single: Quinn · $215.77
Price: $863.08
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:55:42]
```

</details>

_Booked so far:_ A $720.78 · B $1,512.70 · C $334.56 · D $1,159.64 · E $2,026.73 · F $929.37 · G $1,143.15 · H $347.61 · I $1,937.23 · J $300.00 · K $498.43 · L $1,227.84 · M $1,123.56 · N $932.95 · O $1,372.91 (fees $0.00)

### Step 23 · 23:31 · agent +$0.1688 (315.8k in, 3,592 out, 43.0s) · total so far $3.3723 · thinking and writing 44 s of benchmark time, until 2027-08-02 14:56:26

**1. `plan_trip`**(include=[{"kind": "car", "id": "C-CAN-19", "pickup_date": "2027-10-05", "price": 334.56, "count": 1, "return_date": "2027-10-08"}], exclude=[{"kind": "car", "id": "C-CAN-21"}, {"id": "H-CAN-6", "kind": "hotel", "dates": ["2027-10-05"]}, {"id": "H-CAN-168", "kind": "hotel", "dates": ["2027-10-05"]}, {"id": "H-CAN-17", "kind": "hotel", "dates": ["2027-10-05"]}], constraints=[{"operator": "at most", "field": "budget", "value": 481}, {"value": "2027-10-04", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"operator": "must include", "value": "Guangzhou", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "not before", "leg": "Guangzhou→Hangzhou", "value": "07:45", "field": "flight times"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 3, "operator": "at least", "field": "hotel stars", "city": "Guangzhou"}, {"field": "hotel rating", "operator": "at least", "value": 6.5, "city": "Guangzhou"}, {"field": "hotel chain", "value": "Saffron", "operator": "avoids"}, {"value": "Lotus Lane", "operator": "avoids", "field": "hotel chain"}, {"operator": "at least", "city": "Guangzhou", "value": 4.2, "field": "attraction rating"}, {"operator": "none of", "city": "Guangzhou", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Guangzhou", "value": "A-CAN-59", "field": "specific attractions", "operator": "won't visit"}, {"field": "specific attractions", "city": "Guangzhou", "operator": "won't visit", "value": "A-CAN-42"}, {"city": "Guangzhou", "operator": "must visit", "value": "A-CAN-11", "field": "specific attractions"}, {"field": "specific attractions", "city": "Guangzhou", "value": "A-CAN-77", "operator": "must visit"}, {"field": "car", "value": "Guangzhou", "operator": "needs a car in"}, {"operator": "type is", "value": "Convertible", "city": "Guangzhou", "field": "car"}, {"value": "Free Wi-Fi", "city": "Guangzhou", "field": "car services", "operator": "must have"}], group="C") → **PLANNED** · 1.05s

<details><summary>Result (11 lines, 1,514 characters)</summary>

```text
Cheapest plan for group C: $1,813.12 in all. Route: Hangzhou → Guangzhou → Hangzhou.
Per person: $453.28 (the total split equally among the 4 travellers).
2027-10-04 · flight JH 1575 · Hangzhou 22:43 → Guangzhou 01:14 (+1 day) · seats: 1 aisle, 3 any · $401.60 · cancellation fee 10% of the price
2027-10-05 · hotel H-CAN-48 Ohori Inn Minami (Guangzhou) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $155.25; single for 1 $155.25; single for 1 $155.25; single for 1 $155.25 · $621.00 · Free cancellation
2027-10-05 · 1 × car C-CAN-19 Convertible (4 seats, Guangzhou) · pick-up 2027-10-05, return 2027-10-08 · $334.56 · free cancellation
2027-10-06 · 15:00–17:00 · attraction A-CAN-11 Nanyue King Museum (Tomb Exhibition Area) (Guangzhou) · time slot · $30.68 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CAN-33 Guangzhou Rongcheng Cultural & Leisure Complex (Guangzhou) · time slot · $2.76 for the group · cancellation fee 20% of the price
2027-10-08 · 13:00–15:00 · attraction A-CAN-77 Zengjia Science and Nature Exploration Center (Guangzhou) · time slot · $100.00 for the group · cancellation fee 20% of the price
2027-10-08 · flight GA 8729 · Guangzhou 18:30 → Hangzhou 20:51 · seats: 1 aisle, 3 any · $322.52 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 44 s. This call took 5 min. Time now: 2027-08-02 15:01:26]
```

</details>

**2. `plan_trip`**(group="H", exclude=[{"kind": "car", "id": "C-CAN-21"}, {"kind": "hotel", "id": "H-CAN-6", "dates": ["2027-10-05"]}, {"dates": ["2027-10-04"], "id": "H-CAN-17", "kind": "hotel"}, {"dates": ["2027-10-04"], "kind": "hotel", "id": "H-CAN-48"}], include=[{"price": 347.61, "return_date": "2027-10-08", "id": "C-CAN-10", "kind": "car", "pickup_date": "2027-10-04", "count": 1}], constraints=[{"field": "budget", "operator": "at most", "value": 700}, {"field": "dates", "value": "2027-10-03", "operator": "starts on or after"}, {"value": "2027-10-08", "field": "dates", "operator": "back by"}, {"field": "cities", "value": "Guangzhou", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Chongqing→Guangzhou", "value": "18:00", "operator": "not after", "field": "flight times"}, {"field": "flight times", "leg": "Guangzhou→Chongqing", "value": "09:00", "operator": "not before"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"operator": "window", "field": "seat", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel stars", "value": 3, "operator": "at least", "city": "Guangzhou"}, {"operator": "at least", "city": "Guangzhou", "value": 6.5, "field": "hotel rating"}, {"operator": "must have", "value": "Print machine", "field": "hotel amenities", "city": "Guangzhou"}, {"field": "attraction rating", "city": "Guangzhou", "value": 4.1, "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "value": "Food markets", "city": "Guangzhou"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Guangzhou"}, {"operator": "none of", "city": "Guangzhou", "value": "Historic Site/Landmark", "field": "attraction types"}, {"value": "A-CAN-59", "operator": "won't visit", "city": "Guangzhou", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CAN-42", "city": "Guangzhou", "operator": "must visit"}, {"field": "specific attractions", "value": "A-CAN-54", "city": "Guangzhou", "operator": "must visit"}, {"value": "A-CAN-56", "operator": "must visit", "field": "specific attractions", "city": "Guangzhou"}, {"operator": "needs a car in", "value": "Guangzhou", "field": "car"}, {"operator": "must have", "city": "Guangzhou", "value": "Free Wi-Fi", "field": "car services"}, {"value": "Guide/driver package", "field": "car services", "city": "Guangzhou", "operator": "must have"}]) → **PLANNED** · 0.82s

<details><summary>Result (11 lines, 1,418 characters)</summary>

```text
Cheapest plan for group H: $2,490.77 in all. Route: Chongqing → Guangzhou → Chongqing.
Per person: $622.69 (the total split equally among the 4 travellers).
2027-10-04 · flight YW 3778 · Chongqing 08:04 → Guangzhou 09:50 · seats: 1 window, 1 aisle, 2 any · $616.24 · cancellation fee 10% of the price
2027-10-04 · hotel H-CAN-168 Canal Court Chuo (Guangzhou) · 2027-10-04 to 2027-10-08, 4 night(s) · single for 1 $207.00; single for 1 $207.00; single for 1 $207.00; single for 1 $207.00 · $828.00 · Free cancellation
2027-10-04 · 1 × car C-CAN-10 SUV (5 seats, Guangzhou) · pick-up 2027-10-04, return 2027-10-08 · $347.61 · free cancellation
2027-10-05 · 08:30–10:30 · attraction A-CAN-42 Lingnan Cultural Village (Guangzhou) · time slot · $29.84 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-CAN-54 Qianlong Gorge Waterfall Park (Guangzhou) · time slot · $97.24 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CAN-56 Lianhua Mountain Scenic Spot (Guangzhou) · time slot · $16.32 for the group · cancellation fee 20% of the price
2027-10-08 · flight FX 8816 · Guangzhou 19:14 → Chongqing 21:00 · seats: 1 window, 1 aisle, 2 any · $555.52 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 15:01:26]
```

</details>

**3. `plan_trip`**(include=[{"id": "C-SMF-26", "price": 262.39, "return_date": "2027-10-11", "count": 1, "pickup_date": "2027-10-07", "kind": "car"}, {"id": "A-SMF-277", "start_time": "12:30", "price": 24.74, "date": "2027-10-07", "kind": "attraction"}, {"date": "2027-10-07", "price": 41.02, "kind": "attraction", "start_time": "15:00", "id": "A-SMF-263"}, {"start_time": "08:30", "price": 152.58, "id": "A-SMF-196", "kind": "attraction", "date": "2027-10-08"}, {"start_time": "09:00", "id": "A-SMF-16", "kind": "attraction", "date": "2027-10-10", "price": 17.7}], group="K", constraints=[{"operator": "at most", "value": 435, "field": "budget"}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"value": "Sacramento", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Las Vegas→Sacramento", "field": "flight times", "operator": "not after", "value": "20:00"}, {"value": 1, "operator": "window", "field": "seat"}, {"value": 2, "operator": "aisle", "field": "seat"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 9.4, "operator": "at least", "field": "hotel rating", "city": "Sacramento"}, {"field": "hotel amenities", "city": "Sacramento", "operator": "must have", "value": "Photography services/packages"}, {"operator": "at least", "value": 3.8, "field": "attraction rating", "city": "Sacramento"}, {"value": "Museum/Art Gallery", "city": "Sacramento", "field": "attraction types", "operator": "none of"}, {"city": "Sacramento", "value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "specific attractions", "city": "Sacramento", "value": "A-SMF-263", "operator": "must visit"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-277"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-16"}, {"city": "Sacramento", "field": "specific attractions", "operator": "must visit", "value": "A-SMF-196"}, {"city": "Sacramento", "field": "specific attractions", "operator": "won't visit", "value": "A-SMF-276"}, {"operator": "needs a car in", "value": "Sacramento", "field": "car"}, {"operator": "type is", "value": "Wagon", "city": "Sacramento", "field": "car"}], exclude=[{"id": "H-SMF-91", "kind": "hotel"}, {"id": "H-SMF-132", "kind": "hotel", "dates": ["2027-10-07"]}]) → **PLANNED** · 1.58s

<details><summary>Result (13 lines, 1,873 characters)</summary>

```text
Cheapest plan for group K: $1,565.47 in all. Route: Las Vegas → Sacramento → Las Vegas.
Per person: $391.37 (the total split equally among the 4 travellers).
2027-10-07 · flight YE 0519 · Las Vegas 07:39 → Sacramento 09:12 · seats: 1 window, 2 aisle, 1 any · $170.40 · cancellation fee 10% of the price
2027-10-07 · hotel H-SMF-96 Sunset Grove Resort Sacramento (Sacramento) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $192.38; single for 1 $192.38; single for 1 $192.38; single for 1 $192.38 · $769.52 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 1 × car C-SMF-26 Wagon (5 seats, Sacramento) · pick-up 2027-10-07, return 2027-10-11 · $262.39 · free cancellation
2027-10-07 · 12:30–14:30 · attraction A-SMF-277 Echoing River Heritage Walk (Sacramento) · time slot · $24.74 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–18:00 · attraction A-SMF-263 Verdant Botanical Haven (Sacramento) · time slot · $41.02 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-SMF-196 Willowmere Vista Preserve (Sacramento) · time slot · $152.58 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (Sacramento) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 09:00–12:00 · attraction A-SMF-16 Skyline Coastal Express (Sacramento) · time slot · $17.70 for the group · cancellation fee 20% of the price
2027-10-11 · flight UJ 6048 · Sacramento 06:36 → Las Vegas 08:02 · seats: 1 window, 2 aisle, 1 any · $127.12 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 15:01:26]
```

</details>

**4. `search_hotels`**(min_rating=6.5, top_k=15, check_in="2027-10-05", sort_by="price", min_stars=3, check_out="2027-10-08", city="Guangzhou") → ok · 0.01s

<details><summary>Result (77 lines, 12,029 characters)</summary>

```text
160 result(s):

H-CAN-6 · Marine Retreat Park · 3★ · rating 8.2 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $153.00 · standard double $204.00 · standard twin $204.00 · triple $265.20 · family $326.40
Free cancellation

H-CAN-168 · Canal Court Chuo · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10
Free cancellation

H-CAN-48 · Ohori Inn Minami · 3★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10 · family $331.20
Free cancellation

H-CAN-17 · Sun Gallery Bay · 3★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10 · family $331.20
Free cancellation

H-CAN-70 · Bay Residence Hakata · 3★ · rating 7.2 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $157.50 · standard double $210.00 · standard twin $210.00 · triple $273.00 · family $336.00
Free cancellation

H-CAN-127 · Bay Mansion Nakasu · 3★ · rating 6.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $157.50 · standard double $210.00 · standard twin $210.00 · triple $273.00 · family $336.00
Free cancellation

H-CAN-64 · Marine Court Hakata · 3★ · rating 7.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $160.16 · standard double $213.54 · standard twin $213.54 · triple $277.60 · family $341.67
Free cancellation

H-CAN-67 · Royal Inn Park · 3★ · rating 8.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $162.00 · standard double $216.00 · standard twin $216.00 · triple $280.80 · family $345.60
Free cancellation

H-CAN-46 · Island Retreat Bay · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $166.50 · standard double $222.00 · standard twin $222.00 · triple $288.60
Free cancellation

H-CAN-177 · Canal Court Hakata · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $168.75 · standard double $225.00 · standard twin $225.00 · triple $292.50 · family $360.00
Free cancellation

H-CAN-187 · Meiji Hakata Tower Chuo Tenjin · 3★ · rating 7.4 · Guangzhou – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-08 (3 night(s)), total per room: single $168.75 · standard double $225.00 · standard twin $225.00 · triple $292.50 · family $360.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-25 · Canal Plaza District · 3.5★ · rating 8.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $175.50 · standard double $234.00 · standard twin $234.00 · deluxe double $327.60 · deluxe twin $327.60 · triple $304.20 · family $374.40
Free cancellation

H-CAN-161 · Ocean Gallery Chuo · 3★ · rating 7.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $175.50 · standard double $234.00 · standard twin $234.00
Free cancellation

H-CAN-92 · Tenjin Tower Center · 3★ · rating 8.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $177.75 · standard double $237.00 · standard twin $237.00 · triple $308.10 · family $379.20
Free cancellation

H-CAN-165 · Royal Residence Center · 3★ · rating 7.8 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-08 (3 night(s)), total per room: single $180.00 · standard double $240.00 · standard twin $240.00 · triple $312.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:01:26]
```

</details>

**5. `search_hotels`**(check_in="2027-10-04", sort_by="price", amenities=["Print machine"], check_out="2027-10-08", city="Guangzhou", top_k=15, min_rating=6.5, min_stars=3) → ok · 0.01s

<details><summary>Result (77 lines, 12,067 characters)</summary>

```text
78 result(s):

H-CAN-6 · Marine Retreat Park · 3★ · rating 8.2 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-08 (4 night(s)), total per room: single $204.00 · standard double $272.00 · standard twin $272.00 · triple $353.60 · family $435.20
Free cancellation

H-CAN-168 · Canal Court Chuo · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $207.00 · standard double $276.00 · standard twin $276.00 · triple $358.80
Free cancellation

H-CAN-48 · Ohori Inn Minami · 3★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $207.00 · standard double $276.00 · standard twin $276.00 · triple $358.80 · family $441.60
Free cancellation

H-CAN-17 · Sun Gallery Bay · 3★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $207.00 · standard double $276.00 · standard twin $276.00 · triple $358.80 · family $441.60
Free cancellation

H-CAN-67 · Royal Inn Park · 3★ · rating 8.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-08 (4 night(s)), total per room: single $216.00 · standard double $288.00 · standard twin $288.00 · triple $374.40 · family $460.80
Free cancellation

H-CAN-46 · Island Retreat Bay · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-08 (4 night(s)), total per room: single $222.00 · standard double $296.00 · standard twin $296.00 · triple $384.80
Free cancellation

H-CAN-25 · Canal Plaza District · 3.5★ · rating 8.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $234.00 · standard double $312.00 · standard twin $312.00 · deluxe double $436.80 · deluxe twin $436.80 · triple $405.60 · family $499.20
Free cancellation

H-CAN-144 · Hakata Court Fukuoka · 3★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $243.00 · standard double $324.00 · standard twin $324.00 · triple $421.20 · family $518.40
Free cancellation

H-CAN-10 · Canal Garden Bay · 3.5★ · rating 6.8 · Guangzhou – north-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $248.07 · standard double $330.77 · standard twin $330.77 · deluxe double $463.07 · deluxe twin $463.07 · triple $430.00 · family $529.23
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-98 · Momochi Royal Inn Nakasu Gion · 3★ · rating 9.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $249.00 · standard double $332.00 · standard twin $332.00 · family $531.20
Free cancellation

H-CAN-89 · Grand House Minami · 3.5★ · rating 8.6 · Guangzhou – south-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-04–2027-10-08 (4 night(s)), total per room: single $252.68 · standard double $336.91 · standard twin $336.91 · deluxe double $471.67 · deluxe twin $471.67 · triple $437.98
Free cancellation

H-CAN-101 · Nishijin Tower Tenjin · 3.5★ · rating 9.0 · Guangzhou – north-east · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $258.00 · standard double $344.00 · standard twin $344.00 · deluxe double $481.60 · deluxe twin $481.60 · triple $447.20
Free cancellation

H-CAN-190 · Emerald Loft Gion · 3.5★ · rating 8.6 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $261.00 · standard double $348.00 · standard twin $348.00 · deluxe double $487.20 · deluxe twin $487.20 · triple $452.40
Free cancellation

H-CAN-93 · Sun Court Chuo · 3★ · rating 8.4 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-04–2027-10-08 (4 night(s)), total per room: single $261.00 · standard double $348.00 · standard twin $348.00 · triple $452.40 · family $556.80
Free cancellation

H-CAN-179 · Marine Oasis Gion · 3.5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-04–2027-10-08 (4 night(s)), total per room: single $264.00 · standard double $352.00 · standard twin $352.00 · deluxe double $492.80 · deluxe twin $492.80 · triple $457.60 · family $563.20
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:01:26]
```

</details>

**6. `search_hotels`**(min_rating=9.4, check_in="2027-10-07", city="Sacramento", sort_by="price", top_k=15, amenities=["Photography services/packages"], check_out="2027-10-11") → ok · 0.00s

<details><summary>Result (57 lines, 7,689 characters)</summary>

```text
11 result(s):

H-SMF-132 · Sacramento Garden Suites 132 · 2★ · rating 9.4 · Sacramento – north-west · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $175.50 · standard double $234.00 · standard twin $234.00 · triple $304.20 · family $374.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-96 · Sunset Grove Resort Sacramento · 2.5★ · rating 9.4 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-07–2027-10-11 (4 night(s)), total per room: single $192.38 · standard double $256.50 · standard twin $256.50 · triple $333.46 · family $410.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-183 · Sacramento Park Suites 183 · 2.5★ · rating 10.0 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-11 (4 night(s)), total per room: single $196.69 · standard double $262.26 · standard twin $262.26 · triple $340.94
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-134 · Sacramento Boutique Resort 134 · 2.5★ · rating 9.6 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-07–2027-10-11 (4 night(s)), total per room: single $202.50 · standard double $270.00 · standard twin $270.00 · triple $351.00 · family $432.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-91 · Sacramento Garden Inn 60 · 3.5★ · rating 9.4 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar
2027-10-07–2027-10-11 (4 night(s)), total per room: single $256.24 · standard double $341.64 · standard twin $341.64 · deluxe double $478.30 · deluxe twin $478.30 · triple $444.13 · family $546.63
Free cancellation

H-SMF-40 · Sunset Creek Riverfront Resort · 3★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-07–2027-10-11 (4 night(s)), total per room: single $273.38 · standard double $364.50 · standard twin $364.50 · triple $473.84 · family $583.20
Free cancellation

H-SMF-71 · Riverfront Garden Retreat Inn · 3.5★ · rating 10.0 · Sacramento – north-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-07–2027-10-11 (4 night(s)), total per room: single $303.76 · standard double $405.00 · standard twin $405.00 · deluxe double $567.00 · deluxe twin $567.00 · triple $526.50
Free cancellation

H-SMF-112 · Sacramento Grand Resort 112 · 3.5★ · rating 9.7 · Sacramento – centre · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-11 (4 night(s)), total per room: single $334.22 · standard double $445.62 · standard twin $445.62 · deluxe double $623.87 · deluxe twin $623.87 · triple $579.31
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-88 · Sacramento Grand Hotel 58 · 4.5★ · rating 10.0 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-11 (4 night(s)), total per room: single $415.12 · standard double $553.50 · standard twin $553.50 · deluxe double $774.90 · deluxe twin $774.90 · triple $719.56 · suite $1,383.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-50 · Sacramento Boutique Suites 36 · 5★ · rating 9.4 · Sacramento – north-west · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $496.12 · standard double $661.50 · standard twin $661.50 · deluxe double $926.10 · deluxe twin $926.10 · triple $859.96 · family $1,058.40 · suite $1,653.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-99 · Sacramento Resort 67 · 5★ · rating 9.8 · Sacramento – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $627.76 · standard double $837.00 · standard twin $837.00 · deluxe double $1,171.80 · deluxe twin $1,171.80 · suite $2,092.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 15:01:26]
```

</details>

**7. `book_hotel`**(rooms=[{"guests": ["Yuki"], "room_type": "single"}, {"guests": ["Clara"], "room_type": "single"}, {"guests": ["Grace"], "room_type": "single"}, {"guests": ["Mina"], "room_type": "single"}], check_in="2027-10-06", group="F", discount_code="SINVISIT15", check_out="2027-10-09", hotel_id="H-SIN-130") → **BOOKED** · B-0058 · group F · Singapore Palace Center (H-SIN-130) 2027-10-06 to 2027-10-09, 4 room(s) · $924.02 · code SINVISIT15 used (−$163.06) · 0.00s

<details><summary>Result (9 lines, 334 characters)</summary>

```text
Booked. Booking ID: B-0058 (group F)
Singapore Palace Center (H-SIN-130), 2027-10-06 to 2027-10-09 (3 night(s))
single: Yuki · $231.01
single: Clara · $231.01
single: Grace · $231.01
single: Mina · $231.01
Price: $924.02 (promo code SINVISIT15 applied: −$163.06)
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:04:26]
```

</details>

**8. `book_flight`**(group="A", flight_number="BP 5488", date="2027-10-04", passengers=[{"seat": "window", "name": "Uma"}, {"seat": "any", "name": "Gus"}, {"seat": "any", "name": "Marco"}, {"name": "Sami", "seat": "any"}]) → **BOOKED** · B-0059 · group A · flight BP 5488 2027-10-04 Beijing → Guangzhou, 4 passenger(s) · $829.08 · 0.00s

```text
Booked. Booking ID: B-0059 (group A)
Flight BP 5488, 2027-10-04, Beijing 11:49 → Guangzhou 15:40
Uma: 17A (window) · Gus: 17B (middle) · Marco: 17E (middle) · Sami: 18B (middle)
Price: $829.08
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:07:26]
```

**9. `book_flight`**(group="A", date="2027-10-07", flight_number="XA 2334", passengers=[{"name": "Uma", "seat": "window"}, {"name": "Gus", "seat": "any"}, {"seat": "any", "name": "Marco"}, {"name": "Sami", "seat": "any"}]) → **BOOKED** · B-0060 · group A · flight XA 2334 2027-10-07 Guangzhou → Beijing, 4 passenger(s) · $704.16 · 0.00s

```text
Booked. Booking ID: B-0060 (group A)
Flight XA 2334, 2027-10-07, Guangzhou 06:59 → Beijing 10:08
Uma: 8A (window) · Gus: 8B (middle) · Marco: 8E (middle) · Sami: 9B (middle)
Price: $704.16
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:10:26]
```

**10. `book_flight`**(group="B", date="2027-10-08", passengers=[{"seat": "any", "name": "Ines"}, {"name": "Vera", "seat": "any"}, {"seat": "any", "name": "Wim"}, {"name": "Wanda", "seat": "any"}], flight_number="NI 5961") → **BOOKED** · B-0061 · group B · flight NI 5961 2027-10-08 Singapore → Kuala Lumpur, 4 passenger(s) · $260.64 · 0.00s

```text
Booked. Booking ID: B-0061 (group B)
Flight NI 5961, 2027-10-08, Singapore 14:20 → Kuala Lumpur 15:23
Ines: 10B (middle) · Vera: 10E (middle) · Wim: 11B (middle) · Wanda: 11E (middle)
Price: $260.64
Non-refundable
[This call took 3 min. Time now: 2027-08-02 15:13:26]
```

**11. `book_flight`**(group="F", flight_number="YD 7267", passengers=[{"seat": "any", "name": "Yuki"}, {"seat": "any", "name": "Clara"}, {"seat": "any", "name": "Grace"}, {"name": "Mina", "seat": "any"}], date="2027-10-09") → **BOOKED** · B-0062 · group F · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · 0.00s

```text
Booked. Booking ID: B-0062 (group F)
Flight YD 7267, 2027-10-09, Singapore 19:31 → Denpasar 21:53
Yuki: 13B (middle) · Clara: 13E (middle) · Grace: 14B (middle) · Mina: 14E (middle)
Price: $309.32
Non-refundable
[This call took 3 min. Time now: 2027-08-02 15:16:26]
```

**12. `book_flight`**(group="O", passengers=[{"seat": "aisle", "name": "Lars"}, {"seat": "any", "name": "Ivy"}, {"seat": "any", "name": "Iris"}, {"seat": "any", "name": "Karin"}], flight_number="YD 7267", date="2027-10-09") → **BOOKED** · B-0063 · group O · flight YD 7267 2027-10-09 Singapore → Denpasar, 4 passenger(s) · $309.32 · 0.00s

```text
Booked. Booking ID: B-0063 (group O)
Flight YD 7267, 2027-10-09, Singapore 19:31 → Denpasar 21:53
Lars: 13C (aisle) · Ivy: 15B (middle) · Iris: 15E (middle) · Karin: 16B (middle)
Price: $309.32
Non-refundable
[This call took 3 min. Time now: 2027-08-02 15:19:26]
```

_Booked so far:_ A $2,254.02 · B $1,773.34 · C $334.56 · D $1,159.64 · E $2,026.73 · F $2,162.71 · G $1,143.15 · H $347.61 · I $1,937.23 · J $300.00 · K $498.43 · L $1,227.84 · M $1,123.56 · N $932.95 · O $1,682.23 (fees $0.00)

### Step 24 · 24:05 · agent +$0.1587 (335.6k in, 809 out, 33.3s) · total so far $3.5309 · thinking and writing 34 s of benchmark time, until 2027-08-02 15:20:00

**1. `book_hotel`**(rooms=[{"guests": ["Carlos"], "room_type": "single"}, {"room_type": "single", "guests": ["Bea"]}, {"room_type": "single", "guests": ["Pavel"]}, {"guests": ["Lena"], "room_type": "single"}], group="K", check_in="2027-10-07", hotel_id="H-SMF-96", check_out="2027-10-11") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sunset Grove Resort Sacramento has no rooms left on the night of 2027-10-07.
[Your thinking and writing took 34 s. This call took 3 min. Time now: 2027-08-02 15:23:00]
```

**2. `book_hotel`**(group="H", check_in="2027-10-04", check_out="2027-10-08", rooms=[{"guests": ["Bruno"], "room_type": "single"}, {"guests": ["Wen"], "room_type": "single"}, {"room_type": "single", "guests": ["Diego"]}, {"guests": ["Kira"], "room_type": "single"}], hotel_id="H-CAN-67") → **UNAVAILABLE** · 0.00s

```text
Not booked: Royal Inn Park has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 15:26:00]
```

**3. `book_hotel`**(group="C", check_out="2027-10-08", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"guests": ["Sven"], "room_type": "single"}, {"guests": ["Rosa"], "room_type": "single"}, {"guests": ["Soren"], "room_type": "single"}], check_in="2027-10-05", hotel_id="H-CAN-48") → **UNAVAILABLE** · 0.00s

```text
Not booked: Ohori Inn Minami has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 15:29:00]
```

**4. `book_flight`**(passengers=[{"seat": "aisle", "name": "Dana"}, {"seat": "any", "name": "Hana"}, {"seat": "any", "name": "Nadia"}, {"name": "Paolo", "seat": "any"}], flight_number="BJ 1702", group="D", date="2027-10-09") → **BOOKED** · B-0064 · group D · flight BJ 1702 2027-10-09 Sacramento → Phoenix, 4 passenger(s) · $409.68 · 0.00s

```text
Booked. Booking ID: B-0064 (group D)
Flight BJ 1702, 2027-10-09, Sacramento 20:01 → Phoenix 22:00
Dana: 14C (aisle) · Hana: 14B (middle) · Nadia: 14E (middle) · Paolo: 15B (middle)
Price: $409.68
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:32:00]
```

**5. `book_flight`**(date="2027-10-09", passengers=[{"seat": "any", "name": "Vik"}, {"name": "Idris", "seat": "any"}, {"seat": "any", "name": "Mei"}, {"name": "Fiona", "seat": "any"}], group="I", flight_number="JA 4802") → **BOOKED** · B-0065 · group I · flight JA 4802 2027-10-09 Singapore → Manila, 4 passenger(s) · $685.04 · 0.00s

```text
Booked. Booking ID: B-0065 (group I)
Flight JA 4802, 2027-10-09, Singapore 21:21 → Manila 00:57 (+1 day)
Vik: 11B (middle) · Idris: 11E (middle) · Mei: 12B (middle) · Fiona: 12E (middle)
Price: $685.04
Cancellation fee $17.13 per ticket
[This call took 3 min. Time now: 2027-08-02 15:35:00]
```

**6. `book_flight`**(flight_number="PO 2493", passengers=[{"seat": "any", "name": "Priya"}, {"name": "Zane", "seat": "any"}, {"seat": "any", "name": "Aiko"}, {"seat": "any", "name": "Quinn"}], group="L", date="2027-10-09") → **BOOKED** · B-0066 · group L · flight PO 2493 2027-10-09 Sacramento → Phoenix, 4 passenger(s) · $366.92 · 0.00s

```text
Booked. Booking ID: B-0066 (group L)
Flight PO 2493, 2027-10-09, Sacramento 08:09 → Phoenix 10:01
Priya: 3B (middle) · Zane: 3E (middle) · Aiko: 4B (middle) · Quinn: 4E (middle)
Price: $366.92
Cancellation fee $9.17 per ticket
[This call took 3 min. Time now: 2027-08-02 15:38:00]
```

**7. `book_flight`**(group="N", passengers=[{"seat": "window", "name": "Oskar"}, {"name": "Ugo", "seat": "any"}, {"seat": "any", "name": "Felix"}, {"seat": "any", "name": "Max"}], date="2027-10-11", flight_number="AN 1484") → **BOOKED** · B-0067 · group N · flight AN 1484 2027-10-11 Sacramento → Phoenix, 4 passenger(s) · $396.80 · 0.00s

```text
Booked. Booking ID: B-0067 (group N)
Flight AN 1484, 2027-10-11, Sacramento 16:43 → Phoenix 18:31
Oskar: 4A (window) · Ugo: 4B (middle) · Felix: 4E (middle) · Max: 5B (middle)
Price: $396.80
Cancellation fee $9.92 per ticket
[This call took 3 min. Time now: 2027-08-02 15:41:00]
```

_Booked so far:_ A $2,254.02 · B $1,773.34 · C $334.56 · D $1,569.32 · E $2,026.73 · F $2,162.71 · G $1,143.15 · H $347.61 · I $2,622.27 · J $300.00 · K $498.43 · L $1,594.76 · M $1,123.56 · N $1,329.75 · O $1,682.23 (fees $0.00)

### Step 25 · 24:35 · agent +$0.0980 (339.7k in, 717 out, 29.6s) · total so far $3.6289 · thinking and writing 30 s of benchmark time, until 2027-08-02 15:41:30

**1. `cancel_booking`**(booking_id="B-0007") → **CANCELLED** · B-0007 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0007. Fee charged: $0.00. Refunded: $786.00.
[Your thinking and writing took 30 s. This call took 2 min. Time now: 2027-08-02 15:43:30]
```

**2. `book_hotel`**(check_out="2027-10-07", hotel_id="H-SIN-60", group="E", check_in="2027-10-05", rooms=[{"room_type": "single", "guests": ["Pedro"]}, {"room_type": "single", "guests": ["Sofia"]}, {"room_type": "single", "guests": ["Alma"]}, {"room_type": "single", "guests": ["Daniel"]}], discount_code="SINVISIT15") → **BOOKED** · B-0068 · group E · Central Inn Chinatown (H-SIN-60) 2027-10-05 to 2027-10-07, 4 room(s) · $668.10 · code SINVISIT15 used (−$117.90) · 0.00s

<details><summary>Result (9 lines, 333 characters)</summary>

```text
Booked. Booking ID: B-0068 (group E)
Central Inn Chinatown (H-SIN-60), 2027-10-05 to 2027-10-07 (2 night(s))
single: Pedro · $167.02
single: Sofia · $167.02
single: Alma · $167.02
single: Daniel · $167.02
Price: $668.10 (promo code SINVISIT15 applied: −$117.90)
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:46:30]
```

</details>

**3. `cancel_booking`**(booking_id="B-0020") → **CANCELLED** · B-0020 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0020. Fee charged: $0.00. Refunded: $717.04.
[This call took 2 min. Time now: 2027-08-02 15:48:30]
```

**4. `book_hotel`**(discount_code="SINVISIT15", group="O", check_out="2027-10-09", check_in="2027-10-06", hotel_id="H-SIN-165", rooms=[{"guests": ["Ivy", "Karin"], "room_type": "standard twin"}, {"guests": ["Iris", "Lars"], "room_type": "standard twin"}]) → **BOOKED** · B-0069 · group O · Merlion Retreat Square (H-SIN-165) 2027-10-06 to 2027-10-09, 2 room(s) · $609.48 · code SINVISIT15 used (−$107.56) · 0.00s

```text
Booked. Booking ID: B-0069 (group O)
Merlion Retreat Square (H-SIN-165), 2027-10-06 to 2027-10-09 (3 night(s))
standard twin: Ivy, Karin · $304.74
standard twin: Iris, Lars · $304.74
Price: $609.48 (promo code SINVISIT15 applied: −$107.56)
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:51:30]
```

**5. `book_hotel`**(check_in="2027-10-07", rooms=[{"room_type": "single", "guests": ["Carlos"]}, {"guests": ["Bea"], "room_type": "single"}, {"guests": ["Pavel"], "room_type": "single"}, {"guests": ["Lena"], "room_type": "single"}], hotel_id="H-SMF-183", check_out="2027-10-11", group="K") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sacramento Park Suites 183 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 15:54:30]
```

**6. `book_hotel`**(check_out="2027-10-08", check_in="2027-10-04", hotel_id="H-CAN-46", group="H", rooms=[{"guests": ["Bruno"], "room_type": "single"}, {"guests": ["Wen"], "room_type": "single"}, {"guests": ["Diego"], "room_type": "single"}, {"room_type": "single", "guests": ["Kira"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Island Retreat Bay has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 15:57:30]
```

**7. `book_hotel`**(group="C", rooms=[{"guests": ["Boris"], "room_type": "single"}, {"guests": ["Sven"], "room_type": "single"}, {"guests": ["Rosa"], "room_type": "single"}, {"room_type": "single", "guests": ["Soren"]}], check_in="2027-10-05", check_out="2027-10-08", hotel_id="H-CAN-70") → **UNAVAILABLE** · 0.00s

```text
Not booked: Bay Residence Hakata has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 16:00:30]
```

_Booked so far:_ A $2,254.02 · B $1,773.34 · C $334.56 · D $1,569.32 · E $1,908.83 · F $2,162.71 · G $1,143.15 · H $347.61 · I $2,622.27 · J $300.00 · K $498.43 · L $1,594.76 · M $1,123.56 · N $1,329.75 · O $1,574.67 (fees $0.00)

### Step 26 · 25:08 · agent +$0.1026 (344.3k in, 812 out, 33.5s) · total so far $3.7315 · thinking and writing 34 s of benchmark time, until 2027-08-02 16:01:04

**1. `book_hotel`**(rooms=[{"room_type": "single", "guests": ["Carlos"]}, {"room_type": "single", "guests": ["Bea"]}, {"room_type": "single", "guests": ["Pavel"]}, {"guests": ["Lena"], "room_type": "single"}], hotel_id="H-SMF-134", check_out="2027-10-11", check_in="2027-10-07", group="K") → **UNAVAILABLE** · 0.00s

```text
Not booked: only 1 room(s) left at Sacramento Boutique Resort 134 on the night of 2027-10-07; 4 requested.
[Your thinking and writing took 34 s. This call took 3 min. Time now: 2027-08-02 16:04:04]
```

**2. `book_hotel`**(group="H", check_out="2027-10-08", rooms=[{"room_type": "single", "guests": ["Bruno"]}, {"guests": ["Wen"], "room_type": "single"}, {"guests": ["Diego"], "room_type": "single"}, {"room_type": "single", "guests": ["Kira"]}], hotel_id="H-CAN-25", check_in="2027-10-04") → **BOOKED** · B-0070 · group H · Canal Plaza District (H-CAN-25) 2027-10-04 to 2027-10-08, 4 room(s) · $936.00 · 0.00s

<details><summary>Result (9 lines, 287 characters)</summary>

```text
Booked. Booking ID: B-0070 (group H)
Canal Plaza District (H-CAN-25), 2027-10-04 to 2027-10-08 (4 night(s))
single: Bruno · $234.00
single: Wen · $234.00
single: Diego · $234.00
single: Kira · $234.00
Price: $936.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:07:04]
```

</details>

**3. `book_hotel`**(check_out="2027-10-08", group="C", check_in="2027-10-05", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"guests": ["Sven"], "room_type": "single"}, {"room_type": "single", "guests": ["Rosa"]}, {"guests": ["Soren"], "room_type": "single"}], hotel_id="H-CAN-127") → **UNAVAILABLE** · 0.00s

```text
Not booked: Bay Mansion Nakasu has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 16:10:04]
```

**4. `book_flight`**(flight_number="YE 0519", group="K", date="2027-10-07", passengers=[{"name": "Bea", "seat": "window"}, {"seat": "aisle", "name": "Pavel"}, {"name": "Lena", "seat": "aisle"}, {"name": "Carlos", "seat": "any"}]) → **BOOKED** · B-0071 · group K · flight YE 0519 2027-10-07 Las Vegas → Sacramento, 4 passenger(s) · $170.40 · 0.00s

```text
Booked. Booking ID: B-0071 (group K)
Flight YE 0519, 2027-10-07, Las Vegas 07:39 → Sacramento 09:12
Bea: 16A (window) · Pavel: 16C (aisle) · Lena: 16D (aisle) · Carlos: 16B (middle)
Price: $170.40
Cancellation fee $4.26 per ticket
[This call took 3 min. Time now: 2027-08-02 16:13:04]
```

**5. `book_flight`**(group="K", flight_number="UJ 6048", passengers=[{"name": "Bea", "seat": "window"}, {"seat": "aisle", "name": "Pavel"}, {"seat": "aisle", "name": "Lena"}, {"seat": "any", "name": "Carlos"}], date="2027-10-11") → **BOOKED** · B-0072 · group K · flight UJ 6048 2027-10-11 Sacramento → Las Vegas, 4 passenger(s) · $127.12 · 0.00s

```text
Booked. Booking ID: B-0072 (group K)
Flight UJ 6048, 2027-10-11, Sacramento 06:36 → Las Vegas 08:02
Bea: 13A (window) · Pavel: 13C (aisle) · Lena: 13D (aisle) · Carlos: 13B (middle)
Price: $127.12
Cancellation fee $3.18 per ticket
[This call took 3 min. Time now: 2027-08-02 16:16:04]
```

**6. `book_flight`**(group="C", date="2027-10-04", flight_number="JH 1575", passengers=[{"seat": "aisle", "name": "Sven"}, {"seat": "any", "name": "Boris"}, {"seat": "any", "name": "Rosa"}, {"name": "Soren", "seat": "any"}]) → **BOOKED** · B-0073 · group C · flight JH 1575 2027-10-04 Hangzhou → Guangzhou, 4 passenger(s) · $401.60 · 0.00s

```text
Booked. Booking ID: B-0073 (group C)
Flight JH 1575, 2027-10-04, Hangzhou 22:43 → Guangzhou 01:14 (+1 day)
Sven: 12C (aisle) · Boris: 12B (middle) · Rosa: 12E (middle) · Soren: 13B (middle)
Price: $401.60
Cancellation fee $10.04 per ticket
[This call took 3 min. Time now: 2027-08-02 16:19:04]
```

**7. `book_flight`**(passengers=[{"name": "Sven", "seat": "aisle"}, {"name": "Boris", "seat": "any"}, {"name": "Rosa", "seat": "any"}, {"name": "Soren", "seat": "any"}], group="C", date="2027-10-08", flight_number="GA 8729") → **BOOKED** · B-0074 · group C · flight GA 8729 2027-10-08 Guangzhou → Hangzhou, 4 passenger(s) · $322.52 · 0.00s

```text
Booked. Booking ID: B-0074 (group C)
Flight GA 8729, 2027-10-08, Guangzhou 18:30 → Hangzhou 20:51
Sven: 11C (aisle) · Boris: 11B (middle) · Rosa: 11E (middle) · Soren: 12B (middle)
Price: $322.52
Cancellation fee $8.06 per ticket
[This call took 3 min. Time now: 2027-08-02 16:22:04]
```

_Booked so far:_ A $2,254.02 · B $1,773.34 · C $1,058.68 · D $1,569.32 · E $1,908.83 · F $2,162.71 · G $1,143.15 · H $1,283.61 · I $2,622.27 · J $300.00 · K $795.95 · L $1,594.76 · M $1,123.56 · N $1,329.75 · O $1,574.67 (fees $0.00)

### Step 27 · 25:48 · agent +$0.1059 (349.3k in, 854 out, 39.0s) · total so far $3.8374 · thinking and writing 39 s of benchmark time, until 2027-08-02 16:22:43

**1. `search_hotels`**(check_in="2027-10-05", amenities=["Meeting rooms", "Photography services/packages"], check_out="2027-10-09", top_k=15, min_stars=2.5, city="Sacramento", sort_by="price") → ok · 0.01s

<details><summary>Result (72 lines, 9,068 characters)</summary>

```text
14 result(s):

H-SMF-134 · Sacramento Boutique Resort 134 · 2.5★ · rating 9.6 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-05–2027-10-09 (4 night(s)), total per room: single $191.25 · standard double $255.00 · standard twin $255.00 · triple $331.50 · family $408.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-173 · Sacramento Park Suites 173 · 3★ · rating 8.3 · Sacramento – south-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $191.95 · standard double $255.93 · standard twin $255.93 · triple $332.71 · family $409.49
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-162 · Sacramento Central Hotel 162 · 2.5★ · rating 7.3 · Sacramento – south-east · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-05–2027-10-09 (4 night(s)), total per room: single $197.62 · standard double $263.50 · standard twin $263.50 · triple $342.55 · family $421.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-193 · Sacramento Boutique Suites 193 · 3★ · rating 8.8 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $216.75 · standard double $289.00 · standard twin $289.00 · family $462.40
Free cancellation

H-SMF-131 · Sacramento Park Inn 131 · 3★ · rating 7.7 · Sacramento – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $226.31 · standard double $301.75 · standard twin $301.75 · triple $392.28 · family $482.80
Free cancellation

H-SMF-130 · Sacramento Plaza Resort 130 · 3★ · rating 9.1 · Sacramento – north-west · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $232.69 · standard double $310.25 · standard twin $310.25 · triple $403.32
Free cancellation

H-SMF-195 · Sacramento Royal Inn 195 · 3★ · rating 8.8 · Sacramento – north-west · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-05–2027-10-09 (4 night(s)), total per room: single $235.88 · standard double $314.50 · standard twin $314.50
Free cancellation

H-SMF-51 · Sacramento Deluxe Inn 37 · 3★ · rating 7.8 · Sacramento – south-east · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-09 (4 night(s)), total per room: single $239.06 · standard double $318.75 · standard twin $318.75 · triple $414.38
Free cancellation

H-SMF-157 · Sacramento Central Hotel 157 · 3.5★ · rating 9.0 · Sacramento – south-east · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $247.47 · standard double $329.97 · standard twin $329.97 · deluxe double $461.95 · deluxe twin $461.95 · triple $428.96
Free cancellation

H-SMF-40 · Sunset Creek Riverfront Resort · 3★ · rating 9.4 · Sacramento – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-05–2027-10-09 (4 night(s)), total per room: single $258.19 · standard double $344.25 · standard twin $344.25 · triple $447.52 · family $550.80
Free cancellation

H-SMF-192 · Sacramento Royal Suites 192 · 3.5★ · rating 5.8 · Sacramento – north-east · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $274.12 · standard double $365.50 · standard twin $365.50 · deluxe double $511.70 · deluxe twin $511.70 · triple $475.15 · family $584.80
Free cancellation

H-SMF-106 · Sacramento Palace Suites 106 · 4★ · rating 8.6 · Sacramento – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-05–2027-10-09 (4 night(s)), total per room: single $312.38 · standard double $416.50 · standard twin $416.50 · deluxe double $583.10 · deluxe twin $583.10 · triple $541.45 · family $666.40 · suite $1,041.25
Free cancellation

H-SMF-88 · Sacramento Grand Hotel 58 · 4.5★ · rating 10.0 · Sacramento – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $392.06 · standard double $522.75 · standard twin $522.75 · deluxe double $731.85 · deluxe twin $731.85 · triple $679.58 · suite $1,306.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SMF-125 · Sacramento Summit Resort 125 · 5★ · rating 7.1 · Sacramento – centre · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-09 (4 night(s)), total per room: single $561.00 · standard double $748.00 · standard twin $748.00 · deluxe double $1,047.20 · deluxe twin $1,047.20 · triple $972.40 · suite $1,870.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[Your thinking and writing took 39 s. This call took 3 min. Time now: 2027-08-02 16:25:43]
```

</details>

**2. `book_hotel`**(check_out="2027-10-08", hotel_id="H-CAN-64", group="C", check_in="2027-10-05", rooms=[{"guests": ["Boris"], "room_type": "single"}, {"room_type": "single", "guests": ["Sven"]}, {"room_type": "single", "guests": ["Rosa"]}, {"room_type": "single", "guests": ["Soren"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Marine Court Hakata has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 16:28:43]
```

**3. `book_flight`**(passengers=[{"name": "Bruno", "seat": "aisle"}, {"name": "Kira", "seat": "window"}, {"seat": "any", "name": "Wen"}, {"name": "Diego", "seat": "any"}], group="H", flight_number="YW 3778", date="2027-10-04") → **BOOKED** · B-0075 · group H · flight YW 3778 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $616.24 · 0.00s

```text
Booked. Booking ID: B-0075 (group H)
Flight YW 3778, 2027-10-04, Chongqing 08:04 → Guangzhou 09:50
Bruno: 11C (aisle) · Kira: 11A (window) · Wen: 11B (middle) · Diego: 11E (middle)
Price: $616.24
Cancellation fee $15.41 per ticket
[This call took 3 min. Time now: 2027-08-02 16:31:43]
```

**4. `book_flight`**(group="H", date="2027-10-08", flight_number="FX 8816", passengers=[{"name": "Bruno", "seat": "aisle"}, {"name": "Kira", "seat": "window"}, {"seat": "any", "name": "Wen"}, {"seat": "any", "name": "Diego"}]) → **BOOKED** · B-0076 · group H · flight FX 8816 2027-10-08 Guangzhou → Chongqing, 4 passenger(s) · $555.52 · 0.00s

```text
Booked. Booking ID: B-0076 (group H)
Flight FX 8816, 2027-10-08, Guangzhou 19:14 → Chongqing 21:00
Bruno: 16C (aisle) · Kira: 16A (window) · Wen: 16B (middle) · Diego: 16E (middle)
Price: $555.52
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:34:43]
```

**5. `book_flight`**(group="J", date="2027-10-04", flight_number="UD 5600", passengers=[{"seat": "aisle", "name": "Malik"}, {"seat": "any", "name": "Yara"}, {"name": "Ahmed", "seat": "any"}, {"seat": "any", "name": "Ravi"}]) → **BOOKED** · B-0077 · group J · flight UD 5600 2027-10-04 Chongqing → Guangzhou, 4 passenger(s) · $524.68 · 0.00s

```text
Booked. Booking ID: B-0077 (group J)
Flight UD 5600, 2027-10-04, Chongqing 22:33 → Guangzhou 00:41 (+1 day)
Malik: 13C (aisle) · Yara: 13B (middle) · Ahmed: 13E (middle) · Ravi: 14B (middle)
Price: $524.68
Cancellation fee $13.12 per ticket
[This call took 3 min. Time now: 2027-08-02 16:37:43]
```

**6. `book_flight`**(group="J", date="2027-10-07", passengers=[{"seat": "aisle", "name": "Malik"}, {"name": "Yara", "seat": "any"}, {"seat": "any", "name": "Ahmed"}, {"seat": "any", "name": "Ravi"}], flight_number="FX 8816") → **BOOKED** · B-0078 · group J · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $409.96 · 0.00s

```text
Booked. Booking ID: B-0078 (group J)
Flight FX 8816, 2027-10-07, Guangzhou 19:14 → Chongqing 21:00
Malik: 3C (aisle) · Yara: 3B (middle) · Ahmed: 3E (middle) · Ravi: 4B (middle)
Price: $409.96
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:40:43]
```

**7. `book_flight`**(flight_number="YW 3778", date="2027-10-05", passengers=[{"seat": "aisle", "name": "Henrik"}, {"name": "Nico", "seat": "any"}, {"seat": "any", "name": "Tomas"}, {"name": "Dmitri", "seat": "any"}], group="M") → **BOOKED** · B-0079 · group M · flight YW 3778 2027-10-05 Chongqing → Guangzhou, 4 passenger(s) · $585.84 · 0.00s

```text
Booked. Booking ID: B-0079 (group M)
Flight YW 3778, 2027-10-05, Chongqing 08:04 → Guangzhou 09:50
Henrik: 5C (aisle) · Nico: 5B (middle) · Tomas: 5E (middle) · Dmitri: 6B (middle)
Price: $585.84
Cancellation fee $14.65 per ticket
[This call took 3 min. Time now: 2027-08-02 16:43:43]
```

**8. `book_flight`**(flight_number="FX 8816", date="2027-10-09", group="M", passengers=[{"name": "Henrik", "seat": "aisle"}, {"seat": "any", "name": "Nico"}, {"name": "Tomas", "seat": "any"}, {"seat": "any", "name": "Dmitri"}]) → **BOOKED** · B-0080 · group M · flight FX 8816 2027-10-09 Guangzhou → Chongqing, 4 passenger(s) · $395.40 · 0.00s

```text
Booked. Booking ID: B-0080 (group M)
Flight FX 8816, 2027-10-09, Guangzhou 19:14 → Chongqing 21:00
Henrik: 9C (aisle) · Nico: 9B (middle) · Tomas: 9E (middle) · Dmitri: 10B (middle)
Price: $395.40
Free cancellation
[This call took 3 min. Time now: 2027-08-02 16:46:43]
```

_Booked so far:_ A $2,254.02 · B $1,773.34 · C $1,058.68 · D $1,569.32 · E $1,908.83 · F $2,162.71 · G $1,143.15 · H $2,455.37 · I $2,622.27 · J $1,234.64 · K $795.95 · L $1,594.76 · M $2,104.80 · N $1,329.75 · O $1,574.67 (fees $0.00)

### Step 28 · 26:31 · agent +$0.1126 (356.6k in, 679 out, 42.7s) · total so far $3.9500 · thinking and writing 43 s of benchmark time, until 2027-08-02 16:47:26

**1. `book_hotel`**(check_in="2027-10-05", check_out="2027-10-09", group="D", rooms=[{"room_type": "standard double", "guests": ["Hana", "Nadia"]}, {"room_type": "single", "guests": ["Paolo"]}, {"guests": ["Dana"], "room_type": "single"}], hotel_id="H-SMF-173") → **BOOKED** · B-0081 · group D · Sacramento Park Suites 173 (H-SMF-173) 2027-10-05 to 2027-10-09, 3 room(s) · $639.83 · 0.01s

```text
Booked. Booking ID: B-0081 (group D)
Sacramento Park Suites 173 (H-SMF-173), 2027-10-05 to 2027-10-09 (4 night(s))
standard double: Hana, Nadia · $255.93
single: Paolo · $191.95
single: Dana · $191.95
Price: $639.83
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[Your thinking and writing took 43 s. This call took 3 min. Time now: 2027-08-02 16:50:26]
```

**2. `book_hotel`**(rooms=[{"room_type": "single", "guests": ["Boris"]}, {"guests": ["Sven"], "room_type": "single"}, {"guests": ["Rosa"], "room_type": "single"}, {"guests": ["Soren"], "room_type": "single"}], hotel_id="H-CAN-177", check_in="2027-10-05", check_out="2027-10-08", group="C") → **UNAVAILABLE** · 0.00s

```text
Not booked: only 2 room(s) left at Canal Court Hakata on the night of 2027-10-05; 4 requested.
[This call took 3 min. Time now: 2027-08-02 16:53:26]
```

**3. `book_attraction`**(date="2027-10-07", start_time="09:00", travellers=["Ines", "Vera", "Wim", "Wanda"], group="B", attraction_id="A-SIN-143") → **BOOKED** · B-0082 · group B · Skyline Observation Wheel (A-SIN-143) 2027-10-07 09:00, 4 ticket(s) · $60.48 · 0.00s

```text
Booked. Booking ID: B-0082 (group B)
Skyline Observation Wheel (A-SIN-143), 2027-10-07 09:00 · Ines, Vera, Wim, Wanda
Price: $60.48
Cancellation fee 20% of the ticket price ($3.02 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:56:26]
```

**4. `book_attraction`**(start_time="09:00", group="F", attraction_id="A-SIN-156", date="2027-10-06", travellers=["Yuki", "Clara", "Grace", "Mina"]) → **BOOKED** · B-0083 · group F · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-06 09:00, 4 ticket(s) · $61.44 · 0.00s

```text
Booked. Booking ID: B-0083 (group F)
The Royal Albatross - Premium Tall Ship Experience (A-SIN-156), 2027-10-06 09:00 · Yuki, Clara, Grace, Mina
Price: $61.44
Cancellation fee 20% of the ticket price ($3.07 per ticket)
[This call took 3 min. Time now: 2027-08-02 16:59:26]
```

**5. `book_attraction`**(group="I", travellers=["Vik", "Idris", "Mei", "Fiona"], attraction_id="A-SIN-156", start_time="11:00", date="2027-10-08") → **BOOKED** · B-0084 · group I · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-08 11:00, 4 ticket(s) · $57.72 · 0.00s

```text
Booked. Booking ID: B-0084 (group I)
The Royal Albatross - Premium Tall Ship Experience (A-SIN-156), 2027-10-08 11:00 · Vik, Idris, Mei, Fiona
Price: $57.72
Cancellation fee 20% of the ticket price ($2.89 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:02:26]
```

**6. `book_attraction`**(travellers=["Ivy", "Iris", "Karin", "Lars"], group="O", attraction_id="A-SIN-156", start_time="15:00", date="2027-10-08") → **BOOKED** · B-0085 · group O · The Royal Albatross - Premium Tall Ship Experience (A-SIN-156) 2027-10-08 15:00, 4 ticket(s) · $57.72 · 0.00s

```text
Booked. Booking ID: B-0085 (group O)
The Royal Albatross - Premium Tall Ship Experience (A-SIN-156), 2027-10-08 15:00 · Ivy, Iris, Karin, Lars
Price: $57.72
Cancellation fee 20% of the ticket price ($2.89 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:05:26]
```

**7. `book_attraction`**(travellers=["Gus", "Marco", "Uma", "Sami"], attraction_id="A-CAN-30", group="A", date="2027-10-05", start_time="08:30") → **BOOKED** · B-0086 · group A · Pearl River Night Cruise Terminal (A-CAN-30) 2027-10-05 08:30, 4 ticket(s) · $26.60 · earned GUAHOME10 · 0.00s

```text
Booked. Booking ID: B-0086 (group A)
Pearl River Night Cruise Terminal (A-CAN-30), 2027-10-05 08:30 · Gus, Marco, Uma, Sami
Price: $26.60
Cancellation fee 20% of the ticket price ($1.33 per ticket)
Promotion: you now have 10% off further AW, FX, GA, GD, RA or XA flights from Guangzhou with promo code GUAHOME10. The code is valid for 205 minutes, until 2027-08-02 20:33:26.
[This call took 3 min. Time now: 2027-08-02 17:08:26]
```

_Booked so far:_ A $2,280.62 · B $1,833.82 · C $1,058.68 · D $2,209.15 · E $1,908.83 · F $2,224.15 · G $1,143.15 · H $2,455.37 · I $2,679.99 · J $1,234.64 · K $795.95 · L $1,594.76 · M $2,104.80 · N $1,329.75 · O $1,632.39 (fees $0.00)

### Step 29 · 27:20 · agent +$0.1091 (362.9k in, 633 out, 48.8s) · total so far $4.0591 · thinking and writing 49 s of benchmark time, until 2027-08-02 17:09:15

**1. `cancel_booking`**(booking_id="B-0056") → **CANCELLED** · B-0056 cancelled, fee $63.75 · 0.00s

```text
Cancelled B-0056. Fee charged: $63.75. Refunded: $573.75.
[Your thinking and writing took 49 s. This call took 2 min. Time now: 2027-08-02 17:11:15]
```

**2. `book_hotel`**(check_in="2027-10-07", group="K", check_out="2027-10-11", hotel_id="H-SMF-134", rooms=[{"guests": ["Carlos"], "room_type": "single"}, {"guests": ["Bea"], "room_type": "single"}, {"guests": ["Pavel"], "room_type": "single"}, {"room_type": "single", "guests": ["Lena"]}]) → **BOOKED** · B-0087 · group K · Sacramento Boutique Resort 134 (H-SMF-134) 2027-10-07 to 2027-10-11, 4 room(s) · $810.00 · 0.00s

<details><summary>Result (9 lines, 380 characters)</summary>

```text
Booked. Booking ID: B-0087 (group K)
Sacramento Boutique Resort 134 (H-SMF-134), 2027-10-07 to 2027-10-11 (4 night(s))
single: Carlos · $202.50
single: Bea · $202.50
single: Pavel · $202.50
single: Lena · $202.50
Price: $810.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 17:14:15]
```

</details>

**3. `book_hotel`**(check_out="2027-10-08", hotel_id="H-CAN-187", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"guests": ["Sven"], "room_type": "single"}, {"guests": ["Rosa"], "room_type": "single"}, {"room_type": "single", "guests": ["Soren"]}], group="C", check_in="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: Meiji Hakata Tower Chuo Tenjin has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 17:17:15]
```

**4. `book_attraction`**(travellers=["Gus", "Marco", "Uma", "Sami"], group="A", attraction_id="A-CAN-33", start_time="09:00", date="2027-10-06") → **BOOKED** · B-0088 · group A · Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33) 2027-10-06 09:00, 4 ticket(s) · $2.76 · 0.00s

```text
Booked. Booking ID: B-0088 (group A)
Guangzhou Rongcheng Cultural & Leisure Complex (A-CAN-33), 2027-10-06 09:00 · Gus, Marco, Uma, Sami
Price: $2.76
Cancellation fee 20% of the ticket price ($0.14 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:20:15]
```

**5. `book_attraction`**(travellers=["Carlos", "Bea", "Pavel", "Lena"], date="2027-10-09", group="K", attraction_id="A-SMF-19", start_time="08:30") → **BOOKED** · B-0089 · group K · Willow Glen Heritage Trail & Riverwalk Express Tour (A-SMF-19) 2027-10-09 08:30, 4 ticket(s) · $0.00 · 0.00s

```text
Booked. Booking ID: B-0089 (group K)
Willow Glen Heritage Trail & Riverwalk Express Tour (A-SMF-19), 2027-10-09 08:30 · Carlos, Bea, Pavel, Lena
Price: $0.00
Cancellation fee 20% of the ticket price ($0.00 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:23:15]
```

**6. `book_attraction`**(attraction_id="A-SMF-142", start_time="14:00", date="2027-10-08", group="L", travellers=["Priya", "Zane", "Aiko", "Quinn"]) → **BOOKED** · B-0090 · group L · Sacramento Soul & Storytelling Center (A-SMF-142) 2027-10-08 14:00, 4 ticket(s) · $14.88 · 0.00s

```text
Booked. Booking ID: B-0090 (group L)
Sacramento Soul & Storytelling Center (A-SMF-142), 2027-10-08 14:00 · Priya, Zane, Aiko, Quinn
Price: $14.88
Cancellation fee 20% of the ticket price ($0.74 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:26:15]
```

**7. `book_attraction`**(group="D", start_time="18:00", date="2027-10-06", attraction_id="A-SMF-126", travellers=["Hana", "Nadia", "Paolo", "Dana"]) → **BOOKED** · B-0091 · group D · Echoes of the East Gallery (A-SMF-126) 2027-10-06 18:00, 4 ticket(s) · $30.08 · 0.00s

```text
Booked. Booking ID: B-0091 (group D)
Echoes of the East Gallery (A-SMF-126), 2027-10-06 18:00 · Hana, Nadia, Paolo, Dana
Price: $30.08
Cancellation fee 20% of the ticket price ($1.50 per ticket)
[This call took 3 min. Time now: 2027-08-02 17:29:15]
```

_Booked so far:_ A $2,283.38 · B $1,833.82 · C $1,058.68 · D $1,665.48 · E $1,908.83 · F $2,224.15 · G $1,143.15 · H $2,455.37 · I $2,679.99 · J $1,234.64 · K $1,605.95 · L $1,609.64 · M $2,104.80 · N $1,329.75 · O $1,632.39 (fees $63.75)

### Step 30 · 27:46 · agent +$0.1048 (366.9k in, 805 out, 25.9s) · total so far $4.1639 · thinking and writing 26 s of benchmark time, until 2027-08-02 17:29:41

**1. `search_hotels`**(top_k=30, min_rating=6.5, check_out="2027-10-08", sort_by="price", min_stars=3, city="Guangzhou", check_in="2027-10-05") → ok · 0.01s

<details><summary>Result (152 lines, 23,879 characters)</summary>

```text
160 result(s):

H-CAN-6 · Marine Retreat Park · 3★ · rating 8.2 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $153.00 · standard double $204.00 · standard twin $204.00 · triple $265.20 · family $326.40
Free cancellation

H-CAN-168 · Canal Court Chuo · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10
Free cancellation

H-CAN-48 · Ohori Inn Minami · 3★ · rating 9.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10 · family $331.20
Free cancellation

H-CAN-17 · Sun Gallery Bay · 3★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $155.25 · standard double $207.00 · standard twin $207.00 · triple $269.10 · family $331.20
Free cancellation

H-CAN-70 · Bay Residence Hakata · 3★ · rating 7.2 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $157.50 · standard double $210.00 · standard twin $210.00 · triple $273.00 · family $336.00
Free cancellation

H-CAN-127 · Bay Mansion Nakasu · 3★ · rating 6.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $157.50 · standard double $210.00 · standard twin $210.00 · triple $273.00 · family $336.00
Free cancellation

H-CAN-64 · Marine Court Hakata · 3★ · rating 7.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $160.16 · standard double $213.54 · standard twin $213.54 · triple $277.60 · family $341.67
Free cancellation

H-CAN-67 · Royal Inn Park · 3★ · rating 8.8 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $162.00 · standard double $216.00 · standard twin $216.00 · triple $280.80 · family $345.60
Free cancellation

H-CAN-46 · Island Retreat Bay · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $166.50 · standard double $222.00 · standard twin $222.00 · triple $288.60
Free cancellation

H-CAN-177 · Canal Court Hakata · 3★ · rating 10.0 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $168.75 · standard double $225.00 · standard twin $225.00 · triple $292.50 · family $360.00
Free cancellation

H-CAN-187 · Meiji Hakata Tower Chuo Tenjin · 3★ · rating 7.4 · Guangzhou – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-08 (3 night(s)), total per room: single $168.75 · standard double $225.00 · standard twin $225.00 · triple $292.50 · family $360.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-25 · Canal Plaza District · 3.5★ · rating 8.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $175.50 · standard double $234.00 · standard twin $234.00 · deluxe double $327.60 · deluxe twin $327.60 · triple $304.20 · family $374.40
Free cancellation

H-CAN-161 · Ocean Gallery Chuo · 3★ · rating 7.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $175.50 · standard double $234.00 · standard twin $234.00
Free cancellation

H-CAN-92 · Tenjin Tower Center · 3★ · rating 8.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $177.75 · standard double $237.00 · standard twin $237.00 · triple $308.10 · family $379.20
Free cancellation

H-CAN-165 · Royal Residence Center · 3★ · rating 7.8 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-05–2027-10-08 (3 night(s)), total per room: single $180.00 · standard double $240.00 · standard twin $240.00 · triple $312.00
Free cancellation

H-CAN-10 · Canal Garden Bay · 3.5★ · rating 6.8 · Guangzhou – north-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $182.07 · standard double $242.77 · standard twin $242.77 · deluxe double $339.87 · deluxe twin $339.87 · triple $315.60 · family $388.43
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-144 · Hakata Court Fukuoka · 3★ · rating 10.0 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $182.25 · standard double $243.00 · standard twin $243.00 · triple $315.90 · family $388.80
Free cancellation

H-CAN-89 · Grand House Minami · 3.5★ · rating 8.6 · Guangzhou – south-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $183.68 · standard double $244.91 · standard twin $244.91 · deluxe double $342.87 · deluxe twin $342.87 · triple $318.38
Free cancellation

H-CAN-77 · Gion Marine Palace Minami Tenjin · 3.5★ · rating 8.4 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $185.71 · standard double $247.61 · standard twin $247.61 · deluxe double $346.65 · deluxe twin $346.65 · triple $321.89 · family $396.17
Free cancellation

H-CAN-98 · Momochi Royal Inn Nakasu Gion · 3★ · rating 9.0 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $186.75 · standard double $249.00 · standard twin $249.00 · family $398.40
Free cancellation

H-CAN-76 · Royal Hotel Hakata · 3★ · rating 8.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $186.75 · standard double $249.00 · standard twin $249.00 · triple $323.70
Free cancellation

H-CAN-101 · Nishijin Tower Tenjin · 3.5★ · rating 9.0 · Guangzhou – north-east · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $193.50 · standard double $258.00 · standard twin $258.00 · deluxe double $361.20 · deluxe twin $361.20 · triple $335.40
Free cancellation

H-CAN-146 · Sumiyoshi Hakata Tower Chuo Tenjin · 3.5★ · rating 7.6 · Guangzhou – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $193.50 · standard double $258.00 · standard twin $258.00 · deluxe double $361.20 · deluxe twin $361.20 · triple $335.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CAN-24 · Sun Palace Park · 4★ · rating 9.4 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $193.53 · standard double $258.04 · standard twin $258.04 · deluxe double $361.25 · deluxe twin $361.25 · triple $335.45 · family $412.86 · suite $645.10
Free cancellation

H-CAN-190 · Emerald Loft Gion · 3.5★ · rating 8.6 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $195.75 · standard double $261.00 · standard twin $261.00 · deluxe double $365.40 · deluxe twin $365.40 · triple $339.30
Free cancellation

H-CAN-93 · Sun Court Chuo · 3★ · rating 8.4 · Guangzhou – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $195.75 · standard double $261.00 · standard twin $261.00 · triple $339.30 · family $417.60
Free cancellation

H-CAN-62 · Island Hotel Bay · 3.5★ · rating 8.2 · Guangzhou – north-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $196.99 · standard double $262.65 · standard twin $262.65 · deluxe double $367.71 · deluxe twin $367.71 · family $420.25
Free cancellation

H-CAN-179 · Marine Oasis Gion · 3.5★ · rating 9.2 · Guangzhou – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $198.00 · standard double $264.00 · standard twin $264.00 · deluxe double $369.60 · deluxe twin $369.60 · triple $343.20 · family $422.40
Free cancellation

H-CAN-83 · Nishijin Mansion Bay · 3.5★ · rating 7.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $200.25 · standard double $267.00 · standard twin $267.00 · deluxe double $373.80 · deluxe twin $373.80 · triple $347.10 · family $427.20
Free cancellation

H-CAN-184 · Hakata Palace Nishijin · 3.5★ · rating 7.6 · Guangzhou – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $200.25 · standard double $267.00 · standard twin $267.00 · deluxe double $373.80 · deluxe twin $373.80 · triple $347.10
Free cancellation
[Your thinking and writing took 26 s. This call took 4 min. Time now: 2027-08-02 17:33:41]
```

</details>

**2. `book_hotel`**(check_in="2027-10-05", rooms=[{"guests": ["Boris"], "room_type": "single"}, {"room_type": "single", "guests": ["Sven"]}, {"room_type": "single", "guests": ["Rosa"]}, {"room_type": "single", "guests": ["Soren"]}], group="C", check_out="2027-10-08", hotel_id="H-CAN-161") → **BOOKED** · B-0092 · group C · Ocean Gallery Chuo (H-CAN-161) 2027-10-05 to 2027-10-08, 4 room(s) · $702.00 · 0.00s

<details><summary>Result (9 lines, 287 characters)</summary>

```text
Booked. Booking ID: B-0092 (group C)
Ocean Gallery Chuo (H-CAN-161), 2027-10-05 to 2027-10-08 (3 night(s))
single: Boris · $175.50
single: Sven · $175.50
single: Rosa · $175.50
single: Soren · $175.50
Price: $702.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:36:41]
```

</details>

**3. `cancel_booking`**(booking_id="B-0060") → **CANCELLED** · B-0060 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0060. Fee charged: $0.00. Refunded: $704.16.
[This call took 2 min. Time now: 2027-08-02 17:38:41]
```

**4. `book_flight`**(passengers=[{"seat": "window", "name": "Uma"}, {"seat": "any", "name": "Gus"}, {"name": "Marco", "seat": "any"}, {"name": "Sami", "seat": "any"}], discount_code="GUAHOME10", group="A", date="2027-10-07", flight_number="XA 2334") → **BOOKED** · B-0093 · group A · flight XA 2334 2027-10-07 Guangzhou → Beijing, 4 passenger(s) · $633.74 · code GUAHOME10 used (−$70.42) · 0.00s

```text
Booked. Booking ID: B-0093 (group A)
Flight XA 2334, 2027-10-07, Guangzhou 06:59 → Beijing 10:08
Uma: 8A (window) · Gus: 8B (middle) · Marco: 8E (middle) · Sami: 9B (middle)
Price: $633.74 (promo code GUAHOME10 applied: −$70.42)
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:41:41]
```

**5. `cancel_booking`**(booking_id="B-0076") → **CANCELLED** · B-0076 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0076. Fee charged: $0.00. Refunded: $555.52.
[This call took 2 min. Time now: 2027-08-02 17:43:41]
```

**6. `book_flight`**(discount_code="GUAHOME10", flight_number="FX 8816", date="2027-10-08", passengers=[{"seat": "aisle", "name": "Bruno"}, {"seat": "window", "name": "Kira"}, {"name": "Wen", "seat": "any"}, {"name": "Diego", "seat": "any"}], group="H") → **BOOKED** · B-0094 · group H · flight FX 8816 2027-10-08 Guangzhou → Chongqing, 4 passenger(s) · $499.97 · code GUAHOME10 used (−$55.55) · 0.00s

```text
Booked. Booking ID: B-0094 (group H)
Flight FX 8816, 2027-10-08, Guangzhou 19:14 → Chongqing 21:00
Bruno: 16C (aisle) · Kira: 16A (window) · Wen: 16B (middle) · Diego: 16E (middle)
Price: $499.97 (promo code GUAHOME10 applied: −$55.55)
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:46:41]
```

**7. `cancel_booking`**(booking_id="B-0078") → **CANCELLED** · B-0078 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0078. Fee charged: $0.00. Refunded: $409.96.
[This call took 2 min. Time now: 2027-08-02 17:48:41]
```

**8. `book_flight`**(group="J", discount_code="GUAHOME10", flight_number="FX 8816", passengers=[{"name": "Malik", "seat": "aisle"}, {"seat": "any", "name": "Yara"}, {"name": "Ahmed", "seat": "any"}, {"name": "Ravi", "seat": "any"}], date="2027-10-07") → **BOOKED** · B-0095 · group J · flight FX 8816 2027-10-07 Guangzhou → Chongqing, 4 passenger(s) · $368.96 · code GUAHOME10 used (−$41.00) · 0.00s

```text
Booked. Booking ID: B-0095 (group J)
Flight FX 8816, 2027-10-07, Guangzhou 19:14 → Chongqing 21:00
Malik: 3C (aisle) · Yara: 3B (middle) · Ahmed: 3E (middle) · Ravi: 4B (middle)
Price: $368.96 (promo code GUAHOME10 applied: −$41.00)
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:51:41]
```

**9. `cancel_booking`**(booking_id="B-0080") → **CANCELLED** · B-0080 cancelled, fee $0.00 · 0.00s

```text
Cancelled B-0080. Fee charged: $0.00. Refunded: $395.40.
[This call took 2 min. Time now: 2027-08-02 17:53:41]
```

**10. `book_flight`**(flight_number="FX 8816", group="M", date="2027-10-09", passengers=[{"seat": "aisle", "name": "Henrik"}, {"seat": "any", "name": "Nico"}, {"name": "Tomas", "seat": "any"}, {"name": "Dmitri", "seat": "any"}], discount_code="GUAHOME10") → **BOOKED** · B-0096 · group M · flight FX 8816 2027-10-09 Guangzhou → Chongqing, 4 passenger(s) · $355.86 · code GUAHOME10 used (−$39.54) · 0.00s

```text
Booked. Booking ID: B-0096 (group M)
Flight FX 8816, 2027-10-09, Guangzhou 19:14 → Chongqing 21:00
Henrik: 9C (aisle) · Nico: 9B (middle) · Tomas: 9E (middle) · Dmitri: 10B (middle)
Price: $355.86 (promo code GUAHOME10 applied: −$39.54)
Free cancellation
[This call took 3 min. Time now: 2027-08-02 17:56:41]
```

**Error:** hermes: HTTP 402: [{
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.goo

_Booked so far:_ A $2,212.96 · B $1,833.82 · C $1,760.68 · D $1,665.48 · E $1,908.83 · F $2,224.15 · G $1,143.15 · H $2,399.82 · I $2,679.99 · J $1,193.64 · K $1,605.95 · L $1,609.64 · M $2,065.26 · N $1,329.75 · O $1,632.39 (fees $63.75)

## Error

**hermes: HTTP 402: [{
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.goo**

```text

```

_End: error._

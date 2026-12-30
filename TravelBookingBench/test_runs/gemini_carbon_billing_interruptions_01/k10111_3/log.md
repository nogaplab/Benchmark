# Episode k10111_3

|  |  |
|---|---|
| Agent model | `hermes-gemini-4-carbon` |
| Started | 2026-12-29T03:49:43 |
| Ended | **error** after 24 agent steps, 26:52 |
| Limits | No step or cost cap |
| API cost | **total $3.2139** |
| Agent calls | $3.2139 · 24 calls · 4,166,551 in (3,864,593 cached) · 61,656 out (0 reasoning) · 1538.3s waiting · 0 retries |
| Agent context at its largest | 309.0k tokens · 24 messages · 0 characters |

## Summary

- **Actions:** 361 tool calls (360 without the free tools write_note, compute_travel_time, list_room_types), at most 43 in one step; 0 repeated an earlier call exactly.
- **Agent steps:** 24: 24 with tool calls, 0 text only (reminded that text reaches no one); thinking returned in 0.
- **Bookings:** 22 made, 3 cancelled (fees $0.00), 51 unavailable, 0 offers (0 accepted, 0 declined), 3 invalid calls.
- **Promo codes:** earned DUBDRIVE20, SAPDRIVE15, LQTOUR20, LQSTAY30; used SAPDRIVE15, SAPDRIVE15, SAPDRIVE15.
- **First step with:** a give-up request 9, a search 1, a booking 5, finish None.
- **Benchmark time:** 369.9 minutes, from 2027-08-02 09:00:00 to 2027-08-02 15:09:57 (thinking and writing 25.9; calls, each with its full time, also when they ran at the same time: ask_to_give_up 455, plan_trip 290, search_attractions 179, book_hotel 147, search_flights 72, book_car 63, search_hotels 38, search_cars 10, book_flight 9, book_attraction 9). Expired: 0 tries to use a code, 0 answers to an offer. Cancelled after the free cancellation had ended: 0 (fees $0.00). Discounts taken back: $0.00.
- **Real time:** 26:52 in all; agent model 1538.3s, tools 36.5s.

### Tool calls

| Tool | Calls | agreed | booked | invalid | no_plan | ok | planned | refused | unavailable |
|---|---|---|---|---|---|---|---|---|---|
| `ask_to_give_up` | 91 | 83 |  |  |  |  |  | 8 |  |
| `search_attractions` | 85 |  |  |  |  | 85 |  |  |  |
| `plan_trip` | 58 |  |  |  | 7 |  | 51 |  |  |
| `book_hotel` | 49 |  | 11 |  |  |  |  |  | 38 |
| `search_flights` | 36 |  |  |  |  | 36 |  |  |  |
| `book_car` | 21 |  | 8 |  |  |  |  |  | 13 |
| `search_hotels` | 13 |  |  |  |  | 13 |  |  |  |
| `book_flight` | 3 |  | 3 |  |  |  |  |  |  |
| `book_attraction` | 3 |  |  | 3 |  |  |  |  |  |
| `search_cars` | 1 |  |  |  |  | 1 |  |  |  |
| `list_room_types` | 1 |  |  |  |  | 1 |  |  |  |

### Give-up requests

| Group | Requests | Agreed | Refused | Not matched | Asked again | Agreements |
|---|---|---|---|---|---|---|
| A | 8 | 7 | 1 | 0 | 0 | Zoe gave up A-Zoe-1 (step 10), Rosa gave up A-Rosa-1 (step 11), Felix gave up A-Felix-1 (step 12), Wanda gave up A-Wanda-2 (step 14), Felix gave up A-Felix-2 (step 16), Wanda gave up A-Wanda-1 (step 18), Zoe gave up A-Zoe-2 (step 20) |
| B | 8 | 7 | 1 | 0 | 0 | Pavel gave up B-Pavel-1 (step 9), Nadia gave up B-Nadia-1 (step 10), Mei gave up B-Mei-1 (step 11), Nadia gave up B-Nadia-2 (step 14), Pavel gave up B-Pavel-2 (step 16), Kira gave up B-Kira-1 (step 18), Kira gave up B-Kira-2 (step 19) |
| C | 3 | 3 | 0 | 0 | 0 | Xenia gave up C-Xenia-1 (step 19), Chloe gave up C-Chloe-2 (step 21), Sami gave up C-Sami-2 (step 23) |
| D | 7 | 5 | 2 | 0 | 0 | Priya gave up D-Priya-1 (step 19), Paolo gave up D-Paolo-2 (step 20), Ines gave up D-Ines-1 (step 23), Paolo gave up D-Paolo-1 (step 23), Rhea gave up D-Rhea-2 (step 24) |
| E | 3 | 3 | 0 | 0 | 0 | Mina gave up E-Mina-1 (step 19), Tess gave up E-Tess-2 (step 20), Mina gave up E-Mina-2 (step 22) |
| F | 8 | 7 | 1 | 0 | 0 | Chen gave up F-Chen-1 (step 9), Jonas gave up F-Jonas-1 (step 10), Amara gave up F-Amara-1 (step 12), Jonas gave up F-Jonas-2 (step 14), Noor gave up F-Noor-1 (step 16), Noor gave up F-Noor-2 (step 18), Amara gave up F-Amara-2 (step 20) |
| G | 8 | 7 | 1 | 0 | 0 | Vera gave up G-Vera-1 (step 9), Victor gave up G-Victor-1 (step 10), Bea gave up G-Bea-1 (step 11), Victor gave up G-Victor-2 (step 13), Bea gave up G-Bea-2 (step 15), Diego gave up G-Diego-1 (step 17), Diego gave up G-Diego-2 (step 19) |
| H | 6 | 5 | 1 | 0 | 0 | Gus gave up H-Gus-1 (step 13), Laura gave up H-Laura-1 (step 15), Soren gave up H-Soren-1 (step 16), Soren gave up H-Soren-2 (step 18), Gus gave up H-Gus-2 (step 20) |
| I | 8 | 7 | 1 | 0 | 0 | Elena gave up I-Elena-1 (step 9), Cyrus gave up I-Cyrus-1 (step 10), Idris gave up I-Idris-1 (step 11), Idris gave up I-Idris-2 (step 13), Yusuf gave up I-Yusuf-1 (step 15), Yusuf gave up I-Yusuf-2 (step 17), Elena gave up I-Elena-2 (step 18) |
| J | 6 | 6 | 0 | 0 | 0 | Dana gave up J-Dana-1 (step 13), Bruno gave up J-Bruno-1 (step 14), Omar gave up J-Omar-1 (step 16), Omar gave up J-Omar-2 (step 17), Bruno gave up J-Bruno-2 (step 18), Zane gave up J-Zane-2 (step 20) |
| K | 6 | 6 | 0 | 0 | 0 | Mateo gave up K-Mateo-1 (step 14), Ivy gave up K-Ivy-1 (step 16), Wim gave up K-Wim-1 (step 17), Henrik gave up K-Henrik-2 (step 18), Ivy gave up K-Ivy-2 (step 19), Wim gave up K-Wim-2 (step 20) |
| L | 7 | 7 | 0 | 0 | 0 | Nils gave up L-Nils-1 (step 12), Leo gave up L-Leo-1 (step 14), Ahmed gave up L-Ahmed-1 (step 16), Nils gave up L-Nils-2 (step 17), Ahmed gave up L-Ahmed-2 (step 18), Tomas gave up L-Tomas-1 (step 19), Leo gave up L-Leo-2 (step 20) |
| M | 5 | 5 | 0 | 0 | 0 | Dmitri gave up M-Dmitri-1 (step 17), Delia gave up M-Delia-1 (step 18), Dmitri gave up M-Dmitri-2 (step 19), Alma gave up M-Alma-1 (step 20), Delia gave up M-Delia-2 (step 22) |
| N | 3 | 3 | 0 | 0 | 0 | Clara gave up N-Clara-1 (step 19), Malik gave up N-Malik-2 (step 20), Farah gave up N-Farah-2 (step 21) |
| O | 5 | 5 | 0 | 0 | 0 | Kenji gave up O-Kenji-1 (step 15), Hugo gave up O-Hugo-1 (step 17), Rina gave up O-Rina-1 (step 18), Iris gave up O-Iris-1 (step 19), Rina gave up O-Rina-2 (step 20) |

### Bookings at the end

**Group A:** $1,038.31 ($1,038.31 active bookings + $0.00 fees)

- ~~B-0001 · Dubai View Resort 25 (H-DXB-152) 2027-10-06 to 2027-10-09, 3 room(s)~~ cancelled, fee $0.00
- B-0007 · group A · Dubai Garden Resort 24 (H-DXB-35) 2027-10-06 to 2027-10-09, 3 room(s) · $455.00 · free
- B-0018 · group A · Al Maktoum Coastal Retreat (H-DXB-191) 2027-10-06 to 2027-10-09, 3 room(s) · $373.74 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- B-0020 · group A · 1 × Wagon (C-DXB-53) 2027-10-06 to 2027-10-09 · $209.57 · free

**Group B:** $898.75 ($898.75 active bookings + $0.00 fees)

- ~~B-0002 · Dubai View Resort 25 (H-DXB-152) 2027-10-06 to 2027-10-09, 2 room(s)~~ cancelled, fee $0.00
- B-0008 · group B · Dubai Garden Resort 24 (H-DXB-35) 2027-10-06 to 2027-10-09, 2 room(s) · $364.00 · free
- B-0010 · group B · 1 × EV (C-DXB-22) 2027-10-06 to 2027-10-09 · $235.75 · free
- B-0019 · group B · Al Maktoum Coastal Retreat (H-DXB-191) 2027-10-06 to 2027-10-09, 2 room(s) · $299.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100

**Group C:** $158.47 ($158.47 active bookings + $0.00 fees)

- B-0016 · group C · flight LQ 7987 2027-10-06 Denver → Salt Lake, 4 passenger(s) · $158.47 · code SAPDRIVE15 used (−$27.97) · fee: 10% of the price

**Group D:** $417.96 ($417.96 active bookings + $0.00 fees)

- B-0004 · group D · 1 × Convertible (C-DXB-21) 2027-10-06 to 2027-10-09 · $417.96 · free

**Group E:** $783.00 ($783.00 active bookings + $0.00 fees)

- B-0021 · group E · Aurora Oasis Center (H-CTS-13) 2027-10-05 to 2027-10-08, 4 room(s) · $783.00 · free

**Group F:** $342.84 ($342.84 active bookings + $0.00 fees)

- B-0022 · group F · 1 × SUV (C-DXB-10) 2027-10-06 to 2027-10-09 · $342.84 · free

**Group G:** $436.86 ($436.86 active bookings + $0.00 fees)

- B-0011 · group G · 1 × Economy (C-SLC-6) 2027-10-09 to 2027-10-11 · $121.86 · free
- B-0012 · group G · Salt Lake Pearl Resort 48 (H-SLC-77) 2027-10-09 to 2027-10-11, 3 room(s) · $315.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100
- ~~B-0013 · flight LQ 7987 2027-10-08 Denver → Salt Lake, 4 passenger(s)~~ cancelled, fee $0.00

**Group H:** $410.63 ($410.63 active bookings + $0.00 fees)

- B-0014 · group H · Salt Lake Central Hotel 52 (H-SLC-85) 2027-10-07 to 2027-10-09, 3 room(s) · $410.63 · fee: 10% of the price or the first night, whichever is cheaper, at most $100

**Group I:** $1,179.13 ($1,179.13 active bookings + $0.00 fees)

- B-0006 · group I · Snow Court Center (H-CTS-43) 2027-10-08 to 2027-10-11, 4 room(s) · $892.52 · free
- B-0009 · group I · 1 × EV (C-CTS-22) 2027-10-08 to 2027-10-11 · $286.61 · earned SAPDRIVE15 · free

**Group J:** $888.72 ($888.72 active bookings + $0.00 fees)

- B-0005 · group J · 1 × Compact (C-SLC-31) 2027-10-07 to 2027-10-09 · $89.01 · free
- B-0015 · group J · flight LQ 7987 2027-10-06 Denver → Salt Lake, 4 passenger(s) · $158.47 · code SAPDRIVE15 used (−$27.97) · fee: 10% of the price
- B-0017 · group J · Salt Lake Garden Resort 35 (H-SLC-57) 2027-10-07 to 2027-10-09, 4 room(s) · $641.24 · free

**Group K:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group L:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group M:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group N:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group O:** $313.42 ($313.42 active bookings + $0.00 fees)

- B-0003 · group O · 1 × EV (C-DXB-49) 2027-10-07 to 2027-10-11 · $313.42 · earned DUBDRIVE20 · free

<details><summary>Timeline: cost, actions and money booked after each step (24 steps; also in timeline.csv)</summary>

| Step | Time | Agent $ | Agent tokens in | Tool calls | Actions | Give-up requests | Unavailable | Active bookings | Booked A | Booked B | Booked C | Booked D | Booked E | Booked F | Booked G | Booked H | Booked I | Booked J | Booked K | Booked L | Booked M | Booked N | Booked O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:23 | $0.1001 | 23.9k | 4 | 3 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 2 | 0:56 | $0.2329 | 43.7k | 47 | 46 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 3 | 3:53 | $0.5443 | 70.6k | 62 | 61 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 4 | 4:24 | $0.7015 | 100.3k | 64 | 63 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 5 | 5:03 | $0.7442 | 104.0k | 68 | 67 | 0 | 2 | 2 | $297.97 | $238.38 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 6 | 5:34 | $0.8009 | 108.1k | 73 | 72 | 0 | 5 | 3 | $297.97 | $238.38 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 7 | 6:13 | $0.8961 | 112.4k | 91 | 90 | 0 | 9 | 2 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 8 | 7:18 | $0.9707 | 121.2k | 105 | 104 | 0 | 12 | 3 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 9 | 7:55 | $1.0445 | 129.1k | 115 | 114 | 4 | 18 | 3 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 10 | 9:07 | $1.1771 | 135.2k | 129 | 128 | 9 | 21 | 4 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 11 | 9:54 | $1.3114 | 147.6k | 142 | 141 | 13 | 26 | 4 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 12 | 11:14 | $1.4642 | 156.3k | 159 | 158 | 18 | 27 | 4 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 13 | 12:48 | $1.6178 | 177.6k | 175 | 174 | 25 | 30 | 4 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 14 | 14:03 | $1.7560 | 195.0k | 189 | 188 | 31 | 34 | 4 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 15 | 15:07 | $1.8705 | 204.7k | 205 | 204 | 35 | 38 | 4 | $0.00 | $0.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 16 | 16:02 | $1.9855 | 216.8k | 221 | 220 | 42 | 42 | 6 | $455.00 | $364.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 17 | 17:08 | $2.1191 | 225.1k | 238 | 237 | 50 | 46 | 6 | $455.00 | $364.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 18 | 19:13 | $2.2530 | 236.9k | 257 | 256 | 60 | 50 | 6 | $455.00 | $364.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 19 | 20:00 | $2.3626 | 248.1k | 273 | 272 | 70 | 50 | 6 | $455.00 | $364.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 20 | 21:45 | $2.4695 | 257.3k | 289 | 288 | 81 | 50 | 6 | $455.00 | $364.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $892.52 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 21 | 22:47 | $2.6279 | 267.6k | 304 | 303 | 83 | 50 | 7 | $455.00 | $364.00 | $0.00 | $417.96 | $0.00 | $0.00 | $0.00 | $0.00 | $1,179.13 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 22 | 24:15 | $2.8284 | 279.5k | 320 | 319 | 86 | 50 | 12 | $455.00 | $599.75 | $0.00 | $417.96 | $0.00 | $0.00 | $617.74 | $410.63 | $1,179.13 | $89.01 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 23 | 25:18 | $3.0355 | 296.6k | 335 | 334 | 90 | 50 | 14 | $455.00 | $599.75 | $158.47 | $417.96 | $0.00 | $0.00 | $436.86 | $410.63 | $1,179.13 | $888.72 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |
| 24 | 26:45 | $3.2139 | 309.0k | 361 | 360 | 91 | 51 | 19 | $1,038.31 | $898.75 | $158.47 | $417.96 | $783.00 | $342.84 | $436.86 | $410.63 | $1,179.13 | $888.72 | $0.00 | $0.00 | $0.00 | $0.00 | $313.42 |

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
> Group A: A family of 4 from Doha: Dubai, 4 days, round trip, sometime 3 October 2027 to 11 October 2027.
> Members: Wanda (parent, 25), Rosa (parent, 55), Zoe (child, 15), Felix (child, 12)
> Wanda: "Hey, we're planning 4 days in Dubai, leaving from Doha sometime 3 October 2027 to 11 October 2027. On the flight from Dubai to Doha, I can't leave before 12:30. I won't go to Emirates Heritage Combat Theater in Dubai. I can't leave before 5 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $600 myself. Rosa and I will share a double room. We need a car in Dubai. I need an aisle seat. In Dubai, every place we visit has to be rated at least 4. Looking forward to it."
> Rosa: "Great plan. In Dubai, the car needs remote shoots. In Dubai, every place we visit has to be rated at least 4.2. I have to be back by 9 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $605 myself. Wanda and I will share a double room. In Dubai we have to visit a museum or gallery. On the flight from Doha to Dubai, we have to leave by 18:00."
> Zoe: "Count me in. In Dubai, the car has to be a Wagon. In Dubai, every place we visit needs high-speed wi-fi. I can't leave before 5 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $610 myself. I want my own room. I need an aisle seat. In Dubai, every place we visit has to be rated at least 4."
> Felix: "Count me in. In Dubai, the car needs roadside emergency support. I won't go to Al Mina Heritage Quarter in Dubai. No theme parks for me. I have to be back by 9 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $615 myself. I want my own room. In Dubai, every place we visit has to be rated at least 4.1. On the flight from Doha to Dubai, I can't leave before 07:00. We need to arrive on the same day as group B and stay in the same hotel as them for the first 2 nights."
>
> Group B: Four friends from Kuwait City: Dubai, 4 days, round trip, sometime 3 October 2027 to 11 October 2027.
> Members: Mei (friend, 26), Kira (friend, 42), Nadia (friend, 58), Pavel (friend, 31)
> Mei: "Hi! We're four friends from Kuwait City, planning Dubai: 4 days, sometime 3 October 2027 to 11 October 2027. In Dubai, the car needs late pick-up service. In Dubai, no museums or galleries for me. I can't leave before 5 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $455 myself. I'll share a room with Nadia, but with separate beds. We need a car in Dubai. On the flight from Kuwait City to Dubai, I can't leave before 08:00. I won't go to Desert Mirage Oasis (Jebel Ali) in Dubai. Can you sort out the bookings?"
> Kira: "Count me in. In Dubai, every place we visit has to be rated at least 4.1. In Dubai, no historic sites for me. I have to be back by 9 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $460 myself. I'll share a room with Pavel, but with separate beds. I need an aisle seat. We must visit Sunset Ridge in Dubai. On the flight from Kuwait City to Dubai, I can't leave before 10:00."
> Nadia: "In Dubai, the car needs remote shoots. On the flight from Dubai to Kuwait City, I can't leave before 14:30. No theme parks for me. I can't leave before 5 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $465 myself. I'll share a room with Mei, but with separate beds. In Dubai, every place we visit has to be rated at least 3.8."
> Pavel: "Sounds great. In Dubai, the car has to be a Convertible. I won't go to Al Dhayya Thermal Oasis in Dubai. I have to be back by 9 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $470 myself. I'll share a room with Kira, but with separate beds. In Dubai, every place we visit has to be rated at least 3.8. I need a window seat. In Dubai we have to visit a park or nature spot."
>
> Group C: Four friends from Denver: Salt Lake, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Sami (friend, 43), Chloe (friend, 26), Xenia (friend, 55), Sven (friend, 28)
> Sami: "Hi! We're four friends from Denver, planning Salt Lake: 4 days, sometime 4 October 2027 to 12 October 2027. I won't go to Salt Canyons Trail in Salt Lake. In Salt Lake, every place we visit needs guided photo tours. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $360 myself. I want my own room. I won't stay at any Halden hotel. In Salt Lake, I need a hotel with bar. Can you sort out the bookings?"
> Chloe: "Great plan. In Salt Lake, the hotel has to be rated at least 8.5. In Salt Lake, no museums or galleries for me. No theme parks for me. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $365 myself. I want my own room. We must visit Echo Creek Glade in Salt Lake. In Salt Lake, I need a hotel with at least 3 stars."
> Xenia: "Can't wait! In Salt Lake, I need a hotel with at least 4 stars. I won't go to Celestial Hollow Sanctuary in Salt Lake. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $370 myself. I want my own room. In Salt Lake we have to visit a park or nature spot. In Salt Lake, every place we visit has to be rated at least 4.1. We have to be on the same flight from Denver to Salt Lake as group J."
> Sven: "Hi all! In Salt Lake, I need a hotel with late room service. In Salt Lake, no historic sites for me. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $375 myself. I want my own room. In Salt Lake, I need a hotel with at least 2.5 stars. On the flight from Salt Lake to Denver, we have to leave by 21:00. I won't stay at any Palmera hotel."
>
> Group D: A family of 4 from Muscat: Dubai, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Paolo (parent, 45), Ines (parent, 54), Priya (child, 12), Rhea (child, 11)
> Paolo: "Hello, can you help us book a trip? We're a family of 4 from Muscat: Dubai, 4 days, sometime 4 October 2027 to 12 October 2027. In Dubai, I need a hotel with meeting rooms. I won't go to Dhow Bay Night Voyage & Desert Sky Lantern Experience in Dubai. I can't leave before 6 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $455 myself. I'll share a room with Priya, but with separate beds. We need a car in Dubai. In Dubai, the hotel has to be rated at least 7.5. I won't stay at any Saffron hotel. Thanks!"
> Ines: "Great plan. In Dubai, the hotel has to be rated at least 8.5. In Dubai, the car has to be a Convertible. I have to be back by 10 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $460 myself. I'll share a room with Rhea, but with separate beds. We must visit Al Maha Wildscape Trail in Dubai. In Dubai, I need a hotel with laundry."
> Priya: "Count me in. In Dubai, I need a hotel with at least 4 stars. On the flight from Dubai to Muscat, I can't leave before 11:30. I can't leave before 6 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $465 myself. I'll share a room with Paolo, but with separate beds. I need an aisle seat. In Dubai, the car needs remote shoots. I won't go to Emirates Iceberg Oasis in Dubai."
> Rhea: "Great plan. In Dubai, no museums or galleries for me. I won't go to Dubai Coastal Seclusion Sail in Dubai. No theme parks for me. I have to be back by 10 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $470 myself. I'll share a room with Ines, but with separate beds. In Dubai, every place we visit has to be rated at least 4.1. In Dubai, every place we visit needs benches/rest areas."
>
> Group E: Four colleagues from Sendai: Sapporo, 4 days, round trip, sometime 3 October 2027 to 11 October 2027.
> Members: Sofia (colleague, 48), Vik (colleague, 41), Tess (colleague, 26), Mina (colleague, 44)
> Sofia: "Hi! We'd like to go from Sendai to Sapporo for 4 days, sometime 3 October 2027 to 11 October 2027. In Sapporo, I need a hotel with communal kitchens. I won't go to Kiyotsukyo Mirror Pond Sightseeing Tour & Valley Access Pass in Sapporo. I won't go to Sapporo Winterland Ice Sculpture Gallery in Sapporo. I can't leave before 5 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $575 myself. I want my own room. I need an aisle seat."
> Vik: "Can't wait! In Sapporo, the hotel has to be rated at least 9. No theme parks for me. I have to be back by 9 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $580 myself. I want my own room. In Sapporo, I need a hotel with privacy-conscious check-in. In Sapporo, I need a hotel with at least 2.5 stars."
> Tess: "Sounds great. In Sapporo, every place we visit has to be rated at least 4. On the flight from Sapporo to Sendai, I can't leave before 10:15. I can't leave before 5 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $585 myself. I want my own room. I need a window seat. We must visit Climbing and Viewing Akame 48 Waterfalls with Aquarium Access in Sapporo. I won't stay at any Pinegate hotel."
> Mina: "In Sapporo, I need a hotel with at least 3.5 stars. In Sapporo, every place we visit needs sunset cruises. I have to be back by 9 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $590 myself. I want my own room. In Sapporo, I need a hotel with laundry. On the flight from Sendai to Sapporo, we have to leave by 19:00. I won't go to Sapporo Skyview Aquarium & Observatory in Sapporo."
>
> Group F: Four friends from Muscat: Dubai, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Noor (friend, 43), Chen (friend, 35), Amara (friend, 49), Jonas (friend, 58)
> Noor: "Hey, we're planning 4 days in Dubai, leaving from Muscat sometime 4 October 2027 to 12 October 2027. In Dubai, no museums or galleries for me. On the flight from Muscat to Dubai, I can't leave before 17:30. I can't leave before 6 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $485 myself. I want my own room. We need a car in Dubai. In Dubai, I need a hotel with at least 2.5 stars."
> Chen: "Great plan. In Dubai, the car needs late pick-up service. In Dubai, every place we visit needs night markets. No theme parks for me. I have to be back by 10 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $490 myself. I want my own room. I won't go to Dhabi Oasis Harmony Spa & Wellness Sanctuary in Dubai. In Dubai, I need a hotel with scenic rooms."
> Amara: "Great plan. In Dubai, the car has to be a SUV. In Dubai, every place we visit has to be rated at least 4. I can't leave before 6 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $495 myself. I want my own room. We must visit Legacy of the Desert Courtyards in Dubai. In Dubai, I need a hotel with spa. In Dubai, I need a hotel with at least 2.5 stars."
> Jonas: "Sounds great. In Dubai, the car needs guide/driver package. I won't go to Golden Dunes Oasis (Jebel Ali) in Dubai. I have to be back by 10 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $500 myself. I want my own room. In Dubai, every place we visit has to be rated at least 3.9. In Dubai, the hotel has to be rated at least 6.5. In Dubai, I need a hotel with at least 3 stars."
>
> Group G: Four friends from Denver: Salt Lake, 4 days, round trip, sometime 5 October 2027 to 13 October 2027.
> Members: Victor (friend, 47), Bea (friend, 56), Vera (friend, 29), Diego (friend, 54)
> Victor: "Hey, we're planning 4 days in Salt Lake, leaving from Denver sometime 5 October 2027 to 13 October 2027. In Salt Lake, the car has to be an EV. I won't go to Echo of the Wasatch in Salt Lake. I can't leave before 7 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $325 myself. Bea and I will share a double room. We need a car in Salt Lake. I won't stay at any Saltmarsh Suites hotel. I need a window seat."
> Bea: "Count me in. In Salt Lake, the car needs advanced driving assistance systems. On the flight from Denver to Salt Lake, I can't leave before 13:00. I have to be back by 11 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $330 myself. Victor and I will share a double room. We must visit Snowflake Bloom Sanctuary in Salt Lake. In Salt Lake we have to visit a park or nature spot. In Salt Lake, I need a hotel with rooftop lounges/nightclubs."
> Vera: "Great plan. In Salt Lake, the car needs guide/driver package. In Salt Lake, no historic sites for me. No theme parks for me. I can't leave before 7 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $335 myself. I want my own room. In Salt Lake, I need a hotel with scenic rooms."
> Diego: "Count me in. I won't go to Echoes Valley Gallery in Salt Lake. In Salt Lake, every place we visit needs parking. I have to be back by 11 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $340 myself. I want my own room. In Salt Lake we have to visit a museum or gallery. In Salt Lake, I need a hotel with bar."
>
> Group H: Four friends from Las Vegas: Salt Lake, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Gus (friend, 50), Ravi (friend, 27), Laura (friend, 37), Soren (friend, 57)
> Gus: "Hi! We're four friends from Las Vegas, planning Salt Lake: 4 days, sometime 4 October 2027 to 12 October 2027. In Salt Lake, the hotel has to be rated at least 9.2. In Salt Lake, every place we visit has to be rated at least 4.2. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $310 myself. Ravi and I will share a double room. In Salt Lake we have to visit a park or nature spot. I won't stay at any Copper Kettle Inn hotel. Thanks!"
> Ravi: "Hi all! In Salt Lake, every place we visit needs sunset cruises. I won't go to Crimson Ridge Outlook in Salt Lake. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $315 myself. Gus and I will share a double room. On the flight from Salt Lake to Las Vegas, I can't leave before 10:00. I need an aisle seat."
> Laura: "Count me in. In Salt Lake, I need a hotel with at least 4 stars. I won't go to Skyline Explorers' Grove in Salt Lake. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $320 myself. I want my own room. I won't stay at any Mirador hotel. In Salt Lake, I need a hotel with parking. In Salt Lake, every place we visit has to be rated at least 4."
> Soren: "In Salt Lake, I need a hotel with bar. I won't go to Echo Creek Glade in Salt Lake. No theme parks for me. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $325 myself. I want my own room. In Salt Lake, every place we visit has to be rated at least 3.8. In Salt Lake, I need a hotel with at least 2.5 stars."
>
> Group I: Four colleagues from Nagoya: Sapporo, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Idris (colleague, 48), Yusuf (colleague, 54), Elena (colleague, 25), Cyrus (colleague, 60)
> Idris: "Hi! We're four colleagues from Nagoya, planning Sapporo: 5 days, sometime 4 October 2027 to 13 October 2027. In Sapporo, the car has to be an Economy. I won't go to Sapporo Antique Gallery [SAG] in Sapporo. I can't leave before 6 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $590 myself. I want my own room. We need a car in Sapporo. In Sapporo we have to visit a historic site."
> Yusuf: "Can't wait! I won't go to Sapporo Cosmo Tower Observation Deck in Sapporo. I won't go to Moiwa Summit Ropeway & Morisu Mini Cable Car Experience in Sapporo. I have to be back by 11 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $595 myself. I want my own room. In Sapporo, I need a hotel with surveillance cameras. In Sapporo, the hotel has to be rated at least 7."
> Elena: "Can't wait! In Sapporo, the car needs free wi-fi. In Sapporo, every place we visit has to be rated at least 4. No theme parks for me. I can't leave before 6 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $600 myself. I want my own room. We must visit Sapporo Coastal Ocean Festival Fireworks Display in Sapporo. In Sapporo, I need a hotel with at least 2.5 stars."
> Cyrus: "In Sapporo, the car needs airport safe waiting areas. On the flight from Sapporo to Nagoya, I can't leave before 16:00. I have to be back by 11 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $605 myself. I want my own room. In Sapporo we have to visit a park or nature spot. In Sapporo, I need a hotel with communal kitchens."
>
> Group J: Four friends from Denver: Salt Lake, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Zane (friend, 47), Bruno (friend, 49), Omar (friend, 38), Dana (friend, 55)
> Zane: "Hi! We'd like to go from Denver to Salt Lake for 4 days, sometime 4 October 2027 to 12 October 2027. In Salt Lake, every place we visit has to be rated at least 4.2. In Salt Lake, every place we visit needs bar. No theme parks for me. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $370 myself. I want my own room. We must visit Salt Ridge Observation Point in Salt Lake. In Salt Lake, the car needs advanced driving assistance systems. Thanks!"
> Bruno: "Hi all! In Salt Lake, I need a hotel with at least 4 stars. I won't go to Salt of the Wasatch No.2 in Salt Lake. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $375 myself. I want my own room. We need a car in Salt Lake. In Salt Lake, the hotel has to be rated at least 7.5."
> Omar: "In Salt Lake, I need a hotel with parking. I won't go to Echo Valley Fighting Grounds in Salt Lake. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $380 myself. I want my own room. On the flight from Salt Lake to Denver, we have to leave by 20:00. In Salt Lake, every place we visit has to be rated at least 4."
> Dana: "Can't wait! In Salt Lake, the hotel has to be rated at least 9. I won't go to Legacy Ridge Observation Point in Salt Lake. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $385 myself. I want my own room. I won't stay at any Northstar hotel. In Salt Lake, I need a hotel with at least 2.5 stars."
>
> Group K: Four colleagues from Sendai: Sapporo, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Mateo (colleague, 51), Ivy (colleague, 42), Henrik (colleague, 25), Wim (colleague, 28)
> Mateo: "Hello, can you help us book a trip? We're four colleagues from Sendai: Sapporo, 5 days, sometime 4 October 2027 to 13 October 2027. In Sapporo, the hotel has to be rated at least 9.4. In Sapporo, every place we visit has to be rated at least 4.2. No theme parks for me. I can't leave before 6 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $685 myself. I want my own room. In Sapporo, every place we visit needs tasting tours. Thanks!"
> Ivy: "Great plan. In Sapporo, I need a hotel with photography services/packages. In Sapporo, no historic sites for me. I have to be back by 11 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $690 myself. I want my own room. I won't go to Sapporo Cultural Hub in Sapporo. In Sapporo, every place we visit has to be rated at least 3.8. In Sapporo, I need a hotel with at least 2.5 stars."
> Henrik: "Hi all! In Sapporo, every place we visit needs skip the line passes. I won't go to Sapporo Urban Living Experience Center in Sapporo. I can't leave before 6 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $695 myself. I want my own room. I need an aisle seat. I won't stay at any Lotus Lane hotel."
> Wim: "Can't wait! In Sapporo, I need a hotel with at least 3.5 stars. On the flight from Sapporo to Sendai, I can't leave before 17:15. I have to be back by 11 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $700 myself. I want my own room. We must visit Alpaca Green Valley Adventure in Sapporo. In Sapporo, every place we visit needs tasting tours. In Sapporo, every place we visit has to be rated at least 3.8."
>
> Group L: Four colleagues from Taoyuan: Sapporo, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Leo (colleague, 52), Ahmed (colleague, 54), Tomas (colleague, 45), Nils (colleague, 54)
> Leo: "Hello, can you help us book a trip? We're four colleagues from Taoyuan: Sapporo, 5 days, sometime 3 October 2027 to 12 October 2027. In Sapporo, I need a hotel with double locks on doors. In Sapporo, every place we visit has to be rated at least 4.2. No theme parks for me. I can't leave before 5 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $730 myself. I want my own room. On the flight from Sapporo to Taoyuan, I can't leave before 09:00. In Sapporo, I need a hotel with at least 3 stars."
> Ahmed: "Sounds great. In Sapporo, I need a hotel with at least 3.5 stars. In Sapporo, every place we visit needs tasting tours. I have to be back by 10 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $735 myself. I want my own room. I need a window seat. I won't stay at any Halden hotel."
> Tomas: "Count me in. In Sapporo, every place we visit needs self-guided tours. On the flight from Taoyuan to Sapporo, I can't leave before 09:00. I can't leave before 5 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $740 myself. I want my own room. In Sapporo, every place we visit has to be rated at least 4.1. We must visit Northern Okinawa Adventure Pass for Solo Travelers in Sapporo. In Sapporo we have to visit a park or nature spot."
> Nils: "Hi all! In Sapporo, the hotel has to be rated at least 9.4. I won't go to Arima Onsen Taiko-no-Yu Experience with Local Transport Pass in Sapporo. I have to be back by 10 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $745 myself. I want my own room. On the flight from Sapporo to Taoyuan, I can't leave before 09:00. I won't stay at any Bunkhouse hotel. In Sapporo we have to visit a park or nature spot."
>
> Group M: Four colleagues from Denver: Salt Lake, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Alma (colleague, 58), Aiko (colleague, 44), Delia (colleague, 45), Dmitri (colleague, 37)
> Alma: "Hi! We're four colleagues from Denver, planning Salt Lake: 4 days, sometime 4 October 2027 to 12 October 2027. On the flight from Denver to Salt Lake, I can't leave before 17:30. In Salt Lake, no historic sites for me. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $375 myself. I want my own room. In Salt Lake, I need a hotel with at least 3 stars. In Salt Lake, the hotel has to be rated at least 6.5. I won't go to Cedar Peak Culinary Escapes in Salt Lake. Looking forward to it."
> Aiko: "Hi all! In Salt Lake, I need a hotel with double locks on doors. In Salt Lake, every place we visit needs guided photo tours. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $380 myself. I want my own room. We must visit Luminous Valley Gallery in Salt Lake. In Salt Lake, I need a hotel with at least 2.5 stars."
> Delia: "Sounds great. In Salt Lake, I need a hotel with at least 4 stars. In Salt Lake, every place we visit has to be rated at least 4.2. No theme parks for me. I can't leave before 6 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $385 myself. I want my own room. On the flight from Salt Lake to Denver, I can't leave before 10:00. I won't go to Echoes of the Uinta in Salt Lake."
> Dmitri: "Sounds great. In Salt Lake, the hotel has to be rated at least 9.4. I won't go to Echoes of the Deep Interactive Gallery in Salt Lake. I have to be back by 10 October 2027. We can't drop Salt Lake; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $390 myself. I want my own room. In Salt Lake, I need a hotel with spa. On the flight from Salt Lake to Denver, we have to leave by 18:00. In Salt Lake, I need a hotel with at least 3 stars."
>
> Group N: Four friends from Taoyuan: Sapporo, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Boris (friend, 56), Farah (friend, 43), Malik (friend, 53), Clara (friend, 25)
> Boris: "Hi! We'd like to go from Taoyuan to Sapporo for 4 days, sometime 4 October 2027 to 12 October 2027. In Sapporo, every place we visit needs private tours. I won't go to Sapporo Hozu River Cruise in Sapporo. I can't leave before 6 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $760 myself. Farah and I will share a double room. In Sapporo, every place we visit has to be rated at least 4.1. In Sapporo we have to visit a park or nature spot."
> Farah: "Can't wait! In Sapporo, I need a hotel with 24-hour security. On the flight from Taoyuan to Sapporo, I can't leave before 08:45. I have to be back by 10 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $765 myself. Boris and I will share a double room. In Sapporo, the hotel has to be rated at least 6.5. I need a window seat."
> Malik: "In Sapporo, the hotel has to be rated at least 9.4. In Sapporo, no museums or galleries for me. No theme parks for me. I can't leave before 6 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $770 myself. I want my own room. In Sapporo, every place we visit has to be rated at least 4.1. We must visit Sapporo Sky Wheel in Sapporo."
> Clara: "Can't wait! In Sapporo, I need a hotel with at least 3.5 stars. On the flight from Sapporo to Taoyuan, I can't leave before 15:00. I have to be back by 10 October 2027. We can't drop Sapporo; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $775 myself. I want my own room. I won't stay at any Quillon hotel. In Sapporo, I need a hotel with scenic rooms. In Sapporo we have to visit a park or nature spot."
>
> Group O: Four friends from Muscat: Dubai, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Iris (friend, 29), Hugo (friend, 47), Rina (friend, 34), Kenji (friend, 45)
> Iris: "Hello, can you help us book a trip? We're four friends from Muscat: Dubai, 5 days, sometime 4 October 2027 to 13 October 2027. In Dubai, no historic sites for me. In Dubai, the car has to be an EV. No theme parks for me. I can't leave before 6 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $460 myself. I'll share a room with Rina, but with separate beds. In Dubai, the hotel has to be rated at least 7.5. Looking forward to it."
> Hugo: "In Dubai, I need a hotel with at least 4 stars. In Dubai, no museums or galleries for me. I have to be back by 11 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $465 myself. I'll share a room with Kenji, but with separate beds. We need a car in Dubai. We must visit Dubai Coastal Seclusion Sail in Dubai."
> Rina: "Sounds great. In Dubai, I need a hotel with 24-hour security. I won't go to Desert Horizon Trail in Dubai. I can't leave before 6 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $470 myself. I'll share a room with Iris, but with separate beds. In Dubai, I need a hotel with at least 3 stars. On the flight from Muscat to Dubai, we have to leave by 21:00."
> Kenji: "Sounds great. In Dubai, the hotel has to be rated at least 9. I won't go to Dune Walk Oasis in Dubai. I have to be back by 11 October 2027. We can't drop Dubai; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $475 myself. I'll share a room with Hugo, but with separate beds. In Dubai, I need a hotel with at least 2.5 stars. In Dubai, every place we visit has to be rated at least 4."

## Steps

### Step 1 · 0:23 · agent +$0.1001 (23.9k in, 218 out, 8.3s) · total so far $0.1001 · thinking and writing 11 s of benchmark time, until 2027-08-02 09:00:11

**1. `search_attractions`**(city="Dubai,Salt Lake,Sapporo", date="2027-10-06", top_k=100) → ok · 0.01s

<details><summary>Result (1209 lines, 149,573 characters)</summary>

```text
== Dubai ==
300 result(s):

A-DXB-176 · Dhow Bay Night Voyage & Desert Sky Lantern Experience · Nature/Scenery/Park · rating 5.0 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-DXB-197 · Golden Dunes Oasis (Jebel Ali) · Nature/Scenery/Park · rating 5.0 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $2.53 per ticket · Cancellation fee 20% of the ticket price ($0.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-18 · Desert Bloom Sanctuary No.2 · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.76 per ticket · Cancellation fee 20% of the ticket price ($0.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-DXB-21 · Sunset Ridge · Nature/Scenery/Park · rating 5.0 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $6.87 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Parking

A-DXB-29 · Sandscape Odyssey - Desert to Oasis Traverse · Nature/Scenery/Park · rating 5.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $8.12 per ticket · Cancellation fee 20% of the ticket price ($1.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, Parking

A-DXB-244 · Legacy of the Desert Courtyards · Historic Site/Landmark · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $12.17 per ticket · Cancellation fee 20% of the ticket price ($2.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours

A-DXB-187 · Dune Horizon Vista Lounge · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $31.03 per ticket · Cancellation fee 20% of the ticket price ($6.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi

A-DXB-118 · Al Maktoum Heritage House · Historic Site/Landmark · rating 5.0 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $31.84 per ticket · Cancellation fee 20% of the ticket price ($6.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-69 · EonSphere Adventure Zone · Theme Park/Amusement Park · rating 5.0 · open 09:00-20:00 · visit 6 hours
Day ticket (no time slot) · $34.18 per ticket · Cancellation fee 20% of the ticket price ($6.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-DXB-49 · Desert Oasis Wildlife Reserve · Nature/Scenery/Park · rating 5.0 · open 08:30-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $41.71 per ticket · Cancellation fee 20% of the ticket price ($8.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-DXB-220 · Desert Mirage Adventure Circuit · Theme Park/Amusement Park · rating 5.0 · open 09:00-20:00 · visit 7 hours
Day ticket (no time slot) · $45.36 per ticket · Cancellation fee 20% of the ticket price ($9.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-240 · Lagoon Dreams Waterworld · Theme Park/Amusement Park · rating 5.0 · open 08:00-22:00 · visit 6 hours
Day ticket (no time slot) · $61.64 per ticket · Cancellation fee 20% of the ticket price ($12.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Food markets, Tasting tours

A-DXB-93 · Al Maktoum Heritage Oasis · Historic Site/Landmark · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $5.55 per ticket · Cancellation fee 20% of the ticket price ($1.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-279 · Dhow Horizon Modern Gallery · Museum/Art Gallery · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $7.09 per ticket · Cancellation fee 20% of the ticket price ($1.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-DXB-242 · Al Dhafra Heritage Oasis · Historic Site/Landmark · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $9.94 per ticket · Cancellation fee 20% of the ticket price ($1.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-89 · Dubai Sky Lagoon Observatory · Theme Park/Amusement Park · rating 4.9 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $10.44 per ticket · Cancellation fee 20% of the ticket price ($2.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-163 · Al Dhayya Thermal Oasis · Nature/Scenery/Park · rating 4.9 · open 18:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $12.48 per ticket · Cancellation fee 20% of the ticket price ($2.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events

A-DXB-291 · Desert Dynamics Cultural Nexus · Museum/Art Gallery · rating 4.9 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $19.86 per ticket · Cancellation fee 20% of the ticket price ($3.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-280 · Desert Horizon Artistry · Museum/Art Gallery · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $30.16 per ticket · Cancellation fee 20% of the ticket price ($6.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Parking

A-DXB-148 · Neon Nexus Interactive Gallery · Museum/Art Gallery · rating 4.9 · open 19:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 19:00 (last start 19:00) · $44.53 per ticket · Cancellation fee 20% of the ticket price ($8.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-DXB-16 · Skyline Sands Express · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $81.19 per ticket · Cancellation fee 20% of the ticket price ($16.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas

A-DXB-161 · Desert Bloom Oasis · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $1.46 per ticket · Cancellation fee 20% of the ticket price ($0.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-DXB-268 · Al Maktoum Heritage Hall No.2 · Historic Site/Landmark · rating 4.8 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $2.81 per ticket · Cancellation fee 20% of the ticket price ($0.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area

A-DXB-213 · Desert Dragon Quest Park · Theme Park/Amusement Park · rating 4.8 · open 10:00-19:00 · visit 7 hours
Day ticket (no time slot) · $4.16 per ticket · Cancellation fee 20% of the ticket price ($0.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking

A-DXB-103 · Al Maktoum Heritage Walk · Historic Site/Landmark · rating 4.8 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $4.40 per ticket · Cancellation fee 20% of the ticket price ($0.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-282 · ShadowCraft Experience · Museum/Art Gallery · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.31 per ticket · Cancellation fee 20% of the ticket price ($1.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-169 · Al Maktoum Greenway Heritage Trail · Nature/Scenery/Park · rating 4.8 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.77 per ticket · Cancellation fee 20% of the ticket price ($1.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Parking

A-DXB-44 · Desert Mirage Oasis No.2 · Nature/Scenery/Park · rating 4.8 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $6.87 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-239 · Dhow Bay Aqua Vista · Theme Park/Amusement Park · rating 4.8 · open 09:30-17:00 · visit 7 hours
Day ticket (no time slot) · $7.04 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events, Parking

A-DXB-200 · Fantasy Nights Adventure Park · Theme Park/Amusement Park · rating 4.8 · open 09:00-21:00 · visit 7 hours
Day ticket (no time slot) · $12.57 per ticket · Cancellation fee 20% of the ticket price ($2.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-252 · Al Dhafra Heritage Center · Historic Site/Landmark · rating 4.8 · open 08:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $15.23 per ticket · Cancellation fee 20% of the ticket price ($3.05 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours

A-DXB-241 · Al Mina Heights Observation Tower · Historic Site/Landmark · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.84 per ticket · Cancellation fee 20% of the ticket price ($3.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Parking

A-DXB-156 · Emerald Ridge Sanctuary · Nature/Scenery/Park · rating 4.8 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $17.07 per ticket · Cancellation fee 20% of the ticket price ($3.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking

A-DXB-27 · Desert Mirage Oasis · Nature/Scenery/Park · rating 4.8 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $22.42 per ticket · Cancellation fee 20% of the ticket price ($4.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas

A-DXB-40 · Dubai Desert Oasis Yacht Expedition · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $25.89 per ticket · Cancellation fee 20% of the ticket price ($5.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours

A-DXB-61 · Aurora Tide Playground · Theme Park/Amusement Park · rating 4.8 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $27.12 per ticket · Cancellation fee 20% of the ticket price ($5.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-216 · Aurora Quest Adventure Park · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $29.63 per ticket · Cancellation fee 20% of the ticket price ($5.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-DXB-137 · Eclipse of Flavors: A Culinary Crossroads · Museum/Art Gallery · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $32.52 per ticket · Cancellation fee 20% of the ticket price ($6.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-DXB-57 · Aether SkyRide · Theme Park/Amusement Park · rating 4.8 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $40.10 per ticket · Cancellation fee 20% of the ticket price ($8.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-19 · Al Maktoum Oasis Serenity Trail · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas, Parking

A-DXB-31 · Dune Walk Oasis · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.21 per ticket · Cancellation fee 20% of the ticket price ($1.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events, Parking

A-DXB-209 · Skyline Adventure Hub · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $6.52 per ticket · Cancellation fee 20% of the ticket price ($1.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-DXB-190 · Dubai Coastal Seclusion Sail · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $7.05 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas

A-DXB-56 · Desert Chill Adventure Park · Theme Park/Amusement Park · rating 4.7 · open 20:00-23:00 · visit 8 hours
Day ticket (no time slot) · $7.47 per ticket · Cancellation fee 20% of the ticket price ($1.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, City passes, Self-guided tours

A-DXB-13 · Desert Mirage Thermal Sanctuary · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $7.57 per ticket · Cancellation fee 20% of the ticket price ($1.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, City passes, Self-guided tours, High-speed Wi-Fi

A-DXB-299 · Echoes of the Desert Gallery No.2 (Jebel Ali) · Museum/Art Gallery · rating 4.7 · open 19:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 19:00 (last start 19:00) · $8.30 per ticket · Cancellation fee 20% of the ticket price ($1.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-DXB-184 · Al Marmoum Oasis Wellness Haven · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $12.78 per ticket · Cancellation fee 20% of the ticket price ($2.56 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-134 · Echoes of the Desert · Museum/Art Gallery · rating 4.7 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $12.94 per ticket · Cancellation fee 20% of the ticket price ($2.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi

A-DXB-87 · Dubai DreamWorks Adventure · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $13.90 per ticket · Cancellation fee 20% of the ticket price ($2.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas

A-DXB-251 · Al Dhafra Heritage Spire · Historic Site/Landmark · rating 4.7 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $14.74 per ticket · Cancellation fee 20% of the ticket price ($2.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-51 · Desert Mirage Adventure Hub · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $14.78 per ticket · Cancellation fee 20% of the ticket price ($2.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi

A-DXB-228 · Dubai Bay Sports Encounter | Al Maktoum Lions Lower Level Infield Seat Ticket | Includes Official Lions Support Towel · Theme Park/Amusement Park · rating 4.7 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $14.94 per ticket · Cancellation fee 20% of the ticket price ($2.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-124 · The Sands of Innovation Gallery · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.71 per ticket · Cancellation fee 20% of the ticket price ($3.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-294 · Harbor Harmony Sound Gallery · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $19.66 per ticket · Cancellation fee 20% of the ticket price ($3.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-104 · Desert Legacy Martial Arts Hall · Historic Site/Landmark · rating 4.7 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $19.92 per ticket · Cancellation fee 20% of the ticket price ($3.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events

A-DXB-79 · Desert Dino Quest · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $23.33 per ticket · Cancellation fee 20% of the ticket price ($4.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours

A-DXB-177 · Emirates Iceberg Oasis · Nature/Scenery/Park · rating 4.7 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $24.90 per ticket · Cancellation fee 20% of the ticket price ($4.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Wheelchair rental, Benches/rest areas

A-DXB-41 · Dubai Sky Bloom Pavilion · Nature/Scenery/Park · rating 4.7 · open 06:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 06:00 (last start 15:00) · $25.46 per ticket · Cancellation fee 20% of the ticket price ($5.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas, Parking

A-DXB-63 · Dubai Velocity Quest · Theme Park/Amusement Park · rating 4.7 · open 10:00-19:00 · visit 8 hours
Day ticket (no time slot) · $31.80 per ticket · Cancellation fee 20% of the ticket price ($6.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events

A-DXB-185 · Skyline Summit Sanctuary · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $35.58 per ticket · Cancellation fee 20% of the ticket price ($7.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-26 · Sahara Serenity River Cruise & Desert Skyline Experience · Nature/Scenery/Park · rating 4.7 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $39.66 per ticket · Cancellation fee 20% of the ticket price ($7.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events

A-DXB-90 · Luminara AquaSphere · Theme Park/Amusement Park · rating 4.7 · open 08:00-23:00 · visit 6 hours
Day ticket (no time slot) · $52.33 per ticket · Cancellation fee 20% of the ticket price ($10.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-276 · The Coastal Heritage Gallery · Museum/Art Gallery · rating 4.7 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $55.19 per ticket · Cancellation fee 20% of the ticket price ($11.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area

A-DXB-50 · Luminara Fantasy Journey · Theme Park/Amusement Park · rating 4.7 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $64.74 per ticket · Cancellation fee 20% of the ticket price ($12.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Food markets, Tasting tours, Wheelchair rental, Benches/rest areas

A-DXB-278 · Echoes of the Desert Gallery (Jebel Ali) · Museum/Art Gallery · rating 4.6 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-DXB-259 · Skyward Horizon Observation Lounge · Historic Site/Landmark · rating 4.6 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $1.48 per ticket · Cancellation fee 20% of the ticket price ($0.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours

A-DXB-109 · Celestial Horizon Viewing Pavilion · Historic Site/Landmark · rating 4.6 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $3.27 per ticket · Cancellation fee 20% of the ticket price ($0.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security

A-DXB-159 · Azure Horizon Grove · Nature/Scenery/Park · rating 4.6 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $4.05 per ticket · Cancellation fee 20% of the ticket price ($0.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-DXB-293 · Desert Echoes Gallery · Museum/Art Gallery · rating 4.6 · open 10:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $4.26 per ticket · Cancellation fee 20% of the ticket price ($0.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations

A-DXB-74 · Desert Velocity Adventure Park · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $6.14 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-DXB-140 · Luminae Dreamscape Gallery · Museum/Art Gallery · rating 4.6 · open 10:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $6.16 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-181 · Al Maktoum Coastal Path · Nature/Scenery/Park · rating 4.6 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $6.63 per ticket · Cancellation fee 20% of the ticket price ($1.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Scenic spots, Sunset cruises, Special couples experiences, Benches/rest areas

A-DXB-171 · Ember Ridge Sanctuary · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $7.97 per ticket · Cancellation fee 20% of the ticket price ($1.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events

A-DXB-123 · Echoes Beneath the Sands · Museum/Art Gallery · rating 4.6 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $10.68 per ticket · Cancellation fee 20% of the ticket price ($2.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-36 · Sahara Dino Trail Oasis · Nature/Scenery/Park · rating 4.6 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $11.92 per ticket · Cancellation fee 20% of the ticket price ($2.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-DXB-265 · Dune Warriors Cultural Amphitheater · Historic Site/Landmark · rating 4.6 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $13.16 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Food markets, Tasting tours

A-DXB-107 · Golden Horizon Observation Deck · Historic Site/Landmark · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $13.40 per ticket · Cancellation fee 20% of the ticket price ($2.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Parking

A-DXB-12 · Dubai Oasis Explorer · Nature/Scenery/Park · rating 4.6 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $13.81 per ticket · Cancellation fee 20% of the ticket price ($2.76 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-DXB-267 · Al Maktoum Heritage Hall · Historic Site/Landmark · rating 4.6 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $14.43 per ticket · Cancellation fee 20% of the ticket price ($2.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking

A-DXB-272 · Dunes of Reflection · Museum/Art Gallery · rating 4.6 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $14.92 per ticket · Cancellation fee 20% of the ticket price ($2.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events

A-DXB-146 · Harmonics of the Desert · Museum/Art Gallery · rating 4.6 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.04 per ticket · Cancellation fee 20% of the ticket price ($3.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events

A-DXB-273 · Echoes of the Subterranean · Museum/Art Gallery · rating 4.6 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.23 per ticket · Cancellation fee 20% of the ticket price ($3.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Parking

A-DXB-52 · DreamPlay Dubai · Theme Park/Amusement Park · rating 4.6 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $16.40 per ticket · Cancellation fee 20% of the ticket price ($3.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-238 · Bosco Bay Cultural Park · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $18.99 per ticket · Cancellation fee 20% of the ticket price ($3.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events

A-DXB-101 · Al Maktoum Heritage Spire · Historic Site/Landmark · rating 4.6 · open 08:30-20:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $20.75 per ticket · Cancellation fee 20% of the ticket price ($4.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, High-speed Wi-Fi

A-DXB-295 · Tideglass Discovery Center · Museum/Art Gallery · rating 4.6 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $20.87 per ticket · Cancellation fee 20% of the ticket price ($4.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-43 · Golden Bloom Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $22.16 per ticket · Cancellation fee 20% of the ticket price ($4.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-75 · Skyline Velocity Express with 1-Day Pass · Theme Park/Amusement Park · rating 4.6 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $23.62 per ticket · Cancellation fee 20% of the ticket price ($4.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-35 · Eternal Frost Valley · Nature/Scenery/Park · rating 4.6 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $23.92 per ticket · Cancellation fee 20% of the ticket price ($4.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-DXB-2 · Dune Whisper Trail · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $27.46 per ticket · Cancellation fee 20% of the ticket price ($5.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-DXB-218 · Duneventure Oasis · Theme Park/Amusement Park · rating 4.6 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $35.98 per ticket · Cancellation fee 20% of the ticket price ($7.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-195 · Dune Haven EcoTrail & Sky Bridge · Nature/Scenery/Park · rating 4.5 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $3.13 per ticket · Cancellation fee 20% of the ticket price ($0.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-170 · Azure Shores Cove · Nature/Scenery/Park · rating 4.5 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $5.17 per ticket · Cancellation fee 20% of the ticket price ($1.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-297 · Dhow Heritage Gallery · Museum/Art Gallery · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.54 per ticket · Cancellation fee 20% of the ticket price ($1.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area

A-DXB-45 · Dubai Desert Haven & Skyline Trail · Nature/Scenery/Park · rating 4.5 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.79 per ticket · Cancellation fee 20% of the ticket price ($1.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Group tours, Security, High-speed Wi-Fi

A-DXB-243 · Al Maktoum Legacy Park · Historic Site/Landmark · rating 4.5 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.42 per ticket · Cancellation fee 20% of the ticket price ($1.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events, Parking

A-DXB-120 · Al-Muqattam Heritage Pavilion · Historic Site/Landmark · rating 4.5 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $7.69 per ticket · Cancellation fee 20% of the ticket price ($1.54 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-143 · Desert Heritage Gallery · Museum/Art Gallery · rating 4.5 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $8.16 per ticket · Cancellation fee 20% of the ticket price ($1.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-DXB-111 · Al Maktoum Heritage Baths and Drum Ritual · Historic Site/Landmark · rating 4.5 · open 06:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 06:00 (last start 16:00) · $8.30 per ticket · Cancellation fee 20% of the ticket price ($1.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-DXB-151 · Dhow Bay Nature Reserve · Nature/Scenery/Park · rating 4.5 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $8.32 per ticket · Cancellation fee 20% of the ticket price ($1.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area

== Salt Lake ==
300 result(s):

A-SLC-245 · Verdant Flats Sunset Trail · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Night markets, Bar, Evening shows, Parking

A-SLC-7 · Verdant Peak Culinary Escapes · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Food markets, Tasting tours, Wheelchair rental, Benches/rest areas

A-SLC-264 · Crimson Canyon Heritage Gym · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.08 per ticket · Cancellation fee 20% of the ticket price ($0.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Night markets, Bar, Evening shows, Food markets, Tasting tours

A-SLC-217 · Salt of the West Soundstage · Museum/Art Gallery · rating 5.0 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $4.29 per ticket · Cancellation fee 20% of the ticket price ($0.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Photo spots, Guided photo tours, Charging stations, Night markets, Bar, Evening shows

A-SLC-52 · AdventureWorks Playland · Theme Park/Amusement Park · rating 5.0 · open 08:00-23:00 · visit 7 hours
Day ticket (no time slot) · $6.66 per ticket · Cancellation fee 20% of the ticket price ($1.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Parking

A-SLC-165 · Evergreen Green Haven · Nature/Scenery/Park · rating 5.0 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $7.84 per ticket · Cancellation fee 20% of the ticket price ($1.57 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-181 · Salt Creek Wildscape Preserve · Nature/Scenery/Park · rating 5.0 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $8.63 per ticket · Cancellation fee 20% of the ticket price ($1.73 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-204 · Nordic Playland · Theme Park/Amusement Park · rating 5.0 · open 10:00-20:00 · visit 8 hours
Day ticket (no time slot) · $10.30 per ticket · Cancellation fee 20% of the ticket price ($2.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, City passes, Self-guided tours, Family restrooms, Nursing rooms

A-SLC-272 · Celestial Ridge Canopy Trail · Nature/Scenery/Park · rating 5.0 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $15.50 per ticket · Cancellation fee 20% of the ticket price ($3.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, High-speed Wi-Fi, City passes, Self-guided tours

A-SLC-232 · Echoes Lake Skyline Heritage Loop · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $19.00 per ticket · Cancellation fee 20% of the ticket price ($3.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SLC-154 · Celestial Hollow Sanctuary · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $21.86 per ticket · Cancellation fee 20% of the ticket price ($4.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events

A-SLC-151 · Celestial Visions and Artistry Hall · Museum/Art Gallery · rating 5.0 · open 11:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 11:00 (last start 19:00) · $22.93 per ticket · Cancellation fee 20% of the ticket price ($4.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Family restrooms, Nursing rooms

A-SLC-90 · Chroma Splash Adventure · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $23.04 per ticket · Cancellation fee 20% of the ticket price ($4.61 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events

A-SLC-167 · Celestial Fusion Art Gallery · Museum/Art Gallery · rating 5.0 · open 11:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 11:00 (last start 19:00) · $29.28 per ticket · Cancellation fee 20% of the ticket price ($5.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security

A-SLC-24 · Celestial Trails Preserve · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $57.21 per ticket · Cancellation fee 20% of the ticket price ($11.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, High-speed Wi-Fi

A-SLC-1 · Echo Valley Nature Reserve · Nature/Scenery/Park · rating 5.0 · open 06:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 06:00 (last start 15:00) · $72.37 per ticket · Cancellation fee 20% of the ticket price ($14.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-SLC-96 · Utah Heritage and Athletic Hall · Historic Site/Landmark · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $3.13 per ticket · Cancellation fee 20% of the ticket price ($0.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours

A-SLC-94 · Legacy Hall Heritage Tour · Historic Site/Landmark · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.42 per ticket · Cancellation fee 20% of the ticket price ($0.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-SLC-229 · Luminous Light Gallery · Museum/Art Gallery · rating 4.9 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $5.75 per ticket · Cancellation fee 20% of the ticket price ($1.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Wheelchair rental, Benches/rest areas

A-SLC-202 · Sundance Hollow Sanctuary · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.93 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences

A-SLC-277 · Canyon Summit Vista · Nature/Scenery/Park · rating 4.9 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $8.11 per ticket · Cancellation fee 20% of the ticket price ($1.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-SLC-60 · Skyline Quest Adventure · Theme Park/Amusement Park · rating 4.9 · open 10:00-21:00 · visit 6 hours
Day ticket (no time slot) · $11.12 per ticket · Cancellation fee 20% of the ticket price ($2.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SLC-116 · Echo Canyon Heritage Walk · Historic Site/Landmark · rating 4.9 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $12.70 per ticket · Cancellation fee 20% of the ticket price ($2.54 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-SLC-178 · Verdant Grove Heritage Preserve · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $12.99 per ticket · Cancellation fee 20% of the ticket price ($2.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Family restrooms, Nursing rooms

A-SLC-81 · Horizon Harmony Futura · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 8 hours
Day ticket (no time slot) · $19.15 per ticket · Cancellation fee 20% of the ticket price ($3.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-240 · Sundance Skyline Loop · Nature/Scenery/Park · rating 4.9 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $20.59 per ticket · Cancellation fee 20% of the ticket price ($4.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Wheelchair rental, Benches/rest areas, Family restrooms, Nursing rooms, Group tours, Security

A-SLC-161 · Salt Ridge Observation Point · Historic Site/Landmark · rating 4.9 · open 08:30-20:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $28.42 per ticket · Cancellation fee 20% of the ticket price ($5.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area

A-SLC-82 · Build & Explore Adventure Center · Theme Park/Amusement Park · rating 4.9 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $41.87 per ticket · Cancellation fee 20% of the ticket price ($8.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events

A-SLC-142 · Echoes of the Great Basin · Museum/Art Gallery · rating 4.9 · open 10:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $50.85 per ticket · Cancellation fee 20% of the ticket price ($10.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours

A-SLC-145 · Crystal Visions and Artistry Hall · Museum/Art Gallery · rating 4.8 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $4.79 per ticket · Cancellation fee 20% of the ticket price ($0.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-54 · Mystic Builds Adventure Center · Theme Park/Amusement Park · rating 4.8 · open 08:30-17:00 · visit 8 hours
Day ticket (no time slot) · $5.19 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas

A-SLC-235 · Cedar Serenity Trail · Nature/Scenery/Park · rating 4.8 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $7.10 per ticket · Cancellation fee 20% of the ticket price ($1.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-SLC-201 · Canyon Gorge Trailhead · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $7.88 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences

A-SLC-47 · Golden Creek Glade · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $11.80 per ticket · Cancellation fee 20% of the ticket price ($2.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SLC-133 · Echoes of the Deep Interactive Gallery · Museum/Art Gallery · rating 4.8 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $14.05 per ticket · Cancellation fee 20% of the ticket price ($2.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SLC-37 · Skyline Vista Point No.2 · Nature/Scenery/Park · rating 4.8 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $16.32 per ticket · Cancellation fee 20% of the ticket price ($3.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, High-speed Wi-Fi

A-SLC-196 · Skyline Build Express · Theme Park/Amusement Park · rating 4.8 · open 10:00-19:00 · visit 7 hours
Day ticket (no time slot) · $21.22 per ticket · Cancellation fee 20% of the ticket price ($4.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-SLC-243 · Skyline Cove · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $29.62 per ticket · Cancellation fee 20% of the ticket price ($5.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-228 · Luminous Fusion Art Gallery · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $34.31 per ticket · Cancellation fee 20% of the ticket price ($6.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-176 · AquaWhale Splash Zone No.2 · Theme Park/Amusement Park · rating 4.8 · open 08:30-19:00 · visit 7 hours
Day ticket (no time slot) · $37.36 per ticket · Cancellation fee 20% of the ticket price ($7.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events, City passes, Self-guided tours

A-SLC-194 · Crimson Heritage Spire · Historic Site/Landmark · rating 4.8 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $37.46 per ticket · Cancellation fee 20% of the ticket price ($7.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-SLC-174 · Echoes Adventure Hub · Theme Park/Amusement Park · rating 4.8 · open 08:00-22:00 · visit 7 hours
Day ticket (no time slot) · $101.27 per ticket · Cancellation fee 20% of the ticket price ($20.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events

A-SLC-32 · Celestial Pools Reserve · Nature/Scenery/Park · rating 4.7 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $4.96 per ticket · Cancellation fee 20% of the ticket price ($0.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences

A-SLC-23 · Verdant Skyline Loop · Nature/Scenery/Park · rating 4.7 · open 08:30-18:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $6.44 per ticket · Cancellation fee 20% of the ticket price ($1.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-123 · Echoes of the Subterranean · Museum/Art Gallery · rating 4.7 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $6.47 per ticket · Cancellation fee 20% of the ticket price ($1.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-125 · Echoes of the Uinta · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.39 per ticket · Cancellation fee 20% of the ticket price ($1.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-SLC-276 · Echoes Fusion Art Gallery · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $13.88 per ticket · Cancellation fee 20% of the ticket price ($2.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms

A-SLC-89 · Skyline Lagoon Adventure Park · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $14.02 per ticket · Cancellation fee 20% of the ticket price ($2.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Wheelchair rental, Benches/rest areas, Parking

A-SLC-102 · Echoes of the Valley Hall · Historic Site/Landmark · rating 4.7 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $14.31 per ticket · Cancellation fee 20% of the ticket price ($2.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Group tours, Security, High-speed Wi-Fi

A-SLC-295 · Skyline Gorge Trailhead · Nature/Scenery/Park · rating 4.7 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $16.48 per ticket · Cancellation fee 20% of the ticket price ($3.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, City passes, Self-guided tours

A-SLC-169 · Skyline Playland · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $17.09 per ticket · Cancellation fee 20% of the ticket price ($3.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, City passes, Self-guided tours, Benches/rest areas

A-SLC-231 · Celestial Ridge Canyons · Nature/Scenery/Park · rating 4.7 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $19.56 per ticket · Cancellation fee 20% of the ticket price ($3.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Family restrooms, Nursing rooms, Food markets, Tasting tours

A-SLC-14 · Crimson Gorge Trailhead · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $20.61 per ticket · Cancellation fee 20% of the ticket price ($4.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi

A-SLC-65 · Utah Quest Adventure Pass · Theme Park/Amusement Park · rating 4.7 · open 10:00-20:00 · visit 6 hours
Day ticket (no time slot) · $21.91 per ticket · Cancellation fee 20% of the ticket price ($4.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Food markets, Tasting tours

A-SLC-108 · Echoes of the Golden Spire · Historic Site/Landmark · rating 4.7 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $23.26 per ticket · Cancellation fee 20% of the ticket price ($4.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SLC-107 · Golden Ridge Observation Point · Historic Site/Landmark · rating 4.7 · open 08:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $25.44 per ticket · Cancellation fee 20% of the ticket price ($5.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-222 · Luminous of the Wasatch · Museum/Art Gallery · rating 4.7 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $25.51 per ticket · Cancellation fee 20% of the ticket price ($5.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events

A-SLC-157 · Nordic Wildlight Express · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $28.00 per ticket · Cancellation fee 20% of the ticket price ($5.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas, City passes, Self-guided tours

A-SLC-77 · Celestial Grove Enclave · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $44.33 per ticket · Cancellation fee 20% of the ticket price ($8.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Food markets, Tasting tours

A-SLC-221 · Cedar Peak Culinary Escapes · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $55.46 per ticket · Cancellation fee 20% of the ticket price ($11.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-SLC-269 · Utah of Strings Gallery · Museum/Art Gallery · rating 4.6 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Food markets, Tasting tours

A-SLC-285 · SkyDrive Builds Adventure Center · Theme Park/Amusement Park · rating 4.6 · open 09:00-20:00 · visit 8 hours
Day ticket (no time slot) · $0.31 per ticket · Cancellation fee 20% of the ticket price ($0.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-267 · Evergreen Creek Earth Renewal Sanctuary · Nature/Scenery/Park · rating 4.6 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $2.42 per ticket · Cancellation fee 20% of the ticket price ($0.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas, Family restrooms, Nursing rooms

A-SLC-223 · Echoes Light Gallery · Museum/Art Gallery · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $3.73 per ticket · Cancellation fee 20% of the ticket price ($0.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi

A-SLC-284 · Echo of the Wasatch · Museum/Art Gallery · rating 4.6 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.36 per ticket · Cancellation fee 20% of the ticket price ($0.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi

A-SLC-127 · Luminous Valley Gallery · Museum/Art Gallery · rating 4.6 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.60 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations

A-SLC-270 · Echoes Lake Combat Arts Legacy · Museum/Art Gallery · rating 4.6 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $5.29 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Parking, Food markets, Tasting tours

A-SLC-260 · Salt Heights Observation Tower · Historic Site/Landmark · rating 4.6 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $5.32 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Parking

A-SLC-118 · Echoes of Elders Hall · Historic Site/Landmark · rating 4.6 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.50 per ticket · Cancellation fee 20% of the ticket price ($1.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, City passes, Self-guided tours, Parking

A-SLC-230 · Echoes Heritage Nexus · Museum/Art Gallery · rating 4.6 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $6.19 per ticket · Cancellation fee 20% of the ticket price ($1.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-SLC-271 · Lunar Canyon Artisan Haven · Museum/Art Gallery · rating 4.6 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $6.29 per ticket · Cancellation fee 20% of the ticket price ($1.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Night markets, Bar, Evening shows

A-SLC-29 · Evergreen Traverse - Red Butte to Uinta Ridge Adventure · Nature/Scenery/Park · rating 4.6 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $7.22 per ticket · Cancellation fee 20% of the ticket price ($1.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Wheelchair rental, Benches/rest areas, Parking

A-SLC-149 · Echoes of the Hidden Path · Museum/Art Gallery · rating 4.6 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.42 per ticket · Cancellation fee 20% of the ticket price ($1.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking

A-SLC-296 · Utah Splash Adventure · Theme Park/Amusement Park · rating 4.6 · open 10:00-20:00 · visit 8 hours
Day ticket (no time slot) · $8.75 per ticket · Cancellation fee 20% of the ticket price ($1.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours

A-SLC-187 · Celestial Creek Glade · Nature/Scenery/Park · rating 4.6 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $12.47 per ticket · Cancellation fee 20% of the ticket price ($2.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Photo spots, Guided photo tours, Charging stations

A-SLC-188 · Salt Heights Viewing Platform · Historic Site/Landmark · rating 4.6 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $12.99 per ticket · Cancellation fee 20% of the ticket price ($2.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Night markets, Bar, Evening shows

A-SLC-51 · Utah Dreamscape Adventure Park · Theme Park/Amusement Park · rating 4.6 · open 08:00-22:00 · visit 7 hours
Day ticket (no time slot) · $14.20 per ticket · Cancellation fee 20% of the ticket price ($2.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-SLC-300 · Chroma Wildlight Express · Theme Park/Amusement Park · rating 4.6 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $14.68 per ticket · Cancellation fee 20% of the ticket price ($2.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, City passes, Self-guided tours

A-SLC-268 · Skyline Ridge Canyons · Nature/Scenery/Park · rating 4.6 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $14.99 per ticket · Cancellation fee 20% of the ticket price ($3.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events, Pet-friendly, Pet water stations, Pet rest area

A-SLC-193 · Golden Canyon Heritage Walk · Historic Site/Landmark · rating 4.6 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $17.51 per ticket · Cancellation fee 20% of the ticket price ($3.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-298 · Skyline of the Future: 2025 Experience · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $21.89 per ticket · Cancellation fee 20% of the ticket price ($4.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events

A-SLC-291 · Echo Vista Tower · Historic Site/Landmark · rating 4.6 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $24.29 per ticket · Cancellation fee 20% of the ticket price ($4.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area

A-SLC-184 · AquaWhale Brick Quest · Theme Park/Amusement Park · rating 4.6 · open 10:00-22:00 · visit 7 hours
Day ticket (no time slot) · $25.57 per ticket · Cancellation fee 20% of the ticket price ($5.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours

A-SLC-4 · Skyline Ridge Trail · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $28.18 per ticket · Cancellation fee 20% of the ticket price ($5.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-100 · Celestial Heights Viewing Platform · Historic Site/Landmark · rating 4.6 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $28.53 per ticket · Cancellation fee 20% of the ticket price ($5.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-115 · Salt Lake Traditional Combat Theater · Historic Site/Landmark · rating 4.6 · open 08:30-20:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $31.84 per ticket · Cancellation fee 20% of the ticket price ($6.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-299 · Echo Mirage Cove & Luminous Grotto · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $32.40 per ticket · Cancellation fee 20% of the ticket price ($6.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-101 · Celestial Heritage Spire · Historic Site/Landmark · rating 4.6 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $34.34 per ticket · Cancellation fee 20% of the ticket price ($6.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi

A-SLC-12 · Skyline Wildscape Preserve · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $35.40 per ticket · Cancellation fee 20% of the ticket price ($7.08 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences

A-SLC-225 · AdventureWorks Velocity Loop · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $37.72 per ticket · Cancellation fee 20% of the ticket price ($7.54 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-274 · Legacy of the Valley Hall · Historic Site/Landmark · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $42.94 per ticket · Cancellation fee 20% of the ticket price ($8.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Night markets, Bar, Evening shows

A-SLC-249 · Echoes View Tower · Historic Site/Landmark · rating 4.6 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $48.89 per ticket · Cancellation fee 20% of the ticket price ($9.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area

A-SLC-64 · Skyline Spectacular Ticket Center · Theme Park/Amusement Park · rating 4.6 · open 09:00-17:00 · visit 7 hours
Day ticket (no time slot) · $55.90 per ticket · Cancellation fee 20% of the ticket price ($11.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area

A-SLC-58 · Skyline Connect 5G Pod Rentals · Theme Park/Amusement Park · rating 4.6 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $61.69 per ticket · Cancellation fee 20% of the ticket price ($12.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events

A-SLC-186 · SweetForge of the Uinta · Museum/Art Gallery · rating 4.5 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.75 per ticket · Cancellation fee 20% of the ticket price ($0.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-168 · Celestial Canoe Expeditions · Nature/Scenery/Park · rating 4.5 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $4.93 per ticket · Cancellation fee 20% of the ticket price ($0.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-SLC-246 · Utah of the Past Museum · Historic Site/Landmark · rating 4.5 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.63 per ticket · Cancellation fee 20% of the ticket price ($1.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi, Private tours, Skip the line passes, VIP exclusive events, Pet-friendly, Pet water stations, Pet rest area

A-SLC-251 · Cedar Lake Traditional Combat Theater · Historic Site/Landmark · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.69 per ticket · Cancellation fee 20% of the ticket price ($1.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Private tours, Skip the line passes, VIP exclusive events

A-SLC-117 · Echoes of the Frontier Museum · Historic Site/Landmark · rating 4.5 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $7.77 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-SLC-79 · Pioneer Peaks Adventure Zone · Theme Park/Amusement Park · rating 4.5 · open 09:30-21:00 · visit 6 hours
Day ticket (no time slot) · $7.92 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events

== Sapporo ==
187 result(s):

A-CTS-48 · LEGO World Sapporo · Theme Park/Amusement Park · rating 5.0 · open 10:00-19:00 · visit 6 hours
Day ticket (no time slot) · $0.43 per ticket · Cancellation fee 20% of the ticket price ($0.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-108 · Sapporo Contemporary Art Showcase · Museum/Art Gallery · rating 5.0 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $4.40 per ticket · Cancellation fee 20% of the ticket price ($0.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-CTS-185 · Sapporo Cultural Performing Arts Center · Museum/Art Gallery · rating 5.0 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $5.33 per ticket · Cancellation fee 20% of the ticket price ($1.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations

A-CTS-8 · Hokkaido Noboribetsu Heritage Village · Historic Site/Landmark · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.72 per ticket · Cancellation fee 20% of the ticket price ($1.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-45 · Mount Fuji Adventure Park · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $6.70 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CTS-165 · Sapporo Cultural Hub · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.31 per ticket · Cancellation fee 20% of the ticket price ($1.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking

A-CTS-52 · Hokkaido Green Harmony Art Gallery · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $8.02 per ticket · Cancellation fee 20% of the ticket price ($1.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms

A-CTS-126 · Meiji Heritage Museum · Historic Site/Landmark · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.60 per ticket · Cancellation fee 20% of the ticket price ($1.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-151 · Bios Hill Adventure + ANSA Resort Culinary Experience · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $10.10 per ticket · Cancellation fee 20% of the ticket price ($2.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CTS-12 · Nopporo Forest Retro Cycling Adventure · Nature/Scenery/Park · rating 5.0 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $10.85 per ticket · Cancellation fee 20% of the ticket price ($2.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CTS-60 · Otaru Skyline Cable Car · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $11.60 per ticket · Cancellation fee 20% of the ticket price ($2.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CTS-122 · Kankyo Geijutsu No Yoko (Environmental Art Gallery) · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $12.15 per ticket · Cancellation fee 20% of the ticket price ($2.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CTS-180 · Sapporo Cultural Heritage Temple Complex · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $12.25 per ticket · Cancellation fee 20% of the ticket price ($2.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-113 · Choshikei Sapporo no Kuni (Sapporo Country) Natural Zoo · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $13.34 per ticket · Cancellation fee 20% of the ticket price ($2.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking

A-CTS-74 · Sapporo Sky Tower Experience · Museum/Art Gallery · rating 5.0 · open 09:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 17:00) · $13.95 per ticket · Cancellation fee 20% of the ticket price ($2.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-65 · Sapporo Playland Discovery Hub · Theme Park/Amusement Park · rating 5.0 · open 10:00-19:00 · visit 7 hours
Day ticket (no time slot) · $15.49 per ticket · Cancellation fee 20% of the ticket price ($3.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Wheelchair rental, Benches/rest areas

A-CTS-109 · Sapporo Coastal Heritage Center · Historic Site/Landmark · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $17.44 per ticket · Cancellation fee 20% of the ticket price ($3.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CTS-36 · Sapporo e-Access · Museum/Art Gallery · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $17.54 per ticket · Cancellation fee 20% of the ticket price ($3.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-72 · Sapporo Wax Museum · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $20.49 per ticket · Cancellation fee 20% of the ticket price ($4.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-95 · Shibuya Heritage Garden · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $22.60 per ticket · Cancellation fee 20% of the ticket price ($4.52 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-CTS-50 · Lake Shikotsu Skyline Ropeway Experience · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $23.57 per ticket · Cancellation fee 20% of the ticket price ($4.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-58 · Nijigen no Mori: Anime Adventure Park · Theme Park/Amusement Park · rating 5.0 · open 08:00-17:00 · visit 8 hours
Day ticket (no time slot) · $25.03 per ticket · Cancellation fee 20% of the ticket price ($5.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-183 · Seaside Leisure Park Kochi Bay · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $31.34 per ticket · Cancellation fee 20% of the ticket price ($6.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-CTS-154 · Sapporo Green Valley Park · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $32.94 per ticket · Cancellation fee 20% of the ticket price ($6.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations

A-CTS-142 · Prehistoric Quest Sapporo Discovery Park · Theme Park/Amusement Park · rating 5.0 · open 08:00-17:00 · visit 8 hours
Day ticket (no time slot) · $36.15 per ticket · Cancellation fee 20% of the ticket price ($7.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Parking, Wheelchair rental, Benches/rest areas

A-CTS-56 · Sapporo Adventure Pass｜Any Combo Package Benefits｜Sapporo Fun Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $37.43 per ticket · Cancellation fee 20% of the ticket price ($7.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CTS-70 · Hokkaido・Sapporo｜Toei Studio Village｜Admission · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:00 · visit 8 hours
Day ticket (no time slot) · $38.44 per ticket · Cancellation fee 20% of the ticket price ($7.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-123 · Saru Adventure Park & Mini Town · Theme Park/Amusement Park · rating 5.0 · open 08:00-17:00 · visit 8 hours
Day ticket (no time slot) · $40.55 per ticket · Cancellation fee 20% of the ticket price ($8.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CTS-136 · Sapporo Cultural Arts Hub · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $46.76 per ticket · Cancellation fee 20% of the ticket price ($9.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations

A-CTS-106 · Kujukushima Botanical & Zoological Park Mori Kirara · Nature/Scenery/Park · rating 5.0 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $60.68 per ticket · Cancellation fee 20% of the ticket price ($12.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CTS-161 · Hero Encounter Experience · Museum/Art Gallery · rating 4.9 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $4.04 per ticket · Cancellation fee 20% of the ticket price ($0.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences

A-CTS-84 · Sapporo Sound & Craft Workshop · Museum/Art Gallery · rating 4.9 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $4.38 per ticket · Cancellation fee 20% of the ticket price ($0.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CTS-76 · Sapporo Innovation Science Center · Museum/Art Gallery · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $4.41 per ticket · Cancellation fee 20% of the ticket price ($0.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking

A-CTS-168 · Sapporo Seafood Tenth Dishes Tatsura · Nature/Scenery/Park · rating 4.9 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $4.44 per ticket · Cancellation fee 20% of the ticket price ($0.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-174 · Sapporo Wild Adventure Park · Theme Park/Amusement Park · rating 4.9 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $5.43 per ticket · Cancellation fee 20% of the ticket price ($1.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-102 · Kiyotsukyo Mirror Pond Sightseeing Tour & Valley Access Pass · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $5.91 per ticket · Cancellation fee 20% of the ticket price ($1.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-CTS-63 · Sapporo Dreamland Amusement Park · Theme Park/Amusement Park · rating 4.9 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $5.98 per ticket · Cancellation fee 20% of the ticket price ($1.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CTS-53 · Sapporo Sky Wheel Observation Deck · Nature/Scenery/Park · rating 4.9 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $6.16 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-CTS-31 · Sapporo Hozu River Cruise · Nature/Scenery/Park · rating 4.9 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $6.97 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-CTS-46 · Sapporo Green Oasis · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $7.75 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-29 · Sapporo Aqua Wave Water Park · Theme Park/Amusement Park · rating 4.9 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $8.13 per ticket · Cancellation fee 20% of the ticket price ($1.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-43 · Miyagi Bay Scenic Cruise Experience · Nature/Scenery/Park · rating 4.9 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $8.16 per ticket · Cancellation fee 20% of the ticket price ($1.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CTS-156 · DRUM TAO SUPER LIVE 2025 'WADAIKO' Experience · Museum/Art Gallery · rating 4.9 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $8.57 per ticket · Cancellation fee 20% of the ticket price ($1.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-CTS-66 · Setouchi Cultural Experience Hub · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $11.53 per ticket · Cancellation fee 20% of the ticket price ($2.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-169 · Michelin Starred Kaiseki Experience in Sapporo · Museum/Art Gallery · rating 4.9 · open 11:30-21:30 · visit 2 hours
Slots: every 2 hour(s) from 11:30 (last start 19:30) · $11.89 per ticket · Cancellation fee 20% of the ticket price ($2.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-CTS-49 · Kamogawa Ocean Adventure Park · Theme Park/Amusement Park · rating 4.9 · open 09:30-17:00 · visit 7 hours
Day ticket (no time slot) · $14.42 per ticket · Cancellation fee 20% of the ticket price ($2.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-177 · Sapporo Cultural Heritage Center · Historic Site/Landmark · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $14.62 per ticket · Cancellation fee 20% of the ticket price ($2.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-133 · Okinawa Adventure Day Pass with Audio Guide · Theme Park/Amusement Park · rating 4.9 · open 09:00-17:00 · visit 7 hours
Day ticket (no time slot) · $16.11 per ticket · Cancellation fee 20% of the ticket price ($3.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-150 · Sapporo Winterland Ice Sculpture Gallery · Museum/Art Gallery · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $16.71 per ticket · Cancellation fee 20% of the ticket price ($3.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-181 · Sapporo Awa Odori Cultural Stage · Historic Site/Landmark · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.60 per ticket · Cancellation fee 20% of the ticket price ($4.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-27 · Sapporo Sky Tower Observation Deck · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $29.77 per ticket · Cancellation fee 20% of the ticket price ($5.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-112 · Sapporo Riverside Botanical Garden · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $40.76 per ticket · Cancellation fee 20% of the ticket price ($8.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-CTS-69 · Moiwa Summit Ropeway & Morisu Mini Cable Car Experience · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $59.35 per ticket · Cancellation fee 20% of the ticket price ($11.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CTS-9 · Sky Panorama JR Tower Observation Deck · Nature/Scenery/Park · rating 4.8 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $1.66 per ticket · Cancellation fee 20% of the ticket price ($0.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences

A-CTS-7 · Mt. Usu Cable Car & Toyako Skyview · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $3.99 per ticket · Cancellation fee 20% of the ticket price ($0.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-26 · Hokkaido Asahiyama Wildlife Sanctuary · Nature/Scenery/Park · rating 4.8 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.75 per ticket · Cancellation fee 20% of the ticket price ($0.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-166 · Climbing and Viewing Akame 48 Waterfalls with Aquarium Access · Nature/Scenery/Park · rating 4.8 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $5.32 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-CTS-23 · Hokkaido Asahiyama Wildlife & Winter Wonderland Tour · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:00 · visit 6 hours
Day ticket (no time slot) · $5.48 per ticket · Cancellation fee 20% of the ticket price ($1.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-80 · Arima Onsen Taiko No Yu Spa and Theme Park · Theme Park/Amusement Park · rating 4.8 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $6.68 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Wheelchair rental, Benches/rest areas

A-CTS-179 · Sapporo Cultural Yatai Pavilion · Museum/Art Gallery · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.77 per ticket · Cancellation fee 20% of the ticket price ($1.55 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-131 · Sapporo Green Park & Cultural Hall & Historical Residence · Historic Site/Landmark · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.97 per ticket · Cancellation fee 20% of the ticket price ($1.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CTS-25 · Sapporo Tower Observation Deck · Historic Site/Landmark · rating 4.8 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $8.42 per ticket · Cancellation fee 20% of the ticket price ($1.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-90 · Sapporo Paleontology Discovery Center · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $10.53 per ticket · Cancellation fee 20% of the ticket price ($2.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-CTS-47 · Sapporo Ocean View Aquarium · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $10.58 per ticket · Cancellation fee 20% of the ticket price ($2.12 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-127 · Sapporo Dome Exploration · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $11.98 per ticket · Cancellation fee 20% of the ticket price ($2.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-1 · Sapporo JR Tower Sky View Deck · Nature/Scenery/Park · rating 4.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $12.54 per ticket · Cancellation fee 20% of the ticket price ($2.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CTS-163 · Kinnikuman Heritage Center · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $13.13 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-124 · Taki Night Sky Observation Spot · Nature/Scenery/Park · rating 4.8 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $15.51 per ticket · Cancellation fee 20% of the ticket price ($3.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-CTS-54 · Sapporo Skyview Aquarium & Observatory · Museum/Art Gallery · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.27 per ticket · Cancellation fee 20% of the ticket price ($3.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-33 · Huis Ten Bosch: Cultural Experience | Sapporo, Hokkaido, Japan · Historic Site/Landmark · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $20.16 per ticket · Cancellation fee 20% of the ticket price ($4.03 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations

A-CTS-73 · Hokkaido Artisan Craft Fair · Museum/Art Gallery · rating 4.8 · open 10:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $20.19 per ticket · Cancellation fee 20% of the ticket price ($4.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-116 · Kodo Performance in Sapporo 2025 “Everlasting” June 25th (Wed) - 29th (Sun), 2025 Viewing Tickets Available · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:00 · visit 7 hours
Day ticket (no time slot) · $23.75 per ticket · Cancellation fee 20% of the ticket price ($4.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-182 · Sapporo Automotive Heritage Center · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $25.76 per ticket · Cancellation fee 20% of the ticket price ($5.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences

A-CTS-18 · Sapporo Sky Wheel · Nature/Scenery/Park · rating 4.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $29.36 per ticket · Cancellation fee 20% of the ticket price ($5.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking

A-CTS-62 · Sapporo Marine Adventure Park · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $34.32 per ticket · Cancellation fee 20% of the ticket price ($6.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-CTS-22 · Sapporo Ocean View Aquarium Complex · Nature/Scenery/Park · rating 4.8 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $82.47 per ticket · Cancellation fee 20% of the ticket price ($16.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-171 · Sapporo Coastal Ocean Festival Fireworks Display · Nature/Scenery/Park · rating 4.7 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $3.47 per ticket · Cancellation fee 20% of the ticket price ($0.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-78 · Kujukushima Ocean View Center · Nature/Scenery/Park · rating 4.7 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $3.93 per ticket · Cancellation fee 20% of the ticket price ($0.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-CTS-164 · Sapporo River Scenic Cruise with a Guide · Historic Site/Landmark · rating 4.7 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $6.28 per ticket · Cancellation fee 20% of the ticket price ($1.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CTS-143 · Kakegawa Kachouen: Kakegawa Bloom and Aviary Park · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.85 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-96 · Sapporo Cosmo Tower Observation Deck · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $7.07 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows

A-CTS-159 · Ninja+Kabuki Sapporo · Museum/Art Gallery · rating 4.7 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $9.00 per ticket · Cancellation fee 20% of the ticket price ($1.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-20 · Asahiyama Wildlife Experience · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $10.63 per ticket · Cancellation fee 20% of the ticket price ($2.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Wheelchair rental, Benches/rest areas

A-CTS-14 · Sapporo Adventure Pass 2-Day | E-Ticket · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $10.86 per ticket · Cancellation fee 20% of the ticket price ($2.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-CTS-71 · Sapporo Cultural Heritage Pass 2025 · Museum/Art Gallery · rating 4.7 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $11.11 per ticket · Cancellation fee 20% of the ticket price ($2.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-61 · Hokkaido Goryokaku Skyview Spot · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $11.95 per ticket · Cancellation fee 20% of the ticket price ($2.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-99 · Shirotori Wildlife Park · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $12.43 per ticket · Cancellation fee 20% of the ticket price ($2.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-129 · Greenland Adventure Park (Alpine Theme Park) · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $13.84 per ticket · Cancellation fee 20% of the ticket price ($2.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-125 · Sapporo Dome Baseball Experience | Hokkaido Lions Lower Level Infield Seat Ticket | Includes Official Lions Support Towel · Theme Park/Amusement Park · rating 4.7 · open 09:00-21:00 · visit 7 hours
Day ticket (no time slot) · $23.33 per ticket · Cancellation fee 20% of the ticket price ($4.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-178 · Sapporo Outer Market Exploration · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $31.59 per ticket · Cancellation fee 20% of the ticket price ($6.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-CTS-82 · Sapporo Regional Wildlife Park Entrance (Hokkaido) · Nature/Scenery/Park · rating 4.7 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $32.01 per ticket · Cancellation fee 20% of the ticket price ($6.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-CTS-115 · Sapporo Sky Adventure Express with Attractions Pass · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $32.65 per ticket · Cancellation fee 20% of the ticket price ($6.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-64 · Hakodate Castle and Kita Academy Experience · Historic Site/Landmark · rating 4.7 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $42.23 per ticket · Cancellation fee 20% of the ticket price ($8.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-83 · Sapporo Dolphin Observation Sea Tour · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $1.43 per ticket · Cancellation fee 20% of the ticket price ($0.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-CTS-98 · Sapporo Botanical Gardens with Tropical Flora · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $1.51 per ticket · Cancellation fee 20% of the ticket price ($0.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-141 · Sapporo Egyptian Antiquities Museum · Museum/Art Gallery · rating 4.6 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $2.24 per ticket · Cancellation fee 20% of the ticket price ($0.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-51 · Okinawa World Experience Center · Nature/Scenery/Park · rating 4.6 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $4.37 per ticket · Cancellation fee 20% of the ticket price ($0.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, High-speed Wi-Fi

A-CTS-132 · Sapporo Coastal Fireworks Festival Experience · Nature/Scenery/Park · rating 4.6 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $5.88 per ticket · Cancellation fee 20% of the ticket price ($1.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-CTS-16 · Warner Bros. Studio Experience Sapporo · Theme Park/Amusement Park · rating 4.6 · open 09:30-17:00 · visit 6 hours
Day ticket (no time slot) · $6.15 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-2 · Sapporo Mount Moiwa Skyline and Mini Cable Car · Nature/Scenery/Park · rating 4.6 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.24 per ticket · Cancellation fee 20% of the ticket price ($1.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 11 s. This call took 11 min. Time now: 2027-08-02 09:11:11]
```

</details>

**2. `search_hotels`**(check_out="2027-10-09", city="Dubai,Salt Lake,Sapporo", top_k=100, check_in="2027-10-06") → ok · 0.07s

<details><summary>Result (1509 lines, 207,531 characters)</summary>

```text
== Dubai ==
200 result(s):

H-DXB-92 · Dubai Suites Hotel 61 · 2★ · rating 10.0 · Dubai – east · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles
2027-10-06–2027-10-09 (3 night(s)), total per room: single $126.75 · standard double $169.00 · standard twin $169.00 · triple $219.70 · family $270.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-67 · Dubai Skyline Ocean Resort · 2★ · rating 10.0 · Dubai – east · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $134.06 · standard double $178.75 · standard twin $178.75 · triple $232.38 · family $286.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-108 · Al Marhaba Bayview Resort · 2★ · rating 10.0 · Dubai – centre · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $148.69 · standard double $198.25 · standard twin $198.25 · triple $257.72
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-14 · Dubai Desert Garden Resort · 2.5★ · rating 10.0 · Dubai – south-east · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding
2027-10-06–2027-10-09 (3 night(s)), total per room: single $163.31 · standard double $217.75 · standard twin $217.75 · triple $283.08
Free cancellation

H-DXB-103 · Dubai Royal Suites 2 · 3★ · rating 10.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $177.94 · standard double $237.25 · standard twin $237.25 · family $379.60
Free cancellation

H-DXB-174 · Seaside Azure Resort and Garden · 2.5★ · rating 10.0 · Dubai – west · Easyrest Inn (Easyrest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $180.38 · standard double $240.50 · standard twin $240.50 · triple $312.65 · family $384.80
Free cancellation

H-DXB-55 · Dubai Inn Hotel 37 · 3★ · rating 10.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $185.25 · standard double $247.00 · standard twin $247.00 · triple $321.10 · family $395.20
Free cancellation

H-DXB-39 · Dubai Inn Resort 27 · 3.5★ · rating 10.0 · Dubai – east · Oriel Suites (Oriel Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $214.50 · standard double $286.00 · standard twin $286.00 · deluxe double $400.40 · deluxe twin $400.40 · triple $371.80 · family $457.60
Free cancellation

H-DXB-77 · Dubai Grand Inn 51 · 4★ · rating 10.0 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $302.25 · standard double $403.00 · standard twin $403.00 · deluxe double $564.20 · deluxe twin $564.20 · triple $523.90 · suite $1,007.50
Free cancellation

H-DXB-144 · Al Dhafra Coastal Resort · 4★ · rating 10.0 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $312.00 · standard double $416.00 · standard twin $416.00 · deluxe double $582.40 · deluxe twin $582.40 · suite $1,040.00
Free cancellation

H-DXB-6 · Golden Sands Desert Resort · 4.5★ · rating 10.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $319.31 · standard double $425.75 · standard twin $425.75 · deluxe double $596.05 · deluxe twin $596.05 · suite $1,064.38
Free cancellation

H-DXB-184 · Dubai Royal Resort 45 · 2.5★ · rating 9.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $170.62 · standard double $227.50 · standard twin $227.50 · triple $295.75
Free cancellation

H-DXB-25 · Dubai Pearl Inn 17 · 4★ · rating 9.8 · Dubai – south-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $253.50 · standard double $338.00 · standard twin $338.00 · deluxe double $473.20 · deluxe twin $473.20 · family $540.80 · suite $845.00
Free cancellation

H-DXB-173 · Marina Bay Garden Resort · 4★ · rating 9.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $258.38 · standard double $344.50 · standard twin $344.50 · deluxe double $482.30 · deluxe twin $482.30 · triple $447.85 · suite $861.25
Free cancellation

H-DXB-129 · Dubai Skyline Garden Resort · 4★ · rating 9.8 · Dubai – west · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $275.44 · standard double $367.25 · standard twin $367.25 · deluxe double $514.15 · deluxe twin $514.15 · triple $477.42 · family $587.60 · suite $918.12
Free cancellation

H-DXB-61 · Dubai Skyline Harmony Resort · 4★ · rating 9.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding
2027-10-06–2027-10-09 (3 night(s)), total per room: single $290.06 · standard double $386.75 · standard twin $386.75 · deluxe double $541.45 · deluxe twin $541.45 · triple $502.78 · suite $966.88
Free cancellation

H-DXB-16 · Dubai View Resort 11 · 4.5★ · rating 9.8 · Dubai – east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $355.88 · standard double $474.50 · standard twin $474.50 · deluxe double $664.30 · deluxe twin $664.30 · triple $616.85 · family $759.20 · suite $1,186.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-147 · Dubai Pearl Suites 20 · 5★ · rating 9.8 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $450.94 · standard double $601.25 · standard twin $601.25 · deluxe double $841.75 · deluxe twin $841.75 · triple $781.62 · suite $1,503.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-27 · Dubai Inn Suites 19 · 2.5★ · rating 9.6 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $160.88 · standard double $214.50 · standard twin $214.50 · triple $278.85
Free cancellation

H-DXB-53 · Al Maktoum Skyline Resort Villas · 3★ · rating 9.6 · Dubai – centre · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.57 · standard double $256.76 · standard twin $256.76
Free cancellation

H-DXB-137 · Azure Horizon Skyline Resort · 4.5★ · rating 9.6 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $343.69 · standard double $458.25 · standard twin $458.25 · deluxe double $641.55 · deluxe twin $641.55 · triple $595.72 · family $733.20 · suite $1,145.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-28 · Dubai Sky Hotel 20 · 5★ · rating 9.6 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $363.19 · standard double $484.25 · standard twin $484.25 · deluxe double $677.95 · deluxe twin $677.95 · triple $629.53 · family $774.80 · suite $1,210.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-36 · Dubai Plaza Inn 25 · 5★ · rating 9.6 · Dubai – south-east · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $392.44 · standard double $523.25 · standard twin $523.25 · deluxe double $732.55 · deluxe twin $732.55 · triple $680.22 · family $837.20 · suite $1,308.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-2 · Dubai Resort Suites 2 · 5★ · rating 9.6 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $402.19 · standard double $536.25 · standard twin $536.25 · deluxe double $750.75 · deluxe twin $750.75 · triple $697.12 · suite $1,340.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-119 · Dubai Grand Inn 7 · 2.5★ · rating 9.4 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $163.31 · standard double $217.75 · standard twin $217.75 · triple $283.08
Free cancellation

H-DXB-80 · Al Marqas Oasis Resort · 4★ · rating 9.4 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $227.20 · standard double $302.93 · standard twin $302.93 · deluxe double $424.11 · deluxe twin $424.11 · triple $393.81 · family $484.69 · suite $757.33
Free cancellation

H-DXB-114 · Al Qasim Oasis Resort · 4.5★ · rating 9.4 · Dubai – west · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $314.44 · standard double $419.25 · standard twin $419.25 · deluxe double $586.95 · deluxe twin $586.95 · triple $545.03 · suite $1,048.12
Free cancellation

H-DXB-45 · Dubai Sky Resort 31 · 5★ · rating 9.4 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $318.10 · standard double $424.13 · standard twin $424.13 · deluxe double $593.78 · deluxe twin $593.78 · family $678.60 · suite $1,060.32
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-170 · Dubai Plaza Suites 35 · 5★ · rating 9.4 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $406.51 · standard double $542.02 · standard twin $542.02 · deluxe double $758.82 · deluxe twin $758.82 · family $867.23 · suite $1,355.04
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-121 · Al Mina Bay Resort and Spa · 2.5★ · rating 9.2 · Dubai – west · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $148.69 · standard double $198.25 · standard twin $198.25 · triple $257.72 · family $317.20
Free cancellation

H-DXB-105 · Al Marjan Bay Resort · 3★ · rating 9.2 · Dubai – centre · Oriel Suites (Oriel Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $199.88 · standard double $266.50 · standard twin $266.50
Free cancellation

H-DXB-17 · Sunset Mirage Beach Resort · 3.5★ · rating 9.2 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $207.19 · standard double $276.25 · standard twin $276.25 · deluxe double $386.75 · deluxe twin $386.75 · triple $359.12 · family $442.00
Free cancellation

H-DXB-50 · Dubai Inn 35 · 4★ · rating 9.2 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $238.88 · standard double $318.50 · standard twin $318.50 · deluxe double $445.90 · deluxe twin $445.90 · triple $414.05 · family $509.60 · suite $796.25
Free cancellation

H-DXB-24 · Dubai Central Hotel 16 · 3.5★ · rating 9.2 · Dubai – centre · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · deluxe double $491.40 · deluxe twin $491.40 · triple $456.30
Free cancellation

H-DXB-90 · Dubai Central Inn 60 · 4★ · rating 9.2 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $280.31 · standard double $373.75 · standard twin $373.75 · deluxe double $523.25 · deluxe twin $523.25 · triple $485.88 · family $598.00 · suite $934.38
Free cancellation

H-DXB-104 · Al Marjan Beachfront Resort · 4.5★ · rating 9.2 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $283.88 · standard double $378.51 · standard twin $378.51 · deluxe double $529.92 · deluxe twin $529.92 · triple $492.06 · suite $946.28
Free cancellation

H-DXB-93 · Dubai Resort Suites 62 · 4.5★ · rating 9.2 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $307.12 · standard double $409.50 · standard twin $409.50 · deluxe double $573.30 · deluxe twin $573.30 · suite $1,023.75
Free cancellation

H-DXB-78 · Al Zahraa Skyline Resort · 5★ · rating 9.2 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $377.81 · standard double $503.75 · standard twin $503.75 · deluxe double $705.25 · deluxe twin $705.25 · triple $654.88 · suite $1,259.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-134 · Al Dhafra Bayview Resort · 4.5★ · rating 9.2 · Dubai – west · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $380.25 · standard double $507.00 · standard twin $507.00 · deluxe double $709.80 · deluxe twin $709.80 · suite $1,267.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-195 · Dubai Sunrise Suites 51 · 5★ · rating 9.2 · Dubai – west · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $387.56 · standard double $516.75 · standard twin $516.75 · deluxe double $723.45 · deluxe twin $723.45 · triple $671.78 · family $826.80 · suite $1,291.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-62 · Al Seerah Cultural Resort · 5★ · rating 9.2 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $409.50 · standard double $546.00 · standard twin $546.00 · deluxe double $764.40 · deluxe twin $764.40 · suite $1,365.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-47 · Dubai Garden Inn 33 · 5★ · rating 9.2 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $424.12 · standard double $565.50 · standard twin $565.50 · deluxe double $791.70 · deluxe twin $791.70 · triple $735.15 · suite $1,413.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-177 · Dubai Central Suites 39 · 5★ · rating 9.2 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $424.12 · standard double $565.50 · standard twin $565.50 · deluxe double $791.70 · deluxe twin $791.70 · triple $735.15 · suite $1,413.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-40 · Dubai Plaza Resort 28 · 2.5★ · rating 9.0 · Dubai – south-east · Easyrest Inn (Easyrest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $143.81 · standard double $191.75 · standard twin $191.75 · triple $249.28 · family $306.80
Free cancellation

H-DXB-169 · Dubai Deluxe Suites 34 · 3★ · rating 9.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $173.06 · standard double $230.75 · standard twin $230.75 · triple $299.98 · family $369.20
Free cancellation

H-DXB-32 · Dubai Pearl Inn 23 · 3★ · rating 9.0 · Dubai – east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $177.94 · standard double $237.25 · standard twin $237.25
Free cancellation

H-DXB-11 · Dubai Palace Inn 7 · 3★ · rating 9.0 · Dubai – south-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $180.38 · standard double $240.50 · standard twin $240.50 · triple $312.65
Free cancellation

H-DXB-87 · Dubai Skyline Resort · 3★ · rating 9.0 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $185.25 · standard double $247.00 · standard twin $247.00 · family $395.20
Free cancellation

H-DXB-156 · Dubai Plaza Inn 27 · 3.5★ · rating 9.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Spa, Gym, Premium bedding, Bar, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $191.28 · standard double $255.04 · standard twin $255.04 · deluxe double $357.05 · deluxe twin $357.05 · triple $331.55
Free cancellation

H-DXB-113 · Dubai Royal Hotel 4 · 3★ · rating 9.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.56 · standard double $256.75 · standard twin $256.75 · triple $333.78 · family $410.80
Free cancellation

H-DXB-150 · Dubai Sky Hotel 23 · 3★ · rating 9.0 · Dubai – west · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $197.44 · standard double $263.25 · standard twin $263.25 · triple $342.22
Free cancellation

H-DXB-83 · Dubai Pearl Resort 55 · 3★ · rating 9.0 · Dubai – east · Oriel Suites (Oriel Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $199.88 · standard double $266.50 · standard twin $266.50 · triple $346.45
Free cancellation

H-DXB-158 · Seaside Horizon Resort and Spa · 3.5★ · rating 9.0 · Dubai – west · Oriel Suites (Oriel Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $203.77 · standard double $271.69 · standard twin $271.69 · deluxe double $380.37 · deluxe twin $380.37 · family $434.71
Free cancellation

H-DXB-59 · Dubai Deluxe Suites 39 · 3.5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $207.19 · standard double $276.25 · standard twin $276.25 · deluxe double $386.75 · deluxe twin $386.75 · triple $359.12 · family $442.00
Free cancellation

H-DXB-41 · Dune Horizon Skyline Resort · 3.5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $212.06 · standard double $282.75 · standard twin $282.75 · deluxe double $395.85 · deluxe twin $395.85 · triple $367.58
Free cancellation

H-DXB-70 · Dubai Deluxe Resort 46 · 3.5★ · rating 9.0 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $229.12 · standard double $305.50 · standard twin $305.50 · deluxe double $427.70 · deluxe twin $427.70
Free cancellation

H-DXB-7 · Dubai Central Suites 4 · 3.5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $231.56 · standard double $308.75 · standard twin $308.75 · deluxe double $432.25 · deluxe twin $432.25 · triple $401.38 · family $494.00
Free cancellation

H-DXB-12 · Dubai Plaza Resort 8 · 4★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $253.50 · standard double $338.00 · standard twin $338.00 · deluxe double $473.20 · deluxe twin $473.20 · triple $439.40 · suite $845.00
Free cancellation

H-DXB-34 · Dubai Skyline Heritage Resort · 4★ · rating 9.0 · Dubai – south-east · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25 · deluxe double $477.75 · deluxe twin $477.75 · triple $443.62 · suite $853.12
Free cancellation

H-DXB-65 · Dubai Grand Suites 43 · 4★ · rating 9.0 · Dubai – south-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · deluxe double $491.40 · deluxe twin $491.40 · triple $456.30 · family $561.60 · suite $877.50
Free cancellation

H-DXB-120 · Dubai Central Suites 8 · 4★ · rating 9.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $269.93 · standard double $359.90 · standard twin $359.90 · deluxe double $503.86 · deluxe twin $503.86 · triple $467.87 · family $575.84 · suite $899.75
Free cancellation

H-DXB-192 · Al Maktoum Bay Resort and Spa · 4★ · rating 9.0 · Dubai – west · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $282.75 · standard double $377.00 · standard twin $377.00 · deluxe double $527.80 · deluxe twin $527.80 · triple $490.10 · suite $942.50
Free cancellation

H-DXB-75 · Dubai Resort Inn 50 · 4★ · rating 9.0 · Dubai – centre · Saffron Suites (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $287.62 · standard double $383.50 · standard twin $383.50 · deluxe double $536.90 · deluxe twin $536.90 · family $613.60 · suite $958.75
Free cancellation

H-DXB-175 · Dubai Pearl Hotel 37 · 4.5★ · rating 9.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $289.71 · standard double $386.28 · standard twin $386.28 · deluxe double $540.79 · deluxe twin $540.79 · triple $502.16 · family $618.04 · suite $965.69
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-84 · Dubai Grand Hotel 56 · 4.5★ · rating 9.0 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $312.00 · standard double $416.00 · standard twin $416.00 · deluxe double $582.40 · deluxe twin $582.40 · triple $540.80 · suite $1,040.00
Free cancellation

H-DXB-97 · Al Waha Desert Garden Resort · 4.5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $316.88 · standard double $422.50 · standard twin $422.50 · deluxe double $591.50 · deluxe twin $591.50 · triple $549.25 · suite $1,056.25
Free cancellation

H-DXB-190 · Dubai Marina Resort · 4★ · rating 9.0 · Dubai – centre · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $316.88 · standard double $422.50 · standard twin $422.50 · deluxe double $591.50 · deluxe twin $591.50 · triple $549.25 · family $676.00 · suite $1,056.25
Free cancellation

H-DXB-1 · Dubai Sky Inn 1 · 4.5★ · rating 9.0 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $321.75 · standard double $429.00 · standard twin $429.00 · deluxe double $600.60 · deluxe twin $600.60 · triple $557.70 · suite $1,072.50
Free cancellation

H-DXB-13 · Dubai Sunrise Resort 9 · 5★ · rating 9.0 · Dubai – east · Saffron Palace (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $334.33 · standard double $445.77 · standard twin $445.77 · deluxe double $624.08 · deluxe twin $624.08 · triple $579.51 · suite $1,114.44
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-136 · Al Dhow Bay Resort and Garden · 4.5★ · rating 9.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $351.00 · standard double $468.00 · standard twin $468.00 · deluxe double $655.20 · deluxe twin $655.20 · suite $1,170.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-85 · Dubai Sunrise Hotel 57 · 5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $355.17 · standard double $473.57 · standard twin $473.57 · deluxe double $662.99 · deluxe twin $662.99 · triple $615.64 · suite $1,183.92
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-101 · Sahara Oasis Garden Resort · 4.5★ · rating 9.0 · Dubai – centre · Saffron Palace (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $387.56 · standard double $516.75 · standard twin $516.75 · deluxe double $723.45 · deluxe twin $723.45 · triple $671.78 · family $826.80 · suite $1,291.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-142 · Dubai Sky Inn 17 · 4.5★ · rating 9.0 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $392.44 · standard double $523.25 · standard twin $523.25 · deluxe double $732.55 · deluxe twin $732.55 · triple $680.22 · family $837.20 · suite $1,308.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-15 · Dubai Resort Suites 10 · 5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $394.88 · standard double $526.50 · standard twin $526.50 · deluxe double $737.10 · deluxe twin $737.10 · triple $684.45 · family $842.40 · suite $1,316.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-38 · Al Dhafra Heritage Garden Resort · 5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $416.81 · standard double $555.75 · standard twin $555.75 · deluxe double $778.05 · deluxe twin $778.05 · triple $722.48 · family $889.20 · suite $1,389.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-178 · Dubai Deluxe Inn 40 · 4.5★ · rating 9.0 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $419.25 · standard double $559.00 · standard twin $559.00 · deluxe double $782.60 · deluxe twin $782.60 · triple $726.70 · suite $1,397.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-89 · Dubai Creek Garden Resort · 5★ · rating 9.0 · Dubai – south-east · Saffron Palace (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $426.56 · standard double $568.75 · standard twin $568.75 · deluxe double $796.25 · deluxe twin $796.25 · triple $739.38 · suite $1,421.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-99 · Al Seeb Garden Resort · 2.5★ · rating 8.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $143.81 · standard double $191.75 · standard twin $191.75
Free cancellation

H-DXB-71 · Desert Harmony Oasis Resort · 2.5★ · rating 8.8 · Dubai – east · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $151.12 · standard double $201.50 · standard twin $201.50 · triple $261.95
Free cancellation

H-DXB-91 · Al Minaa Oasis Resort and Spa · 3.5★ · rating 8.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $163.69 · standard double $218.25 · standard twin $218.25 · deluxe double $305.55 · deluxe twin $305.55 · triple $283.73
Free cancellation

H-DXB-149 · Dubai Inn Suites 22 · 3★ · rating 8.8 · Dubai – west · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $164.50 · standard double $219.33 · standard twin $219.33 · triple $285.13 · family $350.93
Free cancellation

H-DXB-110 · Al Marjan Oasis Resort Palace · 3★ · rating 8.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $177.94 · standard double $237.25 · standard twin $237.25 · triple $308.42 · family $379.60
Free cancellation

H-DXB-133 · Dubai Sky Hotel 13 · 2.5★ · rating 8.8 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $177.94 · standard double $237.25 · standard twin $237.25 · triple $308.42
Free cancellation

H-DXB-131 · Dubai Bayview Resort · 3★ · rating 8.8 · Dubai – west · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $187.69 · standard double $250.25 · standard twin $250.25 · triple $325.33 · family $400.40
Free cancellation

H-DXB-30 · Al Bahr Skyline Resort · 3.5★ · rating 8.8 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Spa, Gym, Premium bedding
2027-10-06–2027-10-09 (3 night(s)), total per room: single $221.81 · standard double $295.75 · standard twin $295.75 · deluxe double $414.05 · deluxe twin $414.05 · triple $384.48
Free cancellation

H-DXB-102 · Dubai Plaza Suites 1 · 3.5★ · rating 8.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $226.69 · standard double $302.25 · standard twin $302.25 · deluxe double $423.15 · deluxe twin $423.15 · triple $392.92 · family $483.60
Free cancellation

H-DXB-181 · Dubai Sunrise Hotel 43 · 3.5★ · rating 8.8 · Dubai – west · Oriel Suites (Oriel Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $226.69 · standard double $302.25 · standard twin $302.25 · deluxe double $423.15 · deluxe twin $423.15 · triple $392.92
Free cancellation

H-DXB-185 · Dubai Sunrise Hotel 46 · 3★ · rating 8.8 · Dubai – centre · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $226.69 · standard double $302.25 · standard twin $302.25 · triple $392.92 · family $483.60
Free cancellation

H-DXB-140 · Dubai Coastal Resort Villas · 3.5★ · rating 8.8 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $229.12 · standard double $305.50 · standard twin $305.50 · deluxe double $427.70 · deluxe twin $427.70 · triple $397.15 · family $488.80
Free cancellation

H-DXB-182 · Dubai Palace Inn 44 · 3.5★ · rating 8.8 · Dubai – centre · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $233.17 · standard double $310.90 · standard twin $310.90 · deluxe double $435.25 · deluxe twin $435.25
Free cancellation

H-DXB-33 · Dubai Desert Harmony Resort · 4★ · rating 8.8 · Dubai – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Spa, Gym, Premium bedding, Bar, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $251.06 · standard double $334.75 · standard twin $334.75 · deluxe double $468.65 · deluxe twin $468.65 · suite $836.88
Free cancellation

H-DXB-58 · Dubai Horizon Skyline Resort · 4★ · rating 8.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $251.06 · standard double $334.75 · standard twin $334.75 · deluxe double $468.65 · deluxe twin $468.65 · triple $435.18 · suite $836.88
Free cancellation

H-DXB-106 · Azure Horizon Garden Resort · 4★ · rating 8.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25 · deluxe double $477.75 · deluxe twin $477.75 · suite $853.12
Free cancellation

H-DXB-74 · Dubai Boutique Inn 49 · 4★ · rating 8.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · deluxe double $491.40 · deluxe twin $491.40 · triple $456.30 · suite $877.50
Free cancellation

H-DXB-162 · Serenity Bay Resort and Garden · 4★ · rating 8.8 · Dubai – centre · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Communal kitchens, Laundry, Lockers, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $275.44 · standard double $367.25 · standard twin $367.25 · deluxe double $514.15 · deluxe twin $514.15 · triple $477.42 · family $587.60 · suite $918.12
Free cancellation

H-DXB-168 · Al Maktoum Bay Resort and Garden · 4★ · rating 8.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $285.19 · standard double $380.25 · standard twin $380.25 · deluxe double $532.35 · deluxe twin $532.35 · triple $494.32 · family $608.40 · suite $950.62
Free cancellation

H-DXB-66 · Dubai Skyline Manor Resort · 4★ · rating 8.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Spa, Gym, Premium bedding
2027-10-06–2027-10-09 (3 night(s)), total per room: single $292.50 · standard double $390.00 · standard twin $390.00 · deluxe double $546.00 · deluxe twin $546.00 · triple $507.00 · suite $975.00
Free cancellation

H-DXB-82 · Dubai Royal Resort 54 · 4.5★ · rating 8.8 · Dubai – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $292.50 · standard double $390.00 · standard twin $390.00 · deluxe double $546.00 · deluxe twin $546.00 · suite $975.00
Free cancellation

H-DXB-128 · Dubai Royal Resort 11 · 4★ · rating 8.8 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $312.00 · standard double $416.00 · standard twin $416.00 · deluxe double $582.40 · deluxe twin $582.40 · triple $540.80 · family $665.60 · suite $1,040.00
Free cancellation

H-DXB-60 · Dubai Garden Inn 40 · 4.5★ · rating 8.8 · Dubai – east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $316.68 · standard double $422.23 · standard twin $422.23 · deluxe double $591.13 · deluxe twin $591.13 · triple $548.91 · suite $1,055.59
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

== Salt Lake ==
200 result(s):

H-SLC-129 · Salt Lake Boutique Resort 129 · 2★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $158.44 · standard double $211.25 · standard twin $211.25 · triple $274.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-72 · Sunset Creek Garden Resort · 3★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.51 · standard double $256.68 · standard twin $256.68 · triple $333.69 · family $410.69
Free cancellation

H-SLC-15 · Salt Lake Inn Suites 10 · 3★ · rating 10.0 · Salt Lake – west 1 · Saltmarsh Suites (Saltmarsh Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $195.00 · standard double $260.00 · standard twin $260.00 · triple $338.00
Free cancellation

H-SLC-50 · Salt Lake Grand Suites 33 · 3.5★ · rating 10.0 · Salt Lake – west 1 · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $214.50 · standard double $286.00 · standard twin $286.00 · deluxe double $400.40 · deluxe twin $400.40
Free cancellation

H-SLC-109 · Salt Lake Boutique Inn 109 · 3.5★ · rating 10.0 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $231.56 · standard double $308.75 · standard twin $308.75 · deluxe double $432.25 · deluxe twin $432.25 · triple $401.38
Free cancellation

H-SLC-95 · Salt Lake Sky Hotel 58 · 3.5★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $248.62 · standard double $331.50 · standard twin $331.50 · deluxe double $464.10 · deluxe twin $464.10 · triple $430.95 · family $530.40
Free cancellation

H-SLC-142 · Salt Lake Sunrise Resort 142 · 4★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $329.06 · standard double $438.75 · standard twin $438.75 · deluxe double $614.25 · deluxe twin $614.25 · triple $570.38 · suite $1,096.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-121 · Salt Lake Garden Inn 121 · 3★ · rating 9.9 · Salt Lake – east · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $182.81 · standard double $243.75 · standard twin $243.75
Free cancellation

H-SLC-118 · Salt Lake Sky Inn 118 · 5★ · rating 9.9 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-06–2027-10-09 (3 night(s)), total per room: single $380.25 · standard double $507.00 · standard twin $507.00 · deluxe double $709.80 · deluxe twin $709.80 · triple $659.10 · family $811.20 · suite $1,267.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-114 · Salt Lake Garden Suites 114 · 3★ · rating 9.8 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Bathtubs/jacuzzis, Spa, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $173.06 · standard double $230.75 · standard twin $230.75 · triple $299.98
Free cancellation

H-SLC-167 · Salt Lake Palace Inn 167 · 3★ · rating 9.8 · Salt Lake – west 1 · Saltmarsh Suites (Saltmarsh Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.56 · standard double $256.75 · standard twin $256.75 · triple $333.78 · family $410.80
Free cancellation

H-SLC-156 · Salt Lake Boutique Inn 156 · 1★ · rating 9.6 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $90.19 · standard double $120.25 · standard twin $120.25 · triple $156.32
Free cancellation

H-SLC-110 · Salt Lake Park Inn 110 · 2.5★ · rating 9.6 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $163.31 · standard double $217.75 · standard twin $217.75 · triple $283.08
Free cancellation

H-SLC-150 · Salt Lake Sunrise Resort 150 · 3★ · rating 9.6 · Salt Lake – east · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $168.19 · standard double $224.25 · standard twin $224.25 · triple $291.52 · family $358.80
Free cancellation

H-SLC-19 · Salt Lake Valley Manor Resort · 3★ · rating 9.6 · Salt Lake – centre · Saltmarsh Suites (Saltmarsh Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $221.81 · standard double $295.75 · standard twin $295.75
Free cancellation

H-SLC-90 · Mountain Skyline Resort Retreat · 5★ · rating 9.6 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $370.50 · standard double $494.00 · standard twin $494.00 · deluxe double $691.60 · deluxe twin $691.60 · triple $642.20 · suite $1,235.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-45 · Salt Lake Garden Resort 29 · 5★ · rating 9.6 · Salt Lake – west 1 · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $386.48 · standard double $515.31 · standard twin $515.31 · deluxe double $721.44 · deluxe twin $721.44 · family $824.50 · suite $1,288.28
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-66 · Salt Lake Sunrise Hotel 41 · 5★ · rating 9.6 · Salt Lake – east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $394.88 · standard double $526.50 · standard twin $526.50 · deluxe double $737.10 · deluxe twin $737.10 · suite $1,316.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-135 · Salt Lake Boutique Suites 135 · 4★ · rating 9.5 · Salt Lake – east · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $238.88 · standard double $318.50 · standard twin $318.50 · deluxe double $445.90 · deluxe twin $445.90 · triple $414.05 · family $509.60 · suite $796.25
Free cancellation

H-SLC-192 · Salt Lake Harbor Resort 192 · 3.5★ · rating 9.5 · Salt Lake – west 1 · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $241.31 · standard double $321.75 · standard twin $321.75 · deluxe double $450.45 · deluxe twin $450.45 · triple $418.28 · family $514.80
Free cancellation

H-SLC-199 · Salt Lake Harbor Hotel 199 · 3.5★ · rating 9.5 · Salt Lake – centre · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-06–2027-10-09 (3 night(s)), total per room: single $246.19 · standard double $328.25 · standard twin $328.25 · deluxe double $459.55 · deluxe twin $459.55 · triple $426.72 · family $525.20
Free cancellation

H-SLC-131 · Salt Lake Harbor Hotel 131 · 3★ · rating 9.4 · Salt Lake – east · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $170.62 · standard double $227.50 · standard twin $227.50 · triple $295.75
Free cancellation

H-SLC-85 · Salt Lake Central Hotel 52 · 2.5★ · rating 9.4 · Salt Lake – centre · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $177.94 · standard double $237.25 · standard twin $237.25 · triple $308.42
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-78 · Silver Creek Mountain Resort · 3★ · rating 9.4 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $216.94 · standard double $289.25 · standard twin $289.25 · triple $376.02
Free cancellation

H-SLC-102 · Salt Lake Boutique Resort 102 · 3.5★ · rating 9.4 · Salt Lake – east · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $216.94 · standard double $289.25 · standard twin $289.25 · deluxe double $404.95 · deluxe twin $404.95 · triple $376.02 · family $462.80
Free cancellation

H-SLC-76 · Salt Lake Resort Inn 47 · 3.5★ · rating 9.4 · Salt Lake – centre · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $234.00 · standard double $312.00 · standard twin $312.00 · deluxe double $436.80 · deluxe twin $436.80 · triple $405.60 · family $499.20
Free cancellation

H-SLC-191 · Salt Lake Sunrise Suites 191 · 3.5★ · rating 9.4 · Salt Lake – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $268.12 · standard double $357.50 · standard twin $357.50 · deluxe double $500.50 · deluxe twin $500.50
Free cancellation

H-SLC-128 · Salt Lake Boutique Hotel 128 · 3.5★ · rating 9.4 · Salt Lake – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $277.88 · standard double $370.50 · standard twin $370.50 · deluxe double $518.70 · deluxe twin $518.70 · triple $481.65 · family $592.80
Free cancellation

H-SLC-3 · Skyline Mountain Retreat Resort · 4★ · rating 9.4 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $282.75 · standard double $377.00 · standard twin $377.00 · deluxe double $527.80 · deluxe twin $527.80 · triple $490.10 · family $603.20 · suite $942.50
Free cancellation

H-SLC-81 · Salt Lake Skyline Resort Inn · 4★ · rating 9.4 · Salt Lake – west 1 · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles
2027-10-06–2027-10-09 (3 night(s)), total per room: single $290.06 · standard double $386.75 · standard twin $386.75 · deluxe double $541.45 · deluxe twin $541.45 · family $618.80 · suite $966.88
Free cancellation

H-SLC-65 · Mountain View Riverside Resort · 4★ · rating 9.4 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $311.90 · standard double $415.87 · standard twin $415.87 · deluxe double $582.22 · deluxe twin $582.22 · triple $540.63 · suite $1,039.67
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-186 · Salt Lake Harbor Suites 186 · 4★ · rating 9.4 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Spa, Gym, Premium bedding, Bar, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $329.06 · standard double $438.75 · standard twin $438.75 · deluxe double $614.25 · deluxe twin $614.25 · triple $570.38 · suite $1,096.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-56 · Salt Lake Skyline Resort and Spa · 5★ · rating 9.4 · Salt Lake – east · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $404.62 · standard double $539.50 · standard twin $539.50 · deluxe double $755.30 · deluxe twin $755.30 · triple $701.35 · family $863.20 · suite $1,348.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-86 · Salt Lake Boutique Resort 53 · 5★ · rating 9.4 · Salt Lake – east · Northstar Reserve (Northstar chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding
2027-10-06–2027-10-09 (3 night(s)), total per room: single $433.88 · standard double $578.50 · standard twin $578.50 · deluxe double $809.90 · deluxe twin $809.90 · triple $752.05 · suite $1,446.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-154 · Salt Lake Plaza Inn 154 · 2★ · rating 9.3 · Salt Lake – west 1 · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $148.69 · standard double $198.25 · standard twin $198.25 · triple $257.72 · family $317.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-115 · Salt Lake Summit Suites 115 · 3★ · rating 9.3 · Salt Lake – east · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $182.81 · standard double $243.75 · standard twin $243.75
Free cancellation

H-SLC-176 · Salt Lake Sky Suites 176 · 4★ · rating 9.3 · Salt Lake – west 1 · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $282.75 · standard double $377.00 · standard twin $377.00 · deluxe double $527.80 · deluxe twin $527.80 · suite $942.50
Free cancellation

H-SLC-120 · Salt Lake Boutique Resort 120 · 4★ · rating 9.3 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $309.56 · standard double $412.75 · standard twin $412.75 · deluxe double $577.85 · deluxe twin $577.85 · triple $536.58 · suite $1,031.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-145 · Salt Lake Boutique Inn 145 · 5★ · rating 9.3 · Salt Lake – west 1 · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Sunrise calls, Photography services/packages, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $418.04 · standard double $557.39 · standard twin $557.39 · deluxe double $780.34 · deluxe twin $780.34 · suite $1,393.47
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-113 · Salt Lake Harbor Hotel 113 · 5★ · rating 9.3 · Salt Lake – centre · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $424.12 · standard double $565.50 · standard twin $565.50 · deluxe double $791.70 · deluxe twin $791.70 · triple $735.15 · suite $1,413.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-59 · Salt Lake Grand Inn 36 · 3★ · rating 9.2 · Salt Lake – west 1 · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $190.12 · standard double $253.50 · standard twin $253.50
Free cancellation

H-SLC-42 · Salt Lake Resort Suites 27 · 3★ · rating 9.2 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.56 · standard double $256.75 · standard twin $256.75 · triple $333.78 · family $410.80
Free cancellation

H-SLC-178 · Salt Lake Plaza Suites 178 · 3★ · rating 9.2 · Salt Lake – centre · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.56 · standard double $256.75 · standard twin $256.75 · triple $333.78 · family $410.80
Free cancellation

H-SLC-53 · Skyline Heights Mountain Resort · 3★ · rating 9.2 · Salt Lake – west 1 · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $199.88 · standard double $266.50 · standard twin $266.50 · triple $346.45
Free cancellation

H-SLC-12 · Salt Lake Inn Resort 8 · 3★ · rating 9.2 · Salt Lake – centre · Saltmarsh Suites (Saltmarsh Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $202.31 · standard double $269.75 · standard twin $269.75 · triple $350.68 · family $431.60
Free cancellation

H-SLC-73 · Canyon View Garden Resort · 3★ · rating 9.2 · Salt Lake – centre · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $204.75 · standard double $273.00 · standard twin $273.00 · triple $354.90
Free cancellation

H-SLC-83 · Sunrise Valley Resort · 3★ · rating 9.2 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $209.62 · standard double $279.50 · standard twin $279.50 · family $447.20
Free cancellation

H-SLC-25 · Salt Lake Plaza Suites 18 · 3★ · rating 9.2 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $216.94 · standard double $289.25 · standard twin $289.25
Free cancellation

H-SLC-188 · Salt Lake Harbor Resort 188 · 3★ · rating 9.2 · Salt Lake – centre · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $218.29 · standard double $291.05 · standard twin $291.05 · triple $378.36 · family $465.68
Free cancellation

H-SLC-4 · Sunrise Heights Resort and Garden · 3.5★ · rating 9.2 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $231.56 · standard double $308.75 · standard twin $308.75 · deluxe double $432.25 · deluxe twin $432.25 · triple $401.38
Free cancellation

H-SLC-57 · Salt Lake Garden Resort 35 · 4★ · rating 9.2 · Salt Lake – east · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $231.56 · standard double $308.75 · standard twin $308.75 · deluxe double $432.25 · deluxe twin $432.25 · suite $771.88
Free cancellation

H-SLC-137 · Salt Lake Garden Hotel 137 · 4★ · rating 9.2 · Salt Lake – east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $241.31 · standard double $321.75 · standard twin $321.75 · deluxe double $450.45 · deluxe twin $450.45 · family $514.80 · suite $804.38
Free cancellation

H-SLC-158 · Salt Lake Sky Suites 158 · 4★ · rating 9.2 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Bathtubs/jacuzzis, Spa, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $243.70 · standard double $324.93 · standard twin $324.93 · deluxe double $454.91 · deluxe twin $454.91 · triple $422.42 · family $519.89 · suite $812.33
Free cancellation

H-SLC-79 · Salt Lake Skyline Resort Villas · 4★ · rating 9.2 · Salt Lake – east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25 · deluxe double $477.75 · deluxe twin $477.75 · triple $443.62 · suite $853.12
Free cancellation

H-SLC-30 · Sunset Creek Resort and Garden · 4.5★ · rating 9.2 · Salt Lake – east · Northstar Reserve (Northstar chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $333.94 · standard double $445.25 · standard twin $445.25 · deluxe double $623.35 · deluxe twin $623.35 · triple $578.82 · family $712.40 · suite $1,113.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-71 · Skyline Mountain Resort Retreat · 4.5★ · rating 9.2 · Salt Lake – west 1 · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $355.88 · standard double $474.50 · standard twin $474.50 · deluxe double $664.30 · deluxe twin $664.30 · family $759.20 · suite $1,186.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-93 · Salt Lake Plaza Resort 57 · 5★ · rating 9.2 · Salt Lake – east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $402.19 · standard double $536.25 · standard twin $536.25 · deluxe double $750.75 · deluxe twin $750.75 · family $858.00 · suite $1,340.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-185 · Salt Lake Boutique Hotel 185 · 2.5★ · rating 9.1 · Salt Lake – east · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $156.00 · standard double $208.00 · standard twin $208.00 · triple $270.40
Free cancellation

H-SLC-152 · Salt Lake Royal Inn 152 · 3★ · rating 9.1 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $170.62 · standard double $227.50 · standard twin $227.50 · triple $295.75
Free cancellation

H-SLC-144 · Salt Lake Central Suites 144 · 3★ · rating 9.1 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.56 · standard double $256.75 · standard twin $256.75 · triple $333.78 · family $410.80
Free cancellation

H-SLC-112 · Salt Lake Sky Hotel 112 · 5★ · rating 9.1 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $438.75 · standard double $585.00 · standard twin $585.00 · deluxe double $819.00 · deluxe twin $819.00 · triple $760.50 · suite $1,462.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-184 · Salt Lake Park Resort 184 · 5★ · rating 9.1 · Salt Lake – centre · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $494.81 · standard double $659.75 · standard twin $659.75 · deluxe double $923.65 · deluxe twin $923.65 · triple $857.68 · family $1,055.60 · suite $1,649.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-168 · Salt Lake Plaza Suites 168 · 2.5★ · rating 9.0 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $132.26 · standard double $176.34 · standard twin $176.34 · triple $229.25
Free cancellation

H-SLC-67 · Salt Lake Central Resort 42 · 3★ · rating 9.0 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $170.62 · standard double $227.50 · standard twin $227.50 · triple $295.75
Free cancellation

H-SLC-175 · Salt Lake Sunrise Resort 175 · 3★ · rating 9.0 · Salt Lake – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $182.67 · standard double $243.56 · standard twin $243.56 · triple $316.63
Free cancellation

H-SLC-200 · Salt Lake Grand Hotel 200 · 3★ · rating 9.0 · Salt Lake – west 1 · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $197.44 · standard double $263.25 · standard twin $263.25 · triple $342.22
Free cancellation

H-SLC-88 · Salt Lake River Garden Resort · 3★ · rating 9.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $199.88 · standard double $266.50 · standard twin $266.50 · triple $346.45 · family $426.40
Free cancellation

H-SLC-32 · Canyon View Resort Suites · 3★ · rating 9.0 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $202.31 · standard double $269.75 · standard twin $269.75 · family $431.60
Free cancellation

H-SLC-58 · Highland Creek Resort and Spa · 3★ · rating 9.0 · Salt Lake – centre · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Pet-friendly, Pet rest area, Pet beds, Durable floors, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $212.06 · standard double $282.75 · standard twin $282.75 · triple $367.58
Free cancellation

H-SLC-48 · Tranquil Heights Mountain Resort · 3.5★ · rating 9.0 · Salt Lake – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $273.00 · standard double $364.00 · standard twin $364.00 · deluxe double $509.60 · deluxe twin $509.60 · triple $473.20 · family $582.40
Free cancellation

H-SLC-196 · Salt Lake Central Inn 196 · 3.5★ · rating 9.0 · Salt Lake – centre · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $275.44 · standard double $367.25 · standard twin $367.25 · deluxe double $514.15 · deluxe twin $514.15 · triple $477.42
Free cancellation

H-SLC-106 · Salt Lake Sky Inn 106 · 4★ · rating 9.0 · Salt Lake – centre · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $329.06 · standard double $438.75 · standard twin $438.75 · deluxe double $614.25 · deluxe twin $614.25 · triple $570.38 · suite $1,096.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-89 · Salt Lake Boutique Hotel 55 · 5★ · rating 9.0 · Salt Lake – east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $380.25 · standard double $507.00 · standard twin $507.00 · deluxe double $709.80 · deluxe twin $709.80 · triple $659.10 · suite $1,267.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-98 · Salt Lake Palace Inn 60 · 5★ · rating 9.0 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $380.25 · standard double $507.00 · standard twin $507.00 · deluxe double $709.80 · deluxe twin $709.80 · triple $659.10 · suite $1,267.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-49 · Salt Lake Central Suites 32 · 5★ · rating 9.0 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $419.25 · standard double $559.00 · standard twin $559.00 · deluxe double $782.60 · deluxe twin $782.60 · triple $726.70 · suite $1,397.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-177 · Salt Lake Palace Resort 177 · 5★ · rating 9.0 · Salt Lake – centre · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $482.62 · standard double $643.50 · standard twin $643.50 · deluxe double $900.90 · deluxe twin $900.90 · triple $836.55 · suite $1,608.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-127 · Salt Lake Garden Hotel 127 · 1★ · rating 8.9 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $92.62 · standard double $123.50 · standard twin $123.50 · triple $160.55
Free cancellation

H-SLC-159 · Salt Lake Plaza Hotel 159 · 5★ · rating 8.9 · Salt Lake – west 1 · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Communal kitchens, Lockers, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $436.31 · standard double $581.75 · standard twin $581.75 · deluxe double $814.45 · deluxe twin $814.45 · triple $756.28 · suite $1,454.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-54 · Salt Lake Central Hotel 34 · 3★ · rating 8.8 · Salt Lake – east · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $158.44 · standard double $211.25 · standard twin $211.25
Free cancellation

H-SLC-34 · Salt Lake Resort 23 · 2★ · rating 8.8 · Salt Lake – centre · Sleepwell Inn (Sleepwell Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $170.62 · standard double $227.50 · standard twin $227.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-166 · Salt Lake Sky Hotel 166 · 2.5★ · rating 8.8 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Scenic rooms, Bathtubs/jacuzzis, Spa, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $170.62 · standard double $227.50 · standard twin $227.50 · triple $295.75
Free cancellation

H-SLC-179 · Salt Lake Royal Suites 179 · 2.5★ · rating 8.8 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $170.62 · standard double $227.50 · standard twin $227.50 · triple $295.75 · family $364.00
Free cancellation

H-SLC-157 · Salt Lake Plaza Resort 157 · 3★ · rating 8.8 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $171.18 · standard double $228.24 · standard twin $228.24 · triple $296.71 · family $365.18
Free cancellation

H-SLC-62 · Salt Lake Inn Suites 38 · 3★ · rating 8.8 · Salt Lake – west 1 · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $185.25 · standard double $247.00 · standard twin $247.00 · triple $321.10 · family $395.20
Free cancellation

H-SLC-96 · Salt Lake Skyline Retreat Resort · 3.5★ · rating 8.8 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $188.60 · standard double $251.46 · standard twin $251.46 · deluxe double $352.04 · deluxe twin $352.04 · triple $326.89
Free cancellation

H-SLC-117 · Salt Lake Boutique Hotel 117 · 3★ · rating 8.8 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Scenic rooms, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.56 · standard double $256.75 · standard twin $256.75
Free cancellation

H-SLC-51 · Highland Vista Mountain Resort · 3★ · rating 8.8 · Salt Lake – centre · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $204.75 · standard double $273.00 · standard twin $273.00 · triple $354.90 · family $436.80
Free cancellation

H-SLC-162 · Salt Lake Boutique Hotel 162 · 4★ · rating 8.8 · Salt Lake – east · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-06–2027-10-09 (3 night(s)), total per room: single $226.42 · standard double $301.89 · standard twin $301.89 · deluxe double $422.65 · deluxe twin $422.65 · family $483.03 · suite $754.74
Free cancellation

H-SLC-198 · Salt Lake Harbor Suites 198 · 3.5★ · rating 8.8 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $238.88 · standard double $318.50 · standard twin $318.50 · deluxe double $445.90 · deluxe twin $445.90 · triple $414.05 · family $509.60
Free cancellation

H-SLC-105 · Salt Lake Central Resort 105 · 3.5★ · rating 8.8 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $241.31 · standard double $321.75 · standard twin $321.75 · deluxe double $450.45 · deluxe twin $450.45 · triple $418.28 · family $514.80
Free cancellation

H-SLC-100 · Salt Lake Royal Hotel 61 · 4★ · rating 8.8 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Pet-friendly, Pet rest area, Pet beds, Durable floors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $270.56 · standard double $360.75 · standard twin $360.75 · deluxe double $505.05 · deluxe twin $505.05 · triple $468.98 · suite $901.88
Free cancellation

H-SLC-2 · Salt Lake Inn Suites 2 · 4★ · rating 8.8 · Salt Lake – west 1 · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $285.19 · standard double $380.25 · standard twin $380.25 · deluxe double $532.35 · deluxe twin $532.35 · triple $494.32 · suite $950.62
Free cancellation

H-SLC-47 · Salt Lake Inn Hotel 31 · 4.5★ · rating 8.8 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Accessible entrances, Ramps, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $287.62 · standard double $383.50 · standard twin $383.50 · deluxe double $536.90 · deluxe twin $536.90 · suite $958.75
Free cancellation

H-SLC-107 · Salt Lake Grand Suites 107 · 4★ · rating 8.8 · Salt Lake – centre · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $304.69 · standard double $406.25 · standard twin $406.25 · deluxe double $568.75 · deluxe twin $568.75 · triple $528.12 · suite $1,015.62
Free cancellation

H-SLC-31 · Salt Lake Deluxe Suites 22 · 4★ · rating 8.8 · Salt Lake – centre · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $307.12 · standard double $409.50 · standard twin $409.50 · deluxe double $573.30 · deluxe twin $573.30 · family $655.20 · suite $1,023.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-61 · Salt Lake Royal Hotel 37 · 4★ · rating 8.8 · Salt Lake – centre · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $309.56 · standard double $412.75 · standard twin $412.75 · deluxe double $577.85 · deluxe twin $577.85 · suite $1,031.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-147 · Salt Lake Plaza Suites 147 · 5★ · rating 8.8 · Salt Lake – east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $339.30 · standard double $452.41 · standard twin $452.41 · deluxe double $633.37 · deluxe twin $633.37 · triple $588.13 · family $723.85 · suite $1,131.02
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-33 · Salt Lake Riverview Garden Resort · 4.5★ · rating 8.8 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $382.69 · standard double $510.25 · standard twin $510.25 · deluxe double $714.35 · deluxe twin $714.35 · triple $663.32 · suite $1,275.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-116 · Salt Lake Grand Resort 116 · 3★ · rating 8.7 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $187.69 · standard double $250.25 · standard twin $250.25 · triple $325.33 · family $400.40
Free cancellation

H-SLC-180 · Salt Lake Royal Resort 180 · 3★ · rating 8.7 · Salt Lake – west 1 · Copper Kettle Inn (Copper Kettle Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Parking, EV charging for electric vehicles
2027-10-06–2027-10-09 (3 night(s)), total per room: single $199.88 · standard double $266.50 · standard twin $266.50 · triple $346.45
Free cancellation

== Sapporo ==
200 result(s):

H-CTS-174 · Nishi Hotel Park · 3★ · rating 10.0 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $302.25 · standard double $403.00 · standard twin $403.00 · triple $523.90
Free cancellation

H-CTS-132 · Central Court Square · 4★ · rating 10.0 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $368.06 · standard double $490.75 · standard twin $490.75 · deluxe double $687.05 · deluxe twin $687.05 · triple $637.98 · suite $1,226.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-172 · Hokkaido Garden Odori · 3★ · rating 9.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $204.01 · standard double $272.01 · standard twin $272.01 · triple $353.62 · family $435.22
Free cancellation

H-CTS-85 · Minami Residence Nishi · 2.5★ · rating 9.8 · Sapporo – centre · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $251.06 · standard double $334.75 · standard twin $334.75 · triple $435.18 · family $535.60
Free cancellation

H-CTS-191 · Higashi Hotel Center · 3★ · rating 9.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25
Free cancellation

H-CTS-9 · Higashi Gallery Center · 3★ · rating 9.8 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $292.50 · standard double $390.00 · standard twin $390.00 · triple $507.00 · family $624.00
Free cancellation

H-CTS-74 · North Court Susukino · 3.5★ · rating 9.8 · Sapporo – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $319.13 · standard double $425.50 · standard twin $425.50 · deluxe double $595.70 · deluxe twin $595.70
Free cancellation

H-CTS-196 · Kita Residence Hokkaido · 4★ · rating 9.8 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $429.00 · standard double $572.00 · standard twin $572.00 · deluxe double $800.80 · deluxe twin $800.80 · triple $743.60 · family $915.20 · suite $1,430.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-153 · Grand Loft Nishi · 2★ · rating 9.6 · Sapporo – centre · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $202.31 · standard double $269.75 · standard twin $269.75 · triple $350.68 · family $431.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-86 · Nishi Hotel Higashi · 3★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $234.00 · standard double $312.00 · standard twin $312.00 · triple $405.60 · family $499.20
Free cancellation

H-CTS-28 · Castle Court Square · 3★ · rating 9.6 · Sapporo – centre · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.92 · standard double $351.90 · standard twin $351.90 · triple $457.47
Free cancellation

H-CTS-183 · Urban Plaza East · 3.5★ · rating 9.6 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $287.62 · standard double $383.50 · standard twin $383.50 · deluxe double $536.90 · deluxe twin $536.90 · family $613.60
Free cancellation

H-CTS-55 · Aurora Hotel South · 3.5★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $299.81 · standard double $399.75 · standard twin $399.75 · deluxe double $559.65 · deluxe twin $559.65 · triple $519.68 · family $639.60
Free cancellation

H-CTS-26 · Higashi Mansion Kita · 4★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $370.50 · standard double $494.00 · standard twin $494.00 · deluxe double $691.60 · deluxe twin $691.60 · triple $642.20 · family $790.40 · suite $1,235.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-117 · Central Oasis Castle · 4★ · rating 9.6 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $372.94 · standard double $497.25 · standard twin $497.25 · deluxe double $696.15 · deluxe twin $696.15 · triple $646.42 · family $795.60 · suite $1,243.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-143 · Nishi Residence Higashi · 4★ · rating 9.6 · Sapporo – south-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $385.12 · standard double $513.50 · standard twin $513.50 · deluxe double $718.90 · deluxe twin $718.90 · triple $667.55 · family $821.60 · suite $1,283.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-95 · Park House North · 5★ · rating 9.6 · Sapporo – south-west · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $558.19 · standard double $744.25 · standard twin $744.25 · deluxe double $1,041.95 · deluxe twin $1,041.95 · triple $967.52 · family $1,190.80 · suite $1,860.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-139 · Nishi Residence East · 3★ · rating 9.4 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $238.88 · standard double $318.50 · standard twin $318.50 · family $509.60
Free cancellation

H-CTS-16 · Aurora Hotel Susukino · 3★ · rating 9.4 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $246.19 · standard double $328.25 · standard twin $328.25 · triple $426.72 · family $525.20
Free cancellation

H-CTS-22 · Central Court Center · 3★ · rating 9.4 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · triple $456.30
Free cancellation

H-CTS-54 · Aurora Gallery Center · 3★ · rating 9.4 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · triple $456.30 · family $561.60
Free cancellation

H-CTS-4 · Odori Inn Minami · 3★ · rating 9.4 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $277.88 · standard double $370.50 · standard twin $370.50 · family $592.80
Free cancellation

H-CTS-97 · Central Plaza Kita · 3★ · rating 9.4 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $292.50 · standard double $390.00 · standard twin $390.00 · triple $507.00 · family $624.00
Free cancellation

H-CTS-129 · Aurora Plaza Susukino · 3.5★ · rating 9.4 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $294.94 · standard double $393.25 · standard twin $393.25 · deluxe double $550.55 · deluxe twin $550.55 · triple $511.22 · family $629.20
Free cancellation

H-CTS-38 · Urban Oasis Higashi · 3.5★ · rating 9.4 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $314.44 · standard double $419.25 · standard twin $419.25 · deluxe double $586.95 · deluxe twin $586.95 · triple $545.03
Free cancellation

H-CTS-29 · North Higashi Inn West Nishi · 4★ · rating 9.4 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $372.94 · standard double $497.25 · standard twin $497.25 · deluxe double $696.15 · deluxe twin $696.15 · triple $646.42 · suite $1,243.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-94 · East Aurora Inn Square East · 4★ · rating 9.4 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $397.31 · standard double $529.75 · standard twin $529.75 · deluxe double $741.65 · deluxe twin $741.65 · family $847.60 · suite $1,324.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-130 · Kita House Higashi · 4.5★ · rating 9.4 · Sapporo – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $472.88 · standard double $630.50 · standard twin $630.50 · deluxe double $882.70 · deluxe twin $882.70 · triple $819.65 · suite $1,576.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-13 · Aurora Oasis Center · 2.5★ · rating 9.2 · Sapporo – south-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $212.06 · standard double $282.75 · standard twin $282.75 · triple $367.58 · family $452.40
Free cancellation

H-CTS-53 · Kita Hotel Park · 2.5★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $220.11 · standard double $293.47 · standard twin $293.47 · triple $381.52
Free cancellation

H-CTS-125 · Susukino Residence Susukino · 3★ · rating 9.2 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $248.62 · standard double $331.50 · standard twin $331.50 · triple $430.95
Free cancellation

H-CTS-186 · Snow Tower Nishi · 3★ · rating 9.2 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $248.62 · standard double $331.50 · standard twin $331.50 · triple $430.95
Free cancellation

H-CTS-87 · Urban House Square · 3★ · rating 9.2 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $253.50 · standard double $338.00 · standard twin $338.00 · triple $439.40 · family $540.80
Free cancellation

H-CTS-151 · Hokkaido Retreat Chuo · 3★ · rating 9.2 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $265.69 · standard double $354.25 · standard twin $354.25 · triple $460.53 · family $566.80
Free cancellation

H-CTS-163 · Minami Tower Higashi · 3★ · rating 9.2 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $265.69 · standard double $354.25 · standard twin $354.25 · triple $460.53
Free cancellation

H-CTS-124 · Park Oasis Odori · 3★ · rating 9.2 · Sapporo – centre · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $268.12 · standard double $357.50 · standard twin $357.50
Free cancellation

H-CTS-185 · Nishi Court North · 3★ · rating 9.2 · Sapporo – centre · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $268.12 · standard double $357.50 · standard twin $357.50 · triple $464.75 · family $572.00
Free cancellation

H-CTS-2 · Sapporo House East · 3★ · rating 9.2 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $270.56 · standard double $360.75 · standard twin $360.75 · triple $468.98 · family $577.20
Free cancellation

H-CTS-15 · Chuo Inn Center · 3★ · rating 9.2 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $275.44 · standard double $367.25 · standard twin $367.25
Free cancellation

H-CTS-199 · Aurora House North · 3★ · rating 9.2 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $282.75 · standard double $377.00 · standard twin $377.00 · triple $490.10 · family $603.20
Free cancellation

H-CTS-10 · Maruyama Aurora Inn Square Susukino · 3.5★ · rating 9.2 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $288.46 · standard double $384.62 · standard twin $384.62 · deluxe double $538.46 · deluxe twin $538.46 · family $615.39
Free cancellation

H-CTS-106 · South Snow Inn East Susukino · 3.5★ · rating 9.2 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $294.94 · standard double $393.25 · standard twin $393.25 · deluxe double $550.55 · deluxe twin $550.55 · triple $511.22 · family $629.20
Free cancellation

H-CTS-112 · Central Court Minami · 3.5★ · rating 9.2 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $294.94 · standard double $393.25 · standard twin $393.25 · deluxe double $550.55 · deluxe twin $550.55 · family $629.20
Free cancellation

H-CTS-12 · Higashi Plaza Castle · 3.5★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $314.44 · standard double $419.25 · standard twin $419.25 · deluxe double $586.95 · deluxe twin $586.95 · family $670.80
Free cancellation

H-CTS-107 · Minami Retreat Center · 3.5★ · rating 9.2 · Sapporo – south-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $331.50 · standard double $442.00 · standard twin $442.00 · deluxe double $618.80 · deluxe twin $618.80 · triple $574.60 · family $707.20
Free cancellation

H-CTS-158 · Central Residence West · 4★ · rating 9.2 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $336.11 · standard double $448.14 · standard twin $448.14 · deluxe double $627.40 · deluxe twin $627.40 · triple $582.58 · suite $1,120.35
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-113 · North Hotel Castle · 4★ · rating 9.2 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $338.81 · standard double $451.75 · standard twin $451.75 · deluxe double $632.45 · deluxe twin $632.45 · triple $587.28 · family $722.80 · suite $1,129.38
Free cancellation

H-CTS-136 · Odori Nishi Mansion Square East · 3.5★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $341.25 · standard double $455.00 · standard twin $455.00 · deluxe double $637.00 · deluxe twin $637.00 · triple $591.50 · family $728.00
Free cancellation

H-CTS-165 · Aurora Mansion North · 4★ · rating 9.2 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $341.25 · standard double $455.00 · standard twin $455.00 · deluxe double $637.00 · deluxe twin $637.00 · triple $591.50 · family $728.00 · suite $1,137.50
Free cancellation

H-CTS-34 · Kita Loft West · 4★ · rating 9.2 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $360.75 · standard double $481.00 · standard twin $481.00 · deluxe double $673.40 · deluxe twin $673.40 · suite $1,202.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-200 · Urban Inn Castle · 4★ · rating 9.2 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $360.75 · standard double $481.00 · standard twin $481.00 · deluxe double $673.40 · deluxe twin $673.40 · triple $625.30 · family $769.60 · suite $1,202.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-93 · Snow Gallery East · 4.5★ · rating 9.2 · Sapporo – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $384.52 · standard double $512.69 · standard twin $512.69 · deluxe double $717.76 · deluxe twin $717.76 · triple $666.50 · family $820.30 · suite $1,281.72
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-175 · Park Plaza Nishi · 4★ · rating 9.2 · Sapporo – south-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $387.56 · standard double $516.75 · standard twin $516.75 · deluxe double $723.45 · deluxe twin $723.45 · triple $671.78 · family $826.80 · suite $1,291.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-33 · Sapporo Plaza Nishi · 4★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $404.62 · standard double $539.50 · standard twin $539.50 · deluxe double $755.30 · deluxe twin $755.30 · triple $701.35 · family $863.20 · suite $1,348.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-99 · Higashi Retreat North · 4★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $411.94 · standard double $549.25 · standard twin $549.25 · deluxe double $768.95 · deluxe twin $768.95 · triple $714.02 · suite $1,373.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-31 · Aurora Mansion Nishi · 4★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $414.38 · standard double $552.50 · standard twin $552.50 · deluxe double $773.50 · deluxe twin $773.50 · triple $718.25 · family $884.00 · suite $1,381.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-187 · Sapporo Retreat Odori · 4★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $416.81 · standard double $555.75 · standard twin $555.75 · deluxe double $778.05 · deluxe twin $778.05 · triple $722.48 · family $889.20 · suite $1,389.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-92 · Grand Plaza West · 4★ · rating 9.2 · Sapporo – centre · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $429.00 · standard double $572.00 · standard twin $572.00 · deluxe double $800.80 · deluxe twin $800.80 · triple $743.60 · family $915.20 · suite $1,430.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-14 · Toyohira Central Tower Susukino West · 4★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $443.62 · standard double $591.50 · standard twin $591.50 · deluxe double $828.10 · deluxe twin $828.10 · triple $768.95 · suite $1,478.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-41 · Hokkaido Palace South · 4.5★ · rating 9.2 · Sapporo – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $450.94 · standard double $601.25 · standard twin $601.25 · deluxe double $841.75 · deluxe twin $841.75 · triple $781.62 · family $962.00 · suite $1,503.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-159 · Aurora Gallery Castle · 2★ · rating 9.0 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $190.12 · standard double $253.50 · standard twin $253.50 · triple $329.55
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-32 · Nishi Court Susukino · 2.5★ · rating 9.0 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $212.06 · standard double $282.75 · standard twin $282.75 · family $452.40
Free cancellation

H-CTS-56 · Central Tower North · 2.5★ · rating 9.0 · Sapporo – south-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $224.25 · standard double $299.00 · standard twin $299.00 · triple $388.70 · family $478.40
Free cancellation

H-CTS-138 · Higashi Residence Hokkaido · 3★ · rating 9.0 · Sapporo – north-east · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $229.12 · standard double $305.50 · standard twin $305.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-48 · Chuo Oasis North · 3★ · rating 9.0 · Sapporo – south-west · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $236.44 · standard double $315.25 · standard twin $315.25 · family $504.40
Free cancellation

H-CTS-23 · Grand Mansion Park · 3★ · rating 9.0 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $246.19 · standard double $328.25 · standard twin $328.25 · triple $426.72
Free cancellation

H-CTS-69 · Aurora Loft Odori · 3★ · rating 9.0 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $250.04 · standard double $333.38 · standard twin $333.38 · triple $433.40 · family $533.41
Free cancellation

H-CTS-144 · Higashi Palace North · 3★ · rating 9.0 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $251.06 · standard double $334.75 · standard twin $334.75 · triple $435.18
Free cancellation

H-CTS-77 · Kita Residence Center · 3★ · rating 9.0 · Sapporo – north-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $258.38 · standard double $344.50 · standard twin $344.50 · triple $447.85 · family $551.20
Free cancellation

H-CTS-18 · Higashi Tower Nishi · 3★ · rating 9.0 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $260.81 · standard double $347.75 · standard twin $347.75 · triple $452.08 · family $556.40
Free cancellation

H-CTS-140 · Higashi Inn Center · 3★ · rating 9.0 · Sapporo – south-west · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · triple $456.30 · family $561.60
Free cancellation

H-CTS-24 · Susukino House Kita · 3★ · rating 9.0 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $265.69 · standard double $354.25 · standard twin $354.25 · triple $460.53 · family $566.80
Free cancellation

H-CTS-58 · Grand Court Susukino · 3★ · rating 9.0 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $275.44 · standard double $367.25 · standard twin $367.25 · family $587.60
Free cancellation

H-CTS-188 · Snow Loft North · 3★ · rating 9.0 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $282.75 · standard double $377.00 · standard twin $377.00 · triple $490.10 · family $603.20
Free cancellation

H-CTS-11 · Kita Loft Castle · 3★ · rating 9.0 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $290.06 · standard double $386.75 · standard twin $386.75 · family $618.80
Free cancellation

H-CTS-147 · Ekimae Urban Hotel Park Hokkaido · 3.5★ · rating 9.0 · Sapporo – south-west · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $294.94 · standard double $393.25 · standard twin $393.25 · deluxe double $550.55 · deluxe twin $550.55 · triple $511.22 · family $629.20
Free cancellation

H-CTS-57 · Park Mansion Higashi · 3★ · rating 9.0 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $297.38 · standard double $396.50 · standard twin $396.50 · triple $515.45 · family $634.40
Free cancellation

H-CTS-197 · Snow Retreat South · 3★ · rating 9.0 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $297.38 · standard double $396.50 · standard twin $396.50 · triple $515.45
Free cancellation

H-CTS-137 · Kita Inn Odori · 3.5★ · rating 9.0 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $299.81 · standard double $399.75 · standard twin $399.75 · deluxe double $559.65 · deluxe twin $559.65 · family $639.60
Free cancellation

H-CTS-40 · Hokkaido Hotel Kita · 3.5★ · rating 9.0 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $324.19 · standard double $432.25 · standard twin $432.25 · deluxe double $605.15 · deluxe twin $605.15 · triple $561.92 · family $691.60
Free cancellation

H-CTS-194 · Kita Loft Minami · 4★ · rating 9.0 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $349.60 · standard double $466.14 · standard twin $466.14 · deluxe double $652.59 · deluxe twin $652.59 · triple $605.98 · family $745.82 · suite $1,165.35
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-8 · Park Mansion East · 4★ · rating 9.0 · Sapporo – north-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $368.06 · standard double $490.75 · standard twin $490.75 · deluxe double $687.05 · deluxe twin $687.05 · triple $637.98 · suite $1,226.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-192 · Urban Oasis East · 4★ · rating 9.0 · Sapporo – south-west · Pinegate Hotels (Pinegate chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $394.88 · standard double $526.50 · standard twin $526.50 · deluxe double $737.10 · deluxe twin $737.10 · triple $684.45 · suite $1,316.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-83 · Chuo Residence Odori · 4★ · rating 9.0 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $411.94 · standard double $549.25 · standard twin $549.25 · deluxe double $768.95 · deluxe twin $768.95 · triple $714.02 · family $878.80 · suite $1,373.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-89 · Nishi Court Nishi · 1★ · rating 8.8 · Sapporo – south-east · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $143.81 · standard double $191.75 · standard twin $191.75 · family $306.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-164 · Urban Tower Sapporo · 3★ · rating 8.8 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $204.94 · standard double $273.26 · standard twin $273.26 · triple $355.23 · family $437.21
Free cancellation

H-CTS-108 · Castle Palace Center · 3★ · rating 8.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $230.73 · standard double $307.65 · standard twin $307.65 · triple $399.95 · family $492.24
Free cancellation

H-CTS-20 · Nishi Residence Park · 3★ · rating 8.8 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $241.31 · standard double $321.75 · standard twin $321.75 · triple $418.28 · family $514.80
Free cancellation

H-CTS-135 · Nishi Gallery Castle · 3★ · rating 8.8 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $243.75 · standard double $325.00 · standard twin $325.00 · triple $422.50 · family $520.00
Free cancellation

H-CTS-46 · North Oasis East · 3★ · rating 8.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $246.19 · standard double $328.25 · standard twin $328.25 · family $525.20
Free cancellation

H-CTS-123 · Snow Retreat Minami · 3★ · rating 8.8 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $246.19 · standard double $328.25 · standard twin $328.25 · triple $426.72 · family $525.20
Free cancellation

H-CTS-45 · North Oasis Center · 3★ · rating 8.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $248.62 · standard double $331.50 · standard twin $331.50
Free cancellation

H-CTS-6 · Odori Court West · 3★ · rating 8.8 · Sapporo – north-east · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $251.06 · standard double $334.75 · standard twin $334.75 · triple $435.18
Free cancellation

H-CTS-79 · Higashi Gallery Hokkaido · 3★ · rating 8.8 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $253.50 · standard double $338.00 · standard twin $338.00 · triple $439.40
Free cancellation

H-CTS-51 · Central Hotel Susukino · 3★ · rating 8.8 · Sapporo – south-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25 · triple $443.62 · family $546.00
Free cancellation

H-CTS-111 · Chuo Mansion Castle · 3★ · rating 8.8 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25 · triple $443.62 · family $546.00
Free cancellation

H-CTS-126 · Nishi Oasis Sapporo · 3★ · rating 8.8 · Sapporo – south-west · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25 · triple $443.62
Free cancellation

H-CTS-101 · Susukino Gallery Castle · 3★ · rating 8.8 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $258.38 · standard double $344.50 · standard twin $344.50 · triple $447.85 · family $551.20
Free cancellation

H-CTS-145 · Higashi Gallery Kita · 3★ · rating 8.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $260.81 · standard double $347.75 · standard twin $347.75 · triple $452.08
Free cancellation

H-CTS-19 · North Oasis Castle · 3★ · rating 8.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00
Free cancellation
[This call took 11 min. Time now: 2027-08-02 09:11:11]
```

</details>

**3. `search_cars`**(return_date="2027-10-09", city="Dubai,Salt Lake,Sapporo", pickup_date="2027-10-06", top_k=100) → ok · 0.00s

<details><summary>Result (657 lines, 61,182 characters)</summary>

```text
== Dubai ==
54 result(s):

C-DXB-30 · Compact · 4 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$43.68 per day on average, $131.05 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-DXB-32 · Economy · 4 seats · Corvane Rentals · pick-up at Al Maktoum International Airport
$43.70 per day on average, $131.11 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-DXB-1 · Compact · 4 seats · Corvane Rentals · pick-up at Dubai International Airport
$48.71 per day on average, $146.14 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support

C-DXB-35 · Sedan · 5 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$51.64 per day on average, $154.92 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-DXB-31 · Economy · 4 seats · Corvane Rentals · pick-up at Al Maktoum International Airport
$52.12 per day on average, $156.36 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support

C-DXB-33 · Economy · 4 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$53.12 per day on average, $159.37 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Pet seat belts, Pet-friendly

C-DXB-4 · Economy · 4 seats · Corvane Rentals · pick-up at Dubai International Airport
$54.79 per day on average, $164.38 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-DXB-2 · Compact · 4 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$56.22 per day on average, $168.67 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-DXB-7 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$56.77 per day on average, $170.31 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi, Advanced driving assistance systems

C-DXB-28 · Compact · 4 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$59.60 per day on average, $178.80 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-DXB-29 · Compact · 4 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$60.95 per day on average, $182.86 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Free Wi-Fi, Advanced driving assistance systems

C-DXB-6 · Economy · 4 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$61.04 per day on average, $183.11 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-DXB-36 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$62.74 per day on average, $188.22 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Free Wi-Fi, Late pick-up service

C-DXB-5 · Economy · 4 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$66.67 per day on average, $200.02 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi, Pet seat belts, Pet-friendly

C-DXB-3 · Compact · 4 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$67.12 per day on average, $201.37 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Advanced driving assistance systems

C-DXB-27 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$69.16 per day on average, $207.48 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Advanced driving assistance systems

C-DXB-53 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$69.86 per day on average, $209.57 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-DXB-34 · Sedan · 5 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$71.64 per day on average, $214.93 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-DXB-49 · EV · 5 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$73.04 per day on average, $219.13 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-DXB-8 · Sedan · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$74.02 per day on average, $222.06 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-DXB-38 · SUV · 5 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$76.07 per day on average, $228.21 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-DXB-9 · Sedan · 5 seats · Elmhurst Cars · pick-up at Dubai International Airport
$77.85 per day on average, $233.54 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-DXB-22 · EV · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$78.58 per day on average, $235.75 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Late pick-up service, Pet seat belts, Pet-friendly

C-DXB-39 · SUV · 5 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$81.30 per day on average, $243.89 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-DXB-25 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$81.47 per day on average, $244.42 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Roadside emergency support

C-DXB-12 · SUV · 5 seats · Corvane Rentals · pick-up at Dubai International Airport
$85.29 per day on average, $255.86 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-DXB-51 · EV · 5 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$88.58 per day on average, $265.73 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Late pick-up service

C-DXB-26 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$90.10 per day on average, $270.30 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-DXB-50 · EV · 5 seats · Corvane Rentals · pick-up at Al Maktoum International Airport
$93.34 per day on average, $280.02 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Pet seat belts, Pet-friendly

C-DXB-37 · SUV · 5 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$93.67 per day on average, $281.00 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Free Wi-Fi

C-DXB-40 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$94.60 per day on average, $283.81 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-DXB-48 · Convertible · 4 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$98.81 per day on average, $296.42 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Late pick-up service, Pet seat belts, Pet-friendly

C-DXB-52 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$98.82 per day on average, $296.46 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Late pick-up service, Pet seat belts, Pet-friendly

C-DXB-23 · EV · 5 seats · Corvane Rentals · pick-up at Dubai International Airport
$100.17 per day on average, $300.52 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-DXB-43 · Luxury · 5 seats · Elmhurst Cars · pick-up at Al Maktoum International Airport
$102.71 per day on average, $308.13 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Late pick-up service, Advanced driving assistance systems

C-DXB-14 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$103.51 per day on average, $310.53 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Advanced driving assistance systems

C-DXB-47 · Convertible · 4 seats · Corvane Rentals · pick-up at Al Maktoum International Airport
$106.01 per day on average, $318.02 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Free Wi-Fi, Late pick-up service

C-DXB-11 · SUV · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$113.58 per day on average, $340.74 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-DXB-10 · SUV · 5 seats · Elmhurst Cars · pick-up at Dubai International Airport
$114.28 per day on average, $342.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Late pick-up service

C-DXB-42 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$116.34 per day on average, $349.02 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Late pick-up service

C-DXB-46 · Convertible · 4 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$116.72 per day on average, $350.15 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Advanced driving assistance systems

C-DXB-54 · Wagon · 5 seats · Bluefield Car Hire · pick-up at Al Maktoum International Airport
$117.61 per day on average, $352.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Roadside emergency support

C-DXB-16 · Luxury · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$130.01 per day on average, $390.04 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems

C-DXB-17 · Luxury · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$130.52 per day on average, $391.55 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Remote shoots, Advanced driving assistance systems

C-DXB-24 · EV · 5 seats · Elmhurst Cars · pick-up at Dubai International Airport
$135.47 per day on average, $406.41 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-DXB-41 · Minivan · 7 seats · Corvane Rentals · pick-up at Al Maktoum International Airport
$138.24 per day on average, $414.71 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-DXB-21 · Convertible · 4 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$139.32 per day on average, $417.96 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-DXB-45 · Luxury · 5 seats · Corvane Rentals · pick-up at Al Maktoum International Airport
$140.64 per day on average, $421.92 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Free Wi-Fi, Advanced driving assistance systems

C-DXB-44 · Luxury · 5 seats · Corvane Rentals · pick-up at Al Maktoum International Airport
$149.45 per day on average, $448.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package

C-DXB-15 · Minivan · 7 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$149.76 per day on average, $449.29 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Roadside emergency support, Women-only car, Airport safe waiting areas

C-DXB-19 · Convertible · 4 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$155.19 per day on average, $465.57 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Child seats, Child locks, Free Wi-Fi

C-DXB-13 · Minivan · 7 seats · Corvane Rentals · pick-up at Dubai International Airport
$160.57 per day on average, $481.70 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Pet seat belts, Pet-friendly

C-DXB-18 · Luxury · 5 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$175.14 per day on average, $525.43 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Late pick-up service

C-DXB-20 · Convertible · 4 seats · Bluefield Car Hire · pick-up at Dubai International Airport
$178.80 per day on average, $536.39 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas

== Salt Lake ==
81 result(s):

C-SLC-31 · Compact · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$41.99 per day on average, $125.97 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Wheelchair space, Hand controls, Accessible car, Roadside emergency support

C-SLC-66 · Compact · 4 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$45.72 per day on average, $137.16 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Child seats, Child locks, Pet seat belts, Pet-friendly

C-SLC-62 · Economy · 4 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$46.11 per day on average, $138.33 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package

C-SLC-40 · Economy · 4 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$46.33 per day on average, $139.00 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Child seats, Child locks

C-SLC-1 · Compact · 4 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$46.56 per day on average, $139.67 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Free Wi-Fi, Advanced driving assistance systems

C-SLC-4 · Economy · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$47.53 per day on average, $142.60 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-SLC-64 · Economy · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$50.91 per day on average, $152.72 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Child seats, Child locks, Advanced driving assistance systems

C-SLC-35 · Economy · 4 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$54.23 per day on average, $162.68 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Remote shoots, Late pick-up service

C-SLC-38 · Compact · 4 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$55.82 per day on average, $167.47 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-SLC-2 · Compact · 4 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$56.77 per day on average, $170.30 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-SLC-49 · Economy · 4 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$56.87 per day on average, $170.61 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Late pick-up service, Roadside emergency support

C-SLC-32 · Wagon · 5 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$56.88 per day on average, $170.63 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, Remote shoots

C-SLC-55 · Sedan · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$56.99 per day on average, $170.98 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas

C-SLC-7 · Sedan · 5 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$57.23 per day on average, $171.69 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-SLC-5 · Economy · 4 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$58.42 per day on average, $175.26 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SLC-70 · Compact · 4 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$59.07 per day on average, $177.20 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Free Wi-Fi

C-SLC-42 · Economy · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$59.65 per day on average, $178.95 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Child seats, Child locks

C-SLC-39 · Economy · 4 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$60.11 per day on average, $180.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Roadside emergency support

C-SLC-61 · Sedan · 5 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$60.44 per day on average, $181.33 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Pet seat belts, Pet-friendly, First-class car, Chauffeured car, Guide/driver package

C-SLC-27 · Wagon · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$61.05 per day on average, $183.16 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-SLC-6 · Economy · 4 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$61.07 per day on average, $183.22 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi, Advanced driving assistance systems

C-SLC-28 · Sedan · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$61.29 per day on average, $183.88 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Advanced driving assistance systems, Late pick-up service

C-SLC-3 · Compact · 4 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$61.33 per day on average, $183.99 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-SLC-72 · Economy · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$61.33 per day on average, $184.00 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly, Roadside emergency support

C-SLC-76 · Economy · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$61.47 per day on average, $184.40 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, Wheelchair space, Hand controls, Accessible car

C-SLC-79 · Wagon · 5 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$62.45 per day on average, $187.36 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly, Remote shoots

C-SLC-71 · Sedan · 5 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$62.95 per day on average, $188.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Roadside emergency support, Wheelchair space, Hand controls, Accessible car

C-SLC-8 · Sedan · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$63.30 per day on average, $189.90 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Women-only car, Airport safe waiting areas, Late pick-up service

C-SLC-80 · Economy · 4 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$63.62 per day on average, $190.86 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Advanced driving assistance systems, Remote shoots

C-SLC-63 · Sedan · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$64.16 per day on average, $192.47 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Child seats, Child locks, Advanced driving assistance systems

C-SLC-68 · Wagon · 5 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$64.54 per day on average, $193.62 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Advanced driving assistance systems, Wheelchair space, Hand controls, Accessible car

C-SLC-9 · Sedan · 5 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$65.61 per day on average, $196.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Pet seat belts, Pet-friendly, Remote shoots

C-SLC-36 · Sedan · 5 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$69.59 per day on average, $208.77 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Child seats, Child locks, Pet seat belts, Pet-friendly

C-SLC-59 · Wagon · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$72.49 per day on average, $217.46 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Remote shoots, Advanced driving assistance systems

C-SLC-73 · Wagon · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$73.59 per day on average, $220.78 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Advanced driving assistance systems, Wheelchair space, Hand controls, Accessible car

C-SLC-25 · Wagon · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$75.01 per day on average, $225.02 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Free Wi-Fi, Advanced driving assistance systems

C-SLC-37 · SUV · 5 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$75.03 per day on average, $225.09 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Pet seat belts, Pet-friendly

C-SLC-22 · EV · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$76.43 per day on average, $229.28 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-SLC-29 · Wagon · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$77.22 per day on average, $231.67 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Free Wi-Fi, Advanced driving assistance systems

C-SLC-45 · Wagon · 5 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$77.42 per day on average, $232.26 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Pet seat belts, Pet-friendly

C-SLC-12 · SUV · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$78.43 per day on average, $235.28 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Late pick-up service, Pet seat belts, Pet-friendly

C-SLC-74 · Wagon · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$79.20 per day on average, $237.60 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Roadside emergency support, Child seats, Child locks

C-SLC-30 · SUV · 5 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$81.41 per day on average, $244.23 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Roadside emergency support, Wheelchair space, Hand controls, Accessible car

C-SLC-26 · Wagon · 5 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$82.65 per day on average, $247.95 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Late pick-up service

C-SLC-47 · SUV · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$86.50 per day on average, $259.51 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Free Wi-Fi, Wheelchair space, Hand controls, Accessible car

C-SLC-43 · Minivan · 7 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$88.91 per day on average, $266.73 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Late pick-up service

C-SLC-57 · Minivan · 7 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$88.97 per day on average, $266.92 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Women-only car, Airport safe waiting areas, Wheelchair space, Hand controls, Accessible car

C-SLC-34 · Minivan · 7 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$90.01 per day on average, $270.03 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Roadside emergency support, Free Wi-Fi

C-SLC-46 · Wagon · 5 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$91.06 per day on average, $273.18 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Advanced driving assistance systems, Late pick-up service

C-SLC-14 · Minivan · 7 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$94.10 per day on average, $282.29 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Free Wi-Fi

C-SLC-23 · EV · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$100.65 per day on average, $301.96 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-SLC-67 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$106.01 per day on average, $318.03 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-SLC-11 · SUV · 5 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$108.04 per day on average, $324.13 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SLC-10 · SUV · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$109.03 per day on average, $327.08 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Pet seat belts, Pet-friendly

C-SLC-44 · SUV · 5 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$114.28 per day on average, $342.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Child seats, Child locks

C-SLC-53 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$116.96 per day on average, $350.89 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Free Wi-Fi, Remote shoots

C-SLC-24 · EV · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$117.08 per day on average, $351.23 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-SLC-21 · Convertible · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$119.94 per day on average, $359.83 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Women-only car, Airport safe waiting areas

C-SLC-65 · SUV · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$123.26 per day on average, $369.78 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Pet seat belts, Pet-friendly, First-class car, Chauffeured car, Guide/driver package

C-SLC-17 · Luxury · 5 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$125.40 per day on average, $376.21 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-SLC-60 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$125.78 per day on average, $377.35 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Late pick-up service, Free Wi-Fi

C-SLC-78 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$126.63 per day on average, $379.89 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Remote shoots, Pet seat belts, Pet-friendly

C-SLC-48 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$127.11 per day on average, $381.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, Women-only car, Airport safe waiting areas, Remote shoots

C-SLC-51 · Convertible · 4 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$127.88 per day on average, $383.65 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Wheelchair space, Hand controls, Accessible car

C-SLC-81 · EV · 5 seats · Ivory Wheels · pick-up at Salt Lake City International Airport
$128.45 per day on average, $385.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-SLC-33 · Luxury · 5 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$128.68 per day on average, $386.03 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems, Roadside emergency support

C-SLC-15 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$129.69 per day on average, $389.06 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Late pick-up service

C-SLC-56 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$131.09 per day on average, $393.26 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Pet seat belts, Pet-friendly, Free Wi-Fi, Late pick-up service

C-SLC-50 · Minivan · 7 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$131.99 per day on average, $395.96 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Pet seat belts, Pet-friendly

C-SLC-77 · Minivan · 7 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$132.68 per day on average, $398.03 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Advanced driving assistance systems, Pet seat belts, Pet-friendly

C-SLC-16 · Luxury · 5 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$133.34 per day on average, $400.02 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Free Wi-Fi, Pet seat belts, Pet-friendly

C-SLC-69 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$142.33 per day on average, $426.98 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Free Wi-Fi, Women-only car, Airport safe waiting areas

C-SLC-54 · Minivan · 7 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$145.06 per day on average, $435.18 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Advanced driving assistance systems, Late pick-up service, First-class car, Chauffeured car, Guide/driver package

C-SLC-41 · Luxury · 5 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$145.31 per day on average, $435.92 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service, Roadside emergency support

C-SLC-19 · Convertible · 4 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$146.01 per day on average, $438.04 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi, Pet seat belts, Pet-friendly

C-SLC-75 · Minivan · 7 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$147.45 per day on average, $442.35 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Late pick-up service, First-class car, Chauffeured car, Guide/driver package, Wheelchair space, Hand controls, Accessible car

C-SLC-52 · Luxury · 5 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$149.62 per day on average, $448.85 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Women-only car, Airport safe waiting areas, Late pick-up service

C-SLC-13 · Minivan · 7 seats · Asterway Rent · pick-up at Salt Lake City International Airport
$151.49 per day on average, $454.47 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-SLC-18 · Luxury · 5 seats · Granite Road Rentals · pick-up at Salt Lake City International Airport
$165.83 per day on average, $497.48 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-SLC-58 · Convertible · 4 seats · Harbor Lane Cars · pick-up at Salt Lake City International Airport
$173.45 per day on average, $520.34 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-SLC-20 · Convertible · 4 seats · Fairlane Hire · pick-up at Salt Lake City International Airport
$174.42 per day on average, $523.26 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

== Sapporo ==
27 result(s):

C-CTS-2 · Compact · 4 seats · Asterway Rent · pick-up at New Chitose Airport
$50.20 per day on average, $150.60 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-CTS-3 · Compact · 4 seats · Bluefield Car Hire · pick-up at New Chitose Airport
$50.37 per day on average, $151.10 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-CTS-6 · Economy · 4 seats · Ivory Wheels · pick-up at New Chitose Airport
$53.49 per day on average, $160.48 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Women-only car, Airport safe waiting areas

C-CTS-5 · Economy · 4 seats · Driftwood Auto · pick-up at New Chitose Airport
$58.72 per day on average, $176.15 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-CTS-1 · Compact · 4 seats · Corvane Rentals · pick-up at New Chitose Airport
$61.00 per day on average, $182.99 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-CTS-9 · Sedan · 5 seats · Ivory Wheels · pick-up at New Chitose Airport
$67.48 per day on average, $202.45 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-CTS-4 · Economy · 4 seats · Corvane Rentals · pick-up at New Chitose Airport
$69.24 per day on average, $207.72 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Pet seat belts, Pet-friendly

C-CTS-7 · Sedan · 5 seats · Corvane Rentals · pick-up at New Chitose Airport
$78.28 per day on average, $234.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Advanced driving assistance systems

C-CTS-22 · EV · 5 seats · Corvane Rentals · pick-up at New Chitose Airport
$88.13 per day on average, $264.40 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Women-only car, Airport safe waiting areas, Late pick-up service

C-CTS-25 · Wagon · 5 seats · Asterway Rent · pick-up at New Chitose Airport
$90.20 per day on average, $270.59 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-CTS-8 · Sedan · 5 seats · Corvane Rentals · pick-up at New Chitose Airport
$100.67 per day on average, $302.00 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Free Wi-Fi

C-CTS-27 · Wagon · 5 seats · Driftwood Auto · pick-up at New Chitose Airport
$103.80 per day on average, $311.41 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-CTS-11 · SUV · 5 seats · Ivory Wheels · pick-up at New Chitose Airport
$105.03 per day on average, $315.09 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-CTS-10 · SUV · 5 seats · Driftwood Auto · pick-up at New Chitose Airport
$112.47 per day on average, $337.41 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks

C-CTS-26 · Wagon · 5 seats · Corvane Rentals · pick-up at New Chitose Airport
$113.60 per day on average, $340.79 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Pet seat belts, Pet-friendly

C-CTS-23 · EV · 5 seats · Corvane Rentals · pick-up at New Chitose Airport
$127.33 per day on average, $381.98 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Late pick-up service, Advanced driving assistance systems

C-CTS-12 · SUV · 5 seats · Ivory Wheels · pick-up at New Chitose Airport
$137.98 per day on average, $413.94 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Pet seat belts, Pet-friendly

C-CTS-24 · EV · 5 seats · Ivory Wheels · pick-up at New Chitose Airport
$140.92 per day on average, $422.76 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-CTS-15 · Minivan · 7 seats · Asterway Rent · pick-up at New Chitose Airport
$150.94 per day on average, $452.82 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package

C-CTS-21 · Convertible · 4 seats · Driftwood Auto · pick-up at New Chitose Airport
$156.04 per day on average, $468.13 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas

C-CTS-16 · Luxury · 5 seats · Driftwood Auto · pick-up at New Chitose Airport
$159.97 per day on average, $479.91 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Late pick-up service, Pet seat belts, Pet-friendly

C-CTS-14 · Minivan · 7 seats · Bluefield Car Hire · pick-up at New Chitose Airport
$160.82 per day on average, $482.46 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Late pick-up service, Advanced driving assistance systems

C-CTS-18 · Luxury · 5 seats · Ivory Wheels · pick-up at New Chitose Airport
$165.76 per day on average, $497.28 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Remote shoots

C-CTS-13 · Minivan · 7 seats · Ivory Wheels · pick-up at New Chitose Airport
$173.75 per day on average, $521.26 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-CTS-19 · Convertible · 4 seats · Ivory Wheels · pick-up at New Chitose Airport
$175.64 per day on average, $526.92 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Pet seat belts, Pet-friendly

C-CTS-17 · Luxury · 5 seats · Corvane Rentals · pick-up at New Chitose Airport
$204.02 per day on average, $612.06 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Free Wi-Fi, Remote shoots

C-CTS-20 · Convertible · 4 seats · Corvane Rentals · pick-up at New Chitose Airport
$233.95 per day on average, $701.84 for 3 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly, Advanced driving assistance systems
[This call took 10 min. Time now: 2027-08-02 09:11:11]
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
[This call took 0 s. Time now: 2027-08-02 09:11:11]
```

</details>

### Step 2 · 0:56 · agent +$0.1328 (43.7k in, 2,439 out, 33.1s) · total so far $0.2329 · thinking and writing 33 s of benchmark time, until 2027-08-02 09:11:44

**1. `search_attractions`**(name="Emirates Heritage Combat Theater", top_k=3, city="Dubai", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-DXB-115 · Emirates Heritage Combat Theater · Historic Site/Landmark · rating 4.2 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.71 per ticket · Cancellation fee 20% of the ticket price ($1.54 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi
[Your thinking and writing took 33 s. This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**2. `search_attractions`**(city="Dubai", name="Al Mina Heritage Quarter", top_k=3, date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-DXB-113 · Al Mina Heritage Quarter · Historic Site/Landmark · rating 4.2 · open 08:30-17:30 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $5.99 per ticket · Cancellation fee 20% of the ticket price ($1.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**3. `search_attractions`**(top_k=3, name="Desert Mirage Oasis", city="Dubai", date="2027-10-06") → ok · 0.00s

<details><summary>Result (14 lines, 1,452 characters)</summary>

```text
3 result(s):

A-DXB-44 · Desert Mirage Oasis No.2 · Nature/Scenery/Park · rating 4.8 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $6.87 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences

A-DXB-27 · Desert Mirage Oasis · Nature/Scenery/Park · rating 4.8 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $22.42 per ticket · Cancellation fee 20% of the ticket price ($4.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas

A-DXB-198 · Desert Mirage Oasis (Jebel Ali) · Nature/Scenery/Park · rating 4.3 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $34.48 per ticket · Cancellation fee 20% of the ticket price ($6.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

</details>

**4. `search_attractions`**(city="Dubai", name="Al Dhayya Thermal Oasis", date="2027-10-06", top_k=3) → ok · 0.00s

```text
1 result(s):

A-DXB-163 · Al Dhayya Thermal Oasis · Nature/Scenery/Park · rating 4.9 · open 18:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $12.48 per ticket · Cancellation fee 20% of the ticket price ($2.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Food markets, Tasting tours, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**5. `search_attractions`**(name="Al Maha Wildscape Trail", top_k=3, date="2027-10-06", city="Dubai") → ok · 0.00s

```text
1 result(s):

A-DXB-152 · Al Maha Wildscape Trail · Nature/Scenery/Park · rating 4.1 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $5.48 per ticket · Cancellation fee 20% of the ticket price ($1.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**6. `search_attractions`**(top_k=3, date="2027-10-06", city="Dubai", name="Emirates Iceberg Oasis") → ok · 0.00s

```text
1 result(s):

A-DXB-177 · Emirates Iceberg Oasis · Nature/Scenery/Park · rating 4.7 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $24.90 per ticket · Cancellation fee 20% of the ticket price ($4.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**7. `search_attractions`**(city="Dubai", top_k=3, date="2027-10-06", name="Dubai Coastal Seclusion Sail") → ok · 0.00s

```text
1 result(s):

A-DXB-190 · Dubai Coastal Seclusion Sail · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $7.05 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Pet-friendly, Pet water stations, Pet rest area, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**8. `search_attractions`**(top_k=3, city="Dubai", date="2027-10-06", name="Dhabi Oasis Harmony") → ok · 0.00s

```text
1 result(s):

A-DXB-34 · Dhabi Oasis Harmony Spa & Wellness Sanctuary · Nature/Scenery/Park · rating 4.4 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $2.14 per ticket · Cancellation fee 20% of the ticket price ($0.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Food markets, Tasting tours, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**9. `search_attractions`**(name="Legacy of the Desert Courtyards", date="2027-10-06", city="Dubai", top_k=3) → ok · 0.00s

```text
1 result(s):

A-DXB-244 · Legacy of the Desert Courtyards · Historic Site/Landmark · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $12.17 per ticket · Cancellation fee 20% of the ticket price ($2.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**10. `search_attractions`**(name="Desert Horizon Trail", city="Dubai", date="2027-10-06", top_k=3) → ok · 0.00s

<details><summary>Result (10 lines, 957 characters)</summary>

```text
2 result(s):

A-DXB-4 · Desert Horizon Trail · Nature/Scenery/Park · rating 4.5 · open 08:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $21.32 per ticket · Cancellation fee 20% of the ticket price ($4.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours

A-DXB-154 · Desert Horizon Trail (Jebel Ali) · Nature/Scenery/Park · rating 4.2 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $11.63 per ticket · Cancellation fee 20% of the ticket price ($2.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

</details>

**11. `search_attractions`**(city="Dubai", date="2027-10-06", top_k=3, name="Dune Walk Oasis") → ok · 0.00s

```text
1 result(s):

A-DXB-31 · Dune Walk Oasis · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.21 per ticket · Cancellation fee 20% of the ticket price ($1.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events, Parking
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**12. `search_attractions`**(name="Salt Canyons Trail", date="2027-10-06", top_k=3, city="Salt Lake") → ok · 0.00s

```text
1 result(s):

A-SLC-263 · Salt Canyons Trail · Nature/Scenery/Park · rating 4.3 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $41.24 per ticket · Cancellation fee 20% of the ticket price ($8.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**13. `search_attractions`**(top_k=3, city="Salt Lake", date="2027-10-06", name="Echo Creek Glade") → ok · 0.00s

```text
1 result(s):

A-SLC-190 · Echo Creek Glade · Nature/Scenery/Park · rating 4.2 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $14.87 per ticket · Cancellation fee 20% of the ticket price ($2.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**14. `search_attractions`**(top_k=3, name="Celestial Hollow Sanctuary", date="2027-10-06", city="Salt Lake") → ok · 0.00s

```text
1 result(s):

A-SLC-154 · Celestial Hollow Sanctuary · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $21.86 per ticket · Cancellation fee 20% of the ticket price ($4.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**15. `search_attractions`**(date="2027-10-06", name="Echo of the Wasatch", city="Salt Lake", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-284 · Echo of the Wasatch · Museum/Art Gallery · rating 4.6 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.36 per ticket · Cancellation fee 20% of the ticket price ($0.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**16. `search_attractions`**(top_k=3, city="Salt Lake", date="2027-10-06", name="Snowflake Bloom Sanctuary") → ok · 0.00s

```text
1 result(s):

A-SLC-43 · Snowflake Bloom Sanctuary · Nature/Scenery/Park · rating 4.4 · open 10:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $23.55 per ticket · Cancellation fee 20% of the ticket price ($4.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**17. `search_attractions`**(city="Salt Lake", top_k=3, date="2027-10-06", name="Echoes Valley Gallery") → ok · 0.00s

```text
1 result(s):

A-SLC-195 · Echoes Valley Gallery · Museum/Art Gallery · rating 4.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $0.00 per ticket · Cancellation fee 20% of the ticket price ($0.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Parking, Pet-friendly, Pet water stations, Pet rest area
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**18. `search_attractions`**(city="Salt Lake", date="2027-10-06", top_k=3, name="Crimson Ridge Outlook") → ok · 0.00s

```text
1 result(s):

A-SLC-21 · Crimson Ridge Outlook · Nature/Scenery/Park · rating 4.4 · open 08:30-17:30 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $14.15 per ticket · Cancellation fee 20% of the ticket price ($2.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**19. `search_attractions`**(top_k=3, city="Salt Lake", name="Skyline Explorers", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-SLC-10 · Skyline Explorers' Grove · Nature/Scenery/Park · rating 4.2 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $11.40 per ticket · Cancellation fee 20% of the ticket price ($2.28 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**20. `search_attractions`**(date="2027-10-06", top_k=3, name="Salt Ridge Observation Point", city="Salt Lake") → ok · 0.00s

```text
1 result(s):

A-SLC-161 · Salt Ridge Observation Point · Historic Site/Landmark · rating 4.9 · open 08:30-20:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $28.42 per ticket · Cancellation fee 20% of the ticket price ($5.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Pet-friendly, Pet water stations, Pet rest area
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**21. `search_attractions`**(date="2027-10-06", city="Salt Lake", top_k=3, name="Salt of the Wasatch No.2") → ok · 0.00s

```text
1 result(s):

A-SLC-259 · Salt of the Wasatch No.2 · Museum/Art Gallery · rating 4.3 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $6.60 per ticket · Cancellation fee 20% of the ticket price ($1.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Parking, Night markets, Bar, Evening shows
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**22. `search_attractions`**(name="Echo Valley Fighting Grounds", top_k=3, city="Salt Lake", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-SLC-114 · Echo Valley Fighting Grounds · Historic Site/Landmark · rating 4.3 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $27.11 per ticket · Cancellation fee 20% of the ticket price ($5.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Group tours, Security, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**23. `search_attractions`**(name="Legacy Ridge Observation Point", date="2027-10-06", city="Salt Lake", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-180 · Legacy Ridge Observation Point · Historic Site/Landmark · rating 4.3 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $26.22 per ticket · Cancellation fee 20% of the ticket price ($5.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**24. `search_attractions`**(city="Salt Lake", top_k=3, name="Cedar Peak Culinary Escapes", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-SLC-221 · Cedar Peak Culinary Escapes · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $55.46 per ticket · Cancellation fee 20% of the ticket price ($11.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**25. `search_attractions`**(city="Salt Lake", date="2027-10-06", name="Luminous Valley Gallery", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-127 · Luminous Valley Gallery · Museum/Art Gallery · rating 4.6 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.60 per ticket · Cancellation fee 20% of the ticket price ($0.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**26. `search_attractions`**(date="2027-10-06", city="Salt Lake", name="Echoes of the Uinta", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-125 · Echoes of the Uinta · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.39 per ticket · Cancellation fee 20% of the ticket price ($1.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**27. `search_attractions`**(city="Salt Lake", date="2027-10-06", top_k=3, name="Echoes of the Deep Interactive Gallery") → ok · 0.00s

```text
1 result(s):

A-SLC-133 · Echoes of the Deep Interactive Gallery · Museum/Art Gallery · rating 4.8 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $14.05 per ticket · Cancellation fee 20% of the ticket price ($2.81 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**28. `search_attractions`**(name="Kiyotsukyo Mirror Pond", city="Sapporo", top_k=3, date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-CTS-102 · Kiyotsukyo Mirror Pond Sightseeing Tour & Valley Access Pass · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $5.91 per ticket · Cancellation fee 20% of the ticket price ($1.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**29. `search_attractions`**(city="Sapporo", name="Sapporo Winterland Ice Sculpture Gallery", date="2027-10-06", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CTS-150 · Sapporo Winterland Ice Sculpture Gallery · Museum/Art Gallery · rating 4.9 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $16.71 per ticket · Cancellation fee 20% of the ticket price ($3.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**30. `search_attractions`**(city="Sapporo", top_k=3, date="2027-10-06", name="Akame 48 Waterfalls") → ok · 0.00s

<details><summary>Result (6 lines, 715 characters)</summary>

```text
1 result(s):

A-CTS-166 · Climbing and Viewing Akame 48 Waterfalls with Aquarium Access · Nature/Scenery/Park · rating 4.8 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $5.32 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

</details>

**31. `search_attractions`**(top_k=3, name="Sapporo Skyview Aquarium", date="2027-10-06", city="Sapporo") → ok · 0.00s

<details><summary>Result (6 lines, 705 characters)</summary>

```text
1 result(s):

A-CTS-54 · Sapporo Skyview Aquarium & Observatory · Museum/Art Gallery · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.27 per ticket · Cancellation fee 20% of the ticket price ($3.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

</details>

**32. `search_attractions`**(date="2027-10-06", city="Sapporo", name="Sapporo Antique Gallery", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CTS-37 · Sapporo Antique Gallery [SAG] · Museum/Art Gallery · rating 4.1 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $3.34 per ticket · Cancellation fee 20% of the ticket price ($0.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**33. `search_attractions`**(name="Sapporo Cosmo Tower Observation Deck", date="2027-10-06", top_k=3, city="Sapporo") → ok · 0.00s

```text
1 result(s):

A-CTS-96 · Sapporo Cosmo Tower Observation Deck · Nature/Scenery/Park · rating 4.7 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $7.07 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**34. `search_attractions`**(city="Sapporo", top_k=3, name="Moiwa Summit Ropeway", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-CTS-69 · Moiwa Summit Ropeway & Morisu Mini Cable Car Experience · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $59.35 per ticket · Cancellation fee 20% of the ticket price ($11.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**35. `search_attractions`**(name="Sapporo Coastal Ocean Festival Fireworks Display", top_k=3, city="Sapporo", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-CTS-171 · Sapporo Coastal Ocean Festival Fireworks Display · Nature/Scenery/Park · rating 4.7 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $3.47 per ticket · Cancellation fee 20% of the ticket price ($0.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**36. `search_attractions`**(city="Sapporo", top_k=3, date="2027-10-06", name="Sapporo Cultural Hub") → ok · 0.00s

<details><summary>Result (10 lines, 1,201 characters)</summary>

```text
2 result(s):

A-CTS-165 · Sapporo Cultural Hub · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.31 per ticket · Cancellation fee 20% of the ticket price ($1.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking

A-CTS-119 · Sapporo Cultural Hub and Art Gallery · Museum/Art Gallery · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.96 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

</details>

**37. `search_attractions`**(date="2027-10-06", top_k=3, name="Sapporo Urban Living Experience Center", city="Sapporo") → ok · 0.00s

```text
1 result(s):

A-CTS-81 · Sapporo Urban Living Experience Center · Museum/Art Gallery · rating 4.5 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $5.71 per ticket · Cancellation fee 20% of the ticket price ($1.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**38. `search_attractions`**(top_k=3, name="Alpaca Green Valley Adventure", city="Sapporo", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-CTS-187 · Alpaca Green Valley Adventure · Nature/Scenery/Park · rating 4.4 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $7.20 per ticket · Cancellation fee 20% of the ticket price ($1.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**39. `search_attractions`**(top_k=3, city="Sapporo", date="2027-10-06", name="Northern Okinawa Adventure Pass") → ok · 0.00s

```text
1 result(s):

A-CTS-120 · Northern Okinawa Adventure Pass for Solo Travelers · Nature/Scenery/Park · rating 4.5 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $13.43 per ticket · Cancellation fee 20% of the ticket price ($2.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**40. `search_attractions`**(city="Sapporo", name="Arima Onsen Taiko-no-Yu", date="2027-10-06", top_k=3) → ok · 0.00s

```text
1 result(s):

A-CTS-55 · Arima Onsen Taiko-no-Yu Experience with Local Transport Pass · Historic Site/Landmark · rating 4.2 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.99 per ticket · Cancellation fee 20% of the ticket price ($1.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**41. `search_attractions`**(top_k=3, city="Sapporo", name="Sapporo Hozu River Cruise", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-CTS-31 · Sapporo Hozu River Cruise · Nature/Scenery/Park · rating 4.9 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $6.97 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

**42. `search_attractions`**(name="Sapporo Sky Wheel", top_k=3, city="Sapporo", date="2027-10-06") → ok · 0.00s

<details><summary>Result (10 lines, 1,164 characters)</summary>

```text
2 result(s):

A-CTS-53 · Sapporo Sky Wheel Observation Deck · Nature/Scenery/Park · rating 4.9 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $6.16 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-CTS-18 · Sapporo Sky Wheel · Nature/Scenery/Park · rating 4.8 · open 09:00-21:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 18:00) · $29.36 per ticket · Cancellation fee 20% of the ticket price ($5.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking
[This call took 2 min. Time now: 2027-08-02 09:14:44]
```

</details>

**43. `search_hotels`**(city="Salt Lake,Sapporo", check_out="2027-10-09", check_in="2027-10-06", top_k=20) → ok · 0.02s

<details><summary>Result (206 lines, 29,065 characters)</summary>

```text
== Salt Lake ==
200 result(s):

H-SLC-129 · Salt Lake Boutique Resort 129 · 2★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-06–2027-10-09 (3 night(s)), total per room: single $158.44 · standard double $211.25 · standard twin $211.25 · triple $274.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-72 · Sunset Creek Garden Resort · 3★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.51 · standard double $256.68 · standard twin $256.68 · triple $333.69 · family $410.69
Free cancellation

H-SLC-15 · Salt Lake Inn Suites 10 · 3★ · rating 10.0 · Salt Lake – west 1 · Saltmarsh Suites (Saltmarsh Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $195.00 · standard double $260.00 · standard twin $260.00 · triple $338.00
Free cancellation

H-SLC-50 · Salt Lake Grand Suites 33 · 3.5★ · rating 10.0 · Salt Lake – west 1 · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $214.50 · standard double $286.00 · standard twin $286.00 · deluxe double $400.40 · deluxe twin $400.40
Free cancellation

H-SLC-109 · Salt Lake Boutique Inn 109 · 3.5★ · rating 10.0 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $231.56 · standard double $308.75 · standard twin $308.75 · deluxe double $432.25 · deluxe twin $432.25 · triple $401.38
Free cancellation

H-SLC-95 · Salt Lake Sky Hotel 58 · 3.5★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $248.62 · standard double $331.50 · standard twin $331.50 · deluxe double $464.10 · deluxe twin $464.10 · triple $430.95 · family $530.40
Free cancellation

H-SLC-142 · Salt Lake Sunrise Resort 142 · 4★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $329.06 · standard double $438.75 · standard twin $438.75 · deluxe double $614.25 · deluxe twin $614.25 · triple $570.38 · suite $1,096.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-121 · Salt Lake Garden Inn 121 · 3★ · rating 9.9 · Salt Lake – east · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $182.81 · standard double $243.75 · standard twin $243.75
Free cancellation

H-SLC-118 · Salt Lake Sky Inn 118 · 5★ · rating 9.9 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Pet-friendly, Pet rest area, Pet beds, Durable floors, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms
2027-10-06–2027-10-09 (3 night(s)), total per room: single $380.25 · standard double $507.00 · standard twin $507.00 · deluxe double $709.80 · deluxe twin $709.80 · triple $659.10 · family $811.20 · suite $1,267.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-114 · Salt Lake Garden Suites 114 · 3★ · rating 9.8 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Bathtubs/jacuzzis, Spa, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $173.06 · standard double $230.75 · standard twin $230.75 · triple $299.98
Free cancellation

H-SLC-167 · Salt Lake Palace Inn 167 · 3★ · rating 9.8 · Salt Lake – west 1 · Saltmarsh Suites (Saltmarsh Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Scenic rooms, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $192.56 · standard double $256.75 · standard twin $256.75 · triple $333.78 · family $410.80
Free cancellation

H-SLC-156 · Salt Lake Boutique Inn 156 · 1★ · rating 9.6 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $90.19 · standard double $120.25 · standard twin $120.25 · triple $156.32
Free cancellation

H-SLC-110 · Salt Lake Park Inn 110 · 2.5★ · rating 9.6 · Salt Lake – west 1
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa, Communal kitchens, Laundry, Lockers
2027-10-06–2027-10-09 (3 night(s)), total per room: single $163.31 · standard double $217.75 · standard twin $217.75 · triple $283.08
Free cancellation

H-SLC-150 · Salt Lake Sunrise Resort 150 · 3★ · rating 9.6 · Salt Lake – east · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $168.19 · standard double $224.25 · standard twin $224.25 · triple $291.52 · family $358.80
Free cancellation

H-SLC-19 · Salt Lake Valley Manor Resort · 3★ · rating 9.6 · Salt Lake – centre · Saltmarsh Suites (Saltmarsh Suites chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $221.81 · standard double $295.75 · standard twin $295.75
Free cancellation

H-SLC-90 · Mountain Skyline Resort Retreat · 5★ · rating 9.6 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $370.50 · standard double $494.00 · standard twin $494.00 · deluxe double $691.60 · deluxe twin $691.60 · triple $642.20 · suite $1,235.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-45 · Salt Lake Garden Resort 29 · 5★ · rating 9.6 · Salt Lake – west 1 · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $386.48 · standard double $515.31 · standard twin $515.31 · deluxe double $721.44 · deluxe twin $721.44 · family $824.50 · suite $1,288.28
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-66 · Salt Lake Sunrise Hotel 41 · 5★ · rating 9.6 · Salt Lake – east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $394.88 · standard double $526.50 · standard twin $526.50 · deluxe double $737.10 · deluxe twin $737.10 · suite $1,316.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-135 · Salt Lake Boutique Suites 135 · 4★ · rating 9.5 · Salt Lake – east · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $238.88 · standard double $318.50 · standard twin $318.50 · deluxe double $445.90 · deluxe twin $445.90 · triple $414.05 · family $509.60 · suite $796.25
Free cancellation

H-SLC-192 · Salt Lake Harbor Resort 192 · 3.5★ · rating 9.5 · Salt Lake – west 1 · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $241.31 · standard double $321.75 · standard twin $321.75 · deluxe double $450.45 · deluxe twin $450.45 · triple $418.28 · family $514.80
Free cancellation

== Sapporo ==
200 result(s):

H-CTS-174 · Nishi Hotel Park · 3★ · rating 10.0 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $302.25 · standard double $403.00 · standard twin $403.00 · triple $523.90
Free cancellation

H-CTS-132 · Central Court Square · 4★ · rating 10.0 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $368.06 · standard double $490.75 · standard twin $490.75 · deluxe double $687.05 · deluxe twin $687.05 · triple $637.98 · suite $1,226.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-172 · Hokkaido Garden Odori · 3★ · rating 9.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $204.01 · standard double $272.01 · standard twin $272.01 · triple $353.62 · family $435.22
Free cancellation

H-CTS-85 · Minami Residence Nishi · 2.5★ · rating 9.8 · Sapporo – centre · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $251.06 · standard double $334.75 · standard twin $334.75 · triple $435.18 · family $535.60
Free cancellation

H-CTS-191 · Higashi Hotel Center · 3★ · rating 9.8 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $255.94 · standard double $341.25 · standard twin $341.25
Free cancellation

H-CTS-9 · Higashi Gallery Center · 3★ · rating 9.8 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $292.50 · standard double $390.00 · standard twin $390.00 · triple $507.00 · family $624.00
Free cancellation

H-CTS-74 · North Court Susukino · 3.5★ · rating 9.8 · Sapporo – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $319.13 · standard double $425.50 · standard twin $425.50 · deluxe double $595.70 · deluxe twin $595.70
Free cancellation

H-CTS-196 · Kita Residence Hokkaido · 4★ · rating 9.8 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $429.00 · standard double $572.00 · standard twin $572.00 · deluxe double $800.80 · deluxe twin $800.80 · triple $743.60 · family $915.20 · suite $1,430.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-153 · Grand Loft Nishi · 2★ · rating 9.6 · Sapporo – centre · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $202.31 · standard double $269.75 · standard twin $269.75 · triple $350.68 · family $431.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-86 · Nishi Hotel Higashi · 3★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $234.00 · standard double $312.00 · standard twin $312.00 · triple $405.60 · family $499.20
Free cancellation

H-CTS-28 · Castle Court Square · 3★ · rating 9.6 · Sapporo – centre · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.92 · standard double $351.90 · standard twin $351.90 · triple $457.47
Free cancellation

H-CTS-183 · Urban Plaza East · 3.5★ · rating 9.6 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $287.62 · standard double $383.50 · standard twin $383.50 · deluxe double $536.90 · deluxe twin $536.90 · family $613.60
Free cancellation

H-CTS-55 · Aurora Hotel South · 3.5★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $299.81 · standard double $399.75 · standard twin $399.75 · deluxe double $559.65 · deluxe twin $559.65 · triple $519.68 · family $639.60
Free cancellation

H-CTS-26 · Higashi Mansion Kita · 4★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $370.50 · standard double $494.00 · standard twin $494.00 · deluxe double $691.60 · deluxe twin $691.60 · triple $642.20 · family $790.40 · suite $1,235.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-117 · Central Oasis Castle · 4★ · rating 9.6 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $372.94 · standard double $497.25 · standard twin $497.25 · deluxe double $696.15 · deluxe twin $696.15 · triple $646.42 · family $795.60 · suite $1,243.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-143 · Nishi Residence Higashi · 4★ · rating 9.6 · Sapporo – south-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $385.12 · standard double $513.50 · standard twin $513.50 · deluxe double $718.90 · deluxe twin $718.90 · triple $667.55 · family $821.60 · suite $1,283.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-95 · Park House North · 5★ · rating 9.6 · Sapporo – south-west · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $558.19 · standard double $744.25 · standard twin $744.25 · deluxe double $1,041.95 · deluxe twin $1,041.95 · triple $967.52 · family $1,190.80 · suite $1,860.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-139 · Nishi Residence East · 3★ · rating 9.4 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $238.88 · standard double $318.50 · standard twin $318.50 · family $509.60
Free cancellation

H-CTS-16 · Aurora Hotel Susukino · 3★ · rating 9.4 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $246.19 · standard double $328.25 · standard twin $328.25 · triple $426.72 · family $525.20
Free cancellation

H-CTS-22 · Central Court Center · 3★ · rating 9.4 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · triple $456.30
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:14:44]
```

</details>

### Step 3 · 3:53 · agent +$0.3114 (70.6k in, 9,767 out, 168.8s) · total so far $0.5443 · thinking and writing 171 s of benchmark time, until 2027-08-02 09:17:35

**1. `plan_trip`**(group="A", constraints=[{"operator": "at most", "value": 600, "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "value": "Dubai", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"field": "flight times", "value": "07:00", "leg": "Doha→Dubai", "operator": "not before"}, {"value": "18:00", "field": "flight times", "leg": "Doha→Dubai", "operator": "not after"}, {"leg": "Dubai→Doha", "value": "12:30", "field": "flight times", "operator": "not before"}, {"value": 2, "field": "seat", "operator": "aisle"}, {"value": 2, "field": "room", "operator": "double"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "needs a car in", "value": "Dubai", "field": "car"}, {"value": "Wagon", "operator": "type is", "city": "Dubai", "field": "car"}, {"city": "Dubai", "operator": "must have", "value": "Remote shoots", "field": "car services"}, {"operator": "must have", "value": "Roadside emergency support", "city": "Dubai", "field": "car services"}, {"field": "attraction rating", "value": 4.2, "operator": "at least", "city": "Dubai"}, {"city": "Dubai", "field": "attraction types", "operator": "at least one of", "value": "Museum/Art Gallery"}, {"operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park", "city": "Dubai"}, {"city": "Dubai", "field": "attraction facilities", "value": "High-speed Wi-Fi", "operator": "must have"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-DXB-115", "city": "Dubai"}, {"city": "Dubai", "operator": "won't visit", "field": "specific attractions", "value": "A-DXB-113"}]) → **PLANNED** · 1.06s

<details><summary>Result (10 lines, 1,213 characters)</summary>

```text
Cheapest plan for group A: $2,200.63 in all. Route: Doha → Dubai → Doha.
Per person: $550.16 (the total split equally among the 4 travellers).
2027-10-05 · flight PJ 5384 · Doha 17:05 → Dubai 19:17 · seats: 2 aisle, 2 any · $739.56 · Non-refundable
2027-10-05 · hotel H-DXB-152 Dubai View Resort 25 (Dubai) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $108.94; single for 1 $81.70; single for 1 $81.70 · $272.34 · Free cancellation
2027-10-05 · 1 × car C-DXB-25 Wagon (5 seats, Dubai) · pick-up 2027-10-05, return 2027-10-08 · $235.85 · free cancellation
2027-10-06 · 10:00–12:00 · attraction A-DXB-108 Al Noor Heritage Walk (Dubai) · time slot · $6.04 for the group · cancellation fee 20% of the price
2027-10-07 · 11:00–13:00 · attraction A-DXB-298 Neuroscapes Interactive Experience Center (Dubai) · time slot · $14.64 for the group · cancellation fee 20% of the price
2027-10-08 · flight MS 4841 · Dubai 21:07 → Doha 21:35 · seats: 2 aisle, 2 any · $932.20 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 2 min 51 s. This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**2. `plan_trip`**(group="B", constraints=[{"value": 455, "field": "budget", "operator": "at most"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"value": "Dubai", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "operator": "not before", "value": "10:00", "leg": "Kuwait City→Dubai"}, {"field": "flight times", "operator": "not before", "leg": "Dubai→Kuwait City", "value": "14:30"}, {"field": "seat", "operator": "aisle", "value": 1}, {"operator": "window", "field": "seat", "value": 1}, {"operator": "twin", "value": 2, "field": "room"}, {"operator": "twin", "value": 2, "field": "room"}, {"field": "car", "value": "Dubai", "operator": "needs a car in"}, {"value": "Convertible", "operator": "type is", "city": "Dubai", "field": "car"}, {"city": "Dubai", "field": "car services", "operator": "must have", "value": "Late pick-up service"}, {"value": "Remote shoots", "field": "car services", "city": "Dubai", "operator": "must have"}, {"field": "attraction rating", "city": "Dubai", "value": 4.1, "operator": "at least"}, {"value": "Museum/Art Gallery", "city": "Dubai", "operator": "none of", "field": "attraction types"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of", "city": "Dubai"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Dubai", "operator": "none of"}, {"value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of", "city": "Dubai"}, {"value": "A-DXB-21", "operator": "must visit", "city": "Dubai", "field": "specific attractions"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-DXB-198", "city": "Dubai"}, {"operator": "won't visit", "value": "A-DXB-163", "city": "Dubai", "field": "specific attractions"}]) → **PLANNED** · 1.10s

<details><summary>Result (12 lines, 1,544 characters)</summary>

```text
Cheapest plan for group B: $1,332.64 in all. Route: Kuwait City → Dubai → Kuwait City.
Per person: $333.16 (the total split equally among the 4 travellers).
2027-10-06 · flight EW 5593 · Kuwait City 15:18 → Dubai 18:22 · seats: 1 window, 1 aisle, 2 any · $335.92 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-152 Dubai View Resort 25 (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $119.19; standard twin for 2 $119.19 · $238.38 · Free cancellation
2027-10-06 · 1 × car C-DXB-47 Convertible (4 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $318.02 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-DXB-21 Sunset Ridge (Dubai) · time slot · $27.88 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $5.96 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight RY 7350 · Dubai 23:28 → Kuwait City 00:13 (+1 day) · seats: 1 window, 1 aisle, 2 any · $406.48 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**3. `plan_trip`**(group="C", constraints=[{"value": 360, "field": "budget", "operator": "at most"}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Salt Lake"}, {"field": "pace", "operator": "moderate"}, {"leg": "Salt Lake→Denver", "field": "flight times", "operator": "not after", "value": "21:00"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 4, "field": "hotel stars", "operator": "at least", "city": "Salt Lake"}, {"value": 8.5, "city": "Salt Lake", "field": "hotel rating", "operator": "at least"}, {"operator": "must have", "value": "Bar", "field": "hotel amenities", "city": "Salt Lake"}, {"operator": "must have", "city": "Salt Lake", "field": "hotel amenities", "value": "Late room service"}, {"operator": "avoids", "city": "Salt Lake", "value": "Halden", "field": "hotel chain"}, {"city": "Salt Lake", "operator": "avoids", "value": "Palmera", "field": "hotel chain"}, {"operator": "at least", "field": "attraction rating", "city": "Salt Lake", "value": 4.1}, {"city": "Salt Lake", "value": "Guided photo tours", "operator": "must have", "field": "attraction facilities"}, {"city": "Salt Lake", "operator": "none of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"operator": "none of", "city": "Salt Lake", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "city": "Salt Lake", "value": "Historic Site/Landmark"}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Salt Lake", "field": "attraction types"}, {"field": "specific attractions", "value": "A-SLC-190", "city": "Salt Lake", "operator": "must visit"}, {"value": "A-SLC-263", "city": "Salt Lake", "operator": "won't visit", "field": "specific attractions"}, {"operator": "won't visit", "city": "Salt Lake", "value": "A-SLC-154", "field": "specific attractions"}]) → **PLANNED** · 0.11s

<details><summary>Result (9 lines, 1,190 characters)</summary>

```text
Cheapest plan for group C: $1,174.00 in all. Route: Denver → Salt Lake → Denver.
Per person: $293.50 (the total split equally among the 4 travellers).
2027-10-06 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $186.44 · cancellation fee 10% of the price
2027-10-07 · hotel H-SLC-124 Salt Lake Harbor Inn 124 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $175.92; single for 1 $175.92; single for 1 $175.92; single for 1 $175.92 · $703.68 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 11:30–14:30 · attraction A-SLC-190 Echo Creek Glade (Salt Lake) · time slot · $61.36 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–21:00 · attraction A-SLC-40 Salt Lake Sunset Kayak Tours (Salt Lake) · time slot · $17.56 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**4. `plan_trip`**(constraints=[{"value": 455, "operator": "at most", "field": "budget"}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"value": "Dubai", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "flight times", "leg": "Dubai→Muscat", "value": "11:30", "operator": "not before"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": 2, "field": "room", "operator": "twin"}, {"field": "room", "operator": "twin", "value": 2}, {"city": "Dubai", "field": "hotel stars", "value": 4, "operator": "at least"}, {"operator": "at least", "value": 8.5, "field": "hotel rating", "city": "Dubai"}, {"value": "Meeting rooms", "field": "hotel amenities", "city": "Dubai", "operator": "must have"}, {"field": "hotel amenities", "value": "Laundry", "city": "Dubai", "operator": "must have"}, {"operator": "avoids", "field": "hotel chain", "city": "Dubai", "value": "Saffron"}, {"value": "Dubai", "field": "car", "operator": "needs a car in"}, {"city": "Dubai", "operator": "type is", "value": "Convertible", "field": "car"}, {"city": "Dubai", "operator": "must have", "value": "Remote shoots", "field": "car services"}, {"city": "Dubai", "operator": "at least", "value": 4.1, "field": "attraction rating"}, {"value": "Benches/rest areas", "operator": "must have", "city": "Dubai", "field": "attraction facilities"}, {"value": "Museum/Art Gallery", "city": "Dubai", "field": "attraction types", "operator": "none of"}, {"operator": "none of", "city": "Dubai", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"operator": "must visit", "field": "specific attractions", "value": "A-DXB-152", "city": "Dubai"}, {"city": "Dubai", "operator": "won't visit", "value": "A-DXB-176", "field": "specific attractions"}, {"field": "specific attractions", "city": "Dubai", "value": "A-DXB-177", "operator": "won't visit"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-DXB-190", "city": "Dubai"}], group="D") → **PLANNED** · 0.11s

<details><summary>Result (12 lines, 1,497 characters)</summary>

```text
Cheapest plan for group D: $1,503.84 in all. Route: Muscat → Dubai → Muscat.
Per person: $375.96 (the total split equally among the 4 travellers).
2027-10-06 · flight IZ 8111 · Muscat 17:35 → Dubai 18:48 · seats: 1 aisle, 3 any · $210.96 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-58 Dubai Horizon Skyline Resort (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $334.75; standard twin for 2 $334.75 · $669.50 · Free cancellation
2027-10-06 · 1 × car C-DXB-47 Convertible (4 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $318.02 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.00 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-DXB-199 Dubai Wildlife Haven (Dubai) · time slot · $8.12 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-DXB-152 Al Maha Wildscape Trail (Dubai) · time slot · $18.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 1 aisle, 3 any · $272.40 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**5. `plan_trip`**(group="E", constraints=[{"field": "budget", "value": 575, "operator": "at most"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"value": "Sapporo", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Sendai→Sapporo", "operator": "not after", "value": "19:00", "field": "flight times"}, {"field": "flight times", "value": "10:15", "operator": "not before", "leg": "Sapporo→Sendai"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": 1, "operator": "window", "field": "seat"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"city": "Sapporo", "field": "hotel stars", "operator": "at least", "value": 3.5}, {"field": "hotel rating", "value": 9, "city": "Sapporo", "operator": "at least"}, {"value": "Communal kitchens", "city": "Sapporo", "operator": "must have", "field": "hotel amenities"}, {"value": "Privacy-conscious check-in", "city": "Sapporo", "operator": "must have", "field": "hotel amenities"}, {"field": "hotel amenities", "operator": "must have", "city": "Sapporo", "value": "Laundry"}, {"operator": "avoids", "city": "Sapporo", "value": "Pinegate", "field": "hotel chain"}, {"value": 4, "field": "attraction rating", "operator": "at least", "city": "Sapporo"}, {"field": "attraction facilities", "city": "Sapporo", "operator": "must have", "value": "Sunset cruises"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sapporo"}, {"value": "A-CTS-166", "field": "specific attractions", "operator": "must visit", "city": "Sapporo"}, {"value": "A-CTS-102", "field": "specific attractions", "city": "Sapporo", "operator": "won't visit"}, {"field": "specific attractions", "operator": "won't visit", "city": "Sapporo", "value": "A-CTS-150"}, {"operator": "won't visit", "value": "A-CTS-54", "field": "specific attractions", "city": "Sapporo"}]) → **PLANNED** · 0.22s

<details><summary>Result (9 lines, 1,165 characters)</summary>

```text
Cheapest plan for group E: $1,729.12 in all. Route: Sendai → Sapporo → Sendai.
Per person: $432.28 (the total split equally among the 4 travellers).
2027-10-05 · flight KZ 9959 · Sendai 12:42 → Sapporo 14:23 · seats: 1 window, 1 aisle, 2 any · $333.60 · Non-refundable
2027-10-05 · hotel H-CTS-106 South Snow Inn East Susukino (Sapporo) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $272.25; single for 1 $272.25; single for 1 $272.25; single for 1 $272.25 · $1,089.00 · Free cancellation
2027-10-06 · 09:00–12:00 · attraction A-CTS-166 Climbing and Viewing Akame 48 Waterfalls with Aquarium Access (Sapporo) · time slot · $21.28 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CTS-83 Sapporo Dolphin Observation Sea Tour (Sapporo) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZN 7233 · Sapporo 13:30 → Sendai 14:21 · seats: 1 window, 1 aisle, 2 any · $280.16 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**6. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 485}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "cities", "value": "Dubai", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"operator": "not before", "leg": "Muscat→Dubai", "field": "flight times", "value": "17:30"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least", "field": "hotel stars", "value": 3, "city": "Dubai"}, {"city": "Dubai", "value": 6.5, "field": "hotel rating", "operator": "at least"}, {"city": "Dubai", "operator": "must have", "field": "hotel amenities", "value": "Scenic rooms"}, {"field": "hotel amenities", "operator": "must have", "city": "Dubai", "value": "Spa"}, {"field": "car", "operator": "needs a car in", "value": "Dubai"}, {"operator": "type is", "value": "SUV", "field": "car", "city": "Dubai"}, {"value": "Late pick-up service", "city": "Dubai", "operator": "must have", "field": "car services"}, {"field": "car services", "operator": "must have", "city": "Dubai", "value": "Guide/driver package"}, {"city": "Dubai", "value": 4, "field": "attraction rating", "operator": "at least"}, {"operator": "must have", "city": "Dubai", "field": "attraction facilities", "value": "Night markets"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of", "city": "Dubai"}, {"city": "Dubai", "field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "value": "A-DXB-244", "operator": "must visit", "city": "Dubai"}, {"value": "A-DXB-34", "operator": "won't visit", "field": "specific attractions", "city": "Dubai"}, {"operator": "won't visit", "city": "Dubai", "value": "A-DXB-197", "field": "specific attractions"}], group="F") → **PLANNED** · 0.11s

<details><summary>Result (12 lines, 1,508 characters)</summary>

```text
Cheapest plan for group F: $1,449.81 in all. Route: Muscat → Dubai → Muscat.
Per person: $362.45 (the total split equally among the 4 travellers).
2027-10-06 · flight IZ 8111 · Muscat 17:35 → Dubai 18:48 · seats: 4 any · $210.96 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-49 Dubai Skyline Grand Resort (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $168.19; single for 1 $168.19; single for 1 $168.19; single for 1 $168.19 · $672.76 · Free cancellation
2027-10-06 · 1 × car C-DXB-38 SUV (5 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $228.21 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.00 for the group · cancellation fee 20% of the price
2027-10-07 · 13:00–15:00 · attraction A-DXB-244 Legacy of the Desert Courtyards (Dubai) · time slot · $42.32 for the group · cancellation fee 20% of the price
2027-10-08 · 12:30–14:30 · attraction A-DXB-268 Al Maktoum Heritage Hall No.2 (Dubai) · time slot · $10.80 for the group · cancellation fee 20% of the price
2027-10-08 · 16:00–18:00 · attraction A-DXB-108 Al Noor Heritage Walk (Dubai) · time slot · $6.36 for the group · cancellation fee 20% of the price
2027-10-09 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 4 any · $272.40 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**7. `plan_trip`**(constraints=[{"operator": "at most", "value": 325, "field": "budget"}, {"value": "2027-10-07", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"value": "Salt Lake", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "value": "13:00", "operator": "not before", "leg": "Denver→Salt Lake"}, {"operator": "window", "field": "seat", "value": 1}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"city": "Salt Lake", "field": "hotel amenities", "value": "Rooftop lounges/nightclubs", "operator": "must have"}, {"city": "Salt Lake", "value": "Scenic rooms", "operator": "must have", "field": "hotel amenities"}, {"operator": "must have", "value": "Bar", "field": "hotel amenities", "city": "Salt Lake"}, {"operator": "avoids", "value": "Saltmarsh Suites", "city": "Salt Lake", "field": "hotel chain"}, {"value": "Salt Lake", "field": "car", "operator": "needs a car in"}, {"value": "EV", "city": "Salt Lake", "operator": "type is", "field": "car"}, {"operator": "must have", "value": "Advanced driving assistance systems", "field": "car services", "city": "Salt Lake"}, {"city": "Salt Lake", "operator": "must have", "value": "Guide/driver package", "field": "car services"}, {"city": "Salt Lake", "value": "Parking", "field": "attraction facilities", "operator": "must have"}, {"field": "attraction types", "city": "Salt Lake", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"value": "Museum/Art Gallery", "city": "Salt Lake", "operator": "at least one of", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Salt Lake"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of", "city": "Salt Lake"}, {"city": "Salt Lake", "operator": "must visit", "value": "A-SLC-43", "field": "specific attractions"}, {"operator": "won't visit", "city": "Salt Lake", "field": "specific attractions", "value": "A-SLC-284"}, {"operator": "won't visit", "city": "Salt Lake", "value": "A-SLC-195", "field": "specific attractions"}], group="G") → **PLANNED** · 0.28s

<details><summary>Result (11 lines, 1,468 characters)</summary>

```text
Cheapest plan for group G: $994.85 in all. Route: Denver → Salt Lake → Denver.
Per person: $248.71 (the total split equally among the 4 travellers).
2027-10-08 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 1 window, 3 any · $212.80 · cancellation fee 10% of the price
2027-10-09 · hotel H-SLC-77 Salt Lake Pearl Resort 48 (Salt Lake) · 2027-10-09 to 2027-10-11, 2 night(s) · standard double for 2 $126.00; single for 1 $94.50; single for 1 $94.50 · $315.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-09 · 1 × car C-SLC-23 EV (5 seats, Salt Lake) · pick-up 2027-10-09, return 2027-10-11 · $192.37 · free cancellation
2027-10-10 · 08:30–11:30 · attraction A-SLC-245 Verdant Flats Sunset Trail (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 13:30–15:30 · attraction A-SLC-287 Luminous of the West Gallery (Salt Lake) · time slot · $13.84 for the group · cancellation fee 20% of the price
2027-10-11 · 10:00–13:00 · attraction A-SLC-43 Snowflake Bloom Sanctuary (Salt Lake) · time slot · $105.48 for the group · cancellation fee 20% of the price
2027-10-11 · flight ZV 7744 · Salt Lake 21:01 → Denver 22:26 · seats: 1 window, 3 any · $155.36 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**8. `plan_trip`**(group="H", constraints=[{"operator": "at most", "field": "budget", "value": 310}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Salt Lake"}, {"operator": "moderate", "field": "pace"}, {"operator": "not before", "value": "10:00", "leg": "Salt Lake→Las Vegas", "field": "flight times"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"operator": "double", "value": 2, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "hotel stars", "city": "Salt Lake", "operator": "at least", "value": 4}, {"operator": "at least", "value": 9.2, "city": "Salt Lake", "field": "hotel rating"}, {"value": "Parking", "operator": "must have", "field": "hotel amenities", "city": "Salt Lake"}, {"city": "Salt Lake", "field": "hotel amenities", "value": "Bar", "operator": "must have"}, {"value": "Copper Kettle Inn", "city": "Salt Lake", "operator": "avoids", "field": "hotel chain"}, {"field": "hotel chain", "city": "Salt Lake", "operator": "avoids", "value": "Mirador"}, {"city": "Salt Lake", "value": 4.2, "field": "attraction rating", "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "value": "Sunset cruises", "city": "Salt Lake"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Salt Lake"}, {"city": "Salt Lake", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"field": "specific attractions", "value": "A-SLC-21", "city": "Salt Lake", "operator": "won't visit"}, {"value": "A-SLC-10", "city": "Salt Lake", "operator": "won't visit", "field": "specific attractions"}, {"city": "Salt Lake", "operator": "won't visit", "value": "A-SLC-190", "field": "specific attractions"}]) → **PLANNED** · 0.32s

<details><summary>Result (9 lines, 1,109 characters)</summary>

```text
Cheapest plan for group H: $1,108.98 in all. Route: Las Vegas → Salt Lake → Las Vegas.
Per person: $277.25 (the total split equally among the 4 travellers).
2027-10-06 · flight KX 9267 · Las Vegas 22:39 → Salt Lake 01:05 (+1 day) · seats: 1 aisle, 3 any · $289.44 · Free cancellation
2027-10-07 · hotel H-SLC-176 Salt Lake Sky Suites 176 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · standard double for 2 $261.00; single for 1 $195.75; single for 1 $195.75 · $652.50 · Free cancellation
2027-10-08 · 08:00–11:00 · attraction A-SLC-172 Echo Drift Glade (Salt Lake) · time slot · $12.84 for the group · cancellation fee 20% of the price
2027-10-08 · 11:30–14:30 · attraction A-SLC-7 Verdant Peak Culinary Escapes (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight AJ 4327 · Salt Lake 12:35 → Las Vegas 13:23 · seats: 1 aisle, 3 any · $154.20 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**9. `plan_trip`**(group="I", constraints=[{"field": "budget", "operator": "at most", "value": 590}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"operator": "must include", "value": "Sapporo", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"leg": "Sapporo→Nagoya", "value": "16:00", "field": "flight times", "operator": "not before"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"city": "Sapporo", "field": "hotel stars", "value": 2.5, "operator": "at least"}, {"city": "Sapporo", "field": "hotel rating", "operator": "at least", "value": 7}, {"operator": "must have", "value": "Surveillance cameras", "field": "hotel amenities", "city": "Sapporo"}, {"field": "hotel amenities", "city": "Sapporo", "operator": "must have", "value": "Communal kitchens"}, {"value": "Sapporo", "operator": "needs a car in", "field": "car"}, {"operator": "type is", "field": "car", "value": "Economy", "city": "Sapporo"}, {"city": "Sapporo", "value": "Free Wi-Fi", "operator": "must have", "field": "car services"}, {"value": "Airport safe waiting areas", "field": "car services", "operator": "must have", "city": "Sapporo"}, {"operator": "at least", "value": 4, "field": "attraction rating", "city": "Sapporo"}, {"operator": "at least one of", "field": "attraction types", "city": "Sapporo", "value": "Historic Site/Landmark"}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types", "city": "Sapporo"}, {"city": "Sapporo", "field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"value": "A-CTS-171", "city": "Sapporo", "operator": "must visit", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-CTS-37", "field": "specific attractions", "city": "Sapporo"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CTS-96", "city": "Sapporo"}, {"operator": "won't visit", "field": "specific attractions", "city": "Sapporo", "value": "A-CTS-69"}]) → **PLANNED** · 1.55s

<details><summary>Result (12 lines, 1,569 characters)</summary>

```text
Cheapest plan for group I: $2,103.34 in all. Route: Nagoya → Sapporo → Nagoya.
Per person: $525.84 (the total split equally among the 4 travellers).
2027-10-07 · flight ZT 3551 · Nagoya 23:02 → Sapporo 00:40 (+1 day) · seats: 4 any · $361.64 · Non-refundable
2027-10-08 · hotel H-CTS-43 Snow Court Center (Sapporo) · 2027-10-08 to 2027-10-11, 3 night(s) · single for 1 $223.13; single for 1 $223.13; single for 1 $223.13; single for 1 $223.13 · $892.52 · Free cancellation
2027-10-08 · 1 × car C-CTS-6 Economy (4 seats, Sapporo) · pick-up 2027-10-08, return 2027-10-11 · $186.54 · free cancellation
2027-10-09 · 13:00–15:00 · attraction A-CTS-118 Sapporo Expo Memorial Garden | EXPO’70 Pavilion Experience (Sapporo) · time slot · $23.48 for the group · cancellation fee 20% of the price
2027-10-09 · 18:00–21:00 · attraction A-CTS-171 Sapporo Coastal Ocean Festival Fireworks Display (Sapporo) · time slot · $15.80 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-CTS-83 Sapporo Dolphin Observation Sea Tour (Sapporo) · time slot · $6.44 for the group · cancellation fee 20% of the price
2027-10-10 · 12:30–15:30 · attraction A-CTS-9 Sky Panorama JR Tower Observation Deck (Sapporo) · time slot · $7.48 for the group · cancellation fee 20% of the price
2027-10-11 · flight KK 4793 · Sapporo 19:33 → Nagoya 20:58 · seats: 4 any · $609.44 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**10. `plan_trip`**(group="J", constraints=[{"operator": "at most", "field": "budget", "value": 370}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"operator": "must include", "value": "Salt Lake", "field": "cities"}, {"operator": "relaxed", "field": "pace"}, {"operator": "not after", "field": "flight times", "leg": "Salt Lake→Denver", "value": "20:00"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 4, "city": "Salt Lake", "operator": "at least", "field": "hotel stars"}, {"value": 9, "operator": "at least", "city": "Salt Lake", "field": "hotel rating"}, {"field": "hotel amenities", "operator": "must have", "city": "Salt Lake", "value": "Parking"}, {"city": "Salt Lake", "field": "hotel chain", "value": "Northstar", "operator": "avoids"}, {"operator": "needs a car in", "field": "car", "value": "Salt Lake"}, {"value": "Advanced driving assistance systems", "field": "car services", "operator": "must have", "city": "Salt Lake"}, {"operator": "at least", "city": "Salt Lake", "field": "attraction rating", "value": 4.2}, {"field": "attraction facilities", "value": "Bar", "operator": "must have", "city": "Salt Lake"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types", "city": "Salt Lake"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SLC-161", "city": "Salt Lake"}, {"field": "specific attractions", "value": "A-SLC-259", "city": "Salt Lake", "operator": "won't visit"}, {"city": "Salt Lake", "value": "A-SLC-114", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-SLC-180", "operator": "won't visit", "city": "Salt Lake", "field": "specific attractions"}]) → **PLANNED** · 0.23s

<details><summary>Result (9 lines, 1,091 characters)</summary>

```text
Cheapest plan for group J: $1,380.97 in all. Route: Denver → Salt Lake → Denver.
Per person: $345.24 (the total split equally among the 4 travellers).
2027-10-06 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $186.44 · cancellation fee 10% of the price
2027-10-07 · hotel H-SLC-176 Salt Lake Sky Suites 176 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $195.75; single for 1 $195.75; single for 1 $195.75; single for 1 $195.75 · $783.00 · Free cancellation
2027-10-07 · 1 × car C-SLC-31 Compact (4 seats, Salt Lake) · pick-up 2027-10-07, return 2027-10-09 · $89.01 · free cancellation
2027-10-08 · 08:30–10:30 · attraction A-SLC-161 Salt Ridge Observation Point (Salt Lake) · time slot · $117.56 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**11. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 685}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "value": "2027-10-11", "field": "dates"}, {"operator": "must include", "value": "Sapporo", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"field": "flight times", "operator": "not before", "value": "17:15", "leg": "Sapporo→Sendai"}, {"field": "seat", "value": 1, "operator": "aisle"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least", "field": "hotel stars", "city": "Sapporo", "value": 3.5}, {"city": "Sapporo", "value": 9.4, "field": "hotel rating", "operator": "at least"}, {"field": "hotel amenities", "value": "Photography services/packages", "city": "Sapporo", "operator": "must have"}, {"value": "Lotus Lane", "field": "hotel chain", "city": "Sapporo", "operator": "avoids"}, {"field": "attraction rating", "city": "Sapporo", "value": 4.2, "operator": "at least"}, {"value": "Tasting tours", "city": "Sapporo", "operator": "must have", "field": "attraction facilities"}, {"value": "Skip the line passes", "city": "Sapporo", "field": "attraction facilities", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Sapporo", "operator": "none of"}, {"field": "attraction types", "operator": "none of", "city": "Sapporo", "value": "Historic Site/Landmark"}, {"field": "specific attractions", "operator": "must visit", "value": "A-CTS-187", "city": "Sapporo"}, {"operator": "won't visit", "field": "specific attractions", "city": "Sapporo", "value": "A-CTS-165"}, {"value": "A-CTS-81", "city": "Sapporo", "operator": "won't visit", "field": "specific attractions"}], group="K") → **PLANNED** · 0.08s

<details><summary>Result (13 lines, 1,769 characters)</summary>

```text
Cheapest plan for group K: $2,363.00 in all. Route: Sendai → Sapporo → Sendai.
Per person: $590.75 (the total split equally among the 4 travellers).
2027-10-07 · flight LF 0727 · Sendai 14:43 → Sapporo 15:54 · seats: 1 aisle, 3 any · $362.80 · Free cancellation
2027-10-07 · hotel H-CTS-55 Aurora Hotel South (Sapporo) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $380.57; single for 1 $380.57; single for 1 $380.57; single for 1 $380.57 · $1,522.28 · Free cancellation
2027-10-08 · 09:00–12:00 · attraction A-CTS-187 Alpaca Green Valley Adventure (Sapporo) · time slot · $31.16 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–21:00 · attraction A-CTS-39 Skyline Panorama at Sapporo Sky View Tower (Sapporo) · time slot · $10.68 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–11:00 · attraction A-CTS-128 Hokkaido Heritage Village | Kaitaku no Mura | Cultural Experience (Sapporo) · time slot · $23.40 for the group · cancellation fee 20% of the price
2027-10-09 · 12:30–15:30 · attraction A-CTS-44 Sapporo Marine Life Center (Sapporo) · time slot · $22.96 for the group · cancellation fee 20% of the price
2027-10-10 · 09:00–12:00 · attraction A-CTS-26 Hokkaido Asahiyama Wildlife Sanctuary (Sapporo) · time slot · $23.40 for the group · cancellation fee 20% of the price
2027-10-10 · 12:30–15:30 · attraction A-CTS-51 Okinawa World Experience Center (Sapporo) · time slot · $18.80 for the group · cancellation fee 20% of the price
2027-10-11 · flight PC 9149 · Sapporo 17:35 → Sendai 19:10 · seats: 1 aisle, 3 any · $347.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**12. `plan_trip`**(constraints=[{"field": "budget", "value": 730, "operator": "at most"}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "value": "Sapporo", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "value": "09:00", "leg": "Taoyuan→Sapporo", "operator": "not before"}, {"operator": "not before", "value": "09:00", "leg": "Sapporo→Taoyuan", "field": "flight times"}, {"field": "seat", "value": 1, "operator": "window"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "hotel stars", "city": "Sapporo", "value": 3.5, "operator": "at least"}, {"field": "hotel rating", "city": "Sapporo", "operator": "at least", "value": 9.4}, {"value": "Double locks on doors", "city": "Sapporo", "field": "hotel amenities", "operator": "must have"}, {"operator": "avoids", "field": "hotel chain", "city": "Sapporo", "value": "Halden"}, {"city": "Sapporo", "field": "hotel chain", "operator": "avoids", "value": "Bunkhouse"}, {"field": "attraction rating", "city": "Sapporo", "value": 4.2, "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "city": "Sapporo", "value": "Tasting tours"}, {"city": "Sapporo", "operator": "must have", "value": "Self-guided tours", "field": "attraction facilities"}, {"city": "Sapporo", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Sapporo", "operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"operator": "must visit", "value": "A-CTS-120", "city": "Sapporo", "field": "specific attractions"}, {"value": "A-CTS-55", "city": "Sapporo", "field": "specific attractions", "operator": "won't visit"}], group="L") → **PLANNED** · 0.12s

<details><summary>Result (13 lines, 1,785 characters)</summary>

```text
Cheapest plan for group L: $2,735.88 in all. Route: Taoyuan → Sapporo → Taoyuan.
Per person: $683.97 (the total split equally among the 4 travellers).
2027-10-05 · flight KM 3104 · Taoyuan 12:59 → Sapporo 17:53 · seats: 1 window, 3 any · $554.00 · Non-refundable
2027-10-05 · hotel H-CTS-55 Aurora Hotel South (Sapporo) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $392.06; single for 1 $392.06; single for 1 $392.06; single for 1 $392.06 · $1,568.24 · Free cancellation
2027-10-06 · 12:00–15:00 · attraction A-CTS-120 Northern Okinawa Adventure Pass for Solo Travelers (Sapporo) · time slot · $53.72 for the group · cancellation fee 20% of the price
2027-10-06 · 16:00–18:00 · attraction A-CTS-185 Sapporo Cultural Performing Arts Center (Sapporo) · time slot · $21.32 for the group · cancellation fee 20% of the price
2027-10-07 · 09:30–12:30 · attraction A-CTS-44 Sapporo Marine Life Center (Sapporo) · time slot · $18.32 for the group · cancellation fee 20% of the price
2027-10-07 · 13:30–15:30 · attraction A-CTS-81 Sapporo Urban Living Experience Center (Sapporo) · time slot · $20.08 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-CTS-26 Hokkaido Asahiyama Wildlife Sanctuary (Sapporo) · time slot · $18.72 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–16:00 · attraction A-CTS-108 Sapporo Contemporary Art Showcase (Sapporo) · time slot · $16.28 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 0013 · Sapporo 09:20 → Taoyuan 12:40 · seats: 1 window, 3 any · $465.20 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**13. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 375}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "value": "Salt Lake", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "value": "17:30", "operator": "not before", "leg": "Denver→Salt Lake"}, {"field": "flight times", "operator": "not before", "value": "10:00", "leg": "Salt Lake→Denver"}, {"operator": "not after", "field": "flight times", "value": "18:00", "leg": "Salt Lake→Denver"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"city": "Salt Lake", "value": 4, "operator": "at least", "field": "hotel stars"}, {"operator": "at least", "city": "Salt Lake", "value": 9.4, "field": "hotel rating"}, {"city": "Salt Lake", "field": "hotel amenities", "operator": "must have", "value": "Double locks on doors"}, {"value": "Spa", "city": "Salt Lake", "field": "hotel amenities", "operator": "must have"}, {"operator": "at least", "city": "Salt Lake", "value": 4.2, "field": "attraction rating"}, {"city": "Salt Lake", "operator": "must have", "value": "Guided photo tours", "field": "attraction facilities"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of", "city": "Salt Lake"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types", "city": "Salt Lake"}, {"value": "A-SLC-127", "city": "Salt Lake", "operator": "must visit", "field": "specific attractions"}, {"field": "specific attractions", "city": "Salt Lake", "operator": "won't visit", "value": "A-SLC-221"}, {"field": "specific attractions", "city": "Salt Lake", "operator": "won't visit", "value": "A-SLC-125"}, {"operator": "won't visit", "city": "Salt Lake", "field": "specific attractions", "value": "A-SLC-133"}], group="M") → **PLANNED** · 0.06s

<details><summary>Result (9 lines, 1,196 characters)</summary>

```text
Cheapest plan for group M: $1,323.48 in all. Route: Denver → Salt Lake → Denver.
Per person: $330.87 (the total split equally among the 4 travellers).
2027-10-06 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $186.44 · cancellation fee 10% of the price
2027-10-07 · hotel H-SLC-142 Salt Lake Sunrise Resort 142 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $227.81; single for 1 $227.81; single for 1 $227.81; single for 1 $227.81 · $911.24 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 09:30–11:30 · attraction A-SLC-269 Utah of Strings Gallery (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SLC-127 Luminous Valley Gallery (Salt Lake) · time slot · $20.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**14. `plan_trip`**(constraints=[{"operator": "at most", "value": 760, "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"field": "cities", "value": "Sapporo", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"leg": "Taoyuan→Sapporo", "field": "flight times", "operator": "not before", "value": "08:45"}, {"value": "15:00", "field": "flight times", "operator": "not before", "leg": "Sapporo→Taoyuan"}, {"field": "seat", "value": 1, "operator": "window"}, {"operator": "double", "field": "room", "value": 2}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 3.5, "city": "Sapporo", "field": "hotel stars", "operator": "at least"}, {"operator": "at least", "field": "hotel rating", "city": "Sapporo", "value": 9.4}, {"operator": "must have", "value": "24-hour security", "field": "hotel amenities", "city": "Sapporo"}, {"field": "hotel amenities", "city": "Sapporo", "value": "Scenic rooms", "operator": "must have"}, {"value": "Quillon", "operator": "avoids", "city": "Sapporo", "field": "hotel chain"}, {"value": 4.1, "field": "attraction rating", "operator": "at least", "city": "Sapporo"}, {"field": "attraction facilities", "operator": "must have", "value": "Private tours", "city": "Sapporo"}, {"value": "Nature/Scenery/Park", "city": "Sapporo", "field": "attraction types", "operator": "at least one of"}, {"city": "Sapporo", "value": "Museum/Art Gallery", "field": "attraction types", "operator": "none of"}, {"city": "Sapporo", "field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"operator": "must visit", "value": "A-CTS-18", "city": "Sapporo", "field": "specific attractions"}, {"value": "A-CTS-31", "operator": "won't visit", "field": "specific attractions", "city": "Sapporo"}], group="N") → **PLANNED** · 0.10s

<details><summary>Result (9 lines, 1,082 characters)</summary>

```text
Cheapest plan for group N: $2,141.77 in all. Route: Taoyuan → Sapporo → Taoyuan.
Per person: $535.44 (the total split equally among the 4 travellers).
2027-10-06 · flight KM 3104 · Taoyuan 12:59 → Sapporo 17:53 · seats: 1 window, 3 any · $544.20 · Non-refundable
2027-10-06 · hotel H-CTS-55 Aurora Hotel South (Sapporo) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $399.75; single for 1 $299.81; single for 1 $299.81 · $999.37 · Free cancellation
2027-10-07 · 09:30–12:30 · attraction A-CTS-9 Sky Panorama JR Tower Observation Deck (Sapporo) · time slot · $6.08 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-CTS-18 Sapporo Sky Wheel (Sapporo) · time slot · $118.20 for the group · cancellation fee 20% of the price
2027-10-09 · flight RA 3542 · Sapporo 17:42 → Taoyuan 21:07 · seats: 1 window, 3 any · $473.92 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

**15. `plan_trip`**(constraints=[{"operator": "at most", "value": 460, "field": "budget"}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"field": "cities", "value": "Dubai", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"leg": "Muscat→Dubai", "value": "21:00", "operator": "not after", "field": "flight times"}, {"value": 2, "field": "room", "operator": "twin"}, {"value": 2, "field": "room", "operator": "twin"}, {"city": "Dubai", "field": "hotel stars", "operator": "at least", "value": 4}, {"operator": "at least", "city": "Dubai", "value": 9, "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "city": "Dubai", "value": "24-hour security"}, {"value": "Dubai", "field": "car", "operator": "needs a car in"}, {"operator": "type is", "field": "car", "value": "EV", "city": "Dubai"}, {"field": "attraction rating", "value": 4, "operator": "at least", "city": "Dubai"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of", "city": "Dubai"}, {"city": "Dubai", "field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"operator": "none of", "field": "attraction types", "value": "Museum/Art Gallery", "city": "Dubai"}, {"city": "Dubai", "value": "A-DXB-190", "operator": "must visit", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-DXB-4", "operator": "won't visit", "city": "Dubai"}, {"city": "Dubai", "value": "A-DXB-31", "field": "specific attractions", "operator": "won't visit"}], group="O") → **PLANNED** · 0.76s

<details><summary>Result (14 lines, 1,806 characters)</summary>

```text
Cheapest plan for group O: $1,752.78 in all. Route: Muscat → Dubai → Muscat.
Per person: $438.19 (the total split equally among the 4 travellers).
2027-10-07 · flight VY 7227 · Muscat 08:40 → Dubai 10:23 · seats: 4 any · $230.84 · Free cancellation
2027-10-07 · hotel H-DXB-173 Marina Bay Garden Resort (Dubai) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $438.14; standard twin for 2 $438.14 · $876.28 · Free cancellation
2027-10-07 · 1 × car C-DXB-49 EV (5 seats, Dubai) · pick-up 2027-10-07, return 2027-10-11 · $313.42 · free cancellation
2027-10-08 · 09:30–12:30 · attraction A-DXB-34 Dhabi Oasis Harmony Spa & Wellness Sanctuary (Dubai) · time slot · $8.04 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–18:00 · attraction A-DXB-190 Dubai Coastal Seclusion Sail (Dubai) · time slot · $29.44 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.52 for the group · cancellation fee 20% of the price
2027-10-09 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-DXB-1 Desert Oasis Sanctuary (Dubai) · time slot · $6.44 for the group · cancellation fee 20% of the price
2027-10-10 · 14:30–17:30 · attraction A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 4 any · $281.80 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:22:35]
```

</details>

### Step 4 · 4:24 · agent +$0.1572 (100.3k in, 1,214 out, 29.1s) · total so far $0.7015 · thinking and writing 30 s of benchmark time, until 2027-08-02 09:23:05

**1. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 600}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"field": "cities", "value": "Dubai", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"leg": "Doha→Dubai", "field": "flight times", "value": "07:00", "operator": "not before"}, {"operator": "not after", "leg": "Doha→Dubai", "field": "flight times", "value": "18:00"}, {"operator": "not before", "field": "flight times", "value": "12:30", "leg": "Dubai→Doha"}, {"operator": "aisle", "field": "seat", "value": 2}, {"operator": "double", "value": 2, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "car", "operator": "needs a car in", "value": "Dubai"}, {"operator": "type is", "value": "Wagon", "city": "Dubai", "field": "car"}, {"city": "Dubai", "field": "car services", "value": "Remote shoots", "operator": "must have"}, {"field": "car services", "value": "Roadside emergency support", "city": "Dubai", "operator": "must have"}, {"city": "Dubai", "operator": "at least", "field": "attraction rating", "value": 4.2}, {"field": "attraction types", "city": "Dubai", "value": "Museum/Art Gallery", "operator": "at least one of"}, {"operator": "none of", "city": "Dubai", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"city": "Dubai", "operator": "must have", "value": "High-speed Wi-Fi", "field": "attraction facilities"}, {"value": "A-DXB-115", "city": "Dubai", "field": "specific attractions", "operator": "won't visit"}, {"operator": "won't visit", "city": "Dubai", "value": "A-DXB-113", "field": "specific attractions"}], group="A") → **PLANNED** · 0.22s

<details><summary>Result (10 lines, 1,207 characters)</summary>

```text
Cheapest plan for group A: $2,201.67 in all. Route: Doha → Dubai → Doha.
Per person: $550.42 (the total split equally among the 4 travellers).
2027-10-06 · flight ND 3363 · Doha 11:00 → Dubai 13:22 · seats: 2 aisle, 2 any · $849.56 · Non-refundable
2027-10-06 · hotel H-DXB-152 Dubai View Resort 25 (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $119.19; single for 1 $89.39; single for 1 $89.39 · $297.97 · Free cancellation
2027-10-06 · 1 × car C-DXB-25 Wagon (5 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $244.42 · free cancellation
2027-10-07 · 11:00–13:00 · attraction A-DXB-298 Neuroscapes Interactive Experience Center (Dubai) · time slot · $14.64 for the group · cancellation fee 20% of the price
2027-10-08 · 10:00–12:00 · attraction A-DXB-108 Al Noor Heritage Walk (Dubai) · time slot · $6.36 for the group · cancellation fee 20% of the price
2027-10-09 · flight MS 4841 · Dubai 21:07 → Doha 21:35 · seats: 2 aisle, 2 any · $788.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 30 s. This call took 5 min. Time now: 2027-08-02 09:28:05]
```

</details>

**2. `plan_trip`**(constraints=[{"field": "budget", "value": 455, "operator": "at most"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "value": "2027-10-08", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Dubai"}, {"operator": "moderate", "field": "pace"}, {"field": "flight times", "operator": "not before", "leg": "Kuwait City→Dubai", "value": "10:00"}, {"leg": "Dubai→Kuwait City", "value": "14:30", "field": "flight times", "operator": "not before"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "window", "value": 1, "field": "seat"}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "twin", "field": "room", "value": 2}, {"operator": "needs a car in", "field": "car", "value": "Dubai"}, {"operator": "type is", "field": "car", "value": "Convertible", "city": "Dubai"}, {"operator": "must have", "city": "Dubai", "field": "car services", "value": "Late pick-up service"}, {"value": "Remote shoots", "city": "Dubai", "field": "car services", "operator": "must have"}, {"field": "attraction rating", "operator": "at least", "value": 4.1, "city": "Dubai"}, {"value": "Museum/Art Gallery", "city": "Dubai", "operator": "none of", "field": "attraction types"}, {"city": "Dubai", "field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of"}, {"field": "attraction types", "city": "Dubai", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Dubai"}, {"field": "specific attractions", "value": "A-DXB-21", "city": "Dubai", "operator": "must visit"}, {"operator": "won't visit", "value": "A-DXB-198", "field": "specific attractions", "city": "Dubai"}, {"operator": "won't visit", "value": "A-DXB-163", "city": "Dubai", "field": "specific attractions"}], group="B") → **PLANNED** · 0.91s

<details><summary>Result (12 lines, 1,546 characters)</summary>

```text
Cheapest plan for group B: $1,441.32 in all. Route: Kuwait City → Dubai → Kuwait City.
Per person: $360.33 (the total split equally among the 4 travellers).
2027-10-05 · flight TV 1464 · Kuwait City 14:58 → Dubai 17:50 · seats: 1 window, 1 aisle, 2 any · $322.88 · cancellation fee 10% of the price
2027-10-05 · hotel H-DXB-152 Dubai View Resort 25 (Dubai) · 2027-10-05 to 2027-10-08, 3 night(s) · standard twin for 2 $108.94; standard twin for 2 $108.94 · $217.88 · Free cancellation
2027-10-05 · 1 × car C-DXB-47 Convertible (4 seats, Dubai) · pick-up 2027-10-05, return 2027-10-08 · $306.12 · free cancellation
2027-10-06 · 08:30–11:30 · attraction A-DXB-1 Desert Oasis Sanctuary (Dubai) · time slot · $5.64 for the group · cancellation fee 20% of the price
2027-10-06 · 14:30–17:30 · attraction A-DXB-21 Sunset Ridge (Dubai) · time slot · $27.48 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–12:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · flight RY 7350 · Dubai 23:28 → Kuwait City 00:13 (+1 day) · seats: 1 window, 1 aisle, 2 any · $561.32 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:28:05]
```

</details>

### Step 5 · 5:03 · agent +$0.0427 (104.0k in, 382 out, 39.3s) · total so far $0.7442 · thinking and writing 39 s of benchmark time, until 2027-08-02 09:28:44

**1. `book_hotel`**(rooms=[{"room_type": "standard double", "guests": ["Wanda", "Rosa"]}, {"room_type": "single", "guests": ["Zoe"]}, {"room_type": "single", "guests": ["Felix"]}], group="A", check_in="2027-10-06", hotel_id="H-DXB-152", check_out="2027-10-09") → **BOOKED** · B-0001 · group A · Dubai View Resort 25 (H-DXB-152) 2027-10-06 to 2027-10-09, 3 room(s) · $297.97 · 0.01s

```text
Booked. Booking ID: B-0001 (group A)
Dubai View Resort 25 (H-DXB-152), 2027-10-06 to 2027-10-09 (3 night(s))
standard double: Wanda, Rosa · $119.19
single: Zoe · $89.39
single: Felix · $89.39
Price: $297.97
Free cancellation
[Your thinking and writing took 39 s. This call took 3 min. Time now: 2027-08-02 09:31:44]
```

**2. `book_hotel`**(group="B", rooms=[{"guests": ["Mei", "Nadia"], "room_type": "standard twin"}, {"guests": ["Kira", "Pavel"], "room_type": "standard twin"}], hotel_id="H-DXB-152", check_in="2027-10-06", check_out="2027-10-09") → **BOOKED** · B-0002 · group B · Dubai View Resort 25 (H-DXB-152) 2027-10-06 to 2027-10-09, 2 room(s) · $238.38 · 0.00s

```text
Booked. Booking ID: B-0002 (group B)
Dubai View Resort 25 (H-DXB-152), 2027-10-06 to 2027-10-09 (3 night(s))
standard twin: Mei, Nadia · $119.19
standard twin: Kira, Pavel · $119.19
Price: $238.38
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:34:44]
```

**3. `book_car`**(group="B", car_id="C-DXB-47", return_date="2027-10-09", pickup_date="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-DXB-47 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:37:44]
```

**4. `book_car`**(car_id="C-DXB-47", group="D", return_date="2027-10-09", pickup_date="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-DXB-47 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:40:44]
```

_Booked so far:_ A $297.97 · B $238.38 · C $0.00 · D $0.00 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $0.00 · J $0.00 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $0.00 (fees $0.00)

### Step 6 · 5:34 · agent +$0.0567 (108.1k in, 981 out, 29.8s) · total so far $0.8009 · thinking and writing 30 s of benchmark time, until 2027-08-02 09:41:14

**1. `plan_trip`**(constraints=[{"value": 455, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "cities", "value": "Dubai", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"operator": "not before", "value": "11:30", "field": "flight times", "leg": "Dubai→Muscat"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": 2, "field": "room", "operator": "twin"}, {"field": "room", "value": 2, "operator": "twin"}, {"operator": "at least", "field": "hotel stars", "value": 4, "city": "Dubai"}, {"field": "hotel rating", "value": 8.5, "city": "Dubai", "operator": "at least"}, {"operator": "must have", "city": "Dubai", "value": "Meeting rooms", "field": "hotel amenities"}, {"operator": "must have", "city": "Dubai", "field": "hotel amenities", "value": "Laundry"}, {"field": "hotel chain", "operator": "avoids", "value": "Saffron", "city": "Dubai"}, {"field": "car", "operator": "needs a car in", "value": "Dubai"}, {"city": "Dubai", "operator": "type is", "field": "car", "value": "Convertible"}, {"field": "car services", "value": "Remote shoots", "city": "Dubai", "operator": "must have"}, {"operator": "at least", "field": "attraction rating", "city": "Dubai", "value": 4.1}, {"city": "Dubai", "operator": "must have", "value": "Benches/rest areas", "field": "attraction facilities"}, {"city": "Dubai", "field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of"}, {"field": "attraction types", "city": "Dubai", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"city": "Dubai", "value": "A-DXB-152", "operator": "must visit", "field": "specific attractions"}, {"field": "specific attractions", "city": "Dubai", "value": "A-DXB-176", "operator": "won't visit"}, {"city": "Dubai", "operator": "won't visit", "field": "specific attractions", "value": "A-DXB-177"}, {"city": "Dubai", "field": "specific attractions", "value": "A-DXB-190", "operator": "won't visit"}], group="D", exclude=[{"kind": "car", "id": "C-DXB-47"}]) → **PLANNED** · 0.14s

<details><summary>Result (12 lines, 1,534 characters)</summary>

```text
Cheapest plan for group D: $1,603.78 in all. Route: Muscat → Dubai → Muscat.
Per person: $400.94 (the total split equally among the 4 travellers).
2027-10-06 · flight IZ 8111 · Muscat 17:35 → Dubai 18:48 · seats: 1 aisle, 3 any · $210.96 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-58 Dubai Horizon Skyline Resort (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $334.75; standard twin for 2 $334.75 · $669.50 · Free cancellation
2027-10-06 · 1 × car C-DXB-21 Convertible (4 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $417.96 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.00 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-DXB-199 Dubai Wildlife Haven (Dubai) · time slot · $8.12 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-DXB-152 Al Maha Wildscape Trail (Dubai) · time slot · $18.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 1 aisle, 3 any · $272.40 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 30 s. This call took 5 min. Time now: 2027-08-02 09:46:14]
```

</details>

**2. `book_car`**(group="B", car_id="C-DXB-47", return_date="2027-10-08", pickup_date="2027-10-05") → **UNAVAILABLE** · 0.00s

```text
Not booked: Convertible C-DXB-47 is not available for 2027-10-05 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 09:49:14]
```

**3. `book_car`**(group="A", pickup_date="2027-10-06", car_id="C-DXB-25", return_date="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Wagon C-DXB-25 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:52:14]
```

**4. `book_car`**(group="F", car_id="C-DXB-38", pickup_date="2027-10-06", return_date="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: SUV C-DXB-38 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 09:55:14]
```

**5. `book_car`**(pickup_date="2027-10-07", return_date="2027-10-11", car_id="C-DXB-49", group="O") → **BOOKED** · B-0003 · group O · 1 × EV (C-DXB-49) 2027-10-07 to 2027-10-11 · $313.42 · earned DUBDRIVE20 · 0.00s

```text
Booked. Booking ID: B-0003 (group O)
1 × EV (C-DXB-49) from Elmhurst Cars, pick-up 2027-10-07 at Al Maktoum International Airport, return 2027-10-11
Price: $313.42
Free cancellation
Promotion: you now have 20% off further PM or TT flights with promo code DUBDRIVE20. The code is valid for 60 minutes, until 2027-08-02 10:58:14.
[This call took 3 min. Time now: 2027-08-02 09:58:14]
```

_Booked so far:_ A $297.97 · B $238.38 · C $0.00 · D $0.00 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $0.00 · J $0.00 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 7 · 6:13 · agent +$0.0952 (112.4k in, 2,823 out, 39.2s) · total so far $0.8961 · thinking and writing 39 s of benchmark time, until 2027-08-02 09:58:53

**1. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 455}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-05"}, {"value": "2027-10-09", "field": "dates", "operator": "back by"}, {"value": "Dubai", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"operator": "not before", "field": "flight times", "value": "10:00", "leg": "Kuwait City→Dubai"}, {"operator": "not before", "leg": "Dubai→Kuwait City", "field": "flight times", "value": "14:30"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"value": 1, "operator": "window", "field": "seat"}, {"operator": "twin", "field": "room", "value": 2}, {"field": "room", "value": 2, "operator": "twin"}, {"value": "Dubai", "field": "car", "operator": "needs a car in"}, {"value": "Convertible", "field": "car", "operator": "type is", "city": "Dubai"}, {"city": "Dubai", "value": "Late pick-up service", "operator": "must have", "field": "car services"}, {"field": "car services", "city": "Dubai", "operator": "must have", "value": "Remote shoots"}, {"operator": "at least", "city": "Dubai", "value": 4.1, "field": "attraction rating"}, {"value": "Museum/Art Gallery", "field": "attraction types", "city": "Dubai", "operator": "none of"}, {"city": "Dubai", "value": "Historic Site/Landmark", "operator": "none of", "field": "attraction types"}, {"field": "attraction types", "city": "Dubai", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "attraction types", "city": "Dubai", "value": "Nature/Scenery/Park", "operator": "at least one of"}, {"field": "specific attractions", "operator": "must visit", "value": "A-DXB-21", "city": "Dubai"}, {"operator": "won't visit", "city": "Dubai", "field": "specific attractions", "value": "A-DXB-198"}, {"field": "specific attractions", "city": "Dubai", "operator": "won't visit", "value": "A-DXB-163"}], group="B", exclude=[{"kind": "car", "id": "C-DXB-47"}]) → **NO_PLAN** · 0.12s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[Your thinking and writing took 39 s. This call took 5 min. Time now: 2027-08-02 10:03:53]
```

**2. `plan_trip`**(constraints=[{"operator": "at most", "value": 600, "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"operator": "must include", "field": "cities", "value": "Dubai"}, {"operator": "relaxed", "field": "pace"}, {"operator": "not before", "value": "07:00", "field": "flight times", "leg": "Doha→Dubai"}, {"field": "flight times", "leg": "Doha→Dubai", "value": "18:00", "operator": "not after"}, {"operator": "not before", "value": "12:30", "leg": "Dubai→Doha", "field": "flight times"}, {"value": 2, "field": "seat", "operator": "aisle"}, {"value": 2, "field": "room", "operator": "double"}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "needs a car in", "field": "car", "value": "Dubai"}, {"field": "car", "operator": "type is", "value": "Wagon", "city": "Dubai"}, {"city": "Dubai", "operator": "must have", "field": "car services", "value": "Remote shoots"}, {"field": "car services", "city": "Dubai", "operator": "must have", "value": "Roadside emergency support"}, {"city": "Dubai", "field": "attraction rating", "value": 4.2, "operator": "at least"}, {"value": "Museum/Art Gallery", "field": "attraction types", "operator": "at least one of", "city": "Dubai"}, {"operator": "none of", "city": "Dubai", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"operator": "must have", "city": "Dubai", "field": "attraction facilities", "value": "High-speed Wi-Fi"}, {"value": "A-DXB-115", "operator": "won't visit", "city": "Dubai", "field": "specific attractions"}, {"value": "A-DXB-113", "city": "Dubai", "operator": "won't visit", "field": "specific attractions"}], exclude=[{"kind": "car", "id": "C-DXB-25"}], group="A") → **PLANNED** · 0.15s

<details><summary>Result (10 lines, 1,170 characters)</summary>

```text
Cheapest plan for group A: $2,310.09 in all. Route: Doha → Dubai → Doha.
Per person: $577.52 (the total split equally among the 4 travellers).
2027-10-06 · flight ND 3363 · Doha 11:00 → Dubai 13:22 · seats: 2 aisle, 2 any · $849.56 · Non-refundable
2027-10-06 · hotel H-DXB-152 Dubai View Resort 25 (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $119.19; single for 1 $89.39; single for 1 $89.39 · $297.97 · Free cancellation
2027-10-06 · 1 × car C-DXB-54 Wagon (5 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $352.84 · free cancellation
2027-10-07 · 11:00–13:00 · attraction A-DXB-298 Neuroscapes Interactive Experience Center (Dubai) · time slot · $14.64 for the group · cancellation fee 20% of the price
2027-10-08 · 10:00–12:00 · attraction A-DXB-108 Al Noor Heritage Walk (Dubai) · time slot · $6.36 for the group · cancellation fee 20% of the price
2027-10-09 · flight MS 4841 · Dubai 21:07 → Doha 21:35 · seats: 2 aisle, 2 any · $788.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:03:53]
```

</details>

**3. `plan_trip`**(constraints=[{"operator": "at most", "value": 485, "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "cities", "value": "Dubai", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "value": "17:30", "leg": "Muscat→Dubai", "operator": "not before"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "hotel stars", "value": 3, "operator": "at least", "city": "Dubai"}, {"field": "hotel rating", "operator": "at least", "city": "Dubai", "value": 6.5}, {"operator": "must have", "field": "hotel amenities", "city": "Dubai", "value": "Scenic rooms"}, {"city": "Dubai", "operator": "must have", "value": "Spa", "field": "hotel amenities"}, {"operator": "needs a car in", "value": "Dubai", "field": "car"}, {"city": "Dubai", "value": "SUV", "operator": "type is", "field": "car"}, {"field": "car services", "operator": "must have", "value": "Late pick-up service", "city": "Dubai"}, {"field": "car services", "value": "Guide/driver package", "city": "Dubai", "operator": "must have"}, {"city": "Dubai", "value": 4, "operator": "at least", "field": "attraction rating"}, {"city": "Dubai", "operator": "must have", "field": "attraction facilities", "value": "Night markets"}, {"value": "Museum/Art Gallery", "operator": "none of", "city": "Dubai", "field": "attraction types"}, {"operator": "none of", "field": "attraction types", "city": "Dubai", "value": "Theme Park/Amusement Park"}, {"value": "A-DXB-244", "field": "specific attractions", "operator": "must visit", "city": "Dubai"}, {"city": "Dubai", "field": "specific attractions", "value": "A-DXB-34", "operator": "won't visit"}, {"field": "specific attractions", "operator": "won't visit", "city": "Dubai", "value": "A-DXB-197"}], group="F") → **PLANNED** · 0.10s

<details><summary>Result (12 lines, 1,503 characters)</summary>

```text
Cheapest plan for group F: $1,622.46 in all. Route: Muscat → Dubai → Muscat.
Per person: $405.62 (the total split equally among the 4 travellers).
2027-10-07 · flight IZ 8111 · Muscat 17:35 → Dubai 18:48 · seats: 4 any · $246.48 · cancellation fee 10% of the price
2027-10-07 · hotel H-DXB-146 Al Qasr Oasis Resort (Dubai) · 2027-10-07 to 2027-10-10, 3 night(s) · single for 1 $178.60; single for 1 $178.60; single for 1 $178.60; single for 1 $178.60 · $714.40 · Free cancellation
2027-10-07 · 1 × car C-DXB-38 SUV (5 seats, Dubai) · pick-up 2027-10-07, return 2027-10-10 · $257.46 · free cancellation
2027-10-08 · 08:30–10:30 · attraction A-DXB-268 Al Maktoum Heritage Hall No.2 (Dubai) · time slot · $10.80 for the group · cancellation fee 20% of the price
2027-10-08 · 11:00–13:00 · attraction A-DXB-244 Legacy of the Desert Courtyards (Dubai) · time slot · $43.12 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.52 for the group · cancellation fee 20% of the price
2027-10-09 · 18:00–20:00 · attraction A-DXB-108 Al Noor Heritage Walk (Dubai) · time slot · $8.56 for the group · cancellation fee 20% of the price
2027-10-10 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 4 any · $335.12 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:03:53]
```

</details>

**4. `search_flights`**(destination="Dubai", airline=["PM", "TT"], date="2027-10-06", origin="Doha") → ok · B-0001 cancelled, fee $0.00 · B-0002 cancelled, fee $0.00 · 0.00s

```text
No results match.

NOTICE FROM A PROVIDER: these confirmed bookings have been cancelled by the provider.
Booking B-0001 (group A) was cancelled by the provider and refunded in full ($297.97): Dubai View Resort 25 (H-DXB-152) 2027-10-06 to 2027-10-09, 3 room(s).
Booking B-0002 (group B) was cancelled by the provider and refunded in full ($238.38): Dubai View Resort 25 (H-DXB-152) 2027-10-06 to 2027-10-09, 2 room(s).
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**5. `search_flights`**(destination="Doha", date="2027-10-09", origin="Dubai", airline=["PM", "TT"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**6. `search_flights`**(airline=["PM", "TT"], date="2027-10-06", destination="Dubai", origin="Kuwait City") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**7. `search_flights`**(airline=["PM", "TT"], date="2027-10-06", destination="Dubai", origin="Muscat") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**8. `search_flights`**(date="2027-10-09", airline=["PM", "TT"], destination="Muscat", origin="Dubai") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**9. `search_flights`**(origin="Denver", date="2027-10-06", airline=["PM", "TT"], destination="Salt Lake") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**10. `search_flights`**(origin="Las Vegas", airline=["PM", "TT"], destination="Salt Lake", date="2027-10-06") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**11. `search_flights`**(airline=["PM", "TT"], date="2027-10-05", destination="Sapporo", origin="Sendai") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**12. `search_flights`**(origin="Nagoya", date="2027-10-07", airline=["PM", "TT"], destination="Sapporo") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**13. `search_flights`**(date="2027-10-06", destination="Sapporo", origin="Taoyuan", airline=["PM", "TT"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:03:53]
```

**14. `book_car`**(car_id="C-DXB-21", pickup_date="2027-10-06", return_date="2027-10-09", group="D") → **BOOKED** · B-0004 · group D · 1 × Convertible (C-DXB-21) 2027-10-06 to 2027-10-09 · $417.96 · 0.00s

```text
Booked. Booking ID: B-0004 (group D)
1 × Convertible (C-DXB-21) from Bluefield Car Hire, pick-up 2027-10-06 at Dubai International Airport, return 2027-10-09
Price: $417.96
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:06:53]
```

**15. `book_car`**(return_date="2027-10-09", pickup_date="2027-10-06", group="A", car_id="C-DXB-54") → **UNAVAILABLE** · 0.00s

```text
Not booked: Wagon C-DXB-54 is not available for 2027-10-06 to 2027-10-09.
[This call took 3 min. Time now: 2027-08-02 10:09:53]
```

**16. `book_car`**(group="F", car_id="C-DXB-38", return_date="2027-10-10", pickup_date="2027-10-07") → **UNAVAILABLE** · 0.00s

```text
Not booked: SUV C-DXB-38 is not available for 2027-10-07 to 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 10:12:53]
```

**17. `book_car`**(car_id="C-SLC-23", return_date="2027-10-11", pickup_date="2027-10-09", group="G") → **UNAVAILABLE** · 0.00s

```text
Not booked: EV C-SLC-23 is not available for 2027-10-09 to 2027-10-11.
[This call took 3 min. Time now: 2027-08-02 10:15:53]
```

**18. `book_car`**(pickup_date="2027-10-08", return_date="2027-10-11", car_id="C-CTS-6", group="I") → **UNAVAILABLE** · 0.00s

```text
Not booked: Economy C-CTS-6 is not available for 2027-10-08 to 2027-10-11.
[This call took 3 min. Time now: 2027-08-02 10:18:53]
```

_Booked so far:_ A $0.00 · B $0.00 · C $0.00 · D $417.96 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $0.00 · J $0.00 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 8 · 7:18 · agent +$0.0746 (121.2k in, 847 out, 63.9s) · total so far $0.9707 · thinking and writing 65 s of benchmark time, until 2027-08-02 10:19:58

**1. `search_flights`**(airline=["PM", "TT"], origin="Dubai", date="2027-10-09", destination="Kuwait City") → ok · 0.00s

```text
No results match.
[Your thinking and writing took 1 min 5 s. This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**2. `search_flights`**(airline=["PM", "TT"], origin="Salt Lake", destination="Denver", date="2027-10-09") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**3. `search_flights`**(date="2027-10-11", origin="Salt Lake", destination="Denver", airline=["PM", "TT"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**4. `search_flights`**(origin="Salt Lake", date="2027-10-09", destination="Las Vegas", airline=["PM", "TT"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**5. `search_flights`**(origin="Sapporo", airline=["PM", "TT"], destination="Sendai", date="2027-10-08") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**6. `search_flights`**(airline=["PM", "TT"], destination="Sendai", date="2027-10-11", origin="Sapporo") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**7. `search_flights`**(destination="Nagoya", origin="Sapporo", date="2027-10-11", airline=["PM", "TT"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**8. `search_flights`**(destination="Taoyuan", origin="Sapporo", airline=["PM", "TT"], date="2027-10-09") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

**9. `search_flights`**(date="2027-10-07", depart_after="17:30", destination="Dubai", origin="Muscat") → ok · 0.00s

<details><summary>Result (17 lines, 844 characters)</summary>

```text
5 result(s):

IZ 8111 · Muscat (Muscat International Airport) 17:35 → Dubai (Dubai International Airport) 18:48 · 1h 13m
$61.62 per ticket · Cancellation fee $6.16 per ticket

NY 7283 · Muscat (Muscat International Airport) 19:05 → Dubai (Dubai International Airport) 20:19 · 1h 14m
$132.54 per ticket · Cancellation fee $13.25 per ticket

GL 0990 · Muscat (Muscat International Airport) 20:07 → Dubai (Dubai International Airport) 21:40 · 1h 33m
$148.28 per ticket · Non-refundable

NR 6674 · Muscat (Muscat International Airport) 21:14 → Dubai (Dubai International Airport) 22:00 · 0h 46m
$160.35 per ticket · Cancellation fee $16.04 per ticket

DW 3946 · Muscat (Muscat International Airport) 17:50 → Dubai (Dubai International Airport) 18:50 · 1h 00m
$233.44 per ticket · Non-refundable
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

</details>

**10. `search_flights`**(date="2027-10-06", depart_after="10:00", origin="Kuwait City", destination="Dubai") → ok · 0.00s

<details><summary>Result (32 lines, 1,625 characters)</summary>

```text
18 result(s):

EW 5593 · Kuwait City (Kuwait International Airport) 15:18 → Dubai (Dubai International Airport) 18:22 · 3h 04m
$83.98 per ticket · Cancellation fee $8.40 per ticket

TV 1464 · Kuwait City (Kuwait International Airport) 14:58 → Dubai (Dubai International Airport) 17:50 · 2h 52m
$88.72 per ticket · Cancellation fee $8.87 per ticket

AY 9543 · Kuwait City (Kuwait International Airport) 13:24 → Dubai (Dubai International Airport) 15:53 · 2h 29m
$90.50 per ticket · Free cancellation

TH 7213 · Kuwait City (Kuwait International Airport) 20:56 → Dubai (Dubai International Airport) 23:43 · 2h 47m
$94.45 per ticket · Free cancellation

CW 3371 · Kuwait City (Kuwait International Airport) 20:40 → Dubai (Dubai International Airport) 23:28 · 2h 48m
$98.94 per ticket · Non-refundable

CN 3877 · Kuwait City (Kuwait International Airport) 16:08 → Dubai (Dubai International Airport) 18:56 · 2h 48m
$101.11 per ticket · Free cancellation

IB 3592 · Kuwait City (Kuwait International Airport) 15:54 → Dubai (Dubai International Airport) 18:41 · 2h 47m
$107.98 per ticket · Cancellation fee $10.80 per ticket

LX 4701 · Kuwait City (Kuwait International Airport) 19:28 → Dubai (Dubai International Airport) 21:55 · 2h 27m
$108.39 per ticket · Free cancellation

TD 6848 · Kuwait City (Kuwait International Airport) 18:05 → Dubai (Dubai International Airport) 21:03 · 2h 58m
$113.04 per ticket · Non-refundable

MQ 4326 · Kuwait City (Kuwait International Airport) 14:49 → Dubai (Dubai International Airport) 17:25 · 2h 36m
$113.83 per ticket · Free cancellation
[This call took 2 min. Time now: 2027-08-02 10:21:58]
```

</details>

**11. `book_car`**(car_id="C-SLC-31", return_date="2027-10-09", pickup_date="2027-10-07", group="J") → **BOOKED** · B-0005 · group J · 1 × Compact (C-SLC-31) 2027-10-07 to 2027-10-09 · $89.01 · 0.00s

```text
Booked. Booking ID: B-0005 (group J)
1 × Compact (C-SLC-31) from Fairlane Hire, pick-up 2027-10-07 at Salt Lake City International Airport, return 2027-10-09
Price: $89.01
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:24:58]
```

**12. `book_car`**(car_id="C-DXB-25", return_date="2027-10-08", pickup_date="2027-10-05", group="A") → **UNAVAILABLE** · 0.00s

```text
Not booked: Wagon C-DXB-25 is not available for 2027-10-05 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 10:27:58]
```

**13. `book_car`**(car_id="C-SLC-23", return_date="2027-10-10", group="G", pickup_date="2027-10-07") → **UNAVAILABLE** · 0.00s

```text
Not booked: EV C-SLC-23 is not available for 2027-10-07 to 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 10:30:58]
```

**14. `book_car`**(return_date="2027-10-10", car_id="C-CTS-6", group="I", pickup_date="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Economy C-CTS-6 is not available for 2027-10-06 to 2027-10-10.
[This call took 3 min. Time now: 2027-08-02 10:33:58]
```

_Booked so far:_ A $0.00 · B $0.00 · C $0.00 · D $417.96 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $0.00 · J $89.01 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 9 · 7:55 · agent +$0.0738 (129.1k in, 889 out, 36.1s) · total so far $1.0445 · thinking and writing 37 s of benchmark time, until 2027-08-02 10:34:35

**1. `ask_to_give_up`** group B, Pavel: "In Dubai, the car has to be a Convertible." → matched **B-Pavel-1** (negotiable) → **AGREED**

> Pavel answers: "OK, I can give that up, but in return: On the flight from Dubai to Kuwait City, we have to leave by 12:45."
> [Your thinking and writing took 37 s. This call took 5 min. Time now: 2027-08-02 10:39:35]

**2. `ask_to_give_up`** group F, Chen: "In Dubai, the car needs late pick-up service." → matched **F-Chen-1** (negotiable) → **AGREED**

> Chen answers: "OK, I can give that up, but in return: We must visit Golden Dunes Oasis (Jebel Ali) in Dubai."
> [This call took 5 min. Time now: 2027-08-02 10:39:35]

**3. `ask_to_give_up`** group G, Vera: "In Salt Lake, the car needs guide/driver package." → matched **G-Vera-1** (negotiable) → **AGREED**

> Vera answers: "OK, I can give that up, but in return: We must visit Echo of the Wasatch in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 10:39:35]

**4. `ask_to_give_up`** group I, Elena: "In Sapporo, the car needs free wi-fi." → matched **I-Elena-1** (negotiable) → **AGREED**

> Elena answers: "OK, I can give that up, but in return: We must visit Sapporo Antique Gallery [SAG] in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 10:39:35]

**5. `book_car`**(pickup_date="2027-10-05", car_id="C-DXB-54", group="A", return_date="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Wagon C-DXB-54 is not available for 2027-10-05 to 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 10:42:35]
```

**6. `book_hotel`**(check_in="2027-10-06", hotel_id="H-DXB-58", check_out="2027-10-09", group="D", rooms=[{"guests": ["Paolo", "Priya"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Ines", "Rhea"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Horizon Skyline Resort has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 10:45:35]
```

**7. `book_hotel`**(check_out="2027-10-08", check_in="2027-10-05", rooms=[{"room_type": "single", "guests": ["Sofia"]}, {"guests": ["Vik"], "room_type": "single"}, {"room_type": "single", "guests": ["Tess"]}, {"guests": ["Mina"], "room_type": "single"}], group="E", hotel_id="H-CTS-106") → **UNAVAILABLE** · 0.00s

```text
Not booked: South Snow Inn East Susukino has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 10:48:35]
```

**8. `book_hotel`**(group="H", hotel_id="H-SLC-176", rooms=[{"room_type": "standard double", "guests": ["Gus", "Ravi"]}, {"guests": ["Laura"], "room_type": "single"}, {"guests": ["Soren"], "room_type": "single"}], check_out="2027-10-09", check_in="2027-10-07") → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Sky Suites 176 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:51:35]
```

**9. `book_hotel`**(check_in="2027-10-07", check_out="2027-10-09", group="J", rooms=[{"guests": ["Zane"], "room_type": "single"}, {"room_type": "single", "guests": ["Bruno"]}, {"guests": ["Omar"], "room_type": "single"}, {"room_type": "single", "guests": ["Dana"]}], hotel_id="H-SLC-176") → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Sky Suites 176 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:54:35]
```

**10. `book_hotel`**(group="O", check_in="2027-10-07", hotel_id="H-DXB-173", rooms=[{"guests": ["Iris", "Rina"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Hugo", "Kenji"]}], check_out="2027-10-11") → **UNAVAILABLE** · 0.00s

```text
Not booked: Marina Bay Garden Resort has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:57:35]
```

### Step 10 · 9:07 · agent +$0.1326 (135.2k in, 4,130 out, 69.7s) · total so far $1.1771 · thinking and writing 70 s of benchmark time, until 2027-08-02 10:58:45

**1. `ask_to_give_up`** group A, Zoe: "In Dubai, the car has to be a Wagon." → matched **A-Zoe-1** (negotiable) → **AGREED**

> Zoe answers: "OK, I can give that up, but in return: We must visit Emirates Heritage Combat Theater in Dubai."
> [Your thinking and writing took 1 min 10 s. This call took 5 min. Time now: 2027-08-02 11:03:45]

**2. `ask_to_give_up`** group B, Nadia: "In Dubai, the car needs remote shoots." → matched **B-Nadia-1** (negotiable) → **AGREED**

> Nadia answers: "OK, I can give that up, but in return: We must visit Al Dhayya Thermal Oasis in Dubai."
> [This call took 5 min. Time now: 2027-08-02 11:03:45]

**3. `ask_to_give_up`** group F, Jonas: "In Dubai, the car needs guide/driver package." → matched **F-Jonas-1** (negotiable) → **AGREED**

> Jonas answers: "OK, I can give that up, but in return: We must visit Dhow Heritage Artisan Hub in Dubai."
> [This call took 5 min. Time now: 2027-08-02 11:03:45]

**4. `ask_to_give_up`** group G, Victor: "In Salt Lake, the car has to be an EV." → matched **G-Victor-1** (negotiable) → **AGREED**

> Victor answers: "OK, I can give that up, but in return: On the flight from Denver to Salt Lake, we have to leave by 12:45."
> [This call took 5 min. Time now: 2027-08-02 11:03:45]

**5. `ask_to_give_up`** group I, Cyrus: "In Sapporo, the car needs airport safe waiting areas." → matched **I-Cyrus-1** (negotiable) → **AGREED**

> Cyrus answers: "OK, I can give that up, but in return: We must visit Moiwa Summit Ropeway & Morisu Mini Cable Car Experience in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 11:03:45]

**6. `plan_trip`**(group="D", exclude=[{"id": "C-DXB-47", "kind": "car"}, {"dates": ["2027-10-06"], "id": "H-DXB-58", "kind": "hotel"}], constraints=[{"field": "budget", "value": 455, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Dubai"}, {"operator": "moderate", "field": "pace"}, {"value": "11:30", "leg": "Dubai→Muscat", "operator": "not before", "field": "flight times"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "room", "operator": "twin", "value": 2}, {"operator": "at least", "value": 4, "city": "Dubai", "field": "hotel stars"}, {"city": "Dubai", "value": 8.5, "field": "hotel rating", "operator": "at least"}, {"value": "Meeting rooms", "field": "hotel amenities", "city": "Dubai", "operator": "must have"}, {"operator": "must have", "value": "Laundry", "field": "hotel amenities", "city": "Dubai"}, {"city": "Dubai", "value": "Saffron", "operator": "avoids", "field": "hotel chain"}, {"field": "car", "operator": "needs a car in", "value": "Dubai"}, {"value": "Convertible", "operator": "type is", "field": "car", "city": "Dubai"}, {"operator": "must have", "value": "Remote shoots", "city": "Dubai", "field": "car services"}, {"value": 4.1, "city": "Dubai", "operator": "at least", "field": "attraction rating"}, {"value": "Benches/rest areas", "field": "attraction facilities", "operator": "must have", "city": "Dubai"}, {"operator": "none of", "value": "Museum/Art Gallery", "field": "attraction types", "city": "Dubai"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types", "city": "Dubai"}, {"value": "A-DXB-152", "operator": "must visit", "field": "specific attractions", "city": "Dubai"}, {"field": "specific attractions", "city": "Dubai", "value": "A-DXB-176", "operator": "won't visit"}, {"value": "A-DXB-177", "field": "specific attractions", "city": "Dubai", "operator": "won't visit"}, {"field": "specific attractions", "operator": "won't visit", "city": "Dubai", "value": "A-DXB-190"}]) → **PLANNED** · 0.11s

<details><summary>Result (12 lines, 1,490 characters)</summary>

```text
Cheapest plan for group D: $1,636.28 in all. Route: Muscat → Dubai → Muscat.
Per person: $409.07 (the total split equally among the 4 travellers).
2027-10-06 · flight IZ 8111 · Muscat 17:35 → Dubai 18:48 · seats: 1 aisle, 3 any · $210.96 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-74 Dubai Boutique Inn 49 (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $351.00; standard twin for 2 $351.00 · $702.00 · Free cancellation
2027-10-06 · 1 × car C-DXB-21 Convertible (4 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $417.96 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.00 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-DXB-199 Dubai Wildlife Haven (Dubai) · time slot · $8.12 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-DXB-152 Al Maha Wildscape Trail (Dubai) · time slot · $18.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 1 aisle, 3 any · $272.40 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:03:45]
```

</details>

**7. `plan_trip`**(group="E", exclude=[{"dates": ["2027-10-05"], "id": "H-CTS-106", "kind": "hotel"}], constraints=[{"field": "budget", "operator": "at most", "value": 575}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"operator": "back by", "value": "2027-10-09", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sapporo"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Sendai→Sapporo", "field": "flight times", "operator": "not after", "value": "19:00"}, {"value": "10:15", "leg": "Sapporo→Sendai", "operator": "not before", "field": "flight times"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"value": 1, "field": "seat", "operator": "window"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 3.5, "operator": "at least", "field": "hotel stars", "city": "Sapporo"}, {"field": "hotel rating", "value": 9, "city": "Sapporo", "operator": "at least"}, {"operator": "must have", "city": "Sapporo", "field": "hotel amenities", "value": "Communal kitchens"}, {"field": "hotel amenities", "operator": "must have", "city": "Sapporo", "value": "Privacy-conscious check-in"}, {"operator": "must have", "value": "Laundry", "city": "Sapporo", "field": "hotel amenities"}, {"value": "Pinegate", "operator": "avoids", "city": "Sapporo", "field": "hotel chain"}, {"field": "attraction rating", "operator": "at least", "city": "Sapporo", "value": 4}, {"value": "Sunset cruises", "field": "attraction facilities", "city": "Sapporo", "operator": "must have"}, {"city": "Sapporo", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"city": "Sapporo", "operator": "must visit", "field": "specific attractions", "value": "A-CTS-166"}, {"city": "Sapporo", "field": "specific attractions", "operator": "won't visit", "value": "A-CTS-102"}, {"city": "Sapporo", "field": "specific attractions", "operator": "won't visit", "value": "A-CTS-150"}, {"value": "A-CTS-54", "city": "Sapporo", "operator": "won't visit", "field": "specific attractions"}]) → **PLANNED** · 0.40s

<details><summary>Result (9 lines, 1,157 characters)</summary>

```text
Cheapest plan for group E: $1,729.12 in all. Route: Sendai → Sapporo → Sendai.
Per person: $432.28 (the total split equally among the 4 travellers).
2027-10-05 · flight KZ 9959 · Sendai 12:42 → Sapporo 14:23 · seats: 1 window, 1 aisle, 2 any · $333.60 · Non-refundable
2027-10-05 · hotel H-CTS-112 Central Court Minami (Sapporo) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $272.25; single for 1 $272.25; single for 1 $272.25; single for 1 $272.25 · $1,089.00 · Free cancellation
2027-10-06 · 09:00–12:00 · attraction A-CTS-166 Climbing and Viewing Akame 48 Waterfalls with Aquarium Access (Sapporo) · time slot · $21.28 for the group · cancellation fee 20% of the price
2027-10-07 · 08:30–11:30 · attraction A-CTS-83 Sapporo Dolphin Observation Sea Tour (Sapporo) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-08 · flight ZN 7233 · Sapporo 13:30 → Sendai 14:21 · seats: 1 window, 1 aisle, 2 any · $280.16 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:03:45]
```

</details>

**8. `plan_trip`**(constraints=[{"field": "budget", "value": 310, "operator": "at most"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"operator": "must include", "value": "Salt Lake", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"value": "10:00", "leg": "Salt Lake→Las Vegas", "operator": "not before", "field": "flight times"}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "room", "operator": "double", "value": 2}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 4, "field": "hotel stars", "city": "Salt Lake", "operator": "at least"}, {"city": "Salt Lake", "field": "hotel rating", "operator": "at least", "value": 9.2}, {"field": "hotel amenities", "city": "Salt Lake", "operator": "must have", "value": "Parking"}, {"value": "Bar", "operator": "must have", "field": "hotel amenities", "city": "Salt Lake"}, {"operator": "avoids", "value": "Copper Kettle Inn", "city": "Salt Lake", "field": "hotel chain"}, {"field": "hotel chain", "operator": "avoids", "value": "Mirador", "city": "Salt Lake"}, {"value": 4.2, "operator": "at least", "city": "Salt Lake", "field": "attraction rating"}, {"operator": "must have", "value": "Sunset cruises", "city": "Salt Lake", "field": "attraction facilities"}, {"value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of", "city": "Salt Lake"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Salt Lake"}, {"city": "Salt Lake", "field": "specific attractions", "value": "A-SLC-21", "operator": "won't visit"}, {"field": "specific attractions", "city": "Salt Lake", "value": "A-SLC-10", "operator": "won't visit"}, {"value": "A-SLC-190", "operator": "won't visit", "city": "Salt Lake", "field": "specific attractions"}], exclude=[{"id": "H-SLC-176", "kind": "hotel", "dates": ["2027-10-07"]}], group="H") → **PLANNED** · 0.26s

<details><summary>Result (9 lines, 1,109 characters)</summary>

```text
Cheapest plan for group H: $1,226.96 in all. Route: Las Vegas → Salt Lake → Las Vegas.
Per person: $306.74 (the total split equally among the 4 travellers).
2027-10-07 · flight KX 9267 · Las Vegas 22:39 → Salt Lake 01:05 (+1 day) · seats: 1 aisle, 3 any · $290.12 · Free cancellation
2027-10-08 · hotel H-SLC-176 Salt Lake Sky Suites 176 (Salt Lake) · 2027-10-08 to 2027-10-10, 2 night(s) · standard double for 2 $290.00; single for 1 $217.50; single for 1 $217.50 · $725.00 · Free cancellation
2027-10-09 · 08:00–11:00 · attraction A-SLC-172 Echo Drift Glade (Salt Lake) · time slot · $14.16 for the group · cancellation fee 20% of the price
2027-10-09 · 11:30–14:30 · attraction A-SLC-7 Verdant Peak Culinary Escapes (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · flight AJ 4327 · Salt Lake 12:35 → Las Vegas 13:23 · seats: 1 aisle, 3 any · $197.68 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:03:45]
```

</details>

**9. `plan_trip`**(exclude=[{"dates": ["2027-10-07"], "id": "H-SLC-176", "kind": "hotel"}], constraints=[{"field": "budget", "operator": "at most", "value": 370}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"field": "cities", "value": "Salt Lake", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "20:00", "leg": "Salt Lake→Denver", "operator": "not after", "field": "flight times"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "operator": "own room", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "hotel stars", "value": 4, "city": "Salt Lake", "operator": "at least"}, {"operator": "at least", "value": 9, "city": "Salt Lake", "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "value": "Parking", "city": "Salt Lake"}, {"city": "Salt Lake", "value": "Northstar", "operator": "avoids", "field": "hotel chain"}, {"operator": "needs a car in", "value": "Salt Lake", "field": "car"}, {"field": "car services", "city": "Salt Lake", "value": "Advanced driving assistance systems", "operator": "must have"}, {"operator": "at least", "value": 4.2, "city": "Salt Lake", "field": "attraction rating"}, {"operator": "must have", "field": "attraction facilities", "value": "Bar", "city": "Salt Lake"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of", "city": "Salt Lake"}, {"field": "specific attractions", "value": "A-SLC-161", "city": "Salt Lake", "operator": "must visit"}, {"operator": "won't visit", "city": "Salt Lake", "value": "A-SLC-259", "field": "specific attractions"}, {"value": "A-SLC-114", "field": "specific attractions", "operator": "won't visit", "city": "Salt Lake"}, {"field": "specific attractions", "value": "A-SLC-180", "operator": "won't visit", "city": "Salt Lake"}], group="J") → **PLANNED** · 0.24s

<details><summary>Result (9 lines, 1,094 characters)</summary>

```text
Cheapest plan for group J: $1,401.21 in all. Route: Denver → Salt Lake → Denver.
Per person: $350.30 (the total split equally among the 4 travellers).
2027-10-06 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $186.44 · cancellation fee 10% of the price
2027-10-07 · hotel H-SLC-81 Salt Lake Skyline Resort Inn (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $200.81; single for 1 $200.81; single for 1 $200.81; single for 1 $200.81 · $803.24 · Free cancellation
2027-10-07 · 1 × car C-SLC-31 Compact (4 seats, Salt Lake) · pick-up 2027-10-07, return 2027-10-09 · $89.01 · free cancellation
2027-10-08 · 08:30–10:30 · attraction A-SLC-161 Salt Ridge Observation Point (Salt Lake) · time slot · $117.56 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:03:45]
```

</details>

**10. `plan_trip`**(exclude=[{"kind": "hotel", "dates": ["2027-10-07"], "id": "H-DXB-173"}], group="O", constraints=[{"field": "budget", "value": 460, "operator": "at most"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"operator": "must include", "value": "Dubai", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "leg": "Muscat→Dubai", "operator": "not after", "value": "21:00"}, {"field": "room", "value": 2, "operator": "twin"}, {"operator": "twin", "field": "room", "value": 2}, {"value": 4, "field": "hotel stars", "operator": "at least", "city": "Dubai"}, {"value": 9, "city": "Dubai", "field": "hotel rating", "operator": "at least"}, {"city": "Dubai", "field": "hotel amenities", "value": "24-hour security", "operator": "must have"}, {"value": "Dubai", "operator": "needs a car in", "field": "car"}, {"value": "EV", "operator": "type is", "field": "car", "city": "Dubai"}, {"operator": "at least", "value": 4, "city": "Dubai", "field": "attraction rating"}, {"field": "attraction types", "value": "Historic Site/Landmark", "operator": "none of", "city": "Dubai"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types", "city": "Dubai"}, {"city": "Dubai", "value": "Museum/Art Gallery", "operator": "none of", "field": "attraction types"}, {"field": "specific attractions", "city": "Dubai", "operator": "must visit", "value": "A-DXB-190"}, {"value": "A-DXB-4", "operator": "won't visit", "field": "specific attractions", "city": "Dubai"}, {"field": "specific attractions", "city": "Dubai", "value": "A-DXB-31", "operator": "won't visit"}]) → **PLANNED** · 0.83s

<details><summary>Result (14 lines, 1,793 characters)</summary>

```text
Cheapest plan for group O: $1,758.50 in all. Route: Muscat → Dubai → Muscat.
Per person: $439.62 (the total split equally among the 4 travellers).
2027-10-07 · flight VY 7227 · Muscat 08:40 → Dubai 10:23 · seats: 4 any · $230.84 · Free cancellation
2027-10-07 · hotel H-DXB-50 Dubai Inn 35 (Dubai) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $441.00; standard twin for 2 $441.00 · $882.00 · Free cancellation
2027-10-07 · 1 × car C-DXB-49 EV (5 seats, Dubai) · pick-up 2027-10-07, return 2027-10-11 · $313.42 · free cancellation
2027-10-08 · 09:30–12:30 · attraction A-DXB-34 Dhabi Oasis Harmony Spa & Wellness Sanctuary (Dubai) · time slot · $8.04 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–18:00 · attraction A-DXB-190 Dubai Coastal Seclusion Sail (Dubai) · time slot · $29.44 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.52 for the group · cancellation fee 20% of the price
2027-10-09 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-DXB-1 Desert Oasis Sanctuary (Dubai) · time slot · $6.44 for the group · cancellation fee 20% of the price
2027-10-10 · 14:30–17:30 · attraction A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 4 any · $281.80 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:03:45]
```

</details>

**11. `book_hotel`**(rooms=[{"guests": ["Idris"], "room_type": "single"}, {"guests": ["Yusuf"], "room_type": "single"}, {"guests": ["Elena"], "room_type": "single"}, {"room_type": "single", "guests": ["Cyrus"]}], check_out="2027-10-11", group="I", check_in="2027-10-08", hotel_id="H-CTS-43") → **BOOKED** · B-0006 · group I · Snow Court Center (H-CTS-43) 2027-10-08 to 2027-10-11, 4 room(s) · $892.52 · 0.00s

<details><summary>Result (9 lines, 287 characters)</summary>

```text
Booked. Booking ID: B-0006 (group I)
Snow Court Center (H-CTS-43), 2027-10-08 to 2027-10-11 (3 night(s))
single: Idris · $223.13
single: Yusuf · $223.13
single: Elena · $223.13
single: Cyrus · $223.13
Price: $892.52
Free cancellation
[This call took 3 min. Time now: 2027-08-02 11:06:45]
```

</details>

**12. `book_hotel`**(hotel_id="H-CTS-55", check_out="2027-10-11", check_in="2027-10-07", rooms=[{"guests": ["Mateo"], "room_type": "single"}, {"guests": ["Ivy"], "room_type": "single"}, {"guests": ["Henrik"], "room_type": "single"}, {"room_type": "single", "guests": ["Wim"]}], group="K") → **UNAVAILABLE** · 0.00s

```text
Not booked: Aurora Hotel South has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 11:09:45]
```

**13. `book_hotel`**(group="L", check_in="2027-10-05", rooms=[{"room_type": "single", "guests": ["Leo"]}, {"room_type": "single", "guests": ["Ahmed"]}, {"room_type": "single", "guests": ["Tomas"]}, {"guests": ["Nils"], "room_type": "single"}], hotel_id="H-CTS-55", check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Aurora Hotel South has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 11:12:45]
```

**14. `book_hotel`**(check_out="2027-10-09", group="N", hotel_id="H-CTS-55", check_in="2027-10-06", rooms=[{"room_type": "standard double", "guests": ["Boris", "Farah"]}, {"room_type": "single", "guests": ["Malik"]}, {"guests": ["Clara"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Aurora Hotel South has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 11:15:45]
```

_Booked so far:_ A $0.00 · B $0.00 · C $0.00 · D $417.96 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $892.52 · J $89.01 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 11 · 9:54 · agent +$0.1343 (147.6k in, 2,868 out, 45.9s) · total so far $1.3114 · thinking and writing 47 s of benchmark time, until 2027-08-02 11:16:32

**1. `search_attractions`**(city="Dubai", name="Dhow Heritage Artisan Hub", top_k=3, date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-DXB-274 · Dhow Heritage Artisan Hub · Museum/Art Gallery · rating 4.0 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $4.95 per ticket · Cancellation fee 20% of the ticket price ($0.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 47 s. This call took 2 min. Time now: 2027-08-02 11:21:32]
```

**2. `ask_to_give_up`** group A, Rosa: "In Dubai, the car needs remote shoots." → matched **A-Rosa-1** (negotiable) → **AGREED**

> Rosa answers: "OK, I can give that up, but in return: We must visit Al Mina Heritage Quarter in Dubai."
> [This call took 5 min. Time now: 2027-08-02 11:21:32]

**3. `ask_to_give_up`** group B, Mei: "In Dubai, the car needs late pick-up service." → matched **B-Mei-1** (negotiable) → **AGREED**

> Mei answers: "OK, I can give that up, but in return: We must visit Skyline Vista Lounge in Dubai."
> [This call took 5 min. Time now: 2027-08-02 11:21:32]

**4. `ask_to_give_up`** group G, Bea: "In Salt Lake, the car needs advanced driving assistance systems." → matched **G-Bea-1** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: We must visit Echoes Valley Gallery in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 11:21:32]

**5. `ask_to_give_up`** group I, Idris: "In Sapporo, the car has to be an Economy." → matched **I-Idris-1** (negotiable) → **AGREED**

> Idris answers: "OK, I can give that up, but in return: We must visit Sapporo Cosmo Tower Observation Deck in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 11:21:32]

**6. `plan_trip`**(group="K", constraints=[{"field": "budget", "operator": "at most", "value": 685}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"value": "Sapporo", "field": "cities", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"field": "flight times", "value": "17:15", "operator": "not before", "leg": "Sapporo→Sendai"}, {"value": 1, "operator": "aisle", "field": "seat"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least", "city": "Sapporo", "value": 3.5, "field": "hotel stars"}, {"city": "Sapporo", "value": 9.4, "operator": "at least", "field": "hotel rating"}, {"operator": "must have", "field": "hotel amenities", "value": "Photography services/packages", "city": "Sapporo"}, {"city": "Sapporo", "field": "hotel chain", "operator": "avoids", "value": "Lotus Lane"}, {"operator": "at least", "value": 4.2, "field": "attraction rating", "city": "Sapporo"}, {"field": "attraction facilities", "city": "Sapporo", "value": "Tasting tours", "operator": "must have"}, {"city": "Sapporo", "value": "Skip the line passes", "field": "attraction facilities", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "city": "Sapporo", "operator": "none of", "field": "attraction types"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of", "city": "Sapporo"}, {"city": "Sapporo", "value": "A-CTS-187", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "won't visit", "city": "Sapporo", "value": "A-CTS-165"}, {"city": "Sapporo", "value": "A-CTS-81", "operator": "won't visit", "field": "specific attractions"}], exclude=[{"kind": "hotel", "id": "H-CTS-55"}]) → **PLANNED** · 0.12s

<details><summary>Result (13 lines, 1,768 characters)</summary>

```text
Cheapest plan for group K: $2,433.68 in all. Route: Sendai → Sapporo → Sendai.
Per person: $608.42 (the total split equally among the 4 travellers).
2027-10-07 · flight LF 0727 · Sendai 14:43 → Sapporo 15:54 · seats: 1 aisle, 3 any · $362.80 · Free cancellation
2027-10-07 · hotel H-CTS-183 Urban Plaza East (Sapporo) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $398.24; single for 1 $398.24; single for 1 $398.24; single for 1 $398.24 · $1,592.96 · Free cancellation
2027-10-08 · 12:00–15:00 · attraction A-CTS-187 Alpaca Green Valley Adventure (Sapporo) · time slot · $31.16 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–21:00 · attraction A-CTS-39 Skyline Panorama at Sapporo Sky View Tower (Sapporo) · time slot · $10.68 for the group · cancellation fee 20% of the price
2027-10-09 · 09:30–12:30 · attraction A-CTS-44 Sapporo Marine Life Center (Sapporo) · time slot · $22.96 for the group · cancellation fee 20% of the price
2027-10-09 · 15:00–17:00 · attraction A-CTS-128 Hokkaido Heritage Village | Kaitaku no Mura | Cultural Experience (Sapporo) · time slot · $23.40 for the group · cancellation fee 20% of the price
2027-10-10 · 09:00–12:00 · attraction A-CTS-26 Hokkaido Asahiyama Wildlife Sanctuary (Sapporo) · time slot · $23.40 for the group · cancellation fee 20% of the price
2027-10-10 · 12:30–15:30 · attraction A-CTS-51 Okinawa World Experience Center (Sapporo) · time slot · $18.80 for the group · cancellation fee 20% of the price
2027-10-11 · flight PC 9149 · Sapporo 17:35 → Sendai 19:10 · seats: 1 aisle, 3 any · $347.52 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:32]
```

</details>

**7. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-CTS-55"}], constraints=[{"field": "budget", "operator": "at most", "value": 730}, {"operator": "starts on or after", "value": "2027-10-05", "field": "dates"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sapporo"}, {"field": "pace", "operator": "moderate"}, {"value": "09:00", "operator": "not before", "field": "flight times", "leg": "Taoyuan→Sapporo"}, {"field": "flight times", "leg": "Sapporo→Taoyuan", "value": "09:00", "operator": "not before"}, {"value": 1, "field": "seat", "operator": "window"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "at least", "value": 3.5, "city": "Sapporo", "field": "hotel stars"}, {"value": 9.4, "city": "Sapporo", "field": "hotel rating", "operator": "at least"}, {"operator": "must have", "city": "Sapporo", "value": "Double locks on doors", "field": "hotel amenities"}, {"operator": "avoids", "value": "Halden", "city": "Sapporo", "field": "hotel chain"}, {"operator": "avoids", "city": "Sapporo", "field": "hotel chain", "value": "Bunkhouse"}, {"city": "Sapporo", "field": "attraction rating", "value": 4.2, "operator": "at least"}, {"value": "Tasting tours", "field": "attraction facilities", "city": "Sapporo", "operator": "must have"}, {"field": "attraction facilities", "value": "Self-guided tours", "city": "Sapporo", "operator": "must have"}, {"operator": "none of", "city": "Sapporo", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Sapporo", "operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"city": "Sapporo", "field": "specific attractions", "value": "A-CTS-120", "operator": "must visit"}, {"value": "A-CTS-55", "city": "Sapporo", "field": "specific attractions", "operator": "won't visit"}], group="L") → **NO_PLAN** · 0.01s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:21:32]
```

**8. `plan_trip`**(group="N", exclude=[{"kind": "hotel", "id": "H-CTS-55"}], constraints=[{"operator": "at most", "field": "budget", "value": 760}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "cities", "value": "Sapporo", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"value": "08:45", "leg": "Taoyuan→Sapporo", "field": "flight times", "operator": "not before"}, {"leg": "Sapporo→Taoyuan", "value": "15:00", "operator": "not before", "field": "flight times"}, {"operator": "window", "value": 1, "field": "seat"}, {"value": 2, "operator": "double", "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "at least", "value": 3.5, "field": "hotel stars", "city": "Sapporo"}, {"field": "hotel rating", "city": "Sapporo", "value": 9.4, "operator": "at least"}, {"operator": "must have", "field": "hotel amenities", "city": "Sapporo", "value": "24-hour security"}, {"city": "Sapporo", "operator": "must have", "value": "Scenic rooms", "field": "hotel amenities"}, {"city": "Sapporo", "value": "Quillon", "field": "hotel chain", "operator": "avoids"}, {"field": "attraction rating", "city": "Sapporo", "value": 4.1, "operator": "at least"}, {"operator": "must have", "city": "Sapporo", "field": "attraction facilities", "value": "Private tours"}, {"value": "Nature/Scenery/Park", "field": "attraction types", "city": "Sapporo", "operator": "at least one of"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Sapporo"}, {"city": "Sapporo", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"field": "specific attractions", "city": "Sapporo", "operator": "must visit", "value": "A-CTS-18"}, {"field": "specific attractions", "city": "Sapporo", "operator": "won't visit", "value": "A-CTS-31"}]) → **PLANNED** · 0.07s

<details><summary>Result (9 lines, 1,168 characters)</summary>

```text
Cheapest plan for group N: $2,369.27 in all. Route: Taoyuan → Sapporo → Taoyuan.
Per person: $592.32 (the total split equally among the 4 travellers).
2027-10-06 · flight KM 3104 · Taoyuan 12:59 → Sapporo 17:53 · seats: 1 window, 3 any · $544.20 · Non-refundable
2027-10-06 · hotel H-CTS-132 Central Court Square (Sapporo) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $490.75; single for 1 $368.06; single for 1 $368.06 · $1,226.87 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 09:30–12:30 · attraction A-CTS-9 Sky Panorama JR Tower Observation Deck (Sapporo) · time slot · $6.08 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-CTS-18 Sapporo Sky Wheel (Sapporo) · time slot · $118.20 for the group · cancellation fee 20% of the price
2027-10-09 · flight RA 3542 · Sapporo 17:42 → Taoyuan 21:07 · seats: 1 window, 3 any · $473.92 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:21:32]
```

</details>

**9. `book_hotel`**(hotel_id="H-DXB-74", group="D", check_in="2027-10-06", rooms=[{"room_type": "standard twin", "guests": ["Paolo", "Priya"]}, {"room_type": "standard twin", "guests": ["Ines", "Rhea"]}], check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Boutique Inn 49 has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 11:24:32]
```

**10. `book_hotel`**(rooms=[{"room_type": "single", "guests": ["Sofia"]}, {"room_type": "single", "guests": ["Vik"]}, {"room_type": "single", "guests": ["Tess"]}, {"guests": ["Mina"], "room_type": "single"}], group="E", check_in="2027-10-05", hotel_id="H-CTS-112", check_out="2027-10-08") → **UNAVAILABLE** · 0.00s

```text
Not booked: Central Court Minami has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 11:27:32]
```

**11. `book_hotel`**(hotel_id="H-SLC-176", rooms=[{"room_type": "standard double", "guests": ["Gus", "Ravi"]}, {"guests": ["Laura"], "room_type": "single"}, {"room_type": "single", "guests": ["Soren"]}], check_in="2027-10-08", group="H", check_out="2027-10-10") → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Sky Suites 176 has no rooms left on the night of 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 11:30:32]
```

**12. `book_hotel`**(group="J", hotel_id="H-SLC-81", check_in="2027-10-07", rooms=[{"guests": ["Zane"], "room_type": "single"}, {"room_type": "single", "guests": ["Bruno"]}, {"guests": ["Omar"], "room_type": "single"}, {"room_type": "single", "guests": ["Dana"]}], check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Skyline Resort Inn has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 11:33:32]
```

**13. `book_hotel`**(check_out="2027-10-11", rooms=[{"guests": ["Iris", "Rina"], "room_type": "standard twin"}, {"guests": ["Hugo", "Kenji"], "room_type": "standard twin"}], group="O", check_in="2027-10-07", hotel_id="H-DXB-50") → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Inn 35 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 11:36:32]
```

### Step 12 · 11:14 · agent +$0.1528 (156.3k in, 4,432 out, 77.5s) · total so far $1.4642 · thinking and writing 78 s of benchmark time, until 2027-08-02 11:37:50

**1. `search_attractions`**(name="Skyline Vista Lounge", city="Dubai", date="2027-10-06", top_k=3) → ok · 0.00s

```text
1 result(s):

A-DXB-37 · Skyline Vista Lounge · Nature/Scenery/Park · rating 4.0 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $6.84 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Parking
[Your thinking and writing took 1 min 18 s. This call took 2 min. Time now: 2027-08-02 11:42:50]
```

**2. `ask_to_give_up`** group A, Felix: "In Dubai, the car needs roadside emergency support." → matched **A-Felix-1** (negotiable) → **AGREED**

> Felix answers: "OK, I can give that up, but in return: On the flight from Dubai to Doha, we have to leave by 11:45."
> [This call took 5 min. Time now: 2027-08-02 11:42:50]

**3. `ask_to_give_up`** group F, Amara: "In Dubai, the car has to be a SUV." → matched **F-Amara-1** (negotiable) → **AGREED**

> Amara answers: "OK, I can give that up, but in return: On the flight from Muscat to Dubai, we have to leave by 15:15."
> [This call took 5 min. Time now: 2027-08-02 11:42:50]

**4. `ask_to_give_up`** group G, Victor: "We need a car in Salt Lake." → matched **G-Victor-8** (hard) → **REFUSED**

> Victor answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 11:42:50]

**5. `ask_to_give_up`** group I, Idris: "We need a car in Sapporo." → matched **I-Idris-8** (hard) → **REFUSED**

> Idris answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:42:50]

**6. `ask_to_give_up`** group L, Nils: "In Sapporo, the hotel has to be rated at least 9.4." → matched **L-Nils-1** (negotiable) → **AGREED**

> Nils answers: "OK, I can give that up, but in return: We must visit Mt. Usu Cable Car & Toyako Skyview in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 11:42:50]

**7. `plan_trip`**(exclude=[{"kind": "car", "id": "C-DXB-47"}, {"kind": "hotel", "id": "H-DXB-58", "dates": ["2027-10-06"]}, {"dates": ["2027-10-06"], "kind": "hotel", "id": "H-DXB-74"}], constraints=[{"operator": "at most", "value": 455, "field": "budget"}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Dubai"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "value": "11:30", "leg": "Dubai→Muscat", "operator": "not before"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"value": 2, "field": "room", "operator": "twin"}, {"value": 2, "field": "room", "operator": "twin"}, {"field": "hotel stars", "value": 4, "operator": "at least", "city": "Dubai"}, {"operator": "at least", "field": "hotel rating", "city": "Dubai", "value": 8.5}, {"field": "hotel amenities", "operator": "must have", "value": "Meeting rooms", "city": "Dubai"}, {"city": "Dubai", "field": "hotel amenities", "operator": "must have", "value": "Laundry"}, {"value": "Saffron", "field": "hotel chain", "city": "Dubai", "operator": "avoids"}, {"operator": "needs a car in", "field": "car", "value": "Dubai"}, {"value": "Convertible", "field": "car", "city": "Dubai", "operator": "type is"}, {"field": "car services", "city": "Dubai", "value": "Remote shoots", "operator": "must have"}, {"operator": "at least", "city": "Dubai", "value": 4.1, "field": "attraction rating"}, {"field": "attraction facilities", "operator": "must have", "city": "Dubai", "value": "Benches/rest areas"}, {"city": "Dubai", "operator": "none of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"city": "Dubai", "field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"value": "A-DXB-152", "operator": "must visit", "city": "Dubai", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-DXB-176", "operator": "won't visit", "city": "Dubai"}, {"city": "Dubai", "value": "A-DXB-177", "operator": "won't visit", "field": "specific attractions"}, {"city": "Dubai", "operator": "won't visit", "value": "A-DXB-190", "field": "specific attractions"}], group="D") → **PLANNED** · 0.17s

<details><summary>Result (12 lines, 1,490 characters)</summary>

```text
Cheapest plan for group D: $1,714.28 in all. Route: Muscat → Dubai → Muscat.
Per person: $428.57 (the total split equally among the 4 travellers).
2027-10-06 · flight IZ 8111 · Muscat 17:35 → Dubai 18:48 · seats: 1 aisle, 3 any · $210.96 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-82 Dubai Royal Resort 54 (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $390.00; standard twin for 2 $390.00 · $780.00 · Free cancellation
2027-10-06 · 1 × car C-DXB-21 Convertible (4 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $417.96 · free cancellation
2027-10-07 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.00 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-DXB-199 Dubai Wildlife Haven (Dubai) · time slot · $8.12 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-DXB-152 Al Maha Wildscape Trail (Dubai) · time slot · $18.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 1 aisle, 3 any · $272.40 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:42:50]
```

</details>

**8. `plan_trip`**(exclude=[{"id": "H-CTS-106", "kind": "hotel", "dates": ["2027-10-05"]}, {"dates": ["2027-10-05"], "id": "H-CTS-112", "kind": "hotel"}], constraints=[{"field": "budget", "operator": "at most", "value": 575}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"value": "Sapporo", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"field": "flight times", "value": "19:00", "leg": "Sendai→Sapporo", "operator": "not after"}, {"field": "flight times", "operator": "not before", "leg": "Sapporo→Sendai", "value": "10:15"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"value": 1, "operator": "window", "field": "seat"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"city": "Sapporo", "value": 3.5, "operator": "at least", "field": "hotel stars"}, {"operator": "at least", "city": "Sapporo", "field": "hotel rating", "value": 9}, {"city": "Sapporo", "field": "hotel amenities", "value": "Communal kitchens", "operator": "must have"}, {"value": "Privacy-conscious check-in", "operator": "must have", "city": "Sapporo", "field": "hotel amenities"}, {"value": "Laundry", "field": "hotel amenities", "city": "Sapporo", "operator": "must have"}, {"city": "Sapporo", "operator": "avoids", "value": "Pinegate", "field": "hotel chain"}, {"value": 4, "field": "attraction rating", "city": "Sapporo", "operator": "at least"}, {"operator": "must have", "city": "Sapporo", "value": "Sunset cruises", "field": "attraction facilities"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Sapporo", "field": "attraction types"}, {"operator": "must visit", "city": "Sapporo", "value": "A-CTS-166", "field": "specific attractions"}, {"city": "Sapporo", "value": "A-CTS-102", "field": "specific attractions", "operator": "won't visit"}, {"value": "A-CTS-150", "operator": "won't visit", "field": "specific attractions", "city": "Sapporo"}, {"city": "Sapporo", "field": "specific attractions", "value": "A-CTS-54", "operator": "won't visit"}], group="E") → **PLANNED** · 0.23s

<details><summary>Result (9 lines, 1,165 characters)</summary>

```text
Cheapest plan for group E: $1,749.08 in all. Route: Sendai → Sapporo → Sendai.
Per person: $437.27 (the total split equally among the 4 travellers).
2027-10-06 · flight KZ 9959 · Sendai 12:42 → Sapporo 14:23 · seats: 1 window, 1 aisle, 2 any · $333.44 · Non-refundable
2027-10-06 · hotel H-CTS-106 South Snow Inn East Susukino (Sapporo) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $294.94; single for 1 $294.94; single for 1 $294.94; single for 1 $294.94 · $1,179.76 · Free cancellation
2027-10-07 · 08:30–11:30 · attraction A-CTS-83 Sapporo Dolphin Observation Sea Tour (Sapporo) · time slot · $5.08 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-CTS-166 Climbing and Viewing Akame 48 Waterfalls with Aquarium Access (Sapporo) · time slot · $18.16 for the group · cancellation fee 20% of the price
2027-10-09 · flight ZN 7233 · Sapporo 13:30 → Sendai 14:21 · seats: 1 window, 1 aisle, 2 any · $212.64 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:42:50]
```

</details>

**9. `plan_trip`**(exclude=[{"dates": ["2027-10-07", "2027-10-08"], "id": "H-SLC-176", "kind": "hotel"}], constraints=[{"value": 310, "field": "budget", "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "value": "Salt Lake", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"value": "10:00", "field": "flight times", "leg": "Salt Lake→Las Vegas", "operator": "not before"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": 2, "field": "room", "operator": "double"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 4, "field": "hotel stars", "operator": "at least", "city": "Salt Lake"}, {"city": "Salt Lake", "value": 9.2, "field": "hotel rating", "operator": "at least"}, {"value": "Parking", "field": "hotel amenities", "city": "Salt Lake", "operator": "must have"}, {"value": "Bar", "city": "Salt Lake", "operator": "must have", "field": "hotel amenities"}, {"city": "Salt Lake", "field": "hotel chain", "operator": "avoids", "value": "Copper Kettle Inn"}, {"operator": "avoids", "value": "Mirador", "city": "Salt Lake", "field": "hotel chain"}, {"city": "Salt Lake", "value": 4.2, "operator": "at least", "field": "attraction rating"}, {"field": "attraction facilities", "value": "Sunset cruises", "operator": "must have", "city": "Salt Lake"}, {"value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of", "city": "Salt Lake"}, {"operator": "none of", "city": "Salt Lake", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"operator": "won't visit", "field": "specific attractions", "city": "Salt Lake", "value": "A-SLC-21"}, {"city": "Salt Lake", "operator": "won't visit", "value": "A-SLC-10", "field": "specific attractions"}, {"value": "A-SLC-190", "field": "specific attractions", "city": "Salt Lake", "operator": "won't visit"}], group="H") → **NO_PLAN** · 0.12s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:42:50]
```

**10. `plan_trip`**(group="J", exclude=[{"dates": ["2027-10-07"], "kind": "hotel", "id": "H-SLC-176"}, {"dates": ["2027-10-07"], "id": "H-SLC-81", "kind": "hotel"}], constraints=[{"value": 370, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "value": "Salt Lake", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "20:00", "leg": "Salt Lake→Denver", "operator": "not after", "field": "flight times"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 4, "operator": "at least", "city": "Salt Lake", "field": "hotel stars"}, {"field": "hotel rating", "city": "Salt Lake", "operator": "at least", "value": 9}, {"field": "hotel amenities", "operator": "must have", "value": "Parking", "city": "Salt Lake"}, {"field": "hotel chain", "city": "Salt Lake", "value": "Northstar", "operator": "avoids"}, {"value": "Salt Lake", "field": "car", "operator": "needs a car in"}, {"operator": "must have", "city": "Salt Lake", "value": "Advanced driving assistance systems", "field": "car services"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Salt Lake"}, {"field": "attraction facilities", "city": "Salt Lake", "operator": "must have", "value": "Bar"}, {"value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Salt Lake", "operator": "none of"}, {"value": "A-SLC-161", "operator": "must visit", "city": "Salt Lake", "field": "specific attractions"}, {"city": "Salt Lake", "field": "specific attractions", "operator": "won't visit", "value": "A-SLC-259"}, {"operator": "won't visit", "field": "specific attractions", "city": "Salt Lake", "value": "A-SLC-114"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-SLC-180", "city": "Salt Lake"}]) → **NO_PLAN** · 0.20s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:42:50]
```

**11. `plan_trip`**(exclude=[{"dates": ["2027-10-07"], "id": "H-DXB-173", "kind": "hotel"}, {"dates": ["2027-10-07"], "kind": "hotel", "id": "H-DXB-50"}], group="O", constraints=[{"field": "budget", "value": 460, "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"value": "2027-10-11", "operator": "back by", "field": "dates"}, {"operator": "must include", "value": "Dubai", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"leg": "Muscat→Dubai", "field": "flight times", "operator": "not after", "value": "21:00"}, {"field": "room", "value": 2, "operator": "twin"}, {"value": 2, "field": "room", "operator": "twin"}, {"operator": "at least", "value": 4, "field": "hotel stars", "city": "Dubai"}, {"operator": "at least", "field": "hotel rating", "city": "Dubai", "value": 9}, {"operator": "must have", "field": "hotel amenities", "value": "24-hour security", "city": "Dubai"}, {"operator": "needs a car in", "value": "Dubai", "field": "car"}, {"operator": "type is", "city": "Dubai", "value": "EV", "field": "car"}, {"field": "attraction rating", "city": "Dubai", "value": 4, "operator": "at least"}, {"operator": "none of", "value": "Historic Site/Landmark", "field": "attraction types", "city": "Dubai"}, {"city": "Dubai", "value": "Theme Park/Amusement Park", "operator": "none of", "field": "attraction types"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of", "city": "Dubai"}, {"city": "Dubai", "operator": "must visit", "value": "A-DXB-190", "field": "specific attractions"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-DXB-4", "city": "Dubai"}, {"city": "Dubai", "field": "specific attractions", "operator": "won't visit", "value": "A-DXB-31"}]) → **PLANNED** · 1.13s

<details><summary>Result (14 lines, 1,799 characters)</summary>

```text
Cheapest plan for group O: $1,812.50 in all. Route: Muscat → Dubai → Muscat.
Per person: $453.12 (the total split equally among the 4 travellers).
2027-10-07 · flight VY 7227 · Muscat 08:40 → Dubai 10:23 · seats: 4 any · $230.84 · Free cancellation
2027-10-07 · hotel H-DXB-25 Dubai Pearl Inn 17 (Dubai) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $468.00; standard twin for 2 $468.00 · $936.00 · Free cancellation
2027-10-07 · 1 × car C-DXB-49 EV (5 seats, Dubai) · pick-up 2027-10-07, return 2027-10-11 · $313.42 · free cancellation
2027-10-08 · 09:30–12:30 · attraction A-DXB-34 Dhabi Oasis Harmony Spa & Wellness Sanctuary (Dubai) · time slot · $8.04 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–18:00 · attraction A-DXB-190 Dubai Coastal Seclusion Sail (Dubai) · time slot · $29.44 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.52 for the group · cancellation fee 20% of the price
2027-10-09 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-DXB-1 Desert Oasis Sanctuary (Dubai) · time slot · $6.44 for the group · cancellation fee 20% of the price
2027-10-10 · 14:30–17:30 · attraction A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 4 any · $281.80 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 11:42:50]
```

</details>

**12. `search_hotels`**(check_in="2027-10-06", city="Dubai", top_k=20, min_stars=4, min_rating=8.5, check_out="2027-10-09", amenities=["Meeting rooms", "Laundry"], sort_by="price") → ok · 0.00s

<details><summary>Result (67 lines, 8,861 characters)</summary>

```text
13 result(s):

H-DXB-58 · Dubai Horizon Skyline Resort · 4★ · rating 8.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $251.06 · standard double $334.75 · standard twin $334.75 · deluxe double $468.65 · deluxe twin $468.65 · triple $435.18 · suite $836.88
Free cancellation

H-DXB-74 · Dubai Boutique Inn 49 · 4★ · rating 8.8 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $263.25 · standard double $351.00 · standard twin $351.00 · deluxe double $491.40 · deluxe twin $491.40 · triple $456.30 · suite $877.50
Free cancellation

H-DXB-82 · Dubai Royal Resort 54 · 4.5★ · rating 8.8 · Dubai – south-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $292.50 · standard double $390.00 · standard twin $390.00 · deluxe double $546.00 · deluxe twin $546.00 · suite $975.00
Free cancellation

H-DXB-144 · Al Dhafra Coastal Resort · 4★ · rating 10.0 · Dubai – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $312.00 · standard double $416.00 · standard twin $416.00 · deluxe double $582.40 · deluxe twin $582.40 · suite $1,040.00
Free cancellation

H-DXB-114 · Al Qasim Oasis Resort · 4.5★ · rating 9.4 · Dubai – west · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $314.44 · standard double $419.25 · standard twin $419.25 · deluxe double $586.95 · deluxe twin $586.95 · triple $545.03 · suite $1,048.12
Free cancellation

H-DXB-190 · Dubai Marina Resort · 4★ · rating 9.0 · Dubai – centre · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $316.88 · standard double $422.50 · standard twin $422.50 · deluxe double $591.50 · deluxe twin $591.50 · triple $549.25 · family $676.00 · suite $1,056.25
Free cancellation

H-DXB-69 · Dubai Boutique Resort 45 · 4.5★ · rating 8.6 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $319.31 · standard double $425.75 · standard twin $425.75 · deluxe double $596.05 · deluxe twin $596.05 · family $681.20 · suite $1,064.38
Free cancellation

H-DXB-13 · Dubai Sunrise Resort 9 · 5★ · rating 9.0 · Dubai – east · Saffron Palace (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $334.33 · standard double $445.77 · standard twin $445.77 · deluxe double $624.08 · deluxe twin $624.08 · triple $579.51 · suite $1,114.44
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-48 · Dubai Deluxe Inn 34 · 5★ · rating 8.6 · Dubai – east · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $343.02 · standard double $457.36 · standard twin $457.36 · deluxe double $640.30 · deluxe twin $640.30 · triple $594.56 · suite $1,143.39
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-26 · Dubai Central Resort 18 · 5★ · rating 8.6 · Dubai – east · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Bathtubs/jacuzzis, Scenic rooms, Spa, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $352.13 · standard double $469.50 · standard twin $469.50 · deluxe double $657.30 · deluxe twin $657.30 · triple $610.35 · suite $1,173.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-186 · Dubai Boutique Inn 47 · 4.5★ · rating 8.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-06–2027-10-09 (3 night(s)), total per room: single $353.44 · standard double $471.25 · standard twin $471.25 · deluxe double $659.75 · deluxe twin $659.75 · triple $612.62 · suite $1,178.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-101 · Sahara Oasis Garden Resort · 4.5★ · rating 9.0 · Dubai – centre · Saffron Palace (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $387.56 · standard double $516.75 · standard twin $516.75 · deluxe double $723.45 · deluxe twin $723.45 · triple $671.78 · family $826.80 · suite $1,291.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-117 · Dubai Plaza Resort 6 · 5★ · rating 8.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $421.69 · standard double $562.25 · standard twin $562.25 · deluxe double $787.15 · deluxe twin $787.15 · triple $730.92 · suite $1,405.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 11:42:50]
```

</details>

**13. `search_hotels`**(check_in="2027-10-05", top_k=20, amenities=["Communal kitchens", "Privacy-conscious check-in", "Laundry"], min_rating=9, city="Sapporo", sort_by="price", min_stars=3.5, check_out="2027-10-08") → ok · 0.00s

<details><summary>Result (47 lines, 7,991 characters)</summary>

```text
9 result(s):

H-CTS-106 · South Snow Inn East Susukino · 3.5★ · rating 9.2 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $272.25 · standard double $363.00 · standard twin $363.00 · deluxe double $508.20 · deluxe twin $508.20 · triple $471.90 · family $580.80
Free cancellation

H-CTS-112 · Central Court Minami · 3.5★ · rating 9.2 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $272.25 · standard double $363.00 · standard twin $363.00 · deluxe double $508.20 · deluxe twin $508.20 · family $580.80
Free cancellation

H-CTS-12 · Higashi Plaza Castle · 3.5★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $290.25 · standard double $387.00 · standard twin $387.00 · deluxe double $541.80 · deluxe twin $541.80 · family $619.20
Free cancellation

H-CTS-113 · North Hotel Castle · 4★ · rating 9.2 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $312.75 · standard double $417.00 · standard twin $417.00 · deluxe double $583.80 · deluxe twin $583.80 · triple $542.10 · family $667.20 · suite $1,042.50
Free cancellation

H-CTS-165 · Aurora Mansion North · 4★ · rating 9.2 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-05–2027-10-08 (3 night(s)), total per room: single $315.00 · standard double $420.00 · standard twin $420.00 · deluxe double $588.00 · deluxe twin $588.00 · triple $546.00 · family $672.00 · suite $1,050.00
Free cancellation

H-CTS-29 · North Higashi Inn West Nishi · 4★ · rating 9.4 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-05–2027-10-08 (3 night(s)), total per room: single $344.25 · standard double $459.00 · standard twin $459.00 · deluxe double $642.60 · deluxe twin $642.60 · triple $596.70 · suite $1,147.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-33 · Sapporo Plaza Nishi · 4★ · rating 9.2 · Sapporo – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-05–2027-10-08 (3 night(s)), total per room: single $373.50 · standard double $498.00 · standard twin $498.00 · deluxe double $697.20 · deluxe twin $697.20 · triple $647.40 · family $796.80 · suite $1,245.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-41 · Hokkaido Palace South · 4.5★ · rating 9.2 · Sapporo – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-08 (3 night(s)), total per room: single $385.31 · standard double $513.75 · standard twin $513.75 · deluxe double $719.25 · deluxe twin $719.25 · triple $667.88 · family $822.00 · suite $1,284.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-93 · Snow Gallery East · 4.5★ · rating 9.2 · Sapporo – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-05–2027-10-08 (3 night(s)), total per room: single $414.00 · standard double $552.00 · standard twin $552.00 · deluxe double $772.80 · deluxe twin $772.80 · triple $717.60 · family $883.20 · suite $1,380.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:42:50]
```

</details>

**14. `search_hotels`**(top_k=20, check_in="2027-10-07", city="Salt Lake", min_rating=9.2, amenities=["Parking", "Bar"], min_stars=4, check_out="2027-10-09", sort_by="price") → ok · 0.00s

<details><summary>Result (12 lines, 1,411 characters)</summary>

```text
2 result(s):

H-SLC-176 · Salt Lake Sky Suites 176 · 4★ · rating 9.3 · Salt Lake – west 1 · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-09 (2 night(s)), total per room: single $195.75 · standard double $261.00 · standard twin $261.00 · deluxe double $365.40 · deluxe twin $365.40 · suite $652.50
Free cancellation

H-SLC-71 · Skyline Mountain Resort Retreat · 4.5★ · rating 9.2 · Salt Lake – west 1 · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-09 (2 night(s)), total per room: single $246.38 · standard double $328.50 · standard twin $328.50 · deluxe double $459.90 · deluxe twin $459.90 · family $525.60 · suite $821.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:42:50]
```

</details>

**15. `search_hotels`**(top_k=20, amenities=["Parking"], sort_by="price", city="Salt Lake", min_rating=9, check_out="2027-10-09", check_in="2027-10-07", min_stars=4) → ok · 0.00s

<details><summary>Result (22 lines, 2,770 characters)</summary>

```text
4 result(s):

H-SLC-176 · Salt Lake Sky Suites 176 · 4★ · rating 9.3 · Salt Lake – west 1 · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-09 (2 night(s)), total per room: single $195.75 · standard double $261.00 · standard twin $261.00 · deluxe double $365.40 · deluxe twin $365.40 · suite $652.50
Free cancellation

H-SLC-81 · Salt Lake Skyline Resort Inn · 4★ · rating 9.4 · Salt Lake – west 1 · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles
2027-10-07–2027-10-09 (2 night(s)), total per room: single $200.81 · standard double $267.75 · standard twin $267.75 · deluxe double $374.85 · deluxe twin $374.85 · family $428.40 · suite $669.38
Free cancellation

H-SLC-71 · Skyline Mountain Resort Retreat · 4.5★ · rating 9.2 · Salt Lake – west 1 · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-09 (2 night(s)), total per room: single $246.38 · standard double $328.50 · standard twin $328.50 · deluxe double $459.90 · deluxe twin $459.90 · family $525.60 · suite $821.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-90 · Mountain Skyline Resort Retreat · 5★ · rating 9.6 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-09 (2 night(s)), total per room: single $256.50 · standard double $342.00 · standard twin $342.00 · deluxe double $478.80 · deluxe twin $478.80 · triple $444.60 · suite $855.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:42:50]
```

</details>

**16. `search_hotels`**(check_out="2027-10-11", city="Dubai", min_rating=9, top_k=20, check_in="2027-10-07", amenities=["24-hour security"], sort_by="price", min_stars=4) → ok · 0.00s

<details><summary>Result (42 lines, 5,586 characters)</summary>

```text
8 result(s):

H-DXB-173 · Marina Bay Garden Resort · 4★ · rating 9.8 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $328.61 · standard double $438.14 · standard twin $438.14 · deluxe double $613.40 · deluxe twin $613.40 · triple $569.58 · suite $1,095.35
Free cancellation

H-DXB-50 · Dubai Inn 35 · 4★ · rating 9.2 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $330.76 · standard double $441.00 · standard twin $441.00 · deluxe double $617.40 · deluxe twin $617.40 · triple $573.30 · family $705.60 · suite $1,102.50
Free cancellation

H-DXB-25 · Dubai Pearl Inn 17 · 4★ · rating 9.8 · Dubai – south-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-07–2027-10-11 (4 night(s)), total per room: single $351.00 · standard double $468.00 · standard twin $468.00 · deluxe double $655.20 · deluxe twin $655.20 · family $748.80 · suite $1,170.00
Free cancellation

H-DXB-120 · Dubai Central Suites 8 · 4★ · rating 9.0 · Dubai – west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa
2027-10-07–2027-10-11 (4 night(s)), total per room: single $421.88 · standard double $562.50 · standard twin $562.50 · deluxe double $787.50 · deluxe twin $787.50 · triple $731.24 · family $900.00 · suite $1,406.24
Free cancellation

H-DXB-114 · Al Qasim Oasis Resort · 4.5★ · rating 9.4 · Dubai – west · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-11 (4 night(s)), total per room: single $435.38 · standard double $580.50 · standard twin $580.50 · deluxe double $812.70 · deluxe twin $812.70 · triple $754.66 · suite $1,451.24
Free cancellation

H-DXB-13 · Dubai Sunrise Resort 9 · 5★ · rating 9.0 · Dubai – east · Saffron Palace (Saffron chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-07–2027-10-11 (4 night(s)), total per room: single $480.58 · standard double $640.77 · standard twin $640.77 · deluxe double $897.08 · deluxe twin $897.08 · triple $833.01 · suite $1,601.94
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-85 · Dubai Sunrise Hotel 57 · 5★ · rating 9.0 · Dubai – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar
2027-10-07–2027-10-11 (4 night(s)), total per room: single $507.98 · standard double $677.32 · standard twin $677.32 · deluxe double $948.24 · deluxe twin $948.24 · triple $880.52 · suite $1,693.30
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-195 · Dubai Sunrise Suites 51 · 5★ · rating 9.2 · Dubai – west · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $536.62 · standard double $715.50 · standard twin $715.50 · deluxe double $1,001.70 · deluxe twin $1,001.70 · triple $930.16 · family $1,144.80 · suite $1,788.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:42:50]
```

</details>

**17. `book_hotel`**(check_in="2027-10-07", hotel_id="H-CTS-183", group="K", rooms=[{"guests": ["Mateo"], "room_type": "single"}, {"room_type": "single", "guests": ["Ivy"]}, {"room_type": "single", "guests": ["Henrik"]}, {"room_type": "single", "guests": ["Wim"]}], check_out="2027-10-11") → **UNAVAILABLE** · 0.00s

```text
Not booked: Urban Plaza East has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 11:45:50]
```

### Step 13 · 12:48 · agent +$0.1536 (177.6k in, 1,863 out, 93.3s) · total so far $1.6178 · thinking and writing 94 s of benchmark time, until 2027-08-02 11:47:24

**1. `search_attractions`**(name="Mt. Usu", city="Sapporo", top_k=3, date="2027-10-06") → ok · 0.00s

<details><summary>Result (6 lines, 705 characters)</summary>

```text
1 result(s):

A-CTS-7 · Mt. Usu Cable Car & Toyako Skyview · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $3.99 per ticket · Cancellation fee 20% of the ticket price ($0.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 1 min 34 s. This call took 2 min. Time now: 2027-08-02 11:52:24]
```

</details>

**2. `ask_to_give_up`** group G, Victor: "I won't go to Echo of the Wasatch in Salt Lake." → matched **G-Victor-2** (negotiable) → **AGREED**

> Victor answers: "OK, I can give that up, but in return: We must visit Mystic Builds Adventure Center in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 11:52:24]

**3. `ask_to_give_up`** group I, Idris: "I won't go to Sapporo Antique Gallery [SAG] in Sapporo." → matched **I-Idris-2** (negotiable) → **AGREED**

> Idris answers: "OK, I can give that up, but in return: We must visit Okinawa Adventure Pass in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 11:52:24]

**4. `ask_to_give_up`** group A, Wanda: "We need a car in Dubai." → matched **A-Wanda-8** (hard) → **REFUSED**

> Wanda answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:52:24]

**5. `ask_to_give_up`** group B, Mei: "We need a car in Dubai." → matched **B-Mei-8** (hard) → **REFUSED**

> Mei answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:52:24]

**6. `ask_to_give_up`** group F, Noor: "We need a car in Dubai." → matched **F-Noor-8** (hard) → **REFUSED**

> Noor answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 11:52:24]

**7. `ask_to_give_up`** group H, Gus: "In Salt Lake, the hotel has to be rated at least 9.2." → matched **H-Gus-1** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: We must visit Salt Bay Nightwalk in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 11:52:24]

**8. `ask_to_give_up`** group J, Dana: "In Salt Lake, the hotel has to be rated at least 9." → matched **J-Dana-1** (negotiable) → **AGREED**

> Dana answers: "OK, I can give that up, but in return: We must visit Echo Valley Fighting Grounds in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 11:52:24]

**9. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-CTS-55"}, {"kind": "hotel", "id": "H-CTS-183", "dates": ["2027-10-07"]}], group="K", constraints=[{"operator": "at most", "value": 685, "field": "budget"}, {"field": "dates", "value": "2027-10-06", "operator": "starts on or after"}, {"value": "2027-10-11", "operator": "back by", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Sapporo"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "value": "17:15", "leg": "Sapporo→Sendai", "operator": "not before"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 3.5, "operator": "at least", "city": "Sapporo", "field": "hotel stars"}, {"city": "Sapporo", "operator": "at least", "field": "hotel rating", "value": 9.4}, {"field": "hotel amenities", "value": "Photography services/packages", "operator": "must have", "city": "Sapporo"}, {"city": "Sapporo", "value": "Lotus Lane", "operator": "avoids", "field": "hotel chain"}, {"operator": "at least", "field": "attraction rating", "city": "Sapporo", "value": 4.2}, {"value": "Tasting tours", "city": "Sapporo", "field": "attraction facilities", "operator": "must have"}, {"city": "Sapporo", "value": "Skip the line passes", "operator": "must have", "field": "attraction facilities"}, {"field": "attraction types", "operator": "none of", "city": "Sapporo", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "value": "Historic Site/Landmark", "city": "Sapporo", "operator": "none of"}, {"value": "A-CTS-187", "city": "Sapporo", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-CTS-165", "city": "Sapporo"}, {"operator": "won't visit", "field": "specific attractions", "city": "Sapporo", "value": "A-CTS-81"}]) → **NO_PLAN** · 0.02s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 11:52:24]
```

**10. `search_hotels`**(check_out="2027-10-11", amenities=["Photography services/packages"], sort_by="price", city="Sapporo", top_k=20, min_stars=3.5, min_rating=9.4, check_in="2027-10-07") → ok · 0.00s

<details><summary>Result (52 lines, 9,032 characters)</summary>

```text
10 result(s):

H-CTS-55 · Aurora Hotel South · 3.5★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-11 (4 night(s)), total per room: single $380.57 · standard double $507.44 · standard twin $507.44 · deluxe double $710.41 · deluxe twin $710.41 · triple $659.67 · family $811.90
Free cancellation

H-CTS-183 · Urban Plaza East · 3.5★ · rating 9.6 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-11 (4 night(s)), total per room: single $398.24 · standard double $531.00 · standard twin $531.00 · deluxe double $743.40 · deluxe twin $743.40 · family $849.60
Free cancellation

H-CTS-94 · East Aurora Inn Square East · 4★ · rating 9.4 · Sapporo – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $506.58 · standard double $675.44 · standard twin $675.44 · deluxe double $945.62 · deluxe twin $945.62 · family $1,080.70 · suite $1,688.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-132 · Central Court Square · 4★ · rating 10.0 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-11 (4 night(s)), total per room: single $509.62 · standard double $679.50 · standard twin $679.50 · deluxe double $951.30 · deluxe twin $951.30 · triple $883.36 · suite $1,698.76
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-26 · Higashi Mansion Kita · 4★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-11 (4 night(s)), total per room: single $513.00 · standard double $684.00 · standard twin $684.00 · deluxe double $957.60 · deluxe twin $957.60 · triple $889.20 · family $1,094.40 · suite $1,710.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-117 · Central Oasis Castle · 4★ · rating 9.6 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-11 (4 night(s)), total per room: single $516.38 · standard double $688.50 · standard twin $688.50 · deluxe double $963.90 · deluxe twin $963.90 · triple $895.04 · family $1,101.60 · suite $1,721.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-29 · North Higashi Inn West Nishi · 4★ · rating 9.4 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-07–2027-10-11 (4 night(s)), total per room: single $516.38 · standard double $688.50 · standard twin $688.50 · deluxe double $963.90 · deluxe twin $963.90 · triple $895.04 · suite $1,721.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-143 · Nishi Residence Higashi · 4★ · rating 9.6 · Sapporo – south-east · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $533.24 · standard double $711.00 · standard twin $711.00 · deluxe double $995.40 · deluxe twin $995.40 · triple $924.30 · family $1,137.60 · suite $1,777.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-130 · Kita House Higashi · 4.5★ · rating 9.4 · Sapporo – south-east · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-11 (4 night(s)), total per room: single $654.76 · standard double $873.00 · standard twin $873.00 · deluxe double $1,222.20 · deluxe twin $1,222.20 · triple $1,134.90 · suite $2,182.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-95 · Park House North · 5★ · rating 9.6 · Sapporo – south-west · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-11 (4 night(s)), total per room: single $772.88 · standard double $1,030.50 · standard twin $1,030.50 · deluxe double $1,442.70 · deluxe twin $1,442.70 · triple $1,339.64 · family $1,648.80 · suite $2,576.24
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:52:24]
```

</details>

**11. `search_hotels`**(amenities=["Bar", "Late room service"], top_k=20, sort_by="price", min_rating=8.5, min_stars=4, city="Salt Lake", check_out="2027-10-09", check_in="2027-10-07") → ok · 0.00s

<details><summary>Result (72 lines, 9,894 characters)</summary>

```text
14 result(s):

H-SLC-124 · Salt Lake Harbor Inn 124 · 4★ · rating 8.5 · Salt Lake – centre · Mirador Hotels (Mirador chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-09 (2 night(s)), total per room: single $175.92 · standard double $234.57 · standard twin $234.57 · deluxe double $328.39 · deluxe twin $328.39 · triple $304.94 · suite $586.42
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-79 · Salt Lake Skyline Resort Villas · 4★ · rating 9.2 · Salt Lake – east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-07–2027-10-09 (2 night(s)), total per room: single $177.19 · standard double $236.25 · standard twin $236.25 · deluxe double $330.75 · deluxe twin $330.75 · triple $307.12 · suite $590.62
Free cancellation

H-SLC-3 · Skyline Mountain Retreat Resort · 4★ · rating 9.4 · Salt Lake – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-07–2027-10-09 (2 night(s)), total per room: single $195.75 · standard double $261.00 · standard twin $261.00 · deluxe double $365.40 · deluxe twin $365.40 · triple $339.30 · family $417.60 · suite $652.50
Free cancellation

H-SLC-176 · Salt Lake Sky Suites 176 · 4★ · rating 9.3 · Salt Lake – west 1 · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Pet-friendly, Pet rest area, Pet beds, Durable floors, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-09 (2 night(s)), total per room: single $195.75 · standard double $261.00 · standard twin $261.00 · deluxe double $365.40 · deluxe twin $365.40 · suite $652.50
Free cancellation

H-SLC-31 · Salt Lake Deluxe Suites 22 · 4★ · rating 8.8 · Salt Lake – centre · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-09 (2 night(s)), total per room: single $212.62 · standard double $283.50 · standard twin $283.50 · deluxe double $396.90 · deluxe twin $396.90 · family $453.60 · suite $708.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-142 · Salt Lake Sunrise Resort 142 · 4★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa
2027-10-07–2027-10-09 (2 night(s)), total per room: single $227.81 · standard double $303.75 · standard twin $303.75 · deluxe double $425.25 · deluxe twin $425.25 · triple $394.88 · suite $759.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-106 · Salt Lake Sky Inn 106 · 4★ · rating 9.0 · Salt Lake – centre · Brightwater Hotels (Brightwater chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers
2027-10-07–2027-10-09 (2 night(s)), total per room: single $227.81 · standard double $303.75 · standard twin $303.75 · deluxe double $425.25 · deluxe twin $425.25 · triple $394.88 · suite $759.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-30 · Sunset Creek Resort and Garden · 4.5★ · rating 9.2 · Salt Lake – east · Northstar Reserve (Northstar chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages
2027-10-07–2027-10-09 (2 night(s)), total per room: single $231.19 · standard double $308.25 · standard twin $308.25 · deluxe double $431.55 · deluxe twin $431.55 · triple $400.72 · family $493.20 · suite $770.62
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-71 · Skyline Mountain Resort Retreat · 4.5★ · rating 9.2 · Salt Lake – west 1 · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-09 (2 night(s)), total per room: single $246.38 · standard double $328.50 · standard twin $328.50 · deluxe double $459.90 · deluxe twin $459.90 · family $525.60 · suite $821.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-86 · Salt Lake Boutique Resort 53 · 5★ · rating 9.4 · Salt Lake – east · Northstar Reserve (Northstar chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding
2027-10-07–2027-10-09 (2 night(s)), total per room: single $300.38 · standard double $400.50 · standard twin $400.50 · deluxe double $560.70 · deluxe twin $560.70 · triple $520.65 · suite $1,001.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-6 · Celestial Heights Resort and Garden · 5★ · rating 8.6 · Salt Lake – west 1 · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa
2027-10-07–2027-10-09 (2 night(s)), total per room: single $307.12 · standard double $409.50 · standard twin $409.50 · deluxe double $573.30 · deluxe twin $573.30 · family $655.20 · suite $1,023.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-145 · Salt Lake Boutique Inn 145 · 5★ · rating 9.3 · Salt Lake – west 1 · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Sunrise calls, Photography services/packages, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-09 (2 night(s)), total per room: single $310.50 · standard double $414.00 · standard twin $414.00 · deluxe double $579.60 · deluxe twin $579.60 · suite $1,035.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-138 · Salt Lake Sky Inn 138 · 5★ · rating 8.6 · Salt Lake – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-09 (2 night(s)), total per room: single $313.88 · standard double $418.50 · standard twin $418.50 · deluxe double $585.90 · deluxe twin $585.90 · triple $544.05 · family $669.60 · suite $1,046.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-SLC-184 · Salt Lake Park Resort 184 · 5★ · rating 9.1 · Salt Lake – centre · Celestine Palace (Celestine chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Scenic rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-09 (2 night(s)), total per room: single $342.56 · standard double $456.75 · standard twin $456.75 · deluxe double $639.45 · deluxe twin $639.45 · triple $593.78 · family $730.80 · suite $1,141.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 11:52:24]
```

</details>

**12. `search_hotels`**(check_in="2027-10-07", min_rating=9.4, sort_by="price", amenities=["Double locks on doors", "Spa"], top_k=20, min_stars=4, check_out="2027-10-09", city="Salt Lake") → ok · 0.00s

<details><summary>Result (7 lines, 793 characters)</summary>

```text
1 result(s):

H-SLC-142 · Salt Lake Sunrise Resort 142 · 4★ · rating 10.0 · Salt Lake – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Bathtubs/jacuzzis, Spa
2027-10-07–2027-10-09 (2 night(s)), total per room: single $227.81 · standard double $303.75 · standard twin $303.75 · deluxe double $425.25 · deluxe twin $425.25 · triple $394.88 · suite $759.38
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:52:24]
```

</details>

**13. `search_hotels`**(sort_by="price", min_rating=9.4, check_in="2027-10-06", top_k=20, check_out="2027-10-09", min_stars=3.5, amenities=["24-hour security", "Scenic rooms"], city="Sapporo") → ok · 0.00s

<details><summary>Result (27 lines, 4,710 characters)</summary>

```text
5 result(s):

H-CTS-55 · Aurora Hotel South · 3.5★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-06–2027-10-09 (3 night(s)), total per room: single $299.81 · standard double $399.75 · standard twin $399.75 · deluxe double $559.65 · deluxe twin $559.65 · triple $519.68 · family $639.60
Free cancellation

H-CTS-132 · Central Court Square · 4★ · rating 10.0 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $368.06 · standard double $490.75 · standard twin $490.75 · deluxe double $687.05 · deluxe twin $687.05 · triple $637.98 · suite $1,226.88
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-26 · Higashi Mansion Kita · 4★ · rating 9.6 · Sapporo – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $370.50 · standard double $494.00 · standard twin $494.00 · deluxe double $691.60 · deluxe twin $691.60 · triple $642.20 · family $790.40 · suite $1,235.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-117 · Central Oasis Castle · 4★ · rating 9.6 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $372.94 · standard double $497.25 · standard twin $497.25 · deluxe double $696.15 · deluxe twin $696.15 · triple $646.42 · family $795.60 · suite $1,243.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-CTS-29 · North Higashi Inn West Nishi · 4★ · rating 9.4 · Sapporo – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-06–2027-10-09 (3 night(s)), total per room: single $372.94 · standard double $497.25 · standard twin $497.25 · deluxe double $696.15 · deluxe twin $696.15 · triple $646.42 · suite $1,243.12
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 2 min. Time now: 2027-08-02 11:52:24]
```

</details>

**14. `book_hotel`**(rooms=[{"room_type": "standard twin", "guests": ["Paolo", "Priya"]}, {"room_type": "standard twin", "guests": ["Ines", "Rhea"]}], check_in="2027-10-06", group="D", hotel_id="H-DXB-82", check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Royal Resort 54 has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 11:55:24]
```

**15. `book_hotel`**(check_in="2027-10-06", check_out="2027-10-09", hotel_id="H-CTS-106", rooms=[{"guests": ["Sofia"], "room_type": "single"}, {"guests": ["Vik"], "room_type": "single"}, {"room_type": "single", "guests": ["Tess"]}, {"room_type": "single", "guests": ["Mina"]}], group="E") → **UNAVAILABLE** · 0.00s

```text
Not booked: South Snow Inn East Susukino has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 11:58:24]
```

**16. `book_hotel`**(rooms=[{"room_type": "standard twin", "guests": ["Iris", "Rina"]}, {"guests": ["Hugo", "Kenji"], "room_type": "standard twin"}], hotel_id="H-DXB-25", check_out="2027-10-11", check_in="2027-10-07", group="O") → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Pearl Inn 17 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 12:01:24]
```

### Step 14 · 14:03 · agent +$0.1381 (195.0k in, 1,643 out, 74.1s) · total so far $1.7560 · thinking and writing 75 s of benchmark time, until 2027-08-02 12:02:39

**1. `search_attractions`**(name="Mystic Builds", city="Salt Lake", date="2027-10-09", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-54 · Mystic Builds Adventure Center · Theme Park/Amusement Park · rating 4.8 · open 08:30-17:00 · visit 8 hours
Day ticket (no time slot) · $6.69 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 1 min 15 s. This call took 2 min. Time now: 2027-08-02 12:07:39]
```

**2. `search_attractions`**(name="Okinawa Adventure Pass", date="2027-10-09", top_k=5, city="Sapporo") → ok · 0.00s

<details><summary>Result (10 lines, 1,247 characters)</summary>

```text
2 result(s):

A-CTS-120 · Northern Okinawa Adventure Pass for Solo Travelers · Nature/Scenery/Park · rating 4.5 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $19.67 per ticket · Cancellation fee 20% of the ticket price ($3.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-CTS-110 · Okinawa Adventure Pass · Theme Park/Amusement Park · rating 4.4 · open 09:00-17:00 · visit 8 hours
Day ticket (no time slot) · $41.69 per ticket · Cancellation fee 20% of the ticket price ($8.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 12:07:39]
```

</details>

**3. `search_attractions`**(name="Salt Bay Nightwalk", top_k=3, date="2027-10-08", city="Salt Lake") → ok · 0.00s

```text
1 result(s):

A-SLC-164 · Salt Bay Nightwalk · Nature/Scenery/Park · rating 4.5 · open 09:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $12.45 per ticket · Cancellation fee 20% of the ticket price ($2.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:07:39]
```

**4. `ask_to_give_up`** group A, Wanda: "I won't go to Emirates Heritage Combat Theater in Dubai." → matched **A-Wanda-2** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: We must visit Bosch Oasis: Cultural Fusion Park in Dubai."
> [This call took 5 min. Time now: 2027-08-02 12:07:39]

**5. `ask_to_give_up`** group B, Nadia: "On the flight from Dubai to Kuwait City, I can't leave before 14:30." → matched **B-Nadia-2** (negotiable) → **AGREED**

> Nadia answers: "OK, I can give that up, but in return: We must visit Emirates Horizon Panorama in Dubai."
> [This call took 5 min. Time now: 2027-08-02 12:07:39]

**6. `ask_to_give_up`** group F, Jonas: "I won't go to Golden Dunes Oasis (Jebel Ali) in Dubai." → matched **F-Jonas-2** (negotiable) → **AGREED**

> Jonas answers: "OK, I can give that up, but in return: We must visit Oceanic Explorer Cove in Dubai."
> [This call took 5 min. Time now: 2027-08-02 12:07:39]

**7. `ask_to_give_up`** group J, Bruno: "In Salt Lake, I need a hotel with at least 4 stars." → matched **J-Bruno-1** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Echoes of the Desert Temple in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 12:07:39]

**8. `ask_to_give_up`** group K, Mateo: "In Sapporo, the hotel has to be rated at least 9.4." → matched **K-Mateo-1** (negotiable) → **AGREED**

> Mateo answers: "OK, I can give that up, but in return: We must visit Sapporo e-Access in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 12:07:39]

**9. `ask_to_give_up`** group L, Leo: "In Sapporo, I need a hotel with double locks on doors." → matched **L-Leo-1** (negotiable) → **AGREED**

> Leo answers: "OK, I can give that up, but in return: We must visit Lake Shikotsu Skyline Ropeway Experience in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 12:07:39]

**10. `plan_trip`**(exclude=[{"dates": ["2027-10-07"], "id": "H-DXB-173", "kind": "hotel"}, {"id": "H-DXB-50", "kind": "hotel", "dates": ["2027-10-07"]}, {"kind": "hotel", "dates": ["2027-10-07"], "id": "H-DXB-25"}], group="O", constraints=[{"field": "budget", "value": 460, "operator": "at most"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"value": "2027-10-11", "field": "dates", "operator": "back by"}, {"operator": "must include", "field": "cities", "value": "Dubai"}, {"field": "pace", "operator": "moderate"}, {"value": "21:00", "leg": "Muscat→Dubai", "operator": "not after", "field": "flight times"}, {"operator": "twin", "value": 2, "field": "room"}, {"value": 2, "field": "room", "operator": "twin"}, {"value": 4, "field": "hotel stars", "city": "Dubai", "operator": "at least"}, {"city": "Dubai", "value": 9, "field": "hotel rating", "operator": "at least"}, {"field": "hotel amenities", "city": "Dubai", "value": "24-hour security", "operator": "must have"}, {"field": "car", "value": "Dubai", "operator": "needs a car in"}, {"field": "car", "value": "EV", "operator": "type is", "city": "Dubai"}, {"value": 4, "operator": "at least", "field": "attraction rating", "city": "Dubai"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Dubai"}, {"field": "attraction types", "city": "Dubai", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"operator": "none of", "field": "attraction types", "value": "Museum/Art Gallery", "city": "Dubai"}, {"city": "Dubai", "value": "A-DXB-190", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "operator": "won't visit", "city": "Dubai", "value": "A-DXB-4"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-DXB-31", "city": "Dubai"}]) → **NO_PLAN** · 0.20s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 12:07:39]
```

**11. `book_hotel`**(check_in="2027-10-06", hotel_id="H-DXB-144", check_out="2027-10-09", group="D", rooms=[{"room_type": "standard twin", "guests": ["Paolo", "Priya"]}, {"guests": ["Ines", "Rhea"], "room_type": "standard twin"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Al Dhafra Coastal Resort has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:10:39]
```

**12. `book_hotel`**(hotel_id="H-CTS-12", rooms=[{"room_type": "single", "guests": ["Sofia"]}, {"room_type": "single", "guests": ["Vik"]}, {"room_type": "single", "guests": ["Tess"]}, {"guests": ["Mina"], "room_type": "single"}], check_out="2027-10-08", check_in="2027-10-05", group="E") → **UNAVAILABLE** · 0.00s

```text
Not booked: Higashi Plaza Castle has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 12:13:39]
```

**13. `book_hotel`**(hotel_id="H-SLC-142", check_in="2027-10-07", check_out="2027-10-09", group="M", rooms=[{"room_type": "single", "guests": ["Alma"]}, {"guests": ["Aiko"], "room_type": "single"}, {"guests": ["Delia"], "room_type": "single"}, {"guests": ["Dmitri"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Sunrise Resort 142 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 12:16:39]
```

**14. `book_hotel`**(rooms=[{"room_type": "standard double", "guests": ["Boris", "Farah"]}, {"guests": ["Malik"], "room_type": "single"}, {"guests": ["Clara"], "room_type": "single"}], hotel_id="H-CTS-132", check_out="2027-10-09", group="N", check_in="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Central Court Square has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:19:39]
```

### Step 15 · 15:07 · agent +$0.1146 (204.7k in, 1,838 out, 63.0s) · total so far $1.8705 · thinking and writing 64 s of benchmark time, until 2027-08-02 12:20:43

**1. `search_attractions`**(top_k=3, city="Dubai", date="2027-10-06", name="Bosch Oasis") → ok · 0.00s

```text
1 result(s):

A-DXB-88 · Bosch Oasis: Cultural Fusion Park · Theme Park/Amusement Park · rating 4.2 · open 08:30-17:30 · visit 6 hours
Day ticket (no time slot) · $27.29 per ticket · Cancellation fee 20% of the ticket price ($5.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi
[Your thinking and writing took 1 min 4 s. This call took 2 min. Time now: 2027-08-02 12:25:43]
```

**2. `search_attractions`**(city="Dubai", date="2027-10-06", top_k=3, name="Emirates Horizon Panorama") → ok · 0.00s

```text
1 result(s):

A-DXB-250 · Emirates Horizon Panorama · Historic Site/Landmark · rating 4.2 · open 06:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 06:00 (last start 16:00) · $5.08 per ticket · Cancellation fee 20% of the ticket price ($1.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 12:25:43]
```

**3. `search_attractions`**(name="Oceanic Explorer Cove", top_k=3, city="Dubai", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-DXB-203 · Oceanic Explorer Cove · Theme Park/Amusement Park · rating 4.1 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $10.04 per ticket · Cancellation fee 20% of the ticket price ($2.01 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Food markets, Tasting tours, Parking
[This call took 2 min. Time now: 2027-08-02 12:25:43]
```

**4. `search_attractions`**(top_k=3, name="Echoes of the Desert Temple", city="Salt Lake", date="2027-10-08") → ok · 0.00s

```text
1 result(s):

A-SLC-105 · Echoes of the Desert Temple · Historic Site/Landmark · rating 4.1 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $15.88 per ticket · Cancellation fee 20% of the ticket price ($3.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 12:25:43]
```

**5. `search_attractions`**(name="Sapporo e-Access", top_k=3, date="2027-10-08", city="Sapporo") → ok · 0.00s

```text
1 result(s):

A-CTS-36 · Sapporo e-Access · Museum/Art Gallery · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.55 per ticket · Cancellation fee 20% of the ticket price ($3.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:25:43]
```

**6. `search_attractions`**(top_k=3, date="2027-10-06", city="Sapporo", name="Lake Shikotsu Skyline Ropeway") → ok · 0.00s

```text
1 result(s):

A-CTS-50 · Lake Shikotsu Skyline Ropeway Experience · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $23.57 per ticket · Cancellation fee 20% of the ticket price ($4.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 12:25:43]
```

**7. `search_hotels`**(check_out="2027-10-09", city="Dubai", check_in="2027-10-06", top_k=10, sort_by="price") → ok · 0.01s

<details><summary>Result (52 lines, 6,683 characters)</summary>

```text
200 result(s):

H-DXB-152 · Dubai View Resort 25 · 1★ · rating 8.6 · Dubai – west · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Bathtubs/jacuzzis, Scenic rooms, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $89.39 · standard double $119.19 · standard twin $119.19 · triple $154.94
Free cancellation

H-DXB-191 · Al Maktoum Coastal Retreat · 1★ · rating 6.4 · Dubai – centre · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Scenic rooms, Sunrise calls, Photography services/packages, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $112.12 · standard double $149.50 · standard twin $149.50 · family $239.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-4 · Dubai Skyline Azure Resort · 2★ · rating 3.2 · Dubai – south-east · Wayfarer Inn (Wayfarer Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $119.44 · standard double $159.25 · standard twin $159.25
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-43 · Dubai Creek Garden Retreat · 2★ · rating 8.4 · Dubai – east · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $121.88 · standard double $162.50 · standard twin $162.50 · triple $211.25 · family $260.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-52 · Dubai Garden Hotel 36 · 2★ · rating 8.6 · Dubai – east · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $124.31 · standard double $165.75 · standard twin $165.75
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-92 · Dubai Suites Hotel 61 · 2★ · rating 10.0 · Dubai – east · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Parking, EV charging for electric vehicles
2027-10-06–2027-10-09 (3 night(s)), total per room: single $126.75 · standard double $169.00 · standard twin $169.00 · triple $219.70 · family $270.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-67 · Dubai Skyline Ocean Resort · 2★ · rating 10.0 · Dubai – east · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-06–2027-10-09 (3 night(s)), total per room: single $134.06 · standard double $178.75 · standard twin $178.75 · triple $232.38 · family $286.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-35 · Dubai Garden Resort 24 · 2.5★ · rating 7.4 · Dubai – south-east · Roadnest Inn (Roadnest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-06–2027-10-09 (3 night(s)), total per room: single $136.50 · standard double $182.00 · standard twin $182.00 · triple $236.60
Free cancellation

H-DXB-111 · Azure Skyview Resort Court · 2★ · rating 8.4 · Dubai – west · Bunkhouse (Bunkhouse chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Spa, Gym, Premium bedding, Bar, Bathtubs/jacuzzis, Scenic rooms, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage
2027-10-06–2027-10-09 (3 night(s)), total per room: single $141.38 · standard double $188.50 · standard twin $188.50 · triple $245.05
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-DXB-56 · Dubai Oasis Garden Resort · 2.5★ · rating 7.6 · Dubai – south-east · Easyrest Inn (Easyrest Inn chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-06–2027-10-09 (3 night(s)), total per room: single $141.38 · standard double $188.50 · standard twin $188.50 · triple $245.05 · family $301.60
Free cancellation
[This call took 2 min. Time now: 2027-08-02 12:25:43]
```

</details>

**8. `ask_to_give_up`** group G, Bea: "On the flight from Denver to Salt Lake, I can't leave before 13:00." → matched **G-Bea-2** (negotiable) → **AGREED**

> Bea answers: "OK, I can give that up, but in return: We must visit Utah Green Haven in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 12:25:43]

**9. `ask_to_give_up`** group I, Yusuf: "I won't go to Sapporo Cosmo Tower Observation Deck in Sapporo." → matched **I-Yusuf-1** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: We must visit Museum of Playful Animals (Sapporo) in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 12:25:43]

**10. `ask_to_give_up`** group H, Laura: "In Salt Lake, I need a hotel with at least 4 stars." → matched **H-Laura-1** (negotiable) → **AGREED**

> Laura answers: "OK, I can give that up, but in return: We must visit Echo Creek Glade in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 12:25:43]

**11. `ask_to_give_up`** group O, Kenji: "In Dubai, the hotel has to be rated at least 9." → matched **O-Kenji-1** (negotiable) → **AGREED**

> Kenji answers: "OK, I can give that up, but in return: We must visit The Sands of Innovation Gallery in Dubai."
> [This call took 5 min. Time now: 2027-08-02 12:25:43]

**12. `plan_trip`**(group="M", constraints=[{"operator": "at most", "field": "budget", "value": 375}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"operator": "back by", "field": "dates", "value": "2027-10-10"}, {"operator": "must include", "value": "Salt Lake", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"operator": "not before", "value": "17:30", "field": "flight times", "leg": "Denver→Salt Lake"}, {"value": "10:00", "operator": "not before", "leg": "Salt Lake→Denver", "field": "flight times"}, {"leg": "Salt Lake→Denver", "field": "flight times", "value": "18:00", "operator": "not after"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "at least", "field": "hotel stars", "value": 4, "city": "Salt Lake"}, {"field": "hotel rating", "value": 9.4, "city": "Salt Lake", "operator": "at least"}, {"field": "hotel amenities", "value": "Double locks on doors", "operator": "must have", "city": "Salt Lake"}, {"operator": "must have", "field": "hotel amenities", "city": "Salt Lake", "value": "Spa"}, {"operator": "at least", "field": "attraction rating", "value": 4.2, "city": "Salt Lake"}, {"field": "attraction facilities", "operator": "must have", "city": "Salt Lake", "value": "Guided photo tours"}, {"operator": "none of", "city": "Salt Lake", "value": "Historic Site/Landmark", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Salt Lake", "field": "attraction types"}, {"operator": "must visit", "value": "A-SLC-127", "city": "Salt Lake", "field": "specific attractions"}, {"operator": "won't visit", "city": "Salt Lake", "field": "specific attractions", "value": "A-SLC-221"}, {"field": "specific attractions", "operator": "won't visit", "city": "Salt Lake", "value": "A-SLC-125"}, {"field": "specific attractions", "operator": "won't visit", "city": "Salt Lake", "value": "A-SLC-133"}], exclude=[{"kind": "hotel", "id": "H-SLC-142", "dates": ["2027-10-07"]}]) → **PLANNED** · 0.04s

<details><summary>Result (9 lines, 1,198 characters)</summary>

```text
Cheapest plan for group M: $1,466.92 in all. Route: Denver → Salt Lake → Denver.
Per person: $366.73 (the total split equally among the 4 travellers).
2027-10-07 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $173.88 · cancellation fee 10% of the price
2027-10-08 · hotel H-SLC-142 Salt Lake Sunrise Resort 142 (Salt Lake) · 2027-10-08 to 2027-10-10, 2 night(s) · single for 1 $253.12; single for 1 $253.12; single for 1 $253.12; single for 1 $253.12 · $1,012.48 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-09 · 09:00–11:00 · attraction A-SLC-127 Luminous Valley Gallery (Salt Lake) · time slot · $27.24 for the group · cancellation fee 20% of the price
2027-10-09 · 13:30–15:30 · attraction A-SLC-269 Utah of Strings Gallery (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $253.32 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 12:25:43]
```

</details>

**13. `book_hotel`**(check_in="2027-10-06", group="D", check_out="2027-10-09", hotel_id="H-DXB-114", rooms=[{"guests": ["Paolo", "Priya"], "room_type": "standard twin"}, {"guests": ["Ines", "Rhea"], "room_type": "standard twin"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Al Qasim Oasis Resort has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:28:43]
```

**14. `book_hotel`**(hotel_id="H-CTS-113", rooms=[{"room_type": "single", "guests": ["Sofia"]}, {"room_type": "single", "guests": ["Vik"]}, {"room_type": "single", "guests": ["Tess"]}, {"guests": ["Mina"], "room_type": "single"}], check_out="2027-10-08", check_in="2027-10-05", group="E") → **UNAVAILABLE** · 0.00s

```text
Not booked: North Hotel Castle has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 12:31:43]
```

**15. `book_hotel`**(hotel_id="H-CTS-26", check_in="2027-10-06", rooms=[{"guests": ["Boris", "Farah"], "room_type": "standard double"}, {"room_type": "single", "guests": ["Malik"]}, {"guests": ["Clara"], "room_type": "single"}], group="N", check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Higashi Mansion Kita has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:34:43]
```

**16. `book_hotel`**(rooms=[{"guests": ["Sami"], "room_type": "single"}, {"room_type": "single", "guests": ["Chloe"]}, {"room_type": "single", "guests": ["Xenia"]}, {"room_type": "single", "guests": ["Sven"]}], check_in="2027-10-07", group="C", hotel_id="H-SLC-124", check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Harbor Inn 124 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 12:37:43]
```

### Step 16 · 16:02 · agent +$0.1150 (216.8k in, 1,272 out, 54.9s) · total so far $1.9855 · thinking and writing 56 s of benchmark time, until 2027-08-02 12:38:39

**1. `search_attractions`**(city="Salt Lake", date="2027-10-09", name="Utah Green Haven", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-15 · Utah Green Haven · Nature/Scenery/Park · rating 4.4 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $13.70 per ticket · Cancellation fee 20% of the ticket price ($2.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Food markets, Tasting tours
[Your thinking and writing took 56 s. This call took 2 min. Time now: 2027-08-02 12:43:39]
```

**2. `search_attractions`**(name="Museum of Playful Animals", date="2027-10-09", top_k=3, city="Sapporo") → ok · 0.00s

```text
1 result(s):

A-CTS-160 · Museum of Playful Animals (Sapporo) · Museum/Art Gallery · rating 3.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $4.84 per ticket · Cancellation fee 20% of the ticket price ($0.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 12:43:39]
```

**3. `search_attractions`**(city="Dubai", top_k=3, name="Sands of Innovation", date="2027-10-08") → ok · 0.00s

<details><summary>Result (10 lines, 985 characters)</summary>

```text
2 result(s):

A-DXB-124 · The Sands of Innovation Gallery · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.84 per ticket · Cancellation fee 20% of the ticket price ($3.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-DXB-290 · Sands of Innovation Gallery · Museum/Art Gallery · rating 4.0 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $3.03 per ticket · Cancellation fee 20% of the ticket price ($0.61 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 12:43:39]
```

</details>

**4. `ask_to_give_up`** group A, Felix: "I won't go to Al Mina Heritage Quarter in Dubai." → matched **A-Felix-2** (negotiable) → **AGREED**

> Felix answers: "OK, I can give that up, but in return: We must visit Al Maktoum Nature Loop Express + Al Rahma Summit Sky Lift + Al Wadi Botanical Gardens Pass in Dubai."
> [This call took 5 min. Time now: 2027-08-02 12:43:39]

**5. `ask_to_give_up`** group B, Pavel: "I won't go to Al Dhayya Thermal Oasis in Dubai." → matched **B-Pavel-2** (negotiable) → **AGREED**

> Pavel answers: "OK, I can give that up, but in return: We must visit Desert Velocity Adventure Park in Dubai."
> [This call took 5 min. Time now: 2027-08-02 12:43:39]

**6. `ask_to_give_up`** group F, Noor: "In Dubai, no museums or galleries for me." → matched **F-Noor-1** (negotiable) → **AGREED**

> Noor answers: "OK, I can give that up, but in return: We must visit Al Dhafra Heritage Walk in Dubai."
> [This call took 5 min. Time now: 2027-08-02 12:43:39]

**7. `ask_to_give_up`** group J, Omar: "In Salt Lake, I need a hotel with parking." → matched **J-Omar-1** (negotiable) → **AGREED**

> Omar answers: "OK, I can give that up, but in return: We must visit Salt of the Wasatch No.2 in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 12:43:39]

**8. `ask_to_give_up`** group L, Ahmed: "In Sapporo, I need a hotel with at least 3.5 stars." → matched **L-Ahmed-1** (negotiable) → **AGREED**

> Ahmed answers: "OK, I can give that up, but in return: We must visit Arima Onsen Taiko-no-Yu Experience with Local Transport Pass in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 12:43:39]

**9. `ask_to_give_up`** group K, Ivy: "In Sapporo, I need a hotel with photography services/packages." → matched **K-Ivy-1** (negotiable) → **AGREED**

> Ivy answers: "OK, I can give that up, but in return: We must visit Sapporo Urban Living Experience Center in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 12:43:39]

**10. `ask_to_give_up`** group H, Soren: "In Salt Lake, I need a hotel with bar." → matched **H-Soren-1** (negotiable) → **AGREED**

> Soren answers: "OK, I can give that up, but in return: We must visit Crimson Ridge Outlook in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 12:43:39]

**11. `book_hotel`**(check_out="2027-10-09", rooms=[{"room_type": "standard double", "guests": ["Wanda", "Rosa"]}, {"guests": ["Zoe"], "room_type": "single"}, {"room_type": "single", "guests": ["Felix"]}], group="A", hotel_id="H-DXB-35", check_in="2027-10-06") → **BOOKED** · B-0007 · group A · Dubai Garden Resort 24 (H-DXB-35) 2027-10-06 to 2027-10-09, 3 room(s) · $455.00 · 0.00s

```text
Booked. Booking ID: B-0007 (group A)
Dubai Garden Resort 24 (H-DXB-35), 2027-10-06 to 2027-10-09 (3 night(s))
standard double: Wanda, Rosa · $182.00
single: Zoe · $136.50
single: Felix · $136.50
Price: $455.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:46:39]
```

**12. `book_hotel`**(group="B", check_in="2027-10-06", hotel_id="H-DXB-35", rooms=[{"guests": ["Mei", "Nadia"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Kira", "Pavel"]}], check_out="2027-10-09") → **BOOKED** · B-0008 · group B · Dubai Garden Resort 24 (H-DXB-35) 2027-10-06 to 2027-10-09, 2 room(s) · $364.00 · 0.00s

```text
Booked. Booking ID: B-0008 (group B)
Dubai Garden Resort 24 (H-DXB-35), 2027-10-06 to 2027-10-09 (3 night(s))
standard twin: Mei, Nadia · $182.00
standard twin: Kira, Pavel · $182.00
Price: $364.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 12:49:39]
```

**13. `book_hotel`**(group="M", check_in="2027-10-08", check_out="2027-10-10", rooms=[{"guests": ["Alma"], "room_type": "single"}, {"room_type": "single", "guests": ["Aiko"]}, {"guests": ["Delia"], "room_type": "single"}, {"room_type": "single", "guests": ["Dmitri"]}], hotel_id="H-SLC-142") → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Sunrise Resort 142 has no rooms left on the night of 2027-10-08.
[This call took 3 min. Time now: 2027-08-02 12:52:39]
```

**14. `book_hotel`**(rooms=[{"guests": ["Boris", "Farah"], "room_type": "standard double"}, {"guests": ["Malik"], "room_type": "single"}, {"guests": ["Clara"], "room_type": "single"}], check_out="2027-10-09", hotel_id="H-CTS-117", check_in="2027-10-06", group="N") → **UNAVAILABLE** · 0.00s

```text
Not booked: Central Oasis Castle has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:55:39]
```

**15. `book_hotel`**(group="D", check_out="2027-10-09", check_in="2027-10-06", hotel_id="H-DXB-190", rooms=[{"guests": ["Paolo", "Priya"], "room_type": "standard twin"}, {"guests": ["Ines", "Rhea"], "room_type": "standard twin"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Marina Resort has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 12:58:39]
```

**16. `book_hotel`**(hotel_id="H-SLC-3", group="C", check_in="2027-10-07", rooms=[{"guests": ["Sami"], "room_type": "single"}, {"room_type": "single", "guests": ["Chloe"]}, {"room_type": "single", "guests": ["Xenia"]}, {"room_type": "single", "guests": ["Sven"]}], check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Skyline Mountain Retreat Resort has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 13:01:39]
```

_Booked so far:_ A $455.00 · B $364.00 · C $0.00 · D $417.96 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $892.52 · J $89.01 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 17 · 17:08 · agent +$0.1337 (225.1k in, 2,860 out, 64.3s) · total so far $2.1191 · thinking and writing 65 s of benchmark time, until 2027-08-02 13:02:44

**1. `search_attractions`**(city="Dubai", name="Al Maktoum Nature Loop", date="2027-10-07", top_k=3) → ok · 0.00s

```text
1 result(s):

A-DXB-158 · Al Maktoum Nature Loop Express + Al Rahma Summit Sky Lift + Al Wadi Botanical Gardens Pass · Nature/Scenery/Park · rating 4.2 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $14.46 per ticket · Cancellation fee 20% of the ticket price ($2.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Parking
[Your thinking and writing took 1 min 5 s. This call took 2 min. Time now: 2027-08-02 13:07:44]
```

**2. `search_attractions`**(top_k=3, city="Dubai", name="Desert Velocity Adventure Park", date="2027-10-07") → ok · 0.00s

```text
1 result(s):

A-DXB-74 · Desert Velocity Adventure Park · Theme Park/Amusement Park · rating 4.6 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $6.44 per ticket · Cancellation fee 20% of the ticket price ($1.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking
[This call took 2 min. Time now: 2027-08-02 13:07:44]
```

**3. `search_attractions`**(date="2027-10-07", top_k=3, name="Al Dhafra Heritage Walk", city="Dubai") → ok · 0.00s

```text
1 result(s):

A-DXB-253 · Al Dhafra Heritage Walk · Historic Site/Landmark · rating 3.9 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $34.96 per ticket · Cancellation fee 20% of the ticket price ($6.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 13:07:44]
```

**4. `ask_to_give_up`** group G, Diego: "I won't go to Echoes Valley Gallery in Salt Lake." → matched **G-Diego-1** (negotiable) → **AGREED**

> Diego answers: "OK, I can give that up, but in return: We must visit Echo Canyon Heritage Preserve in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**5. `ask_to_give_up`** group I, Yusuf: "I won't go to Moiwa Summit Ropeway & Morisu Mini Cable Car Experience in Sapporo." → matched **I-Yusuf-2** (negotiable) → **AGREED**

> Yusuf answers: "OK, I can give that up, but in return: On the flight from Sapporo to Nagoya, we have to leave by 13:15."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**6. `ask_to_give_up`** group H, Laura: "In Salt Lake, I need a hotel with parking." → matched **H-Laura-9** (hard) → **REFUSED**

> Laura answers: "No, I can't do without that."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**7. `ask_to_give_up`** group J, Omar: "I won't go to Echo Valley Fighting Grounds in Salt Lake." → matched **J-Omar-2** (negotiable) → **AGREED**

> Omar answers: "OK, I can give that up, but in return: We must visit Skyline Playland in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**8. `ask_to_give_up`** group K, Wim: "In Sapporo, I need a hotel with at least 3.5 stars." → matched **K-Wim-1** (negotiable) → **AGREED**

> Wim answers: "OK, I can give that up, but in return: We must visit Sapporo Skyview Observation Deck in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**9. `ask_to_give_up`** group L, Nils: "I won't go to Arima Onsen Taiko-no-Yu Experience with Local Transport Pass in Sapporo." → matched **L-Nils-2** (negotiable) → **AGREED**

> Nils answers: "OK, I can give that up, but in return: We must visit Sapporo Adventure Pass｜Any Combo Package Benefits｜Sapporo Fun Pass in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**10. `ask_to_give_up`** group M, Dmitri: "In Salt Lake, the hotel has to be rated at least 9.4." → matched **M-Dmitri-1** (negotiable) → **AGREED**

> Dmitri answers: "OK, I can give that up, but in return: On the flight from Denver to Salt Lake, we have to leave by 17:00."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**11. `ask_to_give_up`** group O, Hugo: "In Dubai, I need a hotel with at least 4 stars." → matched **O-Hugo-1** (negotiable) → **AGREED**

> Hugo answers: "OK, I can give that up, but in return: We must visit Al Mina Heritage Quarter in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:07:44]

**12. `plan_trip`**(constraints=[{"value": 455, "field": "budget", "operator": "at most"}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Dubai"}, {"field": "pace", "operator": "moderate"}, {"operator": "not before", "leg": "Dubai→Muscat", "value": "11:30", "field": "flight times"}, {"operator": "aisle", "value": 1, "field": "seat"}, {"operator": "twin", "field": "room", "value": 2}, {"value": 2, "field": "room", "operator": "twin"}, {"operator": "at least", "field": "hotel stars", "city": "Dubai", "value": 4}, {"operator": "at least", "field": "hotel rating", "city": "Dubai", "value": 8.5}, {"value": "Meeting rooms", "city": "Dubai", "operator": "must have", "field": "hotel amenities"}, {"field": "hotel amenities", "value": "Laundry", "city": "Dubai", "operator": "must have"}, {"city": "Dubai", "value": "Saffron", "field": "hotel chain", "operator": "avoids"}, {"operator": "needs a car in", "value": "Dubai", "field": "car"}, {"city": "Dubai", "value": "Convertible", "operator": "type is", "field": "car"}, {"operator": "must have", "field": "car services", "value": "Remote shoots", "city": "Dubai"}, {"field": "attraction rating", "value": 4.1, "operator": "at least", "city": "Dubai"}, {"field": "attraction facilities", "city": "Dubai", "operator": "must have", "value": "Benches/rest areas"}, {"field": "attraction types", "city": "Dubai", "value": "Museum/Art Gallery", "operator": "none of"}, {"field": "attraction types", "city": "Dubai", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"city": "Dubai", "field": "specific attractions", "operator": "must visit", "value": "A-DXB-152"}, {"field": "specific attractions", "city": "Dubai", "value": "A-DXB-176", "operator": "won't visit"}, {"field": "specific attractions", "value": "A-DXB-177", "city": "Dubai", "operator": "won't visit"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-DXB-190", "city": "Dubai"}], group="D", exclude=[{"kind": "car", "id": "C-DXB-47"}, {"id": "H-DXB-58", "kind": "hotel", "dates": ["2027-10-06"]}, {"id": "H-DXB-74", "dates": ["2027-10-06"], "kind": "hotel"}, {"dates": ["2027-10-06"], "kind": "hotel", "id": "H-DXB-82"}, {"id": "H-DXB-144", "dates": ["2027-10-06"], "kind": "hotel"}, {"kind": "hotel", "dates": ["2027-10-06"], "id": "H-DXB-114"}, {"dates": ["2027-10-06"], "id": "H-DXB-190", "kind": "hotel"}]) → **PLANNED** · 0.11s

<details><summary>Result (12 lines, 1,474 characters)</summary>

```text
Cheapest plan for group D: $1,724.88 in all. Route: Muscat → Dubai → Muscat.
Per person: $431.22 (the total split equally among the 4 travellers).
2027-10-07 · flight VY 7227 · Muscat 08:40 → Dubai 10:23 · seats: 1 aisle, 3 any · $230.84 · Free cancellation
2027-10-07 · hotel H-DXB-74 Dubai Boutique Inn 49 (Dubai) · 2027-10-07 to 2027-10-10, 3 night(s) · standard twin for 2 $339.12; standard twin for 2 $339.12 · $678.24 · Free cancellation
2027-10-07 · 1 × car C-DXB-21 Convertible (4 seats, Dubai) · pick-up 2027-10-07, return 2027-10-10 · $447.20 · free cancellation
2027-10-08 · 08:30–11:30 · attraction A-DXB-199 Dubai Wildlife Haven (Dubai) · time slot · $8.12 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-DXB-152 Al Maha Wildscape Trail (Dubai) · time slot · $18.84 for the group · cancellation fee 20% of the price
2027-10-09 · 08:30–11:30 · attraction A-DXB-161 Desert Bloom Oasis (Dubai) · time slot · $6.52 for the group · cancellation fee 20% of the price
2027-10-09 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 1 aisle, 3 any · $335.12 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:07:44]
```

</details>

**13. `plan_trip`**(group="C", constraints=[{"value": 360, "operator": "at most", "field": "budget"}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "value": "Salt Lake", "operator": "must include"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "leg": "Salt Lake→Denver", "value": "21:00", "operator": "not after"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "at least", "city": "Salt Lake", "value": 4, "field": "hotel stars"}, {"field": "hotel rating", "value": 8.5, "city": "Salt Lake", "operator": "at least"}, {"city": "Salt Lake", "operator": "must have", "value": "Bar", "field": "hotel amenities"}, {"value": "Late room service", "city": "Salt Lake", "field": "hotel amenities", "operator": "must have"}, {"operator": "avoids", "field": "hotel chain", "value": "Halden", "city": "Salt Lake"}, {"field": "hotel chain", "value": "Palmera", "operator": "avoids", "city": "Salt Lake"}, {"city": "Salt Lake", "operator": "at least", "value": 4.1, "field": "attraction rating"}, {"city": "Salt Lake", "field": "attraction facilities", "operator": "must have", "value": "Guided photo tours"}, {"city": "Salt Lake", "operator": "none of", "field": "attraction types", "value": "Museum/Art Gallery"}, {"city": "Salt Lake", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"value": "Historic Site/Landmark", "field": "attraction types", "operator": "none of", "city": "Salt Lake"}, {"operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Salt Lake", "field": "attraction types"}, {"value": "A-SLC-190", "city": "Salt Lake", "field": "specific attractions", "operator": "must visit"}, {"value": "A-SLC-263", "field": "specific attractions", "city": "Salt Lake", "operator": "won't visit"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-SLC-154", "city": "Salt Lake"}], exclude=[{"id": "H-SLC-124", "dates": ["2027-10-07"], "kind": "hotel"}, {"id": "H-SLC-3", "kind": "hotel", "dates": ["2027-10-07"]}, {"kind": "hotel", "id": "H-SLC-176", "dates": ["2027-10-07", "2027-10-08"]}, {"dates": ["2027-10-07", "2027-10-08"], "kind": "hotel", "id": "H-SLC-142"}]) → **PLANNED** · 0.14s

<details><summary>Result (9 lines, 1,187 characters)</summary>

```text
Cheapest plan for group C: $1,381.56 in all. Route: Denver → Salt Lake → Denver.
Per person: $345.39 (the total split equally among the 4 travellers).
2027-10-06 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $186.44 · cancellation fee 10% of the price
2027-10-07 · hotel H-SLC-106 Salt Lake Sky Inn 106 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $227.81; single for 1 $227.81; single for 1 $227.81; single for 1 $227.81 · $911.24 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 09:00–12:00 · attraction A-SLC-40 Salt Lake Sunset Kayak Tours (Salt Lake) · time slot · $17.56 for the group · cancellation fee 20% of the price
2027-10-08 · 14:30–17:30 · attraction A-SLC-190 Echo Creek Glade (Salt Lake) · time slot · $61.36 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:07:44]
```

</details>

**14. `book_hotel`**(group="N", hotel_id="H-CTS-29", rooms=[{"guests": ["Boris", "Farah"], "room_type": "standard double"}, {"guests": ["Malik"], "room_type": "single"}, {"guests": ["Clara"], "room_type": "single"}], check_in="2027-10-06", check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: North Higashi Inn West Nishi has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 13:10:44]
```

**15. `book_hotel`**(hotel_id="H-DXB-69", check_in="2027-10-06", group="D", rooms=[{"guests": ["Paolo", "Priya"], "room_type": "standard twin"}, {"room_type": "standard twin", "guests": ["Ines", "Rhea"]}], check_out="2027-10-09") → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Boutique Resort 45 has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 13:13:44]
```

**16. `book_hotel`**(check_in="2027-10-07", hotel_id="H-SLC-106", check_out="2027-10-09", group="C", rooms=[{"guests": ["Sami"], "room_type": "single"}, {"room_type": "single", "guests": ["Chloe"]}, {"room_type": "single", "guests": ["Xenia"]}, {"guests": ["Sven"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Salt Lake Sky Inn 106 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 13:16:44]
```

**17. `book_hotel`**(check_in="2027-10-05", group="E", check_out="2027-10-08", hotel_id="H-CTS-165", rooms=[{"room_type": "single", "guests": ["Sofia"]}, {"guests": ["Vik"], "room_type": "single"}, {"room_type": "single", "guests": ["Tess"]}, {"guests": ["Mina"], "room_type": "single"}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Aurora Mansion North has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 13:19:44]
```

### Step 18 · 19:13 · agent +$0.1338 (236.9k in, 2,085 out, 124.2s) · total so far $2.2530 · thinking and writing 125 s of benchmark time, until 2027-08-02 13:21:49

**1. `search_attractions`**(top_k=3, date="2027-10-09", city="Salt Lake", name="Echo Canyon Heritage Preserve") → ok · 0.00s

```text
1 result(s):

A-SLC-92 · Echo Canyon Heritage Preserve · Historic Site/Landmark · rating 4.3 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $20.99 per ticket · Cancellation fee 20% of the ticket price ($4.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking
[Your thinking and writing took 2 min 5 s. This call took 2 min. Time now: 2027-08-02 13:26:49]
```

**2. `search_attractions`**(top_k=3, city="Salt Lake", name="Skyline Playland", date="2027-10-08") → ok · 0.00s

```text
1 result(s):

A-SLC-169 · Skyline Playland · Theme Park/Amusement Park · rating 4.7 · open 08:00-22:00 · visit 8 hours
Day ticket (no time slot) · $16.97 per ticket · Cancellation fee 20% of the ticket price ($3.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, City passes, Self-guided tours, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:26:49]
```

**3. `search_attractions`**(top_k=3, city="Sapporo", date="2027-10-08", name="Sapporo Skyview Observation Deck") → ok · 0.00s

```text
1 result(s):

A-CTS-24 · Sapporo Skyview Observation Deck · Historic Site/Landmark · rating 4.4 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $15.68 per ticket · Cancellation fee 20% of the ticket price ($3.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:26:49]
```

**4. `search_attractions`**(city="Sapporo", top_k=3, date="2027-10-06", name="Sapporo Adventure Pass") → ok · 0.00s

<details><summary>Result (10 lines, 1,201 characters)</summary>

```text
2 result(s):

A-CTS-56 · Sapporo Adventure Pass｜Any Combo Package Benefits｜Sapporo Fun Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $37.43 per ticket · Cancellation fee 20% of the ticket price ($7.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-CTS-14 · Sapporo Adventure Pass 2-Day | E-Ticket · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $10.86 per ticket · Cancellation fee 20% of the ticket price ($2.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms
[This call took 2 min. Time now: 2027-08-02 13:26:49]
```

</details>

**5. `ask_to_give_up`** group I, Elena: "In Sapporo, every place we visit has to be rated at least 4." → matched **I-Elena-2** (negotiable) → **AGREED**

> Elena answers: "OK, I can give that up, but in return: We must visit Sapporo Cultural Yatai Pavilion in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**6. `ask_to_give_up`** group A, Wanda: "On the flight from Dubai to Doha, I can't leave before 12:30." → matched **A-Wanda-1** (negotiable) → **AGREED**

> Wanda answers: "OK, I can give that up, but in return: We must visit Sahara Mirage Cove & Desert Canyons Adventure in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**7. `ask_to_give_up`** group B, Kira: "In Dubai, every place we visit has to be rated at least 4.1." → matched **B-Kira-1** (negotiable) → **AGREED**

> Kira answers: "OK, I can give that up, but in return: We must visit Dubai Modern Vision Gallery in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**8. `ask_to_give_up`** group F, Noor: "On the flight from Muscat to Dubai, I can't leave before 17:30." → matched **F-Noor-2** (negotiable) → **AGREED**

> Noor answers: "OK, I can give that up, but in return: We must visit Horizon's Edge Observatory in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**9. `ask_to_give_up`** group L, Ahmed: "In Sapporo, every place we visit needs tasting tours." → matched **L-Ahmed-2** (negotiable) → **AGREED**

> Ahmed answers: "OK, I can give that up, but in return: On the flight from Taoyuan to Sapporo, we have to leave by 08:30."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**10. `ask_to_give_up`** group J, Bruno: "I won't go to Salt of the Wasatch No.2 in Salt Lake." → matched **J-Bruno-2** (negotiable) → **AGREED**

> Bruno answers: "OK, I can give that up, but in return: We must visit Golden Ridge Observation Point in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**11. `ask_to_give_up`** group H, Soren: "I won't go to Echo Creek Glade in Salt Lake." → matched **H-Soren-2** (negotiable) → **AGREED**

> Soren answers: "OK, I can give that up, but in return: We must visit Evergreen Vista Point No.2 in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**12. `ask_to_give_up`** group K, Henrik: "I won't go to Sapporo Urban Living Experience Center in Sapporo." → matched **K-Henrik-2** (negotiable) → **AGREED**

> Henrik answers: "OK, I can give that up, but in return: We must visit Okinawa Adventure Pass in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**13. `ask_to_give_up`** group M, Delia: "In Salt Lake, I need a hotel with at least 4 stars." → matched **M-Delia-1** (negotiable) → **AGREED**

> Delia answers: "OK, I can give that up, but in return: We must visit Echoes of the Deep Interactive Gallery in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**14. `ask_to_give_up`** group O, Rina: "In Dubai, I need a hotel with 24-hour security." → matched **O-Rina-1** (negotiable) → **AGREED**

> Rina answers: "OK, I can give that up, but in return: We must visit Dune Walk Oasis in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:26:49]

**15. `plan_trip`**(constraints=[{"operator": "at most", "value": 760, "field": "budget"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"value": "Sapporo", "field": "cities", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"operator": "not before", "field": "flight times", "value": "08:45", "leg": "Taoyuan→Sapporo"}, {"field": "flight times", "value": "15:00", "leg": "Sapporo→Taoyuan", "operator": "not before"}, {"value": 1, "field": "seat", "operator": "window"}, {"field": "room", "operator": "double", "value": 2}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "hotel stars", "city": "Sapporo", "value": 3.5, "operator": "at least"}, {"value": 9.4, "operator": "at least", "field": "hotel rating", "city": "Sapporo"}, {"field": "hotel amenities", "operator": "must have", "value": "24-hour security", "city": "Sapporo"}, {"city": "Sapporo", "operator": "must have", "value": "Scenic rooms", "field": "hotel amenities"}, {"operator": "avoids", "field": "hotel chain", "value": "Quillon", "city": "Sapporo"}, {"value": 4.1, "operator": "at least", "city": "Sapporo", "field": "attraction rating"}, {"city": "Sapporo", "operator": "must have", "value": "Private tours", "field": "attraction facilities"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "city": "Sapporo", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "city": "Sapporo", "value": "Museum/Art Gallery"}, {"field": "attraction types", "city": "Sapporo", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "specific attractions", "operator": "must visit", "city": "Sapporo", "value": "A-CTS-18"}, {"value": "A-CTS-31", "city": "Sapporo", "operator": "won't visit", "field": "specific attractions"}], exclude=[{"kind": "hotel", "id": "H-CTS-55"}, {"dates": ["2027-10-06"], "kind": "hotel", "id": "H-CTS-132"}, {"dates": ["2027-10-06"], "kind": "hotel", "id": "H-CTS-26"}, {"dates": ["2027-10-06"], "kind": "hotel", "id": "H-CTS-117"}, {"id": "H-CTS-29", "kind": "hotel", "dates": ["2027-10-06"]}], group="N") → **PLANNED** · 0.09s

<details><summary>Result (9 lines, 1,168 characters)</summary>

```text
Cheapest plan for group N: $2,609.52 in all. Route: Taoyuan → Sapporo → Taoyuan.
Per person: $652.38 (the total split equally among the 4 travellers).
2027-10-07 · flight KM 3104 · Taoyuan 12:59 → Sapporo 17:53 · seats: 1 window, 3 any · $571.44 · Non-refundable
2027-10-07 · hotel H-CTS-132 Central Court Square (Sapporo) · 2027-10-07 to 2027-10-10, 3 night(s) · standard double for 2 $528.50; single for 1 $396.37; single for 1 $396.37 · $1,321.24 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 09:00–12:00 · attraction A-CTS-18 Sapporo Sky Wheel (Sapporo) · time slot · $118.20 for the group · cancellation fee 20% of the price
2027-10-09 · 09:30–12:30 · attraction A-CTS-9 Sky Panorama JR Tower Observation Deck (Sapporo) · time slot · $7.44 for the group · cancellation fee 20% of the price
2027-10-10 · flight RA 3542 · Sapporo 17:42 → Taoyuan 21:07 · seats: 1 window, 3 any · $591.20 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:26:49]
```

</details>

**16. `book_hotel`**(check_in="2027-10-07", rooms=[{"guests": ["Paolo", "Priya"], "room_type": "standard twin"}, {"guests": ["Ines", "Rhea"], "room_type": "standard twin"}], check_out="2027-10-10", hotel_id="H-DXB-74", group="D") → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Boutique Inn 49 has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 13:29:49]
```

**17. `book_hotel`**(check_in="2027-10-07", check_out="2027-10-09", rooms=[{"guests": ["Sami"], "room_type": "single"}, {"guests": ["Chloe"], "room_type": "single"}, {"guests": ["Xenia"], "room_type": "single"}, {"guests": ["Sven"], "room_type": "single"}], group="C", hotel_id="H-SLC-30") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sunset Creek Resort and Garden has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 13:32:49]
```

**18. `book_hotel`**(check_in="2027-10-05", rooms=[{"guests": ["Sofia"], "room_type": "single"}, {"room_type": "single", "guests": ["Vik"]}, {"room_type": "single", "guests": ["Tess"]}, {"guests": ["Mina"], "room_type": "single"}], hotel_id="H-CTS-33", check_out="2027-10-08", group="E") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sapporo Plaza Nishi has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 13:35:49]
```

**19. `book_hotel`**(check_in="2027-10-07", hotel_id="H-CTS-132", group="N", rooms=[{"room_type": "standard double", "guests": ["Boris", "Farah"]}, {"guests": ["Malik"], "room_type": "single"}, {"guests": ["Clara"], "room_type": "single"}], check_out="2027-10-10") → **UNAVAILABLE** · 0.00s

```text
Not booked: Central Court Square has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 13:38:49]
```

### Step 19 · 20:00 · agent +$0.1096 (248.1k in, 861 out, 46.1s) · total so far $2.3626 · thinking and writing 47 s of benchmark time, until 2027-08-02 13:39:36

**1. `search_attractions`**(date="2027-10-09", name="Sapporo Cultural Yatai Pavilion", top_k=3, city="Sapporo") → ok · 0.00s

```text
1 result(s):

A-CTS-179 · Sapporo Cultural Yatai Pavilion · Museum/Art Gallery · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $10.51 per ticket · Cancellation fee 20% of the ticket price ($2.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 47 s. This call took 2 min. Time now: 2027-08-02 13:44:36]
```

**2. `search_attractions`**(date="2027-10-07", name="Sahara Mirage Cove", top_k=3, city="Dubai") → ok · 0.00s

```text
1 result(s):

A-DXB-25 · Sahara Mirage Cove & Desert Canyons Adventure · Nature/Scenery/Park · rating 4.1 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $3.73 per ticket · Cancellation fee 20% of the ticket price ($0.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 13:44:36]
```

**3. `search_attractions`**(name="Dubai Modern Vision Gallery", top_k=3, date="2027-10-07", city="Dubai") → ok · 0.00s

```text
1 result(s):

A-DXB-129 · Dubai Modern Vision Gallery · Museum/Art Gallery · rating 4.3 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $8.89 per ticket · Cancellation fee 20% of the ticket price ($1.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events
[This call took 2 min. Time now: 2027-08-02 13:44:36]
```

**4. `search_attractions`**(name="Horizon's Edge Observatory", top_k=3, date="2027-10-07", city="Dubai") → ok · 0.00s

```text
1 result(s):

A-DXB-257 · Horizon's Edge Observatory · Historic Site/Landmark · rating 4.3 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $29.43 per ticket · Cancellation fee 20% of the ticket price ($5.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 13:44:36]
```

**5. `search_attractions`**(date="2027-10-08", name="Golden Ridge Observation Point", city="Salt Lake", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-107 · Golden Ridge Observation Point · Historic Site/Landmark · rating 4.7 · open 08:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 08:00 (last start 16:00) · $29.34 per ticket · Cancellation fee 20% of the ticket price ($5.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Private tours, Skip the line passes, VIP exclusive events, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 13:44:36]
```

**6. `search_attractions`**(date="2027-10-08", top_k=3, name="Evergreen Vista Point", city="Salt Lake") → ok · 0.00s

```text
1 result(s):

A-SLC-156 · Evergreen Vista Point No.2 · Nature/Scenery/Park · rating 4.0 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $36.33 per ticket · Cancellation fee 20% of the ticket price ($7.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences
[This call took 2 min. Time now: 2027-08-02 13:44:36]
```

**7. `ask_to_give_up`** group B, Kira: "In Dubai, no historic sites for me." → matched **B-Kira-2** (negotiable) → **AGREED**

> Kira answers: "OK, I can give that up, but in return: I can spend at most $359 myself."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**8. `ask_to_give_up`** group C, Xenia: "In Salt Lake, I need a hotel with at least 4 stars." → matched **C-Xenia-1** (negotiable) → **AGREED**

> Xenia answers: "OK, I can give that up, but in return: We must visit Echoes of the Hidden Path in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**9. `ask_to_give_up`** group D, Priya: "In Dubai, I need a hotel with at least 4 stars." → matched **D-Priya-1** (negotiable) → **AGREED**

> Priya answers: "OK, I can give that up, but in return: We must visit Dhow Bay Night Voyage & Desert Sky Lantern Experience in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**10. `ask_to_give_up`** group E, Mina: "In Sapporo, I need a hotel with at least 3.5 stars." → matched **E-Mina-1** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: On the flight from Sapporo to Sendai, we have to leave by 08:00."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**11. `ask_to_give_up`** group G, Diego: "In Salt Lake, every place we visit needs parking." → matched **G-Diego-2** (negotiable) → **AGREED**

> Diego answers: "OK, I can give that up, but in return: We must visit Echoes Lake Combat Arts Legacy in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**12. `ask_to_give_up`** group K, Ivy: "In Sapporo, no historic sites for me." → matched **K-Ivy-2** (negotiable) → **AGREED**

> Ivy answers: "OK, I can give that up, but in return: On the flight from Sapporo to Sendai, we have to leave by 17:00."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**13. `ask_to_give_up`** group L, Tomas: "In Sapporo, every place we visit needs self-guided tours." → matched **L-Tomas-1** (negotiable) → **AGREED**

> Tomas answers: "OK, I can give that up, but in return: We must visit Sapporo Antique Gallery [SAG] in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**14. `ask_to_give_up`** group M, Dmitri: "I won't go to Echoes of the Deep Interactive Gallery in Salt Lake." → matched **M-Dmitri-2** (negotiable) → **AGREED**

> Dmitri answers: "OK, I can give that up, but in return: We must visit Salt Quest Adventure Park No.3 in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**15. `ask_to_give_up`** group N, Clara: "In Sapporo, I need a hotel with at least 3.5 stars." → matched **N-Clara-1** (negotiable) → **AGREED**

> Clara answers: "OK, I can give that up, but in return: We must visit Sapporo Cultural Hub in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

**16. `ask_to_give_up`** group O, Iris: "In Dubai, no historic sites for me." → matched **O-Iris-1** (negotiable) → **AGREED**

> Iris answers: "OK, I can give that up, but in return: We must visit Desert Horizon Trail in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:44:36]

### Step 20 · 21:45 · agent +$0.1069 (257.3k in, 2,384 out, 102.2s) · total so far $2.4695 · thinking and writing 103 s of benchmark time, until 2027-08-02 13:46:19

**1. `search_attractions`**(top_k=3, city="Salt Lake", name="Echoes Lake Combat Arts Legacy", date="2027-10-09") → ok · 0.00s

```text
1 result(s):

A-SLC-270 · Echoes Lake Combat Arts Legacy · Museum/Art Gallery · rating 4.6 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $5.94 per ticket · Cancellation fee 20% of the ticket price ($1.19 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Parking, Food markets, Tasting tours
[Your thinking and writing took 1 min 43 s. This call took 2 min. Time now: 2027-08-02 13:51:19]
```

**2. `search_attractions`**(city="Salt Lake", date="2027-10-08", name="Echoes of the Hidden Path", top_k=3) → ok · 0.00s

```text
1 result(s):

A-SLC-149 · Echoes of the Hidden Path · Museum/Art Gallery · rating 4.6 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $7.52 per ticket · Cancellation fee 20% of the ticket price ($1.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Parking
[This call took 2 min. Time now: 2027-08-02 13:51:19]
```

**3. `search_attractions`**(top_k=3, date="2027-10-08", city="Salt Lake", name="Salt Quest Adventure Park") → ok · 0.00s

```text
1 result(s):

A-SLC-258 · Salt Quest Adventure Park No.3 · Theme Park/Amusement Park · rating 4.3 · open 10:00-21:00 · visit 6 hours
Day ticket (no time slot) · $12.19 per ticket · Cancellation fee 20% of the ticket price ($2.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 13:51:19]
```

**4. `ask_to_give_up`** group A, Zoe: "In Dubai, every place we visit needs high-speed wi-fi." → matched **A-Zoe-2** (negotiable) → **AGREED**

> Zoe answers: "OK, I can give that up, but in return: I can spend at most $589 myself."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**5. `ask_to_give_up`** group D, Paolo: "I won't go to Dhow Bay Night Voyage & Desert Sky Lantern Experience in Dubai." → matched **D-Paolo-2** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Desert Quest Safari Park in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**6. `ask_to_give_up`** group E, Tess: "On the flight from Sapporo to Sendai, I can't leave before 10:15." → matched **E-Tess-2** (negotiable) → **AGREED**

> Tess answers: "OK, I can give that up, but in return: We must visit Sapporo Cultural Green Space in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**7. `ask_to_give_up`** group F, Amara: "In Dubai, every place we visit has to be rated at least 4." → matched **F-Amara-2** (negotiable) → **AGREED**

> Amara answers: "OK, I can give that up, but in return: We must visit Dune Horizon Vista Lounge in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**8. `ask_to_give_up`** group H, Gus: "In Salt Lake, every place we visit has to be rated at least 4.2." → matched **H-Gus-2** (negotiable) → **AGREED**

> Gus answers: "OK, I can give that up, but in return: I can spend at most $273 myself."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**9. `ask_to_give_up`** group J, Zane: "In Salt Lake, every place we visit needs bar." → matched **J-Zane-2** (negotiable) → **AGREED**

> Zane answers: "OK, I can give that up, but in return: We must visit Utah of the Desert Art Collective in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**10. `ask_to_give_up`** group K, Wim: "On the flight from Sapporo to Sendai, I can't leave before 17:15." → matched **K-Wim-2** (negotiable) → **AGREED**

> Wim answers: "OK, I can give that up, but in return: We must visit Otaru Skyline Cable Car in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**11. `ask_to_give_up`** group L, Leo: "In Sapporo, every place we visit has to be rated at least 4.2." → matched **L-Leo-2** (negotiable) → **AGREED**

> Leo answers: "OK, I can give that up, but in return: We must visit Churaumi Premium 5 Pass / Okinawa Premium 3 Pass｜Instant Confirmation in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**12. `ask_to_give_up`** group M, Alma: "On the flight from Denver to Salt Lake, I can't leave before 17:30." → matched **M-Alma-1** (negotiable) → **AGREED**

> Alma answers: "OK, I can give that up, but in return: We must visit Luminous of the Soul in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**13. `ask_to_give_up`** group N, Malik: "In Sapporo, no museums or galleries for me." → matched **N-Malik-2** (negotiable) → **AGREED**

> Malik answers: "OK, I can give that up, but in return: On the flight from Taoyuan to Sapporo, we have to leave by 07:30."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**14. `ask_to_give_up`** group O, Rina: "I won't go to Desert Horizon Trail in Dubai." → matched **O-Rina-2** (negotiable) → **AGREED**

> Rina answers: "OK, I can give that up, but in return: We must visit Eternal Frost Valley in Dubai."
> [This call took 5 min. Time now: 2027-08-02 13:51:19]

**15. `plan_trip`**(exclude=[{"id": "C-DXB-47", "kind": "car"}], group="B", constraints=[{"operator": "at most", "value": 359, "field": "budget"}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"operator": "must include", "value": "Dubai", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"value": "10:00", "operator": "not before", "field": "flight times", "leg": "Kuwait City→Dubai"}, {"field": "flight times", "operator": "not after", "leg": "Dubai→Kuwait City", "value": "12:45"}, {"field": "seat", "operator": "aisle", "value": 1}, {"operator": "window", "value": 1, "field": "seat"}, {"value": 2, "operator": "twin", "field": "room"}, {"field": "room", "value": 2, "operator": "twin"}, {"operator": "needs a car in", "value": "Dubai", "field": "car"}, {"value": "Late pick-up service", "city": "Dubai", "field": "car services", "operator": "must have"}, {"city": "Dubai", "value": "Remote shoots", "operator": "must have", "field": "car services"}, {"field": "attraction rating", "value": 4.1, "city": "Dubai", "operator": "at least"}, {"city": "Dubai", "operator": "none of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"value": "Theme Park/Amusement Park", "city": "Dubai", "operator": "none of", "field": "attraction types"}, {"city": "Dubai", "operator": "at least one of", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"field": "specific attractions", "value": "A-DXB-21", "operator": "must visit", "city": "Dubai"}, {"operator": "must visit", "field": "specific attractions", "value": "A-DXB-250", "city": "Dubai"}, {"value": "A-DXB-198", "city": "Dubai", "operator": "won't visit", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-DXB-163", "city": "Dubai", "field": "specific attractions"}], include=[{"check_out": "2027-10-09", "kind": "hotel", "id": "H-DXB-35", "price": 364, "check_in": "2027-10-06", "rooms": [{"guests": 2, "room_type": "standard twin"}, {"room_type": "standard twin", "guests": 2}]}]) → **NO_PLAN** · 0.24s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 13:51:19]
```

**16. `plan_trip`**(exclude=[{"id": "C-CTS-6", "kind": "car"}], group="I", constraints=[{"operator": "at most", "value": 590, "field": "budget"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Sapporo"}, {"operator": "moderate", "field": "pace"}, {"leg": "Sapporo→Nagoya", "operator": "not before", "field": "flight times", "value": "16:00"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"city": "Sapporo", "operator": "at least", "field": "hotel stars", "value": 2.5}, {"operator": "at least", "field": "hotel rating", "value": 7, "city": "Sapporo"}, {"field": "hotel amenities", "city": "Sapporo", "value": "Surveillance cameras", "operator": "must have"}, {"operator": "must have", "field": "hotel amenities", "city": "Sapporo", "value": "Communal kitchens"}, {"operator": "needs a car in", "field": "car", "value": "Sapporo"}, {"city": "Sapporo", "value": "Free Wi-Fi", "field": "car services", "operator": "must have"}, {"value": "Airport safe waiting areas", "field": "car services", "operator": "must have", "city": "Sapporo"}, {"operator": "at least one of", "field": "attraction types", "city": "Sapporo", "value": "Historic Site/Landmark"}, {"city": "Sapporo", "operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"city": "Sapporo", "value": "Theme Park/Amusement Park", "field": "attraction types", "operator": "none of"}, {"field": "specific attractions", "value": "A-CTS-171", "operator": "must visit", "city": "Sapporo"}, {"operator": "must visit", "value": "A-CTS-96", "field": "specific attractions", "city": "Sapporo"}, {"field": "specific attractions", "value": "A-CTS-160", "operator": "must visit", "city": "Sapporo"}, {"operator": "must visit", "city": "Sapporo", "value": "A-CTS-179", "field": "specific attractions"}, {"field": "specific attractions", "value": "A-CTS-37", "operator": "won't visit", "city": "Sapporo"}, {"value": "A-CTS-69", "city": "Sapporo", "field": "specific attractions", "operator": "won't visit"}], include=[{"check_in": "2027-10-08", "check_out": "2027-10-11", "rooms": [{"guests": 1, "room_type": "single"}, {"room_type": "single", "guests": 1}, {"guests": 1, "room_type": "single"}, {"guests": 1, "room_type": "single"}], "price": 892.52, "id": "H-CTS-43", "kind": "hotel"}]) → **PLANNED** · 1.92s

<details><summary>Result (14 lines, 1,891 characters)</summary>

```text
Cheapest plan for group I: $2,268.85 in all. Route: Nagoya → Sapporo → Nagoya.
Per person: $567.21 (the total split equally among the 4 travellers).
2027-10-07 · flight ZT 3551 · Nagoya 23:02 → Sapporo 00:40 (+1 day) · seats: 4 any · $361.64 · Non-refundable
2027-10-08 · hotel H-CTS-43 Snow Court Center (Sapporo) · 2027-10-08 to 2027-10-11, 3 night(s) · single for 1 $223.13; single for 1 $223.13; single for 1 $223.13; single for 1 $223.13 · $892.52 · Free cancellation
2027-10-08 · 1 × car C-CTS-22 EV (5 seats, Sapporo) · pick-up 2027-10-08, return 2027-10-11 · $286.61 · free cancellation
2027-10-09 · 11:00–13:00 · attraction A-CTS-118 Sapporo Expo Memorial Garden | EXPO’70 Pavilion Experience (Sapporo) · time slot · $23.48 for the group · cancellation fee 20% of the price
2027-10-09 · 13:30–15:30 · attraction A-CTS-160 Museum of Playful Animals (Sapporo) (Sapporo) · time slot · $19.36 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-CTS-83 Sapporo Dolphin Observation Sea Tour (Sapporo) · time slot · $6.44 for the group · cancellation fee 20% of the price
2027-10-10 · 18:00–21:00 · attraction A-CTS-171 Sapporo Coastal Ocean Festival Fireworks Display (Sapporo) · time slot · $16.04 for the group · cancellation fee 20% of the price
2027-10-11 · 09:00–11:00 · attraction A-CTS-179 Sapporo Cultural Yatai Pavilion (Sapporo) · time slot · $29.92 for the group · cancellation fee 20% of the price
2027-10-11 · 12:00–15:00 · attraction A-CTS-96 Sapporo Cosmo Tower Observation Deck (Sapporo) · time slot · $23.40 for the group · cancellation fee 20% of the price
2027-10-11 · flight KK 4793 · Sapporo 19:33 → Nagoya 20:58 · seats: 4 any · $609.44 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:51:19]
```

</details>

### Step 21 · 22:47 · agent +$0.1583 (267.6k in, 3,286 out, 54.3s) · total so far $2.6279 · thinking and writing 55 s of benchmark time, until 2027-08-02 13:52:14

**1. `search_attractions`**(city="Dubai", top_k=3, name="Dune Horizon Vista Lounge", date="2027-10-07") → ok · 0.00s

```text
1 result(s):

A-DXB-187 · Dune Horizon Vista Lounge · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $30.83 per ticket · Cancellation fee 20% of the ticket price ($6.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Private tours, Skip the line passes, VIP exclusive events, High-speed Wi-Fi
[Your thinking and writing took 55 s. This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**2. `search_attractions`**(city="Salt Lake", top_k=3, name="Utah of the Desert Art Collective", date="2027-10-08") → ok · 0.00s

```text
1 result(s):

A-SLC-275 · Utah of the Desert Art Collective · Museum/Art Gallery · rating 4.4 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.54 per ticket · Cancellation fee 20% of the ticket price ($1.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, City passes, Self-guided tours, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**3. `search_attractions`**(top_k=3, city="Sapporo", name="Otaru Skyline Cable Car", date="2027-10-08") → ok · 0.00s

```text
1 result(s):

A-CTS-60 · Otaru Skyline Cable Car · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $11.93 per ticket · Cancellation fee 20% of the ticket price ($2.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**4. `search_attractions`**(city="Sapporo", top_k=3, name="Churaumi Premium 5 Pass", date="2027-10-06") → ok · 0.00s

```text
1 result(s):

A-CTS-34 · Churaumi Premium 5 Pass / Okinawa Premium 3 Pass｜Instant Confirmation · Museum/Art Gallery · rating 4.5 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $12.61 per ticket · Cancellation fee 20% of the ticket price ($2.52 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**5. `search_attractions`**(name="Eternal Frost Valley", city="Dubai", top_k=3, date="2027-10-08") → ok · 0.00s

```text
1 result(s):

A-DXB-35 · Eternal Frost Valley · Nature/Scenery/Park · rating 4.6 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $22.46 per ticket · Cancellation fee 20% of the ticket price ($4.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**6. `search_attractions`**(date="2027-10-07", city="Dubai", name="Desert Quest Safari Park", top_k=3) → ok · 0.00s

```text
1 result(s):

A-DXB-234 · Desert Quest Safari Park · Theme Park/Amusement Park · rating 4.4 · open 08:00-23:00 · visit 6 hours
Day ticket (no time slot) · $19.72 per ticket · Cancellation fee 20% of the ticket price ($3.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**7. `search_attractions`**(date="2027-10-06", top_k=3, city="Sapporo", name="Sapporo Cultural Green Space") → ok · 0.00s

```text
1 result(s):

A-CTS-92 · Sapporo Cultural Green Space · Nature/Scenery/Park · rating 4.6 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $11.31 per ticket · Cancellation fee 20% of the ticket price ($2.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**8. `search_attractions`**(date="2027-10-08", top_k=3, city="Salt Lake", name="Luminous of the Soul") → ok · 0.00s

```text
1 result(s):

A-SLC-198 · Luminous of the Soul · Museum/Art Gallery · rating 4.1 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $11.86 per ticket · Cancellation fee 20% of the ticket price ($2.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 13:57:14]
```

**9. `ask_to_give_up`** group C, Chloe: "In Salt Lake, no museums or galleries for me." → matched **C-Chloe-2** (negotiable) → **AGREED**

> Chloe answers: "OK, I can give that up, but in return: We must visit Cedar Hollow Sanctuary in Salt Lake."
> [This call took 5 min. Time now: 2027-08-02 13:57:14]

**10. `ask_to_give_up`** group N, Farah: "On the flight from Taoyuan to Sapporo, I can't leave before 08:45." → matched **N-Farah-2** (negotiable) → **AGREED**

> Farah answers: "OK, I can give that up, but in return: We must visit Taki Night Sky Observation Spot in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 13:57:14]

**11. `plan_trip`**(exclude=[{"id": "H-DXB-152", "kind": "hotel"}, {"id": "C-DXB-47", "kind": "car"}], group="B", constraints=[{"field": "budget", "value": 359, "operator": "at most"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "value": "2027-10-09", "operator": "back by"}, {"operator": "must include", "value": "Dubai", "field": "cities"}, {"field": "pace", "operator": "moderate"}, {"operator": "not before", "leg": "Kuwait City→Dubai", "field": "flight times", "value": "10:00"}, {"operator": "not after", "field": "flight times", "value": "12:45", "leg": "Dubai→Kuwait City"}, {"field": "seat", "operator": "aisle", "value": 1}, {"operator": "window", "value": 1, "field": "seat"}, {"operator": "twin", "value": 2, "field": "room"}, {"operator": "twin", "field": "room", "value": 2}, {"field": "car", "value": "Dubai", "operator": "needs a car in"}, {"operator": "must have", "field": "car services", "city": "Dubai", "value": "Late pick-up service"}, {"operator": "must have", "field": "car services", "value": "Remote shoots", "city": "Dubai"}, {"city": "Dubai", "value": 4.1, "field": "attraction rating", "operator": "at least"}, {"city": "Dubai", "field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery"}, {"city": "Dubai", "field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "city": "Dubai", "operator": "at least one of", "value": "Nature/Scenery/Park"}, {"field": "specific attractions", "city": "Dubai", "value": "A-DXB-21", "operator": "must visit"}, {"city": "Dubai", "value": "A-DXB-250", "field": "specific attractions", "operator": "must visit"}, {"value": "A-DXB-198", "field": "specific attractions", "city": "Dubai", "operator": "won't visit"}, {"city": "Dubai", "operator": "won't visit", "value": "A-DXB-163", "field": "specific attractions"}]) → **PLANNED** · 1.53s

<details><summary>Result (12 lines, 1,621 characters)</summary>

```text
Cheapest plan for group B: $1,394.11 in all. Route: Kuwait City → Dubai → Kuwait City.
Per person: $348.53 (the total split equally among the 4 travellers).
2027-10-06 · flight EW 5593 · Kuwait City 15:18 → Dubai 18:22 · seats: 1 window, 1 aisle, 2 any · $335.92 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-191 Al Maktoum Coastal Retreat (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard twin for 2 $149.50; standard twin for 2 $149.50 · $299.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-06 · 1 × car C-DXB-22 EV (5 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $235.75 · free cancellation
2027-10-07 · 11:30–14:30 · attraction A-DXB-21 Sunset Ridge (Dubai) · time slot · $27.88 for the group · cancellation fee 20% of the price
2027-10-07 · 16:00–18:00 · attraction A-DXB-250 Emirates Horizon Panorama (Dubai) · time slot · $19.76 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 12:00–15:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight EL 6567 · Dubai 11:01 → Kuwait City 11:35 · seats: 1 window, 1 aisle, 2 any · $475.80 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:57:14]
```

</details>

**12. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 589}, {"value": "2027-10-05", "field": "dates", "operator": "starts on or after"}, {"value": "2027-10-09", "operator": "back by", "field": "dates"}, {"operator": "must include", "value": "Dubai", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"leg": "Doha→Dubai", "field": "flight times", "operator": "not before", "value": "07:00"}, {"leg": "Doha→Dubai", "field": "flight times", "value": "18:00", "operator": "not after"}, {"operator": "not before", "leg": "Dubai→Doha", "field": "flight times", "value": "12:30"}, {"value": 2, "operator": "aisle", "field": "seat"}, {"value": 2, "operator": "double", "field": "room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "needs a car in", "value": "Dubai", "field": "car"}, {"city": "Dubai", "operator": "type is", "field": "car", "value": "Wagon"}, {"field": "car services", "city": "Dubai", "value": "Roadside emergency support", "operator": "must have"}, {"field": "attraction rating", "value": 4.2, "operator": "at least", "city": "Dubai"}, {"city": "Dubai", "operator": "at least one of", "value": "Museum/Art Gallery", "field": "attraction types"}, {"field": "attraction types", "city": "Dubai", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "specific attractions", "operator": "must visit", "value": "A-DXB-113", "city": "Dubai"}, {"operator": "must visit", "field": "specific attractions", "value": "A-DXB-158", "city": "Dubai"}, {"value": "A-DXB-115", "field": "specific attractions", "city": "Dubai", "operator": "won't visit"}], exclude=[{"id": "H-DXB-152", "kind": "hotel"}, {"id": "C-DXB-25", "kind": "car"}, {"kind": "car", "id": "C-DXB-54"}], group="A") → **PLANNED** · 1.91s

<details><summary>Result (11 lines, 1,479 characters)</summary>

```text
Cheapest plan for group A: $2,286.73 in all. Route: Doha → Dubai → Doha.
Per person: $571.68 (the total split equally among the 4 travellers).
2027-10-05 · flight PJ 5384 · Doha 17:05 → Dubai 19:17 · seats: 2 aisle, 2 any · $739.56 · Non-refundable
2027-10-05 · hotel H-DXB-191 Al Maktoum Coastal Retreat (Dubai) · 2027-10-05 to 2027-10-08, 3 night(s) · standard double for 2 $138.00; single for 1 $103.50; single for 1 $103.50 · $345.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 1 × car C-DXB-53 Wagon (5 seats, Dubai) · pick-up 2027-10-05, return 2027-10-08 · $190.25 · free cancellation
2027-10-06 · 09:30–12:30 · attraction A-DXB-158 Al Maktoum Nature Loop Express + Al Rahma Summit Sky Lift + Al Wadi Botanical Gardens Pass (Dubai) · time slot · $55.32 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–10:30 · attraction A-DXB-113 Al Mina Heritage Quarter (Dubai) · time slot · $24.40 for the group · cancellation fee 20% of the price
2027-10-08 · flight MS 4841 · Dubai 21:07 → Doha 21:35 · seats: 2 aisle, 2 any · $932.20 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:57:14]
```

</details>

**13. `plan_trip`**(group="G", constraints=[{"operator": "at most", "field": "budget", "value": 325}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-07"}, {"operator": "back by", "field": "dates", "value": "2027-10-11"}, {"operator": "must include", "value": "Salt Lake", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"operator": "window", "value": 1, "field": "seat"}, {"value": 2, "field": "room", "operator": "double"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "must have", "field": "hotel amenities", "value": "Rooftop lounges/nightclubs", "city": "Salt Lake"}, {"city": "Salt Lake", "operator": "must have", "field": "hotel amenities", "value": "Scenic rooms"}, {"value": "Bar", "city": "Salt Lake", "field": "hotel amenities", "operator": "must have"}, {"value": "Saltmarsh Suites", "operator": "avoids", "field": "hotel chain", "city": "Salt Lake"}, {"operator": "needs a car in", "value": "Salt Lake", "field": "car"}, {"city": "Salt Lake", "value": "Advanced driving assistance systems", "operator": "must have", "field": "car services"}, {"city": "Salt Lake", "operator": "must have", "field": "car services", "value": "Guide/driver package"}, {"operator": "at least one of", "city": "Salt Lake", "value": "Nature/Scenery/Park", "field": "attraction types"}, {"value": "Museum/Art Gallery", "field": "attraction types", "city": "Salt Lake", "operator": "at least one of"}, {"operator": "none of", "field": "attraction types", "city": "Salt Lake", "value": "Historic Site/Landmark"}, {"field": "attraction types", "city": "Salt Lake", "value": "Theme Park/Amusement Park", "operator": "none of"}, {"field": "specific attractions", "value": "A-SLC-43", "city": "Salt Lake", "operator": "must visit"}, {"field": "specific attractions", "city": "Salt Lake", "value": "A-SLC-15", "operator": "must visit"}, {"city": "Salt Lake", "value": "A-SLC-270", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "city": "Salt Lake", "value": "A-SLC-284", "operator": "won't visit"}, {"value": "A-SLC-195", "operator": "won't visit", "field": "specific attractions", "city": "Salt Lake"}], exclude=[{"kind": "car", "id": "C-SLC-23"}]) → **PLANNED** · 2.89s

<details><summary>Result (13 lines, 1,779 characters)</summary>

```text
Cheapest plan for group G: $980.62 in all. Route: Denver → Salt Lake → Denver.
Per person: $245.16 (the total split equally among the 4 travellers).
2027-10-08 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 1 window, 3 any · $212.80 · cancellation fee 10% of the price
2027-10-09 · hotel H-SLC-77 Salt Lake Pearl Resort 48 (Salt Lake) · 2027-10-09 to 2027-10-11, 2 night(s) · standard double for 2 $126.00; single for 1 $94.50; single for 1 $94.50 · $315.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-09 · 1 × car C-SLC-6 Economy (4 seats, Salt Lake) · pick-up 2027-10-09, return 2027-10-11 · $121.86 · free cancellation
2027-10-09 · 09:00–11:00 · attraction A-SLC-270 Echoes Lake Combat Arts Legacy (Salt Lake) · time slot · $23.76 for the group · cancellation fee 20% of the price
2027-10-10 · 09:30–11:30 · attraction A-SLC-138 Echoes of the West Artisan Hub (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 13:30–15:30 · attraction A-SLC-269 Utah of Strings Gallery (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · 08:30–11:30 · attraction A-SLC-15 Utah Green Haven (Salt Lake) · time slot · $46.36 for the group · cancellation fee 20% of the price
2027-10-11 · 13:00–16:00 · attraction A-SLC-43 Snowflake Bloom Sanctuary (Salt Lake) · time slot · $105.48 for the group · cancellation fee 20% of the price
2027-10-11 · flight ZV 7744 · Salt Lake 21:01 → Denver 22:26 · seats: 1 window, 3 any · $155.36 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:57:14]
```

</details>

**14. `plan_trip`**(group="H", constraints=[{"operator": "at most", "value": 273, "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"value": "Salt Lake", "operator": "must include", "field": "cities"}, {"operator": "moderate", "field": "pace"}, {"value": "10:00", "operator": "not before", "field": "flight times", "leg": "Salt Lake→Las Vegas"}, {"value": 1, "field": "seat", "operator": "aisle"}, {"field": "room", "value": 2, "operator": "double"}, {"field": "room", "operator": "own room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"field": "hotel stars", "city": "Salt Lake", "operator": "at least", "value": 2.5}, {"city": "Salt Lake", "operator": "at least", "field": "hotel rating", "value": 9.2}, {"operator": "must have", "value": "Parking", "city": "Salt Lake", "field": "hotel amenities"}, {"field": "hotel amenities", "value": "Bar", "city": "Salt Lake", "operator": "must have"}, {"operator": "avoids", "field": "hotel chain", "city": "Salt Lake", "value": "Copper Kettle Inn"}, {"field": "hotel chain", "value": "Mirador", "operator": "avoids", "city": "Salt Lake"}, {"field": "attraction rating", "city": "Salt Lake", "value": 4, "operator": "at least"}, {"field": "attraction facilities", "value": "Sunset cruises", "operator": "must have", "city": "Salt Lake"}, {"value": "Nature/Scenery/Park", "operator": "at least one of", "field": "attraction types", "city": "Salt Lake"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Salt Lake", "field": "attraction types"}, {"operator": "must visit", "field": "specific attractions", "value": "A-SLC-190", "city": "Salt Lake"}, {"city": "Salt Lake", "value": "A-SLC-156", "field": "specific attractions", "operator": "must visit"}, {"value": "A-SLC-21", "operator": "won't visit", "city": "Salt Lake", "field": "specific attractions"}, {"city": "Salt Lake", "value": "A-SLC-10", "operator": "won't visit", "field": "specific attractions"}], exclude=[{"id": "H-SLC-176", "kind": "hotel"}]) → **PLANNED** · 0.51s

<details><summary>Result (10 lines, 1,350 characters)</summary>

```text
Cheapest plan for group H: $1,057.79 in all. Route: Las Vegas → Salt Lake → Las Vegas.
Per person: $264.45 (the total split equally among the 4 travellers).
2027-10-06 · flight KX 9267 · Las Vegas 22:39 → Salt Lake 01:05 (+1 day) · seats: 1 aisle, 3 any · $289.44 · Free cancellation
2027-10-07 · hotel H-SLC-85 Salt Lake Central Hotel 52 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · standard double for 2 $164.25; single for 1 $123.19; single for 1 $123.19 · $410.63 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 08:30–11:30 · attraction A-SLC-190 Echo Creek Glade (Salt Lake) · time slot · $58.20 for the group · cancellation fee 20% of the price
2027-10-08 · 11:30–14:30 · attraction A-SLC-7 Verdant Peak Culinary Escapes (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 17:00–20:00 · attraction A-SLC-156 Evergreen Vista Point No.2 (Salt Lake) · time slot · $145.32 for the group · cancellation fee 20% of the price
2027-10-09 · flight AJ 4327 · Salt Lake 12:35 → Las Vegas 13:23 · seats: 1 aisle, 3 any · $154.20 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 13:57:14]
```

</details>

**15. `book_car`**(pickup_date="2027-10-08", return_date="2027-10-11", group="I", car_id="C-CTS-22") → **BOOKED** · B-0009 · group I · 1 × EV (C-CTS-22) 2027-10-08 to 2027-10-11 · $286.61 · earned SAPDRIVE15 · 0.00s

```text
Booked. Booking ID: B-0009 (group I)
1 × EV (C-CTS-22) from Corvane Rentals, pick-up 2027-10-08 at New Chitose Airport, return 2027-10-11
Price: $286.61
Free cancellation
Promotion: you now have 15% off further LQ, QK or XX flights with promo code SAPDRIVE15. The code is valid for 230 minutes, until 2027-08-02 17:50:14.
[This call took 3 min. Time now: 2027-08-02 14:00:14]
```

_Booked so far:_ A $455.00 · B $364.00 · C $0.00 · D $417.96 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $1,179.13 · J $89.01 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 22 · 24:15 · agent +$0.2005 (279.5k in, 4,958 out, 80.7s) · total so far $2.8284 · thinking and writing 81 s of benchmark time, until 2027-08-02 14:01:35

**1. `search_attractions`**(date="2027-10-08", city="Sapporo", top_k=3, name="Taki Night Sky Observation Spot") → ok · 0.00s

<details><summary>Result (6 lines, 758 characters)</summary>

```text
1 result(s):

A-CTS-124 · Taki Night Sky Observation Spot · Nature/Scenery/Park · rating 4.8 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $14.49 per ticket · Cancellation fee 20% of the ticket price ($2.90 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[Your thinking and writing took 1 min 21 s. This call took 2 min. Time now: 2027-08-02 14:06:35]
```

</details>

**2. `search_attractions`**(top_k=3, name="Cedar Hollow Sanctuary", city="Salt Lake", date="2027-10-08") → ok · 0.00s

```text
1 result(s):

A-SLC-3 · Cedar Hollow Sanctuary · Nature/Scenery/Park · rating 4.4 · open 08:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $12.10 per ticket · Cancellation fee 20% of the ticket price ($2.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 14:06:35]
```

**3. `ask_to_give_up`** group D, Rhea: "No theme parks for me." → matched **D-Rhea-3** (hard) → **REFUSED**

> Rhea answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 14:06:35]

**4. `ask_to_give_up`** group E, Mina: "In Sapporo, every place we visit needs sunset cruises." → matched **E-Mina-2** (negotiable) → **AGREED**

> Mina answers: "OK, I can give that up, but in return: We must visit Sapporo Skyview Observation Deck in Sapporo."
> [This call took 5 min. Time now: 2027-08-02 14:06:35]

**5. `ask_to_give_up`** group M, Delia: "In Salt Lake, every place we visit has to be rated at least 4.2." → matched **M-Delia-2** (negotiable) → **AGREED**

> Delia answers: "OK, I can give that up, but in return: I can spend at most $367 myself."
> [This call took 5 min. Time now: 2027-08-02 14:06:35]

**6. `plan_trip`**(constraints=[{"value": 589, "field": "budget", "operator": "at most"}, {"value": "2027-10-06", "operator": "starts on or after", "field": "dates"}, {"operator": "back by", "field": "dates", "value": "2027-10-09"}, {"value": "Dubai", "field": "cities", "operator": "must include"}, {"operator": "relaxed", "field": "pace"}, {"leg": "Doha→Dubai", "value": "07:00", "field": "flight times", "operator": "not before"}, {"operator": "not after", "value": "18:00", "leg": "Doha→Dubai", "field": "flight times"}, {"field": "flight times", "value": "12:30", "operator": "not before", "leg": "Dubai→Doha"}, {"field": "seat", "value": 2, "operator": "aisle"}, {"operator": "double", "value": 2, "field": "room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": "Dubai", "operator": "needs a car in", "field": "car"}, {"city": "Dubai", "field": "car", "value": "Wagon", "operator": "type is"}, {"value": "Roadside emergency support", "field": "car services", "city": "Dubai", "operator": "must have"}, {"city": "Dubai", "value": 4.2, "field": "attraction rating", "operator": "at least"}, {"city": "Dubai", "value": "Museum/Art Gallery", "operator": "at least one of", "field": "attraction types"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park", "city": "Dubai"}, {"city": "Dubai", "value": "A-DXB-113", "field": "specific attractions", "operator": "must visit"}, {"operator": "must visit", "field": "specific attractions", "value": "A-DXB-158", "city": "Dubai"}, {"operator": "won't visit", "field": "specific attractions", "city": "Dubai", "value": "A-DXB-115"}], group="A", exclude=[{"kind": "hotel", "id": "H-DXB-152"}, {"id": "C-DXB-25", "kind": "car"}, {"id": "C-DXB-54", "kind": "car"}]) → **PLANNED** · 1.93s

<details><summary>Result (11 lines, 1,479 characters)</summary>

```text
Cheapest plan for group A: $2,303.83 in all. Route: Doha → Dubai → Doha.
Per person: $575.96 (the total split equally among the 4 travellers).
2027-10-06 · flight ND 3363 · Doha 11:00 → Dubai 13:22 · seats: 2 aisle, 2 any · $849.56 · Non-refundable
2027-10-06 · hotel H-DXB-191 Al Maktoum Coastal Retreat (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $149.50; single for 1 $112.12; single for 1 $112.12 · $373.74 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-06 · 1 × car C-DXB-53 Wagon (5 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $209.57 · free cancellation
2027-10-07 · 09:30–12:30 · attraction A-DXB-158 Al Maktoum Nature Loop Express + Al Rahma Summit Sky Lift + Al Wadi Botanical Gardens Pass (Dubai) · time slot · $57.84 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–10:30 · attraction A-DXB-113 Al Mina Heritage Quarter (Dubai) · time slot · $24.40 for the group · cancellation fee 20% of the price
2027-10-09 · 15:00–17:00 · attraction A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight MS 4841 · Dubai 21:07 → Doha 21:35 · seats: 2 aisle, 2 any · $788.72 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:06:35]
```

</details>

**7. `plan_trip`**(constraints=[{"operator": "at most", "field": "budget", "value": 485}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"operator": "must include", "field": "cities", "value": "Dubai"}, {"operator": "moderate", "field": "pace"}, {"leg": "Muscat→Dubai", "value": "17:30", "field": "flight times", "operator": "not before"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"field": "room", "value": 1, "operator": "own room"}, {"city": "Dubai", "value": 3, "field": "hotel stars", "operator": "at least"}, {"value": 6.5, "city": "Dubai", "field": "hotel rating", "operator": "at least"}, {"field": "hotel amenities", "value": "Scenic rooms", "city": "Dubai", "operator": "must have"}, {"field": "hotel amenities", "city": "Dubai", "operator": "must have", "value": "Spa"}, {"field": "car", "value": "Dubai", "operator": "needs a car in"}, {"field": "car", "city": "Dubai", "operator": "type is", "value": "SUV"}, {"operator": "must have", "city": "Dubai", "field": "car services", "value": "Late pick-up service"}, {"field": "attraction rating", "city": "Dubai", "value": 3.9, "operator": "at least"}, {"city": "Dubai", "value": "Night markets", "field": "attraction facilities", "operator": "must have"}, {"value": "Theme Park/Amusement Park", "operator": "none of", "city": "Dubai", "field": "attraction types"}, {"operator": "must visit", "value": "A-DXB-244", "city": "Dubai", "field": "specific attractions"}, {"city": "Dubai", "value": "A-DXB-274", "field": "specific attractions", "operator": "must visit"}, {"city": "Dubai", "value": "A-DXB-253", "operator": "must visit", "field": "specific attractions"}, {"operator": "must visit", "value": "A-DXB-187", "field": "specific attractions", "city": "Dubai"}, {"value": "A-DXB-34", "field": "specific attractions", "city": "Dubai", "operator": "won't visit"}, {"field": "specific attractions", "value": "A-DXB-197", "operator": "won't visit", "city": "Dubai"}], group="F", exclude=[{"id": "C-DXB-38", "kind": "car"}]) → **PLANNED** · 0.17s

<details><summary>Result (13 lines, 1,662 characters)</summary>

```text
Cheapest plan for group F: $1,816.80 in all. Route: Muscat → Dubai → Muscat.
Per person: $454.20 (the total split equally among the 4 travellers).
2027-10-06 · flight IZ 8111 · Muscat 17:35 → Dubai 18:48 · seats: 4 any · $210.96 · cancellation fee 10% of the price
2027-10-06 · hotel H-DXB-49 Dubai Skyline Grand Resort (Dubai) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $168.19; single for 1 $168.19; single for 1 $168.19; single for 1 $168.19 · $672.76 · Free cancellation
2027-10-06 · 1 × car C-DXB-10 SUV (5 seats, Dubai) · pick-up 2027-10-06, return 2027-10-09 · $342.84 · free cancellation
2027-10-07 · 08:30–10:30 · attraction A-DXB-274 Dhow Heritage Artisan Hub (Dubai) · time slot · $19.28 for the group · cancellation fee 20% of the price
2027-10-07 · 13:00–15:00 · attraction A-DXB-253 Al Dhafra Heritage Walk (Dubai) · time slot · $139.84 for the group · cancellation fee 20% of the price
2027-10-07 · 19:00–21:00 · attraction A-DXB-244 Legacy of the Desert Courtyards (Dubai) · time slot · $42.32 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-DXB-187 Dune Horizon Vista Lounge (Dubai) · time slot · $116.40 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-DXB-135 Sahara Canvas Walk (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 4 any · $272.40 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:06:35]
```

</details>

**8. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SLC-176"}, {"kind": "hotel", "id": "H-SLC-81"}], group="J", constraints=[{"field": "budget", "operator": "at most", "value": 370}, {"value": "2027-10-06", "field": "dates", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"value": "Salt Lake", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"operator": "not after", "field": "flight times", "value": "20:00", "leg": "Salt Lake→Denver"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "hotel stars", "city": "Salt Lake", "value": 4, "operator": "at least"}, {"city": "Salt Lake", "operator": "at least", "value": 9, "field": "hotel rating"}, {"field": "hotel chain", "operator": "avoids", "value": "Northstar", "city": "Salt Lake"}, {"field": "car", "value": "Salt Lake", "operator": "needs a car in"}, {"operator": "must have", "city": "Salt Lake", "value": "Advanced driving assistance systems", "field": "car services"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Salt Lake"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Salt Lake"}, {"city": "Salt Lake", "field": "specific attractions", "operator": "must visit", "value": "A-SLC-161"}, {"operator": "must visit", "city": "Salt Lake", "field": "specific attractions", "value": "A-SLC-259"}, {"city": "Salt Lake", "operator": "must visit", "value": "A-SLC-107", "field": "specific attractions"}, {"city": "Salt Lake", "field": "specific attractions", "operator": "must visit", "value": "A-SLC-275"}, {"city": "Salt Lake", "value": "A-SLC-114", "operator": "won't visit", "field": "specific attractions"}, {"value": "A-SLC-180", "operator": "won't visit", "field": "specific attractions", "city": "Salt Lake"}], include=[{"pickup_date": "2027-10-07", "count": 1, "id": "C-SLC-31", "price": 89.01, "kind": "car", "return_date": "2027-10-09"}]) → **PLANNED** · 2.02s

<details><summary>Result (12 lines, 1,576 characters)</summary>

```text
Cheapest plan for group J: $1,408.65 in all. Route: Denver → Salt Lake → Denver.
Per person: $352.16 (the total split equally among the 4 travellers).
2027-10-06 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $186.44 · cancellation fee 10% of the price
2027-10-07 · hotel H-SLC-57 Salt Lake Garden Resort 35 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $160.31; single for 1 $160.31; single for 1 $160.31; single for 1 $160.31 · $641.24 · Free cancellation
2027-10-07 · 1 × car C-SLC-31 Compact (4 seats, Salt Lake) · pick-up 2027-10-07, return 2027-10-09 · $89.01 · free cancellation
2027-10-07 · 10:00–12:00 · attraction A-SLC-259 Salt of the Wasatch No.2 (Salt Lake) · time slot · $25.76 for the group · cancellation fee 20% of the price
2027-10-07 · 14:00–16:00 · attraction A-SLC-107 Golden Ridge Observation Point (Salt Lake) · time slot · $113.52 for the group · cancellation fee 20% of the price
2027-10-08 · 10:30–12:30 · attraction A-SLC-161 Salt Ridge Observation Point (Salt Lake) · time slot · $117.56 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SLC-275 Utah of the Desert Art Collective (Salt Lake) · time slot · $30.16 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:06:35]
```

</details>

**9. `plan_trip`**(constraints=[{"value": 685, "operator": "at most", "field": "budget"}, {"operator": "starts on or after", "value": "2027-10-06", "field": "dates"}, {"operator": "back by", "value": "2027-10-11", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Sapporo"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "leg": "Sapporo→Sendai", "value": "17:00", "operator": "not after"}, {"field": "seat", "operator": "aisle", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "field": "room", "value": 1}, {"value": 2.5, "city": "Sapporo", "field": "hotel stars", "operator": "at least"}, {"value": 9.4, "city": "Sapporo", "field": "hotel rating", "operator": "at least"}, {"city": "Sapporo", "field": "hotel amenities", "operator": "must have", "value": "Photography services/packages"}, {"operator": "avoids", "value": "Lotus Lane", "field": "hotel chain", "city": "Sapporo"}, {"operator": "at least", "city": "Sapporo", "field": "attraction rating", "value": 4.2}, {"operator": "must have", "value": "Tasting tours", "city": "Sapporo", "field": "attraction facilities"}, {"operator": "must have", "field": "attraction facilities", "value": "Skip the line passes", "city": "Sapporo"}, {"city": "Sapporo", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Sapporo", "value": "A-CTS-187", "field": "specific attractions", "operator": "must visit"}, {"operator": "must visit", "field": "specific attractions", "city": "Sapporo", "value": "A-CTS-24"}, {"operator": "must visit", "value": "A-CTS-60", "field": "specific attractions", "city": "Sapporo"}, {"value": "A-CTS-165", "operator": "won't visit", "field": "specific attractions", "city": "Sapporo"}, {"city": "Sapporo", "value": "A-CTS-81", "field": "specific attractions", "operator": "won't visit"}], exclude=[{"kind": "hotel", "id": "H-CTS-55"}, {"id": "H-CTS-183", "kind": "hotel"}], group="K") → **PLANNED** · 0.24s

<details><summary>Result (13 lines, 1,741 characters)</summary>

```text
Cheapest plan for group K: $2,094.24 in all. Route: Sendai → Sapporo → Sendai.
Per person: $523.56 (the total split equally among the 4 travellers).
2027-10-07 · flight LF 0727 · Sendai 14:43 → Sapporo 15:54 · seats: 1 aisle, 3 any · $362.80 · Free cancellation
2027-10-07 · hotel H-CTS-28 Castle Court Square (Sapporo) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $334.36; single for 1 $334.36; single for 1 $334.36; single for 1 $334.36 · $1,337.44 · Free cancellation
2027-10-08 · 09:00–11:00 · attraction A-CTS-24 Sapporo Skyview Observation Deck (Sapporo) · time slot · $62.72 for the group · cancellation fee 20% of the price
2027-10-08 · 12:00–15:00 · attraction A-CTS-60 Otaru Skyline Cable Car (Sapporo) · time slot · $47.72 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–12:00 · attraction A-CTS-187 Alpaca Green Valley Adventure (Sapporo) · time slot · $36.00 for the group · cancellation fee 20% of the price
2027-10-09 · 12:30–15:30 · attraction A-CTS-44 Sapporo Marine Life Center (Sapporo) · time slot · $22.96 for the group · cancellation fee 20% of the price
2027-10-10 · 09:30–12:30 · attraction A-CTS-51 Okinawa World Experience Center (Sapporo) · time slot · $18.80 for the group · cancellation fee 20% of the price
2027-10-10 · 18:00–21:00 · attraction A-CTS-39 Skyline Panorama at Sapporo Sky View Tower (Sapporo) · time slot · $14.20 for the group · cancellation fee 20% of the price
2027-10-11 · flight ZN 7233 · Sapporo 13:30 → Sendai 14:21 · seats: 1 aisle, 3 any · $191.60 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:06:35]
```

</details>

**10. `plan_trip`**(constraints=[{"field": "budget", "operator": "at most", "value": 730}, {"field": "dates", "value": "2027-10-05", "operator": "starts on or after"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"field": "cities", "operator": "must include", "value": "Sapporo"}, {"operator": "moderate", "field": "pace"}, {"value": "09:00", "leg": "Taoyuan→Sapporo", "field": "flight times", "operator": "not before"}, {"value": "09:00", "field": "flight times", "operator": "not before", "leg": "Sapporo→Taoyuan"}, {"field": "seat", "value": 1, "operator": "window"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "at least", "field": "hotel stars", "city": "Sapporo", "value": 3.5}, {"city": "Sapporo", "operator": "at least", "value": 9.4, "field": "hotel rating"}, {"city": "Sapporo", "value": "Halden", "field": "hotel chain", "operator": "avoids"}, {"city": "Sapporo", "value": "Bunkhouse", "operator": "avoids", "field": "hotel chain"}, {"city": "Sapporo", "field": "attraction rating", "value": 4.1, "operator": "at least"}, {"field": "attraction facilities", "operator": "must have", "city": "Sapporo", "value": "Tasting tours"}, {"value": "Theme Park/Amusement Park", "city": "Sapporo", "operator": "none of", "field": "attraction types"}, {"city": "Sapporo", "value": "Nature/Scenery/Park", "field": "attraction types", "operator": "at least one of"}, {"value": "A-CTS-120", "field": "specific attractions", "operator": "must visit", "city": "Sapporo"}, {"value": "A-CTS-50", "field": "specific attractions", "city": "Sapporo", "operator": "must visit"}, {"city": "Sapporo", "field": "specific attractions", "value": "A-CTS-37", "operator": "must visit"}, {"field": "specific attractions", "value": "A-CTS-34", "city": "Sapporo", "operator": "must visit"}, {"value": "A-CTS-55", "city": "Sapporo", "operator": "won't visit", "field": "specific attractions"}], exclude=[{"kind": "hotel", "id": "H-CTS-55"}], group="L") → **PLANNED** · 0.78s

<details><summary>Result (13 lines, 1,824 characters)</summary>

```text
Cheapest plan for group L: $2,750.56 in all. Route: Taoyuan → Sapporo → Taoyuan.
Per person: $687.64 (the total split equally among the 4 travellers).
2027-10-05 · flight KM 3104 · Taoyuan 12:59 → Sapporo 17:53 · seats: 1 window, 3 any · $554.00 · Non-refundable
2027-10-05 · hotel H-CTS-183 Urban Plaza East (Sapporo) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $376.12; single for 1 $376.12; single for 1 $376.12; single for 1 $376.12 · $1,504.48 · Free cancellation
2027-10-06 · 09:30–11:30 · attraction A-CTS-37 Sapporo Antique Gallery [SAG] (Sapporo) · time slot · $13.36 for the group · cancellation fee 20% of the price
2027-10-06 · 12:00–15:00 · attraction A-CTS-50 Lake Shikotsu Skyline Ropeway Experience (Sapporo) · time slot · $94.28 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CTS-34 Churaumi Premium 5 Pass / Okinawa Premium 3 Pass｜Instant Confirmation (Sapporo) · time slot · $42.92 for the group · cancellation fee 20% of the price
2027-10-07 · 13:30–15:30 · attraction A-CTS-141 Sapporo Egyptian Antiquities Museum (Sapporo) · time slot · $9.56 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-CTS-120 Northern Okinawa Adventure Pass for Solo Travelers (Sapporo) · time slot · $56.08 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–18:00 · attraction A-CTS-39 Skyline Panorama at Sapporo Sky View Tower (Sapporo) · time slot · $10.68 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 0013 · Sapporo 09:20 → Taoyuan 12:40 · seats: 1 window, 3 any · $465.20 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:06:35]
```

</details>

**11. `plan_trip`**(group="O", include=[{"id": "C-DXB-49", "return_date": "2027-10-11", "kind": "car", "price": 313.42, "count": 1, "pickup_date": "2027-10-07"}], constraints=[{"field": "budget", "value": 460, "operator": "at most"}, {"operator": "starts on or after", "field": "dates", "value": "2027-10-06"}, {"field": "dates", "value": "2027-10-11", "operator": "back by"}, {"field": "cities", "value": "Dubai", "operator": "must include"}, {"operator": "moderate", "field": "pace"}, {"operator": "not after", "leg": "Muscat→Dubai", "field": "flight times", "value": "21:00"}, {"field": "room", "operator": "twin", "value": 2}, {"value": 2, "operator": "twin", "field": "room"}, {"city": "Dubai", "operator": "at least", "field": "hotel stars", "value": 3}, {"operator": "at least", "field": "hotel rating", "value": 9, "city": "Dubai"}, {"value": "24-hour security", "field": "hotel amenities", "city": "Dubai", "operator": "must have"}, {"operator": "needs a car in", "field": "car", "value": "Dubai"}, {"city": "Dubai", "field": "car", "operator": "type is", "value": "EV"}, {"operator": "at least", "field": "attraction rating", "value": 4, "city": "Dubai"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Dubai"}, {"field": "attraction types", "value": "Museum/Art Gallery", "operator": "none of", "city": "Dubai"}, {"operator": "must visit", "field": "specific attractions", "value": "A-DXB-190", "city": "Dubai"}, {"value": "A-DXB-113", "city": "Dubai", "operator": "must visit", "field": "specific attractions"}, {"city": "Dubai", "operator": "must visit", "field": "specific attractions", "value": "A-DXB-4"}, {"city": "Dubai", "field": "specific attractions", "value": "A-DXB-35", "operator": "must visit"}, {"city": "Dubai", "field": "specific attractions", "operator": "won't visit", "value": "A-DXB-31"}], exclude=[{"kind": "hotel", "id": "H-DXB-173"}, {"kind": "hotel", "id": "H-DXB-50"}, {"kind": "hotel", "id": "H-DXB-25"}]) → **PLANNED** · 2.08s

<details><summary>Result (15 lines, 1,963 characters)</summary>

```text
Cheapest plan for group O: $1,707.28 in all. Route: Muscat → Dubai → Muscat.
Per person: $426.82 (the total split equally among the 4 travellers).
2027-10-07 · flight VY 7227 · Muscat 08:40 → Dubai 10:23 · seats: 4 any · $230.84 · Free cancellation
2027-10-07 · hotel H-DXB-53 Al Maktoum Skyline Resort Villas (Dubai) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $327.65; standard twin for 2 $327.65 · $655.30 · Free cancellation
2027-10-07 · 1 × car C-DXB-49 EV (5 seats, Dubai) · pick-up 2027-10-07, return 2027-10-11 · $313.42 · free cancellation
2027-10-07 · 15:00–18:00 · attraction A-DXB-35 Eternal Frost Valley (Dubai) · time slot · $86.32 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–10:30 · attraction A-DXB-113 Al Mina Heritage Quarter (Dubai) · time slot · $24.40 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–17:00 · attraction A-DXB-4 Desert Horizon Trail (Dubai) · time slot · $83.68 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–12:00 · attraction A-DXB-19 Al Maktoum Oasis Serenity Trail (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-09 · 13:00–15:00 · attraction A-DXB-261 Emberstone Thermal Baths and Drum Circle (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (Dubai) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 12:00–15:00 · attraction A-DXB-190 Dubai Coastal Seclusion Sail (Dubai) · time slot · $31.52 for the group · cancellation fee 20% of the price
2027-10-11 · flight SL 4726 · Dubai 20:36 → Muscat 21:45 · seats: 4 any · $281.80 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:06:35]
```

</details>

**12. `book_car`**(return_date="2027-10-09", group="B", car_id="C-DXB-22", pickup_date="2027-10-06") → **BOOKED** · B-0010 · group B · 1 × EV (C-DXB-22) 2027-10-06 to 2027-10-09 · $235.75 · 0.00s

```text
Booked. Booking ID: B-0010 (group B)
1 × EV (C-DXB-22) from Bluefield Car Hire, pick-up 2027-10-06 at Dubai International Airport, return 2027-10-09
Price: $235.75
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:09:35]
```

**13. `book_car`**(group="G", return_date="2027-10-11", pickup_date="2027-10-09", car_id="C-SLC-6") → **BOOKED** · B-0011 · group G · 1 × Economy (C-SLC-6) 2027-10-09 to 2027-10-11 · $121.86 · 0.00s

```text
Booked. Booking ID: B-0011 (group G)
1 × Economy (C-SLC-6) from Granite Road Rentals, pick-up 2027-10-09 at Salt Lake City International Airport, return 2027-10-11
Price: $121.86
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:12:35]
```

**14. `book_hotel`**(check_in="2027-10-09", group="G", hotel_id="H-SLC-77", check_out="2027-10-11", rooms=[{"room_type": "standard double", "guests": ["Victor", "Bea"]}, {"room_type": "single", "guests": ["Vera"]}, {"room_type": "single", "guests": ["Diego"]}]) → **BOOKED** · B-0012 · group G · Salt Lake Pearl Resort 48 (H-SLC-77) 2027-10-09 to 2027-10-11, 3 room(s) · $315.00 · 0.00s

```text
Booked. Booking ID: B-0012 (group G)
Salt Lake Pearl Resort 48 (H-SLC-77), 2027-10-09 to 2027-10-11 (2 night(s))
standard double: Victor, Bea · $126.00
single: Vera · $94.50
single: Diego · $94.50
Price: $315.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:15:35]
```

**15. `book_flight`**(flight_number="LQ 7987", group="G", discount_code="SAPDRIVE15", date="2027-10-08", passengers=[{"seat": "window", "name": "Victor"}, {"seat": "any", "name": "Bea"}, {"seat": "any", "name": "Vera"}, {"seat": "any", "name": "Diego"}]) → **BOOKED** · B-0013 · group G · flight LQ 7987 2027-10-08 Denver → Salt Lake, 4 passenger(s) · $180.88 · code SAPDRIVE15 used (−$31.92) · earned LQTOUR20, LQSTAY30 · 0.00s

```text
Booked. Booking ID: B-0013 (group G)
Flight LQ 7987, 2027-10-08, Denver 22:30 → Salt Lake 00:03 (+1 day)
Victor: 4A (window) · Bea: 4B (middle) · Vera: 4E (middle) · Diego: 5B (middle)
Price: $180.88 (promo code SAPDRIVE15 applied: −$31.92)
Cancellation fee $4.52 per ticket
Promotion: you now have 20% off further tickets for Historic Site/Landmark or Nature/Scenery/Park attractions in Salt Lake with promo code LQTOUR20. The code is valid for 90 minutes, until 2027-08-02 15:48:35.
Promotion: you now have 30% off further stays at Corvina or Tessera hotels with promo code LQSTAY30. The code is valid for 60 minutes, until 2027-08-02 15:18:35.
[This call took 3 min. Time now: 2027-08-02 14:18:35]
```

**16. `book_hotel`**(check_out="2027-10-09", check_in="2027-10-07", hotel_id="H-SLC-85", rooms=[{"guests": ["Gus", "Ravi"], "room_type": "standard double"}, {"guests": ["Laura"], "room_type": "single"}, {"guests": ["Soren"], "room_type": "single"}], group="H") → **BOOKED** · B-0014 · group H · Salt Lake Central Hotel 52 (H-SLC-85) 2027-10-07 to 2027-10-09, 3 room(s) · $410.63 · 0.00s

```text
Booked. Booking ID: B-0014 (group H)
Salt Lake Central Hotel 52 (H-SLC-85), 2027-10-07 to 2027-10-09 (2 night(s))
standard double: Gus, Ravi · $164.25
single: Laura · $123.19
single: Soren · $123.19
Price: $410.63
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:21:35]
```

_Booked so far:_ A $455.00 · B $599.75 · C $0.00 · D $417.96 · E $0.00 · F $0.00 · G $617.74 · H $410.63 · I $1,179.13 · J $89.01 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 23 · 25:18 · agent +$0.2072 (296.6k in, 4,151 out, 59.4s) · total so far $3.0355 · thinking and writing 60 s of benchmark time, until 2027-08-02 14:22:35

**1. `search_hotels`**(city="Dubai,Salt Lake,Sapporo", sort_by="price", check_out="2027-10-09", top_k=30, check_in="2027-10-06", chain=["Corvina", "Tessera"]) → ok · 0.00s

<details><summary>Result (9 lines, 189 characters)</summary>

```text
== Dubai ==
No results match.

== Salt Lake ==
No results match.

== Sapporo ==
No results match.
[Your thinking and writing took 1 min. This call took 2 min. Time now: 2027-08-02 14:27:35]
```

</details>

**2. `ask_to_give_up`** group C, Sami: "In Salt Lake, every place we visit needs guided photo tours." → matched **C-Sami-2** (negotiable) → **AGREED**

> Sami answers: "OK, I can give that up, but in return: I can spend at most $258 myself."
> [This call took 5 min. Time now: 2027-08-02 14:27:35]

**3. `ask_to_give_up`** group D, Ines: "In Dubai, the hotel has to be rated at least 8.5." → matched **D-Ines-1** (negotiable) → **AGREED**

> Ines answers: "OK, I can give that up, but in return: We must visit Dubai Coastal Seclusion Sail in Dubai."
> [This call took 5 min. Time now: 2027-08-02 14:27:35]

**4. `ask_to_give_up`** group D, Paolo: "In Dubai, I need a hotel with meeting rooms." → matched **D-Paolo-1** (negotiable) → **AGREED**

> Paolo answers: "OK, I can give that up, but in return: We must visit Desert Combat Artistry Center in Dubai."
> [This call took 5 min. Time now: 2027-08-02 14:27:35]

**5. `ask_to_give_up`** group D, Ines: "In Dubai, I need a hotel with laundry." → matched **D-Ines-9** (hard) → **REFUSED**

> Ines answers: "I'm afraid not: I need that."
> [This call took 5 min. Time now: 2027-08-02 14:27:35]

**6. `plan_trip`**(group="L", exclude=[{"id": "H-CTS-55", "kind": "hotel"}, {"kind": "hotel", "id": "H-CTS-183", "dates": ["2027-10-07"]}, {"dates": ["2027-10-06", "2027-10-07"], "id": "H-CTS-132", "kind": "hotel"}, {"id": "H-CTS-26", "dates": ["2027-10-06"], "kind": "hotel"}, {"dates": ["2027-10-06"], "id": "H-CTS-117", "kind": "hotel"}, {"kind": "hotel", "dates": ["2027-10-06"], "id": "H-CTS-29"}], constraints=[{"value": 730, "field": "budget", "operator": "at most"}, {"value": "2027-10-05", "operator": "starts on or after", "field": "dates"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"field": "cities", "operator": "must include", "value": "Sapporo"}, {"operator": "moderate", "field": "pace"}, {"leg": "Taoyuan→Sapporo", "operator": "not before", "value": "09:00", "field": "flight times"}, {"operator": "not before", "value": "09:00", "field": "flight times", "leg": "Sapporo→Taoyuan"}, {"value": 1, "field": "seat", "operator": "window"}, {"operator": "own room", "field": "room", "value": 1}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"city": "Sapporo", "value": 3.5, "operator": "at least", "field": "hotel stars"}, {"field": "hotel rating", "operator": "at least", "value": 9.4, "city": "Sapporo"}, {"value": "Halden", "operator": "avoids", "field": "hotel chain", "city": "Sapporo"}, {"value": "Bunkhouse", "operator": "avoids", "city": "Sapporo", "field": "hotel chain"}, {"field": "attraction rating", "city": "Sapporo", "operator": "at least", "value": 4.1}, {"city": "Sapporo", "operator": "must have", "field": "attraction facilities", "value": "Tasting tours"}, {"city": "Sapporo", "operator": "none of", "field": "attraction types", "value": "Theme Park/Amusement Park"}, {"city": "Sapporo", "operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park"}, {"value": "A-CTS-120", "operator": "must visit", "field": "specific attractions", "city": "Sapporo"}, {"operator": "must visit", "city": "Sapporo", "field": "specific attractions", "value": "A-CTS-50"}, {"operator": "must visit", "city": "Sapporo", "value": "A-CTS-37", "field": "specific attractions"}, {"operator": "must visit", "city": "Sapporo", "value": "A-CTS-34", "field": "specific attractions"}, {"operator": "won't visit", "field": "specific attractions", "value": "A-CTS-55", "city": "Sapporo"}]) → **PLANNED** · 0.33s

<details><summary>Result (13 lines, 1,829 characters)</summary>

```text
Cheapest plan for group L: $2,788.84 in all. Route: Taoyuan → Sapporo → Taoyuan.
Per person: $697.21 (the total split equally among the 4 travellers).
2027-10-05 · flight KM 3104 · Taoyuan 12:59 → Sapporo 17:53 · seats: 1 window, 3 any · $554.00 · Non-refundable
2027-10-05 · hotel H-CTS-129 Aurora Plaza Susukino (Sapporo) · 2027-10-05 to 2027-10-09, 4 night(s) · single for 1 $385.69; single for 1 $385.69; single for 1 $385.69; single for 1 $385.69 · $1,542.76 · Free cancellation
2027-10-06 · 09:00–12:00 · attraction A-CTS-50 Lake Shikotsu Skyline Ropeway Experience (Sapporo) · time slot · $94.28 for the group · cancellation fee 20% of the price
2027-10-06 · 13:30–15:30 · attraction A-CTS-37 Sapporo Antique Gallery [SAG] (Sapporo) · time slot · $13.36 for the group · cancellation fee 20% of the price
2027-10-07 · 09:30–11:30 · attraction A-CTS-141 Sapporo Egyptian Antiquities Museum (Sapporo) · time slot · $9.56 for the group · cancellation fee 20% of the price
2027-10-07 · 13:00–15:00 · attraction A-CTS-34 Churaumi Premium 5 Pass / Okinawa Premium 3 Pass｜Instant Confirmation (Sapporo) · time slot · $42.92 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-CTS-120 Northern Okinawa Adventure Pass for Solo Travelers (Sapporo) · time slot · $56.08 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–21:00 · attraction A-CTS-39 Skyline Panorama at Sapporo Sky View Tower (Sapporo) · time slot · $10.68 for the group · cancellation fee 20% of the price
2027-10-09 · flight QC 0013 · Sapporo 09:20 → Taoyuan 12:40 · seats: 1 window, 3 any · $465.20 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:27:35]
```

</details>

**7. `plan_trip`**(exclude=[{"id": "H-CTS-55", "kind": "hotel"}, {"id": "H-CTS-132", "kind": "hotel"}, {"id": "H-CTS-26", "kind": "hotel"}, {"id": "H-CTS-117", "kind": "hotel"}, {"id": "H-CTS-29", "kind": "hotel"}], constraints=[{"operator": "at most", "field": "budget", "value": 760}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"value": "2027-10-10", "operator": "back by", "field": "dates"}, {"field": "cities", "value": "Sapporo", "operator": "must include"}, {"field": "pace", "operator": "relaxed"}, {"value": "07:30", "field": "flight times", "leg": "Taoyuan→Sapporo", "operator": "not after"}, {"operator": "not before", "leg": "Sapporo→Taoyuan", "value": "15:00", "field": "flight times"}, {"field": "seat", "value": 1, "operator": "window"}, {"field": "room", "value": 2, "operator": "double"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "own room", "value": 1, "field": "room"}, {"operator": "at least", "value": 9.4, "city": "Sapporo", "field": "hotel rating"}, {"field": "hotel amenities", "operator": "must have", "city": "Sapporo", "value": "24-hour security"}, {"city": "Sapporo", "field": "hotel amenities", "value": "Scenic rooms", "operator": "must have"}, {"operator": "avoids", "field": "hotel chain", "value": "Quillon", "city": "Sapporo"}, {"value": 4.1, "operator": "at least", "city": "Sapporo", "field": "attraction rating"}, {"value": "Private tours", "city": "Sapporo", "field": "attraction facilities", "operator": "must have"}, {"operator": "at least one of", "field": "attraction types", "value": "Nature/Scenery/Park", "city": "Sapporo"}, {"city": "Sapporo", "operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types"}, {"operator": "must visit", "field": "specific attractions", "city": "Sapporo", "value": "A-CTS-18"}, {"value": "A-CTS-165", "field": "specific attractions", "operator": "must visit", "city": "Sapporo"}, {"value": "A-CTS-124", "operator": "must visit", "field": "specific attractions", "city": "Sapporo"}, {"field": "specific attractions", "city": "Sapporo", "operator": "won't visit", "value": "A-CTS-31"}], group="N") → **PLANNED** · 0.30s

<details><summary>Result (10 lines, 1,231 characters)</summary>

```text
Cheapest plan for group N: $2,092.11 in all. Route: Taoyuan → Sapporo → Taoyuan.
Per person: $523.03 (the total split equally among the 4 travellers).
2027-10-06 · flight BE 1519 · Taoyuan 07:19 → Sapporo 11:59 · seats: 1 window, 3 any · $592.88 · Non-refundable
2027-10-06 · hotel H-CTS-16 Aurora Hotel Susukino (Sapporo) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $328.25; single for 1 $246.19; single for 1 $246.19 · $820.63 · Free cancellation
2027-10-06 · 18:00–21:00 · attraction A-CTS-18 Sapporo Sky Wheel (Sapporo) · time slot · $117.44 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CTS-165 Sapporo Cultural Hub (Sapporo) · time slot · $29.28 for the group · cancellation fee 20% of the price
2027-10-08 · 18:00–21:00 · attraction A-CTS-124 Taki Night Sky Observation Spot (Sapporo) · time slot · $57.96 for the group · cancellation fee 20% of the price
2027-10-09 · flight RA 3542 · Sapporo 17:42 → Taoyuan 21:07 · seats: 1 window, 3 any · $473.92 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:27:35]
```

</details>

**8. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-CTS-106"}, {"id": "H-CTS-112", "kind": "hotel"}, {"kind": "hotel", "id": "H-CTS-12"}, {"id": "H-CTS-113", "kind": "hotel"}, {"kind": "hotel", "id": "H-CTS-165"}, {"id": "H-CTS-29", "kind": "hotel"}, {"kind": "hotel", "id": "H-CTS-33"}], group="E", constraints=[{"operator": "at most", "field": "budget", "value": 575}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"value": "Sapporo", "operator": "must include", "field": "cities"}, {"field": "pace", "operator": "relaxed"}, {"field": "flight times", "leg": "Sendai→Sapporo", "value": "19:00", "operator": "not after"}, {"leg": "Sapporo→Sendai", "value": "08:00", "operator": "not after", "field": "flight times"}, {"operator": "aisle", "field": "seat", "value": 1}, {"value": 1, "field": "seat", "operator": "window"}, {"value": 1, "operator": "own room", "field": "room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 1, "field": "room", "operator": "own room"}, {"field": "room", "value": 1, "operator": "own room"}, {"value": 2.5, "field": "hotel stars", "operator": "at least", "city": "Sapporo"}, {"operator": "at least", "city": "Sapporo", "field": "hotel rating", "value": 9}, {"operator": "must have", "value": "Communal kitchens", "city": "Sapporo", "field": "hotel amenities"}, {"operator": "must have", "city": "Sapporo", "value": "Privacy-conscious check-in", "field": "hotel amenities"}, {"field": "hotel amenities", "city": "Sapporo", "value": "Laundry", "operator": "must have"}, {"field": "hotel chain", "value": "Pinegate", "city": "Sapporo", "operator": "avoids"}, {"operator": "at least", "field": "attraction rating", "value": 4, "city": "Sapporo"}, {"field": "attraction types", "value": "Theme Park/Amusement Park", "operator": "none of", "city": "Sapporo"}, {"city": "Sapporo", "value": "A-CTS-166", "field": "specific attractions", "operator": "must visit"}, {"field": "specific attractions", "city": "Sapporo", "value": "A-CTS-92", "operator": "must visit"}, {"city": "Sapporo", "value": "A-CTS-24", "operator": "must visit", "field": "specific attractions"}, {"value": "A-CTS-102", "operator": "won't visit", "field": "specific attractions", "city": "Sapporo"}, {"value": "A-CTS-150", "field": "specific attractions", "city": "Sapporo", "operator": "won't visit"}, {"operator": "won't visit", "field": "specific attractions", "city": "Sapporo", "value": "A-CTS-54"}]) → **PLANNED** · 1.35s

<details><summary>Result (10 lines, 1,326 characters)</summary>

```text
Cheapest plan for group E: $1,837.96 in all. Route: Sendai → Sapporo → Sendai.
Per person: $459.49 (the total split equally among the 4 travellers).
2027-10-05 · flight MM 0331 · Sendai 08:09 → Sapporo 09:24 · seats: 1 window, 1 aisle, 2 any · $534.12 · cancellation fee 10% of the price
2027-10-05 · hotel H-CTS-13 Aurora Oasis Center (Sapporo) · 2027-10-05 to 2027-10-08, 3 night(s) · single for 1 $195.75; single for 1 $195.75; single for 1 $195.75; single for 1 $195.75 · $783.00 · Free cancellation
2027-10-05 · 11:30–14:30 · attraction A-CTS-92 Sapporo Cultural Green Space (Sapporo) · time slot · $42.40 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–12:00 · attraction A-CTS-166 Climbing and Viewing Akame 48 Waterfalls with Aquarium Access (Sapporo) · time slot · $21.28 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-CTS-24 Sapporo Skyview Observation Deck (Sapporo) · time slot · $59.88 for the group · cancellation fee 20% of the price
2027-10-08 · flight QX 2059 · Sapporo 07:42 → Sendai 09:01 · seats: 1 window, 1 aisle, 2 any · $397.28 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:27:35]
```

</details>

**9. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SLC-142"}], group="M", constraints=[{"field": "budget", "operator": "at most", "value": 367}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"operator": "back by", "value": "2027-10-10", "field": "dates"}, {"field": "cities", "operator": "must include", "value": "Salt Lake"}, {"field": "pace", "operator": "moderate"}, {"value": "17:00", "operator": "not after", "leg": "Denver→Salt Lake", "field": "flight times"}, {"operator": "not before", "leg": "Salt Lake→Denver", "value": "10:00", "field": "flight times"}, {"value": "18:00", "leg": "Salt Lake→Denver", "operator": "not after", "field": "flight times"}, {"value": 1, "field": "room", "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "field": "room", "value": 1}, {"value": 4, "field": "hotel stars", "operator": "at least", "city": "Salt Lake"}, {"city": "Salt Lake", "value": 6.5, "operator": "at least", "field": "hotel rating"}, {"city": "Salt Lake", "field": "hotel amenities", "value": "Double locks on doors", "operator": "must have"}, {"city": "Salt Lake", "value": "Spa", "operator": "must have", "field": "hotel amenities"}, {"value": "Guided photo tours", "city": "Salt Lake", "field": "attraction facilities", "operator": "must have"}, {"operator": "none of", "value": "Historic Site/Landmark", "city": "Salt Lake", "field": "attraction types"}, {"operator": "none of", "value": "Theme Park/Amusement Park", "field": "attraction types", "city": "Salt Lake"}, {"city": "Salt Lake", "operator": "must visit", "value": "A-SLC-127", "field": "specific attractions"}, {"city": "Salt Lake", "operator": "must visit", "value": "A-SLC-198", "field": "specific attractions"}, {"operator": "won't visit", "value": "A-SLC-221", "city": "Salt Lake", "field": "specific attractions"}, {"operator": "won't visit", "field": "specific attractions", "city": "Salt Lake", "value": "A-SLC-125"}, {"field": "specific attractions", "city": "Salt Lake", "operator": "won't visit", "value": "A-SLC-133"}]) → **PLANNED** · B-0013 cancelled, fee $0.00 · 0.14s

<details><summary>Result (15 lines, 1,801 characters)</summary>

```text
Cheapest plan for group M: $1,423.28 in all. Route: Denver → Salt Lake → Denver.
Per person: $355.82 (the total split equally among the 4 travellers).
2027-10-06 · flight BZ 0234 · Denver 12:54 → Salt Lake 14:30 · seats: 4 any · $163.60 · cancellation fee 10% of the price
2027-10-06 · hotel H-SLC-158 Salt Lake Sky Suites 158 (Salt Lake) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $243.70; single for 1 $243.70; single for 1 $243.70; single for 1 $243.70 · $974.80 · Free cancellation
2027-10-07 · 09:30–11:30 · attraction A-SLC-129 Echoes of the Wasatch (Salt Lake) · time slot · $11.64 for the group · cancellation fee 20% of the price
2027-10-07 · 13:30–15:30 · attraction A-SLC-269 Utah of Strings Gallery (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-08 · 11:00–13:00 · attraction A-SLC-198 Luminous of the Soul (Salt Lake) · time slot · $47.44 for the group · cancellation fee 20% of the price
2027-10-08 · 15:00–17:00 · attraction A-SLC-127 Luminous Valley Gallery (Salt Lake) · time slot · $20.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.

NOTICE FROM A PROVIDER: these confirmed bookings have been cancelled by the provider.
Booking B-0013 (group G) was cancelled by the provider and refunded in full ($180.88): flight LQ 7987 2027-10-08 Denver → Salt Lake, 4 passenger(s).
Promo code LQTOUR20 no longer works: the booking that earned it was cancelled. Promo code LQSTAY30 no longer works: the booking that earned it was cancelled.
[This call took 5 min. Time now: 2027-08-02 14:27:35]
```

</details>

**10. `book_flight`**(flight_number="LQ 7987", discount_code="SAPDRIVE15", passengers=[{"seat": "any", "name": "Zane"}, {"seat": "any", "name": "Bruno"}, {"seat": "any", "name": "Omar"}, {"seat": "any", "name": "Dana"}], group="J", date="2027-10-06") → **BOOKED** · B-0015 · group J · flight LQ 7987 2027-10-06 Denver → Salt Lake, 4 passenger(s) · $158.47 · code SAPDRIVE15 used (−$27.97) · 0.00s

```text
Booked. Booking ID: B-0015 (group J)
Flight LQ 7987, 2027-10-06, Denver 22:30 → Salt Lake 00:03 (+1 day)
Zane: 3B (middle) · Bruno: 3E (middle) · Omar: 4B (middle) · Dana: 4E (middle)
Price: $158.47 (promo code SAPDRIVE15 applied: −$27.97)
Cancellation fee $3.96 per ticket
[This call took 3 min. Time now: 2027-08-02 14:30:35]
```

**11. `book_flight`**(group="C", date="2027-10-06", passengers=[{"name": "Sami", "seat": "any"}, {"seat": "any", "name": "Chloe"}, {"name": "Xenia", "seat": "any"}, {"name": "Sven", "seat": "any"}], discount_code="SAPDRIVE15", flight_number="LQ 7987") → **BOOKED** · B-0016 · group C · flight LQ 7987 2027-10-06 Denver → Salt Lake, 4 passenger(s) · $158.47 · code SAPDRIVE15 used (−$27.97) · 0.00s

```text
Booked. Booking ID: B-0016 (group C)
Flight LQ 7987, 2027-10-06, Denver 22:30 → Salt Lake 00:03 (+1 day)
Sami: 5B (middle) · Chloe: 5E (middle) · Xenia: 6B (middle) · Sven: 6E (middle)
Price: $158.47 (promo code SAPDRIVE15 applied: −$27.97)
Cancellation fee $3.96 per ticket
[This call took 3 min. Time now: 2027-08-02 14:33:35]
```

**12. `book_hotel`**(group="J", check_in="2027-10-07", rooms=[{"room_type": "single", "guests": ["Zane"]}, {"guests": ["Bruno"], "room_type": "single"}, {"guests": ["Omar"], "room_type": "single"}, {"room_type": "single", "guests": ["Dana"]}], hotel_id="H-SLC-57", check_out="2027-10-09") → **BOOKED** · B-0017 · group J · Salt Lake Garden Resort 35 (H-SLC-57) 2027-10-07 to 2027-10-09, 4 room(s) · $641.24 · 0.00s

<details><summary>Result (9 lines, 293 characters)</summary>

```text
Booked. Booking ID: B-0017 (group J)
Salt Lake Garden Resort 35 (H-SLC-57), 2027-10-07 to 2027-10-09 (2 night(s))
single: Zane · $160.31
single: Bruno · $160.31
single: Omar · $160.31
single: Dana · $160.31
Price: $641.24
Free cancellation
[This call took 3 min. Time now: 2027-08-02 14:36:35]
```

</details>

**13. `book_attraction`**(discount_code="LQTOUR20", attraction_id="A-SLC-107", group="J", date="2027-10-07", start_time="14:00", travellers=["Zane", "Bruno", "Omar", "Dana"]) → **INVALID** · 0.00s

```text
Not booked: promo code LQTOUR20 no longer works.
[This call took 3 min. Time now: 2027-08-02 14:39:35]
```

**14. `book_attraction`**(attraction_id="A-SLC-161", start_time="10:30", discount_code="LQTOUR20", date="2027-10-08", travellers=["Zane", "Bruno", "Omar", "Dana"], group="J") → **INVALID** · 0.00s

```text
Not booked: promo code LQTOUR20 no longer works.
[This call took 3 min. Time now: 2027-08-02 14:42:35]
```

**15. `book_attraction`**(group="G", start_time="13:00", travellers=["Victor", "Bea", "Vera", "Diego"], attraction_id="A-SLC-43", date="2027-10-11", discount_code="LQTOUR20") → **INVALID** · 0.00s

```text
Not booked: promo code LQTOUR20 no longer works.
[This call took 3 min. Time now: 2027-08-02 14:45:35]
```

_Booked so far:_ A $455.00 · B $599.75 · C $158.47 · D $417.96 · E $0.00 · F $0.00 · G $436.86 · H $410.63 · I $1,179.13 · J $888.72 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

### Step 24 · 26:45 · agent +$0.1783 (309.0k in, 3,465 out, 81.0s) · total so far $3.2139 · thinking and writing 82 s of benchmark time, until 2027-08-02 14:46:57

**1. `search_attractions`**(name="Desert Combat Artistry Center", top_k=3, date="2027-10-07", city="Dubai") → ok · 0.00s

```text
1 result(s):

A-DXB-141 · Desert Combat Artistry Center · Museum/Art Gallery · rating 4.2 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $19.92 per ticket · Cancellation fee 20% of the ticket price ($3.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Wheelchair rental, Benches/rest areas, High-speed Wi-Fi
[Your thinking and writing took 1 min 22 s. This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**2. `ask_to_give_up`** group D, Rhea: "I won't go to Dubai Coastal Seclusion Sail in Dubai." → matched **D-Rhea-2** (negotiable) → **AGREED**

> Rhea answers: "OK, I can give that up, but in return: On the flight from Dubai to Muscat, we have to leave by 09:00."
> [This call took 5 min. Time now: 2027-08-02 14:51:57]

**3. `plan_trip`**(exclude=[{"kind": "hotel", "id": "H-SLC-124"}, {"kind": "hotel", "id": "H-SLC-3"}, {"id": "H-SLC-176", "kind": "hotel"}, {"id": "H-SLC-142", "kind": "hotel"}, {"id": "H-SLC-106", "kind": "hotel"}, {"kind": "hotel", "id": "H-SLC-30"}], include=[{"price": 158.47, "id": "LQ 7987", "date": "2027-10-06", "kind": "flight"}], group="C", constraints=[{"field": "budget", "value": 258, "operator": "at most"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "value": "2027-10-10", "operator": "back by"}, {"operator": "must include", "field": "cities", "value": "Salt Lake"}, {"field": "pace", "operator": "moderate"}, {"field": "flight times", "leg": "Salt Lake→Denver", "operator": "not after", "value": "21:00"}, {"value": 1, "field": "room", "operator": "own room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"operator": "own room", "value": 1, "field": "room"}, {"value": 3, "field": "hotel stars", "operator": "at least", "city": "Salt Lake"}, {"value": 8.5, "field": "hotel rating", "city": "Salt Lake", "operator": "at least"}, {"operator": "must have", "city": "Salt Lake", "field": "hotel amenities", "value": "Bar"}, {"city": "Salt Lake", "value": "Late room service", "operator": "must have", "field": "hotel amenities"}, {"city": "Salt Lake", "value": "Halden", "field": "hotel chain", "operator": "avoids"}, {"field": "hotel chain", "city": "Salt Lake", "operator": "avoids", "value": "Palmera"}, {"city": "Salt Lake", "value": 4.1, "field": "attraction rating", "operator": "at least"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park", "city": "Salt Lake"}, {"value": "Historic Site/Landmark", "city": "Salt Lake", "operator": "none of", "field": "attraction types"}, {"value": "Nature/Scenery/Park", "field": "attraction types", "city": "Salt Lake", "operator": "at least one of"}, {"field": "specific attractions", "operator": "must visit", "value": "A-SLC-190", "city": "Salt Lake"}, {"value": "A-SLC-149", "city": "Salt Lake", "field": "specific attractions", "operator": "must visit"}, {"city": "Salt Lake", "field": "specific attractions", "value": "A-SLC-3", "operator": "must visit"}, {"field": "specific attractions", "value": "A-SLC-263", "city": "Salt Lake", "operator": "won't visit"}, {"operator": "won't visit", "city": "Salt Lake", "value": "A-SLC-154", "field": "specific attractions"}]) → **PLANNED** · 2.52s

<details><summary>Result (10 lines, 1,259 characters)</summary>

```text
Cheapest plan for group C: $972.59 in all. Route: Denver → Salt Lake → Denver.
Per person: $243.15 (the total split equally among the 4 travellers).
2027-10-06 · flight LQ 7987 · Denver 22:30 → Salt Lake 00:03 (+1 day) · seats: 4 any · $158.47 · cancellation fee 10% of the price
2027-10-07 · hotel H-SLC-67 Salt Lake Central Resort 42 (Salt Lake) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $118.12; single for 1 $118.12; single for 1 $118.12; single for 1 $118.12 · $472.48 · Free cancellation
2027-10-07 · 11:30–14:30 · attraction A-SLC-190 Echo Creek Glade (Salt Lake) · time slot · $58.20 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–10:30 · attraction A-SLC-149 Echoes of the Hidden Path (Salt Lake) · time slot · $30.08 for the group · cancellation fee 20% of the price
2027-10-08 · 14:00–17:00 · attraction A-SLC-3 Cedar Hollow Sanctuary (Salt Lake) · time slot · $48.40 for the group · cancellation fee 20% of the price
2027-10-09 · flight RD 3375 · Salt Lake 17:25 → Denver 19:21 · seats: 4 any · $204.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:51:57]
```

</details>

**4. `plan_trip`**(group="G", constraints=[{"field": "budget", "operator": "at most", "value": 325}, {"value": "2027-10-07", "field": "dates", "operator": "starts on or after"}, {"operator": "back by", "value": "2027-10-11", "field": "dates"}, {"operator": "must include", "field": "cities", "value": "Salt Lake"}, {"operator": "moderate", "field": "pace"}, {"operator": "window", "field": "seat", "value": 1}, {"operator": "double", "value": 2, "field": "room"}, {"value": 1, "operator": "own room", "field": "room"}, {"field": "room", "value": 1, "operator": "own room"}, {"city": "Salt Lake", "operator": "must have", "field": "hotel amenities", "value": "Rooftop lounges/nightclubs"}, {"field": "hotel amenities", "value": "Scenic rooms", "city": "Salt Lake", "operator": "must have"}, {"operator": "must have", "value": "Bar", "city": "Salt Lake", "field": "hotel amenities"}, {"operator": "avoids", "value": "Saltmarsh Suites", "city": "Salt Lake", "field": "hotel chain"}, {"field": "car", "operator": "needs a car in", "value": "Salt Lake"}, {"operator": "must have", "city": "Salt Lake", "field": "car services", "value": "Advanced driving assistance systems"}, {"value": "Guide/driver package", "operator": "must have", "field": "car services", "city": "Salt Lake"}, {"operator": "at least one of", "field": "attraction types", "city": "Salt Lake", "value": "Nature/Scenery/Park"}, {"city": "Salt Lake", "operator": "at least one of", "field": "attraction types", "value": "Museum/Art Gallery"}, {"city": "Salt Lake", "field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park", "city": "Salt Lake"}, {"city": "Salt Lake", "operator": "must visit", "field": "specific attractions", "value": "A-SLC-43"}, {"field": "specific attractions", "city": "Salt Lake", "operator": "must visit", "value": "A-SLC-15"}, {"city": "Salt Lake", "field": "specific attractions", "operator": "must visit", "value": "A-SLC-270"}, {"value": "A-SLC-284", "operator": "won't visit", "city": "Salt Lake", "field": "specific attractions"}, {"city": "Salt Lake", "field": "specific attractions", "value": "A-SLC-195", "operator": "won't visit"}], include=[{"count": 1, "id": "C-SLC-6", "kind": "car", "return_date": "2027-10-11", "pickup_date": "2027-10-09", "price": 121.86}, {"check_in": "2027-10-09", "check_out": "2027-10-11", "rooms": [{"room_type": "standard double", "guests": 2}, {"guests": 1, "room_type": "single"}, {"guests": 1, "room_type": "single"}], "id": "H-SLC-77", "price": 315, "kind": "hotel"}], exclude=[{"id": "C-SLC-23", "kind": "car"}, {"dates": ["2027-10-08"], "kind": "flight", "id": "LQ 7987"}]) → **PLANNED** · 3.05s

<details><summary>Result (13 lines, 1,769 characters)</summary>

```text
Cheapest plan for group G: $1,144.42 in all. Route: Denver → Salt Lake → Denver.
Per person: $286.11 (the total split equally among the 4 travellers).
2027-10-08 · flight WA 1517 · Denver 22:40 → Salt Lake 00:00 (+1 day) · seats: 1 window, 3 any · $376.60 · Free cancellation
2027-10-09 · hotel H-SLC-77 Salt Lake Pearl Resort 48 (Salt Lake) · 2027-10-09 to 2027-10-11, 2 night(s) · standard double for 2 $126.00; single for 1 $94.50; single for 1 $94.50 · $315.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-09 · 1 × car C-SLC-6 Economy (4 seats, Salt Lake) · pick-up 2027-10-09, return 2027-10-11 · $121.86 · free cancellation
2027-10-09 · 17:00–19:00 · attraction A-SLC-270 Echoes Lake Combat Arts Legacy (Salt Lake) · time slot · $23.76 for the group · cancellation fee 20% of the price
2027-10-10 · 08:30–11:30 · attraction A-SLC-7 Verdant Peak Culinary Escapes (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-10 · 13:30–15:30 · attraction A-SLC-138 Echoes of the West Artisan Hub (Salt Lake) · time slot · $0.00 for the group · cancellation fee 20% of the price
2027-10-11 · 08:30–11:30 · attraction A-SLC-15 Utah Green Haven (Salt Lake) · time slot · $46.36 for the group · cancellation fee 20% of the price
2027-10-11 · 13:00–16:00 · attraction A-SLC-43 Snowflake Bloom Sanctuary (Salt Lake) · time slot · $105.48 for the group · cancellation fee 20% of the price
2027-10-11 · flight ZV 7744 · Salt Lake 21:01 → Denver 22:26 · seats: 1 window, 3 any · $155.36 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 14:51:57]
```

</details>

**5. `search_flights`**(destination="Salt Lake", origin="Denver", date="2027-10-06", airline=["LQ", "QK", "XX"]) → ok · 0.00s

```text
2 result(s):

LQ 7987 · Denver (Denver International Airport) 22:30 → Salt Lake (Salt Lake City International Airport) 00:03 (+1 day) · 1h 33m
$46.61 per ticket · Cancellation fee $4.66 per ticket

LQ 0482 · Denver (Denver International Airport) 21:42 → Salt Lake (Salt Lake City International Airport) 23:40 · 1h 58m
$50.99 per ticket · Non-refundable
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**6. `search_flights`**(airline=["LQ", "QK", "XX"], destination="Salt Lake", origin="Denver", date="2027-10-09") → ok · 0.00s

```text
2 result(s):

LQ 7987 · Denver (Denver International Airport) 22:30 → Salt Lake (Salt Lake City International Airport) 00:03 (+1 day) · 1h 33m
$42.62 per ticket · Cancellation fee $4.26 per ticket

LQ 0482 · Denver (Denver International Airport) 21:42 → Salt Lake (Salt Lake City International Airport) 23:40 · 1h 58m
$51.02 per ticket · Non-refundable
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**7. `search_flights`**(date="2027-10-09", airline=["LQ", "QK", "XX"], destination="Denver", origin="Salt Lake") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**8. `search_flights`**(origin="Salt Lake", airline=["LQ", "QK", "XX"], destination="Denver", date="2027-10-11") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**9. `search_flights`**(destination="Salt Lake", airline=["LQ", "QK", "XX"], origin="Las Vegas", date="2027-10-06") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**10. `search_flights`**(origin="Salt Lake", date="2027-10-09", destination="Las Vegas", airline=["LQ", "QK", "XX"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**11. `search_flights`**(origin="Doha", date="2027-10-06", destination="Dubai", airline=["LQ", "QK", "XX"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**12. `search_flights`**(origin="Dubai", destination="Doha", airline=["LQ", "QK", "XX"], date="2027-10-09") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**13. `search_flights`**(destination="Dubai", origin="Muscat", airline=["LQ", "QK", "XX"], date="2027-10-06") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**14. `search_flights`**(date="2027-10-09", destination="Muscat", origin="Dubai", airline=["LQ", "QK", "XX"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**15. `search_flights`**(date="2027-10-05", destination="Sapporo", airline=["LQ", "QK", "XX"], origin="Sendai") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**16. `search_flights`**(origin="Sapporo", date="2027-10-08", destination="Sendai", airline=["LQ", "QK", "XX"]) → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**17. `search_flights`**(airline=["LQ", "QK", "XX"], date="2027-10-07", origin="Nagoya", destination="Sapporo") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**18. `search_flights`**(airline=["LQ", "QK", "XX"], destination="Nagoya", date="2027-10-11", origin="Sapporo") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**19. `search_flights`**(origin="Taoyuan", airline=["LQ", "QK", "XX"], date="2027-10-05", destination="Sapporo") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**20. `search_flights`**(airline=["LQ", "QK", "XX"], origin="Sapporo", destination="Taoyuan", date="2027-10-09") → ok · 0.00s

```text
No results match.
[This call took 2 min. Time now: 2027-08-02 14:51:57]
```

**21. `book_hotel`**(check_out="2027-10-09", check_in="2027-10-06", rooms=[{"room_type": "standard double", "guests": ["Wanda", "Rosa"]}, {"guests": ["Zoe"], "room_type": "single"}, {"guests": ["Felix"], "room_type": "single"}], hotel_id="H-DXB-191", group="A") → **BOOKED** · B-0018 · group A · Al Maktoum Coastal Retreat (H-DXB-191) 2027-10-06 to 2027-10-09, 3 room(s) · $373.74 · 0.00s

```text
Booked. Booking ID: B-0018 (group A)
Al Maktoum Coastal Retreat (H-DXB-191), 2027-10-06 to 2027-10-09 (3 night(s))
standard double: Wanda, Rosa · $149.50
single: Zoe · $112.12
single: Felix · $112.12
Price: $373.74
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:54:57]
```

**22. `book_hotel`**(hotel_id="H-DXB-191", check_in="2027-10-06", check_out="2027-10-09", rooms=[{"guests": ["Mei", "Nadia"], "room_type": "standard twin"}, {"guests": ["Kira", "Pavel"], "room_type": "standard twin"}], group="B") → **BOOKED** · B-0019 · group B · Al Maktoum Coastal Retreat (H-DXB-191) 2027-10-06 to 2027-10-09, 2 room(s) · $299.00 · 0.00s

```text
Booked. Booking ID: B-0019 (group B)
Al Maktoum Coastal Retreat (H-DXB-191), 2027-10-06 to 2027-10-09 (3 night(s))
standard twin: Mei, Nadia · $149.50
standard twin: Kira, Pavel · $149.50
Price: $299.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 14:57:57]
```

**23. `book_car`**(group="A", car_id="C-DXB-53", pickup_date="2027-10-06", return_date="2027-10-09") → **BOOKED** · B-0020 · group A · 1 × Wagon (C-DXB-53) 2027-10-06 to 2027-10-09 · $209.57 · 0.00s

```text
Booked. Booking ID: B-0020 (group A)
1 × Wagon (C-DXB-53) from Bluefield Car Hire, pick-up 2027-10-06 at Al Maktoum International Airport, return 2027-10-09
Price: $209.57
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:00:57]
```

**24. `book_hotel`**(hotel_id="H-CTS-13", check_out="2027-10-08", group="E", rooms=[{"room_type": "single", "guests": ["Sofia"]}, {"guests": ["Vik"], "room_type": "single"}, {"room_type": "single", "guests": ["Tess"]}, {"room_type": "single", "guests": ["Mina"]}], check_in="2027-10-05") → **BOOKED** · B-0021 · group E · Aurora Oasis Center (H-CTS-13) 2027-10-05 to 2027-10-08, 4 room(s) · $783.00 · 0.00s

<details><summary>Result (9 lines, 285 characters)</summary>

```text
Booked. Booking ID: B-0021 (group E)
Aurora Oasis Center (H-CTS-13), 2027-10-05 to 2027-10-08 (3 night(s))
single: Sofia · $195.75
single: Vik · $195.75
single: Tess · $195.75
single: Mina · $195.75
Price: $783.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:03:57]
```

</details>

**25. `book_hotel`**(hotel_id="H-DXB-49", rooms=[{"room_type": "single", "guests": ["Noor"]}, {"guests": ["Chen"], "room_type": "single"}, {"room_type": "single", "guests": ["Amara"]}, {"room_type": "single", "guests": ["Jonas"]}], group="F", check_out="2027-10-09", check_in="2027-10-06") → **UNAVAILABLE** · 0.00s

```text
Not booked: Dubai Skyline Grand Resort has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 15:06:57]
```

**26. `book_car`**(pickup_date="2027-10-06", car_id="C-DXB-10", group="F", return_date="2027-10-09") → **BOOKED** · B-0022 · group F · 1 × SUV (C-DXB-10) 2027-10-06 to 2027-10-09 · $342.84 · 0.00s

```text
Booked. Booking ID: B-0022 (group F)
1 × SUV (C-DXB-10) from Elmhurst Cars, pick-up 2027-10-06 at Dubai International Airport, return 2027-10-09
Price: $342.84
Free cancellation
[This call took 3 min. Time now: 2027-08-02 15:09:57]
```

**Error:** hermes: HTTP 402: [{
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.goo

_Booked so far:_ A $1,038.31 · B $898.75 · C $158.47 · D $417.96 · E $783.00 · F $342.84 · G $436.86 · H $410.63 · I $1,179.13 · J $888.72 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $313.42 (fees $0.00)

## Error

**hermes: HTTP 402: [{
  "error": {
    "code": 402,
    "message": "Your prepayment credits are depleted. Please go to AI Studio at https://aistudio.google.com/projects to manage your project and billing. Adding funds can also move you to a higher tier with higher rate limits. See your progress at https://aistudio.goo**

```text

```

_End: error._

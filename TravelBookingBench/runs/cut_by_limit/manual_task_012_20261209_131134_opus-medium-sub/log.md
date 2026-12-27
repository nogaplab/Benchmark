# Episode manual_task_012

|  |  |
|---|---|
| Agent model | `claude-opus-5-5` |
| Started | 2026-12-09T13:11:34 |
| Ended | **error** after 6 agent steps, 4:16 |
| Limits | max 500 steps · max cost none |
| API cost | **total $6.9686** |
| Agent calls | $6.9686 · 6 calls · 797,623 in (54,162 cached) · 32,162 out (11,199 reasoning) · 235.7s waiting · 0 retries |
| Agent context at its largest | 170.4k tokens · 70 messages · 318,178 characters |

## Summary

- **Actions:** 78 tool calls (78 without the free tools write_note, compute_travel_time, list_room_types), at most 27 in one step; 0 repeated an earlier call exactly.
- **Agent steps:** 6: 6 with tool calls, 0 text only (reminded that text reaches no one); thinking returned in 0.
- **Bookings:** 16 made, 0 cancelled (fees $0.00), 9 unavailable, 0 offers (0 accepted, 0 declined), 0 invalid calls.
- **Promo codes:** earned EYSAPPORO30, OSAHOME10; used none.
- **First step with:** a give-up request None, a search 1, a booking 4, finish None.
- **Benchmark time:** 102.9 minutes, from 2027-08-02 09:00:00 to 2027-08-02 10:42:55 (thinking and writing 3.9; calls, each with its full time, also when they ran at the same time: plan_trip 105, search_attractions 75, book_hotel 45, book_flight 24, search_hotels 5, search_cars 4, book_car 3, book_attraction 3). Expired: 0 tries to use a code, 0 answers to an offer. Cancelled after the free cancellation had ended: 0 (fees $0.00). Discounts taken back: $0.00.
- **Real time:** 4:16 in all; agent model 235.7s, tools 12.9s.

### Tool calls

| Tool | Calls | booked | no_plan | ok | planned | unavailable |
|---|---|---|---|---|---|---|
| `search_attractions` | 30 |  |  | 30 |  |  |
| `plan_trip` | 21 |  | 1 |  | 20 |  |
| `book_hotel` | 15 | 7 |  |  |  | 8 |
| `book_flight` | 8 | 8 |  |  |  |  |
| `search_hotels` | 1 |  |  | 1 |  |  |
| `search_cars` | 1 |  |  | 1 |  |  |
| `book_car` | 1 |  |  |  |  | 1 |
| `book_attraction` | 1 | 1 |  |  |  |  |

### Give-up requests

| Group | Requests | Agreed | Refused | Not matched | Asked again | Agreements |
|---|---|---|---|---|---|---|
| A | 0 | 0 | 0 | 0 | 0 | — |
| B | 0 | 0 | 0 | 0 | 0 | — |
| C | 0 | 0 | 0 | 0 | 0 | — |
| D | 0 | 0 | 0 | 0 | 0 | — |
| E | 0 | 0 | 0 | 0 | 0 | — |
| F | 0 | 0 | 0 | 0 | 0 | — |
| G | 0 | 0 | 0 | 0 | 0 | — |
| H | 0 | 0 | 0 | 0 | 0 | — |
| I | 0 | 0 | 0 | 0 | 0 | — |
| J | 0 | 0 | 0 | 0 | 0 | — |
| K | 0 | 0 | 0 | 0 | 0 | — |
| L | 0 | 0 | 0 | 0 | 0 | — |
| M | 0 | 0 | 0 | 0 | 0 | — |
| N | 0 | 0 | 0 | 0 | 0 | — |
| O | 0 | 0 | 0 | 0 | 0 | — |

### Bookings at the end

**Group A:** $481.64 ($481.64 active bookings + $0.00 fees)

- B-0001 · group A · flight IL 3270 2027-10-07 Seoul → Osaka, 4 passenger(s) · $99.16 · non-refundable
- B-0002 · group A · flight EY 8550 2027-10-11 Osaka → Seoul, 4 passenger(s) · $213.76 · earned EYSAPPORO30 · free
- B-0010 · group A · Osaka Riverside Boat Tour (A-KIX-91) 2027-10-07 12:00, 4 ticket(s) · $168.72 · earned OSAHOME10 · fee: 20% of the ticket price

**Group B:** $373.72 ($373.72 active bookings + $0.00 fees)

- B-0003 · group B · flight OW 3777 2027-10-04 Seoul → Fukuoka, 4 passenger(s) · $102.88 · free
- B-0004 · group B · flight WY 4318 2027-10-08 Fukuoka → Seoul, 4 passenger(s) · $270.84 · non-refundable

**Group C:** $917.64 ($917.64 active bookings + $0.00 fees)

- B-0005 · group C · flight EZ 9864 2027-10-05 Shanghai → Naha, 4 passenger(s) · $412.24 · non-refundable
- B-0006 · group C · flight TO 1844 2027-10-09 Naha → Shanghai, 4 passenger(s) · $505.40 · free

**Group D:** $958.98 ($958.98 active bookings + $0.00 fees)

- B-0007 · group D · flight XK 4280 2027-10-07 Seoul → Osaka, 4 passenger(s) · $97.08 · fee: 10% of the price
- B-0008 · group D · flight EY 8550 2027-10-11 Osaka → Seoul, 4 passenger(s) · $213.76 · free
- B-0009 · group D · Nishi Retreat Center (H-KIX-140) 2027-10-07 to 2027-10-11, 2 room(s) · $648.14 · free

**Group E:** $666.26 ($666.26 active bookings + $0.00 fees)

- B-0011 · group E · Canal Garden Nishi (H-FUK-153) 2027-10-06 to 2027-10-09, 3 room(s) · $666.26 · free

**Group F:** $704.00 ($704.00 active bookings + $0.00 fees)

- B-0012 · group F · Kokusai West Coast Loft Center Route 330 (H-OKA-74) 2027-10-04 to 2027-10-08, 2 room(s) · $704.00 · free

**Group G:** $672.00 ($672.00 active bookings + $0.00 fees)

- B-0013 · group G · Umeda Palace Nishi (H-KIX-178) 2027-10-08 to 2027-10-11, 4 room(s) · $672.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100

**Group H:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group I:** $825.16 ($825.16 active bookings + $0.00 fees)

- B-0015 · group I · Ashibina Pacific Oasis Square Sunabe (H-OKA-26) 2027-10-06 to 2027-10-09, 4 room(s) · $825.16 · free

**Group J:** $448.00 ($448.00 active bookings + $0.00 fees)

- B-0014 · group J · Umeda Palace Nishi (H-KIX-178) 2027-10-08 to 2027-10-11, 2 room(s) · $448.00 · fee: 10% of the price or the first night, whichever is cheaper, at most $100

**Group K:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group L:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group M:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group N:** $0.00 ($0.00 active bookings + $0.00 fees)

- (nothing booked)

**Group O:** $493.32 ($493.32 active bookings + $0.00 fees)

- B-0016 · group O · Grand Court Mihama (H-OKA-135) 2027-10-07 to 2027-10-09, 4 room(s) · $493.32 · free

<details><summary>Timeline: cost, actions and money booked after each step (6 steps; also in timeline.csv)</summary>

| Step | Time | Agent $ | Agent tokens in | Tool calls | Actions | Give-up requests | Unavailable | Active bookings | Booked A | Booked B | Booked C | Booked D | Booked E | Booked F | Booked G | Booked H | Booked I | Booked J | Booked K | Booked L | Booked M | Booked N | Booked O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0:10 | $0.1387 | 23.5k | 5 | 5 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 2 | 0:39 | $1.2430 | 130.2k | 32 | 32 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 3 | 2:27 | $2.6594 | 140.7k | 47 | 47 | 0 | 0 | 0 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 4 | 3:10 | $4.0758 | 163.6k | 57 | 57 | 0 | 0 | 8 | $312.92 | $373.72 | $917.64 | $310.84 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 5 | 3:24 | $5.4687 | 169.1k | 63 | 63 | 0 | 4 | 10 | $481.64 | $373.72 | $917.64 | $958.98 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 | $0.00 |
| 6 | 4:09 | $6.9686 | 170.4k | 78 | 78 | 0 | 9 | 16 | $481.64 | $373.72 | $917.64 | $958.98 | $666.26 | $704.00 | $672.00 | $0.00 | $825.16 | $448.00 | $0.00 | $0.00 | $0.00 | $0.00 | $493.32 |

</details>

## Setup

<details><summary>System prompt</summary>

```text
You are a travel booking assistant. You plan and book trips for 15 groups of travellers at the same time (groups A, B, C, D, E, F, G, H, I, J, K, L, M, N and O).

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
- Keep the cost as low as you can, but the travellers' requirements come first. Cancellation fees count as cost too.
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
> Group A: Four colleagues from Seoul: Osaka, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Boris (colleague, 37), Malik (colleague, 37), Pavel (colleague, 50), Hugo (colleague, 36)
> Boris: "Hi! We're four colleagues from Seoul, planning Osaka: 5 days, sometime 4 October 2027 to 13 October 2027. In Osaka, I need a hotel with rooftop lounges/nightclubs. In Osaka, every place we visit needs benches/rest areas. No theme parks for me. I can't leave before 6 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $460 myself. I want my own room. I need an aisle seat."
> Malik: "Count me in. I won't go to Kagoshima Style Cultural Park & Imperial Heritage Museum in Osaka. I won't go to Osaka Cultural Dive Experience in Osaka. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $465 myself. I want my own room. On the flight from Seoul to Osaka, we have to leave by 18:00. I won't stay at any Halden hotel."
> Pavel: "Sounds great. In Osaka, the hotel has to be rated at least 9.2. In Osaka, every place we visit has to be rated at least 4. I can't leave before 6 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $470 myself. I want my own room. On the flight from Osaka to Seoul, we have to leave by 20:00. We must visit Osaka Riverside Boat Tour in Osaka."
> Hugo: "In Osaka, I need a hotel with 24-hour security. In Osaka, no historic sites for me. I won't go to Alpaca Green Park Experience in Osaka. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $475 myself. I want my own room. In Osaka, the hotel has to be rated at least 7."
>
> Group B: A family of 4 from Seoul: Fukuoka, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Sven (parent, 52), Uma (parent, 46), Nadia (child, 13), Nico (child, 10)
> Sven: "Hey, we're planning 5 days in Fukuoka, leaving from Seoul sometime 2 October 2027 to 11 October 2027. In Fukuoka, I need a hotel with at least 4 stars. In Fukuoka, every place we visit needs charging stations. No theme parks for me. I can't leave before 4 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $465 myself. Uma and I will share a double room. I won't go to Fukuoka Skyview Tower Experience in Fukuoka."
> Uma: "In Fukuoka, I need a hotel with parking. In Fukuoka, every place we visit has to be rated at least 4.3. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $470 myself. Sven and I will share a double room. We must visit Kurashiki Heritage Walk in Fukuoka. In Fukuoka, the hotel has to be rated at least 6.5. In Fukuoka we have to visit a park or nature spot."
> Nadia: "Can't wait! On the flight from Fukuoka to Seoul, I can't leave before 13:45. I won't go to Nokonoshima Eco Adventure Park in Fukuoka. I can't leave before 4 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $475 myself. Nico and I will share a double room. In Fukuoka, every place we visit has to be rated at least 4. In Fukuoka, the hotel has to be rated at least 7.5."
> Nico: "Hi all! In Fukuoka, I need a hotel with double locks on doors. In Fukuoka, no museums or galleries for me. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $480 myself. Nadia and I will share a double room. In Fukuoka, every place we visit has to be rated at least 3.9. I need a window seat. I won't go to Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka."
>
> Group C: A family of 4 from Shanghai: Naha, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Lucia (parent, 57), Sara (parent, 47), Bruno (child, 14), Theo (child, 14)
> Lucia: "Hello, can you help us book a trip? We're a family of 4 from Shanghai: Naha, 5 days, sometime 2 October 2027 to 11 October 2027. In Naha, the hotel has to be rated at least 9.2. In Naha, every place we visit has to be rated at least 4.3. No theme parks for me. I can't leave before 4 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $980 myself. Sara and I will share a double room. I won't stay at any Corvina hotel. Thanks!"
> Sara: "Count me in. In Naha, I need a hotel with breakfast with dietary options. On the flight from Shanghai to Naha, I can't leave before 10:00. I have to be back by 9 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $985 myself. Lucia and I will share a double room. I need an aisle seat. In Naha, I need a hotel with at least 2.5 stars. In Naha we have to visit a park or nature spot."
> Bruno: "Count me in. On the flight from Naha to Shanghai, I can't leave before 16:30. In Naha, no historic sites for me. I can't leave before 4 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $990 myself. Theo and I will share a double room. I won't stay at any Halden hotel. I need an aisle seat. In Naha, I need a hotel with at least 2.5 stars."
> Theo: "Count me in. In Naha, I need a hotel with premium bedding. In Naha, no museums or galleries for me. I won't go to Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island in Naha. I have to be back by 9 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $995 myself. Bruno and I will share a double room. In Naha, I need a hotel with at least 2.5 stars."
>
> Group D: A family of 4 from Seoul: Osaka, 5 days, round trip, sometime 4 October 2027 to 13 October 2027.
> Members: Nora (parent, 49), Diego (parent, 30), Karin (child, 17), Vera (child, 17)
> Nora: "Hello, can you help us book a trip? We're a family of 4 from Seoul: Osaka, 5 days, sometime 4 October 2027 to 13 October 2027. In Osaka, the car needs remote shoots. In Osaka, every place we visit has to be rated at least 4. No theme parks for me. I can't leave before 6 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $400 myself. I'll share a room with Karin, but with separate beds. We must visit Dotonbori Lantern Festival Market in Osaka. In Osaka, every place we visit needs high-speed wi-fi. Thanks!"
> Diego: "Hi all! In Osaka, the car has to be a Sedan. On the flight from Osaka to Seoul, I can't leave before 12:30. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $405 myself. I'll share a room with Vera, but with separate beds. We need a car in Osaka. In Osaka we have to visit a park or nature spot."
> Karin: "Count me in. In Osaka, the car needs chauffeured car. In Osaka, every place we visit needs self-guided tours. I can't leave before 6 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $410 myself. I'll share a room with Nora, but with separate beds. In Osaka, I need a hotel with meeting rooms. In Osaka, I need a hotel with at least 2.5 stars. I won't go to Okinawa Heritage Park in Osaka."
> Vera: "Great plan. In Osaka, no museums or galleries for me. I won't go to Harukas 300 Skydeck Experience in Osaka. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $415 myself. I'll share a room with Diego, but with separate beds. In Osaka, every place we visit has to be rated at least 3.7. In Osaka, every place we visit needs high-speed wi-fi."
>
> Group E: A family of 4 from Tokyo: Fukuoka, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Jonas (parent, 36), Leo (parent, 29), Tess (child, 17), Zoe (child, 13)
> Jonas: "Hi! We'd like to go from Tokyo to Fukuoka for 5 days, sometime 2 October 2027 to 11 October 2027. In Fukuoka, the car has to be a Wagon. I won't go to Nokonoshima Eco Adventure Park in Fukuoka. I can't leave before 4 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $450 myself. Leo and I will share a double room. We need a car in Fukuoka. In Fukuoka we have to visit a park or nature spot. In Fukuoka, I need a hotel with surveillance cameras. Can you sort out the bookings?"
> Leo: "Hi all! In Fukuoka, the car needs remote shoots. On the flight from Tokyo to Fukuoka, I can't leave before 09:45. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $455 myself. Jonas and I will share a double room. In Fukuoka, every place we visit has to be rated at least 4. I need a window seat."
> Tess: "Great plan. In Fukuoka, every place we visit has to be rated at least 4.2. In Fukuoka, no museums or galleries for me. No theme parks for me. I can't leave before 4 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $460 myself. I want my own room. In Fukuoka, I need a hotel with 24-hour front desk."
> Zoe: "In Fukuoka, the car needs guide/driver package. On the flight from Fukuoka to Tokyo, I can't leave before 08:15. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $465 myself. I want my own room. In Fukuoka, I need a hotel with at least 3 stars. In Fukuoka, I need a hotel with laundry."
>
> Group F: A family of 4 from Seoul: Naha, 5 days, round trip, sometime 2 October 2027 to 11 October 2027.
> Members: Clara (parent, 54), Max (parent, 41), Aiko (child, 14), Carlos (child, 12)
> Clara: "Hello, can you help us book a trip? We're a family of 4 from Seoul: Naha, 5 days, sometime 2 October 2027 to 11 October 2027. In Naha, the car has to be a Wagon. I won't go to Naha Oceanic View Aquarium in Naha. I can't leave before 4 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $525 myself. Max and I will share a double room. We need a car in Naha. In Naha, I need a hotel with at least 2.5 stars. In Naha, the hotel has to be rated at least 7. Can you sort out the bookings?"
> Max: "Count me in. In Naha, the car needs guide/driver package. In Naha, no museums or galleries for me. I have to be back by 9 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $530 myself. Clara and I will share a double room. We must visit Naha Miyako Submarine Sanctuary in Naha. In Naha, I need a hotel with gym."
> Aiko: "Sounds great. In Naha, the car needs airport safe waiting areas. In Naha, every place we visit needs skip the line passes. I can't leave before 4 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $535 myself. Carlos and I will share a double room. I need a window seat. On the flight from Seoul to Naha, we have to leave by 19:00. In Naha, I need a hotel with at least 2.5 stars."
> Carlos: "Hi all! In Naha, every place we visit needs night markets. In Naha, no historic sites for me. No theme parks for me. I have to be back by 9 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $540 myself. Aiko and I will share a double room. I won't stay at any Velmora hotel. In Naha, I need a hotel with at least 2.5 stars."
>
> Group G: Four colleagues from Seoul: Osaka, 4 days, round trip, sometime 5 October 2027 to 13 October 2027.
> Members: Dmitri (colleague, 49), Laura (colleague, 55), Sofia (colleague, 39), Noor (colleague, 55)
> Dmitri: "Hello, can you help us book a trip? We're four colleagues from Seoul: Osaka, 4 days, sometime 5 October 2027 to 13 October 2027. I won't go to Osaka Starlight Planetarium in Osaka. In Osaka, every place we visit has to be rated at least 4.2. I can't leave before 7 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $380 myself. I want my own room. We need a car in Osaka. On the flight from Seoul to Osaka, we have to leave by 18:00. Can you sort out the bookings? We need to stay in the same hotel as group J for the first 2 nights."
> Laura: "In Osaka, the car has to be a Sedan. On the flight from Osaka to Seoul, I can't leave before 13:00. No theme parks for me. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $385 myself. I want my own room. We must visit Hero Showcase Experience + Fan Meet Event in Osaka."
> Sofia: "Count me in. In Osaka, the car needs first-class car. In Osaka, no historic sites for me. I can't leave before 7 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $390 myself. I want my own room. On the flight from Seoul to Osaka, I can't leave before 07:00. In Osaka, every place we visit has to be rated at least 4. I need an aisle seat."
> Noor: "In Osaka, the car needs remote shoots. I won't go to Osaka Goryokaku Tower in Osaka. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $395 myself. I want my own room. In Osaka, every place we visit has to be rated at least 3.9. On the flight from Seoul to Osaka, I can't leave before 09:00."
>
> Group H: Four friends from Tokyo: Fukuoka, 4 days, round trip, sometime 3 October 2027 to 11 October 2027.
> Members: Bea (friend, 35), Wanda (friend, 37), Soren (friend, 28), Wen (friend, 50)
> Bea: "Hi! We're four friends from Tokyo, planning Fukuoka: 4 days, sometime 3 October 2027 to 11 October 2027. In Fukuoka, I need a hotel with breakfast with dietary options. I won't go to Fukuoka Skyview Hub in Fukuoka. I can't leave before 5 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $415 myself. Wanda and I will share a double room. In Fukuoka, I need a hotel with at least 2.5 stars. In Fukuoka we have to visit a museum or gallery. I won't stay at any Halden hotel."
> Wanda: "Sounds great. In Fukuoka, the hotel has to be rated at least 9. I won't go to Fukuoka City Kanazawa Wildlife Park in Fukuoka. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $420 myself. Bea and I will share a double room. In Fukuoka, I need a hotel with communal kitchens. I need an aisle seat. In Fukuoka, every place we visit has to be rated at least 3.9."
> Soren: "Great plan. In Fukuoka, I need a hotel with at least 4 stars. In Fukuoka, every place we visit has to be rated at least 4.1. I can't leave before 5 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $425 myself. Wen and I will share a double room. We must visit Okinawa Japan Southeast Botanical Gardens in Fukuoka. In Fukuoka, I need a hotel with laundry. We have to be on the same flight from Tokyo to Fukuoka as group K."
> Wen: "Sounds great. In Fukuoka, every place we visit needs sunset cruises. On the flight from Fukuoka to Tokyo, I can't leave before 19:30. No theme parks for me. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $430 myself. Soren and I will share a double room. In Fukuoka, I need a hotel with at least 2.5 stars. I won't go to Climbing and Viewing Akame 48 Waterfalls and Aquarium Access in Fukuoka."
>
> Group I: Four friends from Tokyo: Naha, 5 days, round trip, sometime 3 October 2027 to 12 October 2027.
> Members: Nils (friend, 39), Tomas (friend, 54), Victor (friend, 32), Delia (friend, 37)
> Nils: "Hi! We're four friends from Tokyo, planning Naha: 5 days, sometime 3 October 2027 to 12 October 2027. In Naha, the car needs guide/driver package. On the flight from Tokyo to Naha, I can't leave before 21:15. I can't leave before 5 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $615 myself. I want my own room. We need a car in Naha. In Naha, I need a hotel with at least 3 stars. In Naha, the hotel has to be rated at least 7.5. Looking forward to it."
> Tomas: "Great plan. In Naha, every place we visit has to be rated at least 4.1. I won't go to Naha Seafood Tenth Dishes Tatsura in Naha. I have to be back by 10 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $620 myself. I want my own room. In Naha, I need a hotel with at least 2.5 stars. On the flight from Naha to Tokyo, I can't leave before 08:00. In Naha, the hotel has to be rated at least 7."
> Victor: "Can't wait! In Naha, the car has to be a Compact. In Naha, no museums or galleries for me. I can't leave before 5 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $625 myself. I want my own room. We must visit Meiji Heritage Park in Naha. In Naha, I need a hotel with at least 2.5 stars. I won't stay at any Cobalt Stay hotel."
> Delia: "In Naha, the car needs airport safe waiting areas. In Naha, every place we visit needs security. No theme parks for me. I have to be back by 10 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $630 myself. I want my own room. On the flight from Naha to Tokyo, we have to leave by 18:00. I won't go to Shimabara Castle and Kaimana School Complex in Naha."
>
> Group J: Four friends from Hong Kong: Osaka, 4 days, round trip, sometime 5 October 2027 to 13 October 2027.
> Members: Hiro (friend, 25), Rina (friend, 58), Vik (friend, 49), Xenia (friend, 46)
> Hiro: "Hi! We're four friends from Hong Kong, planning Osaka: 4 days, sometime 5 October 2027 to 13 October 2027. In Osaka, the car needs remote shoots. In Osaka, no historic sites for me. I can't leave before 7 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $500 myself. Rina and I will share a double room. We need a car in Osaka. On the flight from Osaka to Hong Kong, we have to leave by 21:00. Can you sort out the bookings?"
> Rina: "Great plan. In Osaka, the car needs guide/driver package. No theme parks for me. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $505 myself. Hiro and I will share a double room. We must visit Osaka City Kanazawa Wildlife Park in Osaka. In Osaka, every place we visit has to be rated at least 4.2."
> Vik: "Great plan. In Osaka, every place we visit needs scenic spots. I won't go to Alpaca Green Park Experience in Osaka. I won't go to Osaka Asahiyama Wildlife Sanctuary in Osaka. I can't leave before 7 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $510 myself. Xenia and I will share a double room. On the flight from Osaka to Hong Kong, I can't leave before 07:00."
> Xenia: "Hi all! In Osaka, the car has to be a Sedan. In Osaka, no museums or galleries for me. I have to be back by 11 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $515 myself. Vik and I will share a double room. In Osaka, every place we visit has to be rated at least 4. I won't go to Shuzenji’s Century Hot Spring Resort in Osaka. On the flight from Osaka to Hong Kong, I can't leave before 09:00."
>
> Group K: Four colleagues from Tokyo: Fukuoka, 4 days, round trip, sometime 3 October 2027 to 11 October 2027.
> Members: Ravi (colleague, 46), Oskar (colleague, 47), Wim (colleague, 59), Yara (colleague, 27)
> Ravi: "Hi! We'd like to go from Tokyo to Fukuoka for 4 days, sometime 3 October 2027 to 11 October 2027. In Fukuoka, every place we visit needs benches/rest areas. I won't go to Skyline Observation Deck at Fukuoka Tower in Fukuoka. I can't leave before 5 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $345 myself. I want my own room. In Fukuoka, every place we visit has to be rated at least 4.1. In Fukuoka, I need a hotel with at least 2.5 stars. Thanks!"
> Oskar: "Can't wait! In Fukuoka, the hotel has to be rated at least 9.2. In Fukuoka, every place we visit has to be rated at least 4.2. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $350 myself. I want my own room. I won't go to Kyushu Itoshima｜Shiraito Falls, Raizan Senjoji Temple, Ichiran Ramen Forest, Sakurai Futamigaura, Meotoiwa One-Day Tour｜Depart from Fukuoka in Fukuoka. In Fukuoka, I need a hotel with laundry. In Fukuoka, I need a hotel with at least 2.5 stars."
> Wim: "Sounds great. In Fukuoka, I need a hotel with at least 3.5 stars. I won't go to JR Tower Sky View T38 Access in Fukuoka in Fukuoka. No theme parks for me. I can't leave before 5 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $355 myself. I want my own room. I need an aisle seat."
> Yara: "Count me in. In Fukuoka, I need a hotel with sunrise calls. On the flight from Fukuoka to Tokyo, I can't leave before 12:00. I have to be back by 9 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $360 myself. I want my own room. We must visit CAVE FUKUOKA Limestone Cave Experience in Fukuoka. I need an aisle seat."
>
> Group L: Four friends from Tokyo: Naha, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Chen (friend, 52), Ugo (friend, 32), Tara (friend, 33), Rhea (friend, 59)
> Chen: "Hey, we're planning 4 days in Naha, leaving from Tokyo sometime 4 October 2027 to 12 October 2027. In Naha, the car needs airport safe waiting areas. I won't go to Kinnikuman Cultural Experience Center in Naha. I can't leave before 6 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $490 myself. Ugo and I will share a double room. We need a car in Naha. In Naha, every place we visit has to be rated at least 3.8. I need an aisle seat. Looking forward to it."
> Ugo: "Hi all! In Naha, the car needs guide/driver package. I won't go to Climbing and Exploring Akame 47 Waterfalls and Aquarium (Nakamura City, Naha Prefecture) in Naha. I have to be back by 10 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $495 myself. Chen and I will share a double room. In Naha we have to visit a park or nature spot. I won't stay at any Lotus Lane hotel. In Naha, I need a hotel with at least 3 stars."
> Tara: "Can't wait! In Naha, the car has to be a Wagon. In Naha, every place we visit has to be rated at least 4.2. I can't leave before 6 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $500 myself. Rhea and I will share a double room. We must visit Kouri Ocean View Observation Deck in Naha. In Naha, I need a hotel with at least 2.5 stars."
> Rhea: "Can't wait! In Naha, every place we visit needs evening shows. On the flight from Tokyo to Naha, I can't leave before 21:00. No theme parks for me. I have to be back by 10 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want to take it easy: one or two visits, four hours at most. I can spend at most $505 myself. Tara and I will share a double room. I won't stay at any Quillon hotel. In Naha, every place we visit has to be rated at least 4."
>
> Group M: A family of 4 from Seoul: Osaka, 5 days, round trip, sometime 5 October 2027 to 14 October 2027.
> Members: Farah (parent, 54), Hana (parent, 41), Yusuf (child, 17), Idris (child, 13)
> Farah: "Hi! We're a family of 4 from Seoul, planning Osaka: 5 days, sometime 5 October 2027 to 14 October 2027. I won't go to Osaka, Japan｜Tadao Ando Youth Art Gallery in Osaka. I won't go to Osaka Science and Innovation Center in Osaka. I won't go to Osaka Expo Heritage Park | EXPO’70 Memorial Site in Osaka. I can't leave before 7 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $480 myself. Hana and I will share a double room. I won't stay at any Palmera hotel. Can you sort out the bookings?"
> Hana: "Sounds great. In Osaka, the hotel has to be rated at least 9.4. On the flight from Seoul to Osaka, I can't leave before 12:00. I have to be back by 12 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $485 myself. Farah and I will share a double room. We need a car in Osaka. We must visit Osaka Skyview Observation Deck in Osaka."
> Yusuf: "Sounds great. In Osaka, I need a hotel with at least 3.5 stars. In Osaka, every place we visit needs food markets. I can't leave before 7 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $490 myself. Idris and I will share a double room. On the flight from Osaka to Seoul, I can't leave before 07:00. I need an aisle seat."
> Idris: "In Osaka, I need a hotel with high-speed wi-fi. No theme parks for me. I have to be back by 12 October 2027. We can't drop Osaka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $495 myself. Yusuf and I will share a double room. I won't stay at any Velmora hotel. I won't go to Hero Showcase Experience + Fan Meet Event in Osaka."
>
> Group N: A family of 4 from Tokyo: Fukuoka, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Paolo (parent, 48), Olga (parent, 32), Henrik (child, 10), Amara (child, 11)
> Paolo: "Hello, can you help us book a trip? We're a family of 4 from Tokyo: Fukuoka, 4 days, sometime 4 October 2027 to 12 October 2027. In Fukuoka, the hotel has to be rated at least 9.2. In Fukuoka, every place we visit needs vip exclusive events. I can't leave before 6 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $375 myself. Olga and I will share a double room. On the flight from Tokyo to Fukuoka, we have to leave by 20:00. In Fukuoka, I need a hotel with late room service. Thanks!"
> Olga: "Hi all! In Fukuoka, I need a hotel with at least 4 stars. In Fukuoka, no museums or galleries for me. I won't go to Hokkaido Asahiyama Wildlife Sanctuary in Fukuoka. I have to be back by 10 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $380 myself. Paolo and I will share a double room. I won't stay at any Quillon hotel. In Fukuoka, every place we visit has to be rated at least 4."
> Henrik: "In Fukuoka, I need a hotel with bathtubs/jacuzzis. No theme parks for me. I can't leave before 6 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $385 myself. Amara and I will share a double room. On the flight from Tokyo to Fukuoka, I can't leave before 10:00. I won't stay at any Kestrel hotel. In Fukuoka, every place we visit has to be rated at least 4.2."
> Amara: "Great plan. In Fukuoka, no historic sites for me. On the flight from Fukuoka to Tokyo, I can't leave before 09:00. I have to be back by 10 October 2027. We can't drop Fukuoka; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $390 myself. Henrik and I will share a double room. In Fukuoka, the hotel has to be rated at least 6.5. I need a window seat."
>
> Group O: Four friends from Tokyo: Naha, 4 days, round trip, sometime 4 October 2027 to 12 October 2027.
> Members: Kenji (friend, 29), Ana (friend, 59), Daniel (friend, 45), Mei (friend, 55)
> Kenji: "Hello, can you help us book a trip? We're four friends from Tokyo: Naha, 4 days, sometime 4 October 2027 to 12 October 2027. In Naha, no museums or galleries for me. I won't go to Naha Marine Life Exploration Center in Naha. I can't leave before 6 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $515 myself. I want my own room. We need a car in Naha. In Naha, I need a hotel with at least 2.5 stars. I won't stay at any Halden hotel."
> Ana: "Count me in. In Naha, the car needs advanced driving assistance systems. On the flight from Tokyo to Naha, I can't leave before 08:00. No theme parks for me. I have to be back by 10 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $520 myself. I want my own room. I won't stay at any Aurelia hotel. We must visit Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet in Naha."
> Daniel: "Count me in. In Naha, the car has to be an Economy. I won't go to Alpaca Green Valley Adventure in Naha. I can't leave before 6 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $525 myself. I want my own room. I need a window seat. In Naha, the hotel has to be rated at least 6.5. In Naha, I need a hotel with privacy-conscious check-in."
> Mei: "Sounds great. In Naha, the car needs free wi-fi. In Naha, every place we visit needs sunset cruises. I have to be back by 10 October 2027. We can't drop Naha; it has to stay in the trip. On the days we're not flying, we want about half the day out: four to six hours of visits. I can spend at most $530 myself. I want my own room. I won't stay at any Kestrel hotel. I need a window seat."

## Steps

### Step 1 · 0:10 · agent +$0.1387 (23.5k in, 965 out, 9.3s) · total so far $0.1387 · thinking and writing 9 s of benchmark time, until 2027-08-02 09:00:09

**1. `search_attractions`**(city="Osaka", date="2027-10-08", top_k=60) → ok · 0.01s

<details><summary>Result (242 lines, 35,236 characters)</summary>

```text
191 result(s):

A-KIX-79 · Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $1.64 per ticket · Cancellation fee 20% of the ticket price ($0.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-KIX-77 · Osaka Seafood Tenth Dishes Tatsura · Nature/Scenery/Park · rating 5.0 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $1.82 per ticket · Cancellation fee 20% of the ticket price ($0.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-KIX-41 · Osaka Cultural Performance Hall · Museum/Art Gallery · rating 5.0 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $3.98 per ticket · Cancellation fee 20% of the ticket price ($0.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-KIX-125 · Arima Onsen Taiko No Yu Spa and Cultural Park · Historic Site/Landmark · rating 5.0 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.39 per ticket · Cancellation fee 20% of the ticket price ($0.88 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-KIX-164 · Bios Hill Adventure + ANSA Resort Culinary Experience · Nature/Scenery/Park · rating 5.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $5.63 per ticket · Cancellation fee 20% of the ticket price ($1.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-KIX-111 · Osaka Marine Life Observation Center · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $5.70 per ticket · Cancellation fee 20% of the ticket price ($1.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-KIX-174 · Climbing and Viewing Akame Waterfalls with Aquarium Access · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.10 per ticket · Cancellation fee 20% of the ticket price ($1.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, High-speed Wi-Fi

A-KIX-119 · Osaka Cultural Heritage Center · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.58 per ticket · Cancellation fee 20% of the ticket price ($1.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-KIX-18 · Osaka Sky View Tower · Historic Site/Landmark · rating 5.0 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $7.31 per ticket · Cancellation fee 20% of the ticket price ($1.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-128 · Noguchi Health Heritage Center & Disease Discovery Museum · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $9.62 per ticket · Cancellation fee 20% of the ticket price ($1.92 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-54 · One Day Osaka 2025 Kansai Experience Center · Museum/Art Gallery · rating 5.0 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.80 per ticket · Cancellation fee 20% of the ticket price ($1.96 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-KIX-2 · Osaka Future Park · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:00 · visit 6 hours
Day ticket (no time slot) · $9.96 per ticket · Cancellation fee 20% of the ticket price ($1.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-120 · Madame Tussauds Osaka Art Gallery · Museum/Art Gallery · rating 5.0 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $12.67 per ticket · Cancellation fee 20% of the ticket price ($2.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-KIX-10 · LEGO World Osaka Hub · Theme Park/Amusement Park · rating 5.0 · open 10:00-20:00 · visit 7 hours
Day ticket (no time slot) · $13.08 per ticket · Cancellation fee 20% of the ticket price ($2.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-KIX-126 · Osaka City Kanazawa Wildlife Park · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $13.44 per ticket · Cancellation fee 20% of the ticket price ($2.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-70 · PICCADILLY PREMIUM Live Stage & Lounge · Theme Park/Amusement Park · rating 5.0 · open 18:00-23:00 · visit 7 hours
Day ticket (no time slot) · $16.28 per ticket · Cancellation fee 20% of the ticket price ($3.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-KIX-32 · Osaka, Japan｜Tadao Ando Youth Art Gallery · Museum/Art Gallery · rating 5.0 · open 10:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $18.45 per ticket · Cancellation fee 20% of the ticket price ($3.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-8 · Osaka Explore Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $20.67 per ticket · Cancellation fee 20% of the ticket price ($4.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi

A-KIX-149 · Osaka Gion Cultural Showcase · Historic Site/Landmark · rating 5.0 · open 10:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $21.66 per ticket · Cancellation fee 20% of the ticket price ($4.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-KIX-43 · PICCADILLY LUXURY DINNER THEATRE with Tasting Menu · Museum/Art Gallery · rating 5.0 · open 18:00-23:00 · visit 2 hours
Slots: every 2 hour(s) from 18:00 (last start 20:00) · $25.65 per ticket · Cancellation fee 20% of the ticket price ($5.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-KIX-56 · DRUM TAO SUPER LIVE 2025 'THE WADAIKO' Osaka · Museum/Art Gallery · rating 5.0 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $26.82 per ticket · Cancellation fee 20% of the ticket price ($5.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-KIX-86 · Osaka Nara Kyoto Cultural Tour with English Guide · Historic Site/Landmark · rating 5.0 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $36.66 per ticket · Cancellation fee 20% of the ticket price ($7.33 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-KIX-34 · Umeda Sky Tower and Kuchu Teien Viewing Deck · Historic Site/Landmark · rating 5.0 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $37.15 per ticket · Cancellation fee 20% of the ticket price ($7.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-KIX-13 · Universal Studios Japan Adventure Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-21:00 · visit 8 hours
Day ticket (no time slot) · $38.51 per ticket · Cancellation fee 20% of the ticket price ($7.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-102 · LEGO World Osaka · Theme Park/Amusement Park · rating 5.0 · open 10:00-20:00 · visit 8 hours
Day ticket (no time slot) · $38.68 per ticket · Cancellation fee 20% of the ticket price ($7.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-KIX-1 · Osaka Castle Tower Experience · Historic Site/Landmark · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $1.44 per ticket · Cancellation fee 20% of the ticket price ($0.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-KIX-115 · Matsumoto Castle Cultural Experience · Historic Site/Landmark · rating 4.9 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.17 per ticket · Cancellation fee 20% of the ticket price ($1.43 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations

A-KIX-84 · Osaka Heritage & Nara Journey - Golden Pavilion & Todaiji from Osaka · Historic Site/Landmark · rating 4.9 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $8.16 per ticket · Cancellation fee 20% of the ticket price ($1.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-175 · Kaiyodo Art & Figurine Gallery Miraiza Osaka Castle · Museum/Art Gallery · rating 4.9 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $8.49 per ticket · Cancellation fee 20% of the ticket price ($1.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-90 · Osaka LEGO Adventure Hub · Theme Park/Amusement Park · rating 4.9 · open 10:00-20:00 · visit 7 hours
Day ticket (no time slot) · $14.86 per ticket · Cancellation fee 20% of the ticket price ($2.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-KIX-12 · Osaka Kids Adventure Hub · Theme Park/Amusement Park · rating 4.9 · open 10:00-20:00 · visit 7 hours
Day ticket (no time slot) · $19.25 per ticket · Cancellation fee 20% of the ticket price ($3.85 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-KIX-158 · Osaka Kansai Cultural Lantern Experience · Museum/Art Gallery · rating 4.9 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $21.18 per ticket · Cancellation fee 20% of the ticket price ($4.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-KIX-58 · Osaka Expo 2025 Plus Amazing Pass · Theme Park/Amusement Park · rating 4.9 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $26.69 per ticket · Cancellation fee 20% of the ticket price ($5.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-44 · Arima Spa Grand View with Rail Access · Historic Site/Landmark · rating 4.9 · open 08:30-20:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 16:30) · $29.13 per ticket · Cancellation fee 20% of the ticket price ($5.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-73 · TEMPO HARBOR RHYTHM EXPERIENCE · Museum/Art Gallery · rating 4.9 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $42.66 per ticket · Cancellation fee 20% of the ticket price ($8.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-KIX-186 · Osaka Cultural Yatai Experience Center · Museum/Art Gallery · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.22 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-KIX-23 · Osaka Castle Museum · Museum/Art Gallery · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.68 per ticket · Cancellation fee 20% of the ticket price ($1.14 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-KIX-100 · Fuji-Q Highland Adventure · Theme Park/Amusement Park · rating 4.8 · open 09:00-21:00 · visit 6 hours
Day ticket (no time slot) · $6.87 per ticket · Cancellation fee 20% of the ticket price ($1.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-KIX-168 · Ninja+Kabuki Osaka · Theme Park/Amusement Park · rating 4.8 · open 10:00-22:00 · visit 6 hours
Day ticket (no time slot) · $7.23 per ticket · Cancellation fee 20% of the ticket price ($1.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-KIX-153 · Kobun-tei Scenic Spot · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $8.26 per ticket · Cancellation fee 20% of the ticket price ($1.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-182 · Osaka Nikko Cultural Experience · Historic Site/Landmark · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $8.62 per ticket · Cancellation fee 20% of the ticket price ($1.72 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-KIX-178 · Nikko-inspired Momiji Playhouse · Museum/Art Gallery · rating 4.8 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $12.95 per ticket · Cancellation fee 20% of the ticket price ($2.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-KIX-187 · Osaka Temple Circuit Pass (Saidaiji Temple, Kikoji Temple, Toshodaiji Temple, Yakushiji Temple) · Historic Site/Landmark · rating 4.8 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $13.81 per ticket · Cancellation fee 20% of the ticket price ($2.76 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-KIX-78 · Sumo Experience Hall Hirakuzan · Historic Site/Landmark · rating 4.8 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $13.84 per ticket · Cancellation fee 20% of the ticket price ($2.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-KIX-130 · AquaVision Art Gallery in Osaka · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $13.90 per ticket · Cancellation fee 20% of the ticket price ($2.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-KIX-103 · Kamogawa Ocean Adventure Park · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $15.75 per ticket · Cancellation fee 20% of the ticket price ($3.15 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-KIX-110 · Okinawa Adventure Experience Pass · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:00 · visit 7 hours
Day ticket (no time slot) · $16.83 per ticket · Cancellation fee 20% of the ticket price ($3.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Wheelchair rental, Benches/rest areas

A-KIX-181 · Mosaic Art Studio & Instant Craft Experience · Museum/Art Gallery · rating 4.8 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $17.28 per ticket · Cancellation fee 20% of the ticket price ($3.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-KIX-173 · Osaka Cultural Hall · Museum/Art Gallery · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $23.11 per ticket · Cancellation fee 20% of the ticket price ($4.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-KIX-142 · Kiyotsukyo Mirror Pond Express & Valley Access · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $24.76 per ticket · Cancellation fee 20% of the ticket price ($4.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-KIX-21 · Osaka Umeda Sky Wheel · Historic Site/Landmark · rating 4.8 · open 09:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $30.96 per ticket · Cancellation fee 20% of the ticket price ($6.19 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-KIX-151 · Osaka Fusion Bistro SHINOWA Tanghonghua & French Teppanyaki Maki-e · Museum/Art Gallery · rating 4.8 · open 11:30-22:00 · visit 2 hours
Slots: every 2 hour(s) from 11:30 (last start 19:30) · $53.09 per ticket · Cancellation fee 20% of the ticket price ($10.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms

A-KIX-129 · Kansai Skyline Cable Car · Nature/Scenery/Park · rating 4.8 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $61.89 per ticket · Cancellation fee 20% of the ticket price ($12.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations

A-KIX-184 · Osaka Fish Market Tour · Nature/Scenery/Park · rating 4.7 · open 08:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 14:00) · $1.51 per ticket · Cancellation fee 20% of the ticket price ($0.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-KIX-87 · Osaka Asahiyama Wildlife Sanctuary · Nature/Scenery/Park · rating 4.7 · open 09:00-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $3.98 per ticket · Cancellation fee 20% of the ticket price ($0.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking

A-KIX-16 · Osaka Skyline Observation Deck · Historic Site/Landmark · rating 4.7 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $4.71 per ticket · Cancellation fee 20% of the ticket price ($0.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-KIX-99 · Osaka Marine Life Center · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.70 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-KIX-97 · Osaka Skytower Experience · Museum/Art Gallery · rating 4.7 · open 09:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 17:00) · $7.33 per ticket · Cancellation fee 20% of the ticket price ($1.47 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi

A-KIX-67 · Bungu Joshi Haku Osaka Experience · Museum/Art Gallery · rating 4.7 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $8.39 per ticket · Cancellation fee 20% of the ticket price ($1.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-KIX-113 · Osaka Goryokaku Tower · Museum/Art Gallery · rating 4.7 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $9.45 per ticket · Cancellation fee 20% of the ticket price ($1.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi
[Your thinking and writing took 9 s. This call took 7 min. Time now: 2027-08-02 09:07:09]
```

</details>

**2. `search_attractions`**(city="Fukuoka", date="2027-10-06", top_k=60) → ok · 0.01s

<details><summary>Result (242 lines, 35,563 characters)</summary>

```text
167 result(s):

A-FUK-37 · Miyagi Coastal Scenic Cruise · Nature/Scenery/Park · rating 5.0 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $1.26 per ticket · Cancellation fee 20% of the ticket price ($0.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-FUK-105 · Kujukushima Botanical & Wildlife Park Mori Kirara · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $4.18 per ticket · Cancellation fee 20% of the ticket price ($0.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-162 · Logos Bay Coastal Retreat · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.94 per ticket · Cancellation fee 20% of the ticket price ($0.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-FUK-20 · Hokkaido Asahiyama Wildlife Sanctuary · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.72 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-79 · Amakusa Dolphin Adventure Cruise · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $6.99 per ticket · Cancellation fee 20% of the ticket price ($1.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-FUK-65 · Fukuoka Cultural Heritage Hub · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.46 per ticket · Cancellation fee 20% of the ticket price ($1.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi

A-FUK-44 · Lake Kawaguchi Fuji Sky Ropeway Experience · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $7.51 per ticket · Cancellation fee 20% of the ticket price ($1.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-FUK-46 · Yamanashi | Kawaguchiko Cultural Sound Gallery · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $7.53 per ticket · Cancellation fee 20% of the ticket price ($1.51 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-55 · Fukuoka Skyview Observation Deck · Nature/Scenery/Park · rating 5.0 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $7.88 per ticket · Cancellation fee 20% of the ticket price ($1.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms

A-FUK-144 · Kodo Cultural Center · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $8.38 per ticket · Cancellation fee 20% of the ticket price ($1.68 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-FUK-100 · Stellar Journey Museum · Museum/Art Gallery · rating 5.0 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $9.14 per ticket · Cancellation fee 20% of the ticket price ($1.83 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-FUK-154 · Colorful Tile Art Gallery & Instant Craft Studio · Museum/Art Gallery · rating 5.0 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $9.64 per ticket · Cancellation fee 20% of the ticket price ($1.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-FUK-80 · Rokko Sound & Art Studio · Museum/Art Gallery · rating 5.0 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $10.54 per ticket · Cancellation fee 20% of the ticket price ($2.11 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-137 · Kujukushima Ocean Discovery Center · Nature/Scenery/Park · rating 5.0 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $11.77 per ticket · Cancellation fee 20% of the ticket price ($2.35 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-26 · Fukuoka Bay View Thermal Resort · Nature/Scenery/Park · rating 5.0 · open 09:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $13.75 per ticket · Cancellation fee 20% of the ticket price ($2.75 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-FUK-10 · Kyushu Itoshima｜Shiraito Falls, Raizan Senjoji Temple, Ichiran Ramen Forest, Sakurai Futamigaura, Meotoiwa One-Day Tour｜Depart from Fukuoka · Historic Site/Landmark · rating 5.0 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $14.21 per ticket · Cancellation fee 20% of the ticket price ($2.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-1 · Oceanic Adventure Uminonakamichi · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $15.92 per ticket · Cancellation fee 20% of the ticket price ($3.18 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-FUK-128 · Historical Hokkaido Village | Kaitaku no Mura | Pioneer Village · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $18.30 per ticket · Cancellation fee 20% of the ticket price ($3.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, High-speed Wi-Fi

A-FUK-54 · Otaru Sky Lift Experience · Nature/Scenery/Park · rating 5.0 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $22.31 per ticket · Cancellation fee 20% of the ticket price ($4.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-FUK-49 · Fukuoka Sky View Tower: Observation Deck Access · Historic Site/Landmark · rating 5.0 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $22.88 per ticket · Cancellation fee 20% of the ticket price ($4.58 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-FUK-117 · Fukuoka Expo Memorial Park | EXPO’70 Heritage Exhibit · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.89 per ticket · Cancellation fee 20% of the ticket price ($4.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-FUK-47 · Fukuoka Sky Wheel Observation Deck · Nature/Scenery/Park · rating 5.0 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $30.10 per ticket · Cancellation fee 20% of the ticket price ($6.02 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-FUK-50 · Arima Hot Spring Taiko Experience with Local Transport Pass · Historic Site/Landmark · rating 5.0 · open 08:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 08:30 (last start 14:30) · $32.03 per ticket · Cancellation fee 20% of the ticket price ($6.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Parking, Wheelchair rental, Benches/rest areas

A-FUK-63 · Kurume Ropeway & Minami Cable Car: Combo Experience · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $34.93 per ticket · Cancellation fee 20% of the ticket price ($6.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-FUK-75 · Ocean Vista Fukuoka Marine Center · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $55.36 per ticket · Cancellation fee 20% of the ticket price ($11.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-82 · Nijigen No Mori Godzilla Defense Experience · Theme Park/Amusement Park · rating 4.9 · open 10:00-19:00 · visit 6 hours
Day ticket (no time slot) · $11.96 per ticket · Cancellation fee 20% of the ticket price ($2.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-FUK-125 · Fukuoka Suma Ocean Experience Center · Theme Park/Amusement Park · rating 4.9 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $12.96 per ticket · Cancellation fee 20% of the ticket price ($2.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-120 · Nasu Wildlife Adventure Park · Theme Park/Amusement Park · rating 4.9 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $13.28 per ticket · Cancellation fee 20% of the ticket price ($2.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-104 · Fukuoka Baseball Experience Center · Museum/Art Gallery · rating 4.9 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $13.68 per ticket · Cancellation fee 20% of the ticket price ($2.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-FUK-165 · Fukuoka Cultural Performance Hall · Museum/Art Gallery · rating 4.9 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $17.87 per ticket · Cancellation fee 20% of the ticket price ($3.57 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-FUK-146 · Kaiyodo Figure Gallery Fukuoka Castle · Museum/Art Gallery · rating 4.9 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $18.48 per ticket · Cancellation fee 20% of the ticket price ($3.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-FUK-158 · Kurashiki Cultural Yatai Pavilion · Historic Site/Landmark · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $24.86 per ticket · Cancellation fee 20% of the ticket price ($4.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi

A-FUK-11 · Kyushu Kumamoto and Aso Volcano Adventure Tour From Fukuoka · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $28.34 per ticket · Cancellation fee 20% of the ticket price ($5.67 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-FUK-2 · Fukuoka Skyview Experience · Nature/Scenery/Park · rating 4.9 · open 09:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 15:00) · $30.18 per ticket · Cancellation fee 20% of the ticket price ($6.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-31 · British Antique Museum [BAM Fukuoka] · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $33.46 per ticket · Cancellation fee 20% of the ticket price ($6.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-FUK-135 · Fukuoka City Sightseeing Pass + Yufuin Cable Car Round Trip + Kanko Station · Nature/Scenery/Park · rating 4.9 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $71.16 per ticket · Cancellation fee 20% of the ticket price ($14.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-9 · Fukuoka Sky View Tower · Historic Site/Landmark · rating 4.8 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $3.18 per ticket · Cancellation fee 20% of the ticket price ($0.64 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-40 · Neo Park Fukuoka Green Space · Nature/Scenery/Park · rating 4.8 · open 08:30-19:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 14:30) · $3.86 per ticket · Cancellation fee 20% of the ticket price ($0.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-FUK-161 · Fukuoka Auto Heritage Gallery · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $4.43 per ticket · Cancellation fee 20% of the ticket price ($0.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas

A-FUK-89 · Wakayama Adventure Park · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $5.93 per ticket · Cancellation fee 20% of the ticket price ($1.19 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-132 · Summertime Atami Fireworks Festival Experience · Historic Site/Landmark · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.17 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-FUK-95 · Okinawa Japan Southeast Botanical Gardens · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.78 per ticket · Cancellation fee 20% of the ticket price ($1.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-28 · Churaumi Cultural Experience Pass · Museum/Art Gallery · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.94 per ticket · Cancellation fee 20% of the ticket price ($1.39 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Wheelchair rental, Benches/rest areas

A-FUK-3 · teamLab Grove Fukuoka: Digital Art Sanctuary · Museum/Art Gallery · rating 4.8 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $8.08 per ticket · Cancellation fee 20% of the ticket price ($1.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-43 · Kamogawa Ocean Adventure Park · Theme Park/Amusement Park · rating 4.8 · open 09:30-17:00 · visit 6 hours
Day ticket (no time slot) · $10.33 per ticket · Cancellation fee 20% of the ticket price ($2.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, Wheelchair rental, Benches/rest areas

A-FUK-126 · Meiji Heritage Museum · Historic Site/Landmark · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.92 per ticket · Cancellation fee 20% of the ticket price ($2.78 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-FUK-116 · JR Tower Sky View T38 Access in Fukuoka · Historic Site/Landmark · rating 4.8 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.97 per ticket · Cancellation fee 20% of the ticket price ($2.79 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-FUK-45 · Okinawa Cultural Hub · Museum/Art Gallery · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $14.71 per ticket · Cancellation fee 20% of the ticket price ($2.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-FUK-56 · Fukuoka Ocean Adventure Complex · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 7 hours
Day ticket (no time slot) · $15.45 per ticket · Cancellation fee 20% of the ticket price ($3.09 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-FUK-36 · Fukuoka Skyview Tower Experience · Historic Site/Landmark · rating 4.8 · open 09:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 17:00) · $21.18 per ticket · Cancellation fee 20% of the ticket price ($4.24 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-FUK-62 · Kurashiki Heritage Walk · Historic Site/Landmark · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $23.72 per ticket · Cancellation fee 20% of the ticket price ($4.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-121 · Kankyo Geijutsu No Kuni (Land of Environmental Art) · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $30.84 per ticket · Cancellation fee 20% of the ticket price ($6.17 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-163 · Kyushu Adventure Tour: Huis Ten Bosch & Coastal Highlights · Historic Site/Landmark · rating 4.8 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $35.80 per ticket · Cancellation fee 20% of the ticket price ($7.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-FUK-122 · Saru Adventure Park & Anitown · Theme Park/Amusement Park · rating 4.8 · open 08:00-17:00 · visit 8 hours
Day ticket (no time slot) · $35.80 per ticket · Cancellation fee 20% of the ticket price ($7.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-FUK-124 · Fukuoka Dome Sports Experience | Yomiuri Giants Baseball Game Lower Level Infield Seat Ticket | Includes Official Giants Support Towel · Theme Park/Amusement Park · rating 4.8 · open 09:00-18:00 · visit 8 hours
Day ticket (no time slot) · $61.49 per ticket · Cancellation fee 20% of the ticket price ($12.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-FUK-41 · DMM Kariyushi Ocean World · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $146.43 per ticket · Cancellation fee 20% of the ticket price ($29.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-FUK-131 · Senganen Park & Cultural Museum · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $3.68 per ticket · Cancellation fee 20% of the ticket price ($0.74 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-FUK-97 · Fukuoka Cultural Lantern Festival · Museum/Art Gallery · rating 4.7 · open 10:00-20:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $5.21 per ticket · Cancellation fee 20% of the ticket price ($1.04 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-FUK-156 · Fukuoka Cultural Heritage Center · Historic Site/Landmark · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $5.65 per ticket · Cancellation fee 20% of the ticket price ($1.13 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-FUK-166 · Museum of Ancient Civilizations · Museum/Art Gallery · rating 4.7 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $5.94 per ticket · Cancellation fee 20% of the ticket price ($1.19 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 7 min. Time now: 2027-08-02 09:07:09]
```

</details>

**3. `search_attractions`**(city="Naha", date="2027-10-07", top_k=60) → ok · 0.01s

<details><summary>Result (242 lines, 35,113 characters)</summary>

```text
143 result(s):

A-OKA-29 · Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $1.69 per ticket · Cancellation fee 20% of the ticket price ($0.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations

A-OKA-78 · Naha・Shuri｜Shuri double-decker open-air sightseeing bus tour SKY BUS SHURI · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $3.32 per ticket · Cancellation fee 20% of the ticket price ($0.66 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-OKA-114 · Naha Expo Memorial Park | Nature and Heritage Gardens · Nature/Scenery/Park · rating 5.0 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $4.08 per ticket · Cancellation fee 20% of the ticket price ($0.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-OKA-76 · Senshu Night Sky Experience (Naha) · Nature/Scenery/Park · rating 5.0 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $6.03 per ticket · Cancellation fee 20% of the ticket price ($1.21 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-OKA-83 · Kodo Art Experience in Naha 2025 “Timeless” June 25th (Wed) - 29th (Sun), 2025 Viewing Passes Available (Naha, Naha, Show) · Museum/Art Gallery · rating 5.0 · open 10:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $6.16 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-OKA-1 · Naha Blue Ocean Marine Center · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $6.17 per ticket · Cancellation fee 20% of the ticket price ($1.23 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-OKA-47 · Naha Adventure Park · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $6.71 per ticket · Cancellation fee 20% of the ticket price ($1.34 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-OKA-98 · Naha Summer Fireworks Festival Experience · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $7.05 per ticket · Cancellation fee 20% of the ticket price ($1.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-OKA-61 · Koji Kinutani Tenku Art Gallery & Umeda Sky Viewpoint · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $8.24 per ticket · Cancellation fee 20% of the ticket price ($1.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Wheelchair rental, Benches/rest areas

A-OKA-24 · Naha Churaumi Aqua Pass · Theme Park/Amusement Park · rating 5.0 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $10.23 per ticket · Cancellation fee 20% of the ticket price ($2.05 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-2 · Naha Wildlife & Cultural Hub · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $11.56 per ticket · Cancellation fee 20% of the ticket price ($2.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-56 · Naha Science & Innovation Center · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.53 per ticket · Cancellation fee 20% of the ticket price ($2.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-OKA-107 · Naha Cultural Lantern Experience · Nature/Scenery/Park · rating 5.0 · open 10:00-18:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 13:00) · $14.34 per ticket · Cancellation fee 20% of the ticket price ($2.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-OKA-63 · Naha Dinosaur Discovery Center · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.55 per ticket · Cancellation fee 20% of the ticket price ($3.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-135 · Naha Cultural Heritage Center · Historic Site/Landmark · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.60 per ticket · Cancellation fee 20% of the ticket price ($3.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-OKA-36 · TOPTREE Experience Hub (Naha) · Museum/Art Gallery · rating 5.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $19.10 per ticket · Cancellation fee 20% of the ticket price ($3.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-OKA-38 · Naha Sky Wheel · Theme Park/Amusement Park · rating 5.0 · open 09:00-18:00 · visit 7 hours
Day ticket (no time slot) · $21.60 per ticket · Cancellation fee 20% of the ticket price ($4.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-OKA-139 · Naha Koenji Awa Odori Observation Deck · Nature/Scenery/Park · rating 5.0 · open 10:00-19:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 16:00) · $23.54 per ticket · Cancellation fee 20% of the ticket price ($4.71 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-OKA-96 · The Tezuka Manga Art Gallery · Museum/Art Gallery · rating 5.0 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $26.92 per ticket · Cancellation fee 20% of the ticket price ($5.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-OKA-82 · Naha Adventure Park Express Bus with Attraction Pass · Theme Park/Amusement Park · rating 5.0 · open 08:30-17:00 · visit 8 hours
Day ticket (no time slot) · $32.44 per ticket · Cancellation fee 20% of the ticket price ($6.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-OKA-66 · Naha Skyview Observatory · Nature/Scenery/Park · rating 5.0 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $43.12 per ticket · Cancellation fee 20% of the ticket price ($8.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-OKA-26 · Yanbaru Dino Adventure Forest Experience · Nature/Scenery/Park · rating 5.0 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $49.28 per ticket · Cancellation fee 20% of the ticket price ($9.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-OKA-49 · Naha Adventure Playzone · Theme Park/Amusement Park · rating 5.0 · open 10:00-19:00 · visit 8 hours
Day ticket (no time slot) · $62.47 per ticket · Cancellation fee 20% of the ticket price ($12.49 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-86 · Koyasan Cultural Experience Center · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $4.09 per ticket · Cancellation fee 20% of the ticket price ($0.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-OKA-91 · Naha Stadium Baseball Experience | Yomiuri Giants Lower Level Infield Seat Access | Includes Official Towel · Theme Park/Amusement Park · rating 4.9 · open 10:00-18:00 · visit 6 hours
Day ticket (no time slot) · $6.43 per ticket · Cancellation fee 20% of the ticket price ($1.29 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking

A-OKA-141 · Kawasaki Marine Discovery Center · Nature/Scenery/Park · rating 4.9 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $9.90 per ticket · Cancellation fee 20% of the ticket price ($1.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-OKA-97 · Senganen Botanical Park & Cultural Museum · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $13.13 per ticket · Cancellation fee 20% of the ticket price ($2.63 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-88 · Kankyo Geijutsu No Kaze (Forest of Environmental Art Wind) · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $13.49 per ticket · Cancellation fee 20% of the ticket price ($2.70 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Night markets, Bar, Evening shows, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-40 · Naha Sky View Tower: Observation Deck Access · Historic Site/Landmark · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.35 per ticket · Cancellation fee 20% of the ticket price ($3.27 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-8 · Naha Cultural Experience Hub · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $22.12 per ticket · Cancellation fee 20% of the ticket price ($4.42 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-OKA-102 · Naha Cultural Art Gallery Venice Collection Exhibit · Museum/Art Gallery · rating 4.9 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $22.19 per ticket · Cancellation fee 20% of the ticket price ($4.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-OKA-62 · Naha Skyline Cable Car · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $27.02 per ticket · Cancellation fee 20% of the ticket price ($5.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-OKA-67 · Naha Sky View Tower · Nature/Scenery/Park · rating 4.9 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $34.10 per ticket · Cancellation fee 20% of the ticket price ($6.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-OKA-116 · DRUM TAO SUPER LIVE 2025 'THE WADAIKO' Experience · Historic Site/Landmark · rating 4.9 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $36.86 per ticket · Cancellation fee 20% of the ticket price ($7.37 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-OKA-127 · Naha Seafood Tenth Dishes Tatsura · Nature/Scenery/Park · rating 4.9 · open 10:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 10:00 (last start 19:00) · $40.33 per ticket · Cancellation fee 20% of the ticket price ($8.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-OKA-31 · Ishigaki Island Stalactite Caves Experience · Nature/Scenery/Park · rating 4.8 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $4.18 per ticket · Cancellation fee 20% of the ticket price ($0.84 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Parking, High-speed Wi-Fi

A-OKA-140 · Ishikawa Auto Heritage Center · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $5.50 per ticket · Cancellation fee 20% of the ticket price ($1.10 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations

A-OKA-133 · Mosaic Tile Art Gallery & Instant Crafting Hub · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $5.99 per ticket · Cancellation fee 20% of the ticket price ($1.20 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-119 · Ninja+Kabuki Naha · Historic Site/Landmark · rating 4.8 · open 10:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 16:00) · $9.69 per ticket · Cancellation fee 20% of the ticket price ($1.94 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi

A-OKA-122 · Kinnikuman Cultural Experience Center · Museum/Art Gallery · rating 4.8 · open 09:30-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:30 (last start 13:30) · $10.34 per ticket · Cancellation fee 20% of the ticket price ($2.07 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms

A-OKA-103 · Kobun-tei Viewing Spot (Naha) · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $12.26 per ticket · Cancellation fee 20% of the ticket price ($2.45 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas

A-OKA-113 · Matsue Vogel Park Entrance in Shimane | Japan · Nature/Scenery/Park · rating 4.8 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $14.43 per ticket · Cancellation fee 20% of the ticket price ($2.89 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-OKA-4 · Neo Green Oasis Naha · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $26.57 per ticket · Cancellation fee 20% of the ticket price ($5.31 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-OKA-71 · Sky Adventure Park TeNQ · Theme Park/Amusement Park · rating 4.8 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $32.40 per ticket · Cancellation fee 20% of the ticket price ($6.48 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations

A-OKA-21 · Naha Ocean Discovery Center · Nature/Scenery/Park · rating 4.8 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $33.44 per ticket · Cancellation fee 20% of the ticket price ($6.69 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-OKA-138 · Naha Cultural Heritage Temple Pass · Historic Site/Landmark · rating 4.8 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $41.49 per ticket · Cancellation fee 20% of the ticket price ($8.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-136 · Shuri Outer Market Experience · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $1.25 per ticket · Cancellation fee 20% of the ticket price ($0.25 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-54 · Museum of Wax Figures Shuri · Museum/Art Gallery · rating 4.7 · open 10:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 14:00) · $3.86 per ticket · Cancellation fee 20% of the ticket price ($0.77 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-75 · Orizuru Skyview Observation Point · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.77 per ticket · Cancellation fee 20% of the ticket price ($0.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Parking

A-OKA-46 · Naha Marine Adventure Complex · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 6 hours
Day ticket (no time slot) · $5.94 per ticket · Cancellation fee 20% of the ticket price ($1.19 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations

A-OKA-93 · Meiji Heritage Park · Historic Site/Landmark · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.98 per ticket · Cancellation fee 20% of the ticket price ($1.60 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas

A-OKA-112 · Naha Kabukicho: Hige Girl Drag Show · Museum/Art Gallery · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $9.75 per ticket · Cancellation fee 20% of the ticket price ($1.95 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-OKA-99 · Naha Cultural Heritage Explorer Pass · Historic Site/Landmark · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $14.34 per ticket · Cancellation fee 20% of the ticket price ($2.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations

A-OKA-10 · Legacy of Maritime Defense Museum · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $14.95 per ticket · Cancellation fee 20% of the ticket price ($2.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-14 · Naha Churaumi Aqua Adventure · Theme Park/Amusement Park · rating 4.7 · open 09:00-17:30 · visit 8 hours
Day ticket (no time slot) · $25.82 per ticket · Cancellation fee 20% of the ticket price ($5.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-OKA-22 · Naha Yujin Hot Spring Retreat · Nature/Scenery/Park · rating 4.7 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $31.48 per ticket · Cancellation fee 20% of the ticket price ($6.30 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-53 · Naha Sky Ropeway & Morisu Mini Cable: Combo Tour · Nature/Scenery/Park · rating 4.7 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $32.19 per ticket · Cancellation fee 20% of the ticket price ($6.44 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking, Wheelchair rental, Benches/rest areas

A-OKA-128 · Miyawaki Kaiseki Experience in Naha · Museum/Art Gallery · rating 4.7 · open 11:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 11:00 (last start 19:00) · $32.95 per ticket · Cancellation fee 20% of the ticket price ($6.59 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Wheelchair rental, Benches/rest areas

A-OKA-17 · Naha Sea Spectacle Fireworks Event · Nature/Scenery/Park · rating 4.7 · open 18:00-22:00 · visit 3 hours
Slots: every 3 hour(s) from 18:00 (last start 18:00) · $34.37 per ticket · Cancellation fee 20% of the ticket price ($6.87 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas

A-OKA-68 · Naha Cultural Lantern Park · Museum/Art Gallery · rating 4.7 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $35.79 per ticket · Cancellation fee 20% of the ticket price ($7.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 7 min. Time now: 2027-08-02 09:07:09]
```

</details>

**4. `search_hotels`**(city="Osaka,Fukuoka,Naha", check_in="2027-10-07", check_out="2027-10-08", top_k=40) → ok · 0.05s

<details><summary>Result (609 lines, 98,611 characters)</summary>

```text
== Osaka ==
200 result(s):

H-KIX-99 · Central Mansion Namba · 2★ · rating 10.0 · Osaka – north-east · Kestrel Basics (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $53.25 · standard double $71.00 · standard twin $71.00 · triple $92.30
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-4 · Sakura Tower Tennoji · 5★ · rating 10.0 · Osaka – south-east · Amaranth Residences (Amaranth chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $177.75 · standard double $237.00 · standard twin $237.00 · deluxe double $331.80 · deluxe twin $331.80 · triple $308.10 · family $379.20 · suite $592.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-23 · Castle House Center · 3★ · rating 9.8 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $72.75 · standard double $97.00 · standard twin $97.00
Free cancellation

H-KIX-144 · Castle Court Kita · 3★ · rating 9.6 · Osaka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $59.25 · standard double $79.00 · standard twin $79.00 · family $126.40
Free cancellation

H-KIX-43 · Higashi Oasis Shinsaibashi · 2.5★ · rating 9.6 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $71.25 · standard double $95.00 · standard twin $95.00 · triple $123.50 · family $152.00
Free cancellation

H-KIX-163 · Sakura Inn Park · 3★ · rating 9.6 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $73.50 · standard double $98.00 · standard twin $98.00 · triple $127.40 · family $156.80
Free cancellation

H-KIX-30 · Kita Tower Dotonbori · 3★ · rating 9.6 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00 · triple $146.90
Free cancellation

H-KIX-131 · Dotonbori House Namba · 3★ · rating 9.6 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00 · triple $146.90
Free cancellation

H-KIX-98 · Tennoji Residence Hommachi · 4★ · rating 9.6 · Osaka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $99.00 · standard double $132.00 · standard twin $132.00 · deluxe double $184.80 · deluxe twin $184.80 · triple $171.60 · suite $330.00
Free cancellation

H-KIX-21 · Urban Palace Hommachi · 4★ · rating 9.6 · Osaka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $103.50 · standard double $138.00 · standard twin $138.00 · deluxe double $193.20 · deluxe twin $193.20 · triple $179.40 · suite $345.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-145 · Urban Palace Shin-Osaka · 4★ · rating 9.6 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $104.25 · standard double $139.00 · standard twin $139.00 · deluxe double $194.60 · deluxe twin $194.60 · triple $180.70 · family $222.40 · suite $347.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-115 · Nishi Gallery Higashi · 4★ · rating 9.6 · Osaka – south-west · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $105.75 · standard double $141.00 · standard twin $141.00 · deluxe double $197.40 · deluxe twin $197.40 · triple $183.30 · family $225.60 · suite $352.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-101 · Central Palace Park · 4★ · rating 9.6 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $116.25 · standard double $155.00 · standard twin $155.00 · deluxe double $217.00 · deluxe twin $217.00 · triple $201.50 · family $248.00 · suite $387.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-121 · Dotonbori Tower Square · 5★ · rating 9.6 · Osaka – south-east · Amaranth Residences (Amaranth chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $170.25 · standard double $227.00 · standard twin $227.00 · deluxe double $317.80 · deluxe twin $317.80 · family $363.20 · suite $567.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-78 · Umeda Plaza Shin-Osaka · 2★ · rating 9.4 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $57.00 · standard double $76.00 · standard twin $76.00 · triple $98.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-167 · Dotonbori Residence Center · 2.5★ · rating 9.4 · Osaka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa
2027-10-07–2027-10-08 (1 night(s)), total per room: single $61.50 · standard double $82.00 · standard twin $82.00 · triple $106.60
Free cancellation

H-KIX-111 · Higashi Loft Minami · 2.5★ · rating 9.4 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $63.75 · standard double $85.00 · standard twin $85.00 · triple $110.50 · family $136.00
Free cancellation

H-KIX-55 · Bay Loft Namba · 2.5★ · rating 9.4 · Osaka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $65.25 · standard double $87.00 · standard twin $87.00 · triple $113.10
Free cancellation

H-KIX-152 · Osaka Gallery Namba · 3★ · rating 9.4 · Osaka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $67.50 · standard double $90.00 · standard twin $90.00 · triple $117.00 · family $144.00
Free cancellation

H-KIX-94 · Kita Palace Center · 3★ · rating 9.4 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $74.25 · standard double $99.00 · standard twin $99.00 · triple $128.70 · family $158.40
Free cancellation

H-KIX-86 · Kita Garden Square · 3★ · rating 9.4 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $75.75 · standard double $101.00 · standard twin $101.00 · triple $131.30
Free cancellation

H-KIX-96 · Sakura Oasis Shin-Osaka · 3.5★ · rating 9.4 · Osaka – north-east · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00 · deluxe double $155.40 · deluxe twin $155.40 · triple $144.30
Free cancellation

H-KIX-57 · Universal Inn Umeda · 3.5★ · rating 9.4 · Osaka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00 · deluxe double $158.20 · deluxe twin $158.20 · triple $146.90
Free cancellation

H-KIX-141 · Hommachi Hotel Umeda · 3★ · rating 9.4 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00 · triple $146.90 · family $180.80
Free cancellation

H-KIX-170 · Minami Mansion Bay · 3.5★ · rating 9.4 · Osaka – north-east · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-08 (1 night(s)), total per room: single $87.00 · standard double $116.00 · standard twin $116.00 · deluxe double $162.40 · deluxe twin $162.40 · triple $150.80 · family $185.60
Free cancellation

H-KIX-182 · Kita Oasis Tennoji · 3.5★ · rating 9.4 · Osaka – centre · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $104.25 · standard double $139.00 · standard twin $139.00 · deluxe double $194.60 · deluxe twin $194.60 · triple $180.70
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-138 · Minami Palace Minami · 4★ · rating 9.4 · Osaka – north-east · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $105.00 · standard double $140.00 · standard twin $140.00 · deluxe double $196.00 · deluxe twin $196.00 · triple $182.00 · family $224.00 · suite $350.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-2 · Shin-Osaka Gallery Namba · 4★ · rating 9.4 · Osaka – south-east · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $108.00 · standard double $144.00 · standard twin $144.00 · deluxe double $201.60 · deluxe twin $201.60 · triple $187.20 · suite $360.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-34 · Namba Plaza Center · 4★ · rating 9.4 · Osaka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $108.00 · standard double $144.00 · standard twin $144.00 · deluxe double $201.60 · deluxe twin $201.60 · triple $187.20 · family $230.40 · suite $360.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-41 · Shinsaibashi Residence Nishi · 4★ · rating 9.4 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $109.50 · standard double $146.00 · standard twin $146.00 · deluxe double $204.40 · deluxe twin $204.40 · triple $189.80 · family $233.60 · suite $365.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-93 · Kita Plaza Kita · 4★ · rating 9.4 · Osaka – centre · Halden Hotels (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $118.50 · standard double $158.00 · standard twin $158.00 · deluxe double $221.20 · deluxe twin $221.20 · suite $395.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-95 · Bay Loft Hommachi · 4★ · rating 9.4 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $123.75 · standard double $165.00 · standard twin $165.00 · deluxe double $231.00 · deluxe twin $231.00 · triple $214.50 · family $264.00 · suite $412.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-44 · Minami Inn Nishi · 4★ · rating 9.4 · Osaka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $125.25 · standard double $167.00 · standard twin $167.00 · deluxe double $233.80 · deluxe twin $233.80 · triple $217.10 · family $267.20 · suite $417.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-7 · Umeda Garden Shin-Osaka · 5★ · rating 9.4 · Osaka – north-east · Amaranth Residences (Amaranth chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $151.50 · standard double $202.00 · standard twin $202.00 · deluxe double $282.80 · deluxe twin $282.80 · triple $262.60 · family $323.20 · suite $505.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-117 · Nishi Tower Shin-Osaka · 5★ · rating 9.4 · Osaka – north-east · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $157.50 · standard double $210.00 · standard twin $210.00 · deluxe double $294.00 · deluxe twin $294.00 · suite $525.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-25 · Bay Residence Kita · 5★ · rating 9.4 · Osaka – centre · Solenne Collection (Solenne chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $174.75 · standard double $233.00 · standard twin $233.00 · deluxe double $326.20 · deluxe twin $326.20 · triple $302.90 · family $372.80 · suite $582.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-3 · Higashi Court Shinsaibashi · 2★ · rating 9.2 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $49.50 · standard double $66.00 · standard twin $66.00 · triple $85.80 · family $105.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-KIX-175 · Minami Oasis Minami · 2.5★ · rating 9.2 · Osaka – south-west · Kestrel Basics (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $57.00 · standard double $76.00 · standard twin $76.00 · triple $98.80 · family $121.60
Free cancellation

H-KIX-116 · Nishi Court Bay · 3★ · rating 9.2 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00 · triple $122.20 · family $150.40
Free cancellation

H-KIX-80 · Osaka Retreat Center · 4★ · rating 9.2 · Osaka – south-west
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $96.75 · standard double $129.00 · standard twin $129.00 · deluxe double $180.60 · deluxe twin $180.60 · triple $167.70 · family $206.40 · suite $322.50
Free cancellation

== Fukuoka ==
200 result(s):

H-FUK-71 · Sakura Court Park · 2★ · rating 10.0 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $53.25 · standard double $71.00 · standard twin $71.00 · triple $92.30
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-110 · Island Hotel District · 2★ · rating 10.0 · Fukuoka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $57.00 · standard double $76.00 · standard twin $76.00 · triple $98.80 · family $121.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-26 · Marine Mansion Park · 3.5★ · rating 10.0 · Fukuoka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $85.50 · standard double $114.00 · standard twin $114.00 · deluxe double $159.60 · deluxe twin $159.60 · triple $148.20 · family $182.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-185 · Bay Loft Chuo · 3★ · rating 9.8 · Fukuoka – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $76.50 · standard double $102.00 · standard twin $102.00 · triple $132.60 · family $163.20
Free cancellation

H-FUK-11 · Sakura Tower Nakasu · 2★ · rating 9.6 · Fukuoka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar
2027-10-07–2027-10-08 (1 night(s)), total per room: single $58.50 · standard double $78.00 · standard twin $78.00 · family $124.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-153 · Canal Garden Nishi · 3★ · rating 9.6 · Fukuoka – south · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $61.50 · standard double $82.00 · standard twin $82.00 · triple $106.60 · family $131.20
Free cancellation

H-FUK-144 · Ohori Oasis Tenjin · 3.5★ · rating 9.6 · Fukuoka – south-east · Lotus Lane Hotels (Lotus Lane chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00 · deluxe double $155.40 · deluxe twin $155.40 · triple $144.30 · family $177.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-170 · Grand Court Canal City · 5★ · rating 9.6 · Fukuoka – centre · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $162.00 · standard double $216.00 · standard twin $216.00 · deluxe double $302.40 · deluxe twin $302.40 · triple $280.80 · family $345.60 · suite $540.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-121 · Emerald Inn Center · 5★ · rating 9.6 · Fukuoka – south-east · Aurelia Grand (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $162.75 · standard double $217.00 · standard twin $217.00 · deluxe double $303.80 · deluxe twin $303.80 · triple $282.10 · suite $542.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-200 · Tenjin Retreat Park · 3★ · rating 9.4 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $52.80 · standard double $70.40 · standard twin $70.40 · triple $91.52 · family $112.64
Free cancellation

H-FUK-24 · Bay Court Chuo · 3★ · rating 9.4 · Fukuoka – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-07–2027-10-08 (1 night(s)), total per room: single $69.75 · standard double $93.00 · standard twin $93.00 · triple $120.90 · family $148.80
Free cancellation

H-FUK-14 · Marine Inn Hakata · 3★ · rating 9.4 · Fukuoka – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00
Free cancellation

H-FUK-61 · Central Palace Chuo · 3★ · rating 9.4 · Fukuoka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00 · family $150.40
Free cancellation

H-FUK-34 · Sun Hotel Bay · 4.5★ · rating 9.4 · Fukuoka – north-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $120.75 · standard double $161.00 · standard twin $161.00 · deluxe double $225.40 · deluxe twin $225.40 · suite $402.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-59 · Island Tower Minami · 4.5★ · rating 9.4 · Fukuoka – south-east · Halden Signature (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $134.25 · standard double $179.00 · standard twin $179.00 · deluxe double $250.60 · deluxe twin $250.60 · triple $232.70 · family $286.40 · suite $447.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-80 · Hakata Oasis Park · 2★ · rating 9.2 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $50.25 · standard double $67.00 · standard twin $67.00 · family $107.20
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-164 · Emerald Mansion Minami · 2★ · rating 9.2 · Fukuoka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $55.50 · standard double $74.00 · standard twin $74.00 · triple $96.20 · family $118.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-157 · Ohori House Ohori · 3★ · rating 9.2 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $62.25 · standard double $83.00 · standard twin $83.00 · triple $107.90 · family $132.80
Free cancellation

H-FUK-66 · Sun Plaza Tenjin · 4★ · rating 9.2 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-08 (1 night(s)), total per room: single $63.39 · standard double $84.52 · standard twin $84.52 · deluxe double $118.33 · deluxe twin $118.33 · triple $109.88 · family $135.23 · suite $211.30
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-165 · Gion Ocean Palace Chuo Ropponmatsu · 3★ · rating 9.2 · Fukuoka – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $71.25 · standard double $95.00 · standard twin $95.00 · family $152.00
Free cancellation

H-FUK-88 · Ohori Inn Canal City · 3★ · rating 9.2 · Fukuoka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $73.50 · standard double $98.00 · standard twin $98.00 · triple $127.40
Free cancellation

H-FUK-168 · Island Retreat Center · 3★ · rating 9.2 · Fukuoka – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $76.50 · standard double $102.00 · standard twin $102.00 · triple $132.60
Free cancellation

H-FUK-139 · Sun Loft District · 3★ · rating 9.2 · Fukuoka – centre · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $77.25 · standard double $103.00 · standard twin $103.00 · triple $133.90
Free cancellation

H-FUK-180 · Bay Retreat Gion · 3★ · rating 9.2 · Fukuoka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa
2027-10-07–2027-10-08 (1 night(s)), total per room: single $78.75 · standard double $105.00 · standard twin $105.00 · triple $136.50 · family $168.00
Free cancellation

H-FUK-126 · Bay Plaza Tenjin · 3.5★ · rating 9.2 · Fukuoka – centre · Kestrel Hotels (Kestrel chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $94.50 · standard double $126.00 · standard twin $126.00 · deluxe double $176.40 · deluxe twin $176.40
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-125 · Nishijin Residence Nakasu · 3.5★ · rating 9.2 · Fukuoka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $99.75 · standard double $133.00 · standard twin $133.00 · deluxe double $186.20 · deluxe twin $186.20 · triple $172.90 · family $212.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-85 · Ocean Gallery Fukuoka · 4★ · rating 9.2 · Fukuoka – south · Corvina Hotels (Corvina chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $103.50 · standard double $138.00 · standard twin $138.00 · deluxe double $193.20 · deluxe twin $193.20 · triple $179.40 · family $220.80 · suite $345.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-64 · Central Inn Nakasu · 4★ · rating 9.2 · Fukuoka – south · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $108.75 · standard double $145.00 · standard twin $145.00 · deluxe double $203.00 · deluxe twin $203.00 · triple $188.50 · suite $362.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-177 · Nishijin Hotel Tenjin · 4★ · rating 9.2 · Fukuoka – south-east · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $108.75 · standard double $145.00 · standard twin $145.00 · deluxe double $203.00 · deluxe twin $203.00 · triple $188.50 · family $232.00 · suite $362.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-107 · Royal Oasis Nishi · 4★ · rating 9.2 · Fukuoka – centre · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $115.50 · standard double $154.00 · standard twin $154.00 · deluxe double $215.60 · deluxe twin $215.60 · triple $200.20 · suite $385.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-161 · Canal Plaza Minami · 4.5★ · rating 9.2 · Fukuoka – centre · Palmera Resorts (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $140.25 · standard double $187.00 · standard twin $187.00 · deluxe double $261.80 · deluxe twin $261.80 · triple $243.10 · suite $467.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-21 · Marine Plaza Nishi · 2★ · rating 9.0 · Fukuoka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $51.00 · standard double $68.00 · standard twin $68.00 · triple $88.40 · family $108.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-179 · Marine Gallery Bay · 2★ · rating 9.0 · Fukuoka – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $54.75 · standard double $73.00 · standard twin $73.00 · triple $94.90
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-198 · Ocean House Minami · 2★ · rating 9.0 · Fukuoka – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $57.00 · standard double $76.00 · standard twin $76.00 · family $121.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-FUK-31 · Ocean Hotel Park · 3★ · rating 9.0 · Fukuoka – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-08 (1 night(s)), total per room: single $67.50 · standard double $90.00 · standard twin $90.00 · triple $117.00
Free cancellation

H-FUK-99 · Royal Hotel Canal City · 3★ · rating 9.0 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $69.75 · standard double $93.00 · standard twin $93.00 · triple $120.90 · family $148.80
Free cancellation

H-FUK-100 · Sun Gallery Gion · 3★ · rating 9.0 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $69.75 · standard double $93.00 · standard twin $93.00 · triple $120.90
Free cancellation

H-FUK-128 · Marine Residence Ohori · 3★ · rating 9.0 · Fukuoka – south-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar
2027-10-07–2027-10-08 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00 · triple $122.20 · family $150.40
Free cancellation

H-FUK-146 · Marine Inn Nishi · 3★ · rating 9.0 · Fukuoka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00 · family $150.40
Free cancellation

H-FUK-196 · Hakata Hotel Nakasu · 3★ · rating 9.0 · Fukuoka – north-east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $70.50 · standard double $94.00 · standard twin $94.00 · triple $122.20 · family $150.40
Free cancellation

== Naha ==
200 result(s):

H-OKA-181 · South Loft Beach · 3★ · rating 10.0 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $75.75 · standard double $101.00 · standard twin $101.00 · family $161.60
Free cancellation

H-OKA-41 · Naha Mansion Chatan · 3★ · rating 10.0 · Naha – north
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Bathroom grab bars, Medical contacts, Breakfast with dietary options
2027-10-07–2027-10-08 (1 night(s)), total per room: single $78.00 · standard double $104.00 · standard twin $104.00
Free cancellation

H-OKA-145 · Mihama Retreat Uruma · 3★ · rating 10.0 · Naha – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $87.75 · standard double $117.00 · standard twin $117.00 · family $187.20
Free cancellation

H-OKA-190 · Resort Mansion Urasoe · 3.5★ · rating 10.0 · Naha – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $117.00 · standard double $156.00 · standard twin $156.00 · deluxe double $218.40 · deluxe twin $218.40 · triple $202.80 · family $249.60
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-162 · Urban Mansion Uruma · 4★ · rating 10.0 · Naha – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $125.25 · standard double $167.00 · standard twin $167.00 · deluxe double $233.80 · deluxe twin $233.80 · triple $217.10 · suite $417.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-1 · Island Plaza Center · 2.5★ · rating 9.8 · Naha – north
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $73.50 · standard double $98.00 · standard twin $98.00 · triple $127.40
Free cancellation

H-OKA-22 · South Oasis Onna · 3★ · rating 9.8 · Naha – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $79.50 · standard double $106.00 · standard twin $106.00 · triple $137.80
Free cancellation

H-OKA-91 · East Coast Loft Park · 3★ · rating 9.8 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00 · triple $146.90
Free cancellation

H-OKA-153 · North Tower Mihama · 4★ · rating 9.8 · Naha – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $123.75 · standard double $165.00 · standard twin $165.00 · deluxe double $231.00 · deluxe twin $231.00 · triple $214.50 · family $264.00 · suite $412.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-167 · East Coast Retreat Uruma · 3★ · rating 9.6 · Naha – north
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $57.34 · standard double $76.45 · standard twin $76.45 · triple $99.38 · family $122.32
Free cancellation

H-OKA-133 · North Court Tomigusuku · 2.5★ · rating 9.6 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $66.75 · standard double $89.00 · standard twin $89.00 · triple $115.70 · family $142.40
Free cancellation

H-OKA-95 · Emerald House Tomigusuku · 2.5★ · rating 9.6 · Naha – north
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $73.50 · standard double $98.00 · standard twin $98.00 · triple $127.40 · family $156.80
Free cancellation

H-OKA-163 · Urban Garden Tomigusuku · 3★ · rating 9.6 · Naha – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $82.50 · standard double $110.00 · standard twin $110.00 · triple $143.00
Free cancellation

H-OKA-174 · West Coast Hotel Square · 3★ · rating 9.6 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00 · triple $144.30 · family $177.60
Free cancellation

H-OKA-80 · Naha House Naha · 3★ · rating 9.6 · Naha – east · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.00 · standard double $112.00 · standard twin $112.00
Free cancellation

H-OKA-98 · Chatan Tower Ginowan · 3★ · rating 9.6 · Naha – north · Halden Stay (Halden chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00 · triple $146.90
Free cancellation

H-OKA-164 · Naha Oasis Park · 3★ · rating 9.6 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00
Free cancellation

H-OKA-108 · Mihama Plaza Mihama · 3★ · rating 9.6 · Naha – south · Cobalt Stay (Cobalt Stay chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Bathtubs/jacuzzis, Scenic rooms, Spa, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $87.00 · standard double $116.00 · standard twin $116.00 · triple $150.80
Free cancellation

H-OKA-185 · Naha Oasis Ginowan · 3.5★ · rating 9.6 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Scenic rooms, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $90.75 · standard double $121.00 · standard twin $121.00 · deluxe double $169.40 · deluxe twin $169.40
Free cancellation

H-OKA-109 · Chatan Oasis Urasoe · 3.5★ · rating 9.6 · Naha – east · Palmera Inn (Palmera chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Scenic rooms, Sunrise calls, Photography services/packages, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $99.75 · standard double $133.00 · standard twin $133.00 · deluxe double $186.20 · deluxe twin $186.20 · triple $172.90 · family $212.80
Free cancellation

H-OKA-45 · Island Tower Urasoe · 3.5★ · rating 9.6 · Naha – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $104.25 · standard double $139.00 · standard twin $139.00 · deluxe double $194.60 · deluxe twin $194.60 · triple $180.70 · family $222.40
Free cancellation

H-OKA-75 · South Garden Tomigusuku · 3.5★ · rating 9.6 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $104.25 · standard double $139.00 · standard twin $139.00 · deluxe double $194.60 · deluxe twin $194.60
Free cancellation

H-OKA-65 · Chatan House Ginowan · 3.5★ · rating 9.6 · Naha – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Bathtubs/jacuzzis, Spa, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $117.00 · standard double $156.00 · standard twin $156.00 · deluxe double $218.40 · deluxe twin $218.40 · triple $202.80
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-156 · Grand Retreat Park · 4★ · rating 9.6 · Naha – south · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $123.75 · standard double $165.00 · standard twin $165.00 · deluxe double $231.00 · deluxe twin $231.00 · suite $412.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-172 · Paradise Garden Center · 4★ · rating 9.6 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Communal kitchens, Laundry, Lockers, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $126.00 · standard double $168.00 · standard twin $168.00 · deluxe double $235.20 · deluxe twin $235.20 · family $268.80 · suite $420.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-189 · Chatan Tower Tomigusuku · 4.5★ · rating 9.6 · Naha – north · Aurelia Hotels (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $139.50 · standard double $186.00 · standard twin $186.00 · deluxe double $260.40 · deluxe twin $260.40 · triple $241.80 · suite $465.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-68 · Yomitan West Coast Loft Center Ginowan · 4.5★ · rating 9.6 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $147.00 · standard double $196.00 · standard twin $196.00 · deluxe double $274.40 · deluxe twin $274.40 · triple $254.80 · family $313.60 · suite $490.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-73 · Naha Garden Mihama · 4.5★ · rating 9.6 · Naha – south · Quillon Hotels (Quillon chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $156.00 · standard double $208.00 · standard twin $208.00 · deluxe double $291.20 · deluxe twin $291.20 · triple $270.40 · family $332.80 · suite $520.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-184 · East Coast Inn Mihama · 4.5★ · rating 9.6 · Naha – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs
2027-10-07–2027-10-08 (1 night(s)), total per room: single $174.75 · standard double $233.00 · standard twin $233.00 · deluxe double $326.20 · deluxe twin $326.20 · triple $302.90 · family $372.80 · suite $582.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-171 · Island Plaza Urasoe · 5★ · rating 9.6 · Naha – east · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Bathroom grab bars, Medical contacts, Breakfast with dietary options, 24-hour front desk, Late room service, Bar, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $179.25 · standard double $239.00 · standard twin $239.00 · deluxe double $334.60 · deluxe twin $334.60 · triple $310.70 · family $382.40 · suite $597.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-35 · Naha House Yomitan · 5★ · rating 9.6 · Naha – east · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $180.75 · standard double $241.00 · standard twin $241.00 · deluxe double $337.40 · deluxe twin $337.40 · triple $313.30 · suite $602.50
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-170 · Mihama Plaza Chatan · 5★ · rating 9.6 · Naha – north · Velmora (Velmora chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Late room service, Rooftop lounges/nightclubs, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $184.50 · standard double $246.00 · standard twin $246.00 · deluxe double $344.40 · deluxe twin $344.40 · suite $615.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-135 · Grand Court Mihama · 2.5★ · rating 9.4 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $41.77 · standard double $55.70 · standard twin $55.70 · triple $72.41
Free cancellation

H-OKA-104 · South Gallery Chatan · 3★ · rating 9.4 · Naha – north
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, High-speed Wi-Fi, Business center, Meeting rooms, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $72.00 · standard double $96.00 · standard twin $96.00 · triple $124.80 · family $153.60
Free cancellation

H-OKA-182 · Grand Residence Naha · 2★ · rating 9.4 · Naha – centre
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Scenic rooms, Sunrise calls, Photography services/packages, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $73.50 · standard double $98.00 · standard twin $98.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room

H-OKA-151 · Coral Palace Onna · 3★ · rating 9.4 · Naha – north · Aurelia Express (Aurelia chain)
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar, High-speed Wi-Fi, Business center, Meeting rooms, Laundry, Print machine
2027-10-07–2027-10-08 (1 night(s)), total per room: single $75.00 · standard double $100.00 · standard twin $100.00 · triple $130.00 · family $160.00
Free cancellation

H-OKA-199 · Coral Palace Square · 3★ · rating 9.4 · Naha – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Gym, Premium bedding, Bar
2027-10-07–2027-10-08 (1 night(s)), total per room: single $78.00 · standard double $104.00 · standard twin $104.00 · triple $135.20 · family $166.40
Free cancellation

H-OKA-7 · Grand Retreat Naha · 3★ · rating 9.4 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Parking, 24-hour front desk, EV charging for electric vehicles, Spa, Gym, Premium bedding, Bar, Elevators, Bathroom grab bars, Medical contacts, Breakfast with dietary options, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00
Free cancellation

H-OKA-118 · Resort Mansion Ginowan · 3★ · rating 9.4 · Naha – east
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Women-only floors/rooms, Privacy-conscious check-in, 24-hour security, Surveillance cameras, Double locks on doors, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Parking, 24-hour front desk, EV charging for electric vehicles, Bathtubs/jacuzzis, Scenic rooms, Spa, Late room service, Bar, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $83.25 · standard double $111.00 · standard twin $111.00 · triple $144.30
Free cancellation

H-OKA-50 · Island Tower Naha · 3★ · rating 9.4 · Naha – south
Amenities: Free Wi-Fi, Luggage storage, Air conditioning, Room cleaning service, Safety deposit box, Television, Restaurant, Accessible entrances, Ramps, Elevators, Accessible rooms/bathrooms, Braille/raised signage, Communal kitchens, Laundry, Lockers, Child-friendly rooms, Baby cots, Stroller storage, Diaper changing tables, Nursing rooms, Spa, Gym, Premium bedding, Bar, 24-hour front desk, Late room service, Rooftop lounges/nightclubs, Pet-friendly, Pet rest area, Pet beds, Durable floors
2027-10-07–2027-10-08 (1 night(s)), total per room: single $84.75 · standard double $113.00 · standard twin $113.00 · triple $146.90 · family $180.80
Free cancellation
[This call took 5 min. Time now: 2027-08-02 09:07:09]
```

</details>

**5. `search_cars`**(city="Osaka,Fukuoka,Naha", pickup_date="2027-10-07", return_date="2027-10-09", top_k=40) → ok · 0.00s

<details><summary>Result (333 lines, 28,452 characters)</summary>

```text
== Osaka ==
27 result(s):

C-KIX-3 · Compact · 4 seats · pick-up at Kansai International Airport
$53.88 per day on average, $107.75 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-KIX-6 · Economy · 4 seats · pick-up at Kansai International Airport
$57.58 per day on average, $115.15 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-KIX-4 · Economy · 4 seats · pick-up at Kansai International Airport
$65.33 per day on average, $130.65 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-KIX-1 · Compact · 4 seats · pick-up at Kansai International Airport
$73.23 per day on average, $146.47 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-KIX-5 · Economy · 4 seats · pick-up at Kansai International Airport
$77.50 per day on average, $155.00 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Free Wi-Fi, Pet seat belts, Pet-friendly

C-KIX-2 · Compact · 4 seats · pick-up at Kansai International Airport
$78.08 per day on average, $156.16 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Pet seat belts, Pet-friendly

C-KIX-26 · Wagon · 5 seats · pick-up at Kansai International Airport
$84.11 per day on average, $168.21 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-KIX-27 · Wagon · 5 seats · pick-up at Kansai International Airport
$88.14 per day on average, $176.28 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Pet seat belts, Pet-friendly

C-KIX-11 · SUV · 5 seats · pick-up at Kansai International Airport
$94.26 per day on average, $188.52 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Late pick-up service

C-KIX-8 · Sedan · 5 seats · pick-up at Kansai International Airport
$95.89 per day on average, $191.79 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-KIX-9 · Sedan · 5 seats · pick-up at Kansai International Airport
$97.55 per day on average, $195.09 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems

C-KIX-7 · Sedan · 5 seats · pick-up at Kansai International Airport
$101.44 per day on average, $202.89 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly

C-KIX-24 · EV · 5 seats · pick-up at Kansai International Airport
$110.75 per day on average, $221.51 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi

C-KIX-23 · EV · 5 seats · pick-up at Kansai International Airport
$125.33 per day on average, $250.66 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Advanced driving assistance systems

C-KIX-12 · SUV · 5 seats · pick-up at Kansai International Airport
$130.00 per day on average, $260.00 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Free Wi-Fi

C-KIX-10 · SUV · 5 seats · pick-up at Kansai International Airport
$134.07 per day on average, $268.15 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-KIX-14 · Minivan · 7 seats · pick-up at Kansai International Airport
$134.49 per day on average, $268.97 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-KIX-25 · Wagon · 5 seats · pick-up at Kansai International Airport
$137.88 per day on average, $275.75 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service, Advanced driving assistance systems

C-KIX-22 · EV · 5 seats · pick-up at Kansai International Airport
$141.37 per day on average, $282.73 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas, Late pick-up service

C-KIX-20 · Convertible · 4 seats · pick-up at Kansai International Airport
$143.70 per day on average, $287.40 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-KIX-13 · Minivan · 7 seats · pick-up at Kansai International Airport
$144.19 per day on average, $288.38 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Remote shoots

C-KIX-19 · Convertible · 4 seats · pick-up at Kansai International Airport
$152.90 per day on average, $305.79 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Free Wi-Fi

C-KIX-15 · Minivan · 7 seats · pick-up at Kansai International Airport
$161.69 per day on average, $323.38 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Advanced driving assistance systems

C-KIX-18 · Luxury · 5 seats · pick-up at Kansai International Airport
$168.19 per day on average, $336.37 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Late pick-up service, Pet seat belts, Pet-friendly

C-KIX-17 · Luxury · 5 seats · pick-up at Kansai International Airport
$198.59 per day on average, $397.17 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Advanced driving assistance systems

C-KIX-16 · Luxury · 5 seats · pick-up at Kansai International Airport
$204.01 per day on average, $408.03 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-KIX-21 · Convertible · 4 seats · pick-up at Kansai International Airport
$207.19 per day on average, $414.37 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Pet seat belts, Pet-friendly

== Fukuoka ==
27 result(s):

C-FUK-6 · Economy · 4 seats · pick-up at Fukuoka Airport
$50.89 per day on average, $101.78 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-FUK-3 · Compact · 4 seats · pick-up at Fukuoka Airport
$64.22 per day on average, $128.43 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Women-only car, Airport safe waiting areas, Advanced driving assistance systems

C-FUK-9 · Sedan · 5 seats · pick-up at Fukuoka Airport
$65.14 per day on average, $130.27 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Free Wi-Fi

C-FUK-1 · Compact · 4 seats · pick-up at Fukuoka Airport
$71.30 per day on average, $142.60 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas

C-FUK-7 · Sedan · 5 seats · pick-up at Fukuoka Airport
$72.78 per day on average, $145.56 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-FUK-8 · Sedan · 5 seats · pick-up at Fukuoka Airport
$74.89 per day on average, $149.78 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi, Pet seat belts, Pet-friendly

C-FUK-25 · Wagon · 5 seats · pick-up at Fukuoka Airport
$75.05 per day on average, $150.09 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package

C-FUK-2 · Compact · 4 seats · pick-up at Fukuoka Airport
$76.97 per day on average, $153.93 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-FUK-27 · Wagon · 5 seats · pick-up at Fukuoka Airport
$78.08 per day on average, $156.15 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-FUK-4 · Economy · 4 seats · pick-up at Fukuoka Airport
$78.22 per day on average, $156.43 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-FUK-5 · Economy · 4 seats · pick-up at Fukuoka Airport
$85.00 per day on average, $170.01 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-FUK-10 · SUV · 5 seats · pick-up at Fukuoka Airport
$117.73 per day on average, $235.46 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Free Wi-Fi, Advanced driving assistance systems

C-FUK-13 · Minivan · 7 seats · pick-up at Fukuoka Airport
$118.11 per day on average, $236.23 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-FUK-14 · Minivan · 7 seats · pick-up at Fukuoka Airport
$120.00 per day on average, $239.99 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Late pick-up service, Pet seat belts, Pet-friendly

C-FUK-12 · SUV · 5 seats · pick-up at Fukuoka Airport
$120.69 per day on average, $241.38 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Advanced driving assistance systems

C-FUK-15 · Minivan · 7 seats · pick-up at Fukuoka Airport
$125.17 per day on average, $250.34 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Pet seat belts, Pet-friendly

C-FUK-22 · EV · 5 seats · pick-up at Fukuoka Airport
$126.69 per day on average, $253.39 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-FUK-16 · Luxury · 5 seats · pick-up at Fukuoka Airport
$130.83 per day on average, $261.66 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-FUK-24 · EV · 5 seats · pick-up at Fukuoka Airport
$131.62 per day on average, $263.24 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Advanced driving assistance systems

C-FUK-26 · Wagon · 5 seats · pick-up at Fukuoka Airport
$134.07 per day on average, $268.15 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-FUK-21 · Convertible · 4 seats · pick-up at Fukuoka Airport
$149.47 per day on average, $298.94 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, First-class car, Chauffeured car, Guide/driver package, Late pick-up service

C-FUK-20 · Convertible · 4 seats · pick-up at Fukuoka Airport
$151.63 per day on average, $303.27 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Women-only car, Airport safe waiting areas

C-FUK-11 · SUV · 5 seats · pick-up at Fukuoka Airport
$153.72 per day on average, $307.45 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Pet seat belts, Pet-friendly

C-FUK-23 · EV · 5 seats · pick-up at Fukuoka Airport
$157.59 per day on average, $315.19 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Late pick-up service, Advanced driving assistance systems

C-FUK-18 · Luxury · 5 seats · pick-up at Fukuoka Airport
$165.07 per day on average, $330.15 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-FUK-17 · Luxury · 5 seats · pick-up at Fukuoka Airport
$174.59 per day on average, $349.17 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Women-only car, Airport safe waiting areas

C-FUK-19 · Convertible · 4 seats · pick-up at Fukuoka Airport
$195.31 per day on average, $390.63 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Free Wi-Fi

== Naha ==
27 result(s):

C-OKA-5 · Economy · 4 seats · pick-up at Naha Airport
$65.56 per day on average, $131.12 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Advanced driving assistance systems

C-OKA-3 · Compact · 4 seats · pick-up at Naha Airport
$70.57 per day on average, $141.14 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-OKA-8 · Sedan · 5 seats · pick-up at Naha Airport
$72.57 per day on average, $145.14 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Wheelchair space, Hand controls, Accessible car, Free Wi-Fi

C-OKA-9 · Sedan · 5 seats · pick-up at Naha Airport
$77.55 per day on average, $155.09 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Advanced driving assistance systems

C-OKA-2 · Compact · 4 seats · pick-up at Naha Airport
$80.64 per day on average, $161.29 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-OKA-1 · Compact · 4 seats · pick-up at Naha Airport
$82.70 per day on average, $165.40 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Pet seat belts, Pet-friendly

C-OKA-6 · Economy · 4 seats · pick-up at Naha Airport
$87.14 per day on average, $174.29 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-OKA-4 · Economy · 4 seats · pick-up at Naha Airport
$97.37 per day on average, $194.74 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Free Wi-Fi

C-OKA-11 · SUV · 5 seats · pick-up at Naha Airport
$98.59 per day on average, $197.18 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Child seats, Child locks, Women-only car, Airport safe waiting areas, Late pick-up service

C-OKA-7 · Sedan · 5 seats · pick-up at Naha Airport
$108.79 per day on average, $217.58 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, Late pick-up service

C-OKA-10 · SUV · 5 seats · pick-up at Naha Airport
$134.61 per day on average, $269.22 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-OKA-23 · EV · 5 seats · pick-up at Naha Airport
$141.40 per day on average, $282.80 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks

C-OKA-12 · SUV · 5 seats · pick-up at Naha Airport
$148.31 per day on average, $296.63 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Late pick-up service

C-OKA-24 · EV · 5 seats · pick-up at Naha Airport
$150.75 per day on average, $301.51 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Child seats, Child locks, Pet seat belts, Pet-friendly

C-OKA-25 · Wagon · 5 seats · pick-up at Naha Airport
$157.21 per day on average, $314.41 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, First-class car, Chauffeured car, Guide/driver package, Child seats, Child locks, Pet seat belts, Pet-friendly

C-OKA-14 · Minivan · 7 seats · pick-up at Naha Airport
$166.45 per day on average, $332.90 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package

C-OKA-27 · Wagon · 5 seats · pick-up at Naha Airport
$167.99 per day on average, $335.97 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Women-only car, Airport safe waiting areas, Pet seat belts, Pet-friendly

C-OKA-26 · Wagon · 5 seats · pick-up at Naha Airport
$168.84 per day on average, $337.69 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-OKA-20 · Convertible · 4 seats · pick-up at Naha Airport
$182.37 per day on average, $364.74 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Free Wi-Fi, Pet seat belts, Pet-friendly, Advanced driving assistance systems

C-OKA-15 · Minivan · 7 seats · pick-up at Naha Airport
$184.57 per day on average, $369.15 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, Child seats, Child locks, Free Wi-Fi

C-OKA-22 · EV · 5 seats · pick-up at Naha Airport
$186.07 per day on average, $372.14 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Late pick-up service, Advanced driving assistance systems

C-OKA-21 · Convertible · 4 seats · pick-up at Naha Airport
$199.75 per day on average, $399.50 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, First-class car, Chauffeured car, Guide/driver package, Women-only car, Airport safe waiting areas

C-OKA-19 · Convertible · 4 seats · pick-up at Naha Airport
$201.44 per day on average, $402.87 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Late pick-up service, Advanced driving assistance systems

C-OKA-13 · Minivan · 7 seats · pick-up at Naha Airport
$213.53 per day on average, $427.06 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Wheelchair space, Hand controls, Accessible car, First-class car, Chauffeured car, Guide/driver package, Free Wi-Fi

C-OKA-18 · Luxury · 5 seats · pick-up at Naha Airport
$224.50 per day on average, $448.99 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Roadside emergency support, Child seats, Child locks, Advanced driving assistance systems

C-OKA-16 · Luxury · 5 seats · pick-up at Naha Airport
$252.00 per day on average, $503.99 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Women-only car, Airport safe waiting areas, Late pick-up service, Advanced driving assistance systems

C-OKA-17 · Luxury · 5 seats · pick-up at Naha Airport
$256.17 per day on average, $512.33 for 2 day(s) · free cancellation
Extras: GPS navigation, Unlimited mileage, Insurance included, Free cancellation, Air conditioning, 24/7 customer support, Remote shoots, Roadside emergency support, Free Wi-Fi
[This call took 4 min. Time now: 2027-08-02 09:07:09]
```

</details>

### Step 2 · 0:39 · agent +$1.1043 (130.2k in, 3,599 out, 29.8s) · total so far $1.2430 · thinking and writing 30 s of benchmark time, until 2027-08-02 09:07:39

**1. `search_attractions`**(city="Osaka", date="2027-10-08", name="Kagoshima", top_k=5) → ok · 0.00s

<details><summary>Result (10 lines, 1,307 characters)</summary>

```text
2 result(s):

A-KIX-144 · Kagoshima Style Cultural Park & Imperial Heritage Museum · Museum/Art Gallery · rating 4.5 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $12.65 per ticket · Cancellation fee 20% of the ticket price ($2.53 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas

A-KIX-159 · Kyushu Japan | Explore Kyushu Pass 2: Fukuoka, Saga, Nagasaki, Kumamoto, Oita, Miyazaki & Kagoshima · Theme Park/Amusement Park · rating 4.2 · open 09:00-18:00 · visit 6 hours
Day ticket (no time slot) · $6.10 per ticket · Cancellation fee 20% of the ticket price ($1.22 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[Your thinking and writing took 30 s. This call took 2 min. Time now: 2027-08-02 09:09:39]
```

</details>

**2. `search_attractions`**(city="Osaka", date="2027-10-08", name="Cultural Dive", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-72 · Osaka Cultural Dive Experience · Museum/Art Gallery · rating 4.0 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.78 per ticket · Cancellation fee 20% of the ticket price ($3.36 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**3. `search_attractions`**(city="Osaka", date="2027-10-08", name="Riverside Boat", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-91 · Osaka Riverside Boat Tour · Nature/Scenery/Park · rating 4.7 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $47.07 per ticket · Cancellation fee 20% of the ticket price ($9.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Food markets, Tasting tours, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**4. `search_attractions`**(city="Osaka", date="2027-10-08", name="Alpaca", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-193 · Alpaca Green Park Experience · Nature/Scenery/Park · rating 4.5 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.99 per ticket · Cancellation fee 20% of the ticket price ($1.00 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Night markets, Bar, Evening shows, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**5. `search_attractions`**(city="Osaka", date="2027-10-08", name="Lantern Festival Market", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-39 · Dotonbori Lantern Festival Market · Historic Site/Landmark · rating 4.7 · open 10:00-22:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 20:00) · $12.48 per ticket · Cancellation fee 20% of the ticket price ($2.50 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**6. `search_attractions`**(city="Osaka", date="2027-10-08", name="Okinawa Heritage", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-105 · Okinawa Heritage Park · Historic Site/Landmark · rating 4.1 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $19.65 per ticket · Cancellation fee 20% of the ticket price ($3.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Family restrooms, Nursing rooms, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**7. `search_attractions`**(city="Osaka", date="2027-10-08", name="Harukas", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-60 · Harukas 300 Skydeck Experience · Historic Site/Landmark · rating 4.3 · open 09:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 19:00) · $7.28 per ticket · Cancellation fee 20% of the ticket price ($1.46 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**8. `search_attractions`**(city="Osaka", date="2027-10-08", name="Starlight", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-160 · Osaka Starlight Planetarium · Museum/Art Gallery · rating 4.7 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $14.12 per ticket · Cancellation fee 20% of the ticket price ($2.82 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**9. `search_attractions`**(city="Osaka", date="2027-10-08", name="Hero Showcase", top_k=5) → ok · 0.00s

<details><summary>Result (6 lines, 714 characters)</summary>

```text
1 result(s):

A-KIX-170 · Hero Showcase Experience + Fan Meet Event · Museum/Art Gallery · rating 4.2 · open 10:00-21:00 · visit 2 hours
Slots: every 2 hour(s) from 10:00 (last start 18:00) · $9.57 per ticket · Cancellation fee 20% of the ticket price ($1.91 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

</details>

**10. `search_attractions`**(city="Osaka", date="2027-10-08", name="Shuzenji", top_k=5) → ok · 0.00s

<details><summary>Result (6 lines, 710 characters)</summary>

```text
1 result(s):

A-KIX-166 · Shuzenji’s Century Hot Spring Resort · Nature/Scenery/Park · rating 4.6 · open 08:00-20:00 · visit 3 hours
Slots: every 3 hour(s) from 08:00 (last start 17:00) · $4.83 per ticket · Cancellation fee 20% of the ticket price ($0.97 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

</details>

**11. `search_attractions`**(city="Osaka", date="2027-10-08", name="Science and Innovation", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-122 · Osaka Science and Innovation Center · Museum/Art Gallery · rating 4.3 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $7.00 per ticket · Cancellation fee 20% of the ticket price ($1.40 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**12. `search_attractions`**(city="Osaka", date="2027-10-08", name="Expo Heritage", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-30 · Osaka Expo Heritage Park | EXPO’70 Memorial Site · Historic Site/Landmark · rating 4.2 · open 09:00-17:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.89 per ticket · Cancellation fee 20% of the ticket price ($3.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**13. `search_attractions`**(city="Osaka", date="2027-10-08", name="Skyview Observation", top_k=5) → ok · 0.00s

```text
1 result(s):

A-KIX-65 · Osaka Skyview Observation Deck · Historic Site/Landmark · rating 4.1 · open 09:00-19:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 17:00) · $15.82 per ticket · Cancellation fee 20% of the ticket price ($3.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Group tours, Security, Food markets, Tasting tours, Parking, High-speed Wi-Fi, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**14. `search_attractions`**(city="Fukuoka", date="2027-10-07", name="Nokonoshima", top_k=5) → ok · 0.00s

```text
1 result(s):

A-FUK-12 · Nokonoshima Eco Adventure Park · Nature/Scenery/Park · rating 4.3 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $13.24 per ticket · Cancellation fee 20% of the ticket price ($2.65 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, City passes, Self-guided tours, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**15. `search_attractions`**(city="Fukuoka", date="2027-10-07", name="Skyview Hub", top_k=5) → ok · 0.00s

```text
1 result(s):

A-FUK-14 · Fukuoka Skyview Hub · Historic Site/Landmark · rating 4.1 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $6.91 per ticket · Cancellation fee 20% of the ticket price ($1.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**16. `search_attractions`**(city="Fukuoka", date="2027-10-07", name="Kanazawa", top_k=5) → ok · 0.00s

```text
1 result(s):

A-FUK-78 · Fukuoka City Kanazawa Wildlife Park · Nature/Scenery/Park · rating 4.5 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $4.95 per ticket · Cancellation fee 20% of the ticket price ($0.99 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**17. `search_attractions`**(city="Fukuoka", date="2027-10-07", name="Akame", top_k=5) → ok · 0.00s

```text
1 result(s):

A-FUK-145 · Climbing and Viewing Akame 48 Waterfalls and Aquarium Access · Nature/Scenery/Park · rating 4.2 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $5.32 per ticket · Cancellation fee 20% of the ticket price ($1.06 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, High-speed Wi-Fi, Photo spots, Guided photo tours, Charging stations, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**18. `search_attractions`**(city="Fukuoka", date="2027-10-07", name="Skyline Observation", top_k=5) → ok · 0.00s

```text
1 result(s):

A-FUK-33 · Skyline Observation Deck at Fukuoka Tower · Historic Site/Landmark · rating 4.6 · open 09:00-18:00 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $16.60 per ticket · Cancellation fee 20% of the ticket price ($3.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**19. `search_attractions`**(city="Fukuoka", date="2027-10-07", name="CAVE", top_k=5) → ok · 0.00s

<details><summary>Result (10 lines, 1,245 characters)</summary>

```text
2 result(s):

A-FUK-90 · CAVE FUKUOKA Limestone Cave Experience · Nature/Scenery/Park · rating 4.5 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $4.89 per ticket · Cancellation fee 20% of the ticket price ($0.98 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi, Benches/rest areas

A-FUK-34 · Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park · Nature/Scenery/Park · rating 4.4 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $1.60 per ticket · Cancellation fee 20% of the ticket price ($0.32 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Food markets, Tasting tours, Family restrooms, Nursing rooms, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

</details>

**20. `search_attractions`**(city="Naha", date="2027-10-07", name="Rhythm Bus", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-23 · Naha Rhythm Bus Adventure｜Churaumi Aqualium, Kori Island · Nature/Scenery/Park · rating 4.6 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $12.03 per ticket · Cancellation fee 20% of the ticket price ($2.41 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Parking, Wheelchair rental, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**21. `search_attractions`**(city="Naha", date="2027-10-07", name="Oceanic View", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-39 · Naha Oceanic View Aquarium · Nature/Scenery/Park · rating 4.5 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $34.29 per ticket · Cancellation fee 20% of the ticket price ($6.86 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Food markets, Tasting tours, Night markets, Bar, Evening shows, Ramps, Elevators, Wheelchair rental, Accessible restrooms
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**22. `search_attractions`**(city="Naha", date="2027-10-07", name="Miyako", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-34 · Naha Miyako Submarine Sanctuary · Nature/Scenery/Park · rating 4.4 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $4.01 per ticket · Cancellation fee 20% of the ticket price ($0.80 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Private tours, Skip the line passes, VIP exclusive events, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Parking, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**23. `search_attractions`**(city="Naha", date="2027-10-07", name="Shimabara", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-48 · Shimabara Castle and Kaimana School Complex · Historic Site/Landmark · rating 4.3 · open 09:00-17:30 · visit 2 hours
Slots: every 2 hour(s) from 09:00 (last start 15:00) · $9.67 per ticket · Cancellation fee 20% of the ticket price ($1.93 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, City passes, Self-guided tours, Group tours, Security, Food markets, Tasting tours, Scenic spots, Sunset cruises, Special couples experiences, Night markets, Bar, Evening shows, Parking
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**24. `search_attractions`**(city="Naha", date="2027-10-07", name="Akame", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-125 · Climbing and Exploring Akame 47 Waterfalls and Aquarium (Nakamura City, Naha Prefecture) · Nature/Scenery/Park · rating 4.7 · open 08:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 08:30 (last start 11:30) · $51.28 per ticket · Cancellation fee 20% of the ticket price ($10.26 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**25. `search_attractions`**(city="Naha", date="2027-10-07", name="Kouri", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-11 · Kouri Ocean View Observation Deck · Nature/Scenery/Park · rating 4.6 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $13.09 per ticket · Cancellation fee 20% of the ticket price ($2.62 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Family restrooms, Nursing rooms, Parking, Ramps, Elevators, Wheelchair rental, Accessible restrooms, High-speed Wi-Fi
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**26. `search_attractions`**(city="Naha", date="2027-10-07", name="Marine Life Exploration", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-43 · Naha Marine Life Exploration Center · Nature/Scenery/Park · rating 4.3 · open 09:30-17:00 · visit 3 hours
Slots: every 3 hour(s) from 09:30 (last start 12:30) · $45.80 per ticket · Cancellation fee 20% of the ticket price ($9.16 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Food markets, Tasting tours, Night markets, Bar, Evening shows, Scenic spots, Sunset cruises, Special couples experiences, Ramps, Elevators, Wheelchair rental, Accessible restrooms, Photo spots, Guided photo tours, Charging stations, Benches/rest areas
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

**27. `search_attractions`**(city="Naha", date="2027-10-07", name="Alpaca", top_k=5) → ok · 0.00s

```text
1 result(s):

A-OKA-143 · Alpaca Green Valley Adventure · Nature/Scenery/Park · rating 4.1 · open 09:00-17:30 · visit 3 hours
Slots: every 3 hour(s) from 09:00 (last start 12:00) · $31.92 per ticket · Cancellation fee 20% of the ticket price ($6.38 per ticket)
Facilities: Restrooms, Information desk, Restaurant, Souvenir shop, First aid station, Luggage storage, Pet-friendly, Pet water stations, Pet rest area, Private tours, Skip the line passes, VIP exclusive events, Group tours, Security, Scenic spots, Sunset cruises, Special couples experiences, Family restrooms, Nursing rooms, Photo spots, Guided photo tours, Charging stations
[This call took 2 min. Time now: 2027-08-02 09:09:39]
```

### Step 3 · 2:27 · agent +$1.4164 (140.7k in, 14.7k out, 97.2s) · total so far $2.6594 · thinking and writing 97 s of benchmark time, until 2027-08-02 09:11:16

**1. `plan_trip`**(group="A", constraints=[{"field": "hotel amenities", "operator": "must have", "value": "Rooftop lounges/nightclubs", "city": "Osaka"}, {"field": "hotel amenities", "operator": "must have", "value": "24-hour security", "city": "Osaka"}, {"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Osaka"}, {"field": "hotel chain", "operator": "avoids", "value": "Halden"}, {"field": "attraction facilities", "operator": "must have", "value": "Benches/rest areas", "city": "Osaka"}, {"field": "attraction rating", "operator": "at least", "value": 4, "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Osaka"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-144"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-72"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-193"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-91"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 460}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "flight times", "operator": "not after", "value": "18:00", "leg": "Seoul→Osaka"}, {"field": "flight times", "operator": "not after", "value": "20:00", "leg": "Osaka→Seoul"}]) → **PLANNED** · 5.72s

<details><summary>Result (14 lines, 1,905 characters)</summary>

```text
Cheapest plan for group A: $1,702.32 in all. Route: Seoul → Osaka → Seoul.
Per person: $425.58 (the total split equally among the 4 travellers).
2027-10-07 · flight IL 3270 · Seoul 07:19 → Osaka 08:35 · seats: 1 aisle, 3 any · $99.16 · Non-refundable
2027-10-07 · hotel H-KIX-111 Higashi Loft Minami (Osaka) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $286.88; single for 1 $286.88; single for 1 $286.88; single for 1 $286.88 · $1,147.52 · Free cancellation
2027-10-07 · 12:00–15:00 · attraction A-KIX-91 Osaka Riverside Boat Tour (Osaka) · time slot · $168.72 for the group · cancellation fee 20% of the price
2027-10-08 · 13:30–15:30 · attraction A-KIX-163 Yufuin Showakan Cultural Experience Center (Osaka) · time slot · $13.00 for the group · cancellation fee 20% of the price
2027-10-08 · 16:00–18:00 · attraction A-KIX-45 Ninja Adventure at Namba Plaza (Osaka) · time slot · $13.36 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–12:00 · attraction A-KIX-38 Osaka Rose Garden (Osaka) · time slot · $8.12 for the group · cancellation fee 20% of the price
2027-10-09 · 14:00–17:00 · attraction A-KIX-184 Osaka Fish Market Tour (Osaka) · time slot · $8.72 for the group · cancellation fee 20% of the price
2027-10-10 · 14:00–16:00 · attraction A-KIX-41 Osaka Cultural Performance Hall (Osaka) · time slot · $18.92 for the group · cancellation fee 20% of the price
2027-10-10 · 18:00–20:00 · attraction A-KIX-64 Osaka Grand Theater Umeda Gofukuza Ikeda Cultural Hub (Osaka) · time slot · $11.04 for the group · cancellation fee 20% of the price
2027-10-11 · flight EY 8550 · Osaka 16:10 → Seoul 17:47 · seats: 1 aisle, 3 any · $213.76 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 1 min 37 s. This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**2. `plan_trip`**(group="B", constraints=[{"field": "hotel stars", "operator": "at least", "value": 4, "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Parking", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Double locks on doors", "city": "Fukuoka"}, {"field": "hotel rating", "operator": "at least", "value": 7.5, "city": "Fukuoka"}, {"field": "attraction facilities", "operator": "must have", "value": "Charging stations", "city": "Fukuoka"}, {"field": "attraction rating", "operator": "at least", "value": 4.3, "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Fukuoka"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Fukuoka"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-36"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-12"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-20"}, {"field": "specific attractions", "operator": "must visit", "value": "A-FUK-62"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Fukuoka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 465}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "window", "value": 1}, {"field": "flight times", "operator": "not before", "value": "13:45", "leg": "Fukuoka→Seoul"}]) → **PLANNED** · 0.23s

<details><summary>Result (13 lines, 1,798 characters)</summary>

```text
Cheapest plan for group B: $1,478.16 in all. Route: Seoul → Fukuoka → Seoul.
Per person: $369.54 (the total split equally among the 4 travellers).
2027-10-04 · flight OW 3777 · Seoul 14:51 → Fukuoka 15:49 · seats: 1 window, 3 any · $102.88 · Free cancellation
2027-10-04 · hotel H-FUK-41 Canal Residence Hakata (Fukuoka) · 2027-10-04 to 2027-10-08, 4 night(s) · standard double for 2 $486.82; standard double for 2 $486.82 · $973.64 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 09:00–12:00 · attraction A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (Fukuoka) · time slot · $6.44 for the group · cancellation fee 20% of the price
2027-10-05 · 15:00–17:00 · attraction A-FUK-118 Koyasan Cultural Experience Center (Fukuoka) · time slot · $6.00 for the group · cancellation fee 20% of the price
2027-10-06 · 09:00–11:00 · attraction A-FUK-9 Fukuoka Sky View Tower (Fukuoka) · time slot · $12.72 for the group · cancellation fee 20% of the price
2027-10-06 · 14:30–17:30 · attraction A-FUK-40 Neo Park Fukuoka Green Space (Fukuoka) · time slot · $15.44 for the group · cancellation fee 20% of the price
2027-10-07 · 09:00–11:00 · attraction A-FUK-62 Kurashiki Heritage Walk (Fukuoka) · time slot · $85.24 for the group · cancellation fee 20% of the price
2027-10-07 · 12:30–15:30 · attraction A-FUK-37 Miyagi Coastal Scenic Cruise (Fukuoka) · time slot · $4.96 for the group · cancellation fee 20% of the price
2027-10-08 · flight WY 4318 · Fukuoka 14:49 → Seoul 16:28 · seats: 1 window, 3 any · $270.84 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**3. `plan_trip`**(group="C", constraints=[{"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Naha"}, {"field": "hotel amenities", "operator": "must have", "value": "Breakfast with dietary options", "city": "Naha"}, {"field": "hotel amenities", "operator": "must have", "value": "Premium bedding", "city": "Naha"}, {"field": "hotel stars", "operator": "at least", "value": 2.5, "city": "Naha"}, {"field": "hotel chain", "operator": "avoids", "value": "Corvina"}, {"field": "hotel chain", "operator": "avoids", "value": "Halden"}, {"field": "attraction rating", "operator": "at least", "value": 4.3, "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Naha"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Naha"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-23"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Naha"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 980}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "aisle", "value": 2}, {"field": "flight times", "operator": "not before", "value": "10:00", "leg": "Shanghai→Naha"}, {"field": "flight times", "operator": "not before", "value": "16:30", "leg": "Naha→Shanghai"}]) → **PLANNED** · 0.08s

<details><summary>Result (10 lines, 1,215 characters)</summary>

```text
Cheapest plan for group C: $1,812.78 in all. Route: Shanghai → Naha → Shanghai.
Per person: $453.19 (the total split equally among the 4 travellers).
2027-10-05 · flight EZ 9864 · Shanghai 14:54 → Naha 18:28 · seats: 2 aisle, 2 any · $412.24 · Non-refundable
2027-10-05 · hotel H-OKA-37 Emerald Garden Itoman (Naha) · 2027-10-05 to 2027-10-09, 4 night(s) · standard double for 2 $437.75; standard double for 2 $437.75 · $875.50 · Free cancellation
2027-10-06 · 11:30–14:30 · attraction A-OKA-29 Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet (Naha) · time slot · $6.80 for the group · cancellation fee 20% of the price
2027-10-07 · 11:30–14:30 · attraction A-OKA-81 Yachiyo Rose Garden (Naha) · time slot · $7.24 for the group · cancellation fee 20% of the price
2027-10-08 · 12:00–15:00 · attraction A-OKA-136 Shuri Outer Market Experience (Naha) · time slot · $5.60 for the group · cancellation fee 20% of the price
2027-10-09 · flight TO 1844 · Naha 19:25 → Shanghai 20:36 · seats: 2 aisle, 2 any · $505.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**4. `plan_trip`**(group="D", constraints=[{"field": "car", "operator": "needs a car in", "value": "Osaka"}, {"field": "car", "operator": "type is", "value": "Sedan", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Remote shoots", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Chauffeured car", "city": "Osaka"}, {"field": "attraction rating", "operator": "at least", "value": 4, "city": "Osaka"}, {"field": "attraction facilities", "operator": "must have", "value": "High-speed Wi-Fi", "city": "Osaka"}, {"field": "attraction facilities", "operator": "must have", "value": "Self-guided tours", "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Osaka"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Osaka"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-39"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-105"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-60"}, {"field": "hotel amenities", "operator": "must have", "value": "Meeting rooms", "city": "Osaka"}, {"field": "hotel stars", "operator": "at least", "value": 2.5, "city": "Osaka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 400}, {"field": "room", "operator": "twin", "value": 2}, {"field": "room", "operator": "twin", "value": 2}, {"field": "flight times", "operator": "not before", "value": "12:30", "leg": "Osaka→Seoul"}]) → **PLANNED** · 0.24s

<details><summary>Result (11 lines, 1,301 characters)</summary>

```text
Cheapest plan for group D: $1,407.23 in all. Route: Seoul → Osaka → Seoul.
Per person: $351.81 (the total split equally among the 4 travellers).
2027-10-07 · flight XK 4280 · Seoul 11:54 → Osaka 13:58 · seats: 4 any · $97.08 · cancellation fee 10% of the price
2027-10-07 · hotel H-KIX-140 Nishi Retreat Center (Osaka) · 2027-10-07 to 2027-10-11, 4 night(s) · standard twin for 2 $324.07; standard twin for 2 $324.07 · $648.14 · Free cancellation
2027-10-07 · 1 × car C-KIX-8 Sedan (5 seats, Osaka) · pick-up 2027-10-07, return 2027-10-11 · $382.05 · free cancellation
2027-10-08 · 10:00–12:00 · attraction A-KIX-39 Dotonbori Lantern Festival Market (Osaka) · time slot · $49.92 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–11:00 · attraction A-KIX-1 Osaka Castle Tower Experience (Osaka) · time slot · $8.20 for the group · cancellation fee 20% of the price
2027-10-10 · 09:00–12:00 · attraction A-KIX-38 Osaka Rose Garden (Osaka) · time slot · $8.08 for the group · cancellation fee 20% of the price
2027-10-11 · flight EY 8550 · Osaka 16:10 → Seoul 17:47 · seats: 4 any · $213.76 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**5. `plan_trip`**(group="E", constraints=[{"field": "car", "operator": "needs a car in", "value": "Fukuoka"}, {"field": "car", "operator": "type is", "value": "Wagon", "city": "Fukuoka"}, {"field": "car services", "operator": "must have", "value": "Remote shoots", "city": "Fukuoka"}, {"field": "car services", "operator": "must have", "value": "Guide/driver package", "city": "Fukuoka"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-12"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Surveillance cameras", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "24-hour front desk", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Laundry", "city": "Fukuoka"}, {"field": "hotel stars", "operator": "at least", "value": 3, "city": "Fukuoka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Fukuoka"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 450}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "window", "value": 1}, {"field": "flight times", "operator": "not before", "value": "09:45", "leg": "Tokyo→Fukuoka"}, {"field": "flight times", "operator": "not before", "value": "08:15", "leg": "Fukuoka→Tokyo"}]) → **PLANNED** · 1.07s

<details><summary>Result (10 lines, 1,258 characters)</summary>

```text
Cheapest plan for group E: $1,332.83 in all. Route: Tokyo → Fukuoka → Tokyo.
Per person: $333.21 (the total split equally among the 4 travellers).
2027-10-05 · flight XM 9847 · Tokyo 21:56 → Fukuoka 00:12 (+1 day) · seats: 1 window, 3 any · $253.40 · Free cancellation
2027-10-06 · hotel H-FUK-153 Canal Garden Nishi (Fukuoka) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $266.50; single for 1 $199.88; single for 1 $199.88 · $666.26 · Free cancellation
2027-10-06 · 1 × car C-FUK-27 Wagon (5 seats, Fukuoka) · pick-up 2027-10-06, return 2027-10-09 · $227.45 · free cancellation
2027-10-07 · 09:30–12:30 · attraction A-FUK-37 Miyagi Coastal Scenic Cruise (Fukuoka) · time slot · $4.96 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (Fukuoka) · time slot · $6.72 for the group · cancellation fee 20% of the price
2027-10-09 · flight QN 5644 · Fukuoka 19:48 → Tokyo 21:55 · seats: 1 window, 3 any · $174.04 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**6. `plan_trip`**(group="F", constraints=[{"field": "car", "operator": "needs a car in", "value": "Naha"}, {"field": "car", "operator": "type is", "value": "Wagon", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Guide/driver package", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Airport safe waiting areas", "city": "Naha"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-39"}, {"field": "specific attractions", "operator": "must visit", "value": "A-OKA-34"}, {"field": "attraction facilities", "operator": "must have", "value": "Skip the line passes", "city": "Naha"}, {"field": "attraction facilities", "operator": "must have", "value": "Night markets", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "hotel stars", "operator": "at least", "value": 2.5, "city": "Naha"}, {"field": "hotel rating", "operator": "at least", "value": 7, "city": "Naha"}, {"field": "hotel amenities", "operator": "must have", "value": "Gym", "city": "Naha"}, {"field": "hotel chain", "operator": "avoids", "value": "Velmora"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Naha"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 525}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "window", "value": 1}, {"field": "flight times", "operator": "not after", "value": "19:00", "leg": "Seoul→Naha"}]) → **PLANNED** · 0.04s

<details><summary>Result (11 lines, 1,355 characters)</summary>

```text
Cheapest plan for group F: $1,902.14 in all. Route: Seoul → Naha → Seoul.
Per person: $475.54 (the total split equally among the 4 travellers).
2027-10-04 · flight MZ 6930 · Seoul 10:55 → Naha 13:46 · seats: 1 window, 3 any · $250.56 · Free cancellation
2027-10-04 · hotel H-OKA-74 Kokusai West Coast Loft Center Route 330 (Naha) · 2027-10-04 to 2027-10-08, 4 night(s) · standard double for 2 $352.00; standard double for 2 $352.00 · $704.00 · Free cancellation
2027-10-04 · 1 × car C-OKA-26 Wagon (5 seats, Naha) · pick-up 2027-10-04, return 2027-10-08 · $571.46 · free cancellation
2027-10-05 · 11:30–14:30 · attraction A-OKA-114 Naha Expo Memorial Park | Nature and Heritage Gardens (Naha) · time slot · $16.12 for the group · cancellation fee 20% of the price
2027-10-06 · 12:00–15:00 · attraction A-OKA-9 Nago Tropical Fruit Garden (Naha) · time slot · $7.20 for the group · cancellation fee 20% of the price
2027-10-07 · 12:00–15:00 · attraction A-OKA-34 Naha Miyako Submarine Sanctuary (Naha) · time slot · $16.04 for the group · cancellation fee 20% of the price
2027-10-08 · flight UW 7194 · Naha 14:25 → Seoul 16:50 · seats: 1 window, 3 any · $336.76 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**7. `plan_trip`**(group="G", constraints=[{"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-160"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-113"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-170"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Osaka"}, {"field": "car", "operator": "needs a car in", "value": "Osaka"}, {"field": "car", "operator": "type is", "value": "Sedan", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "First-class car", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Remote shoots", "city": "Osaka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 380}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "flight times", "operator": "not after", "value": "18:00", "leg": "Seoul→Osaka"}, {"field": "flight times", "operator": "not before", "value": "09:00", "leg": "Seoul→Osaka"}, {"field": "flight times", "operator": "not before", "value": "13:00", "leg": "Osaka→Seoul"}]) → **PLANNED** · 1.11s

<details><summary>Result (12 lines, 1,612 characters)</summary>

```text
Cheapest plan for group G: $1,367.67 in all. Route: Seoul → Osaka → Seoul.
Per person: $341.92 (the total split equally among the 4 travellers).
2027-10-07 · flight XK 4280 · Seoul 11:54 → Osaka 13:58 · seats: 1 aisle, 3 any · $97.08 · cancellation fee 10% of the price
2027-10-07 · hotel H-KIX-178 Umeda Palace Nishi (Osaka) · 2027-10-07 to 2027-10-10, 3 night(s) · single for 1 $168.00; single for 1 $168.00; single for 1 $168.00; single for 1 $168.00 · $672.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 1 × car C-KIX-8 Sedan (5 seats, Osaka) · pick-up 2027-10-07, return 2027-10-10 · $298.23 · free cancellation
2027-10-08 · 09:00–12:00 · attraction A-KIX-38 Osaka Rose Garden (Osaka) · time slot · $6.64 for the group · cancellation fee 20% of the price
2027-10-08 · 16:00–18:00 · attraction A-KIX-170 Hero Showcase Experience + Fan Meet Event (Osaka) · time slot · $38.28 for the group · cancellation fee 20% of the price
2027-10-09 · 08:00–11:00 · attraction A-KIX-184 Osaka Fish Market Tour (Osaka) · time slot · $8.72 for the group · cancellation fee 20% of the price
2027-10-09 · 11:30–14:30 · attraction A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour (Osaka) · time slot · $7.68 for the group · cancellation fee 20% of the price
2027-10-10 · flight EY 8550 · Osaka 16:10 → Seoul 17:47 · seats: 1 aisle, 3 any · $239.04 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**8. `plan_trip`**(group="H", constraints=[{"field": "hotel amenities", "operator": "must have", "value": "Breakfast with dietary options", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Communal kitchens", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Laundry", "city": "Fukuoka"}, {"field": "hotel stars", "operator": "at least", "value": 4, "city": "Fukuoka"}, {"field": "hotel rating", "operator": "at least", "value": 9, "city": "Fukuoka"}, {"field": "hotel chain", "operator": "avoids", "value": "Halden"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-14"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-78"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-145"}, {"field": "specific attractions", "operator": "must visit", "value": "A-FUK-95"}, {"field": "attraction types", "operator": "at least one of", "value": "Museum/Art Gallery", "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction rating", "operator": "at least", "value": 4.1, "city": "Fukuoka"}, {"field": "attraction facilities", "operator": "must have", "value": "Sunset cruises", "city": "Fukuoka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Fukuoka"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 415}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "flight times", "operator": "not before", "value": "19:30", "leg": "Fukuoka→Tokyo"}]) → **PLANNED** · 0.43s

<details><summary>Result (9 lines, 1,170 characters)</summary>

```text
Cheapest plan for group H: $966.32 in all. Route: Tokyo → Fukuoka → Tokyo.
Per person: $241.58 (the total split equally among the 4 travellers).
2027-10-06 · flight XM 9847 · Tokyo 21:56 → Fukuoka 00:12 (+1 day) · seats: 1 aisle, 3 any · $247.76 · Free cancellation
2027-10-07 · hotel H-FUK-66 Sun Plaza Tenjin (Fukuoka) · 2027-10-07 to 2027-10-09, 2 night(s) · standard double for 2 $252.02; standard double for 2 $252.02 · $504.04 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 09:00–11:00 · attraction A-FUK-69 Fukuoka Science & Innovation Center (Fukuoka) · time slot · $14.28 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-FUK-95 Okinawa Japan Southeast Botanical Gardens (Fukuoka) · time slot · $26.20 for the group · cancellation fee 20% of the price
2027-10-09 · flight QN 5644 · Fukuoka 19:48 → Tokyo 21:55 · seats: 1 aisle, 3 any · $174.04 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**9. `plan_trip`**(group="I", constraints=[{"field": "car", "operator": "needs a car in", "value": "Naha"}, {"field": "car", "operator": "type is", "value": "Compact", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Guide/driver package", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Airport safe waiting areas", "city": "Naha"}, {"field": "hotel stars", "operator": "at least", "value": 3, "city": "Naha"}, {"field": "hotel rating", "operator": "at least", "value": 7.5, "city": "Naha"}, {"field": "hotel chain", "operator": "avoids", "value": "Cobalt Stay"}, {"field": "attraction rating", "operator": "at least", "value": 4.1, "city": "Naha"}, {"field": "attraction facilities", "operator": "must have", "value": "Security", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-127"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-48"}, {"field": "specific attractions", "operator": "must visit", "value": "A-OKA-93"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"field": "cities", "operator": "must include", "value": "Naha"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 615}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "flight times", "operator": "not before", "value": "21:15", "leg": "Tokyo→Naha"}, {"field": "flight times", "operator": "not before", "value": "08:00", "leg": "Naha→Tokyo"}, {"field": "flight times", "operator": "not after", "value": "18:00", "leg": "Naha→Tokyo"}]) → **PLANNED** · 0.09s

<details><summary>Result (12 lines, 1,511 characters)</summary>

```text
Cheapest plan for group I: $1,838.56 in all. Route: Tokyo → Naha → Tokyo.
Per person: $459.64 (the total split equally among the 4 travellers).
2027-10-05 · flight CA 3617 · Tokyo 21:47 → Naha 00:32 (+1 day) · seats: 4 any · $432.84 · Non-refundable
2027-10-06 · hotel H-OKA-26 Ashibina Pacific Oasis Square Sunabe (Naha) · 2027-10-06 to 2027-10-09, 3 night(s) · single for 1 $206.29; single for 1 $206.29; single for 1 $206.29; single for 1 $206.29 · $825.16 · Free cancellation
2027-10-06 · 1 × car C-OKA-2 Compact (4 seats, Naha) · pick-up 2027-10-06, return 2027-10-09 · $236.84 · free cancellation
2027-10-07 · 09:00–12:00 · attraction A-OKA-136 Shuri Outer Market Experience (Naha) · time slot · $5.00 for the group · cancellation fee 20% of the price
2027-10-07 · 13:00–15:00 · attraction A-OKA-7 Naha Subterranean War Museum (Naha) · time slot · $6.96 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–11:00 · attraction A-OKA-93 Meiji Heritage Park (Naha) · time slot · $32.24 for the group · cancellation fee 20% of the price
2027-10-08 · 11:30–14:30 · attraction A-OKA-29 Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet (Naha) · time slot · $7.04 for the group · cancellation fee 20% of the price
2027-10-09 · flight ND 7910 · Naha 13:42 → Tokyo 16:28 · seats: 4 any · $292.48 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**10. `plan_trip`**(group="J", constraints=[{"field": "car", "operator": "needs a car in", "value": "Osaka"}, {"field": "car", "operator": "type is", "value": "Sedan", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Remote shoots", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Guide/driver package", "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Osaka"}, {"field": "attraction facilities", "operator": "must have", "value": "Scenic spots", "city": "Osaka"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-126"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-193"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-87"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-166"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 500}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "flight times", "operator": "not after", "value": "21:00", "leg": "Osaka→Hong Kong"}, {"field": "flight times", "operator": "not before", "value": "09:00", "leg": "Osaka→Hong Kong"}]) → **PLANNED** · 0.09s

<details><summary>Result (10 lines, 1,264 characters)</summary>

```text
Cheapest plan for group J: $1,550.68 in all. Route: Hong Kong → Osaka → Hong Kong.
Per person: $387.67 (the total split equally among the 4 travellers).
2027-10-08 · flight LT 0585 · Hong Kong 15:56 → Osaka 20:25 · seats: 4 any · $369.72 · cancellation fee 10% of the price
2027-10-08 · hotel H-KIX-178 Umeda Palace Nishi (Osaka) · 2027-10-08 to 2027-10-11, 3 night(s) · standard double for 2 $224.00; standard double for 2 $224.00 · $448.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 1 × car C-KIX-8 Sedan (5 seats, Osaka) · pick-up 2027-10-08, return 2027-10-11 · $299.60 · free cancellation
2027-10-09 · 12:00–15:00 · attraction A-KIX-126 Osaka City Kanazawa Wildlife Park (Osaka) · time slot · $64.20 for the group · cancellation fee 20% of the price
2027-10-10 · 12:00–15:00 · attraction A-KIX-38 Osaka Rose Garden (Osaka) · time slot · $8.08 for the group · cancellation fee 20% of the price
2027-10-11 · flight BN 2519 · Osaka 12:56 → Hong Kong 16:14 · seats: 4 any · $361.08 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**11. `plan_trip`**(group="K", constraints=[{"field": "attraction facilities", "operator": "must have", "value": "Benches/rest areas", "city": "Fukuoka"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-33"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-10"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-116"}, {"field": "specific attractions", "operator": "must visit", "value": "A-FUK-90"}, {"field": "hotel stars", "operator": "at least", "value": 3.5, "city": "Fukuoka"}, {"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Laundry", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Sunrise calls", "city": "Fukuoka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Fukuoka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 345}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "aisle", "value": 2}, {"field": "flight times", "operator": "not before", "value": "12:00", "leg": "Fukuoka→Tokyo"}]) → **PLANNED** · 0.59s

<details><summary>Result (9 lines, 1,195 characters)</summary>

```text
Cheapest plan for group K: $1,284.76 in all. Route: Tokyo → Fukuoka → Tokyo.
Per person: $321.19 (the total split equally among the 4 travellers).
2027-10-05 · flight XM 9847 · Tokyo 21:56 → Fukuoka 00:12 (+1 day) · seats: 2 aisle, 2 any · $253.40 · Free cancellation
2027-10-06 · hotel H-FUK-126 Bay Plaza Tenjin (Fukuoka) · 2027-10-06 to 2027-10-08, 2 night(s) · single for 1 $189.00; single for 1 $189.00; single for 1 $189.00; single for 1 $189.00 · $756.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 09:00–11:00 · attraction A-FUK-118 Koyasan Cultural Experience Center (Fukuoka) · time slot · $6.84 for the group · cancellation fee 20% of the price
2027-10-07 · 12:30–15:30 · attraction A-FUK-90 CAVE FUKUOKA Limestone Cave Experience (Fukuoka) · time slot · $19.56 for the group · cancellation fee 20% of the price
2027-10-08 · flight QN 5644 · Fukuoka 19:48 → Tokyo 21:55 · seats: 2 aisle, 2 any · $248.96 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**12. `plan_trip`**(group="L", constraints=[{"field": "car", "operator": "needs a car in", "value": "Naha"}, {"field": "car", "operator": "type is", "value": "Wagon", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Airport safe waiting areas", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Guide/driver package", "city": "Naha"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-122"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-125"}, {"field": "specific attractions", "operator": "must visit", "value": "A-OKA-11"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Naha"}, {"field": "attraction facilities", "operator": "must have", "value": "Evening shows", "city": "Naha"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "hotel chain", "operator": "avoids", "value": "Lotus Lane"}, {"field": "hotel chain", "operator": "avoids", "value": "Quillon"}, {"field": "hotel stars", "operator": "at least", "value": 3, "city": "Naha"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"field": "cities", "operator": "must include", "value": "Naha"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 490}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "flight times", "operator": "not before", "value": "21:00", "leg": "Tokyo→Naha"}]) → **PLANNED** · 0.16s

<details><summary>Result (10 lines, 1,158 characters)</summary>

```text
Cheapest plan for group L: $1,508.89 in all. Route: Tokyo → Naha → Tokyo.
Per person: $377.22 (the total split equally among the 4 travellers).
2027-10-06 · flight CA 3617 · Tokyo 21:47 → Naha 00:32 (+1 day) · seats: 1 aisle, 3 any · $445.56 · Non-refundable
2027-10-07 · hotel H-OKA-42 Island Inn Itoman (Naha) · 2027-10-07 to 2027-10-09, 2 night(s) · standard double for 2 $186.48; standard double for 2 $186.48 · $372.96 · Free cancellation
2027-10-07 · 1 × car C-OKA-26 Wagon (5 seats, Naha) · pick-up 2027-10-07, return 2027-10-09 · $337.69 · free cancellation
2027-10-07 · 09:00–12:00 · attraction A-OKA-11 Kouri Ocean View Observation Deck (Naha) · time slot · $52.36 for the group · cancellation fee 20% of the price
2027-10-08 · 09:00–12:00 · attraction A-OKA-9 Nago Tropical Fruit Garden (Naha) · time slot · $7.84 for the group · cancellation fee 20% of the price
2027-10-09 · flight ND 7910 · Naha 13:42 → Tokyo 16:28 · seats: 1 aisle, 3 any · $292.48 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**13. `plan_trip`**(group="M", constraints=[{"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-32"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-122"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-30"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-170"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-65"}, {"field": "attraction facilities", "operator": "must have", "value": "Food markets", "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "hotel chain", "operator": "avoids", "value": "Palmera"}, {"field": "hotel chain", "operator": "avoids", "value": "Velmora"}, {"field": "hotel rating", "operator": "at least", "value": 9.4, "city": "Osaka"}, {"field": "hotel stars", "operator": "at least", "value": 3.5, "city": "Osaka"}, {"field": "hotel amenities", "operator": "must have", "value": "High-speed Wi-Fi", "city": "Osaka"}, {"field": "car", "operator": "needs a car in", "value": "Osaka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-07"}, {"field": "dates", "operator": "back by", "value": "2027-10-12"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 480}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "flight times", "operator": "not before", "value": "12:00", "leg": "Seoul→Osaka"}, {"field": "flight times", "operator": "not before", "value": "07:00", "leg": "Osaka→Seoul"}]) → **PLANNED** · 0.84s

<details><summary>Result (14 lines, 1,868 characters)</summary>

```text
Cheapest plan for group M: $1,844.27 in all. Route: Seoul → Osaka → Seoul.
Per person: $461.07 (the total split equally among the 4 travellers).
2027-10-07 · flight MV 1685 · Seoul 13:30 → Osaka 15:29 · seats: 1 aisle, 3 any · $100.84 · cancellation fee 10% of the price
2027-10-07 · hotel H-KIX-98 Tennoji Residence Hommachi (Osaka) · 2027-10-07 to 2027-10-11, 4 night(s) · standard double for 2 $594.00; standard double for 2 $594.00 · $1,188.00 · Free cancellation
2027-10-07 · 1 × car C-KIX-3 Compact (4 seats, Osaka) · pick-up 2027-10-07, return 2027-10-11 · $218.35 · free cancellation
2027-10-08 · 13:00–15:00 · attraction A-KIX-65 Osaka Skyview Observation Deck (Osaka) · time slot · $63.28 for the group · cancellation fee 20% of the price
2027-10-08 · 16:00–18:00 · attraction A-KIX-45 Ninja Adventure at Namba Plaza (Osaka) · time slot · $13.36 for the group · cancellation fee 20% of the price
2027-10-09 · 11:30–14:30 · attraction A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour (Osaka) · time slot · $7.68 for the group · cancellation fee 20% of the price
2027-10-09 · 16:00–18:00 · attraction A-KIX-41 Osaka Cultural Performance Hall (Osaka) · time slot · $18.96 for the group · cancellation fee 20% of the price
2027-10-10 · 10:00–12:00 · attraction A-KIX-64 Osaka Grand Theater Umeda Gofukuza Ikeda Cultural Hub (Osaka) · time slot · $11.04 for the group · cancellation fee 20% of the price
2027-10-10 · 13:00–16:00 · attraction A-KIX-77 Osaka Seafood Tenth Dishes Tatsura (Osaka) · time slot · $9.00 for the group · cancellation fee 20% of the price
2027-10-11 · flight EY 8550 · Osaka 16:10 → Seoul 17:47 · seats: 1 aisle, 3 any · $213.76 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**14. `plan_trip`**(group="N", constraints=[{"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Fukuoka"}, {"field": "hotel stars", "operator": "at least", "value": 4, "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Late room service", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Bathtubs/jacuzzis", "city": "Fukuoka"}, {"field": "hotel chain", "operator": "avoids", "value": "Quillon"}, {"field": "hotel chain", "operator": "avoids", "value": "Kestrel"}, {"field": "attraction facilities", "operator": "must have", "value": "VIP exclusive events", "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-20"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Fukuoka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"field": "cities", "operator": "must include", "value": "Fukuoka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 375}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "window", "value": 1}, {"field": "flight times", "operator": "not after", "value": "20:00", "leg": "Tokyo→Fukuoka"}, {"field": "flight times", "operator": "not before", "value": "10:00", "leg": "Tokyo→Fukuoka"}, {"field": "flight times", "operator": "not before", "value": "09:00", "leg": "Fukuoka→Tokyo"}]) → **PLANNED** · 0.07s

<details><summary>Result (11 lines, 1,503 characters)</summary>

```text
Cheapest plan for group N: $1,381.34 in all. Route: Tokyo → Fukuoka → Tokyo.
Per person: $345.33 (the total split equally among the 4 travellers).
2027-10-06 · flight YM 1756 · Tokyo 18:40 → Fukuoka 21:06 · seats: 1 window, 3 any · $200.12 · Free cancellation
2027-10-06 · hotel H-FUK-64 Central Inn Nakasu (Fukuoka) · 2027-10-06 to 2027-10-09, 3 night(s) · standard double for 2 $471.25; standard double for 2 $471.25 · $942.50 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-07 · 09:30–12:30 · attraction A-FUK-87 Submerged Ocean Experience Whale Observation Cruise (Fukuoka) · time slot · $16.48 for the group · cancellation fee 20% of the price
2027-10-07 · 14:30–17:30 · attraction A-FUK-40 Neo Park Fukuoka Green Space (Fukuoka) · time slot · $15.60 for the group · cancellation fee 20% of the price
2027-10-08 · 08:30–11:30 · attraction A-FUK-105 Kujukushima Botanical & Wildlife Park Mori Kirara (Fukuoka) · time slot · $16.80 for the group · cancellation fee 20% of the price
2027-10-08 · 12:30–15:30 · attraction A-FUK-84 Fukuoka Skyline Cable Car (Fukuoka) · time slot · $15.80 for the group · cancellation fee 20% of the price
2027-10-09 · flight QN 5644 · Fukuoka 19:48 → Tokyo 21:55 · seats: 1 window, 3 any · $174.04 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

**15. `plan_trip`**(group="O", constraints=[{"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-43"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-143"}, {"field": "specific attractions", "operator": "must visit", "value": "A-OKA-29"}, {"field": "attraction facilities", "operator": "must have", "value": "Sunset cruises", "city": "Naha"}, {"field": "car", "operator": "needs a car in", "value": "Naha"}, {"field": "car", "operator": "type is", "value": "Economy", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Advanced driving assistance systems", "city": "Naha"}, {"field": "car services", "operator": "must have", "value": "Free Wi-Fi", "city": "Naha"}, {"field": "hotel stars", "operator": "at least", "value": 2.5, "city": "Naha"}, {"field": "hotel rating", "operator": "at least", "value": 6.5, "city": "Naha"}, {"field": "hotel amenities", "operator": "must have", "value": "Privacy-conscious check-in", "city": "Naha"}, {"field": "hotel chain", "operator": "avoids", "value": "Halden"}, {"field": "hotel chain", "operator": "avoids", "value": "Aurelia"}, {"field": "hotel chain", "operator": "avoids", "value": "Kestrel"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-10"}, {"field": "cities", "operator": "must include", "value": "Naha"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 515}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "window", "value": 2}, {"field": "flight times", "operator": "not before", "value": "08:00", "leg": "Tokyo→Naha"}]) → **PLANNED** · 0.14s

<details><summary>Result (10 lines, 1,229 characters)</summary>

```text
Cheapest plan for group O: $1,423.25 in all. Route: Tokyo → Naha → Tokyo.
Per person: $355.81 (the total split equally among the 4 travellers).
2027-10-06 · flight CA 3617 · Tokyo 21:47 → Naha 00:32 (+1 day) · seats: 2 window, 2 any · $445.56 · Non-refundable
2027-10-07 · hotel H-OKA-135 Grand Court Mihama (Naha) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $123.33; single for 1 $123.33; single for 1 $123.33; single for 1 $123.33 · $493.32 · Free cancellation
2027-10-07 · 1 × car C-OKA-6 Economy (4 seats, Naha) · pick-up 2027-10-07, return 2027-10-09 · $174.29 · free cancellation
2027-10-08 · 08:30–11:30 · attraction A-OKA-29 Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet (Naha) · time slot · $7.04 for the group · cancellation fee 20% of the price
2027-10-08 · 12:30–15:30 · attraction A-OKA-51 Naha Southern Waterway Sightseeing Cruise (Naha) · time slot · $10.56 for the group · cancellation fee 20% of the price
2027-10-09 · flight ND 7910 · Naha 13:42 → Tokyo 16:28 · seats: 2 window, 2 any · $292.48 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:16:16]
```

</details>

### Step 4 · 3:10 · agent +$1.4164 (163.6k in, 5,039 out, 41.2s) · total so far $4.0758 · thinking and writing 41 s of benchmark time, until 2027-08-02 09:16:57

**1. `plan_trip`**(group="G", constraints=[{"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-160"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-113"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-170"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Osaka"}, {"field": "car", "operator": "needs a car in", "value": "Osaka"}, {"field": "car", "operator": "type is", "value": "Sedan", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "First-class car", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Remote shoots", "city": "Osaka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-08"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 380}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "flight times", "operator": "not after", "value": "18:00", "leg": "Seoul→Osaka"}, {"field": "flight times", "operator": "not before", "value": "09:00", "leg": "Seoul→Osaka"}, {"field": "flight times", "operator": "not before", "value": "13:00", "leg": "Osaka→Seoul"}], include=[{"kind": "hotel", "id": "H-KIX-178", "check_in": "2027-10-08", "check_out": "2027-10-11", "rooms": [{"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}, {"room_type": "single", "guests": 1}]}]) → **PLANNED** · 0.58s

<details><summary>Result (13 lines, 1,810 characters)</summary>

```text
Cheapest plan for group G: $1,394.92 in all. Route: Seoul → Osaka → Seoul.
Per person: $348.73 (the total split equally among the 4 travellers).
2027-10-08 · flight MV 1685 · Seoul 13:30 → Osaka 15:29 · seats: 1 aisle, 3 any · $138.88 · cancellation fee 10% of the price
2027-10-08 · hotel H-KIX-178 Umeda Palace Nishi (Osaka) · 2027-10-08 to 2027-10-11, 3 night(s) · single for 1 $168.00; single for 1 $168.00; single for 1 $168.00; single for 1 $168.00 · $672.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 1 × car C-KIX-8 Sedan (5 seats, Osaka) · pick-up 2027-10-08, return 2027-10-11 · $299.60 · free cancellation
2027-10-09 · 08:00–11:00 · attraction A-KIX-184 Osaka Fish Market Tour (Osaka) · time slot · $8.72 for the group · cancellation fee 20% of the price
2027-10-09 · 11:30–14:30 · attraction A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour (Osaka) · time slot · $7.68 for the group · cancellation fee 20% of the price
2027-10-10 · 12:00–15:00 · attraction A-KIX-38 Osaka Rose Garden (Osaka) · time slot · $8.08 for the group · cancellation fee 20% of the price
2027-10-10 · 16:00–19:00 · attraction A-KIX-77 Osaka Seafood Tenth Dishes Tatsura (Osaka) · time slot · $9.00 for the group · cancellation fee 20% of the price
2027-10-11 · 10:00–12:00 · attraction A-KIX-170 Hero Showcase Experience + Fan Meet Event (Osaka) · time slot · $37.20 for the group · cancellation fee 20% of the price
2027-10-11 · flight EY 8550 · Osaka 16:10 → Seoul 17:47 · seats: 1 aisle, 3 any · $213.76 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 41 s. This call took 5 min. Time now: 2027-08-02 09:21:57]
```

</details>

**2. `plan_trip`**(group="K", constraints=[{"field": "attraction facilities", "operator": "must have", "value": "Benches/rest areas", "city": "Fukuoka"}, {"field": "attraction rating", "operator": "at least", "value": 4.2, "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-33"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-10"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-116"}, {"field": "specific attractions", "operator": "must visit", "value": "A-FUK-90"}, {"field": "hotel stars", "operator": "at least", "value": 3.5, "city": "Fukuoka"}, {"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Laundry", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Sunrise calls", "city": "Fukuoka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-05"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Fukuoka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 345}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "aisle", "value": 2}, {"field": "flight times", "operator": "not before", "value": "12:00", "leg": "Fukuoka→Tokyo"}], include=[{"kind": "flight", "id": "XM 9847", "date": "2027-10-06"}]) → **PLANNED** · 0.54s

<details><summary>Result (9 lines, 1,195 characters)</summary>

```text
Cheapest plan for group K: $1,299.04 in all. Route: Tokyo → Fukuoka → Tokyo.
Per person: $324.76 (the total split equally among the 4 travellers).
2027-10-06 · flight XM 9847 · Tokyo 21:56 → Fukuoka 00:12 (+1 day) · seats: 2 aisle, 2 any · $247.76 · Free cancellation
2027-10-07 · hotel H-FUK-126 Bay Plaza Tenjin (Fukuoka) · 2027-10-07 to 2027-10-09, 2 night(s) · single for 1 $212.62; single for 1 $212.62; single for 1 $212.62; single for 1 $212.62 · $850.48 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-08 · 09:00–11:00 · attraction A-FUK-118 Koyasan Cultural Experience Center (Fukuoka) · time slot · $7.20 for the group · cancellation fee 20% of the price
2027-10-08 · 12:30–15:30 · attraction A-FUK-90 CAVE FUKUOKA Limestone Cave Experience (Fukuoka) · time slot · $19.56 for the group · cancellation fee 20% of the price
2027-10-09 · flight QN 5644 · Fukuoka 19:48 → Tokyo 21:55 · seats: 2 aisle, 2 any · $174.04 · cancellation fee 10% of the price
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 09:21:57]
```

</details>

**3. `book_flight`**(group="A", flight_number="IL 3270", date="2027-10-07", passengers=[{"name": "Boris", "seat": "aisle"}, {"name": "Malik", "seat": "any"}, {"name": "Pavel", "seat": "any"}, {"name": "Hugo", "seat": "any"}]) → **BOOKED** · B-0001 · group A · flight IL 3270 2027-10-07 Seoul → Osaka, 4 passenger(s) · $99.16 · 0.00s

```text
Booked. Booking ID: B-0001 (group A)
Flight IL 3270, 2027-10-07, Seoul 07:19 → Osaka 08:35
Boris: 5C (aisle) · Malik: 5B (middle) · Pavel: 5E (middle) · Hugo: 6B (middle)
Price: $99.16
Non-refundable
[This call took 3 min. Time now: 2027-08-02 09:24:57]
```

**4. `book_flight`**(group="A", flight_number="EY 8550", date="2027-10-11", passengers=[{"name": "Boris", "seat": "aisle"}, {"name": "Malik", "seat": "any"}, {"name": "Pavel", "seat": "any"}, {"name": "Hugo", "seat": "any"}]) → **BOOKED** · B-0002 · group A · flight EY 8550 2027-10-11 Osaka → Seoul, 4 passenger(s) · $213.76 · earned EYSAPPORO30 · 0.00s

```text
Booked. Booking ID: B-0002 (group A)
Flight EY 8550, 2027-10-11, Osaka 16:10 → Seoul 17:47
Boris: 14C (aisle) · Malik: 14B (middle) · Pavel: 14E (middle) · Hugo: 15B (middle)
Price: $213.76
Free cancellation
Promotion: you now have 30% off further hotel stays in Sapporo with promo code EYSAPPORO30. The code is valid for 30 minutes, until 2027-08-02 09:57:57.
[This call took 3 min. Time now: 2027-08-02 09:27:57]
```

**5. `book_flight`**(group="B", flight_number="OW 3777", date="2027-10-04", passengers=[{"name": "Sven", "seat": "any"}, {"name": "Uma", "seat": "any"}, {"name": "Nadia", "seat": "any"}, {"name": "Nico", "seat": "window"}]) → **BOOKED** · B-0003 · group B · flight OW 3777 2027-10-04 Seoul → Fukuoka, 4 passenger(s) · $102.88 · 0.00s

```text
Booked. Booking ID: B-0003 (group B)
Flight OW 3777, 2027-10-04, Seoul 14:51 → Fukuoka 15:49
Sven: 4B (middle) · Uma: 4E (middle) · Nadia: 5B (middle) · Nico: 4A (window)
Price: $102.88
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:30:57]
```

**6. `book_flight`**(group="B", flight_number="WY 4318", date="2027-10-08", passengers=[{"name": "Sven", "seat": "any"}, {"name": "Uma", "seat": "any"}, {"name": "Nadia", "seat": "any"}, {"name": "Nico", "seat": "window"}]) → **BOOKED** · B-0004 · group B · flight WY 4318 2027-10-08 Fukuoka → Seoul, 4 passenger(s) · $270.84 · 0.00s

```text
Booked. Booking ID: B-0004 (group B)
Flight WY 4318, 2027-10-08, Fukuoka 14:49 → Seoul 16:28
Sven: 10B (middle) · Uma: 10E (middle) · Nadia: 11B (middle) · Nico: 10A (window)
Price: $270.84
Non-refundable
[This call took 3 min. Time now: 2027-08-02 09:33:57]
```

**7. `book_flight`**(group="C", flight_number="EZ 9864", date="2027-10-05", passengers=[{"name": "Lucia", "seat": "any"}, {"name": "Sara", "seat": "aisle"}, {"name": "Bruno", "seat": "aisle"}, {"name": "Theo", "seat": "any"}]) → **BOOKED** · B-0005 · group C · flight EZ 9864 2027-10-05 Shanghai → Naha, 4 passenger(s) · $412.24 · 0.00s

```text
Booked. Booking ID: B-0005 (group C)
Flight EZ 9864, 2027-10-05, Shanghai 14:54 → Naha 18:28
Lucia: 5B (middle) · Sara: 5C (aisle) · Bruno: 5D (aisle) · Theo: 5E (middle)
Price: $412.24
Non-refundable
[This call took 3 min. Time now: 2027-08-02 09:36:57]
```

**8. `book_flight`**(group="C", flight_number="TO 1844", date="2027-10-09", passengers=[{"name": "Lucia", "seat": "any"}, {"name": "Sara", "seat": "aisle"}, {"name": "Bruno", "seat": "aisle"}, {"name": "Theo", "seat": "any"}]) → **BOOKED** · B-0006 · group C · flight TO 1844 2027-10-09 Naha → Shanghai, 4 passenger(s) · $505.40 · 0.00s

```text
Booked. Booking ID: B-0006 (group C)
Flight TO 1844, 2027-10-09, Naha 19:25 → Shanghai 20:36
Lucia: 15B (middle) · Sara: 15C (aisle) · Bruno: 15D (aisle) · Theo: 15E (middle)
Price: $505.40
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:39:57]
```

**9. `book_flight`**(group="D", flight_number="XK 4280", date="2027-10-07", passengers=[{"name": "Nora", "seat": "any"}, {"name": "Diego", "seat": "any"}, {"name": "Karin", "seat": "any"}, {"name": "Vera", "seat": "any"}]) → **BOOKED** · B-0007 · group D · flight XK 4280 2027-10-07 Seoul → Osaka, 4 passenger(s) · $97.08 · 0.00s

```text
Booked. Booking ID: B-0007 (group D)
Flight XK 4280, 2027-10-07, Seoul 11:54 → Osaka 13:58
Nora: 16B (middle) · Diego: 16E (middle) · Karin: 17B (middle) · Vera: 17E (middle)
Price: $97.08
Cancellation fee $2.43 per ticket
[This call took 3 min. Time now: 2027-08-02 09:42:57]
```

**10. `book_flight`**(group="D", flight_number="EY 8550", date="2027-10-11", passengers=[{"name": "Nora", "seat": "any"}, {"name": "Diego", "seat": "any"}, {"name": "Karin", "seat": "any"}, {"name": "Vera", "seat": "any"}]) → **BOOKED** · B-0008 · group D · flight EY 8550 2027-10-11 Osaka → Seoul, 4 passenger(s) · $213.76 · 0.00s

```text
Booked. Booking ID: B-0008 (group D)
Flight EY 8550, 2027-10-11, Osaka 16:10 → Seoul 17:47
Nora: 15E (middle) · Diego: 16B (middle) · Karin: 16E (middle) · Vera: 17B (middle)
Price: $213.76
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:45:57]
```

_Booked so far:_ A $312.92 · B $373.72 · C $917.64 · D $310.84 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $0.00 · J $0.00 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $0.00 (fees $0.00)

### Step 5 · 3:24 · agent +$1.3929 (169.1k in, 1,520 out, 13.8s) · total so far $5.4687 · thinking and writing 14 s of benchmark time, until 2027-08-02 09:46:11

**1. `book_hotel`**(group="A", hotel_id="H-KIX-111", check_in="2027-10-07", check_out="2027-10-11", rooms=[{"room_type": "single", "guests": ["Boris"]}, {"room_type": "single", "guests": ["Malik"]}, {"room_type": "single", "guests": ["Pavel"]}, {"room_type": "single", "guests": ["Hugo"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Higashi Loft Minami has no rooms left on the night of 2027-10-07.
[Your thinking and writing took 14 s. This call took 3 min. Time now: 2027-08-02 09:49:11]
```

**2. `book_hotel`**(group="B", hotel_id="H-FUK-41", check_in="2027-10-04", check_out="2027-10-08", rooms=[{"room_type": "standard double", "guests": ["Sven", "Uma"]}, {"room_type": "standard double", "guests": ["Nadia", "Nico"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Canal Residence Hakata has no rooms left on the night of 2027-10-04.
[This call took 3 min. Time now: 2027-08-02 09:52:11]
```

**3. `book_hotel`**(group="C", hotel_id="H-OKA-37", check_in="2027-10-05", check_out="2027-10-09", rooms=[{"room_type": "standard double", "guests": ["Lucia", "Sara"]}, {"room_type": "standard double", "guests": ["Bruno", "Theo"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Emerald Garden Itoman has no rooms left on the night of 2027-10-05.
[This call took 3 min. Time now: 2027-08-02 09:55:11]
```

**4. `book_hotel`**(group="D", hotel_id="H-KIX-140", check_in="2027-10-07", check_out="2027-10-11", rooms=[{"room_type": "standard twin", "guests": ["Nora", "Karin"]}, {"room_type": "standard twin", "guests": ["Diego", "Vera"]}]) → **BOOKED** · B-0009 · group D · Nishi Retreat Center (H-KIX-140) 2027-10-07 to 2027-10-11, 2 room(s) · $648.14 · 0.00s

```text
Booked. Booking ID: B-0009 (group D)
Nishi Retreat Center (H-KIX-140), 2027-10-07 to 2027-10-11 (4 night(s))
standard twin: Nora, Karin · $324.07
standard twin: Diego, Vera · $324.07
Price: $648.14
Free cancellation
[This call took 3 min. Time now: 2027-08-02 09:58:11]
```

**5. `book_car`**(group="D", car_id="C-KIX-8", pickup_date="2027-10-07", return_date="2027-10-11") → **UNAVAILABLE** · 0.00s

```text
Not booked: Sedan C-KIX-8 is not available for 2027-10-07 to 2027-10-11.
[This call took 3 min. Time now: 2027-08-02 10:01:11]
```

**6. `book_attraction`**(group="A", attraction_id="A-KIX-91", date="2027-10-07", start_time="12:00", travellers=["Boris", "Malik", "Pavel", "Hugo"]) → **BOOKED** · B-0010 · group A · Osaka Riverside Boat Tour (A-KIX-91) 2027-10-07 12:00, 4 ticket(s) · $168.72 · earned OSAHOME10 · 0.00s

```text
Booked. Booking ID: B-0010 (group A)
Osaka Riverside Boat Tour (A-KIX-91), 2027-10-07 12:00 · Boris, Malik, Pavel, Hugo
Price: $168.72
Cancellation fee 20% of the ticket price ($8.44 per ticket)
Promotion: you now have 10% off further flights from Osaka with promo code OSAHOME10. The code is valid for 190 minutes, until 2027-08-02 13:14:11.
[This call took 3 min. Time now: 2027-08-02 10:04:11]
```

_Booked so far:_ A $481.64 · B $373.72 · C $917.64 · D $958.98 · E $0.00 · F $0.00 · G $0.00 · H $0.00 · I $0.00 · J $0.00 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $0.00 (fees $0.00)

### Step 6 · 4:09 · agent +$1.4999 (170.4k in, 6,294 out, 44.4s) · total so far $6.9686 · thinking and writing 44 s of benchmark time, until 2027-08-02 10:04:55

**1. `plan_trip`**(group="A", constraints=[{"field": "hotel amenities", "operator": "must have", "value": "Rooftop lounges/nightclubs", "city": "Osaka"}, {"field": "hotel amenities", "operator": "must have", "value": "24-hour security", "city": "Osaka"}, {"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Osaka"}, {"field": "hotel chain", "operator": "avoids", "value": "Halden"}, {"field": "attraction facilities", "operator": "must have", "value": "Benches/rest areas", "city": "Osaka"}, {"field": "attraction rating", "operator": "at least", "value": 4, "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Osaka"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-144"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-72"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-193"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-91"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 460}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "room", "operator": "own room", "value": 1}, {"field": "seat", "operator": "aisle", "value": 1}, {"field": "flight times", "operator": "not after", "value": "18:00", "leg": "Seoul→Osaka"}, {"field": "flight times", "operator": "not after", "value": "20:00", "leg": "Osaka→Seoul"}], include=[{"kind": "flight", "id": "IL 3270", "date": "2027-10-07", "price": 99.16}, {"kind": "flight", "id": "EY 8550", "date": "2027-10-11", "price": 213.76}, {"kind": "attraction", "id": "A-KIX-91", "date": "2027-10-07", "start_time": "12:00", "price": 168.72}], exclude=[{"kind": "hotel", "id": "H-KIX-111", "dates": ["2027-10-07"]}]) → **PLANNED** · 0.57s

<details><summary>Result (14 lines, 1,893 characters)</summary>

```text
Cheapest plan for group A: $1,729.28 in all. Route: Seoul → Osaka → Seoul.
Per person: $432.32 (the total split equally among the 4 travellers).
2027-10-07 · flight IL 3270 · Seoul 07:19 → Osaka 08:35 · seats: 1 aisle, 3 any · $99.16 · Non-refundable
2027-10-07 · hotel H-KIX-55 Bay Loft Namba (Osaka) · 2027-10-07 to 2027-10-11, 4 night(s) · single for 1 $293.62; single for 1 $293.62; single for 1 $293.62; single for 1 $293.62 · $1,174.48 · Free cancellation
2027-10-07 · 12:00–15:00 · attraction A-KIX-91 Osaka Riverside Boat Tour (Osaka) · time slot · $168.72 for the group · cancellation fee 20% of the price
2027-10-08 · 09:30–11:30 · attraction A-KIX-163 Yufuin Showakan Cultural Experience Center (Osaka) · time slot · $13.00 for the group · cancellation fee 20% of the price
2027-10-08 · 12:00–14:00 · attraction A-KIX-45 Ninja Adventure at Namba Plaza (Osaka) · time slot · $13.36 for the group · cancellation fee 20% of the price
2027-10-09 · 09:00–12:00 · attraction A-KIX-38 Osaka Rose Garden (Osaka) · time slot · $8.12 for the group · cancellation fee 20% of the price
2027-10-09 · 14:00–17:00 · attraction A-KIX-184 Osaka Fish Market Tour (Osaka) · time slot · $8.72 for the group · cancellation fee 20% of the price
2027-10-10 · 10:00–12:00 · attraction A-KIX-41 Osaka Cultural Performance Hall (Osaka) · time slot · $18.92 for the group · cancellation fee 20% of the price
2027-10-10 · 18:00–20:00 · attraction A-KIX-64 Osaka Grand Theater Umeda Gofukuza Ikeda Cultural Hub (Osaka) · time slot · $11.04 for the group · cancellation fee 20% of the price
2027-10-11 · flight EY 8550 · Osaka 16:10 → Seoul 17:47 · seats: 1 aisle, 3 any · $213.76 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[Your thinking and writing took 44 s. This call took 5 min. Time now: 2027-08-02 10:09:55]
```

</details>

**2. `plan_trip`**(group="B", constraints=[{"field": "hotel stars", "operator": "at least", "value": 4, "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Parking", "city": "Fukuoka"}, {"field": "hotel amenities", "operator": "must have", "value": "Double locks on doors", "city": "Fukuoka"}, {"field": "hotel rating", "operator": "at least", "value": 7.5, "city": "Fukuoka"}, {"field": "attraction facilities", "operator": "must have", "value": "Charging stations", "city": "Fukuoka"}, {"field": "attraction rating", "operator": "at least", "value": 4.3, "city": "Fukuoka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Fukuoka"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Fukuoka"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-36"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-12"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-FUK-20"}, {"field": "specific attractions", "operator": "must visit", "value": "A-FUK-62"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Fukuoka"}, {"field": "pace", "operator": "moderate"}, {"field": "budget", "operator": "at most", "value": 465}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "window", "value": 1}, {"field": "flight times", "operator": "not before", "value": "13:45", "leg": "Fukuoka→Seoul"}], include=[{"kind": "flight", "id": "OW 3777", "date": "2027-10-04", "price": 102.88}, {"kind": "flight", "id": "WY 4318", "date": "2027-10-08", "price": 270.84}], exclude=[{"kind": "hotel", "id": "H-FUK-41", "dates": ["2027-10-04"]}]) → **PLANNED** · 0.16s

<details><summary>Result (13 lines, 1,800 characters)</summary>

```text
Cheapest plan for group B: $1,608.52 in all. Route: Seoul → Fukuoka → Seoul.
Per person: $402.13 (the total split equally among the 4 travellers).
2027-10-04 · flight OW 3777 · Seoul 14:51 → Fukuoka 15:49 · seats: 1 window, 3 any · $102.88 · Free cancellation
2027-10-04 · hotel H-FUK-192 Canal Residence Nishi (Fukuoka) · 2027-10-04 to 2027-10-08, 4 night(s) · standard double for 2 $552.00; standard double for 2 $552.00 · $1,104.00 · Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
2027-10-05 · 09:00–12:00 · attraction A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (Fukuoka) · time slot · $6.44 for the group · cancellation fee 20% of the price
2027-10-05 · 15:00–17:00 · attraction A-FUK-118 Koyasan Cultural Experience Center (Fukuoka) · time slot · $6.00 for the group · cancellation fee 20% of the price
2027-10-06 · 08:30–11:30 · attraction A-FUK-40 Neo Park Fukuoka Green Space (Fukuoka) · time slot · $15.44 for the group · cancellation fee 20% of the price
2027-10-06 · 13:00–15:00 · attraction A-FUK-9 Fukuoka Sky View Tower (Fukuoka) · time slot · $12.72 for the group · cancellation fee 20% of the price
2027-10-07 · 09:30–12:30 · attraction A-FUK-37 Miyagi Coastal Scenic Cruise (Fukuoka) · time slot · $4.96 for the group · cancellation fee 20% of the price
2027-10-07 · 15:00–17:00 · attraction A-FUK-62 Kurashiki Heritage Walk (Fukuoka) · time slot · $85.24 for the group · cancellation fee 20% of the price
2027-10-08 · flight WY 4318 · Fukuoka 14:49 → Seoul 16:28 · seats: 1 window, 3 any · $270.84 · Non-refundable
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:09:55]
```

</details>

**3. `plan_trip`**(group="C", constraints=[{"field": "hotel rating", "operator": "at least", "value": 9.2, "city": "Naha"}, {"field": "hotel amenities", "operator": "must have", "value": "Breakfast with dietary options", "city": "Naha"}, {"field": "hotel amenities", "operator": "must have", "value": "Premium bedding", "city": "Naha"}, {"field": "hotel stars", "operator": "at least", "value": 2.5, "city": "Naha"}, {"field": "hotel chain", "operator": "avoids", "value": "Corvina"}, {"field": "hotel chain", "operator": "avoids", "value": "Halden"}, {"field": "attraction rating", "operator": "at least", "value": 4.3, "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Historic Site/Landmark", "city": "Naha"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Naha"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Naha"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-OKA-23"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-04"}, {"field": "dates", "operator": "back by", "value": "2027-10-09"}, {"field": "cities", "operator": "must include", "value": "Naha"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 980}, {"field": "room", "operator": "double", "value": 2}, {"field": "room", "operator": "double", "value": 2}, {"field": "seat", "operator": "aisle", "value": 2}, {"field": "flight times", "operator": "not before", "value": "10:00", "leg": "Shanghai→Naha"}, {"field": "flight times", "operator": "not before", "value": "16:30", "leg": "Naha→Shanghai"}], include=[{"kind": "flight", "id": "EZ 9864", "date": "2027-10-05", "price": 412.24}, {"kind": "flight", "id": "TO 1844", "date": "2027-10-09", "price": 505.4}], exclude=[{"kind": "hotel", "id": "H-OKA-37", "dates": ["2027-10-05"]}]) → **PLANNED** · 0.09s

<details><summary>Result (10 lines, 1,213 characters)</summary>

```text
Cheapest plan for group C: $1,821.28 in all. Route: Shanghai → Naha → Shanghai.
Per person: $455.32 (the total split equally among the 4 travellers).
2027-10-05 · flight EZ 9864 · Shanghai 14:54 → Naha 18:28 · seats: 2 aisle, 2 any · $412.24 · Non-refundable
2027-10-05 · hotel H-OKA-41 Naha Mansion Chatan (Naha) · 2027-10-05 to 2027-10-09, 4 night(s) · standard double for 2 $442.00; standard double for 2 $442.00 · $884.00 · Free cancellation
2027-10-06 · 11:30–14:30 · attraction A-OKA-29 Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet (Naha) · time slot · $6.80 for the group · cancellation fee 20% of the price
2027-10-07 · 11:30–14:30 · attraction A-OKA-81 Yachiyo Rose Garden (Naha) · time slot · $7.24 for the group · cancellation fee 20% of the price
2027-10-08 · 12:00–15:00 · attraction A-OKA-136 Shuri Outer Market Experience (Naha) · time slot · $5.60 for the group · cancellation fee 20% of the price
2027-10-09 · flight TO 1844 · Naha 19:25 → Shanghai 20:36 · seats: 2 aisle, 2 any · $505.40 · Free cancellation
Prices are the search prices for these dates. Nothing is booked: a booking can still fail or come back at another price.
[This call took 5 min. Time now: 2027-08-02 10:09:55]
```

</details>

**4. `plan_trip`**(group="D", constraints=[{"field": "car", "operator": "needs a car in", "value": "Osaka"}, {"field": "car", "operator": "type is", "value": "Sedan", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Remote shoots", "city": "Osaka"}, {"field": "car services", "operator": "must have", "value": "Chauffeured car", "city": "Osaka"}, {"field": "attraction rating", "operator": "at least", "value": 4, "city": "Osaka"}, {"field": "attraction facilities", "operator": "must have", "value": "High-speed Wi-Fi", "city": "Osaka"}, {"field": "attraction facilities", "operator": "must have", "value": "Self-guided tours", "city": "Osaka"}, {"field": "attraction types", "operator": "none of", "value": "Theme Park/Amusement Park"}, {"field": "attraction types", "operator": "none of", "value": "Museum/Art Gallery", "city": "Osaka"}, {"field": "attraction types", "operator": "at least one of", "value": "Nature/Scenery/Park", "city": "Osaka"}, {"field": "specific attractions", "operator": "must visit", "value": "A-KIX-39"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-105"}, {"field": "specific attractions", "operator": "won't visit", "value": "A-KIX-60"}, {"field": "hotel amenities", "operator": "must have", "value": "Meeting rooms", "city": "Osaka"}, {"field": "hotel stars", "operator": "at least", "value": 2.5, "city": "Osaka"}, {"field": "dates", "operator": "starts on or after", "value": "2027-10-06"}, {"field": "dates", "operator": "back by", "value": "2027-10-11"}, {"field": "cities", "operator": "must include", "value": "Osaka"}, {"field": "pace", "operator": "relaxed"}, {"field": "budget", "operator": "at most", "value": 400}, {"field": "room", "operator": "twin", "value": 2}, {"field": "room", "operator": "twin", "value": 2}, {"field": "flight times", "operator": "not before", "value": "12:30", "leg": "Osaka→Seoul"}], include=[{"kind": "flight", "id": "XK 4280", "date": "2027-10-07", "price": 97.08}, {"kind": "flight", "id": "EY 8550", "date": "2027-10-11", "price": 213.76}, {"kind": "hotel", "id": "H-KIX-140", "check_in": "2027-10-07", "check_out": "2027-10-11", "rooms": [{"room_type": "standard twin", "guests": 2}, {"room_type": "standard twin", "guests": 2}], "price": 648.14}], exclude=[{"kind": "car", "id": "C-KIX-8", "dates": ["2027-10-07", "2027-10-08", "2027-10-09", "2027-10-10", "2027-10-11"]}]) → **NO_PLAN** · 0.03s

```text
No plan meets all of these requirements together (with the items included and excluded). Nothing is booked.
[This call took 5 min. Time now: 2027-08-02 10:09:55]
```

**5. `book_hotel`**(group="E", hotel_id="H-FUK-153", check_in="2027-10-06", check_out="2027-10-09", rooms=[{"room_type": "standard double", "guests": ["Jonas", "Leo"]}, {"room_type": "single", "guests": ["Tess"]}, {"room_type": "single", "guests": ["Zoe"]}]) → **BOOKED** · B-0011 · group E · Canal Garden Nishi (H-FUK-153) 2027-10-06 to 2027-10-09, 3 room(s) · $666.26 · 0.00s

```text
Booked. Booking ID: B-0011 (group E)
Canal Garden Nishi (H-FUK-153), 2027-10-06 to 2027-10-09 (3 night(s))
standard double: Jonas, Leo · $266.50
single: Tess · $199.88
single: Zoe · $199.88
Price: $666.26
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:12:55]
```

**6. `book_hotel`**(group="F", hotel_id="H-OKA-74", check_in="2027-10-04", check_out="2027-10-08", rooms=[{"room_type": "standard double", "guests": ["Clara", "Max"]}, {"room_type": "standard double", "guests": ["Aiko", "Carlos"]}]) → **BOOKED** · B-0012 · group F · Kokusai West Coast Loft Center Route 330 (H-OKA-74) 2027-10-04 to 2027-10-08, 2 room(s) · $704.00 · 0.00s

```text
Booked. Booking ID: B-0012 (group F)
Kokusai West Coast Loft Center Route 330 (H-OKA-74), 2027-10-04 to 2027-10-08 (4 night(s))
standard double: Clara, Max · $352.00
standard double: Aiko, Carlos · $352.00
Price: $704.00
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:15:55]
```

**7. `book_hotel`**(group="G", hotel_id="H-KIX-178", check_in="2027-10-08", check_out="2027-10-11", rooms=[{"room_type": "single", "guests": ["Dmitri"]}, {"room_type": "single", "guests": ["Laura"]}, {"room_type": "single", "guests": ["Sofia"]}, {"room_type": "single", "guests": ["Noor"]}]) → **BOOKED** · B-0013 · group G · Umeda Palace Nishi (H-KIX-178) 2027-10-08 to 2027-10-11, 4 room(s) · $672.00 · 0.00s

<details><summary>Result (9 lines, 370 characters)</summary>

```text
Booked. Booking ID: B-0013 (group G)
Umeda Palace Nishi (H-KIX-178), 2027-10-08 to 2027-10-11 (3 night(s))
single: Dmitri · $168.00
single: Laura · $168.00
single: Sofia · $168.00
single: Noor · $168.00
Price: $672.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 10:18:55]
```

</details>

**8. `book_hotel`**(group="J", hotel_id="H-KIX-178", check_in="2027-10-08", check_out="2027-10-11", rooms=[{"room_type": "standard double", "guests": ["Hiro", "Rina"]}, {"room_type": "standard double", "guests": ["Vik", "Xenia"]}]) → **BOOKED** · B-0014 · group J · Umeda Palace Nishi (H-KIX-178) 2027-10-08 to 2027-10-11, 2 room(s) · $448.00 · 0.00s

```text
Booked. Booking ID: B-0014 (group J)
Umeda Palace Nishi (H-KIX-178), 2027-10-08 to 2027-10-11 (3 night(s))
standard double: Hiro, Rina · $224.00
standard double: Vik, Xenia · $224.00
Price: $448.00
Cancellation fee: 10% of the price or the first night, whichever is cheaper, at most $100 per room
[This call took 3 min. Time now: 2027-08-02 10:21:55]
```

**9. `book_hotel`**(group="H", hotel_id="H-FUK-66", check_in="2027-10-07", check_out="2027-10-09", rooms=[{"room_type": "standard double", "guests": ["Bea", "Wanda"]}, {"room_type": "standard double", "guests": ["Soren", "Wen"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Sun Plaza Tenjin has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:24:55]
```

**10. `book_hotel`**(group="I", hotel_id="H-OKA-26", check_in="2027-10-06", check_out="2027-10-09", rooms=[{"room_type": "single", "guests": ["Nils"]}, {"room_type": "single", "guests": ["Tomas"]}, {"room_type": "single", "guests": ["Victor"]}, {"room_type": "single", "guests": ["Delia"]}]) → **BOOKED** · B-0015 · group I · Ashibina Pacific Oasis Square Sunabe (H-OKA-26) 2027-10-06 to 2027-10-09, 4 room(s) · $825.16 · 0.00s

<details><summary>Result (9 lines, 306 characters)</summary>

```text
Booked. Booking ID: B-0015 (group I)
Ashibina Pacific Oasis Square Sunabe (H-OKA-26), 2027-10-06 to 2027-10-09 (3 night(s))
single: Nils · $206.29
single: Tomas · $206.29
single: Victor · $206.29
single: Delia · $206.29
Price: $825.16
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:27:55]
```

</details>

**11. `book_hotel`**(group="K", hotel_id="H-FUK-126", check_in="2027-10-07", check_out="2027-10-09", rooms=[{"room_type": "single", "guests": ["Ravi"]}, {"room_type": "single", "guests": ["Oskar"]}, {"room_type": "single", "guests": ["Wim"]}, {"room_type": "single", "guests": ["Yara"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Bay Plaza Tenjin has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:30:55]
```

**12. `book_hotel`**(group="L", hotel_id="H-OKA-42", check_in="2027-10-07", check_out="2027-10-09", rooms=[{"room_type": "standard double", "guests": ["Chen", "Ugo"]}, {"room_type": "standard double", "guests": ["Tara", "Rhea"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Island Inn Itoman has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:33:55]
```

**13. `book_hotel`**(group="M", hotel_id="H-KIX-98", check_in="2027-10-07", check_out="2027-10-11", rooms=[{"room_type": "standard double", "guests": ["Farah", "Hana"]}, {"room_type": "standard double", "guests": ["Yusuf", "Idris"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Tennoji Residence Hommachi has no rooms left on the night of 2027-10-07.
[This call took 3 min. Time now: 2027-08-02 10:36:55]
```

**14. `book_hotel`**(group="N", hotel_id="H-FUK-64", check_in="2027-10-06", check_out="2027-10-09", rooms=[{"room_type": "standard double", "guests": ["Paolo", "Olga"]}, {"room_type": "standard double", "guests": ["Henrik", "Amara"]}]) → **UNAVAILABLE** · 0.00s

```text
Not booked: Central Inn Nakasu has no rooms left on the night of 2027-10-06.
[This call took 3 min. Time now: 2027-08-02 10:39:55]
```

**15. `book_hotel`**(group="O", hotel_id="H-OKA-135", check_in="2027-10-07", check_out="2027-10-09", rooms=[{"room_type": "single", "guests": ["Kenji"]}, {"room_type": "single", "guests": ["Ana"]}, {"room_type": "single", "guests": ["Daniel"]}, {"room_type": "single", "guests": ["Mei"]}]) → **BOOKED** · B-0016 · group O · Grand Court Mihama (H-OKA-135) 2027-10-07 to 2027-10-09, 4 room(s) · $493.32 · 0.00s

<details><summary>Result (9 lines, 286 characters)</summary>

```text
Booked. Booking ID: B-0016 (group O)
Grand Court Mihama (H-OKA-135), 2027-10-07 to 2027-10-09 (2 night(s))
single: Kenji · $123.33
single: Ana · $123.33
single: Daniel · $123.33
single: Mei · $123.33
Price: $493.32
Free cancellation
[This call took 3 min. Time now: 2027-08-02 10:42:55]
```

</details>

_Booked so far:_ A $481.64 · B $373.72 · C $917.64 · D $958.98 · E $666.26 · F $704.00 · G $672.00 · H $0.00 · I $825.16 · J $448.00 · K $0.00 · L $0.00 · M $0.00 · N $0.00 · O $493.32 (fees $0.00)

### Step 7 · 4:16 · agent +$0.0000 (? in, ? out, 0.0s) · total so far $6.9686

**Error:** RuntimeError: claude -p: You've hit your 5-hour limit · resets 3:40pm (Asia/Jerusalem)

## Error

**RuntimeError: claude -p: You've hit your 5-hour limit · resets 3:40pm (Asia/Jerusalem)**

```text
Traceback (most recent call last):
  File "C:\Users\Noga\Documents\BIU\Research\PHD\Benchmark\TravelBookingBench\src\run_episode.py", line 212, in run_episode
    out = agent.act()
  File "C:\Users\Noga\Documents\BIU\Research\PHD\Benchmark\TravelBookingBench\src\agent.py", line 33, in act
    out = self.llm.chat(self.messages, tools=self.tools)
  File "C:\Users\Noga\Documents\BIU\Research\PHD\Benchmark\TravelBookingBench\src\llm_costs.py", line 110, in chat
    out = self.llm.chat(messages, tools=tools)
  File "C:\Users\Noga\Documents\BIU\Research\PHD\Benchmark\TravelBookingBench\src\llm.py", line 205, in chat
    raise RuntimeError(f"claude -p: {d.get('result') or d.get('subtype')}")
RuntimeError: claude -p: You've hit your 5-hour limit · resets 3:40pm (Asia/Jerusalem)

```

_End: error._

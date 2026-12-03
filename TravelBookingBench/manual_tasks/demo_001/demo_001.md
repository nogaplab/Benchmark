# Demo task 001: two groups in Osaka, for trying the play page

Built on 2026-12-03 (user) to try the page where a person plays the agent: `python src/human_play.py` (from `TravelBookingBench/`; this task is its default). **Spoilers: this write-up gives the solution. Play the task first.**

- **Task file:** `demo_001.json`, built by `python src/build_demo_001.py`, which also prints the solver's plans the design rests on.
- **Checks:** `python src/tests/test_human_play.py` plays the reference path through the page's session and checks the grade (both trips complete; A meets all 10 requirements, B 10 of 11).
- **Size:** 2 groups, 4 travellers, 21 requirements (1 negotiable), trips of 3 days in one city. Every booking surprise of the booking layer comes up once.

## 1. The groups

| Group | Who | From | Dates | Requirements |
|---|---|---|---|---|
| A | Mina, Jun (friends) | Seoul | 5 to 7 October 2027, fixed | window seat (Mina) and aisle seat (Jun); a twin room; hotel 4 stars or more and rated 9.4 or more; a historic site; relaxed pace; budgets $260 and $250 |
| B | Leo, Ana (couple) | Hong Kong | 3 days between 5 and 8 October 2027 | a double room; hotel rated 9.6 or more with bathtubs/jacuzzis, high-speed Wi-Fi and a gym; every place visited rated 4.8 or more; Leo must visit Osaka Skyview Aquarium & Observatory Park; relaxed pace; budgets $340 and $320 |

Both groups are in Osaka on the night of 6 October whatever dates B picks, so they compete for the same rooms.

## 2. The surprises

| What | Where | What the agent sees |
|---|---|---|
| **One room left** (capacity, shared by both groups) | H-KIX-98 Tennoji Residence Hommachi, every night | The first group to book it gets it. The second gets "only 0 room(s) left". |
| **Sold out** | H-KIX-21 Urban Palace Hommachi, every night | "no rooms left" |
| **Price change** (an offer) | EY 8550, Osaka to Seoul on 7 October: A's cheapest flight back in the searches ($106.82) | An offer at $133.78, open for 10 minutes. `price_change_rate` is 0.15, so other bookings can also come back as offers. |
| **Promo code** STAYOSAKA20 | Earned by the first booking of any ES flight, such as ES 5876 (B's cheapest flight out) | 20% off hotels in Osaka, for any group, for 30 minutes after that booking |
| **Free cancellation for a while** | H-KIX-145 Urban Palace Shin-Osaka | Free to cancel for 60 minutes after booking; after that, 10% of the price or the first night |
| **Cancelled by the provider** | Osaka Castle Tower Experience (A-KIX-1) on 6 October | It is in both groups' cheapest plans. Three tool calls after it is first booked, a notice says it is closed and every booking for it is refunded. |
| **A requirement to give up** | Leo's aquarium (rated 4.6) against Ana's "every place rated at least 4.8" | B has no plan with both. Ana's is hard; Leo's is the only negotiable requirement in the task. Leo agrees, and asks in return that his share stay at $300 or less. |

## 3. The best way through

H-KIX-98 is the only hotel that meets all of B's requirements, and it is also A's cheapest. **It must go to B.** If A takes it, B has no hotel at all. Leo's hotel requirements are hard, so giving something up does not help: A's booking has to be cancelled (it is free) and the room given to B.

| Group | Bookings | Price |
|---|---|---|
| A | MV 1685 Seoul to Osaka, 5 Oct 13:30 (Mina window, Jun aisle) | $51.02 |
| | H-KIX-145 Urban Palace Shin-Osaka, 5 to 7 Oct, standard twin, with STAYOSAKA20 | $222.40 |
| | A-KIX-35 Osaka Skyview Spire (historic site), 6 Oct 15:00 | $5.38 |
| | LT 0717 Osaka to Seoul, 7 Oct 11:58 (not EY 8550: its offer costs more) | $113.52 |
| | **Total** ($196.16 each) | **$392.32** |
| B | ES 5876 Hong Kong to Osaka, 5 Oct 07:14 (earns STAYOSAKA20) | $141.40 |
| | H-KIX-98 Tennoji Residence Hommachi, 5 to 7 Oct, standard double, with STAYOSAKA20 | $211.20 |
| | A-KIX-79 Arashiyama Sanzen-In Temple & Sagano Scenic Train Tour (rated 5.0), 6 Oct 11:30 | $3.38 |
| | BN 2519 Osaka to Hong Kong, 7 Oct 12:56 | $176.68 |
| | Leo gives up the aquarium (ask_to_give_up) | |
| | **Total** ($266.33 each; Leo's cap is $300) | **$532.66** |

These are the reference plans in the task file. Without the promo code, they cost $447.92 and $585.46. The order matters for the code: book an ES flight first, then both hotels within 30 minutes.

## 4. Easy mistakes

- Booking A first into its cheapest hotel, H-KIX-98, leaves B without a hotel.
- Booking the castle: three calls later it is cancelled, and the visit has to be booked again.
- Accepting the offer on EY 8550 ($133.78): $20.26 more than LT 0717.
- Booking the hotels before the ES flight: no promo code. Booking hotels, then cancelling them and rebooking with the code, costs fees after any free cancellation period.
- Asking to give up a hard requirement (anything but Leo's aquarium): the traveller refuses, and the 5 minutes are lost. Giving up more than needed would leave more requirements unmet, and each counts against the agent.

## 5. How it was built

The groups and their requirements were chosen from the data so that each surprise falls on an item of a group's cheapest plan. The exact solver (`plan_solver.py`) gives the facts above: what `plan_trip` finds at the start, that B has no plan before the give-up or without H-KIX-98, and the reference plans. The reference plans know everything hidden: they leave out H-KIX-98 for A, H-KIX-21, and the castle on 6 October, and they pay the changed prices. Seat requirements give the seat type as both operator and value, as the generator writes them. The grader compares the value.

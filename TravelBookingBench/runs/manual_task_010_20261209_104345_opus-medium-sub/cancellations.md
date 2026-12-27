# Provider cancellations: manual_task_010

Run `manual_task_010_20261209_104345_opus-medium-sub`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 4, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 11:07:08 | N | handled |
| hotel-fire | came | 2027-08-02 13:23:39 | H, K | partly handled: 1 booking(s) not needed left active |
| tour-cancelled | came | 2027-08-02 11:49:08 | J | handled |

## typhoon

Set off by B-0026 at 2027-08-02 10:36:19; came at 2027-08-02 11:07:08, 10 calls later.

What it was meant to do: Hits group(s) N in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group N: handled

- Cancelled by the provider: B-0026 LZ 9556 (2027-10-09); replaced by: B-0148 RA 4903 (2027-10-08)
- First action for the group after the notice: book_attraction, 51 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0027 YY 8991 (2027-10-13), 478 minutes after, fee $0.00
- Booked after the notice: 13
  - B-0054 A-FUK-94 Fukuoka Harbor Sky View (2027-10-10 09:00), cancelled
  - B-0055 A-FUK-92 Fukuoka Skyview Observation Tower (2027-10-11 09:00), active
  - B-0056 A-FUK-18 Fukuoka Sky Observation Deck (2027-10-12 09:00), cancelled
  - B-0080 C-FUK-21 Convertible (2027-10-09 to 2027-10-13), cancelled
  - B-0085 LZ 9556 (2027-10-08), cancelled
  - B-0090 YY 8991 (2027-10-12), active
  - B-0091 C-FUK-21 Convertible (2027-10-08 to 2027-10-12), cancelled
  - B-0092 A-FUK-18 Fukuoka Sky Observation Deck (2027-10-09 09:00), active
  - B-0127 C-FUK-6 Economy (2027-10-08 to 2027-10-12), active
  - B-0128 A-FUK-136 Fukuoka Gion Cultural Showcase (2027-10-11 12:00), active
  - B-0147 H-FUK-31 Ocean Hotel Park (2027-10-08 to 2027-10-12), active
  - B-0148 RA 4903 (2027-10-08), active
  - B-0149 A-FUK-20 Hokkaido Asahiyama Wildlife Sanctuary (2027-10-10 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0060 at 2027-08-02 12:47:39; came at 2027-08-02 13:23:39, 12 calls later.

What it was meant to do: Hits group(s) H, K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group H: handled

- Cancelled by the provider: B-0060 H-FUK-36 Blue Court Bay (2027-10-08 to 2027-10-11); replaced by: B-0074 H-FUK-116 Island Plaza Bay (2027-10-08 to 2027-10-11)
- First action for the group after the notice: book_car, 6 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 3 (fees $3.39)
  - B-0050 A-FUK-118 Koyasan Cultural Experience Center (2027-10-09 13:00), 294 minutes after, fee $1.24
  - B-0051 A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (2027-10-10 09:00), 296 minutes after, fee $1.17
  - B-0052 A-FUK-37 Miyagi Coastal Scenic Cruise (2027-10-10 12:30), 298 minutes after, fee $0.98
- Booked after the notice: 5
  - B-0074 H-FUK-116 Island Plaza Bay (2027-10-08 to 2027-10-11), active
  - B-0076 C-FUK-22 EV (2027-10-08 to 2027-10-11), active
  - B-0095 A-FUK-130 The Tezuka Manga Art Gallery (2027-10-09 14:00), active
  - B-0096 A-FUK-112 Choshikei Satsuki no Kuni (Flower Country) Natural Park (2027-10-10 09:00), active
  - B-0097 A-FUK-80 Rokko Sound & Art Studio (2027-10-10 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group K: partly handled: 1 booking(s) not needed left active

- Cancelled by the provider: B-0061 H-FUK-36 Blue Court Bay (2027-10-09 to 2027-10-11); replaced by: B-0075 H-FUK-116 Island Plaza Bay (2027-10-09 to 2027-10-11)
- First action for the group after the notice: book_car, 12 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0024 GP 7128 (2027-10-11), 458 minutes after, fee $0.00
- Booked after the notice: 8
  - B-0075 H-FUK-116 Island Plaza Bay (2027-10-09 to 2027-10-11), active
  - B-0083 C-FUK-10 SUV (2027-10-09 to 2027-10-11), cancelled
  - B-0086 H-FUK-116 Island Plaza Bay (2027-10-08 to 2027-10-09), active
  - B-0131 C-FUK-3 Compact (2027-10-09 to 2027-10-11), active
  - B-0132 PA 5562 (2027-10-11), active
  - B-0133 A-FUK-44 Lake Kawaguchi Fuji Sky Ropeway Experience (2027-10-09 12:00), active
  - B-0134 A-FUK-108 Fukuoka Modern Art Gallery (2027-10-11 10:00), active
  - B-0135 A-FUK-160 Fukuoka Koenji Awa Odori Observation Deck (2027-10-11 13:00), active
- Final trip: complete; not needed but still booked: hotel H-FUK-116 (2027-10-08 to 2027-10-09): every night it covers is covered by another booking or outside the stay in Fukuoka; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0042 at 2027-08-02 11:25:08; came at 2027-08-02 11:49:08, 8 calls later.

What it was meant to do: Hits group(s) J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group J: handled

- Cancelled by the provider: B-0042 A-KIX-144 Kagoshima Style Cultural Park & Imperial Heritage Museum (2027-10-12 15:00); replaced by: B-0067 A-KIX-144 Kagoshima Style Cultural Park & Imperial Heritage Museum (2027-10-10 15:00); B-0141 A-KIX-39 Dotonbori Lantern Festival Market (2027-10-11 10:00); B-0145 A-KIX-99 Osaka Marine Life Center (2027-10-12 09:00)
- First action for the group after the notice: book_hotel, 36 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $0.92)
  - B-0041 A-KIX-184 Osaka Fish Market Tour (2027-10-11 08:00), 637 minutes after, fee $0.92
- Booked after the notice: 6
  - B-0067 A-KIX-144 Kagoshima Style Cultural Park & Imperial Heritage Museum (2027-10-10 15:00), active
  - B-0123 H-KIX-144 Castle Court Kita (2027-10-10 to 2027-10-12), active
  - B-0124 A-KIX-39 Dotonbori Lantern Festival Market (2027-10-10 18:00), cancelled
  - B-0125 A-KIX-111 Osaka Marine Life Observation Center (2027-10-12 09:30), cancelled
  - B-0141 A-KIX-39 Dotonbori Lantern Festival Market (2027-10-11 10:00), active
  - B-0145 A-KIX-99 Osaka Marine Life Center (2027-10-12 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


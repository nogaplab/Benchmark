# Provider cancellations: manual_task_008_new

Run `manual_task_008_new_20261210_231120_opus-medium-sub`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 14:03:07 | O | handled |
| hotel-fire | came | 2027-08-02 12:32:30 | I, L | handled |
| tour-cancelled | came | 2027-08-02 12:59:19 | K | handled |
| car-withdrawn | came | 2027-08-02 13:58:07 | N | handled |

## typhoon

Set off by B-0051 at 2027-08-02 13:55:07; came at 2027-08-02 14:03:07, 10 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0051 EZ 9864 (2027-10-07); replaced by: B-0132 EZ 9864 (2027-10-06)
- First action for the group after the notice: book_flight, 107 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 2 (fees $0.00)
  - B-0039 H-OKA-12 Blue Loft Urasoe (2027-10-07 to 2027-10-11), 460 minutes after, fee $0.00
  - B-0052 TO 1844 (2027-10-11), 462 minutes after, fee $0.00
- Booked after the notice: 10
  - B-0118 H-OKA-21 East Coast Retreat Chatan (2027-10-06 to 2027-10-10), active
  - B-0119 C-OKA-14 Minivan (2027-10-06 to 2027-10-10), active
  - B-0132 EZ 9864 (2027-10-06), active
  - B-0133 TO 1844 (2027-10-10), active
  - B-0134 A-OKA-48 Shimabara Castle and Kaimana School Complex (2027-10-07 11:00), active
  - B-0135 A-OKA-60 Hideyo Noguchi Memorial & Disease Discovery Center (2027-10-07 15:00), active
  - B-0136 A-OKA-136 Shuri Outer Market Experience (2027-10-08 09:00), active
  - B-0137 A-OKA-138 Naha Cultural Heritage Temple Pass (2027-10-08 15:00), active
  - B-0138 A-OKA-29 Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet (2027-10-09 08:30), active
  - B-0139 A-OKA-7 Naha Subterranean War Museum (2027-10-09 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0037 at 2027-08-02 12:05:40; came at 2027-08-02 12:32:30, 12 calls later.

What it was meant to do: Hits group(s) I, L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0038 H-OKA-79 Chatan Pacific Oasis Square Tomigusuku (2027-10-06 to 2027-10-09); replaced by: B-0054 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 86 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0054 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09), active
  - B-0064 EZ 9864 (2027-10-06), active
  - B-0065 TO 1844 (2027-10-09), active
  - B-0066 A-OKA-56 Naha Science & Innovation Center (2027-10-07 09:00), active
  - B-0067 A-OKA-75 Orizuru Skyview Observation Point (2027-10-08 09:00), active
  - B-0097 C-OKA-16 Luxury (2027-10-06 to 2027-10-09), active
  - B-0099 C-OKA-17 Luxury (2027-10-06 to 2027-10-09), cancelled
  - B-0101 C-OKA-22 EV (2027-10-06 to 2027-10-09), cancelled
  - B-0111 A-OKA-60 Hideyo Noguchi Memorial & Disease Discovery Center (2027-10-07 13:00), active
  - B-0112 A-OKA-105 Kakegawa Kachouen: Kakegawa Botanical and Aviary Park (2027-10-09 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group L: handled

- Cancelled by the provider: B-0037 H-OKA-79 Chatan Pacific Oasis Square Tomigusuku (2027-10-06 to 2027-10-09); replaced by: B-0055 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 86 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0055 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09), active
  - B-0068 XP 2044 (2027-10-06), active
  - B-0069 JQ 3800 (2027-10-09), cancelled
  - B-0070 A-OKA-116 DRUM TAO SUPER LIVE 2025 'THE WADAIKO' Experience (2027-10-07 10:00), active
  - B-0071 A-OKA-144 Perfect Naha Nature Tour with English Guide (2027-10-08 09:00), active
  - B-0096 C-OKA-5 Economy (2027-10-06 to 2027-10-09), cancelled
  - B-0102 C-OKA-8 Sedan (2027-10-06 to 2027-10-09), active
  - B-0113 UW 7194 (2027-10-09), active
  - B-0114 A-OKA-64 Naha Cultural Heritage Park (2027-10-07 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0042 at 2027-08-02 12:41:30; came at 2027-08-02 12:59:19, 8 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0042 A-FUK-54 Otaru Sky Lift Experience (2027-10-08 09:30); replaced by: B-0072 A-FUK-54 Otaru Sky Lift Experience (2027-10-09 09:30); B-0074 A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (2027-10-10 09:00); B-0140 A-FUK-134 Fukuoka Urban Explorer Pass (2027-10-08 09:00); B-0141 A-FUK-104 Fukuoka Baseball Experience Center (2027-10-08 12:00); B-0142 A-FUK-74 Kujukushima Ocean View Aquarium (2027-10-11 09:30)
- First action for the group after the notice: book_hotel, 35 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0072 A-FUK-54 Otaru Sky Lift Experience (2027-10-09 09:30), active
  - B-0073 A-FUK-37 Miyagi Coastal Scenic Cruise (2027-10-08 09:30), cancelled
  - B-0074 A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (2027-10-10 09:00), active
  - B-0140 A-FUK-134 Fukuoka Urban Explorer Pass (2027-10-08 09:00), active
  - B-0141 A-FUK-104 Fukuoka Baseball Experience Center (2027-10-08 12:00), active
  - B-0142 A-FUK-74 Kujukushima Ocean View Aquarium (2027-10-11 09:30), active
  - B-0149 H-FUK-99 Royal Hotel Canal City (2027-10-07 to 2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0049 at 2027-08-02 13:43:07; came at 2027-08-02 13:58:07, 6 calls later.

What it was meant to do: Hits group(s) N in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group N: handled

- Cancelled by the provider: B-0049 C-FUK-27 Wagon (2027-10-07 to 2027-10-11); replaced by: B-0053 C-FUK-25 Wagon (2027-10-07 to 2027-10-11)
- First action for the group after the notice: book_hotel, 25 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 4
  - B-0053 C-FUK-25 Wagon (2027-10-07 to 2027-10-11), active
  - B-0131 H-FUK-196 Hakata Hotel Nakasu (2027-10-07 to 2027-10-11), active
  - B-0143 A-FUK-63 Kurume Ropeway & Minami Cable Car: Combo Experience (2027-10-11 09:00), active
  - B-0144 A-FUK-62 Kurashiki Heritage Walk (2027-10-08 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


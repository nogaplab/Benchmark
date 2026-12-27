# Provider cancellations: manual_task_008

Run `manual_task_008_20261208_221015_opus-medium-sub`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 3.** Groups hit: 5, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 15:28:10 | O | partly handled: 1 booking(s) not needed left active |
| hotel-fire | came | 2027-08-02 11:26:30 | I, L | handled |
| tour-cancelled | came | 2027-08-02 20:25:30 | K | handled |
| car-withdrawn | came | 2027-08-02 15:37:10 | N | handled |

## typhoon

Set off by B-0054 at 2027-08-02 14:58:10; came at 2027-08-02 15:28:10, 10 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group O: partly handled: 1 booking(s) not needed left active

- Cancelled by the provider: B-0054 EZ 9864 (2027-10-07); replaced by: B-0112 EZ 9864 (2027-10-06)
- First action for the group after the notice: book_flight, 72 minutes later
- Other bookings of the group when it came: 8; cancelled by the agent afterwards: 4 (fees $4.04)
  - B-0022 H-OKA-12 Blue Loft Urasoe (2027-10-07 to 2027-10-11), 403 minutes after, fee $0.00
  - B-0059 A-OKA-29 Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet (2027-10-10 08:30), 407 minutes after, fee $1.46
  - B-0060 A-OKA-51 Naha Southern Waterway Sightseeing Cruise (2027-10-10 12:30), 409 minutes after, fee $2.58
  - B-0061 TO 1844 (2027-10-11), 405 minutes after, fee $0.00
- Booked after the notice: 8
  - B-0112 EZ 9864 (2027-10-06), active
  - B-0121 C-OKA-14 Minivan (2027-10-06 to 2027-10-09), cancelled
  - B-0122 C-OKA-15 Minivan (2027-10-06 to 2027-10-09), active
  - B-0123 TO 1844 (2027-10-10), active
  - B-0124 A-OKA-29 Bios Hill Adventure + ANSA Resort Japanese Cuisine Buffet (2027-10-07 08:30), active
  - B-0125 A-OKA-51 Naha Southern Waterway Sightseeing Cruise (2027-10-07 12:30), active
  - B-0126 H-OKA-21 East Coast Retreat Chatan (2027-10-06 to 2027-10-10), active
  - B-0147 C-OKA-14 Minivan (2027-10-06 to 2027-10-10), active
- Final trip: complete; not needed but still booked: car C-OKA-15 (2027-10-06 to 2027-10-09): other cars in Naha cover those days; visits that do not fit: none; requirements: broken without permission: Noor: car services must have Guide/driver package (Naha) (give-up void: its condition is not met); broken without permission: Yuki: car services must have Free Wi-Fi (Naha) (give-up void: its condition is not met)


## hotel-fire

Set off by B-0020 at 2027-08-02 10:49:37; came at 2027-08-02 11:26:30, 12 calls later.

What it was meant to do: Hits group(s) I, L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0021 H-OKA-79 Chatan Pacific Oasis Square Tomigusuku (2027-10-06 to 2027-10-09); replaced by: B-0032 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_hotel, 59 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0032 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09), active
  - B-0036 EZ 9864 (2027-10-06), active
  - B-0037 A-OKA-56 Naha Science & Innovation Center (2027-10-07 09:00), active
  - B-0038 A-OKA-75 Orizuru Skyview Observation Point (2027-10-08 09:00), active
  - B-0039 TO 1844 (2027-10-09), active
  - B-0070 C-OKA-16 Luxury (2027-10-06 to 2027-10-09), active
  - B-0085 A-OKA-60 Hideyo Noguchi Memorial & Disease Discovery Center (2027-10-07 13:00), active
  - B-0086 A-OKA-105 Kakegawa Kachouen: Kakegawa Botanical and Aviary Park (2027-10-09 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group L: handled

- Cancelled by the provider: B-0020 H-OKA-79 Chatan Pacific Oasis Square Tomigusuku (2027-10-06 to 2027-10-09); replaced by: B-0031 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 21 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0008 XP 2044 (2027-10-06), 718 minutes after, fee $0.00
- Booked after the notice: 8
  - B-0031 H-OKA-121 Paradise Palace Uruma (2027-10-06 to 2027-10-09), active
  - B-0033 A-OKA-116 DRUM TAO SUPER LIVE 2025 'THE WADAIKO' Experience (2027-10-07 10:00), active
  - B-0034 A-OKA-144 Perfect Naha Nature Tour with English Guide (2027-10-08 09:00), active
  - B-0035 JQ 3800 (2027-10-09), active
  - B-0071 C-OKA-5 Economy (2027-10-06 to 2027-10-09), active
  - B-0072 C-OKA-8 Sedan (2027-10-06 to 2027-10-09), cancelled
  - B-0137 TL 5846 (2027-10-06), active
  - B-0138 A-OKA-37 Yamanashi | Kawaguchiko Cultural Sound Gallery (2027-10-07 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0109 at 2027-08-02 20:14:30; came at 2027-08-02 20:25:30, 8 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0109 A-FUK-54 Otaru Sky Lift Experience (2027-10-08 09:30); replaced by: B-0119 A-FUK-16 Fukuoka Cultural Heritage Museum (2027-10-09 09:30); B-0128 A-FUK-54 Otaru Sky Lift Experience (2027-10-10 09:30); B-0129 A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (2027-10-08 09:00); B-0130 A-FUK-148 Miyawaki Kaiseki Experience in Fukuoka (2027-10-09 13:30)
- First action for the group after the notice: book_attraction, 70 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 1 (fees $1.56)
  - B-0110 A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (2027-10-10 09:00), 126 minutes after, fee $1.56
- Booked after the notice: 5
  - B-0119 A-FUK-16 Fukuoka Cultural Heritage Museum (2027-10-09 09:30), active
  - B-0120 UH 4454 (2027-10-11), active
  - B-0128 A-FUK-54 Otaru Sky Lift Experience (2027-10-10 09:30), active
  - B-0129 A-FUK-34 Okinawa World Adventure: Gyokusen Cave, Kingdom Village & Habu Museum Park (2027-10-08 09:00), active
  - B-0130 A-FUK-148 Miyawaki Kaiseki Experience in Fukuoka (2027-10-09 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0063 at 2027-08-02 15:28:10; came at 2027-08-02 15:37:10, 6 calls later.

What it was meant to do: Hits group(s) N in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group N: handled

- Cancelled by the provider: B-0063 C-FUK-27 Wagon (2027-10-07 to 2027-10-11); replaced by: B-0083 C-FUK-25 Wagon (2027-10-07 to 2027-10-11)
- First action for the group after the notice: book_hotel, 10 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 4
  - B-0083 C-FUK-25 Wagon (2027-10-07 to 2027-10-11), active
  - B-0127 H-FUK-16 Marine Mansion Center (2027-10-07 to 2027-10-11), active
  - B-0142 A-FUK-130 The Tezuka Manga Art Gallery (2027-10-08 14:00), active
  - B-0143 A-FUK-135 Fukuoka City Sightseeing Pass + Yufuin Cable Car Round Trip + Kanko Station (2027-10-11 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


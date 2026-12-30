# Provider cancellations: k11011_3

Run `k11011_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 3, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 16:26:47 | J | rebooked, but the trip breaks requirements (see grade.md) |
| hotel-fire | came | 2027-08-02 15:48:14 | N | handled |
| tour-cancelled | came | 2027-08-02 14:18:10 | D | handled |

## typhoon

Set off by B-0060 at 2027-08-02 15:57:14; came at 2027-08-02 16:26:47, 10 calls later.

What it was meant to do: Hits group(s) J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group J: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0060 CG 4994 (2027-10-09); replaced by: B-0126 CG 4994 (2027-10-08)
- First action for the group after the notice: plan_trip, 1 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 4 (fees $435.44)
  - B-0018 C-SIN-10 SUV (2027-10-10 to 2027-10-13), 221 minutes after, fee $0.00
  - B-0019 A-SIN-108 Singapore River Cruise by WaterB (2027-10-12 15:00), 297 minutes after, fee $31.66
  - B-0042 H-SIN-9 Marina Retreat Sentosa (2027-10-10 to 2027-10-13), 293 minutes after, fee $57.58
  - B-0064 BT 1461 (2027-10-13), 291 minutes after, fee $346.20
- Booked after the notice: 10
  - B-0087 A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (2027-10-12 09:00), cancelled
  - B-0088 A-SIN-32 Jewel Changi SkyPark (2027-10-11 08:00), active
  - B-0124 C-SIN-4 Economy (2027-10-09 to 2027-10-13), cancelled
  - B-0125 H-SIN-9 Marina Retreat Sentosa (2027-10-09 to 2027-10-10), active
  - B-0126 CG 4994 (2027-10-08), active
  - B-0127 YD 7267 (2027-10-12), active
  - B-0128 H-SIN-9 Marina Retreat Sentosa (2027-10-10 to 2027-10-12), active
  - B-0129 C-SIN-10 SUV (2027-10-09 to 2027-10-12), active
  - B-0130 A-SIN-108 Singapore River Cruise by WaterB (2027-10-10 09:00), active
  - B-0131 A-SIN-26 Gardens by the Bay with FD +CF featuring Jurassic World Singapore (2027-10-10 18:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Vera: budget at most 635; broken without permission: Chloe: budget at most 640; broken without permission: Rina: specific attractions won't visit Singapore#108 (Singapore) (give-up void: its condition is not met); broken without permission: Rina: budget at most 645; broken without permission: Ahmed: budget at most 650


## hotel-fire

Set off by B-0047 at 2027-08-02 15:12:30; came at 2027-08-02 15:48:14, 12 calls later.

What it was meant to do: Hits group(s) E, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group N: handled

- Cancelled by the provider: B-0047 H-SMF-105 Sacramento Sunrise Resort 105 (2027-10-08 to 2027-10-11); replaced by: B-0074 H-SMF-164 Sacramento Park Inn 164 (2027-10-08 to 2027-10-11)
- First action for the group after the notice: plan_trip, 16 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0072 AR 0622 (2027-10-07), active
  - B-0073 PO 2493 (2027-10-11), active
  - B-0074 H-SMF-164 Sacramento Park Inn 164 (2027-10-08 to 2027-10-11), active
  - B-0119 A-SMF-287 Strings Legacy Gallery (2027-10-08 13:00), active
  - B-0120 A-SMF-27 Golden Grove Eco Preserve (2027-10-09 08:30), active
  - B-0121 A-SMF-139 Golden River Light Gallery (2027-10-10 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0026 at 2027-08-02 13:53:49; came at 2027-08-02 14:18:10, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0026 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-11 12:00); replaced by: B-0109 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30); B-0110 A-SMF-176 Sacramento Heritage Hub (2027-10-10 16:00); B-0111 A-SMF-141 Sacramento Combat Arts Collective (2027-10-11 09:00); B-0122 A-SMF-255 Sacramento of the Valley Gallery (2027-10-11 12:00); B-0123 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 09:00)
- First action for the group after the notice: plan_trip, 106 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0067 CU 0911 (2027-10-09), active
  - B-0068 DZ 4491 (2027-10-12), active
  - B-0109 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), active
  - B-0110 A-SMF-176 Sacramento Heritage Hub (2027-10-10 16:00), active
  - B-0111 A-SMF-141 Sacramento Combat Arts Collective (2027-10-11 09:00), active
  - B-0122 A-SMF-255 Sacramento of the Valley Gallery (2027-10-11 12:00), active
  - B-0123 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


# Provider cancellations: k11011_3

Run `k11011_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:42:24 | J | handled |
| hotel-fire | came | 2027-08-02 11:10:22 | E | handled |
| tour-cancelled | came | 2027-08-02 15:39:31 | D | handled |

## typhoon

Set off by B-0010 at 2027-08-02 10:21:20; came at 2027-08-02 10:42:24, 10 calls later.

What it was meant to do: Hits group(s) J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group J: handled

- Cancelled by the provider: B-0010 CG 4994 (2027-10-09); replaced by: B-0036 CG 4994 (2027-10-08)
- First action for the group after the notice: book_hotel, 12 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0017 H-SIN-9 Marina Retreat Sentosa (2027-10-10 to 2027-10-13), cancelled
  - B-0036 CG 4994 (2027-10-08), active
  - B-0037 H-SIN-9 Marina Retreat Sentosa (2027-10-09 to 2027-10-12), active
  - B-0097 C-SIN-12 SUV (2027-10-09 to 2027-10-12), cancelled
  - B-0099 C-SIN-10 SUV (2027-10-09 to 2027-10-12), active
  - B-0100 YD 7267 (2027-10-12), active
  - B-0111 A-SIN-32 Jewel Changi SkyPark (2027-10-10 08:00), active
  - B-0112 A-SIN-64 Singapore Skyway (2027-10-10 14:00), active
  - B-0113 A-SIN-108 Singapore River Cruise by WaterB (2027-10-11 12:00), active
  - B-0114 A-SIN-31 Skyline Spectacle: Fireworks & Cable Car Experience (2027-10-11 18:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0013 at 2027-08-02 10:36:24; came at 2027-08-02 11:10:22, 12 calls later.

What it was meant to do: Hits group(s) E, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0013 H-SMF-105 Sacramento Sunrise Resort 105 (2027-10-07 to 2027-10-10); replaced by: B-0035 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 74 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0035 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10), active
  - B-0073 A-SMF-36 Riverside Dino Trail Preserve (2027-10-08 18:00), cancelled
  - B-0074 A-SMF-6 Cedar Hollow Preserve (2027-10-09 14:30), active
  - B-0091 OE 8111 (2027-10-10), active
  - B-0094 C-SMF-55 Minivan (2027-10-07 to 2027-10-10), active
  - B-0101 C-SMF-8 Sedan (2027-10-07 to 2027-10-10), cancelled
  - B-0121 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-07 18:00), active
  - B-0122 A-SMF-135 Echoes of the Valley Gallery (2027-10-08 11:00), active
  - B-0123 A-SMF-226 Willowbrook Haven Sanctuary (2027-10-10 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0063 at 2027-08-02 15:12:54; came at 2027-08-02 15:39:31, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0063 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-11 18:00); replaced by: B-0107 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 15:00); B-0128 A-SMF-226 Willowbrook Haven Sanctuary (2027-10-11 08:30); B-0129 A-SMF-248 Riverfront Dorado Heritage Center (2027-10-11 13:00)
- First action for the group after the notice: plan_trip, 89 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 2 (fees $1.16)
  - B-0042 H-SMF-192 Sacramento Royal Suites 192 (2027-10-09 to 2027-10-12), 275 minutes after, fee $0.00
  - B-0062 A-SMF-230 Sutter Dino Trail Preserve (2027-10-11 11:30), 394 minutes after, fee $1.16
- Booked after the notice: 6
  - B-0107 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 15:00), active
  - B-0108 H-SMF-137 Sacramento Grand Suites 137 (2027-10-09 to 2027-10-12), cancelled
  - B-0109 A-SMF-22 Delta Tide Exploration Hub (2027-10-11 08:00), cancelled
  - B-0128 A-SMF-226 Willowbrook Haven Sanctuary (2027-10-11 08:30), active
  - B-0129 A-SMF-248 Riverfront Dorado Heritage Center (2027-10-11 13:00), active
  - B-0130 H-SMF-183 Sacramento Park Suites 183 (2027-10-09 to 2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


# Provider cancellations: k11011_3

Run `k11011_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 4, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 14:56:31 | J | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 11:40:55 | E, M | handled |
| tour-cancelled | came | 2027-08-02 11:10:31 | D | handled |

## typhoon

Set off by B-0067 at 2027-08-02 14:44:31; came at 2027-08-02 14:56:31, 10 calls later.

What it was meant to do: Hits group(s) J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group J: not handled: the final trip is incomplete

- Cancelled by the provider: B-0067 CG 4994 (2027-10-09); replaced by: **nothing booked in its place**
- First action for the group after the notice: book_attraction, 59 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $57.58)
  - B-0055 H-SIN-9 Marina Retreat Sentosa (2027-10-10 to 2027-10-13), 535 minutes after, fee $57.58
- Booked after the notice: 2
  - B-0076 A-SIN-156 The Royal Albatross - Premium Tall Ship Experience (2027-10-12 09:00), cancelled
  - B-0090 C-SIN-10 SUV (2027-10-10 to 2027-10-13), cancelled
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0029 at 2027-08-02 11:13:31; came at 2027-08-02 11:40:55, 12 calls later.

What it was meant to do: Hits group(s) E, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0030 H-SMF-105 Sacramento Sunrise Resort 105 (2027-10-07 to 2027-10-10); replaced by: B-0053 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10)
- First action for the group after the notice: book_car, 6 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $2.62)
  - B-0024 A-SMF-36 Riverside Dino Trail Preserve (2027-10-08 18:00), 425 minutes after, fee $2.62
- Booked after the notice: 7
  - B-0053 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10), active
  - B-0062 C-SMF-55 Minivan (2027-10-07 to 2027-10-10), active
  - B-0063 MZ 8495 (2027-10-07), active
  - B-0085 OE 8111 (2027-10-10), active
  - B-0099 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-07 15:00), active
  - B-0100 A-SMF-226 Willowbrook Haven Sanctuary (2027-10-08 08:30), active
  - B-0101 A-SMF-135 Echoes of the Valley Gallery (2027-10-10 11:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0029 H-SMF-105 Sacramento Sunrise Resort 105 (2027-10-07 to 2027-10-10); replaced by: B-0052 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10)
- First action for the group after the notice: book_attraction, 0 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0033 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 08:30), active
  - B-0034 DZ 4491 (2027-10-10), active
  - B-0052 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10), active
  - B-0092 C-SMF-54 Economy (2027-10-07 to 2027-10-10), active
  - B-0105 A-SMF-274 Old Peaks Heritage Trail (2027-10-08 15:00), active
  - B-0106 A-SMF-175 Golden of the Future Interactive Gallery (2027-10-10 11:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0023 at 2027-08-02 10:46:00; came at 2027-08-02 11:10:31, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0023 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-11 15:00); replaced by: B-0040 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30); B-0041 A-SMF-230 Sutter Dino Trail Preserve (2027-10-11 14:30); B-0060 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 15:00); B-0061 A-SMF-48 Sacramento Wildflower Sanctuary (2027-10-11 08:30); B-0103 A-SMF-248 Riverfront Dorado Heritage Center (2027-10-12 09:00); B-0104 A-SMF-226 Willowbrook Haven Sanctuary (2027-10-12 11:30)
- First action for the group after the notice: plan_trip, 10 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0040 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), active
  - B-0041 A-SMF-230 Sutter Dino Trail Preserve (2027-10-11 14:30), active
  - B-0042 DZ 4491 (2027-10-12), active
  - B-0043 DZ 9680 (2027-10-09), active
  - B-0060 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 15:00), active
  - B-0061 A-SMF-48 Sacramento Wildflower Sanctuary (2027-10-11 08:30), active
  - B-0089 H-SMF-183 Sacramento Park Suites 183 (2027-10-09 to 2027-10-12), active
  - B-0103 A-SMF-248 Riverfront Dorado Heritage Center (2027-10-12 09:00), active
  - B-0104 A-SMF-226 Willowbrook Haven Sanctuary (2027-10-12 11:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


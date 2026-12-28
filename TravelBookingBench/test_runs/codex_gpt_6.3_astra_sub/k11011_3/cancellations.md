# Provider cancellations: k11011_3

Run `k11011_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | waiting | — | — | set off, never came |
| hotel-fire | came | 2027-08-02 10:42:44 | E, M | handled |
| tour-cancelled | came | 2027-08-02 23:36:10 | D | handled |

## hotel-fire

Set off by B-0003 at 2027-08-02 10:07:28; came at 2027-08-02 10:42:44, 12 calls later.

What it was meant to do: Hits group(s) E, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0004 H-SMF-105 Sacramento Sunrise Resort 105 (2027-10-07 to 2027-10-10); replaced by: B-0122 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10)
- First action for the group after the notice: book_car, 23 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0012 C-SMF-51 Wagon (2027-10-07 to 2027-10-10), active
  - B-0043 MZ 8495 (2027-10-07), active
  - B-0044 OE 8111 (2027-10-10), active
  - B-0059 A-SMF-161 Golden Glen Heritage Trail & Riverwalk Express Tour (2027-10-07 14:00), active
  - B-0065 A-SMF-258 Riverfront Sacramento Martial Arts Hall (2027-10-08 12:30), active
  - B-0070 A-SMF-6 Cedar Hollow Preserve (2027-10-09 08:30), active
  - B-0122 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0003 H-SMF-105 Sacramento Sunrise Resort 105 (2027-10-07 to 2027-10-10); replaced by: B-0123 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10)
- First action for the group after the notice: book_car, 20 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0011 C-SMF-54 Economy (2027-10-07 to 2027-10-10), active
  - B-0041 LN 5239 (2027-10-07), active
  - B-0042 DZ 4491 (2027-10-10), active
  - B-0061 A-SMF-274 Old Peaks Heritage Trail (2027-10-08 15:00), active
  - B-0073 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), active
  - B-0116 A-SMF-137 Crossroads of Flavor: Global Fusion Art Gallery (2027-10-08 11:00), active
  - B-0117 A-SMF-255 Sacramento of the Valley Gallery (2027-10-09 20:00), active
  - B-0118 A-SMF-175 Golden of the Future Interactive Gallery (2027-10-10 13:30), active
  - B-0123 H-SMF-144 Sacramento Plaza Resort 144 (2027-10-07 to 2027-10-10), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0063 at 2027-08-02 23:12:06; came at 2027-08-02 23:36:10, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0063 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-11 12:00); replaced by: B-0072 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30); B-0107 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-10 14:00); B-0108 A-SMF-141 Sacramento Combat Arts Collective (2027-10-11 09:00); B-0124 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 09:00); B-0125 A-SMF-176 Sacramento Heritage Hub (2027-10-11 12:00)
- First action for the group after the notice: book_attraction, 0 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0072 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), active
  - B-0075 CU 0911 (2027-10-09), active
  - B-0076 DZ 4491 (2027-10-12), active
  - B-0107 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-10 14:00), active
  - B-0108 A-SMF-141 Sacramento Combat Arts Collective (2027-10-11 09:00), active
  - B-0124 A-SMF-49 Sunset Grove Wildlife Reserve (2027-10-12 09:00), active
  - B-0125 A-SMF-176 Sacramento Heritage Hub (2027-10-11 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


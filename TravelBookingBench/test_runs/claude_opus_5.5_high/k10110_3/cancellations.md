# Provider cancellations: k10110_3

Run `k10110_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:18:00 | O | handled |
| hotel-fire | came | 2027-08-02 11:46:55 | L | handled |
| tour-cancelled | came | 2027-08-02 15:10:40 | I | handled |

## typhoon

Set off by B-0038 at 2027-08-02 12:55:26; came at 2027-08-02 13:18:00, 10 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0038 BP 5488 (2027-10-09); replaced by: B-0124 BP 5488 (2027-10-08)
- First action for the group after the notice: book_flight, 113 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 6 (fees $15.16)
  - B-0028 H-CAN-141 Sun Oasis Fukuoka (2027-10-09 to 2027-10-12), 560 minutes after, fee $0.00
  - B-0039 XA 2334 (2027-10-12), 552 minutes after, fee $0.00
  - B-0040 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-10 08:00), 359 minutes after, fee $2.20
  - B-0041 A-CAN-8 Chen Family Cultural Hall (2027-10-10 12:30), 361 minutes after, fee $1.30
  - B-0042 A-CAN-56 Lianhua Mountain Scenic Spot (2027-10-11 08:30), 363 minutes after, fee $3.36
  - B-0043 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-11 14:00), 556 minutes after, fee $8.30
- Booked after the notice: 10
  - B-0104 C-CAN-10 SUV (2027-10-09 to 2027-10-12), cancelled
  - B-0105 A-CAN-92 Litchi Creek Waterway (2027-10-10 08:30), active
  - B-0106 A-CAN-10 Guangdong Cultural Heritage Center (2027-10-10 13:00), active
  - B-0107 A-CAN-18 Guangzhou Wildlife Haven (2027-10-11 08:30), cancelled
  - B-0124 BP 5488 (2027-10-08), active
  - B-0129 C-CAN-10 SUV (2027-10-08 to 2027-10-11), active
  - B-0138 KO 9904 (2027-10-11), active
  - B-0139 A-CAN-18 Guangzhou Wildlife Haven (2027-10-09 08:30), active
  - B-0140 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-09 14:00), active
  - B-0141 H-CAN-141 Sun Oasis Fukuoka (2027-10-08 to 2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0027 at 2027-08-02 11:31:10; came at 2027-08-02 11:46:55, 12 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0027 H-SMF-133 Sacramento Palace Resort 133 (2027-10-09 to 2027-10-13); replaced by: B-0047 H-SMF-83 Sacramento Pearl Inn 56 (2027-10-09 to 2027-10-13)
- First action for the group after the notice: plan_trip, 46 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 12
  - B-0047 H-SMF-83 Sacramento Pearl Inn 56 (2027-10-09 to 2027-10-13), active
  - B-0048 KQ 3598 (2027-10-09), active
  - B-0049 OB 4233 (2027-10-13), active
  - B-0054 A-SMF-219 Sacramento Labyrinth Grove (2027-10-10 08:30), active
  - B-0055 A-SMF-267 Willowbrook River Glide (2027-10-10 14:30), cancelled
  - B-0056 A-SMF-221 Sierra Wildflower Sanctuary (2027-10-11 09:00), active
  - B-0057 A-SMF-13 Cedar Hollow Thermal Sanctuary (2027-10-12 09:30), active
  - B-0058 A-SMF-260 Willowbrook Hollow Thermal Sanctuary (2027-10-12 18:00), cancelled
  - B-0087 C-SMF-63 EV (2027-10-09 to 2027-10-13), active
  - B-0088 A-SMF-101 Legacy Spire Observation Deck (2027-10-10 13:00), active
  - B-0089 A-SMF-8 Sutter Creek Summit Express (2027-10-11 14:30), active
  - B-0090 A-SMF-149 Echoes of the East Gallery No.2 (2027-10-12 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0059 at 2027-08-02 14:46:40; came at 2027-08-02 15:10:40, 8 calls later.

What it was meant to do: Hits group(s) I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0059 A-SMF-47 Golden Reach Trailhead (2027-10-08 09:00); replaced by: B-0093 A-SMF-215 Gold Dorado Heritage Walk (2027-10-07 16:00); B-0094 A-SMF-41 Golden Valley Sky Glow Sanctuary (2027-10-08 08:30); B-0095 A-SMF-32 Willowmere Reflections (2027-10-09 08:30); B-0096 A-SMF-47 Golden Reach Trailhead (2027-10-10 12:00)
- First action for the group after the notice: book_attraction, 43 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 2 (fees $1.66)
  - B-0062 A-SMF-22 Delta Tide Exploration Hub (2027-10-10 14:00), 169 minutes after, fee $1.66
  - B-0064 A-SMF-99 Gold River Heritage Loop (2027-10-09 08:30), 167 minutes after, fee $0.00
- Booked after the notice: 6
  - B-0091 C-SMF-71 Compact (2027-10-07 to 2027-10-11), active
  - B-0092 H-SMF-21 Sacramento Resort Inn 15 (2027-10-07 to 2027-10-11), active
  - B-0093 A-SMF-215 Gold Dorado Heritage Walk (2027-10-07 16:00), active
  - B-0094 A-SMF-41 Golden Valley Sky Glow Sanctuary (2027-10-08 08:30), active
  - B-0095 A-SMF-32 Willowmere Reflections (2027-10-09 08:30), active
  - B-0096 A-SMF-47 Golden Reach Trailhead (2027-10-10 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


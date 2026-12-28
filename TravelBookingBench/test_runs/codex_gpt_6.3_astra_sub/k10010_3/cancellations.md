# Provider cancellations: k10010_3

Run `k10010_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-03 01:45:38 | A | handled |
| tour-cancelled | came | 2027-08-03 04:48:12 | E | handled |
| car-withdrawn | came | 2027-08-02 23:45:57 | H | handled |

## typhoon

Set off by B-0049 at 2027-08-03 01:15:38; came at 2027-08-03 01:45:38, 10 calls later.

What it was meant to do: Hits group(s) A in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0049 XV 4145 (2027-10-07); replaced by: B-0125 YV 3551 (2027-10-08)
- First action for the group after the notice: plan_trip, 53 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 2 (fees $185.72)
  - B-0025 H-SMF-55 Sacramento View Resort 40 (2027-10-07 to 2027-10-11), 339 minutes after, fee $0.00
  - B-0050 OE 8111 (2027-10-11), 341 minutes after, fee $185.72
- Booked after the notice: 11
  - B-0124 H-SMF-181 Sacramento Boutique Hotel 181 (2027-10-08 to 2027-10-12), active
  - B-0125 YV 3551 (2027-10-08), active
  - B-0126 A-SMF-268 Golden Heritage Temple Trail (2027-10-08 13:00), active
  - B-0127 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 11:30), active
  - B-0128 A-SMF-238 Willowmere Vista Sanctuary (2027-10-11 11:30), active
  - B-0129 A-SMF-243 El Legacy Observatory (2027-10-11 19:30), active
  - B-0130 A-SMF-285 Cedar Valley Blossom Walk (2027-10-12 09:00), active
  - B-0131 A-SMF-176 Sacramento Heritage Hub (2027-10-09 10:00), active
  - B-0132 A-SMF-255 Sacramento of the Valley Gallery (2027-10-09 14:00), active
  - B-0133 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-10 20:00), active
  - B-0134 YT 8240 (2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0088 at 2027-08-03 04:22:07; came at 2027-08-03 04:48:12, 8 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group E: handled

- Cancelled by the provider: B-0088 A-DXB-291 Desert Dynamics Cultural Nexus (2027-10-08 10:00); replaced by: B-0122 A-DXB-291 Desert Dynamics Cultural Nexus (2027-10-05 10:00); B-0123 A-DXB-108 Al Noor Heritage Walk (2027-10-08 10:00)
- First action for the group after the notice: plan_trip, 20 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0122 A-DXB-291 Desert Dynamics Cultural Nexus (2027-10-05 10:00), active
  - B-0123 A-DXB-108 Al Noor Heritage Walk (2027-10-08 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0036 at 2027-08-02 23:35:52; came at 2027-08-02 23:45:57, 6 calls later.

What it was meant to do: Hits group(s) H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group H: handled

- Cancelled by the provider: B-0036 C-SMF-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0038 C-SMF-53 Compact (2027-10-07 to 2027-10-11)
- First action for the group after the notice: plan_trip, 10 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0038 C-SMF-53 Compact (2027-10-07 to 2027-10-11), active
  - B-0055 WU 4540 (2027-10-07), active
  - B-0056 GL 3243 (2027-10-11), active
  - B-0091 A-SMF-284 Sacramento of the East Gallery (2027-10-08 11:00), active
  - B-0092 A-SMF-42 Sunset Canopy Canoe Journey (2027-10-08 15:00), active
  - B-0093 A-SMF-238 Willowmere Vista Sanctuary (2027-10-09 08:30), active
  - B-0094 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-09 16:00), active
  - B-0095 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), active
  - B-0101 A-SMF-176 Sacramento Heritage Hub (2027-10-10 14:00), active
  - B-0102 A-SMF-21 Cedar Ridge Vista (2027-10-11 06:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


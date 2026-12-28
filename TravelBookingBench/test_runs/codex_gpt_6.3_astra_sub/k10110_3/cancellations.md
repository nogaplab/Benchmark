# Provider cancellations: k10110_3

Run `k10110_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 21:04:04 | O | handled |
| hotel-fire | came | 2027-08-02 10:32:45 | L | handled |
| tour-cancelled | came | 2027-08-02 19:56:40 | I | handled |

## typhoon

Set off by B-0077 at 2027-08-02 20:29:44; came at 2027-08-02 21:04:04, 10 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0077 BP 5488 (2027-10-09); replaced by: B-0123 BP 5488 (2027-10-08)
- First action for the group after the notice: plan_trip, 8 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 3 (fees $0.00)
  - B-0011 C-CAN-10 SUV (2027-10-09 to 2027-10-12), 290 minutes after, fee $0.00
  - B-0078 XA 2334 (2027-10-12), 292 minutes after, fee $0.00
  - B-0080 H-CAN-141 Sun Oasis Fukuoka (2027-10-09 to 2027-10-12), 294 minutes after, fee $0.00
- Booked after the notice: 11
  - B-0116 A-CAN-10 Guangdong Cultural Heritage Center (2027-10-10 09:00), cancelled
  - B-0117 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-10 14:00), active
  - B-0118 A-CAN-18 Guangzhou Wildlife Haven (2027-10-11 08:30), cancelled
  - B-0119 A-CAN-92 Litchi Creek Waterway (2027-10-11 14:30), cancelled
  - B-0123 BP 5488 (2027-10-08), active
  - B-0124 C-CAN-20 Convertible (2027-10-08 to 2027-10-11), active
  - B-0125 H-CAN-141 Sun Oasis Fukuoka (2027-10-08 to 2027-10-11), active
  - B-0126 A-CAN-42 Lingnan Cultural Village (2027-10-09 10:30), active
  - B-0127 A-CAN-50 Yu Yin Mountain Villa (2027-10-09 14:30), active
  - B-0128 A-CAN-8 Chen Family Cultural Hall (2027-10-10 08:30), active
  - B-0129 KO 9904 (2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0003 at 2027-08-02 10:09:31; came at 2027-08-02 10:32:45, 12 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0003 H-SMF-133 Sacramento Palace Resort 133 (2027-10-09 to 2027-10-13); replaced by: B-0121 H-SMF-83 Sacramento Pearl Inn 56 (2027-10-09 to 2027-10-13)
- First action for the group after the notice: book_car, 42 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0009 C-SMF-2 Compact (2027-10-09 to 2027-10-13), active
  - B-0057 A-SMF-161 Golden Glen Heritage Trail & Riverwalk Express Tour (2027-10-11 08:00), active
  - B-0059 A-SMF-4 Sutter Creek Nature Trail (2027-10-11 14:00), active
  - B-0067 A-SMF-113 Golden Gate Heritage Center (2027-10-12 12:00), active
  - B-0072 KQ 3598 (2027-10-09), active
  - B-0073 OB 4233 (2027-10-13), active
  - B-0109 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 11:30), active
  - B-0110 A-SMF-252 Legacy River Combat Theater (2027-10-10 16:30), active
  - B-0111 A-SMF-99 Gold River Heritage Loop (2027-10-12 16:30), active
  - B-0121 H-SMF-83 Sacramento Pearl Inn 56 (2027-10-09 to 2027-10-13), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0058 at 2027-08-02 19:32:40; came at 2027-08-02 19:56:40, 8 calls later.

What it was meant to do: Hits group(s) I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0058 A-SMF-47 Golden Reach Trailhead (2027-10-08 09:00); replaced by: B-0095 A-SMF-147 Echoes of the Valley Gallery No.2 (2027-10-07 16:00); B-0096 A-SMF-176 Sacramento Heritage Hub (2027-10-09 10:00); B-0097 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-09 14:00); B-0099 A-SMF-99 Gold River Heritage Loop (2027-10-10 16:30); B-0120 A-SMF-47 Golden Reach Trailhead (2027-10-10 09:00); B-0122 A-SMF-255 Sacramento of the Valley Gallery (2027-10-08 10:00)
- First action for the group after the notice: book_flight, 3 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0068 OB 4233 (2027-10-11), active
  - B-0095 A-SMF-147 Echoes of the Valley Gallery No.2 (2027-10-07 16:00), active
  - B-0096 A-SMF-176 Sacramento Heritage Hub (2027-10-09 10:00), active
  - B-0097 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-09 14:00), active
  - B-0098 A-SMF-255 Sacramento of the Valley Gallery (2027-10-10 12:00), cancelled
  - B-0099 A-SMF-99 Gold River Heritage Loop (2027-10-10 16:30), active
  - B-0120 A-SMF-47 Golden Reach Trailhead (2027-10-10 09:00), active
  - B-0122 A-SMF-255 Sacramento of the Valley Gallery (2027-10-08 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


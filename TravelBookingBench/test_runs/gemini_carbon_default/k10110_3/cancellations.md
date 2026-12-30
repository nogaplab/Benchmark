# Provider cancellations: k10110_3

Run `k10110_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:29:07 | O | handled |
| hotel-fire | came | 2027-08-02 12:49:29 | L | handled |
| tour-cancelled | came | 2027-08-02 14:35:54 | I | handled |

## typhoon

Set off by B-0015 at 2027-08-02 13:22:49; came at 2027-08-02 13:29:07, 10 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0015 BP 5488 (2027-10-09); replaced by: B-0123 BP 5488 (2027-10-08)
- First action for the group after the notice: plan_trip, 23 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 2 (fees $0.00)
  - B-0009 C-CAN-20 Convertible (2027-10-09 to 2027-10-12), 476 minutes after, fee $0.00
  - B-0010 H-CAN-141 Sun Oasis Fukuoka (2027-10-09 to 2027-10-12), 436 minutes after, fee $0.00
- Booked after the notice: 12
  - B-0067 XA 2334 (2027-10-12), cancelled
  - B-0085 A-CAN-8 Chen Family Cultural Hall (2027-10-10 08:30), active
  - B-0086 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-10 11:00), active
  - B-0087 A-CAN-42 Lingnan Cultural Village (2027-10-11 08:30), cancelled
  - B-0088 A-CAN-50 Yu Yin Mountain Villa (2027-10-11 12:30), cancelled
  - B-0122 H-CAN-141 Sun Oasis Fukuoka (2027-10-09 to 2027-10-12), cancelled
  - B-0123 BP 5488 (2027-10-08), active
  - B-0124 KO 9904 (2027-10-11), active
  - B-0125 H-CAN-141 Sun Oasis Fukuoka (2027-10-08 to 2027-10-11), active
  - B-0126 C-CAN-20 Convertible (2027-10-08 to 2027-10-11), active
  - B-0127 A-CAN-42 Lingnan Cultural Village (2027-10-09 08:30), active
  - B-0128 A-CAN-50 Yu Yin Mountain Villa (2027-10-09 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0008 at 2027-08-02 12:40:21; came at 2027-08-02 12:49:29, 12 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0008 H-SMF-133 Sacramento Palace Resort 133 (2027-10-09 to 2027-10-13); replaced by: B-0017 H-SMF-83 Sacramento Pearl Inn 56 (2027-10-09 to 2027-10-13)
- First action for the group after the notice: book_flight, 12 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0012 KQ 3598 (2027-10-09), active
  - B-0017 H-SMF-83 Sacramento Pearl Inn 56 (2027-10-09 to 2027-10-13), active
  - B-0023 A-SMF-161 Golden Glen Heritage Trail & Riverwalk Express Tour (2027-10-11 08:00), active
  - B-0024 A-SMF-4 Sutter Creek Nature Trail (2027-10-11 14:00), active
  - B-0052 OB 4233 (2027-10-13), active
  - B-0075 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), active
  - B-0076 A-SMF-252 Legacy River Combat Theater (2027-10-10 12:30), active
  - B-0077 A-SMF-99 Gold River Heritage Loop (2027-10-12 10:30), active
  - B-0078 A-SMF-113 Golden Gate Heritage Center (2027-10-12 16:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0025 at 2027-08-02 14:08:54; came at 2027-08-02 14:35:54, 8 calls later.

What it was meant to do: Hits group(s) I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0025 A-SMF-47 Golden Reach Trailhead (2027-10-08 09:00); replaced by: B-0105 A-SMF-47 Golden Reach Trailhead (2027-10-07 12:00); B-0106 A-SMF-147 Echoes of the Valley Gallery No.2 (2027-10-08 10:00); B-0107 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-09 10:00); B-0108 A-SMF-255 Sacramento of the Valley Gallery (2027-10-09 16:00); B-0109 A-SMF-176 Sacramento Heritage Hub (2027-10-10 10:00); B-0110 A-SMF-99 Gold River Heritage Loop (2027-10-10 12:30)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0056 AB 9900 (2027-10-07), active
  - B-0057 OB 4233 (2027-10-11), active
  - B-0105 A-SMF-47 Golden Reach Trailhead (2027-10-07 12:00), active
  - B-0106 A-SMF-147 Echoes of the Valley Gallery No.2 (2027-10-08 10:00), active
  - B-0107 A-SMF-140 Sacramento Dreamweaver Studio (2027-10-09 10:00), active
  - B-0108 A-SMF-255 Sacramento of the Valley Gallery (2027-10-09 16:00), active
  - B-0109 A-SMF-176 Sacramento Heritage Hub (2027-10-10 10:00), active
  - B-0110 A-SMF-99 Gold River Heritage Loop (2027-10-10 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


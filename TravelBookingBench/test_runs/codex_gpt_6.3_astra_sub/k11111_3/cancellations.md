# Provider cancellations: k11111_3

Run `k11111_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 11:20:56 | F | handled |
| hotel-fire | came | 2027-08-02 18:15:37 | B, M | handled |
| tour-cancelled | came | 2027-08-03 00:26:35 | A | handled |

## typhoon

Set off by B-0020 at 2027-08-02 11:03:49; came at 2027-08-02 11:20:56, 10 calls later.

What it was meant to do: Hits group(s) F in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 8 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0020 OF 6210 (2027-10-06); replaced by: B-0132 YM 6446 (2027-10-07)
- First action for the group after the notice: book_hotel, 0 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 2 (fees $6.23)
  - B-0010 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-07 09:00), 962 minutes after, fee $4.09
  - B-0011 A-BKK-206 Floral Paradise Bangkok (2027-10-08 08:30), 217 minutes after, fee $2.14
- Booked after the notice: 13
  - B-0025 H-BKK-94 Metro Plaza Sathorn (2027-10-06 to 2027-10-09), cancelled
  - B-0029 VL 2410 (2027-10-09), cancelled
  - B-0032 C-BKK-4 Economy (2027-10-06 to 2027-10-09), cancelled
  - B-0034 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-06 15:00), cancelled
  - B-0035 A-BKK-154 King Power MahaNakhon SkyDeck (2027-10-06 19:00), cancelled
  - B-0036 A-BKK-32 Baiyoke Sky Hotel Observation Deck with Dining Option (2027-10-08 10:00), active
  - B-0132 YM 6446 (2027-10-07), active
  - B-0133 IL 1691 (2027-10-10), active
  - B-0134 H-BKK-94 Metro Plaza Sathorn (2027-10-07 to 2027-10-10), active
  - B-0135 C-BKK-4 Economy (2027-10-07 to 2027-10-10), active
  - B-0136 A-BKK-154 King Power MahaNakhon SkyDeck (2027-10-07 19:00), active
  - B-0137 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-08 19:00), active
  - B-0138 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-09 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0053 at 2027-08-02 17:30:13; came at 2027-08-02 18:15:37, 12 calls later.

What it was meant to do: Hits group(s) B, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0053 H-DXB-152 Dubai View Resort 25 (2027-10-08 to 2027-10-10); replaced by: B-0131 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-08 to 2027-10-10)
- First action for the group after the notice: plan_trip, 21 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $17.87)
  - B-0048 PH 0465 (2027-10-07), 116 minutes after, fee $17.87
- Booked after the notice: 10
  - B-0058 C-DXB-46 Convertible (2027-10-08 to 2027-10-11), active
  - B-0059 EA 0118 (2027-10-08), active
  - B-0064 UX 9437 (2027-10-11), active
  - B-0069 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-10 to 2027-10-11), active
  - B-0070 A-DXB-98 Celestial Horizon Wheel (2027-10-08 15:00), active
  - B-0071 A-DXB-161 Desert Bloom Oasis (2027-10-09 08:30), active
  - B-0072 A-DXB-1 Desert Oasis Sanctuary (2027-10-10 08:30), active
  - B-0073 A-DXB-8 Dubai Desert Skyline Adventure Pass (2027-10-11 08:00), active
  - B-0074 A-DXB-28 Dubai Skyline Panorama (2027-10-11 11:30), active
  - B-0131 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-08 to 2027-10-10), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0054 H-DXB-152 Dubai View Resort 25 (2027-10-08 to 2027-10-11); replaced by: B-0130 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-08 to 2027-10-11)
- First action for the group after the notice: plan_trip, 21 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0056 C-DXB-30 Compact (2027-10-08 to 2027-10-11), active
  - B-0065 SL 4726 (2027-10-11), active
  - B-0087 A-DXB-1 Desert Oasis Sanctuary (2027-10-09 08:30), active
  - B-0088 A-DXB-14 Azure Vista Garden (2027-10-09 14:00), active
  - B-0089 A-DXB-96 Al Mina Heritage and Innovation Hub (2027-10-10 08:30), active
  - B-0090 A-DXB-20 Lagoon Mirage Park (2027-10-10 15:00), active
  - B-0130 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-08 to 2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0101 at 2027-08-03 00:02:34; came at 2027-08-03 00:26:35, 8 calls later.

What it was meant to do: Hits group(s) A in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0101 A-SMF-184 Sierra Cove (2027-10-07 08:00); replaced by: B-0114 A-SMF-184 Sierra Cove (2027-10-05 08:00); B-0122 A-SMF-178 Sacramento Vaults Art Collective (2027-10-06 15:00)
- First action for the group after the notice: book_attraction, 3 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0094 C-SMF-51 Wagon (2027-10-03 to 2027-10-06), 17 minutes after, fee $0.00
- Booked after the notice: 3
  - B-0114 A-SMF-184 Sierra Cove (2027-10-05 08:00), active
  - B-0117 OE 8111 (2027-10-07), active
  - B-0122 A-SMF-178 Sacramento Vaults Art Collective (2027-10-06 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


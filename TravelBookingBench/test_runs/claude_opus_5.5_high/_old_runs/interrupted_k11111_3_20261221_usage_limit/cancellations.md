# Provider cancellations: k11111_3

Run `k11111_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 3, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 09:59:56 | F | handled |
| hotel-fire | came | 2027-08-02 11:23:30 | B, M | handled |
| tour-cancelled | waiting | — | — | set off, never came |

## typhoon

Set off by B-0002 at 2027-08-02 09:28:49; came at 2027-08-02 09:59:56, 10 calls later.

What it was meant to do: Hits group(s) F in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 8 booking(s) that no longer fit.

### Group F: handled

- Cancelled by the provider: B-0002 OF 6210 (2027-10-06); replaced by: B-0160 YM 6446 (2027-10-07)
- First action for the group after the notice: book_attraction, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 18
  - B-0013 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-07 09:00), cancelled
  - B-0029 A-BKK-206 Floral Paradise Bangkok (2027-10-08 08:30), cancelled
  - B-0041 H-BKK-29 Diamond Boutique Chinatown (2027-10-06 to 2027-10-09), cancelled
  - B-0043 C-BKK-4 Economy (2027-10-06 to 2027-10-09), cancelled
  - B-0048 VL 2410 (2027-10-09), cancelled
  - B-0074 A-BKK-32 Baiyoke Sky Hotel Observation Deck with Dining Option (2027-10-07 12:00), cancelled
  - B-0075 A-BKK-154 King Power MahaNakhon SkyDeck (2027-10-09 10:00), cancelled
  - B-0097 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-06 15:00), cancelled
  - B-0117 A-BKK-23 Baiyoke Sky Lounge Bangkok (2027-10-09 15:00), active
  - B-0149 C-BKK-4 Economy (2027-10-07 to 2027-10-09), cancelled
  - B-0156 C-BKK-4 Economy (2027-10-07 to 2027-10-08), cancelled
  - B-0160 YM 6446 (2027-10-07), active
  - B-0163 H-BKK-29 Diamond Boutique Chinatown (2027-10-07 to 2027-10-10), active
  - B-0164 VL 2410 (2027-10-10), active
  - B-0165 C-BKK-4 Economy (2027-10-07 to 2027-10-10), active
  - B-0166 A-BKK-154 King Power MahaNakhon SkyDeck (2027-10-07 16:00), active
  - B-0167 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-08 09:00), active
  - B-0168 A-BKK-32 Baiyoke Sky Hotel Observation Deck with Dining Option (2027-10-08 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0020 at 2027-08-02 10:51:43; came at 2027-08-02 11:23:30, 12 calls later.

What it was meant to do: Hits group(s) B, M in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0021 H-DXB-152 Dubai View Resort 25 (2027-10-07 to 2027-10-10); replaced by: B-0040 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 40 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $19.09)
  - B-0023 DZ 8477 (2027-10-07), 732 minutes after, fee $19.09
- Booked after the notice: 11
  - B-0040 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10), active
  - B-0046 GA 6493 (2027-10-10), active
  - B-0057 A-DXB-28 Dubai Skyline Panorama (2027-10-08 08:30), active
  - B-0062 A-DXB-1 Desert Oasis Sanctuary (2027-10-09 11:30), active
  - B-0072 C-DXB-14 Minivan (2027-10-07 to 2027-10-10), cancelled
  - B-0095 C-DXB-15 Minivan (2027-10-07 to 2027-10-10), cancelled
  - B-0112 C-DXB-46 Convertible (2027-10-07 to 2027-10-10), cancelled
  - B-0139 EA 0118 (2027-10-07), active
  - B-0140 C-DXB-46 Convertible (2027-10-07 to 2027-10-10), active
  - B-0146 A-DXB-98 Celestial Horizon Wheel (2027-10-07 09:00), active
  - B-0147 A-DXB-8 Dubai Desert Skyline Adventure Pass (2027-10-07 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group M: handled

- Cancelled by the provider: B-0020 H-DXB-152 Dubai View Resort 25 (2027-10-07 to 2027-10-10); replaced by: B-0039 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 40 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0039 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-07 to 2027-10-10), active
  - B-0049 SL 4726 (2027-10-10), active
  - B-0064 A-DXB-18 Desert Bloom Sanctuary No.2 (2027-10-08 09:00), cancelled
  - B-0065 A-DXB-48 Desert Bloom Sanctuary No.3 (2027-10-08 15:00), cancelled
  - B-0066 A-DXB-1 Desert Oasis Sanctuary (2027-10-09 08:30), active
  - B-0067 A-DXB-14 Azure Vista Garden (2027-10-09 14:00), active
  - B-0073 C-DXB-31 Economy (2027-10-07 to 2027-10-10), active
  - B-0099 A-DXB-4 Desert Horizon Trail (2027-10-08 08:00), active
  - B-0100 A-DXB-295 Tideglass Discovery Center (2027-10-08 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


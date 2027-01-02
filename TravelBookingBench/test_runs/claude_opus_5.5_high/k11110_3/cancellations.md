# Provider cancellations: k11110_3

Run `k11110_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 4, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:50:34 | G, I | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 11:39:13 | B | handled |
| tour-cancelled | came | 2027-08-02 22:48:45 | C | handled |

## typhoon

Set off by B-0011 at 2027-08-02 10:20:34; came at 2027-08-02 10:50:34, 10 calls later.

What it was meant to do: Hits group(s) G, I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 10 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0011 EP 0140 (2027-10-09); replaced by: B-0060 EP 0140 (2027-10-08)
- First action for the group after the notice: book_car, 71 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0030 C-BKK-19 Convertible (2027-10-10 to 2027-10-13), cancelled
  - B-0053 C-BKK-4 Economy (2027-10-10 to 2027-10-13), cancelled
  - B-0060 EP 0140 (2027-10-08), active
  - B-0061 H-BKK-200 Ekkamai Metro Residences Silom Sathorn (2027-10-09 to 2027-10-12), active
  - B-0062 C-BKK-4 Economy (2027-10-09 to 2027-10-12), active
  - B-0075 A-BKK-30 Bangkok Royal Complex and Emerald Shrine Guided Tour (2027-10-10 10:30), active
  - B-0076 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-10 14:30), active
  - B-0077 A-BKK-75 Bangkok: Pink Ganesha & Wat Paknam Cultural Tour (2027-10-11 08:30), active
  - B-0078 PU 5400 (2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group I: not handled: the final trip is incomplete

- Cancelled by the provider: B-0012 EP 0140 (2027-10-09); replaced by: **nothing booked in its place**
- First action for the group after the notice: plan_trip, 5 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $27.05)
  - B-0008 A-BKK-32 Baiyoke Sky Hotel Observation Deck with Dining Option (2027-10-12 14:00), 836 minutes after, fee $27.05
- Booked after the notice: 6
  - B-0092 H-BKK-157 Sky Lodge Park (2027-10-09 to 2027-10-13), cancelled
  - B-0097 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-10 08:00), cancelled
  - B-0098 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-10 14:30), cancelled
  - B-0099 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-11 08:30), cancelled
  - B-0100 A-BKK-169 Ayutthaya Golden Horizon, Boat Tour, Iconic Viewpoint, Local Market (2027-10-11 14:30), cancelled
  - B-0101 A-BKK-236 Flexi Walking Temple Tour: Grand Palace, Wat Pho & Wat Arun (2027-10-12 08:30), cancelled
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0020 at 2027-08-02 11:03:13; came at 2027-08-02 11:39:13, 12 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0020 H-DXB-99 Al Seeb Garden Resort (2027-10-07 to 2027-10-11); replaced by: B-0083 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11)
- First action for the group after the notice: plan_trip, 8 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 12
  - B-0026 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11), cancelled
  - B-0032 PJ 5384 (2027-10-07), active
  - B-0033 MS 4841 (2027-10-11), active
  - B-0055 C-DXB-30 Compact (2027-10-07 to 2027-10-11), active
  - B-0066 A-DXB-179 Eternal Tides Coastal Path (2027-10-08 10:00), active
  - B-0067 A-DXB-253 Al Dhafra Heritage Walk (2027-10-08 15:00), active
  - B-0068 A-DXB-261 Emberstone Thermal Baths and Drum Circle (2027-10-09 09:00), active
  - B-0069 A-DXB-116 Al Maktoum Heritage Walk No.2 (2027-10-09 13:00), active
  - B-0070 A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (2027-10-10 08:30), active
  - B-0071 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-10 12:00), active
  - B-0072 A-DXB-254 Desert Heritage Combat Arena (2027-10-11 15:00), active
  - B-0083 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0128 at 2027-08-02 22:41:53; came at 2027-08-02 22:48:45, 8 calls later.

What it was meant to do: Hits group(s) C in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group C: handled

- Cancelled by the provider: B-0128 A-DXB-124 The Sands of Innovation Gallery (2027-10-11 09:00); replaced by: B-0139 A-DXB-124 The Sands of Innovation Gallery (2027-10-12 11:00); B-0140 A-DXB-261 Emberstone Thermal Baths and Drum Circle (2027-10-11 09:00)
- First action for the group after the notice: book_hotel, 3 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0126 RY 7350 (2027-10-11), 24 minutes after, fee $0.00
- Booked after the notice: 5
  - B-0129 H-DXB-12 Dubai Plaza Resort 8 (2027-10-09 to 2027-10-12), cancelled
  - B-0130 PC 9509 (2027-10-12), cancelled
  - B-0131 RY 7350 (2027-10-12), active
  - B-0139 A-DXB-124 The Sands of Innovation Gallery (2027-10-12 11:00), active
  - B-0140 A-DXB-261 Emberstone Thermal Baths and Drum Circle (2027-10-11 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


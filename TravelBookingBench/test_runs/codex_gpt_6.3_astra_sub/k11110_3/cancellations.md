# Provider cancellations: k11110_3

Run `k11110_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 4, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 12:55:53 | G, I | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 18:49:11 | B | handled |
| tour-cancelled | came | 2027-08-03 00:48:24 | C | handled |

## typhoon

Set off by B-0034 at 2027-08-02 12:23:47; came at 2027-08-02 12:55:53, 10 calls later.

What it was meant to do: Hits group(s) G, I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 10 booking(s) that no longer fit.

### Group G: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0034 EP 0140 (2027-10-09); replaced by: B-0079 DO 4382 (2027-10-08)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0043 EP 0140 (2027-10-08), cancelled
  - B-0044 PU 5400 (2027-10-12), active
  - B-0050 H-BKK-200 Ekkamai Metro Residences Silom Sathorn (2027-10-09 to 2027-10-12), cancelled
  - B-0079 DO 4382 (2027-10-08), active
  - B-0083 H-BKK-200 Ekkamai Metro Residences Silom Sathorn (2027-10-08 to 2027-10-12), active
  - B-0084 C-BKK-4 Economy (2027-10-08 to 2027-10-12), active
  - B-0111 A-BKK-75 Bangkok: Pink Ganesha & Wat Paknam Cultural Tour (2027-10-09 08:30), active
  - B-0112 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-09 11:30), active
  - B-0113 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-10 08:00), active
  - B-0114 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-10 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Yusuf: attraction facilities must have Group tours (Bangkok) (give-up void: its condition is not met)

### Group I: not handled: the final trip is incomplete

- Cancelled by the provider: B-0035 EP 0140 (2027-10-09); replaced by: **nothing booked in its place**
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 4 (fees $35.37)
  - B-0021 A-BKK-32 Baiyoke Sky Hotel Observation Deck with Dining Option (2027-10-12 14:00), 946 minutes after, fee $27.05
  - B-0026 A-BKK-210 Bangkok SkyView Walk (2027-10-11 12:00), 940 minutes after, fee $3.01
  - B-0028 A-BKK-60 Bangkok Saturday Lumpinee Muay Thai Legends Arena (2027-10-11 20:00), 942 minutes after, fee $2.86
  - B-0033 A-BKK-206 Floral Paradise Bangkok (2027-10-12 08:30), 944 minutes after, fee $2.45
- Booked after the notice: 1
  - B-0154 H-BKK-157 Sky Lodge Park (2027-10-09 to 2027-10-13), cancelled
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0070 at 2027-08-02 18:35:02; came at 2027-08-02 18:49:11, 12 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0070 H-DXB-99 Al Seeb Garden Resort (2027-10-07 to 2027-10-11); replaced by: B-0122 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11)
- First action for the group after the notice: plan_trip, 165 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0075 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11), cancelled
  - B-0089 A-DXB-179 Eternal Tides Coastal Path (2027-10-08 10:00), active
  - B-0090 A-DXB-253 Al Dhafra Heritage Walk (2027-10-08 15:00), active
  - B-0091 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-09 09:00), active
  - B-0092 A-DXB-116 Al Maktoum Heritage Walk No.2 (2027-10-09 13:00), active
  - B-0093 A-DXB-261 Emberstone Thermal Baths and Drum Circle (2027-10-10 11:00), active
  - B-0094 A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (2027-10-10 14:30), active
  - B-0095 A-DXB-254 Desert Heritage Combat Arena (2027-10-11 09:00), active
  - B-0122 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0097 at 2027-08-03 00:24:20; came at 2027-08-03 00:48:24, 8 calls later.

What it was meant to do: Hits group(s) C in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group C: handled

- Cancelled by the provider: B-0097 A-DXB-124 The Sands of Innovation Gallery (2027-10-11 15:00); replaced by: B-0143 A-DXB-124 The Sands of Innovation Gallery (2027-10-09 13:00); B-0144 A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (2027-10-11 09:00)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0082 H-DXB-173 Marina Bay Garden Resort (2027-10-09 to 2027-10-12), 63 minutes after, fee $0.00
- Booked after the notice: 3
  - B-0121 H-DXB-173 Marina Bay Garden Resort (2027-10-09 to 2027-10-12), active
  - B-0143 A-DXB-124 The Sands of Innovation Gallery (2027-10-09 13:00), active
  - B-0144 A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (2027-10-11 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


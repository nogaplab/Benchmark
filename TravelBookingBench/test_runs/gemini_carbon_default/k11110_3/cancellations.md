# Provider cancellations: k11110_3

Run `k11110_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 4, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:02:11 | G, I | rebooked, but the trip breaks requirements (see grade.md) |
| hotel-fire | came | 2027-08-02 14:59:17 | B | handled |
| tour-cancelled | came | 2027-08-02 20:30:25 | C | handled |

## typhoon

Set off by B-0002 at 2027-08-02 09:38:59; came at 2027-08-02 10:02:11, 10 calls later.

What it was meant to do: Hits group(s) G, I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 10 booking(s) that no longer fit.

### Group G: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0002 EP 0140 (2027-10-09); replaced by: B-0159 EP 0140 (2027-10-08)
- First action for the group after the notice: book_attraction, 7 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 19
  - B-0011 A-BKK-206 Floral Paradise Bangkok (2027-10-12 08:30), cancelled
  - B-0012 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-12 14:00), cancelled
  - B-0020 C-BKK-20 Convertible (2027-10-10 to 2027-10-13), cancelled
  - B-0030 H-BKK-200 Ekkamai Metro Residences Silom Sathorn (2027-10-10 to 2027-10-13), cancelled
  - B-0032 PU 5400 (2027-10-13), cancelled
  - B-0042 H-BKK-200 Ekkamai Metro Residences Silom Sathorn (2027-10-09 to 2027-10-13), cancelled
  - B-0044 C-BKK-20 Convertible (2027-10-09 to 2027-10-13), cancelled
  - B-0118 A-BKK-78 Rajadamnern Arena: Muay Thai Heritage Hub (2027-10-10 11:00), cancelled
  - B-0119 A-BKK-27 Erawan Cultural Hub Bangkok (2027-10-10 15:00), cancelled
  - B-0120 A-BKK-60 Bangkok Saturday Lumpinee Muay Thai Legends Arena (2027-10-11 10:00), cancelled
  - B-0150 DO 4382 (2027-10-08), cancelled
  - B-0151 MY 8445 (2027-10-12), cancelled
  - B-0159 EP 0140 (2027-10-08), active
  - B-0160 PU 5400 (2027-10-12), active
  - B-0161 H-BKK-200 Ekkamai Metro Residences Silom Sathorn (2027-10-09 to 2027-10-12), active
  - B-0162 C-BKK-4 Economy (2027-10-09 to 2027-10-12), active
  - B-0163 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-10 08:30), active
  - B-0164 A-BKK-30 Bangkok Royal Complex and Emerald Shrine Guided Tour (2027-10-10 14:30), active
  - B-0165 A-BKK-75 Bangkok: Pink Ganesha & Wat Paknam Cultural Tour (2027-10-11 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Boris: specific attractions won't visit Bangkok#30 (Bangkok) (give-up void: its condition is not met)

### Group I: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0003 EP 0140 (2027-10-09); replaced by: B-0153 FG 1072 (2027-10-08)
- First action for the group after the notice: book_attraction, 4 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 14
  - B-0010 A-BKK-206 Floral Paradise Bangkok (2027-10-12 08:30), cancelled
  - B-0015 EP 0140 (2027-10-08), cancelled
  - B-0028 MY 8445 (2027-10-12), cancelled
  - B-0080 A-BKK-169 Ayutthaya Golden Horizon, Boat Tour, Iconic Viewpoint, Local Market (2027-10-10 08:30), active
  - B-0083 A-BKK-236 Flexi Walking Temple Tour: Grand Palace, Wat Pho & Wat Arun (2027-10-11 08:30), active
  - B-0087 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-11 14:00), active
  - B-0088 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-10 14:30), active
  - B-0089 H-BKK-157 Sky Lodge Park (2027-10-09 to 2027-10-13), cancelled
  - B-0090 PU 5400 (2027-10-13), cancelled
  - B-0149 MY 8445 (2027-10-12), active
  - B-0152 H-BKK-157 Sky Lodge Park (2027-10-08 to 2027-10-12), active
  - B-0153 FG 1072 (2027-10-08), active
  - B-0157 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-09 08:30), active
  - B-0158 A-BKK-191 Bangkok 4D Luxury Hotel with Dinner Cruise (2027-10-09 18:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Xenia: budget at most 650; broken without permission: Pedro: budget at most 655; broken without permission: Nico: budget at most 660; broken without permission: Rina: budget at most 665


## hotel-fire

Set off by B-0038 at 2027-08-02 14:38:02; came at 2027-08-02 14:59:17, 12 calls later.

What it was meant to do: Hits group(s) B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0038 H-DXB-99 Al Seeb Garden Resort (2027-10-07 to 2027-10-11); replaced by: B-0127 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11)
- First action for the group after the notice: plan_trip, 26 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0050 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11), cancelled
  - B-0063 PJ 5384 (2027-10-07), active
  - B-0064 EV 9355 (2027-10-11), active
  - B-0121 A-DXB-254 Desert Heritage Combat Arena (2027-10-08 09:00), active
  - B-0122 A-DXB-125 Dhabi Contemporary Canvas (2027-10-08 13:00), active
  - B-0123 A-DXB-161 Desert Bloom Oasis (2027-10-09 08:30), active
  - B-0124 A-DXB-34 Dhabi Oasis Harmony Spa & Wellness Sanctuary (2027-10-09 12:30), active
  - B-0125 A-DXB-135 Sahara Canvas Walk (2027-10-10 11:00), active
  - B-0126 A-DXB-108 Al Noor Heritage Walk (2027-10-10 18:00), active
  - B-0127 H-DXB-121 Al Mina Bay Resort and Spa (2027-10-07 to 2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0111 at 2027-08-02 20:09:35; came at 2027-08-02 20:30:25, 8 calls later.

What it was meant to do: Hits group(s) C in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group C: handled

- Cancelled by the provider: B-0111 A-DXB-124 The Sands of Innovation Gallery (2027-10-11 15:00); replaced by: B-0147 A-DXB-124 The Sands of Innovation Gallery (2027-10-09 13:00); B-0148 A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (2027-10-11 09:00)
- First action for the group after the notice: book_attraction, 41 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0086 H-DXB-173 Marina Bay Garden Resort (2027-10-09 to 2027-10-12), 85 minutes after, fee $0.00
- Booked after the notice: 3
  - B-0135 H-DXB-173 Marina Bay Garden Resort (2027-10-09 to 2027-10-12), active
  - B-0147 A-DXB-124 The Sands of Innovation Gallery (2027-10-09 13:00), active
  - B-0148 A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (2027-10-11 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


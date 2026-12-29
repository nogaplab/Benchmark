# Provider cancellations: k10111_3

Run `k10111_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 09:52:02 | G | handled |
| hotel-fire | came | 2027-08-02 11:01:16 | A, B | handled |
| tour-cancelled | came | 2027-08-02 11:30:16 | D | handled |

## typhoon

Set off by B-0003 at 2027-08-02 09:31:25; came at 2027-08-02 09:52:02, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0003 LQ 7987 (2027-10-08); replaced by: B-0053 LQ 7987 (2027-10-07)
- First action for the group after the notice: plan_trip, 19 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0004 ZV 7744 (2027-10-11), 392 minutes after, fee $0.00
- Booked after the notice: 14
  - B-0019 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-09 to 2027-10-11), cancelled
  - B-0053 LQ 7987 (2027-10-07), active
  - B-0054 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-08 to 2027-10-10), active
  - B-0055 ZV 7744 (2027-10-10), active
  - B-0067 A-SLC-43 Snowflake Bloom Sanctuary (2027-10-08 13:00), active
  - B-0068 A-SLC-245 Verdant Flats Sunset Trail (2027-10-09 08:30), active
  - B-0069 A-SLC-287 Luminous of the West Gallery (2027-10-09 13:30), cancelled
  - B-0085 C-SLC-22 EV (2027-10-08 to 2027-10-10), cancelled
  - B-0104 C-SLC-24 EV (2027-10-08 to 2027-10-10), active
  - B-0123 A-SLC-92 Echo Canyon Heritage Preserve (2027-10-09 14:00), cancelled
  - B-0124 A-SLC-195 Echoes Valley Gallery (2027-10-10 09:30), active
  - B-0125 A-SLC-290 Lunar Valley Gallery (2027-10-10 13:00), cancelled
  - B-0132 A-SLC-290 Lunar Valley Gallery (2027-10-09 13:00), active
  - B-0133 A-SLC-92 Echo Canyon Heritage Preserve (2027-10-10 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0015 at 2027-08-02 10:36:37; came at 2027-08-02 11:01:16, 12 calls later.

What it was meant to do: Hits group(s) A, B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0015 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0029 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_attraction, 12 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0023 A-DXB-298 Neuroscapes Interactive Experience Center (2027-10-07 11:00), active
  - B-0029 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
  - B-0035 MS 4841 (2027-10-09), active
  - B-0040 A-DXB-108 Al Noor Heritage Walk (2027-10-08 10:00), active
  - B-0063 C-DXB-53 Wagon (2027-10-06 to 2027-10-09), active
  - B-0078 C-DXB-1 Compact (2027-10-06 to 2027-10-09), cancelled
  - B-0098 A-DXB-113 Al Mina Heritage Quarter (2027-10-09 08:30), active
  - B-0099 A-DXB-158 Al Maktoum Nature Loop Express + Al Rahma Summit Sky Lift + Al Wadi Botanical Gardens Pass (2027-10-09 12:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group B: handled

- Cancelled by the provider: B-0016 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0030 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_attraction, 6 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0021 A-DXB-21 Sunset Ridge (2027-10-07 14:30), active
  - B-0027 A-DXB-161 Desert Bloom Oasis (2027-10-08 08:30), cancelled
  - B-0030 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
  - B-0036 UD 9316 (2027-10-09), active
  - B-0042 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-07 09:00), cancelled
  - B-0043 A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (2027-10-08 14:30), active
  - B-0064 C-DXB-21 Convertible (2027-10-06 to 2027-10-09), active
  - B-0100 A-DXB-17 Emirates Green Haven (2027-10-07 09:00), active
  - B-0101 A-DXB-129 Dubai Modern Vision Gallery (2027-10-08 10:00), active
  - B-0102 A-DXB-37 Skyline Vista Lounge (2027-10-09 09:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0022 at 2027-08-02 11:13:16; came at 2027-08-02 11:30:16, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0022 A-DXB-152 Al Maha Wildscape Trail (2027-10-08 14:30); replaced by: B-0032 A-DXB-152 Al Maha Wildscape Trail (2027-10-07 14:30); B-0041 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 12:00); B-0155 A-DXB-141 Desert Combat Artistry Center (2027-10-09 13:00)
- First action for the group after the notice: plan_trip, 5 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0032 A-DXB-152 Al Maha Wildscape Trail (2027-10-07 14:30), active
  - B-0039 C-DXB-21 Convertible (2027-10-06 to 2027-10-09), cancelled
  - B-0041 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 12:00), active
  - B-0086 H-DXB-67 Dubai Skyline Ocean Resort (2027-10-06 to 2027-10-09), cancelled
  - B-0134 H-DXB-162 Serenity Bay Resort and Garden (2027-10-06 to 2027-10-09), active
  - B-0147 H-DXB-80 Al Marqas Oasis Resort (2027-10-06 to 2027-10-09), cancelled
  - B-0148 C-DXB-32 Economy (2027-10-06 to 2027-10-09), cancelled
  - B-0154 C-DXB-32 Economy (2027-10-07 to 2027-10-09), active
  - B-0155 A-DXB-141 Desert Combat Artistry Center (2027-10-09 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


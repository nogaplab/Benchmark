# Provider cancellations: k10111_3

Run `k10111_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 4, handled: 3. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:39:20 | G | rebooked, but the trip breaks requirements (see grade.md) |
| hotel-fire | came | 2027-08-02 10:06:08 | A, B | handled |
| tour-cancelled | came | 2027-08-02 16:51:24 | D | handled |

## typhoon

Set off by B-0010 at 2027-08-02 10:09:08; came at 2027-08-02 10:39:20, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group G: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0010 LQ 7987 (2027-10-08); replaced by: B-0140 LQ 7987 (2027-10-07)
- First action for the group after the notice: book_hotel, 0 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 22
  - B-0017 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-09 to 2027-10-11), cancelled
  - B-0018 A-SLC-43 Snowflake Bloom Sanctuary (2027-10-11 10:00), cancelled
  - B-0019 A-SLC-245 Verdant Flats Sunset Trail (2027-10-10 08:30), cancelled
  - B-0020 A-SLC-287 Luminous of the West Gallery (2027-10-10 13:30), cancelled
  - B-0021 ZV 7744 (2027-10-11), cancelled
  - B-0100 C-SLC-6 Economy (2027-10-08 to 2027-10-11), cancelled
  - B-0101 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-08 to 2027-10-11), cancelled
  - B-0102 A-SLC-15 Utah Green Haven (2027-10-08 11:30), cancelled
  - B-0103 A-SLC-269 Utah of Strings Gallery (2027-10-09 09:30), cancelled
  - B-0104 A-SLC-138 Echoes of the West Artisan Hub (2027-10-09 13:30), cancelled
  - B-0105 A-SLC-270 Echoes Lake Combat Arts Legacy (2027-10-11 15:00), cancelled
  - B-0128 A-SLC-15 Utah Green Haven (2027-10-09 08:30), cancelled
  - B-0134 FB 6675 (2027-10-07), cancelled
  - B-0138 C-SLC-24 EV (2027-10-08 to 2027-10-10), active
  - B-0139 ZV 7744 (2027-10-10), active
  - B-0140 LQ 7987 (2027-10-07), active
  - B-0141 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-08 to 2027-10-10), active
  - B-0142 A-SLC-43 Snowflake Bloom Sanctuary (2027-10-08 10:00), active
  - B-0143 A-SLC-290 Lunar Valley Gallery (2027-10-08 15:00), active
  - B-0144 A-SLC-92 Echo Canyon Heritage Preserve (2027-10-08 20:00), active
  - B-0145 A-SLC-245 Verdant Flats Sunset Trail (2027-10-09 08:30), active
  - B-0146 A-SLC-195 Echoes Valley Gallery (2027-10-09 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Victor: budget at most 325; broken without permission: Bea: budget at most 330; broken without permission: Vera: budget at most 335


## hotel-fire

Set off by B-0003 at 2027-08-02 09:38:26; came at 2027-08-02 10:06:08, 12 calls later.

What it was meant to do: Hits group(s) A, B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0003 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0024 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 28 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0024 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
  - B-0033 C-DXB-53 Wagon (2027-10-06 to 2027-10-09), active
  - B-0034 ND 3363 (2027-10-06), active
  - B-0046 A-DXB-158 Al Maktoum Nature Loop Express + Al Rahma Summit Sky Lift + Al Wadi Botanical Gardens Pass (2027-10-07 09:30), active
  - B-0053 A-DXB-113 Al Mina Heritage Quarter (2027-10-08 08:30), active
  - B-0054 A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (2027-10-09 15:00), active
  - B-0055 MS 4841 (2027-10-09), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group B: handled

- Cancelled by the provider: B-0004 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0025 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 28 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0025 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
  - B-0031 C-DXB-21 Convertible (2027-10-06 to 2027-10-09), cancelled
  - B-0035 C-DXB-22 EV (2027-10-06 to 2027-10-09), active
  - B-0036 EW 5593 (2027-10-06), active
  - B-0037 EL 6567 (2027-10-09), active
  - B-0058 A-DXB-250 Emirates Horizon Panorama (2027-10-07 06:00), active
  - B-0059 A-DXB-21 Sunset Ridge (2027-10-07 14:30), active
  - B-0060 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 09:00), active
  - B-0061 A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (2027-10-08 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0064 at 2027-08-02 16:27:24; came at 2027-08-02 16:51:24, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0064 A-DXB-152 Al Maha Wildscape Trail (2027-10-08 14:30); replaced by: B-0094 A-DXB-152 Al Maha Wildscape Trail (2027-10-09 14:30); B-0097 A-DXB-298 Neuroscapes Interactive Experience Center (2027-10-08 13:00)
- First action for the group after the notice: plan_trip, 11 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0039 H-DXB-162 Serenity Bay Resort and Garden (2027-10-06 to 2027-10-09), 19 minutes after, fee $0.00
- Booked after the notice: 3
  - B-0076 H-DXB-162 Serenity Bay Resort and Garden (2027-10-06 to 2027-10-09), active
  - B-0094 A-DXB-152 Al Maha Wildscape Trail (2027-10-09 14:30), active
  - B-0097 A-DXB-298 Neuroscapes Interactive Experience Center (2027-10-08 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


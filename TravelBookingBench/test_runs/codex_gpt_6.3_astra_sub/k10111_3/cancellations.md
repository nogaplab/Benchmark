# Provider cancellations: k10111_3

Run `k10111_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 3.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 12:51:41 | G | handled |
| hotel-fire | came | 2027-08-02 11:02:02 | A, B | handled |
| tour-cancelled | came | 2027-08-02 20:42:46 | D | handled |

## typhoon

Set off by B-0017 at 2027-08-02 12:34:26; came at 2027-08-02 12:51:41, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0017 LQ 7987 (2027-10-08); replaced by: B-0131 LQ 7987 (2027-10-07)
- First action for the group after the notice: plan_trip, 15 minutes later
- Other bookings of the group when it came: 3; cancelled by the agent afterwards: 3 (fees $48.38)
  - B-0006 A-SLC-43 Snowflake Bloom Sanctuary (2027-10-11 10:00), 1061 minutes after, fee $16.88
  - B-0013 ZV 7744 (2027-10-11), 1063 minutes after, fee $0.00
  - B-0016 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-09 to 2027-10-11), 1059 minutes after, fee $31.50
- Booked after the notice: 18
  - B-0024 C-SLC-24 EV (2027-10-09 to 2027-10-11), cancelled
  - B-0080 A-SLC-195 Echoes Valley Gallery (2027-10-10 11:30), cancelled
  - B-0081 A-SLC-92 Echo Canyon Heritage Preserve (2027-10-10 14:00), cancelled
  - B-0082 A-SLC-290 Lunar Valley Gallery (2027-10-11 15:00), cancelled
  - B-0126 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-08 to 2027-10-09), active
  - B-0127 C-SLC-6 Economy (2027-10-08 to 2027-10-11), cancelled
  - B-0128 A-SLC-138 Echoes of the West Artisan Hub (2027-10-09 13:30), cancelled
  - B-0129 A-SLC-7 Verdant Peak Culinary Escapes (2027-10-10 08:30), cancelled
  - B-0130 A-SLC-269 Utah of Strings Gallery (2027-10-10 13:30), cancelled
  - B-0131 LQ 7987 (2027-10-07), active
  - B-0132 ZV 7744 (2027-10-10), active
  - B-0133 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-09 to 2027-10-10), active
  - B-0134 C-SLC-24 EV (2027-10-08 to 2027-10-09), active
  - B-0135 A-SLC-43 Snowflake Bloom Sanctuary (2027-10-08 10:00), active
  - B-0136 A-SLC-290 Lunar Valley Gallery (2027-10-08 15:00), active
  - B-0137 A-SLC-92 Echo Canyon Heritage Preserve (2027-10-08 20:00), active
  - B-0138 A-SLC-245 Verdant Flats Sunset Trail (2027-10-09 08:30), active
  - B-0139 A-SLC-195 Echoes Valley Gallery (2027-10-09 13:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0008 at 2027-08-02 10:36:54; came at 2027-08-02 11:02:02, 12 calls later.

What it was meant to do: Hits group(s) A, B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0008 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0122 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_car, 92 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0021 C-DXB-53 Wagon (2027-10-06 to 2027-10-09), active
  - B-0047 A-DXB-158 Al Maktoum Nature Loop Express + Al Rahma Summit Sky Lift + Al Wadi Botanical Gardens Pass (2027-10-07 09:30), active
  - B-0048 A-DXB-113 Al Mina Heritage Quarter (2027-10-08 08:30), active
  - B-0057 ND 3363 (2027-10-06), active
  - B-0059 MS 4841 (2027-10-09), active
  - B-0114 A-DXB-278 Echoes of the Desert Gallery (Jebel Ali) (2027-10-09 15:00), active
  - B-0122 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group B: handled

- Cancelled by the provider: B-0009 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0123 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_car, 95 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0022 C-DXB-22 EV (2027-10-06 to 2027-10-09), active
  - B-0052 A-DXB-21 Sunset Ridge (2027-10-07 08:30), active
  - B-0053 A-DXB-250 Emirates Horizon Panorama (2027-10-07 14:00), active
  - B-0062 EW 5593 (2027-10-06), active
  - B-0063 EL 6567 (2027-10-09), active
  - B-0115 A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (2027-10-08 08:30), active
  - B-0116 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 12:00), active
  - B-0123 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0050 at 2027-08-02 20:18:33; came at 2027-08-02 20:42:46, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0050 A-DXB-152 Al Maha Wildscape Trail (2027-10-08 08:30); replaced by: B-0124 A-DXB-152 Al Maha Wildscape Trail (2027-10-07 08:30); B-0125 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 09:00)
- First action for the group after the notice: book_flight, 27 minutes later
- Other bookings of the group when it came: 4; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 5
  - B-0068 IZ 8111 (2027-10-06), active
  - B-0069 DO 7602 (2027-10-09), active
  - B-0117 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-07 09:00), cancelled
  - B-0124 A-DXB-152 Al Maha Wildscape Trail (2027-10-07 08:30), active
  - B-0125 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


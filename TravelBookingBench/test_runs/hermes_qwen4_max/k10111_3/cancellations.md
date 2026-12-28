# Provider cancellations: k10111_3

Run `k10111_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 1.** Groups hit: 3, handled: 1. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 18:26:16 | G | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 10:12:09 | B | handled |
| tour-cancelled | came | 2027-08-02 11:30:48 | D | rebooked, but the trip breaks requirements (see grade.md) |

## typhoon

Set off by B-0080 at 2027-08-02 17:56:16; came at 2027-08-02 18:26:16, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group G: not handled: the final trip is incomplete

- Cancelled by the provider: B-0080 LQ 7987 (2027-10-08); replaced by: B-0197 BW 9406 (2027-10-07)
- First action for the group after the notice: book_car, 60 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 1 (fees $2.77)
  - B-0083 A-SLC-287 Luminous of the West Gallery (2027-10-10 13:30), 975 minutes after, fee $2.77
- Booked after the notice: 7
  - B-0114 C-SLC-24 EV (2027-10-09 to 2027-10-11), active
  - B-0167 A-SLC-92 Echo Canyon Heritage Preserve (2027-10-10 16:00), active
  - B-0170 A-SLC-270 Echoes Lake Combat Arts Legacy (2027-10-10 19:00), active
  - B-0197 BW 9406 (2027-10-07), active
  - B-0198 H-SLC-77 Salt Lake Pearl Resort 48 (2027-10-07 to 2027-10-09), active
  - B-0199 A-SLC-195 Echoes Valley Gallery (2027-10-08 09:30), active
  - B-0205 A-SLC-290 Lunar Valley Gallery (2027-10-09 13:00), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0002 at 2027-08-02 09:33:09; came at 2027-08-02 10:12:09, 12 calls later.

What it was meant to do: Hits group(s) A, B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group B: handled

- Cancelled by the provider: B-0002 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0106 H-DXB-92 Dubai Suites Hotel 61 (2027-10-06 to 2027-10-09)
- First action for the group after the notice: plan_trip, 1 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 6 (fees $40.36)
  - B-0001 EW 5593 (2027-10-06), 636 minutes after, fee $33.59
  - B-0003 A-DXB-21 Sunset Ridge (2027-10-07 08:30), 642 minutes after, fee $5.58
  - B-0004 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-07 12:00), 644 minutes after, fee $0.00
  - B-0005 A-DXB-161 Desert Bloom Oasis (2027-10-08 08:30), 646 minutes after, fee $1.19
  - B-0006 A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (2027-10-08 14:30), 622 minutes after, fee $0.00
  - B-0007 RY 7350 (2027-10-09), 617 minutes after, fee $0.00
- Booked after the notice: 17
  - B-0031 H-DXB-92 Dubai Suites Hotel 61 (2027-10-06 to 2027-10-09), cancelled
  - B-0099 C-DXB-22 EV (2027-10-06 to 2027-10-09), cancelled
  - B-0103 EL 6567 (2027-10-09), cancelled
  - B-0104 A-DXB-250 Emirates Horizon Panorama (2027-10-08 12:00), cancelled
  - B-0105 EW 5593 (2027-10-06), active
  - B-0106 H-DXB-92 Dubai Suites Hotel 61 (2027-10-06 to 2027-10-09), active
  - B-0107 C-DXB-22 EV (2027-10-06 to 2027-10-09), cancelled
  - B-0108 A-DXB-21 Sunset Ridge (2027-10-07 08:30), active
  - B-0109 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-07 12:00), active
  - B-0110 A-DXB-176 Dhow Bay Night Voyage & Desert Sky Lantern Experience (2027-10-08 08:30), active
  - B-0111 A-DXB-250 Emirates Horizon Panorama (2027-10-08 12:00), cancelled
  - B-0112 EL 6567 (2027-10-09), active
  - B-0117 C-DXB-22 EV (2027-10-06 to 2027-10-08), cancelled
  - B-0145 A-DXB-17 Emirates Green Haven (2027-10-08 12:00), cancelled
  - B-0146 A-DXB-250 Emirates Horizon Panorama (2027-10-07 16:00), cancelled
  - B-0150 A-DXB-250 Emirates Horizon Panorama (2027-10-08 12:00), active
  - B-0151 C-DXB-22 EV (2027-10-07 to 2027-10-08), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0021 at 2027-08-02 11:09:29; came at 2027-08-02 11:30:48, 8 calls later.

What it was meant to do: Hits group(s) D in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0021 A-DXB-152 Al Maha Wildscape Trail (2027-10-08 14:30); replaced by: B-0193 A-DXB-152 Al Maha Wildscape Trail (2027-10-07 08:30); B-0194 A-DXB-199 Dubai Wildlife Haven (2027-10-08 08:30); B-0195 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 12:00); B-0212 A-DXB-12 Dubai Oasis Explorer (2027-10-07 14:30)
- First action for the group after the notice: book_hotel, 19 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 4 (fees $30.06)
  - B-0018 A-DXB-161 Desert Bloom Oasis (2027-10-07 08:30), 1354 minutes after, fee $1.20
  - B-0019 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-07 12:00), 53 minutes after, fee $0.00
  - B-0020 A-DXB-199 Dubai Wildlife Haven (2027-10-08 08:30), 1349 minutes after, fee $1.62
  - B-0022 SL 4726 (2027-10-09), 1342 minutes after, fee $27.24
- Booked after the notice: 11
  - B-0032 A-DXB-152 Al Maha Wildscape Trail (2027-10-07 14:30), cancelled
  - B-0033 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 12:00), cancelled
  - B-0152 H-DXB-29 Dubai Deluxe Suites 21 (2027-10-06 to 2027-10-09), active
  - B-0188 A-DXB-190 Dubai Coastal Seclusion Sail (2027-10-07 12:00), cancelled
  - B-0189 A-DXB-152 Al Maha Wildscape Trail (2027-10-09 08:30), cancelled
  - B-0192 DO 7602 (2027-10-09), cancelled
  - B-0193 A-DXB-152 Al Maha Wildscape Trail (2027-10-07 08:30), active
  - B-0194 A-DXB-199 Dubai Wildlife Haven (2027-10-08 08:30), active
  - B-0195 A-DXB-19 Al Maktoum Oasis Serenity Trail (2027-10-08 12:00), active
  - B-0208 SL 4726 (2027-10-09), active
  - B-0212 A-DXB-12 Dubai Oasis Explorer (2027-10-07 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Paolo: budget at most 455; broken without permission: Ines: hotel rating at least 8.5 (Dubai) (give-up void: its condition is not met); broken without permission: Ines: budget at most 460; broken without permission: Priya: budget at most 465; broken without permission: Rhea: budget at most 470


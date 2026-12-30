# Provider cancellations: k11000_3

Run `k11000_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 3; handled: 2.** Groups hit: 3, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 09:52:52 | E | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 17:07:08 | K | handled |
| tour-cancelled | came | 2027-08-02 18:43:50 | I | handled |

## typhoon

Set off by B-0001 at 2027-08-02 09:22:52; came at 2027-08-02 09:52:52, 10 calls later.

What it was meant to do: Hits group(s) E in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 6 booking(s) that no longer fit.

### Group E: not handled: the final trip is incomplete

- Cancelled by the provider: B-0001 ZC 3821 (2027-10-06); replaced by: **nothing booked in its place**
- First action for the group after the notice: plan_trip, 11 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 5 (fees $24.86)
  - B-0003 C-CAN-4 Economy (2027-10-06 to 2027-10-09), 785 minutes after, fee $0.00
  - B-0004 A-CAN-25 South China National Botanical Garden (2027-10-07 08:30), 789 minutes after, fee $2.55
  - B-0005 A-CAN-8 Chen Family Cultural Hall (2027-10-07 12:30), 378 minutes after, fee $1.10
  - B-0006 A-CAN-57 Hai Zhu Wetland Nature Reserve (2027-10-08 08:00), 787 minutes after, fee $20.39
  - B-0007 A-CAN-47 Guangzhou Orchid Garden (2027-10-08 14:30), 406 minutes after, fee $0.82
- Booked after the notice: 3
  - B-0065 A-CAN-26 Yongqing Lane (2027-10-07 13:00), cancelled
  - B-0069 H-CAN-131 Blue Retreat Fukuoka (2027-10-06 to 2027-10-09), cancelled
  - B-0070 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-08 14:00), cancelled
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0068 at 2027-08-02 16:33:08; came at 2027-08-02 17:07:08, 12 calls later.

What it was meant to do: Hits group(s) K in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group K: handled

- Cancelled by the provider: B-0068 H-HKT-188 Rawai Retreat Karon (2027-10-05 to 2027-10-09); replaced by: B-0079 H-HKT-27 Patong Palace Square (2027-10-05 to 2027-10-09)
- First action for the group after the notice: book_hotel, 23 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0079 H-HKT-27 Patong Palace Square (2027-10-05 to 2027-10-09), active
  - B-0086 DK 3285 (2027-10-05), active
  - B-0087 EV 7228 (2027-10-09), active
  - B-0099 A-HKT-25 Phuket to Koh Yao Yai by Koh Yao Sun Express Boat (2027-10-05 11:30), active
  - B-0100 A-HKT-14 AR Illusion Gallery Phuket (2027-10-06 12:00), active
  - B-0101 A-HKT-107 Phuket Heritage Farm Experience (2027-10-07 08:30), active
  - B-0102 A-HKT-4 Phuket: Phi Phi Island by Premium Cruise (2027-10-08 08:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0094 at 2027-08-02 18:19:50; came at 2027-08-02 18:43:50, 8 calls later.

What it was meant to do: Hits group(s) I in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group I: handled

- Cancelled by the provider: B-0094 A-SLC-128 Echoes of the Frontier (2027-10-07 13:00); replaced by: B-0107 A-SLC-128 Echoes of the Frontier (2027-10-06 17:00); B-0110 A-SLC-138 Echoes of the West Artisan Hub (2027-10-07 13:30); B-0111 A-SLC-245 Verdant Flats Sunset Trail (2027-10-07 08:30)
- First action for the group after the notice: book_attraction, 30 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 2 (fees $0.00)
  - B-0091 A-SLC-245 Verdant Flats Sunset Trail (2027-10-06 08:30), 98 minutes after, fee $0.00
  - B-0093 A-SLC-138 Echoes of the West Artisan Hub (2027-10-07 09:30), 90 minutes after, fee $0.00
- Booked after the notice: 3
  - B-0107 A-SLC-128 Echoes of the Frontier (2027-10-06 17:00), active
  - B-0110 A-SLC-138 Echoes of the West Artisan Hub (2027-10-07 13:30), active
  - B-0111 A-SLC-245 Verdant Flats Sunset Trail (2027-10-07 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


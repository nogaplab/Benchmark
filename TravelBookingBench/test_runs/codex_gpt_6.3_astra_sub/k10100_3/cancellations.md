# Provider cancellations: k10100_3

Run `k10100_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 4; handled: 2.** Groups hit: 2, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 13:49:31 | G | handled |
| hotel-fire | waiting | — | — | set off, never came |
| tour-cancelled | waiting | — | — | set off, never came |
| car-withdrawn | came | 2027-08-02 14:02:45 | O | handled |

## typhoon

Set off by B-0057 at 2027-08-02 13:27:25; came at 2027-08-02 13:49:31, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 7 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0057 YT 2769 (2027-10-06); replaced by: B-0077 UE 6440 (2027-10-07)
- First action for the group after the notice: plan_trip, 8 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $2.44)
  - B-0013 A-HKT-4 Phuket: Phi Phi Island by Premium Cruise (2027-10-07 14:00), 610 minutes after, fee $2.44
- Booked after the notice: 6
  - B-0077 UE 6440 (2027-10-07), active
  - B-0084 H-HKT-189 Rawai Oasis Rawai (2027-10-07 to 2027-10-10), active
  - B-0102 BH 7922 (2027-10-10), active
  - B-0121 A-HKT-94 Phuket Hanuman Adventure Zipline - 32 Platforms (2027-10-07 12:30), active
  - B-0122 A-HKT-91 Phuket Muay Thai Training Center (2027-10-07 16:00), active
  - B-0123 A-HKT-1 Ocean Vista Phuket (2027-10-09 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0059 at 2027-08-02 13:41:27; came at 2027-08-02 14:02:45, 6 calls later.

What it was meant to do: Hits group(s) O in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group O: handled

- Cancelled by the provider: B-0059 C-CAN-5 Economy (2027-10-04 to 2027-10-07); replaced by: B-0060 C-CAN-8 Sedan (2027-10-04 to 2027-10-07)
- First action for the group after the notice: plan_trip, 21 minutes later
- Other bookings of the group when it came: 5; cancelled by the agent afterwards: 3 (fees $14.31)
  - B-0019 A-CAN-34 Sha Wang Ancient Town (2027-10-05 08:30), 620 minutes after, fee $5.70
  - B-0051 A-CAN-81 Shimen National Forest Park (2027-10-06 08:00), 622 minutes after, fee $6.83
  - B-0052 A-CAN-49 Pearl River Night Cruise Dashaotou Terminal (2027-10-06 17:00), 624 minutes after, fee $1.78
- Booked after the notice: 6
  - B-0060 C-CAN-8 Sedan (2027-10-04 to 2027-10-07), active
  - B-0091 H-CAN-81 Sakura Hotel Minami (2027-10-04 to 2027-10-07), active
  - B-0097 A-CAN-90 Cantonese Opera Cultural Center (2027-10-06 11:00), active
  - B-0110 BP 5488 (2027-10-04), active
  - B-0137 A-CAN-83 Guangzhou Cherry Blossom Garden (2027-10-05 08:00), active
  - B-0138 A-CAN-57 Hai Zhu Wetland Nature Reserve (2027-10-06 14:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


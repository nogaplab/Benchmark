# Provider cancellations: k11101_3

Run `k11101_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 19:17:31 | A | handled |
| hotel-fire | came | 2027-08-02 12:20:16 | D, J | handled |
| tour-cancelled | came | 2027-08-02 19:47:24 | L | handled |
| car-withdrawn | came | 2027-08-02 10:22:13 | G | handled |

## typhoon

Set off by B-0099 at 2027-08-02 18:48:07; came at 2027-08-02 19:17:31, 10 calls later.

What it was meant to do: Hits group(s) A in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 4 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0099 OD 2710 (2027-10-05); replaced by: B-0130 OF 6210 (2027-10-06)
- First action for the group after the notice: book_flight, 60 minutes later
- Other bookings of the group when it came: 6; cancelled by the agent afterwards: 4 (fees $5.09)
  - B-0061 H-BKK-113 Phetchaburi Grand Boutique Tower Wireless (2027-10-05 to 2027-10-09), 110 minutes after, fee $0.00
  - B-0068 A-BKK-14 Tussauds Museum of Fame (2027-10-07 10:00), 120 minutes after, fee $5.09
  - B-0100 VL 2410 (2027-10-09), 115 minutes after, fee $0.00
  - B-0106 A-BKK-214 Kanchanaburi Safari Adventure with Damnoen Saduak Floating Market Tour (2027-10-06 08:30), 105 minutes after, fee $0.00
- Booked after the notice: 5
  - B-0130 OF 6210 (2027-10-06), active
  - B-0131 H-BKK-113 Phetchaburi Grand Boutique Tower Wireless (2027-10-06 to 2027-10-10), active
  - B-0132 IL 1691 (2027-10-10), active
  - B-0133 A-BKK-14 Tussauds Museum of Fame (2027-10-06 18:00), active
  - B-0134 A-BKK-214 Kanchanaburi Safari Adventure with Damnoen Saduak Floating Market Tour (2027-10-07 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0010 at 2027-08-02 11:47:31; came at 2027-08-02 12:20:16, 12 calls later.

What it was meant to do: Hits group(s) A, D, J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0010 H-BKK-198 Ocean Haven Central (2027-10-04 to 2027-10-07); replaced by: B-0022 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07)
- First action for the group after the notice: plan_trip, 1 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 7
  - B-0022 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07), active
  - B-0053 KA 4957 (2027-10-07), active
  - B-0066 WR 4808 (2027-10-04), active
  - B-0071 A-BKK-123 Skip the Line Access: Ayutthaya Floating Market with Tuk Tuk Tour (2027-10-06 14:30), active
  - B-0077 A-BKK-216 Bangkok Islands Adventure: Ko Phai, Koh Rin, Koh Ped by Premium Catamaran (2027-10-05 08:30), active
  - B-0078 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-05 14:30), active
  - B-0079 A-BKK-137 Nong Nooch Green Haven Botanical Park (2027-10-06 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group J: handled

- Cancelled by the provider: B-0011 H-BKK-198 Ocean Haven Central (2027-10-04 to 2027-10-07); replaced by: B-0023 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07)
- First action for the group after the notice: plan_trip, 1 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 6
  - B-0023 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07), active
  - B-0054 YM 8836 (2027-10-07), active
  - B-0067 OF 6210 (2027-10-04), active
  - B-0072 A-BKK-66 Ancient City & Erawan Museum Experience (2027-10-04 15:00), active
  - B-0073 A-BKK-243 Bangkok Anusarn Boxing Arena (2027-10-05 20:00), active
  - B-0074 A-BKK-138 Bangkok Flavor Workshop at Uncle Tum's Kitchen School (2027-10-06 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0110 at 2027-08-02 19:23:31; came at 2027-08-02 19:47:24, 8 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0110 A-LHR-141 London Legacy Combat Gallery (2027-10-08 11:00); replaced by: B-0128 A-LHR-141 London Legacy Combat Gallery (2027-10-09 11:00); B-0129 A-LHR-186 Havenwood Prehistoric Trail (2027-10-08 09:00)
- First action for the group after the notice: book_attraction, 34 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 2
  - B-0128 A-LHR-141 London Legacy Combat Gallery (2027-10-09 11:00), active
  - B-0129 A-LHR-186 Havenwood Prehistoric Trail (2027-10-08 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0003 at 2027-08-02 10:19:13; came at 2027-08-02 10:22:13, 6 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0003 C-LHR-4 Economy (2027-10-08 to 2027-10-11); replaced by: B-0005 C-LHR-8 Sedan (2027-10-08 to 2027-10-11)
- First action for the group after the notice: plan_trip, 7 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0005 C-LHR-8 Sedan (2027-10-08 to 2027-10-11), active
  - B-0060 H-LHR-63 London Inn Suites 48 (2027-10-08 to 2027-10-11), active
  - B-0112 FG 5655 (2027-10-08), active
  - B-0113 IX 1641 (2027-10-11), active
  - B-0114 A-LHR-126 The Velvet Cup Café (2027-10-08 15:00), active
  - B-0115 A-LHR-253 Celtic Legacy Hall of Echoes (2027-10-09 08:30), active
  - B-0116 A-LHR-161 Luton Bay Coastal Delights (2027-10-09 15:00), active
  - B-0117 A-LHR-186 Havenwood Prehistoric Trail (2027-10-10 09:00), active
  - B-0118 A-LHR-290 Luton Light & Legacy Gallery (2027-10-10 15:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


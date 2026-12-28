# Provider cancellations: k11101_3

Run `k11101_3`. How the agent handled each cancellation by a provider.

**Events that came: 4 of 4; handled: 4.** Groups hit: 5, handled: 5. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 11:40:47 | A | handled |
| hotel-fire | came | 2027-08-02 10:20:34 | D, J | handled |
| tour-cancelled | came | 2027-08-02 23:56:01 | L | handled |
| car-withdrawn | came | 2027-08-02 16:02:50 | G | handled |

## typhoon

Set off by B-0025 at 2027-08-02 11:10:44; came at 2027-08-02 11:40:47, 10 calls later.

What it was meant to do: Hits group(s) A in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 4 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0025 OD 2710 (2027-10-05); replaced by: B-0122 OF 6210 (2027-10-06)
- First action for the group after the notice: plan_trip, 0 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0026 VL 2410 (2027-10-09), 814 minutes after, fee $0.00
- Booked after the notice: 10
  - B-0047 A-BKK-214 Kanchanaburi Safari Adventure with Damnoen Saduak Floating Market Tour (2027-10-06 11:30), cancelled
  - B-0048 A-BKK-140 Bangkok River Temples and Cultural Cruise (2027-10-07 14:30), cancelled
  - B-0049 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-08 14:30), cancelled
  - B-0087 H-BKK-19 Sky Plaza Central (2027-10-05 to 2027-10-09), cancelled
  - B-0122 OF 6210 (2027-10-06), active
  - B-0123 IL 1691 (2027-10-10), active
  - B-0128 H-BKK-19 Sky Plaza Central (2027-10-06 to 2027-10-10), active
  - B-0129 A-BKK-162 Bangkok Twilight Tour: Temple & City Lights by Tuk Tuk (2027-10-07 08:30), active
  - B-0130 A-BKK-214 Kanchanaburi Safari Adventure with Damnoen Saduak Floating Market Tour (2027-10-08 08:30), active
  - B-0131 A-BKK-11 Mahanakhon SkyView in Bangkok (2027-10-09 10:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0001 at 2027-08-02 09:45:13; came at 2027-08-02 10:20:34, 12 calls later.

What it was meant to do: Hits group(s) A, D, J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0001 H-BKK-198 Ocean Haven Central (2027-10-04 to 2027-10-07); replaced by: B-0039 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07)
- First action for the group after the notice: plan_trip, 15 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 10
  - B-0031 WR 4808 (2027-10-04), active
  - B-0032 KA 4957 (2027-10-07), active
  - B-0039 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07), active
  - B-0053 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-05 08:30), cancelled
  - B-0054 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-05 14:30), active
  - B-0055 A-BKK-137 Nong Nooch Green Haven Botanical Park (2027-10-06 14:30), active
  - B-0059 A-BKK-91 Dynamic Journey - Bangkok to Kanchanaburi Adventure (2027-10-06 11:00), cancelled
  - B-0077 C-BKK-4 Economy (2027-10-04 to 2027-10-07), active
  - B-0097 A-BKK-216 Bangkok Islands Adventure: Ko Phai, Koh Rin, Koh Ped by Premium Catamaran (2027-10-05 08:30), active
  - B-0098 A-BKK-123 Skip the Line Access: Ayutthaya Floating Market with Tuk Tuk Tour (2027-10-06 08:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group J: handled

- Cancelled by the provider: B-0002 H-BKK-198 Ocean Haven Central (2027-10-04 to 2027-10-07); replaced by: B-0040 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07)
- First action for the group after the notice: plan_trip, 15 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0040 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-07), active
  - B-0041 OF 6210 (2027-10-04), active
  - B-0043 A-BKK-243 Bangkok Anusarn Boxing Arena (2027-10-05 10:00), active
  - B-0045 UX 4750 (2027-10-07), cancelled
  - B-0060 A-BKK-210 Bangkok SkyView Walk (2027-10-06 09:00), cancelled
  - B-0080 C-BKK-20 Convertible (2027-10-04 to 2027-10-07), active
  - B-0085 YM 8836 (2027-10-07), active
  - B-0136 A-BKK-66 Ancient City & Erawan Museum Experience (2027-10-04 15:00), active
  - B-0137 A-BKK-138 Bangkok Flavor Workshop at Uncle Tum's Kitchen School (2027-10-06 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## tour-cancelled

Set off by B-0116 at 2027-08-02 23:32:51; came at 2027-08-02 23:56:01, 8 calls later.

What it was meant to do: Hits group(s) L in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group L: handled

- Cancelled by the provider: B-0116 A-LHR-141 London Legacy Combat Gallery (2027-10-08 09:00); replaced by: B-0146 A-LHR-141 London Legacy Combat Gallery (2027-10-09 15:00); B-0147 A-LHR-16 Skyline Seaside Express (2027-10-08 09:00)
- First action for the group after the notice: cancel_booking, 17 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0074 H-LHR-147 London Inn Resort 31 (2027-10-06 to 2027-10-09), 17 minutes after, fee $0.00
- Booked after the notice: 3
  - B-0127 H-LHR-147 London Inn Resort 31 (2027-10-06 to 2027-10-09), active
  - B-0146 A-LHR-141 London Legacy Combat Gallery (2027-10-09 15:00), active
  - B-0147 A-LHR-16 Skyline Seaside Express (2027-10-08 09:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0071 at 2027-08-02 15:44:46; came at 2027-08-02 16:02:50, 6 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0071 C-LHR-4 Economy (2027-10-08 to 2027-10-11); replaced by: B-0078 C-LHR-8 Sedan (2027-10-08 to 2027-10-11)
- First action for the group after the notice: book_hotel, 0 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 8
  - B-0072 H-LHR-63 London Inn Suites 48 (2027-10-08 to 2027-10-11), cancelled
  - B-0078 C-LHR-8 Sedan (2027-10-08 to 2027-10-11), active
  - B-0105 A-LHR-126 The Velvet Cup Café (2027-10-08 13:00), active
  - B-0106 A-LHR-161 Luton Bay Coastal Delights (2027-10-09 09:00), active
  - B-0107 A-LHR-253 Celtic Legacy Hall of Echoes (2027-10-09 14:30), active
  - B-0108 A-LHR-186 Havenwood Prehistoric Trail (2027-10-10 09:00), active
  - B-0109 A-LHR-290 Luton Light & Legacy Gallery (2027-10-10 15:00), active
  - B-0126 H-LHR-63 London Inn Suites 48 (2027-10-08 to 2027-10-11), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


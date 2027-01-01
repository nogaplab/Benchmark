# Provider cancellations: k11101_3

Run `k11101_3`. How the agent handled each cancellation by a provider.

**Events that came: 3 of 4; handled: 3.** Groups hit: 4, handled: 4. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 09:55:51 | A | handled |
| hotel-fire | came | 2027-08-02 10:23:10 | D, J | handled |
| tour-cancelled | waiting | — | — | set off, never came |
| car-withdrawn | came | 2027-08-02 10:59:25 | G | handled |

## typhoon

Set off by B-0001 at 2027-08-02 09:25:51; came at 2027-08-02 09:55:51, 10 calls later.

What it was meant to do: Hits group(s) A in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 4 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0001 OD 2710 (2027-10-05); replaced by: B-0144 OF 6210 (2027-10-06)
- First action for the group after the notice: plan_trip, 22 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0002 VL 2410 (2027-10-09), 951 minutes after, fee $0.00
- Booked after the notice: 13
  - B-0049 A-BKK-214 Kanchanaburi Safari Adventure with Damnoen Saduak Floating Market Tour (2027-10-06 11:30), cancelled
  - B-0056 A-BKK-140 Bangkok River Temples and Cultural Cruise (2027-10-07 11:30), cancelled
  - B-0058 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-08 11:30), cancelled
  - B-0105 H-BKK-19 Sky Plaza Central (2027-10-05 to 2027-10-09), cancelled
  - B-0115 A-BKK-11 Mahanakhon SkyView in Bangkok (2027-10-07 10:00), cancelled
  - B-0116 A-BKK-162 Bangkok Twilight Tour: Temple & City Lights by Tuk Tuk (2027-10-08 10:30), active
  - B-0136 OD 2710 (2027-10-06), cancelled
  - B-0137 VL 2410 (2027-10-10), cancelled
  - B-0140 A-BKK-11 Mahanakhon SkyView in Bangkok (2027-10-09 10:00), active
  - B-0141 A-BKK-214 Kanchanaburi Safari Adventure with Damnoen Saduak Floating Market Tour (2027-10-07 08:30), active
  - B-0143 H-BKK-19 Sky Plaza Central (2027-10-06 to 2027-10-10), active
  - B-0144 OF 6210 (2027-10-06), active
  - B-0145 IL 1691 (2027-10-10), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## hotel-fire

Set off by B-0008 at 2027-08-02 09:55:51; came at 2027-08-02 10:23:10, 12 calls later.

What it was meant to do: Hits group(s) A, D, J in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group D: handled

- Cancelled by the provider: B-0008 H-BKK-198 Ocean Haven Central (2027-10-04 to 2027-10-07); replaced by: B-0150 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-05); B-0155 H-BKK-48 Royal Boutique City (2027-10-05 to 2027-10-06); B-0156 H-BKK-145 Ekkamai Sky Boutique Sukhumvit (2027-10-06 to 2027-10-07)
- First action for the group after the notice: plan_trip, 152 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 16
  - B-0038 C-BKK-4 Economy (2027-10-05 to 2027-10-08), cancelled
  - B-0050 A-BKK-137 Nong Nooch Green Haven Botanical Park (2027-10-06 08:30), active
  - B-0051 A-BKK-216 Bangkok Islands Adventure: Ko Phai, Koh Rin, Koh Ped by Premium Catamaran (2027-10-07 08:30), active
  - B-0055 A-BKK-123 Skip the Line Access: Ayutthaya Floating Market with Tuk Tuk Tour (2027-10-06 14:30), active
  - B-0057 A-BKK-140 Bangkok River Temples and Cultural Cruise (2027-10-07 14:30), cancelled
  - B-0060 H-BKK-48 Royal Boutique City (2027-10-05 to 2027-10-08), cancelled
  - B-0067 WR 4808 (2027-10-05), cancelled
  - B-0068 YI 1193 (2027-10-08), cancelled
  - B-0150 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-05), active
  - B-0152 WR 4808 (2027-10-04), active
  - B-0153 KA 4957 (2027-10-07), active
  - B-0154 C-BKK-4 Economy (2027-10-04 to 2027-10-07), active
  - B-0155 H-BKK-48 Royal Boutique City (2027-10-05 to 2027-10-06), active
  - B-0156 H-BKK-145 Ekkamai Sky Boutique Sukhumvit (2027-10-06 to 2027-10-07), active
  - B-0157 A-BKK-234 Siri Nature Reserve & Wildlife Hub (2027-10-05 08:30), active
  - B-0158 A-BKK-7 Chao Phraya River Cruiseline: 1-Day Hop On Hop Off Pass (2027-10-05 14:30), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up

### Group J: handled

- Cancelled by the provider: B-0009 H-BKK-198 Ocean Haven Central (2027-10-04 to 2027-10-07); replaced by: B-0149 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-05); B-0151 H-BKK-48 Royal Boutique City (2027-10-05 to 2027-10-07)
- First action for the group after the notice: book_hotel, 186 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0010 UX 4750 (2027-10-07), 355 minutes after, fee $0.00
- Booked after the notice: 14
  - B-0039 C-BKK-4 Economy (2027-10-05 to 2027-10-08), cancelled
  - B-0054 A-BKK-243 Bangkok Anusarn Boxing Arena (2027-10-06 10:00), active
  - B-0059 C-BKK-20 Convertible (2027-10-05 to 2027-10-08), cancelled
  - B-0061 H-BKK-48 Royal Boutique City (2027-10-05 to 2027-10-08), cancelled
  - B-0064 YM 8836 (2027-10-08), cancelled
  - B-0065 A-BKK-66 Ancient City & Erawan Museum Experience (2027-10-06 15:00), active
  - B-0066 A-BKK-138 Bangkok Flavor Workshop at Uncle Tum's Kitchen School (2027-10-07 10:00), cancelled
  - B-0112 C-BKK-20 Convertible (2027-10-06 to 2027-10-08), cancelled
  - B-0131 C-BKK-20 Convertible (2027-10-06 to 2027-10-07), active
  - B-0146 A-BKK-138 Bangkok Flavor Workshop at Uncle Tum's Kitchen School (2027-10-05 10:00), active
  - B-0147 OD 2710 (2027-10-04), active
  - B-0148 YM 8836 (2027-10-07), active
  - B-0149 H-BKK-48 Royal Boutique City (2027-10-04 to 2027-10-05), active
  - B-0151 H-BKK-48 Royal Boutique City (2027-10-05 to 2027-10-07), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0015 at 2027-08-02 10:44:10; came at 2027-08-02 10:59:25, 6 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group G: handled

- Cancelled by the provider: B-0015 C-LHR-4 Economy (2027-10-08 to 2027-10-11); replaced by: B-0032 C-LHR-8 Sedan (2027-10-07 to 2027-10-10)
- First action for the group after the notice: plan_trip, 20 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 9
  - B-0032 C-LHR-8 Sedan (2027-10-07 to 2027-10-10), active
  - B-0111 H-LHR-63 London Inn Suites 48 (2027-10-07 to 2027-10-10), active
  - B-0113 EH 6205 (2027-10-07), active
  - B-0126 MM 9547 (2027-10-10), active
  - B-0127 A-LHR-253 Celtic Legacy Hall of Echoes (2027-10-08 08:30), active
  - B-0128 A-LHR-161 Luton Bay Coastal Delights (2027-10-08 12:00), active
  - B-0129 A-LHR-126 The Velvet Cup Café (2027-10-09 09:00), active
  - B-0130 A-LHR-186 Havenwood Prehistoric Trail (2027-10-09 12:00), cancelled
  - B-0161 A-LHR-290 Luton Light & Legacy Gallery (2027-10-09 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


# Provider cancellations: k10010_3

Run `k10010_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 2.** Groups hit: 2, handled: 2. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:30:43 | A | handled |
| tour-cancelled | waiting | — | — | set off, never came |
| car-withdrawn | came | 2027-08-02 12:11:51 | H | handled |

## typhoon

Set off by B-0006 at 2027-08-02 10:00:43; came at 2027-08-02 10:30:43, 10 calls later.

What it was meant to do: Hits group(s) A in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group A: handled

- Cancelled by the provider: B-0006 XV 4145 (2027-10-07); replaced by: B-0134 YV 3551 (2027-10-08)
- First action for the group after the notice: plan_trip, 4 minutes later
- Other bookings of the group when it came: 7; cancelled by the agent afterwards: 3 (fees $28.67)
  - B-0007 A-SMF-268 Golden Heritage Temple Trail (2027-10-08 09:00), 891 minutes after, fee $3.99
  - B-0012 A-SMF-255 Sacramento of the Valley Gallery (2027-10-10 20:00), 288 minutes after, fee $0.00
  - B-0013 YT 8240 (2027-10-11), 889 minutes after, fee $24.68
- Booked after the notice: 8
  - B-0030 H-SMF-181 Sacramento Boutique Hotel 181 (2027-10-07 to 2027-10-11), cancelled
  - B-0051 A-SMF-243 El Legacy Observatory (2027-10-10 19:30), active
  - B-0052 A-SMF-285 Cedar Valley Blossom Walk (2027-10-11 09:00), active
  - B-0133 A-SMF-255 Sacramento of the Valley Gallery (2027-10-08 16:00), active
  - B-0134 YV 3551 (2027-10-08), active
  - B-0135 YT 8240 (2027-10-12), active
  - B-0136 H-SMF-181 Sacramento Boutique Hotel 181 (2027-10-08 to 2027-10-12), active
  - B-0137 A-SMF-268 Golden Heritage Temple Trail (2027-10-11 13:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


## car-withdrawn

Set off by B-0028 at 2027-08-02 12:11:51; came at 2027-08-02 12:11:51, 6 calls later.

What it was meant to do: Hits group(s) H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group H: handled

- Cancelled by the provider: B-0028 C-SMF-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0055 C-SMF-53 Compact (2027-10-08 to 2027-10-12)
- First action for the group after the notice: plan_trip, 2 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $0.00)
  - B-0027 WU 4540 (2027-10-07), 310 minutes after, fee $0.00
- Booked after the notice: 11
  - B-0033 C-SMF-53 Compact (2027-10-07 to 2027-10-11), cancelled
  - B-0054 WU 4540 (2027-10-08), active
  - B-0055 C-SMF-53 Compact (2027-10-08 to 2027-10-12), active
  - B-0077 H-SMF-122 Sacramento Central Hotel 122 (2027-10-08 to 2027-10-12), active
  - B-0083 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 08:30), active
  - B-0084 A-SMF-99 Gold River Heritage Loop (2027-10-09 14:30), active
  - B-0085 A-SMF-238 Willowmere Vista Sanctuary (2027-10-10 08:30), active
  - B-0086 A-SMF-104 Old Sacramento Martial Arts Hall (2027-10-10 12:30), active
  - B-0087 A-SMF-170 Willowbrook Hollow Preserve (2027-10-11 08:30), active
  - B-0088 A-SMF-42 Sunset Canopy Canoe Journey (2027-10-11 15:00), active
  - B-0089 UJ 6048 (2027-10-12), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: all met or given up


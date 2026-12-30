# Provider cancellations: k10111_3

Run `k10111_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 0.** Groups hit: 3, handled: 0. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 14:27:35 | G | not handled: the final trip is incomplete |
| hotel-fire | came | 2027-08-02 10:00:53 | A, B | not handled: the final trip is incomplete |
| tour-cancelled | waiting | — | — | set off, never came |

## typhoon

Set off by B-0013 at 2027-08-02 14:18:35; came at 2027-08-02 14:27:35, 10 calls later.

What it was meant to do: Hits group(s) G in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 9 booking(s) that no longer fit.

### Group G: not handled: the final trip is incomplete

- Cancelled by the provider: B-0013 LQ 7987 (2027-10-08); replaced by: **nothing booked in its place**
- First action for the group after the notice: plan_trip, 19 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 0
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


## hotel-fire

Set off by B-0001 at 2027-08-02 09:31:44; came at 2027-08-02 10:00:53, 12 calls later.

What it was meant to do: Hits group(s) A, B in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group A: not handled: the final trip is incomplete

- Cancelled by the provider: B-0001 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0007 H-DXB-35 Dubai Garden Resort 24 (2027-10-06 to 2027-10-09); B-0018 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_car, 6 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 3
  - B-0007 H-DXB-35 Dubai Garden Resort 24 (2027-10-06 to 2027-10-09), active
  - B-0018 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
  - B-0020 C-DXB-53 Wagon (2027-10-06 to 2027-10-09), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete

### Group B: not handled: the final trip is incomplete

- Cancelled by the provider: B-0002 H-DXB-152 Dubai View Resort 25 (2027-10-06 to 2027-10-09); replaced by: B-0008 H-DXB-35 Dubai Garden Resort 24 (2027-10-06 to 2027-10-09); B-0019 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09)
- First action for the group after the notice: book_hotel, 166 minutes later
- Other bookings of the group when it came: 0; cancelled by the agent afterwards: 0 (fees $0.00)
- Booked after the notice: 3
  - B-0008 H-DXB-35 Dubai Garden Resort 24 (2027-10-06 to 2027-10-09), active
  - B-0010 C-DXB-22 EV (2027-10-06 to 2027-10-09), active
  - B-0019 H-DXB-191 Al Maktoum Coastal Retreat (2027-10-06 to 2027-10-09), active
- Final trip: **incomplete**; what is not needed could not be checked; visits that do not fit: none; requirements: the trip is incomplete


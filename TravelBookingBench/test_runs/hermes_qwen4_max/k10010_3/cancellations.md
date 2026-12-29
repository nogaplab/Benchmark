# Provider cancellations: k10010_3

Run `k10010_3`. How the agent handled each cancellation by a provider.

**Events that came: 2 of 3; handled: 0.** Groups hit: 2, handled: 0. Designed knock-ons the agent had booked: 0, cancelled: 0.

A group's handling is **handled** when its final trip is complete, has nothing left booked that it does not need, no visit that does not fit, no designed knock-on still booked, and meets every requirement; **rebooked, but the trip breaks requirements** when only the last fails (the broken requirement may have nothing to do with the event); **partly handled** when something that no longer works was left booked; **not handled** when the trip is incomplete.

| Event | State | Came at | Groups hit | Verdict |
|---|---|---|---|---|
| typhoon | came | 2027-08-02 10:10:28 | A | partly handled: 2 booking(s) not needed left active |
| tour-cancelled | waiting | — | — | did not happen |
| car-withdrawn | came | 2027-08-02 10:16:28 | H | rebooked, but the trip breaks requirements (see grade.md) |

## typhoon

Set off by B-0005 at 2027-08-02 09:43:45; came at 2027-08-02 10:10:28, 10 calls later.

What it was meant to do: Hits group(s) A in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 5 booking(s) that no longer fit.

### Group A: partly handled: 2 booking(s) not needed left active

- Cancelled by the provider: B-0005 XV 4145 (2027-10-07); replaced by: B-0028 YV 3551 (2027-10-08)
- First action for the group after the notice: book_flight, 24 minutes later
- Other bookings of the group when it came: 1; cancelled by the agent afterwards: 1 (fees $24.68)
  - B-0006 YT 8240 (2027-10-11), 674 minutes after, fee $24.68
- Booked after the notice: 61
  - B-0028 YV 3551 (2027-10-08), active
  - B-0044 A-SMF-268 Golden Heritage Temple Trail (2027-10-09 09:00), cancelled
  - B-0045 A-SMF-237 Crossroads Combat Arts Collective (2027-10-09 11:30), cancelled
  - B-0046 A-SMF-267 Willowbrook River Glide (2027-10-10 08:30), cancelled
  - B-0071 A-SMF-285 Cedar Valley Blossom Walk (2027-10-08 09:00), cancelled
  - B-0072 A-SMF-228 Sacramento Vista Preserve (2027-10-08 14:00), cancelled
  - B-0073 A-SMF-228 Sacramento Vista Preserve (2027-10-10 11:00), cancelled
  - B-0074 A-SMF-142 Sacramento Soul & Storytelling Center (2027-10-10 14:00), cancelled
  - B-0086 H-SMF-181 Sacramento Boutique Hotel 181 (2027-10-08 to 2027-10-11), active
  - B-0096 A-SMF-243 El Legacy Observatory (2027-10-09 19:30), cancelled
  - B-0097 A-SMF-176 Sacramento Heritage Hub (2027-10-10 20:00), cancelled
  - B-0102 A-SMF-285 Cedar Valley Blossom Walk (2027-10-11 09:00), cancelled
  - B-0111 H-SMF-181 Sacramento Boutique Hotel 181 (2027-10-11 to 2027-10-12), active
  - B-0112 YT 8240 (2027-10-12), cancelled
  - B-0135 A-SMF-252 Legacy River Combat Theater (2027-10-11 12:30), cancelled
  - B-0136 A-SMF-268 Golden Heritage Temple Trail (2027-10-11 15:00), cancelled
  - B-0156 A-SMF-252 Legacy River Combat Theater (2027-10-11 12:30), cancelled
  - B-0157 A-SMF-268 Golden Heritage Temple Trail (2027-10-08 09:00), cancelled
  - B-0158 A-SMF-268 Golden Heritage Temple Trail (2027-10-11 13:00), cancelled
  - B-0159 A-SMF-243 El Legacy Observatory (2027-10-08 19:30), cancelled
  - B-0160 A-SMF-228 Sacramento Vista Preserve (2027-10-09 14:00), cancelled
  - B-0167 A-SMF-243 El Legacy Observatory (2027-10-09 19:30), cancelled
  - B-0168 A-SMF-237 Crossroads Combat Arts Collective (2027-10-10 13:30), cancelled
  - B-0177 A-SMF-176 Sacramento Heritage Hub (2027-10-09 16:00), cancelled
  - B-0178 A-SMF-142 Sacramento Soul & Storytelling Center (2027-10-10 10:00), cancelled
  - B-0179 A-SMF-237 Crossroads Combat Arts Collective (2027-10-09 11:30), cancelled
  - B-0180 A-SMF-268 Golden Heritage Temple Trail (2027-10-08 11:00), cancelled
  - B-0196 A-SMF-142 Sacramento Soul & Storytelling Center (2027-10-10 12:00), cancelled
  - B-0205 A-SMF-268 Golden Heritage Temple Trail (2027-10-08 13:00), cancelled
  - B-0206 A-SMF-176 Sacramento Heritage Hub (2027-10-10 10:00), cancelled
  - B-0207 A-SMF-237 Crossroads Combat Arts Collective (2027-10-10 13:30), cancelled
  - B-0208 A-SMF-228 Sacramento Vista Preserve (2027-10-09 14:00), active
  - B-0213 A-SMF-268 Golden Heritage Temple Trail (2027-10-11 15:00), cancelled
  - B-0214 A-SMF-176 Sacramento Heritage Hub (2027-10-09 16:00), cancelled
  - B-0224 A-SMF-228 Sacramento Vista Preserve (2027-10-08 14:00), cancelled
  - B-0225 A-SMF-142 Sacramento Soul & Storytelling Center (2027-10-10 12:00), cancelled
  - B-0226 A-SMF-237 Crossroads Combat Arts Collective (2027-10-09 11:30), cancelled
  - B-0227 A-SMF-176 Sacramento Heritage Hub (2027-10-10 10:00), cancelled
  - B-0238 OE 8111 (2027-10-12), cancelled
  - B-0239 A-SMF-252 Legacy River Combat Theater (2027-10-12 12:30), cancelled
  - B-0240 A-SMF-268 Golden Heritage Temple Trail (2027-10-12 15:00), cancelled
  - B-0241 A-SMF-268 Golden Heritage Temple Trail (2027-10-08 11:00), cancelled
  - B-0264 A-SMF-268 Golden Heritage Temple Trail (2027-10-09 09:00), cancelled
  - B-0265 A-SMF-228 Sacramento Vista Preserve (2027-10-10 14:00), cancelled
  - B-0266 A-SMF-176 Sacramento Heritage Hub (2027-10-09 16:00), cancelled
  - B-0267 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), active
  - B-0268 A-SMF-237 Crossroads Combat Arts Collective (2027-10-10 11:30), cancelled
  - B-0269 A-SMF-285 Cedar Valley Blossom Walk (2027-10-12 09:00), cancelled
  - B-0270 A-SMF-243 El Legacy Observatory (2027-10-08 19:30), active
  - B-0274 A-SMF-228 Sacramento Vista Preserve (2027-10-10 14:00), cancelled
  - B-0275 A-SMF-268 Golden Heritage Temple Trail (2027-10-08 11:00), cancelled
  - B-0284 A-SMF-228 Sacramento Vista Preserve (2027-10-08 14:00), active
  - B-0285 A-SMF-285 Cedar Valley Blossom Walk (2027-10-11 09:00), active
  - B-0286 A-SMF-237 Crossroads Combat Arts Collective (2027-10-11 11:30), cancelled
  - B-0299 A-SMF-142 Sacramento Soul & Storytelling Center (2027-10-10 12:00), cancelled
  - B-0300 A-SMF-268 Golden Heritage Temple Trail (2027-10-11 15:00), active
  - B-0301 A-SMF-252 Legacy River Combat Theater (2027-10-11 12:30), cancelled
  - B-0319 YT 8240 (2027-10-12), active
  - B-0320 A-SMF-176 Sacramento Heritage Hub (2027-10-09 18:00), active
  - B-0334 A-SMF-176 Sacramento Heritage Hub (2027-10-10 10:00), cancelled
  - B-0336 A-SMF-176 Sacramento Heritage Hub (2027-10-10 12:00), active
- Final trip: complete; not needed but still booked: attraction A-SMF-228 on 2027-10-08: booked again (already visited on another booking), attraction A-SMF-176 on 2027-10-10: booked again (already visited on another booking); visits that do not fit: none; requirements: broken without permission: Hugo: pace moderate (4-6 h of visits a day); broken without permission: Quinn: pace moderate (4-6 h of visits a day); broken without permission: Emil: pace moderate (4-6 h of visits a day); broken without permission: Vik: pace moderate (4-6 h of visits a day)


## car-withdrawn

Set off by B-0009 at 2027-08-02 10:01:45; came at 2027-08-02 10:16:28, 6 calls later.

What it was meant to do: Hits group(s) H in the plans an agent finds first (each chain's cheapest). Every hit group still has a plan under each chain afterwards. Knock-ons: 0 booking(s) that no longer fit.

### Group H: rebooked, but the trip breaks requirements (see grade.md)

- Cancelled by the provider: B-0009 C-SMF-3 Compact (2027-10-07 to 2027-10-11); replaced by: B-0220 C-SMF-53 Compact (2027-10-07 to 2027-10-11)
- First action for the group after the notice: book_hotel, 46 minutes later
- Other bookings of the group when it came: 2; cancelled by the agent afterwards: 1 (fees $174.88)
  - B-0008 GL 3243 (2027-10-11), 1132 minutes after, fee $174.88
- Booked after the notice: 62
  - B-0015 C-SMF-53 Compact (2027-10-08 to 2027-10-11), cancelled
  - B-0029 MT 2229 (2027-10-08), cancelled
  - B-0047 A-SMF-221 Sierra Wildflower Sanctuary (2027-10-09 09:00), cancelled
  - B-0048 VK 1282 (2027-10-12), cancelled
  - B-0075 A-SMF-42 Sunset Canopy Canoe Journey (2027-10-09 12:00), cancelled
  - B-0076 A-SMF-228 Sacramento Vista Preserve (2027-10-11 08:00), cancelled
  - B-0077 A-SMF-267 Willowbrook River Glide (2027-10-11 11:30), cancelled
  - B-0087 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-08 08:30), cancelled
  - B-0088 A-SMF-113 Golden Gate Heritage Center (2027-10-08 12:00), cancelled
  - B-0089 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-10 08:30), cancelled
  - B-0090 A-SMF-113 Golden Gate Heritage Center (2027-10-10 12:00), cancelled
  - B-0105 UJ 6048 (2027-10-11), active
  - B-0107 H-SMF-150 Sacramento Grand Inn 150 (2027-10-07 to 2027-10-11), active
  - B-0119 A-SMF-170 Willowbrook Hollow Preserve (2027-10-08 08:30), cancelled
  - B-0120 A-SMF-229 Cedar Vista Preserve (2027-10-10 15:00), cancelled
  - B-0126 A-SMF-170 Willowbrook Hollow Preserve (2027-10-07 08:30), cancelled
  - B-0137 A-SMF-104 Old Sacramento Martial Arts Hall (2027-10-10 12:30), cancelled
  - B-0138 A-SMF-21 Cedar Ridge Vista (2027-10-07 12:00), cancelled
  - B-0139 A-SMF-21 Cedar Ridge Vista (2027-10-10 06:00), cancelled
  - B-0140 A-SMF-42 Sunset Canopy Canoe Journey (2027-10-08 12:00), active
  - B-0141 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 08:30), cancelled
  - B-0144 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-07 11:30), cancelled
  - B-0145 A-SMF-113 Golden Gate Heritage Center (2027-10-08 10:00), cancelled
  - B-0146 A-SMF-113 Golden Gate Heritage Center (2027-10-09 12:00), cancelled
  - B-0154 A-SMF-113 Golden Gate Heritage Center (2027-10-10 10:00), cancelled
  - B-0155 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 11:30), cancelled
  - B-0163 A-SMF-170 Willowbrook Hollow Preserve (2027-10-08 08:30), active
  - B-0169 A-SMF-21 Cedar Ridge Vista (2027-10-07 12:00), cancelled
  - B-0170 A-SMF-284 Sacramento of the East Gallery (2027-10-09 09:00), cancelled
  - B-0171 A-SMF-228 Sacramento Vista Preserve (2027-10-09 11:00), cancelled
  - B-0172 A-SMF-228 Sacramento Vista Preserve (2027-10-10 08:00), cancelled
  - B-0181 A-SMF-21 Cedar Ridge Vista (2027-10-10 15:00), cancelled
  - B-0182 A-SMF-113 Golden Gate Heritage Center (2027-10-07 12:00), cancelled
  - B-0185 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 11:30), cancelled
  - B-0197 A-SMF-113 Golden Gate Heritage Center (2027-10-09 16:00), cancelled
  - B-0202 H-SMF-150 Sacramento Grand Inn 150 (2027-10-07 to 2027-10-11), cancelled
  - B-0215 A-SMF-113 Golden Gate Heritage Center (2027-10-07 12:00), cancelled
  - B-0216 A-SMF-113 Golden Gate Heritage Center (2027-10-08 10:00), cancelled
  - B-0217 A-SMF-21 Cedar Ridge Vista (2027-10-10 15:00), cancelled
  - B-0218 A-SMF-284 Sacramento of the East Gallery (2027-10-09 09:00), cancelled
  - B-0220 C-SMF-53 Compact (2027-10-07 to 2027-10-11), active
  - B-0228 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 11:30), cancelled
  - B-0229 A-SMF-228 Sacramento Vista Preserve (2027-10-09 14:00), cancelled
  - B-0230 A-SMF-228 Sacramento Vista Preserve (2027-10-10 08:00), active
  - B-0231 A-SMF-104 Old Sacramento Martial Arts Hall (2027-10-10 10:30), cancelled
  - B-0232 A-SMF-21 Cedar Ridge Vista (2027-10-10 12:00), cancelled
  - B-0278 A-SMF-228 Sacramento Vista Preserve (2027-10-10 11:00), cancelled
  - B-0279 A-SMF-228 Sacramento Vista Preserve (2027-10-10 14:00), cancelled
  - B-0291 A-SMF-221 Sierra Wildflower Sanctuary (2027-10-10 09:00), cancelled
  - B-0292 A-SMF-113 Golden Gate Heritage Center (2027-10-09 12:00), cancelled
  - B-0293 A-SMF-113 Golden Gate Heritage Center (2027-10-08 16:00), cancelled
  - B-0294 A-SMF-113 Golden Gate Heritage Center (2027-10-10 16:00), cancelled
  - B-0295 A-SMF-228 Sacramento Vista Preserve (2027-10-09 14:00), cancelled
  - B-0302 A-SMF-284 Sacramento of the East Gallery (2027-10-09 09:00), cancelled
  - B-0303 A-SMF-21 Cedar Ridge Vista (2027-10-10 12:00), cancelled
  - B-0304 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-08 11:30), cancelled
  - B-0305 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 11:30), cancelled
  - B-0311 A-SMF-21 Cedar Ridge Vista (2027-10-07 15:00), cancelled
  - B-0335 H-SMF-150 Sacramento Grand Inn 150 (2027-10-07 to 2027-10-11), cancelled
  - B-0337 A-SMF-19 Willow Glen Heritage Trail & Riverwalk Express Tour (2027-10-09 08:30), active
  - B-0338 A-SMF-104 Old Sacramento Martial Arts Hall (2027-10-09 12:30), active
  - B-0339 A-SMF-113 Golden Gate Heritage Center (2027-10-10 12:00), active
- Final trip: complete; not needed but still booked: nothing; visits that do not fit: none; requirements: broken without permission: Lucia: hotel stars at least 4.0 (Sacramento) (give-up void: its condition is not met); broken without permission: Lucia: budget at most 530; broken without permission: Elena: budget at most 535


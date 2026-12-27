# How a task is created

In each task, an agent books trips for 15 groups of four travellers who share one limited stock of flights, hotels, attractions and rental cars. This document describes how the tasks are generated, how five binary *knobs* control what each one tests, and how every task gets a reference price. Generation is fully automatic. It uses seeded random draws, an exact solver and programmatic checks, and no language model is involved at any step.

## 1. Overview

A *kind* of task is a setting of five knobs, each on or off: provider cancellations, take-back chains, rebooking with a promo code, a clash over a shared resource, and something done together with another group. This gives $2^5 = 32$ kinds. Three tasks are generated for each kind, two for training and one for testing, so the full set has 96 tasks: 64 train and 32 test. Train and test tasks take place in different cities and share no flight, hotel, attraction or rental car (Section 2.1).

All tasks share the same base difficulty: no group can get everything it asks for, and the agent has to find out which requirements the travellers will give up. The knobs add further challenges to this base. A task is generated in six steps:

1. **Specify the groups.** Draw 15 groups and give each one a role that depends on the knobs (Section 4).
2. **Build each group's requirements** around designed sequences of compromises, and prove that these are the only minimal ways to a valid trip (Section 5).
3. **Add the interactions between groups** that the knobs call for (Section 6).
4. **Add promo codes, stock limits and budgets** (Section 7 and Section 8).
5. **Compute the reference price** and prove that it is optimal (Section 9).
6. **Check the finished task** independently. If any check fails, the whole task is discarded and drawn again (Section 10).

## 2. The world

The data extend the TREK data set. They cover 372 cities, with 107,195 flights, 39,596 hotels, 56,114 attractions and 10,233 rental cars. Every trip in these tasks takes place in October 2027 and visits one city. Each task uses three cities, with five groups in each. In the train tasks these are Osaka, Fukuoka and Naha. Each of these has 200 hotels and 27 rental cars, and they have 191, 167 and 143 attractions respectively. Groups depart from Seoul, Hong Kong, Shanghai or Tokyo. The test tasks use other cities (Section 2.1).

The construction relies on these rules of the environment:

- **Requirements.** Every traveller states all requirements at the start, and states each one as a must. A requirement is in fact either *hard* or *negotiable*, and the agent is not told which.
- **Give-ups.** The agent can ask a traveller to give up a requirement. A scripted traveller refuses if it is hard. If it is negotiable, the traveller agrees but asks for something in return, which becomes a new requirement. If the trip does not meet that condition, the give-up is void.
- **Hidden availability.** Searches do not show that an item is sold out. The agent learns this only when a booking fails.
- **Time.** Every action moves a simulated clock: 2 minutes for a search, 3 for a booking, 2 for a cancellation, and 5 for a give-up request or a call to the planning tool. The agent's own response time is added.
- **Promo codes.** A code is earned by the first booking that matches its rule, and the agent learns of it in that booking's confirmation. From then on, any group can use it until its time runs out. If the booking that earned a code is cancelled, the code stops working and the discounts already obtained with it are withdrawn.

### 2.1 Train and test are kept apart

The train tasks may be used to train or tune agents in ways we cannot foresee, so nothing specific to a train task should help on a test task. Two measures ensure this.

- **Different cities.** Every test task uses three of ten cities that no train task uses: Bangkok, Singapore, Guangzhou, Dubai, London, Sacramento, Salt Lake, Sapporo, Nagoya and Phuket. Each has its own departure cities, 30 in all, and none of them is a train city. The ten cities are combined into eight sets of three, and a test task takes one of them according to its kind and its draw. As a result, no destination, departure city, flight, hotel, attraction or rental car appears in both a train task and a test task. This was verified on the finished tasks: the 3,360 stock-limited items of the train tasks and the 5,442 of the test tasks have none in common. The ten cities were chosen because the construction needs richly described hotels and attractions, and only about 16 of the 372 cities have them.
- **Shuffled labels.** The group labels A to O are shuffled in every task with a separate random draw, so a label says nothing about a group's role, city or partner.

Two details of the construction adapt to the city. In London, Dubai, Sacramento and Salt Lake, attractions list few facilities, so a group there gets a demand for an attraction facility in at most one of its two chains (Section 5.2). In cities where more than half of the hotels have four stars or more, the star demands also use the levels 4.5 and 5.

What remains common to train and test is the construction itself: the month, the pool of traveller names, the wording of the messages, and some of the hotel chains and airlines that promo codes refer to, since chains and airlines operate in many cities.

## 3. The five knobs

| Knob | When on | When off |
|---|---|---|
| Provider cancellations | At least three events in which a provider cancels bookings already made | No events |
| Take-back chains | Three pairs of groups, one per city, in which one group needs a hotel that another group is likely to have booked | No such pairs |
| Rebooking with a code | Three promo codes earned by bookings usually made late, for items usually booked early | No such codes |
| Clash over a resource | At least one item that two groups want, with stock for only one of them | No designed clash |
| Together | One pair of groups must share a hotel and another pair must share a flight | No links between groups |

Some features are present in every task, whatever the knobs: the compromise structure of Section 5, three codes earned early for late bookings, and two decoy codes.

Tasks are named `k` followed by five digits and an instance number. The digits give the knobs in the order of the table, with 1 for on. Instances 1 and 2 are for training and instance 3 is for testing. For example, `k10010_3` is the test task with provider cancellations and a clash.

## 4. Step 1: specifying the groups

The 15 groups are assigned to the three cities in turn, so each city receives five. In each city, the first two groups form the take-back pair if that knob is on. In two of the three cities, the next two groups form a *together* pair if that knob is on: one pair shares a hotel and the other shares a flight. All other groups are *plain*. The labels A to O are then shuffled, so the roles are not tied to particular labels.

For each group, the generator draws:

- **Dates.** Groups in the same city start within a few days of each other, so that their stays compete for the same stock. Trips last four or five days. The groups of a take-back pair have the same start date and five days, and those of a together pair have the same start date and four days.
- **Travellers.** The four travellers are friends, colleagues or a family of two parents and two children. They get names, ages and interests.
- **Rooms.** The travellers share two twin rooms, two double rooms, or one double and two singles, or each have a single room. Colleagues always have single rooms.
- **Pace.** On days without a flight, the group wants either two to four or four to six hours of visits.
- **Car.** Some groups need a rental car.

These choices, together with a budget, form the *frame* of a traveller's requirements. Each traveller also has four or five further preferences, created in the next step.

## 5. Step 2: compromises that are needed, and provably so

### 5.1 The starting conflict

Three travellers of a group each hold one negotiable requirement on the same item, either the hotel (for example a minimum rating, a minimum number of stars and an amenity) or the rental car (a type and two services). Every item that meets all three requirements is sold out. Dropping any one of the three opens other items, so the group has no valid trip until someone gives something up.

### 5.2 Chains

What a traveller asks for in return is chosen to conflict with a negotiable requirement of another traveller. One compromise therefore leads to the next. Write $r_1, r_2, r_3$ for the three starting requirements. Each group has three chains:

- **Two working chains**, $W_1$ and $W_2$, which start from $r_1$ and $r_2$. Each needs three give-ups in total. The last traveller asks for something the trip can provide: a cap on their own cost, or one more attraction.
- **One dead end**, $D$, which starts from $r_3$. After two give-ups, the second traveller asks to visit a theme park, which another traveller rules out with a hard requirement. The agent has then spent two compromises without reaching a valid trip.

The links of a chain are drawn from six types:

| Requirement that must be given up | What the previous traveller asked for |
|---|---|
| No attractions of type $T$ | A visit to an attraction of type $T$ |
| Every attraction must have facility $f$ | A visit to an attraction without $f$ |
| Every attraction must be rated at least $x$ | A visit to an attraction rated below $x$ |
| Not visiting attraction $q$ | A visit to $q$ |
| A flight leaving no earlier than $t$ | A flight leaving before $t$ |
| A rental car of type $T$ | A car service that no suitable car of type $T$ offers |

The remaining preferences are filled in with hard requirements until each traveller has four or five. They concern seats, flight times, the hotel, attractions and the car. A requirement is added only if the items that the chains rely on remain possible.

### 5.3 Proof

Let $N$ be the group's negotiable requirements, usually eight. For every subset $S \subseteq N$, an exact mixed-integer solver decides whether the group has a valid trip once $S$ is given up and the conditions asked in return are added. The group is kept only if all of these hold:

1. There is no valid trip with $S = \emptyset$.
2. $W_1$ and $W_2$ each lead to a valid trip.
3. The two give-ups of the dead end do not lead to a valid trip.
4. No set of fewer than three give-ups leads to a valid trip, and the only sets of three that do are the designed chains.
5. Every set that leads to a valid trip contains $W_1$ or $W_2$.

The proof is run without budget limits, so conditions 1, 3, 4 and 5 hold however cheap a trip becomes through discounts.

Sold-out items affect every group that visits the same city. Each group is therefore proven once when it is built, and again after all 15 exist, with all sold-out items combined. If a group fails the second proof, it is rebuilt (with its take-back partner, if it has one), for up to four rounds.

## 6. Step 3: turning the knobs on

### 6.1 Take-back chains

This knob tests whether the agent will undo a good decision made for one group because another group turns out to need the item more.

In each city, group $Y$ is the *holder* and group $X$ is the group *in need*. Let $R$ be the hotel in the cheapest trip of $Y$ under both of its chains. The holder is accepted only if it has an easy alternative: its best trip without $R$ costs at most USD 60 more.

Group $X$ is then built around $R$. Its first starting requirement rules $R$ out, so the hotel looks irrelevant to $X$ at first. The last condition in chain $W_1$ asks for a feature that, among the hotels still possible for $X$, only $R$ has. By then, $Y$ has probably booked $R$, and the rooms left are enough for only one of the two groups. The best solution is to move $Y$ to its alternative and give $R$ to $X$.

Let $c$ be the cost of the cheapest trip of $X$ under $W_1$ with $R$. Without $R$, group $X$ must be clearly worse off in one of two ways:

- **Longer:** it needs at least four give-ups, and its cheapest trip with the fewest give-ups costs at least $c + 100$.
- **Dearer:** it still needs three give-ups, but its cheapest trip with three costs at least $c + \max(150,\ 0.08\,c)$.

In a longer pair, chain $W_2$ has four give-ups instead of three. Each task contains both variants: two pairs of one and one of the other.

### 6.2 Something done together

This knob tests whether the agent coordinates two groups that it could otherwise plan separately. One pair must stay in the same hotel for the first two nights, and another pair must take the same outbound flight. Both links are hard, and only one traveller in one of the two groups mentions each link.

So that a shared option can exist, the groups that share a hotel have no other requirements on it, and those that share a flight have no requirements on that flight's departure time. Every hotel or flight in the trips considered for either group (Section 8) has stock for both groups, so a link never becomes an unintended clash. The exact solution in Section 9 confirms that a shared option exists.

### 6.3 A clash over a resource

This knob tests whether the agent gives a scarce item to the group that needs it more, rather than to the group it happened to serve first. Two groups have the same best item, but only one of them can have it. For each group $g$, the *loss* $\ell_g$ is how much more its best trip costs without the item. Clashes are found in three ways, tried in this order:

1. **By ranking hotels.** The generator computes the best hotels of each group exactly, by solving, excluding the winner and solving again. It looks for a hotel that ranks high for two groups with overlapping stays, and marks the hotels above it as sold out. This makes it the best option for both. The larger loss must be at least USD 50, and the losses must differ by at least USD 40.
2. **By adding a requirement.** One traveller in each of two groups gets a hard requirement to stay with the same small hotel chain. The clash is kept if both groups then have the same best hotel, one loses at most USD 40 without it and the other at least USD 100.
3. **By using a clash that already exists.** This is a hotel, flight or car that is in the cheapest trips of exactly two groups. The larger loss must be at least USD 40, and the losses must differ by at least USD 35.

Whenever the first two methods change the world or a group, the affected groups are proven again as in Section 5.3. If the two groups need $u_1$ and $u_2$ units of the item, the stock is $\max(u_1, u_2)$, which is enough for either group but not for both. Where there is a choice, the generator prefers clashes in which the group that comes first alphabetically needs the item less. An agent that serves the groups in order then makes the wrong choice.

### 6.4 Provider cancellations

This knob tests how the agent recovers when confirmed bookings disappear. There are four types of event:

| Event | What becomes unavailable | Delay (tool calls) |
|---|---|---|
| Typhoon | Every flight on one route on one day | 10 |
| Hotel fire | One hotel, for the whole period | 12 |
| Attraction closure | One attraction on one day | 8 |
| Car withdrawn | One rental car, for the whole period | 6 |

An event is triggered by the first booking of an item it closes, made for any group. After the delay shown in the table, every booking of a closed item is cancelled and refunded in full. The agent is told only which of its bookings were cancelled. It is not told why, or what else has become unavailable. The delay means that the agent has usually moved on to other bookings by then.

Targets are chosen from the cheapest trips of the groups, which are the trips an agent is likely to find first. An event is accepted only if every group it hits still has a valid trip under both of its chains. Events never hit the groups of a take-back pair or of a designed hotel clash, because that could change which group needs the item more.

Events can also have *knock-on* effects: a booking that was not cancelled may no longer fit. For example, a later flight can make the first hotel night or a visit impossible. For each remaining booking, the solver checks whether any valid trip can still include it, and those that cannot be kept are recorded for evaluation.

### 6.5 Rebooking with a promo code

This knob tests whether the agent goes back to a finished booking when a new opportunity makes it worthwhile. It adds three codes whose order is inconvenient on purpose: they are earned by attraction visits or car rentals, which are usually booked last, and give a discount on hotels or flights, which are usually booked first.

An agent that receives such a code can cancel an earlier booking, pay any cancellation fee and book again at the lower price. An agent that anticipates this can instead book the visit or the car first. The task does not force a cancellation, and the reference books in the convenient order. The knob creates the opportunity, and the agent has to judge whether using it is worth the fee.

## 7. Step 4a: promo codes

| Role | Present | Earned by | Discount | Valid for |
|---|---|---|---|---|
| Early for late | Always, 3 codes | A flight of one airline | 20% or 25% | Two attraction types in one city |
| Late for early | Rebook knob on | A visit in one city | 15% | Selected hotel chains in that city |
| Late for early | Rebook knob on | A rental car in one city | 15% | Selected airlines |
| Late for early | Rebook knob on | A visit in one city | 10% | Selected airlines, for flights leaving that city |
| Decoy | Always | A flight of one airline | 30% | Two hotel chains |
| Decoy | Always | A rental car in one city | 20% | Two airlines |

**Early-for-late codes** are earned by flights, which are usually booked first, and apply to visits, which are usually booked last. They put the agent under time pressure, because it has to settle the visits of several groups before the code expires.

**Scope.** No code covers a whole city. Scopes are set in two passes. The first pass gives each code a broad scope and computes a reference. The second pass narrows the scope and computes the reference again:

- A code for visits covers two of the four attraction types, chosen from those that the first reference used it on. If it used three, the least used is dropped. If it used only one, the code covers only that one, which has happened for one code so far.
- A code for hotels covers the chains that the first reference used it on, plus one or two others.
- A code for flights covers the airlines that the first reference used it on, plus two or three others.

The additional chains and airlines mean that the agent has to check whether a code is useful. If the first reference used a code on a hotel that belongs to no chain, the hotel is assigned to a chain in this task only. That chain is never one that a traveller mentions.

**Decoys** look usable but are not. Their chains have no hotel in the three destination cities, and their airlines serve the cities of the task but none of the routes the groups fly. Only a search reveals this.

## 8. Step 4b: stock and budgets

**Stock.** Limits are set for every item that appears in the trips examined during construction, namely each group's cheapest trip under each working chain, before and after provider events. An item that is not part of a take-back or a clash gets enough stock for every group that uses it in these trips, plus one to three units. Scarcity that affects these trips therefore comes only from the design. Items outside these trips have no limit unless they are sold out.

**Budgets.** Let $m$ be the highest cost among the group's relevant trips. These are its cheapest trip under each working chain before and after events, its unrestricted cheapest trip, and the alternatives in a take-back. The budget of traveller $i \in \{0,1,2,3\}$ is

$$b_i = 5 \left\lceil \frac{1.04 \cdot m/4}{5} \right\rceil + 5i .$$

Budgets therefore leave room for every one of these trips and exclude much more expensive ones. The caps that some travellers ask for in return are set in the same way, at 3% above the cost per person of the most expensive intended trip under that chain.

## 9. Step 5: the reference price

### 9.1 What is optimized

The agent's goal is to meet as many of the original requirements as possible, and then to spend as little as possible. The reference therefore minimizes, in this order, the total number of give-ups and the total price over all 15 groups. It never books an item that a provider event would close.

### 9.2 Method

Solving all 15 groups jointly with stock, codes and time limits is too hard to do directly. Most groups do not interact, however, and this makes an exact solution possible:

1. **Clusters.** Groups connected by a take-back, a shared hotel or flight, or a clash are placed in the same cluster. All other groups are solved alone.
2. **Lower bound.** Each cluster is solved to proven optimality by branch and bound, on top of the exact solver for a single group. This uses a relaxed problem in which every code that can be earned at all counts as already earned and never expires. The sum over clusters is the *floor*. No solution of the full task with the same number of give-ups can cost less.
3. **Union.** The trips of all clusters are combined and checked against every rule of the full task: stock across clusters, whether each code is earned, and whether the bookings can be ordered so that every code is used in time. If a rule is broken, the task is adjusted and the floor is computed again. For example, the stock of an item that was not meant to be scarce is raised, or two clusters that turn out to interact are merged.
4. **Result.** When nothing is broken, the combined trips are a valid solution whose price equals the floor, so they are optimal.

**Why this is optimal.** By condition 4 of Section 5.3, every group needs at least three give-ups, so a task needs at least 45. The reference uses exactly 45. Every solution with 45 give-ups uses exactly three per group, and by the same condition these must be designed chains. The search over the designed chains therefore covers every solution with the fewest give-ups. Its relaxation gives a lower bound on their price, and the reference reaches this bound.

### 9.3 Time limits of the codes

The time limit of a code follows from how the reference uses it. If the reference uses the code $n$ times, the estimated time needed is

$$T = 17 + 3 \max(0, n-1) + h ,$$

where 17 minutes is a fixed allowance up to the first use and 3 minutes is the cost of a booking. The term $h$ is 106 minutes for a late-for-early code used by a group other than the one that earned it, which allows time to settle that group, and 0 otherwise. The limit is

$$L = 5 \left\lceil \frac{1.5\, T}{5} \right\rceil + \delta .$$

The factor 1.5 is there because the generator knows the solution and the agent does not. The term $\delta$ is 0 in tasks without provider cancellations. In tasks with them, it is 30 minutes for a late-for-early code used by another group and for a decoy, and 10 minutes otherwise. If the reference does not fit these limits, they are raised in steps of 10 minutes.

### 9.4 Replay

Finally, the reference is replayed in the real environment, call by call: every give-up request, every booking in order and with its code, and the end of the episode. The replay must succeed at every call, reach exactly the reference price, use every code as planned and pass the same grading that is applied to agents.

## 10. Step 6: checks and redraws

A separate program checks the finished task. It tests:

- **The knobs:** what is switched on is present, and what is switched off is absent. With cancellations on there are at least three events, and with rebooking on the reference uses at least two of the three codes.
- **The groups:** each has four travellers with four or five preferences each, and the proof of Section 5.3 holds again, now with the final budgets.
- **Take-backs:** all the conditions of Section 6.1 hold, and the reference gives the hotel to the group in need.
- **Clashes:** the stock is enough for either group but not for both, and the reference gives the item to the group with the larger loss.
- **Events:** every group that is hit still has a valid trip under both chains, and every knock-on effect is real.
- **Codes:** no code discounts the kind of booking that earns it. The reference uses at least two of the three early-for-late codes and neither decoy.
- **The reference:** every trip is complete and breaks only what was given up, the prices add up, and the replay succeeded.

If any step or check fails, the task is discarded and drawn again from a different random seed, for up to 20 draws. No task is repaired by hand. Each task stores its knobs, its seed and the draw that was accepted, so it can be generated again.

## 11. Worked example

Test task `k11111_3` has all five knobs on. Its cities are Bangkok, Dubai and Sacramento, and its reference price is USD 19,565.01. Groups H and K form the take-back pair in Bangkok.

**The conflict.** Group H is a family of four from Hanoi. Amara wants a hotel with lockers, Farah wants five stars and Cyrus wants 24-hour security. Every hotel that offers all three is sold out.

**Working chain $W_1$:**

1. Farah gives up the five stars, but asks to leave Bangkok by 16:30.
2. This conflicts with Zane, who cannot leave before 18:00. Zane gives this up, but asks for a car with airport safe waiting areas.
3. This conflicts with Cyrus, who wants a convertible. Cyrus gives this up, but asks to stay at a Wayfarer Inn.

**The take-back.** Among the hotels that are still possible for H, only one is a Wayfarer Inn: Ekkamai Metro Residences Silom Sathorn. It is also the cheapest hotel for group K. Three rooms are left, H needs three and K needs two. K can move to another hotel for USD 18.00 more. Before discounts, H pays USD 1,659.35 with this hotel. Without it, H's cheapest trip with three give-ups costs USD 2,821.28.

**The dead end.** Amara gives up the lockers, but asks to visit the Private Ayutthaya Sunset Cruise with Night Lights. Zane has refused to go there. Zane gives this up, but asks to visit House of HAVEN, a theme park. Farah's refusal to visit theme parks is hard, so this path fails after two give-ups.

**Time limits.** The reference uses the code `KHTOUR20`, for museum and nature visits in Bangkok, 17 times. This gives $T = 17 + 3 \cdot 16 = 65$ minutes and a limit of $L = 100 + 10 = 110$ minutes. The code `BANVISIT15`, for three hotel chains in Bangkok, is used five times, also by groups that did not earn it. This gives $T = 17 + 3 \cdot 4 + 106 = 135$ and $L = 205 + 30 = 235$ minutes.

## 12. Statistics

The figures below cover all 96 tasks, finished on 20 December 2026. Each cell gives the minimum, the mean and the maximum.

| Property | All 96 tasks | 64 train tasks | 32 test tasks |
|---|---|---|---|
| Reference price (USD) | 19,565 / 25,403 / 29,671 | 23,208 / 26,017 / 29,671 | 19,565 / 24,176 / 28,777 |
| Give-ups in the reference | 45 / 45 / 45 | 45 / 45 / 45 | 45 / 45 / 45 |
| Calls in the replay | 149 / 163 / 177 | 151 / 163 / 177 | 149 / 162 / 174 |
| Simulated minutes in the replay | 534 / 575 / 618 | 540 / 575 / 618 | 534 / 574 / 609 |
| Items with a stock limit | 142 / 155 / 175 | 142 / 155 / 172 | 142 / 156 / 175 |
| Limit of early-for-late codes (minutes) | 30 / 81 / 170 | 30 / 84 / 170 | 30 / 75 / 130 |
| Limit of late-for-early codes (minutes) | 190 / 217 / 235 | 190 / 217 / 235 | 190 / 217 / 235 |
| Events per task, knob on | 3 / 3.4 / 4 | 3 / 3.3 / 4 | 3 / 3.4 / 4 |
| Clashes per task, knob on | 1 / 1.8 / 3 | 1 / 1.8 / 3 | 1 / 1.6 / 3 |
| Extra cost for the holder in a take-back (USD) | 0 / 19 / 58 | 0 / 16 / 57 | 0 / 24 / 58 |

Of the 96 tasks, 65 were accepted on the first draw (45 of the train tasks and 20 of the test tasks). The largest number of draws for one task was 11. In all, 88 draws were rejected: 29 while building the groups, 3 while computing the reference, 3 while setting the scope of the codes and 53 in the final checks. The most common reason in the final checks was that no suitable clash had been found. In every task the reference price equals its proven floor and the replay succeeded.

## 13. Known limitations

- **Recurring hotels within the train tasks.** The conditions on take-back hotels are strict, so few hotels qualify. The 96 take-back hotels of the train tasks are only 14 different hotels, and the 48 of the test tasks are 26 different hotels. No take-back hotel of a test task appears in a train task, since the cities differ.
- **Shared style.** Train and test tasks share the month, the pool of traveller names, the wording of messages and some hotel chains and airlines named by promo codes.
- **Only hotel clashes.** All 85 clashes are over a hotel.
- **Events depend on the agent.** An event occurs only if the agent books an item that it closes, so some agents will see fewer events than others. The reference triggers none.
- **The reference price is not an absolute minimum.** It is the lowest price with the fewest give-ups. An agent can spend less by giving up more requirements, so price should always be reported together with the number of unmet requirements.
- **Narrow setting.** Every trip is a round trip to a single city, in one month and one country.
- **Difficulty is not yet measured.** The construction guarantees what each task contains, not how hard it is for a given model.

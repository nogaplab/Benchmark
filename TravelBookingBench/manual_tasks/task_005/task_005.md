# Hand-built task 005: fifteen groups in Osaka, Fukuoka and Naha

Started on 2026-12-03 (user: "we might need to expand this to 15 groups ... copy the current task and add 8 more groups").

- **Task file:** `task_005.json`, so far a copy of `manual_tasks/task_004/task_004.json` (task 004, 7 groups, as it was on 2026-12-03, with the reference of $18,494.43), with `task_id` `manual_task_005` and `hidden.built_from`. Task 004 stays as it is.
- **Status (2026-12-04): all 15 groups and the new links are in `task_005.json`; the reference is not solved yet.** The 8 new groups (H to O) were built (plan step 2) and proven (step 3: for each, every set of its give-ups checked; none of fewer than 5 has a plan, and every set that has one holds one of its two chains; O again with its cities in either order, since nothing fixes its order). The links (step 4) are in section 3. `src/check_task_005.py` passes everything but the reference (which needs step 5), the full check included: every set of give-ups of all 15 groups, with the budgets as written (the fewest that work is 5 in every group, and each set that works holds one of its chains).
- **Status (2026-12-06): the codes were changed** (section 4): no code discounts the kind of booking that earns it any more, and every time limit is 1.5 times what an agent needs (1.2 earlier on 2026-12-06, 2 before), plus the room for an event. The first model run (2026-12-05) was on the old codes and the old prompt, and without a reference.
- **Reference (2026-12-06): $35,092.18, proven the cheapest, by design** (section 5). It costs exactly the floor: the four clusters {I}, {O}, {A, B, H, C, D, M} and {E, F, G, J, K, L, N}, each solved exactly with every code as if earned, and their union breaks no rule of the task. Replayed through `run_episode.py`: all 75 give-ups agreed, all 168 bookings made, all 94 code uses accepted in time, no provider event set off, total $35,092.19 (a cent of rounding), and the grader finds every group complete with nothing unmet beyond the reference. 879 minutes on the clock.
- **`check_task_005.py` passes on the changed task (2026-12-06)**, every check: in all 15 groups the fewest give-ups that work is still 5 and every working set holds a chain; every reference plan is complete, meets everything and can be booked.
- **Second model run (2026-12-06, Opus 5.5 medium, the new prompt, the new codes; `runs/manual_task_005_20261206_031918_opus-medium-sub/`): 1 group of 15 passed (J), 0 of 6 cross-group links met.** It finished after 43 of 500 steps with 12 trips incomplete, and no code discount is left in the final trips. J is the reference trip without its codes (+15.3%). Full report: `docs/RUN_REPORT_TASK_005_20261206.md`.

## 1. Decisions

Asked and answered on 2026-12-03:

1. **Where the new groups go:** the same 3 cities, Osaka, Fukuoka and Naha, in October 2027, like the first 7 groups. More groups compete for the same hotels, flights and tickets, so clashes and provider events can touch more groups.
2. **Links:** scaled up and mixed: about as many again as task 004 has (it has 3 shared-item preferences, 5 clashes, 5 provider events and 19 promo codes): about 3 more shared-item preferences, about 4 more clashes, 2 or 3 more provider events and more codes, some of them between a new group and one of the first 7, so that the agent has to move across the whole task.
3. **Structure of each new group:** the same as the first 7: the hotels that meet all of a group's requirements in one city are sold out; three travellers each hold a requirement on that hotel; giving up two of them starts a working chain of 5 give-ups, the third a dead end. Each chain is proven to be the only way with 5 (no set of fewer give-ups works).

The rules in `CLAUDE.md` apply as for task 004: capacity limits set for this task, clashes leave enough for one of the two groups only (hotels and flights; attraction clashes are per day), a requirement shared by two groups is never part of a chain, code time limits are twice what an agent needs plus room for an event (1.2 times since 2026-12-06, section 4), provider events are set to disturb as much as possible.

**The 8 new groups** (outlined on 2026-12-03; built from these outlines by task 004's builder):

| Group | Who | From | Cities | Dates | Links planned |
|---|---|---|---|---|---|
| H | 4 friends | Tokyo | Osaka | 6–9 Oct | |
| I | a family of 4 | Seoul | Osaka | 3–8 Oct | |
| J | 4 colleagues | Hong Kong | Fukuoka | 7–11 Oct | the same visit as K |
| K | 4 friends | Shanghai | Fukuoka | 9–12 Oct | the same visit as J |
| L | a family of 4 | Seoul | Naha | 8–13 Oct | |
| M | 4 friends | Hong Kong | Osaka, then Fukuoka | 4–10 Oct | the same Osaka→Fukuoka flight as C (old; first planned with D, section 3) |
| N | a family of 5 | Tokyo | Fukuoka, then Naha | 6–12 Oct | the same hotel as E (old) for the first 2 nights, in Fukuoka |
| O | 4 colleagues | Shanghai | Naha, then Osaka | 5–10 Oct | |

Group N was first to share a hotel in Naha with F. A same-hotel preference is for the first nights of both trips (`cross_group.py`), and F starts in Fukuoka, the city of its sold-out hotels, where a shared hotel would be part of its chains. Of the first 7 groups only E starts in a city that is not its sold-out one, so N shares with E: N's sold-out hotels are in Naha, and N starts on 6 October, as E does.

Group I was first a family of 5 (a second child, Lily). With 5 travellers each needing their own facilities at the places they visit, in Osaka alone, the builder found no room for the chains' steps in hundreds of tries, so I is a family of 4, arranged like task 004's group B. The two families of 5 (E and N) visit two cities.

## 2. Plan

1. Outline the 8 new groups (cities, dates, members, rooms, the sold-out hotel and its three requirements, both chains and the dead end), in the format of task 004's outlines.
2. Build each group with the same builder as task 004 (the requirements of every traveller on every field, the chains, the sold-out hotels), in the world of the first 7 groups (their sold-out hotels and events stay).
3. Prove each new group: every set of its give-ups checked; the fewest that work is 5, and each such set holds one of its two chains.
4. The new links: shared-item preferences, clashes and capacity limits, provider events, promo codes and their time limits.
5. Solve the whole task (15 groups) for the reference with `task_solver.py` (its answer while it runs is written as it goes; the whole solve may take hours), replay it through the episode runner, and grade the replay.
6. Before running an agent: the step limit (the reference alone will take about 250 calls). Set to 500 for the first run (2026-12-05, Opus 5.5 medium), which ran before the reference existed.

## 3. The links as built (2026-12-04)

How the plans were found (`s5_stage4.py` in the build scripts): groups tied by shared items were solved together, every combination of their shared options tried, each group on each of its two chains: {C, D, M} (X-1 hotel, X-6 flight), {E, F, N} (X-2 flight, X-5 hotel), {A, B} (X-3), {J, K} (X-4); the others alone. Every code of the task counted as earned, since task 004's group D fits its budget after the events only with codes (as task 004's reference does); the stored plans are the same options without codes.

**The shared-item preferences** (in the opening message of a traveller of the new group):

| Preference | Groups | Said by | Before the events | After the events |
|---|---|---|---|---|
| X-4, the same visit to Fukuoka#46 | K and J | Ivy (K) | 10 October | 11 October (the only day left) |
| X-5, the same hotel for the first 2 nights, in Fukuoka | N and E (old) | Ana (N) | Fukuoka#88 | Fukuoka#96 (16 of 1,280 combinations with E's flight with F work) |
| X-6, the same flight from Osaka to Fukuoka | M and C (old) | Ahmed (M) | EE 9384, 7 October | US 2423, 7 October (22 of 980 combinations work) |

X-6 was first planned with D. Counted with codes, only 5 of 1,260 combinations of D's hotel with C and D's flight with M work after the events, and the cheapest is at Osaka#144, which has 3 rooms a day (task 004's A–B clash): C needs 4, so C and D can never share it. With C, 22 combinations work. Osaka#144 is left out of C's and D's options for the same reason.

**Provider events** (three new ones, 8 in all; each closes a shared item, so the agent has to move two groups together, one of them old):

| Event | Closes | Groups hit | After calls |
|---|---|---|---|
| flight-grounded | EE 9384, every day | M and C (X-6) | 6 |
| tour-cancelled-fukuoka | Fukuoka#46 on 10 October (the power cut closes it on 9 October) | J and K (X-4) | 9 |
| hotel-flood | Fukuoka#88, every day | N and E (X-5); E is also hit by the power cut and the typhoon | 12 |

The power cut's knock-on (group E: losing Fukuoka#18 on 9 October takes Fukuoka#9 with it) depends on E's plan: E's cheapest plan now visits Fukuoka#9 at 13:00, where another place can replace Fukuoka#18 that morning. Closing those places too left E no plan for the day at all, so E's stored plan before the events is one of the same price ($3,879.14) with task 004's visits that day (Fukuoka#9 at 11:00, Fukuoka#18 at 15:00), and the knock-on holds again.

**Clashes** (hotels and flights; attraction clashes were looked for too, and each would cost both groups nothing, since every group can move its visit to another day):

| Item | Groups | Left a day | What each loses without it |
|---|---|---|---|
| hotel Fukuoka#171 (all its rooms: F takes 2 twins, J 4 singles) | F and J | 4 rooms | F $17.34, J $271.72 |
| flight UW 7194, 13 October | F and L | 4 seats | F $417.09, L $219.22 |
| hotel Osaka#144 (task 004's A–B clash) | A, B and H | 3 rooms (A needs 2, B 3, H 2) | H $123.50; enough for any one of the three, not for any two |

Only two new pairs share a hotel or flight in their plans, both with F; H's plans use task 004's clash hotel, so that clash now has three groups.

**Promo codes** (9 new, 28 in all; time limits as in task 004: twice what an agent needs, plus 10 minutes for a group's own code and 30 for another's):

| Code | Earned by | Applies to | Discount | For | Limit |
|---|---|---|---|---|---|
| XAHOME20 | a flight of XA | flights of XO | 20% | H (own) | 45 min |
| RABACK15 | RA | EP | 15% | K (own) | 45 min |
| YMHOME15 | YM | ND | 15% | N (own) | 45 min |
| VTBACK15 | VT | LC | 15% | O (own) | 45 min |
| KESTRELFLY15 | a Kestrel hotel (L, O) | flights of LT (I, M) | 15% | another group | 330 min |
| LOTUSNAHA12 | a Lotus Lane hotel (M) | hotels in Naha | 12% | other groups | 340 min |
| HAKATASTAY15 | Fukuoka#88 only (X-5's hotel) | visits in Naha | 15% | other groups; stops working at hotel-flood, and its discounts are taken back | 340 min |
| ZPSAPPORO20 | ZP | hotels in Sapporo | 20% | no one | 45 min |
| CRVELMORA25 | CR | Velmora hotels | 25% | no one | 320 min |

**Budgets** of the new groups as in task 004: per traveller 4% above the dearest working chain per person (before or after the events, or the plan the searches show), rounded up to $5, plus $5 per traveller in turn; the caps asked in return 3% above their own chain. No old group's budget had to change.

**Capacity limits:** task 004's 117 kept; 17 raised where new groups need the same items; 95 added for the new groups' items (212 in all).

## 4. Promo codes changed (2026-12-06)

Asked by the user on 2026-12-06, after the first Opus 5.5 run, in which no code came near its time limit and the agent never had to leave a group to use one: "shorten to 1.2 for starters, and also make the promo codes for a different kind of resource ... dont give it for the same kind of resource".

**Time limits:** 1.2 times what an agent needs (was 2), rounded up to 5 minutes, plus the room for an event as before (10 minutes for a group's own code, 30 for another's). A group's own code: 35 minutes (was 45; XATOUR20 40 for its 3 visits); another group's: 205 to 295 minutes (was 320 to 465). The values before are in `codes_design` (`limit_2026_12_04`).

**Raised to 1.5 times the need (user, 2026-12-06, after the second Opus run):** a group's own code 40 minutes; another group's 250 to 310 minutes, OSAKADRIVE20 420. The 1.2 limits are in `codes_design` (`limit_2026_12_06_x1_2`). The reference does not change: longer limits only relax the timing, and its floor ignores the timing anyway. In the second run no code use came late; the discounts were lost to cancelled earning bookings, full hotels and bookings made before the code was earned.

**Codes for another kind:** the 11 codes that discounted the kind of booking that earned them now discount another kind, chosen so that the groups they were meant for still book it (from each group's plan after the events). The ones whose names said "back", "home", "return" or "fly" were renamed.

| Was | Now | Earned by | Applies to now (was) | Meant for |
|---|---|---|---|---|
| TFBACK20 | TFDRIVE20 | flights of TF | cars in Osaka (flights of YY) | C (own) |
| EZHOME15 | EZSTAY15 | EZ | hotels in Naha (JH) | G, O (own) |
| ZKRETURN15 | ZKSTAY15 | ZK | hotels in Fukuoka (UW) | F (own) |
| XAHOME20 | XATOUR20 | XA | visits in Osaka (XO) | H (own) |
| RABACK15 | RADRIVE15 | RA | cars in Fukuoka (EP) | K (own) |
| YMHOME15 | YMSTAY15 | YM | hotels in Fukuoka (ND) | N (own) |
| VTBACK15 | VTDRIVE15 | VT | cars in Osaka (LC) | O (own) |
| BNFLY25 | BNSTAY25 | BN (B's flight) | hotels in Osaka (flights of DG, A's) | A and every group in Osaka |
| XKFLY15 | XKDRIVE15 | XK (A's flight) | cars in Fukuoka (flights of JW, D's) | D |
| EASYREST12 | EASYREST12 | an Easyrest Inn hotel | cars in Fukuoka (hotels in Fukuoka) | (XKDRIVE15 and RADRIVE15 give more) |
| LOTUSNAHA12 | LOTUSNAHA12 | a Lotus Lane hotel (M's) | visits in Naha (hotels in Naha) | groups in Naha (HAKATASTAY15 gives more until the flood) |

A city-wide code for a group's own booking can be used by any group that books there in time; that is part of the race. Group D's stored plan after the events used XKFLY15 and EASYREST12, so it no longer prices as stored (noted in the task file); the reference replaces it.

## 5. The reference by design (2026-12-06)

The method is in `docs/BOOKING_LAYER_PLAN.md`, "The reference by design" (user, 2026-12-06: "go ahead with the design approach"). Scripts: `floor_005.py` (the floor and the check of the union), `finish_005.py` (code limits from the reference's use, the check again, the writing), `replay_005.py`.

**Round 0** (the codes of section 4): clusters {I}, {O}, {A, B, H}, {C, D, M}, {E, F, G, J, K, L, N}; floor $34,762.33. The union broke 9 rules, each a coupling no one had planned:

| Broken | Fixed by |
|---|---|
| attraction Osaka#163 on 6 Oct (D, O), flight TF 6214 on 5 Oct (C, O), flight LT 0717 on 8 Oct (A, I): over the limit | each raised to 8 (room for both groups) |
| attraction Osaka#165 on 7 Oct (B, D): task 004's designed clash, between two clusters | kept; the two Osaka clusters solved as one, {A, B, H, C, D, M} |
| EZSTAY15 used by 6 groups, earned by no booking (no plan flies EZ) | renamed TOSTAY15, earned by TO (G's and O's flight TO 1844) |
| KESTRELFLY15 used by A, I, M, earned by no booking (no plan stays at Kestrel) | renamed QUILLONFLY15, earned by a Quillon hotel (O's in Naha) |
| LOTUSNAHA12 used 14 times, earned by no booking (no plan stays at Lotus Lane) | renamed JTNAHA12, earned by JT (M's flight) |
| XKDRIVE15 used by D, earned by no booking (A flies BZ, not XK) | renamed BZDRIVE15, earned by BZ |
| XATOUR20 used 41 times (every visit in Osaka); 14 fit in its time | only for Osaka#5, H's dearest visit |

**Round 1:** floor $35,092.18; the union broke one rule: attraction Osaka#184 on 7 Oct (D, O), 7 left; raised to 8. **Round 2:** the Osaka cluster solved again (the same $11,767.01); the union breaks nothing.

**Floor by cluster:** I $2,352.35; O $2,667.85; {A, B, H, C, D, M} $11,767.01; {E, F, G, J, K, L, N} $18,304.97.

**Code limits from the reference's use** (`finish_005.py`): a code used only by the group that earns it is that group's own, any other another group's; 1.2 times the need (1.5 since the second run: see section 4), plus the room for an event. At 1.2: TFDRIVE20 (C earns, 6 groups use) 225 min; TOSTAY15 (G earns, 6 groups) 225; ZKSTAY15 (F earns, E and N use) 210; MVDRIVE25 220; OSAKADRIVE20 (C earns, 39 uses by 8 groups) 345; XATOUR20 (H's own) 35; RADRIVE15 (K earns, D uses) 205; YMSTAY15 (N earns, 6 groups) 225; QUILLONFLY15 (O earns; A, I, M use) 215. 15 limits were added for items only the reference books.

**In the reference:** 94 code uses. Each group gives up one of its chains (5 give-ups; O 4 unmet, since one of its give-ups is met anyway).


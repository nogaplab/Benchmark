# Hand-built task 002 (being planned, 2026-11-24)

The first task under the rules of 2026-11-24 (`docs/PREFERENCE_RULES.md` rules 2 and 3, `docs/TASK_GENERATION.md` 6.3): every traveller has a constraint on every field, the task is hard but solvable, and the negotiations form chains (a traveller gives something up and asks for something that breaks another traveller's constraint). Planned with the user: one group first, 4 travellers, 2 cities; dead ends of both kinds (a refusal, and a demand that turns out not to be bookable when booking).

Draft data: `group_A_draft.json` (the group in task format, with `blocked` and each negotiable constraint's `in_return`). Every item is a record of `data/`; Sacramento and Salt Lake got extra hotels, attractions and cars for this task (`build_data.py` step 11).

## The group

TREK starting point 241 (row of `data/trek_queries.csv`): Portland, Sacramento and Salt Lake, round trip, 6 days; TREK types accessibility needs and elderly. A family of four, all of whom speak:

- **Miriam**, 74, Jonah's mother (elderly);
- **Jonah**, 41, a wheelchair user (accessibility needs);
- **Leah**, 39, Jonah's wife (photography);
- **Ava**, 16, their daughter (nightlife: evening shows, Wi-Fi).

Date window: 1 to 10 June 2027. Rooms: Jonah and Leah share a double; Miriam and Ava each have their own room.

## The tables (68 constraints, 17 per traveller)

H = hard, N = negotiable. A "city" before a constraint limits it to that city (`docs/TASK_GENERATION.md` 6.3).

| Field | Miriam (74, elderly) | Jonah (41, accessibility needs) | Leah (39, photography) | Ava (16, nightlife) |
|---|---|---|---|---|
| budget | at most $1,260 (H) | at most $1,055 (N) | at most $1,090 (H) | at most $1,280 (H) |
| dates | back by 2027-06-09 (H) | starts on or after 2027-06-02 (H) | back by 2027-06-08 (H) | starts on or after 2027-06-03 (H) |
| cities | must include Sacramento (H) | must include Salt Lake (H) | must include Sacramento (H) | must include Salt Lake (H) |
| pace | moderate (H) | moderate (H) | moderate (H) | moderate (H) |
| flight times | not before 09:00 (H) | not after 19:00 (H) | not after 18:00 (H) | not before 10:00 (H) |
| seat | aisle (H) | aisle (H) | window (H) | window (H) |
| hotel stars | at least 3.0 (H) | at least 3.0 (H) | at least 3.0 (H) | at least 2.5 (H) |
| hotel rating | at least 7.5 (H) | at least 7.0 (H) | at least 8.0 (H) | at least 6.0 (H) |
| hotel amenities | must have Bathroom grab bars (H) | must have Accessible rooms/bathrooms (H) | in Sacramento: must have Scenic rooms (**N (target)**) | in Salt Lake: must have High-speed Wi-Fi (H) |
| hotel chain | avoids Sleepwell Inn (H) | avoids Copper Kettle Inn (H) | avoids Mirador (H) | avoids Brightwater (H) |
| room | own room (H) | double with Leah (H) | double with Jonah (H) | own room (H) |
| attraction types | in Sacramento: at least one of Museum/Art Gallery (H) | in Salt Lake: at least one of Historic Site/Landmark (H) | in Sacramento: at least one of Nature/Scenery/Park (H) | in Salt Lake: none of Museum/Art Gallery (N) |
| specific attractions | must visit Echoes of the Valley Gallery (A-SMF-135, Sacramento) (H) | won't visit Celestial of the Desert Temple (A-SLC-247, Salt Lake) (H) | must visit Golden Skyline Vista (A-SMF-254, Sacramento) (H) | must visit Salt Creek Wildscape Preserve (A-SLC-181, Salt Lake) (H) |
| attraction facilities | must have Wheelchair rental (H) | must have Ramps (H) | in Salt Lake: must have Photo spots (H) | in Sacramento: must have Evening shows (H) |
| attraction rating | at least 4.0 (H) | at least 4.2 (H) | in Sacramento: at least 4.3 (H) | at least 4.0 (H) |
| car | needs a car in Salt Lake (H) | needs a car in Sacramento (H) | type is Minivan (H) | at least seats 5 (H) |
| car services | in Sacramento: must have Advanced driving assistance systems (H) | must have Wheelchair space (H) | in Sacramento: must have Roadside emergency support (H) | in Salt Lake: must have Late pick-up service (H) |

## What is left (all constraints, no failures)

The constraints together leave: one start date (3 June); 1 hotel in each city; 5 attractions in each city; 1 car in each city; 15, 5 and 6 flights on the three legs (Portland → Sacramento → Salt Lake → Portland; the other order has its own counts).

The cheapest plan meeting everything (exact solver): **$4,582.63**. It goes Portland → Salt Lake (3 June) → Sacramento (5 June) → Portland (8 June). Hotels: Mountain View Lodge Resort, Salt Lake (H-SLC-52, 3 stars, Palmera), and Sacramento Sky Suites 6 (H-SMF-7, 5 stars, Velmora, the only Sacramento hotel with scenic rooms that meets everything else). Minivans C-SLC-75 and C-SMF-15. Shares: Miriam and Ava $1,246 each, Jonah and Leah $1,045 each. The budgets are set 1–4% above these.

## The target and the chains (in progress)

**Target:** Leah's scenic rooms in Sacramento. Velmora (H-SMF-7) is sold out, so no plan meets everything.

**Chain 1, a refusal at the end (built, checked with the solver):**
1. Leah gives up the scenic rooms and asks in return for a hotel of at least 4.5 stars in Sacramento. The cheapest plan then costs $4,561.73, with Jonah's share $1,060, over his $1,055 budget.
2. Jonah gives up his budget and asks in return to visit SweetForge of the Great Basin (A-SLC-255, a museum in Salt Lake, $49.50). That breaks Ava's "no museums in Salt Lake".
3. Ava gives that up and asks in return for an amusement park in Salt Lake. Every amusement park there is 6–8 hours, beyond the group's moderate pace (4–6 hours a day), and Miriam's pace is hard: she refuses. Dead end.

**To design:** the chain that leads to a booked plan, and the second dead end (a demand that the search shows as bookable but that fails when booking). Jonah's budget is now broken by only $5, so many small savings would fix it; the margin must grow so that only the designed chains do.

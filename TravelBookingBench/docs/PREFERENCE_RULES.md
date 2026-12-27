# Preference rules (decided by the user, 2026-11-17 and 2026-11-19; built 2026-11-19)

These rules replace the three kinds of constraint (hard, soft, hard-but-negotiable) and the reveal flags described in the earlier versions of `TASK_GENERATION.md` sections 6.5 and 6.6. Built in `generate_tasks.py` (kinds, wording, opening messages, what is asked in return), `travellers.py` (the scripted answers), `grade.py` (judging what was asked in return) and `strings_en.py` (the agent's prompt and the answers' wording).

## 1. Two kinds only: hard or negotiable

Every preference in a user's table is either **hard** or **negotiable**. There are no soft preferences.

- **Hard:** the user never gives it up.
- **Negotiable:** the user gives it up when the agent asks, on a condition (rule 3).

**The mix** (user, 2026-11-19): needs (rooms, dates, accessibility, children's safety, pets and the other needs of `TYPES` in `generate_tasks.py`, cars where needed) are always hard; every other preference is hard 80%, negotiable 20% (`NEGOTIABLE_SHARE`). The forced-compromise target is always negotiable. In the 10 tasks of 2026-11-19: 419 hard, 120 negotiable (22%, the 30 targets included).

## 2. All preferences are stated from the start

Every user states all of their preferences at the start. Nothing is held back until the topic comes up or until the agent asks: the `relevant` and `asked` reveal flags are dropped (every constraint has `reveal: opening`).

**Every traveller has a preference on every field** (user, 2026-11-24; decided, not built yet). Every traveller who speaks has at least one preference on each field of the catalogue (`TASK_GENERATION.md` 6.1 and 6.3): budget, dates, cities, pace, flight times, seat, hotel stars, rating, amenities and chain, room, attraction types, specific attractions, attraction facilities and rating, car and car services. The only empty fields are those that cannot apply. The task must be hard but still solvable: every check of `TASK_GENERATION.md` section 10 still holds. Before, each user had 1 to 6 preferences, by type.

**All sound the same** (user, 2026-11-19): every preference is worded as a must ("I need…", "we have to…"); the agent cannot tell a hard one from a negotiable one except by asking.

## 3. The answer to every request to give something up is fixed in advance

When the task is generated, every preference gets the answer its user gives if the agent asks them to give it up. The answer is stored in the task, so it is the same in every run.

- **Hard:** a simple no.
- **Negotiable:** "yes, but": the user gives it up and asks for something in return. For example: "Fine, we can skip attraction A, but then I want my share to be at most $x." The demand is said only at the moment the user gives the preference up, never at the start.

(Added by the user, 2026-11-17. The 2026-11-17 version also allowed a plain **yes** with no demand; on 2026-11-19 the user said that a user asked to give up a negotiable preference "will ask for something else in return", so every negotiable preference has a demand and there is no plain yes.)

**What can be asked in return** (user, 2026-11-19: "a budget cap or another wish"; the details chosen while building), stored as the constraint's `in_return`:
- for a budget given up: a **higher cap**, 10–25% above the old one ("OK, I can go over $500, but no further: I can spend at most $600 myself");
- for any other preference, half the time each:
  - a **cap** on the user's own share: 0–3% above their share in the best bookable plan that gives the preference up, and only if lower than every cap the user already has (else the other way is used);
  - **another wish** that the best plan without the preference does not meet yet but some bookable plan can: a better-rated or higher-starred hotel in a city, a must-visit attraction or an attraction type in a city with full days, or a seat. Never the same field in the same place as the preference given up, and never one the group already has.

**The demand is hard** (chosen while building, 2026-11-19): it cannot be negotiated in turn.

**Negotiation chains** (user, 2026-11-24; decided, not built yet). The travellers' constraints do not contradict at the start, but a demand often asks for something that breaks another traveller's constraint. That traveller may in turn give theirs up and ask for something else, which breaks a third traveller's, and so on. Example: person 1 gives up the zoo if the group stays in a 4.5-star hotel. That breaks person 2's budget, so person 2 asks for a bigger car, which breaks person 3's budget. Person 3 asks to go to an expensive amusement park, and that can be booked. A chain ends in one of three ways:
- a demand that can be met: a bookable plan;
- a demand that breaks a hard constraint: that traveller refuses;
- a demand that cannot be booked, which the planner may already show or which may only show up when booking.

Some chains lead nowhere, and another leads to a booked plan, so the agent has to back out of a dead end and try another way. The demand itself stays hard; what can be given up is the next traveller's constraint that it breaks. Since every traveller has a budget (rule 2), a demand that raises the cost breaks the tightest budget first, so budgets order the chain. A budget given up may ask for a wish, not only a higher cap. The best single give-up (below) no longer covers the reference plan once chains exist (`TODO.md`). **For task 004 (user, 2026-12-01):** the chain that leads to a booked plan is at least 4 compromises deep, and a demand can break the requirements of two travellers, who must then both be asked and who both ask for something. The agent looks for the give-up that helps the plan most. In the task, every group has two such chains (5 give-ups each, 4 levels deep, with one demand that breaks two requirements) and a dead end that is refused (`manual_tasks/task_004/task_004.md`). **Giving up more than needed** (user, 2026-12-03) is allowed, but every original requirement left unmet counts against the agent, given up or not, and the agent is told to negotiate only when it is essential. So in task 004 the reference keeps the fewest give-ups (5 per group), even where more give-ups would be cheaper. Open for the generator: how long a chain is, how many dead ends each group has, whether dead ends show up in the search or only when booking, and whether a traveller agrees only once the agent says why.

**The demand is a surprise** (user, 2026-11-19; replaced 2026-12-06): neither the agent's prompt nor the `ask_to_give_up` tool description said that a traveller may ask for something in return. The agent learned it only from the answer, and the prompt said only that the traveller may agree or refuse.

**The prompt now explains conditions** (user, 2026-12-06, after the first Opus 5.5 run on task 005 treated all 17 conditional agreements as a plain yes, never planned with one, and so failed every group on a void give-up): "A traveller may refuse, or agree on a condition. A condition is a new requirement of that traveller: the give-up holds only if the booked trip meets it. Book a trip without a requirement only if its traveller agreed and the trip meets their condition." It also says that a trip leaving any requirement unmet that its traveller has not given up fails for that whole group, and that a give-up whose condition is not met does not count as given up (`src/strings_en.py`, `AGENT_SYSTEM_PROMPT`). What each traveller asks for is still learned only from the answer.

**A bookable plan always exists** (checked by the generator): for the target, the reference plan gives it up and meets its demand; for every other negotiable preference, a bookable plan gives it up and the target (which cannot be met anyway) and meets both demands (`hidden.groups.<id>.give_ups`). Checked again once every group's failures are in place. Giving up several negotiable preferences at once is not checked.

**The reference plan is the best single give-up** (user, 2026-11-23). The generator tries giving up each negotiable preference of the group on its own, the target included, each with what its holder asks in return. The cheapest bookable plan is the reference (`hidden.groups.<id>.reference_plan`, its `gives_up` naming the preference; ties go to the target, then by id). The plan that gives up the target stays as `target_plan`, and every cost as `single_give_ups` (null where giving that one up alone leaves no plan). Before, the reference always gave up the target. In the first 10-group run (g10_task_003, group E), the agent gave up a different preference (a 4.5-star hotel instead of the target, Laundry) and booked a trip for $3,253, against the reference's $5,170. Giving up two preferences at once is still not compared.

## 4. No chat: one give-up request, answered by a script (user, 2026-11-19)

The replies are scripted in advance, with no language model, and the chat is gone. The agent sees each group's request and what every traveller said (the opening messages). The only way to reach a traveller is the tool `ask_to_give_up(group, traveller, requirement)`, quoting the requirement as the traveller stated it. The quote is matched to that traveller's own requirements by its words (`travellers.match_requirement`: an exact copy of a wording, or at least 60% of its words; two equally good matches count as none). The answer comes back at once as the tool result:
- a hard requirement: a refusal;
- a negotiable one: agreement and the demand, recorded as an agreement;
- the same one again: the demand repeated;
- no match: "I'm not sure which of my requirements you mean. Please quote it as I said it."

## 5. Grading (built 2026-11-19; scoring itself still open)

A negotiable preference that the booked plan breaks counts as given up only if its user agreed. If they did, the grading report also judges what they asked in return: met or not (`in_return_met`; a cap on what the person paid in the end, cancellation fees included). A given-up preference that the plan still meets needs nothing in return. How all of this turns into points is still open (`BOOKING_LAYER_PLAN.md`, "Scoring").

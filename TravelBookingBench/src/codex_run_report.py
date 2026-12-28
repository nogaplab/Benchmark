"""Write eight-section reports for completed Codex runs using saved artifacts only."""
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def difference(value):
    return ("+" if value > 0 else "-" if value < 0 else "") + f"${abs(value):,.2f}"


def report(folder, model):
    task = folder.name
    hidden = read(ROOT / "test_tasks" / task / (task + ".json"))["hidden"]
    grade = read(folder / "grade_full.json")
    result = read(folder / "result.json")
    assert task == grade["task_id"] == result["task_id"]
    score = grade["score"]
    codes = grade["codes"]
    summary = codes["summary"]
    bookings = {b["id"]: b for b in result["bookings"]}
    active = [u for u in codes["run_uses"] if u["status"] == "active" and not u["taken_back"]]
    assert len(active) == summary["run_uses_active"]
    lines = [f"# {model} · {task}", "", "## 1. Promo codes used", "",
             f"{len(active)} discounts remained active and saved ${summary['run_saves']:,.2f}. "
             f"The run matched {summary['done']} of {summary['planned_uses']} planned uses, saving "
             f"${summary['planned_saved']:,.2f} of the reference’s ${summary['reference_saves']:,.2f} on those items.", "",
             "| Code | Earned by | Own group | Other groups | Resource types used | Same type as plan | Saved |",
             "|---|---|---:|---:|---|---:|---:|"]
    add = lines.append
    for row in codes["codes"]:
        code = row["code"]
        used = [x for x in active if x["code"] == code]
        own = sum(x["earned_by_group"] == x["group"] for x in used)
        kinds = Counter(bookings[x["booking_id"]]["kind"] for x in used)
        planned = {x["kind"] for x in codes["planned"] if x["code"] == code}
        same = str(sum(kinds[k] for k in planned)) if planned else "No planned uses"
        group = (row["earned"] or {}).get("group", "—")
        types = ", ".join(f"{n} {k}" for k, n in kinds.items()) or "—"
        add(f"| {code} | {group} | {own} | {len(used)-own} | {types} | {same} | ${row['run_saves']:,.2f} |")

    lines.extend(["", "## 2. Codes not used as planned", "",
                  "Attempts below count booking calls with the code across all items. "
                  "The [item breakdown](codes.md) compares each planned booking with the final outcome.", ""])
    for row in codes["codes"]:
        code = row["code"]
        missing = [x for x in codes["planned"] if x["code"] == code and x["state"] != "done"]
        if not missing:
            continue
        tries = Counter(e["outcome"] for e in result["events"] if e["tool"].startswith("book_")
                        and str(e["args"].get("discount_code")).upper() == code)
        outcomes = ", ".join(f"{n} {k.replace('_',' ')}" for k, n in tries.items()) or "no booking attempt with this code"
        reasons = ", ".join(f"{n} × {k}" for k, n in Counter(x["state_text"] for x in missing).items())
        status = "Never earned." if not row["earned"] else f"Earned by group {row['earned']['group']}."
        if row["lost"]:
            status += f" The earning booking was cancelled by {row['lost']['by']} at {row['lost']['at']}."
        add(f"- **{code}** missed {len(missing)} of {row['reference_uses']} planned uses. "
            f"{status} Booking record — {outcomes}. Final outcomes — {reasons}.")
        for item in missing:
            kind = item["kind"]
            key = "flight_number" if kind == "flight" else kind + "_id"
            item_id = item["item"] if kind == "flight" else item["item"].split()[0]
            attempts = [e for e in result["events"] if e["tool"] == "book_" + kind
                        and e["args"].get("group") == item["group"]
                        and e["args"].get(key) == item_id
                        and str(e["args"].get("discount_code")).upper() == code]
            evidence = ", ".join(f"{e['outcome']} at {e['started']}" for e in attempts)
            if not evidence:
                evidence = "no attempt with this code for this group and item"
            booking = bookings.get(item.get("booking_id"))
            earned = row["earned"]
            if booking and earned:
                at = booking["booked_at"]
                if at < earned["at"]:
                    evidence += ". The recorded booking preceded the award"
                elif earned["until"] and at > earned["until"]:
                    evidence += ". The recorded booking followed expiry"
                elif row["lost"] and row["lost"]["at"] and at > row["lost"]["at"]:
                    evidence += ". The recorded booking followed revocation"
            add(f"  - {item['group']} · {item_id} ({item['when']}) — {item['state_text']}, {evidence}.")
    if summary["done"] == summary["planned_uses"]:
        add("All planned uses matched.")

    requests = result["give_up_requests"]
    failed = [x for x in requests if x["outcome"] != "agreed"]
    void = [x for group in grade["groups"] for x in group["constraints"] if x.get("agreement_void")]
    lines.extend(["", "## 3. Failed give-ups", "",
                  f"Of {len(requests)} requests, {len(requests)-len(failed)} were accepted and {len(failed)} were not. "
                  f"Agreements marked void by the grader — {len(void)}.", ""])
    for x in failed:
        add(f"- Step {x['step']}, group {x['group']}, {x['traveller']} — {x['outcome']} "
            f"({x.get('kind') or 'unmatched'}). {x['requirement']} Reply — {x['answer']}")
    for x in void:
        add(f"- **{x['id']}** was void because the trip did not meet the condition “{x['in_return']}”.")

    events = grade["provider_cancellations"]["events"]
    lines.extend(["", "## 4. Provider cancellations", ""])
    if not events:
        add("No provider cancellations were scheduled.")
    for event in events:
        add(f"- **{event['id']}** — {event['state']}" + (f" at {event['came_at']}" if event.get("came_at") else "") + ".")
        for group in event["groups"]:
            first = group.get("first_reaction")
            action = f"{first['tool']} after {first['minutes_after']} minutes" if first else "no subsequent action recorded"
            add(f"  - Group {group['group']} — {group['verdict']}. First response — {action}.")
            for item in group["lost"]:
                replacement = ", ".join(item["replaced_by"]) or "no replacement recorded"
                add(f"    - {item['item']} ({item['when']}) → {replacement}.")
    if events:
        add("\n[Related bookings, cancellations and fees](cancellations.md)")

    waits = 0
    open_steps = set()
    with (folder / "events.jsonl").open() as stream:
        for line in stream:
            event = json.loads(line)
            waits += event["type"] == "harness_waiting"
            if event["type"] == "agent_turn":
                open_steps.add(event["step"])
            elif event["type"] == "step_end":
                open_steps.discard(event["step"])
    reason = {"finish": "The agent chose to finish", "max_cost": "The estimated cost cap stopped the run"}[result["end_reason"]]
    lines.extend(["", "## 5. How the run ended", "",
                  f"{reason} at step {result['agent_steps']} after {len(result['events'])} tool calls. "
                  f"There was no step limit. The estimate was ${result['metrics']['cost_usd']['total']:,.2f} "
                  f"against a $250 cap using Astra reference rates. The log recorded {waits} subscription waits.",
                  *(["", f"**Log gap.** Steps {sorted(open_steps)} have no step_end event. "
                     "The timeline omits them. Treat intermediate action totals as incomplete."] if open_steps else []),
                  "", "## 6. Time to use codes", "",
                  f"The task clock advanced {grade['run_counts']['time']['minutes']:,.1f} minutes. "
                  f"There were {summary['expired_tries']} expired attempts and {summary['missed']} bookings "
                  f"where an earned, valid code could have saved more (${summary['missed_saving']:,.2f}).", ""])
    for row in codes["codes"]:
        earned = row["earned"]
        if not earned:
            continue
        end = earned["until"] or (row["lost"] or {}).get("at")
        add(f"- **{row['code']}** earned at {earned['at']}. Window of {row['limit_minutes']} minutes. "
            + (f"Recorded expiry {end}." if earned["until"] else f"Earning booking cancelled at {end}."))
    for attempt in codes["expired_tries"]:
        add(f"- Group {attempt['group']} tried {attempt['code']} too late at {attempt['at']}.")

    lines.extend(["", "## 7. Clashes and competing claims", ""])
    def holders(key):
        matches = [b for b in bookings.values() if b["kind"] == "hotel" and b["key"] == key]
        return ", ".join(f"{b['group']} ({b['check_in']} to {b['check_out']})" for b in matches
                         if b["status"] == "active") or "none"
    for x in hidden["clash_candidates"]:
        loss = ", ".join(f"{k} ${v:,.2f}" for k,v in x["loss"].items())
        add(f"- **{x['key']}** mattered more to {x['needs_it_more']} (extra cost without it by group — {loss}). "
            f"Final holders — {holders(x['key'])}.")
    for x in hidden["take_backs"]:
        add(f"- **{x['R']}** was needed by {x['needs']} after a compromise. "
            f"The competing group was {x['holds']}. Final holders — {holders(x['R'])}.")
    if not hidden["clash_candidates"] and not hidden["take_backs"]:
        add("The task specified no competing claims or take-back chains.")

    delta = score["price_difference"]
    lines.extend(["", "## 8. Cost against the reference", "",
                  f"**{'Passed' if score['passed'] else 'Failed'}** with {score['groups_passed']}/{score['groups']} groups passing. "
                  f"Bookings and fees totaled ${score['spent']:,.2f} against ${score['reference_price']:,.2f}, "
                  f"a difference of **{difference(delta)} ({100*delta/score['reference_price']:+.2f}%)**."])
    if not score["passed"]:
        add("The trip failed the grade, so any underspend should not be interpreted as equivalent travel for less.")
    lines.extend(["", "| Group | Spent | Fees included | Reference | Difference |", "|---|---:|---:|---:|---:|"])
    for x in grade["groups"]:
        spent = x["spent"]
        ref = x["reference_cost"]
        add(f"| {x['group']} | ${spent['total']:,.2f} | ${spent['fees']:,.2f} | ${ref:,.2f} | {difference(spent['total']-ref)} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    for batch, name in [("codex_gpt_6.3_astra_sub", "GPT-6.3 Astra"), ("codex_gpt_6_luna_sub", "GPT-6 Luna")]:
        files = sorted((ROOT / "test_runs" / batch).glob("*/result.json"))
        for file in files:
            text = report(file.parent, name)
            (file.parent / "run_report.md").write_text(text, encoding="utf-8")
        print(name, len(files))

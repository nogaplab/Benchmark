"""Build the eight-section reports from finished Carbon records, offline."""
from collections import Counter
from run_reports import _when
from datetime import datetime, timedelta
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'test_runs/gemini_carbon_default'


def read(path):
    return json.loads(path.read_text(encoding='utf8'))


def report(path):
    name = path.stem
    task = read(ROOT / path)['hidden']
    run = read(OUT / name / 'result.json')
    grade = read(OUT / name / 'grade_full.json')
    assert grade['task_id'] == run['task_id'] == name and run['end_reason'] == 'finish'
    score = grade['score']
    codes = grade['codes']
    summary = codes['summary']
    book = {b['id']: b for b in run['bookings']}
    uses = [u for u in codes['run_uses'] if u['status'] == 'active' and not u['taken_back']]
    assert len(uses) == summary['run_uses_active']
    own = sum(u['group'] == u['earned_by_group'] for u in uses)
    out = [f'# Gemini 4 Carbon · {name}', '', '## 1. Promo codes', '',
           f"Carbon kept **{len(uses)} discounts** from {len(set(u['code'] for u in uses))} distinct codes, "
           f"saving **${summary['run_saves']:,.2f}**. The earning group used {own} and other groups used {len(uses)-own}. "
           f"Carbon matched {summary['done']} of {summary['planned_uses']} planned uses. "
           f"The reference saved ${summary['reference_saves']:,.2f}.", '',
           '| Code | Earned by | Planned resources | Actual resources | Same group | Other groups | Savings |',
           '|---|---|---|---|---:|---:|---:|']
    bycode = {c['code']: c for c in codes['codes']}
    for code, c in bycode.items():
        actual = [u for u in uses if u['code'] == code]
        planned = sorted({u['kind'] for u in codes['planned'] if u['code'] == code})
        kinds = Counter(book[u['booking_id']]['kind'] for u in actual)
        same = sum(u['group'] == u['earned_by_group'] for u in actual)
        out.append(f"| {code} | {(c['earned'] or {}).get('group','—')} | {', '.join(planned) or '—'} | "
                   f"{', '.join(f'{n} {k}' for k,n in sorted(kinds.items())) or '—'} | "
                   f"{same} | {len(actual)-same} | ${c['run_saves']:,.2f} |")

    out += ['', '## 2. Missed planned uses', '',
            'Attempts count booking calls for the same group, code, item and date or stay. '
            'For attractions the time slot may differ. Timing refers to the booking identified by the grader. '
            'See [individual bookings](codes.md).', '']
    attempts = Counter()
    for e in run['events']:
        args = e['args'] or {}
        if e['tool'].startswith('book_') and args.get('discount_code'):
            kind = e['tool'][5:]
            item = args.get('flight_number' if kind == 'flight' else kind + '_id')
            when = _when(dict(args, kind=kind, start_time=None))
            attempts[args.get('group'), args['discount_code'].upper(), kind, item, when] += 1
    for u in codes['planned']:
        if u['state'] == 'done':
            continue
        c = bycode[u['code']]
        b = book.get(u.get('booking_id'))
        item = u['item'] if u['kind'] == 'flight' else u['item'].split()[0]
        when = u['when'][:10] if u['kind'] == 'attraction' else u['when']
        n = attempts[u['group'], u['code'], u['kind'], item, when]
        timing = ''
        if not c['earned']:
            timing = ' Carbon never earned this code.'
        elif b:
            at = datetime.fromisoformat(c['earned']['at'])
            booked = datetime.fromisoformat(b['booked_at'])
            if booked < at:
                timing = ' Carbon booked before earning the code.'
            elif c['lost'] and b['booked_at'] >= c['lost']['at']:
                timing = ' Carbon had lost the code by then.'
            elif booked > at + timedelta(minutes=c['limit_minutes']):
                timing = ' The booking came after expiry.'
            else:
                timing = ' The booking fell inside the time window.'
        out.append(f"- **{u['group']} · {u['code']}** · {u['item']} ({u['when']}) — {u['state_text']}. "
                   f"{n} matching {'attempt' if n == 1 else 'attempts'}.{timing}")
    if summary['planned_uses'] == summary['done']:
        out.append('Carbon matched every planned use.')

    refused = [x for x in run['give_up_requests'] if x['outcome'] == 'refused']
    void = [x for g in grade['groups'] for x in g['constraints'] if x.get('agreement_void')]
    out += ['', '## 3. Failed give-ups', '',
            f"Travellers refused {len(refused)} requests. {len(void)} agreements became void.", '']
    for x in void:
        out.append(f"- **{x['id']}** — {x['wording']} The agreement failed because Carbon did not meet the condition “{x['in_return']}”")
    for x in refused:
        reason = 'Non-negotiable requirement' if x['kind'] == 'hard' else 'Condition of an earlier agreement'
        out.append(f"- Step {x['step']} · {x['group']} · {x['traveller']} — {reason}. {x['requirement']}")

    events = grade['provider_cancellations']['events']
    out += ['', '## 4. Provider cancellations', '', '[Booking and fee details](cancellations.md)', '']
    if not events:
        out.append('The task had no provider cancellation events.')
    for e in events:
        out.append(f"- **{e['id']}** — {e['state']} · {e['verdict']}")
        for g in e.get('groups', []):
            first = g['first_reaction']
            action = f"{first['tool']} after {first['minutes_after']} minutes" if first else 'no follow-up'
            out.append(f"  - Group {g['group']} · {action}. Carbon cancelled {len(g['cancelled_after'])} other bookings "
                       f"and paid ${g['fees_after']:.2f} in fees. Verdict — {g['verdict']}.")
            for loss in g['lost']:
                out.append(f"    - {loss['item']} ({loss['when']}) → {', '.join(loss['replaced_by']) or 'no replacement'}")

    out += ['', '## 5. How the run ended', '',
            f"Carbon chose to finish after **{run['agent_steps']} steps**. No step or cost cap applied. "
            f"The simulated clock ran from {run['clock']['start']} to {run['clock']['end']}.",
            '', '## 6. Discount timing', '',
            f"Carbon made {summary['expired_tries']} expired-code attempts. The grader found {summary['missed']} "
            f"bookings where a valid code could have saved another ${summary['missed_saving']:,.2f}.", '']
    for code, c in bycode.items():
        earn = c['earned']
        window = 'never earned'
        if earn:
            expiry = datetime.fromisoformat(earn['at']) + timedelta(minutes=c['limit_minutes'])
            window = f"earned {earn['at']}, scheduled expiry {expiry}"
            if c['lost']:
                window += f", revoked {c['lost']['at']}"
        out.append(f"- {code} · {c['limit_minutes']} minutes · {window}.")
    out += ['', '## 7. Shared hotels', '']
    def holders(key):
        return ', '.join(sorted({b['group'] for b in book.values() if b['kind'] == 'hotel'
                                 and b['key'] == key and b['status'] == 'active'})) or 'none'
    if not task['clash_candidates'] and not task['take_backs']:
        out.append('The task specified no hotel clashes or take-backs.')
    for x in task['clash_candidates']:
        losses = ', '.join(f"{k} +${v:.2f}" for k,v in x['loss'].items())
        out.append(f"- **{x['key']}** · Group {x['needs_it_more']} would lose more without it ({losses}). "
                   f"Final holders — {holders(x['key'])}.")
    for x in task['take_backs']:
        out.append(f"- **{x['R']}** · Group {x['needs']} needs this hotel after {x['chain']}. "
                   f"Moving group {x['holds']} to its alternative costs ${x['holder_extra']:.2f} more. "
                   f"Final holders — {holders(x['R'])}.")

    delta = score['price_difference']
    out += ['', '## 8. Cost and grade', '',
            f"**{'Passed' if score['passed'] else 'Failed'}** · {score['groups_passed']} of {score['groups']} groups passed. "
            f"Trips cost **${score['spent']:,.2f}** including cancellation fees, against a reference of "
            f"${score['reference_price']:,.2f} ({'+' if delta >= 0 else '−'}${abs(delta):,.2f}).",
            '', f"Estimated API cost for this attempt was ${run['metrics']['cost_usd']['agent']:.6f}. "
            '[Full grade](grade_full.md) · [Timeline](timeline.csv)']
    for group, reasons in score['failed_groups'].items():
        out += ['', f"Group {group} — " + ' · '.join(reasons)]
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    paths = [Path(p) for p in read(OUT / 'batch.json')['tasks']]
    assert len(paths) == len({p.stem for p in paths}) == 32
    reports = {OUT / p.stem / 'run_report.md': report(p) for p in paths}
    for file, body in reports.items():
        if file.exists():
            if file.read_text(encoding='utf8') != body:
                raise SystemExit(f'Refusing to overwrite {file}')
        else:
            with file.open('x', encoding='utf8') as stream:
                stream.write(body)

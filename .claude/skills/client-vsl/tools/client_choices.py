"""Print and check carried client decisions before proposing changes, including completed notes."""
import argparse
import datetime
import hashlib
import json
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check(job, register, changes):
    ledger = json.loads((job / 'CLIENT-LEDGER.json').read_text())
    items = {i['id']: i for i in ledger['items']}
    sources = {s['id']: s for s in ledger['sources']}
    current = {}
    for entry in register:
        key, value, ref = entry['key'], entry['value'], entry['item']
        require(all(isinstance(x, str) and x.strip() for x in (key, value, ref)), 'Empty choice')
        i = items[ref]
        s = sources[i['source']]
        require(s['kind'] in ('message', 'picks', 'brief', 'doc') and i['type'] in ('note','rule','approval'),
                f'{key}: {ref} needs a client instruction. Our promise or a question cannot change a pick.')
        raw = (job / s['copy']).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == s['sha256'], f'{ref}: original source changed')
        quote = ' '.join(i['quote'].split())
        require(quote and quote in ' '.join(raw.decode('utf-8-sig').split()), f'{ref}: verify exact quote')
        date = datetime.date.fromisoformat(s['date'])
        prior = current.get(key)
        require(entry.get('replaces') == (prior['item'] if prior else None),
                f'{key}: preserve the history and identify the previous item')
        if prior:
            require(ref != prior['item'] and date >= prior['date'] and entry.get('why','').strip(),
                    f'{key}: cite a later explicit client change to this detail and explain its scope')
            if date == prior['date']:
                require(entry.get('order_evidence','').strip(), f'{key}: verify same-day order')
        current[key] = dict(item=ref, value=value, quote=quote, date=date, source=s['ref'],
                            where=i['where'], status=i['status'])
    require(current, 'No recorded choices. Check previous rounds first.')
    for key, pick in current.items():
        require(pick['status'] not in ('superseded','waived'), f'{key}: reconcile the latest client direction')
    for key, value in changes.items():
        require(key in current, f'{key}: unknown detail. Match to the original pick or register new direction.')
        pick = current[key]
        require(value == pick['value'], f"{key}: preserve {pick['value']} per {pick['item']}: {pick['quote']}")
    return current


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('job', type=Path)
    parser.add_argument('--changes', type=Path, help='JSON object of affected choice keys and intended values')
    args = parser.parse_args()
    try:
        choices = json.loads((args.job / 'client-choices.json').read_text())
        changes = json.loads(args.changes.read_text()) if args.changes else {}
        require(isinstance(changes, dict) and (not args.changes or changes), 'Expected a nonempty changes object')
        for key, row in check(args.job, choices, changes).items():
            print(f"{key} = {row['value']} | {row['item']} {row['date']} {row['where']} | {row['quote']} | {row['source']}")
    except (KeyError, ValueError, TypeError, OSError, AttributeError) as e:
        parser.exit(1, f'Check client choice: {e}\n')


if __name__ == '__main__':
    main()

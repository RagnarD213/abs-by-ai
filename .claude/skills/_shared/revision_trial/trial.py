"""Private M6 tally of the first 20 new edits. Stores only IDs, codes and local evidence locators."""
import argparse
import datetime as dt
import fcntl
import json
import os
from pathlib import Path
import re
import sys
import tempfile

LIMIT = 20
BASELINE = (35, 80)
CODES = {'scene', 'cut', 'color', 'other', 'choice', 'extra'}
HOME = Path('/Users/danrrose/.absbyai-editroute/revision-trial-20261211')


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def key(text):
    if not isinstance(text, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,79}', text):
        raise ValueError('Use the stable job or round ID')
    return text.upper()


def record(data, action, job, source, review=None, codes=()):
    job = key(job)
    if not source or not source.strip():
        raise ValueError('Supply the private evidence locator')
    if action == 'start':
        if job not in data:
            if len(data) >= LIMIT:
                return 'Trial full. Continue normal checks without adding another film.'
            data[job] = dict(started=now(), source=source, event={}, closed=None)
        return 'Enrolled ' + job
    if job not in data:
        if len(data) < LIMIT:
            raise ValueError('Missing start for ' + job)
        return 'Outside trial: ' + job
    item = data[job]
    if action == 'close':
        if not item['closed']:
            item['closed'] = dict(at=now(), source=source)
        return 'Closed ' + job
    if action != 'note' or not codes or set(codes) - CODES:
        raise ValueError('Use one or more known feedback codes')
    # A local R2 must not merge with an unrelated job's R2.
    if ':' in review:
        group, number = review.split(':', 1)
        group = key(group)
        if not job.startswith(group + '-') or not group.startswith('SL-'):
            raise ValueError('Use SL-<batch>:R<n> only for siblings in that batch')
    else:
        group, number = job, review
    review = group + ':' + key(number)
    event = item['event'].setdefault(review, {})
    for code in codes:
        if code not in event:
            if item['closed']:
                raise ValueError('Check the closed decision before adding late feedback')
            event[code] = dict(at=now(), source=source)
    return 'Recorded ' + job + ' ' + review


def summary(data):
    counts = {k: set() for k in sorted(CODES)}
    corrections = set()
    rounds = {k: set() for k in counts}
    pending = []
    for job, item in data.items():
        if not item['closed']:
            pending.append(job)
        for review, codes in item['event'].items():
            for code in codes:
                counts[code].add(job)
                rounds[code].add(review)
                if code in ('scene', 'cut', 'color', 'other'):
                    corrections.add(review)
    ready = len(data) == LIMIT and not pending
    result = dict(enrolled=len(data), closed=len(data)-len(pending), pending=pending,
                  affected={k:len(v) for k,v in counts.items()},
                  rounds_by_code={k:len(v) for k,v in rounds.items()},
                  unique_correction_rounds=len(corrections), goal='20 films, at most 4 correction rounds',
                  report_due=ready)
    if ready:
        old, total = BASELINE
        reduction = 1 - (len(corrections) * total) / (LIMIT * old)
        result.update(reduction_percent=round(100 * reduction, 1),
                      targets_met=(not any(counts[c] for c in ('scene','cut','extra'))
                                   and len(rounds['color']) <= 1 and len(counts['color']) <= 1 and reduction >= .5),
                      next_action='Reconcile original decisions, report misses and false alarms to Dan, refine checks.')
    return result


def transact(home, action, **args):
    home.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (home / 'trial.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        path = home / 'trial.json'
        data = json.loads(path.read_text()) if path.exists() else {}
        before = json.dumps(data)
        message = 'Status' if action == 'status' else record(data, action, **args)
        result = summary(data)
        if json.dumps(data) != before or not path.exists():
            with tempfile.NamedTemporaryFile('w', dir=home, delete=False) as out:
                json.dump(data, out, indent=2, allow_nan=False)
                out.flush()
                os.fsync(out.fileno())
            os.replace(out.name, path)
        return dict(message=message, **result)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='action', required=True)
    sub.add_parser('status')
    for action in ('start', 'note', 'close'):
        child = sub.add_parser(action)
        child.add_argument('job')
        child.add_argument('source', help='Private decision or job record locator')
        if action == 'note':
            child.add_argument('review', help='Unique correction round, shared across affected siblings')
            child.add_argument('codes', nargs='+', choices=sorted(CODES))
    args = ap.parse_args()
    if Path.home() != HOME.parents[1]:
        ap.error('Use the M6 copy for the single private tally')
    print(json.dumps(transact(HOME, **vars(args)), indent=2))


if __name__ == '__main__':
    try:
        main()
    except (KeyError, TypeError, ValueError, OSError) as error:
        sys.exit('Trial record not saved: ' + str(error))

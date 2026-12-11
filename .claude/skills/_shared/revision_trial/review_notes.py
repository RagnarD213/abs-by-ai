"""Make and reconcile editorial notes from existing text records. Never open a movie."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import re
import sys


def read(path):
    return json.loads(Path(path).read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def meaningful(text):
    return isinstance(text, str) and text.strip().lower() not in {
        '', '-', '...', 'pass', 'ok', 'done', 'pending', 'tbd', 'todo', 'none', 'n/a', 'yes', 'checked'
    }


def inventory(sheet):
    """Build from the locked cut, never from what the reviewer happens to mention."""
    video = sheet['video']
    digest, duration = video['sha256'], float(video['duration'])
    require(re.fullmatch('[a-f0-9]{64}', digest), 'Use the delivery SHA-256')
    require(0 < duration < math.inf and sheet['edl'], 'Missing timeline')
    require(isinstance(sheet['pictures'], list), 'List every insert, including repeats')
    duration = round(duration, 6)
    joins = {0.0, duration}

    def mark(t):
        t = round(float(t), 6)
        require(0 <= t <= duration, 'Boundary outside film')
        joins.add(t)
        return t

    previous = -1.0
    for i, segment in enumerate(sheet['edl']):
        if 'out_in' in segment:
            start = mark(segment['out_in'])
        else:
            start = mark(segment['out_f0'] / float(Fraction(str(video['fps']))))
        require((start == 0 if not i else previous < start) and start < duration,
                'Check edit order and first frame')
        previous = start
    for t in sheet.get('extra_joins', []):
        mark(t)
    pictures = []
    for p in sheet['pictures']:
        start, end = mark(p['t0']), mark(p['t1'])
        require(start < end and meaningful(str(p['id'])), 'Invalid picture range or ID')
        pictures.append(dict(id=p['id'], start=start, end=end, spoken_cue='', visible_action='',
                             source_and_trim='', colour_in_out=''))
    identity = hashlib.sha256(json.dumps(sheet, sort_keys=True, allow_nan=False).encode()).hexdigest()
    return dict(job=sheet['job'], sha256=digest, sheet_digest=identity,
                duration=duration, pictures=pictures, joins=[dict(at=t, observation='') for t in sorted(joins)],
                approved_reference='', presenter_match='', full_cut_listen='', opening_context='',
                ending_decay='', required_scenes_reconciled='', issues=[])


def reconcile(sheet, notes):
    expected = inventory(sheet)
    missing = []
    for name, template in expected.items():
        if name in ('pictures', 'joins'):
            entries = notes[name]
            require(len(entries) == len(template), 'Missing or extra ' + name)
            for i, item in enumerate(template):
                for key, value in item.items():
                    label = f'{name}[{i}].{key}'
                    if value == '':
                        if not meaningful(entries[i].get(key)):
                            missing.append(label)
                    else:
                        require(entries[i][key] == value, 'Timeline mismatch at ' + label)
        elif name == 'issues':
            require(isinstance(notes[name], list), 'List all findings')
            for i, issue in enumerate(notes[name]):
                if not (0 <= issue['start'] <= issue['end'] <= expected['duration']
                        and issue['outcome'] in ('repaired', 'false_alarm', 'creative')
                        and all(meaningful(issue.get(k)) for k in ('observation', 'evidence'))):
                    missing.append(f'Unresolved issue {i}')
        elif template == '':
            if not meaningful(notes.get(name)):
                missing.append(name)
        else:
            require(notes[name] == template, 'Outdated ' + name)
    require(not missing, 'Complete editorial notes for ' + ', '.join(missing))
    return dict(job=notes['job'], sha256=notes['sha256'], inserts=len(notes['pictures']),
                boundaries=len(notes['joins']))


def independent(notes, path, editor, number, critical, brief):
    # Use existing verification of the text reports only. The production check
    # remains responsible for binding the real movie and plan to those reports.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'xreview'))
    import xreview
    merged = read(path)
    critical = critical or xreview.classify(str(notes['job'])) == 'critical'
    require(merged['round'] == number and abs(merged['duration'] - notes['duration']) <= .1,
            'Wrong review round or timeline')
    require(merged['inputs']['plan.md'] == xreview.sha(brief), 'Different approved plan')
    xreview.clearance(path, notes['sha256'], editor, critical)
    watchers = []
    for model in merged['reviewers']:
        if model not in xreview.WATCH:
            continue
        report = read(path.parent / (model + '.json'))
        evidence = report['evidence']
        sections = re.split(r'\[(SCENES|CUTS|COLOR)\]', evidence)
        require(set(sections[1::2]) == {'SCENES', 'CUTS', 'COLOR'} and
                all(re.search(r'[a-zA-Z]{3,}', s) and re.search(r'\d', s) for s in sections[2::2]),
                'Missing timestamped checklist evidence from ' + model)
        watchers.append(model)
    require(watchers, 'Missing audiovisual review')
    if merged['findings']:
        answers = read(path.parent / 'answers.json')['answers']
        for finding in merged['findings']:
            require(meaningful(answers[finding['id']]), 'Explain ' + finding['id'])
            # On the current exact bytes, a real repair would require a new review.
            require(any(entry.get('finding_id') == finding['id']
                        and entry['outcome'] in ('false_alarm', 'creative')
                        and entry['start'] <= finding['timestamp']['end']
                        and entry['end'] >= finding['timestamp']['start']
                        for entry in notes['issues']),
                    'Missing evidence for unchanged-file disposition ' + finding['id'])
    return watchers


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('action', choices=['prepare', 'editor', 'reviewed'])
    ap.add_argument('sheet', type=Path)
    ap.add_argument('notes', type=Path)
    ap.add_argument('--merged', type=Path)
    ap.add_argument('--brief', type=Path)
    ap.add_argument('--editor')
    ap.add_argument('--round', type=int)
    ap.add_argument('--critical', action='store_true')
    a = ap.parse_args()
    sheet = read(a.sheet)
    if a.action == 'prepare':
        template = inventory(sheet)
        with a.notes.open('x') as out:
            json.dump(template, out, indent=2, allow_nan=False)
        return
    notes = read(a.notes)
    receipt = reconcile(sheet, notes)
    if a.action == 'reviewed':
        if not (a.merged and a.brief and a.editor and a.round and a.round > 0):
            ap.error('reviewed requires --merged, --brief, --editor and --round')
        receipt['watchers'] = independent(notes, a.merged, a.editor, a.round, a.critical, a.brief)
    print(json.dumps(receipt))


if __name__ == '__main__':
    try:
        main()
    except (KeyError, IndexError, TypeError, ValueError, ZeroDivisionError, OSError) as error:
        sys.exit('Editorial notes incomplete: ' + str(error))

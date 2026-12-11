#!/usr/bin/env python3
"""Freeze the Dec 11 startup set once. Verify public and private originals on the M6.

Run python3 scripts/rules/ledger.py snapshot, then verify. Private originals and
their manifest never enter Git. ACCOUNTED.md is a reviewed list, not generated
by verify. A duplicate must still have its named canonical section. An archive
needs a reason. Retained fragments are checked separately against the originals.
"""
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / 'Docs/rules'
ARCH = RULES / 'archive'
OLD = ARCH / '2026-12-11'
LOCAL = Path.home() / '.startup-slimdown-20261211' / 'originals'
MEM = Path.home() / '.claude/projects/-Users-danrrose-Projects-Claude-Projects-Abs-By-AI/memory'
PUBLIC = {'A': 'AGENTS.md', 'C': 'CLAUDE.md', 'G': 'GEMINI.md', 'B': 'AI_COORDINATION.md'}
PRIVATE = {'M': MEM / 'MEMORY.md', 'U': Path.home() / '.claude/CLAUDE.md',
           'X': Path.home() / '.codex/AGENTS.md'}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sections(source, data):
    # Track preambles, first and third level headings as well as every ##.
    starts = [m.start() for m in re.finditer(rb'^#{1,3} +', data, re.M)]
    offsets = sorted(set([0, *starts, len(data)]))
    for n, (i, j) in enumerate(zip(offsets, offsets[1:])):
        block = data[i:j]
        title = block.split(b'\n', 1)[0].decode() if block.startswith(b'#') else '(preamble)'
        yield dict(id=f'{source}{n:03d}', heading=title, start=i, end=j, sha256=sha(block)), block


def inventory(files, dest, write=False):
    manifest, items = {}, {}
    for code, path in files.items():
        original = dest / Path(path).name
        if write:
            data = (ROOT / path).read_bytes()
            with original.open('xb') as out:
                out.write(data)
        data = original.read_bytes()
        rows = []
        for row, block in sections(code, data):
            rows.append(row)
            items[row['id']] = block.decode().strip('\n')
        manifest[code] = dict(source=str(path), sha256=sha(data), sections=rows)
    index = dest / 'sections.json'
    if write:
        with index.open('x') as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
            f.write('\n')
    if json.loads(index.read_text()) != manifest:
        raise ValueError('Originals do not match manifest: ' + str(index))
    return items


def live():
    paths = [ROOT / x for x in PUBLIC.values()] + list(PRIVATE.values())
    paths.extend(RULES.glob('*.md'))
    paths.extend([ROOT / 'Docs/RELEASE_LEDGER.md', *MEM.glob('hub-*.md'),
                  Path.home() / '.codex/notes/standing-task-authorizations.md'])
    return {p: p.read_text() for p in paths if p.exists() and p.name != 'MISSES.md'}


def exceptions(blocks):
    result = {}
    for line in (ARCH / 'ACCOUNTED.md').read_text().splitlines():
        if not line.startswith('- '):
            continue
        code, reason = line[2:].split(' ', 1)
        if code not in blocks or code in result:
            raise ValueError('Unknown or repeated exception ' + code)
        if not re.fullmatch(r'duplicate of [ACGBMUX]\d{3}(?: .+)?|archived, \S.*', reason):
            raise ValueError('Invalid disposition ' + code)
        result[code] = reason
    return result


def verify():
    blocks = inventory(PUBLIC, OLD)
    blocks.update(inventory(PRIVATE, LOCAL))
    files = live()
    notes = exceptions(blocks)
    problems = []
    totals = Counter()
    for key, block in blocks.items():
        rule = notes.get(key, '')
        count = sum(t.count(block) for t in files.values())
        if rule.startswith('duplicate of '):
            canonical = rule.split()[2]
            target = blocks[canonical]
            if canonical == key or not any(target in t for t in files.values()):
                problems.append(key + ' missing canonical ' + canonical)
            totals['duplicate'] += 1
        elif rule.startswith('archived, '):
            totals['archived'] += 1
        elif count == 1:
            totals['unique'] += 1
        else:
            problems.append(f'{key} found {count} times')
    # Explicit partial moves and pre-existing copies have an independent check.
    for root in (OLD, LOCAL):
        pins = json.loads((root / 'retained.json').read_text())
        for pin in pins:
            key, start, end, expected, *span = pin
            if key not in notes:
                raise ValueError('Unexpected retention record ' + key)
            fragment = '\n'.join(blocks[key].split('\n')[start:end])
            if span:
                lo, hi = span
                fragment = fragment[lo:hi]
            if not fragment:
                raise ValueError('Empty retention record ' + key)
            found = {str(p.relative_to(ROOT)) if ROOT in p.parents else p.name + '@' + p.parent.name: t.count(fragment)
                     for p, t in files.items() if fragment in t}
            if found != expected:
                problems.append(f'{key} lines {start+1}-{end}: retained locations or copy counts changed')
    print(f'{len(blocks)} sections, {totals["unique"]} unique, {totals["duplicate"]} duplicate, '
          f'{totals["archived"]} archived, {len(problems)} unaccounted sections or fragments')
    for issue in problems:
        print(issue)
    return int(bool(problems))


def main():
    if sys.argv[1:] == ['snapshot']:
        if OLD.exists() or LOCAL.exists():
            raise SystemExit('Refusing to overwrite original snapshots')
        LOCAL.mkdir(mode=0o700, parents=True)
        OLD.mkdir(parents=True)
        for files, dest in ((PRIVATE, LOCAL), (PUBLIC, OLD)):
            print(len(inventory(files, dest, True)), 'sections frozen')
            (dest / 'retained.json').write_text('[]\n')
    elif sys.argv[1:] == ['verify']:
        return verify()
    else:
        raise SystemExit('Usage: ledger.py snapshot|verify')


if __name__ == '__main__':
    sys.exit(main())

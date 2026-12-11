#!/usr/bin/env python3
"""Coordination-board limits. No dependencies; --hook reads Claude's JSON on stdin."""
import datetime
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
TITLE = re.compile(r"^(?:(?:[-+*]|\d+[.)])\s+)?(?:⚠\ufe0f?\s*)*\*\*(.+?)\*\*")
BOUNDARY = re.compile(r"^(?:#{1,6}\s|\s*[-+*]\s|---\s*$)")
DATE = re.compile(r"(?<![\w/\-])(?:\d{4}-)?\d{2}-\d{2}(?![\w/\-])")


def entries(text):
    current = None
    fenced = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
        title = None if fenced else TITLE.match(line)
        if title or (not fenced and BOUNDARY.match(line)):
            if current:
                yield current
                current = None
        if title:
            current = [number, title.group(1), line]
        elif current:
            current[2] += '\n' + line
    if current:
        yield current


def has_date(text):
    # Ignore filenames, URLs and code: a dated handoff link is not an entry date.
    text = re.sub(r'`[^`]*`|https?://\S+', '', text)
    for match in DATE.finditer(text):
        value = match.group()
        try:
            datetime.date.fromisoformat(value if len(value) == 10 else '2000-' + value)
            return True
        except ValueError:
            pass
    return False


def check(path, release=False):
    try:
        text = path.read_text()
    except OSError as error:
        return [str(error)], 0
    count = len(text.split())
    errors = []
    if not release and count > 1200:
        errors.append(f'BOARD: {count} words; limit 1,200 (remove {count - 1200}).')
    for line, title, body in entries(text):
        words = len(body.split())
        if words > 80:
            errors.append(f'line {line} [{title}]: {words} words; entry limit 80.')
        if not has_date(body):
            errors.append(f'line {line} [{title}]: no date; add YYYY-MM-DD (legacy MM-DD accepted).')
    return errors, count


TARGETS = (ROOT / 'AI_COORDINATION.md', ROOT / 'Docs/RELEASE_LEDGER.md')


def targets(payload):
    tool = payload.get('tool_name')
    args = payload.get('tool_input') or {}
    if tool in ('Edit', 'Write', 'MultiEdit'):
        name = args.get('file_path')
        if name:
            path = (Path(payload.get('cwd') or ROOT) / name).resolve()
            if path in TARGETS:
                return [path]
    if tool == 'Bash':
        cmd = args.get('command', '').strip()
        # A concurrent writer must not turn a simple read into a board edit.
        if (re.match(r'^(cat|head|tail|wc|less|grep|rg|git (diff|show|status))\s', cmd)
                and not re.search(r'[>;&|\n`$]', cmd)):
            return []
        return [p for p in TARGETS if p.name in cmd]
    return []


def digest(path):
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except FileNotFoundError:
        return None


def changed(payload, before):
    paths = targets(payload)
    if not paths:
        return []
    call = payload.get('tool_use_id')
    if not call:
        # Older direct edit hooks already identify the write. A shell command
        # mentioning a filename alone is never evidence of a change.
        return paths if not before and payload.get('tool_name') != 'Bash' else []
    key = json.dumps([str(ROOT), payload.get('session_id'), call]).encode()
    store = Path(tempfile.gettempdir()) / 'absbyai-board-hooks'
    store.mkdir(mode=0o700, exist_ok=True)
    snapshot = store / hashlib.sha256(key).hexdigest()
    if before:
        snapshot.write_text(json.dumps({p.name: digest(p) for p in paths}))
        return []
    try:
        old = json.loads(snapshot.read_text())
    except FileNotFoundError:
        return []
    snapshot.unlink(missing_ok=True)
    return [p for p in paths if p.name in old and old[p.name] != digest(p)]


def main():
    if sys.argv[1:] in (['--before'], ['--hook']):
        payload = json.load(sys.stdin)
        bad = False
        for path in changed(payload, sys.argv[1] == '--before'):
            errors, _ = check(path, path == TARGETS[1])
            if errors:
                print(f'{path.name} check FAILED:\n' + '\n'.join(errors), file=sys.stderr)
                print('Fix your own entry only. Recheck with scripts/board-check.sh '
                      + str(path.relative_to(ROOT)), file=sys.stderr)
                bad = True
        return 2 if bad else 0
    path = TARGETS[0]
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
    elif len(sys.argv) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    release = path.name == 'RELEASE_LEDGER.md'
    errors, words = check(path, release)
    if errors:
        print('Board check FAILED:\n' + '\n'.join(errors), file=sys.stderr)
        print('Compress or archive finished work, fix dates, then rerun scripts/board-check.sh.', file=sys.stderr)
        return 1
    if release:
        print('Release ledger PASS: dated entries all <=80 words.')
    else:
        print(f'Board check PASS: {words}/1,200 words; dated entries all <=80 words.')
    return 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Check startup sizes, or only files matched by safe-push pathspecs."""
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
LIMITS = {'AGENTS.md': 23000, 'CLAUDE.md': 8000, 'GEMINI.md': 4000,
          'Docs/memory/MEMORY.md': 9000, 'AI_COORDINATION.md': 1200}


def check(name, data):
    words = name == 'AI_COORDINATION.md'
    size = len(data.decode().split()) if words else len(data)
    limit = LIMITS[name]
    print(f'{name}: {size}/{limit} {"words" if words else "bytes"}', file=sys.stderr)
    return size <= limit


def main(paths):
    targets = set(LIMITS)
    if paths:
        # Expand directories, globs and relative arguments exactly as Git does.
        matched = subprocess.check_output(['git', 'ls-files', '--full-name', '-z',
                                           '--cached', '--others', '--exclude-standard',
                                           '--', *paths])
        targets.intersection_update(os.fsdecode(matched).split('\0'))
    ok = True
    for name in sorted(targets):
        ok &= check(name, (ROOT / name).read_bytes())
    if 'Docs/memory/MEMORY.md' in targets:
        slug = re.sub('[^A-Za-z0-9]', '-', str(ROOT))
        local = Path.home() / '.claude/projects' / slug / 'memory/MEMORY.md'
        if local.exists():
            print('Local index', file=sys.stderr, end=' ')
            ok &= check('Docs/memory/MEMORY.md', local.read_bytes())
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

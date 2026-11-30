#!/usr/bin/env python3
"""One-time migration of the two existing LaunchAgents. Run with the maintenance marker set."""
import argparse
import os
from pathlib import Path
import plistlib
import re
import shutil
import subprocess
import tempfile

BASE = Path.home() / '.absbyai-edit-runtime'
AGENTS = Path.home() / 'Library/LaunchAgents'
DOMAIN = 'gui/' + str(os.getuid())
SERVICES = {'com.absbyai.edit-queue': 'dispatcher', 'com.absbyai.edit-queue-review': 'review'}


def ctl(*args, **kwargs):
    return subprocess.run(['/bin/launchctl', *args], check=True, **kwargs)


def switch(project, backup):
    if not (BASE / 'maintenance').is_file():
        raise ValueError('set the release maintenance marker first')
    if not (project / 'scripts/edit-queue/PAUSE').is_file():
        raise ValueError('the existing backlog PAUSE is required for first migration')
    entries = {}
    for label, entry in SERVICES.items():
        path = AGENTS / (label + '.plist')
        old = plistlib.loads(path.read_bytes())
        info = ctl('print', DOMAIN + '/' + label, capture_output=True, text=True).stdout
        if entry == 'dispatcher' and (not old.get('AbandonProcessGroup') or
                                      not re.search(r'^\s*state = not running\s*$', info, re.M)):
            raise ValueError('dispatcher is active or can kill children. Wait for the dispatcher to be idle.')
        python, script, *args = old['ProgramArguments']
        if Path(script) != project / 'scripts/edit-queue' / ('dispatcher.py' if entry == 'dispatcher' else 'review_page.py'):
            raise ValueError('unexpected installed entry point for ' + label)
        entries[label] = path, dict(old, ProgramArguments=[python, '-B', str(BASE / 'launch.py'),
                                                          '--project', str(project), 'run', entry, *args])
    backup.mkdir(parents=True)
    for label, (path, _) in entries.items():
        shutil.copy2(path, backup / path.name)
        with (backup / (label + '.before.txt')).open('w') as file:
            ctl('print', DOMAIN + '/' + label, stdout=file)
    for label, (path, updated) in entries.items():
        with tempfile.TemporaryDirectory(dir=AGENTS) as tmp:
            new = Path(tmp) / path.name
            new.write_bytes(plistlib.dumps(updated))
            subprocess.run(['/usr/bin/plutil', '-lint', str(new)], check=True)
            ctl('bootout', DOMAIN + '/' + label)
            try:
                os.replace(new, path)
                ctl('bootstrap', DOMAIN, str(path))
            except Exception:
                shutil.copy2(backup / path.name, path)
                ctl('bootstrap', DOMAIN, str(path))
                raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('backup', type=Path)
    args = parser.parse_args()
    switch(args.project, args.backup)

#!/usr/bin/env python3
"""Install the deterministic M6 Shorts cover repair, independent of an AI session."""
import argparse
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('--root', required=True, type=Path, help='Live project containing approved configs')
a = p.parse_args()
root = a.root.resolve()
if not (root / 'scripts/blotato/configs').is_dir():
    raise SystemExit('Live approved publishing configs not found')
if str(Path.home()) != '/Users/danrrose':
    raise SystemExit('Install on the M6 under /Users/danrrose')
directory = Path.home() / '.absbyai/youtube-covers'
directory.mkdir(parents=True, exist_ok=True)
program = directory / 'cover-release.py'
shutil.copyfile(Path(__file__).with_name('cover-release.py'), program)
label = 'com.absbyai.youtube-covers'
plist = Path.home() / 'Library/LaunchAgents' / (label + '.plist')
log = Path.home() / 'Library/Logs' / (label + '.log')
plist.write_bytes(plistlib.dumps({'Label': label,
    'ProgramArguments': [sys.executable, str(program), '--root', str(root), '--apply'],
    'WorkingDirectory': str(directory), 'RunAtLoad': True, 'StartInterval': 120,
    'StandardOutPath': str(log), 'StandardErrorPath': str(log),
    'ProcessType': 'Background'}))
service = f'gui/{os.getuid()}/{label}'
subprocess.run(['launchctl', 'bootout', service], capture_output=True)
subprocess.run(['launchctl', 'bootstrap', f'gui/{os.getuid()}', str(plist)], check=True)
subprocess.run(['launchctl', 'print', service], check=True)
print('Installed. Verification report: ' + str(directory / 'last-check.json'))

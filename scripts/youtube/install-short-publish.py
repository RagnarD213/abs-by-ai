#!/usr/bin/env python3
"""Install private Shorts preparation retries, only after the policy exception."""
import argparse
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys
import shorts_publish

p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--root',type=Path,required=True)
a=p.parse_args();root=a.root.resolve()
shorts_publish.require_approval(root)
if str(Path.home())!='/Users/danrrose':raise SystemExit('Install on M6 only')
directory=Path.home()/'.absbyai/shorts-publish/bin';directory.mkdir(parents=True,exist_ok=True)
for name in ('shorts_publish.py','cover-release.py'):
    shutil.copyfile(Path(__file__).with_name(name),directory/name)
label='com.absbyai.shorts-prepublish'
log=Path.home()/'Library/Logs'/f'{label}.log'
plist=Path.home()/'Library/LaunchAgents'/f'{label}.plist'
plist.write_bytes(plistlib.dumps({'Label':label,'ProgramArguments':[sys.executable,str(directory/'shorts_publish.py'),'--root',str(root),'--apply'],
    'WorkingDirectory':str(directory),'RunAtLoad':True,'StartInterval':900,
    'StandardOutPath':str(log),'StandardErrorPath':str(log),'ProcessType':'Background'}))
service=f'gui/{os.getuid()}/{label}'
subprocess.run(['launchctl','bootout',service],capture_output=True)
subprocess.run(['launchctl','bootstrap',f'gui/{os.getuid()}',str(plist)],check=True)
subprocess.run(['launchctl','print',service],check=True)

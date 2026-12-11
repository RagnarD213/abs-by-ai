"""Small synchronous hooks. No queues, render slots, subprocess editors or network services."""
import json,os,re,sys,time,subprocess,tempfile
from pathlib import Path

BASE=Path.home()/'.absbyai-library'
def run(action,*args,required=True,payload=None):
    installed=(BASE/'config.json').is_file()
    if not installed:
        if required and BASE.exists():raise RuntimeError('Private library configuration unavailable')
        return
    try:
        cmd=[sys.executable,'-B',str(BASE/'live'/'hook.py'),action,*map(str,args)]
        result=subprocess.run(cmd,input=json.dumps(payload) if payload is not None else None,
            capture_output=True,text=True,timeout=32)
        if result.returncode:raise RuntimeError((result.stderr or result.stdout)[-700:])
        if action=='close' and result.stdout:print(result.stdout.strip(),file=sys.stderr)
    except Exception as e:
        if required:raise RuntimeError('Asset search blocked: '+str(e)) from e
        print('Private library gap: '+str(e),file=sys.stderr)
        try:
            fd,name=tempfile.mkstemp(dir=BASE/'pending',suffix='.tmp')
            with os.fdopen(fd,'w') as f:json.dump({'type':'full','at':time.time_ns()},f)
            os.replace(name,name+'.json')
        except OSError:pass

def event(action,*args,**kw):
    run(action,*args,required=False,**kw)

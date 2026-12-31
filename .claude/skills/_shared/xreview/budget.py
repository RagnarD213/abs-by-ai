"""M6-only weekly meter. Never sends a model prompt or purchases credits."""
import argparse
from datetime import datetime,timedelta,timezone
from decimal import Decimal,ROUND_HALF_UP
import email.utils
import fcntl
import json
import os
from pathlib import Path
import subprocess as sp
import tempfile
import urllib.request
import urllib.error
import uuid
from zoneinfo import ZoneInfo
from conservation import HOME, HOST, RESET, EARLY, now

CT=ZoneInfo('America/Chicago')
UTC=timezone.utc
DAY=timedelta(days=1)
STATE=HOME/'meter.json'
DECISION=HOME/'decision.json'

def stamp(s):
    d=datetime.fromisoformat(s.replace('Z','+00:00'))
    if not d.tzinfo:
        raise ValueError('Missing time zone')
    return d.astimezone(UTC)

def atomic(path,data):
    with tempfile.NamedTemporaryFile('w',dir=path.parent,delete=False) as f:
        json.dump(data,f,sort_keys=True,indent=2,allow_nan=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,path)

def usage_reading():
    try:
        return _usage_reading()
    except urllib.error.HTTPError as exc:
        if exc.code!=401 or b'access token has expired' not in exc.read(2048).lower():
            raise
    # Ask the installed CLI to maintain its own subscription login. Empty
    # stream, no user message, no model request, no workspace, no session.
    env={k:v for k,v in os.environ.items() if not k.startswith(('ANTHROPIC_','CLAUDE_','CLAUDECODE','ABS_REVIEW_PACKET'))}
    env['PATH']=str(Path.home()/'.local/bin')+os.pathsep+env.get('PATH',os.defpath)
    with tempfile.TemporaryDirectory() as folder:
        sp.run(['claude','--print','--input-format','stream-json','--output-format','stream-json',
                '--verbose','--no-session-persistence','--no-chrome','--strict-mcp-config',
                '--tools','','--setting-sources',''],input=b'',cwd=folder,env=env,
               stdout=sp.DEVNULL,stderr=sp.DEVNULL,check=True,timeout=25)
    return _usage_reading()

def _usage_reading():
    raw=sp.check_output(['/usr/bin/security','find-generic-password','-s','Claude Code-credentials','-w'],
                         timeout=8,stderr=sp.DEVNULL)
    auth=json.loads(raw)['claudeAiOauth']
    if auth['subscriptionType'] not in ('max','ultra'):
        raise ValueError('Wrong subscription')
    req=urllib.request.Request('https://api.anthropic.com/api/oauth/usage',headers={
        'Authorization':'Bearer '+auth['accessToken'],'anthropic-beta':'oauth-2025-04-20',
        'Cache-Control':'no-cache','User-Agent':'AbsByAI-usage-monitor/1'})
    with urllib.request.urlopen(req,timeout=12) as r:
        if r.url!=req.full_url or int(r.headers.get('Age',0))>90:
            raise ValueError('Invalid source')
        seen=email.utils.parsedate_to_datetime(r.headers['Date'])
        return seen,json.load(r)

def sample():
    seen,usage=usage_reading()
    total=usage['seven_day']
    return seen,total.get('utilization_precise',total['utilization']),stamp(total['resets_at'])

def event(state,text,kind):
    state.setdefault('pending',[]).append(dict(id=uuid.uuid4().hex,reset=state.get('reset'),text=text,kind=kind))

def evaluate(s,reading,clock):
    seen,value,reset=reading
    if (type(value) not in (float,int) or not 0<=value<=100 or abs((seen-clock).total_seconds())>90
            or seen<=stamp(s.get('seen','2000-01-01T00:00:00Z')) or not seen<reset<=seen+7*DAY+timedelta(minutes=2)):
        raise ValueError('Invalid or stale weekly meter')
    reset=(reset+timedelta(seconds=30)).replace(second=0,microsecond=0)
    if seen>=reset:
        raise ValueError('Awaiting rollover')
    prior=stamp(s['reset']) if s.get('reset') else None
    if prior and reset!=prior:
        # A new sample belongs to the new week. Retain the final observed
        # closing-week total with its exact timestamp, never backdate a sample.
        if seen<prior or reset<prior:
            raise ValueError('Unconfirmed reset')
        s.setdefault('closures',[]).append(dict(reset=s['reset'],last_observed=s.get('seen'),
            actual=s.get('actual'),budget=84))
        s.update(paused=False,over=False,pending=[],day=-1,decision=None,latest=None)
    start=reset-7*DAY
    elapsed=(seen-start).total_seconds()
    day=int(elapsed//86400)
    points=Decimal(str(value))
    unit=Decimal(1).scaleb(min(0,points.as_tuple().exponent))
    allowed=(Decimal(str(elapsed))/7200).quantize(unit,rounding=ROUND_HALF_UP)
    over=points>allowed
    checkpoint=day!=s.get('day',-1)
    s.update(reset=reset.isoformat(),seen=seen.isoformat(),actual=value,allowed=float(allowed),day=day)
    s.setdefault('paused',False)
    if s.pop('error',None):
        s['pending']=[r for r in s.get('pending',[]) if r['kind']!='error']
    if over and (not s.get('over') or checkpoint):
        text=f"Claude weekly usage {points}% · budget {allowed}% · {points-allowed} percentage points over. Reset {reset.astimezone(CT):%A %b %d at %I:%M %p} Central."
        if s['paused']:
            text+=' Opus reviews are disabled until reset. Keep reviews disabled until reset or re-enable eligible reviews.'
        else:
            if seen<EARLY:
                text+=' All Claude reviews are temporarily paused until Monday 1:56:52 p.m. Central. Only Google Opus for VSLs and upsell tests is eligible before Thursday.'
            elif seen<RESET:
                text+=' Only Google Opus for VSLs and upsell tests is eligible before Thursday.'
            text+=' Disable Opus reviews until reset or Keep Opus reviews on.'
        event(s,text,'over')
        s['latest']=s['pending'][-1]['id']
    s['over']=over
    return dict(at=seen.isoformat(),actual=value,budget=float(allowed),reset=reset.isoformat(),checkpoint=checkpoint,day=day)

def choose(s,key,action,clock):
    if (not key or key!=s.get('latest') or clock>=stamp(s['reset']) or action not in ('disable','keep','enable','stay')):
        raise ValueError('Expired or unknown response')
    if action=='enable' and clock<EARLY:
        raise ValueError('Mandatory pause')
    if s.get('paused') and action=='keep':
        raise ValueError('Use explicit enable to resume')
    if action=='stay' and not s.get('paused'):
        raise ValueError('No existing pause')
    s.update(paused=action in ('disable','stay'),decision=key)
    s['pending']=[r for r in s.get('pending',[]) if r['id']!=key]

def publish(s):
    d=dict(paused=s.get('paused',False),reset=s.get('reset'),decision=s.get('decision'))
    if not d['reset']:
        return
    if DECISION.exists() and json.loads(DECISION.read_text())==d and s.get('mirrored')==d:
        return
    atomic(DECISION,d)
    s['mirrored']=None
    cmd='umask 077 && mkdir -p ~/.absbyai-editroute/claude-budget && cd ~/.absbyai-editroute/claude-budget && cat > decision.tmp && mv decision.tmp decision.json && cat decision.json'
    reply=sp.check_output(['ssh','-oBatchMode=yes','-oConnectTimeout=4','m2',cmd],input=json.dumps(d),text=True,timeout=12)
    if json.loads(reply)!=d or json.loads(DECISION.read_text())!=d:
        raise ValueError('Decision readback mismatch')
    s['mirrored']=d

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('action',choices=['poll','status','ack','disable','keep','stay','enable'])
    ap.add_argument('event',nargs='?')
    a=ap.parse_args()
    if HOST!='m6':
        raise SystemExit('M6 is the sole monitor')
    HOME.mkdir(parents=True,exist_ok=True,mode=0o700)
    with (HOME/'meter.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        s=json.loads(STATE.read_text()) if STATE.exists() else dict(pending=[])
        if a.action=='poll':
            try:
                row=evaluate(s,sample(),now())
                with (HOME/'weekly.jsonl').open('a') as f:
                    f.write(json.dumps(row)+'\n')
            except Exception as exc:
                if not s.get('error'):
                    event(s,'Claude weekly meter unavailable. Retrying without changing your review choice.','error')
                s['error']=type(exc).__name__+' '+str(getattr(exc,'code',''))
        elif a.action=='ack':
            if not a.event:
                raise ValueError('Specify the delivered alert ID')
            s['pending']=[r for r in s['pending'] if r['id']!=a.event]
        elif a.action!='status':
            choose(s,a.event,a.action,now())
        if a.action!='status':
            atomic(STATE,s)
            try:
                publish(s)
            finally:
                atomic(STATE,s)
        print(json.dumps(s,indent=2))
if __name__=='__main__':
    main()

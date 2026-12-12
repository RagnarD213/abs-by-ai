#!/usr/bin/env python3
"""Two-Mac edit supervision. Collect evidence locally. Only Codex can wake a requesting chat."""
import argparse
import contextlib
import datetime
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import uuid

HOME = Path.home()
ROOT = HOME/'.absbyai-edit-watch'
BATCH = HOME/'.absbyai-batch'
REPO = HOME/'Projects/Claude/Projects/Abs By AI'
HOST = 'm2' if HOME.name == 'danielrose' else 'm6'
CAP = Path('/tmp/absbyai-editcap')
RQ = Path('/tmp/absbyai-renderq')
INTERNAL = ('review','returning','paused','checked')
ACTIVE = ('waiting','promoted','active','stalled')+INTERNAL
REVIEW = ('with-dan','delivered','delivered-unreviewed','needs-dan','draft_review')
def read(path, default=None):
    try:
        return path_data(path)
    except FileNotFoundError:
        return default

def path_data(path):
    return json.loads(path.read_text())

def save(path, value):
    path.parent.mkdir(mode=0o700,exist_ok=True,parents=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,mode='w',delete=False) as f:
        json.dump(value,f,sort_keys=True,indent=1)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,path)

def locked(path):
    try:
        with path.open('rb') as f:
            try:fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:return True
    except FileNotFoundError:pass
    return False

def identity(t):
    try:return str(uuid.UUID(str(t)))
    except ValueError:return ''

def signins(now):
    path=ROOT/'logins.json'
    recent=read(path,{})
    if 0<=now-recent.get('at',0)<600:return recent
    base=HOME/'.absbyai-edit-runtime'
    release=base/'releases'/path_data(base/'current.json')['commit']
    sys.path.insert(0,str(release/'scripts/edit-queue'))
    import eq_common as eq
    eq.unshadow()
    cfg=eq.load_config()
    def run(argv,**kw):
        kw['timeout']=10
        return subprocess.run(argv,**kw)
    status={}
    for key,command in [('claude',['auth','status']),('codex',['login','status'])]:
        status[key]=(cfg['executors'][key].get('auth_check')==command and eq.auth_ok(key,cfg,run)[0])
    result=dict(at=now,checks=status)
    save(path,result)
    return result

def cpu_tree():
    """Compare actual processing with a held slot, including child processes."""
    children={}; seconds={}
    listing=subprocess.check_output(['/bin/ps','-A','-o','pid=,ppid=,time='],timeout=8,text=True)
    for line in listing.splitlines():
        try:
            pid,parent,clock=line.split()
            parts=clock.replace('-',':').split(':')
            value=sum(float(x)*factor for x,factor in zip(reversed(parts),(1,60,3600,86400)))
            children.setdefault(int(parent),[]).append(int(pid))
            seconds[int(pid)]=value
        except ValueError:continue
    def total(pid):
        todo=[pid];seen=set()
        while todo:
            item=todo.pop()
            if item in seen:continue
            seen.add(item)
            todo.extend(children.get(item,()))
        return round(sum(seconds.get(i,0) for i in seen),2)
    return total

def track_renders(observed,previous,now):
    for job,x in observed.items():
        signature=x.get('work')
        if not signature:continue
        prev=previous.get(job,{})
        x['progress_at']=prev.get('progress_at',now) if signature==prev.get('work') else now

def request_time(e):
    # A waiter launched before rollout can start with an older copy of editcap.
    # Keep the same attempt through promotion, work and review in that case too.
    return e.get('request_at') or e.get('waiting_since') or e.get('active_since') or e['since']

def capture(now):
    import importlib
    sys.path.insert(0,str(REPO/'.claude/skills/_shared/editcap'))
    ec=importlib.import_module('editcap')
    # Use the existing lock and ordering. An idle queue otherwise settles only on a new call.
    registry=read(CAP/'registry.json')
    reboot=registry is None
    if registry and any(e['state'] in ('waiting','promoted','active')+INTERNAL for e in registry['edits'].values()):
        with ec._locked():
            registry=path_data(CAP/'registry.json')
            before=json.dumps(registry,sort_keys=True)
            ec.settle(registry,*ec._context())
            if json.dumps(registry,sort_keys=True)!=before:
                ec._save(registry)
    if reboot:registry=read(ROOT/'owners.json',{'edits':{}})
    observed={}
    cpu=cpu_tree()
    previous=read(ROOT/'snapshot.json',{})
    def slot(j):
        return observed.setdefault(ec.job_code(j) or ec.job_priority.job_id(j),dict(running=0,queued=0,oldest=now,finished=0))
    for p in (RQ/'slots').glob('*.json'):
        s=read(p,{})
        if not s.get('group'):continue
        x=slot(s['group'])
        if locked(p.with_suffix('.lock')):
            x['running']+=1
            x.setdefault('work',{})[p.stem]=[s.get('start'),s.get('pid'),cpu(s.get('pid'))]
        else:x['finished']=max(x['finished'],s.get('ended') or 0)
    for p in (RQ/'queue').glob('*.json'):
        if p.name.startswith('.') or not locked(p):continue
        s=read(p,{})
        if s.get('group'):
            x=slot(s['group'])
            x['queued']+=1
            x['oldest']=min(x['oldest'],s.get('created',now))
    for p in Path('/tmp/absbyai-stallwatch/runs').glob('*.json'):
        s=read(p,{})
        if s.get('end') and s.get('job'):
            x=slot(s['job'])
            if s['end']>x.get('exit_time',0):x.update(exit_time=s['end'],code=s.get('exit'))
    track_renders(observed,previous.get('render',{}),now)
    edits={}
    for job,e in registry['edits'].items():
        if e['state'] not in ACTIVE+REVIEW:continue
        if e['state'] in REVIEW and now-e['since']>48*3600:continue
        # Temporary local capacity reservations are not editors, even on both Macs.
        if e.get('cap_transition'):continue
        request=request_time(e)
        edits[job]=dict(host=HOST,job=job,request=request,state=e['state'],title=e.get('title',''),
                        thread=identity(e.get('wake')) if e.get('ai')=='codex' else '',ai=e.get('ai',''),
                        since=e['since'],started=e.get('active_since',0),last=e.get('last_seen',0),link=e.get('link') or '',
                        review=e.get('review_event',e['since']),reboot=reboot,**observed.get(job,{}))
    gate=read(BATCH/'start-block.json',{})
    canary=read(BATCH/'canary-latest.json',{})
    failures=[r['executor']+' '+r['role'] for r in canary.get('rows',[]) if not r.get('passed')]
    physical=Path('/Volumes/Extreme' if HOST=='m2' else '/Volumes/SSK SSD')
    return dict(at=now,host=HOST,edits=edits,render=observed,free=round(shutil.disk_usage(HOME).free/2**30,1),
                external=round(shutil.disk_usage(physical).free/2**30,1) if physical.is_mount() else None,
                gate=gate.get('start_block'),gate_at=gate.get('at',0),launcher=canary.get('finished',0),
                failed=failures,logins=signins(now),rotation=(ROOT/'fairness.enabled').exists())

def chats():
    with contextlib.closing(sqlite3.connect((HOME/'.codex/sqlite/codex.db').as_uri()+'?mode=ro',uri=True,timeout=3)) as db:
        active={i:t/1000 for i,t in db.execute('select thread_id,observed_at_ms from active_chat_turns')}
        checks=list(db.execute("""select target_thread_id,name,prompt,rrule,next_run_at,last_run_at
            from automations where kind='heartbeat' and status='ACTIVE'"""))
    return active,checks

def verified(checks,thread,job,now):
    for tid,name,prompt,rule,due,last in checks:
        if tid!=thread or not due or not (-180<=due/1000-now<=660):continue
        if job and not re.search(r'(?<![A-Z0-9])'+re.escape(job).replace(r'\-',r'-?')+r'(?![A-Z0-9])',(prompt+' '+name).upper()):continue
        if not job and 'edit-watch' not in prompt:continue
        if 'FREQ=MINUTELY' in rule and re.search(r'INTERVAL=(?:[1-9]|10)(?:;|$)',rule):
            return True
    return False

def recent_lines(f,since):
    # Find the first relevant portion of a timestamp-ordered transcript. Image-heavy
    # tool results alone can be larger than 16 MB. Never drop a final post by size.
    lo,hi=0,os.fstat(f.fileno()).st_size
    while hi-lo>1048576:
        mid=(lo+hi)//2
        f.seek(mid)
        f.readline()
        offset=f.tell()
        prefix=f.read(100)
        match=re.match(rb'\s*\{\s*"timestamp"\s*:\s*"([^"]+)"',prefix)
        if not match or offset>=hi:
            hi=mid
            continue
        try:stamp=datetime.datetime.fromisoformat(match[1].decode().replace('Z','+00:00')).timestamp()
        except ValueError:break
        if stamp<since:lo=offset
        else:hi=mid
    f.seek(lo)
    yield from f

def posted(thread,link,since,metrics=None):
    """Only an actual assistant post after readiness counts. No transcript content is copied."""
    if not link or not thread:return 0
    with contextlib.closing(sqlite3.connect((HOME/'.codex/state_5.sqlite').as_uri()+'?mode=ro',uri=True,timeout=3)) as db:
        row=db.execute('select rollout_path from threads where id=?',(thread,)).fetchone()
    if not row or not Path(row[0]).is_file():return 0
    with open(row[0],'rb') as f:
        prompts=0;last_prompt=0
        for line in recent_lines(f,since):
            if link.encode() not in line and b'user' not in line:continue
            try:
                event=json.loads(line)
                p=event['payload']
                stamp=datetime.datetime.fromisoformat(event['timestamp'].replace('Z','+00:00')).timestamp()
            except (ValueError,KeyError):continue
            if stamp<since:continue
            if p.get('type')=='user_message' or p.get('role')=='user':
                msg=(p.get('message') or ' '.join(c.get('text','') for c in p.get('content',[]))).strip()
                if stamp-last_prompt>1 and len(msg)<600 and not msg.startswith(('<','#')) and re.search(r'(?i)\b(?:link|where is|where.s|ready|review|still waiting|finished|stalled|update|done yet)\b',msg):
                    prompts+=1;last_prompt=stamp
                continue
            if event['type']=='event_msg' and p.get('type')=='task_complete':
                text=p.get('last_agent_message') or ''
            elif event['type']=='response_item' and p.get('role')=='assistant' and p.get('phase')=='final_answer':
                text=' '.join(c.get('text','') for c in p.get('content',[]))
            else:continue
            if re.search(re.escape(link)+r'(?=$|[\s)>\]"]|[.,!](?:\s|$))',text) and not any(k in text.lower() for k in ('not ready','isn’t ready',"isn't ready",'broken link','previous round','still pending')):
                if metrics is not None:metrics['possible_reminders']=prompts
                return stamp
        if metrics is not None:metrics['possible_reminders']=prompts
    return 0

def combine(local,remote,batches,catalog,config,now):
    """Prefer the exact batch over its worker slot. Ignore superseded rounds."""
    jobs={}
    alerts=[]
    for source in (local,remote):
        for j,e in source['edits'].items():
            # Also handle a cached observation from before the capacity transition.
            if j=='CAP-HOLD' and not e.get('thread') and not e.get('ai'):continue
            if e['state'] not in ACTIVE and e['since']<config['since']:continue
            if e['state']=='stalled' and e['since']<config['since']:continue
            if j in jobs and e['state'] in ACTIVE and jobs[j]['state'] in ACTIVE:
                alerts.append(j+' has two owners. Check placement.')
                jobs[j]['conflict']=True
                continue
            if j not in jobs or jobs[j]['since']<e['since']:jobs[j]=e.copy()
    for name,b in batches.items():
        for key,r in b['jobs'].items():
            when=r['queued_at']
            job=r['id']
            if r['status']=='taken-over':continue
            if r.get('held') or not b.get('enabled'):
                if jobs.get(job,{}).get('request',0)<=when:jobs.pop(job,None)
                continue
            if not r.get('request_thread') and name not in config['bindings']:continue
            if r.get('executor')!='codex':continue
            existing=jobs.get(job,{})
            if existing.get('conflict'):continue
            if existing.get('request',0)>when and r.get('ended',0)<existing['request'] and r['status'] not in ('queued','claimed'):continue
            if job in jobs and jobs[job].get('batch') and jobs[job]['request']>when:continue
            host=(r.get('claim') or {}).get('owner') or r.get('placement','any')
            if host=='any' and existing.get('host'):host=existing['host']
            if r['status'] in REVIEW+('blocked',) and r.get('ended',0)<config['since']:continue
            if r['status']=='queued' and r.get('not_before',0)>now:continue
            src=local if host=='m6' else remote
            outcome=r.get('outcome') or {}
            jobs[job]=dict(job=job,title=r['title'],ai='codex',host=host,batch=name,request=when,
                           thread=identity(r.get('request_thread') or config['bindings'].get(name)),
                           visible=r.get('visible_round',r['round']),state=r['status'],since=when,
                           last=(r.get('claim') or {}).get('heartbeat',0),review=r.get('ended') or when,
                           link=outcome.get('link') or outcome.get('review_url') or '',
                           **src['render'].get(job,{}))
    for j,e in list(jobs.items()):
        if e.get('conflict'):del jobs[j];continue
        row=catalog.get(j,{})
        if row.get('hold') or row.get('state') in ('finalized','uploaded','cancelled'):
            del jobs[j];continue
        binding=config['bindings'].get(j)
        if binding and not e['thread'] and not e.get('ai') and e['request']<=config['since']:
            e.update(thread=identity(binding),ai='codex')
        if e.get('ai')!='codex':
            if e.get('ai')=='claude' and e['state'] in ACTIVE and not e.get('running') and not e.get('queued'):
                if e['state']=='promoted' and now-e['since']>600:alerts.append(j+' has an unclaimed slot on '+e['host'])
                if e['state']=='active' and now-max(e['since'],e['last'])>1200:alerts.append(j+' has no recent queue activity on '+e['host'])
            del jobs[j];continue
        if not e.get('thread'):
            alerts.append(j+' has no verified requesting chat on '+e['host'])
            del jobs[j];continue
        ready=row.get('review_ready_at') or 0
        if row.get('state') in ('delivered','draft_review') and ready>=e['request'] and e['state']!='claimed':
            e.update(state='draft_review',review=ready,link=row.get('review_url') or e['link'])
        e['key']=hashlib.sha256((j+'|'+str(e['request'])+'|'+e['thread']+'|'+e.get('batch','')).encode()).hexdigest()[:20]
    return jobs,alerts

def classify(e,now,active,checked):
    if e.get('reboot'):return 'verify-owner'
    state=e['state']
    if state in INTERNAL:return 'editing'
    if state in REVIEW+('blocked',):
        if e.get('posted'):return 'posted'
        if now-e['review']<60:return 'posting'
        return 'check-delivery' if state!='blocked' else 'report-blocker'
    if e.get('running') and now-e.get('progress_at',now)>=1200:return 'inspect-render'
    if state=='claimed':
        return 'check-worker' if now-e['last']>600 else 'worker'
    if state=='queued':return 'batch-wait'
    if e.get('running'):return 'rendering'
    if e.get('queued'):return 'render-wait'
    if state=='waiting':
        return 'waiting' if active or checked else 'restore-check'
    if state=='promoted':
        return 'verify-start' if now-e['since']>=180 else 'starting'
    if state=='stalled':return 'verify-start'
    if state=='active':
        done=max(e.get('finished',0),e.get('exit_time',0))
        if done>=e['since'] and now-done>=90 and not active and e.get('last',0)<=done+150:
            return 'check-result'
        if now-max(e['since'],e['last'],done)>1200:return 'check-progress'
    return 'editing'

ACTIONS={'inspect-render','restore-check','verify-start','check-progress','verify-owner','check-result','check-delivery','report-blocker','check-worker'}

def assess(e,now,active,checked,records,system):
    key=e['key']
    row=records.setdefault(key,dict(job=e['job'],thread=e['thread'],request=e['request'],first_seen=now,events={}))
    row.update(last_seen=now,host=e['host'],batch=e.get('batch'),title=e.get('title'))
    if e.get('visible'):row['visible']=e['visible']
    if e['state']=='promoted' or (e['state']=='active' and e.get('started',0)>e['since']>=e['request']):
        row['promoted']=e['since']
    if e['state']=='active' and e.get('started',0)>=e['request']:
        row['started']=e['started']
    if row.get('promoted') and e['state'] in ('promoted','active','stalled'):
        delay=round((row.get('started') or now)-row['promoted'])
        row['start_delay_seconds']=max(0,delay)
    if e['state'] in REVIEW:
        stamp=e['review']
        if row.get('review')!=stamp or row.get('link')!=e['link']:
            row.update(review=stamp,link=e['link'],posted=0)
            row.pop('delay_seconds',None)
        if not row.get('posted'):row['posted']=posted(e['thread'],e['link'],stamp,row)
        e['posted']=row.get('posted')
        if e['posted']:row['delay_seconds']=round(e['posted']-stamp)
    decision=classify(e,now,active,checked)
    row['state']=decision
    e['decision']=decision
    e['edit_wait_minutes']=round(max(0,now-e['request'])/60,1) if e['state'] in ('waiting','queued','promoted') else 0
    e['render_wait_minutes']=round((now-e['oldest'])/60,1) if e.get('queued') else 0
    e['coverage']=('requesting chat check verified' if checked else
                   'requesting chat active' if active else
                   'queue worker confirmed' if decision=='worker' else
                   'two-Mac follow-up verified' if system else 'restart unverified')
    if e['state'] in ('waiting','queued','promoted') or e.get('queued'):
        row['wait_through']=now
    row['max_wait']=max(row.get('max_wait',0),e['edit_wait_minutes'])
    row['max_render_wait']=max(row.get('max_render_wait',0),e['render_wait_minutes'])
    if e['state']=='stalled':row['expired']=True
    if decision=='inspect-render':
        row['max_quiet']=max(row.get('max_quiet',0),round((now-e['progress_at'])/60,1))
    if decision=='check-progress':
        row['max_quiet']=max(row.get('max_quiet',0),round((now-max(e['last'],e['since'],e.get('finished',0)))/60,1))
    if decision not in ACTIONS:return None
    episode=str(e.get('review') if decision=='check-delivery' else e['since'])
    if decision=='inspect-render':episode=str(e['progress_at'])
    if decision=='check-result':episode=str(max(e.get('finished',0),e.get('exit_time',0)))
    if decision=='check-progress':episode=str(e.get('last',0))
    action=decision+'-'+episode
    entry=row['events'].setdefault(action,dict(first=now))
    if entry.get('resolved'):return None
    if entry.get('sent'):
        if now-entry['sent']<600:return None
        return 'escalate'
    if entry.get('claim_until',0)>now:return None
    if entry.get('token'):return 'escalate'  # crash after claim, unknown delivery
    e['action']=action
    if active and now-entry['first']<300:return None
    return 'inspect' if active or decision in ('verify-owner','check-worker','inspect-render') else 'follow-up'

def health(hosts,now):
    alerts=[]
    for s in hosts:
        h=s['host']+' '
        if s.get('gate'):alerts.append(h+'cannot start edits: '+s['gate'])
        if now-s['gate_at']>600:alerts.append(h+'dispatcher has not checked in for ten minutes')
        if s['failed']:alerts.append(h+'launcher check failed: '+', '.join(s['failed']))
        for editor,ok in s.get('logins',{}).get('checks',{}).items():
            if not ok:alerts.append(h+editor+' sign-in check failed')
        if s['free']<20:alerts.append(h+'internal drive below 20 GiB')
        if s['external'] is None or s['external']<30:alerts.append(h+'editing drive missing or below reserve')
    return alerts

def ssh(command,payload=''):
    return subprocess.run(['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=4','m2',command],
                          input=payload,capture_output=True,text=True,timeout=12,check=True).stdout

def notify(lines):
    if not lines:return
    title='Edit queue needs attention'
    script='on run argv\ndisplay notification (item 1 of argv) with title (item 2 of argv)\nend run'
    subprocess.run(['/usr/bin/osascript','-e',script,'--',' · '.join(lines)[:230],title],check=True,timeout=8)

def trial(records,start,now):
    rounds=sorted([r for r in records.values() if r['request']>=start],key=lambda r:r['request'])
    # Do not select only fast successes. Keep misses and incomplete work in the first ten.
    sample=rounds[:10]
    crosses=lambda r: datetime.date.fromtimestamp(r['request'])<datetime.date.fromtimestamp(r.get('wait_through') or r['request'])
    overnight=next((r for r in rounds if crosses(r)),None)
    def summarize(r):
        delay=r.get('delay_seconds')
        return dict(job=r['job'],host=r['host'],request=r['request'],state=r['state'],
                    round=r.get('visible'),attempt=r.get('batch'),start_delay_seconds=r.get('start_delay_seconds'),
                    possible_reminders=r.get('possible_reminders',0),misses=r.get('misses',[]),
                    delivery_seconds=delay,over_target=delay>600 if delay is not None else None,
                    max_wait_minutes=r.get('max_wait',0),max_render_wait_minutes=r.get('max_render_wait',0),
                    max_unexplained_minutes=r.get('max_quiet',0),followups=sum(1 for v in r['events'].values() if v.get('sent')),
                    expired=r.get('expired',False))
    complete=bool(len(sample)==10 and overnight and all(r.get('posted') for r in sample+[overnight]))
    return dict(at=now,since=start,rounds=[summarize(r) for r in sample],
                overnight=summarize(overnight) if overnight else None,
                completed=complete,within_targets=bool(complete and not any(r.get('misses') or r.get('expired')
                    or r.get('delay_seconds',0)>600 or r.get('start_delay_seconds',0)>600 for r in sample+[overnight])))

def scan(config,now,live):
    local=capture(now)
    save(ROOT/'snapshot.json',local)
    if HOST=='m2':return local
    records=read(ROOT/'records.json',{})
    proof=dict(at=now,jobs={})
    alerts=health([local],now)
    actions=[];jobs={}
    try:
        remote=json.loads(ssh('cat ~/.absbyai-edit-watch/snapshot.json'))
        if remote['host']!='m2' or not -30<=now-remote['at']<=300:raise ValueError('M2 observation stale')
        alerts+=health([remote],now)
        batch=BATCH/'snapshot.json'
        if now-batch.stat().st_mtime>420:raise ValueError('queue ownership snapshot stale')
        snap=path_data(batch)
        catalog={r['id']:r for r in path_data(REPO/'Handoffs/video-editing/jobs.json')['jobs']}
        jobs,problems=combine(local,remote,snap['batches'],catalog,config,now)
        alerts+=problems
        for notice in problems:
            if 'has two owners' in notice:
                for r in records.values():
                    if r['job']==notice.split()[0] and now-r['last_seen']<360:
                        misses=r.setdefault('misses',[])
                        if 'ownership conflict' not in misses:misses.append('ownership conflict')
        active,checks=chats()
        system=verified(checks,config['thread'],'',now)
        if live and not system:alerts.append('Codex recovery check missing or overdue')
        for j,e in jobs.items():
            tid=e['thread']
            busy=now-active.get(tid,0)<180
            checked=verified(checks,tid,j,now)
            result=assess(e,now,busy,checked,records,system)
            record=records[e['key']]
            misses=record.setdefault('misses',[])
            for missed,reason in (
                (record.get('expired'),'slot expired'),
                (record.get('start_delay_seconds',0)>600,'over ten minutes to start'),
                (e['state'] in REVIEW and (e.get('posted') or now)-e['review']>600,'review post over ten minutes'),
                (e['decision'] in ('inspect-render','check-progress'),'no observed progress for twenty minutes')):
                if missed and reason not in misses:
                    misses.append(reason)
                    alerts.append(j+' '+reason)
            proof['jobs'][j]={k:e[k] for k in ('thread','coverage','request')}
            if result=='escalate':
                alerts.append(j+' needs verification after a missed or uncertain follow-up')
            elif result:
                if not snap['control'].get('enabled') and e['state'] not in REVIEW:
                    alerts.append(j+' cannot resume while starts are off')
                else:actions.append(dict(key=e['key'],job=j,thread=tid,host=e['host'],action=e['action'],mode=result,batch=e.get('batch')))
        if live:
            save(ROOT/'proof.json',proof)
            ssh('umask 077; cat > ~/.absbyai-edit-watch/proof.tmp && mv ~/.absbyai-edit-watch/proof.tmp ~/.absbyai-edit-watch/proof.json',json.dumps(proof))
    except Exception as error:
        actions=[]
        alerts.append('Recovery paused until ownership is verified: '+str(error)[:150])
    if live:
        save(ROOT/'records.json',records)
        metrics=trial(records,config['since'],now)
        save(ROOT/'trial.json',metrics)
        if metrics['completed']:alerts.append('Ten rounds plus overnight checked. See the trial report.')
    board=dict(at=now,jobs=jobs,actions=actions,alerts=alerts)
    save(ROOT/('board.json' if live else 'preview.json'),board)
    if live:
        old=read(ROOT/'alerts.json',[])
        new=[a for a in alerts if a not in old]
        if new:notify(new)
        save(ROOT/'alerts.json',alerts)
    return board

def main():
    p=argparse.ArgumentParser()
    p.add_argument('command',choices=['tick','preview','actions','status','claim','sent','resolved','failed'])
    p.add_argument('key',nargs='?')
    p.add_argument('token',nargs='?')
    a=p.parse_args()
    os.umask(0o077)
    config=path_data(ROOT/'config.json')
    with (ROOT/'watch.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        now=time.time()
        if a.command in ('tick','preview'):
            board=scan(config,now,a.command=='tick' and (ROOT/'live').exists())
            if a.command=='preview':print(json.dumps(board,indent=1))
            return
        if HOST!='m6':p.error('Use the M6 as the recovery coordinator')
        board=path_data(ROOT/'board.json')
        if now-board['at']>300:sys.exit('Stale M6 collector. Verify ownership before any follow-up.')
        records=read(ROOT/'records.json',{})
        if a.command=='status':
            print(json.dumps(board,indent=2));return
        if a.command=='actions':
            pending=[]
            for action in board['actions']:
                event=records.get(action['key'],{}).get('events',{}).get(action['action'],{})
                if not event.get('sent') and not event.get('resolved') and event.get('claim_until',0)<now:pending.append(action)
            print(json.dumps(dict(actions=pending,alerts=board['alerts'])));return
        if not a.key or a.key not in records:p.error('unknown attempt')
        row=records[a.key]
        if a.command=='claim':
            if not (ROOT/'live').exists():sys.exit('Collector is not enabled')
            fresh=scan(config,now,True)
            action=next((v for v in fresh['actions'] if v['key']==a.key),None)
            if not action:sys.exit('No longer pending')
            records=path_data(ROOT/'records.json')
            entry=records[a.key]['events'][action['action']]
            action['token']=uuid.uuid4().hex
            entry.update(token=action['token'],claim_until=now+300)
            print(json.dumps(action))
        else:
            entry=next((v for v in row['events'].values() if a.token and v.get('token')==a.token),None)
            if not entry:sys.exit('No matching claim')
            entry.pop('token')
            entry[a.command]=now
            if a.command=='failed':
                entry.update(sent=now-600)
        save(ROOT/'records.json',records)
if __name__=='__main__':main()

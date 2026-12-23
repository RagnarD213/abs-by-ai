"""Read-only macOS observer. No scheduler imports, writes, external volumes or raw CLI output."""
import ctypes as C
import fcntl
import hashlib
import itertools
import json
import os
import re
import resource
import signal
import socket
import stat
import struct
import subprocess
import sys
import time
from pathlib import Path

import review_handoff
import desk_records

HERE = Path(__file__).resolve().parent
STATES = {'review','returning','paused','checked','active','promoted','waiting','with-dan','stalled','parked','finished'}
POLICY = json.loads((HERE/'policy.json').read_text())
_cache = {}


def raw(p, limit=1048576, tail=False):
    # Never follow record symlinks, wait on FIFOs or read an unbounded history.
    fd = os.open(p, os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW)
    with os.fdopen(fd,'rb') as f:
        st=os.fstat(fd)
        if not stat.S_ISREG(st.st_mode): raise ValueError()
        cut = st.st_size>limit
        if cut:
            if not tail: raise ValueError()
            f.seek(-limit,2)
        data=f.read(limit+1)
        if len(data)>limit: raise ValueError()
        return (data.partition(b'\n')[2] if cut else data),cut


def read(p):
    return json.loads(raw(p)[0])


HUB_PAGES = Path.home()/'Library/Application Support/AbsByAI Review Hub/pages'
DEFAULT_QUESTION = 'Ready for your review: open the page and give your notes or approval.'


def hub_review(job, pages=HUB_PAGES):
    """Newest registered review page whose folder belongs to this job (2026-11-19).

    Editors sometimes release for review without --question/--link; the review hub
    still records each page's folder, so the desk can show the real link."""
    want = str(job).upper()
    best = None
    try:
        names = os.listdir(pages)
    except OSError:
        return None
    for name in names:
        if not re.fullmatch(r'\d{2,5}\.json', name):
            continue
        try:
            entry = read(pages/name)
            mtime = os.lstat(pages/name).st_mtime
        except (OSError, ValueError):
            continue
        parts = [x.upper() for x in Path(str(entry.get('root', ''))).parts]
        if want in parts and (best is None or mtime > best[0]):
            best = (mtime, int(entry['port']))
    return 'http://127.0.0.1:%d/' % best[1] if best else None


def memo(p, fn):
    st=p.stat()
    stamp=st.st_ino,st.st_mtime_ns,st.st_size
    if _cache.get(p,(None,))[0]!=stamp: _cache[p]=(stamp,fn(raw(p)[0]))
    return _cache[p][1]


def key(s):
    s=str(s).upper().removeprefix('WORK:')
    # Any suffix on the blind project is discarded before JSON serialization.
    if re.fullmatch(r'PG:\d+',s):return 'Unassigned render work'
    if re.search(r'DS[-_ ]?0?98(?!\d)',s): return 'DS-98'
    m=re.match(r'^([A-Z]{2,3})-?(\d{1,3}[A-Z]?)(?!\d)',s)
    if m: return m[1]+'-'+m[2]
    if s == 'CLIPLIB-V2':return s
    if re.fullmatch(r'(?:REALDEMOS|EXDEMO|SHOOT|SRM)(?:-[A-Z0-9]+){0,4}',s):return s
    return 'Unidentified project'


def get_catalog(path):
    return memo(path, lambda b: {e['id']: e for e in json.loads(b)['jobs']})


def get_titles(repo):
    catalog=get_catalog(repo/'Handoffs/video-editing/jobs.json')
    return {key(ident):row.get('title', ident) for ident,row in catalog.items()}


def kernel():
    k=C.CDLL(str(HERE/'kernel.dylib'))
    k.idle_seconds.restype=C.c_double
    k.matches.argtypes=[C.c_int,C.c_double,C.c_int]
    return k


def locked(fd):
    # Darwin F_GETLK is a query only. -1 owner PID is expected for BSD flock.
    fmt='qqihh'
    ans=fcntl.fcntl(fd,fcntl.F_GETLK,struct.pack(fmt,0,0,0,fcntl.F_WRLCK,0))
    return struct.unpack(fmt,ans)[3]!=fcntl.F_UNLCK


def render_rows(rq,k,resolve=key,steps=None):
    out=[]
    for sub in ('slots','queue'):
        directory=rq/sub
        names=list(itertools.islice(directory.iterdir(),257))
        if len(names)>256 or (sub=='slots' and not any(p.suffix=='.lock' for p in names)):raise ValueError()
        for p in names:
            if p.name.startswith('.') or p.suffix!=('.lock' if sub=='slots' else '.json'):continue
            fd=os.open(p,os.O_RDONLY|os.O_NONBLOCK|os.O_NOFOLLOW)
            try:
                if not stat.S_ISREG(os.fstat(fd).st_mode): raise ValueError()
                if not locked(fd):continue
                h=read(p.with_suffix('.json')); is_slot=sub=='slots'
                t=h['start' if is_slot else 'created']
                if h.get('ended') or not k.matches(int(h['pid']),float(t),fd) or not locked(fd):raise ValueError()
                if h.get('scheduler_version',5) not in (1,2,3,4,5,6):raise ValueError()
                cores=(int(h.get('cores') or {'heavy':4,'light':2,'quick':2}[h['pool']])) if is_slot else 0
                if is_slot and cores<=0:raise ValueError()
                ident = resolve(h.get('display_job') or h['group'])
                where = h.get('cwd','')
                if ident == 'Unassigned render work':
                    # Only extract project-folder names. Never expose command lines.
                    pids = ','.join(str(int(x)) for x in (h['pid'], h.get('ppid')) if x)
                    args = subprocess.run(['/bin/ps','-ww','-p',pids,'-o','command='],
                                          capture_output=True, text=True, timeout=1).stdout
                    folders = re.findall(r'/_edit_work/([A-Za-z0-9_-]+)(?:/|$)', args)
                    where += ' ' + args
                    owners = {resolve(folder) for folder in folders}
                    if len(owners)==1:
                        ident = owners.pop()
                    elif not owners:
                        # A label such as "WV-05 R1 review whisper" names its job.
                        named = resolve(h.get('label') or '')
                        if named not in ('Unidentified project','Unassigned render work'):
                            ident = named
                if ident == 'SRM-GOLDENROOTS-JOINTVIGOR':
                    rounds = set(re.findall(r'/SRM-goldenroots-jointvigor/claude-r(\d+)(?:/|$)', where, re.I))
                    if len(rounds)==1:
                        ident = 'SRM-JV-R'+rounds.pop()
                if steps is not None and h.get('measured'):
                    steps.setdefault(ident,[]).append(dict(running=is_slot,estimate=float(h['measured']),since=float(t)))
                out.append((ident,is_slot,cores,bool(h.get('priority')),h.get('scheduler_version',5),bool(h.get('check'))))
            finally:os.close(fd)
    return out


def routes(d,window,now,resolve=key):
    line=read(d/'waiting.json')
    if not isinstance(line,dict):raise ValueError()
    buf,cut=raw(d/'decisions.jsonl',262144,True); latest={}; times=[]
    for s in buf.splitlines():
        e=json.loads(s); t=float(e['t']);times.append(t)
        if t>now+5 or (len(times)>1 and t<times[-2]-1):raise ValueError()
        if now-t<=window:latest[resolve(e['job'])]=None if e.get('dry') else e['host']
    if cut and (not times or times[0]>now-window):raise ValueError()
    if any(x not in ('m6','m2','wait',None) for x in latest.values()): raise ValueError()
    return {'line':sorted({resolve(j) for j in line if not j.startswith('-')}), 'reserved':{h:[j for j,v in latest.items() if v==h] for h in ('m6','m2')}}


def version(p): return memo(p,lambda b:hashlib.sha256(b).hexdigest())


def stamp(paths):
    def one(p):
        try:
            s=p.lstat();return s.st_ino,s.st_mtime_ns,s.st_size
        except FileNotFoundError:return None
    return tuple(one(p) for p in paths)


def observe(host,repo=None,tmp=Path('/tmp'),home=None,clock=time.time):
    now=clock(); home=home or Path.home()
    repo=repo or home/('Documents/Claude/Projects/Abs By AI' if host=='m2' else 'Projects/Claude/Projects/Abs By AI')
    shared=repo/'.claude/skills/_shared'
    rq=Path(os.getenv('GATE_DIR',tmp/'absbyai-renderq')); ec=Path(os.getenv('EDITCAP_DIR',tmp/'absbyai-editcap'))
    route=Path(os.getenv('EDITROUTE_DIR',home/'.absbyai-editroute'))
    pr=Path(os.getenv('EDIT_PRIORITY_DIR',route)); storage=Path(os.getenv('EDIT_STORAGE_DIR',route))
    fallback=tmp/'absbyai-editroute'
    if not route.is_dir() and fallback.is_dir():route=fallback
    out={'host':host,'issues':[],'observed':now,'jobs':[], 'renders':None,'tickets':None,'used':None}
    def section(msg,fn):
        try:return fn()
        except (OSError,ValueError,TypeError,KeyError,AttributeError,IndexError,OverflowError):out['issues'].append(msg)
    cfg=section('Host settings unavailable',lambda:read(Path(os.getenv('EDITROUTE_HOSTS',shared/'editroute/hosts.json'))))
    hc={}
    if cfg:
        def config():
            h=cfg['hosts'][host]
            if cfg['primary']!='m6' or socket.gethostname().split('.')[0].lower() not in [n.lower() for n in h['names']]:raise ValueError()
            if min(int(h[v]) for v in ('slots','cores_present','cores_away','away_after_min'))<=0:raise ValueError()
            out['cap']=int(os.getenv('EDITCAP_MAX') or h['slots']);out['first']=h['first'];return h
        hc=section('Host identity or limits unknown',config) or {}
    def verify():
        if any(version(shared/p) not in (v if isinstance(v,list) else [v]) for p,v in POLICY.items()):raise ValueError()
    section('Installed scheduler version needs checking',verify)
    runtime=home/'.absbyai-edit-runtime'
    out['sharing']=(home/'.absbyai-edit-watch/review-sharing.enabled').is_file()
    def pinned():
        ref=read(runtime/'current.json')
        if not re.fullmatch('[a-f0-9]{40}',ref['commit']):raise ValueError()
        root=runtime/'releases'/ref['commit']
        if version(root/'manifest.json')!=ref['manifest_sha256']:raise ValueError()
        for name in POLICY:
            if version(root/'.claude/skills/_shared'/name)!=version(shared/name):raise ValueError()
        return ref['commit'][:10]
    if home==Path.home() or runtime.exists():
        out['release']=section('Pinned scheduler differs or cannot be verified',pinned)
    k=section('Kernel observations unavailable',kernel)
    if hc and k:
        idle=k.idle_seconds() if host=='m6' else -1
        away=idle>=60*hc['away_after_min']
        switch=home/'.absbyai-away.json'
        if host=='m6' and switch.is_file():
            setting=section('Away switch unreadable',lambda:read(switch)) or {}
            elapsed=now-setting.get('t',0)-setting.get('grace_s',120)
            away |= now<setting.get('until',0) and (elapsed<=0 or idle<0 or idle>=elapsed-15)
        out.update(budget=hc['cores_away' if away else 'cores_present'],presence=('away' if away else 'recent input' if idle>=0 else 'input unknown') if host=='m6' else 'fixed')
    def pressure():
        val=C.c_int(); size=C.c_size_t(C.sizeof(val))
        if C.CDLL(None).sysctlbyname(b'kern.memorystatus_vm_pressure_level',C.byref(val),C.byref(size),None,0) or val.value not in (1,2,4): raise ValueError()
        return {1:'normal',2:'warning',4:'critical'}[val.value]
    out['pressure']=section('Memory pressure unknown',pressure)
    out['loadGuard']=bool(hc.get('load_guard') and os.getloadavg()[1]>(os.cpu_count() or 1))
    def features():
        # renderq.feature() reads a missing file as "all defaults" (a restart clears /tmp).
        # A damaged file is still an error.
        try:f=read(rq/'features.json')
        except FileNotFoundError:f={}
        if not isinstance(f,dict) or not all(type(f.get(x,False)) is bool for x in ('priority','fairness','borrowing')):raise ValueError()
        out['fairness']=f.get('fairness',(home/'.absbyai-edit-watch/fairness.enabled').exists())
        out['stepLoans']=f.get('borrowing',False)
        return f.get('priority',False)
    out['priorityEnabled']=section('Feature settings unknown',features)
    urgent=set()
    def reserve():
        x=read(pr/'priority.json')
        if x['version']!=1 or not isinstance(x['jobs'],dict):raise ValueError()
        urgent.update(key(j) for j,v in x['jobs'].items() if v['expires']>now)
        r=x['reservation'];return key(r['job']) if r and r['expires']>now and host=='m6' else None
    out['dedicated']=section('Dedicated reservation unknown',reserve)
    def space():
        sv=os.statvfs(home); rec=read(storage/'storage.json')
        return int(sv.f_bavail*sv.f_frsize/1e9-80-sum(float(v['remaining_gb']) for v in rec.values() if v['drive']=='internal'))
    out['internalRoom']=section('Internal storage headroom unknown',space)
    def unmanaged():
        x=read(rq/'unmanaged.json')
        if x['v']!=2 or not isinstance(x['builds'],list):raise ValueError()
        return {'count':len(x['builds']),'at':float(x['t'])}
    out['outside']=section('Outside work not measured',unmanaged)
    def mem():
        m=read(rq/'mem.json')['last']
        return {'at':float(m['t']),'ready':bool(m['ok'] and m['ok_for']>=30)}
    out['gate']=section('Render memory history unknown',mem)
    def adm():return max([float(t) for t in read(rq/'admits.json').values()]+[0])
    out['lastGrant']=section('Render settling time unknown',adm)
    watched=[ec/'registry.json',rq/'slots',rq/'queue',pr/'priority.json',rq/'features.json',storage/'storage.json']
    if host=='m6':watched.extend([route/'waiting.json',route/'decisions.jsonl'])
    catalog_path=repo/'Handoffs/video-editing/jobs.json'
    watched.append(catalog_path)
    for attempt in range(2):
        before=stamp(watched);issues=len(out['issues'])
        catalog=section('Edit handoff catalog unavailable',lambda:get_catalog(catalog_path)) or {}
        def registry():
            r=read(ec/'registry.json')
            if r['version']!=1 or not isinstance(r['edits'],dict):raise ValueError()
            for j,e in r['edits'].items():
                if e['state'] not in STATES or key(j)!=key(e['job']):raise ValueError()
            # The old wait processes need this reservation during a limit reduction.
            # It is administrative and has no video or production worker.
            if r['edits'].get('CAP-HOLD', {}).get('cap_transition'):
                del r['edits']['CAP-HOLD']
            return r['edits']
        reg=section('Edit register unavailable or unsupported',registry)
        if reg:
            named = {ident.upper():ident.upper() for ident,e in reg.items() if e.get('title')
                     and re.fullmatch(r'[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+',ident.upper()) and key(ident)=='Unidentified project'}
        else:
            named = {}
        def resolve(value):
            normalized=str(value).upper().removeprefix('WORK:')
            if key(normalized)=='Unidentified project' and normalized in catalog:
                return normalized
            return named.get(normalized,key(normalized))
        steps={}
        rows=section('Render ownership unconfirmed',lambda:render_rows(rq,k,resolve,steps))
        if host=='m6':
            def routeview():
                if route!=fallback and fallback.is_dir() and not os.getenv('EDITROUTE_DIR'):raise ValueError()
                return routes(route,float(cfg['reserve_min'])*60,now,resolve)
            out['route']=section('Shared waiting list or reservations unknown',routeview)
        if stamp(watched)==before:break
        if attempt==0:del out['issues'][issues:]
        else:out['issues'].append('Work changed during observation')
    jobs={}
    def job(j):
        return jobs.setdefault(j,dict(id=j,title=desk_records.title(j,catalog) or j,states=[],held=0,tickets=0,parked=False,urgent=False))
    for ident,e in (reg or {}).items():
        if e['state']=='finished':continue
        if e['state']=='with-dan' and (ident,e.get('since')) in desk_records.CLOSED:continue
        if e['state']=='with-dan' and review_handoff.completed(e,catalog.get(ident)):continue
        # A later round of the same video (same title, registered after this handoff)
        # supersedes the older review, e.g. Joint Vigor R4 once R5 started (2026-11-19).
        if e['state']=='with-dan' and e.get('title') and any(
                o is not e and o.get('state')!='finished' and str(o.get('title','')).lower()==e['title'].lower()
                and o.get('registered',0)>e.get('since',0) for o in reg.values()):continue
        j=resolve(ident); a=job(j)
        if j not in ('DS-98','Unidentified project') and e.get('title'):a['title']=desk_records.title(j,catalog,e['title']) or j
        stage=e['state']
        if review_handoff.current(e, review_handoff.handoff_time(catalog.get(ident))):
            stage='with-dan'
        if stage=='with-dan':
            a['waitingSince']=e.get('since') or review_handoff.handoff_time(catalog.get(ident))
            record = catalog.get(ident,{})
            if record.get('state') not in ('draft_review','delivered'):
                record = {}
            link = e.get('link') or record.get('review_url') or hub_review(ident)
            a.update(desk_records.review_fields(e.get('question') or record.get('review_question') or DEFAULT_QUESTION, link))
        a['lastWork']=max(e.get(k,0) for k in ('registered','active_since','last_seen','waiting_since'))
        a['states'].append(stage); a['parked']|=bool(e.get('reservation_parked')); a['urgent']|=bool(e.get('priority')) or j in urgent
        if stage!='with-dan' and (e.get('share') or e.get('loan') or stage=='paused'):
            s=e.get('share') or {}
            phase='paused' if stage=='paused' else 'finishing' if e.get('stop_for') else 'borrowed' if e.get('loan') else s.get('phase')
            if stage=='active' and phase in ('review','feedback','incomplete','checked'):phase='draining'
            if phase=='resumed' and not s.get('work'):phase='granted'
            if phase=='review' and (now>s.get('deadline',0) or not s.get('pid') or not s.get('birth') or
                    not Path('/bin/ps').exists() or subprocess.run(['/bin/ps','-p',str(int(s['pid'])),'-o','lstart='],
                    capture_output=True,text=True,timeout=1).stdout.strip()!=s.get('birth')):
                phase='incomplete'
            if s.get('external') and phase=='review':a['external']=True
            a.update(phase=phase,requested=s.get('requested'),models=[n.title() for n in s.get('models',[])
                     if n in ('neon','astra','opus','fable')] if phase=='review' else [])
            if e.get('loan'):a['fromJob']=resolve(e['loan'])
            if e.get('stop_for'):a['returnTo']=resolve(e['stop_for'])
            if s.get('work') and s.get('requested'):a['delay']=round(s['work']-s['requested'],1)
    out['oldWorkers']=sum(1 for row in rows or [] if row[4]<6)
    for e in (reg or {}).values():
        if e.get('state')=='waiting' and e.get('waiter_pid') and e.get('waiter_scheduler_version',0)<6:
            if subprocess.run(['/bin/ps','-p',str(int(e['waiter_pid'])),'-o','lstart='],capture_output=True,text=True,timeout=1).stdout.strip()==e.get('waiter_start'):
                out['oldWorkers']+=1
    for j,held,cores,urgent,version_id,check in rows or []:
        if j in steps:job(j)['timed']=steps[j]
        if check:job(j)['helper']=True
        a=job(j);a['held' if held else 'tickets']+=1;a['urgent']|=urgent
    unknown=jobs.get('Unidentified project')
    if unknown:
        if unknown['held'] or unknown['tickets'] or set(unknown['states'])&{'active','promoted'}:
            out['issues'].append('One project identity unconfirmed')
        else:out['note']='Unrecognized entry in the edit register; shown as recorded.'
    for a in jobs.values():
        s=set(a['states'])
        # Whole-edit ownership comes from editcap, never a short render lease.
        # Setup/QA can use renderq without acquiring an edit slot (including
        # helper steps for an edit owned by the other Mac).
        a['occupies']=a['id'] not in ('Unidentified project','Unassigned render work') and bool(s&{'active','promoted'})
        a['auxiliary']=not a['occupies'] and bool(a['held'] or a['tickets'])
        a['workKind']='setup' if a['auxiliary'] and catalog.get(a['id'],{}).get('state') in ('finalized','uploaded') else 'helper'
    for a in jobs.values():
        if not a.get('fromJob'):continue
        counterpart=jobs.get(a.get('returnTo',a['fromJob']))
        if not counterpart or counterpart.get('using') or not a['occupies'] or counterpart.get('phase') not in ('review','feedback','incomplete','returning'):
            out['issues'].append('Conflicting slot records')
            a.update(phase='unknown')
            if counterpart:counterpart.update(phase='unknown')
            continue
        a['peer']=counterpart['title']
        a['requested']=counterpart.get('requested')
        counterpart.update(using=a['id'],peer=a['title'])
    out['jobs']=list(jobs.values())
    if host=='m6' and out.get('route'):
        route_ids = out['route']['line'] + sum(out['route']['reserved'].values(),[])
        out['route']['titles'] = {j:desk_records.title(j,catalog) for j in route_ids}
    if host=='m6':
        # Overnight batch alerts (2026-11-18): the same lines the M6 notification carries, shown on the desk
        # because a background notification's delivery to the screen cannot be confirmed.
        try:
            morning=json.loads((home/'.absbyai-batch'/'morning-report.json').read_text())
            if now-float(morning.get('at',0))<900:out['alerts']=[str(x) for x in morning.get('alerts') or []][:6]
        except (OSError,ValueError,TypeError,AttributeError):pass
    if host=='m2':
        directory=home/'.absbyai-batch'
        if directory.is_dir():
            rows_batch=section('Production queue unreadable',lambda:desk_records.batch_jobs(directory,read))
            out['batch']=[]
            for item in rows_batch or []:
                ident=key(item['id'])
                item['id']=ident
                if item['status']=='needs-dan' and review_handoff.completed({'since':item['ended']},catalog.get(ident)):
                    item['status']='completed'
                item['title']=desk_records.title(ident,catalog,item['title']) or ident
                out['batch'].append(item)
        elif home==Path.home():
            out['issues'].append('Production queue unavailable')
    if rows is not None:
        out.update(renders=sum(r[1] for r in rows),tickets=sum(not r[1] for r in rows),assigned=sum(r[2] for r in rows if r[1]))
    if reg is not None:
        out['registered']=sum(bool(set(a['states'])&{'active','promoted'}) for a in jobs.values() if a['id']!='Unidentified project')
    if reg is not None and rows is not None:
        out['used']=sum(a['occupies'] for a in jobs.values())
        out['lowerBound']='One project identity unconfirmed' in out['issues']
    return out


if __name__=='__main__':
    signal.alarm(5)
    try:
        data=observe(sys.argv[1]);u=resource.getrusage(resource.RUSAGE_SELF)
        data['cost']={'cpu':u.ru_utime+u.ru_stime,'rss':u.ru_maxrss}
        if (HERE/'measure').is_file():
            pid=os.getpid(); family=[]; k=kernel()
            for _ in range(5):
                if pid<=1:break
                a=(C.c_double*4)();old=pid;pid=k.cost(pid,a)
                if a[1]<=0: # privileged sshd: kernel footprint unavailable; ps provides RSS and CPU
                    try:
                        rss,spent=subprocess.check_output(['/bin/ps','-p',str(old),'-o','rss=,time='],timeout=1).decode().split()
                        mins,secs=spent.split(':');a[0]=60*int(mins)+float(secs);a[1]=1024*int(rss);a[2]=-1
                    except Exception:pass
                family.append(list(a))
            data['cost']['family']=family
        print(json.dumps(data,separators=(',',':')))
    except Exception:sys.exit(1)

"""Owner measurements, incident state and a single M6 worker. Python 3.9+."""
import contextlib, datetime, math, socket, tempfile, traceback
from reclaim import *

HOST=socket.gethostname().split('.')[0].lower()
PY={'m6':'/Library/Developer/CommandLineTools/usr/bin/python3','m2':'/Applications/Xcode.app/Contents/Developer/usr/bin/python3'}
OWN={'m6':['M6','SSK SSD'],'m2':['M2','Extreme','Expansion']}
LIMIT={'M6':(150,250),'M2':(150,250),'Extreme':(300,500),'SSK SSD':(300,500),'Expansion':(1000,2000)}
LABEL='com.absbyai.drive-cleanup'
SSH=['/usr/bin/ssh','-oBatchMode=yes','-oConnectTimeout=6','-oServerAliveInterval=15','-oServerAliveCountMax=3']
DATA=Path('/System/Volumes/Data')
ROUTE=HOME/'.absbyai-editroute'
REG=Path('/tmp/absbyai-editcap/registry.json')
CODEX='/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex'
def read(p,default=None):
    try:return json.loads(p.read_text())
    except FileNotFoundError:
        if default is None:raise
        return default

def write(p,data):
    with tempfile.NamedTemporaryFile('w',dir=p.parent,delete=False) as f:
        json.dump(data,f,indent=2,allow_nan=False)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name,p)

def root(d):
    return DATA if d in ('M6','M2') else Path('/Volumes')/d

def mt(p):
    try:return p.stat().st_mtime_ns
    except FileNotFoundError:return 0

def measured(name,pin):
    p=root(name)
    dev=local(p,pin)
    if p==DATA:require(HOME.stat().st_dev==dev,'home is on another disk')
    else:
        work=p/'_edit_work'
        require(not work.is_symlink() and work.stat().st_dev==dev,work)
        with os.scandir(work) as items:next(items,None)
    free=shutil.disk_usage(p).free/1e9
    require(p.stat().st_dev==dev,'remounted')
    return free

def probe(recent=False):
    # Serialize the timer and a simultaneous SSH request on the owner.
    with (ROOT/'measure.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        path=ROOT/'probe.json'
        if recent:
            row=read(path,{})
            if 0<=time.time()-row.get('at',0)<20 and not row.get('errors'):
                return row
        return measure_owner()

def measure_owner():
    pins=read(ROOT/'pins.json')
    free,errors={},{}
    for d in OWN[HOST]:
        try:free[d]=measured(d,pins[d])
        except Exception as e:errors[d]=str(e)
    booked=read(ROUTE/'storage.json')
    edits=read(REG,{'edits':{}})['edits']
    live={k:v['state'] for k,v in edits.items() if v['state']!='with-dan'}
    extra=[]
    for b in read(HOME/'.absbyai-batch/snapshot.json',{}).get('batches',{}).values():
        if not b['enabled']:continue
        for row in b['jobs'].values():
            if row['status'] in ('queued','starting','waiting','running','active','scheduled'):
                extra.append({k:row.get(k) for k in ('id','workdir','drive','placement','need_gb','additional_gb')})
    locations={}
    for job in live:
        if Path(job).name!=job or job in ('..','.'):continue
        for d in free:
            paths=[HOME/'Projects/_edit_work',HOME/'_edit_work'] if root(d)==DATA else [root(d)/'_edit_work']
            for base in paths:
                p=base/job
                if not p.is_symlink() and p.is_dir() and p.stat().st_dev==root(d).stat().st_dev:
                    locations.setdefault(job,[]).append(d)
    # Only small, bounded directory metadata reads. No traversal or hashing on healthy ticks.
    marks=[mt(ARC/'verified-second-copies.json'),mt(ROOT/'rescan'),mt(ARC/'keep.txt')]
    # A growing cluster of abandoned packs is useful. Ignore individual transient git writes.
    packs=REPO/'.git/objects/pack'
    require(packs.is_dir(),'checkout inaccessible')
    failed=0
    for p in packs.glob('tmp_pack_*'):
        try:
            st=p.lstat()
            if time.time()-st.st_mtime>1800:failed+=st.st_size
        except FileNotFoundError:pass
    marks.append(failed//5000000000)
    marks.append(mt(ROUTE/'backup-verified'))
    # New disposable content can also be signalled by touching rescan after generation.
    # Check only top-level cache metadata, never the cache contents during healthy polls.
    marks.append(mt(HOME/'.npm/_cacache/content-v2/sha512')//(24*3600*10**9))
    row=dict(host=HOST,at=time.time(),free=free,errors=errors,booked=booked,live=live,locations=locations,
             waiting=read(ROUTE/'waiting.json',{}),extra=extra,
             proof=marks)
    write(ROOT/'probe.json',row)
    return row

def drive(name,host):
    return {'internal':host.upper(),'Seagate':'Expansion','SSK':'SSK SSD'}.get(name,name)

def project(rows):
    booked,more,scheduled,free,locations,waiting,live={},{},{},{},{},{},{}
    def add(group,d,j,gb):
        require(d in LIMIT and math.isfinite(float(gb)) and float(gb)>=0,'bad reservation')
        key=d,j.casefold()
        group[key]=max(group.get(key,0),float(gb))
    for r in rows:
        h=r['host']
        free.update(r['free'])
        for j,v in r['booked'].items():add(booked,drive(v['drive'],h),j,v['remaining_gb'])
        for j,v in r['locations'].items():locations.setdefault(j,set()).update(v)
        for j,v in r['waiting'].items():
            if j not in waiting or v['since']>waiting[j]['since']:waiting[j]=v
        live.update(r['live'])
    for j,v in waiting.items():
        if live.get(j) not in ('waiting','promoted','parked','active'):continue
        loc=locations.get(j,set())
        if len(loc)==1:add(scheduled,next(iter(loc)),j,v['need_gb'])
    unplaced=set()
    for r in rows:
        for v in r['extra']:
            j=v['id']
            h=v['placement']
            d=v['drive']
            if v['workdir']:
                parts=Path(v['workdir']).parts
                if parts[:2]==('/','Volumes'):d=parts[2]
                elif h in OWN:d='internal'
            if d=='internal' and h not in OWN:d=None
            if d:d=drive(d,h)
            if not d and len(locations.get(j,[]))==1:d=next(iter(locations[j]))
            if d not in LIMIT:unplaced.add(j);continue
            if v['need_gb'] is not None:add(scheduled,d,j,v['need_gb'])
            if v['additional_gb'] is not None:add(more,d,j,v['additional_gb'])
    # A placement estimate is superseded by remaining_gb. Only explicit extra bytes stack.
    total={**scheduled,**booked}
    for key,v in more.items():total[key]=total.get(key,0)+v
    disks={}
    for d,n in free.items():
        needs={j:v for (disk,j),v in total.items() if disk==d}
        projected=n-sum(needs.values())
        disks[d]=dict(actual=n,projected=projected,needs=needs,short=max(0,LIMIT[d][1]-projected))
    return dict(disks=disks,unplaced=sorted(unplaced),live=sorted(live),proof={r['host']:r['proof'] for r in rows},
                errors={k:v for r in rows for k,v in r['errors'].items()})

def due(now,state):
    disks=now['disks']
    low=[d for d,v in disks.items() if min(v['actual'],v['projected'])<LIMIT[d][0]]
    low.sort(key=lambda d:(round(disks[d]['projected']/LIMIT[d][0],1),d not in OWN['m6'],d))
    old=state.setdefault('incidents',{})
    for d in list(old):
        if d in disks and d not in low:del old[d]
    run=False
    for d in low:
        v=disks[d]
        last=old.get(d)
        if not last or v['projected']<=last['projected']-max(10,LIMIT[d][0]*.08) or v['actual']<=last['actual']-15:
            run=True
    changed=bool(set(state.get('live',[]))-set(now['live']))
    if not changed:state['live']=now['live']
    for host,proof in now['proof'].items():
        if host in state.get('proof',{}) and proof!=state['proof'][host]:changed=True
    return low if run or changed else []

def settle(now,state):
    state['incidents']={**{d:v for d,v in state.get('incidents',{}).items() if d not in now['disks']},
        **{d:v for d,v in now['disks'].items() if v['projected']<LIMIT[d][0]}}
    state.update(live=now['live'],proof=now['proof'],completed=time.time(),failures=0,retry=0)
    state.pop('running',None)

def notify(msg):
    subprocess.run(['/usr/bin/osascript','-e','on run argv','-e','display notification (item 1 of argv) with title "Drive cleanup"','-e','end run',msg],check=True,timeout=20)

def snapshot(recent=False):
    rows=[probe()]
    try:
        peer=json.loads(subprocess.check_output(SSH+['m2',PY['m2']+' ~/.absbyai-space/watch.py '+('recent' if recent else 'probe')],timeout=120))
        require(peer['host']=='m2' and abs(time.time()-peer['at'])<90,'invalid peer measurement')
        rows.append(peer)
    except Exception as e:
        rows[0]['errors']['m2']=str(e)
    now=project(rows)
    now['at']=time.time()
    write(ROOT/'status.json',now)
    return now

@contextlib.contextmanager
def mutex(p):
    with p.open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        yield f

@contextlib.contextmanager
def archives():
    # Do not run into either 02:15 window. Never suspend or modify archive jobs.
    localtime=datetime.datetime.now()
    require(not (65<=localtime.hour*60+localtime.minute<=136),'archive window')
    with mutex(ARC/'run.lock'):
        cmd=PY['m2']+' ~/.absbyai-space/watch.py hold'
        with subprocess.Popen(SSH+['m2',cmd],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as peer:
            try:
                require(peer.stdout.readline()==b'held\n','M2 archive busy')
                yield peer
            finally:
                peer.stdin.close()
                peer.wait(timeout=20)

def launch(prompt,folder,peer,fixture=False):
    out=folder/'result.txt'
    args=[CODEX,'exec','--skip-git-repo-check','-C',str(folder if fixture else REPO),
          '-s','read-only' if fixture else 'danger-full-access','-o',str(out),'-']
    with (folder/'worker.log').open('w') as log:
        with subprocess.Popen(args,stdin=subprocess.PIPE,stdout=log,stderr=log,start_new_session=True) as proc:
            proc.stdin.write(prompt.encode())
            proc.stdin.close()
            until=time.monotonic()+3600
            try:
                while proc.poll() is None:
                    require(peer.poll() is None,'M2 archive lease lost')
                    require(time.monotonic()<until,'worker timed out')
                    require(not (ROOT/'PAUSE').exists(),'paused')
                    time.sleep(2)
            finally:
                if proc.poll() is None:
                    import signal
                    os.killpg(proc.pid,signal.SIGTERM)
                    try:proc.wait(15)
                    except subprocess.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL)
            require(proc.returncode==0 and out.is_file() and out.stat().st_size,'Codex launch or completion failed')
    return out.read_text()

def decision(key,choice,store):
    require(choice in ('approve','keep') and key in store and store[key]['state']=='pending','unknown or closed batch')
    store[key]['state']=choice

def pending(folder,store):
    p=folder/'questions.json'
    if not p.exists():return []
    rows=read(p)
    require(isinstance(rows,list),'invalid approval batch')
    new=[]
    for row in rows:
        require(all(k in row for k in ('paths','count','gb','unclear','copies','consequence','recommendation','identity')),'incomplete question')
        key=hashlib.sha256(json.dumps([row['paths'],row['identity']],sort_keys=True).encode()).hexdigest()[:12]
        if any(v['item']['paths']==row['paths'] and v['item']['identity']==row['identity'] for v in store.values()):continue
        if key not in store:
            store[key]=dict(state='pending',item=row)
            new.append(key)
    return new

def summary(before,after):
    lines=['Free space in decimal GB. Actual before and after, then projected after reserved and scheduled writes.']
    for d in LIMIT:
        old=before['disks'].get(d)
        new=after['disks'].get(d)
        if not new:lines.append(d+' unavailable');continue
        lines.append('%s  %s to %.1f GB, projected %.1f GB, %.1f GB below goal'%(d,
            'unavailable' if not old else '%.1f'%old['actual'],new['actual'],new['projected'],new['short']))
    return '\n'.join(lines)

def failure(s,e):
    n=s.get('failures',0)+1
    s.update(failures=n,retry=time.time()+min(21600,900*2**min(5,n-1)),error=str(e))
    s.pop('running',None)
    write(ROOT/'state.json',s)
    if n==3:notify('Three checks or launches failed. See ~/.absbyai-space/state.json. Retrying automatically.')

def run(s,now,order,fixture=False):
    folder=ROOT/('test-'+uuid.uuid4().hex if fixture else 'run-'+uuid.uuid4().hex)
    folder.mkdir(mode=0o700)
    write(folder/'before.json',now)
    store=read(ROOT/'approvals.json',{})
    approved={k:v['item'] for k,v in store.items() if v['state'] in ('approve','checking')}
    write(folder/'approved.json',approved)
    with archives() as peer:
        if fixture:
            prompt='Controlled drive cleanup launch test. No tools, no changes. Reply exactly STORAGE_OK.'
        else:
            for k in approved:store[k].update(state='checking',receipt=str(folder))
            if approved:write(ROOT/'approvals.json',store)
            s['running']=str(folder)
            write(ROOT/'state.json',s)
            prompt=(ROOT/'routine.md').read_text()+'\nReceipt directory '+str(folder)+'\nPriority '+json.dumps(order)
        result=launch(prompt,folder,peer,fixture)
        if fixture:
            require(result.strip()=='STORAGE_OK','fixture result')
            return folder
        require((folder/'receipt.md').is_file() and (folder/'receipt.md').stat().st_size>0,'missing completion receipt')
        after=snapshot()
        require(not after['errors'].get('m2'),'missing final peer')
        write(folder/'after.json',after)
        new=pending(folder,store)
        for k in approved:store[k]['state']='reviewed'
        write(ROOT/'approvals.json',store)
        report=summary(now,after)+'\n\n'+result
        if new:
            report+='\n\nReply in Codex with approve or keep and the listed ID.\n'+json.dumps({k:store[k] for k in new},indent=2)
        (folder/'report.txt').write_text(report)
        (ROOT/'latest.txt').write_text(report)
        settle(after,s)
        for d in after['disks']:
            if d not in order and d not in now['disks']:s['incidents'].pop(d,None)
            if d in now['disks'] and now['disks'][d]['projected']>=LIMIT[d][0]:s['incidents'].pop(d,None)
        s.pop('error',None)
        s['receipt']=str(folder)
        write(ROOT/'state.json',s)
        notify(('Decision needed. ' if new else 'Cleanup complete. ')+result[:115]+' See ~/.absbyai-space/latest.txt')
        if new:subprocess.run(['/usr/bin/open',str(ROOT/'latest.txt')],check=True)

def archive_window():
    now=datetime.datetime.now()
    return 60<=now.hour*60+now.minute<=136

def work():
    with mutex(ROOT/'worker.lock'):
        s=read(ROOT/'state.json',{})
        if (ROOT/'PAUSE').exists() or time.time()<s.get('retry',0):return
        try:
            if s.get('running'):raise RuntimeError('interrupted worker, check '+s['running'])
            now=read(ROOT/'status.json',{})
            if not 0<=time.time()-now.get('at',0)<95:now=snapshot()
            if 'm2' in now['errors']:raise RuntimeError(now['errors']['m2'])
            if not now['disks']:raise RuntimeError('No readable disks')
            order=due(now,s)
            if order or any(v['state'] in ('approve','checking') for v in read(ROOT/'approvals.json',{}).values()):
                if archive_window():return
                run(s,now,order)
            else:
                s.update(failures=0,retry=0)
                s.pop('error',None)
                write(ROOT/'state.json',s)
        except Exception as e:
            failure(s,e)
            raise

def kick(label):
    subprocess.run(['/bin/launchctl','kickstart','gui/%d/%s'%(os.getuid(),label)],check=True,timeout=15)

def tick():
    if HOST=='m2':
        before=read(ROOT/'local-tick.json',{})
        row=probe(recent=True)
        write(ROOT/'local-tick.json',row)
        if set(row['free'])!=set(before.get('free',{})) or time.time()-before.get('at',0)>1000:
            subprocess.run(SSH+['m6','launchctl kickstart gui/$(id -u)/'+LABEL],timeout=20)
        return
    with mutex(ROOT/'tick.lock'):
        file=ROOT/'monitor.json'
        status=read(file,{})
        try:
            now=snapshot(recent=True)
            issues=sorted(now['errors'])
            if issues!=status.get('issues',[]) and issues:
                notify('Unavailable: '+', '.join(issues)+'. I will check again automatically.')
            status.update(issues=issues,last=time.time())
            if not (ROOT/'PAUSE').exists():
                s=read(ROOT/'state.json',{})
                if time.time()>=s.get('retry',0):
                    kick(LABEL+'.worker')
            status['failures']=0
        except Exception:
            status['failures']=status.get('failures',0)+1
            if status['failures']==3:notify('The storage monitor failed three times. Check ~/.absbyai-space/watch.log.')
            raise
        finally:write(file,status)

def install():
    require(HOST in OWN and Path(PY[HOST]).is_file(),'wrong host or Python')
    for worker in ([True,False] if HOST=='m6' else [False]):
        label=LABEL+('.worker' if worker else '')
        p=HOME/'Library/LaunchAgents'/(label+'.plist')
        domain='gui/'+str(os.getuid())
        args=dict(Label=label,WorkingDirectory=str(ROOT),Nice=15,LowPriorityIO=True,ProcessType='Background',
            ProgramArguments=[PY[HOST],str(ROOT/'watch.py'),'work' if worker else 'tick'],
            StandardOutPath=str(ROOT/'watch.log'),StandardErrorPath=str(ROOT/'watch.log'),
            EnvironmentVariables={'PATH':'/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin:/usr/local/bin'})
        if not worker:args.update(RunAtLoad=True,StartOnMount=True,StartCalendarInterval=[{'Minute':i} for i in range(0,60,15)])
        if p.exists():
            require(plistlib.loads(p.read_bytes())==args,'agent differs, inspect before replacement')
        else:p.write_bytes(plistlib.dumps(args))
        subprocess.run(['/bin/launchctl','bootstrap',domain,str(p)],check=True)

if __name__=='__main__':
    os.umask(0o077)
    cmd=sys.argv[1]
    if cmd in ('work','status','fixture','decide','pause','resume'):require(HOST=='m6','run on M6')
    if cmd=='hold':
        with mutex(ARC/'run.lock'):
            print('held',flush=True)
            sys.stdin.read()
    elif cmd in ('probe','recent'):print(json.dumps(probe(recent=cmd=='recent')))
    elif cmd=='tick':tick()
    elif cmd=='work':work()
    elif cmd=='install':install()
    elif cmd=='fixture':
        with mutex(ROOT/'worker.lock'):
            now=snapshot()
            require(len(now['disks'])==5,now['errors'])
            now['disks']['M6'].update(actual=149,projected=144)
            s={}
            order=due(now,s)
            require('M6' in order,'injected shortage failed')
            folder=run(s,now,order,True)
            settle(now,s)
            require(not due(now,s),'duplicate')
            print(folder,flush=True)
            notify('Test passed. Both Macs connected. No action needed.')
    elif cmd=='pause':(ROOT/'PAUSE').touch()
    elif cmd=='resume':
        (ROOT/'PAUSE').unlink(missing_ok=True)
        kick(LABEL)
    elif cmd=='status':print(json.dumps({p:read(ROOT/(p+'.json'),{}) for p in ('status','state','monitor','approvals')},indent=2))
    elif cmd=='decide':
        with mutex(ROOT/'worker.lock'):
            store=read(ROOT/'approvals.json')
            for key in sys.argv[3:]:decision(key,sys.argv[2],store)
            write(ROOT/'approvals.json',store)
        kick(LABEL)
    else:raise ValueError(cmd)

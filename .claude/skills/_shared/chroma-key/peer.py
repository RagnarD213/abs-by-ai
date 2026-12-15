"""One expiring subtask per splittable range. No editor, daemon or edit ownership transfer."""
import contextlib,fcntl,hashlib,json,os,subprocess,sys,tempfile,time,uuid
from pathlib import Path
from threading import Event,Thread

def digest(b):return hashlib.sha256(b).hexdigest()

def eligible(state,cost):
    return (all(state.get(k) is True for k in ('owner','permitted','ssd','away','night','idle','normal','clear','compatible'))
            and 0<cost['compute']<=75 and min(cost.values())>0 and
            sum(cost[k] for k in ('transfer','setup','compute','verify','return'))<cost['local'])

def snapshot(job,owner=False):
    import renderq as rq,editcap as ec,hostcfg,priority,sharing,storage
    h=hostcfg.this_host()
    if h not in ('m2','m6'):raise ValueError('unknown host')
    disk=hostcfg.work_before_internal(h)[0]
    storage.check(Path('/Volumes')/disk,2,'piece-helper',expected=disk)
    cfg=hostcfg.host(h)
    with ec._locked():
        reg=ec._load()
        now,activity,cal=ec._context()
        entry=reg['edits'].get(job,{})
        catalog=cal.jobs.get(job,{})
        controls=priority.snapshot()
        ok=(entry.get('state')=='active' and entry.get('owner')==sharing.owner(ec) and
            bool(entry.get('owner')) and not entry.get('loan') and not entry.get('stop_for') and
            entry.get('share',{}).get('phase','resumed')=='resumed') if owner else not entry
        idle=owner or (len(ec.occupancy(reg,activity))<hostcfg.slots() and
            not any(e['state'] in ('returning','waiting','parked','paused','promoted') for e in reg['edits'].values()))
    m=rq.mem_state()
    return dict(owner=ok,permitted=bool(catalog) and not catalog.get('hold') and
        catalog.get('state') not in (None,'blocked','cancelled','delivered','draft_review','finalized','uploaded') and
        (ec.DIR/'peer.enabled').is_file() and not (ec.DIR/'quiet').exists(),
        ssd=True,night=hostcfg.is_night(cfg),away=h!='m6' or (hostcfg.idle_seconds() or 0)>=60*cfg['away_after_min'],
        idle=idle,normal=bool(m['ok'] and m['ok_for']>=30 and rq.mem_now()['pressure']==1),
        clear=not controls.get('reservation') and not controls['jobs'],compatible=True)

class Claim:
    def __init__(self,folder):
        self.root=Path(folder)
        self.root.mkdir(exist_ok=True,parents=True)
        self.path=self.root/'attempt.json'
    @contextlib.contextmanager
    def locked(self):
        with (self.root/'attempt.lock').open('a') as fd:
            fcntl.flock(fd,fcntl.LOCK_EX)
            yield json.loads(self.path.read_text()) if self.path.exists() else {}
    def save(self,x):
        tmp=self.path.with_suffix('.tmp')
        tmp.write_text(json.dumps(x))
        os.replace(tmp,self.path)
    def start(self,key):
        with self.locked() as x:
            if x.get('until',0)>time.time() or (x.get('accepted') and x.get('key')==key):
                raise RuntimeError('claimed')
            token=uuid.uuid4().hex
            self.save(dict(key=key,token=token,until=time.time()+30))
            return token
    def update(self,token,key,result=None):
        with self.locked() as x:
            if x.get('token')!=token or x.get('key')!=key or x.get('until',0)<=time.time():
                raise RuntimeError('stale attempt')
            if result is None:x['until']=time.time()+30
            else:x.update(accepted=result,until=0)
            self.save(x)

def offer(folder,identity,part,cost,probe,exchange,verify):
    """exchange returns only an isolated candidate. Local fallback retains the original."""
    if not eligible(probe(),cost):return
    key=digest(json.dumps([identity,part],sort_keys=True).encode())
    claim=Claim(folder)
    token=claim.start(key)
    stop=Event()
    def heartbeat():
        while not stop.wait(5):
            try:
                if not eligible(probe(),cost):break
                claim.update(token,key)
            except Exception:break
        stop.set()
    thread=Thread(target=heartbeat,daemon=True)
    thread.start()
    try:
        candidate,receipt=exchange(token,key,part,stop)
        if stop.is_set() or not eligible(probe(),cost) or receipt!=(token,key) or not verify(part,candidate):
            return
        claim.update(token,key,str(candidate))
        return candidate
    except (OSError,subprocess.SubprocessError,ValueError,RuntimeError):
        return
    finally:
        stop.set()
        thread.join(timeout=1)

def transport(peer,operation,request,body,timeout=90):
    """Only preinstalled, version-checked piece processors. No job commands on the wire."""
    if operation not in ('probe','piece') or peer not in ('m2','m6') or len(body)>128*1024**2:
        raise ValueError('unsupported piece')
    header=json.dumps(dict(request,sha=digest(body),length=len(body)),sort_keys=True).encode()
    return subprocess.run(['ssh','-T','-oBatchMode=yes','-oConnectTimeout=3',peer,
         'python3 -B ~/.absbyai-editroute/piece_worker.py '+operation],input=header+b'\n'+body,
         stdout=subprocess.PIPE,check=True,timeout=timeout).stdout

def remote_flow(job,folder,part,frame,first,second,identity,cost,expected_hash):
    """Only a calibrated adjacent pair with known equivalence proof can be accepted."""
    import hostcfg,piece_worker
    if os.getenv('EDIT_NO_PEER') or not expected_hash:return
    if first.shape!=second.shape or first.ndim!=2 or str(first.dtype)!='uint8' or first.dtype!=second.dtype:return
    if not part['first']<=frame<part['first']+part['count']-1:return
    name=hostcfg.this_host()
    if name not in ('m2','m6'):return
    other='m2' if name=='m6' else 'm6'
    h,w=first.shape
    try:
        local=snapshot(job,True)
        if not eligible(local,cost):return
        version=piece_worker.software()
        remote=json.loads(transport(other,'probe',{},b'',8))
        if remote!={'software':version,'host':other}:return
        data=first.tobytes()+second.tobytes()
        def exchange(token,key,part,stop):
            req=dict(job=job,token=token,key=key,software=version,frame=frame,part=part,width=w,height=h,cost=cost)
            reply=transport(other,'piece',req,data,timeout=min(90,cost['local']))
            header,payload=reply.split(b'\n',1)
            receipt=json.loads(header)
            if len(payload)!=w*h*8 or digest(payload)!=receipt['sha'] or receipt['sha']!=expected_hash or stop.is_set():
                raise ValueError('inexact result')
            dest=Path(folder)/('flow-'+token)
            with dest.open('xb') as f:
                f.write(payload);f.flush();os.fsync(f.fileno())
            return dest,(receipt['token'],receipt['key'])
        return offer(folder,[job,identity,frame,version,digest(data)],part,cost,
            lambda:snapshot(job,True),exchange,lambda p,path:digest(path.read_bytes())==expected_hash)
    except (OSError,ValueError,RuntimeError,KeyError,subprocess.SubprocessError):return

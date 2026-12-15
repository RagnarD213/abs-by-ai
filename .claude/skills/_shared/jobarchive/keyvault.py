"""Private exact-piece archive on M2. No scanning raw footage, promotion of unproven files or removal."""
import contextlib,fcntl,hashlib,json,os,re,shutil,socket,subprocess as sp,sys,tempfile,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
STATE=Path.home()/'.absbyai-jobarchive'
ROOT=Path(json.loads((STATE/'config.json').read_text())['repo'])/'.claude/skills/_shared'
sys.path[:0]=[str(HERE),str(ROOT/'editroute'),str(ROOT/'jobarchive')]
import jobarchive as ja,storage
BASE=Path('/Volumes/Expansion/_finished_edit_jobs')
CAP=10**12
def identity(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        if sys.platform=='darwin':fcntl.fcntl(f.fileno(),48,1)
        for block in iter(lambda:f.read(4<<20),b''):h.update(block)
    return h.hexdigest()
def save(path,x):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(json.dumps(x,sort_keys=True).encode());f.flush();os.fsync(f.fileno())
    os.replace(f.name,path)
    if json.loads(path.read_text())!=x:raise RuntimeError('readback')
def owner():
    if socket.gethostname().split('.')[0]!='m2' or ja.SEAGATE!=BASE.parent or not BASE.is_dir():
        raise RuntimeError('archive unavailable')
    return ja.mount_identity(False)
@contextlib.contextmanager
def lock(name,mode=fcntl.LOCK_EX):
    with (STATE/name).open('a') as f:
        fcntl.flock(f,mode|fcntl.LOCK_NB)
        yield
def relfile(base,name):
    path=(base/name).resolve()
    if not path.is_relative_to(base.resolve()) or path==base.resolve():raise ValueError('invalid path')
    return path
def validate(m):
    for name in 'scope source_sha first count keep length pad rate orientation geometry colour alpha framing recipe calibration software checks files'.split():
        if name not in m or m[name] in ('',None,{},[]):raise ValueError('missing '+name)
    if not re.fullmatch('[a-f0-9]{64}',m['source_sha']) or m.get('type')!='native-ungraded' or m.get('version')!=1:raise ValueError('incompatible source')
    if not (m['first']>=0 and m['length']>0 and m['pad']>=3 and m['first']<=m['keep'] and m['keep']+m['length']<=m['first']+m['count']):raise ValueError('range')
    if m.get('verified') is not True or 'presenter.mov' not in m['files']:raise ValueError('unverified')
    if m['scope']!='isolated-speed-test':
        take=m.get('take')
        if not isinstance(take,list) or len(take)!=3 or not take[0] or not 0<=take[1]<take[2]:
            raise ValueError('missing take boundaries')
        if (not isinstance(m['scope'],list) or len(m['scope'])!=2 or not all(m['scope'])
                or m['first']!=max(take[1],m['keep']-m['pad'])
                or m['first']+m['count']!=min(take[2],m['keep']+m['length']+m['pad'])):
            raise ValueError('scope or temporal context')
        required=('native','ungraded','alpha','timing','pink','navy','pale','motion','edges')
        if (not isinstance(m['checks'],dict) or any(m['checks'].get(k) is not True for k in required)
                or m['checks'].get('sha256')!=m['files']['presenter.mov'][1]):
            raise ValueError('no native checks')
    for name,(size,digest) in m['files'].items():
        if name not in ('presenter.mov','proof.json','geom.json','centres.json') or size<=0 or not re.fullmatch('[a-f0-9]{64}',digest):raise ValueError('invalid file')
    return identity({k:v for k,v in m.items() if k not in ('files','checks','verified')})
def load():
    p=STATE/'native-index.json'
    return json.loads(p.read_text()) if p.exists() else dict(version=1,hits={},manifests={},legacy=[])
def index(nightly=False):
    disk=owner()
    with contextlib.ExitStack() as st:
        if not nightly:st.enter_context(lock('run.lock'))
        st.enter_context(lock('native.lock'))
        # Rebuild from the durable records. Missing or moved folders cannot leave stale hits.
        doc=dict(version=1,hits={});found=[];seen={}
        for parent in (BASE,BASE/'_infrastructure_tests'):
            if not parent.is_dir():continue
            for side in parent.glob('native-v1-*-native-key.json'):
                try:
                    if side.is_symlink() or side.stat().st_size>1048576:continue
                    m=json.loads(side.read_text());token=validate(m)
                    if (parent!=BASE)!=(m['scope']=='isolated-speed-test'):continue
                    if side.name!='native-v1-'+token+'-native-key.json':continue
                    prefix=str(side.relative_to(BASE))[:-len('native-key.json')]
                    if all(media(prefix,k).stat().st_size==v[0] for k,v in m['files'].items()):
                        doc['hits'][token]=[prefix,m]
                except (OSError,ValueError,KeyError,TypeError):continue
        paths=set()
        for line in (BASE/'index.jsonl').read_text().splitlines():
            dest=Path(json.loads(line)['to'])
            if dest.is_relative_to(BASE):paths.add(relfile(BASE,dest.relative_to(BASE)))
        for folder in sorted(paths):
            p=folder/'.jobarchive-manifest.json'
            try:
                if not p.is_file():continue
                manifest=json.loads(p.read_text());files=manifest['files']
                seen[str(folder.relative_to(BASE))]=len(files)
                for name,record in files.items():
                    if name.endswith('native-key.json'):
                        side=relfile(folder,name)
                        if not side.is_file() or sha(side)!=record[1]:continue
                        m=json.loads(side.read_text());token=validate(m)
                        if all(files.get(str(Path(name).parent/k))==v for k,v in m['files'].items()):
                            doc['hits'][token]=[str(side.parent.relative_to(BASE)),m]
                    elif re.search(r'(presenter|straight_alpha|ungraded|transparent|foreground|_fg)[^/]*\.mov$',name,re.I):
                        mov=relfile(folder,name)
                        if mov.is_file() and mov.stat().st_size==record[0]:
                            found.append([str(mov.relative_to(BASE)),record,[k for k in files if Path(k).parent==Path(name).parent and k.endswith(('proof.json','.done'))]])
            except (OSError,ValueError,KeyError,TypeError):continue
        doc.update(legacy=found,manifests=seen)
        ja.check_mount(disk,False)
        save(STATE/'native-index.json',doc)
        return dict(indexed=len(seen),records=len(paths),legacy=len(found),exact=len(doc['hits']),bytes=sum(x[1][0] for x in found))
def transfer(read,dst,size,expected):
    if dst.exists():
        if dst.stat().st_size!=size or sha(dst)!=expected:raise ValueError('conflicting destination')
        return
    tmp=dst.with_name(dst.name+'.partial')
    if tmp.is_symlink():raise ValueError('unexpected link')
    offset=tmp.stat().st_size if tmp.exists() else 0
    if offset>size:raise ValueError('invalid offset')
    with tmp.open('ab') as f:
        read(offset,f)
        f.flush();os.fsync(f.fileno())
    if tmp.stat().st_size!=size or sha(tmp)!=expected:
        tmp.rename(tmp.with_name(tmp.name+'.bad-'+str(time.time_ns())))
        raise ValueError('corrupt transfer')
    tmp.replace(dst)
def allocated(path):
    st=path.stat()
    return max(st.st_blocks*512,st.st_size,262144)

def allocation():
    total=2*1024**2  # includes mount check and conservative directory allocation
    for folder in (BASE,BASE/'_infrastructure_tests'):
        if not folder.is_dir():continue
        for name in os.listdir(folder):
            if name.startswith(('native-v1-','._native-v1-')):
                total+=allocated(folder/name)
    if (STATE/'native-index.json').exists():total+=allocated(STATE/'native-index.json')
    return total
def media(rel,name):
    if re.fullmatch(r'(?:_infrastructure_tests/)?native-v1-[0-9a-f]{64}-',rel):
        return relfile(BASE,rel+name)
    return relfile(BASE,rel+'/'+name)

def put(folder,m,fixture=False):
    token=validate(m);disk=owner()
    if fixture != (m['scope']=='isolated-speed-test'):raise ValueError('scope')
    if not fixture and (not (folder/'native-key.json').is_file() or json.loads((folder/'native-key.json').read_text())!=m):
        raise ValueError('no verified private sidecar')
    parent=BASE/('_infrastructure_tests' if fixture else '.')
    with lock('run.lock'),lock('native.lock'),storage.locked():
        doc=load()
        if not fixture:
            if any(rec[1]==m['files']['presenter.mov'] for rec in doc['legacy']):
                raise RuntimeError('already present in normal archive, match existing proof first')
        if token in doc['hits']:
            rel,old=doc['hits'][token]
            if old!=m:raise ValueError('nonidentical output')
            if all(sha(media(rel,name))==h for name,(n,h) in m['files'].items()):return token,0
            raise ValueError('stale copy')
        if len(json.dumps(m,sort_keys=True).encode())>1048576:raise ValueError('oversize proof')
        need=sum(n+524288 for n,h in m['files'].values())+4194304
        if (STATE/'native-index.json').exists():need+=allocated(STATE/'native-index.json')
        used=allocation()
        if used+need>CAP:raise RuntimeError('1 TB ceiling')
        reserve=storage.committed(storage.read(),'native-vault','Expansion')
        free=shutil.disk_usage(BASE).free/1e9
        if free-reserve-need/1e9<max(150,storage.reserve_gb('Expansion')):raise RuntimeError('reserve')
        ja.check_mount(disk,False)
        if not parent.is_dir() or parent.stat().st_dev!=BASE.stat().st_dev:raise RuntimeError('mount changed')
        prefix=str((parent/('native-v1-'+token+'-')).relative_to(BASE))
        for name,(n,h) in m['files'].items():
            src=relfile(folder,name)
            if sha(src)!=h or '_internal_preview' in src.parts:raise ValueError('changed input')
            def read(offset,f):
                with src.open('rb') as inp:
                    inp.seek(offset);shutil.copyfileobj(inp,f,4<<20)
            transfer(read,media(prefix,name),n,h)
        save(media(prefix,'native-key.json'),m)
        ja.check_mount(disk,False)
        doc['hits'][token]=[prefix,m]
        save(STATE/'native-index.json',doc)
        return token,allocation()-used
def serve(token,name=None,offset=0):
    owner()
    with lock('native.lock',fcntl.LOCK_SH):
        entry=load()['hits'].get(token)
        if not entry:
            if name:raise ValueError('missing')
            print('null');return
        rel,m=entry
        if validate(m)!=token:raise ValueError('stale')
        side=media(rel,'native-key.json')
        if not side.is_file() or json.loads(side.read_text())!=m:raise ValueError('missing or changed proof')
        if not name:print(json.dumps(m));return
        n,h=m['files'][name];src=media(rel,name)
        if not 0<=offset<=n or src.stat().st_size!=n:raise ValueError('changed')
        with src.open('rb') as f:
            f.seek(offset);shutil.copyfileobj(f,sys.stdout.buffer,4<<20)
def request(token,name=None,offset=0,out=sp.PIPE):
    if not re.fullmatch('[0-9a-f]{64}',token):raise ValueError('token')
    cmd=['python3','-B',str(STATE/'keyvault.py'),'get',token]
    if name:cmd.extend([name,str(offset)])
    if socket.gethostname().split('.')[0]!='m2':
        cmd[2]='~/.absbyai-jobarchive/keyvault.py'
        cmd=['ssh','-T','-oBatchMode=yes','-oConnectTimeout=3','m2',*cmd]
    return sp.run(cmd,stdout=out,stderr=sp.PIPE,timeout=180 if name else 8,check=True).stdout
def fetch(token,dest,job):
    """Durable local staging. Never return a path on the archive."""
    if (STATE/'reuse.off').exists() or os.getenv('EDIT_NO_ARCHIVE'):return
    m=json.loads(request(token))
    if not m or validate(m)!=token:return
    import hostcfg
    drive=hostcfg.work_before_internal()[0]
    if not dest.resolve().is_relative_to(Path('/Volumes')/drive/'_edit_work'):raise ValueError('wrong SSD')
    total=sum(v[0] for v in m['files'].values())/1e9+.01
    reservation='native-'+str(os.getpid())+'-'+token
    storage.check(dest.parent,total,reservation,commit=True,expected=drive,create=True)
    try:
        stage=dest.with_name('.'+dest.name+'.'+token)
        if stage.is_symlink() or dest.is_symlink():raise ValueError('invalid restore target')
        stage.mkdir(exist_ok=True)
        with (stage/'use.lock').open('a') as f:
            fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            if dest.exists():raise FileExistsError(dest)
            for name,(n,h) in m['files'].items():
                transfer(lambda offset,out:request(token,name,offset,out),stage/name,n,h)
            save(stage/'native-key.json',m)
            save(stage/'.active-use.json',dict(job=job,token=token,at=time.time()))
            stage.rename(dest)
        return m
    finally:storage.consume(reservation)
if __name__=='__main__':
    if sys.argv[1]=='index':print(json.dumps(index()))
    elif sys.argv[1]=='get':serve(sys.argv[2],sys.argv[3] if len(sys.argv)>3 else None,int(sys.argv[4]) if len(sys.argv)>4 else 0)

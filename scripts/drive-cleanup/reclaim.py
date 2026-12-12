"""Guarded storage operations. Only run inside a coordinated cleanup."""
import ast, fcntl, hashlib, json, os, plistlib, re, shutil, stat, subprocess, sys, time, uuid
from pathlib import Path

HOME=Path.home()
ROOT=HOME/'.absbyai-space'
REPO=HOME/'Projects/Claude/Projects/Abs By AI'
ARC=HOME/'.absbyai-jobarchive'
EXT=Path('/Volumes/Extreme')
def require(ok,why):
    if not ok: raise ValueError(str(why))

def local(root,identity):
    data=plistlib.loads(subprocess.check_output(['/usr/sbin/diskutil','info','-plist',str(root)],timeout=36))
    require(data.get('VolumeUUID')==identity and data['MountPoint']==str(root)
            and data['DeviceNode'].startswith('/dev/disk') and not root.is_symlink()
            and (root.is_mount() or (str(root)=='/System/Volumes/Data' and data['Internal'] and root.stat().st_dev==HOME.stat().st_dev)) and os.access(root,os.R_OK|os.X_OK), 'wrong or inaccessible volume '+str(root))
    with os.scandir(root) as rows: next(rows,None)
    return root.stat().st_dev

def stamp(p):
    st=p.lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and p.resolve(strict=True)==p,p)
    return (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)

def record(**data):
    with (ROOT/'actions.jsonl').open('a') as f:
        print(json.dumps(dict(at=time.time(),**data)),file=f,flush=True)
        os.fsync(f.fileno())

def output(cmd):
    return subprocess.check_output(cmd,timeout=90,cwd=REPO).decode(errors='replace')

def busy():
    return output(['/usr/sbin/lsof','-nP','-Fn'])+output(['/bin/ps','-axww','-o','command='])

def guard(job,folder):
    state=json.loads(Path('/tmp/absbyai-editcap/registry.json').read_text())['edits']
    require(not any(j.lower().startswith(job.lower()) and v['state']!='with-dan' for j,v in state.items()),'edit active or on hold')
    for p in (ARC/'keep.txt',REPO/'.claude/skills/_shared/jobarchive/keep.txt'):
        if p.exists(): require(job.lower() not in p.read_text().lower(),'keep list')
    require((str(folder)[8:] if str(folder).startswith("/private/tmp/") else str(folder)) not in busy(),'open or referenced')
    require(not (ROOT/'PAUSE').exists(),'paused')

def npy(p):
    with p.open('rb') as f:
        require(f.read(8)==b'\x93NUMPY\x01\x00',p)
        length=int.from_bytes(f.read(2),'little')
        info=ast.literal_eval(f.read(length).decode('latin1'))
        count=int(re.fullmatch('[<|>=][fui](1|2|4|8)',info['descr'])[1])
        for n in info['shape']:count*=n
        require(p.stat().st_size==count+10+length,p)
        return info

def stage(key,tag,identity,peercheck,apply=False):
    """Only spent stage-one data, never the final key, repair history or source."""
    job=key.parents[1].name
    require(key.parent.parent.parent==EXT/'_edit_work' and key.name=='key'
            and re.fullmatch('r[0-9]+',key.parent.name) and re.fullmatch('[A-Za-z0-9]+',tag),key)
    dev=local(EXT,identity)
    first=key/('c1_'+tag)
    final=key/('c15_'+tag)
    done=key/(tag+'.done')
    plate=key/'plates'/(tag+'_fg_straight_alpha_ungraded.mov')
    info=json.loads(done.read_text())
    cmd=info['command'][-1]
    require('stage15_temporal.py' in cmd and str(first) in cmd and str(final) in cmd and 'stage1_' in cmd,done)
    n=int(re.search(r'test \$n -eq (\d+)',cmd)[1])
    require('test $m -eq '+str(n)+' ' in cmd and info['keyed'] and info['fingerprint'],done)
    inputs=[key/'recipe'/f for f in info['inputs']]
    recipe=next(p for p in inputs if p.name in ('common.py','common16.py'))
    raw=Path(ast.literal_eval(re.search(r'^SRC\s*=\s*(.+)$',recipe.read_text(),re.M)[1]))
    require(EXT in raw.parents and raw.stat().st_size>10**8 and plate.stat().st_size>10**6,raw)
    with raw.open('rb') as f:require(b'ftyp' in f.read(32),raw)
    with plate.open('rb') as f:require(b'ftyp' in f.read(32),plate)
    evidence={p:stamp(p) for p in inputs+[done,plate,raw,key/('src_'+tag)/'src_u8.npy']}
    require(all(x[0]==dev and x[2]>0 for x in evidence.values()),'inputs')
    names={'f%04d.npy'%i for i in range(n)}
    require({p.name for p in final.iterdir() if p.name.startswith('f')}==names,final)
    todo=sorted(p for p in first.iterdir() if p.name in names)
    require(todo and not any(p.name not in names and not p.name.startswith('._') for p in first.iterdir()),first)
    pairs=[]
    for p in todo:
        q=final/p.name
        a,b=stamp(p),stamp(q)
        require(a[0]==b[0]==dev and a[2]==b[2] and a[3]<=b[3] and npy(p)==npy(q),p)
        pairs.append((p,q,a,b,p.stat().st_blocks*512))
    print(first,len(pairs),sum(r[-1] for r in pairs)/1e9,flush=True)
    if not apply:return
    for i in range(0,len(pairs),500):
        chunk=pairs[i:i+500]
        peercheck(job,first)
        guard(job,key)
        require(local(EXT,identity)==dev and all(stamp(p)==s for p,s in evidence.items()),'input changed')
        record(action='planned',path=str(first),files=[p.name for p,*_ in chunk],retained=[str(final),str(raw),str(plate),str(done)])
        count=size=0
        try:
            for p,q,a,b,blocks in chunk:
                require(stamp(q)==b and stamp(p)==a,'frame changed')
                p.unlink()
                count+=1
                size+=blocks
        finally:
            record(action='first-pass',path=str(first),start=chunk[0][0].name,count=count,bytes=size,retained=str(final))
        time.sleep(.15)

def digest(p,out=None):
    h=hashlib.sha256()
    with p.open('rb') as f:
        if sys.platform=='darwin':fcntl.fcntl(f,48,1)
        for b in iter(lambda:f.read(4<<20),b''):
            h.update(b)
            if out:out.write(b)
    return h.hexdigest()

def relocate(p,dest,recheck,duplicate=False):
    """Caller supplies a fresh activity, volume, backup and headroom check."""
    a=stamp(p)
    recheck()
    require(dest.is_absolute() and dest!=p and dest.resolve()==dest,'invalid destination')
    if duplicate:
        h=digest(p)
    else:
        dest.parent.mkdir(parents=True,exist_ok=True)
        record(action='copying',path=str(p),target=str(dest))
        with dest.open('xb') as f:
            h=digest(p,f)
            f.flush()
            os.fsync(f.fileno())
    b=stamp(dest)
    require(a[2]==b[2] and h==digest(dest),'destination mismatch')
    link=p.with_name('.space-'+uuid.uuid4().hex)
    link.symlink_to(dest)
    try:
        require(link.samefile(dest) and digest(link)==h,'broken link')
        record(action='verified',path=str(p),target=str(dest),sha256=h,bytes=a[2])
        recheck()
        require(stamp(dest)==b and link.samefile(dest) and stamp(p)==a,'changed before switch')
        os.replace(link,p)
        require(p.samefile(dest) and digest(p)==h,'restore from verified destination')
        record(action='linked',path=str(p),target=str(dest),sha256=h,bytes=a[2])
    finally:
        if link.is_symlink() and os.readlink(link)==str(dest):link.unlink()

def garbage():
    g=subprocess.run(['git','count-objects','-v'],capture_output=True,text=True,check=True,cwd=REPO)
    return {REPO/p for p in re.findall(r'^warning: garbage found: (\.git/objects/pack/tmp_pack_[a-zA-Z0-9]{6})$',g.stderr,re.M)}

def disposable():
    """Git-reported abandoned temporary packs and inactive package/web cache blobs."""
    candidates={}
    def collect(p,kind,seconds):
        try:
            a=stamp(p)
            if time.time()-a[3]/1e9<seconds:return
            if kind=='pack':
                with p.open('rb') as f:require(f.read(4)==b'PACK','bad pack')
            candidates[p]=(a,kind)
        except (ValueError,OSError):pass
    for p in garbage():collect(p,'pack',1800)
    cache=HOME/'.npm/_cacache/content-v2/sha512'
    for p in cache.glob('??/??/*'):
        if re.fullmatch('[0-9a-f]{124}',p.name):collect(p,'npm',3600)
    for base in [HOME/'Library/Application Support/Claude',HOME/'Library/Caches/Codex/Default']:
        for child in ('Cache.noindex/Cache_Data','Cache/Cache_Data','Partitions/launch-preview-cowork-shared/Cache.noindex/Cache_Data'):
            for p in (base/child).glob('*'):
                if re.fullmatch('[a-f0-9]{16}_[0-9s]',p.name):collect(p,'web',604800)
    live=busy()
    good=garbage()
    result={}
    git_busy=re.search(r'\bgit[- ](index-pack|pack-objects|gc|repack|fetch)\b',live)
    npm_busy=str(cache) in live or re.search(r'\bnpm (ci|install|exec|cache|i)\b',live)
    for p,(a,kind) in candidates.items():
        if kind=='pack' and (p not in good or git_busy):continue
        if kind=='npm' and npm_busy:continue
        if kind=='web' and str(p.parent) in live:continue
        if p.name in live or (ROOT/'PAUSE').exists():continue
        try:
            if stamp(p)!=a:continue
            p.unlink()
            result[str(p)]=[kind,a[2]]
        except (ValueError,OSError):continue
    record(action='disposable',files=result,bytes=sum(v[1] for v in result.values()))
    if any(v[0]=='pack' for v in result.values()):
        subprocess.run(['git','fsck','--connectivity-only','--no-dangling'],cwd=REPO,check=True,timeout=900)
    print({k:sum(x[1] for x in result.values() if x[0]==k) for k in ('pack','web','npm')})

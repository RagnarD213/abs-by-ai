"""Half-open absolute native frames. A shot is one uninterrupted, approved 1:1 source span."""
import hashlib,json,os
from pathlib import Path
def identity(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def subtract(a,b,hidden):
    for start,end in sorted(hidden):
        if end<=a or start>=b:continue
        if start>a:yield a,start
        a=max(a,end)
    if a<b:yield a,b

def plan(shots,approved_end):
    required=('scope','source_sha','take','take_first','take_end','rate','geometry','orientation','colour','alpha','recipe','calibration','tracking','software')
    work=[]
    for shot in shots:
        spec={k:shot[k] for k in required}
        if shot.get('framing'):spec['framing']=shot['framing']
        if not all(v is not None and v!='' for v in spec.values()) or len(spec['source_sha'])!=64:
            raise ValueError('missing source provenance')
        if shot.get('speed',1)!=1:raise ValueError('supply absolute frame map for retime')
        start=shot['at'];stop=min(start+shot['length'],approved_end)
        if stop<=start:continue
        first=shot['first'];lo=spec['take_first'];hi=spec['take_end']
        if not lo<=first<first+stop-start<=hi:raise ValueError('crosses take')
        hidden=[]
        for c in shot.get('covers',[]):
            if c.get('full') is True and c.get('opacity')==1 and c.get('type')=='opaque' and c.get('verified') is True:
                hidden.append((c['start']+c.get('in_frames',0),c['end']-c.get('out_frames',0)))
        for a,b in subtract(start,stop,hidden):
            x=first+a-start;y=first+b-start
            pad=max(3,shot.get('radius',3),shot.get('handles',0))
            work.append(dict(at=a,first=x,end=y,source=spec,lo=max(lo,x-pad),hi=min(hi,y+pad),pad=pad))
    return sorted(work,key=lambda x:x['at'])

def native_file(p):
    p=Path(p)
    if not p.is_file() or p.is_symlink() or not p.stat().st_size or '_internal_preview' in p.resolve().parts:
        raise ValueError('missing native media or internal preview')
    return p

def schedule(shots,end,submit,creative):
    """submit queues the existing owner’s final ranges and returns a Future. No new editor."""
    work=plan(shots,end)
    from copy import deepcopy
    pending=submit(deepcopy(work))
    if os.getenv('EDIT_SERIAL_LAYOUT'):
        result=pending.result()
        layout=creative(deepcopy(work))
    else:
        try:layout=creative(deepcopy(work))
        finally:result=pending.result()
    if len(result)!=len(work):raise ValueError('missing final range')
    for span,item in zip(work,result):
        if item['type']!='native' or item['span']!=span or item['verified'] is not True:
            raise ValueError('unverified source or mapping')
        p=native_file(item['path'])
        if sha(p)!=item['sha']:raise ValueError('changed native output')
    return result,layout

def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()

def signatures(inputs):
    return [(str(p.resolve()),p.stat().st_dev,p.stat().st_ino,p.stat().st_size,p.stat().st_mtime_ns,p.stat().st_ctime_ns) for p in inputs]

def index_inputs(files):
    files=list(map(Path,files))
    before=signatures(files)
    root=identity([(p.name,sha(p)) for p in files])
    def check():
        if signatures(files)!=before:raise RuntimeError('key inputs changed during build')
    check()
    return root,check

def provenance(job,spec,base,lo,hi,start,end,pad):
    """Exact same project and approval scope. The creative background and grade are excluded."""
    if not spec.get('framing') or not spec.get('scope') or not spec.get('tracking'):return
    return dict(version=1,scope=[job,spec['scope']],source_sha=spec['source_sha'],
        first=lo,count=hi-lo,keep=start,length=end-start,pad=pad,
        take=[spec['take'],spec['take_first'],spec['take_end']],rate=spec['rate'],
        orientation=spec['orientation'],geometry=spec['geometry'],colour=spec['colour'],
        alpha=spec['alpha'],framing=spec['framing'],recipe=[spec['recipe'],base],
        calibration=[spec['calibration'],spec['tracking']],software=spec['software'],type='native-ungraded')

def fetch(job,root,request,verify):
    if not request or os.getenv('EDIT_NO_ARCHIVE') or (Path.home()/'.absbyai-jobarchive/reuse.off').exists():return
    import sys,subprocess,uuid
    try:
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'jobarchive'))
        import keyvault
        token=identity(request)
        dest=root/('restored-'+token)
        if dest.exists():
            m=json.loads((dest/'native-key.json').read_text())
            if keyvault.validate(m)!=token or any(sha(dest/k)!=v[1] for k,v in m['files'].items()):return
        elif not keyvault.fetch(token,dest,job):return
        p={k:request[k] for k in ('first','count','keep','length')}
        p.update(offset=p['keep']-p['first'])
        if verify(p,dest):return dict(p,cache=str(dest))
    except (OSError,ValueError,TypeError,KeyError,RuntimeError,ImportError,subprocess.SubprocessError,AssertionError):
        return

def record(cache,request,checks):
    if not request or not checks or os.getenv('EDIT_NO_ARCHIVE'):return
    if not all(checks.get(k) is True for k in ('native','ungraded','alpha','timing','pink','navy','pale','motion','edges')):return
    folder=Path(cache)
    media=native_file(folder/'presenter.mov')
    if checks.get('sha256')!=sha(media):raise ValueError('wrong proof')
    files={name:[p.stat().st_size,sha(native_file(p))] for name in ('presenter.mov','geom.json','proof.json','centres.json')
           for p in [folder/name] if p.exists()}
    tmp=folder/'.native-key.tmp'
    tmp.write_text(json.dumps(dict(request,files=files,checks=checks,verified=True),sort_keys=True))
    tmp.replace(folder/'native-key.json')

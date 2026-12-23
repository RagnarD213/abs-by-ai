"""Private, scoped, versioned intermediates. No delivery stamps, reviewers or creative defaults."""
import fcntl,hashlib,json,os,shutil,tempfile,uuid
from pathlib import Path
VERSION=1
SCOPE='client project shoot camera presenter offer kind format approvals master'.split()
SETUP='camera distance exposure white_balance lighting positions wardrobe props shadows'.split()
LOCAL='source trim layout timing asset key effect font graphic mix caption output'.split()
TECH={'set','layout','audio','colour','calibration','search'}
def key(value):
    return hashlib.sha256(json.dumps([VERSION,value],sort_keys=True,allow_nan=False,separators=(',',':')).encode()).hexdigest()
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def require(x,fields):
    if any(k not in x or x[k] in ('',None,[]) for k in fields):raise ValueError('incomplete provenance')
    return {k:x[k] for k in fields}
def atomic(p,data):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
        f.write(json.dumps(data,sort_keys=True,allow_nan=False).encode());f.flush();os.fsync(f.fileno())
    os.replace(f.name,p)
def scope(s):
    require(s,SCOPE)
    if s['kind'] not in ('CONTENT','AD','CLIENT'):raise ValueError('unknown routing')
    if s['kind']=='CONTENT' and s['format'] in ('ad-square','ad-vertical','ad-minute'):raise ValueError('wrong route')
    if s['kind']!='CONTENT' and s['format']=='short':raise ValueError('wrong route')
    return key(s)
def preset(root,s,technical=None,exceptions=None,shot=None):
    p=Path(root)/scope(s)/'preset.json'
    if technical is not None:
        if not set(technical)<=TECH or any(not set(x)<=TECH for x in (exceptions or {}).values()):
            raise ValueError('technical fields only')
        body=[s,technical,exceptions or {}]
        atomic(p,dict(version=VERSION,body=body,digest=key(body)))
    rec=json.loads(p.read_text())
    if rec['version']!=VERSION or rec['digest']!=key(rec['body']) or rec['body'][0]!=s:raise ValueError('wrong preset')
    return {**rec['body'][1],**rec['body'][2].get(str(shot),{})}
def ingest(records):
    groups={}
    for r in records:
        require(r,['client','project','shoot','presenter','source_sha'])
        setup=require(r,SETUP)
        k=key([r['client'],r['project'],r['shoot'],r['presenter'],setup])
        group=groups.setdefault(k,[])
        passed=all(r.get(x) is True for x in ('edge_pass','shadow_pass','motion_pass','prop_pass'))
        candidate=next((x['calibration'] for x in reversed(group) if x['calibration']),None)
        group.append(dict(source=r['source_sha'],candidate=candidate,
            action='reuse' if passed and candidate and r.get('verified_against')==candidate else 'calibrate',
            calibration=r.get('calibration') if passed else None,
            plate=r.get('empty_plate') or 'normal source-specific plate'))
    return groups

def preflight(plan):
    issues=[]
    if not plan:raise ValueError('empty plan')
    for i,row in enumerate(plan):
        def need(test,label):
            if not test:issues.append((i,label))
        for asset in row['assets']:
            p=Path(asset['path'])
            need(asset.get('type')=='native' and '_internal_preview' not in p.resolve().parts and p.is_file()
                and not p.is_symlink() and sha(p)==asset['sha'],'missing, preview or changed asset')
        a,b=row['trim']
        need(0<=a<b<=row['frames'],'trim')
        need(row['headroom']>=row['minimum_headroom'],'headroom')
        for cue in row['captions']:
            need(0<=cue['in']<cue['out']<=b-a and cue['words_sha']==row['words_sha'],'caption alignment')
        person = row['mistakable_generated_person']
        if person and not row.get('live_presenter'):
            need(isinstance(row.get('full_screen'), bool) and
                 isinstance(row.get('entirely_ai_generated'), bool), 'AI scene framing and source')
        qualifies = (person and row.get('full_screen') and row.get('entirely_ai_generated')
                     and not row.get('live_presenter') and not row.get('real_photo'))
        need(row['disclosure']==('gray-person' if qualifies else None),'AI disclosure')
        if row.get('real_photo'):need(row.get('credit') in ('Real Photo of Me','Real Photos of Me'),'photo credit')
        if row.get('client'):
            need(row.get('picked') and row.get('picked')==row.get('selection') and row.get('approved_stage')==row.get('stage'),'client pick or milestone')
        l,t,r,d=row['safe']
        for j,box in enumerate(row['boxes']):
            x,y,X,Y=box['rect'];u,v=box['time']
            need(l<=x<X<=r and t<=y<Y<=d and 0<=u<v<=b-a,'safe area or timing')
            for other in row['boxes'][:j]:
                a1,b1,c1,d1=other['rect'];u1,v1=other['time']
                need(max(x,a1)>=min(X,c1) or max(y,b1)>=min(Y,d1) or max(u,u1)>=min(v,v1)
                     or (box.get('approved_overlap') and box['approved_overlap']==other.get('approved_overlap')),'graphic overlap')
    if issues:raise ValueError(issues)

def sections(scope_record,rows,global_state):
    """Include the exact local timeline and all overlapping transition/duck/tail windows."""
    sc=scope(scope_record)
    require(global_state,['encoder','rate','audio','loudness','music','software'])
    ends=[];start=0
    for row in rows:
        require(row,LOCAL)
        if row['timing']<1 or min(row['lead'],row['tail'])<0:raise ValueError('bad duration')
        ends.append((start,start+row['timing']));start=ends[-1][1]
    for i,row in enumerate(rows):
        a,b=ends[i]
        deps=[(ends[j],x) for j,x in enumerate(rows) if ends[j][0]-x['lead']<b+row['tail']
              and ends[j][1]+x['tail']>a-row['lead']]
        yield key([sc,global_state,ends[i],deps,rows if global_state.get('global_dependency') else None])

def cached(root,token,build,verify):
    """Only a full-quality, separately verified result can become a hit."""
    dest=Path(root)/token
    dest.mkdir(exist_ok=True,parents=True,mode=0o700)
    with (dest/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        rec=dest/'verified.json'
        if not os.getenv('EDIT_NO_REUSE'):
            try:
                v=json.loads(rec.read_text());p=dest/v['file']
                if (v['token']==token and p.parent==dest and not p.is_symlink() and p.stat().st_size
                        and sha(p)==v['sha'] and verify(p)):return p,True
            except (OSError,ValueError,KeyError,TypeError):pass
        p=dest/(uuid.uuid4().hex+'.native')
        build(p)
        if p.is_symlink() or not p.is_file() or not p.stat().st_size or not verify(p):raise ValueError('failed intermediate')
        atomic(rec,dict(file=p.name,sha=sha(p),token=token))
        return p,False

def assemble(root,s,rows,global_state,build,verify,output,frame_bytes,samples_per_frame,sample_bytes):
    """Lossless fixed frame-size raw picture and PCM blocks. Fall back for variable timing."""
    if not all(type(x)==int and x>0 for x in (frame_bytes,sample_bytes)):
        raise ValueError('invalid picture or PCM format')
    # A constant fractional rate uses absolute sample endpoints. Never round each section separately.
    from fractions import Fraction
    if type(samples_per_frame)==int:ratio=Fraction(samples_per_frame)
    elif isinstance(samples_per_frame,tuple) and len(samples_per_frame)==2 and all(type(x)==int and x>0 for x in samples_per_frame):
        ratio=Fraction(*samples_per_frame)
    else:raise ValueError('unsupported audio clock')
    if ratio<=0:raise ValueError('invalid audio clock')
    def boundary(f):return (2*f*ratio.numerator+ratio.denominator)//(2*ratio.denominator)
    frame=0
    if not rows:raise ValueError('empty assembly')
    preflight(rows)
    tokens=list(sections(s,rows,global_state))
    result=[];output=Path(output)
    stage=Path(tempfile.mkdtemp(dir=output.parent))
    with (stage/'picture.raw').open('xb') as video,(stage/'audio.pcm').open('xb') as audio:
        for i,k in enumerate(tokens):
            n=rows[i]['timing']
            samples=boundary(frame+n)-boundary(frame)
            size=n*frame_bytes+samples*sample_bytes
            frame+=n
            p,hit=cached(root,key([k,frame_bytes,samples_per_frame,sample_bytes,samples]),lambda p:build(i,p),
                         lambda p:p.stat().st_size==size and verify(i,p))
            with p.open('rb') as f:
                remaining=n*frame_bytes
                while remaining:
                    block=f.read(min(remaining,1<<20))
                    if not block:raise ValueError('truncated picture')
                    video.write(block);remaining-=len(block)
                shutil.copyfileobj(f,audio)
            result.append(hit)
    if output.exists():raise FileExistsError(output)
    stage.rename(output)
    return result

def evidence(root,scope_record,video,settings,decode,verify):
    require(settings,['method','software','version','range','resolution','channels'])
    digest=sha(video)
    def build(p):
        decode(video,p)
        if sha(video)!=digest:raise ValueError('changed input')
    path,hit=cached(root,key([scope(scope_record),digest,settings]),build,verify)
    if sha(video)!=digest:raise ValueError('changed input')
    path.chmod(0o400)
    return path,hit

def review_identity(video,assignment,report):
    return (report.get('sha')==sha(video) and report.get('assignment')==assignment and
            all(report.get(x) is True for x in ('complete','motion','audio')))

def ingest_manifest(folder,manifest):
    folder=Path(folder)
    record=folder/'.technical-shoot.json'
    if os.getenv('EDIT_NO_INGEST'):return
    info=json.loads(record.read_text()) if record.exists() else {}
    rows=[];unmatched=[]
    for name,clip in manifest['clips'].items():
        if clip.get('stray') or clip.get('status')!='ok':continue
        r=info.get(name)
        if not r or r.get('source_sha')!=clip['card_hash']:
            unmatched.append([name,clip['card_hash']]);continue
        rows.append(dict(r,shoot=manifest['shoot']))
    atomic(folder/'.technical-groups.json',dict(version=VERSION,groups=ingest(rows),calibrate=unmatched))

def scene_signature(cfg,files):
    def walk(x):
        if isinstance(x,dict):
            for v in x.values():yield from walk(v)
        elif isinstance(x,(list,tuple)):
            for v in x:yield from walk(v)
        elif isinstance(x,str) and 0<len(x)<1024 and '\x00' not in x and all(len(c.encode())<=255 for c in x.split('/')):
            p=Path(x)
            if '_internal_preview' in p.resolve().parts:raise ValueError('internal asset')
            if p.is_file():yield p
    return key([cfg,[(str(p),sha(p)) for p in [*files,*walk(cfg)]]])

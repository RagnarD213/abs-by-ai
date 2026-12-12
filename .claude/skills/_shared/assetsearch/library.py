"""Offline search and atomic, single-authority snapshot transport. Python 3.9+."""
import contextlib, datetime, fcntl, gzip, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

BASE = Path(__file__).resolve().parent
HOME = BASE.parent
CONFIG = HOME/'config.json'
def read(p, default=None):
    try:
        return json.loads(Path(p).read_bytes(),parse_constant=lambda _:None)
    except FileNotFoundError:
        if default is None: raise
        return default

def encode(v):
    return json.dumps(v,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()

def digest(v):
    return hashlib.sha256(v if isinstance(v,bytes) else encode(v)).hexdigest()

def atomic(path,data):
    path=Path(path)
    path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    fd,t=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:
            f.write(data if isinstance(data,bytes) else encode(data))
            f.flush()
            os.fsync(f.fileno())
        os.replace(t,path)
    finally:
        Path(t).unlink(missing_ok=True)

@contextlib.contextmanager
def lock(name='publish'):
    with (HOME/(name+'.lock')).open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        yield

def clean(v):
    if isinstance(v,dict):
        return {k:clean(x) for k,x in v.items() if x is not None and x!='' and x!=[] and not re.search('token|cookie|secret|password|url$',k,re.I)}
    if isinstance(v,list): return [clean(x) for x in v]
    if isinstance(v,str): return re.sub(r'https?://\S+','',v)
    return v

def sid(prefix,*v):
    return prefix+'-'+digest(v)[:18]

def stamp():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')

def ssh(host,action,data=b'',timeout=24):
    assert host in ('m2','m6') and re.fullmatch('[a-z]+',action)
    return subprocess.run(['ssh','-oBatchMode=yes','-oConnectTimeout=3',host,
        'umask 077; python3 ~/.absbyai-library/live/events.py '+action],input=data,
        stdout=subprocess.PIPE,check=True,timeout=timeout).stdout

def install(blob):
    db=json.loads(gzip.decompress(blob))
    if db['authority']!='m2' or not db['rows']: raise ValueError('incomplete snapshot')
    with lock('install'):
        old=read(HOME/'version.json',{})
        if old.get('sequence',0)>db['sequence']: raise ValueError('older mirror refused')
        if old.get('sequence')==db['sequence'] and old['version']!=db['version']: raise ValueError('sequence conflict')
        path=HOME/'current.gz'
        if path.exists() and old.get('version')!=db['version'] and digest(path.read_bytes())==old.get('digest'):
            atomic(HOME/'previous.gz',path.read_bytes())
        meta={k:db[k] for k in ('sequence','version','built','gaps','authority')}
        meta['digest']=digest(blob)
        atomic(path,blob)
        # Never include scoped records, their words or path references in the general page.
        rows=[x for x in db['rows'] if x['scope']=='business']
        public={k:meta[k] for k in ('built','version')}
        public['gap_count']=len(db['gaps'])
        public['rows']=[{k:x[k] for k in ('id','name','kind','origin','precision','start','end','frames','shoot','format','state','reason','notes','path','uses','tags','ref','shape','availability','provider','range','file','speech_check','copies','corrected') if k in x} for x in rows]
        atomic(HOME/'data.js',b'const catalog='+encode(public).replace(b'<',b'\\u003c')+b';')
        atomic(HOME/'index.html',(BASE/'search.html').read_bytes())
        atomic(HOME/'version.json',meta)
        atomic(HOME/'checked.json',{'at':time.time(),'version':meta['version']})
        coverage(db)
    return meta['version']

def coverage(db):
    buckets={}
    detail=[]
    for r in db['rows']:
        for k in ['All','Collection / '+r['origin'],'Kind / '+r['kind'],'Shoot / '+r.get('shoot','unknown')]:
            b=buckets.setdefault(k,[0]*8)
            b[0]+=1+r.get('duplicates',0)
            b[1]+=1
            b[2+['ready','pending','excluded'].index(r['state'])]+=1
            b[5]+=r.get('duplicates',0)
            b[6]+=r.get('availability')=='missing'
            b[7]+=r.get('availability') not in ('verified','receipt + size','fingerprint matched')
        if r['state']!='ready' or r.get('availability') not in ('verified','receipt + size','fingerprint matched'):
            detail.append([r['id'],r.get('file'),r['state'],r.get('availability'),r.get('reason'),r.get('path')])
    lines=['# Private library coverage','',db['built']+' · '+db['version'],'',
        'Counts are searchable records, including separate takes, actions and reports. Ready means catalog candidate only. Pending items require verification. Missing and unverified overlap those columns. File verification uses original roll fingerprints or full checksums as indicated on each record. A prior receipt alone is not a fresh checksum.','',
        '| Source | Discovered | Indexed | Ready | Pending | Excluded | Duplicate | Missing | Unverified |','|---|---:|---:|---:|---:|---:|---:|---:|---:|']
    for k,v in sorted(buckets.items()): lines.append('| '+k.replace('|','/')+' | '+' | '.join(map(str,v))+' |')
    lines+=['','## Pending sources and errors']+['- '+str(x) for x in db['gaps']]
    lines+=['','## Roll details','', 'A missing transcript can mean no speech was recorded. See gaps.json for item-level status.','']
    for key in sorted(db['rolls']):
        a=db['rolls'][key]
        lines+=['### '+key,'','%d rolls, %d with text, %d with word timings.'%(len(a),sum(bool(x[1]) for x in a),sum(bool(x[2]) for x in a)),
            'No transcript: '+(', '.join(x[0] for x in a if not x[1]) or 'none'),
            'Text without words: '+(', '.join(x[0] for x in a if x[1] and not x[2]) or 'none'),'']
    lines+=['## Other gaps','Report rolls without a detailed record: '+(', '.join(db.get('reports_without_sidecars',[])) or 'none'),
            'Present but different size: '+(', '.join(db.get('size_mismatches',[])) or 'none')]+db.get('issues',[])
    lines+=['## Offload checks']+['- '+str(x) for x in db.get('offloads',[])]
    checked=[r for r in db['rows'] if r.get('speech_check') and r.get('precision')=='roll']
    if checked:
        lines+=['','## Historical audio checks','']
        for status in sorted(set(r['speech_check'] for r in checked)):
            files=[r['file'] for r in checked if r['speech_check']==status]
            lines.append('- '+status+' ('+str(len(files))+')'+(' · '+', '.join(sorted(files)) if status!='timed speech candidate' else ''))
    atomic(HOME/'coverage.md',('\n'.join(lines)+'\n').encode())
    atomic(HOME/'gaps.json',detail)

def current(allow_pending=False):
    meta=read(HOME/'version.json')
    check=read(HOME/'checked.json')
    blob=(HOME/'current.gz').read_bytes()
    if digest(blob)!=meta['digest']: raise RuntimeError('damaged snapshot')
    if check['version']!=meta['version'] or time.time()-check['at']>21600: raise RuntimeError('stale index')
    if not allow_pending and (list((HOME/'pending').glob('*.json')) or (HOME/'failure.json').exists()):
        raise RuntimeError('update incomplete: inspect pending and failure.json')
    db=json.loads(gzip.decompress(blob))
    if db['version']!=meta['version']: raise RuntimeError('version mismatch')
    return db

def words(s):
    return re.findall(r"[a-z0-9]+",str(s).lower())
def norm(s):
    return ' '.join(words(s))
SYN={'abs':'ab','abdominals':'ab','roller':'wheel','crunches':'crunch','curls':'curl','poolside':'pool','swimming':'pool','skipping':'jump','pushups':'pushup','squats':'squat','dumbbells':'dumbbell','pullups':'pullup','whoosh':'swoosh','sfx':'sound','vertical':'portrait','horizontal':'landscape','reps':'rep'}
def tokens(s):
    return {SYN.get(x,x) for x in words(s)}-set('a an the in with on of doing video footage clip showing for and'.split())

def search(db,query,scope='business',kind='',mode='',history=False,limit=15,audience=''):
    q=norm(query)
    ts=tokens(q)
    if not ts: raise ValueError('specific query required')
    exact='"' in query
    hits=[]
    def add(x,score,evidence):
        hits.append((score,dict(x,score=score,match=evidence)))
    for x in db['rows']:
        if re.fullmatch(r'[ab]\d{4}',q) and q!=x['id'].lower():continue
        if x.get('intended_use') in ('deliberate mistake','beginner variation','setup/detail') and not history and not ts.intersection({'mistake','beginner','setup'}) and q!=x['id'].lower():continue
        if scope!=x['scope'] or (kind and kind!=x['kind']): continue
        if x['state']=='excluded' and not history: continue
        if mode=='action' and x['precision'] not in ('shot','clip','cut','observation'): continue
        if mode=='speech' and x['precision'] not in ('take','speech'): continue
        if 'portrait' in ts and x.get('shape')!='portrait':continue
        if 'landscape' in ts and x.get('shape')!='landscape':continue
        if q in [norm(x['id']),norm(x.get('provider','')),norm(Path(x.get('file','')).stem)]:
            add(x,1000 if q==norm(x['id']) else 900,'identifier')
            continue
        raw=x['name']
        if exact and q not in norm(raw):continue
        hay=raw+' '+x.get('tags','')+' '+x.get('shape','')+' '+x.get('provider','')+' '+('' if x.get('corrected') else x.get('file',''))+' '+x.get('shoot','')+' '+x['kind']
        if not ts.issubset(tokens(hay)):continue
        score=80 if q in norm(raw) else 42
        score+=dict(real=44,ai=18,stock=6).get(x['kind'],0)
        score+=28 if x['state']=='ready' else -50 if x['state']=='excluded' else 0
        score+=8 if x.get('favorite') else 0
        score+=7 if x.get('availability') in ('present','receipt + size','verified') else 0
        score+=4 if x.get('intended_use')=='correct demonstration' else 0
        score-=min(8,len(x.get('uses',[])))+12*bool(audience and audience in str(x.get('uses',[])))
        if x['precision']=='take' and mode!='speech' and not exact:score-=35
        add(x,score,'phrase' if q in norm(raw) else 'terms')
    if exact and mode!='action' and not kind:
        blocked_rolls={r.get('roll',r['id']) for r in db['rows'] if r['state']=='excluded' and r['origin'] in ('sidecars','historical rolls')}
        for roll,track in db['words'].items():
            if roll in blocked_rolls and not history:continue
            if track['scope']!=scope or ((track.get('blocked') or track['base'].get('state')=='excluded') and not history): continue
            s=track['text']
            i=(' '+s+' ').find(' '+q+' ')
            if i<0:continue
            idx=s[:i].count(' ')
            start,end=track['times'][idx][0],track['times'][idx+len(words(q))-1][1]
            if start is None or end is None:continue
            add(dict(track['base'],precision='word',name=q,start=start,end=end,ref=f'{roll} {start}-{end}s'),950,'exact timed speech')
    hits.sort(key=lambda h:-h[0])
    return [x for _,x in hits[:limit]]

def available(rows):
    for x in rows:
        paths=[p for p in [x.get('path'),*x.get('copies',[])] if isinstance(p,str) and p.startswith('/')]
        for p in paths:
            try:
                if Path(p).is_file() and (not x.get('size') or os.stat(p).st_size==x['size']):
                    x['accessible']=p
                    break
            except OSError: pass
        if paths and not x.get('accessible'):x['blocker']='file unavailable or size changed'
    return rows

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument('query')
    a.add_argument('--history',action='store_true')
    for key in ('kind','mode','scope','audience'):a.add_argument('--'+key,default='business' if key=='scope' else '')
    a.add_argument('--limit',default=10,type=int)
    try:
        args=vars(a.parse_args())
        from workflow import fresh
        db=fresh()
        found=available(search(db,**args))
        print(json.dumps(dict(version=db['version'],status='results' if found else 'no indexed match',gaps=db['gaps'],results=found),ensure_ascii=False))
    except Exception as e:
        print(json.dumps({'status':'blocked','error':str(e)}))
        sys.exit(2)

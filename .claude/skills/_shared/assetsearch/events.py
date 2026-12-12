"""Bounded discovery, durable retry, publication. Never launch media jobs."""
from sources import *
import traceback

CFG=read(CONFIG,{})
ROOT=Path(CFG.get('root','.'))
MASTER=CFG.get('role')=='m2'
MEDIA=ROOT/'Media'
INDEX=MEDIA/'footage-index'
CAT=MEDIA/'clip-library'
PENDING=HOME/'pending'
EXTS=set('mp4 m4v mov mkv webm insv avi jpg jpeg png webp heic avif gif tif tiff psd svg aep mogrt wav mp3 m4a flac aif aiff'.split())
def info(p):
    try:
        s=p.stat()
        return [s.st_mtime_ns,s.st_size]
    except FileNotFoundError:return None

def folders(root,depth):
    yield root
    if depth and root.is_dir():
        for p in root.iterdir():
            if not p.name.startswith(('.','_')) and not p.is_symlink() and p.is_dir() and not p.name.endswith('.roll'):
                yield from folders(p,depth-1)

def file_row(p,kind,origin='intake',**kw):
    if p.suffix.lower() in ('.mov','.mp4','.mkv','.m4v') and kind=='graphic':kind='animation'
    if p.suffix.lower() in ('.jpg','.png','.webp','.jpeg') and kind=='screen':kind='screenshot'
    exists=info(p)
    return row(sid('F',str(p)),p.stem,kind,origin,'file',p,availability='present' if exists else 'missing',
               format=p.suffix,reason='check original and review status',size=exists[1] if exists else None,**kw)

def inventory(roots,old):
    result={}
    for root,kind,depth in roots:
        if not Path(root).is_dir():
            for name,v in old.items():
                if name==root or name.startswith(root+'/'):
                    result[name]=dict(stat=None,rows=[dict(x,availability='offline',state='excluded',reason='collection unavailable') for x in v['rows']])
            continue
        p=Path(root)
        for d in folders(p,depth):
            if not d.is_dir():continue
            before=old.get(str(d),{})
            stat=info(d)
            if stat==before.get('stat'):
                result[str(d)]=before
                continue
            items=[]
            for f in d.iterdir():
                if f.name.startswith('.') or f.is_symlink() or f.suffix.lower()[1:] not in EXTS:continue
                if kind=='stock' and not re.search(r'(?i)SBV[-_]|storyblocks|pexels|pixabay',f.name):continue
                r=file_row(f,kind)
                if kind=='stock':
                    r.update(scope='restricted',state='excluded',reason='confirm project and provider')
                if kind=='raw':r.update(shoot=shoot(p.name))
                if kind in ('ai','sound','music','animation','logo'):r.update(state='excluded',reason='unreviewed intake')
                if kind=='export':r.update(state='excluded',reason='edited reference only, status unknown')
                items.append(r)
            result[str(d)]=dict(stat=stat,rows=items)
    return result

def local_intake():
    # Reuse the last inventory for unchanged directories. Send names and sizes only.
    prior=read(HOME/'local-inventory.json',{})
    inv=inventory(CFG.get('folders',[]),prior)
    rows=[]
    for group in inv.values():
        for original in group['rows']:
            item=dict(original,origin='M6 intake',state='excluded',reason='unreviewed local copy')
            if item['kind']=='stock':item.update(scope='restricted',reason='confirm project and provider')
            rows.append(item)
    return inv,clean(sorted(rows,key=lambda x:x['id']))

def private_records():
    return [x for p in sorted((HOME/'intake').glob('*.json')) for x in read(p)['rows']]

def inputs():
    files=[HOME/'history-results.json',HOME/'peer-files.json',HOME/'copies.json',HOME/'reports.json',HOME/'checks.json',HOME/'filing.json',CAT/'catalog.json',CAT/'broll-cut-list.json',Path(CFG['register'])]
    files+=list(INDEX.glob('*/*.roll.json'))+list(INDEX.glob('*/*.roll/words.json'))
    files+=list(INDEX.glob('shoot-*/*.transcript.json'))+list(INDEX.glob('shoot-*/queue-jobs/*.json'))
    files+=list((HOME/'intake').glob('*.json'))+list((HOME/'changes').glob('*.json'))
    for p in CFG['shoot_roots']:
        root=Path(p)
        if root.is_dir():files+=list(root.glob('*/.offload-manifest.json'))
    return sorted(set(files))

def keymap(files):
    return {str(p):info(p) for p in files}

def update(db,events):
    # A correction is an overlay with explicit evidence. Never promote a rejected item.
    lookup={x['id']:x for x in db['rows']}
    credits={}
    for ev in events:
        typ=ev['type']
        if typ=='sidecar':
            old=lookup.get(ev['rows'][0]['id'])
            if old and old.get('date','')>ev['rows'][0].get('date',''):continue
            rid=ev['rows'][0]['id']
            if old and any(x.get('correction') for x in lookup.values() if x.get('roll')==rid):
                if not any(x.get('correction') for x in ev['rows']):continue
            for k in [k for k,x in lookup.items() if x.get('roll')==rid]:del lookup[k]
            for x in ev['rows']:lookup[x['id']]=x
            if ev['track'].get('times'):db['words'][rid]=ev['track']
            elif not ev['stats'][1]:db['words'].pop(rid,None)
            if not old or old['origin']=='offload':db['rolls'][ev['rows'][0]['shoot']].append(ev['stats'])
            continue
        if typ=='usage':
            credits[(ev['job'],ev['variant'])]=ev
            continue
        if typ=='offload':
            for x in manifest(ev['data']):
                if x['id'] not in lookup or lookup[x['id']]['origin']=='offload':lookup[x['id']]=x
        if typ=='asset':
            x=ev['data']
            old=lookup.get(x['id'])
            if old and old['origin']=='intake' and old.get('path')==x.get('path'):old=None
            if old and old['origin']!='events':raise ValueError('protected ID')
            if old and old['state']=='excluded':x.update(state='excluded',reason=old['reason'])
            lookup[x['id']]=x
        if typ=='correct':
            x=lookup[ev['id']]
            x.setdefault('changes',[]).append(dict(at=ev['at'],prior=fields(x,'name tags state path reason'),evidence=ev['evidence']))
            x.update(fields(ev['data'],'name tags notes reason intended_use range'))
            if ev['data'].get('state')=='excluded':x['state']='excluded'
    for ev in credits.values():
        for x in lookup.values():
            if x['kind']=='export' and x.get('job')==ev['job'] and x.get('variant','main')==ev['variant']:
                x['reason']='approved reference' if x.get('sha256')==ev['video_sha256'] else 'earlier draft reference'
        for u in ev.get('uses',[]):
            if u['id'] in lookup:
                lookup[u['id']].setdefault('uses',[]).append(dict(u,job=ev['job'],round=ev['round'],audience=ev.get('audience')))
    db['rows']=reconcile(list(lookup.values()))

def build(files,inv,changes):
    gaps=[]
    db=dict(authority='m2',rows=[],rolls=defaultdict(list),words={},gaps=gaps,offloads=[])
    add=db['rows'].extend
    cat=read(CAT/'catalog.json')
    if not cat['clips']:raise RuntimeError('empty master')
    before=read(HOME/'source.json',{})
    if cat['updated']<before.get('updated','') or set(before.get('ids',[]))-{c['id'] for c in cat['clips']}:
        raise ValueError('master regressed, preserving snapshot')
    checks={str(x['id']):x for x in read(HOME/'checks.json',[])}
    filing={str(x['id']):x for x in read(HOME/'filing.json',[])}
    clips=catalog(cat,checks,filing)
    add(clips)
    reg=read(CFG['register'])
    if reg.get('updated_at','')<before.get('archive',''):raise ValueError('archive regressed')
    add(archive(reg))
    add(reports(read(HOME/'reports.json',[]),read(CAT/'broll-cut-list.json')))
    add(private_records())
    cards={}
    for p in files:
        if p.name=='.offload-manifest.json':
            for x in manifest(read(p)):
                if x['id'] not in cards or x['status']=='ok':cards[x['id']]=x
    for e in changes:
        if e['type']=='offload':
            for x in manifest(e['data']):
                if x['id'] not in cards or cards[x['id']]['status']!='ok':cards[x['id']]=x
    paths={(p,x['size']):x for x in cards.values() for p in [x['path'],*x.get('copies',[])]}
    seen=set()
    for p in files:
        if p.name.endswith('.roll.json'):
            d=read(p)
            ident=d['identity']
            ws=read(p.with_suffix('')/'words.json',{}).get('words',[])
            if not ws:
                other=INDEX/('shoot-'+shoot(ident['shoot']).replace('-',''))/(p.name[:-10]+'.transcript.json')
                tx=read(other,{})
                if tx and tx.get('lav',{}).get('file')==ident['current_path']:
                    ws=tx.get('words',[])
                    if not d.get('takes'):d.update(takes=tx.get('takes',[]),transcript={'text':tx.get('text')})
            link=paths.get((ident['current_path'],ident.get('size_bytes')))
            rs,track,stats=roll(d,ws,link)
            if link:seen.add(link['id'])
            add(rs)
            db['rolls'][rs[0]['shoot']].append(stats)
            if track['times']:db['words'][rs[0]['id']]=track
        if p.parent.name=='queue-jobs':
            d=read(p)
            for a in d.get('source_ranges',[]):
                add([row(sid('J',p.stem,a['file'],a.get('in')),join(p.stem,d.get('title')),'report','job maps','report',
                    (a.get('lav') or {}).get('file',''),shoot=datetime.datetime.strptime(p.parents[1].name[6:],'%Y%m%d').date().isoformat(),file=a['file'],start=a.get('in'),end=a.get('out'),notes=str(p))])
    # Resolve incoming M6 records against the authoritative card paths, including late fills.
    for ev in changes:
        if ev['type']!='sidecar' or 'record' not in ev:continue
        ident=ev['record']['identity']
        link=paths.get((ident['current_path'],ident.get('size_bytes')))
        rs,track,stats=roll(ev['record'],ev.get('words',[]),link)
        ev.update(rows=rs,track=track,stats=stats)
    add([x for i,x in cards.items() if i not in seen])
    copies=read(HOME/'copies.json',{})
    for x in db['rows']:
        if x['origin']!='sidecars' or x.get('path') not in copies:continue
        target,sha,size=copies[x['path']]
        if size!=x.get('size'):continue
        x.setdefault('copies',[]).append(target)
        x['sha256']=sha
        if x['precision']=='roll':x['duplicates']=1
    registered={p for x in db['rows'] for p in [x.get('path'),*x.get('copies',[])]}
    for d in inv.values():
        for item in d['rows']:
            if item['path'] not in registered:
                item=item.copy()
                if item['kind'] in ('raw','demo','image','photo','graphic','animation','screen'):
                    item.update(state='excluded',reason='inventory only, review status unknown')
                add([item])
    known={x.get('path') for x in db['rows']}
    for item in read(HOME/'peer-files.json',[]):
        if item['path'] not in known:add([item])
    bypath={x.get('path'):x for x in db['rows'] if x['origin']=='intake' and x['kind']=='raw'}
    for x in db['rows']:
        if x['origin']=='sidecars':
            possible=x.get('path','').replace(CFG['shoot_roots'][0]+'/',CFG['shoot_roots'][-1]+'/')
            if possible in bypath and bypath[possible].get('size')==x.get('size') and possible!=x['path']:
                x['possible_backup']=possible
        if x.get('scope')=='business' and x['origin']!='reports':
            x['scope']=scope(str(x))
    # Reconcile exact source identities, retaining interval and version distinctions.
    seen_keys={}
    unique=[]
    for x in db['rows']:
        token=(x['scope'],x['id'])
        if token in seen_keys:
            previous=seen_keys[token]
            if x.get('key')!=previous.get('key'):raise ValueError('conflicting identities: '+x['id'])
            previous['duplicates']=previous.get('duplicates',0)+1
            if x.get('path') and previous.get('path')!=x['path']:previous.setdefault('copies',[]).append(x['path'])
        else:
            seen_keys[token]=x
            unique.append(x)
    db['rows']=unique
    supplement(db,read(HOME/'history-results.json',{}))
    update(db,changes)
    # Recompute after overlays, including late word timings and peer-only transfers.
    db['rolls']=defaultdict(list)
    text={x.get('roll') for x in db['rows'] if x['precision']=='take'}
    for x in db['rows']:
        if x['origin'] not in ('sidecars','historical rolls') or x['precision']!='roll':continue
        rid=x['id']
        seen.add(rid)
        db['rolls'][x['shoot']].append([x['file'],rid in text or rid in db['words'],rid in db['words']])
    db['reports_without_sidecars']=sorted({x['file'] for x in db['rows'] if x['origin']=='reports'}-
                                      {x['file'] for x in db['rows'] if x['origin'] in ('sidecars','historical rolls')})
    db['size_mismatches']=[x['id'] for x in db['rows'] if x.get('availability')=='changed size']
    db['issues']=list(CFG.get('issues',[]))+db.get('history_notes',[])
    for shootname in sorted({x['shoot'] for x in cards.values()}):
        expected={k:x['file'] for k,x in cards.items() if x['shoot']==shootname}
        absent=set(expected)-{x['id'] for x in db['rows']}
        db['offloads'].append(dict(shoot=shootname,verified=len(expected),indexed=len(expected)-len(absent),pending=[expected[i] for i in expected if i not in seen],missing=sorted(absent)))
        if absent:gaps.append('missing offload IDs: '+str(sorted(absent)))
    db['master']=dict(updated=cat['updated'],ids=[x['id'] for x in clips],archive=reg.get('updated_at',''))
    db['version']=digest([db['rows'],db['words'],db['master']])[:20]
    return db

def publish(full=False):
    if not MASTER:raise RuntimeError('M2 only')
    with lock():
        files=inputs()
        states=keymap(files)
        old=read(HOME/'inputs.json',{})
        inv=read(HOME/'inventory.json',{})
        history_stat=old.get('history_stat')
        if full:
            proofs=read(HOME/'history-results.json',{})
            # In-place changes need not change a folder's timestamp. Check only the
            # paths that supplied supplemental evidence, during a bounded full check.
            history_stat=digest([(r['path'],info(Path(r['path']))) for k in ('checks','aliases','rolls','repeats','verified_files')
                                 for r in proofs.get(k,[]) if r.get('path')])
            roots=list(CFG['folders'])
            known={x[0] for x in roots}
            for root in CFG['shoot_roots']:
                base=Path(root)
                if base.is_dir():
                    for f in base.iterdir():
                        if str(f) not in known and re.search(r'(?i)\d[:/-]\d+.*shoot|shoot.*\d[:/-]\d+',f.name) and f.is_dir():
                            roots.append([str(f),'raw',1])
            inv=inventory(roots,inv)
        marker=digest([info(BASE/'sources.py'),info(BASE/'events.py'),info(CONFIG),states,history_stat,[(k,v['stat']) for k,v in inv.items()]])
        if marker!=old.get('marker') or not (HOME/'current.gz').exists() or full and CFG.get('force'):
            changes=sorted([read(p) for p in files if p.parent==HOME/'changes'],key=lambda x:x['at'])
            db=build(files,inv,changes)
            if keymap(files)!=states:raise RuntimeError('sources changed during publication, retry')
            db.update(sequence=read(HOME/'version.json',{}).get('sequence',0)+1,built=stamp())
            blob=gzip.compress(encode(db),compresslevel=1)
            install(blob)
            atomic(HOME/'source.json',db['master'])
            atomic(HOME/'inventory.json',inv)
            atomic(HOME/'inputs.json',dict(marker=marker,history_stat=history_stat))
        else:
            meta=read(HOME/'version.json')
            blob=(HOME/'current.gz').read_bytes()
            if digest(blob)!=meta['digest']:raise RuntimeError('invalid last copy')
            atomic(HOME/'checked.json',{'at':time.time(),'version':meta['version']})
        return blob

def queue(ev):
    ev=clean(ev)
    if ev['type']=='usage':ev.setdefault('uses',[])
    ev.setdefault('at',time.time_ns())
    atomic(PENDING/(digest(ev)+'.json'),ev)

def accept(events):
    for e in events:
        if e['type'] in ('offload','asset','correct','usage','sidecar'):
            atomic(HOME/'changes'/(digest(e)+'.json'),e)
        elif e['type'] not in ('sync','full'):raise ValueError('unknown event')

def sync(full=False,remote=False,incoming=None,peer_files=None):
    with lock('sync'):
        batch=sorted(PENDING.glob('*.json'))
        events=[read(p) for p in batch]+(incoming or [])
        full=full or any(e['type']=='full' for e in events)
        if MASTER:
            if peer_files is not None:
                for x in peer_files:
                    if x['origin']!='M6 intake' or x['state']!='excluded' or x['id']!=sid('F',x['path']):
                        raise ValueError('invalid peer intake')
                if peer_files!=read(HOME/'peer-files.json',[]):atomic(HOME/'peer-files.json',peer_files)
            accept(events)
            blob=publish(full)
        else:
            req=dict(events=events,full=full,digest=read(HOME/'version.json',{}).get('digest'))
            if full and CFG.get('folders'):
                inv,req['peer_files']=local_intake()
            blob=ssh('m2','receive',encode(req))
            if 'peer_files' in req:atomic(HOME/'local-inventory.json',inv)
            if blob:install(blob)
            else:
                meta=read(HOME/'version.json')
                if digest((HOME/'current.gz').read_bytes())!=meta['digest']:
                    install(ssh('m2','receive',encode(dict(events=[],full=False,digest=''))))
                atomic(HOME/'checked.json',dict(at=time.time(),version=meta['version']))
        for p in batch:p.unlink(missing_ok=True)
        (HOME/'failure.json').unlink(missing_ok=True)
    if MASTER and not remote and CFG.get('peer'):
        try:
            if (HOME/'mirror-gap.json').exists() or read(HOME/'sent.json',{}).get('digest')!=digest(blob):
                ssh('m6','mirror',blob)
                atomic(HOME/'sent.json',{'digest':digest(blob)})
            else:ssh('m6','confirm',digest(blob).encode())
            (HOME/'mirror-gap.json').unlink(missing_ok=True)
        except Exception as e:
            atomic(HOME/'mirror-gap.json',dict(at=stamp(),error=str(e)))
    return blob

def main():
    cmd=sys.argv[1]
    if cmd in ('mirror','confirm'):
        if MASTER:raise RuntimeError('cannot mirror over master')
        b=sys.stdin.buffer.read()
        if cmd=='mirror':install(b)
        else:
            with lock('install'):
                if digest((HOME/'current.gz').read_bytes())!=b.decode():raise RuntimeError('mirror changed')
                atomic(HOME/'checked.json',{'at':time.time(),'version':read(HOME/'version.json')['version']})
        return
    if cmd=='receive':
        if not MASTER:raise RuntimeError('wrong authority')
        req=json.load(sys.stdin)
        blob=sync(req['full'],True,req['events'],req.get('peer_files'))
        if digest(blob)!=req.get('digest'):sys.stdout.buffer.write(blob)
        return
    if cmd=='event':queue(json.load(sys.stdin))
    elif cmd=='asset':
        p=Path(sys.argv[2]).resolve()
        x=file_row(p,sys.argv[3],'events')
        x.update(state='excluded',reason='new file awaiting review')
        queue(dict(type='asset',data=x))
    elif cmd not in ('sync','full'):raise ValueError(cmd)
    sync(cmd=='full')
    print(json.dumps(dict(version=read(HOME/'version.json')['version'],mirror=read(HOME/'mirror-gap.json',{}))))
if __name__=='__main__':
    try:main()
    except Exception as e:
        atomic(HOME/'failure.json',dict(at=stamp(),error=str(e)))
        traceback.print_exc()
        sys.exit(2)

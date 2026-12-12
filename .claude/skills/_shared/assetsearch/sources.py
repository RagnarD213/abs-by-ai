"""Adapters for private text records. No probing, hashing media, or network clients."""
from library import *
from collections import defaultdict

def val(x):
    return x.get('value',x) if isinstance(x,dict) else x
def join(*args):
    return ' '.join(str(val(x)) for x in args if x)
def fields(d,keys):
    return {k:d[k] for k in keys.split() if d.get(k) is not None}
def shoot(s):
    m=re.search(r'(?<!\d)(\d{1,2})[:-](\d{1,2})(?!\d)',str(s))
    if re.match('20[0-9]{2}-[01][0-9]-',str(s)):return s[:10]
    if 'welcome' in str(s).lower():return 'Welcome'
    if m and 0<int(m[1])<=12 and 0<int(m[2])<=31:return '2026-%02d-%02d'%(int(m[1]),int(m[2]))
    return str(s or 'unknown')
def veto(d):
    return bool(d.get('excluded_from_B_roll') or d.get('rejected') or d.get('unusable') or d.get('excluded') or
                d.get('usable') is False or d.get('reviewed') is False or d.get('confirmed') is False or
                re.search(r'reject|unusable|unreviewed|pending|not approved|failed|discarded|exclud|quarantin',join(d.get('status'),d.get('review_status')),re.I))
def scope(s):
    if re.search(r'joint.?vigor|srm[-_/ ]jv|goldenroots',s,re.I):return 'client-jv'
    if re.search(r'/srm[-/ ]|/clients/|social response marketing',s,re.I):return 'restricted'
    return 'business'
def row(i,name,kind,origin,precision,path='',**kw):
    return clean(dict({'id':i,'name':str(name or i),'kind':kind,'origin':origin,'precision':precision,'path':str(path),
        'file':Path(str(path)).name,'scope':scope(str(path)),'state':'pending','availability':'unverified'},**kw))
def catalog(d,checks,filing):
    rows=[]
    for c in d['clips']:
        i=c['id']
        s=c.get('source') or {}
        if not isinstance(s,dict):s={}
        ch=c.get('checks') or {}
        if not isinstance(ch,dict):ch={}
        text=join(c.get('description'),c.get('notes'))
        notes=join(c.get('identity_note'),c.get('notes'),c.get('exclusion_notes'),c.get('exclusions'),ch.get('excluded'),ch.get('review_limit'))
        pending=re.search(r'awaiting (?:dan|review)|review pending|unreviewed|not yet (?:confirmed )?approved|not approved as final|candidate only|downloaded as a candidate|do not use until|not conclusive|rejected for stomach obstruction|never use in any video',text,re.I)
        path=Path(d['library_root'])/c['library_path']
        reason=c.get('quality_exclusion') or (pending[0] if pending else None)
        if veto(c) or c['status'] not in ('used-final','usable-unused') or '_Quality rejected' in str(path):reason=reason or c['status']
        m=re.search(r'source ([\w.-]+) ([\d.]+)-([\d.]+) s \(([^)]+)',notes)
        if m and not s:
            s={'file':m[1],'in':float(m[2]),'out':float(m[3])}
        provider=re.search(r'(storyblocks[- ]sbv|pexels|pixabay)[^0-9]{0,15}(\d{4,})',join(c.get('slug'),text,c.get('legacy_name'),c.get('source_path'),c.get('tags')),re.I)
        provider=(('SBV' if 'sbv' in provider[1].lower() else provider[1].title())+'-'+provider[2]) if provider else ('Pexels' if 'pexels' in str(c).lower() else '')
        kind='export' if re.search(r'/realdemos/out/|/edited (?:ads|longform)',str(c.get('source_path')),re.I) else c['kind']
        name=c.get('exercise') if c.get('identity_note') else join(c.get('exercise'),c.get('description'))
        tags=join(c.get('aliases'),c.get('people'),s.get('file'),*[c.get(k) for k in ['equipment','angle','category','intended_use','model']])
        if not c.get('identity_note'):tags+= ' '+join(c.get('tags'),c.get('slug'))
        r=row(i,name,kind,'catalog','clip',path,state='excluded' if reason else 'ready',reason=reason,notes=notes,
            scope=scope(join(c.get('source_path'),notes,c.get('used_in'),s)),provider=provider,source=s,shoot=shoot(c.get('shoot') or (m[4] if m else None)),
            copies=c.get('alt_paths',[]),prior=c.get('source_path'),size=c.get('size_bytes'),key=c.get('content_key'),
            tags=tags,start=s.get('in'),end=s.get('out'),frames=ch.get('source_frames'),uses=c.get('used_in'),
            shape={'9x16':'portrait','16x9':'landscape','1x1':'square'}.get(c.get('aspect')),
            format=join(c.get('aspect'),c.get('codec'),c.get('fps'),str(c.get('width'))+'x'+str(c.get('height'))),
            preview='Media/clip-library/contact/'+i+'.jpg',history=c.get('description') if c.get('identity_note') else None,corrected=bool(c.get('identity_note')),
            **fields(c,'approval intended_use favorite added duration exercise grade usable_action drive_id status approved_demo_source_shots'))
        low=re.search(r'from clip ([0-9.]+) s or later',notes)
        if low:r['range']=[float(low[1]),c['duration']]
        if c.get('usable_action') and not low:
            span=c['usable_action']
            if isinstance(span,dict) and all(isinstance(span.get(k),(int,float)) for k in ('preferred_in','preferred_out')):
                r['range']=[max(0,span['preferred_in']),min(span['preferred_out'],c['duration'])]
        if r['state']=='ready':
            if not path.is_file() or path.stat().st_size!=c.get('size_bytes'):
                r.update(precheck_state=r['state'],availability='changed size' if path.is_file() else 'missing',state='excluded',reason='file changed, needs verification' if path.is_file() else 'missing file')
            else:r['availability']='present'
        if kind=='export':r.update(state='excluded',reason='finished reference only')
        if provider.startswith('SBV-'):
            pid=provider[4:]
            check=checks.get(pid,{})
            receipt=filing.get(pid,{})
            matches=check.get('sha256','NA') in notes and check.get('size')==c.get('size_bytes')==receipt.get('providerBytes')
            r['receipt']=dict(check=check,matched=matches,cue=receipt.get('cue'))
            r['state']='excluded'
            r['reason']='Restricted to recorded project. Confirm intended use: '+str(receipt.get('cue'))
            r['availability']='receipt + size' if matches and path.is_file() and path.stat().st_size==c['size_bytes'] else ('present' if path.is_file() else 'missing')
        rows.append(r)
    return rows

def archive(d):
    rows=[]
    for a in d['archive_sources']:
        key=a.get('sha256') or a.get('source_key') or a.get('source_path')
        path=a.get('archive_path') or a.get('source_path','')
        r=row(a.get('source_id') or sid('G',key),Path(a.get('source_path') or path).stem,'ai','archive','original',path,
            state='excluded',reason=a.get('disposition') or 'Archive only, no approval',tags=join(a.get('job'),a.get('shot'),a.get('model'),a.get('usable_ids')),
            scope=scope(join(a.get('job'),a.get('paths'),a.get('source_path'),path)),key=key,
            **fields(a,'source_path paths usable_ids model job shot collected_at generated_at review sha256 drive_id'))
        rows.append(r)
    return rows

def manifest(d):
    rows=[]
    for fn,c in d['clips'].items():
        if c['status'] not in ('ok','extreme_pending') or not c.get('verified') or not c.get('card_hash'):continue
        paths=list(filter(None,[c.get('extreme'),c.get('seagate')]))
        r=row(sid('R',c['card_hash']),fn,'raw','offload','roll',paths[0],file=fn,shoot=shoot(d['shoot']),copies=paths[1:],
            size=c['size'],key=c['card_hash'],availability='verified',verified=c['verified'],status=c['status'],
            state='excluded' if c.get('stray') else 'pending',reason='stray' if c.get('stray') else 'pending enrichment')
        rows.append(r)
    return rows

def roll(d,ws,link=None):
    ident=d['identity']
    path=ident['current_path']
    file=ident['file_name']
    p=val(d.get('picture') or {})
    key=ident.get('content_key') or path
    rid=link['id'] if link else sid('R',key)
    kind='export' if re.search(r'edited[ _-]+(ads|long[ -]?form)|claude edited|/exports?/',path,re.I) else 'raw'
    blocked=veto(d) or veto(ident) or re.search('04 ai-generated|ai[ _-]?clips|/aigen/|07 ai generation|_quality rejected|/08 sixpackabs',path,re.I)
    desc=val(d.get('description') or {})
    name=val(desc.get('summary')) if isinstance(desc,dict) else desc
    base=row(rid,name or file,kind,'sidecars','roll',path,file=file,shoot=shoot(ident.get('shoot')),
        key=key,size=ident.get('size_bytes'),duration=ident.get('duration'),shape='portrait' if p.get('portrait') else 'landscape' if p.get('portrait') is False else None,
        format=join(p.get('decoded_resolution'),p.get('codec'),p.get('fps'),p.get('rotation_degrees')),grade=d.get('grade'),
        state='excluded' if blocked else 'pending',reason='source restricted or generated original' if blocked else 'verify raw range',
        uses=d.get('used_in'),preview=(d.get('contact_sheet') or {}).get('drive_path'),date=d.get('generated_at'))
    if link:
        base.update({k:v for k,v in link.items() if k in ('availability','verified','status','copies')})
        base['card_hash']=link['key']
        base['path']=link['path']
        if link['state']=='excluded':base.update(state='excluded',reason=link['reason'])
    rows=[base]
    review=d.get('human_review') or {}
    corrections={c['id']:c for c in val(review).get('candidates',[])}
    tx=val(d.get('transcript') or {})
    takes=tx.get('segments') or val(d.get('takes')) or ([tx] if tx.get('text') else [])
    for typ,items in [('shot',val(d.get('shots')) or []),('take',takes)]:
        for n,a in enumerate(items):
            c=corrections.get(a.get('candidate_id'),{})
            h=c.get('human_locked') or {}
            fixed=val(h.get('exercise')) or (c.get('exercise') if c.get('confirmed') and review.get('locked') else '')
            title=val(a.get('text')) if typ=='take' else fixed or join(a.get('action'),a.get('description'))
            if not title or (typ=='take' and not any(ch.isalnum() for ch in str(title))):continue
            begin,end=a.get('start',a.get('in')),a.get('end',a.get('out'))
            r=dict(base,id=sid('T' if typ=='take' else 'S',rid,begin,end,a.get('candidate_id') or a.get('take',n)),roll=rid,
                name=title,precision=typ,start=begin,end=end,
                tags=join(a.get('speaker'),a.get('take')) if typ=='take' else join(a.get('setting'),a.get('shirt'),a.get('outfit'),a.get('framing'),a.get('angle'),h.get('equipment') or a.get('equipment'),a.get('props'),a.get('other_people')),
                notes=join(a.get('notes'),a.get('reason'),a.get('trim_state'),c.get('note'),a.get('exclusion_notes'),a.get('exclusions')),
                **fields(a,'candidate_id speaker take intended_use favorite retake_of'))
            if c:r['correction']=c
            if veto(a) or veto(c):r.update(state='excluded',reason=join(a.get('reason'),a.get('status'),c.get('note')) or 'excluded interval')
            rows.append(clean(r))
    text,times=[],[]
    for w in ws:
        if not isinstance(w,dict):continue
        for t in words(w.get('word') or w.get('text') or ''):
            text.append(t)
            times.append([w.get('start'),w.get('end')])
    track=dict(text=' '.join(text),times=times,scope=base['scope'],base=base,blocked=base['state']=='excluded')
    return rows,track,[file,any(x['precision']=='take' for x in rows) or bool(times),bool(times)]

def reports(records,cuts):
    for t in records:
        yield row(sid('P',t['report'],t['file'],t.get('start'),t.get('end'),t.get('desc')),t.get('desc'),'report','reports','report',
            str(Path(t.get('folder',''))/t['file']),tags=join(t.get('shirt'),t.get('setting')),shape=t.get('orientation'),
            notes=join(t.get('report'),t.get('note')),**fields(t,'shoot start end duration'))
    for x in cuts['moments']:
        yield row(sid('L',x['source'],x['in'],x['out']),x['description'],'raw','cuts','cut',x['source'],shoot=shoot(x['shoot']),
            start=x['in'],end=x['out'],tags=join(x.get('angle'),x.get('tags')),notes=join(x.get('why'),x.get('notes')),
            state='excluded' if veto(x) else 'pending',reason='cut list only')

def supplement(db,history):
    """Fold in offline verification without rewriting an original, approval or newer transcript."""
    if not history:return
    rows=db['rows']
    byid={r['id']:r for r in rows}
    groups=defaultdict(list)
    for r in rows:
        if r.get('roll'):groups[r['roll']].append(r)
    def unchanged(v):
        try:
            st=Path(v['path']).stat()
            return st.st_mtime_ns==v['modified'] and st.st_size==v['size']
        except OSError:return False
    for v in history.get('checks',[]):
        x=byid.get(v['id'])
        if not x or x['origin']!='catalog' or x.get('key')!=v.get('expected') or v.get('path')!=x.get('path'):continue
        if not unchanged(v):continue
        x['file_check']=fields(v,'sha256 key at receipt_match match')
        replacement=v.get('replacement',{})
        if (x.get('precheck_state')=='ready' and x.get('availability')=='changed size'
                and replacement.get('sha256')==v.get('sha256') and v.get('sha256')
                and replacement.get('bytes')==v.get('size') and replacement.get('correctName')
                and replacement.get('drive_id')==x.get('drive_id') and x.get('drive_id')
                and replacement.get('modified','')[:10] in x.get('notes','') and 'regraded' in x.get('notes','')
                and replacement.get('observed') and replacement.get('matches_format')):
            x.update(earlier_identity=x['key'],earlier_size=x['size'],key=v['key'],size=v['size'],
                     availability='verified',state='ready',reason='',replacement=replacement)
            if replacement.get('context_only'):
                x.update(state='pending',intended_use='context only',reason=replacement['context_only'])
            if replacement.get('corrected_action'):
                x.update(history=x['name'],name=replacement['corrected_action'],corrected=True)
                x['tags']=join(x.get('source',{}).get('file'),replacement['observed'],x.get('intended_use'))
        elif not v['match'] or v.get('receipt_match') is False:
            x.update(state='excluded',reason='file differs from saved identity')
        elif not x.get('receipt'):
            x['availability']='verified'
    for v in history.get('verified_files',[]):
        x=byid.get(v['id'])
        if not x or x['origin']!=v['origin'] or x['scope']!=v['scope']:continue
        expected=x.get('key') if x['origin']=='sidecars' else x.get('sha256')
        if not expected or v['expected']!=expected:continue
        if v['status']!='matched':
            # Do not resurface missing cuts on the strength of a filename.
            if any(Path(p).is_file() for p in [x['path'],*x.get('copies',[])] if p) and v['status']=='unavailable':continue
            for t in [x,*groups[x['id']]]:
                t.update(state='excluded',availability='missing' if v['status']=='unavailable' else 'unverified',reason='historical check: '+v['status'])
            continue
        if v.get('actual')!=expected or not unchanged(v):continue
        for t in [x,*groups[x['id']]]:
            t['file_check']=fields(v,'at status expected')
            if v['path']!=t['path'] and v['path'] not in t.setdefault('copies',[]):t['copies'].append(v['path'])
            if t['availability']!='verified':
                t['availability']='fingerprint matched' if x['origin']=='sidecars' else 'verified'
    removed=set()
    for v in history.get('aliases',[]):
        x,a=byid.get(v['id']),byid.get(v['alias'])
        if not x or not a or a['origin']!='intake' or a['scope']!=x['scope'] or a['path']!=v['path']:continue
        if x.get('key')!=v['key'] or not unchanged(dict(v,size=x['size'])):continue
        for t in [x,*groups[x['id']]]:
            if v['path'] not in t.setdefault('copies',[]):t['copies'].append(v['path'])
        x.setdefault('aliases',[]).append(a['id'])
        x['duplicates']=x.get('duplicates',0)+1
        removed.add(a['id'])
    for v in history.get('rolls',[]):
        rid=v['id']
        x=byid.get(rid)
        if not x or x['scope']!=v['scope'] or x.get('file')!=v['file'] or x.get('size')!=v['size']:continue
        if not unchanged(v):continue
        if x['origin']=='intake' and x['kind']=='raw' and x.get('path')==v['path']:
            if x.get('reason')!='inventory only, review status unknown':continue
            x.update(precision='roll',origin='historical rolls',key=v['key'],duration=v['duration'],shape=v['shape'],
                     format=v['format'],state='pending',reason='inspect original and exact range')
        if x.get('key')!=v['key'] or x['precision']!='roll':continue
        for t in [x,*groups[rid]]:
            if v['path']!=t['path'] and v['path'] not in t.setdefault('copies',[]):t['copies'].append(v['path'])
            if t['availability']!='verified':t['availability']='fingerprint matched'
        x['speech_check']=v['result']
        if v.get('transcription'):x['transcription']=v['transcription']
        if v.get('edited') and x['origin']=='historical rolls':x['kind']='export'
        if v.get('hold'):
            for t in [x,*groups[rid]]:t.update(state='excluded',reason=v['hold'])
        if v.get('observation') and not any(t['precision']=='shot' for t in groups[rid]):
            x.update(observation=v['observation'],tags=join(x.get('tags'),v['observation']),notes=join(x.get('notes'),v['evidence']))
            if x['name'] in (x['file'],Path(x['file']).stem):x['name']=v['observation']
            # A spot check is a lead. It cannot establish a clean action interval.
            rows.append(dict(x,id=sid('V',rid,v['evidence']),roll=rid,precision='observation',name=v['observation'],
                             reason=x['reason'] if x['state']=='excluded' else 'sampled frames only, verify motion and range'))
        if rid in db['words'] or not v.get('segments'):continue
        text,times=[],[]
        for n,s in enumerate(v['segments']):
            if not 0<=s['start']<s['end']<=v['duration']+.01:continue
            w=s['words']
            if not w:continue
            for item in w:
                for token in words(item['word']):
                    text.append(token);times.append([item['start'],item['end']])
            a=dict(x,id=sid('T',rid,'local',s['start'],s['end'],n),roll=rid,precision='take',name=s['text'],
                   start=s['start'],end=s['end'],tags='local timed speech',notes='Local transcription, speaker unconfirmed. Check original audio.',
                   reason=x['reason'] if x['state']=='excluded' else 'machine transcript, verify speech and timing')
            rows.append(a)
        if times:db['words'][rid]=dict(text=' '.join(text),times=times,scope=x['scope'],base=dict(x),blocked=x['state']=='excluded')
    for v in history.get('repeats',[]):
        x,a=byid.get(v['id']),byid.get(v['alias'])
        if not x or not a or a['origin']!='intake' or x['scope']!=a['scope']:continue
        if x['origin']=='catalog' and x.get('availability')!='verified':continue
        if x.get('key')!=v['key'] or a['path']!=v['path'] or not unchanged(v):continue
        for t in rows:
            if t['id']==x['id'] or t.get('roll')==x['id']:
                if v['path'] not in t.setdefault('copies',[]):t['copies'].append(v['path'])
        x.setdefault('aliases',[]).append(a['id'])
        x['duplicates']=x.get('duplicates',0)+1
        removed.add(a['id'])
    db['rows']=[x for x in rows if x['id'] not in removed]
    db['history_notes']=history.get('notes',[])

def reconcile(rows):
    blocked=defaultdict(list)
    keys=set()
    for x in rows:
        if x['state']=='excluded' and x['origin'] in ('sidecars','catalog','cuts'):
            if x.get('key') and x['origin']=='catalog':keys.add(x['key'])
            s=x.get('source',{})
            if x.get('start') is not None:blocked[x.get('shoot'),s.get('file',x.get('file'))].append(x)
    for x in rows:
        if x.get('key') in keys and x['state']!='excluded':x.update(state='excluded',reason='same content as excluded clip')
        if x['origin'] in ('sidecars','historical rolls','cuts','reports','offload','intake','job maps'):
            for bad in blocked[x.get('shoot'),x.get('file')]:
                if bad['id']==x['id']:continue
                if x.get('start') is None or x.get('end') is None or bad.get('end') is None or (x['start']<bad['end'] and bad['start']<x['end']):
                    x.update(state='excluded',reason='overlaps '+bad['id'])
                    break
        t=join(x.get('frames'),str(x['start'])+'-'+str(x['end'])+'s' if x.get('end') is not None else '')
        x['ref']=join(x['id'],x.get('source',{}).get('file',x.get('file')),t,x.get('range'))
    return rows

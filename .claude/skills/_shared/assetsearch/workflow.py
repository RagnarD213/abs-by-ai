"""Search actual plan needs, bind selections and verify the final timeline."""
import hmac,math,secrets
from events import *

def require(ok,error):
    if not ok:raise ValueError(error)

def fresh():
    try:sync()
    except (subprocess.SubprocessError,OSError) as e:
        if MASTER:raise
        # Only a recent, complete and checksum-confirmed mirror can be used offline.
        db=current()
        require(time.time()-read(HOME/'checked.json')['at']<=900,'master offline, mirror too old')
        print('using recent private mirror: '+str(e),file=sys.stderr)
        db['offline']=True
        return db
    return current()

def safe(job):
    require(isinstance(job,str) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9_.-]{1,90}',job),'invalid job')
    return HOME/'jobs'/job

def scope_for(job):
    if job.upper().startswith('SRM-'):
        require(job.upper().startswith('SRM-JV-'),'client scope is not configured')
        return 'client-jv'
    return 'business'

def sign(body):
    return hmac.new((HOME/'key').read_bytes(),encode(body),hashlib.sha256).hexdigest()
def write_receipt(path,body):
    atomic(path,{'record':body,'signature':sign(body)})
def checked(path):
    d=read(path)
    require(hmac.compare_digest(sign(d['record']),d['signature']),'invalid library signature')
    return d['record']

def lookup(db,q,scope,audience='',mode=''):
    hit=search(db,q,scope,mode=mode,limit=24,audience=audience)
    return [fields(x,'id file name start end frames range state scope reason path availability ref intended_use kind score') for x in hit]

def intake(job,title='',route='direct',db=None):
    p=safe(job)
    if db is None:
        try:sync(full=True)
        except (OSError,subprocess.SubprocessError):pass
        db=current()
    q=title.strip() or job
    body=dict(job=job,query=q,catalog=db['version'],route=route,at=stamp(),
              results=lookup(db,q,scope_for(job)))
    write_receipt(p/'intake.json',body)
    return body

def check_plan(plan):
    require(type(plan['round']) is int and plan['round']>=0 and plan['version'] and plan['source'].strip(),'job, round, source and plan version required')
    safe(plan['job'])
    needs=plan['needs']
    require(isinstance(needs,list) and (needs or len(plan.get('no_inserts','').strip())>=12),'explain why this is a source-only edit')
    require(len({n['key'] for n in needs})==len(needs),'duplicate need key')
    for n in needs:
        require(n['key'] and len(norm(n['query']))>=3 and tokens(n['query']),'empty search')
        require(n['type'] in ('footage','photo','demo','graphic','music','sound','screen','animation','image','template','source'),'asset type required')
        require(isinstance(n['at'],(int,float)) and math.isfinite(n['at']) and n['at']>=0,'timeline position required')

def plan_search(plan,db):
    check_plan(plan)
    job=plan['job']
    scope=scope_for(job)
    p=safe(job)
    if not (p/'intake.json').exists():intake(job,plan['source'],'plan',db)
    require(checked(p/'intake.json')['job']==job,'wrong intake')
    needs=[]
    for n in plan['needs']:
        q=n['query']
        choices=lookup(db,q,scope,plan.get('audience',''),n.get('mode',''))
        if n.get('dan_direction') and n.get('pick') and not any(c['id']==n['pick'] for c in choices):
            choices=lookup(db,n['pick'],scope)+choices
        if n['type']=='demo':
            choices=[x for x in choices if x['kind'] in ('real','raw','ai','demo')]
            choices.sort(key=lambda x:x['kind'] not in ('real','raw'))
        needs.append(dict(need=n,results=choices))
    result=dict(job=job,round=plan['round'],version=plan['version'],catalog=db['version'],plan=digest(plan),
                scope=scope,source=lookup(db,plan['source'],scope),needs=needs,no_inserts=plan.get('no_inserts'),at=stamp())
    write_receipt(p/(digest(plan)+'.search.json'),result)
    return result

def matches(plan,db):
    check_plan(plan)
    r=checked(safe(plan['job'])/(digest(plan)+'.search.json'))
    require(r['job']==plan['job'] and r['round']==plan['round'] and r['plan']==digest(plan),'different job, round or plan')
    require(r['catalog']==db['version'],'catalog changed, rerun plan search')
    return r

def reason(n):
    return len(n.get('pass_reason','').strip())>=12 or len(n.get('dan_direction','').strip())>=12

def source(plan,key,db):
    r=plan_search(plan,db)
    e=next((e for e in r['needs'] if e['need']['key']==key),None)
    require(e,'unknown sourcing need')
    n=e['need']
    require(not db.get('offline') and not db['gaps'],'cannot count an incomplete search as a miss')
    require(not n.get('pick') and reason(n),'choose an existing asset or explain why none fits')
    if e['results'] and not n.get('dan_direction'):
        require(any(x.get('path') and Path(x['path']).is_file() for x in e['results']),'all potential sources offline')
    if n['type']=='demo':
        require(not any(x['kind']=='real' for x in e['results']),'real demonstration exists, inspect exact reps')
        require(n.get('pickup') and n['pickup'] in (ROOT/'Docs/PICKUPS_NEXT_STUDIO_SHOOT.txt').read_text(),'pickup list entry required')
    body=dict(job=plan['job'],plan=digest(plan),need=e,catalog=db['version'],at=stamp())
    write_receipt(safe(plan['job'])/(digest([plan,key])+'.source.json'),body)
    return body

def validate(plan,edl,db,video_hash=None):
    r=matches(plan,db)
    require(edl['job']==r['job'] and edl['round']==r['round'] and edl['plan_version']==plan['version'],'timeline mismatch')
    if video_hash:require(edl.get('video_sha256')==video_hash and re.fullmatch('[a-f0-9]{64}',video_hash),'wrong export')
    uses=edl['uses']
    require(isinstance(uses,list) and edl.get('source')==plan['source'],'wrong timeline source')
    require(len(uses)==len(set(x['key'] for x in uses)),'duplicate timeline entry')
    selected={x['key']:x for x in uses}
    byid={x['id']:x for x in db['rows']}
    for e in r['needs']:
        n=e['need']
        k=n['key']
        u=selected.pop(k,None)
        if u is None:
            require(not n.get('pick') and reason(n) and n.get('omit') is True,'missing timeline decision: '+k)
            continue
        require(u['at']==n['at'] and u['type']==n['type'],'changed timeline placement: '+k)
        if n.get('pick'):
            require(u['id']==n['pick'] and u['id'] in {x['id'] for x in e['results']},'pick was not returned for '+k)
        else:
            ticket=checked(safe(plan['job'])/(digest([plan,k])+'.source.json'))
            require(ticket['job']==r['job'] and ticket['plan']==digest(plan) and ticket['need']['need']==n,'unsearched outside asset')
            require(reason(n),'missing pass reason')
        x=byid[u['id']]
        allowed={'photo':{'photo'},'music':{'music'},'sound':{'sound'},'screen':{'screen','screenshot'},'template':{'template'},'graphic':{'template','graphic','logo','animation'},'animation':{'ai','animation','template'},'image':{'image','screenshot','graphic','photo','logo'},'footage':{'raw','real','ai','screen','stock','demo'},'demo':{'real','raw','ai','demo'},'source':{'raw','screen','real'}}
        require(x['kind'] in allowed[n['type']],'asset category mismatch: '+k)
        require(x['scope']==r['scope'] and x['state']!='excluded','excluded or wrong collection: '+k)
        require(x['precision']!='observation' and x['kind'] not in ('report','export') and x.get('path') and u['path'] in [x['path'],*x.get('copies',[])],'wrong source path: '+k)
        require(available([dict(x,path=u['path'],copies=[])])[0].get('accessible'),'unavailable source: '+k)
        require(len(u.get('inspection','').strip())>=12,'range-specific inspection required')
        if x['kind'] not in ('photo','graphic','screenshot','image','logo','template'):
            a,b=u['in'],u['out']
            lo,hi=x.get('range',[0,x.get('duration')])
            if x['precision'] in ('shot','take','cut','word'):lo,hi=x.get('start'),x.get('end')
            if n.get('pick') and x['precision']=='roll':
                returned=next(opt for opt in e['results'] if opt['id']==u['id'])
                if returned.get('start') is not None and returned.get('end') is not None:
                    lo,hi=returned['start'],returned['end']
            require(lo is not None and hi is not None and lo<=a<b<=hi,'range outside source: '+k)
            if x.get('frames'):
                require(x['frames'][0]<=u['first_frame']<=u['last_frame']<=x['frames'][1],'frame outside cleared span')
            if x.get('range') and '1.25x' in x.get('notes',''):
                require(u.get('speed')==1.25 and u.get('interpolation')=='skip' and not u.get('source_audio',True),'opener restrictions')
            if n['type']=='demo' or n.get('exercise'):
                require(x.get('intended_use')==n.get('intent','correct demonstration'),'wrong teaching intent')
                require(u['rep_in']<=a<b<=u['rep_out'] and len(u.get('motion_evidence',''))>=12,'active reps not verified')
    require(not selected,'timeline has unsearched inserts: '+str(list(selected)))
    return dict(job=r['job'],round=r['round'],catalog=r['catalog'],plan=r['plan'],timeline=digest(edl),uses=uses,
        variant=plan.get('variant','main'),audience=plan.get('audience'),video_sha256=video_hash,at=stamp())

def deliver(plan,edl,db,sha):
    require(sha,'export hash required')
    body=validate(plan,edl,db,sha)
    p=safe(body['job'])
    write_receipt(p/(sha+'.delivery.json'),dict(body=body,plan=plan,edl=edl))
    write_receipt(p/'latest.json',body)
    return body

def finalize(job,sha,db):
    p=safe(job)
    d=checked(p/(sha+'.delivery.json'))
    require(d['body']['job']==job and d['body']['video_sha256']==sha,'wrong approved edit')
    if db['version']!=d['body']['catalog']:plan_search(d['plan'],db)
    body=validate(d['plan'],d['edl'],db,sha)
    receipt=p/(sha+'.credit.json')
    if receipt.exists():return checked(receipt)
    prior=read(p/'credited.json',{})
    variant=body['variant']
    removed=[u for u in prior.get(variant,[]) if u not in body['uses']]
    prior[variant]=body['uses']
    event=dict(type='usage',removed=removed,**fields(body,'job round variant audience video_sha256 uses'))
    queue(event)
    atomic(p/'credited.json',prior)
    write_receipt(receipt,event)
    return event

def locate(path):
    p=Path(path).resolve()
    for a in [p,*list(p.parents)[:8]]:
        if (a/'ASSET_PLAN.json').is_file():return a
    raise ValueError('missing ASSET_PLAN.json at '+str(p))

def compare_decisions(edl,decision_path):
    if not decision_path:return
    raw=read(decision_path)
    for name,kinds in [('graphics',('graphic','animation','template')),('ai_inserts',('footage','image','animation','graphic')),('real_photos',('photo',)),('broll',('footage','demo','screen')),('music',('music',)),('sfx',('sound',))]:
        entries=raw.get(name) or []
        if isinstance(entries,dict):entries=[entries]
        if isinstance(entries,str):entries=[{'path':entries}]
        seen=set()
        for entry in entries:
            require(isinstance(entry,dict),'unsupported decision shape: '+name)
            beat=entry.get('beat') or [entry.get('at')]
            path=entry.get('mov') or entry.get('path')
            def same(u):
                if entry.get('asset_key') and entry['asset_key']!=u['key']:return False
                if beat[0] is not None and abs(u['at']-float(beat[0]))>.05:return False
                if path:
                    expected=(Path(decision_path).parent/path).resolve()
                    if expected not in [Path(p).resolve() for p in (u.get('path'),u.get('rendered_path')) if p]:return False
                return u['type'] in kinds and u['key'] not in seen
            match=next((u for u in edl['uses'] if same(u)),None)
            require(match,'unsearched or changed delivery decision: '+name)
            seen.add(match['key'])
    if raw.get('asset_timeline_sha256'):
        require(raw['asset_timeline_sha256']==digest(edl),'timeline no longer matches renderer')

def gate(directory,action,job='',sha='',key='',expected_round=None,decision_path=None):
    d=locate(directory)
    plan=read(d/'ASSET_PLAN.json')
    if job:require(plan['job']==job,'wrong job folder')
    if expected_round is not None:require(str(plan['round'])==str(expected_round),'wrong round')
    db=fresh()
    if action=='plan':return plan_search(plan,db)
    if action=='source':return source(plan,key,db)
    edl=read(d/'ASSET_EDL.json')
    compare_decisions(edl,decision_path)
    packet=read(d/'PRE_RENDER_CHECK.json',{})
    for entry in packet.get('risky_selections',[]):
        if not entry.get('library_id'):continue
        def corresponds(u):
            if u['id']!=entry['library_id']:return False
            for field,source_key in [('in','source_in'),('out','source_out')]:
                if source_key in entry and abs(u.get(field,-1)-entry[source_key])>.05:return False
            if entry.get('source_sha256') and u.get('source_sha256')!=entry['source_sha256']:return False
            return True
        require(any(corresponds(u) for u in edl['uses']),'timeline differs from approved preview: '+entry['library_id'])
    if action=='delivery':return deliver(plan,edl,db,sha)
    if action=='preflight':return validate(plan,edl,db,sha)
    if action=='check':return validate(plan,edl,db)
    raise ValueError('unknown gate')

if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument('action',choices=['intake','plan','source','check','delivery','finalize'])
    a.add_argument('target')
    a.add_argument('--title',default='')
    a.add_argument('--need',default='')
    a.add_argument('--sha',default='')
    args=a.parse_args()
    try:
        if args.action=='intake':result=intake(args.target,args.title)
        elif args.action=='finalize':
            result=finalize(args.target,args.sha,fresh())
            sync()
        else:result=gate(args.target,args.action,key=args.need,sha=args.sha)
        print(json.dumps(result,ensure_ascii=False))
    except Exception as e:
        print('Library blocked: '+str(e),file=sys.stderr)
        sys.exit(2)

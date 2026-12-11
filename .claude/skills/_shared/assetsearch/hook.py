"""Routes only the installed workflow. Historical rounds stay exempt during rollout."""
from workflow import *

def job_at(p):
    match=re.search(r'(?i)(?<![a-z0-9])((?:DS|SL|WV|RO|RA|AD)-\d+|SRM-JV-[A-Z0-9-]+|REALDEMOS-B\d+)(?![a-z0-9])',str(p))
    return match[1].upper() if match else ''
def exempt(job,directory=''):
    if not job:return False
    rollout=read(HOME/'rollout.json')
    if job not in rollout['prior']:return False
    if (safe(job)/'enrolled').exists():return False
    if directory:
        try:
            plan=read(locate(directory)/'ASSET_PLAN.json')
            return False
        except (OSError,ValueError):pass
    return True

def route(action,*args):
    if action in ('sync','close','offload','asset','spec','sidecar'):
        if action=='offload':queue(dict(type='offload',data=json.load(sys.stdin)))
        if action=='asset':
            path=Path(args[0])
            x=file_row(path,args[1],'events')
            x.update(state='excluded',reason='unreviewed new file')
            queue(dict(type='asset',data=x))
        if action=='spec':
            spec=json.load(sys.stdin)
            for j in spec.get('jobs',[]):
                title=join(j.get('id'),j.get('title'),j.get('roll'),j.get('rolls'),j.get('sources'))
                if not title:continue
                x=row(sid('MAP',spec.get('section'),title),title,'report','events','report',tags=spec.get('section'),notes=spec.get('report'))
                queue(dict(type='asset',data=x))
        if action=='sidecar' and not MASTER:
            p=Path(args[0])
            remote_roll=read(p)
            rs,track,stats=roll(remote_roll,read(p.with_suffix('')/'words.json',{}).get('words',[]))
            queue(dict(type='sidecar',rows=rs,track=track,stats=stats,changed=info(p)[0]))
        sync(action=='close')
        if action=='close':print('Library coverage',json.dumps(current()['offloads']))
        return
    if action in ('intake','queue','resume'):
        job=args[0]
        if not safe(job).exists() and job in read(HOME/'rollout.json')['prior']:
            atomic(safe(job)/'prior-seen',b'1')
        if (action=='intake' and len(args)>2 and args[2]=='new') or (action=='queue' and len(args)>2 and str(args[2]) not in ('0','None') and int(args[2])>read(HOME/'rollout.json').get('rounds',{}).get(job,999999)):
            atomic(safe(job)/'enrolled',b'1')
        intake(job,args[1] if len(args)>1 else '',action)
        return
    if action in ('finalize','handoff'):
        job=args[0]
        if exempt(job):return
        p=safe(job)
        latest=checked(p/'latest.json')
        require(latest['job']==job,'delivery is for another job')
        db=fresh()
        if action=='finalize':
            finalize(job,latest['video_sha256'],db)
            sync()
        else:
            d=checked(p/(latest['video_sha256']+'.delivery.json'))
            if db['version']!=latest['catalog']:plan_search(d['plan'],db)
            validate(d['plan'],d['edl'],db,latest['video_sha256'])
        return
    directory=args[0]
    packet=read(Path(directory)/'WORK_PACKET.json',{})
    job=packet.get('job') or job_at(directory) or (job_at(args[2]) if action in ('delivery','preflight') and len(args)>2 else '')
    if exempt(job,directory):return
    if not job and action in ('delivery','preflight') and len(args)>2 and Path(args[2]).stat().st_mtime<read(HOME/'rollout.json')['at']:return
    if action=='source':
        for key in args[1:]:gate(directory,action,job,key=key)
    elif action in ('delivery','preflight'):
        sha=args[1]
        body=gate(directory,action,job,sha=sha,expected_round=packet.get('revision_number'),decision_path=args[3] if len(args)>3 else None)
        if action=='preflight':return
        if len(args)>2:
            x=file_row(Path(args[2]),'export','events',scope=scope_for(body['job']))
            x.update(state='excluded',reason='draft reference only',sha256=sha,uses=body['uses'],job=body['job'],round=body['round'])
            queue(dict(type='asset',data=x))
            sync()
            plan_search(read(locate(directory)/'ASSET_PLAN.json'),current())
    elif action=='check':
        gate(directory,'check',job,expected_round=packet.get('revision_number'))
    else:raise ValueError(action)

if __name__=='__main__':
    try:route(*sys.argv[1:])
    except Exception as e:
        print(str(e),file=sys.stderr)
        sys.exit(2)

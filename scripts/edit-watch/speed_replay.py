"""Private history in, aggregate statistics out. No live registry, workers or imports of editor scripts."""
import collections,json,math,re,statistics,sys
from pathlib import Path
END=1797346800
def stats(rows):
    waits=sorted(x['waited'] for x in rows)
    return dict(n=len(rows),median=round(statistics.median(waits),2),p90=round(waits[math.ceil(.9*len(waits))-1],2),
        slowest=max(waits),short_delayed=sum(x['dur']<60 and x['waited']>120 for x in rows))
def read(root):
    raw=[json.loads(s) for s in (root/'history.jsonl').read_text().splitlines() if s.strip()]
    a=[x for x in raw if END-86400<=x['start'] and x['end']<=END]
    night=[x for x in raw if END-32400<=x['end']<END-18000]
    heavy=sorted((x for x in a if x['pool']=='heavy'),key=lambda x:x['start'])
    print(root.name,stats(heavy),'slot minutes',round(sum(x['dur'] for x in heavy)/60,2),
        'key',round(sum(x['dur'] for x in heavy if re.search('key|chroma|matte|stage1',x['label'],re.I))/60,2),
        'night completions',len(night),'allocated',round(sum(max(0,min(x['end'],END-18000)-max(x['start'],END-32400))*x['cores'] for x in raw if x.get('cores'))/14400,2),
        'light OTO',sum(x['group']=='SRM-JV-OTO1-R2' and x['pool']=='light' for x in a))
    return heavy
def graphic(root,heavy):
    g=[x for x in heavy if 'paint.py part T1 ' in x['label']]
    assert len(g)==10 and sum(int(x['label'].split()[-1])-int(x['label'].split()[-2]) for x in g)==410
    t0=g[0]['start']-g[0]['waited']
    print('T1 elapsed compute wait',round(g[-1]['end']-t0,2),*[round(sum(x[k] for x in g),2) for k in ('dur','waited')])
    c=collections.Counter()
    for line in (root/'events.log').open():
        x=json.loads(line)
        if t0<=x['t']<=g[-1]['end'] and x.get('group')=='WV-10' and x['event']=='blocked':
            c[x['reason'].split(':')[0]]+=1
    print('concurrent job-level reasons',c.most_common(6))
    return g
if __name__=='__main__':
    root=Path(sys.argv[1])
    read(root/'before')
    h=read(root/'m2')
    g=graphic(root/'m2',h)

def simulate(streams,workers,on):
    # Fixed streams of sequential requests. A next request arrives at the preceding
    # checkpoint. No artificial head start for the new policy. CPU-only, no I/O stalls.
    import tempfile
    from unittest.mock import patch
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'.claude/skills/_shared/renderq'))
    import renderq as r
    pending=[];running=[];done=[];ends={};clock=[10000.]
    def add(i):
        if not streams[i]:return
        row=dict(streams[i].pop(0),created=clock[0],seq=len(done)+len(running)+len(pending))
        row.update(measured=r.turns.estimate(row,done) if on else 0,stream=i)
        pending.append(row)
    with tempfile.TemporaryDirectory() as td,patch.object(r,'DIR',Path(td)),patch.object(r.job_priority,'urgent',return_value=False),patch.object(r.time,'time',side_effect=lambda:clock[0]):
        for i in range(len(streams)):add(i)
        while pending or running:
            while len(running)<workers and pending:
                t=r._fair_order(pending,running,'heavy')[0]
                r._record_opening(t,pending)
                pending.remove(t)
                t.update(waited=round(clock[0]-t['created'],2),start=clock[0])
                running.append(dict(info=t,pool=t['pool'],held=True,end=clock[0]+t['dur']))
            clock[0]=min(x['end'] for x in running)
            for step in running[:]:
                if step['end']<=clock[0]:
                    t=step['info'];running.remove(step);done.append(t)
                    i=t['stream'];ends[i]=round(clock[0]-10000,2)
                    add(i)
    return stats(done),ends[0],max(ends.values()),max([v for k,v in ends.items() if k]+[0])
if __name__=='__main__':
    keys=[x for x in h if 'key' in x['label'].lower() and x['dur']>90]
    for name,streams in [('solo',[g]),('keys',[g]+[[dict(x,group=j) for x in keys[:10]] for j in ('RA-37','RA-38')]),
                         ('all',[[x for x in h if x['group']==j] for j in sorted(set(x['group'] for x in h))])]:
        for slots in ([2,3] if name=='all' else [2]):
            for mode in (False,True):print(name,slots,mode,simulate([s.copy() for s in streams],slots,mode))

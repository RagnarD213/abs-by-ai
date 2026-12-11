"""Compare project rotation with the old ranking on a fixed backlog of recorded heavy steps."""
import json,sys,time,statistics,tempfile,os
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'.claude/skills/_shared/renderq'))
import renderq as rq

def replay(rows, fair):
    # Each past grant is a fixed slot opening. No predicted render times or memory.
    wait=[]; repeated=0; held=[]; pending=[]; remaining=rows.copy()
    with tempfile.TemporaryDirectory() as tmp, patch.object(rq,'DIR',Path(tmp)), \
         patch.object(rq.job_priority,'urgent',return_value=False),patch.dict(os.environ,{'GATE_FAIRNESS':str(int(fair))}):
        for event in rows:
            now=event['start']
            pending.extend(r for r in remaining if r['created']<=now)
            remaining=[r for r in remaining if r['created']>now]
            held=[s for s in held if s['end']>now]
            with patch.object(rq.time,'time',return_value=now):
                chosen=rq._rank(pending,held,'heavy')[0]
            active={rq.project(s['info']['group']) for s in held}
            if rq.project(chosen['group']) in active and any(rq.project(r['group']) not in active for r in pending):
                repeated+=1
            if fair:rq._record_opening(chosen,pending)
            pending.remove(chosen)
            wait.append(now-chosen['created'])
            held.append(dict(pool='heavy',info=dict(group=chosen['group'],start=now),held=True,end=event['end']))
    return dict(steps=len(rows),repeat_with_alternative=repeated,median_s=round(statistics.median(wait)),max_s=round(max(wait)))

def main():
    raw=[json.loads(line) for line in sys.stdin if line.strip()]
    events={(r['start'],r['group'],r['label']):r for r in raw if r['pool']=='heavy' and r['start']>=1796882400}
    rows=sorted(events.values(),key=lambda r:r['start'])
    order=sorted(rows,key=lambda r:r['start']-r['waited'])
    for i,r in enumerate(order):
        r.update(seq=i,created=r['start']-r['waited'])
    print(json.dumps(dict(original=replay(rows,False),rotation=replay(rows,True))))
if __name__=='__main__':main()

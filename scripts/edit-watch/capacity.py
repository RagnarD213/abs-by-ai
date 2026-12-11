"""Compare equal windows before and after enabling project rotation on this Mac."""
import json,statistics,time
from pathlib import Path
from watch import RQ,ROOT

def stream(name):
    try:
        with (RQ/name).open() as source:
            for line in source:
                try:yield json.loads(line)
                except ValueError:continue
    except FileNotFoundError:return

def compare(start,end):
    # Only count work completed in each window. Identify carry-in separately.
    width=end-start
    if width<=0:raise ValueError('No elapsed scheduling window')
    phases=[{},{}];pressure=[set(),set()]
    for r in stream('history.jsonl'):
        t=r.get('end',0)
        if start-width<=t<end:
            phases[int(t>=start)][r['start'],r['group'],r['label']]=r
    for r in stream('events.log'):
        t=r.get('t',0)
        if start-width<=t<end and r.get('event')=='blocked' and 'memory:' in r.get('reason',''):
            phase=int(t>=start)
            pressure[phase].add(int((t-start+width*(1-phase))//60))
    results={'window_minutes':round(width/60,1)}
    for i,name in enumerate(('before','after')):
        rows=list(phases[i].values())
        waits=[r['waited'] for r in rows]
        results[name]=dict(completed=len(rows),steps_per_hour=round(len(rows)*3600/width,1),
            heavy_steps=sum(r['pool']=='heavy' for r in rows),
            started_before_window=sum(r['start']<start+width*(i-1) for r in rows),
            memory_blocked_minutes=len(pressure[i]),median_wait_seconds=round(statistics.median(waits),1) if waits else None,
            longest_wait_seconds=max(waits,default=None))
    return results

if __name__=='__main__':
    print(json.dumps(compare((ROOT/'fairness.enabled').stat().st_mtime,time.time()),indent=1))

"""A scheduling hint only. Never grants a slot or changes lane, cost, cap or loan eligibility."""
import json
import re

def signature(row):
    text=row.get('label','')
    # Absolute end, not source duration. Longer pieces do not inherit a short timing.
    m=re.fullmatch(r'(.{1,144}\bpart(?: [\w.-]+)?) (\d+) (\d+)',text)
    if m and int(m[3])>int(m[2]):
        return m[1],int(m[3])-int(m[2])
    return (text,1) if text and len(text)<198 else ('',0)

def estimate(row,history):
    name,size=signature(row)
    if not size:return 0
    seen=[]
    for prev in reversed(history):
        if prev.get('group')!=row['group'] or prev.get('pool')!=row['pool']:continue
        other,n=signature(prev)
        if name!=other or n<size:continue
        if not 0<prev.get('dur',0)<=35 or not 0<prev.get('peak_mb',0)<=2048 or prev.get('unit_overrun') or prev.get('failed'):
            return 0
        seen.append(prev['dur'])
        if len(seen)==2:return round(max(seen),2)
    return 0

def recent(path,row):
    try:
        with path.open('rb') as f:
            f.seek(max(0,f.seek(0,2)-131072))
            lines=f.readlines()[1:]
        return estimate(row,[json.loads(s) for s in lines if s.endswith(b'\n')])
    except (OSError,ValueError,TypeError,KeyError,AttributeError):
        return 0

def prefer(t,turn,now):
    # One normal opening after at most three short grants under contention.
    # Starvation, explicit returns and project skip debts are handled first.
    if turn.get('n',0)>=3 or not 0<t.get('measured',0)<=35:return 1
    return 0 if now-t.get('created',now)<600 else 1

def advance(t,turn):
    return {'n':turn.get('n',0)+1 if t.get('measured') and turn.get('n',0)<3 else 0}

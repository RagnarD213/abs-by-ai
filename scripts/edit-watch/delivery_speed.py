"""Read-only weekly counts. Keep private paths, links, decisions and titles out of the output."""
import json, math, statistics, sys, time
from pathlib import Path

ROOT = Path.home() / '.absbyai-edit-watch'
CATEGORIES = {'Short-form ads':'ads','Dedicated shorts':'content','Organic long-form':'content',
              'Website VSLs':'website','Client videos':'client'}
STEPS = ('human','review','rework','generation','compute','queue','unclassified')

def timing(start, end, intervals):
    """Each second belongs to one activity. Priority in STEPS resolves overlaps."""
    changes = [(start,0,'unclassified'),(end,0,'unclassified')]
    for kind, a, b in intervals:
        if kind not in STEPS or not start <= a < b <= end:
            raise ValueError('invalid interval')
        changes += [(a,1,kind),(b,-1,kind)]
    totals = dict.fromkeys(STEPS,0)
    running = dict.fromkeys(STEPS,0)
    running['unclassified'] = 1
    last = start
    for stamp,delta,kind in sorted(changes):
        totals[next(k for k in STEPS if running[k])] += stamp-last
        running[kind] += delta
        last = stamp
    return totals

def summary(values):
    a = sorted(values)
    if not a:return None
    return dict(n=len(a),median=round(statistics.median(a),2),p90=round(a[math.ceil(len(a)*.9)-1],2),maximum=round(a[-1],2))

def report(records,catalog,end,details):
    week = end-7*86400
    links = {}
    for key,r in records.items():
        if not (r.get('link') and week <= (r.get('posted') or 0) < end):continue
        j = r['job']
        group = CATEGORIES.get(catalog.get(j,{}).get('group'),'client' if j.startswith('SRM-') else 'unknown')
        identity = j,r['link'],r.get('review')
        links.setdefault(identity,(key,r,group))
    result = {}
    for group in sorted({g for k,r,g in links.values()}):
        dur=[]; handoff=[]; normalized={}; decisions=[]; quality=[]; counted=0; checked=0
        for key,r,g in links.values():
            if g!=group:continue
            counted+=1
            d=details.get(key,{})
            if d and (d.get('job')!=r['job'] or d.get('posted')!=r['posted']):raise ValueError('stale observation')
            if d.get('approved') in (True,False):decisions.append(d['approved'])
            if d.get('first_pass') in (True,False):quality.append(d['first_pass'])
            if d.get('checked') is True:checked+=1
            start=r.get('started') or 0
            if not 0<start<(r.get('review') or 0)<=r['posted']:continue
            dur.append((r['posted']-start)/60)
            handoff.append(r['posted']-r['review'])
            if d.get('checked') is not True or not d.get('visible_seconds') or not d.get('revision_size'):continue
            secs=timing(start,r['posted'],d.get('intervals',[]))
            if secs['unclassified'] or d['visible_seconds']<=0:continue
            bucket=normalized.setdefault(d['revision_size'],{})
            for name,t in secs.items():
                bucket.setdefault(name,[]).append(t/d['visible_seconds'])
        result[group]=dict(posted=counted,checked=checked,decisions=len(decisions),approved=sum(decisions),
            first_pass=sum(quality),quality_observations=len(quality),elapsed_minutes=summary(dur),
            posting_delay_seconds=summary(handoff),minutes_per_visible_minute={
                size:{k:summary(v) for k,v in items.items()} for size,items in normalized.items()})
    return result

if __name__=='__main__':
    path=ROOT/'delivery-observations.json'
    records=json.loads((ROOT/'records.json').read_text())
    catalog=json.loads((Path(__file__).resolve().parents[2]/'Handoffs/video-editing/jobs.json').read_text())
    result=report(records,{x['id']:x for x in catalog['jobs']},float(sys.argv[1]) if len(sys.argv)>1 else time.time(),
                  json.loads(path.read_text()) if path.is_file() else {})
    print(json.dumps(result,indent=2))

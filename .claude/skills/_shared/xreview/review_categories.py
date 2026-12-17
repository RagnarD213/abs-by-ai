"""Versioned job metadata for both interactive and installed queue reviews."""
from pathlib import Path
import json
import os
import re

# 00-MASTER section 1A, 11/13 and 12/08 shoot reports and original AD
# category headers. The queue's generic RA group includes BOTH formats.
def ids(prefix, first, last):
    return {f'{prefix}-{i:02d}' for i in range(first, last+1)}

CATEGORIES = {
    'vsl': {'WV-01','WV-01B','WV-02','WV-03','WV-08','SRM-JV-R5'},
    'upsell': ids('WV',4,7) | ids('WV',9,12) | {'SRM-JV-OTO1','SRM-JV-OTO1-R2'},
    'long-ad': ids('RA',17,27) | ids('RA',36,42) | ids('RA',55,57),
    'short-ad': ids('RA',1,16) | ids('RA',28,35) | ids('RA',43,54) | {'AS-13'},
    'content': ids('RO',1,44) | ids('DS',1,109) | ids('SL',1,39) | {'RO-20B','RO-20C','DS-44B'},
}
DEFAULT = {'vsl':'fable','upsell':'fable','long-ad':'fable','short-ad':'opus','content':'opus'}
GROUPS = {'Dedicated shorts':'content','Organic long-form':'content','Shorts from long-forms':'content',
          'Shorts from long-form':'content','Long-form ads':'long-ad','VSLs':'vsl','Upsells':'upsell'}
# Only reviewed, authenticated decisions go in this source-controlled ledger.
# Key by exact job. Record model and verified owner message ID, plus round
# and/or sha256 for scoped requests. No flags, prompts or agent-written overrides.
OVERRIDES = {}

def identity(job, source):
    key = job.split()[0].upper() if job.split() else ''
    if source:
        root = next((p.name.upper() for p in Path(source).resolve().parents if p.parent.name=='_edit_work'),None)
        if root:
            if key != root and re.fullmatch(r'[A-Z]+-\d+[A-Z]?|SRM-.+',key):
                return ''
            return root
    return key

def category(key):
    if not key:
        return None
    found = {name for name, keys in CATEGORIES.items() if key in keys}
    root = Path(os.environ.get('EDIT_QUEUE_PROJECT_ROOT',Path(__file__).resolve().parents[4]))
    book = root/'Handoffs/video-editing/jobs.json'
    if book.exists():
        rows = [r for r in json.loads(book.read_text())['jobs'] if r['id']==key]
        if len(rows)>1:
            return None
        if rows:
            row=rows[0]
            if 'review_category' in row:
                found.add(row['review_category'])
            if row.get('group') in GROUPS:
                found.add(GROUPS[row['group']])
    return next(iter(found)) if len(found)==1 and found<=DEFAULT.keys() else None

def decision(key, number, digest):
    group=category(key)
    record=OVERRIDES.get(key)
    result=dict(id=key,category=group,model=DEFAULT.get(group),override=None)
    if record is not None and record.get('round',number)==number and record.get('sha256',digest)==digest:
        if (not key or record.get('model') not in ('fable','opus') or
                not re.fullmatch(r'Sentinel_[0-9a-f]{32}',record.get('owner_message',''))):
            raise ValueError('Unverified reviewer exception')
        result.update(model=record['model'],override=record['owner_message'])
    return result

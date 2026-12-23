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
    'vsl': {'WV-01','WV-01B','WV-02','WV-03','WV-08','SRM-JV-R5','SRM-JV-VERT'},
    'upsell': ids('WV',4,7) | ids('WV',9,12) | {'SRM-JV-OTO1','SRM-JV-OTO1-R2'},
    'long-ad': ids('RA',17,27) | ids('RA',36,42) | ids('RA',55,57),
    'short-ad': ids('RA',1,16) | ids('RA',28,35) | ids('RA',43,54) | {'AS-13'},
    'content': ids('RO',1,44) | ids('DS',1,109) | ids('SL',1,39) | {'RO-20B','RO-20C','DS-44B'},
}
DEC17 = {'vsl':'fable','upsell':'fable','long-ad':'fable','short-ad':'fable','content':'opus'}
# Fable permissions were revoked. Keep only the already assigned playback
# reviewers. Do not substitute Opus. DEC17 is for historical receipts only.
DEFAULT = {key:('playback' if model=='fable' else model) for key,model in DEC17.items()}
GROUPS = {'Dedicated shorts':'content','Organic long-form':'content','Shorts from long-forms':'content',
          'Shorts from long-form':'content','Long-form ads':'long-ad','VSLs':'vsl','Upsells':'upsell'}
# Only reviewed, authenticated decisions go in this source-controlled ledger.
# Key by exact job. Record model and verified owner message ID, plus round
# and/or sha256 for scoped requests. No flags, prompts or agent-written overrides.
# SHA256 of the authenticated user message, restricted to its own round.
# The RA-37 round 6 instruction explicitly executes the handoff containing
# "No Fable for this job" (handoff SHA256 94c93b3dd089c89ca7125a1ebc172ad18a84e1dd93a42444b6c66bed4e8f9e22).
SCOPES = {
    ('WV-08',12): ('opus','3210e5e3bb3e85c901fae1598b00bb2dcd2184ddb295fa58cb8a1158b763d5e1'),
    ('SRM-JV-OTO1-R2',6): ('opus','70dcdfe347f03883b68f6c0bcb41646a81886963f21eb2e0bc43df48f37cc6f9'),
    ('RA-37',6): ('opus','97ba044fedfd58ae5b7848b9af3f2ff970d32de10266ab9c936592ff646707aa'),
    ('WV-12',4): ('viewers','9ce1cefebebedb13dfc9576bdcf251b650a96969ed2deff2b8d8c5f6e5d2232e'),
    ('WV-12',5): ('viewers','2559f91e0fae2953c6149203fb6726a3330eddbfc9069e259ddee573b3c85c1b'),
}
# The existing private destination restriction is separate from a model request.
PRIVATE_HANDOFF = '806eb7be7ad2e7ace18b2f44307a4d30a316b76b156b7de7c486370248f1a047'
OVERRIDES = {}

def scoped_viewers(stamp,number):
    # Accept the existing locked per-job launchers without trusting a generic hold.
    if not (stamp.get('paused') is True and stamp.get('provider') is None and
            stamp.get('editor')=='astra' and stamp.get('tier')=='critical' and
            stamp.get('approved')==['neon','astra'] and stamp.get('authorization') is None):
        return False
    if stamp['job']=='WV-12 WV-12' and number==5:
        return stamp.get('owner_restriction')==dict(job='WV-12',round=5,
            thread='01a28596-aef1-71e0-8952-d39897073747',instruction='Use Astra and Neon reviews only.',claude_hold=True)
    return (stamp['job']=='WV-11 WV-11' and number==7 and stamp.get('job_privacy_hold') is True
            and stamp.get('handoff_sha256')==PRIVATE_HANDOFF
            and stamp.get('restriction')=='No setup, other upload, publication or scheduling.')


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

def decision(key, number, digest, *, historical=False):
    group=category(key)
    record=OVERRIDES.get(key)
    result=dict(id=key,category=group,model=(DEC17 if historical else DEFAULT).get(group),override=None)
    if (key,number) in SCOPES:
        model,proof=SCOPES[key,number]
        result.update(model=model,override=proof)
    if record is not None and record.get('round',number)==number and record.get('sha256',digest)==digest:
        if (not key or record.get('model') not in ('fable','opus') or
                not re.fullmatch(r'Sentinel_[0-9a-f]{32}',record.get('owner_message',''))):
            raise ValueError('Unverified reviewer exception')
        result.update(model=record['model'],override=record['owner_message'])
    # A stale Fable exception must never reopen access, even on content.
    if not historical and result['model']=='fable':
        result.update(model=DEFAULT.get(group),override=None)
    return result

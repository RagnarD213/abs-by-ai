"""Whole-edit loans. All mutations, including render admission, hold registry.lock.
Only the owner of an already registered round can post or resolve an attempt.
No launcher, review clearance, delivery or notification lives here.
"""
import hashlib
import os
from pathlib import Path
import re
import time
import uuid

INTERNAL = ('review', 'returning', 'paused', 'checked')
VERSION = 6
CLAIM = 90
IDLE = 900


def switch(ec):
    if ec.DIR == Path('/tmp/absbyai-editcap'):
        return Path.home()/'.absbyai-edit-watch/review-sharing.enabled'
    return ec.DIR/'review-sharing.enabled'


def owner(ec):
    ai, session = ec._who()
    identity = os.getenv('EDIT_BATCH_TOKEN') or os.getenv('EDIT_OWNER') or session
    return hashlib.sha256(identity.encode()).hexdigest() if identity else ''


def touched(e):
    return bool(e.get('share') or e.get('loan') or e['state'] in INTERNAL)


def clean(e):
    for key in ('share', 'loan', 'paused_at', 'stop_for', 'first_work', 'borrowed_at', 'claim_by'):
        e.pop(key, None)


def held(e, activity):
    return activity.get('production', activity.get('running', activity.get('live', 0)))


def seated(e):
    return bool(e) and e.get('state') in ('active', 'promoted')


def busy(e, activity):
    # A step that is only queued never earns a slot for an edit without one (2026-12-23).
    if not seated(e):
        return held(e, activity)
    if e.get('protocol') == VERSION or touched(e):
        return held(e, activity)
    return activity.get('live', 0)


def legacy(ec, reg, rq):
    return any(a.get('old') or a.get('unknown') for a in rq.values()) or any(
        e['state']=='waiting' and e.get('waiter_pid') and e.get('waiter_scheduler_version',0)<VERSION
        and ec._alive(e['waiter_pid']) for e in reg['edits'].values())


def unlink(ec, reg, b, now):
    lender = b.pop('loan', None)
    b.pop('stop_for', None)
    b.pop('claim_by', None)
    if lender:
        ec._note(reg, now, b['job'], 'loan ended', lender=lender,
                 seconds=round(now-b.pop('borrowed_at', now), 2))


def reconcile(ec, reg, now, rq, reservation):
    edits = reg['edits']
    enabled = switch(ec).is_file()
    unsafe = legacy(ec, reg, rq)
    for j,e in edits.items():
        a = rq.get(j,{})
        if e['state'] in ('with-dan','stalled'):
            clean(e)
            continue
        s = e.get('share')
        if s and s['phase']=='review':
            if now > s['deadline'] or not ec._alive(s['pid']) or (
                    s.get('birth') and ec.job_priority.pid_identity(s['pid']) != s['birth']):
                s.update(phase='incomplete', models=[])
                ec._note(reg, now, j, 'review interrupted')
        if s and s.get('phase') in ('review','feedback','incomplete','checked') and e['state']=='active':
            if not held(e,a) and not unsafe:
                e.update(state='checked' if s['phase']=='checked' else 'review', since=now)
                ec._note(reg,now,j,'released for review')
        if e['state']=='returning' and now-e.get('request_live',now)>CLAIM:
            s.update(phase='feedback')
            e.update(state='review',since=now)
            ec._note(reg,now,j,'return expired')
        if e['state']=='active' and e.get('claim_by') and now>e['claim_by'] and not held(e,a) and not a.get('pending'):
            if s and s['phase']=='resumed':
                s.update(phase='feedback')
                e.update(state='review',since=now)
            else:
                e.update(state='stalled',since=now,reason='unclaimed temporary slot')
            e.pop('claim_by',None)
            ec._note(reg,now,j,'slot unclaimed')
        elif e['state']=='active' and e.get('claim_by') and held(e,a):
            e.pop('claim_by',None)                  # it started: ordinary lease from here
        if e['state'] in INTERNAL and now-e.get('last_seen',e['since'])>ec.LEASE_S and not held(e,a) and not a.get('pending'):
            e.update(state='stalled',since=now,reason='owner lease expired')
            clean(e)
        if e.get('loan') and not held(e,a) and not a.get('pending') and now-e.get('last_seen',now)>IDLE:
            e.update(state='stalled',since=now,reason='temporary slot lease expired')
        if e.get('loan') and e['state']!='active':
            unlink(ec,reg,e,now)
    # Recompute the one-to-one matching, keeping existing pairs when possible.
    # A borrower entering review can never lend the same capacity a second time.
    sources = [e for e in edits.values() if e['state'] in ('review','returning')]
    sources.sort(key=lambda e:(e['since'],e['job']))
    loans = {}
    for b in edits.values():
        if b.get('loan'):
            j=b['loan']
            if not enabled or edits.get(j) not in sources or j in loans:
                unlink(ec,reg,b,now)
            else:
                loans[j]=b
                b.pop('stop_for',None)
    free = ec.CAP - len(ec.occupancy(reg,rq))
    def allowed(e):
        return not reservation or reservation['job']==e['job']
    def rank(e):
        return (not (e.get('priority') or ec.job_priority.urgent(e['job'])),
                e.get('share',{}).get('requested',e['since']), e['job'])
    for e in sorted((e for e in sources if e['state']=='returning' and allowed(e)),key=rank):
        j=e['job']
        b=loans.get(j)
        if free<=0 and not b:
            # Another lender may have used a spare opening or gone away.
            b=next((x for x in loans.values() if not x.get('stop_for') and
                    edits[x['loan']]['state']=='review'),None)
        if free<=0 and b:
            if b.get('priority') or ec.job_priority.urgent(b['job']):
                continue
            if held(b,rq.get(b['job'],{})):
                b['stop_for']=j
                continue
            unlink(ec,reg,b,now)
            b.update(state='paused',since=now,paused_at=now,reason='waiting to resume at saved boundary')
            ec._note(reg,now,b['job'],'paused',returned_to=j)
            free+=1
        if free>0:
            if b and b.get('loan')==j:
                unlink(ec,reg,b,now)
            e.update(state='active',since=now,last_seen=now,claim_by=now+CLAIM,reason='')
            e['share'].update(phase='resumed',granted=now)
            ec._note(reg,now,j,'returned',wait=round(now-e['share']['requested'],2))
            free-=1
    available=[e for e in sources if e['state']=='review' and e['job'] not in
               {x.get('loan') for x in edits.values()}]
    # Genuine spare capacity can convert an existing loan to an ordinary slot.
    for b in list(edits.values()):
        if free>len(available) and b.get('loan') and not b.get('stop_for'):
            available.append(edits[b['loan']])
            unlink(ec,reg,b,now)
    # An indivisible ticket cannot tie up a loan. Preserve its queue
    # position until an ordinary slot opens, leaving room for bounded work.
    for b in edits.values():
        a=rq.get(b['job'],{})
        if b.get('loan') and a.get('indivisible') and not held(b,a):
            available.append(edits[b['loan']])
            unlink(ec,reg,b,now)
            b.update(state='paused',since=now,paused_at=now,reason='needs ordinary slot')
    return available if enabled else [], unsafe


def surplus(ec, reg):
    """How many edits hold a slot beyond this Mac's known limit."""
    cap = int(os.environ.get('EDITCAP_MAX') or ec._host_slots() or 0)
    return max(0, sum(map(seated, reg['edits'].values())) - cap) if cap else 0


def trim(ec, reg, now, rq):
    """Whoever handed out a slot too many (an older process, a hand edit), take it back between steps:
    newest first, urgent videos last. A running step always finishes; the edit resumes by itself."""
    for _ in range(surplus(ec, reg)):
        spare = [e for e in reg['edits'].values() if seated(e) and not held(e, rq.get(e['job'], {}))]
        if not spare:
            return
        e = max(spare, key=lambda e: (not (e.get('priority') or ec.job_priority.urgent(e['job'])),
                                      e.get('active_since') or e.get('since', 0), e['job']))
        if e.get('loan'):
            unlink(ec, reg, e, now)
        e.pop('claim_by', None)
        e.update(state='paused', since=now, paused_at=now, last_seen=now,
                 reason='over the edit limit; resumes when a slot opens')
        ec._note(reg, now, e['job'], 'paused', cause='over the edit limit', by=os.getpid(), cap=ec.CAP)


def promote(ec,reg,now,rq,cal,reservation):
    trim(ec,reg,now,rq)
    available, unsafe = reconcile(ec,reg,now,rq,reservation)
    edits=reg['edits']
    used=ec.occupancy(reg,rq)
    free=ec.CAP-len(used)
    paused=sorted((e for e in edits.values() if e['state']=='paused'),key=lambda e:(e['paused_at'],e['job']))
    line=paused+ec.order(reg,cal)
    if paused:
        line.sort(key=lambda e:not (e.get('priority') or ec.job_priority.urgent(e['job'])))
    for e in line:
        j=e['job']
        if reservation and j!=reservation['job']:
            continue
        catalog=cal.jobs.get(j) or {}
        if catalog.get('hold') or (available and catalog.get('state') in ('blocked','cancelled','uploaded','finalized')):
            continue
        loan = j not in used and 0<free<=len(available)
        if j not in used and free<=0:
            continue
        if j in used and len(used)>ec.CAP:
            continue                                # its running step finishes; that is not a slot
        if loan and (rq.get(j,{}).get('indivisible') or unsafe or e.get('protocol')!=VERSION or not e.get('owner') or
                     (now-e.get('poll_at',0)>CLAIM and not rq.get(j,{}).get('pending')) or reservation):
            continue
        for other in edits.values():
            if other['state']=='waiting' and other is not e and not reservation:
                other['skips']=other.get('skips',0)+1
        if j not in used:
            free-=1
        if loan or e['state']=='paused':
            e.update(state='active',since=now,active_since=now,last_seen=now,skips=0,reason='',
                     claim_by=now+(CLAIM if loan else IDLE))
            e.pop('paused_at',None)
            if loan:
                e.update(loan=available.pop(0)['job'],borrowed_at=now)
                ec._note(reg,now,j,'borrowed',lender=e['loan'])
            else:
                ec._note(reg,now,j,'restored',by=os.getpid(),cap=ec.CAP,used=sorted(used))
        else:
            e.update(state='promoted',since=now,wake_sent=0,skips=0,reason='a slot freed; starting')
            ec._note(reg,now,j,'promoted',by=os.getpid(),cap=ec.CAP,used=sorted(used))


def signal(ec, job, action, attempt, number=None, digest=None, model=None, timeout=7200):
    import hostcfg
    job=ec.job_code(job) or job
    with ec._locked():
        reg=ec._load()
        e=reg['edits'].get(job)
        if not e or e.get('protocol')!=VERSION:
            if action=='begin':
                return None  # already running on the pre-upgrade scheduler
            raise ValueError('No current sharing owner')
        if not owner(ec) or owner(ec)!=e.get('owner') or e['host']!=hostcfg.this_host():
            raise ValueError('Wrong review owner or Mac')
        now,rq,cal=ec._context()
        if action=='begin' and e.get('share',{}).get('phase')=='review':
            ec.settle(reg,now,rq,cal)
        s=e.get('share',{})
        again=action=='return' and s.get('phase')=='returning'     # asked every second while it waits: log once
        if action=='begin':
            if not switch(ec).is_file() and not touched(e):
                return None
            if s.get('attempt')==attempt:
                return e['state']
            if e['state'] not in ('active','review','checked') or s.get('phase')=='review':
                raise ValueError('No active candidate or review already in progress')
            if not re.fullmatch('[a-f0-9]{64}',digest or '') or not number or int(number)<1:
                raise ValueError('Need candidate SHA256 and round')
            if int(number)<e.get('round',0) or attempt in e.get('attempts',[]):
                raise ValueError('Old review attempt')
            # Keep the opening timestamp across variants and supplemental
            # checks, so a short owner request cannot follow a new round.
            if e.get('round')!=int(number):
                e['round_since']=now
            elif 'round_since' not in e:
                e['round_since']=s.get('started',now)
            e.setdefault('attempts',[]).append(attempt)
            e.update(round=int(number), share=dict(attempt=attempt,round=int(number),candidate=digest,
                     phase='review',models=[],started=now,pid=os.getpid(),
                     birth=ec.job_priority.pid_identity(os.getpid()),deadline=now+timeout))
            e.pop('claim_by',None)
        elif not attempt or s.get('attempt')!=attempt:
            raise ValueError('Stale review attempt')
        elif action in ('start','end'):
            if s['phase']!='review':
                return e['state']
            models=set(s['models'])
            if action=='start':
                models.add(model)
            else:
                models.discard(model)
            s['models']=sorted(models)
        elif action in ('feedback','incomplete'):
            if s['phase']!='review':
                return e['state']
            s.update(phase=action,models=[])
        elif action=='clean':
            if s['phase'] not in ('feedback','returning','checked'):
                raise ValueError('Cannot close this review')
            s.update(phase='checked')
            if not held(e,rq.get(job,{})):
                e.update(state='checked',since=now)
        elif action=='return':
            if s['phase'] not in ('feedback','incomplete','returning','resumed'):
                raise ValueError('Finish review first')
            if e['state']=='active' and s['phase']!='resumed':
                s.update(phase='resumed',requested=now,granted=now)
            if s['phase']!='resumed':
                if s['phase']!='returning':
                    s.update(phase='returning',requested=now)
                e.update(state='returning',request_live=now)
        else:
            raise ValueError('Unknown action')
        e.update(last_seen=now)
        if not again:
            ec._note(reg,now,job,action,attempt=attempt)
        ec.settle(reg,now,rq,cal)
        ec._save(reg)
        return e['state']


def permitted(e,t):
    if not e or not touched(e):
        return True
    if t.get('owner')!=e.get('owner') or t.get('epoch')!=e.get('epoch'):
        return False
    if t.get('check') and t['pool']!='heavy':
        return True
    if e['state']!='active' or e.get('stop_for'):
        return False
    if e.get('share',{}).get('phase','resumed')!='resumed':
        return False
    return not e.get('loan') or 0<t.get('unit',0)<=75


def started(ec,reg,e,t,now):
    if e and not t.get('check') and (e.pop('claim_by',None) or e.get('state')=='promoted'):
        if e['state']=='promoted':
            e.update(state='active',since=now,active_since=now,reason='')
            ec._note(reg,now,e['job'],'started')
        e['last_seen']=now
        ec._save(reg)
    if not e or not touched(e) or t.get('check'):
        return
    e.pop('claim_by',None)
    e.update(last_seen=now)
    s=e.get('share',{})
    if s.get('phase')=='resumed' and not s.get('work'):
        s['work']=now
        delay=round(now-s['requested'],3)
        ec._note(reg,now,e['job'],'correction work',seconds=delay,overrun=delay>120)
    ec._save(reg)


def external_wait(ec,job,kind,request_id,monitor,timeout=3600):
    """Owner calls only after an acknowledged external request. monitor() polls it.
    Keep review holds and human feedback on their own paths. Never start a borrower.
    """
    if kind not in ('generation','remote-processing') or not request_id:
        raise ValueError('verified remote request required')
    if (ec.DIR/'external.off').exists() or not switch(ec).is_file():
        return monitor()
    with ec._locked():
        reg=ec._load()
        e=reg['edits'].get(job,{})
        now,rq,_=ec._context()
        if (not owner(ec) or e.get('owner')!=owner(ec) or e.get('state')!='active'
                or e.get('loan') or e.get('share') or held(e,rq.get(job,{})) or rq.get(job,{}).get('pending')):
            raise ValueError('remote wait requires an idle active owner')
        number=max(1,e.get('round',1))
    token=uuid.uuid4().hex
    digest=hashlib.sha256((kind+str(request_id)).encode()).hexdigest()
    if signal(ec,job,'begin',token,number,digest,timeout=timeout) is None:
        return monitor()
    try:
        with ec._locked():
            reg=ec._load()
            s=reg['edits'][job]['share']
            if s['attempt']!=token:raise RuntimeError('expired external wait')
            s['external']=kind
            ec._save(reg)
        return monitor()
    finally:
        signal(ec,job,'feedback',token)
        deadline=time.monotonic()+120
        while signal(ec,job,'return',token)!='active':
            if time.monotonic()>deadline:
                raise RuntimeError('waiting for safe checkpoint, resume through the owner')
            time.sleep(1)

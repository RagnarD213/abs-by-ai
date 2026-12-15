"""Review policy, shared by interactive work, the queue and client gates."""
import contextvars
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import time
import uuid

UTC = dt.timezone.utc
INSTALLED = dt.datetime(2026,12,13,20,18,21,tzinfo=UTC)
EARLY = dt.datetime(2026,12,14,19,56,52,280000,tzinfo=UTC)
RESET = dt.datetime(2026,12,17,16,tzinfo=UTC)
POLICY = 'review-budget-20261213'
GOOGLE = 'claude-opus-5-5-high'
HOME = Path.home()/'.absbyai-editroute'/'claude-budget'
HOST = socket.gethostname().lower().split('.')[0]
CONTEXT = contextvars.ContextVar('review',default=None)
AV = {'astra','neon'}
def now():
    return dt.datetime.now(UTC)

def eligible(job, kind):
    # Use production metadata, never the prompt, filename of a reference or blind plan.
    s = re.sub('[^A-Z0-9]+',' ',(job+' '+kind).upper())
    return bool(re.search(r'\b(VSLS?|VIDEO SALES LETTERS?|WV (?:01B?|02|03|08)|UPSELLS? (?:[0-9]+ )?(?:(?:A B|SPLIT) )?TESTS?|TEST(?:ING)? (?:AN? )?UPSELLS?)\b',s))

def paused():
    path = HOME/'decision.json'
    try:
        if HOST == 'm2':
            # Authority lives on M6. Never use a stale cached enable when disconnected.
            d=json.loads(subprocess.check_output(['ssh','-oBatchMode=yes','-oConnectTimeout=4','m6',
                'cat ~/.absbyai-editroute/claude-budget/decision.json'],timeout=7,stdin=subprocess.DEVNULL))
        else:
            d=json.loads(path.read_text())
        return d['paused'] is not False
    except (ValueError,OSError,KeyError,subprocess.SubprocessError):
        return True

# From Dan's Dec 14 change. Keep historical routes for matching receipts.
JV_RESERVATION = dt.datetime(2026, 12, 14, 23, 20, tzinfo=UTC)

FREE_DUET = dt.datetime(2026, 12, 15, 0, 3, 30, tzinfo=UTC)

def with_promo(names, provider, at, requested=False):
    # Only replace an actual Opus slot. Leave watch requirements and earlier receipts intact.
    if requested:
        if at < FREE_DUET or provider != 'antigravity' or 'opus' not in names:
            raise ValueError('No eligible Opus slot for a private Duet review')
        return ['duet' if n=='opus' else n for n in names], 'duet-promo-only'
    return names,provider

def joint_vigor(job, kind):
    label = re.sub('[^A-Z0-9]+', ' ', (job + ' ' + kind).upper())
    if re.search(r'\b(?:UPSELLS?|OTO[0-9]*|DOWNSELLS?)\b', label):
        return False
    return bool(re.search(r'\b(?:SRM JV R5|JOINT VIGOR)\b', label))

def select(editor,tier,job,kind,at,hold=False):
    if at.tzinfo is None or tier not in ('routine','critical'):
        raise ValueError('Invalid review time or tier')
    google=eligible(job,kind)
    active=not hold and at >= (EARLY if google else RESET)
    if editor in ('opus','fable'):
        names=['astra','neon']+(['opus'] if google and active else [])
    elif editor in ('sol','astra','neon'):
        other,same=('astra','neon') if editor=='neon' else ('neon','astra')
        names=[other]+(['opus'] if active else [same] if tier=='critical' else [])
    else:
        raise ValueError('Unknown editor')
    if at >= JV_RESERVATION and 'opus' in names:
        if not joint_vigor(job,kind):
            return ['duet' if n=='opus' else n for n in names], 'duet-promo-only'
        return names, 'antigravity'
    return names, ('antigravity' if google else 'claude-max') if 'opus' in names else None

def grant(title,number,digest,consume=False):
    # Only a fresh, complete first-party user turn qualifies. Never read a generated
    # brief, forwarded text, flag, transcript of an agent, or assistant response.
    thread=os.getenv('CODEX_THREAD_ID','')
    if not re.fullmatch('[a-f0-9-]{36}',thread) or not title or not digest:
        raise ValueError('One current request from Dan required')
    files=list((Path.home()/'.codex/sessions').glob('*/*/*/rollout-*-'+thread+'.jsonl'))
    if len(files)!=1:
        raise ValueError('No verified user prompt')
    latest=None
    with files[0].open() as f:
        for line in f:
            if '"user_message"' not in line:
                continue
            row=json.loads(line)
            if row['type']=='event_msg' and row['payload']['type']=='user_message':
                latest=row
    if not latest:
        raise ValueError('No verified user prompt')
    return check_grant(latest,title,number,digest,consume)

def check_grant(row,title,number,digest,consume):
    age=time.time()-dt.datetime.fromisoformat(row['timestamp'].replace('Z','+00:00')).timestamp()
    pattern=r'(?:please )?(?:run |do |give me )?(?:a |one )?fable review (?:of |for )?'+re.escape(title)+r'[, ]+r(?:ound ?)?'+str(number)+r'[.!]?'
    if not 0<=age<1800 or not re.fullmatch(pattern,row['payload']['message'].strip(),re.I):
        raise ValueError('Missing or stale direct Fable request for this video and round')
    ident=hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest()
    p=HOME/'spent'/ident
    if p.exists():
        raise ValueError('Fable request already used')
    if consume:
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('x') as f:
            f.write(digest)
    return ident

def route(editor,tier,only,job,kind,at,title='',number=None,digest=None):
    hold=paused() if at>=EARLY else False
    names,provider=select(editor,tier,job,kind,at,hold)
    auth=None
    if only:
        requested=only.split(',')
        if requested==['duet'] and at>=FREE_DUET and not hold:
            provider='duet-promo-only'
        elif len(set(requested))!=len(requested) or set(requested)-AV-{'opus','fable'}:
            raise ValueError('Invalid comparison')
        if 'opus' in requested and 'opus' not in names:
            raise ValueError('Opus is unavailable for this job')
        if 'fable' in requested:
            if at<RESET:
                raise ValueError('Claude review pause')
            auth=grant(title,number,digest)
        names=requested
    return names,dict(policy=POLICY,job=job,kind=kind,at=at.isoformat(),paused=hold,provider=provider,
                      approved=names,authorization=auth,editor=editor,tier=tier,title=title,number=number,digest=digest)

def guard(name,consume=False):
    c=CONTEXT.get()
    if not c or name not in c['approved']:
        raise ValueError('Direct Claude reviews disabled. Use xreview.')
    if name=='fable':
        if now()<RESET or not c.get('authorization') or grant(c['title'],c['number'],c['digest'],consume)!=c['authorization']:
            raise ValueError('Unauthorized Fable review')
        return 'claude-max'
    names,p=select(c['editor'],c['tier'],c['job'],c['kind'],now(),paused())
    if name!='opus' or name not in names or p!=c['provider']:
        raise ValueError('Opus route changed. Reconcile the outstanding checks.')
    return p

class Exhausted(ValueError):
    def __init__(self,reset,reason='Google Opus pending. Claude/GPT quota exhausted.'):
        self.reset=reset
        super().__init__(reason+' Reset '+reset)


def neon_quota(models, data, model):
    # Neon uses the Gemini allowance. The third-party pool can be empty at the same time.
    if model != 'gemini-4-neon-high' or not any(
            line.split('\t')[:2] == [model, 'Gemini 4 Neon (High)'] for line in models.splitlines()):
        raise ValueError('Antigravity Neon High missing')
    command = data.get('command') or {}
    if data.get('status') != 'SUCCESS' or command.get('name') != 'usage':
        raise ValueError('No live Gemini subscription quota')
    groups = [g for g in command.get('data', {}).get('groups', []) if g.get('name') == 'Gemini Models']
    if len(groups) != 1:
        raise ValueError('No unique Gemini quota group')
    buckets = [b for b in groups[0].get('buckets', []) if not b.get('disabled')]
    weeks = [b for b in buckets if b.get('id') == 'gemini-weekly' and b.get('window') == 'weekly']
    if len(weeks) != 1:
        raise ValueError('No active Gemini weekly quota')
    checked = now()
    exhausted = []
    for bucket in buckets:
        remaining = bucket.get('remaining_fraction')
        reset = bucket.get('reset_time')
        if type(remaining) not in (int, float) or not 0 <= remaining <= 1 or not reset:
            raise ValueError('Invalid live Gemini quota')
        at = dt.datetime.fromisoformat(reset.replace('Z', '+00:00'))
        if at.tzinfo is None or at <= checked:
            raise ValueError('Stale Gemini quota')
        if remaining == 0:
            exhausted.append((at, reset))
    if exhausted:
        raise Exhausted(max(exhausted)[1], 'Neon High pending. Gemini quota exhausted.')
    return dict(model=model, group='Gemini Models', weekly=weeks[0], active=buckets,
                checked_at=checked.isoformat())


def quota(models,data):
    if not any(s.split('\t')[0]==GOOGLE and 'Claude Opus 5.5 (High)' in s for s in models.splitlines()):
        raise ValueError('Antigravity Opus 5.5 High missing')
    if data.get('status')!='SUCCESS' or data['command']['name']!='usage':
        raise ValueError('No live subscription quota')
    group=next(g for g in data['command']['data']['groups'] if g['name']=='Claude and GPT models')
    week=next(b for b in group['buckets'] if b['id']=='3p-weekly' and b['window']=='weekly')
    active=[bucket for bucket in group['buckets'] if not bucket.get('disabled')]
    # Immediately after rollover the consumer CLI reports two completely unused
    # windows, without start/reset times. Check the actual live balances of BOTH.
    fresh=(len(active)==2 and len(group['buckets'])==2 and
           {(q.get('id'),q.get('window')) for q in active}=={('3p-weekly','weekly'),('3p-5h','5h')} and
           all(type(q.get('remaining_fraction')) in (int,float) and q['remaining_fraction']==1 and
               'reset_time' not in q for q in active))
    if fresh:
        return dict(weekly=week,active=active,checked_at=now().isoformat(),model=GOOGLE,
                    fully_unused=True)
    reset=week.get('reset_time')
    if not reset or week.get('disabled') or any(
            type(q.get('remaining_fraction')) not in (int,float) or not 0<=q['remaining_fraction']<=1
            for q in active):
        raise ValueError('Invalid live Antigravity quota')
    # A positive weekly balance does not remove a five-hour block.
    # Use only exhausted windows when calculating when a retry can succeed.
    checked=now()
    pending=[]
    for q in active:
        stamp=q.get('reset_time')
        if not stamp:
            if q['remaining_fraction']==0:
                raise Exhausted('unknown (refresh live usage)')
            if q['remaining_fraction']==1:
                continue
            raise ValueError('Missing Antigravity reset time')
        expires=dt.datetime.fromisoformat(stamp.replace('Z','+00:00'))
        if expires.tzinfo is None or expires<=checked:
            raise ValueError('Stale Antigravity quota')
        if q['remaining_fraction']==0:
            pending.append((expires,stamp))
    if pending:
        raise Exhausted(max(pending)[1])
    return dict(weekly=week,active=active,checked_at=checked.isoformat(),model=GOOGLE)

def returned(event):
    model=event.get('model') or event.get('model_id') or (event.get('metadata') or {}).get('model')
    provider=event.get('provider') or (event.get('metadata') or {}).get('provider')
    if event.get('status')!='SUCCESS' or model!=GOOGLE or provider not in ('google-antigravity','antigravity') or not event.get('conversation_id'):
        raise ValueError('Google Opus pending. Unverified model, provider or conversation')
    return dict(returned_model=model,provider='antigravity',conversation_id=event['conversation_id'])

def log(c,rec,stage):
    HOME.mkdir(parents=True,exist_ok=True)
    data={k:rec.get(k) for k in ('launch','model','sha256','provider','usage','verdict','retry','error')}
    data.update(stage=stage,host=HOST,time=now().isoformat(),job=c['job'],file=c['file'],reason='comparison' if c['comparison'] else 'independent review',round=c['number'])
    with (HOME/'launches.jsonl').open('a') as f:
        f.write(json.dumps(data)+'\n')

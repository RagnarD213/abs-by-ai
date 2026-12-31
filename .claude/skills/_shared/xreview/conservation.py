"""Review policy, shared by interactive work, the queue and client gates."""
import contextvars
import fable_optin
import review_categories as categories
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
FABLE_PAUSE = dt.datetime(2026,12,18,13,48,42,tzinfo=UTC)
FABLE_STOP = 'Fable reviews are paused. Only a new explicit owner request for this exact review can reopen it.'
BY_CATEGORY = dt.datetime(2026,12,17,23,34,42,tzinfo=UTC)
OLD_POLICY = 'review-budget-20261213'
PREVIOUS = 'review-direct-20261217'
POLICY = 'review-category-20261217'
PROMO_POLICY = 'review-opus-duet-20261219'
DUET_ONLY_AT = dt.datetime(2026,12,20,21,58,56,tzinfo=UTC)
PROMO_POLICY_AT = dt.datetime(2026,12,19,18,39,42,tzinfo=UTC)
ALL_OPUS_AT = dt.datetime(2026,12,21,23,9,19,tzinfo=UTC)
ALL_OPUS_POLICY = 'review-opus-high-20261221'
RECEIPT_POLICIES = (OLD_POLICY,PREVIOUS,POLICY,PROMO_POLICY,ALL_OPUS_POLICY)
DIRECT = dt.datetime(2026,12,17,19,45,18,tzinfo=UTC)
# This supersedes only the restriction on which video jobs can select Fable.
VIDEO_ACCESS = dt.datetime(2026,12,17,22,22,tzinfo=UTC)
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

# Match a canonical production identity, not a product mention or a generic VSL.
MAIN = {'SRM-JV-R5': ('Joint Vigor VSL',35), 'WV-08': ('All American Greens VSL',12)}
def main_film(job,kind):
    key=job.split()[0].upper() if job.split() else ''
    if key not in MAIN:
        return None
    label=re.sub('[^A-Z0-9]+',' ',(job+' '+kind).upper())
    if re.search(r'\b(?:UP ?SELLS?|DOWN ?SELLS?|OTO|BUMP|SHORTS?|CUTDOWN|CONTENT|RA|RO|REEL|VERTICAL|SQUARE)(?=\b|[0-9])',label):
        return None
    if ('JOINT VIGOR' in label and key!='SRM-JV-R5') or ('ALL AMERICAN GREENS' in label and key!='WV-08'):
        return None
    return key


def roster(editor,tier,choice,hold):
    watches,_=historical(editor,tier,'','',BY_CATEGORY,True)
    model=choice['model']
    if model=='viewers':
        return (['neon','astra'] if editor in ('astra','sol') else ['astra','neon']),None
    if not model or (model=='opus' and hold) or (editor==model=='fable'):
        return watches,None
    if choice['id'] not in MAIN and editor in ('astra','sol','neon'):
        watches=watches[:1]
    if model=='playback':
        return watches,None
    return watches+[model],('duet-promo-only' if model=='duet' else 'claude-max')

def verified_promo_exhaustion(record, at):
    try:
        checked=dt.datetime.fromisoformat(record['checked_at'])
        return (record['source']=='signed-in-claude-duet' and
                record['promo_exhausted'] is True and
                record['paid_usage_credits'] is False and
                PROMO_POLICY_AT<=checked<=at)
    except (KeyError,TypeError,ValueError,AttributeError):
        return False

def promo_exhaustion(at):
    path=HOME/'duet-promo-exhaustion.json'
    try:
        raw=(subprocess.check_output(['ssh','-oBatchMode=yes','-oConnectTimeout=4','m6',
             'cat ~/.absbyai-editroute/claude-budget/duet-promo-exhaustion.json'],
             timeout=7,stdin=subprocess.DEVNULL,stderr=subprocess.DEVNULL) if HOST=='m2' else path.read_text())
        record=json.loads(raw)
        if verified_promo_exhaustion(record,at):
            return record
    except (ValueError,OSError,subprocess.SubprocessError):
        pass
    return None

def promo_assignment(key,number,digest,at,exhaustion,*,kind=''):
    choice=categories.decision(key,number,digest)
    if at>=DUET_ONLY_AT:
        # The owner revoked prior subscription permissions. Preserve narrower
        # viewing-only constraints; exhaustion is never permission to fall back.
        if choice['category'] and choice['model']!='viewers':
            choice.update(model='opus' if main_film(key,kind)=='SRM-JV-R5' else 'duet', override=None)
        return choice
    if not choice['override'] and choice['category']:
        choice['model']=('duet' if choice['category']=='content' and
                         not verified_promo_exhaustion(exhaustion,at) else 'opus')
    return choice


def all_opus_assignment(key,number,digest):
    choice=categories.decision(key,number,digest)
    if choice['category'] and choice['model']!='viewers':
        choice.update(model='opus',override=None)
    return choice


def assignment(job,source,number,digest,at=None,*,kind=''):
    at=at or now()
    key=categories.identity(job,source)
    if at>=ALL_OPUS_AT:
        return all_opus_assignment(key,number,digest)
    if at>=PROMO_POLICY_AT:
        base=categories.decision(key,number,digest)
        exhausted=promo_exhaustion(at) if at<DUET_ONLY_AT and base['category']=='content' and not base['override'] else None
        return promo_assignment(key,number,digest,at,exhausted,kind=kind)
    return categories.decision(key,number,digest,historical=at<FABLE_PAUSE)


def select(editor,tier,job,kind,at,hold=False,*,legacy=False,number=None,video_fable=False,previous=False):
    if at.tzinfo is None:
        raise ValueError('Timezone required')
    if not legacy and not previous and at>=BY_CATEGORY:
        if hold and job=='WV-11 WV-11' and number==7 and editor=='astra' and tier=='critical':
            # The existing private-destination wrapper supplies a local hold.
            # Its exact handoff and scope are required again at receipt validation.
            return ['neon','astra'],None
        names,provider=roster(editor,tier,assignment(job,None,number,None,at),hold)
        if video_fable and at<FABLE_PAUSE and 'fable' not in names:
            raise ValueError('Fable conflicts with the verified job assignment')
        return names,provider
    if video_fable:
        if legacy or at < VIDEO_ACCESS or editor=='fable':
            raise ValueError('Independent subscription review required')
        # Keep the original viewing roster, including both viewers on main films.
        names,_=select(editor,tier,job,kind,at,False,number=number,previous=previous)
        return [n for n in names if n in AV]+['fable'],'claude-max'
    if legacy or at < DIRECT:
        return historical(editor,tier,job,kind,at,hold)
    # Standard run is a substantive review. Explicit AV-only checks stay AV-only.
    watches,_ = historical(editor,tier,job,kind,at,True)
    film=main_film(job,kind)
    if film:
        if type(number) is int and number>=MAIN[film][1]:
            return watches+['fable'],'claude-max'
        return watches,None
    if hold:
        return watches,None
    if editor in ('astra','sol','neon'):
        watches=watches[:1]
    return watches+['opus'],'claude-max'


def historical(editor,tier,job,kind,at,hold=False):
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
    if now()>=FABLE_PAUSE:
        raise ValueError(FABLE_STOP)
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

# Only a separately verified, installed user decision for these two films qualifies.
APPROVAL_HASHES={
    'cf315b4085ff8c5cfcf24348d4ae31bbc214e0fe7a12dc29b7fc934689ff661b',
    '60703c003c9e7f570345c86c903d9b0ac517e07be49cfa4c4bb800cd9759eacf',
}

def standing(job,kind,number,digest,source):
    if now()>=FABLE_PAUSE:
        return None
    # Use the actual resolved source tree. A title, environment or flag alone
    # cannot expand an exception to a different job or an earlier round.
    key=main_film(job,kind)
    if not key or type(number) is not int or number<MAIN[key][1] or not source:
        return None
    path=Path(source).resolve()
    root=next((p for p in path.parents if p.parent.name=='_edit_work'),None)
    if not root or root.name!=key or not re.fullmatch('[0-9a-f]{64}',digest or ''):
        return None
    relative=path.relative_to(root)
    rounds=[int(m[1]) for part in relative.parts if (m:=re.fullmatch(r'r(?:ound)?(\d+)',part,re.I))]
    if not rounds or rounds[-1]!=number or not main_film(key,str(relative)):
        return None
    # Match the installed first-party decision on this Mac. Missing or
    # revoked decisions never authorize a launch. No prompt/flag override.
    try:
        decision=json.loads((HOME/'main-vsl-approval.json').read_text())
        turn=decision['user_turn']
        if (turn['role']!='user' or not turn['id'] or not isinstance(turn['text'],str)
                or hashlib.sha256(turn['text'].encode()).hexdigest() not in APPROVAL_HASHES
                or hashlib.sha256(json.dumps(turn,sort_keys=True).encode()).hexdigest()!=decision['user_turn_sha256']
                or decision['scope']!={k:v[1] for k,v in MAIN.items()} or decision['provider']!='claude-max'
                or decision['model']!='claude-fable-5-2' or decision['active'] is not True
                or not re.fullmatch('[0-9a-f]{64}',decision['user_turn_sha256'])):
            return None
    except (OSError,ValueError,KeyError,TypeError):
        return None
    return 'standing:'+hashlib.sha256(json.dumps([decision,key,number,digest],sort_keys=True).encode()).hexdigest()


def video_permission(job,kind,number,digest):
    if not job.strip() or type(number)!=int or number<1 or not re.fullmatch('[a-f0-9]{64}',digest or ''):
        raise ValueError('Video review needs its job, round and exact export')
    return 'standing:'+hashlib.sha256(json.dumps(['subscription-video',job,kind,number,digest]).encode()).hexdigest()


def route(editor,tier,only,job,kind,at,title='',number=None,digest=None,source=None,video_fable=False,fable_owner_chat=None):
    hold=paused() if at>=EARLY else False
    if at>=FABLE_PAUSE and only and 'fable' in only.split(','):
        if not fable_owner_chat:
            raise ValueError(FABLE_STOP)
        if only!='fable' or editor=='fable':
            raise ValueError('Explicit Fable must be an independent single-model review with included usage available')
        key=categories.identity(job,source)
        if not key:
            raise ValueError('Exact job required for explicit Fable review')
        proof=fable_optin.make_proof(fable_owner_chat,key,number,digest,source,HOME)
        return ['fable'],dict(policy='review-explicit-fable-20261229',job=key+' '+job,kind=kind,
            at=at.isoformat(),paused=hold,provider='claude-max',video_fable=True,approved=['fable'],
            authorization=proof['request_id'],fable_proof=proof,editor=editor,tier=tier,title=title,
            number=number,digest=digest)
    if fable_owner_chat:
        raise ValueError('Owner Fable evidence applies only to --only fable')
    if only and video_fable and at<FABLE_PAUSE:
        raise ValueError('Choose either a production review or a comparison')
    if at>=BY_CATEGORY:
        exhausted=None
        if at>=ALL_OPUS_AT:
            choice=assignment(job,source,number,digest,at,kind=kind)
        elif at>=PROMO_POLICY_AT:
            key=categories.identity(job,source)
            base=categories.decision(key,number,digest)
            exhausted=promo_exhaustion(at) if at<DUET_ONLY_AT and base['category']=='content' and not base['override'] else None
            if not verified_promo_exhaustion(exhausted,at):
                exhausted=None
            choice=promo_assignment(key,number,digest,at,exhausted,kind=kind)
        else:
            choice=assignment(job,source,number,digest,at)
        if choice['id'] and choice['id']!=job.split()[0].upper():
            job=choice['id']+' '+job
        names,provider=roster(editor,tier,choice,hold)
        if only:
            requested=only.split(',')
            if (len(requested)!=len(set(requested)) or set(requested)-AV-{'opus','fable','duet'}
                    or (set(requested)-AV)-set(names)):
                raise ValueError('Comparison conflicts with the verified Claude assignment')
            names=requested
            if set(names)<=AV:
                provider=None
        if video_fable and at<FABLE_PAUSE and 'fable' not in names:
            raise ValueError('Fable conflicts with the verified job assignment')
        if provider and (not source or not Path(source).is_file()):
            raise ValueError('Original video required')
        auth=video_permission(job,kind,number,digest) if provider else None
        return names,dict(policy=ALL_OPUS_POLICY if at>=ALL_OPUS_AT else PROMO_POLICY if at>=PROMO_POLICY_AT else POLICY,job=job,kind=kind,at=at.isoformat(),paused=hold,provider=provider,
                          **({"duet_exhaustion":exhausted} if at>=PROMO_POLICY_AT else {}),
                          video_fable='fable' in names,approved=names,authorization=auth,assignment=choice,
                          editor=editor,tier=tier,title=title,number=number,digest=digest)
    requested_fable=only and 'fable' in only.split(',')
    if at>=VIDEO_ACCESS and requested_fable:
        video_fable=True
    names,provider=select(editor,tier,job,kind,at,hold,number=number,video_fable=video_fable)
    if at>=VIDEO_ACCESS and 'fable' in names and (not only or requested_fable):
        if editor=='fable' or not source or not Path(source).is_file():
            raise ValueError('Independent reviewer and original video required')
        video_fable=True
        auth=video_permission(job,kind,number,digest)
    else:
        auth=standing(job,kind,number,digest,source) if 'fable' in names else None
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
            if 'opus' in requested:
                raise ValueError('Only one Claude reviewer per job')
            auth=auth or grant(title,number,digest)
            provider='claude-max'
        elif set(requested)<=AV:
            provider=None
        names=requested
    if not only and 'fable' in names and not auth:
        # Run the independent viewing work even with a pending Claude slot.
        names=[name for name in names if name!='fable']
        provider=None
    if 'fable' not in names:
        auth=None
    return names,dict(policy=PREVIOUS,job=job,kind=kind,at=at.isoformat(),paused=hold,provider=provider,video_fable=video_fable,
                      approved=names,authorization=auth,editor=editor,tier=tier,title=title,number=number,digest=digest)

def guard(name,consume=False):
    # Use the actual launch time even if an older selection is replayed.
    c=CONTEXT.get()
    if name=='fable' and now()>=FABLE_PAUSE:
        if (not c or c.get('policy')!='review-explicit-fable-20261229' or c.get('approved')!=['fable']
                or not c.get('comparison') or c.get('provider')!='claude-max' or c.get('editor')=='fable'
                or not c.get('fable_proof')):
            raise ValueError(FABLE_STOP)
        proof=c['fable_proof']
        if (proof['job']!=c['job'].split()[0].upper() or proof['round']!=c['number']
                or proof['sha256']!=c['digest'] or proof['source']!=str(Path(c['file']).resolve())
                or c.get('authorization')!=proof['request_id']):
            raise ValueError('Wrong explicit Fable review scope')
        fable_optin.recheck(proof,HOME)
        if consume:
            import budget
            c['allowance']=included(*budget.usage_reading(),now(),model_name='fable')
            c['fable_ticket']=fable_optin.reserve(proof,HOME)
        return 'claude-max'
    if not c or name not in c['approved']:
        raise ValueError('Direct Claude reviews disabled. Use xreview.')
    if now()>=BY_CATEGORY:
        # Re-resolve the exact assignment before invoking the CLI. Neither an
        # old context, an explicit model flag nor a title may grant access.
        choice=assignment(c['job'],c.get('file'),c['number'],c['digest'],kind=c['kind'])
        if (choice!=c.get('assignment') or name!=choice['model'] or c['provider']!='claude-max'
                or name not in roster(c['editor'],c['tier'],choice,paused())[0]
                or c.get('authorization')!=video_permission(c['job'],c['kind'],c['number'],c['digest'])
                or not c.get('file') or not Path(c['file']).is_file()):
            raise ValueError('Claude assignment changed or unavailable')
        if consume:
            import budget
            c['allowance']=included(*budget.usage_reading(),now(),model_name=name)
        return 'claude-max'
    if name=='fable':
        if c.get('video_fable'):
            if (now()<VIDEO_ACCESS or c['provider']!='claude-max' or c['editor']=='fable'
                    or c.get('authorization')!=video_permission(c['job'],c['kind'],c['number'],c['digest'])
                    or not c.get('file') or not Path(c['file']).is_file()):
                raise ValueError('Invalid subscription video scope')
            if consume:
                # Live at launch only. Never charge, use a saved meter or start a probe review.
                import budget
                c['allowance']=included(*budget.usage_reading(),now())
            return 'claude-max'
        allow=standing(c['job'],c['kind'],c['number'],c['digest'],c.get('file'))
        if allow and allow==c.get('authorization') and now()>=DIRECT and c['provider']=='claude-max':
            return 'claude-max'
        if now()<RESET or not c.get('authorization') or grant(c['title'],c['number'],c['digest'],consume)!=c['authorization']:
            raise ValueError('Unauthorized Fable review')
        return 'claude-max'
    names,p=select(c['editor'],c['tier'],c['job'],c['kind'],now(),paused(),number=c['number'])
    if name!='opus' or name not in names or p!=c['provider'] or p!='claude-max':
        raise ValueError('Opus route changed. Reconcile the outstanding checks.')
    return p

class Exhausted(ValueError):
    def __init__(self,reset,reason='Google Opus pending. Claude/GPT quota exhausted.'):
        self.reset=reset
        super().__init__(reason+' Reset '+reset)


def included(seen,usage,clock,model_name='fable'):
    if abs((clock-seen).total_seconds())>90:
        raise ValueError('Stale Claude usage reading')
    if ((usage.get('extra_usage') or {}).get('is_enabled') is not False
            or (usage.get('spend') or {}).get('enabled') not in (False,None)):
        raise ValueError('Usage Credits off could not be verified')
    meters={}
    def add(key,value,reset,blocked=False):
        end=dt.datetime.fromisoformat(reset.replace('Z','+00:00'))
        if type(value) not in (int,float) or not 0<=value<=100 or not clock<end<=clock+dt.timedelta(days=7,minutes=2):
            raise ValueError('Missing or stale Claude limit: '+key)
        if blocked or value>=100:
            raise Exhausted(reset,'Included Claude '+key+' allowance exhausted.')
        meters[key]=dict(used=value,reset=reset)
    weekly=usage['seven_day']
    add('weekly',weekly.get('utilization_precise',weekly.get('utilization')),weekly['resets_at'],weekly.get('locked_reason'))
    for row in usage['limits']:
        scope=row.get('scope') or {}
        model=scope.get('model') or {}
        if row.get('group')=='weekly' and (row.get('scope_key')==model_name or model.get('display_name')==model_name.title()):
            key=model_name
        elif row.get('kind')=='weekly_all':
            key='all'
        elif row.get('group') in ('session','five_hour') and (not model or model.get('display_name')==model_name.title()):
            key='session'
        else:
            continue
        add(key,row.get('percent_precise',row.get('percent')),row['resets_at'],
            row.get('severity') in ('blocked','exhausted','limited') or row.get('locked_reason'))
    if model_name=='fable' and 'fable' not in meters:
        raise ValueError('Fable weekly allowance not verified')
    if usage.get('five_hour'):
        short=usage['five_hour']
        add('five_hour',short.get('utilization_precise',short.get('utilization')),short['resets_at'],short.get('locked_reason'))
    return dict(observed=seen.isoformat(),usage_credits=False,limits=meters)


def neon_quota(models, data, model):
    # Neon uses the Gemini allowance. The third-party pool can be empty at the same time.
    # Antigravity lists the same model with and without the generation number.
    names = ([model, 'Gemini 4 Neon (High)'], [model, 'Gemini Neon (High)'])
    if model != 'gemini-4-neon-high' or not any(
            line.split('\t')[:2] in names for line in models.splitlines()):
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

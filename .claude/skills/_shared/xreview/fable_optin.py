"""One explicit, native owner request authorizes one exact Fable comparison.

No flag, generated handoff, assistant response, standing grant or default
category can mint a permit. The user's actual local conversation is read only.
"""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import time
import uuid

HOME = Path.home()
IDENT = r'[0-9a-fA-F-]{36}'
POSITIVE = re.compile(r"(?i)\b(?:(?:please\s+)?(?:run|do|perform|start|get|give me|use)\s+(?:me\s+)?(?:a\s+|one\s+|the\s+)?fable\s+review|(?:you(?:'re| are)\s+)?authoriz(?:ed|e)\s+(?:you\s+)?(?:for\s+)?(?:a\s+|one\s+|the\s+)?fable\s+review|(?:i\s+)?(?:want|need)\s+(?:a\s+|one\s+|the\s+)?fable\s+review)\b")
NEGATIVE = re.compile(r"(?i)\b(?:no\s+(?:more\s+)?fable|(?:do not|don't|never|stop|pause|skip|cancel|disable|revoke)\s+(?:any\s+|all\s+|the\s+)?(?:run(?:ning)?\s+|use\s+)?fable|fable\s+(?:is\s+)?(?:not authorized|paused|cancelled|canceled|disabled))\b")
BARE = re.compile(r"(?i)^\s*(?:please\s+)?(?:one\s+|a\s+)?fable\s+review(?:\s+(?:please|on this|for this|of this|too|as well))?[.!]?\s*$")
QUESTION = re.compile(r"(?i)\b(?:should (?:we|i)|do you think|what do you think|consider whether)\b")
CONDITIONAL = re.compile(r"(?i)\b(?:if|when|whenever|unless)\s+(?:i|dan|the owner)\s+(?:explicitly\s+)?(?:ask|request|authorize|say)\b")

def digest(data):
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def file_digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(2**20),b''):
            h.update(block)
    return h.hexdigest()

def parse_time(s):
    s=re.sub(r'\.(\d+)(?=[+-]\d\d:\d\d$|Z$|$)',lambda m:'.'+m[1].ljust(6,'0')[:6],s)
    return dt.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()

def native_turns(ref):
    match=re.fullmatch(r'(codex|claude|antigravity):('+IDENT+r')',ref or '')
    if not match:
        raise ValueError('Explicit Fable review requires its native owner chat reference (app:UUID)')
    app,cid=match.groups()
    uuid.UUID(cid)
    title=''
    turns=[]
    if app=='antigravity':
        db=HOME/'.gemini/antigravity/conversation_summaries.db'
        # A closed Antigravity DB may be in WAL mode with no -wal/-shm files.
        # Fall back to immutable read only when no live WAL exists; do not write
        # its database or use a stale copy while the app is actively writing.
        uri=db.as_uri()+'?mode=ro'
        try:
            connection=sqlite3.connect(uri,uri=True)
            connection.execute('SELECT 1 FROM conversation_summaries LIMIT 1').fetchone()
        except sqlite3.OperationalError:
            if Path(str(db)+'-wal').exists() or Path(str(db)+'-shm').exists():
                raise
            connection=sqlite3.connect(uri+'&immutable=1',uri=True)
        with connection as c:
            row=c.execute('SELECT title,last_user_input_time,last_user_input_step_index FROM conversation_summaries WHERE conversation_id=?',(cid,)).fetchone()
            if not row:
                raise ValueError('Antigravity owner chat not found')
            title,seen,last=row
            for offsets,body in c.execute('SELECT user_step_byte_offsets,user_body FROM conversations_fts WHERE conversation_id=? ORDER BY chunk_index',(cid,)):
                raw=body.encode()
                indices=json.loads(offsets or '[]')
                for i,(step,offset) in enumerate(indices):
                    end=indices[i+1][1] if i+1<len(indices) else len(raw)
                    if not 0<=offset<=end<=len(raw):
                        raise ValueError('Invalid native conversation index')
                    turns.append((str(step),raw[offset:end].decode().strip(),parse_time(seen)))
            if not turns or max(int(t[0]) for t in turns)!=last:
                raise ValueError('Antigravity user-message index not current')
    else:
        if app=='codex':
            files=list((HOME/'.codex/sessions').glob('*/*/*/rollout-*-'+cid+'.jsonl'))
            idx=HOME/'.codex/session_index.jsonl'
            if idx.is_file():
                for line in idx.open():
                    r=json.loads(line)
                    if r.get('id')==cid: title=r.get('thread_name','')
        else:
            files=list((HOME/'.claude/projects').glob('*/'+cid+'.jsonl'))
        if len(files)!=1:
            raise ValueError('Native owner chat not found or ambiguous')
        with files[0].open() as f:
            for i,line in enumerate(f):
                r=json.loads(line)
                if app=='codex':
                    p=r.get('payload',{})
                    # Codex desktop records owner input as an item_completed/UserMessage.
                    # Do not accept replayed history, tool output or response_item copies.
                    item=p.get('item') or {}
                    if (r.get('type')=='event_msg' and p.get('type')=='item_completed'
                            and p.get('thread_id')==cid and item.get('type')=='UserMessage'
                            and item.get('client_id') and item.get('id')):
                        message='\n'.join(o['text'] for o in item.get('content',[])
                                          if o.get('type')=='text' and isinstance(o.get('text'),str))
                        turns.append((item['id'],message,parse_time(r['timestamp'])))
                    if r.get('type')=='event_msg' and p.get('type')=='user_message':
                        turns.append((str(i),p['message'],parse_time(r['timestamp'])))
                elif r.get('type')=='user' and not r.get('isSidechain') and not r.get('isMeta'):
                    m=r.get('message',{})
                    content=m.get('content')
                    if m.get('role')!='user' or r.get('userType') not in (None,'external'):
                        continue
                    if isinstance(content,list):
                        if any(x.get('type')!='text' for x in content if isinstance(x,dict)):
                            continue
                        content='\n'.join(x['text'] for x in content if isinstance(x,dict) and x.get('type')=='text')
                    if isinstance(content,str) and r.get('timestamp'):
                        turns.append((r.get('uuid',str(i)),content,parse_time(r['timestamp'])))
    return title,turns

def scope(text,key,number):
    return (re.search(r'(?i)(?<![A-Z0-9-])'+re.escape(key)+r'(?![A-Z0-9-])',text) is not None and
            re.search(r'(?i)(?<![A-Z0-9])r(?:ound[ -]*)?'+str(number)+r'(?![0-9])',text) is not None)

def prior_codex_review(ref,key,seen):
    # For a continued edit, resolve "next round" against the last independent
    # review launched before the owner's message, not the old sidebar title.
    if not ref.startswith('codex:'):
        return None
    try:
        entry=json.loads(Path('/tmp/absbyai-editcap/registry.json').read_text())['edits'][key]
        if entry.get('wake')!=ref.split(':')[1]:
            return None
        path=HOME/'.absbyai-editroute/claude-budget/launches.jsonl'
        rows=[json.loads(line) for line in path.open() if key in line]
        rounds=[row['round'] for row in rows if row.get('job','').split(' ')[0]==key
                and row.get('stage')=='start' and row.get('reason')=='independent review'
                and parse_time(row['time'])<seen and type(row.get('round')) is int
                and re.fullmatch(r'[a-f0-9]{64}',row.get('sha256',''))
                and Path(row.get('file','')).parent.parent.name in ('round'+str(row['round']),'r'+str(row['round']))
                and Path(row['file']).parent.parent.parent.name==key]
        return max(rounds) if rounds else None
    except (OSError,KeyError,ValueError,TypeError):
        return None


def failed_comparison_before(ref,key,seen):
    """Resolve a native conditional follow-up only after an actual failed comparison."""
    n=prior_codex_review(ref,key,seen)
    if not n:
        return None
    try:
        path=HOME/'.absbyai-editroute/claude-budget/launches.jsonl'
        rows=[json.loads(line) for line in path.open() if key in line]
        events=[r for r in rows if r.get('job','').split(' ')[0]==key and r.get('round')==n
                and r.get('reason')=='comparison' and r.get('model','').startswith('claude-fable-')
                and r.get('provider')=='claude-max' and parse_time(r['time'])<seen]
        if len(events)!=2:
            return None
        start,end=events
        if (start['stage']=='start' and end['stage']=='end' and not end.get('error')
                and start['launch']==end['launch'] and start['sha256']==end['sha256']
                and re.fullmatch(r'[0-9a-f]{64}',end['sha256']) and end['verdict']=='DOES NOT SHIP'
                and Path(end['file']).parent.parent.parent.name==key
                and Path(end['file']).parent.parent.name=='round'+str(n)):
            return n,parse_time(end['time']),end['sha256']
    except (OSError,KeyError,TypeError,ValueError):
        return None
    return None

REGISTRY=Path('/tmp/absbyai-editcap/registry.json')
PROJECTS=HOME/'Projects/Claude/Projects'
PAIR=re.compile(r"(?i)^(?:okay[, ]+)?(?:you(?:'re| are) authorized for|i authorize (?:you (?:to (?:do|run) |for ))?|(?:please )?(?:run|do|perform))\s*(?:two|2) fable reviews(?:[.!]?| and as many reviews with other AIs as you want[.!]?)$")
DENY=re.compile(r"(?i)\b(?:don't|do not|never|skip|cancel|stop|hold off(?: on)?|no more|revoke)\b[^.!?\n]{0,60}\bfable\b")

# Only the native user's standalone instruction may rely on the registered
# round. Quoted examples, questions and permission for future work do not.
DIRECT_REVIEW=re.compile(
    r"(?i)(?:please[, ]+)?(?:do|run|start|perform|get|give me) (?:a|one|the) fable review"
    r"(?: (?:please|on this|for this|of this|too|as well|now))?[.!]*")

def owner_round(ref,key,number,seen):
    """Resolve identity only. Leave explicit permission and export checks intact."""
    app,_,native=ref.partition(':')
    ai={'codex':'codex','claude':'claude','antigravity':'gemini'}.get(app)
    if not ai or not re.fullmatch(IDENT,native):
        return False
    try:
        entries=json.loads(REGISTRY.read_text())['edits']
        if [k for k,v in entries.items() if v.get('wake')==native] != [key]:
            return False
        row=entries[key]
        share=row.get('share',{})
        since=row.get('round_since',share.get('started',row.get('review_event')))
        return (row['ai']==ai and row['job']==key and row['owner']==hashlib.sha256(native.encode()).hexdigest()
                and row['state'] in ('active','review','checked','returning','with-dan')
                and type(row['round']) is int and row['round']==number
                and (not share or share['round']==number)
                and 0<row['request_at']<=since<=seen)
    except (OSError,ValueError,TypeError,KeyError,AttributeError):
        return False

def registered_scope(ref,base,title,key,number):
    """A named edit may use a human title. Resolve identity, never permission,
    from the owner's explicit project file and the native edit registry together.
    """
    if not ref.startswith('codex:') or not base or not scope_round(base,number):
        return False
    if re.search(r'(?i)\br(?:ound[ -]*)?\d+\b',title) and not scope_round(title,number):
        return False
    if not re.search(r'(?i)\b(?:start|begin|resume|continue)\b',base):
        return False
    paths=re.findall(r'(?im)^\s*(/[^\r\n]+?\.md)\\?\s*$',base)
    if len(paths)!=1:
        return False
    try:
        native=ref.partition(':')[2]
        entries=json.loads(REGISTRY.read_text())['edits']
        owners=[k for k,v in entries.items() if v.get('wake')==native]
        if owners!=[key]:
            return False
        row=entries[key]
        if (row.get('ai')!='codex' or row.get('job')!=key or row.get('round') not in (None,number)
                or row.get('state') not in ('active','review','with-dan','resumed')):
            return False
        path=Path(paths[0]).resolve(strict=True)
        if (PROJECTS.resolve() not in path.parents or 'handoff' not in path.name.lower()
                or not path.is_file() or path.stat().st_size>1000000):
            return False
        spec=path.read_text()
        jobs=re.findall(r'\beditcap\.py\s+acquire\s+([A-Z0-9-]+)\b',spec)
        routes=re.findall(r'\beditroute\.py\s+pick\s+([A-Z0-9-]+)\b[^\n`]*?--round[ =]+(\d+)\b',spec)
        return set(jobs)=={key} and set(routes)=={(key,str(number))}
    except (OSError,ValueError,TypeError,KeyError,AttributeError):
        return False

def scope_round(text,number):
    return set(re.findall(r'(?i)(?<![a-z0-9])r(?:ound[ -]*)?(\d+)(?![0-9])',text))=={str(number)}

def find_request(ref,key,number,now=None,*,pair_context=False):
    title,turns=native_turns(ref)
    current=time.time() if now is None else now
    if not re.fullmatch(r'[A-Z0-9-]+',key) or type(number) is not int or number<1:
        raise ValueError('Exact job ID and round required')
    # Use the task's actual job identity. Round changes in later owner turns
    # supersede approvals for earlier exports, even if the sidebar title is old.
    base=turns[0][1] if turns else ''
    has_key=lambda t: re.search(r'(?i)(?<![A-Z0-9-])'+re.escape(key)+r'(?![A-Z0-9-])',t) is not None
    rounds=lambda t: [int(m) for m in re.findall(r'(?i)(?<![A-Z0-9])r(?:ound[ -]*)?(\d+)(?![0-9])',t)]
    initial=rounds(base) if has_key(base) else []
    if not initial and has_key(title):
        initial=rounds(title)
    if not initial and registered_scope(ref,base,title,key,number):
        initial=[number]
    current_round=initial[0] if initial else None
    paired=None
    candidate=None
    relative_open=False
    for i,(step,text,seen) in enumerate(turns):
        if candidate is None: paired=None
        explicit=rounds(text) if has_key(text) else []
        # A new, one-use, conditional owner turn after review feedback. Do not
        # interpret questions, standing rules or a pre-approval as a rejection.
        if (initial and i and 0<=current-seen<=7*86400 and
            re.fullmatch(r"(?i)\s*(?:okay[,]?\s+)?this time you(?:'re| are) authorized for a second fable review if it fails the first time and you need a second one[.!\s]*",text)):
            failed=failed_comparison_before(ref,key,seen)
            if failed and current_round==failed[0] and any(
                    failed[1]<stamp<seen and re.search(r"(?i)\b(?:do not work|does not work|reject|replace|fix)\b",msg)
                    for _,msg,stamp in turns[:i]):
                current_round=failed[0]+1
                candidate=None
                relative_open=True
                if current_round==number:
                    candidate={'ref':ref,'step':step,'request_sha256':hashlib.sha256(text.encode()).hexdigest(),
                               'job':key,'round':number,'correcting_rejection':failed[2]}
            continue
        if i and re.search(r'(?i)\b(?:okay[ ,]*)?(?:start |begin |for (?:the )?|the )?next round\b',text) and current_round is not None:
            # A follow-up go-ahead for the same already requested next round
            # does not advance the round a second time.
            prior=prior_codex_review(ref,key,seen)
            if prior is not None and prior>=current_round and not explicit:
                current_round=prior+1
                candidate=None
                relative_open=True
            elif not relative_open:
                current_round+=1
                candidate=None
                relative_open=True
        elif explicit and len(set(explicit))==1:
            if current_round!=explicit[0]:
                candidate=None
                relative_open=False
            current_round=explicit[0]
        plain=text.strip().replace('’', "'")
        # No job code in a human-readable title or opening message. Bind a
        # direct request at its own timestamp, never at the time of a retry.
        direct=DIRECT_REVIEW.fullmatch(plain) or BARE.fullmatch(plain)
        bound=False
        if direct and not initial:
            candidate=paired=None
            if not owner_round(ref,key,number,seen):
                continue
            current_round=number
            bound=True
        # Never resurrect a prior grant once the task moves to a different round.
        if current_round!=number:
            candidate=None
            continue
        if NEGATIVE.search(plain) or DENY.search(plain):
            candidate=None
            continue
        if CONDITIONAL.search(text) or QUESTION.search(text):
            continue
        pair=PAIR.fullmatch(plain)
        if (pair or POSITIVE.search(plain) or BARE.fullmatch(plain)) and (scope(text,key,number) or initial or bound):
            if not 0<=current-seen<=7*86400:
                continue
            # A follow-through direction can confirm the first use of an
            # explicit pair. A limit of one, a changed round, or any intervening
            # denial cancels this connection. Never add the two budgets.
            if (candidate and candidate.get('exports')==2 and not pair
                    and re.search(r"(?i)\b(?:once|after) (?:that|it|the review) passes\b",plain)
                    and not re.search(r"(?i)\b(?:only|one|single|just once|no more|instead|limit|restrict|stop|revoke|cancel|last review)\b",plain)):
                paired=(candidate,seen)
            else:
                paired=None
            candidate={'ref':ref,'step':step,'request_sha256':hashlib.sha256(text.encode()).hexdigest(),
                       'job':key,'round':number}
            if pair:
                candidate['exports']=2

    if not candidate:
        raise ValueError('No current, explicit owner Fable request for this job and round'
                         + (' (native job or round unresolved)' if current_round!=number else ' (check wording or revocation)'))
    if pair_context:
        return candidate,paired
    return candidate

def corrected_export(ledger,request,paired,path,sha):
    """Charge a verified, failed first use against the explicit pair, once.
    Keep the failed comparison's immutable ticket. No retries or same bytes.
    """
    root=Path(ledger)/'fable-explicit-spent'
    marker=root/digest(request)
    if not paired or not marker.exists():
        return request
    pair,seen=paired
    try:
        receipt=json.loads(marker.read_text())
        proof=receipt['proof']
        if (not pair.get('exports')==2 or (root/digest(pair)).exists()
                or marker.with_suffix('.launched').read_text()!=receipt['ticket']
                or proof['request_id']!=digest(request) or proof['sha256']==sha
                or any(proof[k]!=v for k,v in request.items())
                or Path(proof['source']).name!=path.name
                or Path(proof['source']).parent.parent!=path.parent.parent):
            return request
        # Require exactly one comparison on this job/round since the owner
        # asked to proceed, with a start and a verified negative end.
        records=[]
        with (Path(ledger)/'launches.jsonl').open() as stream:
            for line in stream:
                if request['job'] not in line:continue
                r=json.loads(line)
                if (r.get('job','').split(' ')[0]==request['job'] and r.get('round')==request['round']
                        and r.get('model','').startswith('claude-fable-') and parse_time(r['time'])>=seen):
                    records.append(r)
        if len(records)!=2:return request
        a,b=records
        if (a['stage']=='start' and b['stage']=='end' and a['launch']==b['launch']
                and b['verdict']=='DOES NOT SHIP' and not b.get('error')
                and all(r['provider']=='claude-max' and r['file']==proof['source']
                        and r['reason']=='comparison' and r['sha256']==proof['sha256'] for r in records)):
            return dict(pair,ordinal=2)
    except (OSError,KeyError,ValueError,TypeError):
        pass
    return request

def make_proof(ref,key,number,sha,source,ledger):
    path=Path(source).resolve(strict=True)
    if not path.is_file() or not re.fullmatch(r'[0-9a-f]{64}',sha or ''):
        raise ValueError('Exact export required')
    # Source must be the actual job/round file, not a different video with a copied title.
    parents=path.parents
    root=next((p for p in parents if p.name.upper()==key),None)
    if root is None or not any(re.fullmatch(r'(?i)r(?:ound)?'+str(number),p.name) for p in parents if p!=root and root in p.parents):
        raise ValueError('Fable export must belong to the named job and round')
    if file_digest(path)!=sha:
        raise ValueError('Exact export SHA256 changed')
    request,paired=find_request(ref,key,number,pair_context=True)
    request=corrected_export(ledger,request,paired,path,sha)
    if request.get('correcting_rejection')==sha:
        raise ValueError('A failed comparison requires a changed export')
    if request.get('exports')==2 and not request.get('ordinal'):
        # A pair is a ceiling, not a retry instruction. One separately invoked
        # comparison per distinct export. Never fall back to an older turn.
        first=Path(ledger)/'fable-explicit-spent'/digest(request)
        if first.exists():
            prior=json.loads(first.read_text())['proof']
            if (not first.with_suffix('.launched').is_file() or prior['sha256']==sha
                    or prior['request_id']!=digest(request)):
                raise ValueError('First comparison is pending or this export was already used')
            request['ordinal']=2
    proof=dict(request,sha256=sha,source=str(path))
    proof['request_id']=digest(request)
    if (Path(ledger)/'fable-explicit-spent'/proof['request_id']).exists():
        raise ValueError('This owner Fable request has already been used')
    return proof

def recheck(proof,ledger):
    actual=make_proof(proof['ref'],proof['job'],proof['round'],proof['sha256'],proof['source'],ledger)
    if actual!=proof:
        raise ValueError('Fable owner request or exact export changed')
    return actual

def reserve(proof,ledger):
    recheck(proof,ledger)
    root=Path(ledger)/'fable-explicit-spent'
    root.mkdir(mode=0o700,parents=True,exist_ok=True)
    ticket=uuid.uuid4().hex
    marker=root/proof['request_id']
    try:
        with os.fdopen(os.open(marker,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w') as f:
            json.dump({'proof':proof,'ticket':ticket,'expires':time.time()+180},f)
    except FileExistsError:
        raise ValueError('This owner Fable request has already been used')
    return ticket

def check_reserved(proof,ticket,ledger,source,sha,job,number):
    try:
        if not re.fullmatch(r'[a-f0-9]{64}',proof['request_id']) or not re.fullmatch(r'[a-f0-9]{32}',ticket):
            return False
        m=json.loads((Path(ledger)/'fable-explicit-spent'/proof['request_id']).read_text())
        valid=(m['proof']==proof and m['ticket']==ticket and m['expires']>=time.time()
                and proof['sha256']==sha and proof['source']==str(Path(source).resolve())
                and proof['job']==job.split()[0].upper() and proof['round']==number
                and file_digest(source)==sha)
        if not valid:
            return False
        # The same reservation cannot authorize a second packet or copied permit.
        consumed=Path(ledger)/'fable-explicit-spent'/(proof['request_id']+'.launched')
        with os.fdopen(os.open(consumed,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600),'w') as f:
            f.write(ticket)
        return True
    except (OSError,KeyError,ValueError,TypeError):
        return False

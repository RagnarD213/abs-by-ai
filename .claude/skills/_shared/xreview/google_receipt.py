"""Verify the local subscription CLI receipt when compact JSON lacks routing fields.

Only the conversation created for the current launch. Require the exact report and
file digest, matching backend response, model, consumer subscription and launch.
A supplied conflicting identity is always an error. Never modify a stored report.
"""
import hashlib,json,re,sqlite3
from pathlib import Path

def check(ok):
    if not ok:raise ValueError("Incomplete or conflicting Google subscription review evidence")

def canonical_response(value):
    if isinstance(value,str):value=json.loads(value)
    check(isinstance(value,dict) and 'verdict' in value and 'evidence' in value)
    return json.dumps(value,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode()

def read_proof(log,sha,expected,model,root=None):
    text=log.read_text(errors='replace')
    check(re.fullmatch('[a-f0-9]{64}',sha))
    check(re.search(r'authMethod=consumer, quotaProject=\s*$',text,re.M))
    check(re.findall(r'Print mode: starting .*?model="([^"]+)"',text)==[model])
    ids=re.findall(r'Created conversation ([a-f0-9-]{36}) ',text)
    check(len(ids)==1 and 'Stream goroutine exited for '+ids[0] in text)
    cid=ids[0]
    root=root or Path.home()/'.gemini/antigravity-cli/conversations'
    p=root/(cid+'.db')
    check(p.is_file() and not p.is_symlink())
    with sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True) as db:
        check(db.execute('select distinct cascade_id from trajectory_meta').fetchall()==[(cid,)])
        start=db.execute('select step_payload from steps where idx=0').fetchone()[0]
        check(('SHA256 '+sha+'.').encode() in start)
        generation=db.execute('select data from gen_metadata order by idx desc limit 1').fetchone()[0]
        meta,payload=db.execute('select metadata,step_payload from steps where step_type=15 and status=3 order by idx desc limit 1').fetchone()
    # Model selector in the service's final generation record, field 28.
    codes=re.findall(rb'\xe2\x01(.)([a-z][a-z0-9-]{5,62})',generation[:8192])
    check([k.decode()for b,k in codes if b[0]==len(k)]==[model])
    replies=re.findall(r'https://(?:daily-)?cloudcode-pa\.googleapis\.com/v1internal:streamGenerateContent\?alt=sse Trace: (0x[a-f0-9]+) ResponseID: (\S+)',text)
    bound=[(t,i)for t,i in replies if i.encode() in meta and i.encode() in generation and t[2:].encode() in generation]
    check(len(set(bound))==1)
    found=False
    report=canonical_response(expected)
    for m in re.finditer(rb'\{"',payload):
        try:record,_=json.JSONDecoder().raw_decode(payload[m.start():].decode(errors='replace'))
        except ValueError:continue
        if isinstance(record,dict) and 'verdict' in record and canonical_response(record)==report:
            found=True
            break
    check(found)
    return dict(conversation_id=cid,model=codes[0][1].decode(),provider='google-antigravity',
        evidence=dict(source='Antigravity CLI. Exact conversation, consumer service response, final generation and report.',
        conversation_id=cid,sha256=sha,access='consumer',model=model,
        host='cloudcode-pa.googleapis.com',proof_response=hashlib.sha256(bound[-1][1].encode()).hexdigest(),
        final_generation=hashlib.sha256(generation).hexdigest(),report=hashlib.sha256(report).hexdigest()))

def supplement(event,rec,log,model):
    check(event.get('status')=='SUCCESS' and rec['quota']['access']=='consumer' and rec['quota']['model']==model)
    fields=read_proof(log,rec['sha256'],event['response'],model)
    for d in (event,event.get('metadata') or {}):
        for key in ('model','model_id','provider','conversation_id'):
            if key in d:
                valid=('google-antigravity','antigravity') if key=='provider' else (fields['model' if key=='model_id' else key],)
                check(d[key] in valid)
    rec['google_receipt']=fields.pop('evidence')
    return dict(event,**fields)

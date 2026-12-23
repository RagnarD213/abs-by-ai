from pathlib import Path
import subprocess,json,os,tempfile,re
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];BASE='895c2aa98436bb5fb3062dbbfd7ccfee222e131c';BRANCH='refs/heads/codex/ds47-vtaper-r4'
def git(args,data=None,env=None):return subprocess.check_output(['git']+args,input=data,cwd=R,env=env)
def old(f):return git(['show',BASE+':'+f]).decode()
record=W/'records/git-review-record.json'
if record.exists():
 j=json.loads(record.read_text());assert git(['rev-parse',BRANCH]).decode().strip()==j['commit'];print('PRIVATE_COMMIT_ALREADY',j['commit']);raise SystemExit(0)
files={}
for p in (R/'.claude/skills/shorts/reference/ds47-r4').rglob('*'):
 if p.is_file() and not p.name.startswith('._') and '__pycache__' not in p.parts:files[str(p.relative_to(R))]=p.read_bytes()
for f in ['Docs/DS47_R4_INTRO_REVIEW_20261026.md','Handoffs/video-editing/DS-47-the-only-2-exercises-you-need-for-a-v-taper.md']:files[f]=(R/f).read_bytes()
f='Handoffs/video-editing/jobs.json';j=json.loads(old(f));now=json.loads((R/f).read_text());mine=next(x for x in now['jobs'] if x['id']=='DS-47');j['jobs']=[mine if x['id']=='DS-47' else x for x in j['jobs']];files[f]=(json.dumps(j,ensure_ascii=False,indent=1)+'\n').encode()
f='Handoffs/video-editing/00-MASTER.md';a=old(f);line=next(x for x in (R/f).read_text().splitlines() if x.startswith('| [DS-47]'));files[f]=re.sub(r'^\| \[DS-47\].*$',lambda m:line,a,flags=re.M).encode()
f='AI_COORDINATION.md';a=old(f);line=next(x for x in (R/f).read_text().splitlines() if x.startswith('**DS-47 R4 '));assert len([x for x in a.splitlines() if 'DS-47' in x])==1;files[f]=re.sub(r'^.*DS-47.*$',lambda m:line,a,flags=re.M).encode()
f='Docs/DAN_DECISIONS.md';a=old(f);a='\n'.join(x for x in a.split('\n') if re.search(r'V-Taper Exercises SFC R[234]',x) is None);line=next(x for x in (R/f).read_text().splitlines() if 'V-Taper Exercises SFC R4 (' in x);a=a.replace('# Dan\'s decisions\n','# Dan\'s decisions\n\n'+line+'\n',1);files[f]=a.encode()
index_before=git(['diff','--cached','--binary']);fd,tmp=tempfile.mkstemp(prefix='ds47-r4-private-index-');os.close(fd);os.unlink(tmp);env=dict(os.environ,GIT_INDEX_FILE=tmp)
try:
 git(['read-tree',BASE],env=env)
 for f,b in sorted(files.items()):
  blob=git(['hash-object','-w','--stdin'],b).decode().strip();git(['update-index','--add','--cacheinfo','100644',blob,f],env=env)
 tree=git(['write-tree'],env=env).decode().strip();commit=git(['commit-tree',tree,'-p',BASE],b'DS47 R4: checked enlarged Photo D intro with straight arrows and mirrored V guides\n').decode().strip();git(['update-ref',BRANCH,commit,'0'*40])
 record.write_text(json.dumps({'branch':BRANCH,'commit':commit,'parent':BASE,'files':sorted(files),'shared_index_unchanged':index_before==git(['diff','--cached','--binary']),'scope':'Own DS47 rows reconstructed on private R3 parent, new R4recipe/evidence and receipt. No media, secrets or unrelated working changes. Local only; no public push.'},indent=2)+'\n');print('PRIVATE_COMMIT',commit)
finally:Path(tmp).unlink(missing_ok=True)

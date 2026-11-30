import hashlib, importlib.util, io, json, pathlib, sys, urllib.request
import openpyxl

repo=pathlib.Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI')
w=pathlib.Path('/Volumes/Expansion/_edit_work/REALDEMOS-B04'); r=w/'installation-20261130'
assert (r/'live-verification.json').exists()
filing=json.loads((r/'filing-verification.json').read_text())
assert filing['all_sha256_reread']
cli=repo/'.claude/skills/_shared/cliplib/clip_library.py';sys.path.insert(0,str(cli.parent))
spec=importlib.util.spec_from_file_location('clip_library',cli);lib=importlib.util.module_from_spec(spec);spec.loader.exec_module(lib)
with lib.catalog_lock():
    cat=lib.load();sid=cat['sheet_id']
token=lib.drive_token()
req=urllib.request.Request('https://www.googleapis.com/drive/v3/files/'+sid+'/export?mimeType=application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',headers={'Authorization':'Bearer '+token})
with urllib.request.urlopen(req,timeout=60) as response:data=response.read()
book=openpyxl.load_workbook(io.BytesIO(data),read_only=True,data_only=True)
rows=[tuple(str(c) for c in row) for sheet in book for row in sheet.iter_rows(values_only=True)]
registered=json.loads((r/'REGISTERED-APPROVED-ASSETS.json').read_text())
for eid,rec in registered.items():
    assert any(rec['library_id'] in row and rec['drive_id'] in ' '.join(row) for row in rows),(eid,'missing human catalog row')
(r/'human-catalog-readback.json').write_text(json.dumps({'sheet_id':sid,'readback_export_sha256':hashlib.sha256(data).hexdigest(),'verified_library_ids':[v['library_id'] for v in registered.values()]},indent=2)+'\n')
clear=json.loads((w/'ready-for-review.json').read_text()); copies=json.loads((w/'proposed-library-copy.json').read_text())
with lib.catalog_lock():
    index=repo/'Media/exercise-demos/real/LIBRARY.md';text=index.read_text()
    for e in copies:
        eid=e['id'];rec=registered[eid];q=clear['quality'][eid]['source'][0]
        if f'| {eid} |' not in text:
            text+=f"\n| {eid} | {e['name']} | {clear['files'][eid]['duration']:.3f} | {q['clip']} f{q['src_first_frame']}-{q['src_last_frame']}; final {rec['library_id']} | {clear['files'][eid]['master_sha256']} | {clear['files'][eid]['app_sha256']} | installed 2026-11-30 (Batch 4, Dan-approved including pull-up crop) |\n"
    index.write_text(text)
replacements={
 'Five gym demos for your review':'Five approved gym demos',
 'Review the video and proposed exercise-library copy together. These are future library additions. After your approval, the demos will be stored for the later library rollout.':'Dan approved all five videos and their exercise-library copy on November 30, 2026, including the pull-up camera crop. All five exercise entries and demos are now installed in the <a href="https://absbyai.com/">live app</a>.',
 '<h2>Your decisions</h2><ol><li><strong>Assisted pull-up:</strong> check the original camera crop at the top of the reps. Accept this footage or request a new take.</li><li><strong>All five:</strong> approve the narration, form shown and proposed copy, or give changes by exercise name.</li></ol>':'<h2>Approved and installed</h2><p>The approved videos and copy below are retained as the review record. No approval is outstanding.</p>',
 'Review whether you accept it or want a new take.':'Dan explicitly accepted this original camera crop on November 30, 2026.',
 'Proposed library copy':'Approved library copy',
 'Download the proposed entries':'Download the approved entries',
 'Draft copy, awaiting your review.':'Approved and installed November 30, 2026.'}
for path in [w/'review/index.html',w/'make_review.py']:
    text=path.read_text()
    for old,new in replacements.items():
        text=text.replace(old,new)
    path.write_text(text)
for p in [w/'NEW-LIBRARY-ENTRIES.js',w/'review/NEW-LIBRARY-ENTRIES.js']:
    if p.exists():
        text=p.read_text();text='// Approved and installed by Dan, 2026-11-30; pull-up original camera crop accepted.\n'+text
        p.write_text(text)
state={'job':'REALDEMOS-B04','phase':'approved and installed','date':'2026-11-30','approval':json.loads((r/'approval.json').read_text()),'masters':registered,'live_verification':'installation-20261130/live-verification.json','filing_verification':'installation-20261130/filing-verification.json'}
(w/'INSTALLATION-STATUS.json').write_text(json.dumps(state,indent=2)+'\n')
# Preserve final installation receipts and status in both checked archives.
import shutil
for dest in [pathlib.Path(filing['archive']),pathlib.Path(filing['backup'])]:
    shutil.copytree(r,dest/'installation-20261130',dirs_exist_ok=True,copy_function=shutil.copyfile)
    for rel in ['INSTALLATION-STATUS.json','review/index.html','review/NEW-LIBRARY-ENTRIES.js','make_review.py','NEW-LIBRARY-ENTRIES.js']:
        shutil.copyfile(w/rel,dest/rel)
    hashes={str(p.relative_to(dest)):hashlib.sha256(p.read_bytes()).hexdigest() for p in dest.rglob('*') if p.is_file() and p.name!='SHA256.json'}
    (dest/'SHA256.json').write_text(json.dumps(hashes,indent=2)+'\n')
    for rel,digest in hashes.items():assert hashlib.sha256((dest/rel).read_bytes()).hexdigest()==digest,rel
print('Verified human catalog readback, installed index, approved page and both archive manifests.')

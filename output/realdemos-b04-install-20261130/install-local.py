import hashlib, json, pathlib, re, subprocess

root = pathlib.Path(__file__).resolve().parents[2]
receipt = pathlib.Path(__file__).resolve().parent
copies = json.loads((receipt / 'approved-copy.json').read_text())
clearance = json.loads((receipt / 'review-clearance.json').read_text())
approval = {'job':'REALDEMOS-B04', 'date':'2026-11-30', 'by':'Dan',
    'exact':"These are approved, including the pull-up crop. Go ahead and install everything in the app.",
    'scope':'All five final demos and proposed exercise-library entries; pull-up original camera crop explicitly accepted.',
    'files':clearance['files'], 'copy':copies}
(receipt / 'approval.json').write_text(json.dumps(approval, indent=2)+'\n')
asset_rows = {}
for entry in copies:
    eid = entry['id']
    rows = {}
    for ext in ['mp4', 'jpg']:
        dest = root / 'public/exercise-demos' / f'{eid}.{ext}'
        assert not dest.exists(), f'Already present: {dest}'
        src = f'm2:/Volumes/Expansion/_edit_work/REALDEMOS-B04/out/{eid}/{eid}.{ext}'
        subprocess.run(['scp','-q',src,str(dest)],check=True)
        digest = hashlib.sha256(dest.read_bytes()).hexdigest()
        if ext == 'mp4':
            assert digest == clearance['files'][eid]['app_sha256'], eid
        rows[ext] = {'sha256':digest, 'bytes':dest.stat().st_size}
    asset_rows[eid] = rows
(receipt/'installed-local-assets.json').write_text(json.dumps(asset_rows,indent=2)+'\n')
library = root / 'public/exercises.js'
text = library.read_text()
assert all(f"id: '{e['id']}'" not in text for e in copies)
parts = ['  // Approved real-footage gym demos, Batch 4 (Dan, 2026-11-30).']
for e in copies:
    vals = [f'{k}: {json.dumps(v, ensure_ascii=False)}' for k,v in e.items()]
    parts.append('  { '+', '.join(vals[:5])+',\n    '+', '.join(vals[5:])+' },')
assert text.count('\n];') == 1
library.write_text(text.replace('\n];','\n\n'+'\n'.join(parts)+'\n];'))
page = root/'public/index.html'
text = page.read_text()
for name in ['EXERCISE_DEMO_IDS','EXERCISE_DEMO_REAL']:
    pattern = r'(const '+name+r' = new Set\(\[)([^\n]*)(\]\);)'
    match = re.search(pattern,text)
    assert match
    assert all("'"+e['id']+"'" not in match[2] for e in copies)
    text = text[:match.start()]+match[1]+match[2]+', '+', '.join("'"+e['id']+"'" for e in copies)+match[3]+text[match.end():]
page.write_text(text)
print('Installed five approved entries, ten app assets, and both demo sets. Exact app hashes match clearance.')

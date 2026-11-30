import hashlib, importlib.util, json, pathlib, shutil, subprocess, sys

repo = pathlib.Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI')
w = pathlib.Path('/Volumes/Expansion/_edit_work/REALDEMOS-B04')
receipt = w/'installation-20261130'
receipt.mkdir(exist_ok=True)
approval = json.loads((receipt/'approval.json').read_text())
clear = json.loads((w/'ready-for-review.json').read_text())
cli = repo/'.claude/skills/_shared/cliplib/clip_library.py'
sys.path.insert(0,str(cli.parent))
spec = importlib.util.spec_from_file_location('clip_library',cli)
lib = importlib.util.module_from_spec(spec);spec.loader.exec_module(lib)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
registered = {}
for entry in approval['copy']:
    eid=entry['id']; folder=w/'out'/eid; master=folder/(eid+'-REAL-1080.mp4')
    assert sha(master)==clear['files'][eid]['master_sha256']
    assert sha(folder/(eid+'.mp4'))==clear['files'][eid]['app_sha256']
    shot=clear['quality'][eid]['source'][0]
    with lib.catalog_lock():
        cat=lib.load(); source=next(c for c in cat['clips'] if c['id']==shot['clip'])
    src=dict(source['source'])
    src['in']=source['source']['in']+shot['src_in']
    src['out']=source['source']['in']+shot['src_out']
    metadata={'exercise':entry['name'],'aliases':[eid,entry['name']],
      'equipment':source.get('equipment','gym machine'),'favorite':True,
      'intended_use':'correct demonstration','source':src,
      'source_range_key':'REALDEMOS-B04-approved:'+eid+':'+clear['files'][eid]['master_sha256'],
      'grade':{'description':'Approved Color C source grade; approved hip-thrust shadow lift retained where applicable. No regrade at installation.', 'source_shots':clear['quality'][eid]['source'],'final_filter':clear['quality'][eid]['filter']},
      'approval':{**approval,'exercise':entry['name']},
      'checks':{'independent_report':clear['quality'][eid]['independent_report'],'independent_report_sha256':clear['quality'][eid]['independent_report_sha256'],'master_sha256':clear['files'][eid]['master_sha256'],'app_sha256':clear['files'][eid]['app_sha256']}}
    mp=receipt/(eid+'-metadata.json');mp.write_text(json.dumps(metadata,indent=2)+'\n')
    subprocess.run(['python3',str(cli),'add',str(master),'--kind','real','--slug','trainer-'+eid+'-real-b04','--description','Dan demonstrates '+entry['name']+' with approved real filmed reps and cloned form narration.','--category','dan-filmed','--people','dan','--status','used-final','--used-in','app trainer','--tags','exercise-demo','real-demo-v1','batch4',eid,'--metadata',str(mp)],check=True,cwd=repo)
    with lib.catalog_lock():
        cat=lib.load(); rec=next(c for c in cat['clips'] if c.get('source_range_key')==metadata['source_range_key'])
        source=next(c for c in cat['clips'] if c['id']==shot['clip'])
        source['status']='used-final'
        source['used_in']=list(dict.fromkeys(source.get('used_in',[])+['app trainer']))
        source['intended_use']='correct demonstration'
        source.setdefault('approval',{})['batch4_final_use']={'by':'Dan','date':'2026-11-30','exact':approval['exact'],'selected_source_shots':clear['quality'][eid]['source'],'pullup_crop_accepted':eid=='assisted-pullup'}
        lib.save(cat)
    local=lib.LIB/rec['library_path']; assert sha(local)==clear['files'][eid]['master_sha256']
    remote=subprocess.run([lib.RCLONE,'lsjson',lib.DRIVE_REMOTE+rec['library_path'],'--stat','--hash','--drive-root-folder-id='+lib.DRIVE_ROOT],capture_output=True,text=True,check=True)
    drive=json.loads(remote.stdout)
    assert drive['Size']==local.stat().st_size
    assert drive['Hashes']['sha256']==sha(local)
    assert drive['Hashes']['md5']==hashlib.md5(local.read_bytes()).hexdigest()
    assert drive['ID']==rec['drive_id']
    registered[eid]={'library_id':rec['id'],'source_id':shot['clip'],'library_path':rec['library_path'],'drive_id':rec['drive_id'],'master_sha256':sha(local),'drive_sha256_verified':drive['Hashes']['sha256'],'drive_md5_verified':drive['Hashes']['md5'],'source_shots':clear['quality'][eid]['source']}
    (receipt/'REGISTERED-APPROVED-ASSETS.json').write_text(json.dumps(registered,indent=2)+'\n')
    print('VERIFIED',eid,rec['id'],'local SHA256 and Drive MD5',flush=True)
subprocess.run(['python3',str(cli),'sheet'],cwd=repo,check=True)
archive=repo/'Media/exercise-demos/real/b04-approved-r1'
shutil.copytree(w,archive,dirs_exist_ok=True,copy_function=shutil.copyfile)
hashes={str(p.relative_to(archive)):sha(p) for p in archive.rglob('*') if p.is_file() and p.name!='SHA256.json'}
(archive/'SHA256.json').write_text(json.dumps(hashes,indent=2)+'\n')
for rel,digest in hashes.items():assert sha(archive/rel)==digest,rel
backup=pathlib.Path('/Volumes/Extreme/_edit_work/REALDEMOS-B04-approved-archive')
shutil.copytree(archive,backup,dirs_exist_ok=True,copy_function=shutil.copyfile)
for rel,digest in hashes.items():assert sha(backup/rel)==digest,rel
summary={'archive':str(archive.resolve()),'backup':str(backup),'file_count':len(hashes),'all_sha256_reread':True,'masters':registered,'generated_ai_video_outputs':0,'sheet_refreshed':True}
(receipt/'filing-verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print('FILING VERIFIED',len(registered),'approved masters',len(hashes),'archive files on both drives',flush=True)

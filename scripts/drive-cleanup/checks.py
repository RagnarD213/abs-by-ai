from reclaim import *

def live(job,folder):
    guard(job,folder)
    q=Path('/tmp/absbyai-renderq')
    for p in list((q/'queue').glob('*.json'))+list((q/'slots').glob('*.json')):
        data=json.loads(p.read_text())
        if data.get('group')==job or str(folder) in str(data):
            try:os.kill(data['pid'],0)
            except ProcessLookupError:continue
            raise ValueError('render '+str(p))
    require(str(folder) not in (REPO/'AI_COORDINATION.md').read_text(),'board')
    reviews=HOME/'Library/Application Support/AbsByAI Review Hub/pages'
    require(reviews.is_dir(),'reviews unavailable')
    for p in reviews.glob('*.json'):
        row=json.loads(p.read_text())
        root=Path(row['root'])
        manifest=reviews.parents[1]/'AbsByAI Reviews'/p.stem/'manifest.json'
        require(folder not in root.parents and root!=folder,'review root')
        if manifest.exists():
            for entry in json.loads(manifest.read_text()).get('files',[]):
                require(str(folder) not in str(root/entry['path']),'review file')
    queue=HOME/'.absbyai-batch/snapshot.json'
    for batch in json.loads(queue.read_text())['batches'].values():
        for row in batch['jobs'].values():
            if row['id']==job:require(row['status'] not in ('queued','active','running','waiting','paused','starting','blocked'),'batch')
    return True

def both(job,folder):
    live(job,folder)
    r=subprocess.run(['ssh','-oBatchMode=yes','-oConnectTimeout=4','m6',
                      'cd ~/.absbyai-space && python3 checks.py'],input=json.dumps([job,str(folder)]),text=True,timeout=45,check=True,capture_output=True)
    require(r.stdout.strip()=='ok','peer busy')

if __name__=='__main__':
    job,path=json.load(sys.stdin)
    live(job,Path(path))
    print('ok')

"""Install only this Mac's two-minute observer. Start in preview mode."""
from pathlib import Path
import json,os,plistlib,subprocess,sys,time,hashlib,uuid
from watch import ROOT,HOME,HOST,save,read,REPO
LABEL='com.absbyai.edit-watch'
DOMAIN='gui/'+str(os.getuid())
PLIST=HOME/'Library/LaunchAgents'/(LABEL+'.plist')

def main():
    os.umask(0o077)
    ROOT.mkdir(mode=0o700,exist_ok=True)
    if sys.argv[1:]==['enable']:
        path=ROOT/('snapshot.json' if HOST=='m2' else 'preview.json')
        preview=read(path,{})
        if time.time()-preview.get('at',0)>300 or any('Recovery paused' in s for s in preview.get('alerts',[])):
            sys.exit('Preview missing or incomplete')
        (ROOT/'live').touch()
        subprocess.run(['launchctl','kickstart',DOMAIN+'/'+LABEL],check=True)
        return
    if sys.argv[1:] in (['disable'],['unrotate']):
        sys.path.insert(0,str(REPO/'.claude/skills/_shared/renderq'))
        import renderq as rq
        with rq._mutex():
            flags=rq._read(rq.DIR/'features.json')
            if flags.pop('edit_watch_rotation',False):
                flags.pop('fairness',None)
                rq._write(rq.DIR/'features.json',flags)
            (ROOT/'fairness.enabled').unlink(missing_ok=True)
        if sys.argv[1]=='unrotate':return
        (ROOT/'live').unlink(missing_ok=True)
        subprocess.run(['launchctl','bootout',DOMAIN+'/'+LABEL],check=False)
        PLIST.unlink(missing_ok=True)
        return
    if sys.argv[1:]==['rotate']:
        sys.path.insert(0,str(REPO/'.claude/skills/_shared/renderq'))
        import renderq as rq
        with rq._mutex():
            if any(s['held'] and s['info'].get('scheduler_version',0)<5 for s in rq.slot_states()) or any(
                    t.get('scheduler_version',0)<5 for t in rq._tickets()):
                sys.exit('Wait for pre-v5 renderers to drain.')
            flags=rq._read(rq.DIR/'features.json')
            if 'fairness' not in flags:
                # Pre-upgrade waiters also consult this file every admission.
                flags.update(fairness=True,edit_watch_rotation=True)
                rq._write(rq.DIR/'features.json',flags)
            (ROOT/'fairness.enabled').touch()
            if not rq.feature('fairness'):sys.exit('Explicit site override, no change')
        return
    if sys.argv[1:]!=['stage']:sys.exit('stage | enable | rotate | disable')
    config=json.load(sys.stdin)
    uuid.UUID(config['thread'])
    config.setdefault('bindings',{})
    config.setdefault('since',time.time())
    save(ROOT/'config.json',config)
    script=ROOT/'watch.py'
    tmp=ROOT/'watch.new'
    tmp.write_bytes(Path(__file__).with_name('watch.py').read_bytes())
    tmp.replace(script)
    data=dict(Label=LABEL,ProgramArguments=['/usr/bin/python3','-B',str(script),'tick'],
              StartInterval=120,RunAtLoad=True,ProcessType='Background',WorkingDirectory=str(ROOT),
              StandardOutPath=str(ROOT/'worker.log'),StandardErrorPath=str(ROOT/'worker.log'),
              EnvironmentVariables=dict(PATH='/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin'))
    if PLIST.exists():subprocess.run(['launchctl','bootout',DOMAIN+'/'+LABEL],check=False)
    PLIST.write_bytes(plistlib.dumps(data))
    subprocess.run(['launchctl','bootstrap',DOMAIN,str(PLIST)],check=True)
    print(HOST,hashlib.sha256(script.read_bytes()).hexdigest())
if __name__=='__main__':main()

"""Attach to host-specific writers without replacing local customizations."""
from pathlib import Path
import shutil, tempfile,os

def attach(root):
    root=Path(root)
    targets={
        '.claude/skills/_shared/cliplib/clip_library.py':[
         ('            fcntl.flock(handle, fcntl.LOCK_UN)', """
    # Refresh only after releasing the authoritative catalog and archive lock.
    if not os.environ.get('CLIPLIB_CATALOG_DIR'):
        try:
            import runpy
            runpy.run_path(str(HERE.parent/'deliver/assetbridge.py'))['event']('sync')
        except Exception as e:
            print('Library refresh pending:',e,file=sys.stderr)"""),
        ],
        '.claude/skills/client-vsl/tools/delivery_gate.py':[
         ('        manifest_path = evidence / "inputs.json"', """
        import runpy
        runpy.run_path(str(SKILLS/'_shared/deliver/assetbridge.py'))['run']('delivery', job, digest, video)"""),
        ],
    }
    for f,changes in targets.items():
        p=root/f
        text=p.read_text()
        for marker,extra in changes:
            if extra in text:continue
            if text.count(marker)!=1:raise RuntimeError('inspect changed writer '+f)
            text=text.replace(marker,marker+extra)
        if text==p.read_text():continue
        compile(text,f,'exec')
        backup=Path.home()/'.absbyai-library/backup'/f
        backup.parent.mkdir(parents=True,exist_ok=True)
        if not backup.exists():shutil.copy2(p,backup)
        fd,tmp=tempfile.mkstemp(dir=p.parent)
        with os.fdopen(fd,'w') as stream:stream.write(text)
        shutil.copymode(p,tmp)
        os.replace(tmp,p)

if __name__=='__main__':attach(Path(__file__).resolve().parents[4])

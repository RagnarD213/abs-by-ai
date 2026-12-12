"""Run independent absolute-frame chroma ranges, yielding the render slot at every checkpoint."""
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
sys.path.insert(0,str(Path(__file__).resolve().parent))
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'renderq'))
import keyonce
import renderq

def ranges(first,count,limit=150,pad=3):
    if first<0 or count<1 or limit<1 or pad<3:raise ValueError('invalid piece limits')
    end=first+count
    for start in range(first,end,limit):
        stop=min(start+limit,end)
        low=max(first,start-pad)
        yield dict(first=low,count=min(stop+pad,end)-low,keep=start,offset=start-low,length=stop-start)

def run(job,folder,first,count,inputs,params,build,verify,limit=150,pad=3,unit_seconds=0):
    """build(range_dict, empty_directory) creates a padded cache. verify checks every expected output."""
    if renderq.held_by_me() or os.environ.get('GATE_OFF')=='1':
        raise RuntimeError('Call the piece runner outside a render slot with the queue enabled')
    root=Path(folder)
    root.mkdir(parents=True,exist_ok=True)
    manifest=[]
    with (root/'pieces.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        for part in ranges(first,count,limit,pad):
            stamp=root/('frames-%d.done'%part['keep'])
            digest=keyonce.fingerprint(inputs,json.dumps([job,params,part],sort_keys=True))
            try:old=json.loads(stamp.read_text())
            except (FileNotFoundError,ValueError):old={}
            cache=root/old.get('cache','')
            if not (old.get('fingerprint')==digest and cache.parent==root and cache.is_dir() and verify(part,cache)):
                with renderq.slot('%s key %s +%s'%(job,part['keep'],part['length']),group=job,drives=[str(root)],unit=unit_seconds) as held:
                    if held is None:raise RuntimeError('no verified render slot')
                    cache=Path(tempfile.mkdtemp(prefix='part-',dir=root))
                    build(part.copy(),cache)
                    if not verify(part,cache):raise RuntimeError('incomplete keyed frames: '+str(part))
                    tmp=stamp.with_suffix('.tmp')
                    tmp.write_text(json.dumps(dict(cache=cache.name,fingerprint=digest,part=part)))
                    tmp.replace(stamp)
                    if unit_seconds and getattr(held,'info',{}).get('start') and __import__('time').time()-held.info['start']>unit_seconds:
                        unit_seconds=0  # no more borrowing after a slow piece
            manifest.append(dict(part,cache=str(cache)))
    return manifest

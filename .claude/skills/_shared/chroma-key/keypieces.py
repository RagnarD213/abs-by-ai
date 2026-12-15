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
import visible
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
        files=sorted(map(Path,inputs))
        fast=not os.getenv('EDIT_LEGACY_KEY')
        if fast:base,unchanged=visible.index_inputs(files)
        for part in ranges(first,count,limit,pad):
            stamp=root/('frames-%d.done'%part['keep'])
            raw=json.dumps([job,params,part],sort_keys=True)
            try:old=json.loads(stamp.read_text())
            except (OSError,ValueError):old={}
            if not isinstance(old,dict):old={}
            if fast:
                unchanged()
                digest=visible.identity([2,base,raw])
            else:digest=keyonce.fingerprint(files,raw)
            cache=root/str(old.get('cache',''))
            match=old.get('fingerprint')==digest
            if fast and old.get('fingerprint') and 'v' not in old:
                match=keyonce.fingerprint(files,raw)==old['fingerprint']
            good=False
            if (match and old.get('part')==part and cache.parent==root and cache.name.startswith('part-')
                    and not cache.is_symlink() and cache.is_dir()):
                try:good=verify(part,cache)
                except (ValueError,OSError,KeyError,TypeError,AssertionError):pass
            if not good:
                with renderq.slot('%s key %s +%s'%(job,part['keep'],part['length']),group=job,drives=[str(root)],unit=unit_seconds) as held:
                    if held is None:raise RuntimeError('no verified render slot')
                    cache=Path(tempfile.mkdtemp(prefix='part-',dir=root))
                    build(part.copy(),cache)
                    if not verify(part,cache):raise RuntimeError('incomplete keyed frames: '+str(part))
                    if fast:unchanged()
                    tmp=stamp.with_suffix('.tmp')
                    tmp.write_text(json.dumps(dict(cache=cache.name,fingerprint=digest,part=part,**({"v":2} if fast else {}))))
                    tmp.replace(stamp)
                    if unit_seconds and getattr(held,'info',{}).get('start') and __import__('time').time()-held.info['start']>unit_seconds:
                        unit_seconds=0  # no more borrowing after a slow piece
            if fast:unchanged()
            manifest.append(dict(part,cache=str(cache)))
    return manifest

def retained(job,folder,work,inputs,build,verify,limit=120,lookup=None,proof=None):
    """Reuse intersections regardless of edit order. Fills gaps plus temporal context only."""
    if not work:return []
    inputs=tuple(sorted(map(Path,inputs)))
    if not inputs:raise ValueError('missing calibrated input files')
    base,stable=visible.index_inputs(inputs)
    spans=[]
    for w in work:
        spec=w['source']
        stable()
        key=visible.identity([job,base,spec,w['pad']])
        root=Path(folder)/key
        root.mkdir(parents=True,exist_ok=True)
        with (root/'map.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            candidates=[]
            for path in root.glob('*/frames-*.done'):
                try:
                    data=json.loads(path.read_text())
                    p=data['part'];cache=path.parent/data['cache']
                    raw=json.dumps([job,spec,p],sort_keys=True)
                    if (data['v']==2 and data['fingerprint']==visible.identity([2,base,raw])
                            and cache.parent==path.parent and cache.name.startswith('part-')
                            and not cache.is_symlink() and not path.parent.is_symlink()
                            and p['keep']<w['end'] and p['keep']+p['length']>w['first']
                            and verify(p,cache)):
                        left,right=map(int,path.parent.name.split('-'))
                        if (p['first']==max(spec['take_first'],left-w['pad']) and left<right and
                                p['first']+p['count']==min(spec['take_end'],right+w['pad'])):
                            candidates.append(dict(p,keep=left,length=right-left,offset=left-p['first'],cache=str(cache)))
                except (OSError,ValueError,TypeError,KeyError,AssertionError):continue
            cursor=w['first']
            while cursor<w['end']:
                stable()
                hit=max((p for p in candidates if p['keep']<=cursor<p['keep']+p['length']),
                        key=lambda p:p['keep']+p['length'],default=None)
                if hit:
                    end=min(w['end'],hit['keep']+hit['length'])
                    spans.append(dict(at=w['at']+cursor-w['first'],first=cursor,end=end,cache=hit['cache'],offset=cursor-hit['first']))
                    cursor=end
                    continue
                end=min([cursor+limit,w['end']]+[p['keep'] for p in candidates if p['keep']>cursor])
                if end<=cursor:raise ValueError('invalid piece size')
                lo=max(spec['take_first'],cursor-w['pad']);hi=min(spec['take_end'],end+w['pad'])
                request=visible.provenance(job,spec,base,lo,hi,cursor,end,w['pad'])
                if not lookup:
                    restored=visible.fetch(job,root,request,verify)
                    if restored:
                        candidates.append(restored)
                        continue
                if lookup:
                    restored=lookup(spec,lo,hi,cursor,end)
                    if restored and restored['first']==lo and restored['count']==hi-lo and verify(
                            {k:v for k,v in restored.items() if k!='cache'},Path(restored['cache'])):
                        if restored['keep']==cursor and restored['length']==end-cursor:
                            candidates.append(restored)
                            continue
                # Build exactly one padded unit. Only its interior can be offered for reuse.
                unit=root/('%d-%d'%(cursor,end))
                rec=run(job,unit,lo,hi-lo,inputs,spec,build,verify,limit=hi-lo,pad=w['pad'])[0]
                if proof:visible.record(rec['cache'],request,proof(rec))
                candidates.append(dict(rec,keep=cursor,length=end-cursor,offset=cursor-lo))
    stable()
    return spans


def _ready(job,folder,work,inputs,build,verify,limit,proof):
    """Owner's native movie recipe. Emit every contiguous section, including split hits."""
    spans=retained(job,folder,work,inputs,build,verify,limit=limit,proof=proof)
    for span in spans:
        media=visible.native_file(Path(span['cache'])/'presenter.mov')
        span.update(path=str(media),sha=visible.sha(media))
    return spans


def layout(job,folder,shots,approved_end,inputs,build,verify,creative,limit=120,proof=None):
    """One owner. Module-level recipe callbacks must be picklable. No parallel editor."""
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    from copy import deepcopy
    if renderq.held_by_me() or os.environ.get('GATE_OFF')=='1':
        raise RuntimeError('plan outside render admission')
    work=visible.plan(shots,approved_end)
    if not work:return [],creative([])
    # Source-specific callbacks and inputs cannot carry across a take boundary.
    if len({visible.identity(w['source']) for w in work})!=1:
        raise ValueError('use one calibrated take per layout')
    args=job,folder,work,tuple(inputs),build,verify,limit,proof
    if os.getenv('EDIT_SERIAL_LAYOUT'):
        spans=_ready(*args)
        result=creative(deepcopy(work))
    else:
        with ProcessPoolExecutor(1,mp_context=get_context('spawn')) as pool:
            pending=pool.submit(_ready,*args)
            result=creative(deepcopy(work))
            spans=pending.result()
    parts=iter(spans)
    for w in work:
        cursor=w['first']
        while cursor<w['end']:
            p=next(parts,None)
            if not p or p['first']!=cursor or p['at']!=w['at']+cursor-w['first'] or not cursor<p['end']<=w['end']:
                raise ValueError('native timeline gap')
            if visible.sha(visible.native_file(p['path']))!=p['sha']:
                raise ValueError('changed final key')
            cursor=p['end']
    if next(parts,None) is not None:raise ValueError('unused native range')
    return spans,result

#!/usr/bin/env python3
"""Offline launcher checks and real storage proof, consumed only by the installed launchd tick."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eq_common as eq
eq.unshadow()

HOME = Path.home() / '.absbyai-batch'

def save(path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.tmp')
    with tmp.open('w') as f:
        json.dump(doc, f, indent=2); f.flush(); os.fsync(f.fileno())
    tmp.replace(path)

def pending():
    request = HOME / 'canary-request.json'
    if not request.exists():
        return False
    HOME.mkdir(parents=True, exist_ok=True)
    with (HOME / 'canary.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return True
        req = json.loads(request.read_text())
        root = HOME / 'canary' / req['id']
        root.mkdir(parents=True, exist_ok=True)
        result = root / 'result.json'
        if result.exists() and json.loads(result.read_text()).get('finished'):
            return False
        if eq.RELEASE and req.get('release') != eq.RELEASE:
            return False
        cfg = eq.load_config()
        batch = eq.sibling('batch')
        doc = dict(id=req['id'], started=time.time(), pid=os.getpid(), parent=os.getppid(), rows=[],launcher_sha256=hashlib.sha256(Path(eq.__file__).read_bytes()).hexdigest(),executors_sha256=hashlib.sha256(json.dumps(cfg['executors'],sort_keys=True).encode()).hexdigest())
        doc.update(host=batch.here(), release=eq.RELEASE, interpreter=sys.executable,
                   context='launchd' if batch.launchd_context() else 'interactive')
        try:
            doc['storage'] = storage_test(doc['host'])
        except Exception as exc:
            doc['storage'] = dict(passed=False, error=str(exc))
        save(result, doc)
        for executor in ('claude', 'codex'):
            for role in ('editor', 'reviewer'):
                ex = cfg['executors'][executor]
                row = dict(executor=executor, role=role, model=ex.get('model'), effort=ex.get('effort'),
                           host=doc['host'], release=eq.RELEASE, code=None, pid=None, passed=False)
                started = time.monotonic()
                try:
                    offline(root, cfg, row)
                except Exception as exc:
                    row['error'] = str(exc)
                row['seconds'] = round(time.monotonic()-started, 2)
                doc['rows'].append(row)
                save(result, doc)
        doc.update(finished=time.time(), passed=doc['storage']['passed'] and all(row['passed'] for row in doc['rows']))
        save(result, doc)
        save(HOME / 'canary-latest.json', doc)
        print('Offline launcher canary:', result, 'PASS' if doc['passed'] else 'FAIL', flush=True)
        return True


def storage_test(host):
    """Silent, disposable render through the same storage entry point as the batch worker."""
    worker = eq.sibling('batch_runner')
    job = f'_storage-canary-{host}-{uuid.uuid4().hex[:8]}'
    sys.path.insert(0, str(worker.b.SHARED/'editroute'))
    import editroute
    import storage
    rq = editroute._renderq()
    work = worker.allocate_work(job, 0.02)
    try:
        stages = rq.work_child(work, work/'footage', create=True)
        staged = stages/'source.ppm'
        pixels = b'P6\n32 32\n255\n' + bytes([22, 91, 143]) * 1024
        staged.write_bytes(pixels)
        if staged.read_bytes() != pixels:
            raise RuntimeError('staged source readback differs')
        scratch = rq.scratch_dir(job, need_gb=0.01)
        temporary = scratch/'render.png'
        # This still-frame command is exempt from production render tickets.
        env = dict(os.environ, GATE_GROUP=job)
        try:
            subprocess.run([eq.FFMPEG, '-v', 'error', '-nostdin', '-i', str(staged), '-frames:v', '1',
                            str(temporary)], env=env, capture_output=True, text=True, check=True, timeout=45)
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError(f'FFmpeg did not open or render {staged} within 45 seconds') from exc
        except subprocess.CalledProcessError as exc:
            raise RuntimeError(f'FFmpeg failed on {staged}: {exc.stderr.strip()}') from exc
        rendered = work/'render.png'
        png = temporary.read_bytes()
        os.replace(temporary, rendered)
        if not png.startswith(b'\x89PNG\r\n\x1a\n') or png != rendered.read_bytes():
            raise RuntimeError('render output readback differs')
        _, _, drive = storage.physical_path(work)
        locations = {name: str(path) for name, path in
                     [('work', work), ('staged', staged), ('scratch', scratch), ('output', rendered)]}
        devices = {name: Path(path).stat().st_dev for name, path in locations.items()}
        if len(set(devices.values())) != 1:
            raise RuntimeError('work, staged media, scratch and render reached different devices')
        return dict(passed=True, drive=drive, devices=devices, paths=locations, sha256=hashlib.sha256(png).hexdigest())
    finally:
        storage.consume(job)


def offline(root,cfg,row):
    """Test each actual command builder without invoking an editor or reviewer."""
    executor,role=row['executor'],row['role']
    valid,reason=eq.model_ok(executor,cfg)
    if not valid:
        raise ValueError(reason)
    cmd=eq.build_command(executor,cfg,str(root),'review' if role=='reviewer' else 'edit')
    if not os.access(cmd[0],os.X_OK):
        raise ValueError('Launcher missing')
    if role=='reviewer':
        xr=Path(cmd[1]).parent
        if Path(cmd[1]).name!='queue_review.py':
            raise ValueError('Wrong review entry')
        sys.path.insert(0,str(xr))
        import conservation as c
        editor='opus' if executor=='claude' else 'astra'
        for t in (c.EARLY,c.RESET):
            for kind in ('ad','VSL'):
                names,provider=c.select(editor,'critical','sample',kind,t)
                if 'fable' in names or not set(names)&c.AV or ('opus' in names and kind=='VSL' and provider!='antigravity'):
                    raise ValueError('Unsafe reviewer selection')
        for job,kind,number,reviewer in [('RA-40','ad',1,'opus'),('WV-08','VSL',12,'fable'),
                                        ('SRM-JV-R5','VSL',35,'fable'),('SRM-JV-OTO1-R2','upsell',6,'opus')]:
            names,provider=c.select(editor,'critical',job,kind,c.DIRECT,number=number)
            if provider!='claude-max' or set(names)-c.AV!={reviewer} or not c.AV.intersection(names):
                raise ValueError('Wrong direct review selection')
        for kind in ('ad','content','upsell','client'):
            names,provider=c.select(editor,'critical','sample',kind,c.VIDEO_ACCESS,number=1,video_fable=True)
            if provider!='claude-max' or set(names)-c.AV!={'fable'} or not c.AV.intersection(names):
                raise ValueError('Wrong subscription Fable selection')
        for job,expected in [('WV-08','fable'),('SRM-JV-R5','fable'),('WV-03','fable'),
                             ('SRM-JV-OTO1-R2','fable'),('WV-11','fable'),('RA-38','fable'),
                             ('RA-43','opus'),('RO-40','opus'),('DS-95','opus'),('UNKNOWN',None)]:
            names,provider=c.select(editor,'critical',job,'',c.BY_CATEGORY,number=1)
            if (not set(names)&c.AV or set(names)-c.AV!=({expected} if expected else set())
                    or provider!=('claude-max' if expected else None)):
                raise ValueError('Incorrect Claude category route for '+job)
        for job,n,expected in [('WV-08',12,'opus'),('WV-12',5,None),('WV-12',6,'fable')]:
            names,provider=c.select(editor,'critical',job,'',c.BY_CATEGORY,number=n)
            if set(names)-c.AV!=({expected} if expected else set()) or (not expected and set(names)!=c.AV):
                raise ValueError('Wrong scoped review selection')
        for name in ('queue_review.py','xreview.py','conservation.py','review_categories.py'):
            compile((xr/name).read_text(),name,'exec')
        row['model']='xreview'
    elif executor=='claude' and 'Agent' not in ','.join(cmd):
        raise ValueError('Automatic agents enabled')
    elif executor=='codex' and cfg['executors']['codex']['model'] not in cmd:
        raise ValueError('Missing Codex model')
    row.update(binary=cmd[0],method='offline command and policy validation',passed=True)


if __name__ == '__main__':
    HOME.mkdir(parents=True, exist_ok=True)
    if len(sys.argv)>1 and sys.argv[1]=='request':
        ident = time.strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:6]
        save(HOME / 'canary-request.json', dict(id=ident, requested=time.time(), release=eq.RELEASE))
        print(ident)
    else:
        sys.exit('Use canary.py request, then let the background dispatcher consume it.')

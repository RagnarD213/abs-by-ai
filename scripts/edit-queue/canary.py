#!/usr/bin/env python3
"""Real one-turn readiness proof, consumed only by the installed launchd tick."""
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
                    run_one(root, cfg, row)
                except Exception as exc:
                    row['error'] = str(exc)
                row['seconds'] = round(time.monotonic()-started, 2)
                doc['rows'].append(row)
                save(result, doc)
        doc.update(finished=time.time(), passed=doc['storage']['passed'] and all(row['passed'] for row in doc['rows']))
        save(result, doc)
        save(HOME / 'canary-latest.json', doc)
        print('Real session canary:', result, 'PASS' if doc['passed'] else 'FAIL', flush=True)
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


def run_one(root, cfg, row):
    executor,role=row['executor'],row['role']
    valid,reason=eq.model_ok(executor,cfg)
    if not valid:
        raise RuntimeError(reason)
    token = 'CANARY_' + uuid.uuid4().hex
    prompt = ('This is a one-turn launcher readiness test for the '+role+
              ' role. Use no tools. Reply with exactly: '+token)
    command = eq.build_command(executor, cfg, str(root), 'review-canary' if role=='reviewer' else 'edit-canary')
    if role == 'reviewer' and executor == 'codex':
        row['model'] = command[command.index('-m')+1]
    row['binary'] = command[0]
    reply = root / (executor+'-'+role+'-reply.txt')
    log = root / (executor+'-'+role+'.log')
    if executor == 'claude':
        command[command.index('--output-format')+1] = 'json'
        command += ['--max-turns', '1', '--tools', '']
    else:
        command[-1:-1] = ['--output-last-message', str(reply)]
    # Use only the logged-in subscription paths. Do not permit inherited API credentials or provider overrides.
    env = {k:v for k,v in os.environ.items() if k not in (
        'OPENAI_API_KEY','ANTHROPIC_API_KEY','ANTHROPIC_AUTH_TOKEN','OPENAI_BASE_URL','ANTHROPIC_BASE_URL',
        'CLAUDE_CODE_USE_BEDROCK','CLAUDE_CODE_USE_VERTEX','CLAUDE_CODE_USE_FOUNDRY')}
    with log.open('w') as output:
        with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=output, stderr=subprocess.PIPE,
                              cwd=eq.ROOT, env=env, text=True, start_new_session=True) as proc:
            row['pid']=proc.pid
            try:
                _,err=proc.communicate(prompt,timeout=180)
            except subprocess.TimeoutExpired:
                import signal
                os.killpg(proc.pid,signal.SIGKILL)
                _,err=proc.communicate()
                row['error']='session timed out'
            row['code']=proc.returncode
    try:
        if executor == 'claude':
            response=json.loads(log.read_text())
            answer=response.get('result','')
            # Session logs include the provider's resolved model for aliases such as opus.
            row['actual_models']=list(response.get('modelUsage',{}))
            reply.write_text(answer)
        else:
            answer=reply.read_text() if reply.exists() else ''
        row.update(passed=row['code']==0 and answer.strip()==token, reply=str(reply))
    finally:
        with log.open('a') as output:
            output.write('\n'+err)


if __name__ == '__main__':
    HOME.mkdir(parents=True, exist_ok=True)
    if len(sys.argv)>1 and sys.argv[1]=='request':
        ident = time.strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:6]
        save(HOME / 'canary-request.json', dict(id=ident, requested=time.time(), release=eq.RELEASE))
        print(ident)
    else:
        sys.exit('Use canary.py request, then let the background dispatcher consume it.')

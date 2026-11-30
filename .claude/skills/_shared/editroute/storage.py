"""Owner-side work space measurements and incremental reservations."""
import contextlib
import fcntl
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import time


ARCHIVE_DRIVES = {"Expansion", "Seagate"}
SNAPSHOT_MAX_AGE_S = 25


def state_dir():
    return Path(os.environ.get('EDIT_STORAGE_DIR') or os.environ.get('EDITROUTE_DIR') or Path.home()/'.absbyai-editroute')


def reserve_gb(drive):
    return {'internal': 80.0, 'Extreme': 30.0}.get(drive, 100.0)


def validate_need(need):
    if not math.isfinite(need) or need < 0:
        raise ValueError('additional storage need must be finite and nonnegative')


def available(free, committed, need, drive):
    if free is None:
        return False, 'free space unknown'
    left = free - committed - need
    return left >= reserve_gb(drive), (
        f'{free:.2f} GB free - {committed:.2f} committed - {need:.2f} additional; {reserve_gb(drive):.0f} GB reserve'
    )


def volume_name(path):
    parts = Path(path).parts
    return parts[2] if len(parts) >= 3 and parts[:2] == ('/', 'Volumes') else 'internal'


def usable(path):
    drive = volume_name(path)
    if drive == 'internal':
        return True
    root = Path('/Volumes') / drive
    if not os.path.ismount(root):
        return False
    result = subprocess.run(['/sbin/mount'], capture_output=True, text=True, timeout=3, check=True)
    line = next((line for line in result.stdout.splitlines() if f' on {root} (' in line), '')
    return ', local' in line


def physical_path(path, expected=None):
    """Resolve all links and verify the nearest existing parent is on the stated local device."""
    path = Path(path)
    if not path.is_absolute():
        raise ValueError(f'work path must be absolute: {path}')
    real = path.resolve()
    drive = volume_name(real)
    if expected is not None and drive != expected:
        raise RuntimeError(f'{path} resolves to {real} on {drive}; expected {expected}')
    if not usable(real):
        raise RuntimeError(f'{real}: {drive} is missing or is a network share')
    parent = real
    while True:
        try:
            device = parent.stat().st_dev
            break
        except FileNotFoundError:
            if parent == parent.parent:
                raise
            parent = parent.parent
    root = Path.home() if drive == 'internal' else Path('/Volumes') / drive
    if device != root.stat().st_dev:
        raise RuntimeError(f'{real}: device differs from the expected {drive} mount')
    return real, parent, drive


def read():
    try:
        return json.loads((state_dir()/'storage.json').read_text())
    except FileNotFoundError:
        return {}


@contextlib.contextmanager
def locked():
    directory = state_dir()
    directory.mkdir(parents=True, exist_ok=True)
    with (directory/'storage.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def committed(records, job, drive):
    return sum(record['remaining_gb'] for key, record in records.items() if key.casefold() != job.casefold()
               and (record['drive'] == drive or record['drive'] in ARCHIVE_DRIVES and drive in ARCHIVE_DRIVES))


def measure(path, drive):
    real, parent, drive = physical_path(path, drive)
    if not parent.is_dir() or not os.access(parent, os.W_OK | os.X_OK):
        raise PermissionError(f'cannot write {parent}')
    return dict(path=str(real), free_gb=shutil.disk_usage(parent).free / 1e9,
                device=parent.stat().st_dev, at=time.time())


def check(path, need, job, commit=False, *, expected=None, device=None, create=False, archive_proof=None, host=None):
    validate_need(need)
    with locked():
        records = read()
        real, _, drive = physical_path(path, expected)
        if drive in ARCHIVE_DRIVES:
            validate_archive_proof(archive_proof, job, need, host, drive)
        measured = measure(real, drive)
        if device is not None and measured['device'] != device:
            raise RuntimeError(f'{drive} mount changed during placement; retry')
        old_key = next((key for key in records if key.casefold() == job.casefold()), job)
        prior = records.get(old_key, {})
        remaining = max(need, prior.get('remaining_gb', 0)) if prior.get('drive') == drive else need
        ok, why = available(measured['free_gb'], committed(records, job, drive), remaining, drive)
        if not ok:
            raise RuntimeError('storage: ' + why)
        if create:
            real.mkdir(parents=True, exist_ok=True)
            actual, _, _ = physical_path(path, drive)
            if actual != real or actual.stat().st_dev != measured['device']:
                raise RuntimeError(f'{path} changed device during allocation; retry')
        if commit:
            record = dict(drive=drive, path=str(real), remaining_gb=remaining, t=time.time())
            if archive_proof:
                record['archive_proof'] = archive_proof
            records.pop(old_key, None)
            records[job] = record
            save(records)
        return why


def validate_archive_proof(proof, job, need, host, drive):
    expected = {('m6', 'SSK SSD'), ('m6', 'internal'), ('m2', 'Extreme'), ('m2', 'internal')}
    rows = (proof or {}).get('fast', [])
    if (host != 'm2' or (proof or {}).get('job') != job or proof.get('need_gb') != need
            or proof.get('drive') != drive or len(rows) != 4
            or {(row['host'], row['drive']) for row in rows} != expected
            or any(row['decision'] != 'short' or not 0 <= time.time() - row['at'] <= SNAPSHOT_MAX_AGE_S
                   for row in rows)):
        raise RuntimeError('Seagate work requires four fresh owner measurements confirming insufficient space for this job')


def save(records):
    path = state_dir()/'storage.json'
    tmp = path.with_name(f'storage.{os.getpid()}.tmp')
    with tmp.open('w') as file:
        json.dump(records, file)
        file.flush()
        os.fsync(file.fileno())
    os.replace(tmp, path)


def consume(job, gb=None):
    with locked():
        records = read()
        key = next((key for key in records if key.casefold() == job.casefold()), job)
        if gb is None:
            records.pop(key, None)
        elif key in records:
            records[key]['remaining_gb'] = max(0, records[key]['remaining_gb'] - gb)
        save(records)

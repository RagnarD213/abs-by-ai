#!/usr/bin/env python3
"""Stage a pushed edit queue release and dispatch from an atomically selected version."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

BASE = Path.home() / '.absbyai-edit-runtime'
BOOTSTRAP = BASE / 'launch.py'
SHARED = '.claude/skills/_shared/'
QUEUE = 'scripts/edit-queue/'
ROOTS = [QUEUE, '.claude/agents/ra-reviewer.md', *(SHARED + n for n in ('editroute', 'editcap', 'renderq', 'deliver', 'audio', 'xreview')),
         *(SHARED + 'framecheck/' + n for n in ('sparkle.py', 'texture.py')),  # the gate and xreview measure shimmer with these
         *(SHARED + n for n in ('review_server.py', 'review_player.js', 'review_hub.py', 'notify_review.py', 'buildcap.py', '__init__.py'))]
PROMPTS = {'.claude/agents/ra-reviewer.md', QUEUE + 'preamble.md', QUEUE + 'reviewer-brief.md', SHARED + 'xreview/BRIEF.md'}
ENTRIES = {'batch': 'batch.py', 'dispatcher': 'dispatcher.py', 'review': 'review_page.py', 'canary': 'canary.py'}
HELPERS = {'route': 'editroute/editroute.py', 'mirror': 'editroute/mirror_accept.py'}


def selected(name):
    path = Path(name)
    if name in PROMPTS or name == QUEUE + 'runtime-bin/ffmpeg':
        return True
    if {'tests', 'test', 'fixtures', 'testdata', 'approved-clips'} & set(path.parts):
        return False
    return (path.suffix in {'.py', '.json', '.sh', '.plist', '.js', '.c'}
            and path.name != 'scoreboard.json' and 'snapshot' not in path.stem
            and 'bench' not in path.stem and not path.stem.startswith(('test_', 'selftest'))
            and not path.stem.endswith('_test'))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])


def commit_ok(commit):
    return bool(re.fullmatch(r'[a-f0-9]{40}', commit))


def read_json(path):
    return json.loads(path.read_text())


def atomic_json(path, doc):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix='.' + path.name, dir=path.parent)
    try:
        with os.fdopen(fd, 'w') as file:
            json.dump(doc, file, sort_keys=True, indent=2)
            file.write('\n')
            file.flush()
            os.fsync(file.fileno())
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def tree(repo, commit):
    files = {}
    for entry in git(repo, 'ls-tree', '-rz', commit, '--', *ROOTS).split(b'\0'):
        if not entry:
            continue
        meta, path = entry.decode().split('\t', 1)
        mode, kind, blob = meta.split()
        if selected(path):
            if kind != 'blob' or mode not in ('100644', '100755'):
                raise ValueError('release dependency must be a regular file: ' + path)
            files[path] = (mode, blob)
    for req in [QUEUE + script for script in ENTRIES.values()] + [QUEUE + 'release.py', SHARED + 'buildcap.py', *PROMPTS]:
        if req not in files:
            raise ValueError('release dependency missing from Git: ' + req)
    return files


def staged_release(repo, commit):
    if not commit_ok(commit):
        raise ValueError('supply the full pushed commit ID')
    # Update only the worktree's Git objects and remote reference. Never check out in the live project.
    git(repo, 'fetch', 'origin', 'refs/heads/main')
    git(repo, 'merge-base', '--is-ancestor', commit, 'FETCH_HEAD')
    files = tree(repo, commit)
    releases = BASE / 'releases'
    releases.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.stage-', dir=releases) as temp:
        stage = Path(temp) / commit
        stage.mkdir()
        hashes = {}
        for path, (mode, blob) in files.items():
            data = git(repo, 'cat-file', 'blob', blob)
            dest = stage / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            dest.chmod(0o555 if mode == '100755' else 0o444)
            hashes[path] = sha(data)
        atomic_json(stage / 'manifest.json', {'commit': commit, 'sha256': hashes})
        manifest = stage / 'manifest.json'
        manifest.chmod(0o444)
        ref = {'commit': commit, 'manifest_sha256': sha(manifest.read_bytes())}
        _, dirty = inspect(stage, ref)
        if dirty:
            raise ValueError('staged release failed: ' + ', '.join(dirty))
        final = releases / commit
        if final.exists():
            _, dirty = inspect(final, ref)
            if dirty:
                raise ValueError('existing release differs; keep it for diagnosis: ' + ', '.join(dirty))
        else:
            stage.rename(final)
        atomic_json(BASE / 'approved' / (commit + '.json'), ref)
    return ref


def inspect(root, ref):
    manifest_path = root / 'manifest.json'
    try:
        if root.is_symlink() or manifest_path.is_symlink():
            raise ValueError('unexpected link')
        data = manifest_path.read_bytes()
        if sha(data) != ref['manifest_sha256']:
            raise ValueError('checksum differs')
        manifest = json.loads(data)
        if manifest['commit'] != ref['commit'] or not manifest['sha256']:
            raise ValueError('release identity differs')
    except (OSError, ValueError, KeyError) as exc:
        return {}, ['manifest.json: ' + str(exc)]
    hashes = manifest['sha256']
    dirty = []
    found = set()
    for folder, dirs, files in os.walk(root, followlinks=False):
        for name in dirs + files:
            file = Path(folder) / name
            path = file.relative_to(root).as_posix()
            if file.is_symlink():
                dirty.append(path + ': unexpected link')
            elif name in files and path != 'manifest.json':
                found.add(path)
                if path not in hashes:
                    dirty.append(path + ': unexpected file')
                elif not file.is_file() or sha(file.read_bytes()) != hashes[path]:
                    dirty.append(path + ': checksum differs')
    dirty.extend(p + ': missing' for p in hashes.keys() - found)
    return hashes, sorted(dirty)


def reference(commit=None):
    if commit is None:
        ref = read_json(BASE / 'current.json')
    else:
        if not commit_ok(commit):
            raise ValueError('invalid release commit ID')
        ref = read_json(BASE / 'approved' / (commit + '.json'))
    if not commit_ok(ref['commit']) or (commit is not None and ref['commit'] != commit):
        raise ValueError('invalid approved release identity')
    return ref


def run(repo, entry, args, commit=None):
    ref = reference(commit)
    root = BASE / 'releases' / ref['commit']
    _, dirty = inspect(root, ref)
    if dirty:
        reason = 'installed release failed verification: ' + ', '.join(dirty)
        if entry == 'dispatcher':
            home = Path.home() / '.absbyai-batch'
            import time
            atomic_json(home / 'start-block.json', {'at': time.time(), 'start_block': reason})
        raise ValueError(reason)
    env = dict(os.environ, EDIT_QUEUE_CODE_ROOT=str(root), EDIT_QUEUE_PROJECT_ROOT=str(repo),
               EDIT_QUEUE_RELEASE=ref['commit'], EDIT_QUEUE_MANIFEST_SHA256=ref['manifest_sha256'],
               EDIT_QUEUE_PYTHON=sys.executable, PYTHONDONTWRITEBYTECODE='1')
    env['PATH'] = str(root / QUEUE / 'runtime-bin') + os.pathsep + os.environ.get('PATH', os.defpath)
    script = root / (QUEUE + ENTRIES[entry] if entry in ENTRIES else SHARED + HELPERS[entry])
    os.chdir(repo)
    os.execve(sys.executable, [sys.executable, '-B', str(script), *args], env)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, required=True)
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('stage', 'promote', 'verify'):
        child = sub.add_parser(name)
        child.add_argument('commit', nargs='?' if name == 'verify' else None)
    child = sub.add_parser('run')
    child.add_argument('--commit')
    child.add_argument('entry', choices=[*ENTRIES,*HELPERS])
    child.add_argument('args', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.command == 'run':
        run(args.project, args.entry, args.args, args.commit)
    if args.command == 'stage':
        ref = staged_release(args.project, args.commit)
        # The launchd entry point is local and independent of worktrees. Retain it across promotions.
        if not BOOTSTRAP.exists():
            with tempfile.TemporaryDirectory(dir=BASE) as temp:
                copy = Path(temp) / 'launch.py'
                shutil.copy2(BASE / 'releases' / args.commit / QUEUE / 'release.py', copy)
                os.link(copy, BOOTSTRAP)
    else:
        ref = reference(args.commit)
        _, dirty = inspect(BASE / 'releases' / ref['commit'], ref)
        if dirty:
            raise ValueError('installed release failed verification: ' + ', '.join(dirty))
        if args.command == 'promote':
            atomic_json(BASE / 'current.json', ref)
    print(json.dumps(ref, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))

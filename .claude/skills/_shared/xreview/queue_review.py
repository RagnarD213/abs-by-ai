"""The queue sends a local job descriptor, never a free-form prompt to a single reviewer."""
import json
import os
from pathlib import Path
import subprocess
import sys

from xreview import HERE, clearance, read, sha


def run(request):
    wd = Path(request['directory'])
    target = Path(request['report'])
    videos = request['videos']
    if not videos:
        raise ValueError('No gated candidate')
    summaries = []
    accepted = True
    seen=set()
    for index, (video, digest) in enumerate(videos.items()):
        if digest in seen:
            continue
        seen.add(digest)
        # Keep separate exact-file receipts for variants in a single queue delivery.
        job = wd if not index else wd/'variants'/digest
        job.mkdir(parents=True, exist_ok=True)
        number = request['round']
        cmd = [sys.executable, str(HERE/'xreview.py'), 'run', str(job), '--round', str(number),
               '--video', video, '--sha256', digest, '--brief', request['brief'],
               '--title', request['title'], '--kind', request['kind'], '--editor', request['editor']]
        if request.get('fable') is True:
            cmd.append('--fable')
        result = subprocess.run(cmd,env=dict(os.environ,EDIT_REVIEW_JOB=request.get('id') or wd.name))
        folder = job/f'round{number}'/'xreview'
        if result.returncode not in (0, 1) or not (folder/'merged.json').exists():
            raise ValueError('Incomplete cross-family review. See ' + str(folder))
        m = read(folder/'merged.json')
        if m['sha256'] != digest or m['failures']:
            raise ValueError('Wrong or incomplete review')
        if m['findings'] or m['verdict'] != 'SHIP':
            accepted = False
        else:
            clearance(folder/'merged.json', digest, request['editor'])
        summaries.append((folder/'merged.md').read_text())
    if any(sha(p) != h for p, h in videos.items()):
        raise ValueError('Candidate changed during review')
    target.write_text('VERDICT: ' + ('SHIP' if accepted else 'DOES NOT SHIP') +
                      '\n\n' + '\n'.join(summaries))
    return 0


if __name__ == '__main__':
    sys.exit(run(json.load(sys.stdin)))

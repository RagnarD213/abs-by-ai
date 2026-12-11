"""Record verified organic schedules without changing the live coordination board."""
from datetime import datetime, timezone
from pathlib import Path
import fcntl
import re
import sys

LEDGER = Path(__file__).resolve().parents[2] / 'Docs/RELEASE_LEDGER.md'


def record_queue(slug, when, *, path=None):
    """Append once per schedule. This is never evidence of public release."""
    path = LEDGER if path is None else path
    if not re.fullmatch(r'[\w.-]+', str(slug or '')) or not when:
        raise ValueError('Expected a config slug and release time')
    scheduled = datetime.fromisoformat(when.replace('Z', '+00:00'))
    if scheduled.tzinfo is None:
        raise ValueError('Missing release timezone')
    stamp = scheduled.astimezone(timezone.utc).isoformat()
    suffix = f' `{slug}` queued for {stamp}'
    with path.open('r+', encoding='utf-8') as out:
        fcntl.flock(out, fcntl.LOCK_EX)
        contents = out.read()
        if '## Verified queue updates' not in contents.splitlines():
            raise ValueError('Missing queue updates section')
        if any(line.endswith(suffix) for line in contents.splitlines()):
            return False
        out.seek(0, 2)
        out.write(('' if contents.endswith('\n') else '\n') +
                  f'- {datetime.now(timezone.utc).date()}{suffix}\n')
        out.flush()
    return True


def note_queue(config):
    # A failed note must never make the caller retry a verified platform write.
    try:
        record_queue(config.get('slug'), config.get('main'))
    except (OSError, ValueError, TypeError, AttributeError) as error:
        print(f'Queue verified. Update Docs/RELEASE_LEDGER.md manually: {error}', file=sys.stderr)

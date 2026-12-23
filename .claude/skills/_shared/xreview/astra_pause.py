"""Temporary Astra pause (Dan, 2026-12-22: Codex weekly limit at 3%).

Ends by itself at the Codex weekly reset. Until then Astra runs only when Dan
asks for that review himself. After UNTIL this file has no effect.
"""
import datetime as dt

SINCE = dt.datetime(2026, 12, 22, 14, 54, tzinfo=dt.timezone.utc)
# Codex weekly reset: Sat Dec 26 2026, 3:59 PM Central.
UNTIL = dt.datetime(2026, 12, 26, 21, 59, tzinfo=dt.timezone.utc)
MESSAGE = ('Astra reviews are paused until Sat Dec 26, 3:59 PM Central. '
           'Only Dan asking for this review reopens it (--dan-asked-astra "<his words>").')


def paused(at=None):
    return SINCE <= (at or dt.datetime.now(dt.timezone.utc)) < UNTIL

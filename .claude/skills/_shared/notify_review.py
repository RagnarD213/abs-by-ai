#!/usr/bin/env python3
"""Send a macOS notification on Dan's M6 whenever a video is ready for review.

Standing rule (Dan, 2026-11-29): always notify Dan when a video is ready for
review. Works from either Mac: runs osascript locally on the M6, or over SSH to
`m6` when called from the M2. Deduplicates per job+url for 10 minutes so back-
to-back queue.py + editcap.py calls produce one clean alert. Fail-safe: never
raises or breaks callers, and skips automatically in isolated test runs.

CLI usage:
    python3 .claude/skills/_shared/notify_review.py DS-25 --title "How To Do M100s" --url "http://127.0.0.1:9845/"
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

STATE_PATH = Path("/tmp/absbyai-review-notify.json")
DEDUPE_SECONDS = 600


def _applescript_str(text: str) -> str:
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def _is_m2() -> bool:
    host = socket.gethostname().lower()
    home = str(Path.home()).lower()
    return host.startswith("m2") or "/users/danielrose" in home


def _should_skip_env() -> bool:
    return bool(
        os.environ.get("ABSBYAI_NO_NOTIFY")
        or os.environ.get("EDIT_QUEUE_DIR")
        or os.environ.get("EDITCAP_DIR")
    )


def _load_state() -> dict:
    try:
        if STATE_PATH.is_file():
            return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except Exception:
        pass
    return {}


def _save_state(state: dict) -> None:
    try:
        now = time.time()
        pruned = {k: v for k, v in state.items() if now - float(v) < 86400}
        tmp=STATE_PATH.with_suffix(".tmp")
        tmp.write_text(json.dumps(pruned), encoding="utf-8")
        tmp.replace(STATE_PATH)
    except Exception:
        pass


def notify_review(
    job_id: str,
    title: str = "",
    url: str = "",
    note: str = "",
    force: bool = False,
    request_at: float = 0,
) -> dict:
    """Serialize local and remote alerts in one M6 ledger. Never fail the edit."""
    if not force and _should_skip_env():
        return {"sent": False, "skipped": "test_env"}
    try:
        if _is_m2():
            # Forward data on stdin. SSH does not preserve argv quoting.
            payload = dict(job_id=job_id,title=title,url=url,note=note,force=force,request_at=request_at)
            remote = """cd '/Users/danrrose/Projects/Claude/Projects/Abs By AI/.claude/skills/_shared' && python3 -B -c 'import json,sys,notify_review as n;print(json.dumps(n.notify_review(**json.load(sys.stdin))))'"""
            proc = subprocess.run(["ssh","-T","-o","BatchMode=yes","-o","ConnectTimeout=4","m6",remote],
                                  input=json.dumps(payload),capture_output=True,text=True,timeout=22,check=True)
            return json.loads(proc.stdout)
        with STATE_PATH.with_suffix(".lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            return _local(job_id,title,url,note,force,request_at)
    except Exception as exc:
        return {"sent":False,"error":str(exc)[:200]}


def _local(job_id,title,url,note,force,request_at):
    """Send a macOS notification on Dan's M6. Never raises."""
    if not force and _should_skip_env():
        return {"sent": False, "skipped": "test_env"}

    job_clean = (job_id or "").strip()
    title_clean = (title or "").strip()
    url_clean = (url or "").strip()
    note_clean = (note or "").strip()

    dedupe_key = f"{job_clean.upper()}|{url_clean or 'no-url'}"
    now = time.time()
    state = _load_state()
    if not force:
        last = state.get(dedupe_key)
        if request_at and url_clean and last and float(last) >= request_at:
            return {"sent":False,"skipped":"already_notified_for_request"}
        if request_at and last and float(last)<request_at:
            last=None
        if last is not None and (now - float(last)) < DEDUPE_SECONDS:
            return {"sent": False, "skipped": "dedupe"}
        # Also dedupe when the URL-less editcap release follows queue.py with URL
        if not url_clean:
            prefix = f"{job_clean.upper()}|"
            for k, ts in state.items():
                if k.startswith(prefix) and (now - float(ts)) < DEDUPE_SECONDS:
                    return {"sent": False, "skipped": "dedupe_job"}

    label = f"{title_clean} ({job_clean})" if (title_clean and job_clean and job_clean.lower() not in title_clean.lower()) else (title_clean or job_clean or "Video")
    notif_title = f"Ready for review: {label}"[:80]
    parts = []
    if url_clean:
        parts.append(f"Review page: {url_clean}")
    if note_clean:
        parts.append(note_clean)
    if not parts:
        parts.append("Ready for your review on the edit desk.")
    notif_body = " — ".join(parts)[:240]

    script = (
        "display notification "
        + _applescript_str(notif_body)
        + " with title "
        + _applescript_str(notif_title)
        + ' sound name "Glass"'
    )

    try:
        cmd = ["/usr/bin/osascript", "-e", script]
        target = "local_m6"
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        ok = res.returncode == 0
        if ok:
            state[dedupe_key] = now
            _save_state(state)
        return {
            "sent": ok,
            "target": target,
            "rc": res.returncode,
            "stderr": (res.stderr or "")[-200:],
            "title": notif_title,
            "body": notif_body,
        }
    except Exception as exc:
        return {"sent": False, "error": str(exc)[:200]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Notify Dan on M6 that a video is ready for review.")
    parser.add_argument("job_id", help="Video job ID (e.g. DS-25)")
    parser.add_argument("--title", default="", help="Video title in plain words")
    parser.add_argument("--url", default="", help="Review page URL (e.g. http://127.0.0.1:9845/)")
    parser.add_argument("--note", default="", help="Short note (optional)")
    parser.add_argument("--force", action="store_true", help="Bypass dedupe and test env guards")
    args = parser.parse_args(argv)
    result = notify_review(args.job_id, title=args.title, url=args.url, note=args.note, force=args.force)
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

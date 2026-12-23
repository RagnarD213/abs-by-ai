#!/usr/bin/env python3
"""Active edit cap: per-Mac production limits in editroute/hosts.json, shared by Claude and Codex.

The render queue (renderq) caps heavy STEPS; this caps how many EDITS feed it. An edit that is fired while all slots are
in use registers as waiting and starts on its own when a slot frees. Waiters start in release-date order
(Docs/LONGFORM_RELEASE_CALENDAR.md, Docs/SHORTS_RELEASE_CALENDAR.md), not firing order. Ads (RA-xx) rank with the
nearest upcoming release. Undated and 2027 work goes last. Rule: VIDEO-RULES.md, "Active edit cap".

    editcap.py acquire JOB [--title T] [--type LFC|SFC|SFL|AD] [--release YYYY-MM-DD]
                                    exit 0 = go (slot held, also refreshes it), 3 = waiting (do not produce)
                                    5 = remote owner (use editroute/resume.py run), 6 = ownership unresolved
    editcap.py wait JOB [--max-hours 24]
                                    blocks until JOB holds a slot, then exits 0. This never starts an editor. Exit 4 = gave up after max hours.
    editcap.py release JOB [--review]
                                    --review: the edit now waits on Dan (review page up, awaiting picks): slot freed,
                                    acquire again when his notes arrive. Without it: the edit is finished.
    editcap.py status [--json]      read-only: active edits, waiting list in start order and why
    editcap.py wakes [--claim] [--ai claude|codex]
                                    promoted waiters whose auto-start process is not running (send them a message)
    editcap.py forget JOB           drop an entry (cleanup)
    editcap.py selftest

Production work = renderq jobs, AI generation, builds. Setup/upload tasks and thumbnail picks are exempt and never
call this. On production hosts, wait when the registry cannot be read or locked.
    editcap.py corrections JOB ATTEMPT   wait for same-round production
    editcap.py clean JOB ATTEMPT         no further production, no owner notification
    editcap.py sharing enable|disable    local switch (disable drains existing work)

Slot accounting. In use = edits marked active, plus waiters promoted into a free slot (reserved until they start),
plus any video that has a step holding or waiting in the render queue right now (registered or not: an edit that
never called acquire still loads the Mac). An active edit with no acquire and no render-queue activity for 3 hours
loses its slot ("stalled"); a promoted waiter that does not start within 90 minutes loses its reservation.
"""
import contextlib
import datetime as dt
import errno
import fcntl
import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent
REPO = Path(os.environ.get("EDIT_QUEUE_PROJECT_ROOT") or SHARED.parents[2])
# /tmp, like renderq: Codex's workspace-write sandbox can write /tmp but not ~. All sessions must share one folder.
DIR = Path(os.environ.get("EDITCAP_DIR") or "/tmp/absbyai-editcap")


def _host_slots():
    """This Mac's edit slots from editroute/hosts.json. None = keep 5."""
    try:
        import hostcfg                                          # noqa: E402
        return hostcfg.slots()
    except Exception:
        return None


sys.path.insert(0, str(SHARED / "editroute"))
import priority as job_priority
sys.path.insert(0, str(HERE))
import review_handoff
import sharing, hostcfg, uuid, signal, threading

CAP = int(os.environ.get("EDITCAP_MAX") or _host_slots() or (1 if (Path.home()/".absbyai-edit-watch/review-sharing.enabled").exists() else 5))
LEASE_S = 3 * 3600          # an active edit with no acquire and no render-queue activity this long loses its slot
RESERVE_S = 90 * 60         # a promoted waiter that has not started this long loses its reservation
RECENT_RQ_S = 20 * 60       # a render-queue grant this recent refreshes an active edit's lease
LOCK_TIMEOUT_S = 15.0
POLL_S = float(os.environ.get("EDITCAP_POLL") or 30.0)
EXIT_GO, EXIT_WAIT, EXIT_TIMEOUT = 0, 3, 4
LONGFORM_CAL = REPO / "Docs" / "LONGFORM_RELEASE_CALENDAR.md"
SHORTS_CAL = REPO / "Docs" / "SHORTS_RELEASE_CALENDAR.md"
JOBS_FILE = REPO / "Handoffs" / "video-editing" / "jobs.json"
UNDATED = "9999-12-31"
LATER = "2027-01-01"        # "2027, tentative" rows sort after every dated 2026 release
MONTHS = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov",
                                      "dec"], 1)}


def warn(msg):
    sys.stderr.write("editcap: " + msg + "\n")


# ------------------------------------------------------------------------------------------------ job codes
_CODE = re.compile(r"^([A-Za-z]{2,3})-?(\d{1,3}[A-Za-z]?)(?![0-9])")


def job_code(name):
    """'RO-27', 'work:ro27', 'DS-40-codex', 'sl05-short1' -> 'RO-27', 'RO-27', 'DS-40', 'SL-05'. Not a job -> None."""
    if not name:
        return None
    s = str(name).strip()
    if s.startswith("work:"):
        s = s[5:]
    elif ":" in s:
        return None                                    # pg:12345 and similar process-group fallbacks
    batch = re.match(r"^SHOOT-(\d{8})(?![0-9])", s, re.IGNORECASE)
    if batch:
        return "SHOOT-" + batch.group(1)
    m = _CODE.match(s)
    if not m:
        return None
    num = m.group(2)
    return "{}-{}".format(m.group(1).upper(), num[:-1] + num[-1].upper() if num[-1].isalpha() else num)


# ------------------------------------------------------------------------------------------------ release dates
def _date(month, day, year=None):
    mo = MONTHS.get(month[:3].lower())
    if not mo:
        return None
    if year is None:                                  # the calendars run Oct 2026 onwards
        year = 2026 if mo >= 10 else 2027
    try:
        return dt.date(int(year), mo, int(day)).isoformat()
    except ValueError:
        return None


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _put(out, code, date):
    if code and date and (code not in out or date < out[code]):
        out[code] = date


def parse_longform(text):
    out, later = {}, False
    for line in text.splitlines():
        if line.startswith("**2027"):
            later = True
        if later:
            for c in re.findall(r"\b(RO-\d+[A-Z]?)\b", line):
                _put(out, c, LATER)
            continue
        if not line.startswith("|"):
            continue
        cells = _cells(line)
        if len(cells) < 2:
            continue
        m = re.match(r"(?:[A-Za-z]{3}\s+)?([A-Za-z]{3})\w*\s+(\d{1,2})$", cells[0])
        if not m:
            continue
        d = _date(m.group(1), m.group(2))
        code = re.search(r"\b(RO-\d+[A-Z]?)\b", cells[1])        # only the Video cell's first code
        if code:
            _put(out, code.group(1), d)
        v = re.search(r"\bVideo (\d+)\b", cells[1])
        if v:
            _put(out, "VIDEO-" + v.group(1), d)
    return out


def parse_shorts(text):
    out, offsets = {}, [0, 1, 3, 4, 5]                # Mon, Tue, Thu, Fri, Sat columns
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = _cells(line)
        m = re.match(r"([A-Za-z]{3})\w*\s+(\d{1,2})$", cells[0]) if cells else None
        if not m:
            continue
        week = _date(m.group(1), m.group(2))
        if not week:
            continue
        monday = dt.date.fromisoformat(week)
        for off, cell in zip(offsets, cells[1:]):
            for raw in re.findall(r"\(([A-Za-z]{2,3}-?\d{1,3}[A-Za-z]?)[^)]*\)", cell):
                _put(out, job_code(raw), (monday + dt.timedelta(days=off)).isoformat())
    return out


def _read_text(p):
    try:
        return Path(p).read_text()
    except OSError:
        return ""


def load_jobs():
    try:
        return {j["id"]: j for j in json.loads(_read_text(JOBS_FILE) or "{}").get("jobs", []) if j.get("id")}
    except (ValueError, AttributeError, TypeError):
        return {}


class Calendar(object):
    """Release date for a job code, and the reason, from the two calendars and the job list."""

    def __init__(self, longform=None, shorts=None, jobs=None, today=None):
        self.lf = parse_longform(_read_text(LONGFORM_CAL) if longform is None else longform)
        self.sh = parse_shorts(_read_text(SHORTS_CAL) if shorts is None else shorts)
        self.jobs = load_jobs() if jobs is None else jobs
        self.today = (today or (dt.date.fromisoformat(os.environ["EDITCAP_TODAY"]) if os.environ.get("EDITCAP_TODAY")
                                else dt.date.today())).isoformat()

    def nearest(self):
        future = sorted(d for d in list(self.lf.values()) + list(self.sh.values()) if d >= self.today and d < LATER)
        return future[0] if future else None

    def date(self, job, explicit=None):
        """(YYYY-MM-DD, why)"""
        if explicit:
            return explicit, "date given at registration"
        found = [(self.sh[job], "shorts calendar")] if job in self.sh else []
        if job in self.lf:
            found.append((self.lf[job], "2027 tentative list" if self.lf[job] == LATER else "long-form calendar"))
        if found:
            return min(found)
        title = (self.jobs.get(job) or {}).get("title", "")
        if job.startswith("SL-"):
            parent = re.search(r"\b(RO-\d+[A-Z]?)\b", title)
            key = parent.group(1) if parent else None
            if not key:
                v = re.search(r"\bVideo (\d+)\b", title)
                key = "VIDEO-" + v.group(1) if v else None
            if key and key in self.lf:
                d = self.lf[key]
                if d != LATER:
                    d = (dt.date.fromisoformat(d) + dt.timedelta(days=1)).isoformat()
                return d, "day after its long-form {}".format(key)
        if job.startswith("RA-"):
            n = self.nearest()
            if n:
                return n, "ad: ranks with the nearest release"
        return UNDATED, "not on a release calendar"


# ------------------------------------------------------------------------------------------------ render queue
def renderq_activity(now=None):
    """{job: {"live": n steps holding or waiting now, "last": time of the latest grant/hold}} from renderq; {} on error."""
    now = now or time.time()
    out = {}
    if os.environ.get("EDITCAP_NO_RENDERQ"):                   # tests
        return out
    try:
        sys.path.insert(0, str(SHARED / "renderq"))
        import renderq                                          # noqa: E402
        states, tickets = renderq.slot_states(), renderq._tickets()
        rq_dir = renderq.DIR
    except Exception as e:                                      # fail-open: no queue info, no counting
        if sharing.switch(sys.modules[__name__]).exists():
            raise OSError("Cannot verify running steps") from e
        warn("render queue not readable ({}); counting registered edits only".format(e))
        return out

    def bump(group, live, t, running=0, info=None):
        j = job_code(group) or job_priority.job_id(group)
        if not j or j.startswith('PG:'):
            return
        o = out.setdefault(j, {"live": 0, "last": 0.0, "running": 0})
        o["live"] += live
        o["running"] += running
        o.setdefault("production",0)
        if info and not info.get("check"):
            o["production"] += running
        if info and info.get('scheduler_version',0)<6:
            o['old']=True
        if info and not running and not info.get('check'):
            o['pending']=True
            if not 0<info.get('unit',0)<=75:
                o['indivisible']=True
        o["last"] = max(o["last"], t or 0.0)
    for s in states:
        info = s.get("info") or {}
        if s.get("held"):
            if not info.get('group'):
                out['?']=dict(live=1,unknown=True)
            bump(info.get("display_job") or info.get("group"), 1, now, running=1, info=info)
        elif info.get("ended"):
            bump(info.get("group"), 0, info["ended"])
    for t in tickets:
        bump(t.get("display_job") or t.get("group"), 1, now, info=t)
    try:
        with open(Path(rq_dir) / "events.log", "rb") as f:
            f.seek(0, os.SEEK_END)
            f.seek(max(0, f.tell() - 400000))
            tail = f.read().decode("utf-8", "replace").splitlines()[1:]
        for line in tail:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("event") == "granted" and now - e.get("t", 0) < RECENT_RQ_S:
                bump(e.get("group"), 0, e["t"])
    except OSError:
        pass
    return out


# ------------------------------------------------------------------------------------------------ registry
def _empty():
    return {"version": 1, "edits": {}, "log": []}


def _load():
    p = DIR / "registry.json"
    try:
        with open(p) as f:
            reg = json.load(f)
        if not isinstance(reg.get("edits"), dict):
            raise ValueError("no edits table")
        reg.setdefault("log", [])
        return reg
    except FileNotFoundError:
        return _empty()
    except (OSError, ValueError, AttributeError) as e:
        if sharing.switch(sys.modules[__name__]).exists():
            raise OSError('Registry corrupt, admission paused') from e
        bad = p.with_name("registry.corrupt-{}.json".format(int(time.time())))
        warn("registry unreadable ({}); set aside as {} and starting fresh".format(e, bad.name))
        try:
            os.replace(p, bad)
        except OSError:
            pass
        return _empty()


def _save(reg):
    p = DIR / "registry.json"
    reg["log"] = reg["log"][-200:]
    tmp = p.with_name("registry.{}.tmp".format(os.getpid()))
    with open(tmp, "w") as f:
        json.dump(reg, f, indent=1)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)
    # Preserve the last owner and the pending review across a reboot of /tmp.
    # Only the observer reads this copy. Never blindly restore production leases.
    if DIR == Path("/tmp/absbyai-editcap"):
        try:
            home = Path.home()/".absbyai-edit-watch"
            home.mkdir(mode=0o700,exist_ok=True)
            save = home / ("owners.%s.tmp" % os.getpid())
            save.write_text(json.dumps(dict(at=time.time(), edits=reg["edits"])))
            save.replace(home/"owners.json")
        except OSError as exc:
            warn("cannot save recovery checkpoint: "+str(exc))
    try:
        os.chmod(p, 0o666)
    except OSError:
        pass


class LockTimeout(Exception):
    pass


def _lock_once(fd, t0):
    """One try, then a real place in the kernel's queue. Peeking every 0.1 s never found the lock free while a
    dozen render waiters passed it along, so acquire and release timed out (2026-12-23)."""
    try:
        return fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as e:
        left = LOCK_TIMEOUT_S - (time.time() - t0)
        if (e.errno not in (errno.EAGAIN, errno.EACCES) or left <= 0
                or threading.current_thread() is not threading.main_thread()
                or signal.getitimer(signal.ITIMER_REAL)[0] or signal.getsignal(signal.SIGALRM) != signal.SIG_DFL):
            raise

    def late(*_):
        raise BlockingIOError(errno.EAGAIN, "edit slot list still busy")
    try:
        signal.signal(signal.SIGALRM, late)
        signal.setitimer(signal.ITIMER_REAL, left)
        fcntl.flock(fd, fcntl.LOCK_EX)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, signal.SIG_DFL)


@contextlib.contextmanager
def _locked():
    DIR.mkdir(parents=True, exist_ok=True)
    fd = os.open(str(DIR / "registry.lock"), os.O_RDWR | os.O_CREAT, 0o666)
    try:
        t0 = time.time()
        while True:
            try:
                _lock_once(fd, t0)
                break
            except OSError as e:
                if e.errno not in (errno.EAGAIN, errno.EACCES) or time.time() - t0 > LOCK_TIMEOUT_S:
                    raise LockTimeout(str(e))
                time.sleep(0.1)
        yield
    finally:
        os.close(fd)


def _alive(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except (OSError, ValueError, TypeError):
        return False


def _who():
    """(ai, wake address) of the calling session."""
    if os.environ.get("CLAUDE_CODE_HOST_SESSION_ID"):
        return "claude", os.environ["CLAUDE_CODE_HOST_SESSION_ID"]
    if os.environ.get("CLAUDE_CODE_SESSION_ID"):
        return "claude", os.environ["CLAUDE_CODE_SESSION_ID"]
    for k in ("CODEX_THREAD_ID", "CODEX_SESSION_ID"):
        if os.environ.get(k):
            return "codex", os.environ[k]
    if any(k.startswith("CODEX") for k in os.environ):
        return "codex", ""
    if os.environ.get("GEMINI_WORKSPACE_DIR"):
        m = re.search(r"/tasks/([^/]+)/", os.environ["GEMINI_WORKSPACE_DIR"])
        return "gemini", (m.group(1) if m else os.environ["GEMINI_WORKSPACE_DIR"])
    return "", ""


def _note(reg, now, job, event, **kw):
    kw.update(t=round(now, 1), job=job, event=event)
    reg["log"].append(kw)


def order(reg, cal):
    """Waiting edits in start order: release date, then firing order."""
    w = [e for e in reg["edits"].values() if e["state"] == "waiting"]
    fair=os.environ.get('EDITCAP_FAIRNESS')=='1' or (DIR/'fairness.enabled').exists()
    if not fair:
        return sorted(w,key=lambda e:(0 if e.get('priority') or job_priority.urgent(e['job']) else 1,
                                     cal.date(e['job'],e.get('release'))[0],e.get('waiting_since',0)))
    return sorted(w, key=lambda e: (0 if e.get('skips',0)>=2 else 1,
                                   0 if e.get('priority') or job_priority.urgent(e['job']) else 1,
                                   cal.date(e["job"], e.get("release"))[0], e.get("waiting_since", 0)))


def occupancy(reg, rq):
    # Pre-change waiters cached one extra slot. Only those processes need the
    # temporary reservation. Real work with a live render still counts below.
    held = {j for j, e in reg["edits"].items() if e["state"] in ("active", "promoted")
            and not (j == "CAP-HOLD" and e.get("cap_transition"))}
    return held | {j for j, a in rq.items() if sharing.busy(reg["edits"].get(j,{"state":""}),a) and not (reg['edits'].get(j,{}).get('reservation_parked') and reg['edits'].get(j,{}).get('state') in ('parked','waiting') and not a.get('running'))}


def settle(reg, now, rq, cal):
    """Reap stale slots, then promote waiters into free slots. Mutates reg; returns it."""
    # A waiter may outlive a change to hosts.json. Keep the last known cap
    # during a missing/partial read instead of granting extra slots.
    global CAP
    CAP = int(os.environ.get("EDITCAP_MAX") or _host_slots() or CAP)
    # Reconcile a committed handoff even if its caller exited before releasing.
    for job, entry in reg["edits"].items():
        if review_handoff.current(entry, review_handoff.handoff_time(cal.jobs.get(job))):
            entry.update(state="with-dan", since=now, reason="waiting on Dan's review or picks")
            _note(reg, now, job, "with Dan")
    for job, entry in list(reg["edits"].items()):
        if entry.get("state") == "with-dan" and review_handoff.completed(entry,cal.jobs.get(job)):
            reg["edits"].pop(job, None)
    reservation = job_priority.current()
    for j, e in reg['edits'].items():
        if reservation and job_priority.job_id(j)!=reservation['job'] and e['state'] in ('active','promoted'):
            activity=rq.get(j,{})
            # No killing/suspending: unknown holder state must finish before yielding.
            running=activity.get('running',activity.get('live',0))
            if not running:
                e.update(state='parked',reservation_parked=True,parked_since=now,parked_state=e['state'],
                         reason='M6 reserved for '+reservation['job'])
                _note(reg,now,j,'parked',reservation=reservation['job'])
        elif not reservation and e['state']=='parked':
            e.update(state='waiting',waiting_since=e.get('waiting_since',e.get('registered',now)),
                     reason='dedicated M6 released; restoring original place')
            _note(reg,now,j,'resumed waiting')
    for j, e in reg["edits"].items():
        a = rq.get(j, {})
        if e["state"] == "active":
            if sharing.busy(e,a) or a.get('last',0)>e.get('last_seen',0):
                e["last_seen"] = now if a.get("live") else a["last"]
            if now - e.get("last_seen", now) > LEASE_S:
                e.update(state="stalled", since=now, reason="no acquire or render-queue activity for 3 h; slot freed")
                _note(reg, now, j, "stalled")
        elif e["state"] == "promoted" and now - e.get("since", now) > RESERVE_S and not a.get("live"):
            e.update(state="stalled", since=now, reason="was given a slot but did not start within 90 min")
            _note(reg, now, j, "reservation expired")
    sharing.promote(sys.modules[__name__],reg,now,rq,cal,reservation)
    return reg


SETUP_STATES = ("finalized", "uploaded")      # setup and thumbnail work is exempt from the cap


def seat(reg, job, now):
    """Called by the render queue under the registry lock. True when JOB may start a production step.
    An edit without a slot joins the waiting line here, so rendering first can never get around the cap."""
    e = reg["edits"].get(job)
    if sharing.seated(e):
        return True
    if e is None and not job_code(job):
        return True                                    # not a video
    if e is None or e["state"] in ("with-dan", "stalled"):
        if (load_jobs().get(job) or {}).get("state") in SETUP_STATES:
            return True
        if e and e["state"] == "with-dan":             # keep the review link; use only a genuinely spare slot
            now, rq, cal = _context()
            settle(reg, now, rq, cal)
            _save(reg)
            return (len(occupancy(reg, rq) - {job}) < CAP
                    and not any(x["state"] in ("waiting", "paused", "returning") for x in reg["edits"].values()))
        e = _entry(reg, job, now, {})
        sharing.clean(e)
        for k in ("owner", "protocol", "attempts", "round", "epoch", "host"):
            e.pop(k, None)
        e.update(state="waiting", since=now, waiting_since=now, poll_at=now, auto_line=True,
                 reason="tried to render without a slot; waiting for edit capacity")
        _note(reg, now, job, "waiting (render without a slot)")
    now, rq, cal = _context()
    settle(reg, now, rq, cal)
    _save(reg)
    return sharing.seated(reg["edits"].get(job))


def _context(today=None):
    return time.time(), renderq_activity(), Calendar(today=today)


def _entry(reg, job, now, args):
    e = reg["edits"].get(job)
    if not e:
        e = reg["edits"][job] = {"job": job, "registered": now, "state": "new"}
    ai, wake = _who()
    for k, v in (("title", args.get("title")), ("type", args.get("type")), ("release", args.get("release"))):
        if v:
            e[k] = v
    if e['state'] in ('new','with-dan','stalled'):
        for field in ('wake','ai','waiter_pid','waiter_seen','waiter_start','link','question'):
            e.pop(field,None)
        e['request_at'] = now
    if ai:
        e["ai"] = ai
    if wake:
        e["wake"] = wake
    return e


def acquire(job, title=None, type_=None, release=None, today=None, ctx=None, priority=False, heartbeat=False):
    """(exit code, message). 0 = go, 3 = waiting."""
    try:
        from pathlib import Path as _AssetPath
        import runpy as _asset_runpy
        _assets = _asset_runpy.run_path(str(_AssetPath(__file__).resolve().parents[4] / '.claude/skills/_shared/deliver/assetbridge.py'))
        if ctx is None and not os.environ.get('EDITCAP_DIR'):
            _assets['event']('intake', job_code(job) or job, title or '')
    except Exception as _asset_error:
        print("Library update pending:", _asset_error, file=__import__("sys").stderr)
    job = job_code(job) or job
    if not os.environ.get('EDITCAP_DIR'):
        try:
            record=json.loads((Path.home()/'.absbyai-batch/registrations.json').read_text()).get(job)
        except FileNotFoundError:record=None
        if record and not (record.get('status')=='claimed' and record.get('token')==os.environ.get('EDIT_BATCH_TOKEN')):
            return EXIT_WAIT, '{}: batch owned; use batch.py takeover before chat production.'.format(job)
    try:
        with _locked():
            now, rq, cal = ctx or _context(today)
            reg = settle(_load(), now, rq, cal)
            previous = reg['edits'].get(job, {})
            ai, thread = _who()
            ec=sys.modules[__name__]
            ident=sharing.owner(ec)
            if previous.get('owner') and previous['state'] not in ('with-dan','stalled') and previous['owner']!=ident:
                return EXIT_WAIT,job+': different round owner'
            if heartbeat and (not previous or previous['state'] in ('with-dan','stalled')):
                return EXIT_WAIT,job+': no current owner to refresh'
            if previous and (sharing.touched(previous) or heartbeat):
                previous.update(last_seen=now,poll_at=now)
                _save(reg)
                if not heartbeat and previous.get('stop_for'):
                    return EXIT_WAIT,job+': finish only the current safe step'
                if heartbeat or (previous['state']=='active' and previous.get('share',{}).get('phase','resumed')=='resumed'):
                    return EXIT_GO,job+': '+previous['state']+(' (bounded units only)' if previous.get('loan') else '')
                return EXIT_WAIT,job+': '+previous['state']+'; use corrections JOB ATTEMPT when ready.'
            if (not ctx and not os.environ.get("EDIT_BATCH_TOKEN") and ai == "codex" and thread
                    and previous.get("state") in ("active", "waiting", "promoted", "parked")
                    and previous.get("ai") == "codex" and previous.get("wake")
                    and previous["wake"] != thread):
                return EXIT_WAIT, job + ": already assigned to a different Codex chat. Do not start a second editor."
            e = _entry(reg, job, now, dict(title=title, type=type_, release=release))
            if e['state'] in ('new','with-dan','stalled'):
                sharing.clean(e)
                for k in ('owner','protocol','attempts','round','epoch','host'):
                    e.pop(k,None)
                if ident and hostcfg.this_host() and sharing.switch(ec).is_file():
                    e.update(owner=ident,protocol=6,epoch=uuid.uuid4().hex,host=hostcfg.this_host())
            e['poll_at']=now
            if priority:e['priority']=True
            st = e.get("state")
            reservation=job_priority.current()
            if reservation and job_priority.job_id(job)!=reservation['job'] and st not in ('active',):
                if st!='parked':e.update(state='waiting',waiting_since=e.get('waiting_since',now))
                _save(reg)
                return EXIT_WAIT, '{}: parked/waiting for dedicated M6 job {}. Original owner and progress retained.'.format(job,reservation['job'])
            if st in ("active", "promoted"):
                if st == "promoted":
                    _note(reg, now, job, "started")
                e.update(state="active", last_seen=now, reason="")
                e.setdefault("active_since", now)
                if st == "promoted":
                    e["active_since"] = now
            elif sharing.busy(e,rq.get(job,{})) and len(occupancy(reg,rq))<=CAP:
                e.update(state="active", since=now, active_since=now, last_seen=now,
                         reason="already running in the render queue")
                _note(reg, now, job, "active (already running)")
            else:
                if st!='waiting':
                    e.update(state='waiting',since=now,waiting_since=now,reason='waiting for edit capacity')
                    _note(reg,now,job,'waiting')
                sharing.promote(ec,reg,now,rq,cal,reservation)
                if e['state']=='promoted':
                    e.update(state='active',since=now,active_since=now,last_seen=now,reason='')
                    _note(reg,now,job,'active')
            if e['state']=='active':e.pop('reservation_parked',None)
            _save(reg)
            if e["state"] == "active":
                return EXIT_GO, job+(": temporary slot. Run bounded units only." if e.get('loan') else ": edit slot held. Go.")
            line = [x["job"] for x in order(reg, cal)]
            d, why = cal.date(job, e.get("release"))
            return EXIT_WAIT, ("{}: WAITING, number {} of {} in line (release {}, {}). All {} edit slots are in use. "
                               "Do not render, generate or build. Claude: use editcap.py wait {} in the background. "
                               "Codex: keep this chat attached or create and read back a five-minute heartbeat in "
                               "the requesting chat through review delivery. A waiter alone only acquires a slot. "
                               "See scripts/edit-watch/README.md before leaving."
                               .format(job, line.index(job) + 1, len(line), d if d != UNDATED else "undated", why, CAP, job))
    except (LockTimeout, OSError) as ex:
        if not sharing.switch(sys.modules[__name__]).exists() and os.environ.get('EDITCAP_DIR') and not _host_slots():
            return EXIT_GO,job+': legacy cap unavailable, allowed.'
        return EXIT_WAIT,job+': cannot verify capacity: '+str(ex)


def release(job, review=False, ctx=None, today=None, handoff_at=None, question=None, link=None):
    job = job_code(job) or job
    try:
        with _locked():
            now, rq, cal = ctx or _context(today)
            reg = _load()
            e = reg["edits"].get(job)
            if e and e.get('owner') and handoff_at is None and sharing.owner(sys.modules[__name__])!=e['owner']:
                return EXIT_WAIT,job+': different round owner'
            if handoff_at is not None:
                if not e or not review_handoff.current(e, handoff_at):
                    return EXIT_GO, "{}: no current edit slot to release for this handoff.".format(job)
            if e is None and review:
                e = _entry(reg, job, now, {})
            if e is not None:
                if review:
                    e.update(state="with-dan", since=now, reason="waiting on Dan's review or picks")
                    if question and link or not e.get('review_event') or e['review_event'] < e.get('request_at',0):
                        e.pop("question", None)
                        e.pop("link", None)
                    e['review_event'] = handoff_at or now
                    if question and link:
                        e.update(question=question, link=link)
                    _note(reg, now, job, "with Dan")
                else:
                    reg["edits"].pop(job, None)
                    _note(reg, now, job, "finished")
            job_priority.update('release',job,reason='with Dan' if review else 'finished')
            import storage
            storage.consume(job)
            settle(reg, now, rq, cal)
            _save(reg)
            wakes = pending_wakes(reg)
    except (LockTimeout, OSError) as ex:
        warn("registry not available ({}); nothing released".format(ex))
        return (1 if handoff_at is not None else EXIT_GO), "{}: edit cap unavailable.".format(job)
    msg = ["{}: slot released{}.".format(job, " (with Dan)" if review else " (finished)")]
    if review and handoff_at is None and not os.environ.get("EDITCAP_DIR"):
        try:
            shared_dir = str(Path(__file__).resolve().parent.parent)
            if shared_dir not in sys.path:
                sys.path.insert(0, shared_dir)
            import notify_review
            notify_review.notify_review(
                job,
                title=(e.get("title") if isinstance(e, dict) else "") or "",
                url=link or "",
                note=question or "",
                request_at=(e or {}).get("request_at",0),
            )
        except Exception:
            pass
    if rq.get(job, {}).get("live"):
        msg.append("Note: {} still has {} step(s) in the render queue; they count as a slot until they finish."
                   .format(job, rq[job]["live"]))
    for w in wakes:
        msg.append(wake_line(w))
    return EXIT_GO, "\n".join(msg)


def wait(job, max_hours=24.0, poll=POLL_S, ctx_fn=None):
    """Block until JOB holds a slot. Records this process as the job's auto-start waiter."""
    job = job_code(job) or job
    t0 = time.time()
    while True:
        try:
            with _locked():
                now, rq, cal = ctx_fn() if ctx_fn else _context()
                reg = settle(_load(), now, rq, cal)
                e = reg["edits"].get(job)
                if e and e.get('owner') and e['owner']!=sharing.owner(sys.modules[__name__]):
                    return EXIT_WAIT
                if sharing.switch(sys.modules[__name__]).exists() and (not e or e['state'] in ('with-dan','stalled')):
                    return EXIT_WAIT
                if e is None or e["state"] in ("with-dan", "stalled"):
                    _save(reg)
                    code, msg = None, None
                else:
                    e["waiter_pid"] = os.getpid()
                    e["waiter_seen"] = now
                    e['waiter_start']=job_priority.pid_identity(os.getpid())
                    e['waiter_scheduler_version']=6
                    e['poll_at']=now
                    _save(reg)
                    code = "go" if e["state"] in ("promoted", "active") else "wait"
        except (LockTimeout, OSError) as ex:
            warn(str(ex))
            return EXIT_WAIT
        if code is None:                       # not registered (or registry wiped): register now
            c, m = acquire(job, ctx=ctx_fn() if ctx_fn else None)
            if c == EXIT_GO:
                print(m)
                return EXIT_GO
        elif code == "go":
            c, m = acquire(job, ctx=ctx_fn() if ctx_fn else None)
            print(m)
            return c
        if time.time() - t0 > max_hours * 3600:
            print("{}: still waiting after {} h; run `editcap.py wait {}` again.".format(job, max_hours, job))
            return EXIT_TIMEOUT
        time.sleep(min(poll,2) if sharing.switch(sys.modules[__name__]).exists() else poll)


def pending_wakes(reg, ai=None):
    """Promoted edits whose auto-start waiter is not running and that were not messaged yet."""
    out = []
    for e in reg["edits"].values():
        if e["state"] != "promoted" or e.get("wake_sent") or _alive(e.get("waiter_pid")):
            continue
        if ai and e.get("ai") != ai:
            continue
        out.append(e)
    return out


def wake_line(e):
    msg = ("A video edit slot is free for {}. Run `python3 .claude/skills/_shared/editcap/editcap.py acquire {}`, "
           "then continue the edit.".format(e["job"], e["job"]))
    if e.get("ai") == "claude" and e.get("wake"):
        return "WAKE claude {} :: {}".format(e["wake"], msg)
    if e.get("ai") == "codex" and e.get("wake"):
        return "WAKE codex {} :: {}".format(e["wake"], msg)
    if e.get("ai") == "gemini" and e.get("wake"):
        return "WAKE gemini {} :: {}".format(e["wake"], msg)
    return "WAKE unknown ({}) :: {}".format(e["job"], msg)


def wakes(claim=False, ai=None):
    try:
        with _locked():
            now, rq, cal = _context()
            reg = settle(_load(), now, rq, cal)
            out = pending_wakes(reg, ai)
            if claim:
                for e in out:
                    e["wake_sent"] = now
                    _note(reg, now, e["job"], "wake claimed")
            _save(reg)
    except (LockTimeout, OSError) as ex:
        warn("registry not available ({})".format(ex))
        return []
    return [wake_line(e) for e in out]


def forget(job):
    job = job_code(job) or job
    with _locked():
        reg = _load()
        reg["edits"].pop(job, None)
        _note(reg, time.time(), job, "forgotten")
        _save(reg)


# ------------------------------------------------------------------------------------------------ status
def _ago(t, now):
    if not t:
        return "?"
    s = max(0, now - t)
    return "{} min".format(int(s // 60)) if s < 5400 else "{:.1f} h".format(s / 3600)


def _pretty(d):
    if d == UNDATED:
        return "undated"
    if d == LATER:
        return "2027 (tentative)"
    return dt.date.fromisoformat(d).strftime("%a %b %-d")


def view(today=None, ctx=None):
    """The registry as it would be after settling, without writing anything."""
    now, rq, cal = ctx or _context(today)
    try:
        with open(DIR / "registry.json") as f:
            reg = json.load(f)
        reg.setdefault("log", [])
    except FileNotFoundError:
        reg = _empty()
    except (OSError, ValueError) as e:
        raise RuntimeError("registry unreadable; occupancy unknown ({})".format(e))
    if reg.get("edits", {}).get("CAP-HOLD", {}).get("cap_transition"):
        del reg["edits"]["CAP-HOLD"]  # Hide only the migration reservation in read-only views.
    return settle(reg, now, rq, cal), now, rq, cal


def continuation(e, now):
    if e.get("ai") == "codex":
        try:
            proof = json.loads((Path.home()/".absbyai-edit-watch"/"proof.json").read_text())
            row = proof["jobs"][e["job"]]
            if (0 <= now - proof["at"] < 300 and row["thread"] == e["wake"]
                    and row["request"] == e.get("request_at", e.get("waiting_since") or e["since"])):
                return row["coverage"]
        except (OSError, ValueError, KeyError, TypeError):
            pass
        return "restart unverified; keep requesting chat attached"
    return ("auto-start armed" if _alive(e.get("waiter_pid")) else
            "gemini chat" if e.get("ai") == "gemini" else "no auto-start process running")


def status(as_json=False, ctx=None):
    reg, now, rq, cal = view(ctx=ctx)
    used = occupancy(reg, rq)
    ed = reg["edits"]
    jobs = cal.jobs
    title = lambda j: (ed.get(j, {}).get("title") or (jobs.get(j) or {}).get("title") or "").strip()
    line = order(reg, cal)
    if as_json:
        return json.dumps(dict(cap=CAP, in_use=sorted(used), edits=ed, waiting_order=[e["job"] for e in line],
                               renderq=rq, dates={j: cal.date(j, ed.get(j, {}).get("release")) for j in
                                                  set(ed) | set(rq)}), indent=1)
    out = ["Edit slots: {} at once (Claude and Codex together). In use: {}. Free: {}.".format(
        CAP, len(used), max(0, CAP - len(used)))]
    out.append("")
    for j,e in ed.items():
        if sharing.touched(e):
            out.append(j+" "+e.get("share",{}).get("phase",e["state"])+" "+e.get("loan","")+" "+e.get("share",{}).get("attempt",""))
    out.append("ACTIVE (doing production work)")
    n = 0
    for j in sorted(used, key=lambda j: ed.get(j, {}).get("active_since", ed.get(j, {}).get("since", now))):
        n += 1
        e = ed.get(j)
        a = rq.get(j, {})
        rqtxt = ", {} render-queue step(s) running or waiting".format(a["live"]) if a.get("live") else ""
        if e is None:
            out.append("  {}. {} {}: not registered, counted because it has steps in the render queue{}".format(
                n, j, title(j), rqtxt))
        elif e["state"] == "promoted":
            out.append("  {}. {} {} [{}]: slot reserved {} ago, editor start unconfirmed{}".format(
                n, j, title(j), e.get("ai", "?"), _ago(e.get("since"), now),
                "" if _alive(e.get("waiter_pid")) else " (no auto-start process running: needs a wake message)"))
        elif e["state"] == "active":
            out.append("  {}. {} {} [{}]: active {}, last activity {} ago{}".format(
                n, j, title(j), e.get("ai", "?"), _ago(e.get("active_since", e.get("since")), now),
                _ago(e.get("last_seen"), now), rqtxt))
        else:
            out.append("  {}. {} {} [{}]: marked {} but still has steps in the render queue{}".format(
                n, j, title(j), e.get("ai", "?"), e["state"], rqtxt))
    if not n:
        out.append("  (none)")
    out.append("")
    out.append("WAITING, in start order (soonest release first)")
    for i, e in enumerate(line, 1):
        d, why = cal.date(e["job"], e.get("release"))
        armed = continuation(e, now)
        out.append("  {}. {} {} [{}]: release {} ({}), waiting {}, {}".format(
            i, e["job"], title(e["job"]), e.get("ai", "?"), _pretty(d), why, _ago(e.get("waiting_since"), now), armed))
    if not line:
        out.append("  (none)")
    rest = [e for e in ed.values() if e["state"] in ("with-dan", "stalled")]
    if rest:
        out.append("")
        out.append("NOT HOLDING A SLOT")
        for e in sorted(rest, key=lambda e: e["state"]):
            out.append("  {} {} [{}]: {} {} ago: {}".format(
                e["job"], title(e["job"]), e.get("ai", "?"), "with Dan" if e["state"] == "with-dan" else "stalled",
                _ago(e.get("since"), now), e.get("reason", "")))
    return "\n".join(out)


def summary_line(ctx=None):
    """One line for renderq status."""
    reg, now, rq, cal = view(ctx=ctx)
    used = sorted(occupancy(reg, rq))
    line = [e["job"] for e in order(reg, cal)]
    return "Edit slots: {} of {} in use ({}){}. Details: editcap.py status".format(
        len(used), CAP, ", ".join(used) or "none",
        "; {} waiting: {}".format(len(line), ", ".join(line)) if line else "; nobody waiting")


# ------------------------------------------------------------------------------------------------ CLI
def _opts(rest, names):
    o, pos, k = {}, [], 0
    while k < len(rest):
        x = rest[k]
        if x in names:
            if names[x]:
                o[x] = rest[k + 1] if k + 1 < len(rest) else ""
                k += 2
                continue
            o[x] = True
        else:
            pos.append(x)
        k += 1
    return o, pos


def main(argv):
    if argv[:1] == ["acquire"]:
        print("RULES: read Docs/rules/video-editing.md if you have not this session", file=sys.stderr)
    if not argv or argv[0] in ("-h", "--help", "help") or any(x in ("-h", "--help") for x in argv[1:]):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    if cmd=="sharing" and rest in (["enable"],["disable"]):
        ec=sys.modules[__name__]
        with _locked():
            flag=sharing.switch(ec)
            flag.parent.mkdir(parents=True,exist_ok=True)
            if rest==['enable']:
                flag.touch()
            else:
                flag.unlink(missing_ok=True)
                reg=_load()
                for b in reg['edits'].values():
                    if b.get('loan'):
                        sharing.unlink(ec,reg,b,time.time())
                _save(reg)
        return 0
    if cmd == "selftest":
        sys.path.insert(0, str(HERE))
        import selftest                                       # noqa: E402
        return selftest.main()
    if cmd == "status":
        o, _ = _opts(rest, {"--json": False})
        print(status(as_json=bool(o.get("--json"))))
        return 0
    if cmd == "wakes":
        o, _ = _opts(rest, {"--claim": False, "--ai": True})
        for w in wakes(claim=bool(o.get("--claim")), ai=o.get("--ai")):
            print(w)
        return 0
    o, pos = _opts(rest, {"--title": True, "--type": True, "--release": True, "--review": False, "--question": True, "--link": True, "--max-hours": True, "--priority": False})
    if not pos:
        sys.exit("usage: editcap.py {} JOB".format(cmd))
    if any(x.startswith("-") for x in pos):
        print("editcap: unknown option; use editcap.py {} --help".format(cmd), file=sys.stderr)
        return 2
    job = pos[0]
    batch_owned = False
    if cmd in ("acquire", "heartbeat", "wait", "corrections", "clean") and not os.environ.get("EDITCAP_DIR"):
        registry_path = Path.home()/".absbyai-batch/registrations.json"
        try:
            batch_row = json.loads(registry_path.read_text()).get(job)
        except FileNotFoundError:
            batch_row = None
        if batch_row:
            batch_owned = (batch_row.get("status") == "claimed" and
                           batch_row.get("token") == os.environ.get("EDIT_BATCH_TOKEN"))
            if not batch_owned:
                print("{}: owned by batch {}; use batch.py takeover before chat production.".format(job,batch_row["batch"]))
                return EXIT_WAIT
    if cmd in ("acquire", "heartbeat", "wait", "corrections", "clean") and not batch_owned:
        # Old chats already call acquire on resume. Surface remote ownership here
        # before touching this Mac's registry, without asking Dan to add a prompt.
        try:
            sys.path.insert(0, str(SHARED / "editroute"))
            import resume as edit_resume
            route_code = edit_resume.check(job)
        except Exception as ex:
            print("editcap: cannot verify this edit's Mac ({}); no slot acquired. Retry the ownership check."
                  .format(ex))
            return 6
        if route_code:
            return route_code
    if cmd in ('corrections','clean'):
        if len(pos)!=2:
            sys.exit('Supply JOB and exact review attempt')
        while True:
            st=sharing.signal(sys.modules[__name__],job,'return' if cmd=='corrections' else 'clean',pos[1])
            if cmd=='clean' or st=='active':
                print(job,st)
                return 0
            time.sleep(1)
    if cmd in ("acquire", "heartbeat"):
        if o.get("--release") and not re.match(r"\d{4}-\d{2}-\d{2}$", o["--release"]):
            sys.exit("--release must be YYYY-MM-DD")
        code, msg = acquire(job, o.get("--title"), o.get("--type"), o.get("--release"), priority=bool(o.get("--priority")),heartbeat=cmd=="heartbeat")
        print(msg)
        return code
    if cmd == "handoff":
        if len(pos) != 2:
            sys.exit("usage: editcap.py handoff JOB REVIEW_TIMESTAMP")
        code, msg = release(job, review=True, handoff_at=float(pos[1]))
        print(msg)
        return code
    if cmd == "release":
        if bool(o.get("--question")) != bool(o.get("--link")) or (o.get("--question") and not o.get("--review")):
            sys.exit("Use --review --question QUESTION --link REVIEW_URL together.")
        code, msg = release(job, review=bool(o.get("--review")), question=o.get("--question"), link=o.get("--link"))
        print(msg)
        return code
    if cmd == "wait":
        return wait(job, max_hours=float(o.get("--max-hours") or 24))
    if cmd == "forget":
        forget(job)
        print("{}: forgotten.".format(job))
        return 0
    sys.exit("unknown command: " + cmd)


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except SystemExit:
        raise
    except Exception as ex:                                    # fail-open on any bug
        if sys.argv[1:2] == ["handoff"]:
            warn("review handoff failed: {}".format(ex))
            sys.exit(1)
        if sys.argv[1:2] in (["acquire"], ["wait"]) and not os.environ.get("EDITCAP_DIR"):
            warn("cannot verify a free edit slot ({}: {}); wait and retry".format(type(ex).__name__, ex))
            sys.exit(EXIT_WAIT)
        warn("unexpected error ({}: {}); allowing (fail-open)".format(type(ex).__name__, ex))
        sys.exit(0)

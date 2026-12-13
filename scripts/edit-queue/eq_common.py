#!/usr/bin/env python3
"""Shared pieces of the overnight edit queue: config, routing, executor commands, the scoreboard.

Nothing here decides anything. `dispatcher.py` decides what to launch, `runner.py` runs one job, and
`queue.py` stays the only writer of job state. Procedure and the plain-language tour: README.md here.

⚠ This folder holds a file named queue.py, which shadows Python's standard `queue` module for any script
started from here (logging.handlers and concurrent.futures import it). Every script in this folder calls
`unshadow()` first and loads its siblings with `sibling()`, never with a bare `import queue`.
"""
import contextlib, datetime, fcntl, glob, importlib.util, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CODE_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ROOT = os.environ.get("EDIT_QUEUE_PROJECT_ROOT") or CODE_ROOT
DATA = os.path.join(ROOT, "scripts", "edit-queue")
RELEASE = os.environ.get("EDIT_QUEUE_RELEASE")
FFMPEG = os.path.join(HERE, "runtime-bin", "ffmpeg") if RELEASE else os.path.join(ROOT, "Media", "video_edit", "bin", "ffmpeg")
CONFIG = os.environ.get("EDIT_QUEUE_CONFIG") or os.path.join(DATA, "config.json")   # env override: tests only
SCOREBOARD = os.environ.get("EDIT_QUEUE_SCOREBOARD") or os.path.join(DATA, "scoreboard.json")
PAUSE_FILE = os.environ.get("EDIT_QUEUE_PAUSE_FILE") or os.path.join(DATA, "PAUSE")
PREAMBLE = os.path.join(HERE, "preamble.md")
REVIEWER_BRIEF = os.path.join(HERE, "reviewer-brief.md")
BUDGET_NAME = "BUDGET.json"


def unshadow():
    sys.path[:] = [p for p in sys.path if os.path.abspath(p or os.getcwd()) != HERE]


def sibling(name):
    """Load scripts/edit-queue/<name>.py under the module name eq_<name>."""
    alias = "eq_" + name
    if alias in sys.modules:
        return sys.modules[alias]
    spec = importlib.util.spec_from_file_location(alias, os.path.join(HERE, name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[alias] = mod
    spec.loader.exec_module(mod)
    return mod


def load_config(path=None):
    with open(path or CONFIG) as f:
        cfg = json.load(f)
    if RELEASE and path is None:
        with open(os.path.join(HERE, "config.json")) as f:
            cfg["executors"] = json.load(f)["executors"]
    return cfg


def save_config(cfg, path=None):
    path = path or CONFIG
    if RELEASE:
        # A group pause edits live settings without replacing the site's executor configuration.
        with open(path) as f:
            cfg = dict(cfg, executors=json.load(f)["executors"])
    with open(path + ".tmp", "w") as f:
        json.dump(cfg, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(path + ".tmp", path)


# ---------------------------------------------------------------- routing

def group_of(job_id):
    return job_id.split("-")[0].upper()


def executor_for(job_id, cfg):
    """Dan's routing table. None = this group is never launched by the queue (RX, or an unknown prefix)."""
    g = group_of(job_id)
    if g in cfg.get("not_queued", []):
        return None
    ex = cfg["routing"].get(g)
    return ex if ex in cfg["executors"] else None


def paused_reason(job_id, executor, cfg):
    """Circuit breaker: a group paused for one executor (or for 'any')."""
    for p in cfg.get("paused_groups", []):
        if p.get("group") == group_of(job_id) and p.get("executor") in (executor, "any"):
            return p.get("reason") or "paused"
    return None


# ---------------------------------------------------------------- work directories

def work_dir(cfg, job_id):
    return os.environ.get('EDIT_QUEUE_WORKDIR') or os.path.join(cfg["work_root"], job_id)


def work_need(job):
    return float(job.get('need_gb', {'S': 10.0, 'M': 20.0, 'L': 40.0}[job['size']]))



def asset_allowed_roots(cfg):
    """Resolve the explicit packet source roots. Relative entries are repo-relative."""
    out = []
    for root in cfg.get("asset_approval", {}).get("allowed_source_roots", []):
        root = os.path.expanduser(root)
        out.append(os.path.abspath(root if os.path.isabs(root) else os.path.join(ROOT, root)))
    return out


def non_queue_files(path):
    """Anything in a work directory that the queue itself did not write = a session started building there."""
    try:
        owned = {"WORK_PACKET.json", BUDGET_NAME, BUDGET_NAME + ".lock"}
        return [n for n in os.listdir(path) if n not in owned and not n.startswith(("queue-", "._", ".DS_Store"))]
    except OSError:
        return []


def existing_work_dirs(cfg, job_id):
    """Hand-fired jobs named their folders ra01, ds-17, AV-01. One with a build in it means: someone has
    been here, so the queue keeps out. A folder holding only the queue's own logs does not count."""
    roots = [cfg['work_root']]
    if not os.environ.get('EDIT_QUEUE_CONFIG'):
        from pathlib import Path
        sys.path.insert(0, str(Path(CODE_ROOT)/'.claude/skills/_shared/editroute'))
        import editroute
        host = editroute.me()
        hc = editroute.cfg().get('hosts', {}).get(host, {})
        roots = [editroute._renderq().INTERNAL_WORK, *(Path('/Volumes')/drive/'_edit_work'
                 for drive in hc.get('work_before_internal', []) if os.path.ismount(Path('/Volumes')/drive))]
    want = {job_id.lower(), job_id.lower().replace("-", "")}
    hits = []
    for root in roots:
        try:
            names = os.listdir(root)
        except OSError:
            continue
        hits.extend(n for n in names if n.lower() in want and non_queue_files(os.path.join(root, n)))
    return hits


# ---------------------------------------------------------------- per-job work budgets

def job_budget(job, cfg, no_budget=False):
    """Resolve the size row, then apply a job's explicit override. The absolute ceiling always wins."""
    size = job.get("size")
    try:
        values = dict(cfg["budget"]["sizes"][size])
    except KeyError as exc:
        raise ValueError(f"no budget is configured for job size {size!r}") from exc
    override = job.get("budget") or {}
    if not isinstance(override, dict):
        raise ValueError("job budget override must be an object")
    unknown = set(override) - {"edit_hours", "full_renders", "review_hours"}
    if unknown:
        raise ValueError(f"unknown job budget field(s): {', '.join(sorted(unknown))}")
    values.update(override)
    for key in ("edit_hours", "review_hours"):
        if not isinstance(values.get(key), (int, float)) or isinstance(values.get(key), bool) or values[key] <= 0:
            raise ValueError(f"budget {key} must be a positive number")
    if (not isinstance(values.get("full_renders"), int) or isinstance(values.get("full_renders"), bool)
            or values["full_renders"] < 1):
        raise ValueError("budget full_renders must be a positive integer")
    outer = float(cfg["claims"]["max_job_hours"])
    soft = float(cfg["budget"].get("soft_deadline_fraction", 0.7))
    if not 0 < soft < 1:
        raise ValueError("budget soft_deadline_fraction must be between 0 and 1")
    source = "no-budget override" if no_budget else ("job override" if override else f"size {size}")
    return {
        "enabled": not no_budget,
        "source": source,
        "edit_hours": outer if no_budget else min(float(values["edit_hours"]), outer),
        "review_hours": outer if no_budget else min(float(values["review_hours"]), outer),
        "full_renders": None if no_budget else int(values["full_renders"]),
        "soft_deadline_fraction": soft,
    }


def start_budget(job, cfg, workdir, run_id, no_budget=False, preserve_renders=False, now=None):
    """Write the launch's clock before its runner starts. Preserve render use for Phase 2 finishing."""
    values = job_budget(job, cfg, no_budget)
    now = now or datetime.datetime.now().astimezone()
    if now.tzinfo is None:
        now = now.astimezone()
    path = os.path.join(workdir, BUDGET_NAME)
    renders_used = 0
    if preserve_renders and os.path.exists(path):
        try:
            with open(path) as fh:
                renders_used = int(json.load(fh).get("renders_used") or 0)
        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            renders_used = 0
    deadline = now + datetime.timedelta(hours=values["edit_hours"])
    soft = now + datetime.timedelta(hours=values["edit_hours"] * values["soft_deadline_fraction"])
    doc = {
        "schema": 1,
        "job": job["id"],
        "run_id": run_id,
        "size": job.get("size"),
        "enabled": values["enabled"],
        "source": values["source"],
        "started": now.isoformat(timespec="microseconds"),
        "deadline": deadline.isoformat(timespec="microseconds"),
        "soft_deadline": soft.isoformat(timespec="microseconds"),
        "hours_allowed": values["edit_hours"],
        "review_hours_allowed": values["review_hours"],
        "max_full_renders": values["full_renders"],
        "renders_used": renders_used,
        "hours_used": 0.0,
        "review_hours_used": 0.0,
        "exceeded": False,
    }
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(doc, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)
    return doc


def load_budget(workdir):
    with open(os.path.join(workdir, BUDGET_NAME)) as fh:
        return json.load(fh)


def scoreboard_budget(doc):
    return {
        "hours_allowed": doc["hours_allowed"],
        "hours_used": 0.0,
        "renders_allowed": doc["max_full_renders"],
        "renders_used": doc["renders_used"],
        "review_hours_allowed": doc["review_hours_allowed"],
        "review_hours_used": 0.0,
        "exceeded": False,
        "enabled": doc["enabled"],
        "source": doc["source"],
    }


# ---------------------------------------------------------------- executors

def _version_key(path):
    m = re.search(r"/claude-code/([0-9.]+)/", path)
    return tuple(int(x) for x in m.group(1).split(".")) if m else ()


def resolve_binary(executor, cfg):
    ex=cfg['executors'][executor]
    candidates=[os.path.expanduser(ex['binary'])] if ex.get('binary') else []
    patterns=ex.get('binary_globs',[])+([ex['binary_glob']] if ex.get('binary_glob') else [])
    hits=[p for pattern in patterns for p in glob.glob(os.path.expanduser(pattern))]
    candidates+=sorted(hits,key=lambda p:(_version_key(p),p),reverse=True)
    candidates+=[os.path.expanduser(x) for x in ex.get('binary_candidates',[])]
    return next((p for p in candidates if os.path.isabs(p) and os.path.isfile(p) and os.access(p,os.X_OK)),None)


def build_command(executor, cfg, workdir, role="edit"):
    """The exact argv that ran (Codex) or is expected to run (Claude) with no human prompt. Prompt goes on stdin."""
    if role.startswith("review") and role != "review-canary":
        return [sys.executable, os.path.join(CODE_ROOT, ".claude/skills/_shared/xreview/queue_review.py")]
    if executor=="claude" and role.endswith("canary"):
        raise ValueError("No automatic Claude test sessions")
    ex = cfg["executors"][executor]
    binary = resolve_binary(executor, cfg)
    if not binary:
        raise FileNotFoundError(f"no {executor} binary found")
    if executor == "codex":
        if role == "review-canary":
            reviewer_cli = os.path.expanduser("~/.absbyai-edit-runtime/tools/0.177.1/bin/codex")
            if os.path.isfile(reviewer_cli):
                binary = reviewer_cli
        cmd = [binary, "exec", "-C", ROOT, "-s", ex.get("sandbox", "workspace-write"),
               "-c", 'approval_policy="never"', "-c", "sandbox_workspace_write.network_access=true",
               "--add-dir", workdir]
        for d in ex.get("extra_writable_dirs", []):
            d = os.path.expanduser(d)
            if os.path.isdir(d):
                cmd += ["--add-dir", d]
        if ex.get("model"):
            cmd += ["-m", "gpt-6.3-astra" if role == "review-canary" else ex["model"]]
        if ex.get("effort"):
            cmd += ["-c", f'model_reasoning_effort="{ex["effort"]}"']
        return cmd + ["-c", 'service_tier="default"', "-"]
    cmd = [binary, "-p", "--permission-mode", ex.get("permission_mode", "bypassPermissions"),
           "--add-dir", workdir, "--output-format", "text"]
    if ex.get("model"):
        cmd += ["--model", ex["model"]]
    if ex.get("effort"):
        cmd += ["--effort", ex["effort"]]
    if ex.get("no_mcp_servers"):
        cmd += ["--strict-mcp-config"]     # no connectors at all: nothing to post, send or upload with
    if ex.get("disallowed_tools"):
        cmd += ["--disallowedTools", ",".join(ex["disallowed_tools"])]
    return cmd


def model_ok(executor,cfg):
    ex=cfg['executors'][executor];model=ex.get('model');effort=ex.get('effort')
    if executor=='claude':
        return (model in ('opus','claude-opus-5-5') and effort=='high','Claude must use the configured Opus/high policy')
    try:
        with open(os.path.expanduser('~/.codex/models_cache.json')) as f:catalog=json.load(f)
        hit=next(m for m in catalog.get('models',[]) if (m.get('slug') or m.get('id'))==model)
        levels=[v.get('effort') if isinstance(v,dict) else v for v in hit.get('supported_reasoning_levels',[])]
        return effort in levels,'Codex model/effort checked against this client catalog'
    except (OSError,ValueError,StopIteration,TypeError,AttributeError):return False,'Codex model availability unverified in this client catalog'


def readiness(executor,cfg):
    binary=resolve_binary(executor,cfg);model,why=model_ok(executor,cfg)
    login,login_why=auth_ok(executor,cfg)
    return dict(binary=binary,binary_ready=bool(binary),model_ready=model,model_reason=why,
                login_ready=login,login_reason=login_why,quota='unverified without a real session',
                policy='PAUSED' if os.path.exists(PAUSE_FILE) else 'not paused')


def auth_ok(executor, cfg, run=None):
    """Free sign-in check (no tokens). True / False, plus a sentence for the page."""
    import subprocess
    ex = cfg["executors"][executor]
    binary = resolve_binary(executor, cfg)
    if not binary or not os.path.exists(binary):
        return False, f"{executor}: program not found"
    model,why=model_ok(executor,cfg)
    if not model:return False,why
    if not ex.get("auth_check"):
        return False, executor+': sign-in readiness unverified (no non-billable check configured)'
    try:
        r = (run or subprocess.run)([binary] + ex["auth_check"], capture_output=True, text=True, timeout=60)
        if executor=='codex':
            return (True,'quota/entitlement unverified') if r.returncode==0 and 'logged in using' in (r.stdout+r.stderr).lower() and 'not logged' not in (r.stdout+r.stderr).lower() else (False,'codex: signed out or login check failed')
        if r.returncode==0 and json.loads(r.stdout).get("loggedIn"):
            return True, "quota/entitlement unverified"
        return False, f"{executor}: not signed in. Dan signs in once: run the program in Terminal and type /login"
    except Exception as e:   # unreadable answer = not proven = not OK
        return False, f"{executor}: sign-in check failed ({e!s:.200})"


# ---------------------------------------------------------------- scoreboard

@contextlib.contextmanager
def _sb_lock():
    with open(SCOREBOARD + ".lock", "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def scoreboard_load():
    if not os.path.exists(SCOREBOARD):
        return {"schema": 1, "runs": []}
    with open(SCOREBOARD) as f:
        return json.load(f)


def _sb_save(sb):
    with open(SCOREBOARD + ".tmp", "w") as f:
        json.dump(sb, f, indent=1, ensure_ascii=False)
        f.write("\n")
    os.replace(SCOREBOARD + ".tmp", SCOREBOARD)


def scoreboard_add(row):
    with _sb_lock():
        sb = scoreboard_load()
        sb["runs"].append(row)
        _sb_save(sb)


def scoreboard_update(run_id, **fields):
    with _sb_lock():
        sb = scoreboard_load()
        for r in sb["runs"]:
            if r["run_id"] == run_id:
                r.update(fields)
        _sb_save(sb)


def scoreboard_latest(job_id):
    runs = [r for r in scoreboard_load()["runs"] if r["job"] == job_id]
    return runs[-1] if runs else None


def scoreboard_get(run_id):
    return next((r for r in scoreboard_load()["runs"] if r["run_id"] == run_id), None)


def new_run_row(job, executor, cfg, now=None, budget_doc=None):
    now = now or datetime.datetime.now()
    revision_number = int((job.get("queue_revision") or {}).get("round", 0))
    if budget_doc is None:
        values = job_budget(job, cfg)
        budget_doc = {
            "hours_allowed": values["edit_hours"], "review_hours_allowed": values["review_hours"],
            "max_full_renders": values["full_renders"], "renders_used": 0,
            "enabled": values["enabled"], "source": values["source"],
        }
    return {
        "run_id": f"{job['id']}-{now.strftime('%Y%m%d-%H%M%S')}", "job": job["id"], "group": group_of(job["id"]),
        "title": job.get("title", ""), "size": job.get("size", ""), "executor": executor,
        "reviewer": "xreview", "started": now.isoformat(timespec="seconds"),
        "ended": None, "wall_hours": None, "outcome": "running", "reviewer_verdicts": [],
        "first_pass_gate": None, "revision_number": revision_number, "revision_rounds": revision_number,
        "model_usage": [], "paid_provider_costs": None, "generation_spend_usd": None,
        "budget": scoreboard_budget(budget_doc) if budget_doc else None,
        "dan_verdict": None, "dan_words": None, "systemic_reason": None, "corpus_entry": None,
        "asset_flow": {
            "schema": 1, "launch_state": job.get("state"), "packet_visible_at": None,
            "stage_one_ended": None, "assets_approved_at": None, "finishing_started": None,
            "finishing_ended": None, "human_wait_hours": None,
            "approval_submissions": 0, "approval_rejections": 0,
            "full_render_count": 0, "reused_scenes": [], "rebuilt_scenes": [],
            "reused_audio": None, "reused_transcript": None, "reused_assets": [],
        },
        "log": os.path.join(work_dir(cfg, job["id"]), "queue-run.log"),
    }


def model_usage_record(executor, cfg, role, output=""):
    """Record only per-session usage the launcher actually exposes."""
    ex = cfg["executors"][executor]
    match = re.search(r"tokens used\s*[\r\n]+\s*([\d,]+)", output or "", re.I)
    return {
        "role": role,
        "executor": executor,
        "model": ex.get("model") or None,
        "effort": ex.get("effort") or None,
        "total_tokens": int(match.group(1).replace(",", "")) if match else None,
        "input_tokens": None,
        "cached_input_tokens": None,
        "output_tokens": None,
        "available_tokens": None,
        "measurement": "available_total_only" if match else "unavailable",
        "reason": ("CLI exposed only total tokens; input/output/cache split is unavailable."
                   if match else "Per-session token counts were not exposed in this CLI output; account-wide allowance is not attributed to one video."),
        "available_tokens_reason": "The executors do not expose a per-session or per-video remaining-token allowance.",
    }

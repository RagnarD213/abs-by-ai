#!/usr/bin/env python3
"""Subscription-first Veo/Omni motion for Antigravity, Claude and Codex (Dan, 2026-12-06):
1st: Official Google Gemini API (`gemini-omni-1.2-flash` Interactions API) using ONLY Dan's included monthly
     Google AI Ultra free developer credits, guarded by a hard local monthly cap (never buys credits / cash).
2nd: Google Flow in Chrome (`FLOW-RUNBOOK.md`, paced) once free monthly API credits hit the safety cap (or for
     --veo-only shots like shirtless AI Dan that Omni refuses).
3rd: Paid Replicate API fallback ONLY after documented failure of both free paths or Dan's explicit override.

usage:
  veo.py route [--said "Dan's words"] [--seconds 8] [--resolution 720p] [--veo-only]
               [--subscription-failed "evidence/reason" | --api-request "explicit override"]
  veo.py google-budget [--set USD] [--cushion PCT]     show or set monthly free-credit cap (hard stop before cash)
  veo.py google-api JOBDIR ID [--seconds 4|6|8] [--resolution 720p|1080p]   generate via free Google API credits
  veo.py add JOBDIR ID --start S.png [--end E.png] --prompt-file P.txt [--seconds 8] [--aspect 16:9] [--model fast]
             [--takes 1] [--skip-gate "why"]          adds a clip to JOBDIR/veo/job.json; approved frames only (framecheck)
  veo.py status JOBDIR                                 table of every clip, its route, takes and timings
  veo.py mark JOBDIR ID submitted|failed|skipped [--note ...] [--credits-left N]   the Flow agent records progress
  veo.py collect JOBDIR ID --from PATH_OR_URL [--credits-left N]   files a finished Flow take as JOBDIR/veo/<ID>-flow-tN.mp4
  veo.py credits [--set N]                             last known Flow credit balance and the spend log
  veo.py api JOBDIR ID (--rush "Dan's words" | --paid-ok "Dan's words")   paid Replicate Veo 3.1 Fast for one clip
"""
import argparse, base64, fcntl, hashlib, io, json, os, re, shutil, subprocess, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEDGER = os.path.expanduser("~/.absbyai-veo-ledger.jsonl")          # account-wide: Antigravity, Claude and Codex share it
GOOGLE_BUDGET = os.path.expanduser("~/.absbyai-google-api-budget.json")  # hard monthly cap so free developer credits never spill into cash
GOOGLE_BUDGET_LOCK = os.path.expanduser("~/.absbyai-google-api-budget.lock")
PICKS = os.path.expanduser("~/.absbyai-video-model-picks.jsonl")    # Dan's picks between models, read by the monthly model watch
RUSH = re.compile(r"\b(rush|rushed|rushing|accelerate|accelerated|as fast as possible|asap)\b", re.I)
CREDITS = {"lite": 10, "fast": 20, "quality": 100, "omni": 12}      # Flow per generation, Pro rates 2026-10-17 (Ultra since 10-20 may be lower; the live popover wins)
API_MODEL, API_USD_S = "google/veo-3.1-fast", 0.10                  # Replicate, 1080p, no audio
GOOGLE_VIDEO_MODEL = "gemini-omni-1.2-flash"
GOOGLE_RATES_PER_M = {"input": 1.50, "text_output": 9.00, "thought": 9.00, "video_output": 12.00}
GOOGLE_EST_USD_S = {"360p": 0.03, "720p": 0.08, "1080p": 0.12}      # conservative pre-flight estimate per second before safety cushion
DEFAULT_FREE_MONTHLY_CAP_USD = 35.0                                 # conservative default under Ultra 5x ($40/mo); raise via `google-budget --set 90` for Ultra 20x ($100/mo)
DEFAULT_SAFETY_CUSHION_PCT = 15.0                                   # 15% buffer counted against cap so rounding never spills onto a card


def _find(tool):
    for p in (os.path.join(REPO, "Media/video_edit/bin", tool), f"/Volumes/Extreme/_edit_work/bin/{tool}",
              f"/opt/homebrew/bin/{tool}", f"/usr/local/bin/{tool}", shutil.which(tool) or ""):
        if p and os.path.exists(p):
            return p
    raise SystemExit(f"{tool} not found")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def jpath(jobdir):
    return os.path.join(os.path.abspath(jobdir), "veo", "job.json")


def load(jobdir):
    p = jpath(jobdir)
    return json.load(open(p)) if os.path.exists(p) else {"job": os.path.basename(os.path.abspath(jobdir)), "clips": []}


def save(jobdir, J):
    p = jpath(jobdir); os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp"; json.dump(J, open(tmp, "w"), indent=1); os.replace(tmp, p)


def update(jobdir, fn):
    """re-read job.json under a lock, apply fn(J), save: two `api` runs at once each wrote back the copy they loaded
    minutes earlier, and the second dropped the first one's take (SL-09 R4, 2026-10-20)."""
    import fcntl
    os.makedirs(os.path.dirname(jpath(jobdir)), exist_ok=True)
    with open(jpath(jobdir) + ".lock", "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX); J = load(jobdir); r = fn(J); save(jobdir, J)
    return r


def clip(J, cid):
    for c in J["clips"]:
        if c["id"] == cid:
            return c
    raise SystemExit(f"{cid}: not in the job (veo.py add first)")


def log(entry):
    with open(LEDGER, "a") as f:
        f.write(json.dumps({"when": now(), **entry}) + "\n")


def ledger():
    return [json.loads(l) for l in open(LEDGER)] if os.path.exists(LEDGER) else []


def stage(src, dst):
    """Flow upload copy: JPEG q95, long side <= 1920, so a START+END pair stays far under the 10 MB upload limit."""
    from PIL import Image
    im = Image.open(src).convert("RGB")
    if max(im.size) > 1920:
        k = 1920 / max(im.size); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    im.save(dst, "JPEG", quality=95)
    return dst


def probe(p):
    out = subprocess.run([_find("ffprobe"), "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate:format=duration", "-of", "json", p], capture_output=True, text=True)
    d = json.loads(out.stdout or "{}"); s = (d.get("streams") or [{}])[0]
    n, _, m = (s.get("r_frame_rate") or "0/1").partition("/")
    return {"w": s.get("width"), "h": s.get("height"), "fps": round(int(n) / int(m or 1), 3),
            "seconds": round(float(d.get("format", {}).get("duration", 0)), 2)}


def _load_secret(name):
    p = os.path.expanduser("~/.absbyai-secrets.env")
    if os.path.exists(p):
        for l in open(p):
            if l.startswith(name + "="):
                return l.split("=", 1)[1].strip().strip("\"'")
    return os.environ.get(name) or ""


def _load_google_budget():
    d = {"monthly_free_credits_usd": DEFAULT_FREE_MONTHLY_CAP_USD,
         "safety_cushion_pct": DEFAULT_SAFETY_CUSHION_PCT,
         "active_reservations": {}}
    if os.path.exists(GOOGLE_BUDGET):
        try:
            d.update(json.load(open(GOOGLE_BUDGET)))
        except Exception:
            pass
    # Expire stale reservations older than 15 minutes (crashed process safety)
    now_ts = time.time()
    d["active_reservations"] = {k: v for k, v in (d.get("active_reservations") or {}).items()
                                if now_ts - v.get("ts", 0) < 900}
    return d


def _save_google_budget(d):
    tmp = GOOGLE_BUDGET + ".tmp"
    json.dump(d, open(tmp, "w"), indent=2)
    os.replace(tmp, GOOGLE_BUDGET)


def _google_month_stats(d=None):
    if d is None:
        d = _load_google_budget()
    month = time.strftime("%Y-%m")
    rows = [e for e in ledger() if e.get("event") == "google-api-generation" and e.get("when", "").startswith(month)]
    raw_usd = sum(float(e.get("usd", 0.0)) for e in rows)
    cushioned_usd = sum(float(e.get("usd_cushioned", e.get("usd", 0.0) * (1.0 + d["safety_cushion_pct"] / 100.0))) for e in rows)
    reserved_usd = sum(float(v.get("usd_cushioned", 0.0)) for v in (d.get("active_reservations") or {}).values())
    cap = float(d.get("monthly_free_credits_usd", DEFAULT_FREE_MONTHLY_CAP_USD))
    remaining = max(0.0, cap - cushioned_usd - reserved_usd)
    return {"month": month, "count": len(rows), "raw_usd": round(raw_usd, 4),
            "cushioned_usd": round(cushioned_usd, 4), "reserved_usd": round(reserved_usd, 4),
            "cap_usd": round(cap, 2), "remaining_usd": round(remaining, 4),
            "cushion_pct": float(d.get("safety_cushion_pct", DEFAULT_SAFETY_CUSHION_PCT))}


def _google_est_cost(seconds, resolution="720p", cushion_pct=DEFAULT_SAFETY_CUSHION_PCT):
    rate = GOOGLE_EST_USD_S.get(resolution, 0.12)
    raw = seconds * rate + 0.04  # small margin for input/thought tokens
    return round(raw * (1.0 + cushion_pct / 100.0), 4)


def _usage_to_usd(usage):
    if not isinstance(usage, dict):
        return 0.0
    in_tok = int(usage.get("total_input_tokens") or 0)
    thought_tok = int(usage.get("total_thought_tokens") or 0)
    vid_tok = 0
    txt_out_tok = 0
    for item in (usage.get("output_tokens_by_modality") or []):
        mod = (item.get("modality") or "").lower()
        t = int(item.get("tokens") or 0)
        if mod == "video":
            vid_tok += t
        else:
            txt_out_tok += t
    if vid_tok == 0 and txt_out_tok == 0:
        vid_tok = int(usage.get("total_output_tokens") or 0)
    usd = (in_tok * GOOGLE_RATES_PER_M["input"]
           + txt_out_tok * GOOGLE_RATES_PER_M["text_output"]
           + thought_tok * GOOGLE_RATES_PER_M["thought"]
           + vid_tok * GOOGLE_RATES_PER_M["video_output"]) / 1_000_000.0
    return round(usd, 5)


# ---------------------------------------------------------------------------- commands
def cmd_route(a):
    fallback = a.subscription_failed or a.api_request
    if fallback:
        print("api")
        print("API candidate: " + fallback + "; existing spending authorization and caps still apply", file=sys.stderr)
        return
    if getattr(a, "veo_only", False):
        print("flow")
        print("veo-only shot (e.g., shirtless AI Dan): route to Google Flow browser subscription", file=sys.stderr)
        return
    key = _load_secret("GEMINI_API_KEY")
    st = _google_month_stats()
    est = _google_est_cost(getattr(a, "seconds", 8) or 8, getattr(a, "resolution", "720p") or "720p", st["cushion_pct"])
    if key and st["remaining_usd"] >= est:
        print("google-api")
        print(f"default (Dan 2026-12-06): free Google API developer credits first "
              f"(${st['remaining_usd']:.2f} of ${st['cap_usd']:.2f} left in {st['month']}, est ~${est:.2f} with {st['cushion_pct']:.0f}% cushion)",
              file=sys.stderr)
    else:
        why = "no GEMINI_API_KEY" if not key else f"free monthly Google API credits exhausted (${st['cushioned_usd']:.2f}/${st['cap_usd']:.2f} used in {st['month']})"
        print("flow")
        print(f"fallback to Google Flow browser subscription ({why}); never buy API credits", file=sys.stderr)


def cmd_google_budget(a):
    with open(GOOGLE_BUDGET_LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        d = _load_google_budget()
        changed = False
        if a.set is not None:
            if a.set < 0 or a.set > 100:
                raise SystemExit("Free monthly cap must be between $0 and $100 (Ultra 20x max is $100/mo; keep a buffer like $35 or $90)")
            d["monthly_free_credits_usd"] = round(float(a.set), 2)
            changed = True
        if a.cushion is not None:
            if a.cushion < 5 or a.cushion > 50:
                raise SystemExit("Safety cushion must be between 5% and 50%")
            d["safety_cushion_pct"] = round(float(a.cushion), 1)
            changed = True
        if changed:
            _save_google_budget(d)
        st = _google_month_stats(d)
    status = "OPEN (google-api first)" if st["remaining_usd"] >= _google_est_cost(4, "720p", st["cushion_pct"]) else "EXHAUSTED (fall back to Flow browser)"
    print(f"Google API free monthly credits ({st['month']}): {status}")
    print(f"  cap:       ${st['cap_usd']:.2f} (safety cushion +{st['cushion_pct']:.0f}% per call)")
    print(f"  spent:     ${st['raw_usd']:.2f} actual ({st['count']} calls) -> ${st['cushioned_usd']:.2f} counted")
    if st["reserved_usd"] > 0:
        print(f"  in-flight: ${st['reserved_usd']:.2f} reserved")
    print(f"  remaining: ${st['remaining_usd']:.2f} before automatic Flow fallback")


def _find_video_node(obj):
    if isinstance(obj, dict):
        if (obj.get("mime_type") or "").startswith("video/") or obj.get("type") == "video":
            return obj
        for v in obj.values():
            hit = _find_video_node(v)
            if hit:
                return hit
    elif isinstance(obj, list):
        for x in obj:
            hit = _find_video_node(x)
            if hit:
                return hit
    return None


def cmd_google_api(a):
    """Generate a clip on official Google Gemini Omni 1.2 Flash API using ONLY included monthly free developer credits.
    Hard-refuses once the local monthly free-credit cap is reached so it can never buy credits or charge Dan's card."""
    key = _load_secret("GEMINI_API_KEY")
    if not key:
        raise SystemExit("GEMINI_API_KEY not found in ~/.absbyai-secrets.env; fall back to Flow browser subscription")
    J = load(a.jobdir); c = clip(J, a.id)
    secs = a.seconds or c["seconds"]
    if c.get("end") and secs > 10:
        secs = 10
    res_label = a.resolution or "720p"
    for k in ("start", "end"):
        if c[k] and sha(c[k]) != c[k + "_sha256"]:
            raise SystemExit(f"{c[k]} changed since it was approved")

    # Reserve conservative cost under exclusive lock BEFORE hitting the network (prevents parallel overspend)
    res_key = f"{J['job']}:{a.id}:{os.getpid()}:{time.time()}"
    with open(GOOGLE_BUDGET_LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        d = _load_google_budget()
        st = _google_month_stats(d)
        est = _google_est_cost(secs, res_label, st["cushion_pct"])
        if st["remaining_usd"] < est:
            raise SystemExit(
                f"FREE_CREDITS_EXHAUSTED: ${st['cushioned_usd']:.2f} spent + ${st['reserved_usd']:.2f} in-flight "
                f"of ${st['cap_usd']:.2f} free monthly cap in {st['month']} (need ~${est:.2f}). "
                f"Never buy credits — fall back to Google Flow in Chrome (FLOW-RUNBOOK.md)."
            )
        d["active_reservations"][res_key] = {"ts": time.time(), "usd_cushioned": est, "job": J["job"], "clip": a.id}
        _save_google_budget(d)

    def _release_reservation():
        with open(GOOGLE_BUDGET_LOCK, "w") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            d2 = _load_google_budget()
            d2["active_reservations"].pop(res_key, None)
            _save_google_budget(d2)

    d_dir = os.path.dirname(jpath(a.jobdir)); n = len(c["outputs"]) + 1
    while os.path.exists(f"{d_dir}/{a.id}-gapi-t{n}.mp4") or os.path.exists(f"{d_dir}/{a.id}-gapi-t{n}.mp4.part"):
        n += 1
    out = f"{d_dir}/{a.id}-gapi-t{n}.mp4"; open(out + ".part", "w").close()

    try:
        inputs = []
        orient = "portrait" if c["aspect"] == "9:16" else "landscape"
        if c.get("start"):
            src_s = c.get("upload_start") if (c.get("upload_start") and os.path.exists(c["upload_start"])) else c["start"]
            mime_s = "image/png" if src_s.lower().endswith(".png") else "image/jpeg"
            inputs.append({"type": "text", "text": "START FRAME (exact opening frame):"})
            inputs.append({"type": "image", "mime_type": mime_s, "data": base64.b64encode(open(src_s, "rb").read()).decode()})
        if c.get("end"):
            src_e = c.get("upload_end") if (c.get("upload_end") and os.path.exists(c["upload_end"])) else c["end"]
            mime_e = "image/png" if src_e.lower().endswith(".png") else "image/jpeg"
            inputs.append({"type": "text", "text": "END FRAME (exact closing frame):"})
            inputs.append({"type": "image", "mime_type": mime_e, "data": base64.b64encode(open(src_e, "rb").read()).decode()})
        prefix = (f"Generate a {secs}-second {c['aspect']} {orient} {res_label} video"
                  + (" using the first attached image as the exact START frame and the second attached image as the exact END frame. "
                     if c.get("start") and c.get("end") else
                     (" using the attached image as the exact START frame. " if c.get("start") else ". ")))
        prompt_text = prefix + c["prompt"]
        if c.get("negative"):
            prompt_text += f" Avoid: {c['negative']}."
        inputs.append({"type": "text", "text": prompt_text})

        payload = {
            "model": GOOGLE_VIDEO_MODEL,
            "input": inputs,
            "background": True,
            "response_modalities": ["video"],
            "generation_config": {"video_config": {"task": "image_to_video" if c.get("start") else "text_to_video"}},
        }
        headers = {"x-goog-api-key": key, "Content-Type": "application/json"}
        t0 = time.time()
        req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions",
                                     data=json.dumps(payload).encode(), headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                created = json.loads(r.read().decode())
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:400]
            raise SystemExit(f"Google API HTTP {e.code}: {body}")

        iid = created.get("id")
        if not iid:
            raise SystemExit(f"Google API returned no interaction id: {str(created)[:300]}")

        poll_url = f"https://generativelanguage.googleapis.com/v1beta/interactions/{iid}"
        res = created
        while res.get("status") == "in_progress":
            if time.time() - t0 > 360:
                raise SystemExit(f"{a.id}: Google API interaction {iid} timed out after 360s")
            time.sleep(5)
            with urllib.request.urlopen(urllib.request.Request(poll_url, headers={"x-goog-api-key": key}), timeout=120) as r:
                res = json.loads(r.read().decode())

        usage = res.get("usage") or {}
        usd = _usage_to_usd(usage)
        cushion_pct = _load_google_budget()["safety_cushion_pct"]
        usd_cushioned = round(usd * (1.0 + cushion_pct / 100.0), 5)
        status = res.get("status")
        log({"job": J["job"], "clip": c["id"], "event": "google-api-generation", "model": GOOGLE_VIDEO_MODEL,
             "interaction_id": iid, "status": status, "usd": usd, "usd_cushioned": usd_cushioned, "usage": usage})

        if status != "completed":
            raise SystemExit(f"{a.id}: Google API status={status} ({str(res.get('error') or '')[:300]})")

        vnode = _find_video_node(res)
        if not vnode:
            raise SystemExit(f"{a.id}: Google API completed without a video output")
        if vnode.get("data"):
            open(out, "wb").write(base64.b64decode(vnode["data"]))
        elif vnode.get("uri"):
            with urllib.request.urlopen(urllib.request.Request(vnode["uri"], headers={"x-goog-api-key": key}), timeout=120) as r2:
                open(out, "wb").write(r2.read())
        else:
            raise SystemExit(f"{a.id}: video node had neither data nor uri")

        meta = probe(out)
        if not meta["w"] or meta["seconds"] < 1:
            os.remove(out)
            raise SystemExit(f"{a.id}: Google API returned an unplayable video ({meta})")
        fc = framecheck(c, out) if c.get("start") else {"ok": True}
        rec = {"file": out, "sha256": sha(out), "collected": now(), "model": GOOGLE_VIDEO_MODEL,
               "interaction_id": iid, "usd": usd, "usd_cushioned": usd_cushioned,
               "wall_s": int(time.time() - t0), "frames": fc, **meta}

        def add_out(J2):
            c2 = clip(J2, a.id)
            c2["route"] = "google-api"
            c2["outputs"].append(rec)
            c2["status"] = ("done" if len(c2["outputs"]) >= c2["takes"] else "submitted") if fc.get("ok", True) else "wrong-frames"
        update(a.jobdir, add_out)

        st_after = _google_month_stats()
        print(f"{a.id} google-api take {n}: {out}  {meta['w']}x{meta['h']} {meta['fps']}fps {meta['seconds']}s  "
              f"frames {fc}  (${usd:.2f} free credits, {int(time.time() - t0)}s; "
              f"${st_after['remaining_usd']:.2f}/${st_after['cap_usd']:.2f} left in {st_after['month']})")
        if not fc.get("ok", True):
            raise SystemExit(f"{a.id}: take did not open cleanly on START frame ({fc})")
    finally:
        _release_reservation()
        if os.path.exists(out + ".part"):
            os.remove(out + ".part")


def cmd_add(a):
    J = load(a.jobdir)
    if any(c["id"] == a.id for c in J["clips"]):
        raise SystemExit(f"{a.id} is already in the job; pick a new id (A1b) for a materially different clip")
    if a.model == "quality" and not a.dan_asked:   # Dan, 2026-10-25: Quality only when he names it (48 Quality clips ate two-thirds of 10-20..23 credits)
        raise SystemExit("Veo Quality costs 10x Fast and is used only when Dan asks for it by name. "
                         "Use --model fast, or pass --dan-asked \"<his exact words>\".")
    if not a.skip_gate and a.end:
        sys.path.insert(0, os.path.join(HERE, "..", "framecheck"))
        from gate import require_pass
        require_pass(a.start, a.end)        # same refusal as every motion generator: approved, gated, reviewed frames only
    up = os.path.join(os.path.dirname(jpath(a.jobdir)), "upload"); os.makedirs(up, exist_ok=True)
    prompt = open(a.prompt_file).read().strip()
    neg = open(a.negative_file).read().strip() if a.negative_file else None
    c = {"id": a.id, "start": os.path.abspath(a.start), "start_sha256": sha(a.start),
         "end": os.path.abspath(a.end) if a.end else None, "end_sha256": sha(a.end) if a.end else None,
         "upload_start": stage(a.start, f"{up}/{a.id}-start.jpg"), "upload_end": stage(a.end, f"{up}/{a.id}-end.jpg") if a.end else None,
         "prompt": prompt, "negative": neg, "seconds": a.seconds, "aspect": a.aspect, "model": a.model, "takes": a.takes,
         "dan_asked": a.dan_asked,
         "gate": f"skipped: {a.skip_gate}" if a.skip_gate else ("framecheck PASS" if a.end else "single frame, no pair gate"),
         "route": "flow", "status": "queued", "added": now(), "outputs": [], "events": []}
    J["clips"].append(c); save(a.jobdir, J)
    print(f"{a.id} queued for Flow ({a.model}, {a.seconds}s, {a.aspect}, {a.takes} take(s), ~{CREDITS[a.model] * a.takes} credits)")


def cmd_status(a):
    J = load(a.jobdir)
    print(f"job {J['job']}  ({jpath(a.jobdir)})")
    for c in J["clips"]:
        outs = ", ".join(f"{os.path.basename(o['file'])} {o['w']}x{o['h']} {o['seconds']}s" for o in c["outputs"]) or "-"
        t = ""
        if c.get("submitted") and c["outputs"]:
            t0 = time.mktime(time.strptime(c["submitted"], "%Y-%m-%d %H:%M:%S"))
            t1 = time.mktime(time.strptime(c["outputs"][-1]["collected"], "%Y-%m-%d %H:%M:%S"))
            t = f"  {int(t1 - t0)}s submit->file"
        print(f"  {c['id']:6} {c['route']:4} {c['status']:9} {c['model']:7} {c['seconds']}s {c['aspect']:5} | {outs}{t}")
    led = [e for e in ledger() if "credits_left" in e]
    if led:
        print(f"Flow credits last seen: {led[-1]['credits_left']} ({led[-1]['when']})")


def _credits(J, c, n, why):
    if n is not None:
        log({"job": J["job"], "clip": c["id"], "event": why, "credits_left": n})


def cmd_mark(a):
    J = load(a.jobdir); c = clip(J, a.id)
    c["status"] = a.state; c["events"].append({"when": now(), "state": a.state, "note": a.note})
    if a.state == "submitted":
        c["submitted"] = now()
    save(a.jobdir, J); _credits(J, c, a.credits_left, a.state)
    if a.state == "submitted":
        log({"job": J["job"], "clip": c["id"], "event": "flow-generation", "model": c["model"], "credits": CREDITS[c["model"]]})
    print(f"{a.id}: {a.state}")


def framediff(video, at, image):
    """Mean absolute grey difference (0-255) between one frame of the take and an image, both at 64x36."""
    from PIL import Image
    raw = subprocess.run([_find("ffmpeg"), "-v", "error", "-sseof" if at < 0 else "-ss", str(abs(at) if at >= 0 else at), "-i", video,
                          "-frames:v", "1", "-vf", "scale=64:36,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    ref = Image.open(image).convert("L").resize((64, 36), Image.BILINEAR).tobytes()
    if len(raw) != len(ref):
        return 999.0
    return round(sum(abs(x - y) for x, y in zip(raw, ref)) / len(ref), 1)


def framecheck(c, out):
    """Flow's picker re-sorts while uploads finish, so a click can land on the wrong frame (2026-10-17: A1 went out with the
    END frame in both slots). The take must OPEN on START, and closer to START than to END. The closing frame is reported but
    only warns: Veo drifts off the END frame in its last frames (RO-20's good API take closed 24.2 from END, 25.2 from START)."""
    s0, e1 = framediff(out, 0, c["start"]), (framediff(out, -0.25, c["end"]) if c["end"] else None)
    s1 = framediff(out, -0.25, c["start"]); e0 = framediff(out, 0, c["end"]) if c["end"] else None
    same = bool(c.get("end")) and c.get("end_sha256") and c.get("end_sha256") == c.get("start_sha256")
    # A loop clip (START and END the same picture, 2026-11-05 exercise-demo pilot) can never open nearer START than END.
    ok = s0 < 25 and (e0 is None or s0 < e0 or same)
    warn = e1 is not None and e1 >= s1 and not same
    return {"open_vs_start": s0, "open_vs_end": e0, "close_vs_end": e1, "close_vs_start": s1, "ok": ok,
            **({"warn": "closes no nearer END than START: look at the ending"} if warn else {})}


def cmd_collect(a):
    J = load(a.jobdir); c = clip(J, a.id)
    d = os.path.dirname(jpath(a.jobdir)); n = len(c["outputs"]) + 1
    while os.path.exists(f"{d}/{a.id}-flow-t{n}.mp4"):
        n += 1                                              # never overwrite a take
    out = f"{d}/{a.id}-flow-t{n}.mp4"
    if re.match(r"https?://", a.src):
        urllib.request.urlretrieve(a.src, out)
    else:
        shutil.copy2(os.path.expanduser(a.src), out)
    meta = probe(out)
    if not meta["w"] or meta["seconds"] < 1:
        os.remove(out); raise SystemExit(f"{a.src} is not a playable video ({meta})")
    fc = framecheck(c, out)
    c["outputs"].append({"file": out, "sha256": sha(out), "collected": now(), "frames": fc, **meta})
    c["status"] = ("done" if len(c["outputs"]) >= c["takes"] else "submitted") if fc["ok"] else "wrong-frames"
    save(a.jobdir, J); _credits(J, c, a.credits_left, "collected")
    print(f"{a.id} take {n}: {out}  {meta['w']}x{meta['h']} {meta['fps']}fps {meta['seconds']}s  frames {fc}")
    if not fc["ok"]:
        raise SystemExit(f"{a.id}: the take does not open on START / close on END. Wrong frame picked in Flow: resubmit with "
                         f"the right frames (search the exact file name, check the preview name before Add to prompt)")


def cmd_credits(a):
    if a.set is not None:
        log({"event": "balance", "credits_left": a.set}); print(f"recorded {a.set}"); return
    L = ledger(); bal = [e for e in L if "credits_left" in e]
    print(f"last known Flow balance: {bal[-1]['credits_left']} at {bal[-1]['when']}" if bal else "no balance recorded yet")
    month = time.strftime("%Y-%m")
    gen = [e for e in L if e.get("event") == "flow-generation" and e["when"].startswith(month)]
    gapi = [e for e in L if e.get("event") == "google-api-generation" and e["when"].startswith(month)]
    api = [e for e in L if e.get("event") == "api-generation" and e["when"].startswith(month)]
    st = _google_month_stats()
    print(f"{month}: {len(gapi)} Google API (free credits) takes, ${st['raw_usd']:.2f} actual (${st['cushioned_usd']:.2f}/${st['cap_usd']:.2f} cap); "
          f"{len(gen)} Flow generations, ~{sum(e['credits'] for e in gen)} credits; "
          f"{len(api)} paid Replicate takes, ${sum(e['usd'] for e in api):.2f}")


def cmd_api(a):
    """Paid fallback after documented subscription failure or explicit override; record authority and obey caps."""
    words = a.rush or a.paid_ok
    if a.rush and not RUSH.search(a.rush):
        raise SystemExit("--rush needs Dan's words containing rush / accelerate / as fast as possible")
    J = load(a.jobdir); c = clip(J, a.id)
    d = os.path.dirname(jpath(a.jobdir)); n = len(c["outputs"]) + 1
    while os.path.exists(f"{d}/{a.id}-api-t{n}.mp4") or os.path.exists(f"{d}/{a.id}-api-t{n}.mp4.part"):
        n += 1                                       # never overwrite a take another run is writing or already wrote
    out = f"{d}/{a.id}-api-t{n}.mp4"; open(out + ".part", "w").close()
    from PIL import Image

    def uri(p):
        buf = io.BytesIO(); im = Image.open(p).convert("RGB")
        im.resize((1920, 1080) if c["aspect"] == "16:9" else (1080, 1920), Image.LANCZOS).save(buf, "PNG")
        return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    for k in ("start", "end"):
        if c[k] and sha(c[k]) != c[k + "_sha256"]:
            raise SystemExit(f"{c[k]} changed since it was approved")
    token = [l.split("=", 1)[1].strip().strip("\"'") for l in open(os.path.expanduser("~/.absbyai-secrets.env"))
             if l.startswith("REPLICATE_API_TOKEN=")][0]
    H = {"Authorization": "Bearer " + token, "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}
    inp = {"prompt": c["prompt"], "image": uri(c["start"]), "duration": c["seconds"], "resolution": "1080p",
           "aspect_ratio": c["aspect"], "generate_audio": False}
    if c["end"]:
        inp["last_frame"] = uri(c["end"])
    if c["negative"]:
        inp["negative_prompt"] = c["negative"]

    def call(req):
        for k in range(6):
            try:
                return json.load(urllib.request.urlopen(req, timeout=120))
            except urllib.error.HTTPError as e:
                body = e.read().decode()[:300]
                if e.code in (429, 500, 502, 503) or "E005" in body:
                    time.sleep(15 * (k + 1)); continue
                raise SystemExit(f"HTTP {e.code}: {body}")
        raise SystemExit("gave up after 6 tries")
    t0 = time.time()
    p = call(urllib.request.Request(f"https://api.replicate.com/v1/models/{API_MODEL}/predictions",
                                    data=json.dumps({"input": inp}).encode(), headers=H))
    while p["status"] not in ("succeeded", "failed", "canceled"):
        time.sleep(8); p = call(urllib.request.Request(p["urls"]["get"], headers=H))
    usd = c["seconds"] * API_USD_S if p["status"] == "succeeded" else 0.0
    log({"job": J["job"], "clip": c["id"], "event": "api-generation", "usd": usd, "why": words, "id": p["id"], "status": p["status"]})
    if p["status"] != "succeeded":
        if os.path.exists(out + ".part"): os.remove(out + ".part")
        raise SystemExit(f"{a.id}: {p['status']} {p.get('error')}")
    o = p.get("output"); urllib.request.urlretrieve(o[0] if isinstance(o, list) else o, out)
    rec = {"file": out, "sha256": sha(out), "collected": now(), "usd": usd, "why": words, "wall_s": int(time.time() - t0), **probe(out)}

    def add(J2):
        c2 = clip(J2, a.id); c2["route"] = "api"; c2["outputs"].append(rec); c2["status"] = "done"
    update(a.jobdir, add)
    if os.path.exists(out + ".part"): os.remove(out + ".part")
    print(f"{a.id}: {out} (${usd:.2f}, {int(time.time() - t0)}s)")


def cmd_pick(a):
    """Record which model's take Dan chose when he compared takes of the SAME shot made by different models."""
    models = [m.strip() for m in a.compared.split(",") if m.strip()]
    if a.winner != "same" and a.winner not in models:
        raise SystemExit(f"--winner must be one of {models} or 'same'")
    e = {"when": now(), "video": a.video, "shot": a.shot, "compared": models, "winner": a.winner,
         "blind": not a.not_blind, "dan_words": a.words, "kind": a.kind}
    with open(PICKS, "a") as f:
        f.write(json.dumps(e) + "\n")
    print(f"recorded: {a.shot} -> {a.winner}")


def cmd_picks(a):
    """Running scorecard of Dan's model picks."""
    rows = [json.loads(l) for l in open(PICKS)] if os.path.exists(PICKS) else []
    if a.since: rows = [r for r in rows if r["when"][:10] >= a.since]
    score = {}
    for r in rows:
        for m in r["compared"]:
            s = score.setdefault(m, {"compared": 0, "won": 0, "tied": 0})
            s["compared"] += 1
            if r["winner"] == m: s["won"] += 1
            elif r["winner"] == "same": s["tied"] += 1
    print(f"{len(rows)} picks{' since ' + a.since if a.since else ''} ({PICKS})")
    for m, s in sorted(score.items(), key=lambda kv: -kv[1]["won"]):
        print(f"  {m:24s} won {s['won']:3d}  tied {s['tied']:3d}  of {s['compared']:3d} compared")


if __name__ == "__main__":
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    S = P.add_subparsers(dest="cmd", required=True)
    s = S.add_parser("route"); s.add_argument("--said")
    s.add_argument("--seconds", type=int, default=8); s.add_argument("--resolution", default="720p", choices=("360p", "720p", "1080p"))
    s.add_argument("--veo-only", action="store_true", help="Shot requires Veo (e.g. shirtless AI Dan), skip Omni API")
    g = s.add_mutually_exclusive_group()
    g.add_argument("--subscription-failed", help="Recorded subscription attempt failure: evidence path and reason")
    g.add_argument("--api-request", help="Dan's explicit API override for this job; rush alone is not an override")
    s = S.add_parser("google-budget"); s.add_argument("--set", type=float, help="Monthly free-credit hard cap in USD (e.g. 35 for Ultra 5x, 90 for Ultra 20x)")
    s.add_argument("--cushion", type=float, help="Safety cushion percentage per call (default 15)")
    s = S.add_parser("google-api"); s.add_argument("jobdir"); s.add_argument("id")
    s.add_argument("--seconds", type=int, choices=(3, 4, 5, 6, 7, 8, 9, 10))
    s.add_argument("--resolution", default="720p", choices=("360p", "720p", "1080p"))
    s = S.add_parser("add"); s.add_argument("jobdir"); s.add_argument("id"); s.add_argument("--start", required=True)
    s.add_argument("--end"); s.add_argument("--prompt-file", required=True); s.add_argument("--negative-file")
    s.add_argument("--seconds", type=int, default=8, choices=(4, 6, 8, 10)); s.add_argument("--aspect", default="16:9", choices=("16:9", "9:16"))
    s.add_argument("--model", default="fast", choices=tuple(CREDITS)); s.add_argument("--takes", type=int, default=1)
    s.add_argument("--skip-gate"); s.add_argument("--dan-asked", help="Dan's exact words asking for Veo Quality (required for --model quality)")
    s = S.add_parser("status"); s.add_argument("jobdir")
    s = S.add_parser("mark"); s.add_argument("jobdir"); s.add_argument("id"); s.add_argument("state", choices=("submitted", "failed", "skipped"))
    s.add_argument("--note"); s.add_argument("--credits-left", type=int)
    s = S.add_parser("collect"); s.add_argument("jobdir"); s.add_argument("id"); s.add_argument("--from", dest="src", required=True)
    s.add_argument("--credits-left", type=int)
    s = S.add_parser("credits"); s.add_argument("--set", type=int)
    s = S.add_parser("api"); s.add_argument("jobdir"); s.add_argument("id"); g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--rush"); g.add_argument("--paid-ok")
    s = S.add_parser("pick"); s.add_argument("--video", required=True, help="recognizable title, e.g. 'Make Time Exercise (RO-18)'")
    s.add_argument("--shot", required=True); s.add_argument("--compared", required=True, help="comma list, e.g. veo-3.1-fast,omni-1.1-flash")
    s.add_argument("--winner", required=True, help="one of --compared, or same"); s.add_argument("--words", help="Dan's reason, verbatim")
    s.add_argument("--kind", default="work", choices=("work", "bakeoff")); s.add_argument("--not-blind", action="store_true")
    s = S.add_parser("picks"); s.add_argument("--since")
    a = P.parse_args()
    globals()["cmd_" + a.cmd.replace("-", "_")](a)

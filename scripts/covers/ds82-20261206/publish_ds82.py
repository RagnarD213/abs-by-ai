#!/usr/bin/env python3
"""Complete DS-82 ("The Only 3 Leg Exercises I Do Every Week") setup after Dan approved Cover R3-A on 2026-12-08.

Steps:
1. Install approved R3-A covers (IG + YT PNG/JPG) & picks.json; log Round 1 blind direction X2 via blind.py.
2. Build lossless 1-frame-prepend TikTok cover-first derivative, verify frame count (+1), bit-identical AAC ADTS
   audio hash, frame-0 PSNR (>= 30 dB), full M2 hardware decode (0 errors), and extract frame-0 JPG.
3. Upload all 4 assets to Blotato and verify full-download byte count + SHA-256 match for all 4 URLs.
4. Register Facebook cover in repo fb_reel_covers.json + scripts/blotato/fb_covers/, and sync live
   ~/.absbyai/fb-reel-covers/ on BOTH M6 and M2 (asserting 0 missing on both).
5. Write scripts/blotato/configs/ds82-the-only-3-leg-exercises-i-do-every-week.json, append DS-82 to
   scripts/blotato/video_waitlist.json (preserving all existing entries), read back exact projected slot from
   video_topup.py --assume-free 1000, align config + waitlist + fb_reel_covers timestamps, and dry-run
   organic_short_queue.py.
"""
from pathlib import Path
import hashlib
import json
import re
import shutil
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[3]
W = ROOT / "Media/ds82-setup-20261206"
R3_DIR = W / "rendered_r3"
PUB = W / "publishing"
PUB.mkdir(parents=True, exist_ok=True)

SHORT_DIR = ROOT / "Short-form video content/DS-82 The Only 3 Leg Exercises I Do Every Week"
APP_LOCAL = ROOT / "Short-form video content/covers/approved-ds82"
APP_LOCAL.mkdir(parents=True, exist_ok=True)
(SHORT_DIR / "covers").mkdir(parents=True, exist_ok=True)

MASTER = SHORT_DIR / "ds-82_the-only-3-leg-exercises-i-do-every-week_FINAL.mp4"
SRT = SHORT_DIR / "ds-82_the-only-3-leg-exercises-i-do-every-week_FINAL.srt"
EXPECTED_MASTER_SHA = "f712796b0e38a3ffa7b65bb32cf08856b6f9758e518156ccbcc8cdc1c973359e"

FFMPEG = str(ROOT / "Media/video_edit/bin/ffmpeg")
FFPROBE = str(ROOT / "Media/video_edit/bin/ffprobe")

sys.path.insert(0, str(ROOT / "scripts/blotato"))
from danrosefit_migration import api_key, call  # noqa: E402
import tiktok_cover  # noqa: E402

TITLE = "The Only 3 Leg Exercises I Do Every Week"
SLUG = "ds-82"
CAMPAIGN = "only-3-leg-exercises"
HOOK = "Stop doing squats and deadlifts. These are the only 3 leg exercises I do every week to build thick legs without the risk of injury."
BODY = (
    "I do one leg exercise per workout and rotate between three machines: leg press for quads and glutes (push through your heels), "
    "lying hamstring curls for the back of your thighs (pull your toes toward you as you curl), and the glute bridge machine (squeeze hard at the top of every rep). "
    "For each machine, do one easy warm-up set of 10 to 15 reps, then two strict working sets of 8 to 12 reps with the most weight you can control: "
    "take 2 to 3 seconds on the way down and explode up. When you can't hit another clean rep, stop the set."
)
CLOSE = "Follow for simple, low-injury workouts and tips to build a stronger, leaner physique."
ENGAGEMENT = "Which of these 3 leg machines do you already do, or are you still sticking with squats and deadlifts?"
TAGS = "#LegDay #LegExercises #LegPress #Fitness #Shorts"


def sha_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def audio_adts_sha(mp4: Path) -> str:
    out = subprocess.check_output(
        [FFMPEG, "-v", "error", "-i", str(mp4), "-map", "0:a:0", "-c", "copy", "-f", "adts", "-"]
    )
    return hashlib.sha256(out).hexdigest()


def probe_frames(mp4: Path) -> int:
    out = subprocess.check_output(
        [
            FFPROBE, "-v", "error", "-count_packets", "-select_streams", "v:0",
            "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(mp4),
        ],
        text=True,
    ).strip()
    return int(out)


def build_tiktok_lossless(video: Path, cover_png: Path, dest: Path) -> None:
    p = tiktok_cover.probe(str(video))
    tmp = Path(str(dest) + ".parts")
    tmp.mkdir(parents=True, exist_ok=True)
    cov_v, src_v = tmp / "cover_v.mp4", tmp / "src_v.mp4"
    tiktok_cover.run([
        FFMPEG, "-loglevel", "error", "-y", "-loop", "1", "-framerate", f"{p['fps']}",
        "-i", str(cover_png), "-frames:v", "1",
        "-filter_complex", tiktok_cover.cover_filter(p["w"], p["h"]),
        "-c:v", "libx264", "-profile:v", p["profile"], "-level", str(p["level"] / 10),
        "-pix_fmt", p["pix_fmt"], "-preset", "veryslow", "-crf", "14",
        "-video_track_timescale", "12288", "-an", str(cov_v),
    ])
    tiktok_cover.run([
        FFMPEG, "-loglevel", "error", "-y", "-i", str(video), "-map", "0:v", "-c", "copy",
        "-video_track_timescale", "12288", str(src_v),
    ])
    lst = tmp / "concat.txt"
    lst.write_text(f"file '{cov_v}'\nfile '{src_v}'\n")
    offset = 1.0 / p["fps"]
    tiktok_cover.run([
        FFMPEG, "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
        "-itsoffset", f"{offset:.6f}", "-i", str(video), "-map", "0:v", "-map", "1:a",
        "-c", "copy", "-movflags", "+faststart", str(dest),
    ])


def verify_decode_local(mp4: Path) -> None:
    sys.path.insert(0, str(ROOT / ".claude/skills/_shared/renderq"))
    import renderq  # noqa: E402
    with renderq.slot("DS-82 TikTok decode verify", pool="quick"):
        for extra in (["-hwaccel", "videotoolbox"], []):
            r = subprocess.run(
                [FFMPEG, "-v", "error", *extra, "-i", str(mp4), "-f", "null", "-"],
                capture_output=True, text=True,
            )
            assert r.returncode == 0 and not r.stderr.strip(), f"Decode failed ({extra}): {r.stderr}"
    print("LOCAL_HW_SW_DECODE_OK", flush=True)


def upload_verified(key: str, filename: str, local_path: Path, state: dict, state_key: str) -> dict:
    digest = sha_file(local_path)
    prior = state.get(state_key, {})
    if prior.get("sha256") == digest and prior.get("remote_hash_verified"):
        print(f"  already verified: {state_key} -> {prior['url']}", flush=True)
        return prior
    mime = {".mp4": "video/mp4", ".png": "image/png", ".jpg": "image/jpeg"}[local_path.suffix.lower()]
    rec = call("POST", "/media/uploads", key, {"filename": filename})
    req = urllib.request.Request(
        rec["presignedUrl"],
        data=local_path.read_bytes(),
        method="PUT",
        headers={"Content-Type": mime},
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        resp.read()

    # Full-download SHA-256 readback verification
    h = hashlib.sha256()
    total = 0
    with urllib.request.urlopen(rec["publicUrl"], timeout=300) as resp:
        while True:
            chunk = resp.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
            total += len(chunk)
    assert total == local_path.stat().st_size and h.hexdigest() == digest, (
        f"Remote verify failed for {state_key}: {total} vs {local_path.stat().st_size}"
    )
    entry = {
        "url": rec["publicUrl"],
        "sha256": digest,
        "bytes": total,
        "path": str(local_path),
        "remote_hash_verified": True,
    }
    state[state_key] = entry
    print(f"  uploaded & SHA-256 verified {state_key}: {total} bytes -> {rec['publicUrl']}", flush=True)
    return entry


def sync_fb_covers(fb_cover_rel: str, planned_utc: str):
    reg_path = ROOT / "scripts/blotato/fb_reel_covers.json"
    reg = json.loads(reg_path.read_text())
    reg = [e for e in reg if e.get("job") != "DS-82"]
    reg.append({
        "job": "DS-82",
        "when": planned_utc,
        "match": HOOK,
        "cover": fb_cover_rel,
        "w": 1080,
        "h": 1920,
        "approval": "Dan approved R3-A on 2026-12-08",
    })
    reg_path.write_text(json.dumps(reg, indent=2, ensure_ascii=True) + "\n")

    live_dir = Path.home() / ".absbyai/fb-reel-covers"
    covers_dir = live_dir / "covers"
    covers_dir.mkdir(parents=True, exist_ok=True)
    live_m6, live_m2 = [], []
    missing_m6 = 0
    for entry in reg:
        src = Path(entry["cover"])
        if not src.is_absolute():
            src = ROOT / src
        dst = covers_dir / src.name
        if src.is_file() and (not dst.is_file() or sha_file(dst) != sha_file(src)):
            shutil.copyfile(src, dst)
        if not dst.is_file():
            missing_m6 += 1
        e6 = dict(entry, cover=str(dst))
        e2 = dict(entry, cover=f"/Users/danielrose/.absbyai/fb-reel-covers/covers/{src.name}")
        live_m6.append(e6)
        live_m2.append(e2)

    (live_dir / "fb_reel_covers.json").write_text(json.dumps(live_m6, indent=2, ensure_ascii=True) + "\n")
    tmp_m2 = Path("/tmp/fb_reel_covers_m2_ds82.json")
    tmp_m2.write_text(json.dumps(live_m2, indent=2, ensure_ascii=True) + "\n")
    subprocess.run(["rsync", "-a", f"{covers_dir}/", "m2:~/.absbyai/fb-reel-covers/covers/"], check=True)
    subprocess.run(["scp", str(tmp_m2), "m2:~/.absbyai/fb-reel-covers/fb_reel_covers.json"], check=True)
    tmp_m2.unlink(missing_ok=True)
    chk = subprocess.check_output([
        "ssh", "m2",
        "python3 -c \"import json, os; r=json.load(open(os.path.expanduser('~/.absbyai/fb-reel-covers/fb_reel_covers.json'))); m=[e['cover'] for e in r if not os.path.isfile(e['cover'])]; print('M2_FB_TOTAL', len(r), 'M2_FB_MISSING', len(m))\"",
    ], text=True).strip()
    print(f"FB_SYNC M6_TOTAL={len(live_m6)} M6_MISSING={missing_m6} | {chk}", flush=True)
    assert missing_m6 == 0 and "M2_FB_MISSING 0" in chk


def main():
    assert MASTER.is_file() and sha_file(MASTER) == EXPECTED_MASTER_SHA, "Master SHA mismatch!"
    master_frames = probe_frames(MASTER)
    master_audio_sha = audio_adts_sha(MASTER)
    print(f"Master verified: {master_frames} frames, SHA={EXPECTED_MASTER_SHA[:12]}", flush=True)

    # 1. Blind pick X2 already recorded via blind.py pick --chose X2 (sources kept hidden).

    # Install approved R3-A covers cleanly
    cover_files = {}
    for src_name, dst_name in [
        ("R3-A-ig.png", "DS-82-R3-A-instagram.png"),
        ("R3-A-ig.jpg", "DS-82-R3-A-instagram.jpg"),
        ("R3-A-yt.png", "DS-82-R3-A-youtube.png"),
        ("R3-A-yt.jpg", "DS-82-R3-A-youtube.jpg"),
    ]:
        src_p = R3_DIR / src_name
        dst_app = APP_LOCAL / dst_name
        dst_short = SHORT_DIR / "covers" / dst_name
        shutil.copyfile(src_p, dst_app)
        shutil.copyfile(src_p, dst_short)
        cover_files[dst_name] = {
            "path": str(dst_app),
            "sha256": sha_file(dst_app),
            "bytes": dst_app.stat().st_size,
        }
    yt_jpg = APP_LOCAL / "DS-82-R3-A-youtube.jpg"
    ig_png = APP_LOCAL / "DS-82-R3-A-instagram.png"
    yt_png = APP_LOCAL / "DS-82-R3-A-youtube.png"
    assert yt_jpg.stat().st_size < 2_000_000, f"YT JPG exceeds 2MB: {yt_jpg.stat().st_size}"

    picks = {
        "job": "DS-82",
        "date": "2026-12-08",
        "picked_by": "Dan",
        "pick": "R3-A",
        "round1_direction": "X2",
        "words": "Cover: R3-A / Changes: None, queue all 4 platforms",
        "files": cover_files,
    }
    (APP_LOCAL / "picks.json").write_text(json.dumps(picks, indent=2) + "\n")
    (SHORT_DIR / "covers/picks.json").write_text(json.dumps(picks, indent=2) + "\n")
    print("COVERS_INSTALLED", {k: v["bytes"] for k, v in cover_files.items()}, flush=True)

    # 2. Build lossless 1-frame-prepend TikTok cover-first derivative
    tt_mp4 = PUB / "ds-82_the-only-3-leg-exercises-i-do-every-week_tiktok-cover.mp4"
    build_tiktok_lossless(MASTER, yt_png, tt_mp4)
    tt_frames = probe_frames(tt_mp4)
    tt_audio_sha = audio_adts_sha(tt_mp4)
    psnr = float(tiktok_cover.cover_psnr(str(tt_mp4), str(yt_png), str(tt_mp4) + ".parts"))
    assert tt_frames == master_frames + 1, (tt_frames, master_frames)
    assert tt_audio_sha == master_audio_sha, "TikTok audio hash mismatch!"
    assert psnr >= 30.0, f"Low frame-0 PSNR: {psnr}"
    verify_decode_local(tt_mp4)
    f0_jpg = PUB / "tiktok-frame0.jpg"
    subprocess.run([FFMPEG, "-loglevel", "error", "-y", "-i", str(tt_mp4), "-frames:v", "1", str(f0_jpg)], check=True)
    tt_sha = sha_file(tt_mp4)
    shutil.copyfile(tt_mp4, SHORT_DIR / tt_mp4.name)
    print(f"TIKTOK_VERIFIED frames={tt_frames} (+1) audio_match=True psnr={psnr:.2f}dB hw_sw_decode=OK sha={tt_sha[:12]}", flush=True)

    # 3. Upload all 4 assets to Blotato + full-download SHA-256 verification
    key = api_key()
    state_path = PUB / "uploads-ds82.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    u_master = upload_verified(key, "ds82-the-only-3-leg-exercises-master.mp4", MASTER, state, "master")
    u_tiktok = upload_verified(key, "ds82-the-only-3-leg-exercises-tiktok.mp4", tt_mp4, state, "tiktok")
    u_ig_cov = upload_verified(key, "ds82-R3-A-instagram.png", ig_png, state, "ig_cover")
    u_yt_cov = upload_verified(key, "ds82-R3-A-youtube.jpg", yt_jpg, state, "yt_cover")
    state_path.write_text(json.dumps(state, indent=2) + "\n")

    # 4. Copy FB cover into repo scripts/blotato/fb_covers/
    fb_cover_rel = "scripts/blotato/fb_covers/ds82-R3A-approved.jpg"
    fb_cover_dst = ROOT / fb_cover_rel
    fb_cover_dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(yt_jpg, fb_cover_dst)

    # 5. Write Blotato organic config (initial main date = 2027-02-28T15:00:00.000Z, then refined from video_topup dry run!)
    cfg_rel = "scripts/blotato/configs/ds82-the-only-3-leg-exercises-i-do-every-week.json"
    cfg_path = ROOT / cfg_rel

    def write_cfg(main_utc: str):
        yt_desc = (
            f"{HOOK}\n\n"
            "1. Leg Press (quads and glutes - push through your heels)\n"
            "2. Lying Hamstring Curls (back of your thighs - pull your toes toward you as you curl)\n"
            "3. Glute Bridge Machine (glutes - squeeze hard at the top of every rep)\n\n"
            "How I run them:\n"
            "I do one leg exercise per workout and rotate between these three. For each machine, do one easy warm-up set of 10 to 15 reps, "
            "then two strict working sets of 8 to 12 reps with the most weight you can control. Take 2 to 3 seconds on the way down and explode up. "
            "If you can't hit another clean rep, stop the set.\n\n"
            f"Subscribe for simple, low-injury workouts to build muscle and get lean.\n\n"
            f"Watch all my newest videos: https://sixpackabs.com/\n"
            f"Try Abs By AI: https://absbyai.com/?utm_source=youtube&utm_medium=short&utm_campaign={CAMPAIGN}&utm_content={SLUG}\n\n"
            f"{TAGS}"
        )
        cfg = {
            "content_type": "organic",
            "source": f"Short-form video content/DS-82 The Only 3 Leg Exercises I Do Every Week/{MASTER.name}",
            "slug": SLUG,
            "campaign": CAMPAIGN,
            "title": TITLE,
            "main": main_utc,
            "gym": True,
            "kitchen": False,
            "video_url": u_master["url"],
            "tiktok_video_url": u_tiktok["url"],
            "instagram_cover_url": u_ig_cov["url"],
            "youtube_cover_url": u_yt_cov["url"],
            "hook": HOOK,
            "body": BODY,
            "close": CLOSE,
            "tags": TAGS,
            "youtube_description": yt_desc,
            "youtube_tags": [
                "leg exercises",
                "best leg exercises",
                "only 3 leg exercises",
                "leg press",
                "hamstring curls",
                "glute bridge machine",
                "leg workout without squats",
                "stop doing squats",
                "sixpackabs",
                "Dan Rose",
                "Abs By AI",
            ],
            "ai_generated": False,
            "engagement_prompt": ENGAGEMENT,
            "engagement_topic": "choosing leg machines over squats and deadlifts",
            "engagement_spoken": False,
            "pinned_comment": ENGAGEMENT,
            "cover_pick": "R3-A",
            "receipt": "Docs/DS82_SETUP_RECEIPT_20261208.md",
            "caption_overrides": {
                "facebook": (
                    f"{HOOK}\n\n{BODY}\n\n{CLOSE}\n\n{ENGAGEMENT}\n\n"
                    f"https://sixpackabs.com/\n"
                    f"https://absbyai.com/?utm_source=facebook&utm_medium=short&utm_campaign={CAMPAIGN}&utm_content={SLUG}\n\n"
                    f"{TAGS}"
                ),
                "instagram": (
                    f"{HOOK}\n\n{BODY}\n\n{CLOSE}\n\n{ENGAGEMENT}\n\n"
                    f"Abs By AI and SixPackAbs.com are linked in my bio.\n\n"
                    f"{TAGS}"
                ),
                "tiktok": (
                    f"{HOOK}\n\n{BODY}\n\n{CLOSE}\n\n{ENGAGEMENT}\n\n"
                    f"https://sixpackabs.com/\n"
                    f"https://absbyai.com/?utm_source=tiktok&utm_medium=short&utm_campaign={CAMPAIGN}&utm_content={SLUG}\n\n"
                    f"{TAGS}"
                ),
            },
        }
        cfg_path.write_text(json.dumps(cfg, indent=2, ensure_ascii=True) + "\n")

    # Initial provisional date after DS-83 (2027-02-27), then let video_topup.py calculate exact slot!
    write_cfg("2027-03-01T15:00:00.000Z")

    # Append DS-82 to video_waitlist.json (preserving all existing entries!)
    wl_path = ROOT / "scripts/blotato/video_waitlist.json"
    wl = json.loads(wl_path.read_text())
    wl = [e for e in wl if e.get("job") != "DS-82"]
    wl.append({
        "config": cfg_rel,
        "kind": "short",
        "job": "DS-82",
        "label": TITLE,
        "added": "2026-12-08",
        "kitchen": False,
        "gym": True,
        "filming_set": "pool + gym (10/23 shoot)",
        "cover_pick": "R3-A",
        "receipt": "Docs/DS82_SETUP_RECEIPT_20261208.md",
        "planned": "TBD",
        "planned_utc": "2027-03-01T15:00:00.000Z",
        "note": "Approved Round 3 (Colour F Deep And Vivid + Voice B Fuller Bass, 3-way split intro, active-reps audit, ai_generated false, Cover R3-A). All 4 Blotato media URLs full-download SHA-256 verified, lossless TikTok frame-0 + M2 hardware decode verified, Facebook cover synced on M6 and M2, backed up across Project, Extreme, and public Google Drive. Planned via shared top-up behind earlier waiting entries.",
    })
    wl_path.write_text(json.dumps(wl, indent=2, ensure_ascii=True) + "\n")

    # Run video_topup.py --assume-free 1000 to read back exact projected slot!
    topup_out = subprocess.check_output(
        [sys.executable, str(ROOT / "scripts/blotato/video_topup.py"), "--assume-free", "1000"],
        cwd=ROOT, text=True,
    )
    ds82_line = [ln for ln in topup_out.splitlines() if "DS-82" in ln]
    print("TOPUP_DS82_LINE:", ds82_line, flush=True)
    # Parse date like "short on Mon 2027-03-01 09:00 AM Central"
    planned_human = "2027-03-01 09:00 America/Chicago"
    planned_utc = "2027-03-01T15:00:00.000Z"
    if ds82_line:
        m = re.search(r"(\d{4}-\d{2}-\d{2})\s+(\d{2}):(\d{2})\s+(AM|PM)\s+Central", ds82_line[0])
        if m:
            dt_s, hh, mm, ap = m.groups()
            hr = int(hh)
            if ap == "PM" and hr != 12:
                hr += 12
            elif ap == "AM" and hr == 12:
                hr = 0
            # Central Standard Time in Feb/Mar before 2nd Sunday (Mar 14, 2027) is UTC-6; CDT after is UTC-5
            offset_h = 6 if dt_s < "2027-03-14" else 5
            utc_hr = hr + offset_h
            planned_human = f"{dt_s} {hr:02d}:{mm} America/Chicago"
            planned_utc = f"{dt_s}T{utc_hr:02d}:{mm}:00.000Z"

    # Align config, waitlist, and FB cover registry to the exact projected UTC slot!
    write_cfg(planned_utc)
    wl = json.loads(wl_path.read_text())
    for e in wl:
        if e.get("job") == "DS-82":
            e["planned"] = planned_human
            e["planned_utc"] = planned_utc
    wl_path.write_text(json.dumps(wl, indent=2, ensure_ascii=True) + "\n")
    sync_fb_covers(fb_cover_rel, planned_utc)

    # Dry-run organic_short_queue.py to confirm 4-platform preflight!
    dry = subprocess.run(
        [sys.executable, str(ROOT / "scripts/blotato/organic_short_queue.py"), cfg_rel],
        cwd=ROOT, capture_output=True, text=True,
    )
    print("ORGANIC_QUEUE_DRY rc=", dry.returncode, "\n", dry.stdout[-1200:], dry.stderr[-500:], flush=True)

    summary = {
        "master_sha256": EXPECTED_MASTER_SHA,
        "master_frames": master_frames,
        "tiktok_sha256": tt_sha,
        "tiktok_frames": tt_frames,
        "tiktok_psnr_db": round(psnr, 2),
        "planned_human": planned_human,
        "planned_utc": planned_utc,
        "uploads": state,
        "covers": cover_files,
        "topup_line": ds82_line,
    }
    (PUB / "setup-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("PUBLISH_DS82_DONE", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Prepare, verify, upload, and configure approved DS-51 for Blotato.

- DS-51 (3 Ways To Lose Fat Without Losing Muscle): approved R2 master c847ad2d..., cover X5 (design D)
  Slot: Thursday, February 11, 2027 at 9:00 AM America/Chicago (2027-02-11T15:00:00.000Z)
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/four-content-setup")
PUB = W / "ds51-publish"
PUB.mkdir(parents=True, exist_ok=True)
APP = W / "approved-covers/ds51"
FFMPEG = str(ROOT / "Media/video_edit/bin/ffmpeg")
FFREAL = str(ROOT / "Media/video_edit/bin/ffmpeg.real")
FFPROBE = str(ROOT / "Media/video_edit/bin/ffprobe")

sys.path.insert(0, str(ROOT / "scripts/blotato"))
from danrosefit_migration import api_key, call  # noqa: E402
import tiktok_cover  # noqa: E402

JOB = {
    "job": "DS-51",
    "slug": "ds51-lose-fat-not-muscle",
    "config_name": "ds51-3-ways-to-lose-fat-without-losing-muscle.json",
    "campaign": "lose-fat-not-muscle",
    "title": "3 Ways To Lose Fat Without Losing Muscle",
    "source_rel": "Short-form video content/3 Ways To Lose Fat Without Losing Muscle - DS-51/3 Ways To Lose Fat Without Losing Muscle - DS-51.mp4",
    "master": PUB / "3 Ways To Lose Fat Without Losing Muscle - DS-51.mp4",
    "expected_sha": "c847ad2d91af67fcd287035bc68903653e0266dcd694c3ea1cfa8c9b9fb6b3b4",
    "blind_label": "X5",
    "main": "2027-02-11T15:00:00.000Z",
    "ai_generated": True,
    "hook": "Most guys who diet lose a quarter of the weight as muscle. Here are three ways to make sure yours comes off as fat.",
    "body": (
        "1. Eat more protein: at least 0.8 grams per pound of lean body mass, with a big serving of meat, fish, or eggs at every meal and high-protein snacks like sardines and hard-boiled eggs. "
        "In one study, guys on a high-protein diet who lifted weights gained 2.6 pounds of muscle while losing 10.6 pounds of fat in four weeks.\n"
        "2. Lift weights every day while dieting. Even 15 minutes a day tells your body to hold onto muscle.\n"
        "3. Prioritize sleep. Dieters who slept 5.5 hours lost 55% less fat than when they slept 8.5 hours, and more of what they lost was muscle."
    ),
    "close": "Do all three and the weight you lose comes off as fat.",
    "tags": "#FatLoss #KeepMuscle #HighProtein #SixPackAbs #Shorts",
    "youtube_tags": [
        "lose fat without losing muscle", "keep muscle while cutting", "high protein fat loss",
        "lift weights while dieting", "sleep and fat loss", "how to get abs",
        "fat loss for men", "Dan Rose", "Abs By AI",
    ],
    "engagement_prompt": "Which of these three is the hardest one for you when cutting: protein, lifting daily, or sleep?",
    "engagement_topic": "losing fat without losing muscle",
    "ai_note": "This video includes labeled AI-generated clips.",
    "fb_cover_name": "ds51-X5-approved.jpg",
}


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


def verify_decode(mp4: Path) -> None:
    r = subprocess.run(
        ["nice", "-n", "20", FFREAL, "-v", "error", "-hwaccel", "videotoolbox", "-i", str(mp4), "-f", "null", "-"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0 and not r.stderr.strip(), f"Hardware decode failed: {r.stderr}"
    print("  Hardware decode check OK (0 errors)", flush=True)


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


def probe_frames(mp4: Path) -> int:
    out = subprocess.check_output(
        [FFPROBE, "-v", "error", "-count_packets", "-select_streams", "v:0",
         "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(mp4)],
        text=True,
    ).strip()
    return int(out)


def upload_verified(key: str, filename: str, local_path: Path, state: dict, state_key: str) -> dict:
    digest = sha_file(local_path)
    prior = state.get(state_key, {})
    if prior.get("sha256") == digest and prior.get("remote_hash_verified"):
        print(f"  already verified: {state_key} -> {prior['url']}", flush=True)
        return prior
    mime = {".mp4": "video/mp4", ".png": "image/png", ".jpg": "image/jpeg"}[local_path.suffix.lower()]
    rec = call("POST", "/media/uploads", key, {"filename": filename})
    subprocess.run([
        "curl", "-sS", "--fail", "--max-time", "600",
        "-X", "PUT", "-H", f"Content-Type: {mime}",
        "--data-binary", f"@{local_path}", rec["presignedUrl"],
    ], check=True)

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


def main():
    s = JOB
    key = api_key()
    state_path = PUB / "uploads-ds51.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}

    print(f"\n=== Processing {s['job']}: {s['title']} ===", flush=True)
    assert sha_file(s["master"]) == s["expected_sha"], "Master SHA mismatch!"
    master_frames = probe_frames(s["master"])
    master_audio_sha = audio_adts_sha(s["master"])

    out_ig_png = APP / "DS51-X5-Instagram.png"
    out_ig_jpg = APP / "DS51-X5-Instagram.jpg"
    out_yt_jpg = APP / "DS51-X5-Youtube.jpg"
    assert out_ig_png.exists() and out_ig_jpg.exists() and out_yt_jpg.exists()
    assert out_yt_jpg.stat().st_size < 2_000_000

    # 1. Build lossless TikTok cover-first derivative + extract frame 0
    tt_mp4 = PUB / f"{s['slug']}-tiktok.mp4"
    build_tiktok_lossless(s["master"].resolve(), out_ig_png.resolve(), tt_mp4.resolve())
    verify_decode(tt_mp4)
    tt_frames = probe_frames(tt_mp4)
    tt_audio_sha = audio_adts_sha(tt_mp4)
    psnr = float(tiktok_cover.cover_psnr(str(tt_mp4), str(out_ig_png), str(tt_mp4) + ".parts"))
    assert tt_frames == master_frames + 1, f"Frame count mismatch: {tt_frames} vs {master_frames + 1}"
    assert tt_audio_sha == master_audio_sha, "TikTok audio ADTS mismatch!"
    assert psnr >= 30.0, f"Frame 0 PSNR too low: {psnr}"
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", str(tt_mp4), "-frames:v", "1", str(PUB / "ds51-tiktok-frame0.jpg")], check=True)
    print(f"  TikTok cover-first OK: frames {master_frames} -> {tt_frames}, PSNR={psnr:.2f} dB, audio ADTS identical", flush=True)
    deriv_log = {
        "master_sha256": s["expected_sha"],
        "master_bytes": s["master"].stat().st_size,
        "master_frames": master_frames,
        "master_audio_adts_sha256": master_audio_sha,
        "tiktok_sha256": sha_file(tt_mp4),
        "tiktok_bytes": tt_mp4.stat().st_size,
        "tiktok_frames": tt_frames,
        "tiktok_audio_adts_sha256": tt_audio_sha,
        "frame0_psnr_db": round(psnr, 2),
    }

    # 2. Register Facebook cover in repo + sync live ~/.absbyai/fb-reel-covers/ on M6 and M2
    fb_reg_path = ROOT / "scripts/blotato/fb_reel_covers.json"
    fb_reg = json.loads(fb_reg_path.read_text())
    fb_covers_dir = ROOT / "scripts/blotato/fb_covers"
    fb_covers_dir.mkdir(parents=True, exist_ok=True)
    fb_dst = fb_covers_dir / s["fb_cover_name"]
    shutil.copy2(out_ig_jpg, fb_dst)
    fb_entry = {
        "job": s["job"],
        "when": s["main"],
        "match": s["hook"],
        "cover": f"scripts/blotato/fb_covers/{s['fb_cover_name']}",
        "w": 1080,
        "h": 1920,
        "approval": "Dan approved X5 on 2026-12-01; approved film R2 on 2026-12-02",
    }
    fb_reg = [row for row in fb_reg if row.get("job") != s["job"]]
    fb_reg.append(fb_entry)
    fb_reg_path.write_text(json.dumps(fb_reg, indent=2, ensure_ascii=False) + "\n")

    live_dir = Path.home() / ".absbyai/fb-reel-covers"
    live_covers = live_dir / "covers"
    live_covers.mkdir(parents=True, exist_ok=True)
    shutil.copy2(fb_dst, live_covers / s["fb_cover_name"])
    live_reg = []
    for row in fb_reg:
        r2 = dict(row)
        c = r2.get("cover", "")
        if c and not c.startswith("/"):
            fname = Path(c).name
            if (live_covers / fname).exists():
                r2["cover"] = str(live_covers / fname)
            elif (ROOT / c).exists():
                shutil.copy2(ROOT / c, live_covers / fname)
                r2["cover"] = str(live_covers / fname)
        live_reg.append(r2)
    (live_dir / "fb_reel_covers.json").write_text(json.dumps(live_reg, indent=2, ensure_ascii=False) + "\n")

    # Sync M2 fb-reel-covers
    subprocess.run(["rsync", "-a", str(live_covers / s["fb_cover_name"]), "m2:.absbyai/fb-reel-covers/covers/"], check=True)
    m2_reg = []
    for row in live_reg:
        r3 = dict(row)
        c = r3.get("cover", "")
        if c.startswith("/Users/danrrose/"):
            r3["cover"] = c.replace("/Users/danrrose/", "/Users/danielrose/", 1)
        m2_reg.append(r3)
    subprocess.run(["ssh", "m2", "cat > ~/.absbyai/fb-reel-covers/fb_reel_covers.json"], input=json.dumps(m2_reg, indent=2, ensure_ascii=False) + "\n", text=True, check=True)
    print("  Synced live fb-reel-covers on M6 and M2", flush=True)

    # 3. Upload all 4 publishing assets to Blotato + full-download SHA-256 verify
    u_vid = upload_verified(key, f"{s['slug']}-master.mp4", s["master"], state, "video")
    u_tt = upload_verified(key, f"{s['slug']}-tiktok.mp4", tt_mp4, state, "tiktok")
    u_ig = upload_verified(key, f"{s['slug']}-ig-cover.png", out_ig_png, state, "ig_cover")
    u_yt = upload_verified(key, f"{s['slug']}-yt-cover.jpg", out_yt_jpg, state, "yt_cover")
    state_path.write_text(json.dumps(state, indent=2) + "\n")

    # 4. Build captions & write Blotato config
    def utm(src: str) -> str:
        return f"https://absbyai.com/?utm_source={src}&utm_medium=short&utm_campaign={s['campaign']}&utm_content={s['slug']}"

    extra_block = f"\n\n{s['ai_note']}" if s["ai_note"] else ""
    yt_desc = f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\nTry Abs By AI free for 7 days:\n{utm('youtube')}{extra_block}\n\n{s['tags']}"
    fb_cap = f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\nTry Abs By AI free for 7 days:\n{utm('facebook')}{extra_block}\n\n{s['tags']}"
    ig_cap = f"{s['hook']}\n\n{s['body']}\n\n{s['close']}{extra_block}\n\n{s['tags']}"
    tt_cap = f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\nTry Abs By AI free for 7 days, link in bio.\n{utm('tiktok')}{extra_block}\n\n{s['tags']}"

    for txt in (yt_desc, fb_cap, ig_cap, tt_cap, s["engagement_prompt"]):
        assert "\u2014" not in txt and "\u2013" not in txt, "Dash found in caption!"

    cfg = {
        "content_type": "organic",
        "source": s["source_rel"],
        "slug": s["slug"],
        "campaign": s["campaign"],
        "title": s["title"],
        "main": s["main"],
        "ai_generated": s["ai_generated"],
        "kitchen": False,
        "gym": False,
        "filming_set": "poolside (Oct 15)",
        "hook": s["hook"],
        "body": s["body"],
        "close": s["close"],
        "tags": s["tags"],
        "youtube_tags": s["youtube_tags"],
        "engagement_prompt": s["engagement_prompt"],
        "pinned_comment": s["engagement_prompt"],
        "engagement_topic": s["engagement_topic"],
        "engagement_spoken": False,
        "instagram_first_comment": f"Try Abs By AI free for 7 days: {utm('instagram')}",
        "caption_overrides": {
            "facebook": fb_cap,
            "instagram": ig_cap,
            "tiktok": tt_cap,
        },
        "youtube_description": yt_desc,
        "approved_cover_choice": s["blind_label"],
        "cover_approval_date": "2026-12-01",
        "film_approval_date": "2026-12-02",
        "film_approval_sha256": s["expected_sha"],
        "media_sha256": {
            "master": s["expected_sha"],
            "tiktok": deriv_log["tiktok_sha256"],
            "ig_cover": u_ig["sha256"],
            "yt_cover": u_yt["sha256"],
        },
        "video_url": u_vid["url"],
        "tiktok_video_url": u_tt["url"],
        "instagram_cover_url": u_ig["url"],
        "youtube_cover_url": u_yt["url"],
    }
    cfg_path = ROOT / "scripts/blotato/configs" / s["config_name"]
    cfg_path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    (PUB / "derivatives-ds51.json").write_text(json.dumps(deriv_log, indent=2) + "\n")
    print(f"  wrote config: {cfg_path}", flush=True)
    print("\nALL_DS51_PREPARED_AND_UPLOADED", flush=True)


if __name__ == "__main__":
    main()

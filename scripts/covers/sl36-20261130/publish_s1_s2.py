#!/usr/bin/env python3
"""Prepare, verify, upload, and configure approved SL-36 Shorts 1 & 2 for Blotato.

- Short 1 (Man Boobs Or Chest Fat? Do This Check): approved master bc67d2c9..., cover X7 (design A)
  Slot: Tuesday, February 2, 2027 at 9:00 AM America/Chicago (2027-02-02T15:00:00.000Z)
- Short 2 (You Can't Spot Reduce Chest Fat): approved R3 pushup master 5e82a7e2..., cover X3 (design B)
  Slot: Thursday, February 4, 2027 at 9:00 AM America/Chicago (2027-02-04T15:00:00.000Z)
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/SL-36-setup")
DESIGNS = W / "review-pack/designs"
PUB = W / "publishing"
PUB.mkdir(parents=True, exist_ok=True)
APP_LOCAL = W / "approved-sl36"
APP_LOCAL.mkdir(parents=True, exist_ok=True)
FFMPEG = str(ROOT / "Media/video_edit/bin/ffmpeg")
FFPROBE = str(ROOT / "Media/video_edit/bin/ffprobe")

sys.path.insert(0, str(ROOT / "scripts/blotato"))
from danrosefit_migration import api_key, call  # noqa: E402
import tiktok_cover  # noqa: E402

SHORTS = [
    {
        "key": "S1",
        "job": "SL-36-1",
        "slug": "sl36-short1",
        "config_name": "sl36-short1-man-boobs-or-chest-fat.json",
        "campaign": "man-boobs",
        "title": "Man Boobs Or Chest Fat? Do This Check",
        "source_rel": "Short-form video content/man-boobs SL-36/Man Boobs Or Chest Fat Do This Check - SL-36-1.mp4",
        "master": Path("/Users/danrrose/Projects/_edit_work/SL-36/round2/review/media/short1.mp4"),
        "expected_sha": "bc67d2c9281db39180c84c9e9e3f79b15d9071d0e15968c2b1c4c702488ea53d",
        "design": "A",
        "blind_label": "X7",
        "dan_words": "Okay for short 1, I like short 1 X7. Let's use that.",
        "main": "2027-02-02T15:00:00.000Z",
        "slot_human": "Tuesday, February 2, 2027 at 9:00 AM Central",
        "ai_generated": True,
        "hook": "You think you have man boobs, but you probably just have chest fat, and it comes off the same way your belly fat does.",
        "body": (
            "There are two kinds of man boobs. Chest fat is soft and spread across your whole chest, and it comes from having too much body fat. "
            "True gynecomastia is a firm, rubbery disc of gland tissue right under your nipple. That is breast tissue, not fat.\n\n"
            "Feel around your nipple: soft and spread out is fat, a firm disc right under the nipple is gland. "
            "If you are not sure, it is probably fat. A doctor can tell you for sure in about a minute."
        ),
        "close": "Check yourself today so you know which fix you need.",
        "tags": "#ManBoobs #ChestFat #Gynecomastia #FatLoss #Shorts",
        "youtube_tags": [
            "man boobs", "chest fat", "gynecomastia", "man boobs or chest fat",
            "how to tell gynecomastia vs chest fat", "how to get rid of man boobs",
            "lose chest fat", "fat loss for men", "Dan Rose", "Abs By AI",
        ],
        "engagement_prompt": "Follow for more straight answers on losing chest fat and getting lean.",
        "engagement_topic": "chest fat vs gynecomastia",
        "ai_note": "This video includes labeled AI-generated clips.",
        "med_note": "This is general fitness information, not medical advice.",
        "fb_cover_name": "sl36-s1-X7-approved.jpg",
    },
    {
        "key": "S2",
        "job": "SL-36-2",
        "slug": "sl36-short2",
        "config_name": "sl36-short2-cant-spot-reduce-chest-fat.json",
        "campaign": "man-boobs",
        "title": "You Can't Spot Reduce Chest Fat",
        "source_rel": "Short-form video content/man-boobs SL-36/You Cant Spot Reduce Chest Fat - SL-36-2.mp4",
        "master": Path("/Users/danrrose/Projects/_edit_work/SL-36/round3/candidates/manboobs-short2_you-cant-spot-reduce-chest-fat.mp4"),
        "expected_sha": "5e82a7e24cbf7fbcbebb2e56c06146d6764a8876c057b65182dbb17968585fdc",
        "design": "B",
        "blind_label": "X3",
        "dan_words": "For short 2 I like X3. Let's go with X3 for short too",
        "main": "2027-02-04T15:00:00.000Z",
        "slot_human": "Thursday, February 4, 2027 at 9:00 AM Central",
        "ai_generated": False,
        "hook": "Your chest leans out with the rest of you, and you can't spot reduce it any more than you can spot reduce your belly.",
        "body": (
            "To lose chest fat, drop your overall body fat by cutting every liquid calorie (soda, juice, sweet coffee, and alcohol), "
            "tracking your calories with AI, and getting your appetite under control. On Zepbound, I went from 192 to about 175 in about 3 months because I wasn't as hungry.\n\n"
            "At the same time, add push-ups and chest flies to your workouts this week so you build the muscle under the fat. "
            "As the fat comes off, what is left looks like a real chest instead of a saggy man boob."
        ),
        "close": "Pair push-ups and chest flies with lower calories, and you will be shocked at how different your chest looks in a t-shirt within a few months.",
        "tags": "#ChestFat #ManBoobs #Pushups #FatLoss #Shorts",
        "youtube_tags": [
            "chest fat", "lose chest fat", "spot reduce chest fat", "man boobs",
            "pushups for chest", "chest flies", "liquid calories", "fat loss for men",
            "Dan Rose", "Abs By AI",
        ],
        "engagement_prompt": "Follow for more simple workouts and fat-loss tips that actually work.",
        "engagement_topic": "losing chest fat",
        "ai_note": "",
        "med_note": "This is general fitness information, not medical advice. Ask your doctor before starting any medication.",
        "fb_cover_name": "sl36-s2-X3-approved.jpg",
    },
]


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


def verify_decode_on_m2(mp4: Path) -> None:
    """Run full hardware-accelerated decode check on M2 inside its open renderq quick lane (keeps M6 light)."""
    remote = f"/tmp/{mp4.name}"
    subprocess.run(["rsync", "-a", str(mp4), f"m2:{remote}"], check=True)
    py_code = (
        "import sys, subprocess\n"
        "sys.path.insert(0, '.claude/skills/_shared/renderq')\n"
        "import renderq\n"
        "with renderq.slot('SL-36 TikTok decode verify', pool='quick'):\n"
        f"    r = subprocess.run(['Media/video_edit/bin/ffmpeg', '-v', 'error', '-hwaccel', 'videotoolbox', '-i', '{remote}', '-f', 'null', '-'], capture_output=True, text=True)\n"
        "assert r.returncode == 0 and not r.stderr.strip(), r.stderr\n"
        "print('M2_DECODE_OK')\n"
    )
    cmd = f"cd '/Users/danielrose/Projects/Claude/Projects/Abs By AI' && python3 - && rm -f '{remote}'"
    out = subprocess.check_output(["ssh", "m2", cmd], input=py_code, text=True)
    assert "M2_DECODE_OK" in out, f"M2 decode check failed: {out}"


def build_tiktok_lossless(video: Path, cover_png: Path, dest: Path) -> None:
    """Run tiktok_cover.py's exact lossless 1-frame prepend (all exempt steps: 1-frame encode + stream copy)."""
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


def frame0_psnr(mp4: Path, cover_png: Path) -> float:
    return float(tiktok_cover.cover_psnr(str(mp4), str(cover_png), str(mp4) + ".parts"))


def upload_verified(key: str, filename: str, local_path: Path, state: dict, state_key: str) -> dict:
    digest = sha_file(local_path)
    prior = state.get(state_key, {})
    if prior.get("sha256") == digest and prior.get("remote_hash_verified"):
        print(f"  already verified: {state_key} -> {prior['url']}")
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
    print(f"  uploaded & SHA-256 verified {state_key}: {total} bytes -> {rec['publicUrl']}")
    return entry


def main():
    key = api_key()
    state_path = PUB / "uploads-s1-s2.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    picks_record = {"job": "SL-36", "date": "2026-11-30", "picks": {}}
    fb_reg_path = ROOT / "scripts/blotato/fb_reel_covers.json"
    fb_reg = json.loads(fb_reg_path.read_text())
    fb_covers_dir = ROOT / "scripts/blotato/fb_covers"
    fb_covers_dir.mkdir(parents=True, exist_ok=True)
    deriv_log = {}

    for s in SHORTS:
        print(f"\n=== Processing {s['job']}: {s['title']} ===")
        assert sha_file(s["master"]) == s["expected_sha"], f"Master SHA mismatch for {s['job']}"
        master_frames = probe_frames(s["master"])
        master_audio_sha = audio_adts_sha(s["master"])

        # 1. Export approved original covers (NEVER from blind normalized copies)
        lbl = s["blind_label"]
        sk = s["key"]
        d = s["design"]
        ig_png_src = DESIGNS / f"{sk}-{d}-instagram.png"
        ig_jpg_src = DESIGNS / f"{sk}-{d}-instagram.jpg"
        yt_png_src = DESIGNS / f"{sk}-{d}-youtube.png"
        yt_jpg_src = DESIGNS / f"{sk}-{d}-youtube.jpg"

        out_ig_png = APP_LOCAL / f"{sk}-{lbl}-Instagram.png"
        out_ig_jpg = APP_LOCAL / f"{sk}-{lbl}-Instagram.jpg"
        out_yt_png = APP_LOCAL / f"{sk}-{lbl}-YouTube.png"
        out_yt_jpg = APP_LOCAL / f"{sk}-{lbl}-YouTube.jpg"
        shutil.copy2(ig_png_src, out_ig_png)
        shutil.copy2(ig_jpg_src, out_ig_jpg)
        shutil.copy2(yt_png_src, out_yt_png)
        shutil.copy2(yt_jpg_src, out_yt_jpg)
        assert out_yt_jpg.stat().st_size < 2_000_000

        picks_record["picks"][s["job"]] = {
            "title": s["title"],
            "blind_label": lbl,
            "dan_words": s["dan_words"],
            "files": {
                "instagram_png": {"name": out_ig_png.name, "bytes": out_ig_png.stat().st_size, "sha256": sha_file(out_ig_png)},
                "instagram_jpg": {"name": out_ig_jpg.name, "bytes": out_ig_jpg.stat().st_size, "sha256": sha_file(out_ig_jpg)},
                "youtube_png": {"name": out_yt_png.name, "bytes": out_yt_png.stat().st_size, "sha256": sha_file(out_yt_png)},
                "youtube_jpg": {"name": out_yt_jpg.name, "bytes": out_yt_jpg.stat().st_size, "sha256": sha_file(out_yt_jpg)},
            },
        }

        # 2. Build lossless TikTok cover-first derivative
        tt_mp4 = PUB / f"{s['slug']}-tiktok.mp4"
        build_tiktok_lossless(s["master"].resolve(), out_ig_png.resolve(), tt_mp4.resolve())
        verify_decode_on_m2(tt_mp4)
        tt_frames = probe_frames(tt_mp4)
        tt_audio_sha = audio_adts_sha(tt_mp4)
        psnr = frame0_psnr(tt_mp4, out_ig_png)
        assert tt_frames == master_frames + 1, f"Frame count mismatch: {tt_frames} vs {master_frames + 1}"
        assert tt_audio_sha == master_audio_sha, "TikTok audio ADTS mismatch!"
        assert psnr >= 30.0, f"Frame 0 PSNR too low: {psnr}"
        print(f"  TikTok cover-first OK: frames {master_frames} -> {tt_frames}, PSNR={psnr:.2f} dB, audio ADTS identical")
        deriv_log[s["job"]] = {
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

        # 3. Copy Facebook cover into repo + register in fb_reel_covers.json
        fb_dst = fb_covers_dir / s["fb_cover_name"]
        shutil.copy2(out_ig_jpg, fb_dst)
        fb_rel = f"scripts/blotato/fb_covers/{s['fb_cover_name']}"
        fb_entry = {
            "job": s["job"],
            "when": s["main"],
            "match": s["hook"],
            "cover": fb_rel,
            "w": 1080,
            "h": 1920,
            "approval": f"Dan approved {lbl} on 2026-11-30",
        }
        fb_reg = [row for row in fb_reg if row.get("job") != s["job"]]
        fb_reg.append(fb_entry)

        # 4. Upload all 4 publishing assets to Blotato + full-download SHA-256 verify
        u_vid = upload_verified(key, f"{s['slug']}-master.mp4", s["master"], state, f"{sk}_video")
        u_tt = upload_verified(key, f"{s['slug']}-tiktok.mp4", tt_mp4, state, f"{sk}_tiktok")
        u_ig = upload_verified(key, f"{s['slug']}-ig-cover.png", out_ig_png, state, f"{sk}_ig_cover")
        u_yt = upload_verified(key, f"{s['slug']}-yt-cover.jpg", out_yt_jpg, state, f"{sk}_yt_cover")
        state_path.write_text(json.dumps(state, indent=2) + "\n")

        # 5. Build captions & write Blotato config
        def utm(src: str) -> str:
            return f"https://absbyai.com/?utm_source={src}&utm_medium=short&utm_campaign={s['campaign']}&utm_content={s['slug']}"

        extra_lines = []
        if s["ai_note"]:
            extra_lines.append(s["ai_note"])
        if s["med_note"]:
            extra_lines.append(s["med_note"])
        extra_block = ("\n\n" + "\n\n".join(extra_lines)) if extra_lines else ""

        yt_desc = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\n"
            f"Try Abs By AI free for 7 days:\n{utm('youtube')}\n\n"
            f"Full video on this channel: How To Get Rid Of Man Boobs: Chest Fat vs Gynecomastia"
            f"{extra_block}\n\n{s['tags']}"
        )
        fb_cap = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\n"
            f"Try Abs By AI free for 7 days:\n{utm('facebook')}"
            f"{extra_block}\n\n{s['tags']}"
        )
        ig_cap = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}"
            f"{extra_block}\n\n{s['tags']}"
        )
        tt_cap = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\n"
            f"Try Abs By AI free for 7 days, link in bio.\n{utm('tiktok')}"
            f"{extra_block}\n\n{s['tags']}"
        )

        # Ensure 0 em/en dashes
        for txt in (yt_desc, fb_cap, ig_cap, tt_cap, s["engagement_prompt"]):
            assert "\u2014" not in txt and "\u2013" not in txt, "Dash found in caption!"

        cfg = {
            "content_type": "organic",
            "source": s["source_rel"],
            "slug": s["slug"],
            "campaign": s["campaign"],
            "title": s["title"],
            "main": s["main"],
            "parent_config": "scripts/blotato/configs/ro31-man-boobs.json",
            "ai_generated": s["ai_generated"],
            "kitchen": False,
            "gym": False,
            "filming_set": "studio (Oct 15)",
            "hook": s["hook"],
            "body": s["body"],
            "close": s["close"],
            "tags": s["tags"],
            "youtube_tags": s["youtube_tags"],
            "engagement_prompt": s["engagement_prompt"],
            "pinned_comment": s["engagement_prompt"].replace("Follow for ", "Subscribe for "),
            "engagement_topic": s["engagement_topic"],
            "engagement_spoken": False,
            "instagram_first_comment": f"Try Abs By AI free for 7 days: {utm('instagram')}",
            "caption_overrides": {
                "facebook": fb_cap,
                "instagram": ig_cap,
                "tiktok": tt_cap,
            },
            "youtube_description": yt_desc,
            "approved_cover_choice": lbl,
            "cover_approval_date": "2026-11-30",
            "film_approval_sha256": s["expected_sha"],
            "media_sha256": {
                "master": s["expected_sha"],
                "tiktok": deriv_log[s["job"]]["tiktok_sha256"],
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
        print(f"  wrote config: {cfg_path}")

    fb_reg_path.write_text(json.dumps(fb_reg, indent=2, ensure_ascii=False) + "\n")
    (APP_LOCAL / "picks.json").write_text(json.dumps(picks_record, indent=2) + "\n")
    (PUB / "derivatives-s1-s2.json").write_text(json.dumps(deriv_log, indent=2) + "\n")
    print("\nALL_S1_S2_PREPARED_AND_UPLOADED")


if __name__ == "__main__":
    main()

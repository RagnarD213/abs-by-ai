#!/usr/bin/env python3
"""Prepare, verify, upload, and configure approved SL-22 Shorts 2 & 3 for Blotato.

- Short 2 (Pick The Gym With The Most Ripped People): approved Look C master 84dc6418..., Round 2 cover X2 (S2R2-B)
  Planned slot: Thursday, February 25, 2027 at 9:00 AM America/Chicago (2027-02-25T15:00:00.000Z)
- Short 3 (Healthy Food Is Cheaper Than Junk Food): approved Look C master 92e04699..., Round 2 cover X3 (S3R2-B)
  Planned slot: Friday, February 26, 2027 at 9:00 AM America/Chicago (2027-02-26T15:00:00.000Z)
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/SL-22-setup")
DESIGNS_R2 = W / "review-pack-r2/designs"
PUB = W / "publishing"
PUB.mkdir(parents=True, exist_ok=True)
APP_LOCAL = ROOT / "Short-form video content/covers/approved-sl22"
APP_LOCAL.mkdir(parents=True, exist_ok=True)
PKG_M6 = ROOT / "Short-form video content/whattobuy SL-22"
FFMPEG = str(ROOT / "Media/video_edit/bin/ffmpeg")
FFPROBE = str(ROOT / "Media/video_edit/bin/ffprobe")

sys.path.insert(0, str(ROOT / "scripts/blotato"))
from danrosefit_migration import api_key, call  # noqa: E402
import tiktok_cover  # noqa: E402

SHORTS = [
    {
        "key": "S2",
        "r2_key": "S2R2",
        "job": "SL-22-2",
        "slug": "sl22-short2",
        "config_name": "sl22-short2-pick-the-gym-with-the-most-ripped-people.json",
        "campaign": "what-to-buy",
        "title": "Pick The Gym With The Most Ripped People",
        "source_rel": "Short-form video content/whattobuy SL-22/whattobuy-short2_pick-the-gym-with-the-most-ripped-people.mp4",
        "master": PKG_M6 / "whattobuy-short2_pick-the-gym-with-the-most-ripped-people.mp4",
        "expected_sha": "84dc641893940fff2aa2d65c6799119cc6286f04b727ce5d5bd96311aca623da",
        "design": "B",
        "blind_label": "R2-X2",
        "short_label": "X2",
        "dan_words": "Let's do X2 for short 2 and X3 for short 3",
        "main": "2027-02-25T15:00:00.000Z",
        "planned": "2027-02-25 09:00 America/Chicago",
        "slot_human": "Thursday, February 25, 2027 at 9:00 AM Central",
        "ai_generated": False,
        "hook": "Training around bodybuilders and fitness models completely changes your mentality in the gym.",
        "body": (
            "Even when you never say a word to them, you absorb their energy and push harder just by being in the same room. "
            "You become like the people you spend the most time around, which is why an $80 to $120 gym membership is worth it even if you already have a home gym."
        ),
        "close": "Don't pick the most expensive gym or the one with the best equipment. Pick the gym with the most ripped people.",
        "tags": "#GymMotivation #Bodybuilding #FitnessTips #WorkoutEnvironment #Shorts",
        "youtube_tags": [
            "pick the right gym", "gym environment", "train around ripped people",
            "gym membership vs home gym", "bodybuilding motivation", "fitness mindset",
            "what to buy for your health", "Dan Rose", "Abs By AI",
        ],
        "engagement_prompt": "Do you train harder at a serious gym around jacked people or at a home gym?",
        "engagement_topic": "gym environment vs home gym",
        "ai_note": "",
        "med_note": "",
        "fb_cover_name": "sl22-s2-X2-approved.jpg",
    },
    {
        "key": "S3",
        "r2_key": "S3R2",
        "job": "SL-22-3",
        "slug": "sl22-short3",
        "config_name": "sl22-short3-healthy-food-is-cheaper-than-junk-food.json",
        "campaign": "what-to-buy",
        "title": "Healthy Food Is Cheaper Than Junk Food",
        "source_rel": "Short-form video content/whattobuy SL-22/whattobuy-short3_healthy-food-is-cheaper-than-junk-food.mp4",
        "master": PKG_M6 / "whattobuy-short3_healthy-food-is-cheaper-than-junk-food.mp4",
        "expected_sha": "92e046991341eb8baeff89e483c50704e8f468e4a43a073a7b6ad43cbb22136b",
        "design": "B",
        "blind_label": "R2-X3",
        "short_label": "X3",
        "dan_words": "Let's do X2 for short 2 and X3 for short 3",
        "main": "2027-02-26T15:00:00.000Z",
        "planned": "2027-02-26 09:00 America/Chicago",
        "slot_human": "Friday, February 26, 2027 at 9:00 AM Central",
        "ai_generated": True,
        "hook": "I hear people say they can't afford healthy food all the time, and it is the exact wrong way to think.",
        "body": (
            "Eating healthy actually saves you money compared to the standard American diet. "
            "You do not need luxury or organic groceries. Grab chicken thighs, drumsticks, or chicken breasts at Costco plus broccoli, Brussels sprouts, or cabbage, and skip the rice if you want to save even more."
        ),
        "close": "Stop saying you don't have enough money for healthy food. Start thinking you don't have enough money for junk food.",
        "tags": "#HealthyEatingOnABudget #MealPrep #CostcoHaul #FatLoss #Shorts",
        "youtube_tags": [
            "healthy food is cheaper than junk food", "eat healthy on a budget",
            "Costco meal prep", "cheap healthy food", "chicken and broccoli budget",
            "fat loss nutrition", "what to buy for your health", "Dan Rose", "Abs By AI",
        ],
        "engagement_prompt": "What is your cheapest go-to high-protein meal when you're on a tight budget?",
        "engagement_topic": "cheap healthy eating",
        "ai_note": "This video includes a labeled AI-generated animation.",
        "med_note": "",
        "fb_cover_name": "sl22-s3-X3-approved.jpg",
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


def verify_decode_hw(mp4: Path) -> None:
    ffreal = str(ROOT / "Media/video_edit/bin/ffmpeg.real")
    ffbin = ffreal if Path(ffreal).exists() else FFMPEG
    r = subprocess.run(
        ["nice", "-n", "20", ffbin, "-v", "error", "-hwaccel", "videotoolbox", "-i", str(mp4), "-f", "null", "-"],
        capture_output=True, text=True,
    )
    assert r.returncode == 0 and not r.stderr.strip(), f"Hardware decode failed: {r.stderr}"
    print("  Hardware decode check OK (0 errors)")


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
    state_path = PUB / "uploads-s2-s3.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    picks_path = APP_LOCAL / "picks.json"
    picks_record = json.loads(picks_path.read_text()) if picks_path.exists() else {"job": "SL-22", "date": "2026-12-06", "picks": {}}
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

        lbl = s["blind_label"]
        sk = s["key"]
        rk = s["r2_key"]
        d = s["design"]
        ig_png_src = DESIGNS_R2 / f"{rk}-{d}-instagram.png"
        ig_jpg_src = DESIGNS_R2 / f"{rk}-{d}-instagram.jpg"
        yt_png_src = DESIGNS_R2 / f"{rk}-{d}-youtube.png"
        yt_jpg_src = DESIGNS_R2 / f"{rk}-{d}-youtube.jpg"

        out_ig_png = APP_LOCAL / f"{sk}-{lbl}-Instagram.png"
        out_ig_jpg = APP_LOCAL / f"{sk}-{lbl}-Instagram.jpg"
        out_yt_png = APP_LOCAL / f"{sk}-{lbl}-YouTube.png"
        out_yt_jpg = APP_LOCAL / f"{sk}-{lbl}-YouTube.jpg"
        for src, dst in [(ig_png_src, out_ig_png), (ig_jpg_src, out_ig_jpg), (yt_png_src, out_yt_png), (yt_jpg_src, out_yt_jpg)]:
            shutil.copy2(src, dst)
            shutil.copy2(src, PKG_M6 / dst.name)
        assert out_yt_jpg.stat().st_size < 2_000_000

        picks_record["picks"][s["job"]] = {
            "title": s["title"],
            "blind_label": lbl,
            "approved_date": "2026-12-06",
            "dan_words": s["dan_words"],
            "files": {
                "instagram_png": {"name": out_ig_png.name, "bytes": out_ig_png.stat().st_size, "sha256": sha_file(out_ig_png)},
                "instagram_jpg": {"name": out_ig_jpg.name, "bytes": out_ig_jpg.stat().st_size, "sha256": sha_file(out_ig_jpg)},
                "youtube_png": {"name": out_yt_png.name, "bytes": out_yt_png.stat().st_size, "sha256": sha_file(out_yt_png)},
                "youtube_jpg": {"name": out_yt_jpg.name, "bytes": out_yt_jpg.stat().st_size, "sha256": sha_file(out_yt_jpg)},
            },
        }

        tt_mp4 = PUB / f"{s['slug']}-tiktok.mp4"
        build_tiktok_lossless(s["master"].resolve(), out_ig_png.resolve(), tt_mp4.resolve())
        verify_decode_hw(tt_mp4)
        tt_frames = probe_frames(tt_mp4)
        tt_audio_sha = audio_adts_sha(tt_mp4)
        psnr = frame0_psnr(tt_mp4, out_ig_png)
        assert tt_frames == master_frames + 1, f"Frame count mismatch: {tt_frames} vs {master_frames + 1}"
        assert tt_audio_sha == master_audio_sha, "TikTok audio ADTS mismatch!"
        assert psnr >= 30.0, f"Frame 0 PSNR too low: {psnr}"
        subprocess.run(
            [FFMPEG, "-y", "-v", "error", "-i", str(tt_mp4), "-frames:v", "1", str(PUB / f"{sk.lower()}-tiktok-frame0.jpg")],
            check=True,
        )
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

        # Copy Facebook cover into repo + register in fb_reel_covers.json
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
            "approval": f"Dan approved {lbl} on 2026-12-06",
        }
        fb_reg = [row for row in fb_reg if row.get("job") != s["job"]]
        fb_reg.append(fb_entry)

        # Upload all 4 publishing assets to Blotato + full-download SHA-256 verify
        u_vid = upload_verified(key, f"{s['slug']}-master.mp4", s["master"], state, f"{sk}_video")
        u_tt = upload_verified(key, f"{s['slug']}-tiktok.mp4", tt_mp4, state, f"{sk}_tiktok")
        u_ig = upload_verified(key, f"{s['slug']}-ig-cover.png", out_ig_png, state, f"{sk}_ig_cover")
        u_yt = upload_verified(key, f"{s['slug']}-yt-cover.jpg", out_yt_jpg, state, f"{sk}_yt_cover")
        state_path.write_text(json.dumps(state, indent=2) + "\n")

        # Captions & Blotato config
        def utm(src: str) -> str:
            return f"https://absbyai.com/?utm_source={src}&utm_medium=short&utm_campaign={s['campaign']}&utm_content={s['slug']}"

        extra_lines = [x for x in (s["ai_note"], s["med_note"]) if x]
        extra_block = ("\n\n" + "\n\n".join(extra_lines)) if extra_lines else ""

        yt_desc = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\n"
            f"Try Abs By AI free for 7 days:\n{utm('youtube')}\n\n"
            f"Full video on this channel: What To Buy For Your Health At Every Income Level"
            f"{extra_block}\n\n{s['tags']}"
        )
        fb_cap = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\n"
            f"Try Abs By AI free for 7 days:\n{utm('facebook')}"
            f"{extra_block}\n\n{s['tags']}"
        )
        ig_cap = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\n"
            f"Abs By AI is linked in my bio."
            f"{extra_block}\n\n{s['tags']}"
        )
        tt_cap = (
            f"{s['hook']}\n\n{s['body']}\n\n{s['close']}\n\n"
            f"Try Abs By AI free for 7 days, link in bio.\n{utm('tiktok')}"
            f"{extra_block}\n\n{s['tags']}"
        )

        for txt in (yt_desc, fb_cap, ig_cap, tt_cap, s["engagement_prompt"]):
            assert "\u2014" not in txt and "\u2013" not in txt, "Dash found in caption!"

        cfg = {
            "content_type": "organic",
            "source": s["source_rel"],
            "slug": s["slug"],
            "campaign": s["campaign"],
            "title": s["title"],
            "main": s["main"],
            "parent_config": "scripts/blotato/configs/ro20c-what-to-buy.json",
            "ai_generated": s["ai_generated"],
            "kitchen": True,
            "gym": False,
            "filming_set": "kitchen (RO-20C)",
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
            "approved_cover_choice": lbl,
            "cover_approval_date": "2026-12-06",
            "film_approval_sha256": s["expected_sha"],
            "receipt": "Docs/SL22_SETUP_RECEIPT_20261206.md",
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

    # Save updated FB registry + sync live installer on M6
    fb_reg_path.write_text(json.dumps(fb_reg, indent=2, ensure_ascii=False) + "\n")
    live_dir = Path.home() / ".absbyai/fb-reel-covers"
    live_covers = live_dir / "covers"
    live_covers.mkdir(parents=True, exist_ok=True)
    for s in SHORTS:
        shutil.copy2(fb_covers_dir / s["fb_cover_name"], live_covers / s["fb_cover_name"])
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
    missing = [r["cover"] for r in live_reg if r.get("cover") and not Path(r["cover"]).exists()]
    assert not missing, f"Missing live FB covers on M6: {missing}"
    print(f"  Synced live fb-reel-covers on M6 ({len(live_reg)} entries, 0 missing)")

    picks_record["updated_date"] = "2026-12-06"
    picks_path.write_text(json.dumps(picks_record, indent=2) + "\n")
    (PUB / "derivatives-s2-s3.json").write_text(json.dumps(deriv_log, indent=2) + "\n")
    print("\nALL_S2_S3_PREPARED_AND_UPLOADED")


if __name__ == "__main__":
    main()

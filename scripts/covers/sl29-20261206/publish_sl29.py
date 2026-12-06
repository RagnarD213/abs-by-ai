#!/usr/bin/env python3
"""Prepare, verify, upload, and configure all three approved SL-29 Celebrity Ozempic Shorts.

Dan's Round 2 cover picks (2026-12-06):
- Short 1 (Why Amy Schumer Quit Ozempic For Zepbound): X1 (internal design R3)
- Short 2 (How To Avoid Ozempic Face On Weight-Loss Meds): X1 (internal design R4)
- Short 3 (Why Stopping Ozempic Brings The Weight Back): X2 (internal design R5)

Per standing rules:
- Zero re-encoding of approved master video/audio; exact SHA-256 verified before upload.
- Lossless 1-frame prepend TikTok cover-first derivatives verified by frame count (+1),
  bit-identical AAC ADTS audio hash, frame-0 PSNR (>= 30 dB), full M2 VideoToolbox hardware
  decode (0 errors), and extracted frame-0 PNGs for visual inspection.
- All 12 Blotato uploads verified by full-download byte-count + SHA-256 match.
- Facebook covers registered in repo fb_reel_covers.json + scripts/blotato/fb_covers/.
- Organic configs written with content_type: organic, accurate ai_generated flags
  (S1: false, S2: true, S3: false), zero em/en dashes, zero keyword-to-DM promises.
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup")
DESIGNS = W / "r2/review-pack/designs"
FINALS = W / "finals"
PUB = W / "publishing"
PUB.mkdir(parents=True, exist_ok=True)
APP_LOCAL = ROOT / "Short-form video content/covers/approved-sl29"
APP_LOCAL.mkdir(parents=True, exist_ok=True)

FFMPEG = str(ROOT / "Media/video_edit/bin/ffmpeg")
FFPROBE = str(ROOT / "Media/video_edit/bin/ffprobe")

sys.path.insert(0, str(ROOT / "scripts/blotato"))
from danrosefit_migration import api_key, call  # noqa: E402
import tiktok_cover  # noqa: E402

SHORTS = [
    {
        "key": "S1",
        "cue_file": FINALS / "cues_A.json",
        "speed": 1.123,
        "srt_name": "celebrityozempic-short1_why-amy-schumer-quit-ozempic-for-zepbound.srt",
        "job": "SL-29-1",
        "slug": "sl29-short1",
        "config_name": "sl29-short1-why-amy-schumer-quit-ozempic-for-zepbound.json",
        "campaign": "celebrity-ozempic",
        "title": "Why Amy Schumer Quit Ozempic For Zepbound",
        "source_rel": "Short-form video content/Celebrity Ozempic - SL-29/celebrityozempic-short1_why-amy-schumer-quit-ozempic-for-zepbound.mp4",
        "master": FINALS / "celebrityozempic-short1_why-amy-schumer-quit-ozempic-for-zepbound.mp4",
        "expected_sha": "c6238532f3cc7643ec7fe3690d73b00928fc4256763f61377bbff1590cfc5e4f",
        "design": "R3",
        "blind_label": "X1",
        "dan_words": "For short 1, Amy Schumer, let's go with X1.",
        "main": "2027-02-22T15:00:00.000Z",
        "slot_human": "Monday, February 22, 2027 at 9:00 AM Central",
        "ai_generated": False,
        "hook": "Amy Schumer lost about 30 pounds fast on Ozempic, then quit because she got so sick she couldn't lift her head off the pillow.",
        "body": (
            "Later she switched to Mounjaro, which is the same drug as Zepbound, and posted photos of her abs.\n\n"
            "I've seen the same pattern with multiple friends and clients who couldn't handle Ozempic's side effects, switched to Zepbound, "
            "and got better fat loss with far fewer side effects. In a 2025 New England Journal of Medicine head-to-head study, "
            "people on Zepbound lost about 50 pounds versus 33 on Ozempic's drug, with roughly half as many quitting over stomach side effects."
        ),
        "close": "If Ozempic made you sick, don't write off weight-loss medication. Talk to your doctor about switching to Zepbound and starting on a low dose.",
        "tags": "#Ozempic #Zepbound #AmySchumer #FatLoss #Shorts",
        "youtube_tags": [
            "Amy Schumer Ozempic",
            "Amy Schumer Zepbound",
            "Ozempic vs Zepbound",
            "Ozempic side effects",
            "Zepbound fat loss",
            "Mounjaro vs Ozempic",
            "celebrity Ozempic",
            "Dan Rose",
            "Abs By AI",
        ],
        "engagement_prompt": "Have you tried Ozempic or Zepbound, and how were the side effects for you?",
        "engagement_topic": "Amy Schumer switching from Ozempic to Zepbound",
        "ai_note": "",
        "med_note": "Amy Schumer photo: @amyschumer via Instagram. General fitness information, not medical advice.",
        "fb_cover_name": "sl29-s1-X1-approved.jpg",
    },
    {
        "key": "S2",
        "cue_file": FINALS / "cues_B.json",
        "speed": 1.023,
        "srt_name": "celebrityozempic-short2_how-to-avoid-ozempic-face.srt",
        "job": "SL-29-2",
        "slug": "sl29-short2",
        "config_name": "sl29-short2-how-to-avoid-ozempic-face.json",
        "campaign": "celebrity-ozempic",
        "title": "How To Avoid Ozempic Face On Weight-Loss Meds",
        "source_rel": "Short-form video content/Celebrity Ozempic - SL-29/celebrityozempic-short2_how-to-avoid-ozempic-face.mp4",
        "master": FINALS / "celebrityozempic-short2_how-to-avoid-ozempic-face.mp4",
        "expected_sha": "5282c782dacbd622c9fe9008efd9a7236ba1ca01e6af2301ff4bd4a618073c1d",
        "design": "R4",
        "blind_label": "X1",
        "dan_words": "Short 2, How to Avoid Ozempic Face, let's go with X1.",
        "main": "2027-02-23T15:00:00.000Z",
        "slot_human": "Tuesday, February 23, 2027 at 9:00 AM Central",
        "ai_generated": True,
        "hook": "Sharon Osbourne lost 42 pounds rapidly on Ozempic, dropped under 100 pounds, and said she looked too gaunt.",
        "body": (
            "When you lose weight that fast, your face loses fat faster than your skin can keep up. That outcome is avoidable.\n\n"
            "Don't stay on high doses once you're losing weight too quickly. If you're already close to seeing your abs, "
            "a low dose of 2.5 mg or less per week of Zepbound paired with lifting weights and high protein protects your muscle and your face."
        ),
        "close": "Horror stories scare people away from GLP-1s, but doing it right prevents getting gaunt.",
        "tags": "#OzempicFace #SharonOsbourne #Zepbound #FatLoss #Shorts",
        "youtube_tags": [
            "Ozempic face",
            "how to avoid Ozempic face",
            "Sharon Osbourne Ozempic",
            "Zepbound low dose",
            "GLP-1 muscle loss",
            "weight loss medication tips",
            "celebrity Ozempic",
            "Dan Rose",
            "Abs By AI",
        ],
        "engagement_prompt": "Do horror stories like Sharon Osbourne's make you hesitant to try weight-loss meds?",
        "engagement_topic": "avoiding Ozempic face on GLP-1 meds",
        "ai_note": "This video includes a labeled AI-generated animation.",
        "med_note": "General fitness information, not medical advice.",
        "fb_cover_name": "sl29-s2-X1-approved.jpg",
    },
    {
        "key": "S3",
        "cue_file": FINALS / "cues_C.json",
        "speed": 1.0,
        "srt_name": "celebrityozempic-short3_why-stopping-ozempic-brings-the-weight-back.srt",
        "job": "SL-29-3",
        "slug": "sl29-short3",
        "config_name": "sl29-short3-why-stopping-ozempic-brings-the-weight-back.json",
        "campaign": "celebrity-ozempic",
        "title": "Why Stopping Ozempic Brings The Weight Back",
        "source_rel": "Short-form video content/Celebrity Ozempic - SL-29/celebrityozempic-short3_why-stopping-ozempic-brings-the-weight-back.mp4",
        "master": FINALS / "celebrityozempic-short3_why-stopping-ozempic-brings-the-weight-back.mp4",
        "expected_sha": "52d9487a3f61d5cf21123b334e5dc3d3ac2682d6eee35baf894e32300473a3e3",
        "design": "R5",
        "blind_label": "X2",
        "dan_words": "short 3, Why Stopping Ozempic Brings the Weight Back, let's go with X2.",
        "main": "2027-02-24T15:00:00.000Z",
        "slot_human": "Wednesday, February 24, 2027 at 9:00 AM Central",
        "ai_generated": False,
        "hook": "Oprah took herself off weight-loss medication for a year to prove she could keep the weight off without it, and she regained weight.",
        "body": (
            "Now she calls it a lifetime medication. In the 2024 JAMA Zepbound trial, people who came off the drug regained 14% of their body weight within a year, "
            "while the people who stayed on kept losing.\n\n"
            "The good news is you don't need a heavy dose to maintain. A tiny weekly microdose like 1.5 mg lets me keep my abs effortlessly with zero side effects."
        ),
        "close": "Plan for maintenance before you start, not after the weight comes back.",
        "tags": "#Ozempic #Oprah #Zepbound #WeightLoss #Shorts",
        "youtube_tags": [
            "stopping Ozempic weight regain",
            "Oprah Ozempic",
            "Zepbound maintenance dose",
            "GLP-1 microdose",
            "JAMA Zepbound trial",
            "celebrity Ozempic",
            "Dan Rose",
            "Abs By AI",
        ],
        "engagement_prompt": "If you took a GLP-1 to get lean, would you stay on a tiny maintenance microdose?",
        "engagement_topic": "weight regain after stopping Ozempic and maintenance microdosing",
        "ai_note": "",
        "med_note": "General fitness information, not medical advice.",
        "fb_cover_name": "sl29-s3-X2-approved.jpg",
    },
]


def sha_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def fmt_srt_time(sec: float) -> str:
    ms = max(0, int(round(sec * 1000)))
    h, ms = divmod(ms, 3600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_srt(cue_file: Path, speed: float, out_srt: Path) -> int:
    cues = json.loads(cue_file.read_text())
    lines = []
    for idx, c in enumerate(cues, 1):
        t0 = float(c["a"]) / speed
        t1 = float(c["b"]) / speed
        txt = (c.get("text") or " ".join(c.get("lines") or [])).strip()
        lines.append(f"{idx}\n{fmt_srt_time(t0)} --> {fmt_srt_time(t1)}\n{txt}\n")
    out_srt.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(cues)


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


def verify_decode_on_m2(mp4: Path) -> None:
    remote = f"/tmp/{mp4.name}"
    subprocess.run(["rsync", "-a", str(mp4), f"m2:{remote}"], check=True)
    py_code = (
        "import sys, subprocess\n"
        "sys.path.insert(0, '.claude/skills/_shared/renderq')\n"
        "import renderq\n"
        "with renderq.slot('SL-29 TikTok decode verify', pool='quick'):\n"
        f"    r = subprocess.run(['Media/video_edit/bin/ffmpeg', '-v', 'error', '-hwaccel', 'videotoolbox', '-i', '{remote}', '-f', 'null', '-'], capture_output=True, text=True)\n"
        "assert r.returncode == 0 and not r.stderr.strip(), r.stderr\n"
        "print('M2_DECODE_OK')\n"
    )
    cmd = f"cd '/Users/danielrose/Projects/Claude/Projects/Abs By AI' && python3 - && rm -f '{remote}'"
    out = subprocess.check_output(["ssh", "m2", cmd], input=py_code, text=True)
    assert "M2_DECODE_OK" in out, f"M2 decode check failed: {out}"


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


def frame0_psnr(mp4: Path, cover_png: Path) -> float:
    return float(tiktok_cover.cover_psnr(str(mp4), str(cover_png), str(mp4) + ".parts"))


def extract_frame0(mp4: Path, out_jpg: Path) -> None:
    subprocess.run(
        [FFMPEG, "-loglevel", "error", "-y", "-i", str(mp4), "-frames:v", "1", str(out_jpg)],
        check=True,
    )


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
    state_path = PUB / "uploads-sl29.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    picks_record = {"job": "SL-29", "date": "2026-12-06", "round": 2, "picks": {}}
    fb_reg_path = ROOT / "scripts/blotato/fb_reel_covers.json"
    fb_reg = json.loads(fb_reg_path.read_text())
    fb_covers_dir = ROOT / "scripts/blotato/fb_covers"
    fb_covers_dir.mkdir(parents=True, exist_ok=True)
    deriv_log = {}

    for s in SHORTS:
        print(f"\n=== Processing {s['job']}: {s['title']} ===", flush=True)
        assert sha_file(s["master"]) == s["expected_sha"], f"Master SHA mismatch for {s['job']}"
        master_frames = probe_frames(s["master"])
        master_audio_sha = audio_adts_sha(s["master"])

        # 0. Generate speed-adjusted SRT
        out_srt = PUB / s["srt_name"]
        cue_count = build_srt(s["cue_file"], s["speed"], out_srt)
        srt_sha = sha_file(out_srt)
        print(f"  SRT built: {out_srt.name} ({cue_count} cues, {out_srt.stat().st_size} bytes)", flush=True)

        # 1. Export approved original covers (NEVER from blind normalized copies)
        lbl = s["blind_label"]
        sk = s["key"]
        d = s["design"]
        ig_png_src = DESIGNS / f"{sk}-{d}-instagram.png"
        ig_jpg_src = DESIGNS / f"{sk}-{d}-instagram.jpg"
        yt_png_src = DESIGNS / f"{sk}-{d}-youtube.png"
        yt_jpg_src = DESIGNS / f"{sk}-{d}-youtube.jpg"

        out_ig_png = APP_LOCAL / f"{sk}-R2-{lbl}-Instagram.png"
        out_ig_jpg = APP_LOCAL / f"{sk}-R2-{lbl}-Instagram.jpg"
        out_yt_png = APP_LOCAL / f"{sk}-R2-{lbl}-YouTube.png"
        out_yt_jpg = APP_LOCAL / f"{sk}-R2-{lbl}-YouTube.jpg"
        shutil.copy2(ig_png_src, out_ig_png)
        shutil.copy2(ig_jpg_src, out_ig_jpg)
        shutil.copy2(yt_png_src, out_yt_png)
        shutil.copy2(yt_jpg_src, out_yt_jpg)
        assert out_yt_jpg.stat().st_size < 2_000_000

        picks_record["picks"][s["job"]] = {
            "title": s["title"],
            "blind_label": f"R2-{lbl}",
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
        extract_frame0(tt_mp4, PUB / f"{s['slug']}-tiktok-frame0.jpg")
        assert tt_frames == master_frames + 1, f"Frame count mismatch: {tt_frames} vs {master_frames + 1}"
        assert tt_audio_sha == master_audio_sha, "TikTok audio ADTS mismatch!"
        assert psnr >= 30.0, f"Frame 0 PSNR too low: {psnr}"
        print(f"  TikTok cover-first OK: frames {master_frames} -> {tt_frames}, PSNR={psnr:.2f} dB, audio ADTS identical, M2 decode PASS", flush=True)

        deriv_log[s["job"]] = {
            "master_sha256": s["expected_sha"],
            "master_bytes": s["master"].stat().st_size,
            "master_frames": master_frames,
            "master_audio_adts_sha256": master_audio_sha,
            "srt_name": out_srt.name,
            "srt_cues": cue_count,
            "srt_bytes": out_srt.stat().st_size,
            "srt_sha256": srt_sha,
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
            "approval": f"Dan approved R2 {lbl} on 2026-12-06",
        }
        fb_reg = [row for row in fb_reg if row.get("job") != s["job"]]
        fb_reg.append(fb_entry)

        # 4. Upload all 4 publishing assets to Blotato + full-download SHA-256 verify
        u_vid = upload_verified(key, f"{s['slug']}-master.mp4", s["master"], state, f"{sk}_video")
        u_tt = upload_verified(key, f"{s['slug']}-tiktok.mp4", tt_mp4, state, f"{sk}_tiktok")
        u_ig = upload_verified(key, f"{s['slug']}-ig-cover.png", out_ig_png, state, f"{sk}_ig_cover")
        u_yt = upload_verified(key, f"{s['slug']}-yt-cover.jpg", out_yt_jpg, state, f"{sk}_yt_cover")
        state_path.write_text(json.dumps(state, indent=2) + "\n")

        # 5. Build captions & write Blotato config (no em/en dashes, no keyword-to-DM)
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
            f"Full video on this channel: Reacting to Celebrity Diets"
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
            assert "\u2014" not in txt and "\u2013" not in txt, "Em/en dash found in caption!"

        cfg = {
            "content_type": "organic",
            "source": s["source_rel"],
            "slug": s["slug"],
            "campaign": s["campaign"],
            "title": s["title"],
            "main": s["main"],
            "parent_config": "scripts/blotato/configs/ro24-celebrity-ozempic.json",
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
            "pinned_comment": s["engagement_prompt"],
            "engagement_topic": s["engagement_topic"],
            "engagement_spoken": False,
            "caption_overrides": {
                "facebook": fb_cap,
                "instagram": ig_cap,
                "tiktok": tt_cap,
            },
            "youtube_description": yt_desc,
            "approved_cover_choice": f"R2-{lbl}",
            "cover_approval_date": "2026-12-06",
            "film_approval_sha256": s["expected_sha"],
            "receipt": "Docs/SL29_SETUP_RECEIPT_20261206.md",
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
        print(f"  wrote config: {cfg_path}", flush=True)

    fb_reg_path.write_text(json.dumps(fb_reg, indent=2, ensure_ascii=False) + "\n")
    (APP_LOCAL / "picks.json").write_text(json.dumps(picks_record, indent=2) + "\n")
    (PUB / "derivatives-sl29.json").write_text(json.dumps(deriv_log, indent=2) + "\n")
    print("\nALL_SL29_PREPARED_AND_UPLOADED", flush=True)


if __name__ == "__main__":
    main()

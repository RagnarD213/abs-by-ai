#!/usr/bin/env python3
"""Replace SL-36 Short 3's cover with Dan's approved Round 2 X6 across all 4 platforms.

Phases:
  --prep   Export original approved X6 covers, mirror backups (M2 Expansion, Extreme, Drive),
           build + M2 hardware-decode verify the lossless TikTok cover-first derivative,
           and extract frame 0 PNG for visual inspection.
  --apply  Sync Facebook cover registry (repo + M6 + M2), upload new X6 covers & TikTok MP4
           with full-download SHA-256 verification, safely swap IG/YT/TT schedules on
           Tue Feb 9, 2027 9:00 AM Central (create-then-delete, keeping FB 7875265 intact),
           update Short 3 config, and independently download-verify all 4 live Feb 9 posts.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Users/danrrose/Projects/_edit_work/SL-36-setup")
DESIGNS = W / "review-pack/designs"
BLIND_KEY = W / "review-pack/blind-set-s3-r2/.blind-key.json"
PUB = W / "publishing"
PUB.mkdir(parents=True, exist_ok=True)
APP_LOCAL = W / "approved-sl36"
APP_LOCAL.mkdir(parents=True, exist_ok=True)
CFG_PATH = ROOT / "scripts/blotato/configs/sl36-short3-why-diet-wont-fix-true-gynecomastia.json"
FB_REG_PATH = ROOT / "scripts/blotato/fb_reel_covers.json"
FB_LOCK_PATH = ROOT / "scripts/blotato/fb_reel_covers.json.lock"
FB_COVER_REL = "scripts/blotato/fb_covers/sl36-s3-X6-approved.jpg"
FB_COVER_ABS = ROOT / FB_COVER_REL

MASTER = Path("/Users/danrrose/Projects/_edit_work/SL-36/round3/candidates/manboobs-short3_why-diet-wont-fix-true-gynecomastia.mp4")
EXPECTED_MASTER_SHA = "ae5fb43ba6c6c2187c5c5f3f4a7fd1632276519bdf0dc9e1ba24481b0887fa3a"
WHEN = "2027-02-09T15:00:00.000Z"
OLD_IDS = {
    "instagram": "7875266",
    "tiktok": "7875267",
    "youtube": "7875268",
}
FB_ID = "7875265"
MATCH_LINE = "First, you need to know there are two kinds of man boobs: chest fat, and true gynecomastia, which is a firm, rubbery disc of gland tissue right under your nipple."

sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_s1_s2 as P  # noqa: E402

sys.path.insert(0, str(ROOT / "scripts/blotato"))
from ad_guard import assert_organic  # noqa: E402
from danrosefit_migration import api_key, call, fetch_schedules  # noqa: E402


def download_sha(url: str) -> tuple[int, str]:
    h = hashlib.sha256()
    total = 0
    with urllib.request.urlopen(url, timeout=300) as r:
        while True:
            b = r.read(1024 * 1024)
            if not b:
                break
            h.update(b)
            total += len(b)
    return total, h.hexdigest()


def resolve_x6_design() -> str:
    key = json.loads(BLIND_KEY.read_text())
    return key["labels"]["X6"]["note"]


def prep() -> dict:
    design = resolve_x6_design()
    print(f"Resolved Short 3 Round 2 X6 -> design {design}")

    assert MASTER.is_file(), f"Missing master {MASTER}"
    m_sha = P.sha_file(MASTER)
    assert m_sha == EXPECTED_MASTER_SHA, f"Master SHA mismatch: {m_sha}"
    m_frames = P.probe_frames(MASTER)
    m_audio = P.audio_adts_sha(MASTER)

    # 1. Export original approved X6 covers (never stripped blind copies)
    srcs = {
        "ig_png": DESIGNS / f"S3R2-{design}-instagram.png",
        "ig_jpg": DESIGNS / f"S3R2-{design}-instagram.jpg",
        "yt_png": DESIGNS / f"S3R2-{design}-youtube.png",
        "yt_jpg": DESIGNS / f"S3R2-{design}-youtube.jpg",
    }
    outs = {
        "ig_png": APP_LOCAL / "S3-R2-X6-Instagram.png",
        "ig_jpg": APP_LOCAL / "S3-R2-X6-Instagram.jpg",
        "yt_png": APP_LOCAL / "S3-R2-X6-YouTube.png",
        "yt_jpg": APP_LOCAL / "S3-R2-X6-YouTube.jpg",
    }
    cover_meta = {}
    for k, src in srcs.items():
        assert src.is_file(), f"Missing design file {src}"
        shutil.copy2(src, outs[k])
        cover_meta[k] = {
            "path": str(outs[k]),
            "bytes": outs[k].stat().st_size,
            "sha256": P.sha_file(outs[k]),
        }
    assert cover_meta["yt_jpg"]["bytes"] < 2_000_000, "YT JPG exceeds 2 MB"
    shutil.copy2(outs["ig_jpg"], FB_COVER_ABS)

    # Update local picks.json
    picks_p = APP_LOCAL / "picks.json"
    picks = json.loads(picks_p.read_text()) if picks_p.exists() else {"job": "SL-36", "picks": {}}
    picks["picks"]["S3"] = {
        "round": 2,
        "blind_label": "X6",
        "approved_date": "2026-12-02",
        "dan_words": "X6, finalize and approve X6",
        "files": cover_meta,
    }
    picks_p.write_text(json.dumps(picks, indent=2) + "\n")

    # 2. Mirror approved X6 covers to M2 Expansion, M2 Extreme, and public Google Drive
    m2_cov_dir = "/Volumes/Expansion/_internal-offload-20261031/Short-form video content/covers/approved-sl36/"
    m2_job_dir = "/Volumes/Expansion/_internal-offload-20261031/Short-form video content/man-boobs SL-36/approved covers/"
    ext_job_dir = "/Volumes/Extreme/Short-form video content/man-boobs SL-36/approved covers/"
    subprocess.run(["ssh", "m2", f"mkdir -p '{m2_cov_dir}' '{m2_job_dir}' '{ext_job_dir}'"], check=True)
    files_to_sync = [str(p) for p in outs.values()] + [str(picks_p)]
    for dst in (m2_cov_dir, m2_job_dir, ext_job_dir):
        subprocess.run(["rsync", "-a"] + files_to_sync + [f"m2:'{dst}'"], check=True)
    # Also sync to public Google Drive folder (folder ID 180gh29e1T2RgUnztGLnRh6vkjZOFOQQc)
    subprocess.run(
        [
            "/Users/danrrose/bin/rclone",
            "copy",
            str(APP_LOCAL),
            "gdrive:approved covers/",
            "--drive-root-folder-id",
            "180gh29e1T2RgUnztGLnRh6vkjZOFOQQc",
            "--include",
            "S3-R2-X6-*",
            "--include",
            "picks.json",
        ],
        check=True,
    )
    print("Mirrored approved S3-R2-X6 covers to M2 Expansion, M2 Extreme, and Google Drive.")

    # 3. Build lossless TikTok cover-first derivative + M2 hardware decode check + frame 0 PNG
    tt_mp4 = PUB / "sl36-short3-x6-tiktok.mp4"
    P.build_tiktok_lossless(MASTER, outs["ig_png"], tt_mp4)
    tt_frames = P.probe_frames(tt_mp4)
    assert tt_frames == m_frames + 1, f"TikTok frame count mismatch: {tt_frames} vs {m_frames + 1}"
    tt_audio = P.audio_adts_sha(tt_mp4)
    assert tt_audio == m_audio, f"TikTok audio ADTS mismatch: {tt_audio} vs {m_audio}"
    psnr = P.frame0_psnr(tt_mp4, outs["ig_png"])
    assert psnr >= 35.0, f"Low frame 0 PSNR: {psnr}"
    P.verify_decode_on_m2(tt_mp4)

    frame0_png = PUB / "sl36-short3-x6-frame0.png"
    subprocess.run(
        [P.FFMPEG, "-v", "error", "-y", "-i", str(tt_mp4), "-frames:v", "1", str(frame0_png)],
        check=True,
    )

    prep_info = {
        "design": design,
        "master": {
            "path": str(MASTER),
            "bytes": MASTER.stat().st_size,
            "sha256": m_sha,
            "frames": m_frames,
            "audio_adts_sha256": m_audio,
        },
        "covers": cover_meta,
        "fb_cover_repo": FB_COVER_REL,
        "fb_cover_sha256": P.sha_file(FB_COVER_ABS),
        "tiktok_derivative": {
            "path": str(tt_mp4),
            "bytes": tt_mp4.stat().st_size,
            "sha256": P.sha_file(tt_mp4),
            "frames": tt_frames,
            "psnr_db": round(psnr, 2),
            "audio_adts_sha256": tt_audio,
            "m2_videotoolbox_decode": "PASS",
            "frame0_png": str(frame0_png),
        },
    }
    (PUB / "s3-x6-prep.json").write_text(json.dumps(prep_info, indent=2) + "\n")
    print(json.dumps(prep_info, indent=2))
    return prep_info


def sync_fb_registry() -> None:
    with open(FB_LOCK_PATH, "w") as lf:
        fcntl.flock(lf, fcntl.LOCK_EX)
        reg = json.loads(FB_REG_PATH.read_text())
        updated = False
        for entry in reg:
            if entry.get("match", "").strip().split("\n")[0].strip() == MATCH_LINE:
                entry["job"] = "SL-36-3"
                entry["when"] = WHEN
                entry["cover"] = FB_COVER_REL
                entry["w"] = 1080
                entry["h"] = 1920
                entry["approval"] = "Dan approved Round 2 X6 on 2026-12-02 (supersedes Dec 1 X7)"
                updated = True
        if not updated:
            reg.append(
                {
                    "job": "SL-36-3",
                    "when": WHEN,
                    "match": MATCH_LINE,
                    "cover": FB_COVER_REL,
                    "w": 1080,
                    "h": 1920,
                    "approval": "Dan approved Round 2 X6 on 2026-12-02",
                }
            )
        FB_REG_PATH.write_text(json.dumps(reg, indent=2, ensure_ascii=True) + "\n")

    # Sync live installers on M6 and M2
    live_dir = Path.home() / ".absbyai/fb-reel-covers"
    covers_dir = live_dir / "covers"
    covers_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(FB_COVER_ABS, covers_dir / FB_COVER_ABS.name)

    live_m6 = []
    live_m2 = []
    for entry in reg:
        src = Path(entry["cover"])
        if not src.is_absolute():
            src = ROOT / src
        dst = covers_dir / src.name
        if src.is_file() and (not dst.is_file() or P.sha_file(dst) != P.sha_file(src)):
            shutil.copy2(src, dst)
        e6 = dict(entry)
        e6["cover"] = str(dst)
        live_m6.append(e6)
        e2 = dict(entry)
        e2["cover"] = f"/Users/danielrose/.absbyai/fb-reel-covers/covers/{src.name}"
        live_m2.append(e2)

    (live_dir / "fb_reel_covers.json").write_text(json.dumps(live_m6, indent=2, ensure_ascii=True) + "\n")
    tmp_m2 = Path("/tmp/fb_reel_covers_m2_s3x6.json")
    tmp_m2.write_text(json.dumps(live_m2, indent=2, ensure_ascii=True) + "\n")
    subprocess.run(["rsync", "-a", str(covers_dir / FB_COVER_ABS.name), "m2:~/.absbyai/fb-reel-covers/covers/"], check=True)
    subprocess.run(["scp", str(tmp_m2), "m2:~/.absbyai/fb-reel-covers/fb_reel_covers.json"], check=True)
    tmp_m2.unlink(missing_ok=True)
    print("Synced Facebook cover registry + sl36-s3-X6-approved.jpg to repo, M6, and M2.")


def apply_swap() -> None:
    prep_info = json.loads((PUB / "s3-x6-prep.json").read_text())
    sync_fb_registry()

    key = api_key()
    state_p = PUB / "uploads-s3-x6.json"
    state = json.loads(state_p.read_text()) if state_p.exists() else {}

    ig_up = P.upload_verified(key, "sl36-s3-r2-x6-instagram.png", Path(prep_info["covers"]["ig_png"]["path"]), state, "ig_cover")
    yt_up = P.upload_verified(key, "sl36-s3-r2-x6-youtube.jpg", Path(prep_info["covers"]["yt_jpg"]["path"]), state, "yt_cover")
    tt_up = P.upload_verified(key, "sl36-short3-x6-tiktok.mp4", Path(prep_info["tiktok_derivative"]["path"]), state, "tiktok_mp4")
    state_p.write_text(json.dumps(state, indent=2) + "\n")

    items = {str(it["id"]): it for it in fetch_schedules(key)}
    assert FB_ID in items, f"Expected Facebook schedule {FB_ID} missing"
    for plat, oid in OLD_IDS.items():
        assert oid in items, f"Expected {plat} schedule {oid} missing"

    backup_dir = ROOT / "scripts/blotato/cover_backup"
    backup_dir.mkdir(parents=True, exist_ok=True)
    new_ids = {"facebook": FB_ID}

    for plat, oid in OLD_IDS.items():
        old = items[oid]
        draft = old["draft"]
        target = dict(draft["target"])
        content = dict(draft["content"])
        assert content["platform"] == plat
        assert old["scheduledAt"] == WHEN

        assert_organic(
            {"content_type": "organic", "source": "Short-form video content/man-boobs SL-36/Why Diet Wont Fix True Gynecomastia - SL-36-3.mp4"},
            texts=[content.get("text", "")],
            sources=["Short-form video content/man-boobs SL-36/Why Diet Wont Fix True Gynecomastia - SL-36-3.mp4"],
        )

        if plat == "instagram":
            target["coverImageUrl"] = ig_up["url"]
        elif plat == "youtube":
            target["thumbnailUrl"] = yt_up["url"]
        elif plat == "tiktok":
            target["videoCoverTimestamp"] = 0
            content["mediaUrls"] = [tt_up["url"]]

        body = {
            "post": {
                "accountId": draft["accountId"],
                "target": target,
                "content": content,
            },
            "scheduledTime": WHEN,
        }
        (backup_dir / f"{oid}-sl36-s3-x7-backup.json").write_text(json.dumps(old, indent=2) + "\n")
        res = call("POST", "/posts", key, body)
        print(f"Created replacement {plat}: {res}")

        created_id = None
        for _ in range(12):
            time.sleep(3)
            after = fetch_schedules(key)
            cands = []
            for s in after:
                sid = str(s["id"])
                if sid == oid or s.get("scheduledAt") != WHEN:
                    continue
                sd = s.get("draft") or {}
                sc = sd.get("content") or {}
                st = sd.get("target") or {}
                if sc.get("platform") != plat or sd.get("accountId") != draft["accountId"]:
                    continue
                if plat == "instagram" and st.get("coverImageUrl") == ig_up["url"]:
                    cands.append(sid)
                elif plat == "youtube" and st.get("thumbnailUrl") == yt_up["url"]:
                    cands.append(sid)
                elif plat == "tiktok" and st.get("videoCoverTimestamp") == 0:
                    cands.append(sid)
            if len(cands) == 1:
                created_id = cands[0]
                break
        assert created_id, f"Replacement for {plat} ({oid}) not found in live queue; refusing to delete {oid}"
        call("DELETE", f"/schedules/{oid}", key)
        print(f"Verified new {plat} schedule {created_id}; deleted superseded {oid}")
        new_ids[plat] = created_id

    # Update Short 3 config JSON
    cfg = json.loads(CFG_PATH.read_text())
    cfg["approved_cover_choice"] = "Round 2 X6"
    cfg["cover_approval_date"] = "2026-12-02"
    cfg["media_sha256"] = {
        "master": EXPECTED_MASTER_SHA,
        "tiktok": tt_up["sha256"],
        "ig_cover": ig_up["sha256"],
        "yt_cover": yt_up["sha256"],
    }
    cfg["tiktok_video_url"] = tt_up["url"]
    cfg["instagram_cover_url"] = ig_up["url"]
    cfg["youtube_cover_url"] = yt_up["url"]
    CFG_PATH.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")

    # Independent saved-post re-read and full-download SHA-256 verification across all 4 Feb 9 posts
    final_scheds = fetch_schedules(key)
    feb9 = [s for s in final_scheds if s.get("scheduledAt") == WHEN]
    assert len(feb9) == 4, f"Expected 4 Feb 9 schedules, found {len(feb9)}"
    verified = {"total_live_schedules": len(final_scheds), "when": WHEN, "posts": []}
    for s in sorted(feb9, key=lambda x: (x.get("draft") or {}).get("content", {}).get("platform", "")):
        sd = s["draft"]
        sc = sd["content"]
        st = sd["target"]
        plat = sc["platform"]
        sid = str(s["id"])
        assert sid == new_ids[plat], f"Unexpected schedule ID for {plat}: {sid} vs {new_ids[plat]}"
        m_url = sc["mediaUrls"][0]
        m_bytes, m_sha = download_sha(m_url)
        want_m = tt_up["sha256"] if plat == "tiktok" else EXPECTED_MASTER_SHA
        assert m_sha == want_m, f"{plat} media SHA mismatch: {m_sha} vs {want_m}"
        cov = None
        if plat == "instagram":
            c_bytes, c_sha = download_sha(st["coverImageUrl"])
            assert c_sha == ig_up["sha256"], f"IG cover SHA mismatch: {c_sha}"
            cov = {"url": st["coverImageUrl"], "bytes": c_bytes, "sha256": c_sha, "match": True}
        elif plat == "youtube":
            c_bytes, c_sha = download_sha(st["thumbnailUrl"])
            assert c_sha == yt_up["sha256"], f"YT cover SHA mismatch: {c_sha}"
            cov = {"url": st["thumbnailUrl"], "bytes": c_bytes, "sha256": c_sha, "match": True}
        elif plat == "tiktok":
            assert st.get("videoCoverTimestamp") == 0
            cov = {"videoCoverTimestamp": 0, "match": True}
        verified["posts"].append(
            {
                "platform": plat,
                "accountId": sd["accountId"],
                "scheduleId": sid,
                "scheduledAt": s["scheduledAt"],
                "saved_media_url": m_url,
                "media_bytes": m_bytes,
                "media_sha256": m_sha,
                "media_match": True,
                "cover_check": cov,
                "ai_flag": st.get("isAiGenerated") if plat == "tiktok" else st.get("containsSyntheticMedia"),
            }
        )
    (PUB / "saved-post-verification-s3-x6.json").write_text(json.dumps(verified, indent=2) + "\n")
    print("S3_X6_SWAP_VERIFICATION_PASS")
    print(json.dumps(verified, indent=2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prep", action="store_true")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    if args.prep:
        prep()
    if args.apply:
        apply_swap()


if __name__ == "__main__":
    main()

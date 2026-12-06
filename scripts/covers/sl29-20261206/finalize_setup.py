#!/usr/bin/env python3
"""Finalize SL-29 setup after publish_sl29.py completes:
1. Sync Facebook cover registry & approved JPGs to live ~/.absbyai/fb-reel-covers/ on M6 and M2 (0 missing).
2. Append SL-29-1, SL-29-2, SL-29-3 to scripts/blotato/video_waitlist.json (preserving all existing entries).
3. Mirror approved covers, SRTs, and TikTok derivatives to M2 Extreme, M2 Expansion, and public Google Drive.
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[3]
W = Path("/Volumes/SSK SSD/_edit_work/SL-29-setup")
PUB = W / "publishing"
APP_LOCAL = ROOT / "Short-form video content/covers/approved-sl29"


def sha_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def sync_fb_covers():
    reg_path = ROOT / "scripts/blotato/fb_reel_covers.json"
    reg = json.loads(reg_path.read_text())
    live_dir = Path.home() / ".absbyai/fb-reel-covers"
    covers_dir = live_dir / "covers"
    covers_dir.mkdir(parents=True, exist_ok=True)

    new_covers = ["sl29-s1-X1-approved.jpg", "sl29-s2-X1-approved.jpg", "sl29-s3-X2-approved.jpg"]
    for name in new_covers:
        src = ROOT / "scripts/blotato/fb_covers" / name
        assert src.is_file(), f"Missing repo FB cover: {src}"
        shutil.copy2(src, covers_dir / name)

    live_m6, live_m2 = [], []
    missing_m6 = 0
    for entry in reg:
        src = Path(entry["cover"])
        if not src.is_absolute():
            src = ROOT / src
        dst = covers_dir / src.name
        if src.is_file() and (not dst.is_file() or sha_file(dst) != sha_file(src)):
            shutil.copy2(src, dst)
        if not dst.is_file():
            missing_m6 += 1
        e6 = dict(entry)
        e6["cover"] = str(dst)
        live_m6.append(e6)
        e2 = dict(entry)
        e2["cover"] = f"/Users/danielrose/.absbyai/fb-reel-covers/covers/{src.name}"
        live_m2.append(e2)

    (live_dir / "fb_reel_covers.json").write_text(json.dumps(live_m6, indent=2, ensure_ascii=True) + "\n")
    tmp_m2 = Path("/tmp/fb_reel_covers_m2_sl29.json")
    tmp_m2.write_text(json.dumps(live_m2, indent=2, ensure_ascii=True) + "\n")
    subprocess.run(["rsync", "-a", f"{covers_dir}/", "m2:~/.absbyai/fb-reel-covers/covers/"], check=True)
    subprocess.run(["scp", str(tmp_m2), "m2:~/.absbyai/fb-reel-covers/fb_reel_covers.json"], check=True)
    tmp_m2.unlink(missing_ok=True)

    # Verify 0 missing on M2 too
    chk = subprocess.check_output(
        [
            "ssh", "m2",
            "python3 -c \"import json, os; r=json.load(open(os.path.expanduser('~/.absbyai/fb-reel-covers/fb_reel_covers.json'))); m=[e['cover'] for e in r if not os.path.isfile(e['cover'])]; print('M2_FB_TOTAL', len(r), 'M2_FB_MISSING', len(m))\"",
        ],
        text=True,
    ).strip()
    print(f"M6_FB_TOTAL {len(live_m6)} M6_FB_MISSING {missing_m6} | {chk}", flush=True)
    assert missing_m6 == 0 and "M2_FB_MISSING 0" in chk


def append_waitlist():
    wl_path = ROOT / "scripts/blotato/video_waitlist.json"
    wl = json.loads(wl_path.read_text())
    existing_cfgs = {e.get("config") for e in wl}

    new_entries = [
        {
            "config": "scripts/blotato/configs/sl29-short1-why-amy-schumer-quit-ozempic-for-zepbound.json",
            "kind": "short",
            "job": "SL-29-1",
            "label": "Why Amy Schumer Quit Ozempic For Zepbound",
            "added": "2026-12-06",
            "kitchen": False,
            "gym": False,
            "cover_pick": "R2-X1",
            "receipt": "Docs/SL29_SETUP_RECEIPT_20261206.md",
            "planned": "2027-02-22 09:00 America/Chicago",
            "planned_utc": "2027-02-22T15:00:00.000Z",
            "note": "Approved master (58.84s @ 1.123x) and Round 2 cover X1. All 4 Blotato uploads full-download SHA-256 verified, lossless TikTok frame-0 + hardware decode verified, FB cover synced on M6 and M2, Drive backup verified. Parent RO-24 (cbWKs5CuQd0) already public. Shared top-up schedules after earlier entries.",
        },
        {
            "config": "scripts/blotato/configs/sl29-short2-how-to-avoid-ozempic-face.json",
            "kind": "short",
            "job": "SL-29-2",
            "label": "How To Avoid Ozempic Face On Weight-Loss Meds",
            "added": "2026-12-06",
            "kitchen": False,
            "gym": False,
            "cover_pick": "R2-X1",
            "receipt": "Docs/SL29_SETUP_RECEIPT_20261206.md",
            "planned": "2027-02-23 09:00 America/Chicago",
            "planned_utc": "2027-02-23T15:00:00.000Z",
            "note": "Approved master (59.76s @ 1.023x, ai_generated true) and Round 2 cover X1. All 4 Blotato uploads full-download SHA-256 verified, lossless TikTok frame-0 + hardware decode verified, FB cover synced on M6 and M2, Drive backup verified. Parent RO-24 (cbWKs5CuQd0) already public. Shared top-up schedules after earlier entries.",
        },
        {
            "config": "scripts/blotato/configs/sl29-short3-why-stopping-ozempic-brings-the-weight-back.json",
            "kind": "short",
            "job": "SL-29-3",
            "label": "Why Stopping Ozempic Brings The Weight Back",
            "added": "2026-12-06",
            "kitchen": False,
            "gym": False,
            "cover_pick": "R2-X2",
            "receipt": "Docs/SL29_SETUP_RECEIPT_20261206.md",
            "planned": "2027-02-24 09:00 America/Chicago",
            "planned_utc": "2027-02-24T15:00:00.000Z",
            "note": "Approved master (50.58s @ 1.000x) and Round 2 cover X2. All 4 Blotato uploads full-download SHA-256 verified, lossless TikTok frame-0 + hardware decode verified, FB cover synced on M6 and M2, Drive backup verified. Parent RO-24 (cbWKs5CuQd0) already public. Shared top-up schedules after earlier entries.",
        },
    ]

    added = 0
    for ne in new_entries:
        if ne["config"] not in existing_cfgs:
            wl.append(ne)
            added += 1
    wl_path.write_text(json.dumps(wl, indent=1, ensure_ascii=False) + "\n")
    print(f"Waitlist updated: added {added} SL-29 entries (total waiting: {len(wl)})", flush=True)


def mirror_packaging_backups():
    stage = W / "backup_extras"
    if stage.exists():
        shutil.rmtree(stage, ignore_errors=True)
    (stage / "covers").mkdir(parents=True)
    for p in APP_LOCAL.iterdir():
        if p.is_file():
            shutil.copy2(p, stage / "covers" / p.name)
    for p in PUB.glob("*.srt"):
        shutil.copy2(p, stage / p.name)
    for p in PUB.glob("sl29-short*-tiktok.mp4"):
        shutil.copy2(p, stage / p.name)

    # Mirror to M2 Extreme and M2 Expansion (escape spaces for remote rsync)
    subprocess.run(
        ["rsync", "-a", f"{stage}/", "m2:'/Volumes/Extreme/Short-form video content/Celebrity Ozempic - SL-29/'"],
        check=True,
    )
    subprocess.run(
        ["rsync", "-a", f"{stage}/", "m2:'/Volumes/Expansion/_internal-offload-20261031/Short-form video content/Celebrity Ozempic - SL-29/final/'"],
        check=True,
    )
    # Upload covers + SRTs + TikTok copies to Google Drive via M6 rclone (fast!)
    subprocess.run(
        [
            str(Path.home() / "bin/rclone"), "copy", str(stage),
            "gdrive:Short-form video content/Celebrity Ozempic - SL-29",
            "--exclude", "._*",
        ],
        check=True,
    )
    out = subprocess.check_output(
        [str(Path.home() / "bin/rclone"), "lsl", "gdrive:Short-form video content/Celebrity Ozempic - SL-29"],
        text=True,
    )
    print("Drive folder contents after extras sync:\n" + out, flush=True)


if __name__ == "__main__":
    sync_fb_covers()
    append_waitlist()
    mirror_packaging_backups()
    print("FINALIZE_SETUP_OK")

#!/usr/bin/env python3
"""Upload DS-98 verified distribution video, TikTok cover-first video, and approved X2 covers to Blotato,
verifying full-download byte count and SHA-256 on every asset, then write the Blotato config."""
from pathlib import Path
import hashlib
import json
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[3]
WORK = Path("/Users/danrrose/Projects/_edit_work/DS-98-setup/publishing")
APP = ROOT / "Short-form video content/covers/approved-ds98"
MASTER = ROOT / "Short-form video content/DS-98 The Only 5 Machines You Need At The Gym/The Only 5 Machines You Need At The Gym SFC R2 - FINAL.mp4"
EXPECTED_MASTER_SHA = "100128432a0d902183b33ca8d1e1ec145da61b62077e5dc236168b3bda0a8d2d"

sys.path.insert(0, str(ROOT / "scripts/blotato"))
from danrosefit_migration import api_key, call  # noqa: E402


def sha_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def upload_and_verify():
    assert sha_file(MASTER) == EXPECTED_MASTER_SHA, "Approved master SHA mismatch!"
    deriv = json.loads((WORK / "derivatives-verification.json").read_text())
    assert deriv["tiktok_verify"]["ok"] and deriv["audio_adts_all_identical"], "Derivative verification not passing!"

    files = {
        "video": WORK / "ds98-only-5-gym-machines-distribution.mp4",
        "tiktok": WORK / "ds98-only-5-gym-machines-tiktok.mp4",
        "instagram_cover": APP / "X2-Instagram.png",
        "youtube_cover": APP / "X2-YouTube.jpg",
    }
    state_path = WORK / "uploads.json"
    state = json.loads(state_path.read_text()) if state_path.exists() else {}
    key = api_key()

    for name, p in files.items():
        digest = sha_file(p)
        prior = state.get(name, {})
        if prior.get("sha256") == digest and prior.get("remote_hash_verified"):
            print("Already uploaded & verified:", name, prior["url"])
            continue
        mime = {".mp4": "video/mp4", ".png": "image/png", ".jpg": "image/jpeg"}[p.suffix.lower()]
        rec = call("POST", "/media/uploads", key, {"filename": f"ds98-only-5-gym-machines-{name}{p.suffix.lower()}"})
        req = urllib.request.Request(
            rec["presignedUrl"],
            data=p.read_bytes(),
            method="PUT",
            headers={"Content-Type": mime},
        )
        with urllib.request.urlopen(req, timeout=300) as resp:
            resp.read()
        state[name] = {
            "url": rec["publicUrl"],
            "sha256": digest,
            "bytes": p.stat().st_size,
            "path": str(p),
            "remote_hash_verified": False,
        }
        state_path.write_text(json.dumps(state, indent=2) + "\n")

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
        assert total == p.stat().st_size and h.hexdigest() == digest, f"Remote verify failed for {name}: {total} vs {p.stat().st_size}"
        state[name]["remote_hash_verified"] = True
        state_path.write_text(json.dumps(state, indent=2) + "\n")
        print(f"Uploaded & SHA-256 verified {name}: {total} bytes -> {rec['publicUrl']}")

    # Write Blotato organic Short config
    hook = "Here are the only five machines you need at the gym if you want to lose your belly fat, build muscle, and get six pack abs. These five machines train your whole body with very low risk of injury:"
    body = (
        "1. Leg Press (legs)\n"
        "2. Lat Pull-Down (wide back)\n"
        "3. Chest Fly Machine (chest)\n"
        "4. Cable Machine (cable crunches for abs, plus cable curls and tricep push-downs for arms)\n"
        "5. Bike or StairMaster (15 minutes of cardio)\n\n"
        "For each strength machine, do one easy warm-up set of 10 to 15 reps, then two strict working sets of 8 to 12 reps with as much weight as you can hit. Count down to three slowly on the way down, then explode up."
    )
    close = "Subscribe to the channel and go to SixPackAbs.com for all my newest videos."
    tags = "#GymMachines #WorkoutTips #SixPackAbs #BuildMuscle #Shorts"
    prompt = "Which of these 5 gym machines is your favorite, or which one would you swap out?"

    def build_caption(plat: str) -> str:
        url = f"https://sixpackabs.com/?utm_source={plat}&utm_medium=short&utm_campaign=only-5-gym-machines&utm_content=ds98-only-5-gym-machines"
        return f"{hook}\n\n{body}\n\n{close}\n\n{url}\n\n{tags}"

    cfg = {
        "content_type": "organic",
        "source": "Short-form video content/DS-98 The Only 5 Machines You Need At The Gym/The Only 5 Machines You Need At The Gym SFC R2 - FINAL.mp4",
        "slug": "ds98-only-5-gym-machines",
        "campaign": "only-5-gym-machines",
        "title": "The Only 5 Machines You Need At The Gym",
        "main": "2027-01-26T00:00:00.000Z",
        "ai_generated": False,
        "gym": True,
        "kitchen": False,
        "hook": hook,
        "body": body,
        "close": close,
        "tags": tags,
        "engagement_prompt": prompt,
        "pinned_comment": prompt,
        "engagement_topic": "gym machines",
        "engagement_spoken": False,
        "caption_overrides": {
            "facebook": build_caption("facebook"),
            "instagram": build_caption("instagram"),
            "tiktok": build_caption("tiktok"),
        },
        "youtube_description": build_caption("youtube"),
        "film_approval_sha256": EXPECTED_MASTER_SHA,
        "distribution_video_sha256": state["video"]["sha256"],
        "tiktok_video_sha256": state["tiktok"]["sha256"],
        "approved_cover_choice": "X2",
        "cover_approval_date": "2026-11-29",
        "setup_note": (
            "Approved X2 master preserved byte-for-byte (650 MB). Checked 15 Mbps H.264 High distribution derivative "
            "(76.85 MB, bit-identical AAC audio) used for Blotato uploads to stay well under Instagram and Blotato caps; "
            "TikTok cover-first derivative prepends approved X2 Instagram cover as frame 0. Phase 3 open slot: Mon Jan 25, 2027 6 PM Central."
        ),
        "video_url": state["video"]["url"],
        "tiktok_video_url": state["tiktok"]["url"],
        "instagram_cover_url": state["instagram_cover"]["url"],
        "youtube_cover_url": state["youtube_cover"]["url"],
    }
    cfg_path = ROOT / "scripts/blotato/configs/ds98-only-5-gym-machines.json"
    cfg_path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
    print("Wrote config:", cfg_path)


if __name__ == "__main__":
    upload_and_verify()

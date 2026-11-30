#!/usr/bin/env python3
"""Independently re-read all saved Blotato schedules for SL-36 Shorts 1 & 2,
download their actual saved media and cover URLs in full, and verify byte count + SHA-256."""
from pathlib import Path
import hashlib
import json
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[3]
PUB = Path("/Users/danrrose/Projects/_edit_work/SL-36-setup/publishing")
sys.path.insert(0, str(ROOT / "scripts/blotato"))
from danrosefit_migration import api_key, fetch_schedules  # noqa: E402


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


def verify_configs(cfg_paths: list[str]):
    key = api_key()
    scheds = fetch_schedules(key)
    report = {"total_live_schedules": len(scheds), "shorts": {}}

    for cp in cfg_paths:
        cfg = json.loads((ROOT / cp).read_text())
        slug = cfg["slug"]
        when = cfg["main"][:16]
        expected = cfg["media_sha256"]
        rows = []
        for s in scheds:
            if (s.get("scheduledAt") or "")[:16] != when:
                continue
            draft = s.get("draft") or {}
            content = draft.get("content") or {}
            target = draft.get("target") or {}
            plat = target.get("targetType") or content.get("platform")
            if plat not in ("facebook", "instagram", "tiktok", "youtube"):
                continue
            media_urls = content.get("mediaUrls") or []
            assert len(media_urls) == 1, f"Unexpected mediaUrls on {s['id']}"
            m_bytes, m_sha = download_sha(media_urls[0])
            want_m_sha = expected["tiktok"] if plat == "tiktok" else expected["master"]
            assert m_sha == want_m_sha, f"Saved media SHA mismatch on {slug} {plat} ({s['id']}): {m_sha} vs {want_m_sha}"

            cov_check = None
            if plat == "instagram":
                c_url = target.get("coverImageUrl")
                c_bytes, c_sha = download_sha(c_url)
                assert c_sha == expected["ig_cover"], f"IG cover SHA mismatch on {slug} ({s['id']})"
                cov_check = {"url": c_url, "bytes": c_bytes, "sha256": c_sha, "match": True}
            elif plat == "youtube":
                c_url = target.get("thumbnailUrl")
                c_bytes, c_sha = download_sha(c_url)
                assert c_sha == expected["yt_cover"], f"YT cover SHA mismatch on {slug} ({s['id']})"
                assert c_bytes < 2_000_000
                cov_check = {"url": c_url, "bytes": c_bytes, "sha256": c_sha, "match": True}
            elif plat == "tiktok":
                assert target.get("videoCoverTimestamp") == 0, f"TikTok videoCoverTimestamp != 0 on {s['id']}"
                cov_check = {"videoCoverTimestamp": 0, "match": True}

            rows.append({
                "platform": plat,
                "accountId": str(s.get("accountId") or draft.get("accountId")),
                "scheduleId": str(s.get("id")),
                "scheduledAt": s.get("scheduledAt"),
                "saved_media_url": media_urls[0],
                "media_bytes": m_bytes,
                "media_sha256": m_sha,
                "media_match": True,
                "cover_check": cov_check,
                "ai_flag": target.get("containsSyntheticMedia") if plat == "youtube" else (
                    target.get("isAiGenerated") if plat == "tiktok" else None
                ),
            })
            print(f"  VERIFIED {slug} {plat:9s} id={s['id']} at={s['scheduledAt']} media={m_bytes}B sha={m_sha[:12]}... cover_ok")

        assert len(rows) == 4, f"Expected 4 platforms for {slug}, got {len(rows)}"
        report["shorts"][slug] = rows

    out_p = PUB / "saved-post-verification-s1-s2.json"
    out_p.write_text(json.dumps(report, indent=2) + "\n")
    print(f"SAVED_POST_VERIFICATION_PASS ({out_p})")


if __name__ == "__main__":
    verify_configs([
        "scripts/blotato/configs/sl36-short1-man-boobs-or-chest-fat.json",
        "scripts/blotato/configs/sl36-short2-cant-spot-reduce-chest-fat.json",
    ])

#!/usr/bin/env python3
"""Queue one approved organic Short across the four Abs By AI destinations.

Blotato creates the YouTube release at the scheduled time. No holding upload is
created by this helper. Configs may supply caption_overrides by platform and
instagram_first_comment to preserve their approved setup copy.
TikTok receives a one-frame cover-prefixed derivative and pins its cover to 0 ms.

Usage:
    python3 scripts/blotato/organic_short_queue.py CONFIG.json
    python3 scripts/blotato/organic_short_queue.py CONFIG.json --apply
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ad_guard import AdGuardError, assert_organic  # noqa: E402
from longform_queue import same_media
from organic_engagement import apply_engagement, record_verified_release, schedule_matches
from danrosefit_migration import api_key, call, fetch_schedules  # noqa: E402

QUEUE_CAP = 200
FACEBOOK, FB_PAGE = "47105", "1294282227094660"
IG_MAIN, IG_MIRROR, TIKTOK, YOUTUBE = "67203", "65632", "58181", "46963"


def account_id(item: dict) -> str:
    return str(item.get("accountId") or item.get("draft", {}).get("accountId"))


def post_plan(v: dict) -> list[dict]:
    slug = v["slug"]
    campaign = v["campaign"]
    tags = v["tags"]
    hook, body, close = v["hook"], v["body"], v.get("close", "")
    lede = f"{hook}\n\n{body}\n\n{close}\n\n"

    def link(source: str) -> str:
        return (f"https://absbyai.com/?utm_source={source}&utm_medium=short"
                f"&utm_campaign={campaign}&utm_content={slug}")

    instagram_target = {
        "targetType": "instagram",
        "mediaType": "reel",
        "shareToFeed": True,
        "coverImageUrl": v["instagram_cover_url"],
    }
    if v.get("instagram_first_comment"):
        instagram_target["firstComment"] = v["instagram_first_comment"]
    tiktok_target = {
        "targetType": "tiktok",
        "privacyLevel": "PUBLIC_TO_EVERYONE",
        "disabledComments": False,
        "disabledDuet": False,
        "disabledStitch": False,
        "isBrandedContent": False,
        "isYourBrand": False,
        "isAiGenerated": bool(v["ai_generated"]),
        "videoCoverTimestamp": 0,
    }
    youtube_target = {
        "targetType": "youtube",
        "title": v["title"],
        "privacyStatus": "public",
        "shouldNotifySubscribers": True,
        "isMadeForKids": False,
        "containsSyntheticMedia": bool(v["ai_generated"]),
        "thumbnailUrl": v["youtube_cover_url"],
    }
    posts = [
        {
            "account": FACEBOOK,
            "platform": "facebook",
            "when": v["main"],
            "target": {"targetType": "facebook", "pageId": FB_PAGE, "mediaType": "reel"},
            "text": lede + f"Try your free Abs By AI preview:\n{link('facebook')}\n\n{tags}",
            "media": v["video_url"],
        },
        {
            "account": IG_MAIN,
            "platform": "instagram",
            "when": v["main"],
            "target": instagram_target,
            "text": lede + tags,
            "media": v["video_url"],
        },
        {
            "account": TIKTOK,
            "platform": "tiktok",
            "when": v["main"],
            "target": tiktok_target,
            "text": lede + f"Free Abs By AI preview, link in bio 👇\n\n{link('tiktok')}\n\n{tags}",
            "media": v.get("tiktok_video_url", v["video_url"]),
        },
        # @abs.by.ai (65632) retired 2026-09-24: never queue it. No mirror post.
        {
            "account": YOUTUBE,
            "platform": "youtube",
            "when": v["main"],
            "target": youtube_target,
            "text": v["youtube_description"],
            "media": v["video_url"],
        },
    ]
    from platform_policy import platform_enabled
    posts = [post for post in posts if platform_enabled(post["platform"])]
    for post in posts:
        if post["platform"] in v.get("caption_overrides", {}):
            post["text"] = v["caption_overrides"][post["platform"]]
        post["text"] = apply_engagement(v, post["platform"], post["target"], post["text"])
    return posts


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    with open(args.config) as fh:
        v = json.load(fh)

    required = [
        "content_type", "source", "slug", "campaign", "title", "video_url",
        "instagram_cover_url", "youtube_cover_url", "main",
        "ai_generated", "hook", "body", "tags",
        "youtube_description",
    ]
    missing = [key for key in required if key not in v or v[key] in (None, "")]
    if missing:
        print("REFUSING - missing config fields: " + ", ".join(missing))
        return 1
    url_fields = ["video_url", "instagram_cover_url", "youtube_cover_url"]
    bad_urls = [key for key in url_fields if not str(v[key]).startswith("https://")]
    if bad_urls:
        print("REFUSING - non-HTTPS media fields: " + ", ".join(bad_urls))
        return 1

    try:
        assert_organic(
            v,
            texts=[v["title"], v["hook"], v["body"], v.get("close", ""), v["youtube_description"]],
            sources=[v["source"]],
        )
    except AdGuardError as exc:
        print(f"REFUSING - ad_guard: {exc}")
        return 1

    from pathlib import Path
    project_root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(project_root / 'scripts/youtube'))
    from shorts_publish import enabled, ensure_config
    use_native = enabled(project_root)
    planned_posts = post_plan(v)
    if use_native:
        youtube_post = next(p for p in planned_posts if p['platform'] == 'youtube')
        if args.apply:
            prepared = ensure_config(project_root, args.config, {
                'accountId': youtube_post['account'],
                'content': {'platform': 'youtube', 'text': youtube_post['text'], 'mediaUrls': [youtube_post['media']]},
                'target': youtube_post['target'],
            }, youtube_post['when'])
            if prepared.get('status') != 'scheduled':
                print('YouTube Short remains private until processing and cover verification finish. Retry this setup; do not create another upload.')
                return 1
            print(f"  verified native YouTube release {prepared['videoId']} at {prepared['releaseAt']}")
        else:
            print(f"  native YouTube: private upload, cover verification, then release at {youtube_post['when']}")
        planned_posts = [p for p in planned_posts if p['platform'] != 'youtube']

    key = api_key()
    items = fetch_schedules(key)
    marker = f"utm_content={v['slug']}"
    plan, problems = [], 0
    for p in planned_posts:
        same_time = [
            item for item in items
            if account_id(item) == p["account"]
            and (item.get("scheduledAt") or "")[:16] == p["when"][:16]
        ]
        done = [item for item in same_time if schedule_matches(item, marker, p["text"], p["target"])]
        if done:
            print(f"  done   {p['platform']:9} {p['account']} {p['when']}  schedule {done[0]['id']}")
            continue
        if same_time:
            problems += 1
            print(f"  CLASH  {p['platform']:9} {p['account']} {p['when']}  schedule {same_time[0]['id']}")
            continue
        plan.append(p)
        print(f"  create {p['platform']:9} {p['account']} {p['when']}")

    print(f"\nqueue now {len(items)}, to create {len(plan)}, after {len(items) + len(plan)} of {QUEUE_CAP}")
    if problems or len(items) + len(plan) > QUEUE_CAP:
        print("REFUSING: slot clash or over the plan cap")
        return 1
    if not args.apply:
        print("dry run — pass --apply to create")
        return 0

    for p in plan:
        payload = {
            "post": {
                "accountId": p["account"],
                "content": {"platform": p["platform"], "text": p["text"], "mediaUrls": [p["media"]]},
                "target": p["target"],
            },
            "scheduledTime": p["when"],
        }
        result = call("POST", "/posts", key, payload)
        print(f"  created {p['platform']:9} {p['when']} -> {result.get('postSubmissionId', result)}")

    after = fetch_schedules(key)
    failures = 0
    for p in planned_posts:
        matches = [
            item for item in after
            if account_id(item) == p["account"]
            and (item.get("scheduledAt") or "")[:16] == p["when"][:16]
            and schedule_matches(item, marker, p["text"], p["target"])
        ]
        ok = len(matches) == 1
        if ok:
            draft = matches[0]["draft"]
            ok = (draft["content"]["text"] == p["text"]
                  and same_media(draft["content"].get("mediaUrls") or [], p["media"])
                  and draft["target"] == p["target"])
        if ok:
            record_verified_release(matches[0], v, "short")
        failures += 0 if ok else 1
        print(f"  {'OK  ' if ok else 'FAIL'} {p['platform']:9} {p['when']}  {matches[0]['id'] if matches else '—'}")

    print(f"\nverified: queue {len(after)} of {QUEUE_CAP}, {failures} problem(s)")
    if not failures:
        from release_ledger import note_queue
        note_queue(v)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Dan paused TikTok on 2026-12-10 after the account ban. Reopen only on his instruction."""
DISABLED_PLATFORMS = frozenset({"tiktok"})
DISABLED_ACCOUNT_IDS = frozenset({"58181"})

def platform_enabled(platform):
    return platform.lower() not in DISABLED_PLATFORMS

def assert_publish_allowed(payload):
    post = (payload or {}).get("post", payload or {})
    platform = post.get("content", {}).get("platform", post.get("target", {}).get("targetType", ""))
    if not platform_enabled(platform) or str(post.get("accountId", "")) in DISABLED_ACCOUNT_IDS:
        raise SystemExit("TikTok publishing is paused by Dan (2026-12-10); no scheduling or retry permitted.")

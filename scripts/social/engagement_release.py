#!/usr/bin/env python3
"""Verify the rollout's published posts, deliver YouTube comments, and collect test metrics."""

import argparse
import fcntl
import hashlib
import hmac
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "blotato"))
from danrosefit_migration import api_key, call

YOUTUBE = "https://www.googleapis.com/youtube/v3/"
GRAPH = "https://graph.facebook.com/v21.0/"
CHANNEL = "UC236gjadarHAhEhOMYNGJ9g"
OWNED_YOUTUBE = {CHANNEL, "UC2eypixjy8yRTJG88eLugOw"}
PAGE = "1294282227094660"
INSTAGRAM = "17841401601139982"
OWNED_INSTAGRAM = {"danrosefit", "abs.by.ai"}
SCOPE = "https://www.googleapis.com/auth/youtube.force-ssl"
WINDOWS = {"24h": (24, 31), "7d": (168, 180)}


def instant(s):
    # Meta returns compact offsets such as +0000, which Python 3.9 rejects.
    if len(s) >= 5 and s[-5] in "+-" and s[-4:].isdigit():
        s = s[:-2] + ":" + s[-2:]
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def request(url, params=None, token=None, body=None, form=False):
    if params:
        url += "?" + urlencode(params)
    headers = {"Authorization": "Bearer " + token} if token else {}
    if body is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded" if form else "application/json"
        body = (urlencode(body) if form else json.dumps(body)).encode()
    with urlopen(Request(url, headers=headers, data=body), timeout=20) as response:
        return json.load(response)


def secrets():
    values = {}
    for line in (Path.home() / ".absbyai-secrets.env").read_text().splitlines():
        key, separator, value = line.partition("=")
        if separator:
            values[key] = value.strip().strip('"').strip("'")
    return values


def youtube_client(values):
    oauth = request("https://oauth2.googleapis.com/token", body={
        "client_id": values["GOOGLE_CLIENT_ID"], "client_secret": values["GOOGLE_CLIENT_SECRET"],
        "refresh_token": values["YOUTUBE_CAPTIONS_REFRESH_TOKEN"], "grant_type": "refresh_token",
    }, form=True)
    token = oauth["access_token"]

    def youtube(path, params=None, body=None):
        return request(YOUTUBE + path, params, token, body)

    owner = youtube("channels", {"part": "snippet,statistics", "mine": "true"})["items"]
    if [x["id"] for x in owner] != [CHANNEL]:
        raise ValueError("YouTube OAuth channel mismatch")
    return youtube, owner[0]["statistics"], SCOPE in oauth.get("scope", "").split()


def youtube_pages(youtube, resource, params):
    while True:
        page = youtube(resource, dict(params, maxResults=100))
        yield from page.get("items", ())
        if not page.get("nextPageToken"):
            return
        params = dict(params, pageToken=page["nextPageToken"])


def comment_author(comment):
    return comment["snippet"].get("authorChannelId", {}).get("value")


def exact_owner_comment(threads, text):
    matches = [t["snippet"]["topLevelComment"] for t in threads]
    return next((c for c in matches if comment_author(c) == CHANNEL
                 and c["snippet"]["textOriginal"].strip() == text.strip()), None)


def deliver_youtube(youtube, video_id, text, threads, send):
    existing = exact_owner_comment(threads, text)
    if existing or not send:
        return existing
    result = youtube("commentThreads", {"part": "snippet"}, {
        "snippet": {"videoId": video_id, "topLevelComment": {"snippet": {"textOriginal": text}}},
    })
    # A successful write is recorded only after the matching owner thread is read back.
    if not result.get("id"):
        return None
    fresh = youtube_pages(youtube, "commentThreads", {"part": "snippet", "videoId": video_id, "textFormat": "plainText"})
    return exact_owner_comment(fresh, text)


def youtube_snapshot(youtube, threads, views, prompt_id):
    counts = {"viewer_top_level": 0, "viewer_replies_under_prompt": 0,
              "other_viewer_replies": 0, "owner_messages": 0, "unclassified_messages": 0}
    participants = set()

    def count(c, metric):
        author = comment_author(c)
        if author in OWNED_YOUTUBE:
            counts["owner_messages"] += 1
        elif author:
            counts[metric] += 1
            participants.add(author)
        else:
            counts["unclassified_messages"] += 1

    for thread in threads:
        top = thread["snippet"]["topLevelComment"]
        count(top, "viewer_top_level")
        if thread["snippet"]["totalReplyCount"]:
            for reply in youtube_pages(youtube, "comments", {"part": "snippet", "parentId": top["id"], "textFormat": "plainText"}):
                count(reply, "viewer_replies_under_prompt" if top["id"] == prompt_id else "other_viewer_replies")
    messages = counts["viewer_top_level"] + counts["viewer_replies_under_prompt"] + counts["other_viewer_replies"]
    return dict(counts, unique_viewer_commenters=len(participants), views=views,
                viewer_comments_per_1000_views=1000 * messages / views if views else None)


def youtube_post(youtube, observed, planned, snapshots, should_send):
    post_url = observed["state"]["postUrl"]
    url = urlparse(post_url)
    video_id = parse_qs(url.query).get("v", [None])[0] or url.path.rstrip("/").rsplit("/", 1)[-1]
    items = youtube("videos", {"part": "snippet,status,statistics", "id": video_id})["items"]
    if len(items) != 1:
        raise ValueError("YouTube video is not visible yet")
    video = items[0]
    snippet = video["snippet"]
    if (video["status"]["privacyStatus"] != "public" or snippet["channelId"] != CHANNEL
            or snippet["title"] != planned["title"] or planned["prompt"] not in snippet["description"].splitlines()):
        raise ValueError("YouTube publication does not match the planned public video")
    threads = list(youtube_pages(youtube, "commentThreads", {"part": "snippet", "videoId": video_id, "textFormat": "plainText"}))
    try:
        comment = deliver_youtube(youtube, video_id, planned["prompt"], threads, should_send)
    except HTTPError as exc:
        # Preserve verified publication and collect metrics even when a comment write fails.
        if not should_send:
            raise
        comment = None
        snapshots["last_comment_error"] = f"HTTP {exc.code}"
    snapshots.update(platform_post_id=video_id, published_at=snippet["publishedAt"])
    if comment:
        snapshots.update(comment_id=comment["id"], commented_at=comment["snippet"]["publishedAt"])
    ledger = Path(__file__).resolve().parents[1] / "youtube/pinned_comments.json"
    if ledger.is_file():
        recorded = json.loads(ledger.read_text()).get(video_id, {})
        if recorded.get("comment") == planned["prompt"] and recorded.get("pinned"):
            snapshots["pin_verified_date"] = recorded["pinned"]
    return youtube_snapshot(youtube, threads, int(video["statistics"]["viewCount"]), snapshots.get("comment_id"))


def matches_publication(planned, candidate):
    actual = candidate.get("state", {})
    return (actual.get("type") == "published" and bool(actual.get("postUrl"))
            and str(candidate["account"]["id"]) == planned["account"]
            and candidate["platform"] == planned["platform"]
            and abs(instant(candidate["postTime"]) - instant(planned["scheduled_at"])) < timedelta(hours=12)
            and candidate["text"].strip() == planned["desired"]["content"]["text"].strip())


def recent_published(key):
    cursor = None
    cutoff = datetime.now(timezone.utc) - timedelta(days=9)
    while True:
        query = {"limit": 50, "status": "published"}
        if cursor:
            query["cursor"] = cursor
        result = call("GET", "/posts?" + urlencode(query), key, retries=1)
        rows = result.get("items", [])
        yield from rows
        cursor = result.get("cursor")
        if not cursor or any(instant(r["postTime"]) < cutoff for r in rows if r.get("postTime")):
            return


def facebook_reels(token):
    reels = request(GRAPH + PAGE + "/video_reels",
                    {"fields": "id,created_time,permalink_url,description,views", "limit": 100}, token)
    return reels.get("data", [])


def facebook_snapshot(native, planned, observed, token, entry):
    # A reel URL may be a short URL, so require exact caption + close creation time as an alternate.
    hits = [r for r in native if r.get("permalink_url") == observed["state"]["postUrl"]
            or (r.get("description", "").strip() == planned["desired"]["content"]["text"].strip()
                and abs(instant(r["created_time"]) - instant(observed["postTime"])) < timedelta(hours=2))]
    if len(hits) != 1:
        return {}
    reel = hits[0]
    entry.update(platform_post_id=reel["id"], published_at=reel["created_time"])
    try:
        threads = request(GRAPH + reel["id"] + "/comments",
                          {"fields": "id,from,message,created_time", "limit": 100}, token)
    except HTTPError:
        return {"views": reel.get("views")}
    comment = next((c for c in threads.get("data", []) if c.get("from", {}).get("id") == PAGE
                    and c.get("message") == planned["prompt"]), None)
    if comment:
        entry.update(comment_id=comment["id"], commented_at=comment["created_time"])
    return {"views": reel.get("views")}


def instagram_client(values):
    token = values["META_ADS_TOKEN"]
    proof = hmac.new(values["META_APP_SECRET"].encode(), token.encode(), hashlib.sha256).hexdigest()

    def graph(path, params=None):
        return request(GRAPH + path, {**(params or {}), "appsecret_proof": proof}, token)

    return graph


def graph_pages(graph, path, params):
    while True:
        response = graph(path, params)
        yield from response.get("data", ())
        paging = response.get("paging", {})
        after = paging.get("cursors", {}).get("after")
        if not paging.get("next") or not after:
            return
        params = {**params, "after": after}


def instagram_snapshot(graph, media, planned, observed, entry, measure):
    def shortcode(url):
        return urlparse(url).path.strip("/").split("/")[-1]

    hits = [r for r in media if shortcode(r["permalink"]) == shortcode(observed["state"]["postUrl"])]
    if len(hits) != 1 or planned["prompt"] not in hits[0].get("caption", "").splitlines():
        return {}
    post = hits[0]
    vid = post["id"]
    entry.update(platform_post_id=vid, published_at=post["timestamp"], publication_source="Instagram Graph")
    fields = {"fields": "id,text,username,from,timestamp", "limit": 50}
    threads = list(graph_pages(graph, vid + "/comments", fields))
    counts = {"viewer_top_level": 0, "viewer_replies_under_prompt": 0,
              "other_viewer_replies": 0, "owner_messages": 0, "unclassified_messages": 0}
    viewers = set()

    def authored_by_owner(c):
        author = c.get("from", {})
        return author.get("id") == INSTAGRAM or (c.get("username") or author.get("username", "")).lower() in OWNED_INSTAGRAM

    comment = next((c for c in threads if authored_by_owner(c) and c.get("text") == planned["prompt"]), None)
    if comment:
        entry.update(comment_id=comment["id"], commented_at=comment["timestamp"])
    if not measure:
        return {}

    def count(c, category):
        author = c.get("username") or c.get("from", {}).get("username")
        if authored_by_owner(c):
            counts["owner_messages"] += 1
        elif author:
            counts[category] += 1
            viewers.add(author.lower())
        else:
            counts["unclassified_messages"] += 1

    for top in threads:
        count(top, "viewer_top_level")
        for reply in graph_pages(graph, top["id"] + "/replies", fields):
            count(reply, "viewer_replies_under_prompt" if comment and comment["id"] == top["id"] else "other_viewer_replies")
    result = graph(vid + "/insights", {"metric": "views,reach,saved,shares"})
    names = {"views": "views", "reach": "reach", "saved": "saves", "shares": "shares"}
    metrics = {names[m["name"]]: m["values"][0].get("value")
               for m in result.get("data", ()) if m.get("values") and m["name"] in names}
    metrics.update(counts, unique_viewer_commenters=len(viewers))
    if counts["unclassified_messages"]:
        metrics["viewer_count_status"] = "partial; Graph omitted author identity on some comments"
    elif metrics.get("views"):
        messages = counts["viewer_top_level"] + counts["viewer_replies_under_prompt"] + counts["other_viewer_replies"]
        metrics["viewer_comments_per_1000_views"] = 1000 * messages / metrics["views"]
    return metrics


def save(path, data):
    work = path.with_suffix(".tmp")
    work.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    work.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--apply", action="store_true", help="Deliver only exact, verified YouTube release comments")
    args = parser.parse_args()
    directory = args.manifest.parent
    with (directory / "release-evidence.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        run(args, directory)


def run(args, directory):
    path = directory / "release-evidence.json"
    evidence = json.loads(path.read_text()) if path.exists() else {"posts": {}, "account_baseline": {}}
    manifest = json.loads(args.manifest.read_text())
    now = datetime.now(timezone.utc)
    plans = {p["id"]: p for p in manifest["posts"]}
    for enrollment in (directory / "enrolled").glob("*.json"):
        row = json.loads(enrollment.read_text())
        plans.setdefault(row["id"], row)
    due = [p for p in plans.values() if timedelta(0) <= now - instant(p["scheduled_at"]) <= timedelta(days=8)]
    values = secrets()
    fb_token = values.get("FACEBOOK_PAGE_ACCESS_TOKEN")
    youtube, can_send, reels = None, False, []
    instagram, ig_media = None, []
    errors = {}
    try:
        youtube, statistics, can_send = youtube_client(values)
        evidence["account_baseline"].setdefault("youtube", {"observed_at": now.isoformat(), **statistics})
    except (OSError, KeyError, ValueError) as exc:
        errors["youtube"] = type(exc).__name__
    if fb_token:
        try:
            page = request(GRAPH + PAGE, {"fields": "id,followers_count"}, fb_token)
            if page.get("id") == PAGE:
                evidence["account_baseline"].setdefault("facebook", {"observed_at": now.isoformat(), **page})
                reels = facebook_reels(fb_token)
        except (OSError, KeyError, ValueError) as exc:
            errors["facebook"] = type(exc).__name__
    try:
        instagram = instagram_client(values)
        profile = instagram(INSTAGRAM, {"fields": "id,username,followers_count,media_count"})
        if profile.get("username") != "danrosefit":
            raise ValueError("Instagram account mismatch")
        evidence["account_baseline"].setdefault("instagram", {"observed_at": now.isoformat(), **profile})
        if evidence["account_baseline"]["instagram"].get("followers_count") is None:
            evidence["account_baseline"]["instagram"] = {"observed_at": now.isoformat(), **profile}
        if any(p["platform"] == "instagram" for p in due):
            ig_media = instagram(INSTAGRAM + "/media",
                                 {"fields": "id,caption,permalink,timestamp", "limit": 75})["data"]
    except (OSError, KeyError, ValueError) as exc:
        errors["instagram"] = type(exc).__name__
    evidence["account_baseline"].setdefault("tiktok", {"status": "native baseline unavailable to worker"})
    published = list(recent_published(api_key()))
    for planned in due:
        match = [r for r in published if matches_publication(planned, r)]
        if len(match) != 1:
            continue
        observed = match[0]
        entry = evidence["posts"].setdefault(planned["id"], {"snapshots": {}})
        entry.update(blotato_post_id=observed["id"], url=observed["state"]["postUrl"],
                     blotato_reported_at=observed["postTime"])
        age = (now - instant(entry.get("published_at", observed["postTime"]))).total_seconds() / 3600
        attempt = planned["platform"] == "youtube" and 0 <= age < 18 and not entry.get("comment_id")
        if entry.get("comment_attempts", 0) >= 4:
            attempt = False
        if entry.get("last_comment_attempt_at") and now - instant(entry["last_comment_attempt_at"]) < timedelta(minutes=25):
            attempt = False
        windows_due = [k for k, (lo, hi) in WINDOWS.items() if lo <= age < hi and k not in entry["snapshots"]]
        if entry.get("published_at") and not windows_due and not attempt:
            if planned["platform"] not in {"facebook", "instagram"} or entry.get("comment_id") or age >= 24:
                continue
        metrics = {}
        try:
            if planned["platform"] == "youtube" and youtube:
                send = args.apply and can_send and attempt
                if send:
                    entry.update(comment_attempts=entry.get("comment_attempts", 0) + 1, last_comment_attempt_at=now.isoformat())
                    save(path, evidence)
                metrics = youtube_post(youtube, observed, planned, entry, send)
            elif planned["platform"] == "instagram" and instagram and ig_media:
                metrics = instagram_snapshot(instagram, ig_media, planned, observed, entry, bool(windows_due))
            elif planned["platform"] == "facebook" and reels:
                metrics = facebook_snapshot(reels, planned, observed, fb_token, entry)
        except (OSError, KeyError, ValueError) as exc:
            entry["last_error"] = type(exc).__name__
            continue
        if planned["platform"] == "tiktok":
            entry.setdefault("platform_post_id", urlparse(entry["url"]).path.rstrip("/").rsplit("/", 1)[-1])
            entry.setdefault("publication_status", "reported by Blotato; confirm public visibility in TikTok Studio")
        for window in windows_due:
            entry["snapshots"][window] = {
                **dict(views=None, reach=None, viewer_top_level=None, viewer_replies_under_prompt=None,
                       other_viewer_replies=None, unique_viewer_commenters=None, owner_messages=None,
                       post_attributed_followers=None, shares=None, saves=None, clicks=None, conversions=None,
                       traffic="paid and organic not separated", measured_at=now.isoformat()),
                **metrics,
            }
        if entry.get("commented_at") and entry.get("published_at"):
            entry["comment_delay_seconds"] = (instant(entry["commented_at"]) - instant(entry["published_at"])).total_seconds()
    evidence["last_checked_at"] = now.isoformat()
    evidence["youtube_comment_scope_verified"] = can_send
    evidence["access_errors"] = errors
    save(path, evidence)
    print(f"{len(due)} scheduled posts due, {len(evidence['posts'])} published matches recorded")


if __name__ == "__main__":
    main()

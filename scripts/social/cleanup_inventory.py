#!/usr/bin/env python3
"""Read exact engagement and publication times for the @danrosefit cleanup."""

import argparse
import json
from datetime import datetime, timedelta, timezone
from itertools import islice
from urllib.parse import urlparse

from engagement_release import (
    CHANNEL, INSTAGRAM, graph_pages, instant, instagram_client, secrets, youtube_client,
)


def instagram(values, cutoff):
    graph = instagram_client(values)
    profile = graph(INSTAGRAM, {"fields": "id,username"})
    if profile != {"id": INSTAGRAM, "username": "danrosefit"}:
        raise ValueError("Instagram account mismatch")
    media = list(graph_pages(graph, f"{INSTAGRAM}/media", {
        "fields": (
            "id,permalink,timestamp,like_count,comments_count,media_product_type,"
            "thumbnail_url,media_url,children{media_url}"
        ),
        "limit": 50,
    }))
    old = [post for post in media if instant(post["timestamp"]) <= cutoff]
    known = [post for post in old if {"like_count", "comments_count"} <= post.keys()]
    candidates = []
    for post in known:
        if max(post["like_count"], post["comments_count"]) >= 3:
            continue
        children = post.get("children", {}).get("data", [])
        first_image = next((child["media_url"] for child in children if child.get("media_url")), "")
        thumbnail = post.get("thumbnail_url") or first_image or post.get("media_url", "")
        candidate = {key: post[key] for key in (
            "id", "permalink", "timestamp", "media_product_type", "like_count", "comments_count",
        )}
        candidate["thumbnail_filename"] = urlparse(thumbnail).path.rsplit("/", 1)[-1]
        candidates.append(candidate)
    return {
        "scanned": len(media), "eligible_by_age": len(old),
        "missing_counts": [post["permalink"] for post in old if post not in known],
        "candidates": candidates,
    }


def youtube(values, cutoff):
    api, _, _ = youtube_client(values)
    channel, = api("channels", {"part": "contentDetails", "mine": "true"})["items"]
    if channel["id"] != CHANNEL:
        raise ValueError("YouTube channel mismatch")
    uploads = channel["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = {}
    for size in (50, 47):
        params = {"part": "contentDetails", "playlistId": uploads, "maxResults": size}
        while True:
            page = api("playlistItems", params)
            ids.update(dict.fromkeys(row["contentDetails"]["videoId"] for row in page["items"]))
            if "nextPageToken" not in page:
                break
            params["pageToken"] = page["nextPageToken"]

    public = []
    pending = iter(ids)
    while group := list(islice(pending, 50)):
        result = api("videos", {"part": "snippet,status,statistics,contentDetails", "id": ",".join(group)})
        public.extend(video for video in result["items"] if video["status"]["privacyStatus"] == "public")
    old = [video for video in public if instant(video["snippet"]["publishedAt"]) <= cutoff]
    return {
        "public_scanned": len(public), "eligible_by_age": len(old),
        "missing_counts": [video["id"] for video in old if "viewCount" not in video["statistics"]],
        "candidates_to_check_in_studio_shorts": [
            {"id": video["id"], "published_at": video["snippet"]["publishedAt"],
             "title": video["snippet"]["title"], "views": int(video["statistics"]["viewCount"]),
             "duration": video["contentDetails"]["duration"]}
            for video in old if "viewCount" in video["statistics"] and int(video["statistics"]["viewCount"]) < 300
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=("instagram", "youtube"))
    args = parser.parse_args()
    cutoff = datetime.now(timezone.utc) - timedelta(hours=72)
    inventory = {"instagram": instagram, "youtube": youtube}[args.platform](secrets(), cutoff)
    print(json.dumps({"cutoff": cutoff.isoformat(), **inventory}, indent=2))


if __name__ == "__main__":
    main()

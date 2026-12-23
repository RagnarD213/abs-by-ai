"""Post-specific organic engagement copy shared by the queue helpers."""
import re

DM_PROMISE = re.compile(
    r"""(?im)^\s*comment\s+["'“‘]?(?:ABS|FOOD|TRAIN|TRACK|SLEEP|COACH)\b[^\n]*?"""
    r"(?:\b(?:send|dm)\b|\bfor (?:the|a|your) (?:\w+ ){0,3}(?:link|preview)\b)[^\n]*$"
)


def remove_dm_promise(text):
    return DM_PROMISE.sub("", text).strip()


def treatment(text, platform):
    if not isinstance(text, str) or not 0 < len(text) < 180 or re.search(r"[–—]|https?://|#", text):
        raise ValueError("Engagement copy must be a short, plain question or follow benefit")
    if text.endswith("?") and not text.startswith(("Follow ", "Subscribe ")):
        return "question", text
    if text.startswith("Follow for ") and text.endswith("."):
        return "follow", ("Subscribe" + text[6:] if platform == "youtube" else text)
    raise ValueError(f"Invalid engagement prompt: {text}")


def remove_competing_request(text):
    """Replace earlier audience asks while keeping instructions, links, and hashtags."""
    result = []
    for index, line in enumerate(text.splitlines()):
        if index == 0 or line.lstrip().startswith(("#", "http")):
            result.append(line)
            continue
        kept = []
        for sentence in re.split(r"(?<=[.!?]) +", line):
            if re.match(r"(?i)^(?:so )?subscribe\b", sentence):
                link = re.search(r"(?i)\bgo to (?:https?://)?sixpackabs\.com\b.*", sentence)
                if link:
                    kept.append(link[0][0].upper() + link[0][1:])
                else:
                    kept.extend(re.findall(r"https?://\S+", sentence))
                continue
            if re.match(r"(?i)^(?:comment (?:below|and let me know)|leave a comment|let me know in the comments)\b", sentence):
                if not re.search(r"(?i)https?://|\b\w+\.com\b", sentence):
                    continue
            sentence = re.sub(r"(?i),? and subscribe(?=[.!?]$)", "", sentence)
            sentence = re.sub(r"(?i), then comment (?:and |to )?let me know[^.!?]*[.!?]?$", ".", sentence)
            kept.append(sentence)
        if kept:
            result.append(" ".join(kept))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(result)).strip()


def caption(text, prompt):
    text = remove_dm_promise(text)
    if not prompt or prompt in text.splitlines():
        return text
    text = remove_competing_request(text)
    lines = text.splitlines()
    split = len(lines)
    while split and (not lines[split - 1].strip() or lines[split - 1].startswith("#")):
        split -= 1
    return "\n\n".join(filter(None, ("\n".join(lines[:split]), prompt, "\n".join(lines[split:]).strip())))


def apply_engagement(config, platform, target, text):
    """Keep legacy configs readable and give new configs a single platform-aware prompt."""
    text = remove_dm_promise(text)
    if config.get("engagement_prompt"):
        _, prompt = treatment(config["engagement_prompt"], platform)
        if platform in {"instagram", "facebook"}:
            target["firstComment"] = prompt
        return caption(text, prompt)
    if platform == "instagram" and "firstComment" in target:
        existing = remove_dm_promise(target["firstComment"])
        if existing:
            target["firstComment"] = existing
        else:
            del target["firstComment"]
    return text


def schedule_matches(item, marker, text, target):
    draft = item.get("draft", {})
    content = draft.get("content", {})
    if marker in content.get("text", "") or marker in draft.get("target", {}).get("firstComment", ""):
        return True
    return content.get("text") == text and draft.get("target") == target


def record_verified_release(item, config, format_name):
    """Enroll a newly queued, read-back-verified schedule in the current test."""
    import json
    import tempfile
    from pathlib import Path

    directory = Path(__file__).resolve().parents[2] / "output/social-engagement-20261117"
    if not config.get("engagement_prompt") or not (directory / "manifest.json").is_file():
        return
    draft = item["draft"]
    platform = draft["content"]["platform"]
    approach, prompt = treatment(config["engagement_prompt"], platform)
    if prompt not in draft["content"]["text"].splitlines():
        return
    directory = directory / "enrolled"
    directory.mkdir(exist_ok=True)
    schedule_id = str(item["id"])
    row = {
        "id": schedule_id, "platform": platform, "account": str(draft["accountId"]),
        "scheduled_at": item["scheduledAt"], "title": config["title"],
        "topic": config.get("engagement_topic"), "format": format_name,
        "treatment": approach, "prompt": prompt, "desired": draft,
        "caption_only": not bool(config.get("engagement_spoken")),
        "placement": {"youtube": "description and requested pin",
                      "instagram": "caption and scheduled first comment",
                      "facebook": "caption and scheduled first comment"}.get(platform, "caption"),
    }
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=directory, delete=False) as work:
        json.dump(row, work, ensure_ascii=False, indent=2)
    Path(work.name).replace(directory / (schedule_id + ".json"))

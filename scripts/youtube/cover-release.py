#!/usr/bin/env python3
"""Repair published Shorts covers after processing; never uploads or republishes video.

Run --apply under the M6 installer every 120 seconds. Require the owner channel, title and
tracking slug or an exact scheduled Short description and release window. A successful
thumbnail write is not success until shortsAspectRatio serves the approved pixels.
State, source images and readbacks stay outside git under ~/.absbyai/youtube-covers.
"""
import argparse
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
import io
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from PIL import Image, ImageChops, ImageOps, ImageStat

CHANNEL = 'UC236gjadarHAhEhOMYNGJ9g'
API = 'https://www.googleapis.com/youtube/v3/'


def stamp():
    return datetime.now(timezone.utc).isoformat()


def atomic_json(path, value):
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(value, indent=2) + '\n')
    temp.replace(path)


def read_url(url, limit=2_000_000):
    with urlopen(Request(url, headers={'Cache-Control': 'no-cache'}), timeout=25) as r:
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError('Cover exceeds size limit')
    return data


def image(data):
    with Image.open(io.BytesIO(data)) as im:
        im.load()
        return ImageOps.exif_transpose(im).convert('RGB')


def pixel_error(expected, actual):
    """Compare portrait artwork after YouTube's documented center crop/recompression."""
    source, served = image(expected), image(actual)
    if abs(served.width / served.height - 9 / 16) > 0.03:
        return float('inf')
    source = ImageOps.fit(source, (90, 160), method=Image.Resampling.LANCZOS)
    served = served.resize((90, 160), Image.Resampling.LANCZOS)
    return sum(ImageStat.Stat(ImageChops.difference(source, served)).mean) / 3


def scheduled_short(config, snippet):
    """Match an approved link-free Short only around its verified release."""
    if not (config.get('verified_short_schedules', {}).get('youtube')
            and config.get('approved_by') == 'Dan'
            and config.get('content_type') == 'organic'
            and config.get('youtube_description')
            and snippet.get('description') == config['youtube_description']):
        return False
    try:
        planned = datetime.fromisoformat(config['main'].replace('Z', '+00:00'))
        actual = datetime.fromisoformat(snippet['publishedAt'].replace('Z', '+00:00'))
        return abs(actual - planned) <= timedelta(minutes=30)
    except (KeyError, ValueError, TypeError, AttributeError):
        return False


def matches(config, video):
    snippet = video.get('snippet', {})
    slugs = re.findall(r'[?&]utm_content=([^&\s]+)', snippet.get('description', ''))
    return (snippet.get('channelId') == CHANNEL and snippet.get('title') == config.get('title')
            and (config.get('slug') in slugs or scheduled_short(config, snippet)))


def eligible(video):
    return (video.get('processingDetails', {}).get('processingStatus') == 'succeeded'
            and (video.get('status', {}).get('privacyStatus') == 'public'
                 or bool(video.get('status', {}).get('publishAt'))))


class YouTube:
    def __init__(self, refresh_key='YOUTUBE_REFRESH_TOKEN'):
        settings = {}
        for line in (Path.home() / '.absbyai-secrets.env').read_text().splitlines():
            key, sep, value = line.partition('=')
            if sep:
                settings[key] = value.strip().strip('\"\'')
        body = urlencode({'client_id': settings['GOOGLE_CLIENT_ID'],
                          'client_secret': settings['GOOGLE_CLIENT_SECRET'],
                          'refresh_token': settings[refresh_key],
                          'grant_type': 'refresh_token'}).encode()
        with urlopen(Request('https://oauth2.googleapis.com/token', data=body), timeout=25) as r:
            self.token = json.load(r)['access_token']
        owners = self.get('channels', part='id,contentDetails', mine='true')['items']
        if len(owners) != 1 or owners[0]['id'] != CHANNEL:
            raise ValueError('YouTube channel identity mismatch')
        self.uploads = owners[0]['contentDetails']['relatedPlaylists']['uploads']

    def get(self, resource, **params):
        req = Request(API + resource + '?' + urlencode(params),
                      headers={'Authorization': 'Bearer ' + self.token})
        with urlopen(req, timeout=25) as r:
            return json.load(r)

    def recent(self):
        page = self.get('playlistItems', part='contentDetails', playlistId=self.uploads, maxResults=50)
        ids = [i['contentDetails']['videoId'] for i in page['items']]
        if not ids:
            return []
        return self.get('videos', part='snippet,status,contentDetails,processingDetails', id=','.join(ids))['items']

    def set_cover(self, video_id, data):
        mime = 'image/png' if data.startswith(b'\x89PNG') else 'image/jpeg'
        req = Request('https://www.googleapis.com/upload/youtube/v3/thumbnails/set?' +
                      urlencode({'videoId': video_id, 'uploadType': 'media'}), data=data,
                      headers={'Authorization': 'Bearer ' + self.token, 'Content-Type': mime})
        with urlopen(req, timeout=30) as r:
            return json.load(r)


def load_configs(root):
    result = []
    for file in (root / 'scripts/blotato/configs').glob('*.json'):
        try:
            config = json.loads(file.read_text())
        except (ValueError, OSError):
            continue
        # This is the cover field already used by approved setups, not new artwork.
        if config.get('content_type') == 'organic' and config.get('youtube_cover_url') and config.get('slug'):
            result.append((file, config))
    return result


def run(root, directory, apply=False):
    configs = load_configs(root)
    client = YouTube()
    videos = client.recent()
    state_file = directory / 'state.json'
    state = json.loads(state_file.read_text()) if state_file.exists() else {'videos': {}}
    report = {'checkedAt': stamp(), 'apply': apply, 'checked': [], 'issues': []}
    cutoff = datetime.now(timezone.utc) - timedelta(days=14)
    for video in videos:
        if datetime.fromisoformat(video['snippet']['publishedAt'].replace('Z', '+00:00')) < cutoff:
            continue
        hits = [(f, c) for f, c in configs if matches(c, video)]
        if not hits:
            continue
        row = {'id': video['id'], 'title': video['snippet']['title']}
        report['checked'].append(row)
        try:
            if len(hits) != 1:
                raise ValueError('Ambiguous publishing config; no cover changed')
            file, config = hits[0]
            # Long-form covers use a different aspect ratio and are left to their workflow.
            if ('utm_medium=short' not in video['snippet'].get('description', '')
                    and not scheduled_short(config, video['snippet'])):
                row['status'] = 'not_a_short'
                continue
            if not eligible(video):
                row['status'] = 'waiting_for_processing_or_release'
                continue
            cover_url = config['youtube_cover_url']
            cache_key = hashlib.sha256(cover_url.encode()).hexdigest()
            cached = directory / (cache_key + '.image')
            if not cached.exists():
                data = read_url(cover_url)
                im = image(data)
                if abs(im.width / im.height - 9 / 16) > .03:
                    raise ValueError('Approved Shorts artwork is not portrait 9:16')
                cached.write_bytes(data)
            expected = cached.read_bytes()
            digest = hashlib.sha256(expected).hexdigest()
            old = state['videos'].get(video['id'], {})
            thumb = video['snippet']['thumbnails'].get('shortsAspectRatio', {})
            # Recheck verified covers daily; new/missing/changed covers are checked each run.
            if (old.get('status') == 'verified' and old.get('sourceSHA256') == digest
                    and thumb.get('url') == old.get('thumbnailUrl')
                    and datetime.fromisoformat(old['verifiedAt']) > datetime.now(timezone.utc) - timedelta(hours=24)):
                row['status'] = 'verified_cached'
                continue
            actual = read_url(thumb['url'] + ('&' if '?' in thumb['url'] else '?') + 'cover_check=' + str(int(datetime.now().timestamp()))) if thumb.get('url') else None
            error = pixel_error(expected, actual) if actual else float('inf')
            row['status'] = 'verified' if error < 8 else 'missing_or_wrong_cover'
            # Do not repeatedly write while waiting for CDN propagation.
            recently_set = (old.get('setAt') and old.get('sourceSHA256') == digest and
                            datetime.fromisoformat(old['setAt']) > datetime.now(timezone.utc) - timedelta(minutes=10))
            if error >= 8 and apply and not recently_set:
                client.set_cover(video['id'], expected)
                old = {'setAt': stamp(), 'sourceSHA256': digest}
                state['videos'][video['id']] = old
                atomic_json(state_file, state)
                row['status'] = 'set_waiting_for_readback'
                fresh = client.get('videos', part='snippet', id=video['id'])['items'][0]
                thumb = fresh['snippet']['thumbnails'].get('shortsAspectRatio', {})
                actual = read_url(thumb['url'] + ('&' if '?' in thumb['url'] else '?') + 'cover_check=' + str(int(datetime.now().timestamp()))) if thumb.get('url') else None
                error = pixel_error(expected, actual) if actual else float('inf')
            if error < 8:
                row.update(status='verified', pixelMeanError=round(error, 3), thumbnailUrl=thumb['url'])
                (directory / (video['id'] + '-verified.jpg')).write_bytes(actual)
                state['videos'][video['id']] = dict(old, status='verified', verifiedAt=stamp(),
                                                   sourceSHA256=digest, config=str(file),
                                                   thumbnailUrl=thumb['url'], pixelMeanError=round(error, 3))
            elif recently_set:
                row['status'] = 'waiting_for_readback'
            if row['status'] not in ('verified', 'verified_cached'):
                report['issues'].append(dict(row))
        except Exception as exc:
            row.update(status='error', error=str(exc))
            report['issues'].append(dict(row))
        finally:
            if apply:
                atomic_json(state_file, state)
    report['finishedAt'] = stamp()
    atomic_json(directory / 'last-check.json', report)
    print(json.dumps(report, indent=2))
    return bool(report['issues'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--state-dir', type=Path, default=Path.home() / '.absbyai/youtube-covers')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    args.state_dir.mkdir(parents=True, exist_ok=True)
    with (args.state_dir / 'run.lock').open('w') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        return run(args.root, args.state_dir, args.apply)


if __name__ == '__main__':
    sys.exit(main())

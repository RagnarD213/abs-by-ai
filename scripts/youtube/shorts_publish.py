#!/usr/bin/env python3
"""Private preparation -> verified portrait cover -> native timed public release.

No public upload is performed. A Shorts-only policy exception must be enabled
before this module can write. Original Blotato schedules are removed only after
the replacement is private, processed, and its approved cover is read back.
"""
import argparse
import copy
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

spec = importlib.util.spec_from_file_location('cover_release', Path(__file__).with_name('cover-release.py'))
cover = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cover)
HERE = Path(__file__).resolve().parent
STATE_DIR = Path.home() / '.absbyai/shorts-publish'
POLICY_FILE = HERE / 'shorts-publishing-policy.json'


def instant(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def enabled(root=None):
    file = (Path(root) / 'scripts/youtube' if root else HERE) / POLICY_FILE.name
    return file.is_file() and json.loads(file.read_text()).get('nativeShortsApproved') is True


def require_approval(root):
    if not enabled(root):
        raise ValueError('Shorts-only exception to Blotato-only/native-scheduling rules is not approved')


def same_time(a, b):
    return instant(a) == instant(b)


def public_status(current, when):
    # videos.update resets omitted status fields; explicitly preserve writable ones.
    result = {k: current[k] for k in ('license', 'embeddable', 'publicStatsViewable',
              'selfDeclaredMadeForKids', 'containsSyntheticMedia') if k in current}
    result.update(privacyStatus='private', publishAt=when)
    return result


def assert_private_processed(video, post):
    if (video['snippet']['channelId'] != cover.CHANNEL
            or video['snippet']['title'] != post['target']['title']
            or video['snippet']['description'] != post['content']['text']):
        raise ValueError('YouTube identity/title/description differs from the approved post')
    if video['status']['privacyStatus'] != 'private':
        raise ValueError('Prepublication verification requires the video to remain private')
    if video.get('processingDetails', {}).get('processingStatus') != 'succeeded':
        raise ValueError('Video has not finished processing')


def assert_ready_to_arm(video, post, artwork, served, when):
    assert_private_processed(video, post)
    if instant(when) < datetime.now(timezone.utc) + timedelta(minutes=5):
        raise ValueError('Release is too close or in the past; never publish immediately as fallback')
    if not served or cover.pixel_error(artwork, served) >= 8:
        raise ValueError('Approved portrait cover has not been verified; release stays private')


class YouTube(cover.YouTube):
    def __init__(self):
        super().__init__(refresh_key='YOUTUBE_CAPTIONS_REFRESH_TOKEN')

    def put_status(self, video_id, status):
        body = json.dumps({'id': video_id, 'status': status}).encode()
        req = Request(cover.API + 'videos?part=status', data=body, method='PUT',
                      headers={'Authorization': 'Bearer ' + self.token, 'Content-Type': 'application/json'})
        with urlopen(req, timeout=30) as response:
            return json.load(response)

    def video(self, video_id):
        rows = self.get('videos', part='snippet,status,processingDetails,contentDetails', id=video_id)['items']
        if len(rows) != 1:
            raise ValueError('Expected private YouTube video is missing')
        return rows[0]

    def upload(self, source, post, entry, save):
        total = source.stat().st_size
        if not entry.get('uploadSession'):
            metadata = {'snippet': {'title': post['target']['title'], 'description': post['content']['text'],
                                   'categoryId': '26'},
                        'status': {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False,
                                   'embeddable': True, 'publicStatsViewable': True,
                                   'containsSyntheticMedia': bool(post['target'].get('containsSyntheticMedia'))}}
            req = Request('https://www.googleapis.com/upload/youtube/v3/videos?' +
                          urlencode({'uploadType': 'resumable', 'part': 'snippet,status',
                                     'notifySubscribers': str(post['target'].get('shouldNotifySubscribers', True)).lower()}),
                          data=json.dumps(metadata).encode(), headers={
                              'Authorization': 'Bearer ' + self.token, 'Content-Type': 'application/json',
                              'X-Upload-Content-Length': str(total), 'X-Upload-Content-Type': 'video/mp4'})
            with urlopen(req, timeout=30) as response:
                entry['uploadSession'] = response.headers['Location']
            save()  # Persist before sending video bytes, so retries resume this same upload.
        session = entry['uploadSession']
        import urllib.error
        def send(data, content_range):
            try:
                with urlopen(Request(session, data=data, method='PUT', headers={
                        'Content-Type': 'video/mp4', 'Content-Range': content_range}), timeout=90) as response:
                    return json.load(response), None
            except urllib.error.HTTPError as exc:
                if exc.code != 308:
                    raise
                kept = exc.headers.get('Range')
                return None, int(kept.split('-')[-1]) + 1 if kept else 0
        completed, offset = send(b'', f'bytes */{total}')
        if completed:
            entry['videoId'] = completed['id']; save(); return
        with source.open('rb') as stream:
            while offset < total:
                stream.seek(offset); data = stream.read(8 * 1024 * 1024)
                completed, kept = send(data, f'bytes {offset}-{offset+len(data)-1}/{total}')
                if completed:
                    entry['videoId'] = completed['id']; entry.pop('uploadSession', None); save(); return
                offset = kept
        raise ValueError('Upload completion uncertain; reuse the saved session, do not start another upload')


def download(url, file):
    if not url.startswith('https://'):
        raise ValueError('Expected an approved HTTPS media URL')
    if file.exists():
        return
    temp = file.with_suffix('.download')
    with urlopen(url, timeout=90) as response, temp.open('wb') as out:
        while True:
            block = response.read(1024 * 1024)
            if not block:
                break
            out.write(block)
    temp.replace(file)


def prepare(root, client, state, slug, post, when, config, original=None, processing_wait=90):
    require_approval(root)
    if 'utm_medium=short' not in post['content']['text'] or post['target']['targetType'] != 'youtube':
        raise ValueError('Only organic YouTube Shorts may use this exception')
    if str(post['accountId']) != '46963':
        raise ValueError('Unexpected YouTube publishing account')
    if instant(when) <= datetime.now(timezone.utc):
        raise ValueError('Refusing a past release')
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    state_file = STATE_DIR / 'state.json'
    def save():
        cover.atomic_json(state_file, state)
        state_file.chmod(0o600)
    digest = hashlib.sha256(json.dumps({'post':post, 'when':when}, sort_keys=True).encode()).hexdigest()
    old = state['shorts'].get(slug)
    if old and old['planSHA256'] != digest:
        raise ValueError('Approved post or release time changed; reconcile existing video before updating')
    entry = state['shorts'].setdefault(slug, {'planSHA256': digest, 'post':post, 'releaseAt':when,
                                                   'config':str(config), 'status':'preparing', 'original':original})
    save()
    if not entry.get('videoId'):
        candidates = [v for v in client.recent() if v['snippet']['title'] == post['target']['title']
                      and v['snippet']['description'] == post['content']['text']]
        if len(candidates) > 1:
            raise ValueError('Multiple matching uploads; no duplicate will be created')
        if candidates:
            if candidates[0]['status']['privacyStatus'] != 'private':
                raise ValueError('Matching upload is already public/unlisted; no replacement created')
            entry['videoId'] = candidates[0]['id']; save()
        else:
            source = STATE_DIR / (slug + '.mp4')
            download(post['content']['mediaUrls'][0], source)
            entry['sourceSHA256'] = hashlib.file_digest(source.open('rb'), 'sha256').hexdigest() if hasattr(hashlib,'file_digest') else hash_file(source)
            save(); client.upload(source, post, entry, save)
    video_id = entry['videoId']
    video = client.video(video_id)
    if entry.get('status') == 'scheduled':
        if video['status'].get('privacyStatus') != 'private' or not same_time(video['status'].get('publishAt','1970-01-01T00:00:00Z'),when):
            raise ValueError('Native scheduled release differs from its verified receipt')
        return entry
    deadline = time.monotonic() + processing_wait
    while video.get('processingDetails',{}).get('processingStatus') != 'succeeded':
        if video.get('processingDetails',{}).get('processingStatus') in ('failed','terminated'):
            raise ValueError('YouTube video processing failed; release remains private')
        if time.monotonic() >= deadline:
            entry['status']='processing';save();return entry
        time.sleep(10);video=client.video(video_id)
    assert_private_processed(video,post)
    artwork = cover.read_url(post['target']['thumbnailUrl'])
    if abs(cover.image(artwork).width / cover.image(artwork).height - 9/16) > .03:
        raise ValueError('Approved Shorts cover must be portrait 9:16')
    entry['coverSHA256'] = hashlib.sha256(artwork).hexdigest();save()
    def readback(v):
        thumbnail=v['snippet']['thumbnails'].get('shortsAspectRatio',{}).get('url')
        return cover.read_url(thumbnail + ('&' if '?' in thumbnail else '?') + 'verified=' + str(int(time.time()))) if thumbnail else None
    served=readback(video)
    if not served or cover.pixel_error(artwork,served)>=8:
        client.set_cover(video_id,artwork)
        deadline=time.monotonic()+90
        while time.monotonic()<deadline:
            video=client.video(video_id);served=readback(video)
            if served and cover.pixel_error(artwork,served)<8:break
            time.sleep(5)
    assert_ready_to_arm(video,post,artwork,served,when)
    (STATE_DIR/(video_id+'-cover-verified.jpg')).write_bytes(served)
    entry.update(status='cover_verified',coverVerifiedAt=cover.stamp(),pixelMeanError=cover.pixel_error(artwork,served));save()
    # Only now may the old scheduled upload be removed. Preserve its exact payload.
    if entry.get('original'):
        sys.path.insert(0,str(Path(root)/'scripts/blotato'))
        from danrosefit_migration import api_key,call,fetch_schedules
        key=api_key();rows=fetch_schedules(key)
        found=[r for r in rows if str(r['id'])==str(entry['original']['id'])]
        if found:
            actual=found[0]
            if actual['draft']!=entry['original']['draft'] or not same_time(actual['scheduledAt'],when):
                raise ValueError('Original live schedule changed; hold migration for reconciliation')
            call('DELETE','/schedules/'+str(actual['id']),key)
        if any(str(r['id'])==str(entry['original']['id']) for r in fetch_schedules(key)):
            raise ValueError('Old upload schedule still exists; replacement stays private')
        entry['originalScheduleRemovedAt']=cover.stamp();save()
    # Immediately recheck private identity + cover, then arm native publication.
    video=client.video(video_id);served=readback(video)
    assert_ready_to_arm(video,post,artwork,served,when)
    client.put_status(video_id,public_status(video['status'],when))
    try:
        fresh=client.video(video_id)
        if fresh['status']['privacyStatus']!='private' or not same_time(fresh['status'].get('publishAt','1970-01-01T00:00:00Z'),when):
            raise ValueError('Native publication time was not saved; replacement is not verified')
        assert_ready_to_arm(fresh,post,artwork,readback(fresh),when)
    except Exception:
        # A failed final check revokes the timer, rather than leaving an armed failure.
        held=public_status(video['status'],when);held.pop('publishAt')
        client.put_status(video_id,held)
        raise
    entry.update(status='scheduled',scheduledVerifiedAt=cover.stamp());save()
    return entry


def hash_file(file):
    digest=hashlib.sha256()
    with file.open('rb') as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):digest.update(chunk)
    return digest.hexdigest()


def load_state():
    file=STATE_DIR/'state.json'
    return json.loads(file.read_text()) if file.exists() else {'shorts':{}}


def ensure_config(root, config_path, post, when):
    require_approval(root)
    STATE_DIR.mkdir(parents=True,exist_ok=True)
    with (STATE_DIR/'run.lock').open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        config=json.loads(Path(config_path).read_text())
        sys.path.insert(0,str(Path(root)/'scripts/blotato'))
        from danrosefit_migration import api_key,fetch_schedules
        existing=[r for r in fetch_schedules(api_key()) if r['draft'].get('content',{}).get('platform')=='youtube'
                  and r['draft'].get('target',{}).get('title')==post['target']['title']
                  and same_time(r['scheduledAt'],when)]
        if len(existing)>1:raise ValueError('Multiple old YouTube schedules; hold for reconciliation')
        original=existing[0] if existing else None
        if original and original['draft']['content']['text']!=post['content']['text']:
            raise ValueError('Live scheduled description differs; preserve it through migration first')
        return prepare(root,YouTube(),load_state(),config['slug'],post,when,config_path,original,processing_wait=600)


def native_schedules(root):
    if not enabled(root):return []
    entries=[x for x in load_state()['shorts'].values() if x.get('status')=='scheduled' and instant(x['releaseAt'])>datetime.now(timezone.utc)]
    if not entries:return []
    client=YouTube();rows=[]
    for entry in entries:
        video=client.video(entry['videoId'])
        if video['status']['privacyStatus']=='private' and same_time(video['status'].get('publishAt','1970-01-01T00:00:00Z'),entry['releaseAt']):
            rows.append({'id':'native:'+video['id'],'scheduledAt':entry['releaseAt'], 'draft':entry['post'],
                         'nativeVideoId':video['id'],'source':'verified_youtube_native'})
    return rows


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=HERE.parents[1]);ap.add_argument('--apply',action='store_true')
    args=ap.parse_args();root=args.root.resolve()
    sys.path.insert(0,str(root/'scripts/blotato'))
    from danrosefit_migration import api_key,fetch_schedules
    configs=[]
    for file in (root/'scripts/blotato/configs').glob('*.json'):
        try:configs.append((file,json.loads(file.read_text())))
        except ValueError:pass
    rows=fetch_schedules(api_key());plan=[]
    for item in rows:
        post={k:item['draft'][k] for k in ('accountId','content','target')}
        if post['content']['platform']!='youtube' or 'utm_medium=short' not in post['content'].get('text',''):continue
        hits=[(f,c) for f,c in configs if c.get('content_type')=='organic' and c.get('title')==post['target']['title'] and ('utm_content='+c.get('slug','')+'\n') in (post['content']['text']+'\n')]
        if len(hits)!=1:raise ValueError('No unique approved config for '+post['target']['title'])
        file,config=hits[0]
        # The fresh live schedule is authoritative when an older config date is stale.
        if config['youtube_cover_url']!=post['target']['thumbnailUrl']:raise ValueError('Approved-cover mismatch: '+config['slug'])
        plan.append((file,config,post,item))
    print(json.dumps({'dryRun':not args.apply,'shorts':len(plan),'plan':[{'slug':c['slug'],'title':p['target']['title'],'releaseAt':i['scheduledAt'],'oldScheduleId':i['id'],'configReleaseAt':c.get('main')} for f,c,p,i in plan]},indent=2),flush=True)
    if not args.apply:return 0
    require_approval(root);STATE_DIR.mkdir(parents=True,exist_ok=True)
    with (STATE_DIR/'run.lock').open('w') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        client=YouTube();state=load_state();failures=[]
        for file,config,post,item in plan:
            try:
                result=prepare(root,client,state,config['slug'],post,item['scheduledAt'],file,item)
                print(config['slug'],result['status'],result.get('videoId'),flush=True)
            except Exception as exc:
                failures.append({'slug':config['slug'],'error':str(exc)});print(config['slug'],'HELD',str(exc),flush=True)
        # Resume entries whose old schedule was removed before an interrupted arm request.
        for slug,entry in list(state['shorts'].items()):
            if entry.get('status')=='scheduled' or any(c['slug']==slug for f,c,p,i in plan):continue
            try:prepare(root,client,state,slug,entry['post'],entry['releaseAt'],entry['config'],entry.get('original'))
            except Exception as exc:failures.append({'slug':slug,'error':str(exc)})
        cover.atomic_json(STATE_DIR/'last-migration.json',{'checkedAt':cover.stamp(),'failures':failures,'statuses':{k:v['status'] for k,v in state['shorts'].items()}})
        return bool(failures)


if __name__=='__main__':
    raise SystemExit(main())

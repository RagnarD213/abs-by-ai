"""Opt-in native reading of a large export. Verify the media, never issue a verdict."""
import json
import math
from pathlib import Path
import subprocess as sp

def require(ok, why):
    if not ok:
        raise ValueError('Exact viewing windows: '+why)

def probe(fp, path):
    fields = ('stream=index,codec_type,codec_name,width,height,sample_rate,channels,extradata_hash,'
              'start_time,duration:packet=stream_index,pts_time,dts_time,size,flags,data_hash')
    obj = json.loads(sp.check_output([fp, '-v', 'error', '-show_data_hash', 'sha256',
                                     '-show_entries', fields, '-of', 'json', str(path)]))
    tracks = obj['streams']
    require([s['codec_type'] for s in tracks] == ['video','audio'], 'need one video and one sound track')
    packets = [[],[]]
    for p in obj['packets']:
        packets[p['stream_index']].append((float(p['pts_time']), float(p['dts_time']),
                                           int(p['size']), p['data_hash'], 'K' in p['flags']))
    require(all(packets) and packets[0][0][-1], 'missing data or starting keyframe')
    return tracks,packets

def stage(clip, digest, index, folder, fp, clone, sha):
    """Recompute every correspondence using the actual local bytes, without trusting the index."""
    data = json.loads(index.read_text())
    require(sha(clip)==digest==data['sha256'], 'wrong original')
    master,src = probe(fp,clip)
    require(all(float(s['start_time'])==0 for s in master), 'nonzero start')
    limit = float(master[0]['duration'])
    prev,ends,through,rows = 0.,[0,0],[0.,0.],[]
    folder.mkdir()
    for i,row in enumerate(data['ranges']):
        name = 'view-%04d.mp4'%i
        path = index.parent/name
        require(row['part']==name and not path.is_symlink() and path.is_file(), 'unexpected part')
        require(path.stat().st_size==row['bytes']<536870912, 'size mismatch '+name)
        local = folder/name
        clone(path,local)
        require(sha(local)==row['sha256'], 'hash mismatch '+name)
        tracks,parts = probe(fp,local)
        start,stop = row['source_start'],row['source_end']
        require(start==prev and start<stop<=limit, 'timeline gap '+name)
        require(src[0][row['video']['first_packet']][0]==start, 'wrong start picture '+name)
        shifts,offsets = [],[]
        for n,key in enumerate(('video','audio')):
            spec = row[key]
            a = spec['first_packet']
            b = a+len(parts[n])
            require(0<=a<=ends[n]<b<=len(src[n]) and b-a==spec['packets'] and
                    ends[n]-a==spec['overlap_packets'], 'packet gap '+name)
            require(all(master[n].get(k)==tracks[n].get(k) for k in
                        ('codec_name','width','height','sample_rate','channels','extradata_hash')),
                    'stream parameters changed '+name)
            require(all(u[2:]==v[2:] and u[3].startswith('SHA256:')
                        for u,v in zip(src[n][a:b],parts[n])), 'changed payload '+name)
            times = [u[j]-v[j] for u,v in zip(src[n][a:b],parts[n]) for j in (0,1)]
            require(max(times)-min(times)<.0001, 'changed timestamps '+name)
            offset = times[0]
            shifts += [min(times),max(times)]
            offsets.append(offset)
            begin = offset+max(0,float(tracks[n]['start_time']))
            end = begin+float(tracks[n]['duration'])
            require(begin<=start+.0011 and end+.0011>=min(stop,float(master[n]['duration'])),
                    'playback gap '+name)
            if i:
                require(through[n]-start>.60, 'insufficient overlap '+name)
            through[n] = end
            ends[n] = b
        require(max(shifts)-min(shifts)<.0011, 'sound alignment '+name)
        rows.append(dict(part=name, sha256=row['sha256'], source_start=start, source_end=stop,
                         video_offset=offsets[0], audio_offset=offsets[1], duration=float(tracks[0]['duration'])))
        prev = stop
    require(prev==limit and ends==list(map(len,src)), 'missing final packets')
    out = dict(sha256=digest, parts=rows)
    (folder/'views.json').write_text(json.dumps(out,indent=1))
    return out

def recheck(folder, manifest, sha):
    require(json.loads((folder/'views.json').read_text())==manifest, 'index changed')
    for row in manifest['parts']:
        path = folder/row['part']
        require(not path.is_symlink() and sha(path)==row['sha256'], 'changed review copy '+row['part'])

def instruction(model, count, small=False):
    prompt = (' Read exact/views.json. The intact original is retained. Its size exceeds the whole-file reader. '
              f'Inspect ALL {count} overlapping original-packet MP4s in exact/ in order, with both sound and picture. '
              'At joins check the preceding tail and the following head. For original times, add source_start to video-relative times or video_offset to file PTS. '
              'Describe coverage in evidence. If any part is unavailable, report incomplete. ')
    if model=='astra':
        return prompt+('Call video_understanding.get_metadata for each exact/ file by its absolute path. '
                       'Use video_view for each source_ref with both frames and audio in EVERY call at fps=2, resolution=160. '
                       + ('Use overlapping 2.5-second ranges at starts 0, 2, 4, 6 and so on for each part. '
                          'Set end to start+2.5 unless that reaches or exceeds duration_seconds, then omit end '
                          'and play to the end. For 5 seconds use [0,2.5], [2,4.5], [4,to end]. '
                          'Finish the entire part before moving on. ' if small else
                       'Cover each part with overlapping six-second ranges. Start at 0, then 5, 10, 15 and so on. '
                       'For each call set end to start+6 except on the LAST call when start+6 reaches or exceeds '
                       'duration_seconds. Omit end on that call to play the entire tail. For a 13 second part, '
                       'use [0,6], [5,11], [10,to end]. Finish all ranges for this part before moving on. ') +
                       'Follow every non-null next_cursor with unchanged settings to null. If a range lacks sound '
                       'or frames, retry the complete range. Never claim full viewing for a partial range. '
                       'Recheck detail as needed. Use direct tools for every call so the review has actual media records.')
    return prompt+('Use native read_file with sound on each exact/ MP4 separately. No transcoding. '
                   'In evidence give the first and last exact MP4 filenames you actually opened, '
                   'the time span checked, any missing ranges and concrete timed observations.')

def playback_ranges(duration, small=False):
    """Overlapping ranges through the last sample. Keep short pages below the media response ceiling."""
    require(math.isfinite(duration) and duration>0, 'invalid duration')
    start = 0
    width,step = (2.5,2) if small else (6,5)
    while start+width < duration:
        yield start,start+width
        start += step
    yield start,duration


class Pages:
    """Astra tool-event coverage. A cursor chain cannot span different sources, settings or ranges."""
    def __init__(self,folder,manifest,small=False):
        self.small = small
        self.folder = folder.resolve()
        self.parts = {r['part']:r for r in manifest['parts']}
        self.refs,self.chains,self.done = {},{},{}
        self.windows = {}
        self.best = {}
        require(len(self.parts)==len(manifest['parts']), 'duplicate part')
    def consume(self,it):
        args = it.get('arguments') or {}
        result = it.get('result') or {}
        if result.get('is_error') or result.get('isError'):
            return
        if it['tool'].endswith('video_understanding.get_metadata'):
            p = Path(args.get('path',''))
            if not p.is_absolute() or p.parent.resolve()!=self.folder or p.name not in self.parts:
                return
            meta = result.get('structured_content') or result.get('structuredContent') or {}
            ref = meta.get('source_ref')
            if not ref or not meta.get('has_audio'):
                return
            if ref in self.refs:
                require(self.refs[ref][0]==p.name,'ambiguous source')
            duration = float(meta['duration_seconds'])
            require(abs(duration-self.parts[p.name]['duration'])<.0011,'metadata duration '+p.name)
            self.refs[ref] = p.name,duration
            return
        if not it['tool'].endswith('video_understanding.video_view') or args.get('source_ref') not in self.refs:
            return
        if set(args.get('modalities') or [])!={'frames','audio'} or float(args.get('fps') or 0)<2:
            return
        name,duration = self.refs[args['source_ref']]
        start = args.get('start') or 0
        end = duration if args.get('end') is None else args['end']
        whole = start==0 and end==duration
        if name in self.done or (not whole and (start,end) not in playback_ranges(duration,self.small)):
            return
        content = result.get('content') or []
        if not content or content[0].get('type')!='text':
            return
        try:
            h = json.loads(content[0]['text'])
        except (ValueError,KeyError):
            return
        if not h.get('has_audio') or h.get('window_seconds')!=[start,end]:
            return
        key = json.dumps({k:v for k,v in args.items() if k!='cursor'},sort_keys=True)
        cursor = args.get('cursor')
        if not cursor:
            self.chains[key] = dict(next=None, seen=set(), images=0, audio=0, pages=0)
        state = self.chains.get(key)
        if not state or state['next']!=cursor or cursor in state['seen']:
            return
        state['seen'].add(cursor)
        kinds = [x.get('type') for x in content]
        require('next_cursor' in h and h.get('frame_count')==kinds.count('image'), 'inconsistent page '+name)
        state['images']+=kinds.count('image')
        state['audio']+=kinds.count('audio')
        state['pages']+=1
        state['next']=h['next_cursor']
        if (state['next'] is None and h.get('audio_status')=='present' and state['audio']
                and state['images']>=max(1,math.floor((end-start)*float(args['fps'])))):
            counts = {k:state[k] for k in ('images','audio','pages')}
            if whole:
                self.done[name]=counts
                return
            # A subrange must stand on its own, including the terminal cursor,
            # actual sound and all its pictures. Never mix references or settings.
            group = json.dumps({k:v for k,v in args.items() if k not in ('cursor','start','end')},sort_keys=True)
            pieces = self.windows.setdefault(group,{})
            pieces[start,end] = counts
            required = list(playback_ranges(duration,self.small))
            absent = [row for row in required if row not in pieces]
            if len(absent)<len(self.best.get(name,required)):
                self.best[name] = absent
            if not absent:
                totals = {k:sum(pieces[row][k] for row in required) for k in counts}
                totals['ranges'] = [dict(start=a,end=b,**pieces[a,b]) for a,b in required]
                self.done[name] = totals
    def finish(self):
        missing = sorted(set(self.parts)-set(self.done))
        if not self.parts or missing:
            gaps = {name:self.best.get(name,[])[:3] or 'no complete range' for name in missing[:3]}
            require(False, f'{len(missing)} incomplete image/audio chains, {len(self.refs)} sources, '
                    f'{len(self.chains)} page chains, first gaps {gaps}')
        return self.done

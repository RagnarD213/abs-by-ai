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

def instruction(model, count):
    prompt = (' Read exact/views.json. The intact original is retained. Its size exceeds the whole-file reader. '
              f'Inspect ALL {count} overlapping original-packet MP4s in exact/ in order, with both sound and picture. '
              'At joins check the preceding tail and the following head. For original times, add source_start to video-relative times or video_offset to file PTS. '
              'Describe coverage in evidence. If any part is unavailable, report incomplete. ')
    if model=='astra':
        return prompt+('Call video_understanding.get_metadata for each exact/ file by its absolute path. '
                       'For each returned source_ref, use video_view on the entire part with frames and audio together, '
                       'fps=2 or higher, no start or end, and follow every next_cursor to null with unchanged settings. '
                       'Recheck detail as needed. Use direct tools for every call so the review has actual media records.')
    return prompt+('Use native read_file with sound on each exact/ MP4 separately. No transcoding. '
                   'In evidence give the first and last exact MP4 filenames you actually opened, '
                   'the time span checked, any missing ranges and concrete timed observations.')

class Pages:
    """Astra tool-event coverage. A cursor chain cannot span different sources, settings or ranges."""
    def __init__(self,folder,manifest):
        self.folder = folder.resolve()
        self.parts = {r['part']:r for r in manifest['parts']}
        self.refs,self.chains,self.done = {},{},{}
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
        if name in self.done or args.get('start') not in (None,0) or args.get('end') is not None:
            return
        content = result.get('content') or []
        if not content or content[0].get('type')!='text':
            return
        try:
            h = json.loads(content[0]['text'])
        except (ValueError,KeyError):
            return
        if not h.get('has_audio') or h.get('window_seconds')!=[0,duration]:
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
                and state['images']>=max(1,math.floor(duration*float(args['fps'])))):
            self.done[name]={k:state[k] for k in ('images','audio','pages')}
    def finish(self):
        missing = sorted(set(self.parts)-set(self.done))
        require(self.parts and not missing, f'{len(missing)} incomplete image/audio chains, first {missing[:3]}')
        return self.done

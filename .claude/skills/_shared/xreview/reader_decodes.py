"""Supplemental native playback for original GOPs that exceed the viewer's size limit.

Call only after exact_views.stage. Keep the source and every verified packet file.
Check every decoded frame, sound packet and presentation time against those bytes.
"""
import json
import subprocess as sp
from pathlib import Path

from exact_views import probe, require

LIMIT = 50_000_000


def decode(path, ff, fp):
    fields = ('codec_type,codec_name,extradata_hash,width,height,pix_fmt,color_range,color_space,'
              'color_transfer,color_primaries,avg_frame_rate,time_base,sample_rate,channels,nb_frames')
    v, a = json.loads(sp.check_output([fp, '-v', 'error', '-show_data_hash', 'sha256',
                                     '-show_entries', 'stream='+fields, '-of', 'json', path]))['streams']
    require(v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and v['time_base']=='1/30000' and
            v['avg_frame_rate']=='30000/1001' and v['width']==1920 and v['height']==1080,
            'unexpected video format')
    require(a['codec_name']=='aac' and a['time_base']=='1/48000' and a['sample_rate']=='48000'
            and a['channels']==2 and a['extradata_hash'].startswith('SHA256:'), 'unexpected audio')
    raw = sp.check_output([ff,'-v','error','-nostdin','-xerror','-copyts','-threads','3','-i',path,
                           '-map','0:v','-map','0:a','-c:v','rawvideo','-threads:v','2','-c:a','copy',
                           '-fps_mode','passthrough','-enc_time_base:v','1:30000','-f','framehash','-'],
                          text=True)
    require('#tb 0: 1/30000\n' in raw and '#tb 1: 1/48000\n' in raw, 'time base mismatch')
    tracks = [[],[]]
    for line in raw.splitlines():
        if line.startswith('#'):
            continue
        i, d, t, dur, n, h = [s.strip() for s in line.split(',')]
        require(t==d and len(h)==64 and (i=='0' and n=='3110400' and dur=='1001'
                or i=='1' and int(n)>0 and dur=='1024'), 'unexpected sample')
        tracks[int(i)].append((int(t), int(dur), int(n), h))
    for track, meta in zip(tracks, [v, a]):
        require(len(track)==int(meta.pop('nb_frames'))>0 and
                all(x[0]+x[1]==y[0] for x,y in zip(track,track[1:])), 'missing or discontinuous sample')
    # Compare decoded video, including dimensions and color. AAC must also match its original extradata.
    v.pop('extradata_hash', None)
    return [v,a], tracks


def match(source, child, first, through):
    require(source[0]==child[0], 'format mismatch')
    ref, got = source[1], child[1]
    require(type(first) is int and 0<=first<len(ref[0]), 'wrong start')
    shift = (ref[0][first][0]-got[0][0][0])/30000
    audio = round((shift*48000+got[1][0][0]-ref[1][0][0])/1024)
    ends = []
    for n, (lo, rate) in enumerate([(first,30000), (audio,48000)]):
        hi = lo+len(got[n])
        require(0<=lo<=through[n]<hi<=len(ref[n]), 'packet gap')
        require(all(x[1:]==y[1:] and abs((x[0]-y[0])/rate-shift)<.000035
                    for x,y in zip(ref[n][lo:hi],got[n])), 'changed pixels, audio or timing')
        if through[n]:
            require(lo>0 and (through[n]-lo)*got[n][0][1]/rate>.6, 'insufficient overlap')
        ends.append(hi)
    return dict(video_first=first, audio_first=audio, offset=shift,
                video_stop=ends[0], audio_stop=ends[1]), ends


def check_extension(old, extended, following, offsets):
    # A tail may need extra packets for reordered pictures. They must also be in the next verified part.
    for n in range(2):
        old_packets, extra = old[1][n], extended[1][n]
        require(len(old_packets)<len(extra)<=len(old_packets)+20 and extra[:len(old_packets)]==old_packets,
                'changed original prefix')
        require(all(old[0][n].get(k)==extended[0][n].get(k) for k in
                    ('codec_name','width','height','sample_rate','channels','extradata_hash','start_time')),
                'changed original stream')
        tail = extra[len(old_packets):]
        offset = offsets[n]
        def fits(i):
            return all(x[2:]==y[2:] and all(abs(x[t]-y[t]+offset)<.0001 for t in (0,1))
                       for x,y in zip(tail,following[1][n][i:i+len(tail)]))
        require(sum(fits(i) for i in range(len(following[1][n])-len(tail)+1))==1, 'unknown tail packets')


def verify_part(folder, base, rows, i, dest, ff, fp, clone, sha):
    row = rows[i]
    original = folder/row['part']
    source = base/original.stem
    index = json.loads((source/'slices.json').read_text())
    require(index['part']==original.name and sha(original)==index['source']==row['sha256'],
            'wrong decoder input')
    reference = original
    if index.get('view_input',index['source'])!=index['source']:
        reference = source/'extended.mp4'
        require(not reference.is_symlink() and sha(reference)==index['view_input'] and i+1<len(rows),
                'wrong original extension')
        nxt = rows[i+1]
        check_extension(probe(fp,original), probe(fp,reference), probe(fp,folder/nxt['part']),
                        [row[k]-nxt[k] for k in ('video_offset','audio_offset')])
    ref = decode(reference, ff, fp)
    require(sha(reference)==index.get('view_input',index['source']), 'decoder input changed')
    through, checked = [0,0], []
    for j, spec in enumerate(index['slices']):
        name = 'slice-%03d.mp4'%j
        path = source/name
        require(name==spec['name'] and not path.is_symlink() and path.is_file()
                and path.stat().st_size==spec['bytes']<LIMIT, 'invalid decoder view')
        local = dest/(original.stem+'-'+name)
        clone(path,local)
        digest = sha(local)
        require(digest==spec['sha256'] and not local.is_symlink(), 'changed decoder copy')
        found, through = match(ref, decode(local,ff,fp), spec['video_first'], through)
        require(all(spec[k]==v for k,v in found.items()), 'wrong decoder index')
        checked.append(dict(found, file=local.name, sha256=digest))
    require(through==list(map(len,ref[1]))==index['counts'], 'decoder missing tail')
    return checked


def stage(folder, base, manifest, ff, fp, clone, sha):
    import exact_views
    exact_views.recheck(folder,manifest,sha)
    dest = folder/'decoded'
    dest.mkdir()
    rows = manifest['parts']
    data = {}
    for i,row in enumerate(rows):
        if (folder/row['part']).stat().st_size>=LIMIT:
            data[row['part']] = verify_part(folder,base,rows,i,dest,ff,fp,clone,sha)
    require(bool(data), 'no oversized parts')
    result = dict(source=manifest['sha256'],windows=data)
    (dest/'index.json').write_text(json.dumps(result,indent=1))
    return result


def recheck(folder, manifest, data, sha):
    root = folder/'decoded'
    require(json.loads((root/'index.json').read_text())==data and data['source']==manifest['sha256'],
            'changed decoder manifest')
    require(set(data['windows'])=={r['part'] for r in manifest['parts']
                                  if (folder/r['part']).stat().st_size>=LIMIT}, 'missing decoder group')
    files = {'index.json'}
    for pieces in data['windows'].values():
        require(bool(pieces), 'empty decoder group')
        for p in pieces:
            file = root/p['file']
            require(file.parent==root and file.name not in files and not file.is_symlink() and
                    sha(file)==p['sha256'], 'decoder copy changed')
            files.add(file.name)
    require(files=={p.name for p in root.iterdir()}, 'unexpected decoder files')


def instruction(manifest):
    return (' Read exact/views.json and exact/decoded/index.json. Inspect all %d original intervals in order. '
            'The unchanged movie and all original compressed parts are retained. For each part NOT listed in '
            'the decoder index open the original exact/view-NNNN.mp4. Each part listed there exceeds the '
            'attachment limit. For that interval open ALL its exact/decoded/ files in order, with sound and '
            'moving picture. These native resolution decoder outputs have been checked against every source '
            'picture, original AAC packet and timestamp. Check overlaps, joins, openings and endings. Add '
            'the slice offset and the parent video_offset or audio_offset to file timestamps for source times. '
            'Use native read_file for every media read. Do not make new files. In evidence identify the '
            'first and last original filenames, any gaps, observations with times and words heard, and every '
            'decoder group by its parent filename and number of slices opened, in the format '
            'view-NNNN.mp4=COUNT. A failed read, missing picture, missing sound or unverified range means '
            'INCOMPLETE. Never estimate coverage.' % len(manifest['parts']))


def confirm(data, report):
    import re
    text = report.get('evidence','')
    for name, slices in data['windows'].items():
        require(re.search(r'(?<![\w.-])'+re.escape(name)+r'\s*=\s*'+str(len(slices))+r'(?![\w])',text),
                'missing native decoder coverage for '+name)

"""Extra native reading windows. The whole original remains in the packet.
Never substitute transcoded samples. Verify every encoded packet, in order.
"""
from pathlib import Path
import json,hashlib,os,subprocess as sp

# The smaller native reader rejects files over 20 MB even for a valid subscription.
READ_LIMIT = 19500000

def tracks(p, fp, fields, extra=()):
    """Stream index of the first picture and first sound track, whatever order the export wrote them in, and packets."""
    data=json.loads(sp.check_output([str(fp),'-v','error',*extra,'-show_entries',
        'format=start_time:stream=index,codec_type:packet=stream_index,'+fields,'-of','json',str(p)]))
    first={}
    for s in data['streams']:first.setdefault(s['codec_type'],s['index'])
    if not {'video','audio'}<=first.keys():raise ValueError('Missing sound or picture in window')
    return {first['video']:0,first['audio']:1},data

def partition(clip, fp, longest):
    """Cut times for parts of up to `longest` seconds that each fit READ_LIMIT.

    An exact copy can only be cut at a picture keyframe, so add up the film's own packets between keyframes and keep
    the longest whole-second part length whose every part fits. An ordinary film keeps the usual length."""
    order,data=tracks(clip,fp,'pts_time,size,flags')
    start=float(data['format'].get('start_time') or 0)
    keys=[];groups=[]                        # each keyframe's time, and the bytes from it up to the next one
    for at,size,key in sorted((float(p['pts_time'])-start,int(p['size'])+48,order[p['stream_index']]==0 and 'K' in p['flags'])
                              for p in data['packets'] if p['stream_index'] in order):
        if not keys or (key and at>0):       # sound can begin just ahead of the first picture
            keys.append(at);groups.append(0)
        groups[-1]+=size
    room=READ_LIMIT-READ_LIMIT//100          # each part's own index and header, and sound packets that straddle a cut
    if not groups or max(groups)>=room:
        raise ValueError(f'{max(groups,default=0)/1e6:.1f} MB between two keyframes cannot be copied into a part under '
                         f'{READ_LIMIT/1e6:.1f} MB. Export with a keyframe at least every 2 seconds')
    for length in range(longest,0,-1):
        cuts=[];part=0;fits=True
        for n,(at,size) in enumerate(zip(keys,groups)):
            if n and at>=length*(len(cuts)+1):
                cuts.append((keys[n-1]+at)/2);part=0     # between two keyframes, so rounding cannot move the cut
            part+=size
            fits=fits and part<room
        if fits:return cuts
    raise ValueError('No part length fits the native read size. Export with a keyframe at least every 2 seconds')

def add(clip, ff, fp):
    """Windows when requested, and automatically for a film the native readers cannot open whole."""
    if '1' in (os.environ.get('XREVIEW_NATIVE_WINDOWS'),os.environ.get('XREVIEW_SMALL_WINDOWS')) or os.environ.get('XREVIEW_NATIVE_DETAILS'):
        return emit(clip,ff,fp)
    size=clip.stat().st_size
    if size<READ_LIMIT:return None
    try:
        items=emit(clip,ff,fp)
        print(f'Film is {size/1e6:.0f} MB, too large to open whole. Added {len(items)} exact reading windows.',flush=True)
        return items
    except (ValueError,sp.CalledProcessError) as exc:
        # Not requested, so the review still runs on the whole film as before. Never leave an unproven part behind.
        # A reader that cannot open the film reports an incomplete pass, which cannot clear delivery.
        for p in [*clip.parent.glob('view-*.mp4'),clip.parent/'windows.json']:p.unlink(missing_ok=True)
        why=exc if isinstance(exc,ValueError) else 'this file type cannot be divided without changing it'
        print(f'Film is {size/1e6:.0f} MB, too large to open whole, and has no reading windows: {why}',flush=True)
        return None

def emit(clip,ff,fp):
    def packets(p):
        order,data=tracks(p,fp,'data_hash,pts_time',('-show_data_hash','sha256'))
        queues={0:[],1:[]}
        for t in data['packets']:
            if t['stream_index'] in order:
                queues[order[t['stream_index']]].append((t['data_hash'],float(t['pts_time'])))
        if not all(queues.values()):raise ValueError('Missing sound or picture in window')
        return queues
    original=packets(clip);folder=clip.parent
    long_parts=os.environ.get('XREVIEW_NATIVE_WINDOWS')=='1' and os.environ.get('XREVIEW_SMALL_WINDOWS')!='1'
    cuts=partition(clip,fp,35 if long_parts else 16)
    times=','.join(f'{t:.6f}' for t in cuts) or str(10**8)
    sp.run([str(ff),'-nostdin','-hide_banner','-nostats','-v','error','-i',str(clip),'-map','0:v:0','-map','0:a:0','-c','copy','-f','segment','-segment_times',times,'-reset_timestamps','1','-segment_format','mp4',str(folder/'view-%02d.mp4')],check=True)
    pos=[0,0];items=[]
    for p in sorted(folder.glob('view-*.mp4'),key=lambda p:int(p.stem[5:])):
        local=packets(p)
        if p.stat().st_size>=READ_LIMIT:raise ValueError('Window exceeds native read size')
        channels={}
        for stream in [0,1]:
            first=pos[stream];last=first+len(local[stream])
            orig=original[stream][first:last]
            if [v[0]for v in local[stream]] != [v[0] for v in orig]:raise ValueError(('Inexact encoded packet',p.name,stream))
            channels[('picture','sound')[stream]]={'first_packet':first,'packets':last-first,'start':orig[0][1],'last':orig[-1][1]}
            pos[stream]=last
        items.append({'part':p.name,**channels})
    if pos!=[len(original[k])for k in (0,1)]:raise ValueError('Incomplete native reading windows')
    (folder/'windows.json').write_text(json.dumps(items,indent=1))

    # Additional lossless detail sheets derived from clip pixels only, in the standard hashed packet.
    request = os.environ.get('XREVIEW_NATIVE_DETAILS')
    if request:
        from review_details import emit as add_details
        add_details(clip, ff, fp, json.loads(request))
    return items

"""Extra native reading windows. The whole original remains in the packet.
Never substitute transcoded samples. Verify every encoded packet, in order.
"""
from pathlib import Path
import json,hashlib,subprocess as sp
def emit(clip,ff,fp):
    def packets(p):
        data=json.loads(sp.check_output([str(fp),'-v','error','-show_packets','-show_data_hash','sha256','-show_entries','packet=stream_index,data_hash,pts_time','-of','json',str(p)]))['packets']
        queues={0:[],1:[]}
        for t in data:
            queues[t['stream_index']].append((t['data_hash'],float(t['pts_time'])))
        if not all(queues.values()):raise ValueError('Missing sound or picture in window')
        return queues
    original=packets(clip);folder=clip.parent
    sp.run([str(ff),'-nostdin','-hide_banner','-nostats','-v','error','-i',str(clip),'-map','0:v:0','-map','0:a:0','-c','copy','-f','segment','-segment_time','35','-reset_timestamps','1','-segment_format','mp4',str(folder/'view-%02d.mp4')],check=True)
    pos=[0,0];items=[]
    for p in sorted(folder.glob('view-*.mp4')):
        local=packets(p)
        if p.stat().st_size>=97500000:raise ValueError('Window exceeds native read size')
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
    import os
    request = os.environ.get('XREVIEW_NATIVE_DETAILS')
    if request:
        from review_details import emit as add_details
        add_details(clip, ff, fp, json.loads(request))
    return items

"""Single-request SSH worker for adjacent optical-flow calculations. No arbitrary editor code."""
import hashlib,json,os,sys,subprocess,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=Path.home()/'Projects/Claude/Projects/Abs By AI/.claude/skills/_shared'
sys.path[:0]=[str(ROOT/n) for n in ('chroma-key','renderq','editroute','editcap')]
import peer,renderq as rq,hostcfg
def software():
    import cv2,numpy
    return [peer.digest(Path(__file__).read_bytes()),peer.digest(Path(peer.__file__).read_bytes()),cv2.__version__,numpy.__version__]
def flow(data,w,h):
    import cv2,numpy as np
    cv2.setNumThreads(1)
    pair=np.frombuffer(data,dtype=np.uint8).reshape(2,h,w)
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    return dis.calc(pair[0],pair[1],None).tobytes()

def main():
    req=json.loads(sys.stdin.buffer.readline(16384))
    if sys.argv[1]=='probe':
        return print(json.dumps(dict(software=software(),host=hostcfg.this_host())))
    if sys.argv[1]!='piece' or req['software']!=software():raise ValueError('version mismatch')
    job=req['job']
    def check():
        if not peer.eligible(peer.snapshot(job),req['cost']):raise RuntimeError('held')
    check()
    w,h=req['width'],req['height']
    if not (64<=w<=3840 and 64<=h<=2160 and req['length']==2*w*h):raise ValueError('size')
    p=req['part']
    if not p['first']<=req['frame']<p['first']+p['count']-1:raise ValueError('outside padded range')
    data=sys.stdin.buffer.read(req['length'])
    if peer.digest(data)!=req['sha'] or len(data)!=req['length']:raise ValueError('bad transfer')
    check()
    # renderq checks the same registry under its admission lock. No job is created.
    os.environ['EDIT_PIECE_HELPER']='1'
    with rq.slot('paired motion',group=job,drives=[hostcfg.work_before_internal()[0]],unit=75) as hold:
        if not hold:raise RuntimeError('slot required')
        result=flow(data,w,h)
    check()
    sys.stdout.buffer.write(json.dumps(dict(token=req['token'],key=req['key'],sha=peer.digest(result))).encode()+b'\n'+result)
if __name__=='__main__':main()

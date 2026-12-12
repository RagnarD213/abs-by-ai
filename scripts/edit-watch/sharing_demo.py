"""Silent, synthetic proof: two independent processes, one continuation per job."""
import json, os, sys, time, subprocess as sp, tempfile
from pathlib import Path
from test_sharing import ec,rq,sh,A,B,C,SHARED
import keypieces

BIN=SHARED.parents[2]/'Media/video_edit/bin'
def ff(*args):
    return sp.check_output([str(BIN/'ffmpeg.real'),'-nostdin','-v','error','-threads','1',*map(str,args)])
def hashes(p):
    return [l.split(b',')[-1].decode() for l in ff('-i',p,'-map','0:v','-f','framemd5','-').splitlines() if not l.startswith(b'#')]
def content(p):
    return [ff('-i',p,'-map','0:'+s,'-f',fmt,'-') for s,fmt in [('a','s16le'),('s','srt')]]
def stamps(p):
    data=sp.check_output([str(BIN/'ffprobe'),'-v','error','-show_packets','-show_entries','packet=stream_index,pts_time,duration_time','-of','json',str(p)])
    return [sorted((r['pts_time'],r.get('duration_time')) for r in json.loads(data)['packets'] if r['stream_index']==i) for i in range(3)]
def log(event):
    with open('events','a') as f:f.write(json.dumps([event,time.time()])+'\n')
def events():
    return [json.loads(l) for l in Path('events').read_text().splitlines()]
def build(part,folder):
    start=part['keep']
    log(start)
    ff('-re','-ss',start/25,'-i','source.mp4','-frames:v',part['length'],'-an','-sn',
       '-c:v','libx264','-threads','1','-qp','0','-bf','0',folder/'clip.mp4')
def verify(part,folder):
    return hashes(folder/'clip.mp4')==json.loads(Path('reference').read_text())[part['keep']:part['keep']+part['length']]
def borrower():
    assert ec.wait(B,poll=.1,max_hours=.015)==0
    def pieces():
        return keypieces.run(B,'cache',0,150,['source.mp4'],'lossless',build,verify,limit=50,unit_seconds=10)
    rows=pieces()
    assert pieces()==rows
    Path('join').write_text(''.join("file '"+p['cache']+"/clip.mp4'\n" for p in rows))
    with rq.slot('mux',group=B):
        ff('-f','concat','-safe','0','-i','join','-i','source.mp4','-map','0:v','-map','1:a','-map','1:s','-c','copy','result.mp4')
    ec.release(B)

def demo():
    host=ec.hostcfg.this_host()
    assert host in ('m2','m6')
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        os.environ.update(EDITCAP_DIR=tmp+'/cap',GATE_DIR=tmp+'/gate',EDITROUTE_DIR=tmp,
            EDIT_STORAGE_DIR=tmp,EDIT_PRIORITY_DIR=tmp,EDITROUTE_IDLE_CACHE=tmp+'/idle',
            EDIT_OWNER='greens',GATE_UNMANAGED='0',GATE_ALLOW='heavy=1,light=1',EDIT_QUEUE_PROJECT_ROOT=tmp,EDITROUTE_HOSTS=str(SHARED/'editroute/hosts.json'))
        for k in ('EDITCAP_MAX','GATE_OFF','GATE_HELD','EDIT_BATCH_TOKEN'):os.environ.pop(k,None)
        ec.DIR=Path(tmp)/'cap';rq.DIR=Path(tmp)/'gate';ec.JOBS_FILE=Path(tmp)/'jobs.json'
        ec.main(['sharing','enable'])
        Path('sub.srt').write_text('1\n00:00:01,375 --> 00:00:04,125\nTest spanning two joins\n')
        ff('-f','lavfi','-i','testsrc2=size=160x96:rate=25:duration=6','-f','lavfi','-i','sine=frequency=660:duration=6',
           '-i','sub.srt','-c:v','libx264','-threads','1','-bf','0','-c:a','aac','-c:s','mov_text','source.mp4')
        Path('reference').write_text(json.dumps(hashes('source.mp4')))
        if host=='m2':
            assert ec.acquire(C)[0]==0
            other=ec._load()['edits'][C].copy()
        assert ec.acquire(A)[0]==0
        os.environ['EDIT_OWNER']='upsell'
        assert ec.acquire(B)[0]==3
        p=sp.Popen([sys.executable,str(Path(__file__).resolve()),'borrow'])
        os.environ['EDIT_OWNER']='greens'
        import hashlib
        def signal(action,**kw):
            return sh.signal(ec,A,action,'fixture',**kw)
        signal('begin',number=4,digest=hashlib.sha256(Path('source.mp4').read_bytes()).hexdigest())
        signal('start',model='neon')
        deadline=time.time()+45
        def check():
            rows=ec._load()['edits']
            assert sum(e['state'] in ('active','promoted') for e in rows.values())<=ec.CAP
            if host=='m2':assert rows[C]==other
            assert time.time()<deadline and p.poll() in (None,0)
            time.sleep(.05)
        while not Path('events').exists() or len(events())<2:check()
        signal('end',model='neon');signal('feedback')
        requested=time.time()
        assert signal('return')=='returning'
        while signal('return')!='active':check()
        with rq.slot('first correction',group=A):
            log('correction')
            ff('-i','source.mp4','-frames:v',1,'-threads','1','fix.png')
        assert len(list(Path('cache').glob('*.done')))==2
        ec.release(A)
        while p.poll() is None:check()
        assert p.wait()==0 and [v for v,t in events()]==[0,50,'correction',100]
        assert hashes('result.mp4')==hashes('source.mp4') and len(hashes('result.mp4'))==150
        assert content('result.mp4')==content('source.mp4')
        assert stamps('result.mp4')==stamps('source.mp4')
        print(host,dict(cap=ec.CAP,borrowed=round(events()[2][1]-events()[0][1],3),
            resumed=round(events()[2][1]-requested,3),frames=150,joins=2,audio=True,captions=True,pts=True))
if __name__=='__main__':
    if sys.argv[1:]:borrower()
    else:demo()

import sys,os,time,tempfile,unittest,json
from unittest.mock import patch
from pathlib import Path
shared=Path(__file__).resolve().parents[2]/'.claude/skills/_shared'
sys.path[:0]=[str(shared),str(shared/'editcap'),str(shared/'editroute'),str(shared/'renderq')]
import notify_review as nr,editcap as ec,renderq as rq,resume

class Safety(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d=Path(tmp.name)
        for ctx in [patch.dict(os.environ,dict(EDITCAP_DIR=tmp.name,EDITCAP_NO_RENDERQ="1",EDIT_PRIORITY_DIR=tmp.name,EDIT_STORAGE_DIR=tmp.name,CODEX_THREAD_ID="main-chat")),
                    patch.object(ec,"DIR",self.d),patch.object(nr,"STATE_PATH",self.d/"sent.json")]:
            ctx.start();self.addCleanup(ctx.stop)
    def test_proof_expiry_and_new_round(self):
        row=dict(ai='codex',job='RO-42',wake='t',request_at=1000,since=1000)
        with patch.object(Path,'home',return_value=self.d):
            root=self.d/'.absbyai-edit-watch';root.mkdir()
            (root/'proof.json').write_text(json.dumps(dict(at=1100,jobs={'RO-42':dict(thread='t',request=1000,coverage='verified')})))
            self.assertEqual(ec.continuation(row,1200),'verified')
            self.assertIn('unverified',ec.continuation(row,1401))
            self.assertIn('unverified',ec.continuation(dict(row,request_at=1199),1200))
    def test_owner(self):
        self.assertEqual(ec.acquire('RO-42')[0],0)
        with patch.dict(os.environ,CODEX_THREAD_ID='second-chat'):
            self.assertEqual(ec.acquire('RO-42')[0],3)
        self.assertEqual(ec._load()['edits']['RO-42']['wake'],'main-chat')
    def test_no_duplicate_notice_and_reused_url(self):
        with patch.object(nr,'_is_m2',return_value=False),patch.object(nr,'_should_skip_env',return_value=False),patch.object(nr.subprocess,'run') as proc:
            proc.return_value.returncode=0
            proc.return_value.stderr=''
            now=time.time()
            for t in (now-1,now-1,now+1):
                nr.notify_review('RA-25',url='http://localhost:8888/',request_at=t)
            self.assertEqual(proc.call_count,2)
    def test_literal_remote_id(self):
        info=dict(host='m6',here='m6',job='RO-42')
        cmd=resume.command_for(info,[sys.executable,'-c','import os;print(os.environ["CODEX_THREAD_ID"])'],dict(hosts=dict(m6=dict(repo=str(self.d)))))
        import subprocess
        self.assertEqual(subprocess.check_output(cmd,env={'PATH':os.environ['PATH']}).strip(),b'main-chat')
    def test_heavy_replay(self):
        with patch.object(rq,'DIR',self.d):
            active=[dict(held=True,pool='heavy',info=dict(group='work:RA-36'))]
            waiting=[dict(group=j,pool='heavy',seq=i) for i,j in enumerate(['RA-36','RA-36','SRM-JV-OTO1-R2'])]
            self.assertEqual(rq._fair_order(waiting,active)[0]['group'],'SRM-JV-OTO1-R2')
            for _ in range(2):rq._record_opening(waiting[2],waiting)
            self.assertEqual(rq._fair_order(waiting,active)[0]['group'],'RA-36')
if __name__=='__main__':unittest.main()

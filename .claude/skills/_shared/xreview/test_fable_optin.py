import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch
import conservation as c
import fable_optin as f
import guard
import xreview as x

class FableOptIn(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.source=self.root/'WV-17'/'round1'/'final.mp4'
        self.source.parent.mkdir(parents=True)
        self.source.write_bytes(b'offline fixture')
        self.sha=x.sha(self.source)
        self.ref='antigravity:5444e646-13be-4650-bc0f-7a3515585323'
        self.turn=('40',"You're authorized for one Fable review.",time.time())
        for p in (patch.object(c,'HOME',self.root/'ledger'),patch.object(c,'paused',return_value=False),
                  patch.object(f,'native_turns',return_value=('GAT WV-17 R1 Upsell 3 Horizontal',[self.turn]))):
            p.start();self.addCleanup(p.stop)

    def route(self,only='fable',ref=None,n=1,video=None,editor='neon'):
        return c.route(editor,'critical',only,'WV-17','Upsell',c.now(),number=n,digest=self.sha,
                       source=str(video or self.source),fable_owner_chat=ref)

    def test_defaults_unchanged(self):
        names,_=self.route(None)
        self.assertNotIn('fable',names)
        with self.assertRaisesRegex(ValueError,'paused'):
            self.route()
        with self.assertRaises(ValueError):
            self.route(None,self.ref)
        with self.assertRaises(ValueError):
            self.route('fable,opus',self.ref)

    def test_scope_and_owner(self):
        with self.assertRaises(ValueError): self.route(ref=self.ref,n=2)
        with self.assertRaises(ValueError): self.route(ref=self.ref,editor='fable')
        with patch.object(f,'native_turns',return_value=('WV-17 R1',[('42','No Fable review.',time.time())])):
            with self.assertRaises(ValueError):self.route(ref=self.ref)
        with patch.object(f,'native_turns',return_value=('WV-17 R1',[('1','When I explicitly ask, do a Fable review.',time.time())])):
            with self.assertRaises(ValueError):self.route(ref=self.ref)
        with patch.object(f,'native_turns',return_value=('WV-17 R1',[('1','The policy says Fable only when requested.',time.time())])):
            with self.assertRaises(ValueError):self.route(ref=self.ref)
        names,stamp=self.route(ref=self.ref)
        self.assertEqual(names,['fable'])
        self.assertEqual(stamp['provider'],'claude-max')

    def test_next_round_supersedes_old_scope(self):
        turns=[('0','WV-17 Round 1',time.time()),self.turn,
               ('1058','Okay next round, you are authorized for a Fable review. Make sure you do this Fable review.',time.time()),
               ('1068','Those are the only changes. Go ahead and proceed to the next round with just that change.',time.time())]
        with patch.object(f,'native_turns',return_value=('GAT WV-17 R1',turns)):
            with self.assertRaises(ValueError): f.find_request(self.ref,'WV-17',1)
            self.assertEqual(f.find_request(self.ref,'WV-17',2)['step'],'1058')
        self.assertIsInstance(f.parse_time('2026-12-29 22:26:26.23684+00:00'),float)

    def test_guard_and_one_use(self):
        _,stamp=self.route(ref=self.ref)
        ctx=dict(stamp,file=str(self.source),comparison=True)
        token=c.CONTEXT.set(ctx)
        self.addCleanup(c.CONTEXT.reset,token)
        self.assertEqual(c.guard('fable'),'claude-max')
        with patch.object(c,'included',side_effect=ValueError('paid or quota blocked')),patch('budget.usage_reading',return_value=(c.now(),{})):
            with self.assertRaises(ValueError):c.guard('fable',True)
        self.assertFalse((c.HOME/'fable-explicit-spent').exists())
        with patch.object(c,'included',return_value={'offline':True}),patch('budget.usage_reading',return_value=(c.now(),{})):
            self.assertEqual(c.guard('fable',True),'claude-max')
        with self.assertRaisesRegex(ValueError,'already been used'):self.route(ref=self.ref)
        packet=self.root/'blind';packet.mkdir()
        permit=dict(model='fable',expires=time.time()+60,source=str(self.source),job=ctx['job'],round=1,
                    sha256=self.sha,prompt=hashlib.sha256(b'blind').hexdigest(),fable_proof=ctx['fable_proof'],fable_ticket=ctx['fable_ticket'])
        request=dict(cwd=str(packet),hook_event_name='UserPromptSubmit',prompt='blind')
        args='claude -p --model=claude-fable-5-2 --agent ra-reviewer'
        with patch.dict(os.environ,{'ABS_REVIEW_PACKET':str(packet.resolve())}):
            path=packet/'.launch.json'
            path.write_text(json.dumps(dict(permit,model='opus')))
            self.assertTrue(guard.block(request,args))
            path.write_text(json.dumps(permit))
            self.assertFalse(guard.block(request,args))
            self.assertFalse(path.exists())
            path.write_text(json.dumps(permit))
            self.assertTrue(guard.block(request,args))
        self.assertTrue(guard.block(request,args))

if __name__=='__main__':unittest.main()

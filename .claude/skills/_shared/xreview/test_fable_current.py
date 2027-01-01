"""Offline tests for shorthand in a verified native edit."""
import hashlib
import json
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch
import fable_optin as f

class NativeEdit(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.key='WV-17'
        self.chat='5444e646-13be-4650-bc0f-7a3515585323'
        self.ref='codex:'+self.chat
        self.now=time.time()
        self.row=dict(job=self.key,wake=self.chat,ai='codex',round=6,state='review',
                      owner=hashlib.sha256(self.chat.encode()).hexdigest(),
                      round_since=self.now-40,request_at=self.now-50,share={'round':6})
        self.rows={self.key:self.row}
        self.turns=[('a','Start this edit.',self.now-55),('b','Do a Fable review.',self.now-2)]
        self.registry=self.root/'registry.json'
        for p in (patch.object(f,'REGISTRY',self.registry),
                  patch.object(f,'native_turns',return_value=('Private review',self.turns))):
            p.start()
            self.addCleanup(p.stop)

    def resolve(self,number=6):
        self.registry.write_text(json.dumps({'edits':self.rows}))
        return f.find_request(self.ref,self.key,number)

    def test_native_current(self):
        for app,ai in [('codex','codex'),('claude','claude'),('antigravity','gemini')]:
            self.row['ai']=ai
            self.ref=app+':'+self.chat
            for state in ('review','with-dan','active','checked'):
                self.row['state']=state
                self.assertEqual(self.resolve()['step'],'b')
        self.row.pop('round_since')
        self.row.pop('share')
        self.row['review_event']=self.now-6
        self.assertEqual(self.resolve()['step'],'b')

    def test_missing_stale_or_wrong_identity(self):
        with self.assertRaises(ValueError):self.resolve(5)
        for field,value in [('round',7),('state','stalled'),('owner','other'),('ai','claude'),
                            ('wake','other'),('job','WV-18'),('share',{'round':7}),
                            ('round_since',self.now),('request_at',self.now-1)]:
            with self.subTest(field=field),patch.dict(self.row,{field:value}),self.assertRaises(ValueError):
                self.resolve()
        with patch.dict(self.rows,{'WV-19':dict(self.row,job='WV-19')}),self.assertRaises(ValueError):
            self.resolve()
        self.rows.clear()
        with self.assertRaises(ValueError):self.resolve()

    def test_no_implied_request(self):
        for text in ['"Do a Fable review."','Did you do a Fable review?',
                     'If I say do a Fable review, remember it.', 'Do a Fable review for WV-18 R7.',
                     'No Fable review.', 'Should we do a Fable review?', 'Do a Fable review?']:
            self.turns[-1]=('b',text,self.now-2)
            with self.subTest(text=text),self.assertRaises(ValueError):self.resolve()
        self.turns[-1]=('b','Do a Fable review.',self.now-8*86400)
        with self.assertRaises(ValueError):self.resolve()

    def test_revocation_and_round_change(self):
        for text in ['No more Fable.', 'Start the next round.', 'WV-17 R7']:
            self.turns[2:]=[('c',text,self.now-1)]
            with self.subTest(text=text),self.assertRaises(ValueError):self.resolve()
        self.turns[2:]=[]
        self.row.update(round=7,share={'round':7},round_since=self.now-1)
        with self.assertRaises(ValueError):self.resolve(7)
        self.turns.append(('d','Please run one Fable review!',self.now))
        self.assertEqual(self.resolve(7)['step'],'d')

    def test_only_once_and_recheck(self):
        self.resolve()
        path=self.root/self.key/'round6'/'clip.mp4'
        path.parent.mkdir(parents=True)
        path.write_bytes(b'offline')
        def proof():return f.make_proof(self.ref,self.key,6,f.file_digest(path),path,self.root)
        verified=proof()
        self.registry.unlink()
        with self.assertRaises(ValueError):f.reserve(verified,self.root)
        self.resolve()
        f.reserve(verified,self.root)
        path.write_bytes(b'another export')
        with self.assertRaisesRegex(ValueError,'already been used'):proof()

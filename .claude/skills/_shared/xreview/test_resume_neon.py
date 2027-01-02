from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch
from test_xreview import report, issue
import xreview as x


class TestResumeNeon(TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.out = Path(temp.name)/'job/round2/xreview'
        (self.out/'completed').mkdir(parents=True)
        self.names = ['neon','opus']
        self.route = dict(policy=x.policy_rules.ALL_OPUS_POLICY, provider='claude-max', approved=self.names)
        self.digest = '1'*64
        self.inputs = {'plan.md':'2'*64}
        model = x.MODELS['opus']
        self.r = dict(report(issue(severity='should-fix'), name='opus'), sha256=self.digest, model=model,
                      returned_model=model, provider='claude-max', subscription=dict(
                          authMethod='claude.ai',apiProvider='firstParty',subscriptionType='max'))
        self.r['verdict'] = 'DOES NOT SHIP'
        proof = dict(comparison=False, inputs=self.inputs, file=self.digest, round=2, editor='astra',
                     model=model, tier='critical', provider='claude-max', instructions=x.sha(x.HERE/'BRIEF.md'),
                     evidence={'schema.json':x.sha(x.HERE/'schema.json'),'texture.json':'4'*64,
                               'audio.txt':'5'*64,'sheet-00001.jpg':'6'*64})
        self.key = x.fingerprint(proof)
        self.memo = dict(proof=proof,report=self.r,hash=x.fingerprint(self.r))
        self.m = dict(test_only=False,sha256=self.digest,round=2,editor='astra',tier='critical',
                      inputs=self.inputs,failures={'neon':'coverage'},verdict='INCOMPLETE',duration=16,
                      review_route=self.route,reviewers=self.names,review_proof={'opus':self.key})
        for f in [patch.object(x,'receipt_route',return_value=self.names),patch.object(x,'verify_allowance')]:
            f.start()
            self.addCleanup(f.stop)

    def check(self, **changes):
        x.save(self.out/'opus.json',self.r)
        x.save(self.out/'completed'/(self.key+'.json'),self.memo)
        self.m['hashes'] = dict(opus=x.sha(self.out/'opus.json'))
        x.save(self.out/'merged.json',self.m)
        kw = dict(out=self.out,pin=x.sha(self.out/'merged.json'),current=self.m,names=self.names,
                  route=self.route,digest=self.digest,number=2,editor='astra',tier='critical',
                  inputs=self.inputs,segments=None)
        kw.update(changes)
        return x.retained_opus(**kw)

    def test_original_rejection_preserved(self):
        self.assertEqual(self.check(), (self.r,self.key))
        self.assertEqual(len(self.r['findings']),1)

    def test_scope(self):
        for kwargs in [dict(pin='1'*64),dict(digest='2'*64),dict(number=3),dict(inputs={}),
                       dict(names=['neon']),dict(segments='new'),dict(route={})]:
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                self.check(**kwargs)

    def test_incomplete(self):
        self.m['failures']['opus']='partial'
        with self.assertRaises(ValueError): self.check()
        del self.m['failures']['opus']
        self.r['complete']=False
        self.memo['hash']=x.fingerprint(self.r)
        with self.assertRaises(ValueError): self.check()

    def test_evidence(self):
        self.memo['proof']['evidence']['audio.txt']='7'*64
        with self.assertRaises(ValueError): self.check()

    def test_edited_report(self):
        self.r['findings'].clear()
        with self.assertRaises(ValueError): self.check()

import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from client_choices import check


class Choices(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.job = Path(temp.name)
        sources, items = [], []
        for n, (kind, text) in enumerate([('picks','Backup, line at bottom'), ('ours','I will move it'),
                                          ('message','Change only the title'), ('message','Move the line up')]):
            path = self.job / str(n)
            path.write_text(text)
            sources.append(dict(id=n, kind=kind, copy=path.name, ref=str(n), date=f'2026-01-0{n+1}',
                                sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
            items.append(dict(id=str(n), source=n, type='note' if kind!='ours' else 'promise', quote=text,
                              status='done', where='title card'))
        (self.job/'CLIENT-LEDGER.json').write_text(json.dumps(dict(sources=sources, items=items)))
        self.rows = [dict(key='card.line', value='bottom', item='0')]

    def test_completed_note_stays_in_force(self):
        self.rows.append(dict(key='card.title',value='small',item='2'))
        self.assertEqual(check(self.job,self.rows,{})['card.line']['item'],'0')
        with self.assertRaisesRegex(ValueError,'preserve bottom'):
            check(self.job,self.rows,{'card.line':'higher'})

    def test_our_promise_cannot_override(self):
        self.rows.append(dict(key='card.line',value='higher',item='1',replaces='0',why='controls'))
        with self.assertRaisesRegex(ValueError,'promise'):
            check(self.job,self.rows,{})

    def test_explicit_change_and_history(self):
        self.rows.append(dict(key='card.line',value='higher',item='3',why='position changed'))
        with self.assertRaisesRegex(ValueError,'history'):
            check(self.job,self.rows,{})
        self.rows[-1]['replaces']='0'
        self.assertEqual(check(self.job,self.rows,{'card.line':'higher'})['card.line']['item'],'3')

    def test_modified_evidence_and_unknown_key(self):
        with self.assertRaisesRegex(ValueError,'unknown'):
            check(self.job,self.rows,{'line':'up'})
        (self.job/'0').write_text('rewritten')
        with self.assertRaisesRegex(ValueError,'changed'):
            check(self.job,self.rows,{})

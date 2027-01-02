import io
import json
import unittest

import sheet_reading as sheets


class SheetReading(unittest.TestCase):
    def setUp(self):
        self.files = [f'sheet-{i:05d}.jpg' for i in range(1, 71)] + ['texture.json', 'audio.txt']

    def test_inclusive(self):
        self.assertEqual(sheets.ranges(self.files)[-2:], ['57-64', '65-70'])
        self.assertEqual(sheets.ranges(self.files[:8]), ['1-8'])
        self.assertEqual(sheets.instruction(reversed(self.files)), sheets.instruction(self.files))
        for bad in ([], self.files[1:], self.files + self.files[:2]):
            self.assertRaises(ValueError, sheets.ranges, bad)

    def test_report(self):
        line = 'Sheets checked: ' + ', '.join(sheets.ranges(self.files))
        def verify(text):
            sheets.check({'complete':True, 'evidence':text}, self.files)
        verify('Picture\n'+line+'.\nAudio')
        for bad in ('',line+'\n'+line, line.replace('9-16, ',''),line.replace('65-70','65-69')):
            self.assertRaises(ValueError, verify, bad)
        sheets.check({'complete':False}, self.files)

    def test_failure_categories_only(self):
        r = {'subtype':'error_during_execution','result':'private prompt is too long', 'modelUsage':{'expected':{}}}
        summary = sheets.diagnostics(io.StringIO(json.dumps(r)), 'expected', 'unrecognized_model')
        self.assertNotIn('private', summary)
        flags = json.loads(summary)
        self.assertTrue(all(flags[k] for k in ('context','model_match','model_warning')))
        self.assertNotIn('private',sheets.diagnostics(io.StringIO('private'), 'expected', ''))

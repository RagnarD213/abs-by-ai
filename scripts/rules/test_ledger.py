"""Exercise loss and duplication failures without reading the owner's files."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import ledger


class LedgerTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.archive = self.root / 'archive'
        self.archive.mkdir()
        self.old = self.archive / 'old'
        self.private = self.root / 'private'
        self.old.mkdir()
        self.private.mkdir()
        patches = patch.multiple(ledger, ROOT=self.root, ARCH=self.archive, OLD=self.old,
                                 LOCAL=self.private, PUBLIC={'A': 'AGENTS.md'}, PRIVATE={})
        patches.start()
        self.addCleanup(patches.stop)
        self.file = self.root / 'AGENTS.md'
        self.file.write_text('## First\n\nExact.\n\n## Next\n\nTwo.\n')
        ledger.inventory(ledger.PUBLIC, self.old, True)
        ledger.inventory({}, self.private, True)
        for folder in (self.old, self.private):
            (folder / 'retained.json').write_text('[]')
        self.notes = self.archive / 'ACCOUNTED.md'
        self.notes.write_text('')

    def check(self):
        with redirect_stdout(StringIO()):
            return ledger.verify()

    def test_verbatim_only(self):
        self.assertEqual(self.check(), 0)
        self.file.write_text(self.file.read_text().replace('Exact.', 'Exact!'))
        self.assertEqual(self.check(), 1)

    def test_double_copy_and_tamper(self):
        self.file.write_text(self.file.read_text() * 2)
        self.assertEqual(self.check(), 1)
        (self.old / 'AGENTS.md').write_text('changed')
        with self.assertRaises(ValueError):
            self.check()

    def test_archive_requires_reason_and_retained_text(self):
        self.notes.write_text('- A000 archived, moved header\n')
        (self.old / 'retained.json').write_text(json.dumps([['A000', 2, 3, {'AGENTS.md': 1}]]))
        self.file.write_text('Exact.\n## Next\n\nTwo.\n')
        self.assertEqual(self.check(), 0)
        self.file.write_text('## Next\n\nTwo.\n')
        self.assertEqual(self.check(), 1)
        self.notes.write_text('- A000 archived, \n')
        with self.assertRaises(ValueError):
            self.check()

    def test_missing_duplicate_target(self):
        self.notes.write_text('- A000 duplicate of A001\n- A001 archived, retired\n')
        self.file.write_text('')
        self.assertEqual(self.check(), 1)

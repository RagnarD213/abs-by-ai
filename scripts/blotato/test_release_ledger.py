import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import release_ledger as ledger


class ReleaseLedgerTest(unittest.TestCase):
    def test_append_only_after_verification(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'ledger.md'
            original = '**Original hold**\n\n## Verified queue updates\n'
            path.write_text(original)
            self.assertTrue(ledger.record_queue('ds-11', '2027-01-12T09:00:00-06:00', path=path))
            self.assertFalse(ledger.record_queue('ds-11', '2027-01-12T15:00:00Z', path=path))
            self.assertTrue(path.read_text().startswith(original))
            self.assertEqual(path.read_text().count('queued for'), 1)
            with self.assertRaises(ValueError):
                ledger.record_queue('bad\nslug', '2027-01-01T00:00:00Z', path=path)
            self.assertEqual(path.read_text().count('queued for'), 1)

    def test_failure_is_reported_without_resubmission(self):
        err = io.StringIO()
        with patch.object(ledger, 'record_queue', side_effect=OSError('disk')), contextlib.redirect_stderr(err):
            ledger.note_queue({'slug': 'ds-11', 'main': '2027-01-12T15:00:00Z'})
        self.assertIn('Update Docs/RELEASE_LEDGER.md manually', err.getvalue())

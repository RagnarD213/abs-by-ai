"""Storage routing acceptance without filling or writing to any real editing volume."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch

import editroute as er
import storage


class FourDrives(unittest.TestCase):
    def setUp(self):
        self.config = er.cfg()
        self.statuses = {}
        for host, fast in (('m6', 'SSK SSD'), ('m2', 'Extreme')):
            drives = [fast, 'internal'] + (['Expansion'] if host == 'm2' else [])
            self.statuses[host] = dict(host=host, reachable=True, editcap=dict(in_use=[], edits={}), work_drives={
                drive: dict(at=time.time(), free_gb=500, device=i, target=f'/{host}/{drive}/DS-724')
                for i, drive in enumerate(drives)
            })

    def size(self, host, drive, size):
        self.statuses[host]['work_drives'][drive]['free_gb'] = size

    def route(self, host='m6', allowed=None):
        return er.work_plan('DS-724', 40, self.statuses, self.config, host, allowed)

    def all_fast_short(self):
        for host, drives in self.statuses.items():
            for drive in drives['work_drives']:
                if drive != 'Expansion':
                    self.size(host, drive, storage.reserve_gb(drive) + 39)

    def test_both_local_preferences_internal_and_peer_fallback(self):
        self.assertEqual(self.route()[0]['drive'], 'SSK SSD')
        self.assertEqual(self.route('m2')[0]['drive'], 'Extreme')
        self.size('m6', 'SSK SSD', 139)
        self.size('m6', 'internal', 120)
        self.assertEqual(self.route()[0]['drive'], 'internal')
        self.size('m6', 'internal', 119.999)
        self.assertEqual(self.route()[0]['host'], 'm2')
        self.assertIsNone(self.route(allowed=['m6'])[0])
        self.size('m2', 'Extreme', 69)
        self.assertEqual(self.route()[0]['drive'], 'internal')

    def test_all_four_short_and_archive_must_also_fit(self):
        self.all_fast_short()
        plan, reasons = self.route()
        self.assertEqual((plan['host'], plan['drive']), ('m2', 'Expansion'))
        proof = plan['archive_proof']
        storage.validate_archive_proof(proof, 'DS-724', 40, 'm2', 'Expansion')
        self.assertEqual(len(proof['fast']), 4)
        self.assertTrue(all(row['decision'] == 'short' for row in proof['fast']))
        self.assertIn('all four faster drives', reasons[0])
        self.size('m2', 'Expansion', 139)
        self.assertIsNone(self.route()[0])

    def test_unreachable_missing_stale_or_permission_denied_is_not_short(self):
        self.all_fast_short()
        m6 = self.statuses['m6']
        ssk = m6['work_drives']['SSK SSD']
        for update in ({'error': 'permission denied'}, {'at': time.time()-120}):
            with patch.dict(ssk, update):
                self.assertIsNone(self.route()[0])
        with patch.dict(m6, reachable=False):
            self.assertIsNone(self.route()[0])
        del m6['work_drives']['SSK SSD']
        self.assertIsNone(self.route()[0])

    def test_busy_fast_owner_does_not_qualify_archive(self):
        self.all_fast_short()
        self.size('m6', 'SSK SSD', 500)
        self.statuses['m6']['editcap']['in_use'] = ['A', 'B']
        plan, reasons = er.select_work('DS-724', 'SFC', 1, False, None, False, self.statuses, self.config, need=40)
        self.assertIsNone(plan)
        self.assertTrue(any('m6 SSK SSD: fit' in line for line in reasons))

    def test_reservation_bytes_can_change_the_choice(self):
        self.size('m2', 'Extreme', 110)
        extreme = self.statuses['m2']['work_drives']['Extreme']
        extreme['committed_gb'] = 41
        self.assertEqual(self.route('m2')[0]['drive'], 'internal')
        extreme['committed_gb'] = 40
        self.assertEqual(self.route('m2')[0]['drive'], 'Extreme')

    def test_existing_archive_requires_handover_or_all_four_short(self):
        archive = dict(path='/Volumes/Expansion/_edit_work/ds724', drive='Expansion', mtime=1, entries=20)
        self.statuses['m2']['job'] = dict(folders=[archive], editcap='with-dan')
        plan, reasons = self.route()
        self.assertIsNone(plan)
        self.assertIn('verified SSD handover', reasons[0])
        self.all_fast_short()
        self.assertEqual(self.route()[0]['path'], archive['path'])
        self.size('m2', 'Extreme', 500)
        moved = dict(path='/Volumes/Extreme/_edit_work/DS-724', drive='Extreme', mtime=1, entries=20)
        self.statuses['m2']['job'].update(folders=[archive, moved], local_handoff=moved['path'])
        self.assertEqual(self.route()[0]['path'], moved['path'])

    def test_resolved_expansion_alias_cannot_be_reserved_as_flash(self):
        with tempfile.TemporaryDirectory() as directory:
            alias = Path(directory)/'Extreme'
            alias.symlink_to('/Volumes/Expansion/_edit_work/ro28', target_is_directory=True)
            with self.assertRaisesRegex(RuntimeError, 'Expansion.*expected Extreme'):
                storage.physical_path(alias, 'Extreme')
            target = Path(directory)/'work'
            target.mkdir()
            escape = target/'scratch'
            escape.symlink_to(Path(directory).resolve())
            with self.assertRaisesRegex(RuntimeError, 'outside its allocated work folder'):
                er._renderq().work_child(target, escape, create=True)

    def test_concurrent_owner_reservations_and_smaller_retry(self):
        with tempfile.TemporaryDirectory() as directory, patch.dict(os.environ, EDIT_STORAGE_DIR=directory):
            def claim(job):
                try:
                    storage.check(Path(directory)/job, 20, job, commit=True, expected='internal')
                except RuntimeError:
                    return False
                return True

            def sample(path, drive):
                return dict(path=str(path), free_gb=110, device=1, at=time.time())

            with patch.object(storage, 'measure', side_effect=sample):
                with ThreadPoolExecutor(max_workers=2) as workers:
                    self.assertEqual(sum(workers.map(claim, ['FIRST', 'SECOND'])), 1)
                job = next(iter(storage.read()))
                storage.check(Path(directory)/job, 2, job.lower(), commit=True, expected='internal')
                self.assertEqual(storage.read()[job.lower()]['remaining_gb'], 20)

    def test_owner_clock_skew_keeps_recent_data_but_never_refreshes_stale_data(self):
        status = dict(sampled_at=5000, work_drives={'fresh': {'at': 4999.9}, 'stale': {'at': 4900}})
        er.normalize_measurement_times(status, received=1000, elapsed=0.5)
        self.assertAlmostEqual(status['work_drives']['fresh']['at'], 999.4)
        self.assertEqual(status['work_drives']['stale']['at'], 899.5)

    def test_archive_proof_cannot_be_reused_for_other_size_or_old_snapshot(self):
        self.all_fast_short()
        proof = self.route()[0]['archive_proof']
        with self.assertRaisesRegex(RuntimeError, 'four fresh owner measurements'):
            storage.validate_archive_proof(proof, 'DS-724', 41, 'm2', 'Expansion')
        proof['fast'][0]['at'] -= 60
        with self.assertRaisesRegex(RuntimeError, 'four fresh owner measurements'):
            storage.validate_archive_proof(proof, 'DS-724', 40, 'm2', 'Expansion')


if __name__ == '__main__':
    unittest.main()

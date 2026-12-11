import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import eq_common as eq

eq.unshadow()
release = eq.sibling('release')
batch = eq.sibling('batch')


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.project = self.root / 'project'
        self.project.mkdir()
        self.base = self.root / 'installed'
        self.patch_base()
        self.git('init', '-b', 'main')
        self.git('config', 'user.email', 'test@example.com')
        self.git('config', 'user.name', 'Fixture')
        self.git('init', '--bare', str(self.root / 'remote'))
        self.git('remote', 'add', 'origin', str(self.root / 'remote'))
        for name in [release.QUEUE + p for p in release.ENTRIES.values()] + [
            *release.PROMPTS, release.QUEUE + 'release.py', release.SHARED + 'buildcap.py'
        ]:
            path = self.project / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(name)
            self.git('add', name)
        self.first = self.publish()

    def patch_base(self):
        patcher = patch.object(release, 'BASE', self.base)
        patcher.start()
        self.addCleanup(patcher.stop)

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.project), *args], stderr=subprocess.DEVNULL)

    def publish(self):
        self.git('commit', '-am', 'fixture update')
        self.git('push', 'origin', 'main')
        return self.git('rev-parse', 'HEAD').decode().strip()

    def test_release_is_independent_of_dirty_checkout_and_new_main(self):
        first_ref = release.staged_release(self.project, self.first)
        release.atomic_json(self.base / 'current.json', first_ref)
        source = self.project / release.QUEUE / 'batch.py'
        source.write_text('later commit')
        second = self.publish()
        source.write_text('uncommitted')
        self.assertEqual(release.reference(), first_ref)
        root = self.base / 'releases' / self.first
        self.assertEqual(release.inspect(root, first_ref)[1], [])
        second_ref = release.staged_release(self.project, second)
        release.atomic_json(self.base / 'current.json', second_ref)
        self.assertEqual(release.reference(), second_ref)
        self.assertEqual(release.reference(self.first), first_ref)
        self.assertEqual(release.inspect(root, first_ref)[1], [])
        release.atomic_json(self.base / 'current.json', first_ref)
        self.assertEqual(release.reference(), first_ref)

    def test_changed_or_missing_installed_file_is_named(self):
        ref = release.staged_release(self.project, self.first)
        release.atomic_json(self.base / 'current.json', ref)
        root = self.base / 'releases' / self.first
        path = release.QUEUE + 'batch.py'
        (root / path).chmod(0o600)
        (root / path).write_text('modified')
        with self.assertRaisesRegex(ValueError, 'batch.py: checksum differs'):
            release.run(self.project, 'batch', ['status'])
        (root / path).unlink()
        self.assertIn(path + ': missing', release.inspect(root, ref)[1])

    def test_worker_arguments_and_environment_keep_the_original_release(self):
        ref = release.staged_release(self.project, self.first)
        release.atomic_json(self.base / 'current.json', ref)
        with patch.object(os, 'execve') as run, patch.object(os, 'chdir'):
            release.run(self.project, 'batch', ['status'])
        _, args, env = run.call_args.args
        self.assertIn(self.first, args[2])
        self.assertEqual(env['EDIT_QUEUE_PROJECT_ROOT'], str(self.project))
        self.assertEqual(env['EDIT_QUEUE_RELEASE'], self.first)
        self.assertIn(self.first, env['PATH'].split(os.pathsep)[0])


class ProbeProgressTest(unittest.TestCase):
    def test_timeout_keeps_folder_and_operation(self):
        with tempfile.TemporaryDirectory() as home:
            row = dict(label='Videos to Review', path='/fixture', required=True, steps=['create', 'write'],
                       resolved='/fixture', operation='rename',
                       operations=[dict(name='rename', started=time.monotonic())])
            entry = json.dumps(dict(progress=row))
            real_popen = subprocess.Popen

            def stuck_child(_, **kwargs):
                cmd = [sys.executable, '-c', f'import time; print({entry!r}, flush=True); time.sleep(30)']
                return real_popen(cmd, **kwargs)

            with patch.object(batch, 'HOME', Path(home)), patch.object(batch, 'here', return_value='m2'), \
                    patch.object(batch, 'PROBE_TIMEOUT_S', 1), patch.object(subprocess, 'Popen', stuck_child):
                results, error = batch.run_probe_with_deadline()
        self.assertIsNone(error)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['label'], 'Videos to Review')
        self.assertEqual(results[0]['operation'], 'rename')
        self.assertTrue(results[0]['operations'][-1]['timed_out'])
        self.assertFalse(results[0]['passed'])


if __name__ == '__main__':
    unittest.main()

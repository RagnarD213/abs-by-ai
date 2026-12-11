import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import patch


SOURCE = Path(__file__).resolve().parents[3] / '.claude/skills/_shared/audio/reference.py'


class ReferenceStorageTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.installed = self.root / 'installed/audio'
        self.project = self.root / 'project'
        self.ref = self.installed / 'reference'
        self.ref.mkdir(parents=True)
        self.audio = b'fixture reference bytes'
        self.meta = dict(sha256=hashlib.sha256(self.audio).hexdigest(), bands=[1], edt_ms=2, lufs=-16)
        (self.ref / 'reference.json').write_text(json.dumps(self.meta))
        self.live = self.project / '.claude/skills/_shared/audio/reference/muhammad_16x9_voice.flac'
        self.live.parent.mkdir(parents=True)
        self.live.write_bytes(self.audio)

    def load(self, release='fixture-release'):
        common = types.SimpleNamespace(HERE=str(self.installed), REPO=str(self.project),
            sha256=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(), FF='unused', SR=48000)
        env = dict(HOME=str(self.root), EDIT_QUEUE_RELEASE=release) if release else dict(HOME=str(self.root))
        spec = importlib.util.spec_from_file_location('test_reference', SOURCE)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(os.environ, env, clear=True), patch.dict(sys.modules, {'common': common, 'numpy': types.ModuleType('numpy')}):
            spec.loader.exec_module(module)
        return module

    def test_resolve_reuses_matching_live_bytes_without_writing_installed_tree(self):
        module = self.load()
        before = {str(p): p.read_bytes() for p in self.installed.rglob('*') if p.is_file()}
        with patch.object(module, 'find_mp4', side_effect=AssertionError('must reuse cached reference')):
            path, meta = module.resolve()
            self.assertEqual(module.resolve(), (path, meta))
        self.assertEqual(Path(path).read_bytes(), self.audio)
        self.assertTrue(Path(path).is_relative_to(self.root / '.cache'))
        self.assertEqual(before, {str(p): p.read_bytes() for p in self.installed.rglob('*') if p.is_file()})
        self.assertEqual(meta, self.meta)

    def test_mismatched_live_reference_is_not_adopted(self):
        module = self.load()
        self.live.write_bytes(b'different reference')
        with patch.object(module, 'find_mp4', return_value=None):
            with self.assertRaisesRegex(SystemExit, 'reference FLAC missing/changed'):
                module.resolve()
        self.assertFalse(Path(module.FLAC).exists())

    def test_corrupt_cache_is_replaced_from_verified_source(self):
        module = self.load()
        Path(module.DATA_DIR).mkdir(parents=True)
        Path(module.FLAC).write_bytes(b'corrupt')
        self.assertEqual(Path(module.resolve()[0]).read_bytes(), self.audio)

    def test_release_cannot_repin_fingerprint(self):
        module = self.load()
        with self.assertRaisesRegex(SystemExit, 'not an installed queue release'):
            module.pin('unused.mp4')
        self.assertEqual(json.loads((self.ref / 'reference.json').read_text()), self.meta)

    def test_regeneration_writes_only_external_cache(self):
        module = self.load()
        self.live.unlink()
        def render(args, **kwargs):
            Path(args[-1]).write_bytes(self.audio)
        with patch.object(module, 'find_mp4', return_value='fixture.mp4'), \
             patch.object(module.subprocess, 'run', side_effect=render), \
             patch.object(module, 'measure', return_value=self.meta):
            path, _ = module.resolve()
        self.assertEqual(Path(path).read_bytes(), self.audio)
        self.assertEqual([p.name for p in self.ref.iterdir()], ['reference.json'])

    def test_interactive_path_and_version_isolation(self):
        self.assertEqual(self.load(release='').FLAC, str(self.ref / 'muhammad_16x9_voice.flac'))
        self.assertNotEqual(self.load('a').FLAC, self.load('b').FLAC)


if __name__ == '__main__':
    unittest.main()

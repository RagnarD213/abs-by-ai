import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

import prompt_router

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('size_check', ROOT / 'scripts/rules/size-check.py')
sizes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sizes)


class RoutingTest(unittest.TestCase):
    def test_all_packs(self):
        prompt = ('video, AI shots, thumbnail, publish, ad, script, design, '
                  'handoff, deploy, client, calendar')
        result = prompt_router.route(prompt)
        self.assertLess(len(result.split()), 40)
        for name in prompt_router.ROUTES:
            self.assertIn(name + '.md', result)
            self.assertTrue((ROOT / 'Docs/rules' / (name + '.md')).is_file())

    def test_many_topics(self):
        prompt = ('Finalize the video, book the trip, design the client website, '
                  'edit long-form exercise demos, publish thumbnail images, '
                  'deploy, ad adaptations, contest handoff, marketing scripts.')
        for prefix in ('', 'Which rules apply? '):
            line = prompt_router.route(prefix + prompt)
            self.assertLess(len(line.split()), 40)
            self.assertEqual(len(line.splitlines()), 1)
            self.assertNotIn('book the trip', line)
            for name in prompt_router.ROUTES:
                self.assertIn(name + '.md', line)

    def test_no_match(self):
        p = subprocess.run([sys.executable, prompt_router.__file__],
                           input=json.dumps({'prompt': 'Compute 3+7.'}),
                           text=True, capture_output=True, check=True)
        self.assertEqual(p.stdout, '')

    def test_video(self):
        self.assertIn('video-editing.md', prompt_router.route('Edit this video'))

    def test_bytes_and_words(self):
        for path, limit in sizes.LIMITS.items():
            unit = b'a ' if path == 'AI_COORDINATION.md' else b'a'
            self.assertTrue(sizes.check(path, unit * limit))
            self.assertFalse(sizes.check(path, unit * limit + 'é'.encode()))


if __name__ == '__main__':
    unittest.main()

"""Run with python3 -B .claude/skills/_shared/smudge/test_check.py."""
from contextlib import redirect_stdout, redirect_stderr
import io
import json
from pathlib import Path
import tempfile
import unittest

import cv2
import numpy as np

from check import audit, main


class Check(unittest.TestCase):
    def setUp(self):
        self.plate = np.zeros((11, 17, 4), np.uint16)
        self.plate[:, :, :3] = 65535  # masked RGB does not count
        self.plate[8:, 4:11, 3] = 65535

    def test_precision_and_boundary(self):
        for dtype in (np.uint8, np.uint16):
            data = self.plate.astype(dtype)
            self.assertTrue(audit(data, first_allowed_row=8)['passed'])
            data[7, 5, 3] = 1  # attached to the product, still a defect
            data[1:3, 13, 3] = 1
            prior = data.copy()
            r = audit(data, first_allowed_row=8)
            self.assertFalse(r['passed'])
            self.assertEqual((r['pixels'], r['islands'], r['max_alpha']), (3, 2, 1))
            self.assertTrue(np.array_equal(data, prior))

    def test_irregular_safe_area(self):
        mask = np.zeros((11, 17), np.uint8)
        mask[8:, 4:11] = 255
        mask[7, 5] = 255
        self.plate[7, 5, 3] = 1  # approved feathering
        self.assertTrue(audit(self.plate, allowed=mask)['passed'])
        self.plate[10, 16, 3] = 8
        self.assertEqual(audit(self.plate, allowed=mask)['first_boxes'], [[16, 10, 1, 1, 1]])

    def test_bad_inputs(self):
        for im in (None, self.plate[:, :, :3], self.plate[:, :, 3], self.plate.astype(float)):
            with self.assertRaises(ValueError):
                audit(im, first_allowed_row=8)
        for r in (0, -1, 11, 18):
            with self.assertRaises(ValueError):
                audit(self.plate, first_allowed_row=r)
        for bad in (self.plate, np.zeros((2, 3), np.uint8), np.zeros((11, 17), np.uint8),
                    np.full((11, 17), 255, np.uint8), self.plate[:, :, 3] // 2):
            with self.assertRaises(ValueError):
                audit(self.plate, allowed=bad)
        self.plate[:, :, 3] = 0
        self.assertFalse(audit(self.plate, first_allowed_row=8)['passed'])
        self.assertTrue(audit(self.plate, first_allowed_row=8, allow_empty=True)['passed'])
        self.plate[0, 0, 3] = 1
        self.assertFalse(audit(self.plate, first_allowed_row=8, allow_empty=True)['passed'])

    def test_batch_fails_on_middle_frame_and_missing_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            files = [str(Path(tmp)/f'{i}.png') for i in range(3)]
            for i, path in enumerate(files):
                self.plate[0, 0, 3] = int(i == 1)
                self.assertTrue(cv2.imwrite(path, self.plate))
            out = io.StringIO()
            with redirect_stdout(out):
                self.assertEqual(main(['--first-allowed-row', '8'] + files), 1)
            self.assertEqual([json.loads(x)['pixels'] for x in out.getvalue().splitlines()], [0, 1, 0])
            with redirect_stderr(io.StringIO()):
                self.assertEqual(main(['--first-allowed-row', '8', files[0]+'.missing']), 2)


if __name__ == '__main__':
    unittest.main()

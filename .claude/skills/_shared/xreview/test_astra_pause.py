import datetime as dt
import unittest

import astra_pause as p


class PauseWindow(unittest.TestCase):
    def test_window(self):
        second = dt.timedelta(seconds=1)
        self.assertFalse(p.paused(p.SINCE - second))
        self.assertTrue(p.paused(p.SINCE))
        self.assertTrue(p.paused(p.UNTIL - second))
        self.assertFalse(p.paused(p.UNTIL))


if __name__ == '__main__':
    unittest.main()

"""Offline regression checks for the editor video-generation cost gate."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

VEO = Path(__file__).resolve().parents[1] / "veo" / "veo.py"


class ZeroCashTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name)
        (self.home / ".absbyai-google-api-budget.json").write_text('{"monthly_free_credits_usd":100}')
        self.env = dict(os.environ, HOME=str(self.home), GEMINI_API_KEY="fake-test-key")

    def cli(self, *args):
        return subprocess.run([sys.executable, str(VEO), *args], env=self.env,
                              capture_output=True, text=True, timeout=5)

    def test_all_routing_options_stay_in_flow(self):
        for flags in ((), ("--veo-only",), ("--subscription-failed", "unavailable"),
                      ("--api-request", "legacy override"), ("--said", "rush now")):
            with self.subTest(flags=flags):
                result = self.cli("route", *flags)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), "flow")

    def test_direct_commands_fail_even_with_legacy_offers(self):
        for args in (("google-api", str(self.home / "missing"), "A1"),
                     ("api", str(self.home / "missing"), "A1", "--paid-ok", "old approval"),
                     ("api", str(self.home / "missing"), "A1", "--rush", "rush now"),
                     ("google-budget", "--set", "100")):
            with self.subTest(args=args):
                result = self.cli(*args)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("ZERO_CASH_ONLY", result.stderr)
        self.assertFalse((self.home / "missing").exists())
        self.assertEqual(json.loads((self.home / ".absbyai-google-api-budget.json").read_text()),
                         {"monthly_free_credits_usd": 100})

    def test_commands_do_not_open_files_or_hit_network(self):
        spec = importlib.util.spec_from_file_location("tested_veo", VEO)
        veo = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(veo)
        with patch("builtins.open", side_effect=AssertionError("unexpected file read")), \
             patch("urllib.request.urlopen", side_effect=AssertionError("unexpected network request")):
            self.assertRaisesRegex(SystemExit, "ZERO_CASH_ONLY", veo.cmd_google_api, None)
            self.assertRaisesRegex(SystemExit, "ZERO_CASH_ONLY", veo.cmd_api, None)

    def test_historical_reporting_and_flow_status_still_work(self):
        self.assertIn("ZERO_CASH_ONLY", self.cli("google-budget").stdout)
        self.assertIn("0 Flow generations", self.cli("credits").stdout)
        self.assertEqual(self.cli("status", str(self.home / "flow-job")).returncode, 0)


if __name__ == "__main__":
    unittest.main()

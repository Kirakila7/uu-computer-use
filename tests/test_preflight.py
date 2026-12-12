import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts.preflight import ROOT, inspect


class PreviewChecks(unittest.TestCase):
    def test_complete_preview_blocks_installation(self):
        report = inspect(ROOT, "win32")
        self.assertEqual(report["missing"], [])
        self.assertEqual(report["exit_code"], 2)
        self.assertEqual(report["installation"], "BLOCKED")
        self.assertEqual(report["graphics_adapter"], "NOT_CHECKED")
        self.assertTrue(report["windows_host"])

    def test_missing_files_fail(self):
        with tempfile.TemporaryDirectory() as directory:
            report = inspect(Path(directory), "darwin")
            self.assertFalse(report["windows_host"])
            self.assertIn("docs/click-target.html", report["missing"])
            self.assertEqual(report["exit_code"], 1)

    def test_external_cwd_and_json(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, "-I", "-B", "-S", str(ROOT / "scripts/preflight.py"), "--json"],
                cwd=directory, stdout=subprocess.PIPE, check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(json.loads(result.stdout.decode()), inspect(ROOT, sys.platform))
            self.assertEqual(list(Path(directory).iterdir()), [])

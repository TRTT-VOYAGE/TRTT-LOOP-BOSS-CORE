import argparse
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import regression_test_runner as runner


class RegressionRunnerTests(unittest.TestCase):
    def test_fixed_command_uses_no_shell_and_repository_root(self):
        completed = subprocess.CompletedProcess(args=[], returncode=0, stdout="OK", stderr="")
        with patch.object(runner.subprocess, "run", return_value=completed) as execute:
            result = runner.run_regression_suite(runner.ROOT / "operations" / "tests", timeout=45)
        self.assertEqual(result["status"], "PASS")
        args, kwargs = execute.call_args
        self.assertEqual(args[0][1:4], ["-m", "unittest", "discover"])
        self.assertFalse(kwargs["shell"])
        self.assertEqual(kwargs["timeout"], 45)
        self.assertEqual(kwargs["cwd"], runner.ROOT)
        self.assertIn(str(runner.ROOT / "operations"), kwargs["env"]["PYTHONPATH"].split(__import__("os").pathsep))
        paths = kwargs["env"]["PYTHONPATH"].split(__import__("os").pathsep)
        self.assertIn(str(runner.ROOT), paths)
        self.assertIn(str(runner.ROOT / "engine" / "control-plane"), paths)
        self.assertIn(str(runner.ROOT / "engine" / "src"), paths)
        self.assertIn(str(runner.ROOT / "engine"), paths)

    def test_nonzero_exit_is_fail(self):
        completed = subprocess.CompletedProcess(args=[], returncode=2, stdout="", stderr="failure")
        with patch.object(runner.subprocess, "run", return_value=completed):
            result = runner.run_regression_suite(runner.ROOT / "operations" / "tests")
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["return_code"], 2)

    def test_timeout_is_reported(self):
        with patch.object(runner.subprocess, "run", side_effect=subprocess.TimeoutExpired("python", 10, output="partial")):
            result = runner.run_regression_suite(runner.ROOT / "operations" / "tests", timeout=10)
        self.assertEqual(result["status"], "TIMEOUT")
        self.assertIsNone(result["return_code"])

    def test_timeout_bounds_are_enforced(self):
        for value in (0, 901, True, "30"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                runner.run_regression_suite(runner.ROOT / "operations" / "tests", timeout=value)

    def test_rejects_directory_outside_repository(self):
        with self.assertRaises(ValueError): runner.run_regression_suite(Path("/tmp"))

    def test_rejects_path_traversal(self):
        with self.assertRaises(argparse.ArgumentTypeError): runner.validate_test_dir("../")

    def test_rejects_missing_directory(self):
        with self.assertRaises(argparse.ArgumentTypeError): runner.validate_test_dir("missing-test-folder-for-t54")


if __name__ == "__main__": unittest.main()

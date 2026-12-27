"""Offline compiler checks. The replay also tests real Lean output and declaration values."""

from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from verification.upstream.build_modules import build_modules, compile_file


class DependencyBuild(unittest.TestCase):
    def test_receipts_precede_dependents(self):
        graph = {"Top": ["L", "R"], "R": ["Base"], "L": ["Base"], "Base": []}
        recorded = {}

        def compile_one(name):
            self.assertTrue(all(dep in recorded for dep in graph[name]))
            return name.lower()

        for name, result in build_modules(graph, 2, compile_one):
            self.assertNotIn(name, recorded)
            recorded[name] = result
        self.assertEqual(recorded, {name: name.lower() for name in graph})

    def test_failed_import_stops_dependents(self):
        attempted = []

        def compile_one(name):
            attempted.append(name)
            raise SystemExit("compiler failed")

        with self.assertRaisesRegex(SystemExit, "compiler failed"):
            list(build_modules({"Proof": ["Base"], "Base": []}, 2, compile_one))
        self.assertEqual(attempted, ["Base"])

    @patch("verification.upstream.build_modules.subprocess.run")
    def test_successful_exit_with_placeholder_is_rejected(self, run):
        with tempfile.TemporaryDirectory() as tmp:
            obj = Path(tmp) / "Proof.olean"
            obj.touch()
            for msg in (b"warning: declaration uses `sorry`", b"declaration uses 'sorry'",
                        "warning: declaration uses `sorry `«Proof:2:36»`".encode(), b"sorryAx"):
                with self.subTest(message=msg), self.assertRaisesRegex(SystemExit, "Failure in Proof"):
                    run.return_value = subprocess.CompletedProcess([], 0, msg)
                    compile_file(tmp, "Proof", obj)
            run.return_value = subprocess.CompletedProcess([], 0, b"warning: unused variable")
            self.assertEqual(compile_file(tmp, "Proof", obj), "warning: unused variable")

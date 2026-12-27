"""Exercise the replay's file checks without downloading or compiling Lean."""

import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from verification.upstream import proof_inputs

with patch.dict(sys.modules, proof_inputs=proof_inputs):
    from verification import sourcebuild
    from verification.upstream import prepare


class VerificationFiles(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.build = self.root / "source-build"

    def test_interrupted_cache_index_can_be_rechecked_offline(self):
        def dependencies(_, existing, index):
            (index / "hashes").write_text("keys")
            if not existing:
                raise InterruptedError
            for name in ("math-roots", "graph.json", "cache.sha256"):
                (index / name).write_text("verified")

        with patch.object(prepare, "dependencies", dependencies):
            with self.assertRaises(InterruptedError):
                prepare.prepare_index(self.root, existing=False)
            self.assertFalse((self.root / "index").exists())
            prepare.prepare_index(self.root, existing=True)
            graph = self.root / "index/graph.json"
            self.assertEqual(graph.read_text(), "verified")

            graph.write_text("changed")
            with self.assertRaisesRegex(SystemExit, "Saved index mismatch in graph"):
                prepare.prepare_index(self.root, existing=True)
            self.assertEqual(graph.read_text(), "changed")

    def test_interrupted_index_can_be_rebuilt(self):
        def interrupted(_, index):
            (index / "hashes").write_text("partial")
            raise InterruptedError

        with patch.object(sourcebuild, "plan", interrupted), self.assertRaises(InterruptedError):
            sourcebuild.rebuild(self.root, self.build, 1)
        self.assertFalse((self.build / "index").exists())

        # Even if a killed process left a temporary directory, no outputs exist.
        (self.build / "abandoned-stage").mkdir()

        def complete(_, index):
            (index / "hashes").write_text("complete")

        with (
            patch.object(sourcebuild, "plan", complete),
            patch.object(sourcebuild, "sandbox", side_effect=InterruptedError),
            self.assertRaises(InterruptedError),
        ):
            sourcebuild.rebuild(self.root, self.build, 1, resume=True)
        self.assertEqual((self.build / "index/hashes").read_text(), "complete")

    def test_resume_cannot_replace_index_for_existing_objects(self):
        for output in ("libraries", "build"):
            with self.subTest(output=output):
                directory = self.root / ("stranded-" + output)
                (directory / output).mkdir(parents=True)
                with self.assertRaisesRegex(SystemExit, "without a source index"):
                    sourcebuild.rebuild(self.root, directory, 1, resume=True)

    @unittest.skipUnless(hasattr(os, "mkfifo"), "Requires named pipes")
    def test_manifest_rejects_special_files(self):
        os.mkfifo(self.root / "unexpected.olean")
        with self.assertRaisesRegex(SystemExit, "Unexpected file type"):
            proof_inputs.directory_digest(self.root)

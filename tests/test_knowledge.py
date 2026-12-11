"""Regression checks for knowledge discovery, provenance, and changed-package intake."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import knowledge


FAMILY = "approaches/periods/work/PER-proposal-family"
PROOF = "docs/proofs/enclosure.md"


def record(key, path=PROOF):
    return {
        "id": key,
        "family": "rational intervals",
        "target": "M2",
        "rung": "none",
        "evidence": "finite certificate",
        "statement": "The rational interval encloses twelve truncated values.",
        "delta": "The endpoints were independently recalculated for the twelve named indices.",
        "decision": "Use the enclosure for these indices.",
        "next": "Check the sign of the error for arbitrary indices.",
        "sources": [{"path": path, "locator": "Proposition 1"}],
        "depends_on": [],
        "supersedes": [],
    }


def dependency(key):
    return {"id": key, "revision": "a" * 40, "path": PROOF, "use": "Uses the rational endpoints."}


class CatalogTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.file(PROOF, "An independent derivation.\n")
        self.save(knowledge.LEGACY, [record("ENC-0001")])

    def file(self, path, contents):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(contents, encoding="utf-8")

    def save(self, path, records):
        self.file(path, json.dumps(records, ensure_ascii=False))

    def run_cli(self, *arguments):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = knowledge.main(arguments, root=self.root)
        return code, out.getvalue(), err.getvalue()

    def ok(self, *arguments):
        code, out, err = self.run_cli(*arguments)
        self.assertEqual(code, 0, err)
        return out

    def fails(self, message, *arguments):
        code, out, err = self.run_cli(*arguments)
        self.assertNotEqual(code, 0, out)
        self.assertIn(message, err)

    def git(self, *args):
        return subprocess.run(
            ["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
             "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
            cwd=self.root, check=True, capture_output=True, text=True,
        ).stdout

    def baseline(self):
        self.git("init", "--quiet")
        self.git("add", ".")
        self.git("commit", "--quiet", "-m", "Fixture baseline")
        return self.git("rev-parse", "HEAD").strip()

    def test_find_show_and_revision_impact(self):
        old = record("ENC-0001")
        old["family"] = "Euler moment"
        derived = record("DET-LIFT")
        derived["depends_on"] = [dependency(old["id"])]
        later = record("DET-USE")
        later["depends_on"] = [dependency(derived["id"])]
        changed = record("ENC-REFINED")
        changed["supersedes"] = [old["id"]]
        self.save(knowledge.LEGACY, [old, derived, later, changed])

        single = self.ok("find", "EuLeR", "truncat")
        self.assertIn("ENC-0001", single)
        self.assertNotIn("DET-LIFT", single)
        self.assertIn("replacement recorded by ENC-REFINED", single)
        self.assertIn("No matching records", self.ok("find", "Euler", "unrelated"))
        self.assertEqual(len(self.ok("find").splitlines()), 4)
        status, detail, notice = self.run_cli("show", old["id"])
        self.assertEqual(status, 0, notice)
        self.assertEqual(json.loads(detail), old)
        self.assertIn("Replacement recorded by ENC-REFINED", notice)
        impact = self.ok("impact", old["id"])
        self.assertIn("Transitive dependent claims: DET-LIFT, DET-USE", impact)
        self.assertIn("Later replacements: ENC-REFINED", impact)
        self.assertIn("Directly supersedes: ENC-0001", self.ok("impact", changed["id"]))
        self.fails("unknown record", "show", "UNLISTED")

    def test_bad_shape_and_self_promotion(self):
        for field, invalid, message in (
            ("evidence", "accepted", "unknown evidence label"),
            ("target", "M6", ".target"),
            ("rung", 1, ".rung"),
            ("id", "../escape", "invalid stable ID"),
            ("statement", "  ", "nonempty text"),
            ("sources", [], "evidence source"),
            ("depends_on", {}, "expected an array"),
            ("supersedes", "ENC-0002", "expected an array"),
            ("review_status", "validated", "unexpected fields"),
        ):
            with self.subTest(field=field):
                self.save(knowledge.LEGACY, [dict(record("ENC-0001"), **{field: invalid})])
                self.fails(message, "check")
        missing = record("ENC-0001")
        del missing["next"]
        self.save(knowledge.LEGACY, [missing])
        self.fails("missing fields ['next']", "check")
        self.file(knowledge.LEGACY, '[{"id":"ONE","id":"TWO"}]')
        self.fails("duplicate JSON key", "check")

    def test_lookup_during_a_proof_move_and_incomplete_record(self):
        proof = FAMILY + "/proof.md"
        moved = FAMILY + "/corrected.md"
        self.file(proof, "The proof being corrected.\n")
        source = record("MOVING", proof)
        manifest = FAMILY + "/knowledge.json"
        self.save(manifest, [source])
        consumer = record("USES-MOVING")
        consumer["depends_on"] = [dependency("MOVING")]
        other = record("INDEPENDENT")
        self.save(knowledge.LEGACY, [other, consumer])
        self.ok("check")
        (self.root / proof).rename(self.root / moved)
        self.save(manifest, [source, {"id": "UNFINISHED"}])

        for command, query in (("show", "INDEPENDENT"), ("find", "INDEPENDENT"),
                               ("show", "MOVING"), ("impact", "MOVING")):
            with self.subTest(command=command, query=query):
                code, output, notice = self.run_cli(command, query)
                self.assertEqual(code, 0, notice)
                self.assertIn("partial", notice)
                self.assertIn("(MOVING)", notice)
                self.assertIn(proof, notice)
                self.assertIn("(UNFINISHED)", notice)
                if command == "show":
                    self.assertEqual(json.loads(output)["id"], query)
                elif command == "impact":
                    self.assertIn("Transitive dependent claims: USES-MOVING", output)
                else:
                    self.assertIn("INDEPENDENT", output)
        self.fails("missing file", "check", "--pins")
        self.save(manifest, [{"id": "MOVING"}])
        code, output, notice = self.run_cli("impact", "MOVING")
        self.assertEqual(code, 0, notice)
        self.assertIn("partial", notice)
        self.assertIn("Transitive dependent claims: USES-MOVING", output)
        self.assertIn("Directly supersedes: unknown", output)
        self.save(manifest, [record("MOVING", moved)])
        self.ok("check")

    def test_duplicate_fails_only_affected_lookups(self):
        origin = record("ORIGIN")
        first = record("DUPLICATE")
        first["depends_on"] = [dependency("ORIGIN")]
        self.save(knowledge.LEGACY, [origin, first, {"id": "DUPLICATE"}, record("OTHER")])
        code, output, notice = self.run_cli("show", "OTHER")
        self.assertEqual(code, 0, notice)
        self.assertEqual(json.loads(output)["id"], "OTHER")
        self.assertIn("duplicate ID", notice)
        self.assertIn("partial", notice)
        self.ok("find", "OTHER")
        self.ok("impact", "OTHER")
        for command, key in (("show", "DUPLICATE"), ("find", "DUPLICATE"), ("impact", "ORIGIN")):
            with self.subTest(command=command):
                self.fails("ambiguous record IDs affect this lookup", command, key)

    def test_sources_exist_with_locator_and_belong_to_package(self):
        proof = FAMILY + "/replay.py"
        self.file(proof, "raise RuntimeError('catalog checks must never execute this file')\n")
        manifest = FAMILY + "/knowledge.json"
        item = record("PER-MOMENTS")
        self.save(manifest, [item])
        self.fails("must belong to this package", "check")
        for name, message in ((manifest, "own evidence"), (FAMILY + "/missing.py", "missing file"),
                              ("../outside.txt", "safe repository-relative"), ("C:/outside", "safe repository-relative")):
            with self.subTest(path=name):
                self.save(manifest, [record("PER-MOMENTS", name)])
                self.fails(message, "check")
        item["sources"] = [{"path": proof, "locator": " "}]
        self.save(manifest, [item])
        self.fails(".locator", "check")
        item = record("PER-MOMENTS", proof)
        self.save(manifest, [item])
        self.assertIn("2", self.ok("check"))
        item["sources"].append(item["sources"][0])
        self.save(manifest, [item])
        self.fails("duplicate evidence source", "check")

    def test_edges_and_stable_ids(self):
        a, b = record("A"), record("B")
        self.save(knowledge.LEGACY, [a, a])
        self.fails("duplicate ID", "check")
        a["depends_on"] = [dependency("X")]
        self.save(knowledge.LEGACY, [a])
        self.fails("unknown predecessor", "check")
        for code in ("deadbee", "g" * 40):
            with self.subTest(revision=code):
                a["depends_on"] = [dict(dependency("B"), revision=code)]
                self.save(knowledge.LEGACY, [a, b])
                self.fails("40-hex", "check")
        a["depends_on"] = [dependency("B"), dependency("B")]
        self.save(knowledge.LEGACY, [a, b])
        self.fails("duplicate dependency", "check")
        a["depends_on"] = [dependency("B")]
        a["supersedes"] = ["B"]
        self.save(knowledge.LEGACY, [a, b])
        self.ok("check")
        a["supersedes"] = ["B", "B"]
        self.save(knowledge.LEGACY, [a, b])
        self.fails("duplicate supersession", "check")
        a["supersedes"] = []
        for key in ("depends_on", "supersedes"):
            with self.subTest(edge=key):
                b[key] = [dependency("A")] if key == "depends_on" else ["A"]
                self.save(knowledge.LEGACY, [a, b])
                self.fails("cycle in predecessors", "check")
                b[key] = []

    def test_pins_verify_exact_historical_file_and_object_type(self):
        old, consumer = record("SOURCE"), record("USES")
        first = self.baseline()
        path = "docs/proofs/later [version].md"
        self.file(path, "A proposition added after the first revision.\n")
        self.git("add", "docs/proofs")
        self.git("commit", "--quiet", "-m", "Add the cited proposition")
        second = self.git("rev-parse", "HEAD").strip()
        blob = self.git("rev-parse", f"{second}:{path}").strip()
        dep = dict(dependency(old["id"]), path=path, revision=first)
        consumer["depends_on"] = [dep]
        self.save(knowledge.LEGACY, [old, consumer])
        self.ok("check")
        self.fails("missing historical path", "check", "--pins")
        dep["revision"] = second
        self.save(knowledge.LEGACY, [old, consumer])
        (self.root / path).unlink()
        self.assertIn("Historical dependency commits", self.ok("check", "--pins"))
        dep["revision"] = "f" * 40
        self.save(knowledge.LEGACY, [old, consumer])
        self.fails("unavailable locally", "check", "--pins")
        dep["revision"] = blob
        self.save(knowledge.LEGACY, [old, consumer])
        self.fails("expected a commit", "check", "--pins")
        dep["revision"], dep["path"] = second, "docs/proofs"
        self.save(knowledge.LEGACY, [old, consumer])
        self.fails("not a regular file", "check", "--pins")
        dep["path"] = "../outside"
        self.save(knowledge.LEGACY, [old, consumer])
        self.fails("safe repository-relative", "check")

    def test_new_or_modified_packages_require_record_only_while_present(self):
        old = FAMILY + "/old.md"
        self.file(old, "Historical uncatalogued note\n")
        base = self.baseline()
        self.ok("check", "--base", base)
        self.file(old, "Altered historical note\n")
        self.fails("requires knowledge.json", "check", "--base", base)
        (self.root / old).unlink()
        self.ok("check", "--base", base)
        new = "approaches/enclosures/work/ENC-proposal-new"
        proof = new + "/proof.md"
        self.file(proof, "Untracked new evidence\n")
        self.fails("requires knowledge.json", "check", "--base", base)
        self.save(new + "/knowledge.json", [record("ENC-NEW", proof)])
        self.ok("check", "--base", base)
        self.git("add", new)
        self.ok("check", "--base", base)
        self.fails("rev-parse failed", "check", "--base", "missing-revision")
        self.fails("nonempty Git revision", "check", "--base", "")

    def test_an_unrelated_upstream_claim_survives_a_parallel_branch_check(self):
        fork = self.baseline()
        self.git("checkout", "--quiet", "-b", "upstream-change")
        self.save(knowledge.LEGACY, [record("ENC-0001"), record("UPSTREAM-RESULT")])
        self.git("add", knowledge.LEGACY)
        self.git("commit", "--quiet", "-m", "Index unrelated upstream result")
        self.git("checkout", "--quiet", "-b", "parallel-research", fork)
        self.file("docs/parallel.md", "Separate administrative change\n")
        self.git("add", "docs/parallel.md")
        self.git("commit", "--quiet", "-m", "Independent work")
        self.assertIn(fork, self.ok("check", "--base", "upstream-change"))
        self.file(FAMILY + "/proof.md", "New work still needs its own claim record\n")
        self.fails("requires knowledge.json", "check", "--base", "upstream-change")

    def test_removed_records_remain_discoverable_across_package_moves(self):
        proof = FAMILY + "/proof.md"
        self.file(proof, "Enclosure proof.\n")
        self.save(FAMILY + "/knowledge.json", [record("PER-MOMENTS", proof)])
        base = self.baseline()
        shutil.rmtree(self.root / FAMILY)
        self.fails("removed stable ID 'PER-MOMENTS'", "check", "--base", base)
        self.save(knowledge.LEGACY, [record("ENC-0001"), record("PER-MOMENTS")])
        self.ok("check", "--base", base)
        self.save(knowledge.LEGACY, [record("PER-MOMENTS")])
        self.fails("removed stable ID 'ENC-0001'", "check", "--base", base)

    def test_last_seed_can_move_to_an_owned_package(self):
        first = self.baseline()
        proof = FAMILY + "/proof.md"
        self.file(proof, "The former seed now has an owned source.\n")
        self.save(knowledge.LEGACY, [])
        manifest = FAMILY + "/knowledge.json"
        self.save(manifest, [record("ENC-0001", proof)])
        self.ok("check", "--base", first)
        self.git("add", ".")
        self.git("commit", "--quiet", "-m", "Move the final seed")
        self.save(knowledge.LEGACY, [record("NEXT-SEED")])
        self.ok("check", "--base", "HEAD")
        self.save(manifest, [])
        self.fails("nonempty JSON array", "check")

    def test_script_entry_point_discovers_its_root(self):
        script = self.root / "scripts" / "knowledge.py"
        script.parent.mkdir()
        shutil.copyfile(knowledge.__file__, script)
        item = record("ENC-0001")
        item["family"] = "Catalan and π²"
        self.save(knowledge.LEGACY, [item])
        result = subprocess.run([sys.executable, "-B", str(script), "show", "ENC-0001"],
                                capture_output=True, encoding="utf-8", check=True,
                                env={**os.environ, "PYTHONIOENCODING": "ascii"})
        self.assertEqual(json.loads(result.stdout), item)


if __name__ == "__main__":
    unittest.main()

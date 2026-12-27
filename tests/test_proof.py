"""Fast checks for the Lean review paths. Actual type checking belongs to Lean."""

from pathlib import Path
import json
import re
import unittest

from verification.upstream.proof_inputs import (
    BASE_MODULES, EXTERNAL, IMPORT, LEAN, MAIN_MODULES, PINS, modules,
)

APPROX_MODULES = modules("Approximation")
ROOT = LEAN.parent
CHECKS = ROOT / "verification"


def source(name):
    return (LEAN / (name + ".lean")).read_text(encoding="utf-8")


class ProofLayout(unittest.TestCase):
    def test_guide_lists_each_proof_file(self):
        guide = (LEAN / "README.md").read_text(encoding="utf-8")
        for path in LEAN.rglob("*.lean"):
            self.assertIn(f"({path.relative_to(LEAN).as_posix()})", guide, f"Missing guide entry for {path.name}")

    def test_no_stray_proof_files(self):
        roots = ("CatalanTranscendence", "WeightTwo", "Approximation", "Examples/Dirichlet",
                 "Examples/FiniteSums", "Examples/NearFraction")
        files = {p.relative_to(LEAN).as_posix()[:-5] for p in LEAN.rglob("*.lean")}
        self.assertEqual(set(modules(*roots)), files)
        for name in sorted(files):
            with self.subTest(module=name):
                body = source(name)
                self.assertNotRegex(body, r"(?m)^\s*#(?:print|check|eval)\b")
                self.assertNotRegex(body, r"(?m)^\s*(?:axiom|sorry|admit)\b")

    def test_public_targets_are_reachable(self):
        # Only the isolated verifier checks the types. Catch misrouted files in normal CI.
        for spec, names in [
            ("Specification", MAIN_MODULES),
            ("approximation/Specification", APPROX_MODULES),
            ("finite/Specification", modules("Examples/FiniteSums")),
        ]:
            with self.subTest(spec=spec):
                expected = (CHECKS / (spec + ".lean")).read_text(encoding="utf-8")
                imports = IMPORT.findall(expected)
                self.assertTrue(imports and all(n.startswith("Mathlib.") for n in imports))
                targets = re.findall(r"^theorem (?:Expected\.)?(\w+) ", expected, re.M)
                self.assertTrue(targets)
                audit = (CHECKS / spec).with_name("Audit.lean").read_text(encoding="utf-8")
                declaration = re.search(r"(?:def targets := |`CatalanTranscendence )#\[(.*?)\]",
                                        audit, re.S)
                self.assertIsNotNone(declaration)
                self.assertCountEqual(targets, re.findall(r"`(\w+)", declaration[1]))
                found = [t for mod in names for t in re.findall(r"^theorem (\w+)", source(mod), re.M)]
                for t in targets:
                    self.assertEqual(found.count(t), 1, t)

    def test_separate_proof_branches(self):
        self.assertIn("Lindemann", BASE_MODULES)
        self.assertNotIn("FixedLoop/Core", modules("Lindemann"))
        self.assertNotIn("Lindemann", modules("FixedLoop/Core"))
        self.assertNotIn("Lindemann", modules("WeightTwo"))
        self.assertNotIn("FixedLoop/Core", modules("Approximation/Membership"))
        self.assertNotIn("Lindemann", modules("Approximation/OneVariable"))
        self.assertNotIn("WeightTwo", BASE_MODULES + APPROX_MODULES)
        self.assertNotIn("Approximation", MAIN_MODULES)
        for name in MAIN_MODULES:
            for imported in IMPORT.findall(source(name)):
                self.assertFalse(imported.startswith(("Examples.", "upstream.WithOpenAI",
                                                      "OAI.NumberTheory.Transcendence.Proofs.")))

    def test_mathlib_only_modules(self):
        for mod in modules("FixedLoop/Series", "FixedLoop/Transfer", "FixedLoop/Coefficients",
                           "Lindemann", "WeightTwo/Derivation", "WeightTwo/Dilogarithm",
                           "Approximation/Exponent", "Examples/NearFraction", "Examples/Character"):
            for imported in IMPORT.findall(source(mod)):
                self.assertNotIn(imported.split(".")[0], EXTERNAL, f"{mod} imports {imported}")

    def test_lake_and_replay_agree_on_versions(self):
        self.assertEqual((ROOT / "lean-toolchain").read_text().strip(),
                         "leanprover/lean4:v" + PINS["lean"]["version"])
        packages = json.loads((ROOT / "lake-manifest.json").read_text())["packages"]
        repos = PINS["repositories"]
        prefix = "ak/.lake/packages/"
        expected = {k[len(prefix):]: v["commit"] for k, v in repos.items() if k.startswith(prefix)}
        self.assertEqual({entry["name"]: entry["rev"] for entry in packages}, expected)
        self.assertIn(f'rev = "{expected["mathlib"]}"', (ROOT / "lakefile.toml").read_text())

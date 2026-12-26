"""Stage the six approximation theorems for Lean's Comparator."""
import argparse
import os
from pathlib import Path
import sys

from extra import HERE, PROOF, directory_digest, require
from prove import ADDITIONAL
from check import VELOCITY

sys.path.insert(0, str(PROOF / "comparator"))
from stage import MODULES, stage, statement_fixture


def approximation(destination, cfg):
    statement_fixture(destination, cfg, HERE / "Specification.lean",
                      "5bcffacf1cd448a7846b2feb62bfb9e554e980e080265f88f7d4d8ed982ccc60", 6)
    return "import Approximation\n", MODULES + ["Membership", "Approximation"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="the base input layout in comparator/README.md")
    parser.add_argument("extra", type=Path, help="additional libraries and proof objects")
    parser.add_argument("checked", type=Path, help="output from prove.py")
    parser.add_argument("out", type=Path, help="new directory for the staged project")
    args = parser.parse_args()
    os.umask(0o077)
    require(directory_digest(args.extra.resolve()) == ADDITIONAL, "Incorrect additional object tree")
    # run.sh mounts the overlay read-only at /extra. Its internal symlinks
    # resolve to the same /pkgs and /built roots as in the two Lean checks.
    stage(args.inputs.resolve(), VELOCITY / "Challenge", args.checked.resolve() / "solution",
          args.out.resolve(), approximation, {
              "Mathlib": "/extra/packages/mathlib/.lake/build/lib/lean/Mathlib",
              "OAI": "/extra/proof/OAI",
          })

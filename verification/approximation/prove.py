"""Build the sharp approximation results on top of the fixed-loop proof."""
import argparse
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

import extra
from extra import HERE
from check import checked_inputs, checker, compile_lean, configure_process, replay
from proof_inputs import BASE_MODULES, LIBS, directory_digest, require, sandbox

ADDITIONAL = (5168, "9b0de7df1dbc2677f7e2f1a2e2ac5b3a3a6f9851c533d674ed8f20fb70bd43c3")


def illustration(root, tmp, packages):
    """The fraction in the introduction can be checked with just Mathlib."""
    libs = [(packages, "/pkgs")]
    dest = tmp / "illustration"
    dest.mkdir()
    compile_lean(root, dest, libs, LIBS, "FixedLoop/Series")
    compile_lean(root, dest, libs + [(dest, "/example")], "/example:" + LIBS, "Examples/NearFraction")
    sandbox(root, tmp / "example-check", libs + [(dest, "/example")],
            dict(LEAN_PATH="/example:" + LIBS), "leanchecker", "-v", "FixedLoop.Series", "Examples.NearFraction")


def verify(args, tmp):
    root, checked = args.work.resolve(), args.checked.resolve()
    base, packages = checked_inputs(root, checked)
    index, objects = tmp / "index", args.extra.resolve()
    extra.plan(root, base, index)
    if not args.recheck_built:
        require(not objects.exists(), "Use a fresh directory or --recheck-built")
        extra.build(root, packages, base / "build", index, objects, args.jobs)
    require(not objects.is_symlink() and directory_digest(objects) == ADDITIONAL,
            "Supplementary object manifest mismatch")
    gates = checker(root, tmp, [(packages, "/pkgs")], HERE, "Approximation")
    illustration(root, tmp, packages)
    # Copy only the objects used by the main theorem, leaving out the weight-two branch.
    sol = tmp / "solution"
    sol.mkdir()
    for module in BASE_MODULES:
        obj = module + ".olean"
        (sol / obj).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(checked / "solution" / obj, sol / obj)
    mounts = [(packages, "/pkgs"), (base / "build", "/built"), (objects, "/extra")]
    proof = mounts + [(sol, "/solution")]
    search = LIBS.replace("/pkgs/", "/extra/packages/") + ":/extra/proof:/solution"
    for name in extra.APPROX_MODULES:
        if name not in BASE_MODULES:
            compile_lean(root, sol, proof, search, name)
    replay(root, tmp, proof + gates, search, args.output)
    print("PASS: six closed statements, both replays.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="the fixed-loop check.py work directory")
    parser.add_argument("checked", type=Path, help="the fixed-loop check.py --output directory")
    parser.add_argument("extra", type=Path, help="directory for the additional modules")
    parser.add_argument("--jobs", type=int, choices=range(1, 33), default=2)
    parser.add_argument("--recheck-built", action="store_true", help="verify and reuse the additional objects")
    parser.add_argument("--output", type=Path, help="new directory for the checked statements and solution")
    args = parser.parse_args()
    require(not args.output or not args.output.exists(), "Output directory must be new")
    configure_process()
    with TemporaryDirectory(prefix="approximation-", dir=args.work.resolve()) as tmp:
        verify(args, Path(tmp))

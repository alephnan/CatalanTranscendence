"""Check the finite-sums example after the main verification. Linux x86-64."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PROOF = HERE.parent
sys.path.insert(0, str(PROOF))
from check import (LIBS, build_checker, checked_inputs, compare_manifests, compile_lean,
                   configure_process, require, sandbox)


def verify(work, checked, tmp):
    base, packages = checked_inputs(work, checked)
    libs = [(packages, "/pkgs")]
    proof = libs + [(base / "build", "/built"), (checked / "solution", "/solution")]
    path = LIBS + ":/built:/solution"

    spec, example = tmp / "spec", tmp / "example"
    compile_lean(work, spec, libs, LIBS, "Specification", src=HERE / "Specification.lean")
    compile_lean(work, example, proof, path, "Examples/FiniteSums")
    judge = build_checker(work, tmp, HERE)
    mounts = proof + [(judge, "/judge"), (example, "/example")]
    environment = dict(LEAN_PATH="/spec:/example:" + path)

    # Test the two endpoints separately, always against the same real proof.
    original = (HERE / "Specification.lean").read_text()
    for label, old, new in [
        ("strict coefficient bound", "∃ j ≤ n", "∃ j < n"),
        ("missing highest term", "Finset.range (n + 1)", "Finset.range n"),
    ]:
        require(original.count(old) == 1, f"Update the {label} control")
        altered = tmp / "Specification.lean"
        altered.write_text(original.replace(old, new))
        dest = tmp / label
        compile_lean(work, dest, libs, LIBS, "Specification", src=altered)
        try:
            sandbox(work, tmp / "control", mounts + [(dest, "/spec")], environment,
                    "/judge", "kernel", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        except subprocess.CalledProcessError as error:
            require("wrong statement: CatalanTranscendence.catalan_finite_sums" in error.stdout,
                    f"Unexpected failure for {label}: {error.stdout}")
            print("Rejected", label, flush=True)
        else:
            raise SystemExit(f"Accepted altered statement: {label}")

    for mode in ("kernel", "lean4lean"):
        print("Starting", mode, flush=True)
        sandbox(work, tmp / mode, mounts + [(spec, "/spec")], environment,
                "/judge", mode)
    compare_manifests(tmp)
    print("PASS finite sums, Mathlib-only statement and both replays.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="main check.py work directory")
    parser.add_argument("checked", type=Path, help="saved --output of the main check")
    args = parser.parse_args()
    configure_process()
    with tempfile.TemporaryDirectory(prefix="check-example-", dir=args.work.resolve()) as out:
        verify(args.work.resolve(), args.checked.resolve(), Path(out))

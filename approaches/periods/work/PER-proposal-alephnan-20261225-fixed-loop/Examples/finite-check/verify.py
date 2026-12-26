"""Check the finite-sums example after the main source build. Linux x86-64."""
import argparse
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PROOF = HERE.parents[1]
sys.path.insert(0, str(PROOF))
from check import (LIBS, check_upstream, compare_manifests, directory_digest,
                   one_object, require, sandbox, sha)
from sourcebuild import REFERENCE, plan


def verify(work, checked, tmp):
    # Recheck the completed, private --from-source tree. Mount it read only.
    source = work / "source-build"
    objects = checked / "solution"
    require(directory_digest(objects) == (
        7, "257e49b363ea320c808f6f84b3c15af364420de3c041bede9a5b7f62370644fb"),
        "Use the saved proof objects from the main check")
    index = tmp / "index"
    index.mkdir()
    plan(work, index)
    require(directory_digest(index) == directory_digest(source / "index"), "Source inputs changed")
    require(directory_digest(source / "libraries/packages") == (23250, REFERENCE),
            "Library outputs do not match the pinned release")
    check_upstream(source / "build", set(json.loads((index / "graph.json").read_text())))
    libs = [(source / "libraries/packages", "/pkgs")]
    proof = libs + [(source / "build", "/built"), (objects, "/solution")]
    path = LIBS + ":/built:/solution"

    def compile_one(src, dest, mounts, search):
        name = src.stem
        sandbox(work, dest, mounts + [(src, "/project/" + src.name)],
                dict(LEAN_PATH=search), "lean", "-j1", "-s65536", "-DwarningAsError=true",
                "-R", "/project", "-o", f"/out/{name}.olean", "/project/" + src.name)
        print(name, sha(one_object(dest, name)), flush=True)

    spec, example, checker = tmp / "spec", tmp / "example", tmp / "check"
    compile_one(HERE / "Specification.lean", spec, libs, LIBS)
    compile_one(HERE.parent / "FiniteSums.lean", example, proof, path)
    sandbox(work, checker, [(work / "checker", "/checker"),
                            (PROOF / "ProofAudit.lean", "/project/ProofAudit.lean"),
                            (PROOF / "build_checker.py", "/project/build_checker.py"),
                            (HERE / "Audit.lean", "/project/Audit.lean")],
            dict(LEAN_PATH="/out"), "python3", "-I", "-B", "/project/build_checker.py")
    mounts = proof + [(checker / "judge", "/judge"), (example, "/example")]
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
        compile_one(altered, dest, libs, LIBS)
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
    parser.add_argument("work", type=Path, help="main --from-source work directory")
    parser.add_argument("checked", type=Path, help="saved --output of the main check")
    args = parser.parse_args()
    os.umask(0o077)
    lo, hi = resource.getrlimit(resource.RLIMIT_STACK)
    if lo != resource.RLIM_INFINITY:
        new = max(lo, 128 << 20)
        resource.setrlimit(resource.RLIMIT_STACK, (min(new, hi) if hi != resource.RLIM_INFINITY else new, hi))
    with tempfile.TemporaryDirectory(prefix="check-example-", dir=args.work.resolve()) as out:
        verify(args.work.resolve(), args.checked.resolve(), Path(out))

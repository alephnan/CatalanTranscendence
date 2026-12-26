"""Build the sharp approximation results on top of the fixed-loop proof."""
import argparse
import json
import os
from pathlib import Path
import resource
import shutil
from tempfile import TemporaryDirectory

import extra
from extra import HERE, PROOF
from check import check_upstream, compare_manifests, one_object
from proof_inputs import LIBS, directory_digest, require, sandbox, sha
from replay import inputs
from sourcebuild import rebuild

SOLUTION = (7, "257e49b363ea320c808f6f84b3c15af364420de3c041bede9a5b7f62370644fb")
ADDITIONAL = (7953, "5b7c0366f78447775df1c5a7880f9ddef4c29f63785742186dbfde8fe9c855ae")


def prepare(root, checked, jobs, from_source):
    if from_source:
        base = root / "source-build"
        # Recompute the source index and validate the completed library receipts.
        rebuild(root, base, jobs, resume=True)
        packages = base / "libraries/packages"
        graph = set(json.loads((base / "index/graph.json").read_text()))
    else:
        base = root
        packages = base / "cachebuilt/.lake/packages"
        graph = inputs(base)
    check_upstream(base / "build", graph)
    require(directory_digest(checked / "solution") == SOLUTION, "Expected the fixed-loop solution")
    return base, packages


def compile_one(root, name, dest, mounts, search, tmp):
    out = tmp / "compile" / name
    sandbox(root, out, mounts + [(HERE / (name + ".lean"), f"/project/{name}.lean")],
            dict(LEAN_PATH=search), "lean", "-j2", "-s65536", "-DwarningAsError=true",
            "-R", "/project", "-o", f"/out/{name}.olean", f"/project/{name}.lean")
    obj = one_object(out, name)
    obj.rename(dest / obj.name)
    print(f"Compiled {name}", flush=True)


def checker(root, tmp, packages):
    libs = [(packages, "/pkgs")]
    checkdir = tmp / "checker"
    sandbox(root, checkdir, [(root / "checker", "/checker"), (HERE / "Audit.lean", "/project/Audit.lean"),
            (PROOF / "ProofAudit.lean", "/project/ProofAudit.lean"),
            (PROOF / "build_checker.py", "/project/build_checker.py")],
            dict(LEAN_PATH="/out"), "python3", "-I", "-B", "/project/build_checker.py")
    stmt = tmp / "statement"
    stmt.mkdir()
    compile_one(root, "Specification", stmt, libs, LIBS, tmp)
    gates = [(checkdir / "judge", "/judge"), (stmt, "/statement")]
    sandbox(root, tmp / "controls", libs + gates + [(HERE / "controls.py", "/project/controls.py"),
            (HERE / "Specification.lean", "/project/Specification.lean")], dict(LEAN_PATH=LIBS),
            "python3", "-I", "-B", "/project/controls.py")
    return gates


def illustration(root, tmp, packages):
    """The fraction in the introduction can be checked with just Mathlib."""
    libs = [(packages, "/pkgs")]
    dest = tmp / "illustration"
    dest.mkdir()
    compile_one(root, "NearFraction", dest, libs, LIBS, tmp)
    sandbox(root, tmp / "example-check", libs + [(dest, "/example")],
            dict(LEAN_PATH="/example:" + LIBS), "leanchecker", "-v", "NearFraction")


def verify(args, tmp):
    root, checked = args.work.resolve(), args.checked.resolve()
    base, packages = prepare(root, checked, args.jobs, args.from_source)
    index, objects = tmp / "index", args.extra.resolve()
    extra.plan(root, base, index)
    if not args.recheck_built:
        require(not objects.exists(), "Use a fresh directory or --recheck-built")
        extra.build(root, packages, base / "build", index, objects, args.jobs)
    require(not objects.is_symlink() and directory_digest(objects) == ADDITIONAL,
            "Supplementary object manifest mismatch")
    gates = checker(root, tmp, packages)
    illustration(root, tmp, packages)
    # Copy only the five core objects. No historical challenge or velocity inputs.
    sol = tmp / "solution"
    sol.mkdir()
    old = checked / "solution"
    shutil.copytree(old / "FixedLoop", sol / "FixedLoop")
    shutil.copyfile(old / "CatalanTranscendence.olean", sol / "CatalanTranscendence.olean")
    mounts = [(packages, "/pkgs"), (base / "build", "/built"), (objects, "/extra")]
    proof = mounts + [(sol, "/solution")]
    search = LIBS.replace("/pkgs/", "/extra/packages/") + ":/extra/proof:/solution"
    for name in ("Membership", "Approximation"):
        compile_one(root, name, sol, proof, search, tmp)
    print("Statement object SHA-256:", sha(tmp / "statement/Specification.olean"), flush=True)
    print("Solution object manifest:", *directory_digest(sol), flush=True)
    for mode in ("kernel", "lean4lean"):
        sandbox(root, tmp / mode, proof + gates, dict(LEAN_PATH="/statement:" + search), "/judge", mode)
    manifest = compare_manifests(tmp)
    if args.output:
        args.output.mkdir()
        (args.output / "declarations.jsonl").write_bytes(manifest)
        shutil.copytree(sol, args.output / "solution")
        shutil.copytree(tmp / "statement", args.output / "statement")
    print("PASS: six closed statements, both replays.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="the fixed-loop check.py work directory")
    parser.add_argument("checked", type=Path, help="the fixed-loop check.py --output directory")
    parser.add_argument("extra", type=Path, help="directory for the 447 additional modules")
    parser.add_argument("--jobs", type=int, choices=range(1, 33), default=2)
    parser.add_argument("--from-source", action="store_true", help="use a completed library source build")
    parser.add_argument("--recheck-built", action="store_true", help="verify and reuse the additional objects")
    parser.add_argument("--output", type=Path, help="new directory for the checked statements and solution")
    args = parser.parse_args()
    require(not args.output or not args.output.exists(), "Output directory must be new")
    os.umask(0o077)
    low, high = resource.getrlimit(resource.RLIMIT_STACK)
    if low != resource.RLIM_INFINITY and low < 134217728:
        resource.setrlimit(resource.RLIMIT_STACK, (134217728, high))
    with TemporaryDirectory(prefix="approximation-", dir=args.work.resolve()) as tmp:
        verify(args, Path(tmp))

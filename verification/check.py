"""Build and replay the eleven closed statements, using the pinned proof sources."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "upstream"))
from proof_inputs import (LEAN, LIBS, MAIN_MODULES, check_upstream, directory_digest,
                          require, sandbox, sha)
from sourcebuild import check_index, check_packages, rebuild

# SHA-256 manifests of the split upstream objects and the main check's local objects.
UPSTREAM = (2662, "80c03e8c944fc0280d096f29df47de7ce6385d883723277e65e1d9d3c53ecfa1")
SOLUTION = (len(MAIN_MODULES) + 1, "694f3f22609306d979b04324fff12f0668519a7c4970d783aac13fae52cbfa5a")


def configure_process():
    """Keep verification output private and allow the replayers a larger stack."""
    os.umask(0o077)
    low, high = resource.getrlimit(resource.RLIMIT_STACK)
    if low != resource.RLIM_INFINITY:
        want = max(low, 128 << 20)
        resource.setrlimit(resource.RLIMIT_STACK,
                           (min(want, high) if high != resource.RLIM_INFINITY else want, high))


def checked_inputs(root, checked):
    """Revalidate the main proof and its inputs before checking a dependent theorem."""
    base = root / "source-build"
    packages = base / "libraries/packages"
    check_index(root, base / "index")
    check_packages(packages)
    graph = set(json.loads((base / "index/graph.json").read_text()))
    check_upstream(base / "build", graph, UPSTREAM)
    require(directory_digest(checked / "solution") == SOLUTION, "Expected the fixed-loop solution")
    return base, packages


def one_object(out, name):
    """Accept only the requested regular object and its parent directories."""
    obj = out / (name + ".olean")
    directories = {out / p for p in obj.relative_to(out).parents if p != Path(".")}
    for path in out.rglob("*"):
        require(not path.is_symlink() and (path == obj and path.is_file() or
                                           path in directories and path.is_dir()),
                f"Unexpected compiler output: {path}")
    require(obj.is_file(), f"Missing object: {name}")
    return obj


def compile_lean(root, dest, mounts, search, name, *, src=None):
    """Compile a single module with only the requested inputs and a fresh output tree."""
    if src is None:
        src = LEAN / (name + ".lean")
    with tempfile.TemporaryDirectory(prefix="compile-", dir=dest.parent) as tmp:
        out = Path(tmp)
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        sandbox(root, out, mounts + [(src, f"/project/{name}.lean")],
                dict(LEAN_PATH=search), "lean", "-j2", "-s65536", "-DautoImplicit=false",
                "-DwarningAsError=true",
                "-R", "/project", "-o", f"/out/{name}.olean", f"/project/{name}.lean")
        obj = one_object(out, name)
        target = dest / obj.relative_to(out)
        target.parent.mkdir(parents=True, exist_ok=True)
        require(not target.exists(), f"Repeated module: {name}")
        obj.rename(target)
    print(f"Built {name}", flush=True)


def compare_manifests(out):
    """Both kernels regenerate recursors, including some not named in the proofs."""
    def rows(mode):
        with (out / mode / "declarations.jsonl").open("rb") as f:
            entries = sorted(f)
        require(entries and len(entries) == len(set(entries)), f"Invalid {mode} declaration list")
        return entries

    names = rows("kernel")
    require(names == rows("lean4lean"), "The replayed names or declaration kinds differ")
    reports = {p.name for p in (out / "kernel").glob("*.tsv")}
    require("modules.tsv" in reports and reports == {p.name for p in (out / "lean4lean").glob("*.tsv")},
            "Missing or unexpected dependency reports")
    for name in reports:
        require((out / "kernel" / name).read_bytes() == (out / "lean4lean" / name).read_bytes(),
                "The two dependency reports differ: " + name)
    manifest = b"".join(names)
    print("Both replays:", len(names), "names and kinds,", hashlib.sha256(manifest).hexdigest(),
          flush=True)
    return manifest


def build_checker(root, out, case):
    """Build the judgement executable with no proof or statement objects in scope."""
    dest = out / "checker"
    sandbox(root, dest, [(root / "checker", "/checker"), (case / "Audit.lean", "/project/Audit.lean"),
                         (HERE / "ProofDependencies.lean", "/project/ProofDependencies.lean"),
                         (HERE / "ProofAudit.lean", "/project/ProofAudit.lean"),
                         (HERE / "build_checker.py", "/project/build_checker.py")],
            dict(LEAN_PATH="/out"), "python3", "-I", "-B", "/project/build_checker.py")
    return dest / "judge"


def checker(root, out, libs, case, module):
    judge = build_checker(root, out, case)
    spec = out / "statement"
    source = case / "Specification.lean"
    compile_lean(root, spec, libs, LIBS, "Specification", src=source)
    gates = [(judge, "/judge"), (spec, "/statement")]
    sandbox(root, out / "controls", libs + gates + [(HERE / "controls.py", "/project/controls.py"),
            (source, "/project/Specification.lean")], dict(LEAN_PATH=LIBS),
            "python3", "-I", "-B", "/project/controls.py", module)
    return gates


def replay(root, out, mounts, search, output):
    spec, sol = out / "statement", out / "solution"
    print("Statement object SHA-256:", sha(spec / "Specification.olean"), flush=True)
    print("Solution object manifest:", *directory_digest(sol), flush=True)
    for mode in ("kernel", "lean4lean"):
        print(f"Checking in an empty environment with {mode}.", flush=True)
        sandbox(root, out / mode, mounts, dict(LEAN_PATH="/statement:" + search), "/judge", mode)
    manifest = compare_manifests(out)
    if output:
        output.mkdir()
        (output / "declarations.jsonl").write_bytes(manifest)
        for file in (out / "kernel").glob("*.tsv"):
            shutil.copyfile(file, output / file.name)
        shutil.copytree(sol, output / "solution")
        shutil.copytree(spec, output / "statement")


def verify(args, out):
    root = args.work.resolve()
    data = root / "source-build"
    if args.recheck_built:
        require((data / "build").is_dir(), "No completed upstream build to recheck")
    resume = args.resume or args.recheck_built
    libs, proof = rebuild(root, data, args.jobs, resume=resume, cache=not (args.from_source or resume))
    graph = set(json.loads((data / "index/graph.json").read_text()))
    check_upstream(data / "build", graph, UPSTREAM)
    gates = checker(root, out, libs, HERE, "Results")
    sol = out / "solution"
    sol.mkdir()
    proof = proof + [(sol, "/solution")]
    search = LIBS + ":/built:/solution"
    for name in MAIN_MODULES:
        compile_lean(root, sol, proof, search, name)
    compile_lean(root, sol, proof, search, "Results", src=HERE / "Results.lean")
    replay(root, out, proof + gates, search, args.output)
    print("PASS: eleven closed statements, both replays.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="private directory for the pinned inputs")
    parser.add_argument("--jobs", type=int, default=4, choices=range(1, 33))
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--recheck-built", action="store_true",
                       help="reuse the upstream modules only if their bytes match the receipt")
    modes.add_argument("--from-source", action="store_true",
                       help="also build all library dependencies. Download sources and Lean if work is empty")
    modes.add_argument("--resume", "--resume-source", action="store_true",
                       help="resume either build mode after checking the saved library receipts")
    parser.add_argument("--output", type=Path, help="save the checked solution and statement objects in a new directory")
    args = parser.parse_args()
    require(not args.output or not args.output.exists(), "Output directory must be new")
    configure_process()
    if args.from_source:
        args.work.mkdir(parents=True, exist_ok=True)
        if not any(args.work.iterdir()):
            from prepare import acquire
            acquire(args.work.resolve())
    require(args.work.is_dir(), "Prepare a work directory first or use --from-source")
    with tempfile.TemporaryDirectory(prefix="fixed-loop-", dir=args.work.resolve()) as tmp:
        verify(args, Path(tmp))

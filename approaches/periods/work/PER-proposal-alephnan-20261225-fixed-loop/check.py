"""Build and replay the eleven closed statements, starting from the pinned #192 preparation."""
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
sys.path.insert(0, str(HERE.parent / "PER-proposal-alephnan-20261221-closed-series"))
from proof_inputs import LIBS, directory_digest, require, sandbox, sha
from replay import inputs

# The digest published in the predecessor's receipt.txt covers all split object parts.
UPSTREAM = "ad85bf4d8ec91902f53ae547a8c7aba121e26e9f0e71d10fcc80648b156deebe"
MODULES = ["FixedLoop/Transfer", "FixedLoop/Coefficients", "FixedLoop/Periods",
           "FixedLoop/Cyclotomic", "CatalanTranscendence", "CatalanVelocity/Dilogarithm", "WeightTwo"]
VELOCITY = HERE.parent / "PER-proposal-alephnan-20261216-polylog-velocity/lean"
DILOGARITHM = "c3e39ae5bc4133ea74cdf8fb23fefc156ccb9398747f544b3e39bc4fd7af9e7a"


def upstream(root, jobs, reuse, libs):
    graph = inputs(root)
    build = root / "build"
    if not reuse:
        require(not build.exists(), "Use --recheck-built to check and reuse an existing build")
        sandbox(root, build, libs + [(root / "index", "/index")], {},
                "python3", "-I", "-B", "/tools/compile.py", str(jobs))
    check_upstream(build, graph)
    return libs + [(build, "/built")]


def check_upstream(build, graph):
    """Check all upstream objects, including the private and server parts."""
    modules, digest, count = set(), hashlib.sha256(), 0
    for path in sorted(build.rglob("*")):
        require(not path.is_symlink(), f"Unexpected symlink: {path}")
        if path.is_dir() or path.suffix == ".log":
            continue
        rel = path.relative_to(build).as_posix()
        if path.suffix == ".olean":
            modules.add(rel[:-6])
        digest.update(rel.encode() + b"\0" + bytes.fromhex(sha(path)) + b"\0")
        count += 1
    require(modules == graph and count == 3548 and digest.hexdigest() == UPSTREAM,
            f"Upstream object mismatch: {len(modules)} modules, {count} files, {digest.hexdigest()}")
    print(f"Verified {len(modules)} modules, {count} files, {UPSTREAM}", flush=True)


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


def compile_lean(root, dest, mounts, search, name):
    # Give each invocation a new output tree. Prior objects are read-only.
    out = dest.parent / "compile" / name.replace("/", "-")
    (out / name).parent.mkdir(parents=True)
    base = VELOCITY if name == "CatalanVelocity/Dilogarithm" else HERE
    src = base / (name + ".lean")
    if base == VELOCITY:
        require(sha(src) == DILOGARITHM, "Expected the unmodified PR 190 dilogarithm source")
    sandbox(root, out, mounts + [(src, f"/project/{name}.lean")],
            dict(LEAN_PATH=search), "lean", "-j2", "-s65536", "-DwarningAsError=true",
            "-R", "/project", "-o", f"/out/{name}.olean", f"/project/{name}.lean")
    obj = one_object(out, name)
    target = dest / obj.relative_to(out)
    target.parent.mkdir(parents=True, exist_ok=True)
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
    manifest = b"".join(names)
    print("Both replays:", len(names), "names and kinds,", hashlib.sha256(manifest).hexdigest(),
          flush=True)
    return manifest


def verify(args, out):
    root = args.work.resolve()
    if args.from_source or args.resume_source:
        from sourcebuild import rebuild
        data = root / "source-build"
        libs, proof = rebuild(root, data, args.jobs, resume=args.resume_source)
        check_upstream(data / "build", set(json.loads((data / "index/graph.json").read_text())))
    else:
        libs = [(root / "cachebuilt/.lake/packages", "/pkgs")]
        proof = upstream(root, args.jobs, args.recheck_built, libs)
    checker, spec, sol = out / "checker", out / "statement", out / "solution"
    sandbox(root, checker, [(root / "checker", "/checker"), (HERE / "Audit.lean", "/project/Audit.lean"),
                            (HERE / "ProofAudit.lean", "/project/ProofAudit.lean"),
                            (HERE / "build_checker.py", "/project/build_checker.py")],
            dict(LEAN_PATH="/out"), "python3", "-I", "-B", "/project/build_checker.py")
    compile_lean(root, spec, libs, LIBS, "Specification")
    gates = [(checker / "judge", "/judge"), (spec, "/statement")]
    sandbox(root, out / "controls", libs + gates + [(HERE / "controls.py", "/project/controls.py"),
            (HERE / "Specification.lean", "/project/Specification.lean")], dict(LEAN_PATH=LIBS),
            "python3", "-I", "-B", "/project/controls.py")
    sol.mkdir()
    proof = proof + [(sol, "/solution")]
    search = LIBS + ":/built:/solution"
    for name in MODULES:
        compile_lean(root, sol, proof, search, name)
    print("Statement object SHA-256:", sha(spec / "Specification.olean"), flush=True)
    print("Solution object manifest:", *directory_digest(sol), flush=True)
    for mode in ("kernel", "lean4lean"):
        print(f"Checking in an empty environment with {mode}.", flush=True)
        sandbox(root, out / mode, proof + gates,
                dict(LEAN_PATH="/statement:" + search), "/judge", mode)
    manifest = compare_manifests(out)
    if args.output:
        args.output.mkdir()
        (args.output / "declarations.jsonl").write_bytes(manifest)
        shutil.copytree(sol, args.output / "solution")
        shutil.copytree(spec, args.output / "statement")
    print("PASS: eleven closed statements, both replays.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="private directory for the pinned inputs")
    parser.add_argument("--jobs", type=int, default=4, choices=range(1, 33))
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--recheck-built", action="store_true",
                       help="reuse the 732 upstream modules only if their bytes match the receipt")
    modes.add_argument("--from-source", action="store_true",
                       help="also build all library dependencies. Download sources and Lean if work is empty")
    modes.add_argument("--resume-source", action="store_true",
                       help="resume a private --from-source build after checking the saved library receipts")
    parser.add_argument("--output", type=Path, help="save the checked solution and statement objects in a new directory")
    args = parser.parse_args()
    require(not args.output or not args.output.exists(), "Output directory must be new")
    os.umask(0o077)
    if args.from_source:
        args.work.mkdir(parents=True, exist_ok=True)
        if not any(args.work.iterdir()):
            from prepare import acquire
            acquire(args.work.resolve())
    require(args.work.is_dir(), "Prepare a work directory first or use --from-source")
    low, high = resource.getrlimit(resource.RLIMIT_STACK)
    if low != resource.RLIM_INFINITY:
        want = max(low, 128 << 20)
        resource.setrlimit(resource.RLIMIT_STACK,
                           (min(want, high) if high != resource.RLIM_INFINITY else want, high))
    with tempfile.TemporaryDirectory(prefix="fixed-loop-", dir=args.work.resolve()) as tmp:
        verify(args, Path(tmp))

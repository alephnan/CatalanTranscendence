"""Compile the pinned sources and verify the exact closed theorem in isolated environments."""
import argparse
import json
import os
from pathlib import Path
import resource
import tempfile
from proof_inputs import CHALLENGE, PINS, LIBS, directory_digest, require, sandbox, sha, sources


def inputs(root):
    graph, _ = sources(root)
    require((root / "index/graph.json").read_text() == graph, "Index differs from source graph")
    require(sha(root / "index/cache.sha256") == PINS["cache"], "Wrong cache ledger")
    for name, key in (("lean-4.34.1-linux", "runtime"), ("cachebuilt", "objects")):
        require(directory_digest(root / name)[1] == PINS[key], "Wrong input bytes in " + name)
    print("Lean distribution and unpacked Mathlib files match.", flush=True)
    return set(json.loads(graph))


def verify(root, out, jobs, cold):
    expected = inputs(root)
    libs = [(root / "cachebuilt/.lake/packages", "/pkgs")]
    build = root / "build"
    if cold:
        require(not build.exists(), "Use a new work directory for a clean source build")
        sandbox(root, build, libs + [(root / "index", "/index")], {},
                "python3", "-I", "-B", "/tools/compile.py", str(jobs))
    observed = {f.relative_to(build).as_posix()[:-6] for f in build.rglob("*.olean")}
    require(observed == expected and not any(f.is_symlink() for f in build.rglob("*")),
            "Expected exactly 732 proof modules")
    print("Proof object paths match the 732-module source graph.", flush=True)

    # No proof or challenge modules on the checker's compilation path.
    checker = out / "checker"
    sandbox(root, checker, [(root / "checker", "/checker")], dict(LEAN_PATH="/out"),
            "python3", "-I", "-B", "/tools/compile_checker.py")
    print("Independent checker compiled from pinned sources.", flush=True)
    challenge = out / "challenge"
    (challenge / "Challenge").mkdir(parents=True)
    statement = [(CHALLENGE, "/statement/Challenge/Closed.lean")]
    sandbox(root, challenge, libs + statement, dict(LEAN_PATH=LIBS), "lean", "-j2", "-s65536",
            "-R", "/statement", "-o", "/out/Challenge/Closed.olean", "/statement/Challenge/Closed.lean")
    checkers = [(checker / "judge", "/judge"), (challenge, "/challenge")]
    sandbox(root, out / "controls", libs + statement + checkers, dict(LEAN_PATH=LIBS),
            "python3", "-I", "-B", "/tools/controls.py")

    # The proof compiler cannot resolve or load the isolated challenge module.
    proof = libs + [(build, "/built")]
    sandbox(root, out / "result", proof, dict(LEAN_PATH="/built:" + LIBS), "lean", "-j2",
            "-s65536", "-R", "/tools", "-o", "/out/CatalanResult.olean", "/tools/CatalanResult.lean")
    paths = dict(LEAN_PATH="/solution:/built:/challenge:" + LIBS)
    mounts = proof + checkers + [(out / "result", "/solution")]
    for mode in ("kernel", "independent"):
        print("Beginning fresh " + mode + " check.", flush=True)
        sandbox(root, out / mode, mounts, paths, "/judge", mode)
    print("PASS: exact Catalan series over the rationals. Both fresh checks passed.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="private work directory produced by prepare.py")
    parser.add_argument("--check", action="store_true", required=True)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--recheck-built", action="store_true",
                        help="reuse a completed local proof build and redo all trusted checks")
    args = parser.parse_args()
    require(1 <= args.jobs <= 32, "Expected between one and 32 workers")
    os.umask(0o077)
    low, high = resource.getrlimit(resource.RLIMIT_STACK)
    if low != resource.RLIM_INFINITY:
        want = max(low, 128 << 20)
        resource.setrlimit(resource.RLIMIT_STACK,
                           (min(want, high) if high != resource.RLIM_INFINITY else want, high))
    root = args.work.resolve()
    with tempfile.TemporaryDirectory(prefix="audit-", dir=root) as tmp:
        verify(root, Path(tmp), args.jobs, not args.recheck_built)

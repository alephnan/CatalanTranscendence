"""Compile the pinned sources and verify the exact closed theorem in isolated environments."""
import argparse
import json
import os
from pathlib import Path
import resource
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "verification/upstream"))
CHALLENGE = HERE.parent / "PER-proposal-alephnan-20261216-polylog-velocity/lean/Challenge/Closed.lean"
from proof_inputs import (PINS, LIBS, check_cache, check_upstream, directory_digest, require,
                          sandbox, sha, sources)

# Both cold builds in receipt.txt produced these exact object parts.
UPSTREAM = (3548, "ad85bf4d8ec91902f53ae547a8c7aba121e26e9f0e71d10fcc80648b156deebe")


def inputs(root):
    require(sha(CHALLENGE) == PINS["historical"]["challenge"], "Changed PR 190 challenge")
    graph, _ = sources(root, historical=True)
    check_cache(root)
    require(directory_digest(root / "lean-4.34.1-linux")[1] == PINS["runtime"], "Lean toolchain mismatch")
    print("Lean distribution and unpacked Mathlib files match.", flush=True)
    return graph


def verify(root, out, jobs, cold):
    graph = inputs(root)
    expected = set(json.loads(graph))
    libs = [(root / "cachebuilt/.lake/packages", "/pkgs")]
    build = root / "historical-build"
    if cold:
        require(not build.exists(), "Use a new work directory for a clean source build")
        index = out / "index"
        index.mkdir()
        (index / "graph.json").write_text(graph)
        (index / "hashes").write_bytes((root / "index/hashes").read_bytes())
        sandbox(root, build, libs + [(index, "/index")], {},
                "python3", "-I", "-B", "/tools/compile.py", str(jobs))
    check_upstream(build, expected, UPSTREAM)

    # No proof or challenge modules on the checker's compilation path.
    checker = out / "checker"
    legacy = [(HERE, "/legacy")]
    sandbox(root, checker, legacy + [(root / "checker", "/checker")], dict(LEAN_PATH="/out"),
            "python3", "-I", "-B", "/legacy/compile_checker.py")
    print("Independent checker compiled from pinned sources.", flush=True)
    challenge = out / "challenge"
    (challenge / "Challenge").mkdir(parents=True)
    statement = [(CHALLENGE, "/statement/Challenge/Closed.lean")]
    sandbox(root, challenge, libs + statement, dict(LEAN_PATH=LIBS), "lean", "-j2", "-s65536",
            "-R", "/statement", "-o", "/out/Challenge/Closed.olean", "/statement/Challenge/Closed.lean")
    checkers = [(checker / "judge", "/judge"), (challenge, "/challenge")]
    sandbox(root, out / "controls", libs + statement + checkers + legacy, dict(LEAN_PATH=LIBS),
            "python3", "-I", "-B", "/legacy/controls.py")

    # The proof compiler cannot resolve or load the isolated challenge module.
    proof = libs + [(build, "/built")]
    sandbox(root, out / "result", proof + legacy, dict(LEAN_PATH="/built:" + LIBS), "lean", "-j2",
            "-s65536", "-R", "/legacy", "-o", "/out/CatalanResult.olean", "/legacy/CatalanResult.lean")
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

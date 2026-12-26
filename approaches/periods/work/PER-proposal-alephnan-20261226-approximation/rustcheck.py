"""Use the fixed-loop nanoda verifier on a completed approximation run."""
import argparse
import os
from pathlib import Path
import resource

from extra import PROOF, directory_digest, require, sandbox
from prove import ADDITIONAL

# The same paths as in the Lean proof sandbox, including the read-only targets
# of the absolute symlinks in the additional packages and proof trees.
RUN = """
import sys
from pathlib import Path
sys.path.insert(0, "/verifier")
from replay import verify

names = [
    "catalan_irrationality_exponent", "catalan_shift_irrationality_exponent",
    "catalan_shift_rational_lower_bound", "catalan_polynomial_approximation",
    "catalan_simultaneous_approximation", "pi_catalan_polynomial_approximation",
]
verify(Path("/work"), Path("/checked"), Path("/rust"), Path("/out/run"), int(sys.argv[1]),
       "Approximation", ["CatalanTranscendence." + n for n in names], from_source=bool(int(sys.argv[2])),
       manifest=Path("/checked/declarations.jsonl"))
"""


def run(args):
    root = args.work.resolve()
    folder = "source-build" if args.from_source else ""
    packages = "libraries/packages" if args.from_source else "cachebuilt/.lake/packages"
    base, mount = root / folder, Path("/work") / folder
    extra = args.extra.resolve()
    require(not args.out.exists(), "Use a new output directory")
    require(directory_digest(extra) == ADDITIONAL, "Incorrect additional object tree")
    tc = "lean-4.34.1-linux"
    mounts = [(root / tc, "/work/" + tc), (base / packages, "/pkgs"), (base / "build", "/built"),
              (extra / "packages", str(mount / packages)), (extra / "proof", str(mount / "build")),
              (args.checked.resolve(), "/checked"), (args.rust.resolve() / "tools", "/rust/tools"),
              (PROOF / "rust/replay.py", "/verifier/replay.py")]
    sandbox(root, args.out.resolve(), mounts, {}, "python3", "-I", "-B", "-c", RUN,
            str(args.jobs), str(int(args.from_source)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("extra", type=Path)
    parser.add_argument("checked", type=Path, help="the new output from prove.py")
    parser.add_argument("rust", type=Path, help="directory built with the fixed-loop rust/build.sh")
    parser.add_argument("out", type=Path)
    parser.add_argument("--jobs", type=int, choices=(1, 2), default=1)
    parser.add_argument("--from-source", action="store_true")
    os.umask(0o077)
    low, high = resource.getrlimit(resource.RLIMIT_STACK)
    if low != resource.RLIM_INFINITY and low < 134217728:
        resource.setrlimit(resource.RLIMIT_STACK, (134217728, high))
    run(parser.parse_args())

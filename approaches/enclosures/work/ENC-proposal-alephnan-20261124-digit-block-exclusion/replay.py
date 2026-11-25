"""Recompute the all-degree exclusion from the exact certificate and its pinned inputs."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
FRONTIER = HERE.parent / "ENC-proposal-alephnan-20261124-length-frontier"
TAIL_HASH = "0f0c7dde9ab9e77eaaeeda64eed37ba17b5c5188f0ee43db8a3d7a6684e6c77c"


def check_tail(frontier):
    profile = frontier / "phase_tail_wide.json"
    if hashlib.sha256(profile.read_bytes()).hexdigest() != TAIL_HASH:
        raise ValueError("the length-14 tail certificate differs from the pinned version")
    data = json.loads(profile.read_text())
    minimum = data["high_degree_minimum"]
    if minimum["minimum_degree"] != 616:
        raise ValueError("unexpected start of the length-14 tail")
    if int(minimum["absolute_interval_numerators"][0]) << 200 <= int(data["residual_denominator"]):
        raise ValueError("the tail certificate does not exceed the claimed margin")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frontier", type=Path, default=FRONTIER)
    parser.add_argument("--mpfr", action="store_true", help="also certify every low digit with GNU MPFR")
    args = parser.parse_args()
    frontier = args.frontier.resolve()
    if not (frontier / "phase_tail_wide.json").exists():
        parser.error("pass --frontier with the length-frontier directory from the pinned PR #54")
    check_tail(frontier)
    compiler = os.environ.get("CXX", "c++")
    python = [sys.executable, "-B"]
    with tempfile.TemporaryDirectory(prefix="catalan-digit-block-") as tmp:
        work = Path(tmp)
        for source in HERE.glob("*.py"):
            shutil.copyfile(source, work/source.name)
        def run(*command):
            subprocess.run(list(map(str, command)), cwd=work, check=True)
        run(compiler, "-O3", "-std=c++17", HERE/"outlier_scan.cpp", "-lgmpxx", "-lgmp", "-o", "outlier_scan")
        run(compiler, "-O3", "-std=c++17", HERE/"wide_join.cpp", "-o", "wide_join")
        run(compiler, "-O3", "-std=c++20", "-pthread", "-I", frontier, HERE/"upper_tail.cpp", "-o", "upper_tail")
        run(compiler, "-O3", "-std=c++17", HERE/"mixed_join.cpp", "-o", "mixed_join")
        run(*python, "outlier_regression.py")
        run(*python, "mixed_regression.py")
        run(*python, "generate_blocks.py", 256, 256, 48, "--binary-split", "--output", work)
        digits = work/"gpow-r256-b256-m48.json"
        if args.mpfr:
            run(*python, "crosscheck_mpfr.py", digits)
        run(*python, "codec.py", "unpack", digits, HERE/"p256-v.txt", "--output", "p256.red")
        run(*python, "outlier.py", "p256.red", 256, 256, 48)
        run(*python, "bounded_window.py", "p256.red")
        multiple = [*python, "multi_outlier.py", "p256.red", 256, 256, 48, "--minima", frontier/"certificate.json"]
        run(*multiple, "--length", 14, "--at-most", 6)
        run(*multiple, "--length", 15, "--at-most", 5, "--bucket-four")
        run(*python, "upper_tail.py", "--frontier", frontier, "--exe", work/"upper_tail")
        run(*python, "compact_outliers.py", "verify", HERE/"d461-six.json", HERE/"shift461.json", frontier/"certificate.json")
        run(*python, "compact_sixteen.py", HERE/"d461-six.json", HERE/"shift461.json", frontier/"certificate.json")
        run(*python, HERE/"length16_high_tail.py", "--frontier", frontier)
        run(compiler, "-O3", "-std=c++17", HERE/"inverted_box.cpp", "-o", "inverted_box")
        run(compiler, "-O3", "-std=c++17", HERE/"mixed_box.cpp", "-o", "mixed_box")
        run(*python, "box_regressions.py")
        run(*python, "length17_global.py", HERE/"es615-sixteen.json", HERE/"shift615.json")
        raw_words = work/"length13-words.txt"
        run(*python, "unpack_archive.py", HERE/"archive-h13.txt", raw_words)
        run(*python, "archive_four.py", "--frontier", frontier, "--words", raw_words)
        run(*python, "archive_mid.py", "--frontier", frontier, "--words", raw_words)
    print("Certified the all-degree numerical lower bounds at coefficient lengths 14, 15, 16 and 17.")


if __name__ == "__main__":
    main()

"""Replay the all-degree sparse height bounds with the existing lattice enclosure."""

import argparse
from fractions import Fraction
import importlib.util
import os
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SECTIONS = {
    "binomial-witness": ("binomial-witness", 8448, 4096),
    "trinomial-12": ("trinomial", 768, 12, 40),
    "trinomial-64": ("trinomial", 768, 64, 40),
    "four-8": ("four", 768, 8, 48),
    "four-12": ("four", 768, 12, 48),
}


def read_records(path):
    sections = {}
    name = None
    for line in path.read_text().splitlines():
        if re.fullmatch(r"\[[a-z0-9-]+\]", line):
            name = line[1:-1]
            if name in sections:
                raise ValueError(f"duplicate section {name}")
            sections[name] = []
        elif line:
            if name is None:
                raise ValueError("record outside a section")
            sections[name].append(line)
    if set(sections) != set(SECTIONS) | {"controls"}:
        raise ValueError("missing or unexpected output section")
    return {name: "\n".join(lines) for name, lines in sections.items()}


def write_interval(path, bits, low, high):
    if not 0 < low < high < 1 << bits:
        raise ValueError("invalid input enclosure")
    path.write_text(f"{bits}\n{low:x}\n{high:x}\n")
    return path


def directed_power(lo, hi, n, unit):
    low = high = unit
    while n:
        if n % 2:
            low = low * lo // unit
            high = -((-high * hi) // unit)
        n //= 2
        if n:
            lo = lo * lo // unit
            hi = -((-hi * hi) // unit)
    return low, high


def controls(binary, root, inputs, witness):
    def run(*args):
        return subprocess.run([binary, *map(str, args)], capture_output=True, text=True)

    first = run("control")
    first.check_returncode()
    results = first.stdout.splitlines()

    def rejected(result, message):
        if not result.returncode or message not in result.stderr:
            raise RuntimeError(f"expected {message!r}, got {result.stdout} {result.stderr}")

    unit = 1 << 256
    path = root / "rational.txt"
    write_interval(path, 256, 2 * unit // 3, 2 * unit // 3 + 1)
    rejected(run("binomial", path, 2), "unresolved n=1")
    results.append("known binomial zero 3*(2/3)-2 detected at exponent 1")

    write_interval(path, 256, 17 * unit // 41, 17 * unit // 41 + 1)
    run("four", path, 1, 48).check_returncode()
    results.append("height-two four-term control at 17/41 passed")

    lo, hi = 0, unit
    while hi - lo > 1:
        mid = (lo + hi) // 2
        value = unit**11 - mid * unit**10 - mid**2 * unit**9 - mid**11
        if value > 0:
            lo = mid
        elif value < 0:
            hi = mid
        else:
            raise ArithmeticError("unexpected dyadic root")
    write_interval(path, 256, lo, hi)
    rejected(run("four", path, 0, 64), "4D core unresolved at 1,2,11")
    results.append("known four-term zero 1-x-x^2-x^11 detected at (1,2,11)")

    lo, hi = inputs[768]
    unit = 1 << 768
    assert (unit - hi) * (unit**2 - hi**2) > 0
    assert unit**3 - lo * unit**2 - lo**2 * unit - lo**3 < 0
    results.append("opposite signs certified for 1-G-G^2+G^3 and 1-G-G^2-G^3")

    lines = witness.splitlines()
    p, q = (int(next(z[2:] for z in lines if z.startswith(tag)), 16)
            for tag in ("p=", "q="))
    assert Fraction(p, q).denominator == q
    unit = 1 << 8448
    low, high = directed_power(*inputs[8448], 1877, unit)
    for endpoint in (low, high):
        assert Fraction(endpoint, unit).limit_denominator(1 << 4096) == Fraction(p, q)
    left, right = q * low - p * unit, q * high - p * unit
    assert left * right > 0
    match = re.fullmatch(r"minimum_interval=\[(\d+),(\d+)\]\*2\^-(\d+)", lines[-1])
    assert match
    a, b, exp = map(int, match.groups())
    assert a * unit <= min(abs(left), abs(right)) * (1 << exp)
    assert max(abs(left), abs(right)) * (1 << exp) <= b * unit
    results.append("both dyadic endpoints independently recover the recorded 4096-bit convergent and its value interval")
    return "\n".join(results)


def main():
    if not __debug__:
        raise RuntimeError("run Python without -O so every arithmetic assertion is active")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module", type=Path, default=HERE / "lattice.py")
    parser.add_argument("--small-only", action="store_true", help="run the control cases alone")
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("sparse_input", args.module)
    lattice = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lattice)
    expected = read_records(HERE / "sparse-output.txt")
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        binary = root / "sparse"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-Wall",
                        "-Wextra", HERE / "sparse.cpp", "-lgmpxx", "-lgmp", "-o", binary],
                       check=True)
        inputs = {bits: lattice.catalan_interval(bits) for bits in (768, 8448)}
        paths = {bits: write_interval(root / f"g-{bits}.txt", bits, *bounds)
                 for bits, bounds in inputs.items()}
        if controls(binary, root, inputs, expected["binomial-witness"]) != expected["controls"]:
            raise ArithmeticError("control output mismatch")
        print("controls matched", flush=True)
        if args.small_only:
            return
        for name, (mode, bits, *params) in SECTIONS.items():
            out = subprocess.check_output([binary, mode, paths[bits], *map(str, params)], text=True)
            if out.rstrip() != expected[name]:
                raise ArithmeticError(f"{name} differs from its recorded result")
            print(f"{name} matched", flush=True)


if __name__ == "__main__":
    main()

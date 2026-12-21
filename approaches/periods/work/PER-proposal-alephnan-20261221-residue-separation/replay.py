"""Test the actual integer rows of #177 at both endpoints of an independent G interval."""
import argparse
from fractions import Fraction as Q
import json
from math import factorial, isqrt, prod
from pathlib import Path
import sys

TERMS = 1536


def interval():
    """ENC-0001, offset zero, with the logarithmic moment in product form."""
    plain, harmonic, partial = Q(1), Q(1), Q(0)
    for k in range(TERMS):
        partial += plain * harmonic / (1 << (k + 1))
        plain *= Q(2 * k + 2, 2 * k + 3)
        harmonic += Q(1, 2 * k + 3)
    rem = plain * harmonic / (1 << TERMS)
    lower, upper = partial + rem / 2, partial + rem
    if not 0 < lower < upper < 1 or (upper - lower) * (1 << (TERMS + 1)) > 1:
        raise ValueError("interval")
    return lower, upper


def check(a, d, q, ends, eps):
    if len(a) != d + 1 or any(type(x) is not int for x in a):
        raise ValueError("shape")
    if any((v - int(i == d)) % q for i, v in enumerate(a)):
        raise ValueError("residue")
    error = max(abs(v - a[0] * x**i) for i, v in enumerate(a) for x in ends)
    if not 0 < 2 * error <= eps < 1:
        raise ValueError("accuracy")
    # Largest k with error <= 2^(-k). Test both sides exactly.
    k = (error.denominator // error.numerator).bit_length() - 1
    if not error * (1 << k) <= 1 < error * (2 << k):
        raise ValueError("dyadic bound")
    return k


def run(lines):
    ends = interval()
    cases = [(n, n, 2 * n * n) for n in range(2, 11)]
    cases += [(2, h, (5 * h + isqrt(5 * h * h)) // 2 + 1) for h in (8, 16, 32, 64)]
    output = ["d h N q sign(b) k"]
    for line, (d, h, n) in zip(lines, cases, strict=True):
        obj = json.loads(line)
        q = h + 1
        if (obj["d"], obj["h"], obj["N"], obj["q"]) != (d, h, n, q):
            raise ValueError("unexpected cutoff")
        a = obj["a"]
        eps = Q((h + 1)**3 * 16**h * factorial(h)**2 * factorial(2 * h),
                prod(range(2 * h + 1, 6 * h + 2, 2))**2)
        k = check(a, d, q, ends, eps)
        output.append(f"{d} {h} {n} {q} {'+' if a[0] > 0 else '-'} {k}")
        for delta, why in ((1, "residue"), (q, "accuracy")):
            try:
                check(a[:-1] + [a[-1] + delta], d, q, ends, eps)
            except ValueError as err:
                if str(err) != why:
                    raise
            else:
                raise ValueError("corrupt last coordinate accepted")
    output.append("13 rows accepted at both endpoints. 26 invalid controls rejected.")
    return "\n".join(output) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = run(sys.stdin)
    if args.check and result != Path(__file__).with_name("output.txt").read_text():
        raise SystemExit("Changed endpoint evidence")
    sys.stdout.write(result)

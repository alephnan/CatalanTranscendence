"""Replay the extra interpolation and primitive-denominator checks from the PR 3 review."""
import argparse
import json
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path


def matrix_values(x, last):
    values = [Fraction(x)]
    for j in range(last + 4):
        values.append(Fraction(1, (2*j + 1)**2) - values[-1])
    return [
        (values[k] + values[k+2]) * (values[k+2] + values[k+4])
        - (values[k+1] - values[k+3])**2
        for k in range(last + 1)
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, help="certificate.json from PR 3")
    rows = json.loads(parser.parse_args().certificate.read_text(encoding="utf-8"))["rows"]
    last = 160
    primes = [p for p in range(2, 2*last)
              if all(p % q for q in range(2, isqrt(p) + 1))]
    samples = [matrix_values(x, last) for x in (-1, 0, 1)]
    assert [r["k"] for r in rows] == list(range(9))
    checked = 0
    for k, (minus, constant, plus) in enumerate(zip(*samples)):
        linear = (plus - minus) / 2
        leading = (plus + minus) / 2 - constant
        assert leading == 4
        raw = constant, linear, leading
        denominator = lcm(*(x.denominator for x in raw))
        integers = [int(x * denominator) for x in raw]
        content = gcd(*integers)
        primitive = [x // content for x in integers]
        if k < len(rows):
            assert primitive == rows[k]["second_family"]["primitive_coefficients_ascending"]
        if k == 4:
            assert linear.denominator % 5 == 0 and linear.denominator % 25 != 0
        if k >= 5:
            for p in primes:
                if k < p < 2*k:
                    assert linear.denominator % p**2 == 0 and linear.denominator % p**3 != 0
                    assert constant.denominator % p**4 == 0 and constant.denominator % p**5 != 0
                    assert primitive[-1] % p**4 == 0
                    checked += 1
    print(f"Nine triples matched. Interpolation passed at k=0..{last}.")
    print(f"Both valuations and primitive divisibility passed at {checked} prime/index pairs.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that every assertion executes.")
    main()

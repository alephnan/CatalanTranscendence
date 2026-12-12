"""Exact primitive controls for the full polynomial split determinant in §2."""

import argparse
import json
import sys
from fractions import Fraction
from hashlib import sha256
from math import comb, gcd, log
from pathlib import Path

# The earlier double-pencil package supplies the same rational moment arrays,
# integer interpolation, and outward-rounded interval arithmetic.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent
                       / "DET-proposal-alephnan-20261212-double-pencil"))
from arithmetic_checks import arrays
from finite import central, constants, horner, interpolate, scale


def differences(rows, order):
    for _ in range(order):
        rows = [[x - y for x, y in zip(a, b)] for a, b in zip(rows, rows[1:])]
    return rows


def primitive_record(shape):
    n, b, q, g, h, kappa = shape
    first, length = b + q + 2 * g, n + b + q
    height = length + g + h
    degree = n - g - kappa
    moment, zeta = arrays(height)

    def filter_columns(row):
        # Coefficients against s^(b+j) (1-s)^q, j = 0,...,n-1.
        return [sum((-1)**k * comb(q, k) * row[b+j+k] for k in range(q+1))
                for j in range(n)]

    p_rows = [filter_columns(row) + filter_columns([4 * central(i-j) for j in range(length)])
              for i, row in enumerate(moment)]
    d_rows = [filter_columns([Fraction(-3, 2) * x for x in row]) + [0] * n for row in zeta]
    p_rows = differences(p_rows, h + kappa)
    d_rows = differences(d_rows, h - kappa)

    # Coefficients of (1-t)^(2*kappa) / sqrt(1-t^2) give the required contact
    # after factoring out t^(i+1) (1-t)^(h-kappa) in the second component.
    contact = [sum((-1)**k * comb(2*kappa, k) * central(j-k)
                   for k in range(min(2*kappa, j)+1)) for j in range(length)]
    rows = []
    for i in range(first, length + g - kappa):
        row = p_rows[i].copy()
        for j in range(i + 1, length):
            row = [x + contact[j-i-1]*y for x, y in zip(row, d_rows[j])]
        rows.append(row)
    rows.extend(d_rows[length:])
    denominator, evaluate = scale(rows)
    integers = interpolate(evaluate, degree)
    assert integers[-1]
    content = gcd(*integers) * (1 if integers[-1] > 0 else -1)
    coefficients = [x // content for x in integers]
    assert coefficients[-1] > 0 and gcd(*coefficients) == 1
    multiplier = Fraction(denominator, content)
    bits = 6*n*n + 200
    _, catalan = constants(bits)
    interval = horner(coefficients, *catalan, 1 << bits)
    lower, upper = interval
    assert lower <= upper and (upper < 0 or lower > 0)
    return dict(shape=shape, degree=degree, coefficients=coefficients,
                height=max(map(abs, coefficients)), length=sum(map(abs, coefficients)),
                multiplier=[multiplier.numerator, multiplier.denominator],
                denominator_power_of_two=bits, value_numerators=interval)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    options = parser.parse_args()
    for shape in ((12, 2, 1, 1, 1, 1), (20, 3, 1, 2, 1, 1), (32, 5, 2, 3, 2, 1)):
        record = primitive_record(shape)
        wire = json.dumps(record, sort_keys=True, separators=(",", ":"))
        if options.details:
            print(wire)
        else:
            n = shape[0]
            a, b = record["multiplier"]
            cost = (log(abs(a)) - log(b)) / n**2
            margin = (record["denominator_power_of_two"] * log(2)
                      - log(max(map(abs, record["value_numerators"])))) / n**2
            print(*shape, record["degree"], f"{cost+margin:.7f}", f"{cost:.7f}",
                  f"{margin:.7f}", sha256(wire.encode()).hexdigest())

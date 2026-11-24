"""Exact sign checks for nonprincipal real minors and distance-ordered roots."""
from fractions import Fraction
from itertools import combinations
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from shared.catalan import enclosure, polynomial_interval
from replay import central, determinant, interpolate, pencils, rational_moments


def chebyshev(n):
    """Rows are T_i(2x-1). Positive row normalizations do not affect signs."""
    rows = [[1], [-1, 2]]
    for i in range(2, n):
        row = [0] * (i + 1)
        for j, coeff in enumerate(rows[-1]):
            row[j] -= 2 * coeff
            row[j + 1] += 4 * coeff
        for j, coeff in enumerate(rows[-2]):
            row[j] -= coeff
        rows.append(row)
    return rows[:n]


def sign_minor_checks(moments, bounds):
    cases = 0
    for n, shift in ((4, 0), (4, 3), (5, 0), (5, 5)):
        top = n - 1 + shift
        rows = chebyshev(n)
        constant = [[sum(uj * vk * moments[2 * (top + j)][2 * (top - k)]
                         for j, uj in enumerate(left) for k, vk in enumerate(right))
                     for right in rows] for left in rows]
        slope = [[sum(4 * uj * vk * central(j + k)
                      for j, uj in enumerate(left) for k, vk in enumerate(right))
                  for right in rows] for left in rows]
        assert all(slope[i][k] == (4 if i == k == 0 else 2 if i == k else 0)
                   for i in range(n) for k in range(n))
        for j in range(1, n + 1):
            indices = list(combinations(range(n), j))
            expected = (-1) ** (j * (j - 1) // 2)
            for left in indices:
                for right in indices:
                    values = [determinant([[constant[i][k] + z * slope[i][k] for k in right]
                                           for i in left]) for z in range(j + 1)]
                    coeff = interpolate(values)
                    lo, hi = polynomial_interval(coeff, bounds)
                    assert lo > 0 if expected == 1 else hi < 0
                    cases += 1
    return cases


def integer_sign(coefficients, x):
    """Sign at x=p/q, evaluated homogeneously using only integers."""
    num, den = x.as_integer_ratio()
    value, power = coefficients[-1], 1
    for coeff in reversed(coefficients[:-1]):
        power *= den
        value = value * num + coeff * power
    return (value > 0) - (value < 0)


def verify_roots(moments, bounds):
    low, high = bounds
    middle = (low + high) / 2
    radii = [Fraction(k, 16) * Fraction(2)**e for e in range(-104, 10) for k in range(16, 32)]
    nodes = [middle - x for x in reversed(radii)] + [middle] + [middle + x for x in radii]
    cases = total_roots = 0
    for n in range(1, 8):
        for shift in sorted({0, 1, n}):
            coeff = [v * 2**j for j, v in enumerate(pencils(moments, n, shift))]
            denominator = lcm(*(v.denominator for v in coeff))
            coefficients = [int(v * denominator) for v in coeff]
            signs = [integer_sign(coefficients, x) for x in nodes]
            assert all(signs)
            bands = []
            for i in range(1, len(nodes)):
                if signs[i] == signs[i - 1]:
                    continue
                a, b = nodes[i - 1], nodes[i]
                if b < low:
                    bands.append((1, low - b, high - a))
                else:
                    assert high < a
                    bands.append((-1, a - high, b - low))
            # n disjoint sign changes exhaust the degree, proving simplicity as well.
            assert len(bands) == n
            bands.sort(key=lambda b: b[1], reverse=True)
            for j, (sign, lower_distance, upper_distance) in enumerate(bands):
                assert sign == (-1)**j and lower_distance > 0
                if j:
                    assert upper_distance < bands[j - 1][1]
            cases += 1
            total_roots += n
    return cases, total_roots


def main():
    low, high = enclosure(192)
    scale = 1 << 155
    bounds = (Fraction(low * scale // 1, scale), -Fraction((-high * scale) // 1, scale))
    moments, unused = rational_moments(43)
    minors = sign_minor_checks(moments, bounds)
    cases, roots = verify_roots(moments, bounds)
    print(f"PASS: {minors} arbitrary Chebyshev moment minors at G have the certified signatures")
    print(f"PASS: {roots} disjoint rational root brackets in {cases} pencils alternate by distance from G")


if __name__ == "__main__":
    main()

"""Exact algebraic fixtures for the tangent gcd and moving-root height proof."""

import argparse
from fractions import Fraction
from math import comb
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def trim(poly):
    values = list(poly)
    while values and not values[-1]:
        values.pop()
    return values


def add(left, right):
    total = [0] * max(len(left), len(right))
    for poly in (left, right):
        for i, value in enumerate(poly):
            total[i] += value
    return trim(total)


def scale(poly, factor):
    return trim([factor * x for x in poly])


def mul(left, right):
    if not left or not right:
        return []
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return trim(product)


def power(poly, k):
    result = [1]
    for _ in range(k):
        result = mul(result, poly)
    return result


def hasse(poly, k):
    return trim([comb(i, k) * poly[i] for i in range(k, len(poly))])


def value(poly, x):
    result = 0
    for a in reversed(poly):
        result = result * x + a
    return result


def determinant(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign = denom = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numer = a[i][j] * a[k][k] - a[i][k] * a[k][j]
                require(numer % denom == 0, "Bareiss division")
                a[i][j] = numer // denom
        denom = a[k][k]
    return sign * a[-1][-1]


def independent_indices(matrix):
    pivots = {}
    chosen = []
    for i, source in enumerate(matrix):
        row = [Fraction(x) for x in source]
        for j in sorted(pivots):
            if row[j]:
                factor = row[j]
                row = [a - factor * b for a, b in zip(row, pivots[j])]
        pivot = next((j for j, a in enumerate(row) if a), None)
        if pivot is not None:
            pivots[pivot] = [a / row[pivot] for a in row]
            chosen.append(i)
    return chosen


def gcd_fixture(W, parameter_row, D):
    derivative = hasse(W, 1)
    constant = scale(add(parameter_row, scale([0] + derivative, -1)), 4)
    w, v, s = len(W) - 1, max(len(constant), len(derivative)) - 1, len(D) - 1
    width, r = w + v, w + v - s

    def rows(t):
        V = add(constant, scale(derivative, t))
        result = []
        for poly, count in ((W, v), (V, w)):
            for j in range(count):
                result.append([0] * j + poly + [0] * (width - j - len(poly)))
        return result

    selected = independent_indices([row[s:] for row in rows(19)])
    require(len(selected) == r, "Projected row rank")
    nonzero = 0
    for t in range(-w - 1, w + 3):
        obtained = rows(t)
        full = [obtained[i] for i in selected]
        high = [row[s:] for row in full]
        gamma = determinant(high)
        nonzero += bool(gamma)
        cofactors = [(-1) ** i * determinant([row[1:] for k, row in enumerate(high) if k != i])
                     for i in range(r)]
        combined = trim([sum(cofactors[i] * full[i][k] for i in range(r)) for k in range(width)])
        require(gamma % D[-1] == 0, "Primitive content division")
        require(combined == scale(D, gamma // D[-1]), "Signed minor gcd identity")
    require(nonzero > 0, "Identically zero purported multiplier")
    return 2 * w + 4


def test_gcd():
    A, B = [-1, 2], [2, 1]
    cases = [
        (mul(power(A, 3), power(B, 2)), mul(A, power(B, 2)), mul(A, B)),
        (mul(power(A, 4), B), [1], [1]),
        (power(A, 4), power(A, 3), power(A, 3)),
        (mul([0, 0, 0, 1], power(A, 2)), mul([0, 1], A), mul([0, 1], A)),
        ([-2, 3], [1, 3], [1]),
        ([1, 1, 1, 1, 1], [], [1]),
    ]
    return sum(gcd_fixture(*case) for case in cases)


def compose_cut(poly, x, order):
    total = []
    for a in reversed(poly):
        total = add(mul(total, x)[:order], [a])
    return total


def test_tangent():
    count = 0
    for numerator, denominator in ((1, 2), (2, 3), (10, 11)):
        root = Fraction(numerator, denominator)
        A = [-numerator, denominator]
        for e in range(2, 6):
            for j in range(1, e + 1):
                W = mul(power(A, e), [2, 1])
                rows = [W] + [[] for _ in range(j)]
                rows[1] = power(A, j - 1)
                if j >= 2:
                    rows[j] = [3, -1]
                for T in (-3, 0, 2, 5):
                    x = [root, Fraction(T, 4) - root, 7, -3]
                    actual = []
                    for i, polynomial in enumerate(rows):
                        term = compose_cut(polynomial, x, j + 1 - i)
                        actual = add(actual, [0] * i + term)
                    actual += [0] * (j + 1 - len(actual))
                    expected = sum(4 ** (j - a) * value(hasse(rows[j - a], a), root)
                                   * (T - 4 * root) ** a for a in range(j + 1))
                    require(not any(actual[:j]), "Lower mixed jets")
                    require(expected == 4**j * actual[j], "First homogeneous tangent")
                    count += 1
                target = root + Fraction(1, 100)
                delta = abs(target - root)
                require(2 ** (len(W) - 1) * abs(value(W, target))
                        >= delta**e * abs(value(hasse(W, e), root)), "Nearest-root factor")
    return count


def report():
    gcd_checks = test_gcd()
    tangent_checks = test_tangent()
    require((Fraction(1) - Fraction(1, 10)) / (1 + Fraction(1, 10)) == Fraction(9, 11),
            "Fixed neighborhood ratio")
    require(Fraction(9, 22) > Fraction(1, 3), "Contact exponent margin")
    require(Fraction(15, 16) + Fraction(1, 128) < Fraction(31, 32), "Nearest-root disk")
    require(Fraction(31, 32) / Fraction(63, 64) == Fraction(62, 63), "Blaschke factor")
    return (
        f"PASS {gcd_checks} signed determinant and primitive gcd identities across six pencils.\n"
        "The multiplier degree bound certifies polynomial identities from the sampled integers.\n"
        f"PASS {tangent_checks} first nonzero tangent jets at three rational moving-root fixtures.\n"
        "PASS nonmonic and repeated roots, changes in total order, nearest-root and disk constants.\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify saved output")
    args = parser.parse_args()
    result = report()
    if args.check:
        require(result == Path(__file__).with_name("floor-output.txt").read_text(), "Saved output mismatch")
    print(result, end="")

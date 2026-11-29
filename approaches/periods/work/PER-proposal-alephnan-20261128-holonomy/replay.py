"""Exact replay for the two-cusp Catalan differential-field calculation."""

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from math import ceil, comb, floor
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure  # noqa: E402


def scale(interval, factor):
    values = [factor * endpoint for endpoint in interval]
    return min(values), max(values)


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def subtract(left, right):
    return add(left, scale(right, -1))


def multiply(left, right):
    values = [a * b for a in left for b in right]
    return min(values), max(values)


def integer_enclosure(interval, places):
    factor = 10**places
    return f"[{floor(factor * interval[0])}, {ceil(factor * interval[1])}]"


def atan_interval(q, terms):
    value = sum((-1)**j * q**(2*j + 1) / (2*j + 1) for j in range(terms))
    adjacent = value + (-1)**terms * q**(2*terms + 1) / (2*terms + 1)
    return min(value, adjacent), max(value, adjacent)


def coefficients(terms):
    """Gauss F coefficients and the square-beta coefficients in D."""
    gauss = [Q(1)]
    beta = [Q(1)]
    for n in range(1, terms):
        gauss.append(gauss[-1] * Q(2*n - 1, 2*n)**2)
        beta.append(beta[-1] * Q(2*n, 2*n + 1)**2)
    return gauss, beta


def positive_sum(q, sequence):
    """All remaining coefficients lie in [0, 1]."""
    value = Q(0)
    for coefficient in reversed(sequence):
        value = coefficient + q * value
    return value, value + q**len(sequence) / (1 - q)


def analytic_fixture():
    w = Q(7, 8)
    x = (w*w - 1) / 16
    terms = 256
    gauss, beta = coefficients(terms)
    a = scale(positive_sum(1 - w*w, gauss), w)
    c = scale(positive_sum(w*w, gauss), w)
    d = scale(positive_sum(w*w, beta), -w*w / 4)

    b_series = [Q(0), Q(1), Q(-3)]
    for n in range(3, terms):
        previous = (4 - 32 * (n - 1)**2) * b_series[n - 1]
        before_previous = 256 * (n - 2)**2 * b_series[n - 2]
        b_series.append((previous - before_previous) / n**2)
    value = Q(0)
    for coefficient in reversed(b_series):
        value = coefficient + x * value
    # The recurrence has absolute multipliers at most 32 and 256.
    # Hence |b_n| <= 40^n since 32/40 + 256/40^2 < 1.
    tail = (40 * abs(x))**terms / (1 - 40 * abs(x))
    b = (value - tail, value + tail)
    pi_bound = subtract(scale(atan_interval(Q(1, 5), 30), 16),
                        scale(atan_interval(Q(1, 239), 30), 4))
    kappa = scale(multiply(pi_bound, pi_bound), Q(1, 16))
    g = scale(enclosure(160), Q(1, 2))
    rhs = add(d, multiply(kappa, c))
    correct = subtract(add(b, multiply(g, a)), rhs)
    reversed_sign = subtract(subtract(b, multiply(g, a)), rhs)
    assert correct[0] < 0 < correct[1]
    assert correct[1] - correct[0] < Q(1, 10**25)
    assert reversed_sign[1] < -Q(1, 2)
    return [
        f"w={w}, x={x}, N={terms}, residuals scaled by 10^20",
        f"  B+(G/2)A-D-kappa*C   {integer_enclosure(correct, 20)}",
        f"  B-(G/2)A-D-kappa*C   {integer_enclosure(reversed_sign, 20)}",
    ]


def wronskian_fixture():
    gauss, beta = coefficients(20)
    c = {2*j + 1: entry for j, entry in enumerate(gauss)}
    d = {2*j + 2: -entry/4 for j, entry in enumerate(beta)}
    wronskian = defaultdict(Q)
    for i, a in c.items():
        for j, b in d.items():
            wronskian[i + j - 1] += (j - i) * a * b
    # (p W(C,D))' = -C/(4w), verified at all powers through w^37.
    for k in range(38):
        value = (k + 1) * (wronskian[k + 2] - wronskian[k])
        assert value == -c.get(k + 1, Q(0)) / 4
    increment = [-4 * wronskian[j] for j in (2, 4, 6, 8)]
    assert increment[0] == 1
    return "  Delta monodromy increment / i, powers 2,4,6,8: " + ", ".join(map(str, increment))


def product(left, right):
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in zip(*right)) for row in left)


def difference(left, right):
    return tuple(tuple(a - b for a, b in zip(row, other)) for row, other in zip(left, right))


def flatten(matrix):
    return [value for row in matrix for value in row]


def insert_pivot(row, pivots):
    """Insert one sparse row in a rational echelon basis."""
    row = {col: Q(value) for col, value in row.items() if value}
    while row:
        index = min(row)
        multiplier = row[index]
        if index not in pivots:
            pivots[index] = {col: value / multiplier for col, value in row.items()}
            return True
        for col, value in pivots[index].items():
            updated = row.get(col, 0) - multiplier * value
            if updated:
                row[col] = updated
            else:
                row.pop(col, None)
    return False


def lie_dimension(generators):
    basis = []
    pivots = {}
    for member in generators:
        if insert_pivot(dict(enumerate(flatten(member))), pivots):
            basis.append(member)
    k = 0
    while k < len(basis):
        first = basis[k]
        for second in basis[:k]:
            bracket = difference(product(first, second), product(second, first))
            if insert_pivot(dict(enumerate(flatten(bracket))), pivots):
                basis.append(bracket)
        k += 1
    return len(basis)


def monodromy_fixture():
    identity = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    zero_matrix = ((0, 0, 0),) * 3
    m0 = ((1, -4, 0), (0, 1, 0), (0, 0, 1))
    m1 = ((1, 0, 0), (2, 1, 0), (0, 0, 1))
    # Local regular pair (A+2V, Z-V/2) at the reflected cusp.
    frame = ((1, 2, 0), (0, 1, 0), (0, -Q(1, 2), 1))
    inverse = ((1, -2, 0), (0, 1, 0), (0, Q(1, 2), 1))
    assert product(frame, inverse) == identity
    reflected = product(inverse, product(m1, frame))
    assert reflected == ((-3, -8, 0), (2, 5, 0), (1, 2, 1))
    matrices = [m0, m1, reflected]
    for powers in [(1, 1, 1), (2, 3, 5), (7, 4, 9)]:
        logs = []
        for matrix, exponent in zip(matrices, powers):
            power = identity
            for _ in range(exponent):
                power = product(power, matrix)
            log = difference(power, identity)
            assert product(log, log) == zero_matrix
            logs.append(log)
        assert lie_dimension(logs[:2]) == 3
        assert lie_dimension(logs) == 5
    return "  Lie dimensions at (0,1) and (0,1,-1): 3 and 5 at powers (1,1,1), (2,3,5), (7,4,9)"


def rank_dimensions(degree, extension_degree):
    """Expand every monomial after Y=Z-gX, then impose low Z orders.

    For finite e use the irreducible g^e-2 over Q. For infinity keep the
    powers of g formally independent. The rank calculation avoids the
    restriction to the determinant quadric used in the proof.
    """
    rows = [defaultdict(dict) for _ in range(degree + 1)]
    columns = 0
    for x0 in range(degree + 1):
        for x1 in range(degree - x0 + 1):
            for y0 in range(degree - x0 - x1 + 1):
                y1 = degree - x0 - x1 - y0
                for z0 in range(y0 + 1):
                    for z1 in range(y1 + 1):
                        power = y0 + y1 - z0 - z1
                        coefficient = (-1)**power * comb(y0, z0) * comb(y1, z1)
                        if extension_degree is not None:
                            quotient, power = divmod(power, extension_degree)
                            coefficient *= 2**quotient
                        terms = (x0 + y0 - z0, x1 + y1 - z1, z0, z1, power)
                        rows[z0 + z1][terms][columns] = coefficient
                columns += 1
    pivots = {}
    dimensions = [columns]
    for current_order in rows:
        for row in current_order.values():
            insert_pivot(row, pivots)
        dimensions.append(columns - len(pivots))
    assert columns == comb(degree + 3, 3)
    return dimensions


def predicted_dimension(degree, order, extension_degree):
    total = 0
    for j in range(degree // 2 + 1):
        k = degree - 2*j
        remaining = max(order - j, 0)
        if extension_degree is None and remaining:
            continue
        quotient_dimension = max(k + 1 - (extension_degree or 0) * remaining, 0)
        total += (k + 1) * quotient_dimension
    return total


def filtration_fixture():
    checked = 0
    rows = []
    models = (1, 2, 3, 5, None)
    for degree in range(9):
        extremal = []
        for extension_degree in models:
            actual = rank_dimensions(degree, extension_degree)
            expected = [predicted_dimension(degree, order, extension_degree)
                        for order in range(degree + 2)]
            assert actual == expected, (degree, extension_degree, actual, expected)
            extremal.append(actual[degree // 2])
            checked += len(actual)
        if degree and degree % 2 == 0:
            rows.append(f"  D={degree}  " + " ".join(map(str, extremal)))
    return [
        f"rank comparisons: {checked} for D=0..8, m=0..D+1, e=1,2,3,5,infinity",
        "dimensions at m=D/2, in the same e order",
        *rows,
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with output.txt")
    check = parser.parse_args().check
    lines = [*analytic_fixture(), wronskian_fixture(), monodromy_fixture(), *filtration_fixture()]
    evidence = "\n".join(lines) + "\n"
    if check:
        expected = Path(__file__).with_name("output.txt").read_text(encoding="utf-8")
        if evidence != expected:
            raise SystemExit("output differs from the frozen certificate")
    sys.stdout.write(evidence)


if __name__ == "__main__":
    main()

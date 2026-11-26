"""The original (48, 7, 4, 4, 2) Catalan determinant, over the rationals."""

from fractions import Fraction as F
from math import comb, gcd, lcm


def chebyshev(count, second=False):
    rows = [[1], [0, 2 if second else 1]]
    for degree in range(2, count + 1):
        row = [0] + [2 * value for value in rows[-1]]
        for i, value in enumerate(rows[-2]):
            row[i] -= value
        rows.append(row)
    return rows[: count + 1]


def row_weights(poly, shift, order):
    """Coefficients of (1-t)^order t^shift poly(1/t)."""
    weights = [0] * (shift + order + 1)
    for j in range(order + 1):
        factor = (-1) ** j * comb(order, j)
        for i, value in enumerate(poly):
            weights[shift - i + j] += factor * value
    return weights


def moment_tables(size, columns):
    """M^0, Z^0, and the coefficient of G, equations (9)--(17)."""
    c = [F(comb(2 * i, i), 4**i) for i in range((size + 1) // 2)]
    m = [F(0) if i % 2 else 2 / ((i + 1) * c[i // 2]) for i in range(size)]
    minus = [F(0), F(2)]
    plus = [F(0), F(0)]
    for d in range(2, size):
        minus.append(((d - 1) * minus[d - 2] + m[d - 2] + m[d - 1]) / d)
        plus.append(((d - 2) * plus[d - 2] + F(2, d - 1)) / (d - 1))
    harmonic = [F(0)]
    harmonic2 = [F(0)]
    for i in range(1, size):
        harmonic.append(harmonic[-1] + F(1, i))
        harmonic2.append(harmonic2[-1] + F(1, i * i))
    constant, zeta_free, slope = [], [], []
    for i in range(size):
        row = [minus[i]]
        for j in range(1, columns):
            row.append(plus[j] if i == 0 else constant[i - 1][j - 1] - m[i - 1] / j)
        constant.append(row)
        zeta_free.append(
            [
                -harmonic2[i] if i == j else (harmonic[i] - harmonic[j]) / (i - j)
                for j in range(columns)
            ]
        )
        slope.append(
            [
                4 * c[(i - j) // 2] if i >= j and (i - j) % 2 == 0 else F(0)
                for j in range(columns)
            ]
        )
    return constant, zeta_free, slope


def filtered_integers(table, b, q, n):
    weights = [(-1) ** j * comb(q, j) for j in range(q + 1)]
    den = lcm(*(x.denominator for row in table for x in row))
    filtered = []
    for row in table:
        integers = [x.numerator * (den // x.denominator) for x in row]
        filtered.append(
            [
                sum(w * integers[b + k + j] for j, w in enumerate(weights))
                for k in range(n)
            ]
        )
    return filtered, den


def combine_rows(weights, rows, n):
    result = [0] * n
    for w, row in zip(weights, rows):
        if w:
            result = [old + w * x for old, x in zip(result, row)]
    return result


def integer_pencil(index, *, auxiliary=False):
    """Return A, B, and s with det(A+xB) = s Delta_index(x) for square input.

    With auxiliary=True append row n for the published mod-101 checks.
    """
    if index < 1:
        raise ValueError("index must be positive")
    n, b, q, g, h = (v * index for v in (48, 7, 4, 4, 2))
    length = n + b + q
    shift = length + g - 1
    tables = moment_tables(shift + h + 1, length)
    (m, md), (z, zd), (v, vd) = [filtered_integers(t, b, q, n) for t in tables]
    den = lcm(md, 2 * zd, vd)
    scale_m, scale_z, scale_v = den // md, -3 * (den // (2 * zd)), den // vd
    last = n - 1 + int(auxiliary)
    tpoly = chebyshev(last - g)
    upoly = chebyshev(last - g - 1, second=True)
    a, slope = [], []
    for r in range(last + 1):
        d = abs(r - g)
        p = row_weights(tpoly[d], shift, h)
        companion = row_weights(upoly[d - 1], shift, h) if d else []
        signed_z = scale_z * ((r > g) - (r < g))
        mrow, zrow = combine_rows(p, m, n), combine_rows(companion, z, n)
        a.append([scale_m * x + signed_z * y for x, y in zip(mrow, zrow)])
        slope.append([scale_v * x for x in combine_rows(p, v, n)])
    if auxiliary:
        return a, slope, den  # common ENTRY denominator
    scale = F(den**n)
    for left, right in zip(a, slope):
        content = gcd(*left, *right)
        if content:
            left[:] = [x // content for x in left]
            right[:] = [x // content for x in right]
            scale /= content
    return a, slope, scale


def bareiss(matrix):
    """Integer determinant by pivoted, fraction-free elimination."""
    rows = [row.copy() for row in matrix]
    n = len(rows)
    previous = sign = 1
    for j in range(n - 1):
        if not rows[j][j]:
            pivot_row = next((i for i in range(j + 1, n) if rows[i][j]), None)
            if pivot_row is None:
                return 0
            rows[j], rows[pivot_row] = rows[pivot_row], rows[j]
            sign = -sign
        pivot = rows[j][j]
        head = rows[j][j + 1 :]
        for row in rows[j + 1 :]:
            factor = row[j]
            row[j + 1 :] = [
                (pivot * x - factor * y) // previous for x, y in zip(row[j + 1 :], head)
            ]
        previous = pivot
    return sign * rows[-1][-1]


def evaluate_matrix(a, b, x):
    return [[v + x * w for v, w in zip(left, right)] for left, right in zip(a, b)]


def interpolate_consecutive(values):
    """Recover integer monomial coefficients from values at 0, 1, ..., d."""
    differences = list(values)
    falling = [1]
    coefficients = [0] * len(values)
    factorial = 1
    for k in range(len(values)):
        multiplier, remainder = divmod(differences[0], factorial)
        if remainder:
            raise ValueError("nonintegral difference coefficient")
        for j, x in enumerate(falling):
            coefficients[j] += multiplier * x
        falling = [b - k * a for a, b in zip(falling + [0], [0] + falling)]
        factorial *= k + 1
        differences = [b - a for a, b in zip(differences, differences[1:])]
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def primitive_pencil(index):
    a, b, scale = integer_pencil(index)
    # The g pairs of rows r=g-d and r=g+d have identical slopes.
    degree_bound = 44 * index
    values = [bareiss(evaluate_matrix(a, b, j)) for j in range(degree_bound + 1)]
    coeffs = interpolate_consecutive(values)
    content = gcd(*coeffs)
    if not content:
        raise ValueError("zero determinant polynomial")
    if coeffs[-1] < 0:
        content = -content
    return [c // content for c in coeffs], scale / content

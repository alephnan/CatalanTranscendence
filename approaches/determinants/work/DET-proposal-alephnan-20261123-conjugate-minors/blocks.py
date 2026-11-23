"""Exact blocks for the coefficient of the highest possible determinant power."""

from fractions import Fraction
from math import comb, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
PREDECESSOR = HERE.parent / "DET-proposal-alephnan-20261122-prime-factors"
sys.path.append(str(PREDECESSOR))
from base_matrices import determinant_mod, rational_determinant

DESIGN = (58, 9, 3, 5, 3)


def differences(order):
    return [(-1)**j * comb(order, j) for j in range(order + 1)]


def arcsine(k):
    if k < 0 or k % 2:
        return Fraction(0)
    return Fraction(comb(k, k // 2), 2**k)


def top_blocks(design=DESIGN, index=1):
    """Return the ordinary and carry-shifted slope blocks, then the paired rows."""
    n, b, q, g, h = (c * index for c in design)
    d = n - g
    length = n + b + q
    start = 2*g + q + h
    order = h + q
    moments = [arcsine(k) for k in range(start + d)]
    weights = differences(order)
    series = [
        sum(weights[j] * moments[k-j] for j in range(min(order, k) + 1))
        for k in range(len(moments))
    ]

    def slope(shift):
        return [
            [series[j] if j >= 0 else Fraction(0)
             for j in range(start+i-shift, start+i-shift-n, -1)]
            for i in range(d)
        ]

    harmonic = [Fraction(0)]
    for j in range(1, length + g + h):
        harmonic.append(harmonic[-1] + Fraction(1, j))

    # All the first arguments exceed the column arguments, including the endpoints.
    row_weights = differences(h)
    col_weights = differences(q)
    bottom = []
    for i in range(length, length + g):
        filtered = [
            sum(w * (harmonic[i+a] - harmonic[j]) / (i+a-j)
                for a, w in enumerate(row_weights))
            for j in range(b, length)
        ]
        bottom.append([sum(w * filtered[k+v] for v, w in enumerate(col_weights))
                       for k in range(n)])
    return slope(0), slope(1), bottom


def base_specializations(design=DESIGN):
    ordinary, carry, paired = top_blocks(design)
    return [
        [[x + sign*y for x, y in zip(row, shifted)]
         for row, shifted in zip(ordinary, carry)] + paired
        for sign in (0, 1, -1)
    ]


def exact_det(rows):
    denominator = lcm(*(value.denominator for row in rows for value in row))
    integral = [[value.numerator * (denominator // value.denominator)
                 for value in row] for row in rows]
    return rational_determinant(integral, denominator)


def residue(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def mod_det(rows, prime):
    return determinant_mod([[residue(x, prime) for x in row] for row in rows], prime)


def row_multiplier(design, index=1):
    n, _, _, g, h = (c * index for c in design)
    d = n - g
    sign = (-1)**(g*d + comb(d, 2) + h*d)
    return sign * 3**g * 2**(2*d + comb(d-1, 2) + comb(g, 2))

"""Primitive polynomial for the 2 by 2 shifted-Hankel diagonal lift in DET-0001."""

from fractions import Fraction
from math import gcd, lcm


def primitive_lift(k: int) -> tuple[int, int, int]:
    """Return ascending coefficients, with gcd one and positive leading term."""
    if k < 0:
        raise ValueError("k must be nonnegative")
    partial = sum((Fraction((-1)**j, (2*j + 1)**2) for j in range(k)), Fraction(0))
    a = Fraction(1, (2*k + 1)**2)
    b = Fraction(1, (2*k + 3)**2)
    signed_b = (-1)**k * b
    coefficients = (
        3 * partial**2 - 2 * signed_b * partial - a**2,
        -6 * partial + 2 * signed_b,
        Fraction(3),
    )
    denominator = lcm(*(c.denominator for c in coefficients))
    integers = tuple(c.numerator * (denominator // c.denominator) for c in coefficients)
    content = gcd(*integers)
    constant, linear, quadratic = integers
    return constant // content, linear // content, quadratic // content

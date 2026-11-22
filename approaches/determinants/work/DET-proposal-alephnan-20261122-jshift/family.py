"""Exact arithmetic for det(H_k + J H_{k+2} J); no third-party dependencies."""

from fractions import Fraction
from math import gcd, lcm


def rational_coefficients(k: int) -> tuple[Fraction, Fraction, Fraction]:
    """Return the raw determinant coefficients in ascending powers of X."""
    if k < 0:
        raise ValueError("k must be nonnegative")
    partial = sum(
        (Fraction((-1) ** j, (2 * j + 1) ** 2) for j in range(k)),
        Fraction(0),
    )
    a, b, c, d = (Fraction(1, (2 * k + 2 * j + 1) ** 2) for j in range(4))
    delta, eta = b - a, d - c
    linear_in_tail = 2 * (3 * delta + eta)
    constant_in_tail = delta * (2 * delta + eta) - (b - c) ** 2
    signed_linear = (-1) ** k * linear_in_tail
    return (
        4 * partial ** 2 - signed_linear * partial + constant_in_tail,
        -8 * partial + signed_linear,
        Fraction(4),
    )


def normalize(coefficients: tuple[Fraction, ...]) -> tuple[tuple[int, ...], int, int]:
    """Return primitive coefficients, denominator L and signed content c.

    P = (L/c) F, with positive leading coefficient. The zero polynomial
    has no positive-leading primitive normalization and is rejected.
    """
    if not coefficients or coefficients[-1] == 0:
        raise ValueError("the leading coefficient must be nonzero")
    denominator = lcm(*(value.denominator for value in coefficients))
    integers = tuple(int(value * denominator) for value in coefficients)
    content = gcd(*integers)
    if integers[-1] < 0:
        content = -content
    return tuple(value // content for value in integers), denominator, content


def matrix_value(k: int, x: Fraction) -> Fraction:
    """Evaluate the original matrix via the recurrence, not the expansion."""
    if k < 0:
        raise ValueError("k must be nonnegative")
    tails = [Fraction(x)]
    for j in range(k + 4):
        tails.append(Fraction(1, (2 * j + 1) ** 2) - tails[-1])
    top = tails[k] + tails[k + 2]
    off = tails[k + 1] - tails[k + 3]
    bottom = tails[k + 2] + tails[k + 4]
    return top * bottom - off ** 2


def evaluate(coefficients: tuple, x: Fraction) -> Fraction:
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * x + coefficient
    return value


def prime_valuation(value: Fraction, prime: int) -> int:
    """Return v_p(value) for nonzero value and a supplied prime p >= 2."""
    if value == 0 or prime < 2:
        raise ValueError("a nonzero rational and a prime >= 2 are required")
    numerator, denominator = abs(value.numerator), value.denominator
    valuation = 0
    while numerator % prime == 0:
        numerator //= prime
        valuation += 1
    while denominator % prime == 0:
        denominator //= prime
        valuation -= 1
    return valuation

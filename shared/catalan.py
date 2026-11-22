"""Exact real intervals used by the Catalan constant research tracks."""

from collections.abc import Sequence
from fractions import Fraction

Interval = tuple[Fraction, Fraction]


def enclosure(terms: int, *, offset: int = 0) -> Interval:
    """Enclose u_k = sum_j (-1)^j/(2k+2j+1)^2, where k = offset.

    At k = 0 the result encloses G. See approaches/enclosures/README.md
    for the positive remainder and the recurrence for its moments.
    """
    if terms < 0 or offset < 0:
        raise ValueError("terms and offset must be nonnegative")

    a = 2 * offset + 1
    plain_moment = Fraction(1, a)
    log_moment = Fraction(1, a * a)
    partial = Fraction(0)
    divisor = 2
    for n in range(1, terms + 1):
        partial += log_moment / divisor
        denominator = a + 2 * n
        factor = Fraction(2 * n, denominator)
        log_moment = factor * (log_moment + plain_moment / denominator)
        plain_moment *= factor
        divisor *= 2

    half_tail_bound = log_moment / divisor
    return partial + half_tail_bound, partial + 2 * half_tail_bound


def polynomial_interval(coefficients: Sequence[int], bounds: Interval) -> Interval:
    """Enclose P(x) for x in bounds. Give coefficients in ascending order."""
    if not coefficients:
        raise ValueError("a polynomial needs at least one coefficient")
    left, right = bounds
    if left > right:
        raise ValueError("reversed interval")

    low = high = Fraction(coefficients[-1])
    for coefficient in reversed(coefficients[:-1]):
        products = (low * left, low * right, high * left, high * right)
        low = coefficient + min(products)
        high = coefficient + max(products)
    return low, high

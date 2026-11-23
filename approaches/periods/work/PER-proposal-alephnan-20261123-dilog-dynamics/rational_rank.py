"""Exact divisor-symbol ranks without factoring polynomials.

For h=N/D in Q(u), the integral argument is i*h(u). Supply each map as a
pair of integer coefficient lists in ascending powers. The calculation uses
a polynomial interpolation bound, so a returned rank is exact.
"""

from fractions import Fraction
from itertools import combinations, zip_longest


def trimmed(coefficients):
    result = list(coefficients)
    while result and result[-1] == 0:
        result.pop()
    return result


def fiber_degree(numerator, denominator):
    """Degree of N*D*(D-N)*(D+N), a common pole denominator for one map."""
    numerator = trimmed(numerator)
    denominator = trimmed(denominator)
    if not denominator:
        raise ValueError("The denominator must be nonzero.")
    entries = list(zip_longest(numerator, denominator, fillvalue=0))
    pivot_n, pivot_d = next((n, d) for n, d in entries if d)
    if all(n * pivot_d == d * pivot_n for n, d in entries):
        raise ValueError("The substitution must be nonconstant.")
    difference = trimmed([d - n for n, d in entries])
    total = trimmed([d + n for n, d in entries])
    return sum(len(poly) - 1 for poly in (numerator, denominator, difference, total))


def value_and_derivative(coefficients, point):
    value = derivative = 0
    for coefficient in reversed(coefficients):
        derivative = derivative * point + value
        value = value * point + coefficient
    return value, derivative


def log_derivatives(rational_map, point):
    """Return (dlog A/du, dlog B/du) or None at an excluded sample point."""
    numerator, denominator = rational_map
    n, dn = value_and_derivative(numerator, point)
    d, dd = value_and_derivative(denominator, point)
    if n * d * (d - n) * (d + n) == 0:
        return None
    wronskian = dn * d - n * dd
    return Fraction(wronskian, n * d), Fraction(-2 * wronskian, d * d - n * n)


def symbol_columns(maps):
    """Represent the alternating tensors in a common injective sample basis."""
    maps = list(maps)
    if not maps:
        return []
    degree = sum(fiber_degree(*rational_map) for rational_map in maps)
    samples = []
    # At most degree integers are excluded by the common denominator.
    for point in range(2 * degree):
        values = [log_derivatives(rational_map, point) for rational_map in maps]
        if None in values:
            continue
        samples.append(values)
        if len(samples) == degree:
            break
    if len(samples) != degree:
        raise ArithmeticError("Insufficient regular interpolation points.")
    columns = [[] for _ in maps]
    for first, second in combinations(samples, 2):
        for index, ((a1, b1), (a2, b2)) in enumerate(zip(first, second)):
            columns[index].append(a1 * b2 - a2 * b1)
    return columns


def rank(columns):
    """Column rank over Q by exact elimination."""
    basis = {}
    for column in columns:
        vector = list(map(Fraction, column))
        for index, entry in enumerate(vector):
            if not entry:
                continue
            if index not in basis:
                basis[index] = [value / entry for value in vector[index:]]
                break
            for offset, value in enumerate(basis[index]):
                vector[index + offset] -= entry * value
    return len(basis)

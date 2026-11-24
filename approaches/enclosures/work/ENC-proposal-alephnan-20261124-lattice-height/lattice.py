"""Exact arithmetic shared by the certificate checker and basis finder."""
from fractions import Fraction
from math import isqrt


def ceiling(n, d):
    return -((-n) // d)


def catalan_interval(bits):
    """Upper/lower endpoints in integer units of 2**-bits (ENC-0001)."""
    unit = 1 << bits
    plain_lo = plain_hi = log_lo = log_hi = unit
    total_lo = total_hi = 0
    for n in range(1, bits + 1):
        total_lo += log_lo >> n
        total_hi += ceiling(log_hi, 1 << n)
        odd = 2*n+1
        log_lo = 2*n*(odd*log_lo + plain_lo) // (odd*odd)
        log_hi = ceiling(2*n*(odd*log_hi + plain_hi), odd*odd)
        plain_lo = 2*n*plain_lo // odd
        plain_hi = ceiling(2*n*plain_hi, odd)
    # Remaining Euler weight is 2**-bits; each remaining moment <= 1.
    return total_lo, total_hi + 1


def power_intervals(lo, hi, bits, degree):
    unit = 1 << bits
    if not 0 < lo <= hi < unit:
        raise ValueError("positive unit interval required")
    result = [(unit, unit)]
    for _ in range(degree):
        a, b = result[-1]
        result.append((a*lo // unit, ceiling(b*hi, unit)))
    return result



def coordinates(lo, hi, bits, dimension, reciprocal=False):
    """Enclose (1,x,...,x**dimension) or (1,x+1/x,...)."""
    powers = power_intervals(lo, hi, bits, dimension)
    if not reciprocal:
        return powers
    unit_squared = 1 << (2*bits)
    return [powers[0]] + [(a+unit_squared//b, b+ceiling(unit_squared,a))
                         for a,b in powers[1:]]


def nearest(powers, bits, scale_bits):
    denominator = 1 << (bits-scale_bits)
    result = []
    for a, b in powers:
        t = (2*a + denominator) // (2*denominator)
        if not (2*t-1)*denominator < 2*a <= 2*b < (2*t+1)*denominator:
            raise ArithmeticError("rounding interval intersects half-integer")
        result.append(t)
    return result


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def bareiss(matrix, *, gram=False):
    """Return determinant (or all leading minors for a positive Gram matrix)."""
    n = len(matrix)
    if not n or any(len(row) != n for row in matrix):
        raise ValueError("square integer matrix required")
    a = [row[:] for row in matrix]
    minors = [1]
    sign = 1
    for k in range(n-1):
        if not a[k][k]:
            if gram:
                raise ValueError("singular Gram matrix")
            row = next((j for j in range(k+1,n) if a[j][k]), None)
            if row is None:
                return 0
            a[k], a[row] = a[row], a[k]
            sign = -sign
        pivot = a[k][k]
        previous = minors[-1]
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator = pivot*a[i][j] - a[i][k]*a[k][j]
                a[i][j], remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError("inexact Bareiss division")
        minors.append(pivot)
    minors.append(a[-1][-1])
    return minors if gram else sign * minors[-1]


def bound_basis(coefficients, rounded):
    n = len(rounded)
    if len(coefficients) != n or abs(bareiss(coefficients)) != 1:
        raise ValueError("basis change must be unimodular")
    rows = [row + [dot(row, rounded)] for row in coefficients]
    gram = [[dot(row, other) for other in rows] for row in rows]
    minors = bareiss(gram, gram=True)
    if any(det <= 0 for det in minors) or minors[-1] != 1+dot(rounded,rounded):
        raise ArithmeticError("Gram determinant mismatch")
    minimum = min(Fraction(b,a) for a,b in zip(minors,minors[1:]))
    d = n-1
    # If H(P) <= H and |P(G)| <= H/S then the squared norm <= K H²/4.
    K = 4*n + (d+2)**2
    max_height = isqrt((4*minimum.numerator - 1) // (K*minimum.denominator))
    return max_height, minimum

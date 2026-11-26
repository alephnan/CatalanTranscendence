"""Check all small quadratic values by a congruence sweep independent of the lattice."""

from fractions import Fraction
from math import comb


def binomial_enclosure(terms):
    """Evaluate the finite binomial sums of ENC-0001 directly at offset zero."""
    moments = [
        sum(Fraction((-1)**j * comb(n, j), (2*j + 1)**2) for j in range(n + 1))
        for n in range(terms + 1)
    ]
    partial = sum(moments[n] / 2**(n + 1) for n in range(terms))
    half_tail = moments[terms] / 2**(terms + 1)
    return partial + half_tail, partial + 2 * half_tail


def quadratic_range(a, b, c, low, high):
    values = [a + x * (b + c*x) for x in (low, high)]
    if c:
        vertex = Fraction(-b, 2*c)
        if low < vertex < high:
            values.append(a + vertex * (b + c*vertex))
    return min(values), max(values)


def congruence_sweep(height, cutoff, bounds):
    low, high = bounds
    p, q = 150_820_265, 164_657_129
    denominator = 10**12
    numerator = 138_146_173_644_690_629_018
    approx_square = Fraction(numerator, denominator)
    linear_error = max(abs(q*x - p) for x in (low, high))
    square_error = max(abs(q*x*x - approx_square) for x in (low, high))
    if low <= 0 or q <= 2*height:
        raise ValueError("The bounds require a positive interval and q > 2H")
    if q*cutoff + height*(linear_error + square_error) >= Fraction(1, 2000):
        raise ValueError("The triangle inequality exceeds the congruence window")
    inverse = pow(p, -1, q)

    near_integer = in_box = 0
    hits = {}
    for c in range(height + 1):
        whole, remainder = divmod(c*numerator, denominator)
        if min(remainder, denominator - remainder) * 2000 > denominator:
            continue
        near_integer += 1
        # The integer q*a + p*b must be the nearest integer to -c*numerator/denominator.
        target = -whole - int(2*remainder > denominator)
        b = (target * inverse) % q
        if 2*b > q:
            b -= q
        a = (target - p*b) // q
        if max(abs(a), abs(b)) > height:
            continue
        if c == 0 and (b < 0 or (b == 0 and a <= 0)):
            continue
        in_box += 1
        left, right = quadratic_range(a, b, c, low, high)
        if -cutoff <= left <= right <= cutoff:
            hits[a, b, c] = (left, right)
        elif left <= cutoff and right >= -cutoff:
            raise ValueError(f"Unresolved cutoff for {(a, b, c)}")
    return near_integer, in_box, hits

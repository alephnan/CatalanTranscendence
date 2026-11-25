"""Exact algebra, denominator and finite norm checks for the sparse Taylor test."""

from fractions import Fraction as Q
from math import comb, isqrt, lcm
from pathlib import Path
import sys


def verify_charts():
    count = 0
    for denominator in range(2, 16):
        for numerator in range(1, denominator):
            k = Q(numerator, denominator)
            rho = 2 * k / (1 - k * k)
            cutoff = rho * k
            q_one = rho / k
            assert (q_one - rho**2 / q_one) / 2 == 1
            assert (cutoff - rho**2 / cutoff) / 2 == -1
            b_zero_squared = rho**2 - cutoff**2
            b_one_squared = q_one**2 - cutoff**2
            v_squared = b_zero_squared / b_one_squared
            assert v_squared == k**2 / (1 + k**2)
            radius = b_one_squared * (1 + k**2) / (2 * q_one)
            assert radius == (1 - v_squared) ** -2
            count += 1
    return count


def sqrt_bounds(value):
    denominator = 1 << 144
    scaled = value * denominator**2
    root = isqrt(scaled.numerator // scaled.denominator)
    return Q(root, denominator), Q(root + 1, denominator)


def b_bounds(point, rho, cutoff):
    lo, hi = sqrt_bounds(point**2 + rho**2)
    return (
        sqrt_bounds((point + lo)**2 - cutoff[1]**2)[0],
        sqrt_bounds((point + hi)**2 - cutoff[0]**2)[1],
    )


def small_log_bounds(value):
    """Log for a rational in [1/2, 2], with a geometric remainder."""
    v = (value - 1) / (value + 1)
    assert abs(v) <= Q(1, 3)
    power = v
    total = Q(0)
    for k in range(40):
        total += 2 * power / (2*k + 1)
        power *= v*v
    error = 2 * abs(power) / (81 * (1 - v*v))
    return total - error, total + error


LOG_TWO = small_log_bounds(Q(2))


def log_bounds(value):
    assert value > 0
    if value < 1:
        lo, hi = log_bounds(1 / value)
        return -hi, -lo
    shifts = value.numerator.bit_length() - value.denominator.bit_length()
    lo, hi = small_log_bounds(value / (1 << shifts))
    return lo + shifts*LOG_TWO[0], hi + shifts*LOG_TWO[1]


def check_contracted(n, order, degree, goal):
    """The full RHS of (4) at H=1 is below 1/goal."""
    rho = Q(order, n)
    scale = Q(order**2, n)
    c = 1 / (8 * (1 + scale))
    t = 1 / (1 - 2*c)
    w = c / (1-c)
    lo, hi = sqrt_bounds(1 + rho**2)
    cutoff = lo - 1, hi - 1
    b0 = b_bounds(Q(0), rho, cutoff)
    b1 = b_bounds(Q(1), rho, cutoff)
    bt = b_bounds(t, rho, cutoff)
    # Each extremum uses the monotonicity of (x-y)/(x+y).
    h_lo = (bt[0] - b1[1]) / (bt[0] + b1[1]) / w
    blaschke_hi = (bt[1] - b0[0]) / (bt[1] + b0[0])
    pre = 4 * (degree + 1) * Q(4, 3)**degree / (c * (1 + w)**2)
    log_rhs_hi = (log_bounds(pre)[1] - (n+2)*log_bounds(h_lo)[0]
                  + order*log_bounds(blaschke_hi)[1])
    assert log_rhs_hi < -log_bounds(Q(goal))[1]
    # Test the full unconstricted bound at its optimum, with its stated prefactor.
    v = rho / 2
    loose = (log_bounds((n+1)*(degree+1)*Q(4, 3)**degree)[0]
             - 2*n*log_bounds(1-v*v)[1]
             + order*log_bounds((1-v)/(1+v))[0])
    assert loose > 0


def determinant_integer(rows):
    matrix = [list(row) for row in rows]
    previous = 1
    for pivot_index in range(len(matrix) - 1):
        pivot = matrix[pivot_index][pivot_index]
        assert pivot != 0
        for i in range(pivot_index + 1, len(matrix)):
            for j in range(pivot_index + 1, len(matrix)):
                value = pivot * matrix[i][j] - matrix[i][pivot_index] * matrix[pivot_index][j]
                assert value % previous == 0
                matrix[i][j] = value // previous
        previous = pivot
    return matrix[-1][-1]


def check_minors():
    count = 0
    for n in (5, 12, 20, 41, 63, 102):
        for order in range(2, min(12, n) + 1):
            for step in {1, n // (order - 1)}:
                rows = [[(-1)**(column * step + t) * comb(column*step, t)
                         for column in range(order)] for t in range(order)]
                assert abs(determinant_integer(rows)) == step**(order * (order-1)//2)
                count += 1
    return count


def multiply(a, b):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(len(a))]


def check_rows():
    count = 0
    length = 18
    germ = [Q(1)]
    for t in range(1, length):
        germ.append(sum(Q((-1)**b * comb(t-1, b-1), 2**t * (2*b+1)**2)
                        for b in range(1, t+1)))
    for degree in (2, 6, 10):
        powers = [[Q(1)] + [Q(0)]*(length-1)]
        for _ in range(degree):
            powers.append(multiply(powers[-1], germ))
        for t in range(length):
            common = 2**t
            for h in range(1, min(t, degree) + 1):
                common *= lcm(*range(1, 2*(t//h) + 2, 2))**2
            for i in (0, 1, 3, 16, 37):
                for series in powers:
                    coefficient = sum((-1)**(i-j) * comb(i, j) * series[t-j]
                                      for j in range(min(i, t) + 1))
                    assert (common*coefficient).denominator == 1
                    count += 1
    return count


def replay():
    cases = ((10**12, 5*10**6, 2, 30), (10**16, 6*10**8, 6, 500))
    lines = [f"Rational conformal parameter identities: {verify_charts()}",
             f"Scalar Vandermonde minors: {check_minors()}",
             f"Cleared exact Taylor coefficients of centered monomials: {check_rows()}"]
    for n, order, degree, goal in cases:
        check_contracted(n, order, degree, goal)
        lines.append(f"n={n} M={order} m={degree} H=1: bound (4) < 1/{goal}, bound (1) > 1")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    result = replay()
    if sys.argv[1:] == ["--check"]:
        assert result == Path(__file__).with_name("output.txt").read_text(encoding="utf-8")
    elif sys.argv[1:]:
        raise SystemExit("usage: python -B replay.py [--check]")
    print(result, end="")

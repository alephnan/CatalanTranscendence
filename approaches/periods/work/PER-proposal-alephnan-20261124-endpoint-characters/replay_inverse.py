"""Certify the algebraic inequalities and comparison germ in inverse.md."""

from fractions import Fraction as F
from math import isqrt


def sqrt_interval(radicand):
    scale = 10**12
    lower = isqrt(radicand * scale**2)
    return F(lower, scale), F(lower + 1, scale)


def margin_power(c, b, degree):
    """Enclose exp(12 * (L(c/b) - degree * log(b))) by rationals."""
    assert 0 < c < 2 * b
    root_lo, root_hi = sqrt_interval(8 * b * (2 * b - c))
    v_lo = c / (4 * b - c + root_hi)
    v_hi = c / (4 * b - c + root_lo)
    root_lo, root_hi = sqrt_interval(8)
    x_lo = 1 / (3 + root_hi)
    x_hi = 1 / (3 + root_lo)

    def disk_factor(x, v):
        return x * (1 + v) ** 2 / (1 - x * v) ** 2

    assert 0 < x_lo <= x_hi < 1 and 0 < v_lo <= v_hi < 1
    lower = disk_factor(x_lo, v_lo) ** 12 / (b ** (12 * degree) * v_hi**19)
    upper = disk_factor(x_hi, v_hi) ** 12 / (b ** (12 * degree) * v_lo**19)
    return lower, upper


def check_centers():
    denominators = (6, 11, 16, 21, 26, 31, 36)
    for b in denominators:
        assert margin_power(1, b, 2)[0] > 1
    assert margin_power(1, 41, 2)[1] < 1
    assert margin_power(2, 6, 2)[1] < 1
    assert margin_power(1, 6, 3)[1] < 1

    # e < 11/4 follows by summing through 1/3! and bounding the
    # remaining series by a geometric series with ratio 1/5.
    assert 1 + 1 + F(1, 2) + F(1, 6) + F(1, 24) / (1 - F(1, 5)) < F(11, 4)
    assert margin_power(1, 6, 1)[0] > F(11, 4) ** 30
    print("positive quadratic margins for b =", denominators)
    print("negative margins at all three classification boundaries")
    print("L(1/6) - log(6) > 5/2")


def check_comparison_germ():
    num_slope = -F(64, 63)
    den_slope = -F(4, 7)
    c = -F(98, 253161)
    eta = F(1, 2**16)

    def h(v):
        return (1 + num_slope * v) / (1 + den_slope * v)

    assert num_slope - den_slope == -F(4, 9)
    assert (num_slope - den_slope) / 8 == -F(1, 18)
    max_h = max(abs(h(1)), abs(h(-1)))
    assert max_h == F(127, 99)
    disk_bound = max_h + abs(c) + 48 * eta * (8 * (F(4, 3) + 1 + F(4, 9)) + 1)
    assert disk_bound < F(4, 3)

    # Check (A + B*v) * (1 - 4*v/7) equals the numerator of h
    # after replacing v^2 by 46*v-1 at u=1/6.
    a = F(10895, 11007)
    b = F(196, 11007)
    assert a - b * den_slope == 1
    assert b + a * den_slope + 46 * b * den_slope == num_slope
    assert b + 46 * c == 0
    beta = a - c
    assert beta == F(83561, 84387)
    assert beta.numerator * pow(beta.denominator, -1, 5) % 5 == 3

    # The analytic correction apart from f and the logarithm is
    # integral at 5. The multiplier of f has unit constant eta.
    for coefficient in (num_slope, den_slope, c, eta, F(4, 9)):
        assert coefficient.denominator % 5
    assert eta.numerator % 5
    print("comparison germ derivative and disk bound verified")
    print("g(1/6) =", beta, "with residue 3 modulo 5")


def check_uniform_slack():
    # These are the squared boundary majorants in cyclotomic.md.
    # A single rational ceiling gives slack for uniform approximation.
    ceiling = F(1331, 1000) ** 2
    assert ceiling < F(16, 9)
    assert F(197, 200) ** 2 + F(3, 5) ** 2 < ceiling
    for i in range(100):
        left, right = F(100 + i, 100), F(101 + i, 100)
        real = F(247, 100) / left - sum(
            1 / (right ** (2 * k + 2) * (2 * k + 1) ** 2) for k in range(16)
        )
        imag = F(11, 7) * (right - 1) * (1 + 1 / right) / (2 * left)
        assert real ** 2 + imag ** 2 < ceiling

    # Columns (1,v) in Z[v]/(v^2-46v+1). Multiplication by v has
    # determinant one over Z and its sixth power is the identity mod 5.
    columns = [(1, 0), (0, 1)]
    for exponent in range(1, 7):
        columns = [(-b % 5, (a + 46 * b) % 5) for a, b in columns]
        (a, b), (c, d) = columns
        assert (a * d - b * c) % 5 == 1
        if exponent == 3:
            assert columns == [(4, 0), (0, 4)]
    assert columns == [(1, 0), (0, 1)]
    print("uniform disk ceiling 1331/1000 and the local correction determinant verified")


if __name__ == "__main__":
    check_centers()
    check_comparison_germ()
    check_uniform_slack()

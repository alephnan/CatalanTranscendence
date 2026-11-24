"""Exact checks for the local inverse circles and the simultaneous index bound."""

from fractions import Fraction
from math import ceil, isqrt


def valuation(value, prime):
    exponent = 0
    while value % prime == 0:
        exponent += 1
        value //= prime
    return exponent


def odd_primes(limit):
    for p in range(3, limit + 1, 2):
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            yield p


def check_vertices():
    for p in (3, 5, 7, 11, 17):
        lower = 0
        for a in range(1, 4):
            upper = (p**a - 1) // 2
            width = upper - lower
            assert width == p**(a-1) * ((p-1)//2)
            assert valuation(2*upper + 1, p) == a
            # The Newton line meets the valuation only at its endpoints.
            for j in range(lower + 1, upper):
                coefficient = -2*valuation(2*j + 1, p)
                line = -2*(a-1) - Fraction(2*(j-lower), width)
                assert coefficient > line
            assert Fraction(upper, width) <= a
            for order in (19, 98, 494):
                for s in (1, 31, 65):
                    bound = max(0, Fraction(2*order, width) - 2*a*s)
                    for w in (0, Fraction(1, width), Fraction(2, width)):
                        assert Fraction(2*order, width) - 2*a*s + w*(s*upper-order) <= bound
            lower = upper


def good_prime_budget(n):
    s, order = 65, 19*n//12
    coarse_bits = [0, 0]
    for p in odd_primes(2*order//s + 1):
        width = (p-1)//2
        a = 1
        while a*width*s < order:
            digits = ceil(Fraction(2*order, width) - 2*a*s)
            assert digits > 0
            # p < 2^bit_length(p); sum over both quadratic conjugates.
            coarse_bits[int(a > 1)] += 2*width*digits*p.bit_length()
            a += 1
            width *= p
    return coarse_bits


def main():
    check_vertices()
    rate = Fraction(19, 12)**2 * (Fraction(4, 65) + Fraction(2, 65**2))
    assert rate == Fraction(47291, 304200) < Fraction(155461, 10**6) < Fraction(7, 10)
    print("Quadratic simultaneous height-rate upper bound:", rate)
    n = 10000
    first, later = good_prime_budget(n)
    # log(2) < 0.7, as 1+x+x²/2+x³/6 > 2 at x=0.7.
    x = Fraction(7, 10)
    assert 1 + x + x*x/2 + x**3/6 > 2
    assert (first + later)*x < Fraction(1, 4)*n*n
    print(f"n={n}, good-prime index upper bounds in bits: {first} + {later}.")
    print("Newton segments and all tested intermediate-radius bounds verified.")


if __name__ == "__main__":
    main()

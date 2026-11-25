"""Exact primitive examples and numerical inequalities used in the height comparison."""
import json
import sys
from fractions import Fraction
from math import comb, gcd, isqrt, lcm
from pathlib import Path

from replay import pencils, rational_moments, valuation

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def primes(limit):
    return [p for p in range(2, limit + 1)
            if all(p % q for q in range(2, isqrt(p) + 1))]


def order(value, prime):
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def check_height_denominator(n, leading):
    limit = 4 * n + 1
    residual = leading
    for p in primes(limit):
        exponent = order(residual, p)
        residual //= p ** exponent
        if p == 2:
            assert exponent == n or (n == 1 and exponent == 0)
        elif p * p <= limit:
            power, levels = p, 0
            while power <= limit:
                levels += 1
                power *= p
            assert exponent <= 2 * n * levels
        elif p <= n:
            assert exponent <= 2 * n
        elif p < 2 * n:
            s = max(0, n - 1 - (p - 1) // 2)
            assert exponent <= n + min(n, 3 * s)
        else:
            assert exponent <= max(0, 2 * n - 2 - (p - 1) // 2)
    assert residual == 1


def log_bounds(integer, terms=32):
    # log(x) = 2 atanh((x-1)/(x+1)), with a geometric bound on the tail.
    z = Fraction(integer - 1, integer + 1)
    partial = sum(2 * z ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    next_term = 2 * z ** (2 * terms + 1) / (2 * terms + 1)
    return partial, partial + next_term / (1 - z ** 2)


def check_inequalities():
    lo, hi = log_bounds(2)
    _, log3_hi = log_bounds(3)
    gamma_lo = 8 * lo - Fraction(9, 2) * log3_hi
    assert gamma_lo > Fraction(60142, 100000)
    theta_lo = (8 * lo + gamma_lo - Fraction(14, 3)) / (Fraction(11, 3) + 2 * hi)
    assert theta_lo > Fraction(29, 100)
    gap = 6 * lo - Fraction(11, 3)
    assert gap > 0
    assert 14 * hi / gap < Fraction(19716, 1000)
    assert 8 * hi / (4 * lo - 2) < Fraction(7178, 1000)
    trial = 0
    for j in range(1, 129):
        central = Fraction(comb(2 * j, j), 4 ** j)
        first = Fraction(j, j + 1)
        second = Fraction(j * (j - 1), (j + 1) * (j + 2))
        trial += central ** 2 * (1 + first) * (1 + first / 2 + second / 5) / j
    assert trial > Fraction(959615, 1000000)
    intercept, slope = Fraction(14481, 10000), Fraction(1373, 1000)
    assert -4 * hi + Fraction(3, 8) - Fraction(1, 100) + trial > -intercept
    assert -4 * hi + Fraction(7, 5) > -slope
    assert 7 - intercept - 8 * hi > Fraction(6, 1000)
    assert 4 - slope - 2 * hi > 0
    assert 18 - intercept - slope - 10 * hi > Fraction(6, 1000)
    assert Fraction(56, 9) - 8 * hi > 0
    cutoff = Fraction(21, 10)
    assert 2 * (4 * cutoff - 2) - intercept - slope * cutoff - (8 + 2 * cutoff) * hi > 0


def primitive(moments, n, shift):
    # pencils() returns the ascending coefficients of 2^n Q(Y/2).
    scaled = pencils(moments, n, shift)
    monic = [value / 2 ** (n - j) for j, value in enumerate(scaled)]
    common = lcm(*(value.denominator for value in monic))
    coefficients = [int(common * value) for value in monic]
    assert coefficients[-1] == common and gcd(*coefficients) == 1
    return coefficients


def rounded_value(coefficients, interval, bits):
    low, high = polynomial_interval(coefficients, interval)
    lo = (low * 2 ** bits).__floor__()
    hi = (high * 2 ** bits).__ceil__()
    assert lo > 0 or hi < 0
    return [lo, hi, -bits]


def compute():
    check_inequalities()
    cases = [(2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (8, 0), (3, 2), (5, 5)]
    moments, unused = rational_moments(33)
    real_interval = enclosure(600)
    output = []
    for n, shift in cases:
        coeff = primitive(moments, n, shift)
        if shift == 0:
            check_height_denominator(n, coeff[-1])
        dyadic = (2 * n * shift + 8 * n ** 2 - 10 * n + 1
                  - sum((n - 1 + shift + j).bit_count() + 3 * j.bit_count()
                        for j in range(n)) + valuation(coeff[-1]))
        value = rounded_value(coeff, real_interval, 256)
        assert (value[0] > 0) == (n * (n - 1) // 2 % 2 == 0)
        output.append(dict(n=n, shift=shift, degree=n, coefficients=coeff,
                           height=max(map(abs, coeff)), length=sum(map(abs, coeff)),
                           dyadic_valuation=dyadic, real_interval=value))
    return output


def main():
    output = compute()
    saved = HERE / "certificate.json"
    if sys.argv[1:] == ["--write"]:
        saved.write_text(json.dumps(output, indent=2) + "\n")
    elif not sys.argv[1:]:
        assert json.loads(saved.read_text()) == output
        print("PASS: 8 primitive polynomials, signed real enclosures and local denominator bounds")
        print("PASS: rational certification of primitive-height margins and degree cutoffs")
    else:
        raise SystemExit("usage: score.py [--write]")


if __name__ == "__main__":
    main()

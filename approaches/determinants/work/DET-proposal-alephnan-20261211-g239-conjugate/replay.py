"""Replay the G239 certificates over finite fields and the quadratic control."""

import json
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import islice
from math import comb, fsum, gcd, isqrt, log
from pathlib import Path

from base_residues import gcd_poly, mixed_minor_leading, multiply, seed_edges

D, LAMBDA, RHO = map(F, ("6519.75127", "6461.151039", "265.483"))
DEGREE, G_ROWS = F(211, 4), F(21, 4)
ETA = D - LAMBDA


def finite_top_floor(p):
    """Log of the exact top-coefficient lower bound, reported numerically per N²."""
    size, degree, g = 4*p, 211*p, 21*p
    left, h, b, offset = 279*p, 15*p, 35*p, 69*p
    last = left + h + g - 1
    sieve = bytearray(b"\1") * (last + 1)
    for j in range(2, isqrt(last) + 1):
        if sieve[j]:
            sieve[j*j::j] = bytes((last - j*j) // j + 1)
    costs = []
    for ell in range(2, last + 1):
        if not sieve[ell]:
            continue
        count, power = 0, ell
        while power <= last:
            for top in (last, last - b):
                count += min(g, max(0, top - power + 1))
            power *= ell
        costs.append(count * log(ell))
    dyadic = 2*degree + comb(degree-1, 2) + comb(g, 2) - degree*offset
    return (dyadic*log(2) + g*log(3) - fsum(costs)) / size**2


def weighted_rate():
    """Numerical evaluation of the archived all-design upper bound (1)."""
    with localcontext() as ctx:
        ctx.prec = 45
        n, b, q, g, h = map(Decimal, ("58", "8.75", "3", "5.25", "3.75"))
        d, ell = n - g, n + b + q
        def u(x):
            return x * x.ln() if x else Decimal(0)
        def anti(x):
            return x * u(x) / 2 - x * x / 4
        def area(x, width):
            return anti(x + width) - anti(x)
        def gram(a, width):
            return (area(Decimal(0), width) + area(2*a, width) - 2*area(a, width)) / 2
        jacobi = area(ell+h, 2*g)/2 - area(ell+h, g) - area(h, g) + g*u(h)
        return ((d*d+g*g)*Decimal(2).ln()/2 + gram(h, d) + gram(q, n)
                - g*(u(ell+h)-u(ell)-u(h)) - jacobi)


def rate_checks():
    z = F(1, 3)
    terms = 16
    lower = 2 * sum(z**(2*j+1) / (2*j+1) for j in range(terms))
    upper = lower + 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
    offset = 2*G_ROWS + F(15, 4) + 3
    exponent = (DEGREE**2 + G_ROWS**2)/2 - DEGREE*offset
    harmonic_cost = G_ROWS*(2*(F(279, 4) + F(15, 4)) - F(35, 4)) + G_ROWS**2
    assert exponent == F(3961, 8) and harmonic_cost == F(6027, 8)
    mass = D + exponent * lower - harmonic_cost
    floor = mass * (mass / RHO - F(1, 8)) / (2*DEGREE)
    assert lower < upper < F('0.693148')
    assert mass > F('6109.57076') and floor > F('1325.46063')
    assert floor - ETA > F('1266.86040')
    assert DEGREE*RHO - ETA == F("13945.628019")
    print(f"paper margin {float(ETA):.6f}; direct disk extrapolation {float(DEGREE*RHO-ETA):.6f}")
    print(f"weighted raw exponent (numerical) {weighted_rate():.9f}")
    print("primitive Mahler floor > 1325.46063, content threshold > 1266.86040")
    for p in (317, 331, 1429):
        size, degree = 4*p, 211*p
        print(f"N={size} m={degree} raw top log/N^2 >= {finite_top_floor(p):.4f} (rounded), "
              f"m log(2)/N^2 = {float(degree*lower/size**2):.6f}")


def times_linear(coeff, a, b, p):
    """Multiply the homogeneous form by aY + bZ in ascending Y order."""
    v = [0] * (len(coeff) + 1)
    for j, c in enumerate(coeff):
        v[j] += b*c
        v[j+1] += a*c
    return [c % p for c in v]


def substitute(coeff, matrix, p):
    """Binary form substitution by the rows of a two-by-two matrix."""
    a, b, c, d = matrix
    result, second_power = [coeff[-1]], [1]
    for k in reversed(coeff[:-1]):
        result = times_linear(result, a, b, p)
        second_power = times_linear(second_power, c, d, p)
        result = [(u + k*v) % p for u, v in zip(result, second_power)]
    return result


def primitive_lift(coeff, p):
    lifted = coeff.copy()
    i = next(i for i, v in enumerate(lifted) if v)
    first = lifted[i]
    if first != 1:
        j = (i + 1) % len(lifted)
        lifted[j] += p * (((1-lifted[j]) * pow(p, -1, first)) % first)
    assert gcd(*lifted) == 1 and all(0 <= x <= p*p for x in lifted)
    return lifted


def convergents(radicand):
    """The regular continued fraction of the positive nonsquare square root."""
    root = isqrt(radicand)
    shift, denom, digit = 0, 1, root
    h0, h1, q0, q1 = 0, 1, 1, 0
    while True:
        h0, h1, q0, q1 = h1, digit*h1+h0, q1, digit*q1+q0
        yield q1, h1
        shift = denom*digit - shift
        denom = (radicand - shift*shift) // denom
        digit = (root + shift) // denom


def quadratic_control(p, seeds):
    """Use all three literal degree-211 polynomials at the actual witness prime."""
    size, scale = 4*p, p*p
    threshold = 1 << (8*size)
    stream = (v for v in convergents(2*scale*scale) if v[0] >= threshold)
    (q0, h0), (q1, h1) = islice(stream, 2)
    determinant = h0*q1-h1*q0
    assert abs(determinant) == 1
    a = tuple(x % p for x in (q0, -h0, q1, -h1))
    inverse = tuple(x * determinant % p for x in (-h1, h0, -q1, q0))
    for q, h in ((q0, h0), (q1, h1)):
        # sqrt(2)>1 gives a rational upper bound on the error by conjugation.
        assert abs(2*(q*scale)**2-h*h)*threshold <= 2*(q*scale+h)
        assert q*scale*threshold <= (1 << (18*size))
        assert q*scale+h >= threshold and h > 0
    for seed in seeds:
        lift = primitive_lift(substitute(seed, inverse, p), p)
        assert substitute(lift, a, p) == seed
        # Preserve two coprime coefficients while increasing a third by a multiple of p.
        j = next(j for j in range(len(lift)) if gcd(*(lift[:j] + lift[j+1:])) == 1)
        lift[j] += p << (4*211*size)
        assert gcd(*lift) == 1
        assert substitute([v % p for v in lift], a, p) == seed
        assert sum(lift)*3**211 <= (1 << (5*size*211))
        assert lift[j] >= (1 << (4*size*211))
    print(f"quadratic control p={p}, N={size}, m={211*p}, "
          f"convergent denominator bits {q0.bit_length()},{q1.bit_length()}")
    print("three full binary substitutions recover every stored coefficient; "
          "on |z-sqrt(2)| <= 2^(-18N), |R| <= 2^(-3mN); "
          "at -sqrt(2), |R| >= 2^(12mN)")


def main():
    witness = json.loads(Path(__file__).with_name("seeds.json").read_text(encoding="utf-8"))
    p, seeds = witness["prime"], witness["coefficients"]
    assert p == 1429 and witness["signs"] == [0, 1, -1]
    assert all(len(s) == 212 and s[-1] for s in seeds)
    assert [s[-1] for s in seeds] == [1310, 669, 877]
    for prime in (317, 331, p):
        values, tops = seed_edges(prime)
        assert all(values) and all(tops)
        assert mixed_minor_leading(prime) == tops[0]
        if prime == p:
            assert values == [s[0] for s in seeds] == [399, 742, 491]
            assert tops == [s[-1] for s in seeds]
        print(f"p={prime} 232-by-232 determinants 0,+,-: constants {values}, leading {tops}")
    print("unshifted leading coefficients match the independent mixed minor at all three primes")
    # For x = sqrt(2)/317^2 the 317-chart is a nonzero element of F_(317^2).
    assert pow(2, (317-1)//2, 317) == 316
    assert all((ell**2 * pow(317**2, -1, ell)) % ell == 0 for ell in (331, p))
    product = multiply(multiply(seeds[0], seeds[1], p), seeds[2], p)
    deriv = [j*product[j] % p for j in range(1, len(product))]
    assert len(product) == 634 and gcd_poly(product, deriv, p) == [1]
    print("degree-633 witness product is squarefree")
    rate_checks()
    quadratic_control(p, seeds)


if __name__ == "__main__":
    main()

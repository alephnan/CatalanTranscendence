"""Check integer weights, local valuations and the primitive gcd factorization."""

import argparse
import cmath
from fractions import Fraction
from functools import reduce
import json
from math import comb, factorial, gcd, isqrt, lcm, log, log2, pi, sqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def v2(value):
    numerator = abs(value.numerator)
    denominator = value.denominator
    if not numerator:
        raise ValueError("valuation of zero")
    return (numerator & -numerator).bit_length() - (denominator & -denominator).bit_length()


def odd_part(value):
    return value >> v2(value)


def primes(upto):
    prime = bytearray([1]) * (upto + 1)
    prime[0:2] = bytes(2)
    for p in range(2, isqrt(upto) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((upto - p*p) // p + 1)
    return [i for i in range(3, upto+1, 2) if prime[i]]


def integer_form(n):
    m = 2*n
    jacobi = comb(2*n, n)
    weights = []
    for k in range(m+1):
        weights.append(comb(m, k) * jacobi**2)
        if k < m:
            jacobi, remainder = divmod(jacobi*(2*n+2*k+1), 2*k+1)
            assert remainder == 0
    lcm_odd = lcm(*range(1, 4*n, 2))
    total = sum(weights)
    content = odd_part(reduce(gcd, weights))
    tail = 0
    raw = [0, 0]
    for j in reversed(range(m)):
        tail += weights[j+1]
        factor = lcm_odd // (2*j+1)
        raw[0] += (-1)**j * tail * factor
        raw[1] += (-1)**j * tail * factor**2
    assert v2(total) == 2*n + 2*n.bit_count()
    assert v2(raw[1]) == v2(total)-1
    values = [Fraction(v, lcm_odd**s * total) for s, v in enumerate(raw, 1)]
    normalized = odd_part(total) // content
    numerator = odd_part(raw[1]) // content
    shared = gcd(numerator, normalized)
    moment_gcd = gcd(lcm_odd**2, numerator//shared)
    assert shared * moment_gcd == gcd(lcm_odd**2*normalized, numerator)
    assert values[1] == Fraction(numerator, 2*lcm_odd**2*normalized)
    assert values[1].denominator == 2*lcm_odd**2*normalized // (shared*moment_gcd)
    return weights, values, (lcm_odd, normalized, numerator, content, shared, moment_gcd)


def dyadic_ramanujan(bits):
    """Independent Ramanujan series for 2 eta modulo 2**bits."""
    modulus = 2**bits
    total = 0
    for j in range(bits):
        order = 2*j - j.bit_count()
        if order >= bits:
            break
        denominator = (2*j+1)**2 * (comb(2*j, j) >> j.bit_count())
        total += (1 << order) * pow(denominator, -1, modulus)
    return total % modulus


def audit_moments():
    count = 0
    for k in range(13):
        for ell in range(14):
            # Evaluate V on binomial-basis coefficients by finite differences.
            row = [comb(x, k)*comb(x, ell) for x in range(k+ell+1)]
            value = Fraction(0)
            h = 0
            while row:
                value += Fraction((-1)**h * row[0], h+1)
                row = [b-a for a, b in zip(row, row[1:])]
                h += 1
            assert value == Fraction((-1)**(k+ell)*factorial(k)*factorial(ell),
                                     factorial(k+ell+1))
            count += 1
    return count


def bounded_atan(a, terms):
    total = sum(Fraction((-1)**j, (2*j+1)*a**(2*j+1)) for j in range(terms))
    other = total + Fraction((-1)**terms, (2*terms+1)*a**(2*terms+1))
    return min(total, other), max(total, other)


def saddle_constants():
    x = 1.5
    for _ in range(8):
        x -= (2*x**3 - 3*x - 2)/(6*x*x - 3)
    b = 2*log(2*(1+x)/(2-x))
    sigma = x/2
    w = complex(sigma, sqrt(1/x-sigma*sigma))
    term = 4*((w-1)/(w+2))**2
    assert abs(abs(term)**2 * (2*(1+x)/(2-x))**2 - 1) < 1e-12
    kappa = sqrt(2*pi)/(2*pi*sqrt(pi*x*(2-x)*(1/(2-x)+3/x-2/(1+x))))
    second = 3/w-2/(w-1)-1/(w+2)
    amp = 1j*w/(kappa*(w-1)*(w+2)*cmath.sqrt(2*second))
    return 1.5*b/log(2), term/abs(term), amp


def scaled_error(q, exponent):
    power = int(exponent)
    return float(q * (1 << power)) * (2.0**(exponent-power))


def outward(low, high):
    assert low*high > 0
    largest = max(abs(low), abs(high))
    exponent = largest.numerator.bit_length()-largest.denominator.bit_length()-20
    unit = Fraction(2)**exponent
    result = [low//unit, -(-high//unit), exponent]
    assert result[0]*unit <= low <= high <= result[1]*unit and result[0]*result[1] > 0
    return result


def make_certificate():
    small_max = 128
    bits = 6*small_max+20
    target = dyadic_ramanujan(bits)
    modulus = 1 << bits
    interval = enclosure(1500)
    a5, b5 = bounded_atan(5, 345)
    a239, b239 = bounded_atan(239, 100)
    beta_bounds = [(4*a5-b239, 4*b5-a239), interval]
    alpha, phase, amplitude = saddle_constants()
    counts = {"binomial product Volkenborn moments": audit_moments(),
              "large prime content comparisons": 0, "exact dyadic remainders": 0,
              "adjacent cross determinants": 0, "real saddle component checks": 0,
              "direct rational normalizations": 0}
    exact_fixtures = []
    high_indices = (200, 250, 400, 512, 736, 1000)
    gcd_fixtures = []
    previous = None
    for n in (*range(1, small_max+1), *high_indices):
        weights, values, parts = integer_form(n)
        lcm_odd, normalized, numerator, content, shared, moment_gcd = parts
        q = values[1]
        if n in high_indices:
            gcd_fixtures.append([n, q.denominator.bit_length(), shared, moment_gcd])
            continue
        doubled = 2*q
        residue = (doubled.numerator * pow(doubled.denominator, -1, modulus) - target) % modulus
        error_order = v2(residue)-1
        assert error_order == 6*n-4*n.bit_count()-1
        counts["exact dyadic remainders"] += 1
        for p in primes(6*n):
            if p*p <= 6*n:
                continue
            has_carry = (2*(n % p) > p and 4*(n % p) < 3*p)
            assert (content % p == 0) == has_carry and content % (p*p) != 0
            counts["large prime content comparisons"] += 1
        if n <= 16:
            total = Fraction(0)
            sums = [Fraction(0), Fraction(0)]
            partial = [Fraction(0), Fraction(0)]
            for k in range(2*n+1):
                product = Fraction(1)
                for r in range(n):
                    product *= Fraction(2*k+2*r+1, 2*(r+1))
                direct_weight = comb(2*n, k)*product**2
                assert direct_weight*16**n == weights[k]
                for s in (1, 2):
                    sums[s-1] += direct_weight*partial[s-1]
                    partial[s-1] += Fraction((-1)**k, (2*k+1)**s)
                total += direct_weight
            assert [v/total for v in sums] == values
            counts["direct rational normalizations"] += 1
        if previous:
            prev_lcm, prev_norm, prev_num, _, prev_shared, _ = previous
            cross = numerator*(2*prev_lcm**2*prev_norm) - prev_num*(2*lcm_odd**2*normalized)
            last_order = 6*(n-1)-4*(n-1).bit_count()-1
            assert v2(cross) == last_order+2
            assert cross % (prev_lcm**2 * prev_shared*shared * 2**(last_order+2)) == 0
            counts["adjacent cross determinants"] += 1
        previous = parts
        for s, (lo, hi) in enumerate(beta_bounds, 1):
            difference_interval = lo-values[s-1], hi-values[s-1]
            if n >= 24:
                predicted = 2*(amplitude*phase**n*(1 if s == 1 else 1j*pi/2)).real
                # Independent signed error enclosure versus the leading saddle formula.
                for endpoint in difference_interval:
                    assert abs(scaled_error(endpoint, alpha*n)-predicted) < 3/n
                counts["real saddle component checks"] += 1
        if n in (2, 3, 4, 15, 32, 64, 96, 128):
            primitive = [-q.numerator, q.denominator]
            lo, hi = polynomial_interval(primitive, interval)
            exact_fixtures.append({"n": n, "ascending": primitive,
                                   "degree": 1, "height": q.denominator,
                                   "coefficient_length": sum(map(abs, primitive)),
                                   "polynomial_interval_dyadic": outward(lo, hi),
                                   "v2_error": error_order, "odd_weight_content": content,
                                   "normalizer_gcd": shared, "moment_gcd": moment_gcd})
    return {"checks": counts, "exact_primitive_fixtures": exact_fixtures,
            "interval_convention": "[a,b,e] means [a*2^e,b*2^e]",
            "additional_data_n_height_bits_normalizer_gcd_moment_gcd": gcd_fixtures}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    result = make_certificate()
    rendered = json.dumps(result, indent=2) + "\n"
    if args.emit:
        print(rendered, end="")
    else:
        assert rendered == (HERE/"certificate.json").read_text(encoding="utf-8")
        print(result["checks"])
        print(f"{len(result['exact_primitive_fixtures'])} signed primitive fixtures")

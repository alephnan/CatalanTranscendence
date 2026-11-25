"""Replay exact common-denominator, local error, and primitive-height checks."""

import argparse
import json
from fractions import Fraction
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure, polynomial_interval

BASE = Path(__file__).resolve().parent
Q = Fraction


def v2(value):
    value = Q(value)
    if not value:
        raise ValueError("valuation of zero")
    x, y = abs(value.numerator), value.denominator
    return (x & -x).bit_length() - (y & -y).bit_length()


def approximants(d, n):
    m = d * n
    jacobi = [Q(comb(2 * n, n), 4**n)]
    for k in range(m):
        jacobi.append(jacobi[-1] * Q(2 * n + 2 * k + 1, 2 * k + 1))
    coeff = [(-1)**k * comb(m, k) * b**d for k, b in enumerate(jacobi)]
    denom = sum((-1)**k * c for k, c in enumerate(coeff))
    quotient = [Q(0)] * (m + 1)
    for k in reversed(range(m)):
        quotient[k] = -coeff[k + 1] - quotient[k + 1]
    assert quotient[0] == denom - coeff[0]
    values = [
        sum(value / (2 * j + 1)**s for j, value in enumerate(quotient)) / denom
        for s in range(1, d + 1)
    ]
    return coeff, denom, values


def odd_residue(q, modulus):
    q = Q(q)
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def ramanujan(bits):
    """Independent residue of 2 eta. Tail valuations 2j-s_2(j) increase."""
    modulus = 2**bits
    total = 0
    for j in range(bits + 1):
        if 2 * j - j.bit_count() >= bits:
            break
        total += odd_residue(Q(4**j, (2 * j + 1)**2 * comb(2 * j, j)), modulus)
    return total % modulus


def euler_beta(s, bits):
    """Compute 2 beta_2(s) by differences, retaining the division precision."""
    length = bits + (bits + 1).bit_length() + 4
    assert v2(factorial(length)) >= bits
    modulus = 2**(bits + length)
    row = [pow(2 * j + 1, -s, modulus) for j in range(length)]
    result = 0
    for h in range(length):
        assert row[0] % 2**h == 0
        result += (-1)**h * (row[0] >> h)
        row = [(b - a) % modulus for a, b in zip(row, row[1:])]
    return result % 2**bits


def valuation_relative_to(q, doubled_target, bits):
    residue = (odd_residue(2 * q, 2**bits) - doubled_target) % 2**bits
    assert residue, "increase target precision to resolve this valuation"
    return v2(residue) - 1


def atan_bounds(a, terms):
    total = sum(Q((-1)**j, (2*j+1) * a**(2*j+1)) for j in range(terms))
    other = total + Q((-1)**terms, (2*terms+1) * a**(2*terms+1))
    return min(total, other), max(total, other)


def real_bounds():
    lo5, hi5 = atan_bounds(5, 400)
    lo239, hi239 = atan_bounds(239, 120)
    lo1, hi1 = 4 * lo5 - hi239, 4 * hi5 - lo239
    return [(lo1, hi1), enclosure(1800), (2 * lo1**3, 2 * hi1**3)]


def outward_interval(low, high):
    """Return [l,h,e] for a signed interval contained in [l*2^e,h*2^e]."""
    assert low * high > 0
    magnitude = max(abs(low), abs(high))
    exponent = magnitude.numerator.bit_length() - magnitude.denominator.bit_length() - 18
    scale = Q(2)**exponent
    l = low // scale
    h = -((-high) // scale)
    assert l * h > 0 and l * scale <= low <= high <= h * scale
    return [l, h, exponent]


def mellin_check(d, n, coeff):
    m = n * d
    count = 0
    for k, c in enumerate(coeff):
        # Residue of the product, with the pole (t+k) deleted.
        numerator = prod((-k-Q(1, 2)-r)**d for r in range(n))
        denominator = prod(j-k for j in range(m+1) if j != k)
        assert c == Q((-1)**m * factorial(m), factorial(n)**d) * numerator / denominator
        count += 1
    for j in range(n):
        for s in range(1, d+1):
            assert sum(c / (2*k+2*j+1)**s for k, c in enumerate(coeff)) == 0
            count += 1
    for x in (Q(1, 3), Q(5, 6), Q(7, 2)):
        direct = sum(c/(x+k) for k, c in enumerate(coeff))
        result = Q((-1)**m * factorial(m), factorial(n)**d)
        result *= prod((x-Q(1, 2)-j)**d for j in range(n))
        result /= prod(x+k for k in range(m+1))
        assert result == direct
        count += 1
    return count


def make_certificate():
    exact_targets = real_bounds()
    bits = 1250
    dyadic = ramanujan(bits)
    assert euler_beta(2, 160) == dyadic % 2**160
    assert euler_beta(1, 160) == euler_beta(3, 160) == 0
    fourth = euler_beta(4, 320)
    assert fourth % 2 == 1
    counts = {"Mellin residues, contacts and evaluations": 0, "local inequalities": 0}
    fixtures = []
    for d in (1, 2, 3, 4):
        for n in range(1, 13):
            coeff, b, _ = approximants(d, n)
            counts["Mellin residues, contacts and evaluations"] += mellin_check(d, n, coeff)
            if d*n % 2 == 0:
                assert v2(b) == -d * v2(factorial(n))
    # The even-degree hypothesis cannot be omitted in the local leading coefficient.
    assert v2(approximants(1, 1)[1]) == 1
    for d in (2, 3, 4):
        indices = (2, 4, 8, 16, 32, 64, 96) if d <= 3 else (2, 4, 8, 16, 20)
        for n in indices:
            coeff, b, values = approximants(d, n)
            m = d*n
            assert v2(b) == -d*v2(factorial(n))
            vals = []
            geom = []
            for s, value in enumerate(values, 1):
                if s % 2 == 1:
                    valuation = v2(value)
                elif s == 2:
                    valuation = valuation_relative_to(value, dyadic, bits)
                else:
                    valuation = valuation_relative_to(value, fourth, 320)
                vals.append(valuation)
                if s == 1:
                    lower = m + v2(factorial(m)) - 1 - (m+1).bit_length()
                else:
                    r = s-1
                    lower = (m + v2(factorial(m)) + d*v2(factorial(n))
                             - r*(m+1).bit_length() - r*r - r - 1 - v2(r))
                assert valuation >= lower
                counts["local inequalities"] += 1
                if s <= 3:
                    lo, hi = exact_targets[s-1]
                    geom.append(outward_interval(lo-value, hi-value))
            if d == 4:
                continue
            denominator = lcm(*(a.denominator for a in values))
            numerators = [int(denominator * a) for a in values]
            assert gcd(denominator, *numerators) == 1 and v2(denominator) == 1
            catalan = values[1]
            primitive = [-catalan.numerator, catalan.denominator]
            interval = polynomial_interval(primitive, exact_targets[1])
            item = {
                "weights": d, "index": n,
                "primitive_common_vector": [denominator, *numerators],
                "common_height_bits": max(abs(x) for x in (denominator, *numerators)).bit_length(),
                "dyadic_error_valuations": vals,
                "signed_real_errors_beta_minus_approximant": geom,
                "Catalan_linear_polynomial": {
                    "ascending": primitive, "degree": 1,
                    "height": max(map(abs, primitive)), "coefficient_length": sum(map(abs, primitive)),
                    "value_interval": outward_interval(*interval),
                },
            }
            if d == 3:
                p1, _, p3 = numerators
                z = p3 * denominator**2 - 2*p1**3
                assert z and v2(z) >= min(v2(p3)+2*v2(denominator), 1+3*v2(p1))
                item["cubic_integer_bits"] = abs(z).bit_length()
                item["cubic_integer_v2"] = v2(z)
            fixtures.append(item)
    # Adversarial equal-cubic branch, with a positive rational like the real target.
    u, v = 2**21, 2**21+7
    assert gcd(u, v) == 1 and Q(2*u**3, v**3).denominator == v**3
    return {"interval_convention": "[l,h,e] means [l*2^e,h*2^e]",
            "checks": counts, "fixtures": fixtures}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    certificate = make_certificate()
    rendered = json.dumps(certificate, indent=2) + "\n"
    if args.emit:
        print(rendered, end="")
    else:
        assert rendered == (BASE / "certificate.json").read_text(encoding="utf-8")
        print(f"{len(certificate['fixtures'])} complete primitive fixtures; {certificate['checks']}")

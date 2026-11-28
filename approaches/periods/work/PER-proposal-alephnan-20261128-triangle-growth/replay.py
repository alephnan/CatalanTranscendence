"""Replay exact norm and prime certificates from the primitive triangle pencils."""

import argparse
import json
import sys
from fractions import Fraction
from math import comb, factorial, gcd, isqrt, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
sys.path.insert(0, str(HERE.parent / "PER-proposal-alephnan-20261122-triangle-hankel"))
from pencil import determinant, moment_pairs, primitive_polynomial, weighted_pairs
from shared.catalan import enclosure, polynomial_interval


CASES = ((1, 6, 25), (2, 8, 30), (3, 10, 32), (4, 12, 39),
         (7, 15, 46), (3, 37, 10), (2, 20, 20))
QUADRATICS = ((1, 0, -2), (3, 0, -1), (2, -1, -2), (2, -2, -1))


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def prime_list(lower, upper):
    return [n for n in range(max(2, lower + 1), upper)
            if all(n % d for d in range(2, isqrt(n) + 1))]


def scaled_remainder(coefficients, a, b, c):
    """Reduce a^n P(t/a) in the integer basis 1,t, where t^2=-bt-ac."""
    u, v = coefficients[-1], 0
    power = a
    for coefficient in reversed(coefficients[:-1]):
        u, v = power * coefficient - a*c*v, u - b*v
        power *= a
    return u, v


def sylvester(coefficients, a, b, c):
    n = len(coefficients) - 1
    rows = [[0]*i + [a, b, c] + [0]*(n-1-i) for i in range(n)]
    descending = list(reversed(coefficients))
    rows.extend([descending + [0], [0] + descending])
    return determinant(rows)


def dyadic(lo, hi):
    require(0 < lo <= hi, "unresolved G sign")
    exponent = lo.numerator.bit_length() - lo.denominator.bit_length() - 30
    unit = Fraction(2)**exponent
    low, high = lo // unit, -((-hi) // unit)
    require(0 < low and low*unit <= lo <= hi <= high*unit, "dyadic rounding")
    return [low, high, exponent]


def check_clearer(last):
    raw = moment_pairs(last)
    common = lcm(*range(1, 4*last + 1))**5 * 4**last
    for j in range(1, last+1):
        a, b = raw[j]
        a_prev, b_prev = raw[j-1]
        ratio = Fraction(2**(4*j-2)*(6*j-1),
                         (4*j-3)*4*j*(4*j-1)*comb(4*j-4,2*j-2)*comb(2*j,j))
        require(-a/b + a_prev/b_prev == ratio, ("increment", j))
        require(common % a.denominator == common % b.denominator == 0,
                ("common denominator", j))
    return last


def record(n, h, k, bounds):
    coeff = primitive_polynomial(weighted_pairs(n, h, k), n)
    require(gcd(*coeff) == 1 and coeff[-1] > 0 and len(coeff) == n+1, "normalization")
    m = h+k
    last = m+2*n-2
    clearer = 4**last * lcm(*range(1,4*last+1))**5
    length = sum(map(abs, coeff))
    require(length <= factorial(n)*(3*clearer)**n, "determinant height bound")
    lo, hi = polynomial_interval(coeff, bounds)
    primes = prime_list(max(11, max(h,k)+n, 2*(min(h,k)+n)), m)
    tests = []
    for p in primes:
        sign = -1 if k >= h else 1
        chi = (-1)**((p-1)//2)
        pole = sign * 5 * chi * pow(6, -1, p) % p
        leading_unit = coeff[n] // p**(2*n)
        require(coeff[n] % p**(2*n) == 0 and leading_unit % p, ("leading",p))
        for j, term in enumerate(coeff):
            scaled, rem = divmod(term, p**(2*j))
            expected = leading_unit * comb(n,j) * (-pole)**(n-j)
            require(rem == 0 and (scaled-expected)%p == 0, ("scaled coefficient",p,j))
        tests.append([p, pole])
    norms = []
    for a, b, c in QUADRATICS:
        u,v = scaled_remainder(coeff,a,b,c)
        norm = u*u - b*u*v + a*c*v*v
        value, remainder = divmod(norm, a**n)
        require(remainder == 0 and value == sylvester(coeff,a,b,c), ("Sylvester",n,h,k,a,b,c))
        for p in primes:
            require(u % p and v % (p*p) == 0 and (v//(p*p))%p,
                    ("exact remainder valuations",p))
            require((u-a**n*coeff[0])%p**2 == (v-a**(n-1)*coeff[1])%p**4 == 0,
                    ("reduced coefficients",p))
        if primes:
            require(value != 0, "zero norm on a forced interval")
        common = gcd(u,v)
        small_u,small_v = u//common,v//common
        level = small_u**2-b*small_u*small_v+a*c*small_v**2
        trace = 2*small_u-b*small_v
        disc = b*b-4*a*c
        require(trace**2-disc*small_v**2 == 4*level, "abc identity")
        require(gcd(trace**2,disc*small_v**2) <= 4*disc, "abc common content")
        norms.append({"quadratic_descending": [a,b,c], "resultant": str(value)})
    return {"n":n,"h":h,"k":k,"ascending_primitive":[str(z) for z in coeff],
            "degree":n,"height":str(max(map(abs,coeff))),"l1":str(length),
            "G_interval_mantissas_and_binary_exponent":dyadic(lo,hi),
            "prime_and_scaled_root":tests,"signed_resultants":norms}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="replace the saved exact certificate")
    args = parser.parse_args()
    terms = 420
    lo,hi = enclosure(terms)
    scale = 2**400
    bounds = (Fraction(lo*scale//1,scale),Fraction(-((-hi*scale)//1),scale))
    last = max(h+k+2*n-2 for n,h,k in CASES)
    checks = check_clearer(last)
    data = {"G_enclosure_terms":terms,"G_dyadic_denominator_exponent":400,
            "moment_checks":checks,"polynomials":[record(*case,bounds) for case in CASES]}
    certificate = HERE/"certificate.json"
    if args.write:
        certificate.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    else:
        require(json.loads(certificate.read_text(encoding="utf-8")) == data, "saved certificate")
    counts = [len(row["prime_and_scaled_root"]) for row in data["polynomials"]]
    require(counts[-1] == 0 and all(counts[:-1]), "empty and nonempty prime intervals")
    print(f"{checks} raw moments checked against the linear-logarithm denominator")
    print(f"{len(CASES)} positive-leading primitive pencils with positive rational G enclosures")
    print(f"{len(CASES)*len(QUADRATICS)} exact quadratic norms matched Sylvester resultants")
    print(f"{sum(counts)} prime/order cases and {len(QUADRATICS)*sum(counts)} exact linear-remainder valuations")
    print("Certificate written." if args.write else "Saved certificate matches exactly.")


if __name__ == "__main__":
    main()

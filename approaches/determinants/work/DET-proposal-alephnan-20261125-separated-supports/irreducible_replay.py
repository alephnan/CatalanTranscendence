"""Construct the mod-2 irreducible Chebyshev pencils, their content, and exact real boxes."""

import argparse
import itertools
import json
import math
from fractions import Fraction as F
from functools import cache
from pathlib import Path

from replay import (certificate_fields, determinant, dyadic_outward, enclosure, evaluate,
                    integral_coefficients, log2floor)

PROFILES = (
    (1,), (4,), (12,),
    (1, 1), (2, 3), (2, 4), (4, 4), (4, 6), (4, 8), (8, 12), (8, 16),
    (2, 26), (2, 32), (4, 4, 4), (2, 4, 8), (4, 6, 10), (4, 8, 16),
    (2, 3, 4, 5), (2, 4, 8, 16),
)


def remainder2(a, modulus):
    while a.bit_length() >= modulus.bit_length():
        a ^= modulus << (a.bit_length()-modulus.bit_length())
    return a


def irreducible2(a):
    d = a.bit_length()-1
    for degree in range(1, d//2+1):
        for g in range(1 << degree, 1 << (degree+1)):
            if remainder2(a, g) == 0:
                return False
    return d > 0


@cache
def symmetric_lift(r):
    """A symmetric matrix for multiplication in F_(2^r), followed by an even diagonal lift."""
    order = 1 << r
    modulus = next(x for x in range(order+1, 2*order, 2) if irreducible2(x))

    def mul(a, b):
        c = 0
        while b:
            if b & 1:
                c ^= a
            a <<= 1
            b >>= 1
        return remainder2(c, modulus)

    @cache
    def tr(a):
        result = 0
        for _ in range(r):
            result ^= a
            a = mul(a, a)
        assert result in (0, 1)
        return result

    def pairing(a, b):
        return tr(mul(a, b))

    orthogonal_space = list(range(order))
    basis = []
    while len(basis) < r:
        for v in orthogonal_space:
            if not pairing(v, v):
                continue
            complement = [w for w in orthogonal_space if not pairing(w, v)]
            if len(complement) == 1 or any(pairing(w, w) for w in complement):
                basis.append(v)
                orthogonal_space = complement
                break
        else:
            raise ArithmeticError("No orthonormal basis")
    assert all(pairing(v,w) == (i == j) for i,v in enumerate(basis) for j,w in enumerate(basis))
    matrix = [[pairing(mul(2, u), v) for v in basis] for u in basis]
    lifted = [[2*r+2+z if i == j else (z or 2) for j,z in enumerate(row)]
              for i,row in enumerate(matrix)]
    assert all(lifted[i][i] > sum(abs(v) for j,v in enumerate(row) if j != i)
               for i,row in enumerate(lifted))
    return modulus, basis, lifted


def multiply(a, b):
    result = [0] * (len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            result[i+j] += x*y
    return result


@cache
def diagonal(n):
    previous, current = [1], [-1, 2]
    for _ in range(1, n):
        nxt = multiply([-2, 4], current)
        for i,z in enumerate(previous):
            nxt[i] -= z
        previous, current = current, nxt
    a = evaluate(current, -1)
    h = multiply(current, current)
    assert a % 2 == 1 and all(x % 2 == 0 for x in h[1:])
    coeff = h.copy()
    coeff[0] -= a*a
    quotient = [0]*(len(coeff)-1)
    for j in reversed(range(len(quotient))):
        quotient[j] = coeff[j+1]
        coeff[j] -= quotient[j]
    assert coeff[0] == 0
    b = sum(F(x, (2*j+1)**2) for j,x in enumerate(quotient))
    # Independent expression from the alternating removed tails.
    tail, independent = F(0), F(0)
    for j, z in enumerate(h):
        independent += z * tail
        tail = F(1,(2*j+1)**2)-tail
    assert independent == b
    return a, b


def pencil(ns, B, *, rounded=False):
    """Expand in principal minors of B and check at additional arguments by direct elimination."""
    r = len(ns)
    entries = [diagonal(n) for n in ns]
    if rounded:
        entries = [(a, F(2*math.ceil(b/2))) for a,b in entries]
    raw = [F(0)]*(r+1)
    for k in range(r+1):
        for s in itertools.combinations(range(r), k):
            coeff = [determinant([[B[i][j] for j in s] for i in s]) if s else F(1)]
            for i, (a,b) in enumerate(entries):
                if i not in s:
                    coeff = multiply(coeff, [b, a*a])
            for i,x in enumerate(coeff):
                raw[i] += x
    for z in (F(-1), F(0), F(1), F(3,5)):
        mat = [[B[i][j] + (a*a*z+b if i == j else 0) for j in range(r)]
               for i,(a,b) in enumerate(entries)]
        assert evaluate(raw,z) == determinant(mat)
    multiplier = math.prod(b.denominator for _,b in entries)
    cleared = [z*multiplier for z in raw]
    assert all(z.denominator == 1 for z in cleared)
    content = math.gcd(*(int(z) for z in cleared))
    p = integral_coefficients(raw, positive_leading=True)
    assert p[-1]*content == cleared[-1]
    return p, content, entries


def valuation(n, p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def resultant(a, b):
    m, n = len(a)-1, len(b)-1
    def row(poly, shift):
        return [0]*shift + poly[::-1] + [0]*(m+n-shift-len(poly))
    return determinant([row(a,i) for i in range(n)] + [row(b,i) for i in range(m)])


def finite_case(ns, g):
    r = len(ns)
    modulus, basis, B = symmetric_lift(r)
    p, content, entries = pencil(ns, B)
    reduction = sum((a % 2) << i for i,a in enumerate(p))
    assert reduction == modulus and irreducible2(reduction)
    regular = 0
    for prime in range(2, 258):
        if any(prime % j == 0 for j in range(2, math.isqrt(prime)+1)):
            continue
        if all(b.denominator % prime == 0 or a % prime != 0 for a,b in entries):
            predicted = sum(2*valuation(a,prime)+valuation(b.denominator,prime) for a,b in entries)
            assert valuation(p[-1], prime) == predicted
            regular += 1
    info = {
        "indices": ns, "field_polynomial_bits": modulus, "trace_orthonormal_basis_bits": basis,
        "positive_symmetric_lift": B, "exterior_Chebyshev": [a for a,_ in entries],
        "diagonal_rational_constants": [[b.numerator, b.denominator] for _,b in entries],
        "row_cleared_leading": p[-1]*content, "row_cleared_content": content,
        "prime_valuation_checks_p_le_257": regular,
    }
    if r >= 2:
        p0, _, _ = pencil(ns[:-1], [row[:-1] for row in B[:-1]])
        res = abs(resultant(p, p0))
        assert res.denominator == 1 and res > 0
        if r == 2:
            assert res == F(p[-1]*p0[-1]**2*B[0][1]**2,
                            entries[0][0]**2*entries[1][0]**2)
        info["principal_primitive_leading"] = p0[-1]
        info["absolute_principal_primitive_resultant"] = int(res)
    if ns in ((2, 3), (4, 4), (4, 8), (2, 4, 8), (2, 3, 4, 5)):
        short, gcd, re = pencil(ns, B, rounded=True)
        assert all(F(0) <= z-b < 2 for (_,z),(_,b) in zip(re, entries))
        assert math.prod(a*a for a,_ in entries) == gcd * short[-1]
        assert sum((v % 2) << i for i,v in enumerate(short)) == modulus
        sub = certificate_fields(short,g,55 + 7*max(ns))
        left, right = (F(j)*F(2)**sub["P_G"]["power_of_two"] for j in sub["P_G"]["numerators"])
        assert 0 < left <= right <= (max(map(sum,B))+3)**r
        info["rational_rounding"] = {"integral_content": gcd, **sub}
    return {**info, **certificate_fields(p,g,55 + 7*max(ns))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    left, right = enclosure(600)
    gbox = dyadic_outward(left,right,-560)
    g = tuple(F(x,2**560) for x in gbox["numerators"])
    result = {
        "format": "A dyadic interval denotes 2^power_of_two times both integer endpoints.",
        "Catalan_Euler_terms": 600, "Catalan_interval": gbox,
        "polynomials": [finite_case(ns,g) for ns in PROFILES],
    }
    data = json.dumps(result, indent=2) + "\n"
    if args.check:
        assert data == Path(__file__).with_name("irreducible.json").read_text()
        print(f"Verified {len(PROFILES)} irreducible pencils, primitive contents, "
              "root intervals, and principal resultants.")
    else:
        print(data, end="")


if __name__ == "__main__":
    main()

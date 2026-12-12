"""Small determinants, primitive normalizations, and rational enclosures.

Use --details to emit all exact records, one JSON object per line.
Use --deletions to check every allowed minor for r = 12 and 18.
Direct determinant interpolation is separate from the asymptotic bounds.
The prime tests reuse the rational kernel projection from arithmetic.py.
"""

import argparse
import json
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import ceil, gcd, lcm, log, prod

from cases import CASES
from primes import check_pencil


def determinant(a):
    """Bareiss elimination on a fresh integer matrix."""
    sign, prev = 1, 1
    for j in range(len(a)-1):
        if not a[j][j]:
            k = next((k for k in range(j+1, len(a)) if a[k][j]), None)
            if k is None:
                return 0
            a[j], a[k] = a[k], a[j]
            sign *= -1
        pivot = a[j][j]
        for row in a[j+1:]:
            for k in range(j+1, len(a)):
                row[k], rem = divmod(row[k]*pivot-a[j][k]*row[j], prev)
                assert not rem
        prev = pivot
    return sign*a[-1][-1]


def interpolate(evaluate, r):
    """Newton interpolation of an integer polynomial, checking an extra point."""
    vals = [evaluate(i) for i in range(r+1)]
    coef, basis = [0]*(r+1), [1]
    for i in range(r+1):
        for j, v in enumerate(basis):
            coef[j] += v*vals[0]
        basis = [v-i*w for v, w in zip([0]+basis, basis+[0])]
        diffs = [b-a for a, b in zip(vals, vals[1:])]
        assert all(delta % (i+1) == 0 for delta in diffs)
        vals = [delta//(i+1) for delta in diffs]
    assert sum(c*(-1)**j for j, c in enumerate(coef)) == evaluate(-1)
    return coef


def pencil(case, r, first, delete=None):
    d, g, h, alpha = case.parameters
    offsets = (-ceil(d*r), round(g*r), round(h*r))
    m = round(alpha*r)
    poles = tuple(zip((first, Q(1, 2), Q(1)), case.weights, offsets))
    nr = r+2*m
    common = [j for j in range(r) if j != delete]
    rows = common + list(range(r, nr, 2))
    cols = common + list(range(r+1, nr, 2))
    f = [Q(0)]
    e = [sum(c*(1 if k >= 0 else -1) * sum((a+j)**-2
             for j in range(min(0, k), max(0, k))) for a, c, k in poles)]
    for t in range(nr-1):
        f.append(f[-1] + sum(c/(a+k+t) for a, c, k in poles))
        e.append(e[-1] + sum(c/(a+k+t)**2 for a, c, k in poles))
    matrix = [[-e[t] if u == t else (f[u]-f[t])/(u-t) for u in cols] for t in rows]
    den = [lcm(*(x.denominator for x in row)) for row in matrix]
    scaled = [[int(q*x) for x in row] for row, q in zip(matrix, den)]

    def evaluate(x):
        a = [row[:] for row in scaled]
        for i in range(len(common)):
            a[i][i] += den[i]*x
        return determinant(a)

    coef = interpolate(evaluate, len(common))
    assert coef[-1]
    content = gcd(*coef)*(1 if coef[-1] > 0 else -1)
    primitive = [v//content for v in coef]
    assert gcd(*primitive) == 1 and primitive[-1] > 0
    factor = Q(prod(den), content)
    tests = check_pencil(rows, cols, matrix, poles, factor)
    return primitive, factor, (*offsets, m), tests


def up(n, d):
    return -((-n)//d)


@lru_cache(None)
def constants(bits):
    """Enclose pi^2 and G, returning integer endpoints in units of 2^(-bits)."""
    scale = 1 << bits

    def atan(q):
        a, b, k, power = 0, 0, 0, q
        while True:
            den = (2*k+1)*power
            if den > scale:
                return a-1, b+1  # alternating remainder
            num = scale if k % 2 == 0 else -scale
            a += num//den
            b += up(num, den)
            k += 1
            power *= q*q

    a, b = atan(5)
    c, d = atan(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    assert 0 < lo < hi
    square = (lo*lo//scale, up(hi*hi, scale))

    # Integrate the geometric expansion in (1-x^2)/2 against -log x.
    c0 = c1 = d0 = d1 = scale
    g0, g1 = 0, 1  # tail <= 2^(-bits)
    for k in range(bits):
        if k:
            q = 2*k+1
            c0, c1 = 2*k*c0//q, up(2*k*c1, q)
            d0, d1 = (2*k*d0+c0)//q, up(2*k*d1+c1, q)
        g0 += d0 >> (k+1)
        g1 += up(d1, 1 << (k+1))
    return square, (g0, g1)


def enclose(case, first, coef, bits):
    scale = 1 << bits
    square, catalan = constants(bits)
    u, v, w = case.weights
    a = 8*u*(1 if first == Q(1, 4) else -1)
    b = u+Q(v, 2)+Q(w, 6)
    expr = [a*g+b*p for g in catalan for p in square]
    lo, hi = int(min(expr)//1), ceil(max(expr))
    return horner(coef, lo, hi, scale), horner(coef, *catalan, scale)


def horner(coef, lo, hi, scale):
    left = right = 0
    for v in reversed(coef):
        terms = [x*y for x in (lo, hi) for y in (left, right)]
        left = v*scale + min(terms)//scale
        right = v*scale + up(max(terms), scale)
    assert left*right > 0 and (right-left)*10**12 < abs(left)
    return [left, right]


def record(case, first, r, delete=None):
    p, factor, shifts, tests = pencil(case, r, first, delete)
    bits = 10*r*r + 160
    interval, at_g = enclose(case, first, p, bits)
    if delete is None:
        if (case.slope, first, r) == (Q(1, 16), Q(3, 4), 12):
            assert min(map(abs, interval)) > (1 << bits)
        else:
            assert max(map(abs, interval)) < (1 << bits)
    return dict(first=str(first), weights=case.weights, r=r, shifts=shifts,
                multiplier=str(factor), degree=len(p)-1, coefficients=p,
                height=max(map(abs, p)), length=sum(map(abs, p)),
                value_numerators=interval, at_G_numerators=at_g, denominator_power_of_two=bits,
                prime_tests=tests)


def gcd_mod(a, b, p):
    """Euclidean algorithm over the residue field, up to nonzero scaling."""
    while b:
        while len(a) >= len(b):
            shift = len(a)-len(b)
            q = a[-1]*pow(b[-1], -1, p) % p
            for i, v in enumerate(b):
                a[shift+i] = (a[shift+i]-q*v) % p
            while a and not a[-1]:
                a.pop()
        a, b = b, a
    return a


def deletions(details):
    p = 65537
    assert all(p % j for j in range(2, 257))
    total = tight = count = 0
    for case in CASES:
        for first in (Q(1, 4), Q(3, 4)):
            for r in (12, 18):
                g = []
                for delete in (None, *range(r)):
                    data = record(case, first, r, delete)
                    data["deleted"] = delete
                    coeff = [v % p for v in data["coefficients"]]
                    assert coeff[-1] and data["degree"] == r-int(delete is not None)
                    g = gcd_mod(g, coeff, p)
                    count += 1
                    total += len(data["prime_tests"])
                    tight += sum(u == v for _, u, v, _ in data["prime_tests"])
                    if details:
                        print(json.dumps(data, sort_keys=True, separators=(",", ":")))
                assert len(g) == 1
    assert (count, total, tight) == (256, 3646, 3502)
    if not details:
        print(f"minors={count} all gcds constant mod {p} tight={tight}/{total}")


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--deletions", action="store_true")
    args = parser.parse_args()
    if args.deletions:
        deletions(args.details)
        return
    all_tests = []
    for case in CASES:
        for first in (Q(1, 4), Q(3, 4)):
            for r in (12, 18, 24):
                data = record(case, first, r)
                tests = data["prime_tests"]
                all_tests.extend(tests)
                exact = json.dumps(data, sort_keys=True, separators=(",", ":"))
                if args.details:
                    print(exact)
                    continue
                q = abs(Q(data["multiplier"]))
                clear = (log(q.numerator)-log(q.denominator))/r**2
                a, b = data["value_numerators"]
                gain = (log(2)*data["denominator_power_of_two"]-log(max(abs(a), abs(b))))/r**2
                digest = sha256(exact.encode("ascii")).hexdigest()
                tight = sum(s == v for _, s, v, _ in tests)
                negative = sum(n for _, _, _, n in tests)
                print(f"{case.slope} a={first} r={r} {data['shifts']} "
                      f"clear={clear:.6f} decay={gain+clear:.6f} gain={gain:+.6f} "
                      f"tight={tight}/{len(tests)} negative={negative} {digest}")
    assert len(all_tests) == 394
    assert sum(s == v for _, s, v, _ in all_tests) == 377
    assert [(p, v-s) for p, s, v, neg in all_tests if neg] == [(7, 1), (11, 1)]


if __name__ == "__main__":
    main()

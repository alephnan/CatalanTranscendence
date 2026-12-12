"""Exact small primitive controls for (R1) and the contact elimination.

The Bareiss, interpolation and enclosure routines adapt the controls from
DET-proposal-alephnan-20261211-quarter-shift at the revision in scope.md.
"""

import argparse
import json
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from math import comb, gcd, lcm, log, prod

from arithmetic_checks import arrays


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


def horner(coef, lo, hi, scale):
    left = right = 0
    for v in reversed(coef):
        terms = [x*y for x in (lo, hi) for y in (left, right)]
        left = v*scale + min(terms)//scale
        right = v*scale + up(max(terms), scale)
    assert left*right > 0 and (right-left)*10**12 < abs(left)
    return [left, right]


def central(j):
    return Q(comb(j, j//2), 1 << j) if j >= 0 and j % 2 == 0 else Q(0)


def matrix(n, b, g, h, k, sign):
    # The shape has q=0 and r=g. Keep intercept and slope side by side.
    A, L, H = b+g, n+b, n+b+g+h
    M, Z = arrays(H)
    kappa = Q(sign*4, 3)
    P, D = [], []
    for i in range(A, H):
        w = [central(i-j) for j in range(b, L)]
        contact = [central(j-i-1) + kappa*z for j, z in zip(range(b, L), w)]
        P.append(M[i][b:L] + contact + [4*z for z in w] + [0]*n)
        D.append([Q(-3, 2)*y for y in Z[i][b:L]]
                 + [-int(i == j) for j in range(b, L)] + [0]*(2*n))

    def difference(rows, order):
        for _ in range(order):
            rows = [[x-y for x, y in zip(a, b)] for a, b in zip(rows, rows[1:])]
        return rows

    full = difference(P, h+k) + difference(D, h-k)
    pivot = n-k
    current = [row[:] for row in full]
    for j in range(n+g, 2*n):
        base = current.pop(pivot)
        assert base[j] == -1
        for i, row in enumerate(current):
            if row[j]:
                current[i] = [a+row[j]*b for a, b in zip(row, base)]
                assert current[i][j] == 0
    reduced = [row[:n+g] + row[2*n:3*n+g] for row in current]
    return full, reduced


def scale(rows):
    den = [lcm(*(v.denominator for v in row)) for row in rows]
    M = [[int(x*d) for x in row] for d, row in zip(den, rows)]
    n = len(rows)
    assert all(len(row) == 2*n for row in rows)

    def evaluate(t):
        return determinant([[x+t*y for x, y in zip(row[:n], row[n:])] for row in M])

    return prod(den), evaluate


def record(shape, sign):
    n, b, g, h, k = shape
    raw, compact = matrix(*shape, sign)
    denominator, evaluate = scale(compact)
    coeff = interpolate(evaluate, n-g-k)
    assert coeff[-1]
    divisor = gcd(*coeff) * (1 if coeff[-1] > 0 else -1)
    p = [x//divisor for x in coeff]
    assert gcd(*p) == 1 and p[-1] > 0
    factor = Q(denominator, divisor)
    # Direct full determinant comparison at one point on the two small shapes.
    if n <= 20:
        d, f = scale(raw)
        assert abs(Q(f(3), d)) == abs(Q(evaluate(3), denominator))

    bits = 7*n*n + 200
    square, catalan = constants(bits)
    var = [12*a-sign*b for a in catalan for b in square]
    x = horner(p, min(var)//12, up(max(var), 12), 1 << bits)
    at_g = horner(p, *catalan, 1 << bits)
    return dict(n=n, b=b, g=g, h=h, k=k, kappa=str(Q(4*sign, 3)),
                degree=len(p)-1, coefficients=p, height=max(map(abs, p)),
                length=sum(map(abs, p)), multiplier=str(factor),
                denominator_power_of_two=bits, value_numerators=x, at_G_numerators=at_g)


def diagnostic(rec):
    factor = Q(rec['multiplier'])
    n = rec['n']
    cost = (log(abs(factor.numerator)) - log(factor.denominator))/(n*n)
    margin = (rec['denominator_power_of_two']*log(2)
              - log(max(map(abs, rec['value_numerators']))))/(n*n)
    # Avoid interpreter-dependent digit limits on large dyadic numerators.
    wire = rec.copy()
    for name in ('value_numerators', 'at_G_numerators'):
        wire[name] = [hex(v) for v in rec[name]]
    data = json.dumps(wire, sort_keys=True, separators=(',', ':'))
    return data, (n, rec['kappa'], rec['degree'], '%.7f' % (margin+cost),
                  '%.7f' % cost, '%.7f' % margin, sha256(data.encode()).hexdigest())


def run():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    ap = argparse.ArgumentParser()
    ap.add_argument('--details', action='store_true')
    args = ap.parse_args()
    for shape in ((10, 2, 2, 1, 0), (20, 3, 3, 2, 1), (40, 6, 6, 3, 1)):
        for sign in (1, -1):
            rec = record(shape, sign)
            data, summary = diagnostic(rec)
            if args.details:
                print(data, flush=True)
            else:
                print(*summary, flush=True)


if __name__ == '__main__':
    run()

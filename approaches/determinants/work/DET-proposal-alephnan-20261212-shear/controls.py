"""Exact small determinant controls. Python 3.10+, standard library.

The determinant and enclosure algorithms follow the examples in
#144, finite.py, pinned in proof.md. All inputs here are local.
"""
from fractions import Fraction as Q
from math import comb, gcd, lcm, log, prod
import json
from pathlib import Path


def c(k):
    return Q(comb(k, k//2), 1 << k) if k >= 0 and k % 2 == 0 else Q(0)


def arrays(H):
    """Base moments and rational arrays of (C1)."""
    m = [Q(2, i+1)/c(i) if c(i) else Q(0) for i in range(H)]
    km, kp = [Q(0)]*H, [Q(0)]*H
    km[1] = m[0]
    for i in range(2, H):
        km[i] = ((i-1)*km[i-2] + m[i-2] + m[i-1])/i
        kp[i] = ((i-2)*kp[i-2] + Q(2, i-1))/(i-1)
    harm, sq = [Q(0)], [Q(0)]
    for i in range(1, H):
        harm.append(harm[-1]+Q(1, i))
        sq.append(sq[-1]+Q(1, i*i))

    def M(i, j):
        start = km[i-j] if i >= j else kp[j-i]
        return start - sum(m[i-1-k]/(j-k) for k in range(min(i, j)))

    def Z(i, j):
        return -sq[i] if i == j else (harm[i]-harm[j])/(i-j)

    return m, M, Z


def matrix(N):
    """The two coefficient matrices of (C2), with no pi or G input."""
    b, L, H = N, 7*N, 8*N
    _, M, Z = arrays(H)
    rows = []
    for i in range(3*N, H):
        def entry(j):
            correction = sum(c(k-i-1)*Z(k, j) for k in range(i+1, L))
            return M(i, j)-Q(3, 2)*correction, 4*c(i-j)
        rows.append([entry(j) for j in range(b, L)])
    for i in range(L, H):
        rows.append([(Q(-3, 2)*Z(i, j), Q(0)) for j in range(b, L)])
    assert len(rows) == L-b == 6*N
    return rows


def det(a):
    """Fraction-free elimination on a fresh square matrix."""
    sign, last = 1, 1
    for j in range(len(a)-1):
        if not a[j][j]:
            i = next((k for k in range(j+1, len(a)) if a[k][j]), None)
            if i is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign = -sign
        pivot = a[j][j]
        for row in a[j+1:]:
            for k in range(j+1, len(a)):
                row[k], r = divmod(pivot*row[k] - row[j]*a[j][k], last)
                assert not r
        last = pivot
    return sign*a[-1][-1]


def primitive(N):
    rows = matrix(N)
    den = [lcm(*(x.denominator for pair in row for x in pair)) for row in rows]

    def at(t):
        return det([[int(d*(x+t*y)) for x, y in row] for d, row in zip(den, rows)])

    m = 5*N
    v = [at(t) for t in range(m+1)]
    p, basis = [0]*(m+1), [1]
    for j in range(m+1):
        for i, t in enumerate(basis):
            p[i] += t*v[0]
        basis = [x-j*y for x, y in zip([0]+basis, basis+[0])]
        diffs = [y-x for x, y in zip(v, v[1:])]
        assert all(x % (j+1) == 0 for x in diffs)
        v = [x//(j+1) for x in diffs]
    assert sum(x*(-1)**k for k, x in enumerate(p)) == at(-1)
    assert p[-1]
    div = gcd(*p)*(1 if p[-1] > 0 else -1)
    p = [x//div for x in p]
    assert gcd(*p) == 1 and p[-1] > 0
    return p, Q(prod(den), div)


def catalan(steps):
    """Integrate the positive geometric expansion in (C3)."""
    a, b, out = Q(1), Q(1), Q(0)
    for k in range(steps):
        if k:
            t = 2*k+1
            a *= Q(2*k, t)
            b = (2*k*b+a)/t
        out += b/(1 << (k+1))
    return out, out + Q(1, 1 << steps)


def record(N):
    p, multiplier = primitive(N)
    m = len(p)-1
    bits = 384 + max(abs(x).bit_length() for x in p)
    unit = 1 << bits
    a, b = catalan(bits)
    left, right = int(unit*a), int(unit*b)+1
    lo = hi = 0
    for x in reversed(p):
        vals = [u*v for u in (left, right) for v in (lo, hi)]
        lo = unit*x + min(vals)//unit
        hi = unit*x - ((-max(vals))//unit)
    h = sum(map(abs, p))
    assert lo*hi > 0 and h*min(abs(lo), abs(hi)) > unit
    assert (hi-lo)*10**8 < abs(lo)
    return dict(N=N, n=6*N, degree=m, coefficients=p,
                multiplier=str(multiplier), height=max(map(abs, p)),
                length=h, lower=lo, upper=hi, denominator=unit)


def check():
    data = [record(N) for N in (1, 2, 3)]
    path = Path(__file__).with_name('controls.json')
    assert json.loads(path.read_text()) == data
    for row in data:
        n = row['n']
        d = Q(row['multiplier'])
        cost = (log(abs(d.numerator))-log(d.denominator))/n**2
        margin = (log(row['denominator'])-log(abs(row['lower'])))/n**2
        height = log(row['length'])/n**2
        print(n, row['degree'], *(f'{v:.6f}' for v in
              (cost+margin, cost, margin, height, margin-height)))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    check()

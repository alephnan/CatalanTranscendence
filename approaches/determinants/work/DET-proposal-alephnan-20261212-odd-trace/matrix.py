"""Finite-field arithmetic and graph bases. Adapted from #169."""

from fractions import Fraction as Q
from math import comb, isqrt, lcm


def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p)+1))


def data(n):
    v, d = [Q(0)], [Q(0)]
    for i in range(n):
        k = 2*i+1
        v.append(Q(k+1, k) * (v[i] + Q(1, k)))
        d.append(Q(k+1, k)*d[i] - 2*v[i]/k**2 + Q(2, k**2) - Q(4*(k+1), k**3))
    w = [v[i+1]/(2*i+2) for i in range(n)]
    e = [(d[i+1] - 2*w[i])/(2*i+2) for i in range(n)]
    return v[:n], d[:n], w, e


def loewner(v, d):
    return [[(x-y)/(i-j) if i != j else d[i]
             for j, y in enumerate(v)] for i, x in enumerate(v)]


def moddet(M, p):
    rows = [[x.numerator*pow(x.denominator, -1, p) % p for x in row] for row in M]
    value = 1
    while rows:
        i = next((j for j, r in enumerate(rows) if r[0]), None)
        if i is None:
            return 0
        top = rows.pop(i)
        pivot = top.pop(0)
        value = value * (-1)**i * pivot % p
        inv = pow(pivot, -1, p)
        for j, row in enumerate(rows):
            a = row.pop(0)*inv % p
            rows[j] = [(x-a*y) % p for x, y in zip(row, top)]
    return value


def coarse():
    p = 1000003
    assert prime(p)
    v, d, w, e = data(49)
    a, b = loewner(v, d), loewner(w, e)
    for name, rows, first in (("F", a, 2), ("K", b, 1)):
        residues = [moddet([r[:m] for r in rows[:m]], p) for m in range(first, 50)]
        assert all(residues)
        print(f"{name}_{first}..{name}_49 modulo {p}", *residues)


def graph(n):
    v, d, _, _ = data(n)
    h = loewner(v, d)
    result = []
    for i, row in enumerate(h):
        t = Q(4**(i+1), comb(2*i, i))
        result.append([-x/t for x in row])
    den = lcm(*(x.denominator for r in result for x in r))
    return [[int(den*x) for x in row] for row in result], den


def generators(matrix, p, power):
    """Input p-integral coefficients, solve A x = 0 mod p**power."""
    n = len(matrix[0])
    mod = p**power
    rows = [[x % mod for x in r] for r in matrix]
    rows.extend([[j*x % mod for j, x in enumerate(r)] for r in rows[:]])
    domain = [[int(i == j) for j in range(n)] for i in range(n)]
    fixed = []
    while power > 0 and domain:
        u = next(((i, j) for i, r in enumerate(rows)
                  for j, z in enumerate(r) if z % p), None)
        if u is None:
            power -= 1
            mod //= p
            rows = [[z//p for z in row] for row in rows]
            continue
        i, j = u
        top = rows.pop(i)
        inv = pow(top.pop(j), -1, mod)
        base = domain.pop(j)
        step = [z*inv % mod for z in top]
        fixed.append([mod*x for x in base])
        for k, r in enumerate(domain):
            domain[k] = [z-step[k]*x for z, x in zip(r, base)]
        for k, r in enumerate(rows):
            a = r.pop(j)
            if a:
                rows[k] = [(z-a*s) % mod for z, s in zip(r, step)]
    assert len(fixed) + len(domain) == n
    return fixed + domain

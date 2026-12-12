"""Finite odd-prime Smith checks for the two rational rectangular matrices."""

import json
from fractions import Fraction as Q
from math import comb, isqrt, lcm, prod
from pathlib import Path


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


def pair(n, graph):
    v, d, _, _ = data(n)
    h = loewner(v, d)
    result = []
    for i, row in enumerate(h):
        t = Q(4**(i+1), comb(2*i, i))
        if graph:
            row = [-x/t for x in row]
            t = 1
        result.append(row + [t if i == j else 0 for j in range(n)])
    den = lcm(*(x.denominator for r in result for x in r))
    return [[int(den*x) for x in row] for row in result], den


def smith(X, den, p):
    """Input den*A. Only the valuations of the first n pivots are needed."""
    cost = 0
    while den % p == 0:
        den //= p
        cost += 1
    mod = p**(cost+1)
    rows = [[z % mod for z in r] for r in X]
    out = []
    while rows:
        u = next(((i, j) for i, r in enumerate(rows)
                  for j, z in enumerate(r) if z % p), None)
        if u is None:
            assert cost > 0
            cost -= 1
            mod //= p
            rows = [[z//p for z in r] for r in rows]
            continue
        i, j = u
        h = rows.pop(i)
        inv = pow(h.pop(j), -1, mod)
        h = [v*inv % mod for v in h]
        out.append(cost)
        for k, r in enumerate(rows):
            m = r.pop(j)
            if m:
                rows[k] = [(z-m*y) % mod for z, y in zip(r, h)]
    return out


def expected(n, p, graph):
    h = sum(2*(i % p) > p for i in range(n))
    first = [3-graph]*h
    if 3*p <= 2*n:
        return first + [2]*(n-h), False
    if p < n:
        r = 2*(n-p)
        return first + [2]*r + [1]*(n-h-r), True
    return first + [1]*h + [0]*(n-2*h), False


def log_unit(x):
    z = (x-1)/(x+1)
    assert 0 <= z <= Q(1, 3)
    a = sum(2*z**j/j for j in range(1, 30, 2))
    return a, a + 2*z**31/(31*(1-z*z))


def rate(z, n):
    assert z >= 1
    k = z.bit_length()-1
    m = 1 << 50
    q, s = divmod(m*z, 1 << k)
    a = log_unit(Q(q, m))[0] + k*log_unit(Q(2))[0]
    b = log_unit(Q(q+bool(s), m))[1] + k*log_unit(Q(2))[1]
    u, v = (round(x*10**6/n**2) for x in (a, b))
    assert u == v
    return f"{u//10**6}.{u%10**6:06d}"


def checks(n):
    result = {}
    for name, graph in (("R", False), ("S", True)):
        matrix, den = pair(n, graph)
        rows, exception = [], []
        for p in range(3, 2*n+1, 2):
            if not prime(p):
                continue
            data = smith(matrix, den, p)
            rows.append([p, data])
            if p*p > 2*n:
                profile, possible = expected(n, p, graph)
                if 3*p > 2*n:
                    assert data == profile or (possible and data == profile[:-1]+[0])
                elif data != profile:
                    exception.append(p)
        size = {str(k): prod(p**sum(x[:k]) for p, x in rows)
                for k in (n//4, n//2, 3*n//4, n)}
        print(n, name, *(rate(z, n) for z in size.values()), "exceptions", exception)
        result[name] = {"orders": rows}
    return {"n": n, "matrices": result}


def main():
    assert __debug__, "Run with assertions enabled"
    coarse()
    print("n matrix quarter half three-quarters full")
    records = [checks(n) for n in (16, 32, 64, 96)]
    assert records == json.loads(Path(__file__).with_name("records.json").read_text())
    print("All finite records agree.")


if __name__ == "__main__":
    main()

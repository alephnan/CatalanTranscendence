"""A single positive odd pairing by exact integer operations."""

from matrix import graph, generators, prime
from replay import combo, det, dot, operators, rate, valuation


def bezout(a, b):
    i, j = 1, 0
    k, l = 0, 1
    while b:
        t = a//b
        a, b = b, a-t*b
        i, k = k, i-t*k
        j, l = l, j-t*l
    if a < 0:
        return -a, -i, -j
    return a, i, j


def project(W, tests):
    """Project modulo a minor, then lift and check the resulting integer row."""
    n = len(W[0])
    columns = [[dot(y, t) for t in tests]+y for y in W]
    basis = [c[:5] for c in columns[:5]]
    signed = det(basis)
    d = abs(signed)
    assert d
    for step in range(5):
        width = 5-step
        columns = [[c % d for c in v] for v in columns]
        columns.extend([[d*int(i == j) for i in range(width)]+[0]*n
                        for j in range(width)])
        pivot = None
        next_columns = []
        for v in columns:
            b = v[0]
            if not b:
                next_columns.append(v[1:])
            elif pivot is None:
                pivot = v
            else:
                a = pivot[0]
                g, i, j = bezout(a, b) if b % a else (a, 1, 0)
                assert g > 0 and i*a+j*b == g
                next_columns.append([(a//g)*s-(b//g)*t
                                     for t, s in zip(pivot[1:], v[1:])])
                pivot = [g]+[(i*t+j*s) % d for t, s in zip(pivot[1:], v[1:])]
        columns = next_columns
    q, y = pivot[0], pivot[1:]
    error = [a-dot(y, t) for t, a in zip(tests, [0]*4+[q])]
    assert q and all(x % d == 0 for x in error)
    for i in range(5):
        coeff = det(basis[:i]+[error]+basis[i+1:])//signed
        y = [a+coeff*b for a, b in zip(y, W[i])]
    assert [dot(y, t) for t in tests] == [0]*4+[q]
    return q, y


def single(n):
    X, den = graph(n)
    Y = list(zip(*X))
    odd = den >> valuation(den, 2)
    V = []
    W = [[odd*int(i == j) for j in range(n)] for i in range(5)]
    rows = [[0]*n for _ in range(12)]
    for p in range(3, 2*n+1, 2):
        if not prime(p) or den % p:
            continue
        a = valuation(odd, p)
        scale = odd//p**a
        V.append((p, scale, generators(X, p, a)))
        wb = generators(Y, p, a)
        for j in range(len(rows)):
            z = combo(wb, j+6, p)
            rows[j] = [(x+scale*t) % odd for x, t in zip(rows[j], z)]
    W.extend(rows)
    chunks = [[scale*t for t in combo(basis, 1, p)] for p, scale, basis in V]
    v = [sum(c) % odd for c in zip(*chunks)]
    f = [2*dot(r, v)-den*v[i] for i, r in enumerate(X)]
    q, y = project(W, operators(f)+[v])
    # Actual inputs are v / 2**k and u.
    u = [t*(den//odd) for t in y]
    k = valuation(den, 2)+valuation(q, 2)
    q >>= valuation(q, 2)
    assert all(dot(r, x) % odd == 0 for x in operators(v)[:2] for r in X)
    assert all(dot(r, x) % den == 0 for x in operators(u)[:2] for r in Y)
    assert all(dot(u, x) == 0 for x in operators(f))
    assert dot(u, v) == q*2**k and q % 2 == 1
    print(n, k, max(abs(t).bit_length() for t in u), q, rate(q, n), flush=True)


if __name__ == "__main__":
    assert __debug__, "Assertions must be enabled"
    print("n dyadic_power row_bits odd_q log_rate")
    for n in (16, 32, 48, 64):
        single(n)

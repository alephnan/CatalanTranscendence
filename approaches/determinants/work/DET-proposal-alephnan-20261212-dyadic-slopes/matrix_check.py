"""Exact checks for the basis estimates, reductions and polynomial-weight ranks."""

from fractions import Fraction
from itertools import product
from math import prod

from replay import entry, facval, slopes, twice_eta, val


def valuation(x):
    return val(x.numerator) - val(x.denominator) if x else float("inf")


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b, p=0):
    result = [[sum(u*v for u, v in zip(row, col)) for col in zip(*b)] for row in a]
    if p:
        return [[x % p for x in row] for row in result]
    return result


def solve(a, b, p=0):
    """Solve A X = B by ordinary row operations over Q or F_p."""
    n = len(a)
    t = [x + y for x, y in zip(a, b)]
    for i in range(n):
        j = next(j for j in range(i, n) if t[j][i])
        t[i], t[j] = t[j], t[i]
        inv = pow(t[i][i], -1, p) if p else Fraction(1, t[i][i])
        t[i] = [inv * x for x in t[i]]
        for j in range(n):
            if j != i and t[j][i]:
                t[j] = [y - t[j][i]*x for x, y in zip(t[i], t[j])]
                if p:
                    t[j] = [x % p for x in t[j]]
    return [row[n:] for row in t]


def column_basis(labels, b):
    """Columns Z_i expressed in the unscaled cardinal polynomial basis."""
    n = len(labels)

    def value(j, i):
        num = (prod(-j - b + y for y in range(i))
               * prod(-2*j - 2*k - 1 for k in range(n-1-i)))
        den = prod(l - j for l in labels if l != j)
        return Fraction(num, den << i)

    return [[value(j, i) for i in range(n)] for j in labels]


def bidiagonal(labels, b, z):
    n = len(labels)
    phi = [[x * (1 << i) for i, x in enumerate(row)] for row in z]
    dphi = [[-j*x for x in row] for j, row in zip(labels, phi)]
    t = solve(phi, dphi)
    assert all(valuation(x) >= 0 for row in t for x in row)
    reduction = [[x.numerator % 2 for x in row] for row in t]
    for j in range(n-1):
        for i in range(n):
            assert reduction[i][j] == ((b-j) % 2 if i == j else int(i == j+1))
    missing = any(sum((b-y) % 2 == k for y in range(n-1))
                  > sum(j % 2 == k for j in labels) for k in (0, 1))
    assert missing == any(row[-1] for row in reduction[:-1])
    return int(missing)


def local_check(b, c, rows, cols):
    n = len(rows)
    u, v = column_basis(rows, b), column_basis(cols, b)
    delta = bidiagonal(rows, b, u) + bidiagonal(cols, b, v)
    coeff = []
    for power in (0, 1):
        h = [[entry(i, j)[power] for j in cols] for i in rows]
        coeff.append(multiply(multiply(transpose(u), h), v))
    base, slope = coeff
    eta = Fraction(twice_eta(1 << (64*n + 64)), 2)
    a = [2*n-1 - 4*(n-1) + 7*i + 3*facval(i) for i in reversed(range(n))]
    e = [2-b-i + facval(i) - 2*facval(b+c-1-i) for i in range(n)]
    lam = slopes(b, c)
    assert lam == [x-y for x, y in zip(a, e)]
    assert all(x-y >= 6 for x, y in zip(lam, lam[1:]))
    for i, j in product(range(n), repeat=2):
        yy = slope[i][j]
        xx = base[i][j] + eta*yy
        lower = a[i] + 4*(i-j)
        assert valuation(xx) >= lower + int(j > i)
        assert valuation(yy) >= e[i] + int(j < i)
        if i == j:
            assert valuation(xx) == a[i] and valuation(yy) == e[i]
        for r, x in enumerate(lam):
            scale = min(a[i], e[i]+x) + 4*(max(0, i-r)-max(0, j-r))
            vv = valuation(xx + Fraction(2)**x * yy)
            assert vv >= scale
            if i == j:
                assert (vv == scale) == (i != r)
            if not (i <= j <= r or r <= j <= i) or i == r:
                assert vv > scale
    return delta


def modrank(a, p):
    t = [row[:] for row in a]
    r = 0
    for i in range(len(t[0])):
        q = next((k for k in range(r, len(t)) if t[k][i]), None)
        if q is None:
            continue
        t[r], t[q] = t[q], t[r]
        inv = pow(t[r][i], -1, p)
        for k in range(r+1, len(t)):
            if t[k][i]:
                v = t[k][i] * inv % p
                t[k] = [(x - v*y) % p for x, y in zip(t[k], t[r])]
        r += 1
    return r


def linear(block, coeff, p):
    return [[sum(c*x for c, x in zip(coeff, col)) % p for col in zip(*rows)]
            for rows in zip(*block)]


def rank_checks(block, r, t, p):
    n, m = len(block[0]), len(block)
    assert n >= t*m + r
    lowest = n
    count = 0
    for c in product((0, 1, -1), repeat=m):
        if next((x for x in c if x), 0) == 1:
            count += 1
            v = modrank(linear(block, c, p), p)
            assert v >= n - r
            lowest = min(lowest, v)
    vectors = [[pow(i+2, j+3, 101) % (m+1) for j in range(t)] for i in range(n)]
    images = [row for a in block for row in transpose(multiply(a, vectors, p))]
    assert modrank(images, p) == t*m
    return count, lowest


def graph_check(rows, cols):
    n = len(rows)
    p = 65537

    def red(x):
        return x.numerator * pow(x.denominator, -1, p) % p

    h0 = [[red(-entry(i, j)[0]) for j in cols] for i in rows]
    h1 = [[red(entry(i, j)[1]) for j in cols] for i in rows]
    m = solve(h1, h0, p)
    identity = [[int(i == j) for j in cols] for i in cols]
    d = [[-j % p if i == j else 0 for j in cols] for i in cols]
    dm = multiply(d, m, p)
    md = multiply(m, d, p)
    comm = linear([dm, md], (1, -1), p)
    assert modrank(comm, p) <= 3
    q = [identity, d, m, dm]
    w = [identity, d, m, md]
    pair = [identity, d, m, md, multiply(m, m, p), multiply(md, m, p)]
    for group, r, t in [([q, w], 3, 3), ([pair], 8, 1)]:
        results = []
        for block in group:
            results.append(rank_checks(block, r, t, p))
            results.append(rank_checks([transpose(a) for a in block], r, t, p))
        print("n", n, "d=1 operators", len(group[0]), "orientations", len(results),
              "samples", sum(c for c, _ in results), "minimum rank", min(v for _, v in results),
              "joint images", t*len(group[0]))


def main():
    trials = exceptional = 0
    for b in range(0, 9, 2):
        for c in range(6):
            if b+c:
                a = b // 2
                rows = list(range(-a, c))
                cols = list(range(-b, -a)) + list(range(c))
                exceptional += local_check(b, c, rows, cols)
                trials += 1
                if b >= 4:
                    rows = list(range(-b, 0, 2)) + list(range(c))
                    cols = list(range(1-b, 0, 2)) + list(range(c))
                    exceptional += local_check(b, c, rows, cols)
                    trials += 1
    assert exceptional > 0
    for b, c in [(6, 9), (8, 12)]:
        a = b // 2
        rows = list(range(-a, c))
        cols = list(range(-b, -a)) + list(range(c))
        assert local_check(b, c, rows, cols) == 0
        trials += 1
    print("Local checks", trials, "grids and", exceptional, "exceptional last columns")
    for r, s in [(rows, cols), (cols, rows)]:
        print("Column labels begin at", s[0])
        graph_check(r, s)


if __name__ == "__main__":
    main()

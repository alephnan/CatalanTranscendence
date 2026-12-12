"""Check (J3)-(J4) with finite rational Cauchy transforms in both variables."""

from fractions import Fraction as F
from math import comb


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def solve(matrix, target):
    """Compute the row x with x times matrix equal to target."""
    n = len(target)
    rows = [list(col) + [b] for col, b in zip(zip(*matrix), target)]
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [a - rows[j][i] * b for a, b in zip(rows[j], rows[i])]
    return [r[-1] for r in rows]


def coords(n):
    # T_j(1+x), U_{j-1}(1+x) in increasing powers of x.
    t = [[F(1)] + [F(0)] * n, [F(1), F(1)] + [F(0)] * (n - 1)]
    u = [[F(0)] * (n + 1), t[0]]
    for a in t, u:
        for j in range(2, n + 1):
            a.append([2 * (b + c) - d for b, c, d in zip(a[-1], [0] + a[-1], a[-2])])
    return t, u


def sample(n, g, h, k):
    # Discretize (9). The scalar 1/(2 pi i) on the last coordinate is dropped.
    X = [F((-1)**j * (j + 2)) for j in range(n + 2)]
    t = [(x + 1 / x) / 2 for x in X]
    d = [(x - 1 / x) / 2 for x in X]
    s = [F(j + 1, n + 2) for j in range(n + 1)]
    T, U = coords(n)
    # Use outer and inner weights 1,2 and symmetric weights on the left.
    inner = [2 if x > 0 else 1 for x in X]

    def trans(a, c):
        u = [c + dot(a, [1 / (w - z) for w in t]) for z in s]
        moments = [dot(u, [z**j for z in s]) for j in range(n)]
        tay = [[dot(a, [(w - 1)**(-i - 1) for w in t]) + (c if i == 0 else 0),
                dot(u, [(z - 1)**(-i - 1) for z in s])] for i in range(k)]
        return moments, tay

    def monomial(j):
        if j is None:
            a, c = [F(0)] * len(t), 1
            even = odd = [F(0)] * (n + 1)
        else:
            r = j - g
            a, c = [x**r + w * x**(-r) for x, w in zip(X, inner)], 0
            even, odd = T[abs(r)], [v if r >= 0 else -v for v in U[abs(r)]]
        m, tay = trans(a, c)
        return m, [[even[i], odd[i]] + v for i, v in enumerate(tay)], even

    basis = [monomial(j) for j in range(n)]
    A = [row[0] for row in basis]
    # Four rows with the first n-1 moments zero. No normalization at infinity.
    Y, C = [], []
    for j in (-1, n - 1, n, None):
        m, y, v = monomial(j)
        row = solve([a[:-1] for a in A[:-1]], m[:-1])
        Y.append([[y[i][r] - dot(row, [z[1][i][r] for z in basis[:-1]])
                   for r in range(4)] for i in range(k)])
        C.append([a - dot(row, [z[2][i] for z in basis[:-1]]) for i, a in enumerate(v)])

    # Coefficients of B satisfy B (U,V,u,v) = (0,1,0,0).
    B = []
    for i in range(k):
        goal = [F(0), F(i == 0), F(0), F(0)]
        for j in range(i):
            goal = [x - dot(B[j], [z[i - j][r] for z in Y]) for r, x in enumerate(goal)]
        B.append(solve([z[0] for z in Y], goal))

    # (J4), polynomial identity in x = z-1 including all principal parts.
    for j in range(1, k + 1):
        sign = (-1)**(h - j)
        a = [sign * (1 - w) * y * z**(g - 1 + j) / (z - 1)**j
             for z, y, w in zip(t, d, inner)]
        G, _ = trans(a, 0)
        row = solve(A, G)
        # Multiply by x^j. The first j terms should vanish.
        lhs = [F(0)] * j + [dot(row, [z[2][i] for z in basis]) for i in range(n + 1)]
        for i in range(1, j + 1):
            weight = sign * comb(g - 1 + j, j - i)
            for ell in range(i):
                for r in range(n + 1):
                    lhs[j - i + ell + r] += weight * dot(B[ell], [z[r] for z in C])
        assert all(v == 0 for v in lhs)
    return k


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    cases = [(5, 2, 1, 1), (8, 2, 3, 2), (10, 3, 4, 3)]
    print("Discrete Cauchy identities", sum(sample(*c) for c in cases))

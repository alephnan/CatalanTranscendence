"""Check (J3), (J4) and all four blocks of (J9) using rational discrete Cauchy transforms."""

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

    def divided_rows(index):
        """Coefficients in x = xi-1 of a row of Y(xi)^(-1) times U(z)/(z-xi)."""
        inverse, result = [], []
        previous = [F(0)] * (n + 1)
        for i in range(k):
            goal = [F(i == 0 and r == index) for r in range(4)]
            for j, vec in enumerate(inverse):
                goal = [v - dot(vec, [z[i - j][r] for z in Y])
                        for r, v in enumerate(goal)]
            inverse.append(solve([z[0] for z in Y], goal))
            # Multiply by (z-1)-x and compare the coefficient of x^i.
            numerator = [v + dot(inverse[-1], col) for v, col in zip(previous, zip(*C))]
            assert numerator[0] == 0  # Every negative Laurent power cancels.
            previous = numerator[1:] + [F(0)]
            result.append(previous)
        return result

    # Build E directly in unshifted powers from t^(C0-1) T_r(1/t), b=q=1.
    # This avoids using the Taylor change of basis to construct its own test.
    C0 = n + g + 2
    plain = [[1], [0, 1]]
    for _ in range(2, n):
        poly = [0] + [2 * v for v in plain[-1]]
        for i, v in enumerate(plain[-2]):
            poly[i] -= v
        plain.append(poly)
    E = [[(-1)**h * sum(v * comb(C0 - 1 - a, j)
                         for a, v in enumerate(plain[abs(i - g)]))
          for j in range(k)] for i in range(n)]

    def check_columns(target, polynomial):
        row = solve(A, target)
        # Ordinary columns, including the diagonal, as polynomials in z-1.
        assert [dot(row, [z[2][i] for z in basis]) for i in range(n + 1)] == polynomial
        # Endpoint columns before the right change in (J9).
        for j, column in enumerate(zip(*E)):
            expected = sum((-1)**(h + r) * comb(C0 - 1 - r, j - r) * polynomial[r]
                           for r in range(j + 1))
            assert dot(row, column) == expected

    # Upper blocks. The fourth inverse row in (10) gives the coefficients
    # of K(1+x,z). The independent moment solve uses [x^i](1+x)^j.
    for i, polynomial in enumerate(divided_rows(3)):
        check_columns([F(comb(j, i)) for j in range(n)], polynomial)

    # Lower blocks. In the (U,V,u,v) coordinates the second inverse row
    # gives B. Apply -T_D to (J4) to recover each original appended row.
    H = divided_rows(1)
    for i in range(1, k + 1):
        sign = (-1)**(h - i)
        a = [sign * (1 - w) * y * z**(g - 1 + i) / (z - 1)**i
             for z, y, w in zip(t, d, inner)]
        G, _ = trans(a, 0)
        polynomial = [-sign * sum(comb(g - 1 + i, i - r) * H[r - 1][j]
                                  for r in range(1, i + 1)) for j in range(n + 1)]
        check_columns(G, polynomial)
    return k


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    cases = [(5, 2, 1, 1), (8, 2, 3, 2), (10, 3, 4, 3), (12, 5, 7, 4)]
    print("Discrete Cauchy identities", sum(sample(*c) for c in cases))
    print("Per row type, polynomial coefficients", sum(k * (n + 1) for n, _, _, k in cases),
          "endpoint entries", sum(k * k for _, _, _, k in cases))

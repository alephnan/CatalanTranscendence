"""Small modular checks of the transfer, the two boundaries and (20)."""

from math import comb

from replay import require

P = 1_000_003


def inv(x):
    return pow(x, -1, P)


def transpose(a):
    return [list(col) for col in zip(*a)]


def mm(a, b):
    columns = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) % P for col in columns]
            for row in a]


def solve(a, b):
    """Solve a R = b, requiring a to have full rank."""
    n = len(a)
    rows = [u + v for u, v in zip(a, b)]
    for j in range(n):
        k = next(i for i in range(j, n) if rows[i][j])
        rows[k], rows[j] = rows[j], rows[k]
        q = inv(rows[j][j])
        rows[j] = [v * q % P for v in rows[j]]
        for i in range(n):
            if j != i and rows[i][j]:
                u = rows[i][j]
                rows[i] = [(x - u * y) % P for x, y in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def row_test(rows, cuts):
    """Require every test row to lie in the span of the explicit cuts."""
    pivots = {}
    for i, row in enumerate(cuts + rows):
        for j, pivot in pivots.items():
            if row[j]:
                t = row[j]
                row = [(u - t * v) % P for u, v in zip(row, pivot)]
        if any(row):
            require(i < len(cuts))
            j = next(j for j, v in enumerate(row) if v)
            q = inv(row[j])
            pivots[j] = [v * q % P for v in row]
    return len(pivots)


def check(N, weights):
    n, m, g = 58 * N, 53 * N, 5 * N
    b, h, d = 9 * N, 3 * N, 73 * N
    L = 70 * N
    H = [0]
    for i in range(1, 79 * N + 1):
        H.append((H[-1] + inv(i)) % P)

    def coeff(k):
        return (-1)**k * comb(h, k)

    def entry(i, j):
        require(L + i > b + h + j)
        val = 0
        for a in range(h + 1):
            for c in range(h + 1):
                x, y = L + i + a, b + j + c
                val += coeff(a) * coeff(c) * (H[x] - H[y]) * inv(x - y)
        return (-3 * val * inv(2)) % P

    C = [[entry(i, j) for j in range(n)] for i in range(g)]

    def moment(k):
        return comb(k, k // 2) * inv(2**k) % P if k % 2 == 0 else 0

    # Check (14) in all 5N by 58N high slots of D D2 - V D1,
    # and compare the two forms of the original pure-P slope (20).
    for j in range(n):
        f = [0] * (b + j) + [coeff(k) for k in range(h + 1)]
        V = [sum(f[k] * inv(k - i) for k in range(i + 1, len(f))) % P
             for i in range(len(f) - 1)]
        for i in range(g):
            k = d + i
            v = 0
            for a in range(h + 1):
                x = sum(t * H[k - a - u] * inv(k - a - u)
                        for u, t in enumerate(f) if t)
                y = sum(t * inv(k - a - u) for u, t in enumerate(V))
                v += (-1)**h * coeff(a) * (x - y)
            require((3 * v + 2 * C[i][j]) % P == 0)
            x = sum((-1)**a * comb(2 * h, a)
                    * moment(L + i + h - b - j - a)
                    for a in range(2 * h + 1))
            y = sum((-1)**a * comb(2 * h, a) * moment(i + n - j + a)
                    for a in range(2 * h + 1))
            require((x - y) % P == 0)

    def toeplitz(i, j):
        return N * inv(i - j) % P if (i - j) % 2 else 0

    # The boundary identities are homogeneous in the upper rows.
    # Use independent small numbers, without the Pell rate constraint.
    a, bb, c, dd = 2, 3, 5, 11
    U = [[(a * toeplitz(i, j) + bb * (i == j)) % P
          for j in range(n)] for i in range(m)]
    V = [[(c * toeplitz(i, j) + dd * (i == j)) % P
          for j in range(n)] for i in range(m)]
    B = V + C
    neg_A = U + [[0] * n for _ in range(g)]
    R = solve(B, neg_A)
    solve(U + C, B)

    def T(v):
        return [((i + b) * v[i] - (h * v[i - 1] if i else 0)
                 - ((i + b + h - 1) * v[i - 2] if i > 1 else 0)) % P
                for i in range(n)]

    for w in weights:
        require(0 <= w < g)
        # Kernel free variable v, u=Rv. Construct (8) as explicit rows.
        Y = [[(c * R[i][j] - a * (i == j)) % P for j in range(n)]
             for i in range(n)]
        cuts = Y[n - w:] + R[n - w:]
        cuts += mm([[toeplitz(i, j) for j in range(n)]
                    for i in range(-w, 0)], Y)
        cuts += mm([[entry(i, j) if j < n - w else 0 for j in range(n)]
                    for i in range(-w, 0)], R)
        cuts += mm([[sum(coeff(a0) * inv(b + k + j + a0 + 1)
                         for a0 in range(h + 1)) % P for j in range(n)]
                    for k in range(w)], R)
        # Row parameters are y then y0 as in (5).
        dual = [[int(i == j) for j in range(n)]
                for i in list(range(w)) + list(range(m, m + w))]
        dual += [[toeplitz(j, i) for j in range(m)] + [0] * g
                 for i in range(n, n + w)]
        dual += [[0] * m + [sum(coeff(a0) * inv(L + i + a0 - k + 1)
                                for a0 in range(h + 1)) % P
                            for i in range(g)] for k in range(1, w + 1)]
        dual += [[0] * (m + w) + [entry(i, j) for i in range(w, g)]
                 for j in range(n, n + w)]
        require(len(cuts) == len(dual) == 5 * w)
        left, right = [], []
        TC = transpose(R)
        TI = [[int(i == j) for j in range(n)] for i in range(n)]
        count = 0
        for l in range(w // 2 + 1):
            for i in range(w - 2 * l + 1):
                # Compute B O R + A O. Its rows test the free v,
                # and its columns test the row parameter vector.
                OR = [[0] * i + row[:n - i] for row in TC]
                O = [[0] * i + row[:n - i] for row in TI]
                BO = mm(B, transpose(OR))
                AO = mm(neg_A, transpose(O))
                S = [[(x - y) % P for x, y in zip(u, v)]
                     for u, v in zip(BO, AO)]
                left.extend(S)
                right.extend(transpose(S))
                count += 1
            TC, TI = [T(v) for v in TC], [T(v) for v in TI]
        require(count == (w + 2)**2 // 4)
        print("N", N, "weight", w, "operators", count,
              "cut ranks", row_test(left, cuts), row_test(right, dual))
    print("N", N, "transfer and slope slots", n * g)


if __name__ == "__main__":
    check(1, (1, 2, 4))
    check(2, (3,))

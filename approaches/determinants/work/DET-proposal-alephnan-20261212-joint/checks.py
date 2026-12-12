"""Finite tests of digits.md (9), (12) and the bounds in corank.md."""

from fractions import Fraction as F
from math import comb

from arithmetic import atoms


def moment_arrays(H, x):
    """The rational part at input x, in the monomial columns of digits.md (3)."""
    assert H >= 2
    m = [F(0) if i % 2 else F(2 << i, (i + 1) * comb(i, i // 2)) for i in range(H)]
    # The constant moment is 4x. Its homogeneous recurrence supplies the slope.
    a = [F(4 * x), F(2)]
    b = [F(4 * x), F(0)]
    for j in range(2, H):
        a.append(((j - 1) * a[j - 2] + m[j - 2] + m[j - 1]) / j)
        b.append(((j - 2) * b[j - 2] + F(2, j - 1)) / (j - 1))
    M = [b]
    Z = [[F(0)] + [sum(F(1, k) for k in range(1, j + 1)) / j for j in range(1, H)]]
    for i in range(1, H):
        M.append([a[i]] + [M[i - 1][j - 1] - m[i - 1] / j for j in range(1, H)])
        Z.append([Z[0][i]] + [Z[i - 1][j - 1] - F(1, i * j) for j in range(1, H)])

    return M, Z


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def scaled_residues(arr, p):
    return [[residue(p * p * x, p) for x in row] for row in arr]


def reductions(p, H):
    # Build rational arrays independently of the digit formulas.
    assert p <= H and 4 * H < p * p
    M, Z = moment_arrays(H, 0)

    E = [0] * p
    for r in range((p + 1) // 2):
        E[2 * r] = (-1) ** r * comb((p - 1) // 2, r)
    U, V = scaled_residues(M, p), scaled_residues(Z, p)
    central = 0
    for j in range(H):
        J, ell = divmod(j, p)
        for i in range(H):
            I = (i - ell) // p
            d = (ell - i - 1) % p
            reduced = M[I][J] if I >= 0 else M[0][J + 1]
            assert U[i][j] == E[d] * residue(reduced, p) % p
            assert V[i][j] == (residue(Z[i // p][J], p) if i % p == ell else 0)
            # For all smaller caps H' with H'-p <= j < p, terms l >= H'-p
            # vanish when i < H'. It suffices to test i < min(H, p+j).
            if j < p and i < p + j:
                principal = sum(
                    E[2 * p + l - 1 - i] * pow(j - l, -1, p) for l in range(i - p + 1)
                )
                assert residue(p * M[i][j], p) == -2 * principal % p
                assert residue(p * Z[i][j], p) == (pow(i - p - j, -1, p) if i >= p else 0)
                central += 1
    return U, V, central


def corank(rows, p):
    r = 0
    for j in range(len(rows)):
        k = next((i for i in range(r, len(rows)) if rows[i][j] % p), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        u = pow(rows[r][j], -1, p)
        for i in range(r + 1, len(rows)):
            v = rows[i][j] * u % p
            rows[i] = [(x - v * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
    return len(rows) - r


def filtered(p, U, V, n, b, q, g, h, kappa):
    # U and V contain p^2-scaled moments at the chosen integer input.
    L, A = n + b + q, b + q + 2 * g
    C, H = L + g, L + g + h
    assert 2 * g < n and p <= n and H <= len(U)

    assert 0 <= kappa <= min(g, h)
    hp, hd = h + kappa, h - kappa

    def combine(a, b, u, v):
        return [(u * x + v * y) % p for x, y in zip(a, b)]

    def append(i, order):
        return [0] * i + [(-1)**j * comb(order, j) % p for j in range(order + 1)]

    c = [comb(i, i // 2) * pow(2, -i, p) % p if i % 2 == 0 else 0 for i in range(L)]

    def pair(i):
        P = append(i, hp)
        D = [0] + [sum(a * b for a, b in zip(P, c[j::-1])) % p for j in range(L - 1)]
        for _ in range(hd):
            for j in range(1, L):
                D[j] = (D[j] + D[j - 1]) % p
        for _ in range(hd):
            D = combine(D + [0], [0] + D, 1, -1)
        return P, D

    pairs = [pair(i) for i in range(A, C - kappa)]
    pairs += [([], append(i, hd)) for i in range(L, C + kappa)]
    assert len(pairs) == n
    rows = []
    for P, D in pairs:
        raw = [0] * (L - b)
        for poly, arr, mul in ((P, U, 2), (D, V, -3)):
            for j, coeff in enumerate(poly):
                if coeff:
                    raw = combine(raw, arr[j][b:L], 1, mul * coeff)
        for _ in range(q):
            raw = combine(raw[:-1], raw[1:], 1, -1)
        rows.append(raw)

    m = (p - 1) // 2
    cuts = [v % p for v in (b, A + 1, L, H)]
    order = tuple(sorted(range(4), key=cuts.__getitem__))
    points = [0] + sorted(cuts) + [p]
    gaps = [v - u for u, v in zip(points, points[1:])]
    bounds = [q % p, p - (hp + m) % p, p - hd % p, p - m]
    plus = tuple(sorted(range(3), key=bounds.__getitem__))
    d = 5 + 2 * (H // p) - (A + 1) // p - 2 * (L // p)
    d += b // p + q // p - hd // p - (hp + m) // p
    values = [sum(w * x for w, x in zip(a, gaps + bounds)) for a in atoms(d, order, plus)]
    lower = max([0] + values)
    actual = corank(rows, p)
    assert lower <= actual
    return d, lower, actual


# p, n, b, q, g, h. Includes empty contact ranges, coincident cuts and full
# p-blocks in each of b, q, h. The numeric bounds in replay.py do not use it.
CASES = [
    (5, 5, 0, 0, 0, 0), (7, 7, 0, 0, 3, 1), (7, 7, 0, 1, 0, 4),
    (11, 13, 4, 7, 6, 0), (11, 12, 2, 8, 0, 8), (11, 11, 4, 11, 4, 0),
    (11, 11, 11, 2, 0, 5), (11, 13, 6, 0, 0, 11), (11, 11, 1, 4, 5, 3),
    (13, 16, 0, 14, 0, 9), (13, 17, 2, 4, 8, 11), (13, 13, 2, 17, 2, 5),
    (13, 19, 4, 1, 9, 6), (17, 28, 19, 3, 5, 15), (17, 27, 5, 17, 5, 15),
    (17, 22, 15, 16, 5, 9), (19, 24, 35, 17, 2, 12), (19, 28, 16, 14, 13, 19),
    (29, 96, 14, 5, 9, 6), (31, 96, 14, 5, 9, 6), (37, 96, 14, 5, 9, 6),
]


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    cells = central = 0
    dims = []
    positive = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        H = min(170, (p * p - 1) // 4)
        U, V, count = reductions(p, H)
        cells += H**2
        central += count
        for prime, *args in CASES:
            if prime == p:
                for kappa in range(min(args[-2:]) + 1):
                    dimension, _, _ = filtered(p, U, V, *args, kappa)
                    dims.append(dimension)
                    positive += kappa > 0
    assert len(dims) == len(CASES) + positive and set(range(2, 9)) <= set(dims)
    # The affine slope disappears modulo p after multiplication by p^2.
    # Evaluate it over Q first, at x = 1, before reducing and filtering.
    p, n, b, q, g, h, kappa = 11, 11, 1, 4, 5, 3, 1
    H = n + b + q + g + h
    M, Z = moment_arrays(H, 1)
    M0, _ = moment_arrays(H, 0)
    # In the first split row and first column, D is independent of x.
    # The slope 4[t^0]P(1/t)B_0(t)/sqrt(1-t^2) is nonzero before reduction.
    A = b + q + 2 * g
    hp = h + kappa
    slope = sum((-1)**(u + v) * comb(hp, u) * comb(q, v)
                * (M[A + u][b + v] - M0[A + u][b + v])
                for u in range(hp + 1) for v in range(q + 1))
    assert slope == F(1763555, 16384)
    _, lower, actual = filtered(p, scaled_residues(M, p), scaled_residues(Z, p),
                                n, b, q, g, h, kappa)
    assert lower == actual == 1
    print("Digit and central reductions", cells, central)
    print("Filtered corank tests", len(dims), "positive split", positive, "dimensions", sorted(set(dims)))
    print("Filtered corank at x=1 modulo", p, "bound", lower, "actual", actual)


if __name__ == "__main__":
    run()

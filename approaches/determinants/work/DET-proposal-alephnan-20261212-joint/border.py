"""Exact tests of the signs, change of basis and bordered minor identity."""

from fractions import Fraction as F
from itertools import combinations
from math import comb, lcm
from random import Random

from checks import moment_arrays


def det(mat):
    # Fraction-free elimination. Absolute determinants suffice here.
    mat = [row[:] for row in mat]
    prev = 1
    for j in range(len(mat) - 1):
        r = next((r for r in range(j, len(mat)) if mat[r][j]), None)
        if r is None:
            return 0
        mat[j], mat[r] = mat[r], mat[j]
        pivot = mat[j][j]
        for row in mat[j + 1:]:
            for i in range(j + 1, len(mat)):
                row[i], rem = divmod(row[i] * pivot - row[j] * mat[j][i], prev)
                assert not rem
        prev = pivot
    return abs(mat[-1][-1])


def moment_functionals(n, b, q, H, x):
    """Integer-scaled columns for the actual split pencil at x (digits.md, (3))."""
    M, Z = moment_arrays(H, x)
    weights = [(-1)**v * comb(q, v) for v in range(q + 1)]
    functionals = []
    for j in range(b, b + n):
        def apply_column(row):
            return sum(w * row[j + v] for v, w in enumerate(weights))

        P = [apply_column(row) for row in M]
        D = [-F(3, 2) * apply_column(row) for row in Z]
        col = P + D
        denom = lcm(*(v.denominator for v in col))
        functionals.append([int(denom * v) for v in col])
    return functionals


def sample(n, b, q, g, h, k, x=None):
    L, A = n + b + q, b + q + 2 * g
    C, H = L + g, L + g + h
    assert 0 < k <= min(h, g) and 2 * g < n
    zero = [0] * H

    def basis(i, j):
        return [0] * i + [(-1)**u * comb(j, u) for u in range(j + 1)] + [0] * (H - i - j - 1)

    # Base rows via reversed Chebyshev recurrences.
    B = basis(C - 1, h)
    T, U = [B, B[1:] + [0]], [zero, B]
    for seq in (T, U):
        for _ in range(2, n - g):
            seq.append([2 * a - b for a, b in zip(seq[-1][1:] + [0], seq[-2])])
    base = []
    for i in range(n):
        P = T[abs(i - g)]
        D = [x if i >= g else -x for x in U[abs(i - g)]]
        for X in (F(-3), F(2), F(4)):
            t = 2 / (X + 1 / X)
            d = (X - 1 / X) / 2
            val = sum((v + d * w) * t**j for j, (v, w) in enumerate(zip(P, D)))
            assert val == t**(C - 1) * (1 - t)**h * X**(i - g)
        base.append((P, D))
    for i in range(1, k + 1):
        base.append((zero, [(-1)**(h - i) * v for v in basis(L, h - i)]))

    def taylor(P, j):
        return sum(comb(i, j) * v for i, v in enumerate(P) if i >= j)

    # Solve the extension of D by successive vanishing Taylor coefficients.
    scale = 1 << H
    a = [comb(j, j // 2) << (H - j) if j % 2 == 0 else 0 for j in range(L)]
    split = []
    for i in range(A, C - k):
        P = basis(i, h + k)
        D = [0] + [sum(u * v for u, v in zip(P, a[j::-1])) for j in range(L - 1)]
        D += [0] * (H - L)
        for r in range(h - k):
            coeff = -taylor(D, r) * (-1)**r
            D = [x + coeff * y for x, y in zip(D, basis(L, r))]
        assert all(taylor(D, j) == 0 for j in range(h - k))
        split.append(([scale * v for v in P], D))
    split += [(zero, [scale * v for v in basis(i, h - k)]) for i in range(L, C + k)]
    assert len(split) == n

    if x is None:
        rng = Random(1000 * n + k)
        functionals = [[rng.randrange(-100, 101) for _ in range(2 * H)] for _ in range(n)]
    else:
        functionals = moment_functionals(n, b, q, H, x)

    def value(P, D):
        return [sum(v * u for v, u in zip(P + D, row)) for row in functionals]

    target = [value(P, D) for P, D in split]
    enlarged = [[scale * v for v in value(P, D)]
                + [taylor(P, h + j) for j in range(k)] for P, D in base]
    power = ((n - g - 1) * (n - g - 2) + g * (g + 1)) // 2
    count = 0
    for e in range(3):
        nonzero = 0
        for I in combinations(range(n - g - k), e):
            for J in combinations(range(n), e):
                trial = [row[:] for row in enlarged]
                for i, j in zip(I, J):
                    for r, (P, _) in enumerate(base):
                        trial[r][j] = scale * sum(
                            comb(h + k + v - 1, v) * P[A + i - v] for v in range(A + i + 1)
                        )
                minor = [[x for j, x in enumerate(row) if j not in J]
                         for i, row in enumerate(target) if i not in I]
                rhs = det(minor) << (power + e * H)
                assert det(trial) == rhs
                if x is None:
                    assert rhs > 0
                nonzero += rhs > 0
                count += 1
        assert nonzero  # Each deletion size tests a nonzero determinant.
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    cases = [(5, 0, 0, 2, 1, 1), (8, 1, 1, 2, 3, 2), (10, 2, 1, 3, 4, 3)]
    print("Border identities", sum(sample(*args) for args in cases))
    print("Actual moment border identities at x=1", sample(8, 1, 1, 2, 3, 2, x=1))

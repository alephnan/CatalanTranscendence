"""Direct residue-system tests of the first-digit bound at N = 128.

The input is the reduced identities from digits.md, (10). Solve the
coarse equations in each residue separately, retaining their *full*
solution spaces. The only remaining tests link the residues at 1 and -1.
Compare their nullities with the generic lower bounds from arithmetic.py.
"""

from functools import cache
from itertools import pairwise
from math import comb

from arithmetic import KAPPA, LARGE, atoms


def tables(p, size):
    """Coarse M^0 and Z^0 from the boundary and diagonal recurrences."""
    m = [2 * pow(2, i, p) * pow((i + 1) * comb(i, i // 2), -1, p) % p
         if i % 2 == 0 else 0 for i in range(size)]
    M = [[0] * size for _ in range(size)]
    Z = [[0] * size for _ in range(size)]
    M[1][0] = 2
    for j in range(2, size):
        M[0][j] = ((j - 2) * M[0][j - 2] + 2 * pow(j - 1, -1, p)) * pow(j - 1, -1, p) % p
        M[j][0] = ((j - 1) * M[j - 2][0] + m[j - 2] + m[j - 1]) * pow(j, -1, p) % p
    for i in range(1, size):
        Z[0][i] = Z[i][0] = sum(pow(k, -1, p) for k in range(1, i + 1)) * pow(i, -1, p) % p
        for j in range(1, size):
            M[i][j] = (M[i - 1][j - 1] - m[i - 1] * pow(j, -1, p)) % p
            Z[i][j] = (Z[i - 1][j - 1] - pow(i * j, -1, p)) % p
    return M, Z


def nullspace(matrix, width, p):
    """Yield a basis over F_p using reduced row echelon form."""
    rows = [[a % p for a in row] for row in matrix]
    pivots = []
    for j in range(width):
        k = len(pivots)
        src = next((r for r in range(k, len(rows)) if rows[r][j]), None)
        if src is None:
            continue
        pivots.append(j)
        rows[src], rows[k] = rows[k], rows[src]
        s = pow(rows[k][j], -1, p)
        rows[k] = [a * s % p for a in rows[k]]
        for r in range(len(rows)):
            if r != k and rows[r][j]:
                z = rows[r][j]
                rows[r] = [(a - z * b) % p for a, b in zip(rows[r], rows[k])]
    for j in range(width):
        if j not in pivots:
            v = [0] * width
            v[j] = 1
            for i, t in enumerate(pivots):
                v[t] = (-rows[i][j]) % p
            assert all(sum(x * y for x, y in zip(row, v)) % p == 0 for row in matrix)
            yield v


def rank(rows, p):
    """Store only the suffix starting at the pivot of each row."""
    pivots = {}
    for row in rows:
        pos = 0
        while row:
            k = next((k for k, a in enumerate(row) if a), None)
            if k is None:
                break
            row = row[k:]
            pos += k
            c = row[0]
            if pos not in pivots:
                s = pow(c, -1, p)
                pivots[pos] = [a * s % p for a in row]
                break
            row = [(a - c * b) % p for a, b in zip(row, pivots[pos])]
    return len(pivots)


def check(p):
    n, b, q, g, h, stride = LARGE
    assert stride == 128 and all(p % i for i in range(2, p) if i * i <= p)
    L, H, A = n + b + q, n + b + q + g + h, b + q + 2 * g
    assert p * p > 4 * H and 2 < p <= n
    s = (p - 1) // 2
    omega, rem_p = divmod(h + KAPPA + s, p)
    chi, rem_d = divmod(h - KAPPA, p)
    tau, rem_q = divmod(q, p)
    size = H // p + 4
    M, Z = tables(p, size)
    # Coefficients of sqrt(1-y^2).
    root = [1] + [0] * (size - 1)
    for j in range(2, size, 2):
        root[j] = root[j - 2] * (j - 3) * pow(j, -1, p) % p

    @cache
    def images(start, upper, contact_end, first, last):
        # Variables are Q_l, D_l on their actual supports, and a_l.
        Q, D = range(start, upper + 1), range(start, upper)
        eq = []
        for j in range(start, contact_end + 1):
            eq.append([int(i == j) for i in Q] + [-root[j-i] if i <= j else 0 for i in D] + [0])
        for j in range(omega):
            eq.append([comb(i, j) for i in Q] + [0] * (len(D) + 1))
        for j in range(chi):
            eq.append([0] * len(Q) + [comb(i, j) for i in D] + [0])

        def moment(i, j):
            return M[i - 1][j] if i else M[0][j + 1]

        for J in range(first, last + 1):
            weights = [(-1) ** r * comb(tau, r) for r in range(tau + 1)]
            left = [sum(w * moment(i, J + r) for r, w in enumerate(weights)) for i in Q]
            right = [sum(w * Z[i][J + r] for r, w in enumerate(weights)) for i in D]
            eq.append(left + [-3 * pow(2, -1, p) * x for x in right] + [-1])

        # Keep the four endpoint values for every basis vector, including
        # those mapping to zero. The first two Taylor coefficients below
        # differ from R_l(1), S_l(1) by fixed signs shared by all residues.
        out = []
        for v in nullspace(eq, len(Q) + len(D) + 1, p):
            qv, dv = v[:len(Q)], v[len(Q):-1]
            out.append((v[-1],
                        sum(c * comb(i, omega) for i, c in zip(Q, qv)) % p,
                        sum(c * comb(i, chi) for i, c in zip(D, dv)) % p,
                        sum((-1) ** i * c for i, c in zip(Q, qv)) % p))
        return out

    rows = []
    sizes = [p - rem_q, rem_p, rem_d, s]
    for ell in range(p):
        img = images((A + p - ell) // p, (H + p - 1 - ell) // p,
                     (L - 1 - ell) // p, (b + p - 1 - ell) // p,
                     (L - p * tau - 1 - ell) // p)
        # At -1 the sign (-1)^ell is needed, while (-1)^j is common
        # to one column. At both endpoints t^p is constant through order p-1.
        binoms = [1]
        for j in range(1, max(sizes)):
            binoms.append(binoms[-1] * (ell - j + 1) * pow(j, -1, p) % p)
        for vector in img:
            row = []
            for k, length in enumerate(sizes):
                mult = vector[k] * ((-1) ** ell if k == 3 else 1)
                row.extend(mult * c % p for c in binoms[:length])
            rows.append(row)
    direct = len(rows) - rank(rows, p)

    d = 5 + 2 * (H // p) - (A + 1) // p - 2 * (L // p) + b // p + tau - chi - omega
    cuts = [v % p for v in (b, A + 1, L, H)]
    order = tuple(sorted(range(4), key=cuts.__getitem__))
    bounds = [p - j for j in sizes]
    plus = tuple(sorted(range(3), key=bounds.__getitem__))
    gaps = [v - u for u, v in pairwise([0] + sorted(cuts) + [p])]
    lower = max(sum(i * j for i, j in zip(a, gaps + bounds)) for a in atoms(d, order, plus))
    assert direct >= lower
    return d, len(rows), sum(sizes), lower, direct


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    print("N=128, p, d, residual variables, tests, lower bound, direct nullity")
    for p in (211, 229, 241, 257, 263, 307, 337, 359):
        print(128, p, *check(p))


if __name__ == "__main__":
    run()

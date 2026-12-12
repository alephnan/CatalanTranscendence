"""Direct residue-system tests of the first-digit bound at N = 128.

The input is the reduced identities from digits.md, (10). Solve the
coarse equations in each residue separately, retaining their *full*
solution spaces. The only remaining tests link the residues at 1 and -1.
Compare their nullities with the generic lower bounds from arithmetic.py.
"""

from functools import cache
from itertools import pairwise
from math import comb

from arithmetic import KAPPA, LARGE, POLE_ORDER, atoms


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


def interpolants(bounds, equations, p):
    """Dimension of polynomial solutions to pointwise linear tests.

    Each equation is (x, a, b, c, d), evaluating this functional on four
    polynomials at x. Coordinate j must have degree less than bounds[j].
    Begin with the four coordinate vectors as a polynomial-module basis.
    Track their shifted degrees max_j(deg(v_j) - bounds[j]) and all
    future discrepancies. The shifted leading coefficient rows start
    independent. For each constraint, eliminate its nonzero discrepancies
    against a row of least shifted degree among the active rows, then
    multiply that pivot row by X-x. Exactly the new solution module is
    generated, since the coefficient on the pivot must vanish at x.
    Independence of leading rows persists under these operations. Thus
    any polynomial combination has degree the maximum of its individual
    shifted degrees, and the final strict bounds amount to degree < 0.
    """
    degrees = [-u for u in bounds]
    points = [row[0] for row in equations]
    values = [[row[i+1] for row in equations] for i in range(4)]
    for j, x in enumerate(points):
        active = [i for i, v in enumerate(values) if v[j]]
        if not active:
            continue
        index = min(active, key=degrees.__getitem__)
        pivot = values[index]
        inv = pow(pivot[j], -1, p)
        for i in active:
            if i != index:
                row = values[i]
                c = row[j]*inv % p
                for k in range(j+1, len(row)):
                    row[k] = (row[k] - c*pivot[k]) % p
        for k in range(j+1, len(pivot)):
            pivot[k] = pivot[k]*(points[k] - x) % p
        degrees[index] += 1
    return sum(max(0, -d) for d in degrees)


def check(p):
    n, b, q, g, h, stride = LARGE
    assert stride == 128 and all(p % i for i in range(2, p) if i * i <= p)
    L, H, A = n + b + q, n + b + q + g + h, b + q + 2 * g
    assert p * p > 4 * H and 2 * POLE_ORDER < p <= n
    s = (p - 1) // 2
    omega, rem_p = divmod(h + KAPPA + POLE_ORDER + s, p)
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
        return len(out), tuple(nullspace(out, 4, p))

    equations = []
    sizes = [p - rem_q, rem_p, rem_d, s - POLE_ORDER]
    bounds = [p - j for j in sizes]
    variables = kernel = 0
    for ell in range(p):
        dim, ann = images((A + p - ell) // p, (H + p - 1 - ell) // p,
                          (L - 1 - ell) // p, (b + p - 1 - ell) // p,
                          (L - p * tau - 1 - ell) // p)
        # The allowed outputs are three polynomial values at ell and
        # one polynomial value times (-1)^ell, by corank.md section 2.
        variables += dim
        kernel += dim - (4 - len(ann))
        for a, b1, c, d in ann:
            equations.append((ell, a, b1, c, d * (-1)**ell))
    direct = kernel + interpolants(bounds, equations, p)

    d = 5 + 2 * (H // p) - (A + 1) // p - 2 * (L // p) + b // p + tau - chi - omega
    cuts = [v % p for v in (b, A + 1, L, H)]
    order = tuple(sorted(range(4), key=cuts.__getitem__))
    plus = tuple(sorted(range(3), key=bounds.__getitem__))
    gaps = [v - u for u, v in pairwise([0] + sorted(cuts) + [p])]
    lower = max(sum(i * j for i, j in zip(a, gaps + bounds)) for a in atoms(d, order, plus))
    assert direct >= lower
    return d, variables, sum(sizes), lower, direct


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    print("N=128, p, d, residual variables, tests, lower bound, direct nullity")
    for p in (1171, 1181, 1361):
        print(128, p, *check(p))


if __name__ == "__main__":
    run()

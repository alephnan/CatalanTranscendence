"""Exact rate controls and small algebraic checks for the four-slot theorem."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, log
from random import Random


def log_bounds(x, n=56):
    r = Q(x - 1, x + 1)
    low = 2 * sum(r ** (2 * j + 1) / (2 * j + 1) for j in range(n))
    return low, low + 2 * r ** (2 * n + 1) / ((2 * n + 1) * (1 - r * r))


def rates():
    two, two_hi = log_bounds(2)
    three, three_hi = log_bounds(3)
    d = Q(86811680099425273, 3071425569111900) + Q(67, 2)
    e = two * Q(127, 4)
    delta = Q(1, 16)
    B, b = 418 - delta, Q("143.8")
    assert 8 * b > 836 + b + d and 7 * b < 836 + b + d
    assert 5 * b - B > Q("301.06") and 6 * b > B
    assert 2 * (d + e + delta) > Q("167.66")
    assert (two_hi - two) * 32 < Q(1, 10**40)
    print("N  exponent of 3  exponent of 2  d  e  transfer  L  secant  nonzero  real  decay  height")
    for N in (16385, 65538, 262147, 0):
        if N:
            k, s = N * d // three_hi, 127 * N // 4
            assert k == N * d // three
            dn, en = k * three / N, s * two / N
        else:
            dn, en, k, s = d, e, "-", "-"
        gap = 2 * delta + 2 * dn + en - b
        loss = 2 * B - dn - en - 5 * b
        secant = 15 * b - 5 * B - 2 * loss
        assert gap > 0 and loss < Q("33.104") and secant > Q("1.10")
        assert 9 * loss < 5 * b - B and 4 * loss < 143 < b
        for b0, saving in [(Q("119.42"), Q(0)), (Q("107.45"), dn + en)]:
            assert 7 * b0 - 2 * B + saving > Q(".046")
            assert 4 * b0 - B > 11
            for j in range(2, 5):
                assert (8 - j) * b0 > (2 - Q(j, 4)) * B
        nonzero = 7 * Q("107.45") - 2 * B + dn + en
        b2 = Q("128.26")
        real = 7 * b2 - 836 - dn
        assert real > Q(".055") and 3 * b2 > 418 - dn
        decay, height = 2 * delta + 2 * dn + en - b2, B + b2 - 2 * dn - en
        assert decay > Q("17.4") and height < Q("400.67")
        print(N or "limit", k, s, *(f"{float(t):.9f}" for t in
              (dn, en, gap, loss, secant, nonzero, real, decay, height)))


def det(rows):
    """Fraction-free determinant by pivoting and exact division."""
    a = [list(row) for row in rows]
    old, sign = 1, 1
    for j in range(len(a) - 1):
        if not a[j][j]:
            i = next((i for i in range(j + 1, len(a)) if a[i][j]), None)
            if i is None:
                return 0
            a[j], a[i] = a[i], a[j]
            sign = -sign
        for i in range(j + 1, len(a)):
            for k in range(j + 1, len(a)):
                v = a[j][j] * a[i][k] - a[i][j] * a[j][k]
                assert v % old == 0
                a[i][k] = v // old
        old = a[j][j]
    return sign * a[-1][-1]


def slots():
    """Check (19) with square-root approximants, theta=1/2 and three scales."""
    def inner(a, b):
        return sum(x*y for x, y in zip(a, b))

    def size(a):
        return sum(abs(i) for i in a)

    def reduce_pair(a, b):
        while True:
            if inner(a, a) > inner(b, b):
                a, b = b, a
            m = round(Q(inner(a, b), inner(a, a)))
            if m == 0:
                return sorted([a, b], key=size)
            b = tuple(y - m*x for x, y in zip(a, b))

    two_hi = log_bounds(2)[1]
    three_hi = log_bounds(3)[1]
    d = Q(86811680099425273, 3071425569111900) + Q(67, 2)
    print("Square-root example: N  log(k)/N  log(k+1)/N  log(norm P)/N")
    for N in (2, 5, 9):
        D, s = 3 ** (d*N // three_hi), 127*N // 4
        goal = 2 ** (Q(6689*N, 32) // two_hi)
        cap = 2 ** (Q(6687*N, 32) // two_hi)
        p, q = 1, 0
        while q < goal:
            pp, qq = p, q
            p, q = p + 2*q, p + q
        assert q < 3*goal and abs(q*pp - p*qq) == 1
        assert abs(p*p - 2*q*q) == abs(pp*pp - 2*qq*qq) == 1
        # Apply the adjugate of J to (2D,D) and (0,2^s).
        w1, w2 = reduce_pair((D*(2*pp-qq), D*(q-2*p)), (-qq << s, q << s))
        assert abs(det([w1, w2])) == D << (s+1)
        R, S = cap // size(w1), cap // size(w2)
        k = isqrt(R*S) // 4
        c = min(k, S)
        f = (k+c-1) // c
        assert k*f <= R and f*c >= k and k > 2 ** (int(Q(160*N)/two_hi))
        cols = []
        for i, j in ((1, 0), (k, 0), (k*f, 1), (0, c)):
            a, b = (i*x+j*y for x, y in zip(w1, w2))
            assert abs(a)+abs(b) <= 2*cap
            u, v = q*a + qq*b, p*a + pp*b
            assert u % D == 0 and (2*v-u) % (2 << s) == 0
            assert max(abs(u), abs(v)) <= 4*q*cap
            # |p - sqrt(2) q| and its predecessor are at most 2/q.
            assert (pp+qq)*2 >= q
            cols.append((u, v))
        assert all(k*i == j for i, j in zip(cols[0], cols[1]))
        assert det([cols[0], cols[2]]) != 0
        # Pull the norm form back by z -> (z1, z3 - f*z2).
        u1, v1 = cols[0]
        u2, v2 = cols[2][0] - f*cols[1][0], cols[2][1] - f*cols[1][1]
        A, B, C = v2*v2 - 2*u2*u2, 4*u1*u2 - 2*v1*v2, v1*v1 - 2*u1*u1

        def P(z):
            a, b = z[0], z[2] - f*z[1]
            return A*a*a + B*a*b + C*b*b

        norm = abs(A) + (f+1)*abs(B) + (f+1)**2*abs(C)
        U, V = zip(*cols)
        assert norm < 2 ** (Q("107.45")*N // two_hi)
        assert P(U) == det([cols[0], cols[2]])**2 > 0 and P(V) == -2*P(U)
        assert P([u+v for u, v in cols]) == P(U) + P(V)
        assert P(V) % (D*D) == 0
        print(N, *(f"{log(z)/N:.9f}" for z in (k, k+1, norm)))


def quad(z):
    a, b, c, d = z
    return a * c - b * b, a * d - b * c, b * d - c * c


def local_secants():
    """Valuation form of (10)'s local inequality, including nearby parameters."""
    def adjugate(T):
        return [[(-1)**(i+j)*det([[T[k][m] for m in range(4) if m != i]
                                 for k in range(4) if k != j])
                 for j in range(4)] for i in range(4)]

    def minors(matrix):
        cols = list(zip(*matrix))
        rows = [quad(v) for v in cols]
        for i, j in combinations(range(4), 2):
            q = quad([x+y for x, y in zip(cols[i], cols[j])])
            rows.append([a-b-c for a, b, c in zip(q, rows[i], rows[j])])
        return gcd(*(det(x) for x in combinations(rows, 3)))

    def image(T, a):
        return [sum(u*a**i for i, u in enumerate(row)) for row in T]

    rng = Random(170)
    for p in (3, 5, 7, 11, 13):
        def val(x):
            assert x
            k = 0
            while x % p == 0:
                x //= p
                k += 1
            return k

        count = 0
        while count < 250:
            scales = [p**rng.randrange(6) for _ in range(4)]
            T = [[rng.randrange(-15, 16)*d for d in scales] for _ in range(4)]
            if not det(T):
                continue
            a = rng.randrange(-30, 31)
            c = a + p**rng.randrange(12)
            A, D = image(T, a), image(T, c)
            w = gcd(*(A[i]*D[j]-A[j]*D[i] for i, j in combinations(range(4), 2)))
            r = 3*val(w) - 3*val(a-c) - 2*val(gcd(*A)) - 2*val(gcd(*D))
            assert r + 22*val(det(T)) >= 5*val(minors(adjugate(T)))
            count += 1
    print("1250 local secants at the odd primes 3, 5, 7, 11, 13")


def symmetric_area():
    def gram(columns, weights):
        return det([[sum(a*b*w for a, b, w in zip(x, y, weights))
                     for x in columns] for y in columns])

    pairs = [(i, j) for i in range(4) for j in range(i, 4)]
    weights = [1 if i == j else 2 for i, j in pairs]
    for r, s in product(range(-6, 7), repeat=2):
        a, c = (1, 0, -r, s), (0, 1, s*s, r-s)
        cols = [[a[i]*a[j] for i, j in pairs],
                [a[i]*c[j]+c[i]*a[j] for i, j in pairs],
                [c[i]*c[j] for i, j in pairs]]
        assert gram(cols, weights) == 2 * gram([a, c], [1]*4)**3
    print("169 symmetric-square area checks for (14)")


def discriminant():
    for a, b, c in product(range(5), repeat=3):
        h = [[0, 0, a, b], [0, -2*a, -b, c],
             [a, -b, -2*c, 0], [b, c, 0, 0]]
        assert det(h) == (b*b - a*c)**2
    for z in product(range(3), repeat=4):
        a, b, c, d = z
        x, y, w = quad(z)
        for t in range(7):
            u = (a, b+t*a, c+2*t*b+t*t*a,
                 d+3*t*c+3*t*t*b+t**3*a)
            assert quad(u) == (x, y+2*t*x, w+t*y+t*t*x)
            assert quad(u[::-1]) == quad(u)[::-1]
    print("Twisted cubic discriminant and shear verified on interpolation grids")


def eliminated(t, e):
    # In the plane z1=tZ, use the quadrics X(X-tZ), Y(Y-Z), tXZ-2YZ.
    # The first two have quotient basis 1, X, Y, XY.
    mon = lambda d: [(i, j, d-i-j) for i in range(d+1)
                     for j in range(d+1-i)]
    m2, m4 = mon(2), mon(4)
    g1 = {(2, 0, 0): 1, (1, 0, 1): -t}
    g2 = {(0, 2, 0): 1, (0, 1, 1): -1}
    g3 = {(1, 0, 1): t, (0, 1, 1): -2, (0, 0, 2): e}
    rows = []
    for g, cols in ((g1, m2), (g2, [m for m in m2 if m[0] != 2]),
                    (g3, [m for m in m2 if max(m[:2]) <= 1])):
        for m in cols:
            rows.append([g.get(tuple(x-y for x, y in zip(u, m)), 0)
                         for u in m4])
    assert len(rows) == 15 and all(len(r) == 15 for r in rows)
    return det(rows)


def elimination():
    sign = eliminated(1, 3) // 24
    assert sign in (-1, 1)
    for t, e in product(range(11), range(5)):
        assert eliminated(t, e) == sign * e * (e-2) * (e+t*t) * (e+t*t-2)
    print("15-row eliminant checked with a line and an extra zero at t^2=2")


if __name__ == "__main__":
    rates()
    slots()
    symmetric_area()
    discriminant()
    local_secants()
    elimination()

"""Exact checks of the inverse jumps and Cauchy extraction in jets.md.

The finite fields test identities of rows, without evaluating the
continuous moment matrix. Indices match the design of the manuscript.
"""
from fractions import Fraction as Q

P = 1_000_003


def plus(*rows):
    return tuple(sum(xs) % P for xs in zip(*rows))


def scale(t, row):
    return tuple(t*x % P for x in row)


def combine(d, z, g, rows):
    return plus(scale(d*pow(z, g, P), rows[0]),
                scale(-d*pow(z, -g, P), rows[1]))


def check_jumps(k, x0, alpha, beta):
    # Formal evaluation of d=(Z-1/Z)/2 at a unit Z.
    b, q, g, h, C = (k*j for j in (1118, 405, 676, 490, 9623))
    assert C == k*7424 + b + q + g
    zinv = pow(x0, -1, P)
    d, z = ((x0+t*zinv)*pow(2, -1, P) % P for t in (-1, 1))
    assert d and z and z != 1
    W = pow(z, b, P)*pow(1-z, q, P) % P
    lam = pow(1-pow(z, -1, P), h, P)*pow(z, -C, P)*pow(d, -1, P) % P
    assert d*lam % P == pow(z-1, h, P)*pow(z, -C-h, P) % P
    # Take independent basis vectors for the four lower inverse rows.
    rows = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    a, b0, c, e = rows
    B0 = combine(d, x0, g, rows)

    # Right face. The formal factor 2*pi*i can be any scalar.
    u, v = (-alpha*pow(4, -1, P) % P, -alpha*beta*pow(4, -1, P) % P)
    t = 31 + k
    dx = t*lam*u*pow(x0, -g, P) % P
    dy = t*lam*v*pow(x0, g, P) % P
    right = (plus(a, scale(-dx, c)), plus(b0, scale(-dy, c)), c, e)
    assert plus(right[0], scale(dx, right[2])) == a
    assert plus(right[1], scale(dy, right[2])) == b0
    assert combine(d, x0, g, right) == plus(B0, scale(-t*d*lam*(u-v), c))

    # Left face. Apply P_12(I+W E_34) to the proposed upper inverse.
    left = (b0, a, plus(c, scale(-W, e)), e)
    assert (left[1], left[0], plus(left[2], scale(W, left[3])), left[3]) == rows
    assert combine(-d, zinv, g, left) == B0
    log_minus = 57*k+x0
    assert plus(left[2], scale((log_minus+1)*W, left[3])) == plus(c, scale(log_minus*W, e))


def evaluate(row, x):
    t = 0
    for a in reversed(row):
        t = (x*t+a) % P
    return t


def check_extraction(k):
    n, m = 7424*k, 74*k
    gamma = Q(3, 50)*n
    assert gamma-m == Q(9286, 25)*k > 0
    # Deformed contours in (J8), worst derivative order j=m.
    assert gamma > 2*m and 2**(m+1) <= 4**m
    assert Q(2*m, 2*m-1)**(m+1) <= 4
    # Rank-two polynomial model B=(-p,q), U=(q,p)^t, hence BU=0.
    # Repeatedly multiply the Laurent terms by w^{-1} as in (J4).
    p = [pow(t+3, 13, P) for t in range(2*m)]
    q = [pow(7, t*t+1, P) for t in range(2*m)]
    rows = []
    prev = [0]*len(p)
    for a, b in zip(p, q):
        numerator = [(v-a*y+b*x) % P for v, x, y in zip(prev, p, q)]
        assert numerator[0] == 0
        prev = numerator[1:]+[0]
        rows.append(prev)
    # The bivariate divided difference is symmetric. Compare it to
    # independent evaluations in both variables, also beyond the m-block.
    assert not any(rows[-1])
    assert all(rows[i][j] == rows[j][i] for i in range(m) for j in range(m))
    for x, y in ((2, 5), (0, 8), (31, 17)):
        left = (y-x)*evaluate([evaluate(row, y) for row in rows], x)
        right = evaluate(q, x)*evaluate(p, y)-evaluate(p, x)*evaluate(q, y)
        assert (left-right) % P == 0
    return m, gamma-m, m*m


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    for k in (1, 2, 4, 8):
        for v in (2, 3, 7, 19, 101):
            for alpha, beta in ((1, 0), (3, 8), (5, 1), (19, 2)):
                check_jumps(k, v, alpha, beta)
        m, gap, count = check_extraction(k)
        print("kappa", m, "slit exponent left", gap,
              "jet indices", count, "jump tests", 20)

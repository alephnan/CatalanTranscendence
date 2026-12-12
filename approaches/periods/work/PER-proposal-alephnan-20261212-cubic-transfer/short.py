"""Exact small lattices. The inequalities use witnesses, with no LLL guarantee needed."""

from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod

from arithmetic import mul, plus, sign


def dot(v, w):
    assert len(v) == len(w)
    return sum(x*y for x, y in zip(v, w))


def lin(a, v, b, w):
    return tuple(a*x+b*y for x, y in zip(v, w))


def bezout(a, b):
    x, y, u, v = 1, 0, 0, 1
    while b:
        q = a//b
        a, b = b, a-q*b
        x, y, u, v = u, v, x-q*u, y-q*v
    if a < 0:
        return -a, -x, -y
    return a, x, y


def impose(basis, coefficients, kernel=False):
    d = lcm(*(c.denominator for c in coefficients))
    row = tuple(int(d*c) for c in coefficients)
    B = list(basis)
    for j in range(1, len(B)):
        a, b = dot(row, B[0]), dot(row, B[j])
        if b:
            g, x, y = bezout(a, b)
            B[0], B[j] = lin(x, B[0], y, B[j]), lin(-b//g, B[0], a//g, B[j])
    if kernel:
        assert dot(row, B[0])
        return B[1:]
    factor = d//gcd(d, dot(row, B[0]))
    B[0] = tuple(factor*x for x in B[0])
    return B


def orthogonal(B):
    vectors, M, D = [], [], []
    for row in B:
        w, m = row, []
        for u, norm in zip(vectors, D):
            c = Q(dot(w, u), norm)
            w = lin(1, w, -c, u)
            m.append(c)
        M.append(m)
        D.append(dot(w, w))
        vectors.append(w)
    return M, D


def reduce_basis(basis):
    """Rational Gram-Schmidt updates, with a direct check on return."""
    B = list(basis)
    M, D = orthogonal(B)
    k = 1
    while k < len(B):
        for j in range(k-1, -1, -1):
            q = round(M[k][j])
            if q:
                B[k] = lin(1, B[k], -q, B[j])
                for i in range(j):
                    M[k][i] -= q*M[j][i]
                M[k][j] -= q
        m = M[k][k-1]
        if D[k] >= (Q(3, 4)-m*m)*D[k-1]:
            k += 1
            continue
        norm = D[k]+m*m*D[k-1]
        new = m*D[k-1]/norm
        D[k-1], D[k] = norm, D[k]*D[k-1]/norm
        B[k-1], B[k] = B[k], B[k-1]
        M[k][k-1] = new
        for j in range(k-1):
            M[k][j], M[k-1][j] = M[k-1][j], M[k][j]
        for i in range(k+1, len(B)):
            old = M[i][k]
            M[i][k] = M[i][k-1]-m*old
            M[i][k-1] = old+new*M[i][k]
        k = max(1, k-1)
    assert (M, D) == orthogonal(B)
    return B


def coefficients(pair):
    (a, b), (c, d) = pair
    return (c, 2*d, a, 2*b), (d, c, b, a)


def lattice(A, B, r, multiplier):
    t, y = coefficients(A)
    k, h = coefficients(B)
    d = lin(2, y, -r, t)
    rows = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    if multiplier is None:
        rows = impose(rows, d, kernel=True)
    rows = reduce_basis(impose(impose(rows, t), k))
    volume = prod(orthogonal(rows)[1])
    if multiplier is not None:
        lifted = []
        for v in rows:
            extra = multiplier*dot(d, v)
            assert extra.denominator == 1
            lifted.append(v+(int(extra),))
        rows = reduce_basis(lifted)
        volume *= 1+multiplier**2*dot(d, d)
        assert prod(orthogonal(rows)[1]) == volume
    for v in rows:
        assert all(dot(f, v[:4]).denominator == 1 for f in (t, k))
        if multiplier is None:
            assert dot(d, v) == 0
        else:
            assert dot(d, v[:4])*multiplier == v[4]
    return (t, k, d, y, h), rows, volume


def positive(row):
    a, b, c, d, defect = row
    if defect > 0 or not (a or b or c or d):
        return False
    for z in ((0, 0), (3, -2)):
        p = plus(mul((a, b), z), (c, d))
        q = plus(mul((a, -b), z), (c, -d))
        if min(sign(p), sign(plus(mul((3, 2), p), q))) < 0:
            return False
    return True


def sign_witness(B):
    for radius in (1, 2, 4):
        choices = []
        for v in product(range(-radius, radius+1), repeat=4):
            w = tuple(dot(v, col) for col in zip(*B))
            if positive(w):
                choices.append(w)
        if choices:
            return min(choices, key=lambda row: dot(row, row))
    raise ValueError("No sign witness among the tested combinations")

"""Exact jump, descent, chart and primitive control checks for proof.md."""
from fractions import Fraction as Q
from math import comb
import controls


def product(a, b):
    columns = list(zip(*b))
    return [[sum(x*y for x, y in zip(r, c)) for c in columns] for r in a]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def add(a, b, factor=1):
    return [[x+factor*y for x, y in zip(r, s)] for r, s in zip(a, b)]


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(Q, row))
        for j, pivot in pivots.items():
            if row[j]:
                row = [x-row[j]*y for x, y in zip(row, pivot)]
        j = next((i for i, x in enumerate(row) if x), None)
        if j is not None:
            pivots[j] = [x/row[j] for x in row]
    return len(pivots)


def gaussian(n, entries, unit=True):
    # Realify a complex matrix by replacing each entry a+ib by [[a,-b],[b,a]].
    out = identity(2*n) if unit else [[0]*(2*n) for _ in range(2*n)]
    for i, j, a, b in entries:
        out[2*i][2*j] += a
        out[2*i][2*j+1] -= b
        out[2*i+1][2*j] += b
        out[2*i+1][2*j+1] += a
    return out


def peripheral(n):
    """Use the actual four crossings and positive peripheral loops of (13)."""
    p, D, u, v, R = range(5)
    I = identity(2*n)
    J = [(p, p, -2, 0)]
    jumps = (J, J+[(v, u, 0, -2)], [(u, p, 0, 2)],
             [(u, p, 0, -2), (u, D, 0, 3)])
    forward = [gaussian(n, rows) for rows in jumps]
    inverse = [gaussian(n, [(i, j, a, -b) for i, j, a, b in rows]) for rows in jumps]
    signs = [(u, u, -2, 0)]+([(R, R, -2, 0)] if n == 5 else [])
    anti = gaussian(n, signs)
    for a, b in zip(forward, inverse):
        assert product(a, b) == I
        assert product(a, anti) == product(anti, b)  # conjugated entries
    b0, bi, b1, bm = [product(inverse[i], forward[j])
                      for i, j in ((1, 0), (2, 3), (3, 1), (0, 2))]
    z, w, a, b = (add(product(B, B), I, -1) for B in (b0, bi, b1, bm))
    zero = gaussian(n, [], False)
    assert b == zero
    assert z == gaussian(n, [(v, u, 0, 4)], False)
    assert w == gaussian(n, [(u, p, 0, -8), (u, D, 0, 6)], False)
    assert a == gaussian(n, [(u, D, 0, -6), (v, u, 0, -4),
                             (v, p, -4, 0), (v, D, -6, 0)], False)
    a2 = product(a, a)
    assert a2 == gaussian(n, [(v, D, -24, 0)], False)
    assert product(a2, a) == zero
    # Vary both access paths by changes of flat components.
    pairs = list(zip(forward, inverse))
    for k, (f, g) in enumerate(pairs, 1):
        zm = product(product(f, z), g)
        an = add(add(zero, a, k), a2, k*(k-1)//2)
        y = product(product(f, an), g)
        assert product(y, y) == add(zero, a2, k*k)
        for r, s in pairs:
            wn = product(product(r, w), s)
            assert product(zm, wn) == product(z, wn) != zero
            assert product(wn, zm) == product(zm, z) == product(wn, w) == zero
    print('Rank', n, 'peripheral and conjugation checks passed')


def jump(n):
    p, D, u, v, R = range(5)
    I = identity(2*n)
    J = [(p, p, -2, 0)]
    left = gaussian(n, J)
    L1 = product(left, gaussian(n, J+[(v, u, 0, -2)]))
    L2inv = product(gaussian(n, [(u, p, 0, -2)]), left)
    L3 = product(left, gaussian(n, [(u, p, 0, -2), (u, D, 0, 3)]))
    A = product(L2inv, L3)
    B = product(L3, L3)
    assert B == gaussian(n, [(u, D, 0, 6)])
    assert A == gaussian(n, [(u, p, 0, -4), (u, D, 0, 3)])
    V = product(product(A, A), gaussian(n, [(u, D, 0, -6)]))
    assert V == gaussian(n, [(u, p, 0, -8)])
    assert L1 == gaussian(n, [(v, u, 0, -2)])
    word = product(product(product(L1, V), gaussian(n, [(v, u, 0, 2)])),
                   gaussian(n, [(u, p, 0, 8)]))
    assert word == gaussian(n, [(v, p, -16, 0)])

    # Simultaneous centralizer by n^2 unknown entries over Q.
    equations = []
    for i, j in ((v, u), (u, D), (u, p)):
        for k in range(n):
            for l in range(n):
                row = [0]*(n*n)
                if j == l:
                    row[k*n+i] += 1
                if k == i:
                    row[j*n+l] -= 1
                equations.append(row)
    assert n*n-rank(equations) == (3 if n == 4 else 7)

    def zero(t):
        rows = I[2*u:2*u+2]+gaussian(n, [(v, p, 0, t)])[2*v:2*v+2]
        if n == 5:
            rows += gaussian(n, [(R, p, 0, -1)])[2*R:2*R+2]
        return rows

    def infinity(s):
        t = [(p, D, -1, 0)]
        if n == 5:
            t += [(v, R, s, 0), (p, R, 2, 0)]
        a = gaussian(n, t)
        return a[:2]+a[2*v:2*v+2]

    def same(a, b):
        return rank(a+b) == rank(a) == rank(b)

    translate = gaussian(n, [(v, p, 0, 3)])
    assert same(product(zero(2), translate), zero(5))
    assert not same(product(infinity(0), translate), infinity(0))
    if n == 4:
        # A separate path at 0 adds an imaginary offset to the moment input.
        assert same(product(zero(0), word), gaussian(n, [(v, p, -16, 0)])[4:8])
        assert not same(product(infinity(0), word), infinity(0))
    if n == 5:
        shift = gaussian(n, [(v, R, 3, 0)])
        assert same(product(zero(2), shift), zero(5))
        assert same(product(infinity(7), shift), infinity(10))
        negate = gaussian(n, [(R, R, -2, 0)])
        assert not same(product(zero(2), negate), zero(2))
        # Restrict the word to p,u,v,R, then quotient out R.
        keep = [2*x for x in (p, u, v)]
        assert [[word[i][j] for j in keep] for i in keep] == shear(-16)
        keep = [2*x for x in (p, D, u, R)]
        assert [[word[i][j] for j in keep] for i in keep] == identity(4)
    print('Rank', n, 'jump word, centralizer, flag checks passed')


def shear(t):
    return [[1, 0, 0], [0, 1, 0], [t, 0, 1]]


def tensor(t, twist):
    # Two tensor squares of the three-dimensional subquotient.
    H = shear(t)
    B = [[a*b for a in r for b in s] for r in H for s in H]
    return [r+[0]*9 for r in B]+[[0]*9+[twist*x for x in r] for r in B]


def descent():
    # Test polynomial extraction on a matrix with eigenvalues 1,-1.
    M = tensor(-48, -1)
    I = identity(18)
    D = add(product(M, M), I, -1)
    U = add(add(I, D, Q(1, 2)), product(D, D), Q(-1, 8))
    assert U == tensor(-48, 1)
    N = add(U, I, -1)
    N2 = product(N, N)
    assert product(N, N2) == [[0]*18 for _ in range(18)]
    for t in (-2, 0, 13):
        k = Q(t, -48)
        assert add(add(I, N, k), N2, k*(k-1)/2) == tensor(t, 1)
    print('Tensor square and semisimple extraction passed')


def chart(b, L, H, G, E):
    # Formal substitutions for G and E=pi^2/4. Work in units pi u, pi^2 v.
    c = controls.c
    m, A0, Z0 = controls.arrays(H)

    def A(i, j):
        return A0(i, j)+4*G*c(i-j)+E*c(j-i-1)

    def Z(i, j):
        return Z0(i, j)+Q(2*E, 3)*int(i == j)

    count = 0
    for first in (True, False):
        for i in range(H):
            def M(k, j):
                return A(k, j) if first else Q(-3, 2)*Z(k, j)

            def U(l):
                if l >= i:
                    return Q(0)
                return -m[i-l-1] if first else Q(3, 2*(i-l))

            for j in range(b, L):
                w = c(i-j) if first else Q(0)
                for high, low in ((0, 0), (1, 0), (-3, 4), (2, 7)):
                    # high=i*pi^2*tau and low=pi^2*sigma.
                    # Solve the high V coefficients at z=0 by (6).
                    V = -(M(i-j, 0) if i >= j else 0)+high*w
                    coeff = V - sum(U(l)/(j-l) for l in range(j))
                    if i < j:
                        coeff -= M(0, j-i)
                    assert coeff+low*w == -M(i, j)+(high+low)*w
                    count += 1
    return count


def differences():
    # Solve the first q equations with the rational functions in proof §3.
    count = 0
    for size in range(2, 13):
        for q in range(1, size):
            for row in identity(size):
                adjusted = list(row)
                for j in range(q):
                    coeff = -adjusted[j]
                    for i in range(j, size):
                        adjusted[i] += coeff*comb(i-j+q-1, q-1)
                assert not any(adjusted[:q])
                for j in range(size-q):
                    d = [(-1)**k*comb(q, k) for k in range(q+1)]
                    left = sum(x*adjusted[q+j-k] for k, x in enumerate(d))
                    right = sum(x*row[j+k] for k, x in enumerate(d))
                    assert left == (-1)**q*right
                    count += 1
    print('Column differences checked', count)


def main():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    for n in (4, 5):
        jump(n)
        peripheral(n)
    descent()
    count = sum(chart(*shape, G, E)
                for shape in ((1, 2, 3), (1, 7, 8), (3, 5, 11), (3, 21, 24))
                for G, E in ((0, 0), (1, 0), (0, 1)))
    print('Chart coefficients checked', count)
    differences()
    print('n degree D Lambda eta sigma eta-sigma')
    controls.check()


if __name__ == '__main__':
    main()

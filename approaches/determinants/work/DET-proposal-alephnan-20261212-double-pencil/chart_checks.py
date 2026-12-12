"""Finite checks of (M4), elimination, borders and a nonzero shear modulo p.

Use formal symbols G, E for G, pi^2/4 in the local expansions. Their
cancellation is algebraic. Clear the component normalizations pi, pi^2
by using U' = pi U and V' = pi^2 V.
"""
from fractions import Fraction as Q
from math import prod, comb

from arithmetic_checks import arrays
from finite import matrix, central


def det(rows, p):
    a = [list(r) for r in rows]
    n = len(a)
    assert all(len(r) == n for r in a)
    d = 1
    for j, r in enumerate(a):
        i = next((i for i in range(j, n) if a[i][j]), None)
        if i is None:
            return 0
        if i != j:
            d = -d
            a[j], a[i] = a[i], a[j]
        r = a[j]
        d = d * r[j] % p
        inv = pow(r[j], -1, p)
        for i in range(j + 1, n):
            if a[i][j]:
                c = a[i][j] * inv % p
                a[i][j+1:] = [(u-c*v) % p for u, v in zip(a[i][j+1:], r[j+1:])]
    return d


def check(shape, sign, e, p, G, E, omega):
    n, b, g, h, k = shape
    A, H, L = b+g, n+b+g+h, b+n
    size = H+e
    hp, hd = h+k, h-k
    alpha = tuple(3+2*j for j in range(e))
    beta = tuple(pow(a, -1, p) for a in alpha)
    xi = tuple(13+7*j for j in range(e))
    kappa = Q(4*sign, 3)

    def red(x):
        return x.numerator * pow(x.denominator, -1, p) % p

    M, Z = arrays(H+1)

    def physical(i, j):
        return M[i][j]+4*G*central(i-j)+E*central(j-i-1)

    def second(i, j):
        return Q(-3, 2)*Z[i][j] - E*int(i == j)

    # Coefficient lists in z at z=0 for the three nontrivial frames.
    one = [1]
    m = [Q(2 << i, (i+1)*comb(i, i//2)) if not i % 2 else 0 for i in range(H)]
    f = [0] + m
    jstar = [0]+[Q(-3, 2*i) for i in range(1, H+1)]
    t0 = [central(i) for i in range(H+1)]
    u = {0: f, 1: jstar, 2: one}
    # (S-T phi) and (J-T psi_*) reduce to the physical moments
    # with j=0 by the divided difference of s/(1-xs).
    vreg = {0: [physical(i, 0) for i in range(H+1)],
            1: [second(i, 0) for i in range(H+1)], 3: one}
    rreg = {0: [-x for x in t0], 4: one}
    # At t=0 expand 1/(s-z) = -sum s^(j-1) t^j.
    v = {0: [0]+[-physical(0, j) for j in range(1, H+1)],
         1: [0]+[-second(0, j) for j in range(1, H+1)],
         2: [0]+[Q(-1, j) for j in range(1, H+1)],
         3: one, 4: [-4*omega]}
    c = {0: [0]+t0, 1: [-1], 4: [kappa]}
    tau = []

    def jets(row, length, reverse=False):
        for l in range(length):
            out = []
            for i in range(5):
                seq = row.get(i, [])
                values = [red(seq[l-j]) if 0 <= l-j < len(seq) else 0
                          for j in range(size)]
                out.extend(values[::-1] if reverse else values)
            tau.append(out)

    for row, r in ((u, H), (vreg, H-b), (rreg, H-b)):
        jets(row, r, True)
    for row, r in (({0: one}, A), ({1: one}, A), (v, L), (c, L)):
        jets(row, r)
    for i, r in enumerate((hp, hd)):
        for j in range(r):
            tau.append([0]*(i*size) + [comb(k, j) % p for k in range(size)]
                       + [0]*((4-i)*size))

    def evaluation(i, node):
        tau.append([0]*(i*size) + [pow(node, j, p) for j in range(size)]
                   + [0]*((4-i)*size))

    for a in beta:
        for i in (0, 1, 2, 4):
            evaluation(i, a)
    for a in xi:
        evaluation(0, a)
    value = det(tau, p)
    assert value

    # Independent direct construction from the two rational groups.
    raw, _ = matrix(*shape, sign)
    x = G-kappa*E/4+omega
    rows = [[red(a+x*z) for a, z in zip(row[:2*n], row[2*n:])]
            + [pow(t, i, p) if i < n-k else 0 for t in xi]
            for i, row in enumerate(raw)]
    for a in alpha:
        rows.append([pow(a, j, p) for j in range(n)] + [0]*(n+e))
    bordered = det(rows, p)

    # Domain basis factors in matrix.md section 5.
    leading = prod(-a for a in alpha) % p
    vandermonde = prod(y-x for i, y in enumerate(beta) for x in beta[:i]) % p
    extra = prod(pow(y, b, p)*prod(1-a*y for j, a in enumerate(alpha) if j != i)
                 for i, y in enumerate(beta)) % p
    domain = pow(pow(leading, H, p)*pow(vandermonde, -1, p), 5, p)*extra % p

    def factor(t):
        return prod(1-a*t for a in alpha) % p

    codomain = pow(leading, 3*H-2*b, p)*pow(factor(1), hp+hd, p) % p
    codomain *= prod(factor(t)*pow(t, A, p)*pow(1-t, hp, p) for t in xi)
    codomain = codomain * pow(red(kappa), b, p) % p
    assert domain and codomain
    assert (value*domain)**2 % p == (bordered*codomain)**2 % p


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    n = 0
    for shape in ((10, 2, 2, 1, 0), (20, 3, 3, 2, 1), (40, 6, 6, 3, 1)):
        for sign in (1, -1):
            for e in (0, 1, 6):
                check(shape, sign, e, 1000003, 41, 19, 0)
                check(shape, sign, e, 1000033, 3, 103, 29)
                n += 2
    print('Regular chart and border identities', n)


if __name__ == '__main__':
    run()

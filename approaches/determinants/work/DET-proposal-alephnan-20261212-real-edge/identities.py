"""Finite rational challenges to the Cauchy and matrix identities."""

from fractions import Fraction as Q
from itertools import product
from math import comb, lcm, prod

from replay import determinant, matrix


def c(k):
    return Q(comb(2 * k, k), 4**k)


def fracdet(a):
    if not a:
        return Q(1)
    den = [lcm(*(v.denominator for v in row)) for row in a]
    h = [[int(v * d) for v in row] for d, row in zip(den, a)]
    return Q(determinant(h), prod(den))


def fractions():
    count = 0
    for k in range(25):
        h = Q(2 * k + 1, 2)
        # Partial fractions before taking either infinite sum in (R2).
        a = -2 * c(k) * sum(Q(1, j) for j in range(k + 1, 2 * k + 1))
        for z in range(-k - 1, 3):
            f = prod(Q(2 * (z + i + 1), 2 * (z + i) + 1) for i in range(k))
            g = c(k) / (z + h)**2 + a / (z + h)
            g += sum(c(j) * c(k - j) / ((k - j) * (z + j + Q(1, 2)))
                     for j in range(k))
            assert f / (z + h)**2 == g
            count += 1
    print("Individual partial fraction evaluations", count)


def similarity(n):
    a = n // 4
    I = list(range(-a, 3 * a))
    J = list(range(-2 * a, -a)) + list(range(3 * a))
    h = matrix(n, -2)
    assert fracdet(h)
    sq = [Q(prod(i - j for i in I if i != j),
            4 * prod(i - j for i in J if i != j)) * c(j)
          for j in range(3 * a)]
    assert min(sq) > 0

    def entry(i, j):
        r, t = j + a, i + a
        minor = fracdet([row[:t] + row[t + 1:] for row in h[:r] + h[r + 1:]])
        return minor * 4 / c(j) * sq[j]

    for i in range(3 * a):
        for j in range(i):
            assert entry(i, j) == entry(j, i)
    print("Common inverse symmetry", n, comb(3 * a, 2))


def parity(a, b):
    return -1 if sum(x < y for x in a for y in b) % 2 else 1


def expansion(n):
    # Nonuniform, half-integral sites and rational square weights.
    sites = [Q(2 * (j * j + j) + 1, 2) for j in range(n)]
    idx = tuple(range(n))
    rootw = [Q((-1)**j * (2 * j + 1), (j + 1)**2) for j in idx]
    u = [rootw[i] * prod(sites[i] - sites[j] for j in idx if i != j) for i in idx]
    D = [[u[i] / u[j] / (sites[i] - sites[j]) if i != j else Q(0)
          for j in idx] for i in idx]

    def weight(a):
        return prod(rootw[i] for i in a)**2 * prod(
            (sites[i] - sites[j])**2
            for k, i in enumerate(a) for j in a[:k] if i != j)

    subsets = [tuple(j for j, x in enumerate(k) if x)
               for k in product(range(2), repeat=n)]
    minors = {(a, b): fracdet([[D[i][j] for j in b] for i in a])
              for a in subsets for b in subsets if len(a) == len(b)}
    disjoint = 0
    for (a, b), t in minors.items():
        p = tuple(i for i in a if i not in b)
        q = tuple(i for i in b if i not in a)
        assert abs(t) <= (2 * n**2)**(len(a) - len(p)) * abs(minors[p, q])
        if a == p:
            changed = tuple(i for i in idx if i not in q) + p
            assert weight(changed) == weight(idx) * t**2
            disjoint += 1

    # (C2) sign and full Laplace expansion on every principal set.
    for s in subsets:
        v = fracdet([[D[i][j] + D[j][i] for j in s] for i in s])
        t = Q(0)
        for (a, b), z in minors.items():
            if not all(i in s for i in a + b):
                continue
            ra = tuple(i for i in s if i not in a)
            rb = tuple(i for i in s if i not in b)
            eps = parity(a, ra) * parity(b, rb)
            term = eps * z * minors[rb, ra]
            if b == ra:
                assert term == (-1)**len(b) * z**2
            t += term
        assert t == v
    print("Cardinal sites, minors, doubled configurations, principal sets",
          n, len(minors), disjoint, len(subsets))


if __name__ == "__main__":
    assert __debug__, "Assertions must be enabled"
    fractions()
    for n in [8, 12, 16]:
        similarity(n)
    for n in [3, 4, 5, 6, 7]:
        expansion(n)

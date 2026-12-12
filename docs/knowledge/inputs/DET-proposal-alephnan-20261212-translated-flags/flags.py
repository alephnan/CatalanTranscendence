"""Independent finite checks of flag orientation and the shifted estimates."""

from fractions import Fraction as Q
from math import comb, factorial
from replay import budget, matrix_rank

def shift(v, tau):
    return [sum(v[a-j]*Q(tau)**j/factorial(j) for j in range(a+1))
            for a in range(len(v))]

def coordinates(F, G):
    n = len(F)
    rows = [[Q(x) for x in v]+[Q(i == j) for j in range(n)]
            for i, v in enumerate(F)]
    for i in range(n):
        a = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[a] = rows[a], rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for j in range(n):
            if j != i:
                t = rows[j][i]
                rows[j] = [v-t*w for v, w in zip(rows[j], rows[i])]
    inv = [v[n:] for v in rows]
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*inv)]
            for row in G]

def order(F, G):
    # With the G vectors in F coordinates, record where each F vector
    # first appears after elimination from the largest row index.
    n = len(F)
    basis = {}
    perm = [None]*n
    for j, w in enumerate(coordinates(F, G)):
        v = w
        for i in reversed(range(n)):
            if not v[i]:
                continue
            if i not in basis:
                perm[i] = j
                basis[i] = [b/v[i] for b in v]
                break
            v = [a-v[i]*b for a, b in zip(v, basis[i])]
    assert sorted(perm) == list(range(n))
    return perm

def stats(perm):
    defect = [sum(1 for v in perm[:k] if v >= k) for k in range(len(perm)+1)]
    disp = [abs(i-v) for i, v in enumerate(perm)]
    assert 2*sum(defect) == sum(disp)
    return defect, sum(v*v for v in disp)

def pair(D, j, kind):
    d = D-j
    E = [[int(i == k) for k in range(d+1)] for i in range(d+1)]
    if kind == "aligned":
        return E, E
    if kind == "opposite":
        return E[::-1], E[::-1]
    F = [shift(E[0], i) for i in range(d+1)]
    if kind == "grid":
        return F, [shift(row, j+i) for i, row in enumerate(E)]
    if kind == "mixed":
        return F, E[::-1]
    raise AssertionError(kind)

def layer(D, kind):
    slots = []
    sums = [0]*3
    for j in range(D+1):
        d = D-j
        F, G = pair(D, j, kind)
        if d:
            f, g = pair(D, j+1, kind)
            for k in range(1, d+1):
                assert matrix_rank(f[:k]+[v[:-1] for v in F[:k]]) == k
                assert matrix_rank(G[:k+1]+[[0]+v for v in g[:k]]) == k+1
        P = pair(D, j, "opposite")[0]
        a, b, c = [order(F, W) for W in (G, [shift(v, 1) for v in G], P)]
        items = [stats(v) for v in (a, b, [d-u for u in c])]
        if D <= 7:
            for k in range(d+2):
                assert items[0][0][k] == matrix_rank(F[:k]+G[:k])-k
                assert items[2][0][k] == d+1-matrix_rank(F[:k]+P[:d+1-k])
        slots.append([v[0] for v in items])
        for i, v in enumerate(items):
            sums[i] += v[1]

    count = 0
    for a in range(D+1):
        for h in range(1, (D-a)//6+1):
            for k in range(h, 4*h+1):
                left = 0
                for j in range(h):
                    f, g, b = slots[a+j]
                    r = k+h-1-j
                    left += f[k]+g[k]+2*b[k]+f[r]+g[r]
                assert left >= budget(h, k)
                count += 1
    if kind in ("aligned", "opposite"):
        total = 2*comb(D+3, 4)
        assert sums == ([0, total, 0] if kind == "aligned" else [0, 0, total])
    return count, sums

def verify():
    X = (78, 69, 0, 0)
    Y = (0, 70, 22, 70)
    assert 0 <= X[0]-X[1] < X[1]-X[2]
    assert Y[1]-Y[2] <= Y[1]-Y[0] < 2*(Y[1]-Y[2])
    diff = [x-y for x, y in zip(X, Y)]
    assert 4*sum(x*x for x in diff)-sum(diff)**2 == 45651
    print("D kind B0 B1 A")
    n = 0
    for D in (7, 12, 18):
        for kind in ("aligned", "opposite", "grid", "mixed"):
            count, data = layer(D, kind)
            print(D, kind, *data)
            n += count
    print("Flag comparison checks", n)

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for verification.")
    verify()

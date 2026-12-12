"""Exact checks for the two complementary lattices. Python 3.10+, no dependencies."""
from fractions import Fraction as Q
from functools import cache
from itertools import combinations, pairwise
from math import comb, gcd, lcm, log

import surface


def rates():
    def area(xs, ys):
        return sum(Q((v-u)*(z+w), 2) for (u,z),(v,w) in pairwise(zip(xs,ys)))

    def loss(x):
        if x <= 39:
            t = max(0, min(x, 70-x, 22) - max(9, 78-2*x))
            return 116-max(0, t-3)
        j, k = 78-x, 70-x
        t = max(0, min(22, k)-9)
        r = max(0, k)+max(0, j-9)-t
        f = max(0, min(9,j)-max(0,k))
        return min(116, 58+r, 2*r+t+f)

    xs = [0, Q(59, 2), Q(69, 2), 39, Q(81, 2), 48, 69, 70, 78]
    ys = [116, 116, 106, 106, 103, 73, 10, 8, 0]
    assert list(map(loss, xs)) == ys and area(xs, ys) == Q(24733, 4)
    for (x, y), (u, v) in pairwise(zip(xs, ys)):
        for j in range(1, 64):
            assert loss(x+Q(j, 64)*(u-x)) == y+Q(j, 64)*(v-y)
    saving = area([Q(64, 3), 23, 24, Q(53, 2)], [0, 5, 5, 0])
    saving += area([16, Q(69, 4), Q(53, 3)], [0, Q(5, 4), 0])
    assert saving == Q(395, 24)
    l2 = surface.integrals()[2]
    charge = area(xs, ys)+Q(14009, 8)*l2-saving
    decay, R, eta = Q("2.20330")*58**2, 418, Q("31.3")
    assert R > Q("7.2")*58
    assert Q("7380.580") > charge and decay-charge > eta
    delta = Q(1, 15)
    j0 = eta-58*delta-Q(2*R, 64)
    assert j0/(R-delta) > Q("0.0343") > Q(2, 64)
    print("Pole area, saving, dyadic coefficient", area(xs, ys), saving, Q(14009, 8))
    print("Upper charge, decay, volume margin used", charge, decay, eta)
    print("N, pairs, budget, rank slack and log grid slack (rounded)")
    for N in (32768, 65536, 131072):
        m, n = N//64, 58*N
        j = (eta-58*delta)*N**2-2*R*N*m
        slack = j/((R-delta)*N)-2*m-24
        grid = 2*n*(2*m)*(2*m+1)
        assert slack > 0 and grid.bit_length()*l2 < (delta-Q(1, 16))*N
        print(N, m, f"{float(j/N**2):.5f}", f"{float(slack):.3f}",
              f"{float((delta-Q(1, 16))*N)-log(grid):.3f}")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def add(x, y, a=1):
    return [u+a*v for u,v in zip(x, y)]


def solve(matrix):
    """Independent rows, their pivot columns and a basis of the kernel."""
    a = [[Q(v) for v in row] for row in matrix]
    width = len(a[0])
    pivots = []
    for j in range(width):
        i = len(pivots)
        k = next((k for k in range(i, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        a[i] = [v/a[i][j] for v in a[i]]
        for k, row in enumerate(a):
            if k != i and row[j]:
                a[k] = add(row, a[i], -row[j])
        pivots.append(j)
    kernel = []
    for j in range(width):
        if j not in pivots:
            v = [Q(i==j) for i in range(width)]
            for row, i in zip(a, pivots):
                v[i] = -row[j]
            kernel.append(v)
    return a[:len(pivots)], pivots, kernel


def det(rows):
    rows = [list(map(Q, a)) for a in rows]
    d = Q(1)
    for j in range(len(rows)):
        i = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if i is None:
            return Q(0)
        if i != j:
            rows[i], rows[j] = rows[j], rows[i]
            d = -d
        v = rows[j][j]
        d *= v
        for k in range(j+1, len(rows)):
            rows[k] = add(rows[k], rows[j], -rows[k][j]/v)
    return d


def primitive(rows):
    """Exterior coordinates with the positive rational gcd removed."""
    wedge = {(): Q(1)}
    for row in rows:
        out = {}
        for indices, x in wedge.items():
            for j, y in enumerate(row):
                if y and j not in indices:
                    key = tuple(sorted((*indices, j)))
                    sign = (-1)**sum(i > j for i in indices)
                    out[key] = out.get(key, Q(0))+sign*x*y
        wedge = {k:v for k,v in out.items() if v}
    d = Q(gcd(*(v.numerator for v in wedge.values())),
          lcm(*(v.denominator for v in wedge.values())))
    return d, {k:v/d for k,v in wedge.items()}


@cache
def c(i):
    return Q(comb(i, i//2), 2**i) if i >= 0 and i%2 == 0 else Q(0)


def moment(i):
    return Q(2, 1)/((i+1)*c(i)) if c(i) else Q(0)


@cache
def first(i, j):
    if min(i, j):
        return first(i-1, j-1)-moment(i-1)/j
    if i >= 2:
        return ((i-1)*first(i-2, 0)+moment(i-2)+moment(i-1))/i
    if j >= 2:
        return ((j-2)*first(0, j-2)+Q(2, j-1))/(j-1)
    return Q(2*(i==1))


def second(i, j):
    if i == j:
        return -sum((Q(1, a*a) for a in range(1, i+1)), Q(0))
    return sum(Q(1, a) for a in range(min(i,j)+1, max(i,j)+1))/abs(i-j)


def pencil(n, b, q, g, h):
    L, A0 = n+b+q, b+q+2*g
    C = L+g
    def endpoints(i):
        return [(i+j, (-1)**j*comb(h,j)) for j in range(h+1)]
    def row(P, D):
        def element(j):
            x = sum((w*first(i,j) for i,w in P), Q(0))
            y = sum((w*second(i,j) for i,w in D), Q(0))
            return [x-Q(3,2)*y, sum((4*w*c(i-j) for i,w in P), Q(0))]
        out = []
        for k in range(n):
            v = [Q(0), Q(0)]
            for a in range(q+1):
                v = add(v, element(b+k+a), (-1)**a*comb(q,a))
            out.append(v)
        return [v[j] for j in range(2) for v in out]
    a = []
    for i in range(A0, C):
        D = [(u, w*c(j-i-1)) for j in range(i+1,L) for u,w in endpoints(j)]
        a.append(row(endpoints(i), D))
    for i in range(L, C):
        a.append(row([], endpoints(i)))
    return a


def volume(matrix, kernel, x, e):
    n = len(matrix)
    d, a = primitive(matrix)
    t, b = primitive(kernel)
    assert len(a) == len(b)
    signs = set()
    for js, v in a.items():
        k = tuple(i for i in range(2*n) if i not in js)
        signs.add((-1)**sum(js)*b[k]/v)
    assert len(signs) == 1 and signs <= {-1, 1}
    def gram(rows):
        return det([[dot(u,v) for v in rows] for u in rows])
    left = [add(v[:n], v[n:], x)+[e*y for y in v[n:]] for v in matrix]
    right = [[e*y for y in v[:n]]+add(v[n:], v[:n], -x) for v in kernel]
    assert gram(left)/d**2 == gram(right)/t**2 > 0
    return d, len(a)


def real_rank(rows):
    def convert(row):
        return [x for x, y in row]+[-y for x, y in row]
    a = [convert(row) for row in rows]
    a += [[y for x, y in row]+[x for x, y in row] for row in rows]
    return len(solve(a)[0])


def flags():
    pairs = 0
    for x in surface.FLAGS.values():
        for y in surface.FLAGS.values():
            p = surface.relative(x, y)
            for i in range(1, 5):
                for j in range(1, 5):
                    intersection = sum(k < j for k in p[:i])
                    assert real_rank(x[:i]+y[:j]) == 2*(i+j-intersection)
            pairs += 1
    print("Flag pairs checked by realification", pairs)


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def gcdpoly(a, b):
    while b:
        while len(a) >= len(b):
            a = trim(add(a, [0]*(len(a)-len(b))+b, -a[-1]/b[-1]))
        a, b = b, a
    return a


def all_s(fixed, variable, pair):
    """A finite all-parameter rank check, for one or two vectors."""
    m = len(fixed)
    assert m in (1, 2)
    a = [[pair(x, y) for y in variable] for x in fixed]
    S = [[v[0] for v in row] for row in a]
    g = []
    for I in combinations(range(len(variable)), 2*m):
        def minor(s):
            T = [[p+s*q for _, p, q in row] for row in a]
            return det([[row[i] for i in I] for row in S+T])
        v, u, w = minor(0), minor(1), minor(-1)
        coeff = trim([v, (u-w)/2, (u+w)/2-v])
        assert len(coeff) <= m+1
        g = gcdpoly(g, coeff)
        if len(g) == 1:
            return
    raise AssertionError("the minor polynomials have a common root")


def small(n, r, m):
    rows = pencil(n, 1, 1, 1, 1)
    _, _, cols = solve(rows)
    assert len(cols) == n
    x, e = Q(7, 11), Q(1, 16)
    d, count = volume(rows, cols, x, e)

    def pair(z, w):
        b, a, u, v = z[:n], z[n:], w[:n], w[n:]
        assert dot(z, w) == 0
        q, p = dot(a, u), dot(b, v)
        return 2*dot(a, v)-r*q, p, q

    chosen = cols[:m]
    all_s(chosen, rows, lambda w, z: pair(z, w))
    assert len(solve([w[:n] for w in chosen])[0]) == m
    S = [[pair(z, w)[0] for z in rows] for w in chosen]
    sub = solve(S)[2]
    restricted = [[dot(v, c) for c in zip(*rows)] for v in sub[:m]]
    all_s(restricted, cols, pair)
    assert len(solve([z[n:] for z in restricted])[0]) == m
    for z in restricted:
        for w in chosen:
            S, p, q = pair(z, w)
            assert S == 0
            for y in (0, x, -x):
                assert dot(add(z[:n], z[n:], y), add(w[n:], w[:n], -y)) == p-y*(y-r)*q
    print(n, r, m, d, count)


if __name__ == "__main__":
    surface.check()
    flags()
    rates()
    print("n, r, m, primitive scale, nonzero coordinates")
    for params in ((4, Q(0), 1), (5, Q(-2), 1), (6, Q(4, 3), 2)):
        small(*params)

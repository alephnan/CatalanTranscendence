"""Exact real-sector, pole-profile, coefficient-height and mixed-row checks."""
from __future__ import annotations

from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, isqrt, prod


def check(test, message):
    if not test:
        raise AssertionError(message)


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    def __add__(self, other):
        other = box(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) - self

    def __mul__(self, other):
        other = box(other)
        values = [a * b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return Interval(min(values), max(values))

    __rmul__ = __mul__


def box(x):
    return x if isinstance(x, Interval) else Interval(Q(x), Q(x))


PRECISION = 2**80


def round_out(x):
    a = x.lo * PRECISION
    b = -x.hi * PRECISION
    return Interval(Q(a.numerator // a.denominator, PRECISION),
                    Q(-(b.numerator // b.denominator), PRECISION))


@lru_cache(None)
def positive_series(x):
    """Enclose log x on [1,2] by 24 terms of 2 atanh and a geometric tail."""
    check(1 <= x <= 2, "log series outside reduced interval")
    z = (x - 1) / (x + 1)
    lower = sum(2 * z**(2 * k + 1) / (2 * k + 1) for k in range(24))
    remainder = 2 * z**49 / (49 * (1 - z*z))
    return round_out(Interval(lower, lower + remainder))


@lru_cache(None)
def log_point(x):
    check(x > 0, "nonpositive log input")
    x = Q(x)
    power = x.numerator.bit_length() - x.denominator.bit_length()
    scaled = x / (Q(2)**power)
    if scaled < 1:
        power -= 1
        scaled *= 2
    return round_out(positive_series(scaled) + power * positive_series(Q(2)))


def log(x):
    x = box(x)
    return Interval(log_point(x.lo).lo, log_point(x.hi).hi)


def sqrt_point(x):
    x = Q(x)
    numerator = x.numerator * PRECISION**2
    floor = isqrt(numerator // x.denominator)
    ceil = floor + int(floor**2 * x.denominator != numerator)
    return Interval(Q(floor, PRECISION), Q(ceil, PRECISION))


def g1(x):
    return x * log(x) if x else box(0)


def primitive(x):
    return x*x * (Q(1, 2) * log(x) - Q(1, 4)) if x else box(0)


def entropy(x, y):
    return g1(x + y) - g1(x) - g1(y)


def gram(v, a):
    return Q(1, 2) * (primitive(v) + primitive(v + 2*a) - 2*primitive(v + a)
                       - primitive(2*a) + 2*primitive(a))


def pure(L, h, g):
    t = L + h
    return (Q(1, 2) * (primitive(t + 2*g) - primitive(t))
            - (primitive(t + g) - primitive(t)) - (primitive(h + g) - primitive(h))
            + g * g1(h))


def weighted_lower(n, b, q, g, h):
    """Use analytic monotonicity for each term, including the negative pure term."""
    n, b, q, g, h = map(box, (n, b, q, g, h))
    d = n - g
    L = n + b + q
    return (Q(1, 2)*(d.lo**2 + g.lo**2)*log(2) + gram(d.lo, h.lo)
            + gram(n.lo, q.lo) - g.hi * entropy(L.hi, h.hi)
            - pure(L.hi, h.lo, g.hi))


@dataclass(frozen=True)
class Line:
    """Continuous piecewise affine graph represented by its rational vertices."""
    points: tuple

    def at(self, x):
        k = min(bisect_right(self.points, x, key=lambda point: point[0]) - 1,
                len(self.points) - 2)
        (a, u), (b, v) = self.points[k:k+2]
        return u + (v - u) * (x - a) / (b - a)

    def combine(self, other, operation):
        if not isinstance(other, Line):
            other = Line(((self.points[0][0], Q(other)), (self.points[-1][0], Q(other))))
        mesh = sorted({x for x, y in self.points + other.points})
        left = [self.at(x) for x in mesh]
        right = [other.at(x) for x in mesh]
        out = []
        for i, x in enumerate(mesh):
            a, b = left[i], right[i]
            if i and operation in (min, max):
                old = left[i-1] - right[i-1]
                new = a - b
                if old * new < 0:
                    cross = mesh[i-1] + (x - mesh[i-1]) * old / (old - new)
                    out.append((cross, self.at(cross)))
            out.append((x, operation(a, b)))
        vertices = []
        for x, y in out:
            while len(vertices) >= 2:
                (a, u), (b, v) = vertices[-2:]
                if (y-v)*(b-a) != (v-u)*(x-b):
                    break
                vertices.pop()
            vertices.append((x, y))
        return Line(tuple(vertices))

    def __add__(self, other):
        return self.combine(other, lambda a, b: a + b)

    __radd__ = __add__

    def __sub__(self, other):
        return self.combine(other, lambda a, b: a - b)

    def __rsub__(self, other):
        return self.combine(other, lambda a, b: b - a)

    def cap(self, value):
        return self.combine(value, min)

    def floor(self, value=0):
        return self.combine(value, max)

    def area(self):
        return sum((b-a) * (u+v) / 2 for (a, u), (b, v) in zip(self.points, self.points[1:]))


def pole_curves(n, b, q, g, h, *, support_g=None):
    n, b, q, g, h = map(Q, (n, b, q, g, h))
    L = n+b+q
    A = b+q+2*(g if support_g is None else Q(support_g))
    H = L+g+h
    grids = [Line(((a, a), (z, z))) for a, z in [(Q(0), H/2), (H/2, H)]]
    x, y = grids
    missing = (x.cap((L-x).floor()).cap(A) - (H-x-x).floor(b) - q).floor()
    first = 2*n - missing
    t, u = (L-y).floor(), H-y
    T = (t.cap(A)-b).floor()
    S = (y.cap(L) - u.floor(b)).floor()
    R = (n+q-T-S).floor()
    E = (u.cap(b)-t).floor()
    second = (R+R+T+E).cap(n+R).cap(2*n)
    return (first, second), grids


def arck(z):
    a, b = z
    t = Q(1, 2) * (sqrt_point(a) + sqrt_point(b))
    return round_out(t*t)


def sector(n, b, q, g, h, X, Y, S):
    n, b, q, g, h = map(box, (n, b, q, g, h))
    L, A, d = n+b+q, b+q+2*g, n-g
    mean = lambda endpoints: Q(sum(endpoints), 2)
    caplog = lambda z: log((z[1]-z[0])/4)
    flip = lambda z: (1-z[1], 1-z[0])
    kx, ky = arck(X), arck(Y)
    return (Q(1, 2)*(d*d+g*g)*log(2) + d*d*caplog(X) + g*g*caplog(Y) + n*n*caplog(S)
            + d*A*log(kx) + d*h*log(arck((1+X[0], 1+X[1])))
            + g*L*log(ky) + g*h*log(arck(flip(Y)))
            + n*b*log(arck(S)) + n*q*log(arck(flip(S)))
            + d*g*log(kx+ky) - d*n*log(1+mean(X)*mean(S)) - g*n*log(1-mean(Y)*mean(S)))


def determinant(a):
    m = [list(row) for row in a]
    value = Q(1)
    for j in range(len(m)):
        pivot = next((i for i in range(j, len(m)) if m[i][j]), None)
        if pivot is None:
            return Q(0)
        if pivot != j:
            m[j], m[pivot] = m[pivot], m[j]
            value = -value
        value *= m[j][j]
        for i in range(j+1, len(m)):
            factor = m[i][j] / m[j][j]
            for k in range(j+1, len(m)):
                m[i][k] -= factor*m[j][k]
    return value


def vandermonde(values):
    return prod(v-u for u, v in combinations(values, 2))


def chebyshev(degree, x, second=False):
    if degree < 0:
        return Q(0)
    a, b = Q(1), 2*x if second else x
    for _ in range(degree):
        a, b = b, 2*x*b-a
    return a


def point_check(n, b, q, g, h):
    d, L, A = n-g, n+b+q, b+q+2*g
    C = L+g
    # Pythagorean nodes make both t and sqrt(1-t^2) rational.
    w = [Q(i+1, n+2) for i in range(n)]
    nodes = [2*z/(1+z*z) for z in w]
    root = [(1-z*z)/(1+z*z) for z in w]
    t = [-x for x in nodes[:d]] + nodes[d:]
    s = [Q(i+1, n+3) for i in range(n)]
    rows = []
    for r in range(n):
        j = r-g
        row = []
        for k, z in enumerate(t):
            a = abs(z) / root[k] * chebyshev(abs(j), 1/z)
            if z > 0 and j:
                a -= Q(3, 2)*(1 if j > 0 else -1)*chebyshev(abs(j)-1, 1/z, True)
            row.append((1-z)**h*z**(C-1)*a)
        rows.append(row)
    kernel = [[1/(1-z*v) for v in s] for z in t]
    cols = [[v**(b+i)*(1-v)**q for v in s] for i in range(n)]
    direct = abs(determinant(rows)*determinant(kernel)*determinant(cols))
    x, y = nodes[:d], nodes[d:]
    formula = (3**g * 2**(comb(d-1, 2)+comb(g, 2))
               * vandermonde(x)**2 * vandermonde(y)**2 * vandermonde(s)**2
               * prod(u+v for u in x for v in y)
               * prod(u**(A+1)*(1+u)**h/z for u, z in zip(x, root))
               * prod(v**L*(1-v)**h for v in y)
               * prod(v**b*(1-v)**q for v in s)
               / (prod(1+u*v for u in x for v in s)*prod(1-u*v for u in y for v in s)))
    check(direct == formula and direct > 0, "original mixed determinants versus sign-sector product")


def run():
    base = (58, 9, 3, 5, 3)
    trial = ((Q(1, 16), Q(1)), (Q(9, 10), Q(99, 100)), (Q(1, 64), Q(511, 512)))
    curves, _ = pole_curves(*base)
    pole = sum(c.area() for c in curves)
    check(pole == Q(24733, 4), "published pole profile")
    w = weighted_lower(*base)
    en = sector(*base, *trial)
    check(Q("911.785") < w.lo <= w.hi < Q("911.786"), "weighted height")
    check(Q("-10308.133") < en.lo <= en.hi < Q("-10308.132"), "trial-sector exponent")
    support = Q(53, 2) - Q(16, 7)
    gap = 2*(pole-58*support) + w + en
    check(Q("161.296") < gap.lo <= gap.hi < Q("161.297"), "actual quadratic method gap")
    X, Y, S = trial
    mx, my, ms = map(lambda z: sum(z)/2, trial)
    kx, ky = arck(X), arck(Y)
    kxy = Interval(arck((X[0]+ky.lo, X[1]+ky.lo)).lo,
                   arck((X[0]+ky.hi, X[1]+ky.hi)).hi)
    gain = (53*5*(log(kxy)-log(kx+ky))
            + 53*58*(log(1+mx*ms)-log(arck((1+mx*S[0], 1+mx*S[1]))))
            + 5*58*(log(1-my*ms)-log(arck((1-my*S[1], 1-my*S[0])))))
    improved = gap + gain
    check(Q("306.314") < improved.lo <= improved.hi < Q("306.315"), "conditional arcsine mean")
    delta = Q(1, 100)
    shape = [Interval(Q(x)-delta, Q(x)+delta) for x in base]
    bw = weighted_lower(*shape)
    be = sector(*shape, *trial)
    box_gap = 2*(pole-4224*delta-shape[0].hi*support) + bw + be
    check(box_gap.lo > 63, "simultaneous all-shape box")
    check(6045 + 637*log(2).lo - Q("6447.476") > 38, "transported base gap")
    check(58-68*log(2).hi > 0, "transport cone slope")
    check(log(Q(7, 64)).lo > Q("-2.22") and log(Q(7, 100)).lo > Q("-2.67"),
          "large-weight capacities")
    check(2*log(Q(7, 8)).lo > Q("-.27") and 2*log(Q(7, 10)).lo > Q("-.72"),
          "large-weight logarithmic means")
    check(log(Q(175, 1024)).lo/2 > Q("-.89") and log(Q(89, 64)).hi < Q(".34")
          and log(2).hi < Q(".694"), "large-weight cross constants")
    shapes = 0
    for n, b, q, h in product((1, 3, 6, 9), (1, 3, 20), (1, 4, 13), (1, 5, 24)):
        for g in range((n+1)//2):
            H = n+b+q+g+h
            curves, grids = pole_curves(n, b, q, g, h)
            for i, (p, x) in enumerate(zip(curves, grids)):
                target = x-x+n if i == 0 else (H-x).cap(n)
                difference = p.cap(n)-target
                check(min(y for _, y in difference.points) >= 0, "universal pole minorant")
            dyadic = Q((n+H-b)**2, 8)-Q(n*n, 2)-2*max(0, Q(n+H-b, 4)-n)**2
            optimal = min(Q(n), Q(n+H-b, 4))
            interior = Q(3, 2)*optimal**2 + Q(1, 2)*(n-optimal)**2 - (H-b)*optimal
            check(interior == -dyadic, "clipped dyadic simplex")
            shapes += 1
    row_checks = 0
    for n in range(2, 8):
        for g in range((n+1)//2):
            for b, q, h in ((1, 2, 1), (3, 1, 4)):
                point_check(n, b, q, g, h)
                row_checks += 1
    for positive, wanted in (((Q(1, 3), Q(3, 5), Q(2, 3)), Q(-1, 30)),
                             ((Q(1, 5), Q(1, 2), Q(2, 3)), Q(7, 2))):
        nodes = (Q(-1, 3),) + positive
        signed_rows = [[(z**j + z**(-j))/2 if z < 0 else (5*z**j-z**(-j))/4
                        for z in nodes] for j in (-1, 0, 1, 2)]
        check(determinant(signed_rows) == wanted, "off-sector sign change")
    print("original sign-sector products:", row_checks)
    print("opposite original row-determinant signs in one off-target sector: -1/30, 7/2")
    print("exact piecewise pole and clipped dyadic checks:", shapes)
    print("published odd-pole area:", pole)
    print("real-sector exponent: (-10308.133, -10308.132)")
    print("weighted coefficient bound: (911.785, 911.786)")
    print("quadratic coefficient after maximal published-band corank: (161.296, 161.297)")
    print("same coefficient with conditional arcsine integration: (306.314, 306.315)")
    print("simultaneous radius-1/100 box lower bound:", box_gap.lo.numerator // box_gap.lo.denominator)
    print("large-parameter universal lower bound: 147 n^2 / 1000")


if __name__ == "__main__":
    run()

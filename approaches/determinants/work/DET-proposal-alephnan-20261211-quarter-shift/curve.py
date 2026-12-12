"""Rational interval checks for the logarithmic trial in proof.md."""

from fractions import Fraction as Q
from math import ceil, floor, isqrt


SCALE = 10**30


def log_bounds(x):
    """For 1 <= x <= 2, truncate 2 atanh((x-1)/(x+1)) with a geometric tail."""
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    z = t*t
    n = 32
    value = sum(t*z**j/(2*j+1) for j in range(n))*2
    return value, value+2*t*z**n/((2*n+1)*(1-z))


class I:
    """Outward rounding on a fixed rational grid, including input conversion."""
    def __init__(self, a, b=None):
        b = a if b is None else b
        assert isinstance(a, (int, Q)) and isinstance(b, (int, Q)) and a <= b
        self.lo = Q(floor(a*SCALE), SCALE)
        self.hi = Q(ceil(b*SCALE), SCALE)

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, other):
        y = box(other)
        return I(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        y = box(other)
        products = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        assert y.lo*y.hi > 0
        return self * I(1/y.hi, 1/y.lo)

    def __rtruediv__(self, other):
        return box(other) / self

    def positive_abs(self):
        assert self.lo*self.hi > 0
        return self if self.lo > 0 else -self

    def norm(self):
        return max(abs(self.lo), abs(self.hi))

    def mid(self):
        return (self.lo+self.hi)/2

    def sqrt(self):
        assert self.lo >= 0
        return I(Q(isqrt(floor(self.lo*SCALE**2)), SCALE),
                 Q(isqrt(floor(self.hi*SCALE**2))+1, SCALE))

    def log(self):
        def endpoint(x):
            assert x > 0
            k = x.numerator.bit_length()-x.denominator.bit_length()
            if x < Q(2)**k:
                k -= 1
            return I(*log_bounds(x/Q(2)**k)) + k*LOG_TWO
        return I(endpoint(self.lo).lo, endpoint(self.hi).hi)

    def report(self):
        """Outward bounds to eight decimals, for display."""
        def show(i):
            return f"{'-' if i < 0 else ''}{abs(i)//10**8}.{abs(i)%10**8:08d}"
        return f"[{show(floor(self.lo*10**8))}, {show(ceil(self.hi*10**8))}]"


def box(x):
    return x if isinstance(x, I) else I(x)


LOG_TWO = I(*log_bounds(Q(2)))


def neighbourhood(x, radius):
    return I(x-radius, x+radius)


class Trial:
    def __init__(self, case):
        d, g, h, alpha = case.parameters
        self.d, self.g = (Q(n, 1000) for n in case.trial)
        self.sites = [s for c, s in zip(case.weights, (d, -g, -h)) if c]
        self.b = 1+2*alpha
        self.y = (-self.g, Q(0), self.d, Q(1), self.b)
        self.mass = (1, 1, 1, Q(-1, 2), Q(-1, 2))
        self.centres = tuple(map(Q, case.centres))

    def dot(self, values):
        return sum(m*v for m, v in zip(self.mass, values, strict=True))

    def position(self, x):
        u = x-self.a
        r = (u*u + self.b0*self.b0).sqrt()
        return r, (u+r)/self.b0

    def set_box(self, radius):
        self.a, self.b0 = [neighbourhood(x, radius) for x in self.centres[:2]]
        assert self.b0.lo > 0
        self.r, self.t = zip(*(self.position(y) for y in self.y))
        self.logs = [v.log() for v in self.t]
        return self.dot(self.logs), self.dot(self.r)

    def jacobian(self):
        s = self.dot(1/r for r in self.r)
        t = self.dot((y-self.a)/r for y, r in zip(self.y, self.r))
        return ((-s, -t/self.b0), (-t, self.b0*s))

    def verify_box(self):
        # Fixed point z -> z - C F(z) in a closed square for the max norm.
        f, g = self.set_box(Q(0))
        (a, b), (c, d) = [[v.mid() for v in row] for row in self.jacobian()]
        det = a*d-b*c
        assert det != 0
        radius = Q(1, 10**12)
        self.set_box(radius)
        (u, v), (w, z) = self.jacobian()
        for j, (l, r) in enumerate(((d/det, -b/det), (-c/det, a/det))):
            assert (l*f + r*g).norm() < radius/2
            lhs = (int(j == 0) - (l*u + r*w)).norm()
            rhs = (int(j == 1) - (l*v + r*z)).norm()
            assert lhs + rhs < Q(1, 2)
        self.lam = -self.dot(y*h for y, h in zip(self.y, self.logs))
        self.m2 = self.dot(y*y*h for y, h in zip(self.y, self.logs))
        self.r1 = self.dot(y*r for y, r in zip(self.y, self.r))
        assert self.lam.lo > 0 and self.r1.hi < 0
        # On (1,b) compare the product of the three positive factors
        # with the geometric mean of the two endpoint factors.
        left, right = self.t[-2:]
        product = I(1)
        for t in self.t[:3]:
            assert t.lo > 0 and t.hi < left.lo
            product *= (left+1/t)/(left-t)
        assert left.hi < right.lo and product.hi < (left/(right-left)).lo

    def fields(self, x):
        """Return Re theta, U, V. At a pole only U and V are requested."""
        _, w = self.position(x)
        vals = []
        singular = False
        for y, t in zip(self.y, self.t):
            if isinstance(x, Q) and x == y:
                singular = True
                vals.append(I(0))  # removable after multiplication by (x-y)
            else:
                vals.append(((w + 1/t)/(w-t).positive_abs()).log())
        u = self.lam + self.dot((x-y)*l for y, l in zip(self.y, vals))
        v = self.m2 - self.r1*w.log() + 2*x*self.lam
        v += self.dot((x-y)*(x-y)*l for y, l in zip(self.y, vals))
        return None if singular else self.dot(vals), u, v/2

    def verify(self):
        self.verify_box()
        j, peak = [neighbourhood(c, Q(1, 10**9)) for c in self.centres[2:]]
        assert j.hi < -self.g and self.d < peak.lo and peak.hi < 1
        assert self.fields(j.lo)[1].hi < 0 < self.fields(j.hi)[1].lo
        assert self.fields(peak.lo)[0].lo > 0 > self.fields(peak.hi)[0].hi
        v = lambda x: self.fields(x)[2]
        rate = -self.dot(v(y) for y in self.y)
        # Switch from the two trial progressions to the actual correction sites.
        base = v(j)
        rate += 2*sum(v(y)-base for y in (self.d, -self.g))
        rate -= 2*sum(v(y)-base for y in self.sites)
        rho = 2*self.fields(peak)[1]
        print(f"  lambda={self.lam.report()} J={j.report()} maximum at {peak.report()}")
        print(f"  D0={rate.report()} rho0={rho.report()}")
        return rate, rho

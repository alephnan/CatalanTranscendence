"""Rational interval checks for the uncorrected covering estimate, bare.md."""

from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt

REGIMES = tuple(tuple(map(Q, row)) for row in (
    (".960", ".706", ".882"),
    (".45", ".43", "1.20"),
    ("-.34", "-.175", "1.94"),
))
SCALE = 1 << 96
PI_LO, PI_HI = Q("3.14159"), Q("3.14160")


class Interval:
    """Closed [l/SCALE,h/SCALE]. All operations round out, using integers."""

    def __init__(self, l, h):
        assert l <= h
        self.l, self.h = l, h

    def lo(self):
        return Q(self.l, SCALE)

    def hi(self):
        return Q(self.h, SCALE)

    def __neg__(self):
        return Interval(-self.h, -self.l)

    def __add__(self, other):
        y = interval(other)
        return Interval(self.l + y.l, self.h + y.h)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = interval(other)
        v = [i*j for i in (self.l, self.h) for j in (y.l, y.h)]
        return Interval(min(v)//SCALE, -((-max(v))//SCALE))

    __rmul__ = __mul__

    def reciprocal(self):
        assert self.h < 0 or 0 < self.l
        return Interval(SCALE**2//self.h, -((-SCALE**2)//self.l))

    def __truediv__(self, other):
        return self * interval(other).reciprocal()

    def root(self):
        assert self.l >= 0
        return Interval(isqrt(self.l*SCALE), isqrt(self.h*SCALE)+1)


def interval(x):
    if isinstance(x, Interval):
        return x
    assert isinstance(x, (int, Q))
    v = x*SCALE
    return Interval(v//1, -((-v)//1))


class Box:
    """Complex rectangle. Principal square root away from the negative axis."""

    def __init__(self, x, y=0):
        self.re, self.im = interval(x), interval(y)

    def __neg__(self):
        return Box(-self.re, -self.im)

    def conjugate(self):
        return Box(self.re, -self.im)

    def __add__(self, other):
        z = box(other)
        return Box(self.re + z.re, self.im + z.im)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        z = box(other)
        return Box(self.re*z.re - self.im*z.im, self.re*z.im + self.im*z.re)

    __rmul__ = __mul__

    def norm2(self):
        return self.re*self.re + self.im*self.im

    def __truediv__(self, other):
        z = box(other)
        return self * z.conjugate() * z.norm2().reciprocal()

    def root(self):
        assert self.re.l > 0 or self.im.h < 0 or self.im.l > 0
        a = ((self.norm2().root() + self.re)/2).root()
        return Box(a, self.im/(2*a))


def box(z):
    return z if isinstance(z, Box) else Box(z)


I = Box(0, 1)


def elliptic(z):
    """E(z). Three Landen steps, then 20 terms with an absolute tail bound."""
    t, factor = box(z), Box(1)
    for _ in range(3):
        u = (1-t).root()
        factor = 2*factor/(1+u)
        v = (1-u)/(1+u)
        t = v*v
    assert t.norm2().hi() <= Q(1, 16)
    tail = interval(Q(4, 3*4**20)).h
    error = Interval(-tail, tail)
    f = Box(error, error)
    # Add the rectangular error after the polynomial evaluation.
    polynomial = Box(0)
    for j in reversed(range(20)):
        polynomial = polynomial*t + Q(comb(2*j, j)**2, 16**j)
    return factor * (polynomial + f)


def inverse(z):
    return I*elliptic(1-z)/elliptic(z)


def delta2(u, v):
    return ((u-v)/(u-v.conjugate())).norm2()


def exp_lower(x):
    """Strict lower bound at every real x by the odd-degree Taylor sum."""
    assert isinstance(x, (int, Q)) and x
    return sum(Q(x)**j / factorial(j) for j in range(20))


def check_constants():
    def atan(x, n):
        return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))

    assert PI_LO < 16*atan(Q(1, 5), 6) - 4*atan(Q(1, 239), 3)
    assert PI_HI > 16*atan(Q(1, 5), 7) - 4*atan(Q(1, 239), 2)
    gamma = sum(Q(8*(-16)**k, factorial(k)*(4*k+1)) for k in range(49))
    gamma += Q(1, 8*2**16)
    assert gamma**4 / (4*PI_LO**2) < Q("4.38")

    two = interval(2).root()
    fourth = two.root()
    a0, a1, g = REGIMES[0]
    assert Q("2.19") * fourth.hi() < exp_lower(a0)
    r = (two-1)*(two-1)
    r1 = (elliptic(r) * elliptic(1-r)).re * PI_HI * (1-r) / two
    assert r1.hi() < Q("2.857")
    assert r1.hi() / two.lo() < exp_lower(a1)
    assert 1 + two.hi() < exp_lower(g)

    assert Q(".302")*exp_lower(REGIMES[1][2]) > 1
    a0, a1, g = REGIMES[2]
    k = Q("5.34")
    assert 1 + two.hi() < exp_lower(Q(".89"))
    assert k * fourth.hi() / 9 < exp_lower(a0)
    assert 2*k / (9*two.lo()) < exp_lower(a1)
    assert 1 + (4*k / PI_LO)**2 < exp_lower(2*g)


def maps(h):
    rad = (4*(1+h)*I - h*h).root()
    x = I/(1+h-h*I)
    u, v = [(h*I+s)/(2*(1+h)) for s in (rad, -rad)]
    return x, x.conjugate(), u, v, u.conjugate()


def mobius(points, c):
    x, y, z = points
    p = (y-z)/(y-x)
    value = p*(c-x)/(c-z)
    derivative = p*(x-z)/((c-z)*(c-z))
    return value, derivative


def radius(triple, c):
    z, derivative = mobius(triple, c)
    product = (elliptic(z).conjugate()*elliptic(1-z)).re
    return (2*PI_HI*product*(z*(1-z)).norm2().root()
            / derivative.norm2().root()).hi()


def lift(triple, c):
    return inverse(mobius(triple, c)[0])


def hole(triple, c, extra, s, log_bound):
    p = delta2(lift(triple, c), lift(triple, extra))
    assert 0 < p.lo() and p.hi() < s*s
    assert s*exp_lower(log_bound) > 1
    return 2*s*log_bound/(1-s*s)


def finite_case(h):
    a, b = h.numerator, h.denominator
    p, q, u, v, w = maps(h)
    first, second = (p, q, u), (u, v, w)
    r0 = radius(first, 0)
    r1 = radius(second, 1)
    if h == 1:
        r0 *= hole(first, 0, v, Q(".30"), Q("1.21"))
        r1 *= hole(second, 1, p, Q(".38"), Q(".97"))
    a0, a1, _ = REGIMES[1]
    two = interval(2).root()
    penalty = two.root().hi() if a % 2 == 0 else 1
    assert r0 * penalty / b < exp_lower(a0)
    assert r1 / ((a+b) * two.lo()) < exp_lower(a1)

    t, s = lift(second, 0), lift(second, 1)
    assert t.im.lo() > Q(".69") and s.im.lo() > Q(".98")
    diff = t.re - s.re
    assert diff.lo() > -1 and diff.hi() < 1
    gap = delta2(t, s).lo()
    assert gap > Q(".302")**2
    return (r0 * penalty / b, r1 / ((a+b) * two.lo()), gap)


def verify():
    if not __debug__:
        raise RuntimeError("Enable assertions for this check.")
    check_constants()
    results = [finite_case(Q(a, m-a)) for m in range(2, 9)
               for a in range(1, m) if gcd(a, m) == 1]
    print("Bare covering intervals", len(results), "reduced positive parameters")
    print("Upper bounds on R0 exp(-D0), R1 exp(-D1), lower bound on squared separation")
    values = [max(t[0] for t in results), max(t[1] for t in results),
              min(t[2] for t in results)]
    print(*[v//Q(1, 10**6) + (j < 2) for j, v in enumerate(values)], "per million")


if __name__ == "__main__":
    verify()

"""Exact control of the contour order in arXiv:2408.15403v2, Appendix A.

The optional --grid calculation is a floating quadrature diagnostic. Only
the interval tests and Koebe argument certify the extra inverse image.
"""

import cmath
import math
import sys
from fractions import Fraction as Q
from math import factorial, isqrt

from replay import pi_bounds

GRID = 2**96
RADII = list(map(Q, (".91", ".6188", ".55515", ".772")))
ANGLES = list(map(Q, (".07977", ".11543", ".03525", "-.0783")))


class Interval:
    """Closed rational interval with outward rounding to a dyadic grid."""

    def __init__(self, lo, hi=None):
        hi = lo if hi is None else hi
        self.lo = Q(math.floor(Q(lo)*GRID), GRID)
        self.hi = Q(math.ceil(Q(hi)*GRID), GRID)
        assert self.lo <= self.hi

    @staticmethod
    def cast(x):
        return x if isinstance(x, Interval) else Interval(x)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        b = self.cast(other)
        return Interval(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) + (-self)

    def __mul__(self, other):
        b = self.cast(other)
        products = [a*x for a in (self.lo,self.hi) for x in (b.lo,b.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = self.cast(other)
        assert b.lo*b.hi > 0
        return self * Interval(1/b.hi, 1/b.lo)

    def square(self):
        magnitude = max(-self.lo, self.hi)
        least = max(self.lo, -self.hi, 0)
        return Interval(least**2, magnitude**2)

    def sqrt(self):
        assert self.lo >= 0
        def floor_at_grid(endpoint):
            return isqrt((endpoint.numerator * GRID**2) // endpoint.denominator)
        return Interval(Q(floor_at_grid(self.lo), GRID),
                        Q(floor_at_grid(self.hi)+1, GRID))


class Rectangle:
    def __init__(self, real, imag=0):
        self.real = Interval.cast(real)
        self.imag = Interval.cast(imag)

    @staticmethod
    def cast(x):
        return x if isinstance(x, Rectangle) else Rectangle(x)

    def __neg__(self):
        return Rectangle(-self.real, -self.imag)

    def __add__(self, other):
        b = self.cast(other)
        return Rectangle(self.real+b.real, self.imag+b.imag)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) + (-self)

    def __mul__(self, other):
        b = self.cast(other)
        return Rectangle(self.real*b.real-self.imag*b.imag,
                         self.real*b.imag+self.imag*b.real)

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = self.cast(other)
        product = self * Rectangle(b.real, -b.imag)
        norm = b.real.square()+b.imag.square()
        return Rectangle(product.real/norm, product.imag/norm)

    def sqrt(self):
        modulus = (self.real.square()+self.imag.square()).sqrt()
        if self.real.hi < 0:
            imag = ((modulus-self.real)/2).sqrt()
            assert self.imag.lo > 0 or self.imag.hi < 0
            if self.imag.hi < 0:
                imag = -imag
            return Rectangle(self.imag/(2*imag), imag)
        real = ((modulus+self.real)/2).sqrt()
        assert real.lo > 0
        return Rectangle(real, self.imag/(2*real))


def cis(angle):
    """Taylor enclosure for exp(i angle), |angle| <= 1."""
    assert max(-angle.lo, angle.hi) <= 1
    power = Interval(1)
    real, imag = Interval(0), Interval(0)
    for j in range(20):
        term = power * Q((-1)**(j//2), factorial(j))
        if j % 2:
            imag = imag + term
        else:
            real = real + term
        power = power * angle
    error = Interval(-Q(1,factorial(20)), Q(1,factorial(20)))
    return Rectangle(real+error, imag+error)


def exp_positive(x):
    """Positive real exponential by scaling, Taylor remainder and squaring."""
    x = Interval.cast(x)
    assert 0 <= x.lo and x.hi < 16
    argument = x/16
    term = Interval(1)
    total = term
    for n in range(1, 30):
        term = term*argument/n
        total = total+term
    total = total+Interval(0, Q(2,factorial(30)))
    for _ in range(4):
        total = total.square()
    return total


def literal_point(pi):
    z = Rectangle(Q(-11,100), Q(57,100)) * Q(995,1000)
    for r, theta in zip(RADII, reversed(ANGLES)):
        a, b = (1+r)**2, (1-r)**2
        radicand = a-2*(1-6*r+r*r)*z+a*z*z
        z = (a*(1+z*z)-2*b*z+(1+r)*(z-1)*radicand.sqrt())/(8*r*z)
        z = z*cis(pi*(2*theta))
    s = -z
    c = Q(15,2)
    a = 1+c*c
    radical = a*a*(1+s)*(1+s)-16*c*c*s
    return -Q(77,100)*(a*(s-1)+radical.sqrt())/(2*(c*c-1))


def inside(interval, low, high):
    assert Q(low) < interval.lo <= interval.hi < Q(high)


def literal_certificate():
    pi = Interval(*pi_bounds())
    center = literal_point(pi)
    inside(center.real, "-.384", "-.383")
    inside(center.imag, ".115", ".117")

    lo, hi = Q(5418,10**8), Q(5419,10**8)
    # 1 <= product (1+q^k)^24 < exp(24q/(1-q)) <= 1/(1-24q/(1-q)).
    assert 256*lo/(1-24*lo/(1-lo)) < Q(1,72) < 256*hi*(1+24*hi)
    tlo, thi = Q(1563,1000), Q(1564,1000)
    assert hi*exp_positive(2*pi*tlo).hi < 1
    assert lo*exp_positive(2*pi*thi).lo > 1
    den_lo, den_hi = 1+4*tlo**2, 1+4*thi**2
    angle = pi/Interval(den_lo, den_hi)
    exponent = 2*pi*Interval(thi/den_hi, tlo/den_lo)
    second = -cis(-angle)/Rectangle(exp_positive(exponent))
    inside(second.real, "-.386", "-.384")
    inside(second.imag, ".114", ".117")
    distance_squared = (second.real-center.real).square()+(second.imag-center.imag).square()
    assert distance_squared.hi < Q(1,200)**2
    radius = Q(995,1000)*Q(77,100)*Q(221,229)
    for r in RADII:
        radius *= 4*r/(1+r)**2
    assert radius == Q(5448339453535586608000000000,8658833407565631122430056127)
    assert Q(11**2+57**2,100**2) < Q(3,5)**2
    assert hi < radius/4
    assert radius*(1-Q(3,5))**2/(4*(1+Q(3,5))**2) > Q(1,200)
    print("v2 literal contour: two distinct preimages of -1/72 certified")
    print("psi(-.11+.57i) in (-.384,-.383) + i(.115,.117); second q within 1/200")


def modular_absolute_bounds(q):
    """Bounds on |h(q)| for positive real q, with the product cut after m=4."""
    product = Q(256)*q
    for m in range(1, 5):
        product *= (1+q**m)**24
    tail_log = 24*q**5/(1-q)
    assert tail_log < 1
    return product, product/(1-tail_log)


def corrected_inverse(q, pi):
    """Inverse branch that must give a point in the disk for an interior q."""
    s = -q/Q(77,100)
    a, b = 1+Q(15,2)**2, Q(15,2)**2-1
    w = -s*(a+b*s)/(b+a*s)
    for radius, theta in reversed(list(zip(RADII, ANGLES))):
        s = w*cis(pi*(-2*theta))
        k = 4*radius/(1+radius)**2
        h = s/(k*(1-s)*(1-s))
        w = 2*h/(1+2*h+(1+4*h).sqrt())
    return w/Q(995,1000)


def corrected_certificate():
    pi = Interval(*pi_bounds())
    t_left = Q("1.56340192269611150694")
    t_right = Q("1.56340192269611150696")
    q_at_left = Interval(1)/exp_positive(2*pi*t_left)
    q_at_right = Interval(1)/exp_positive(2*pi*t_right)
    assert modular_absolute_bounds(q_at_left.lo)[0] > Q(1,72)
    assert modular_absolute_bounds(q_at_right.hi)[1] < Q(1,72)
    t = Interval(t_left, t_right)
    # For |c|>=4, d is a nonzero odd integer. For c=2 also exclude |d|>=7.
    assert 2*pi.hi*t.hi/(16*t.lo**2+1) < Q(1,4)
    assert 2*pi.hi*t.hi/(4*t.lo**2+49) < Q(1,4)
    assert Q(77,100)*exp_positive(Q(1,4)).hi < 1
    locations = []
    for d in (1, -1, 3, -3, 5, -5):
        den = d*d+4*t.square()
        angle = -d*pi/den
        q = -cis(angle)/Rectangle(exp_positive(2*pi*t/den))
        inverse = corrected_inverse(q, pi)
        radius = (inverse.real.square()+inverse.imag.square()).sqrt()
        # Even the smallest of the six moduli exceeds one by over .002.
        assert radius.lo > Q(1002,1000)
        lower = math.floor(radius.lo*10**6)
        upper = math.ceil(radius.hi*10**6)
        locations.append((d, lower, upper))
    print("Chicago contour inverse moduli at scale 10^6 (d, lower, upper):", locations)


def numerical_phi(z, angles):
    z *= .995
    for radius, theta in zip(RADII, angles):
        r = float(radius)
        # Inverse of k -> k/(1-k)^2 on the branch taking zero to zero.
        h = 4*r/(1+r)**2 * z/(1-z)**2
        z = 4*h/(1+cmath.sqrt(1+4*h))**2
        z *= cmath.exp(2j*math.pi*float(theta))
    s, c = -z, 7.5
    a = 1+c*c
    q = -.77*(a*(s-1)+cmath.sqrt(a*a*(1+s)**2-16*c*c*s))/(2*(c*c-1))
    product, power = 1+0j, q
    for _ in range(160):
        product *= 1+power
        power *= q
    return -256*q*product**24


def numerical_grid(n, angles):
    points = [numerical_phi(cmath.exp(2j*math.pi*j/n), angles) for j in range(n)]
    shifted = [numerical_phi(cmath.exp(2j*math.pi*(j+1/6)/n), angles) for j in range(n)]
    return math.fsum(math.fsum(math.log(abs(a-b)) for a in points) for b in shifted)/n**2


if __name__ == "__main__":
    literal_certificate()
    corrected_certificate()
    if "--grid" in sys.argv:
        for n in (256, 512, 1024):
            for name, angles in (("arXiv v2", ANGLES[::-1]), ("Chicago", ANGLES)):
                print(f"floating quadrature, {name}, n={n}: {numerical_grid(n, angles):.6f}")

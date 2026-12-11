"""Independently bound the two-radius rearrangement integral from CDT §13.

Uses the angle ordering in the corrected author-hosted Chicago manuscript,
Riemann maps A.1.1, A.3.1, A.4.2 and Theorem 6.0.2 of arXiv:2408.15403v2.
See the accompanying research note for the energy and discretization proof.
Run with Python 3.10+ and the standard library. Integer balls use Euclidean radii.
"""
from fractions import Fraction
from functools import lru_cache
from math import factorial, isqrt

UNIT = 1 << 76
MESH = 16384
CUT = 80
F = Fraction


def ceil_div(a, b):
    return -(-a // b)


class Ball:
    """Complex center (x + iy)/UNIT and enclosing radius err/UNIT."""

    __slots__ = ('x', 'y', 'err')

    def __init__(self, x, y=0, err=0):
        self.x, self.y, self.err = x, y, err

    def __neg__(self):
        return Ball(-self.x, -self.y, self.err)

    def __add__(self, other):
        return Ball(self.x + other.x, self.y + other.y, self.err + other.err)

    def __sub__(self, other):
        return self + -other

    def upper_norm(self):
        return 1 + isqrt(self.x*self.x + self.y*self.y)

    def __mul__(self, other):
        a, b = self, other
        x = (a.x*b.x - a.y*b.y) // UNIT
        y = (a.x*b.y + a.y*b.x) // UNIT
        spread = a.upper_norm()*b.err + b.upper_norm()*a.err + a.err*b.err
        return Ball(x, y, 2 + ceil_div(spread, UNIT))

    def __truediv__(self, other):
        a, b = self, other
        den = b.x*b.x + b.y*b.y
        lower = isqrt(den) - b.err
        assert lower > 0
        x = UNIT*(a.x*b.x + a.y*b.y) // den
        y = UNIT*(a.y*b.x - a.x*b.y) // den
        quotient_norm = isqrt(x*x + y*y) + 3
        return Ball(x, y, 2 + ceil_div(UNIT*a.err + quotient_norm*b.err, lower))

    def sqrt(self):
        # A center on positive y-axis is used once to obtain a root of unity.
        assert self.x > self.err or (self.x == self.err == 0 and self.y > 0)
        low = isqrt(self.x*self.x + self.y*self.y)
        x = isqrt((low + self.x)*UNIT // 2)
        assert x > 0
        y = self.y*UNIT // (2*x)
        rx = x*x - y*y - self.x*UNIT
        ry = 2*x*y - self.y*UNIT
        # |sqrt(z)-P| <= |z-P^2|/Re(P) on the branch with positive real part.
        rad = ceil_div(1 + isqrt(rx*rx + ry*ry) + self.err*UNIT, x)
        return Ball(x, y, rad)

    def conjugate(self):
        return Ball(self.x, -self.y, self.err)


def scalar(q):
    x, r = divmod(q.numerator*UNIT, q.denominator)
    return Ball(x, 0, int(bool(r)))


ONE = Ball(UNIT)
I = Ball(0, UNIT)
ZERO = Ball(0)


def exp_small(z):
    # All arguments here have modulus < 1, hence the remainder is <= 2/31!.
    assert z.upper_norm() + z.err < UNIT
    value, term = ONE, ONE
    for n in range(1, 31):
        term = term*z*scalar(F(1,n))
        value = value + term
    value.err += ceil_div(2*UNIT, factorial(31))
    return value


def arctan_bounds(q, n):
    mid = sum((-1)**j*q**(2*j+1)/(2*j+1) for j in range(n))
    end = mid + (-1)**n*q**(2*n+1)/(2*n+1)
    return min(mid,end), max(mid,end)


def rotation(turn):
    a,b = arctan_bounds(F(1,5), 24)
    c,d = arctan_bounds(F(1,239), 8)
    low,high = 16*a-4*d,16*b-4*c
    pi_ball = scalar(low)
    diff = scalar(high-low)
    pi_ball.err += diff.x + diff.err
    return exp_small(I*scalar(2*turn)*pi_ball)


def unit_phase(cosine):
    # exp(i arccos(cosine)) in the upper half-plane.
    c = scalar(cosine)
    s = scalar(1-cosine*cosine).sqrt()
    return c + I*s


class Slit:
    """Riemann map normalized by S/(1-S)^2 = k z/(1-z)^2."""
    def __init__(self, r, turn):
        self.k = 4*r/(1+r)**2
        self.phase = unit_phase(1-2*self.k)
        self.factor = scalar(4*self.k)*rotation(turn)

    def at(self, z):
        t = ((ONE-self.phase*z).sqrt() *
             (ONE-self.phase.conjugate()*z).sqrt())
        den = ONE-z+t
        return self.factor*z/(den*den)


RADII = (F(91,100), F(6188,10000), F(55515,100000), F(772,1000))
TURNS = (F(7977,100000), F(11543,100000), F(3525,100000), -F(783,10000))
SLITS = tuple(Slit(r,t) for r,t in zip(RADII,TURNS))
C = F(15,2)
LUNE_PHASE = unit_phase(8*C*C/(C*C+1)**2-1)
LUNE_FACTOR = scalar(-F(77,100)*2*(C*C-1)/(C*C+1))


def contour_q(z):
    for slit in SLITS:
        z = slit.at(z)
    z = -z
    t = ((ONE-LUNE_PHASE*z).sqrt() *
         (ONE-LUNE_PHASE.conjugate()*z).sqrt())
    return LUNE_FACTOR*z/(ONE-z+t)


R = F(77,100)
COEF = [F(0)]*(CUT+1)
for k in range(1,CUT+1):
    for j in range(k,CUT+1,k):
        COEF[j] += F(24*(-1)**(k+1),k)
FIXED_COEF = tuple(map(scalar, COEF))
LOG_TAIL = 24*R**(CUT+1)*((CUT+1)/(1-R) + R/(1-R)**2)


def scaled_unit_log_upper(num, den):
    """Upper bound for UNIT*log(num/den) when 1 <= num/den <= 2."""
    assert den <= num <= 2*den
    # Twice the odd atanh series with exact argument s <= 1/3. Round each
    # fixed-point product and quotient upwards and bound the remaining tail.
    s = ceil_div((num-den)*UNIT, num+den)
    square = ceil_div(s*s, UNIT)
    power = s
    total = 0
    for degree in range(1, 56, 2):
        total += ceil_div(2*power, degree)
        power = ceil_div(power*square, UNIT)
    return total + ceil_div(9*UNIT, 4*57*3**57)


LOG_TWO_UPPER = scaled_unit_log_upper(2, 1)


@lru_cache(maxsize=None)
def log_upper(bucket):
    num, den = 256*bucket, 1000000
    assert num >= den
    exponent = num.bit_length()-den.bit_length()
    if num < den << exponent:
        exponent -= 1
    return exponent*LOG_TWO_UPPER + scaled_unit_log_upper(num, den << exponent)


def sample_upper(z):
    q = contour_q(z)
    # Outward bucketing adds at most 10^(-6) to the modulus.
    bucket = ceil_div((q.upper_norm()+q.err)*1000000, UNIT)
    f = ZERO
    for c in reversed(FIXED_COEF):
        f = c + f*q
    return log_upper(bucket) + f.x + f.err + ceil_div(
        LOG_TAIL.numerator*UNIT, LOG_TAIL.denominator)


def energy_and_mesh():
    # For k>CUT the ratio of successive k^3 R^(2k) is <= 2/3.
    assert ((F(CUT+2,CUT+1))**3)*R**2 < F(2,3)
    energy = sum(k*c*c*R**(2*k) for k,c in enumerate(COEF))
    energy += 3*24**2*(CUT+1)**3*R**(2*(CUT+1))
    assert energy < 1800
    d = R*(C*C-1)/(C*C+1)
    for r in RADII:
        d *= 4*r/(1+r)**2
    assert d > F(3,5)
    # max_{n>=1} n r^(2n) <= 1/(2e log(1/r)) < 40 for r<=199/200.
    # Here log(200/199)>1/200, and e>5/2.
    # On both circles r>.6, so Koebe gives |q| > .6*.6/4 = .09.
    # L1 norm in angular radians of (log|h(q)|)' <= sqrt(40)(.77/.09 +sqrt(1800)) < 325.
    assert F(77,9) < F(43,5) and 1800 < F(85,2)**2
    assert 40*(F(43,5)+F(85,2))**2 < 325**2
    # The maximum of two draws changes by at most the sum of their two
    # cell errors. Centered cells give total error <= 2 pi*325/MESH.
    assert 2*F(22,7)*325 < 2048


def log_lower(value):
    # For value >= 1, the atanh series is positive and converges from below.
    ratio = (value-1)/(value+1)
    assert 0 <= ratio < 1
    return 2*sum(ratio**(2*j+1)/(2*j+1) for j in range(18))


def replay():
    energy_and_mesh()
    node_step = I
    for _ in range(MESH.bit_length()-3):
        node_step = node_step.sqrt()
    outer = scalar(F(199,200))
    inner = outer*exp_small(scalar(-F(1,2)))
    assert inner.x-inner.err > 3*UNIT//5
    node = ONE
    values = []
    for j in range(MESH):
        values.append((sample_upper(node*inner), 209))
        values.append((sample_upper(node*outer), 791))
        node = node*node_step
    weight, total = 0, 0
    for value, step in sorted(values):
        total += value*step*(2*weight+step)
        weight += step
    assert weight == 1000*MESH
    discrete = F(total, weight**2*UNIT)
    integral = discrete + F(2048,MESH)
    print("sorted mesh upper, times 10^6:", ceil_div(discrete.numerator*10**6,discrete.denominator))
    print("integral upper, times 10^6:", ceil_div(integral.numerator*10**6,integral.denominator))
    limit = F(11440630, 10**6)
    assert integral <= limit
    gamma = F(2926,1000)
    numerator = limit + gamma**2/28
    radius = 256 * F(5448339453535586608000000000,8658833407565631122430056127)
    # 128 is removed so that both log_lower evaluations converge rapidly.
    denominator = 7*log_lower(F(2)) + log_lower(radius/128) - F(16603,3920)
    assert numerator == F(11746397, 10**6)
    assert denominator > F(84644913, 10**8)
    rank_bound = numerator/denominator
    assert rank_bound < F(13877263,10**6) < 14
    print("rank bound, times 10^6:", ceil_div(rank_bound.numerator*10**6,rank_bound.denominator))


if __name__ == "__main__":
    replay()

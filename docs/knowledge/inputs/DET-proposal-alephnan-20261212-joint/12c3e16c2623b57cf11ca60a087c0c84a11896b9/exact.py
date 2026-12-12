"""Outward integer enclosures for complex numbers and polynomial coefficients."""

from fractions import Fraction as F
from math import comb

R = 1 << 220


class Ball:
    """Centre (x + i*y)/R and radius r/R in the sum norm."""

    __slots__ = ("r", "x", "y")

    def __init__(self, x, y=0, r=0):
        assert type(x) is int and type(y) is int and type(r) is int and r >= 0
        self.x, self.y, self.r = x, y, r

    def center(self):
        return Ball(self.x, self.y)

    def norm(self):
        return abs(self.x) + abs(self.y) + self.r

    def lower(self):
        return max(abs(self.x), abs(self.y)) - self.r

    def re(self):
        return Ball(self.x, 0, self.r)

    def im(self):
        return Ball(self.y, 0, self.r)

    def upper(self):
        return F(self.x + self.r, R)

    def low(self):
        return F(self.x - self.r, R)

    def __neg__(self):
        return Ball(-self.x, -self.y, self.r)

    def __add__(self, b):
        b = ball(b)
        return Ball(self.x + b.x, self.y + b.y, self.r + b.r)

    __radd__ = __add__

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, b):
        if type(b) is int:
            return Ball(self.x * b, self.y * b, self.r * abs(b))
        b = ball(b)
        re = self.x * b.x - self.y * b.y
        im = self.x * b.y + self.y * b.x
        err = self.r * b.norm() + (abs(self.x) + abs(self.y)) * b.r
        return Ball(re // R, im // R, (err + re % R + im % R + R - 1) // R)

    __rmul__ = __mul__

    def __truediv__(self, d):
        return self * (F(1) / d)

    def __pow__(self, k):
        assert isinstance(k, int) and k >= 0
        return ONE if k == 0 else self * (self ** (k - 1))

    def approx(self):
        return complex(self.x / R, self.y / R)

    def __repr__(self):
        return f"{self.approx()} ± {self.r / R:.2g}"


def ball(x):
    if isinstance(x, Ball):
        return x
    if type(x) is int:
        return Ball(R * x)
    a = F(x) * R
    return Ball(a.numerator // a.denominator, 0, int(a.denominator != 1))


ZERO = ball(0)
ONE = ball(1)
IM = Ball(0, R)


def divide(a, b):
    """Approximate quotient of centres. For constructing trial polynomials only."""
    d = b.x * b.x + b.y * b.y
    return Ball((a.x * b.x + a.y * b.y) * R // d, (a.y * b.x - a.x * b.y) * R // d)


def add(*args):
    out = [ZERO] * max(map(len, args))
    for p in args:
        for j, c in enumerate(p):
            out[j] += c
    return out


def mul(p, q):
    out = [ZERO] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x.norm():
            for j, y in enumerate(q):
                out[i + j] += x * y
    return out


def scale(p, c):
    c = ball(c)
    return [x * c for x in p]


def powers(p, n):
    result = [[ONE]]
    for _ in range(n):
        result.append(mul(result[-1], p))
    return result


def eval_at(p, t):
    ans = ZERO
    for x in reversed(p):
        ans = ans * t + x
    return ans


def change(p, x, d):
    """Substitute x+d*t in p."""
    x, d = ball(x), ball(d)
    new = [ZERO]
    for c in reversed(p):
        new = [v * x + w * d for v, w in zip(new + [ZERO], [ZERO] + new)]
        new[0] += c
    return new[:-1]


def norm(p):
    return sum(v.norm() for v in p)


def jet(q, z, y):
    """Q, Q_y, Q_z, Q_yy, Q_yz, Q_zz for a bivariate polynomial."""
    xx, yy = [z**i for i in range(8)], [y**i for i in range(5)]

    def diff(a, b):
        return sum(
            (
                c * comb(i, a) * comb(j, b) * yy[i - a] * xx[j - b]
                for i, p in enumerate(q)
                if i >= a
                for j, c in enumerate(p)
                if j >= b
            ),
            ZERO,
        )

    return (
        diff(0, 0),
        diff(1, 0),
        diff(0, 1),
        2 * diff(2, 0),
        diff(1, 1),
        2 * diff(0, 2),
    )

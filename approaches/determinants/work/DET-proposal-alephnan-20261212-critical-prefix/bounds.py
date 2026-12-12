"""Directed rational enclosures for the constants in proof.md."""

from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt


def floor_scaled(x, scale):
    return (x * scale).__floor__()


def decimal(x, digits):
    n = floor_scaled(x, 10**digits)
    return f"{n // 10**digits}.{n % 10**digits:0{digits}d}"


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F

    def __add__(self, other):
        if isinstance(other, Interval):
            return Interval(self.lo + other.lo, self.hi + other.hi)
        return self + Interval(other, other)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, value):
        if value < 0:
            return -self * (-value)
        return Interval(self.lo * value, self.hi * value)

    __rmul__ = __mul__

    def report(self, name, digits=10):
        assert 0 <= self.lo <= self.hi
        unit = F(1, 10**digits)
        print(f"{name:22s} [{decimal(self.lo, digits)}, {decimal(self.hi+unit, digits)}]")


def log_small(x):
    assert 1 <= x <= 2
    u = F(x - 1, x + 1)
    n = 32
    lower = sum(2 * u ** (2 * i + 1) / (2 * i + 1) for i in range(n))
    tail = 2 * u ** (2 * n + 1) / ((2 * n + 1) * (1 - u**2))
    scale = 10**22
    return Interval(F(floor_scaled(lower, scale), scale),
                    F(1 + floor_scaled(lower + tail, scale), scale))


def check():
    log2 = log_small(2)
    log3 = log_small(F(3, 2)) + log2
    z = F(2, 3)
    scale = 10**20
    root = isqrt(33 * scale**2)
    lo, hi = ((F(n, scale) - 1) / 8 for n in (root, root + 1))

    def g_at(t):
        return 2 * (log_small(F(1, 2 - 2 * t)) + log2) + z * log_small(1 + t / z)

    g = Interval(g_at(lo).lo, g_at(hi).hi)
    h = log3 - z * log2
    ell = F(8, 3) * log2 - log3
    omega = sum(
        (1/(k+F(1, 4)) - 1/(k+F(1, 3)) + 1/(k+F(3, 4)) - 1/(k+F(5, 6))) / 3
        for k in range(512)
    )
    assert omega > F(".43007")
    c = 4 + 4 * log2
    sigma = c + g - omega
    lam = c + ell - g - h - omega
    b = (10 - 2 * z) * log2
    for key, value in [
        ("log 2", log2), ("g(2/3)", g), ("h(2/3)", h), ("L(2/3)", ell),
        ("omega", Interval(omega, omega)), ("common sigma", c + g + h),
        ("common lambda", c + ell - g), ("sigma", sigma), ("lambda", lam),
        ("b", b), ("uniform product gain", 6 * log2 - 4)
    ]:
        value.report(key)
    assert sigma.hi < F("8.5650") and lam.hi < F("4.2334") and b.lo > F("6.0072")
    assert 6 * log2.lo > 4
    t, alpha, beta = F(".56375"), F("1.442"), F("3.387")
    terms = [sigma * t - alpha, 1 + lam * t, b * t, Interval(beta, beta)]
    for name, value in zip(("sigma*T-alpha", "1+lambda*T", "b*T", "beta"), terms):
        value.report(name)
    margin = min(x.lo for x in terms[2:]) - max(x.hi for x in terms[:2])
    assert margin > F(".000076")
    print("strict margin (1) >", decimal(margin, 9))


if __name__ == "__main__":
    check()

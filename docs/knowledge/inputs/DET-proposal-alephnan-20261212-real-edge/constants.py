"""Rational interval checks for the potential and height constants."""

from fractions import Fraction as Q
from math import isqrt

UNIT = 1 << 100


def near_log(x):
    """Floor bounds in UNIT units, for a rational x in [1,2]."""
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    t = Q((t * UNIT) // 1, UNIT)
    s = 0
    p = t
    for j in range(1, 80, 2):
        s += (2 * p * UNIT) // j
        p *= t * t
    # One unit per floor, three for rounding t and one for the tail.
    assert 2 * (Q(1, 3) ** 81) * UNIT < 1 - Q(1, 9)
    return s, s + 44


LOG2 = near_log(Q(2))


def ln(x):
    x = Q(x)
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / (Q(2) ** k)
    if y < 1:
        k -= 1
        y *= 2
    lo, hi = near_log(y)
    return (Q(lo + k * LOG2[k < 0], UNIT),
            Q(hi + k * LOG2[k >= 0], UNIT))


def show(bounds, places=8):
    """Require both bounds to round to the same printed decimal."""
    a, b = bounds
    assert a <= b
    scale = 10**places
    v = round(a * scale)
    assert v == round(b * scale)
    h, t = divmod(abs(v), scale)
    sign = '-' if v < 0 else ''
    return f'{sign}{h}.{t:0{places}d}'


def constants():
    # r = sqrt(1617/17), log((r+j)/(r-j)) decreases for 0<j<r.
    u = isqrt(1617 * UNIT**2 // 17)
    assert 17 * u * u < 1617 * UNIT**2 < 17 * (u + 1)**2
    D, G, Z, H, margin = [], [], [], [], []
    for side in [0, 1]:
        r = Q(u + 1 - side, UNIT)
        g = (9 * ln((r + 7) / (r - 7))[side]
             + 5 * ln((r + 1) / (r - 1))[side]) / 4
        d = (2 * ln(2)[side] + 27 * ln(Q(9, 2))[side]
             + 25 * ln(Q(6, 5))[side] - 6 * ln(Q(4, 3))[1 - side]) / 32
        h = (3 * ln(Q(9, 2))[side] + ln(Q(4, 3))[side]) / 4
        z = (5 * ln(Q(6, 5))[side] - 3 * ln(Q(4, 3))[1 - side]) / 4
        # D - U + (119/24) log 2 - 2 Lambda.
        m = d + Q(95, 24) * ln(2)[side] - Q(197, 48)
        G.append(g)
        D.append(d)
        Z.append(z)
        H.append(h)
        margin.append(m)

    assert Q(4320601, 10**6) < G[0] <= G[1] < Q(4320602, 10**6)
    assert H[1] < Q(6, 5) and Z[0] > Q(12, 1000)
    assert (1 + 2 * ln(2)[1]) / 4 < Q(3, 5)
    assert margin[0] > Q(4042625, 10**8) > Q(4, 99)
    assert 107 * Q(4, 99) > G[1]
    assert 189 * Q(4, 99) > 11 * ln(2)[1]
    q, t = Q(619, 25), Q(2193, 200)
    assert G[1] * q < 107 and t * q * ln(2)[1] < Q(941, 5)
    gap = margin[0] - 1 / q - (11 - t)**2 * ln(2)[1] / 24
    assert gap > Q(315, 10**8)
    assert Q(37, 8) * ln(2)[0] - Q(197, 96) > 1
    print("D", show(D), "gamma", show(G), "U(0)", show(H),
          "U(1/2)", show(Z), "conditional margin", show(margin, 10))


if __name__ == "__main__":
    constants()

"""Existence of the stride-128 curve and evaluation of its determinant rate."""

from exact import Ball, F, ball, eval_at, jet
from model import CAP, B, G, H, N, Q, S, certify, coords, gamma, quartic
from paths import path

ALPHA = F("-3.05482978078579546083611")
WIDTH = F("1e-23")
HALF = F(1, 2)


def log_two():
    s = sum(F(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(48))
    return ball(s) + Ball(0, 0, ball(F("1e-46")).norm())


def inside(v, lo, r):
    assert F(lo) < v.low() <= v.upper() < F(r), (v, lo, r)


def disc(q, x):
    e, d, c, b, a = [eval_at(row, ball(x)) for row in q]
    i = c * c - 3 * b * d + 12 * a * e
    j = 72 * a * c * e + 9 * b * c * d - 27 * a * d * d - 27 * b * b * e - 2 * c**3
    return (4 * i**3 - j**2) / 27


def cuts(v):
    q = quartic(v)
    c, d, z, y = coords(v)
    inside(c, ".7", ".8")
    inside(z.re(), "-.755", "-.754")
    inside(z.im(), ".984", ".985")
    for u, w in [(c, d), (z, y)]:
        _, _, _, yy, zy, zz = jet(q, u, w)
        assert yy.lower() > 0 and (yy * zz - zy**2).lower() > 0
    for i, w0 in enumerate((-4, 0, 1, 2, 4)):
        assert (jet(q, ball("-.95"), ball(w0))[0] * (-1) ** i).low() > 0
    brackets = [
        ("-6", "-5"),
        ("-.5", "-.4"),
        (".006", ".007"),
        (".9999", ".99995"),
        ("1.00001", "1.0001"),
        ("5", "6"),
    ]
    for i, (lo, r) in enumerate(brackets):
        sign = -1 if i in (2, 5) else 1
        assert (disc(q, lo) * sign).low() > 0 and (disc(q, r) * sign).upper() < 0
    print("Six simple real branch brackets", brackets)


def row_pair(q, eps, degree):
    values = []
    count = 0
    for a in (-2, 2):
        for k in (1, 3):
            x, y, _, n = path(q, a, k, eps, degree)
            count += n
            assert (y.im() * (k - 2)).low() > 0
            values.append(x)
    return values[0] - values[1], values[2] - values[3], count


def period(v):
    for sign in (-1, 1):
        point = certify(ALPHA + sign * WIDTH, 0, F("1e-47"))
        # Ensure the narrowly certified point is the one in the family box.
        for a, b in zip(point[1:], v[1:]):
            assert a.low() > b.low() and a.upper() < b.upper()
        first, last, count = row_pair(quartic(point), F("1e-24"), 18)
        p = first - last
        assert (p * sign).low() > 0
        print("Period endpoint", sign, p, "subintervals", count)


def rate(v):
    q = quartic(v)
    row, _, count = row_pair(q, F("2e-10"), 14)
    parts = {}
    values = {}
    for a, indices in [(HALF, (1, 2, 3, 4)), (0, (3, 4)), (1, (3, 4))]:
        for k in indices:
            x, y, mu, n = path(q, a, k)
            count += n
            if k == 4:
                inside(mu, "-.65", "-.64")
            elif k == 2:
                inside(mu, ".18", ".20")
            if a == HALF:
                assert (y.im() * (-1) ** k).low() > 0
                lo, hi = (-4, -3) if k <= 2 else (0, 1)
                inside(y.re(), lo, hi)
                values[k] = y
            parts[a, k] = x
    # Differences of the four constants, relative to l_3=0.
    two = log_two()
    l1 = -row + gamma * two
    l2 = l1 + parts[HALF, 1] - parts[HALF, 2] - 2 * gamma * two
    l4 = parts[HALF, 3] - parts[HALF, 4]
    total = (
        (N - G) * (l4 - l1 + two)
        + G * (l4 - l2)
        + CAP * parts[0, 3]
        + (CAP - B) * parts[0, 4]
        - (Q + H) * parts[1, 4]
        - H * parts[1, 3]
    )
    decay = -N * total / (2 * S**2)
    start = N * (parts[HALF, 1] - parts[HALF, 3] - row) / S
    print("Rate subintervals", count, "D", decay, "height at 1/2", start)
    assert decay.low() > F("6548.63082")
    return decay, start, values


def curve():
    v = certify(ALPHA, WIDTH, F("1e-20"))
    cuts(v)
    period(v)
    decay, start, values = rate(v)
    return v, decay, start, values

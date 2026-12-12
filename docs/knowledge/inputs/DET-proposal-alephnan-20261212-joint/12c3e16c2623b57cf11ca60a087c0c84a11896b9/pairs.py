"""Bounds on row and column factors for all pairs of contour points."""

from math import factorial, isqrt

from disk import A, B, HEIGHT, mag
from exact import ZERO, ONE, Ball, F, R, ball, eval_at
from paths import saddle


def lower_mag(x):
    return max(0, isqrt(x.x**2 + x.y**2) - x.r)


def ceil_sqrt(v):
    return 1 + isqrt((v.numerator * R * R) // v.denominator)


def weight(t, k):
    u = ((t + t * t / 3) ** 2).low()
    x = k * max(F(0), u)
    e = sum(x**j / factorial(j) for j in range(8))
    return R * e.denominator // e.numerator + 1


def conjugate(z):
    return Ball(z.x, -z.y, z.r)


def pairs(curve):
    tau, _, _ = saddle(curve)
    w, d1, d2, d3 = tau
    assert mag(A) < R and mag(B) * 5 < R
    lo = F(3, 500)
    mesh = 1200
    pts = []
    for j in range(-18 * mesh // 100, 18 * mesh // 100):
        t = ball(F(2 * j + 1, 2 * mesh)) + Ball(0, 0, ball(F(1, 2 * mesh)).norm())
        z = eval_at(tau, t)
        ell = 1 - lo
        den = F(lower_mag(z - lo) + lower_mag(z - 1), R) ** 2 - ell * ell
        step = (z - w) / HEIGHT
        assert mag(step) * 3 < R
        root = ZERO
        for _ in range(18):
            root = step * (ONE + root * (A + root * B))
        root += Ball(0, 0, R >> 18)
        norm2 = F(mag(root), R) ** 2
        assert norm2 < 1
        col = HEIGHT * (1 - norm2) * (1 - F(mag(B), R) * norm2)
        adj = F(mag(ONE + root * (A + root * B)), R)
        assert den > 0 and col > 0
        r = ceil_sqrt(ell / den)
        u = ceil_sqrt(ell * adj**2 / (den * col))
        pts.append((t, z, r, u, weight(t, 20), weight(t, 14)))
    y = [0] * 4
    for j, (t, z, r, u, e, f) in enumerate(pts):
        for s, w, bv, v, d, g in pts[: j + 1]:
            slope = d1 + d2 * (t + s) + d3 * (t * t + t * s + s * s)
            den = ONE + (t + s) / 3
            assert den.low() > 0
            same = mag(slope) ** 2 * u * v // ((den.x - den.r) ** 2 * R) + 1
            cross = mag(z - conjugate(w)) * r * bv // R**2 + 1
            y[0] = max(y[0], same)
            y[1] = max(y[1], cross)
            y[2] = max(y[2], same * e * d // R**2 + 1)
            y[3] = max(y[3], cross * f * g // R**2 + 1)
    assert all(y0 * 1000 <= R * b0 for y0, b0 in zip(y, [820, 290, 300, 211]))
    print("Pair upper bounds", [(10**6 * x + R - 1) // R for x in y])

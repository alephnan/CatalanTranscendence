"""Certify the column weight on a disk above the real axis."""

from math import isqrt

from contour import anti
from exact import (
    IM,
    ONE,
    ZERO,
    F,
    R,
    add,
    ball,
    comb,
    divide,
    eval_at,
    mul,
    powers,
    scale,
)
from model import N, S, coords, quartic
from paths import trial


def mag(c):
    return isqrt(c.x * c.x + c.y * c.y) + c.r + 1


def length(p):
    return sum(mag(c) for c in p)


def reciprocal(p, d):
    q = [divide(ONE, p[0])]
    for j in range(1, d + 1):
        rem = sum((x * y for x, y in zip(p[1:], reversed(q))), ZERO)
        q.append(-divide(rem, p[0]))
    return q


def shifted(q, v):
    args = [q[-1]]
    for j in range(3, -1, -1):
        args = [
            add(a, b)
            for a, b in zip([q[j]] + args, [mul(a, v) for a in args] + [[ZERO]])
        ]
    return args


def test(q, initial, err, degree=90):
    v = trial(q, initial, degree)
    p = shifted(q, v)
    inv = reciprocal(p[1], 130)
    residual = F(length(mul(inv, p[0])), R)
    linear = err * (1 - F(length(add([ONE], scale(mul(inv, p[1]), -1))), R))
    rest = sum(err**j * F(length(mul(inv, p[j])), R) for j in (2, 3, 4))
    print("Disk check", *[float(x) for x in (residual, linear, rest)], flush=True)
    assert residual + rest < linear
    return v


def charts(v, A, h):
    _, _, w, y = coords(v)
    z = powers([w, w * A + h], 7)
    b = powers([ONE, A], 7)
    raw = [
        add(*(scale(mul(z[j], b[7 - j]), c) for j, c in enumerate(p)))
        for p in quartic(v)
    ]
    node = []
    for i in range(5):
        p = [ZERO] * i + add(
            *(scale(raw[j], comb(j, i) * y ** (j - i)) for j in range(i, 5))
        )
        assert all(abs(c.x) + abs(c.y) <= c.r for c in p[:2])
        node.append(p[2:])
    return raw, node


def variation(poly, A, h, err, m=80, grid=768):
    a = F(mag(A), R)
    df = [h * (j + 1) * (-A) ** j for j in range(m)]
    derivative = mul(poly, df)
    integral = anti(derivative)
    best = F(-99)
    for j in range(-grid, grid + 1):
        u = (ball(grid * grid - j * j) + IM * (2 * grid * j)) / (grid * grid + j * j)
        for s in (-1, 1):
            best = max(best, eval_at(integral, s * u).upper())
    tail = h * a**m * (m + 1 - m * a) / (1 - a) ** 2
    correction = F(length(poly), R) * tail + 2 * err * h / (1 - a)
    bound = best + F(length(derivative), grid * R) + correction
    print("Disk variation", float(best), float(bound), float(bound * N / S))
    return bound


def disk(v, slopes):
    A, h = IM * F(4, 5) - F(3, 20), F(29, 25)
    _, _, _, y = coords(v)
    raw, node = charts(v, A, h)
    tangent = ball(F(-8, 5)) - IM * F(11, 10)
    u0 = divide(h * slopes[0], tangent)
    err = F(1, 10000)
    upper = test(node, u0, err)
    second = test(raw, slopes[2], err)
    # Identify both roots at u=0 by the enclosures from the cubic chart.
    assert mag(upper[0] * tangent - h * slopes[0]) < err * tangent.lower()
    assert mag(second[0] - slopes[2]) < err * R
    p = add(second, [-y], scale([ZERO] + upper, -1))
    bound = variation(p, A, h, err)
    assert N * bound / S < F("16.31")
    return bound

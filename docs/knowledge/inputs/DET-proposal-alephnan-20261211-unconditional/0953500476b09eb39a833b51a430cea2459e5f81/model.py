"""The four-sheet quartic and the continuous family through the two nodes."""

from arithmetic import LARGE, data
from exact import IM, ONE, ZERO, Ball, F, R, add, ball, jet, mul, powers, scale

N, B, Q, G, H, S, A, L, CAP = data(LARGE)
a1, a2, a3, b1, b2, bt, gamma = [F(v, N) for v in (A, 2 * H, CAP, B, Q, L, G)]
SEED = [
    "-3.054829780788367",
    "-3.086471321131741",
    "1.9499805653676578",
    "1.6256866875549636",
    "0.7324187762406954",
    "-2.7690227692229072",
    "-0.754670098710494",
    "0.9849282266821977",
    "0.5697852930732906",
    "0.48886661440457624",
]


def quartic(v):
    """Rows in ascending powers of y, each in ascending powers of z."""
    a0 = a3 * a3 + 2 * a3 * b1
    aend = 2 * a1 * bt + bt * bt
    a = a2 * a2 / 2 - 2 * a2 * b2 - a0 - aend - v[0]
    b0 = a3 * a3 * b1
    bend = -a1 * bt * bt
    b = -a2 * a2 * b2 / 2 - b0 - bend - v[1] - v[2]
    c0 = -(a2 - b2) * a3**3 + (a + a0) * a3**2 - (b + 2 * b0) * a3
    c2 = -((a2 - b2) * bt**3 + (v[0] + aend) * bt**2 + (v[2] + 2 * bend) * bt)
    n2 = [ball(a0), a, v[0], ball(aend)]
    n3 = [ball(b0), b, v[1], v[2], ball(bend)]
    n4 = [c0, v[3], c2]
    z = [ZERO, ONE]
    m = [-ONE, ONE]
    w = [ONE, ONE]
    zm = powers(mul(z, m), 3)
    common = mul(zm[2], w)
    third = mul(add(scale(m, 2 * a3 + b1), scale(z, -(a2 - b2))), common)
    return [n4, scale(n3, -1), mul(n2, zm[1]), third, mul(zm[3], w)]


def diffq():
    blank = [ZERO] * 4
    q0 = quartic(blank)
    result = []
    for j in range(1, 4):
        v = blank[:]
        v[j] = ONE
        result.append([add(p, scale(q, -1)) for p, q in zip(quartic(v), q0)])
    return result


DIFF = diffq()


def coords(v):
    return v[4], v[5], v[6] + IM * v[7], v[8] + IM * v[9]


def system(v, with_derivative=True):
    """Nine real residuals and the Jacobian in v[1:] at fixed v[0]."""
    q = quartic(v)
    c, d, z, y = coords(v)
    out = []
    rows = []
    for u, w, real in ((c, d, True), (z, y, False)):
        f, fy, fx, fyy, fxy, fxx = jet(q, u, w)
        out += [f.re(), fy.re(), fx.re()]
        if not real:
            out += [f.im(), fy.im(), fx.im()]
        if with_derivative:
            columns = [jet(qj, u, w)[:3] for qj in DIFF]
            dx = (fx, fxy, fxx)
            dy = (fy, fyy, fxy)
            null = (ZERO,) * 3
            if real:
                columns.extend([dx, dy, null, null, null, null])
            else:
                columns.extend(
                    [null, null, dx, [IM * r for r in dx], dy, [IM * r for r in dy]]
                )
            rows += [[c.re() for c in row] for row in zip(*columns)]
            if not real:
                rows += [[c.im() for c in row] for row in zip(*columns)]
    return out, rows


def invert(matrix):
    """Candidate inverse only. Its error is checked below."""
    m = [
        [float(x.x / R) for x in a] + [float(j == i) for j in range(9)]
        for i, a in enumerate(matrix)
    ]
    for j in range(9):
        k = max(range(j, 9), key=lambda k: abs(m[k][j]))
        m[j], m[k] = m[k], m[j]
        m[j] = [x / m[j][j] for x in m[j]]
        for i in range(9):
            if i != j:
                m[i] = [x - m[i][j] * y for x, y in zip(m[i], m[j])]
    return [[ball(x) for x in row[9:]] for row in m]


def matvec(m, v):
    return [sum((a * b for a, b in zip(row, v)), ZERO) for row in m]


def vector(alpha):
    v = [ball(x).center() for x in SEED]
    v[0] = ball(alpha).center()
    inv = invert(system(v)[1])
    for _ in range(6):
        dz = matvec(inv, system(v, False)[0])
        v[1:] = [(x - y).center() for x, y in zip(v[1:], dz)]
    return v, inv


def certify(alpha, width, radius):
    """Uniform contraction in the last nine coordinates."""
    v, inv = vector(alpha)
    v[0] = ball(alpha) + Ball(0, 0, ball(width).norm())
    err = matvec(inv, system(v, False)[0])
    radius = ball(radius).norm()
    box = [v[0]] + [c + Ball(0, 0, radius) for c in v[1:]]
    jac = system(box)[1]
    rem = [
        [c - int(i == j) for i, c in enumerate(matvec(inv, col))]
        for j, col in enumerate(zip(*jac))
    ]
    contraction = max(sum(c.norm() for c in row) for row in zip(*rem))
    assert contraction * 2 < R
    assert R * max(c.norm() for c in err) < radius * (R - contraction)
    return box

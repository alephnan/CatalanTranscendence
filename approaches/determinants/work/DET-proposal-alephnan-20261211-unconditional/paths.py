"""Polynomial charts and certified continuation of one root of a quartic."""

from exact import (
    IM,
    ONE,
    ZERO,
    Ball,
    F,
    R,
    add,
    ball,
    change,
    comb,
    divide,
    eval_at,
    mul,
    norm,
    powers,
    scale,
)
from model import a1, b1, b2, bt, coords, quartic


def divide_one_minus(p):
    """Remove a known exact factor 1-t."""
    r = []
    v = ZERO
    for c in p:
        v += c
        r.append(v)
    assert abs(v.x) + abs(v.y) <= v.r
    return r[:-1]


def vertical(q, a, nu, r):
    """Polynomial for the regularised derivative on z=a+i(1-t)/t."""
    T = [ZERO, ONE]
    M = [ONE, -ONE]
    Z = powers([IM, a - IM], 7)
    U = powers(M, 4)
    B = powers([ball(nu), ball(r - nu)], 4)
    C = powers(scale(mul(T, M), -1), 4)
    out = [[ZERO] for _ in range(5)]
    for i, row in enumerate(q):
        # t^3 (1-t)^4 times Q_i(z) [t / (i(1-t))]^i
        p = add(*([ZERO] * (3 + i - j) + scale(Z[j], c) for j, c in enumerate(row)))
        p = scale(mul(p, U[4 - i]), (-IM) ** i)
        for k in range(i + 1):
            out[k] = add(out[k], scale(mul(mul(p, B[i - k]), C[k]), comb(i, k)))
    for k, p in enumerate(out):
        low = 2 if nu == -bt else 1
        assert all(abs(c.x) + abs(c.y) <= c.r for c in p[:low])
        p = p[low:]
        for _ in range(4):
            p = divide_one_minus(p)
        out[k] = p
    return out


def saddle(v):
    """The raw quartic on the cubic and the node chart y=y_*+t*w."""
    _, _, z, y = coords(v)
    tau = [
        z,
        ball(F(-8, 5)) - IM * F(11, 10),
        -4 * z - F(9, 10),
        ball(F(3, 5)) + IM * F(22, 5),
    ]
    Z = powers(tau, 7)
    P = [add(*(scale(Z[j], c) for j, c in enumerate(row))) for row in quartic(v)]
    node = []
    for i in range(5):
        p = [ZERO] * i + add(
            *(scale(P[j], comb(j, i) * y ** (j - i)) for j in range(i, 5))
        )
        assert all(abs(c.x) + abs(c.y) <= c.r for c in p[:2])
        node.append(p[2:])
    return tau, P, node


def root(p, guess):
    """Trial centre at the midpoint. Every returned guess is verified later."""
    y = guess.center()
    dp = [p[j] * j for j in range(1, len(p))]
    for _ in range(12):
        val = eval_at(p, y)
        slope = eval_at(dp, y)
        z = divide(val, slope)
        y -= z
        if z.norm() < R // 10**45:
            break
    return y


def trial(p, guess, degree):
    """Truncated formal solution as a candidate polynomial."""
    w = root([s[0].center() for s in p], guess)
    result = [[pwr[0].center()] for pwr in powers([w], 4)]
    deriv = [ZERO] + [i * result[i - 1][0] for i in range(1, 5)]
    slope = sum((p[i][0] * deriv[i] for i in range(1, 5)), ZERO)
    for k in range(1, degree + 1):
        result[0].append(ZERO)
        result[1].append(ZERO)
        for i in range(2, 5):
            x = sum((a * b for a, b in zip(result[1], reversed(result[i - 1]))), ZERO)
            result[i].append(x.center())
        val = sum(
            (a * b for i in range(5) for a, b in zip(p[i], reversed(result[i]))), ZERO
        )
        step = -divide(val, slope)
        for i in range(1, 5):
            result[i][-1] = (result[i][-1] + deriv[i] * step).center()
    return result[1]


def certified(p, v, radius):
    """Rouché inequalities on the two concentric circles."""
    args = [p[-1]]
    for j in range(3, -1, -1):
        low = [p[j]] + args
        high = [mul(a, v) for a in args] + [[ZERO]]
        args = [add(a, b) for a, b in zip(low, high)]
    d = args[1][0].lower() - norm(args[1][1:])
    if d <= 0:
        return False
    s0, s2, s3, s4 = map(norm, (args[0], args[2], args[3], args[4]))
    for r in (radius, 8 * radius):
        if d * r * R**3 <= s0 * R**4 + s2 * r * r * R**2 + s3 * r**3 * R + s4 * r**4:
            return False
    return True


def integral(p):
    return sum((2 * c / (j + 1) for j, c in enumerate(p) if not j % 2), ZERO)


def follow(charts, initial, left, right, eps, degree, minimum=0):
    """Trace several independent charts on a common partition of [left,right]."""
    radius = ball(eps).norm()
    pieces = []

    def step(lo, hi, guesses, depth):
        mid = (lo + hi) / 2
        d = (hi - lo) / 2
        if depth >= minimum:
            values = []
            for q, w in zip(charts, guesses):
                p = [change(row, mid, d) for row in q]
                v = trial(p, w, degree)
                if not certified(p, v, radius):
                    break
                if (eval_at(v, -ONE) - w).norm() >= 3 * radius:
                    break
                values.append(v)
            if len(values) == len(charts):
                pieces.append((mid, d, values))
                return [eval_at(v, ONE) for v in values]
        if depth >= 27:
            raise ArithmeticError(
                (
                    lo,
                    hi,
                    len(values),
                    w,
                    v[0],
                    eval_at(v, -ONE),
                    radius / R,
                    "endpoint",
                    float((eval_at(v, -ONE) - w).norm() / R),
                )
            )
        ws = step(lo, mid, guesses, depth + 1)
        return step(mid, hi, ws, depth + 1)

    starts = [
        root([eval_at(p, ball(left)) for p in chart], w)
        for chart, w in zip(charts, initial)
    ]
    step(left, right, starts, 0)
    return pieces


def seed(anchor, sheet):
    starts = {
        -2: {1: ".144", 3: ".144"},
        2: {1: ".017", 3: ".017"},
        F(1, 2): {1: "-3.2", 2: "-3.2", 3: ".257", 4: ".257"},
    }
    imag = {
        -2: {1: "-.248", 3: ".248"},
        2: {1: "-.297", 3: ".297"},
        F(1, 2): {1: "-.096", 2: ".096", 3: "-1.892", 4: "1.892"},
    }
    return ball(starts[anchor][sheet]) + IM * ball(imag[anchor][sheet])


PATH_EPS = F("2e-10")


def path(q, a, k, eps=PATH_EPS, degree=14):
    nu = [None, -a1, -bt, F(0), -bt][k]
    r = F(0)
    if k == 4:
        r = {0: -b1, 1: -b2}.get(a, F(0))
    ps = vertical(q, a, nu, r)
    w = ball(nu) - IM * seed(a, k) if a not in (0, 1) else ZERO
    data = follow([ps], [w], F(1), F(0), eps, degree)
    err = Ball(0, 0, 2 * ball(eps).norm())
    end = eval_at(data[0][2][0], -ONE) + err
    start = eval_at(data[-1][2][0], ONE) + err
    y = IM * (end - nu + r)
    mu = start.im() + a * nu
    value = sum((-d * integral(v) for _, d, (v,) in data), ZERO) + err
    return value.re(), y, mu, len(data)

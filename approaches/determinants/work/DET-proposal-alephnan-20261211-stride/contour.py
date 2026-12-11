"""Uniform estimates of both height functions along the cubic."""

from curve import HALF
from exact import ONE, ZERO, Ball, F, R, add, ball, change, eval_at, mul, norm, scale
from model import N, S, coords
from paths import follow, integral, saddle, seed


def upper(p):
    return p[0].upper() + F(norm(p[1:]), R)


def anti(p):
    return [ZERO] + [c / (i + 1) for i, c in enumerate(p)]


def contour(v, start):
    tau, raw, node = saddle(v)
    _, _, _, y = coords(v)
    initial = [-2 * (seed(HALF, k) - y) for k in (1, 4)] + [seed(HALF, 2)]
    eps = F("1e-8")
    pieces = follow([node, node, raw], initial, -HALF, HALF, eps, 14, minimum=5)
    dt = [j * c for j, c in enumerate(tau)][1:]
    heights = [start, start]
    pts = []
    r = ball(eps).norm()
    err = Ball(0, 0, 2 * r)
    K = F(N, S)
    curv = []
    for j, (mid, d, (u1, u4, y2)) in enumerate(pieces):
        t = [ball(mid), ball(d)]
        if j == 0:
            for k, p in [(1, u1), (4, u4), (2, y2)]:
                a = eval_at(p, -ONE) + err
                if k != 2:
                    a = y - a / 2
                assert (a.im() * (-1) ** k).low() > 0
                assert (a.re() + 2).upper() < 0 if k <= 2 else (a.re() + 2).low() > 0
        if mid + d == 0:
            hnode = [eval_at(p, ONE) + err for p in (u1, u4, y2)]
            assert (hnode[0] - hnode[1]).lower() > 0 and (hnode[2] - y).lower() > 0
        dz = change(dt, mid, d)
        radial = scale(mul(add(u1, scale(u4, -1)), dz), K)
        du = mul(t, radial)
        dw = scale(mul(add(y2, [-y], scale(mul(t, u4), -1)), dz), K)
        # Radius for the actual derivative on this piece, in the t parameter.
        uncertainty = 2 * K * F(r, R) * F(norm(dz), R)
        tops = []
        for i, f in enumerate((du, dw)):
            real = [x.re() for x in f]
            p = anti(scale(real, d))
            q = add(p, [heights[i] - eval_at(p, -ONE)])
            tops.append(upper(q) + 2 * d * uncertainty)
            cost = Ball(0, 0, ball(2 * d * uncertainty).norm())
            heights[i] += d * integral(real) + cost
        if mid + d == 0:
            M = heights[0]
            margin = heights[0] - heights[1]
        if abs(mid) - d < F(18, 100):
            # H'_1(t)/t + 2a*(1+t/3)(1+2t/3)
            real = [x.re() for x in radial]
            factors = change([ONE, ONE, ball(F(2, 9))], mid, d)
            curv.append(upper(add(real, scale(factors, F("107")))) + uncertainty)
        pts.append((mid, d, tops))
    others = max(
        max(tops[0] if abs(mid) + d > F(18, 100) else 0, tops[1])
        for mid, d, tops in pts
    )
    print(
        "Cubic pieces",
        len(pts),
        "maximum",
        M,
        "lens margin",
        margin,
        "outside gap",
        float(M.low() - others),
        "curvature test",
        float(max(curv)),
    )
    assert max(curv) < 0 and M.low() - others > F("1.15")
    assert M.upper() < F("266.07372") and margin.low() > F("16.31")
    print("Node slopes and second sheet", hnode)
    return M, margin, hnode

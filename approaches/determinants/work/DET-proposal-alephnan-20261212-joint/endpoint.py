"""Bounds for the two Puiseux branches and the ordinary sheet near one."""

from math import comb
from exact import F, R, ZERO
from model import a2, a3, quartic

ROOT_RADIUS = F(17, 10000)
RADIUS = ROOT_RADIUS**2
PHASE = F("5.72")


def shift(pol):
    return [
        sum((u * comb(i, j) for i, u in enumerate(pol[j:], j)), ZERO)
        for j in range(len(pol))
    ]


def endpoint(v):
    # Row j of A is the coefficient of y^j in P(1+w,y).
    A = [shift(row) for row in quartic(v)]
    assert RADIUS < F("1e-5")
    # Rouché for y_3 on |y|=1000.
    left = A[1][0].low() * 1000
    right = sum(
        F(x.norm(), R) * RADIUS**i * 1000**j
        for j, row in enumerate(A)
        for i, x in enumerate(row)
        if (j, i) != (1, 0)
    )
    assert right < F(".2128") < F(".4752") < left
    a = a2 / 2
    assert a - (1000 + a3) * RADIUS > F(".06")
    # (J7a) on both detours of radius R/4. Here log(4) > 1.
    assert 2 * RADIUS * (1000 + a3 / (1 - RADIUS)) < a - F(".06")
    # Replace w by u^2 and y by a/u^2+V/u.
    coeff = {}
    for j, row in enumerate(A):
        for i, x in enumerate(row):
            for m in range(j + 1):
                index = (2 * (i - j) + m, m)
                val = x * (comb(j, m) * a ** (j - m))
                coeff[index] = coeff.get(index, ZERO) + val
    for (i, m), x in coeff.items():
        if i < 0 or (i == 0 and m not in (0, 2)):
            assert abs(x.x) + abs(x.y) <= x.r  # exact zeros by the double-root identity
    c, b = coeff[0, 2], -coeff[0, 0]
    lo, hi, slope = F("2.703"), F("2.704"), 180
    assert c.low() > F(".01591")
    assert c.upper() * lo**2 < b.low() < b.upper() < c.low() * hi**2
    # Rouché about each of the two limiting roots, dividing by |u|.
    bound = hi + slope * ROOT_RADIUS
    d = c.low() * slope * (2 * lo - slope * ROOT_RADIUS)
    e = sum(
        F(x.norm(), R) * ROOT_RADIUS ** (i - 1) * bound**m
        for (i, m), x in coeff.items()
        if i > 0
    )
    assert e < F("13.947") < F("14.608") < d and slope * ROOT_RADIUS < lo
    assert 2 * hi + ROOT_RADIUS * (slope + a3 / (1 - RADIUS)) < PHASE
    print("Endpoint Rouché tests", float(right), float(left), float(e), float(d))

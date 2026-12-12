"""Exact bounds and finite derivative checks for the conditional slit estimate."""

from fractions import Fraction as F
from math import comb


def margins():
    """Keep the phase reserve in (J5) and charge the two fixed detours."""
    r = F(17, 10000)
    R = r * r
    h, q, b, a3 = (F(u, 7424) for u in (490, 405, 1118, 10113))
    nu = F(3, 50)
    tau0 = r * (2 * F("2.704") + r * (180 + a3 / (1 - R)))
    margin = r * F("5.72") - tau0
    loss = F(150, 7424 * 4095)
    assert loss < F(5, 10**6) < F(6, 10**6) < margin
    assert nu * 7424 > 2 * 149
    assert h - 2 * R * (1000 + a3 / (1 - R)) > nu
    assert b + F(10113, 6 * 7424) < 1
    assert margin == F(121088570717, 19333277460000000)
    assert loss == F(5, 1013376)
    assert margin - loss == F(47725091153, 35904658140000000) > F(1, 10**6)
    assert h - nu - 2 * R * (1000 + a3 / (1 - R)) == F(41427658687, 193332774600000)

    # Consequences of the J5 majorants checked by endpoint.py in replay.py.
    ext = F(11, 10)
    delta = ext * R - R
    assert ext * R < F(1, 10**5)
    assert F(".2128") < F(".4752") * F(450, 1000)
    assert F(".2128") * ext**7 < F(".4752")
    assert F("1.05")**2 > ext
    vmax = F("2.704") + 180 * r
    err = F("13.947") * r * F("1.05")**10 * (4 / vmax)**4
    assert err < F(".121") < F(".138") < F(".01591") * (16 - F("2.704")**2)
    assert 450 + 360 + 2 * a3 / (1 - R) < 813
    assert 1000 + 8 / r + 2 * a3 / (1 - ext * R) < 5710
    assert delta * (h / (ext * R) - 4 / r - 1000) > F(".005")
    assert delta * (q / (ext * R) - 5710 - 1000 - b / (1 - ext * R)) > F(".003")
    assert 2 * R * (450 + a3 / (1 - R)) < F(".0027")
    assert 2 * R * (450 + 813 + (a3 + b) / (1 - R)) < F(".0074")

    # The last local order and the earlier-scale counterexample.
    assert 16**149 * F(3, 16)**490 * 8**2 < 1
    assert 74 * 2 + 1 <= 149 < 405 < 490 < 74 * 7 - 1
    assert F(490 * 7 + 2, 6 * 7424 * 16383) == F(143, 30406848) < F(5, 10**6)


def differentiate(poly, m, j):
    """Advance the coefficients in 1, log, log^2 after removing y^(m-j)."""
    a, b, c = poly
    return (((m-j)*a+b)/(j+1), ((m-j)*b+2*c)/(j+1), (m-j)*c/(j+1))


def log_derivatives():
    cases = 0
    for m in (1, 2, 5, 74, 149, 490, 980, 2940, 3430, 3435):
        linear = (F(0), F(1), F(0))
        quadratic = (F(0), F(0), F(1))
        u = v = F(0)
        for j in range(m + 1):
            z = comb(m, j)
            assert linear == (z * u, z, 0)
            assert quadratic == (z * (u * u - v), 2 * z * u, z)
            cases += 2
            if j == m:
                break
            linear = differentiate(linear, m, j)
            quadratic = differentiate(quadratic, m, j)
            u += F(1, m - j)
            v += F(1, (m - j)**2)
    return cases


if __name__ == "__main__":
    margins()
    count = log_derivatives()
    assert count == 23032
    print("Uniform endpoint constants and", count, "logarithmic derivatives checked.")

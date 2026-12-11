"""Run all finite certificates and print descriptive controls and samples."""

from math import lgamma, log, pi

from arithmetic import BASE, LARGE, STRIDE32, dyadic, integrate, pole_cost
from contour import contour
from curve import curve, log_two
from disk import disk
from exact import Ball, F, ball
from model import G, N, S
from pairs import pairs

D = F("6548.63082")
LAMBDA = F("6489.82164")
RHO = F("266.07372")
DELTA = F("1.15")
COST = F("0.11913")
DEGREE = F(N - G, S)
A0 = F("53.5")
FINE = (F(".300"), F(".211"))
COARSE = (F(".82"), F(".29"))


def logarithm(x):
    """For 1<=x<2 the atanh argument is at most 1/3."""
    assert type(x) is F and x > 0
    power = 0
    while x < 1:
        x *= 2
        power -= 1
    while x >= 2:
        x /= 2
        power += 1
    t = (x - 1) / (x + 1)
    s = sum(2 * t ** (2 * i + 1) / (2 * i + 1) for i in range(48))
    return power * log_two() + ball(s) + Ball(0, 0, ball(F("1e-46")).norm())


def tangents():
    # The coarse bound has its maximum on the indicated edge.
    a, c = COARSE
    x = F(1, 5)
    ell = logarithm(c)
    assert a * 58 < 2 * A0
    assert (DELTA + x * (logarithm(a * x / (2 * A0)) - 1)).upper() < 0
    y = F(".112")

    def f(t):
        return t * t * (logarithm(a * t / (2 * A0)) / 2 - F(3, 4))

    val = DELTA * (x + y) + f(x) + f(y) + x * y * ell
    slope = DELTA + y * (logarithm(a * y / (2 * A0)) - 1) + x * ell
    coarse = max((val + slope * (b - y)).upper() for b in (0, x))
    # Strict concavity and symmetry on the small square.
    a, c = FINE
    assert (logarithm(a * x / (2 * F("46.7")))).upper() < -7
    assert logarithm(c).low() > -2 and logarithm(c).upper() < -1
    t = F(".1091")
    effective = A0 - 34 * t
    u = logarithm(a * c * t / (2 * effective))
    val = 2 * DELTA * t + t * t * (u - F(3, 2))
    slope = 2 * DELTA + 2 * t * (u - 1) + 34 * t * t / effective
    fine = max((val + slope * (b - t)).upper() for b in (0, x))
    assert coarse < F(".11781") and fine < COST
    print("Coarse and fine tangent upper bounds", float(coarse), float(fine))


def content():
    # Omission below the cutoff can only lower the saving.
    for design, limit in [(BASE, 2), (STRIDE32, 3), (LARGE, 24)]:
        gain, count = integrate(design, limit)
        pole, dyad = pole_cost(design), dyadic(design)
        bound = pole - gain + dyad * log_two().upper()
        if design == BASE:
            assert pole == F(199367, 32) and dyad == 366 and gain > F("22.7554")
        if design == STRIDE32:
            assert bound < F("6491.4")
        if design == LARGE:
            assert dyad == F(49120457, 131072) and pole == F(409795057, 65536)
            assert gain > F("22.9180779") and bound < LAMBDA
        print(
            "Stride",
            design[-1],
            "cutoff",
            limit,
            "lines",
            count,
            "saving",
            float(gain),
            "log clearing",
            float(bound),
        )


def control():
    old = 53 * F("278.376313578") / (F("54.68745") - 4 * 53 * F("0.00000029"))
    base = F(211, 4) * F("265.483") / F("58.600231")
    previous = F(211, 4) * F("264.383") / F("58.487231")
    assert old < F("269.787") and base < 239 and previous < F("238.45")
    print(
        "Controls v7, G239, stride-four alternation",
        *(round(float(x), 9) for x in (old, base, previous)),
    )
    assert DEGREE == F(1687, 32)
    gap = D - LAMBDA - COST
    ratio = DEGREE * (RHO - DELTA) / gap
    assert gap == F("58.69005") and ratio == F(11173157891, 46952040)
    assert ratio < F("237.97")
    print("Normalized gap", gap, "threshold", ratio, float(ratio))
    print("N k finite Gaussian cost coefficient clearing")
    # These sample columns are numerical displays only.
    a, c = FINE
    for n in (4096, 16384, 65536):
        k = round(F(".1091") * n)
        scale = A0 * n - 34 * k
        term = (
            2 * float(DELTA) * k * n
            + k * (k - 1) * log(a)
            + k * k * log(c)
            + k * log(pi)
            - k * k * log(scale)
            - k * (k - 1) * log(2)
            + 2 * sum(lgamma(j + 1) for j in range(1, k + 1))
        )
        print(n, k, f"{term / n**2:.8f}", f"{lgamma(DEGREE * n + 1) / n**2:.8f}")


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    control()
    content()
    v, decay, start, _ = curve()
    assert decay.low() > D
    height, margin, slopes = contour(v, start)
    assert height.upper() < RHO
    assert disk(v, slopes) * N / S < margin.low()
    pairs(v)
    tangents()
    print("All finite assertions passed. The analytic and arithmetic arguments are in the proof notes.")


if __name__ == "__main__":
    run()

"""Check the exact threshold, path, energy and normalization of the split family."""
from fractions import Fraction as F
from math import lgamma

from arithmetic import BASE, KAPPA, LARGE, data, dyadic, integrate, pole_cost
from surface import integrals, upper


def check():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    n, b, q, g, h, stride, start, length, cap = data(LARGE)
    assert (n, b, q, g, h, stride, KAPPA) == (7424, 1113, 380, 673, 483, 128, 90)
    assert (start, length, cap, cap + q) == (2839, 8917, 10073, 10453)
    assert n == 58*stride and 0 < KAPPA < min(g, h) and 2*g < n
    assert g+h <= length and 2*b < cap
    assert n+q-g+h == 7614 and cap-7614 == start-q

    # Source-rate comparisons. Only the last design enters the proof.
    v7 = 53*F("278.376313578")/(F("54.68745")-4*53*F(".00000029"))
    g239 = F(211, 4)*F("265.483")/F("58.600231")
    assert 269 < v7 < 270 and 238 < g239 < 239
    print("v7 and G239 rates, times 1e6 rounded down", v7*10**6//1, g239*10**6//1)
    assert pole_cost(BASE) == F(199367, 32) and dyadic(BASE) == 366
    assert integrate(BASE, 2)[0] > F("22.7554")

    d = F(n-g-KAPPA, stride)
    assert d == F(6661, 128)
    content = F("7420.06894")
    gain, pieces = integrate(LARGE, 24, KAPPA)
    odd, two = pole_cost(LARGE), dyadic(LARGE, KAPPA)
    assert gain > F("29.4946030") and pieces == 15313
    assert odd == F(203990935, 32768) and two == F(28937839, 16384)
    assert odd-gain+two*integrals()[2] < content
    print("Odd before saving, dyadic coefficient", odd, two)
    print("Pieces and saving scaled by 1e9, rounded down", pieces, gain*10**9//1)

    decay, spread = upper()
    D = F("7481.5015")
    rho = F("264.85874")
    assert decay > D and spread <= F("4.566520") < rho/58 == F("4.56653")
    eta = D-content
    ratio = d*rho/eta
    assert eta == F("61.43256") and ratio == F(88211203357, 393168384)
    assert ratio < F("224.36")
    print("Decay per N^2 scaled by 1e6, rounded down", decay*10**6//1)
    print("Degree rate, radius rate, normalized gap", d, rho, eta)
    print("Threshold and strict upper bound", ratio, "224.36")

    # Indicative finite rates with just the added factorial cost.
    print("N degree log(degree!)/N^2 threshold-with-factorial")
    for N in (4096, 16384, 65536):
        deg = d*N
        assert deg.denominator == 1
        extra = lgamma(int(deg)+1)/N**2
        print(N, int(deg), f"{extra:.8f}", f"{float(d*rho)/(float(eta)-extra):.8f}")


if __name__ == "__main__":
    check()

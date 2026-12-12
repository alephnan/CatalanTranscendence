"""Exact bounds for the negative nominal order pencil. Python 3.10+."""
from fractions import Fraction as F
from math import lgamma

from arithmetic import BASE, KAPPA, SHAPE, POLE_ORDER, data, dyadic, integrate, pole_cost
from surface import integrals, upper


def check():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    n, b, q, g, h, stride, start, length, cap = data(SHAPE)
    assert (n, b, q, g, h, stride, KAPPA, POLE_ORDER) == (56, 7, 2, 6, -1, 1, -4, 9)
    assert (start, length, cap, cap + q) == (21, 65, 70, 72)
    assert abs(KAPPA) <= g and 2*g+2 <= n and 0 <= g+h <= length and 0 < 2*b < cap
    assert n+q-g+h == 51 and cap-51 == start-q
    assert cap-start > 4*POLE_ORDER and cap+q+POLE_ORDER == 81
    assert h+KAPPA+POLE_ORDER == 4 and h-KAPPA == 3
    assert 2*h+POLE_ORDER+3*q == 13 and 3*POLE_ORDER == 27
    assert (cap*2-b+start+2*length+13+27) == 4*81

    # Source-rate controls. Only SHAPE enters the theorem.
    v7 = 53*F("278.376313578")/(F("54.68745")-4*53*F(".00000029"))
    g239 = F(211, 4)*F("265.483")/F("58.600231")
    prior = F(3457, 64)*F("264.85874")/F("109.18289")
    assert 269 < v7 < 270 and 238 < g239 < 239 and 131 < prior < F("131.033")
    print("v7, G239 and #184, times 1e6 rounded down",
          *(x*10**6//1 for x in (v7, g239, prior)))
    assert pole_cost(BASE) == F(199367, 32) and dyadic(BASE) == 366
    assert integrate(BASE, 2)[0] > F("22.7554")

    d = n-g-KAPPA
    assert d == 54
    content = F("6312.29968")
    gain, count = integrate(SHAPE, 1, KAPPA, POLE_ORDER)
    odd, two = pole_cost(SHAPE), dyadic(SHAPE, KAPPA)
    assert count == 442 and F("46.8722068") < gain < F("46.8722069")
    assert odd == 5336 and two == F(11809, 8)
    assert odd-gain+two*integrals()[2] < content
    print("Odd before saving, dyadic coefficient", odd, two)
    print("Pieces and saving scaled by 1e9, rounded down", count, gain*10**9//1)

    decay, spread = upper()
    D = F("6458.45611")
    rho = F("249.37808")
    assert decay > D and spread == F("4.453172") < rho/56 == F("4.45318")
    eta = D-content
    ratio = d*rho/eta
    assert eta == F("146.15643") and ratio == F(64125792, 695983)
    assert ratio < F("92.138")
    print("Decay per N^2 scaled by 1e6, rounded down", decay*10**6//1)
    print("Degree rate, radius rate, normalized gap", d, rho, eta)
    print("Threshold and strict upper bound", ratio, "92.138")

    # Diagnostic finite rates including the factorial cost only.
    print("N degree log(degree!)/N^2 threshold-with-factorial")
    for N in (4096, 16384, 65536):
        deg = d*N
        extra = lgamma(deg+1)/N**2
        print(N, deg, f"{extra:.8f}", f"{float(d*rho)/(float(eta)-extra):.8f}")


if __name__ == "__main__":
    check()

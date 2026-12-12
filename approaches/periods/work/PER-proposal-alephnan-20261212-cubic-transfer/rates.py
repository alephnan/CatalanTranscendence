"""Rational enclosures for the logarithms in the Fricke rate check."""

from fractions import Fraction as Q
from math import isqrt


def pair(x):
    return x, x


def scale(k, x):
    return tuple(sorted((k*x[0], k*x[1])))


def add(*xs):
    return tuple(sum(v) for v in zip(*xs))


def ratio(x, y):
    assert min(x) > 0 and min(y) > 0
    return x[0]/y[1], x[1]/y[0]


def log_unit(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    value = sum(2*z**i/i for i in range(1, 32, 2))
    return value, value+2*z**33/(33*(1-z*z))


LOG2 = log_unit(Q(2))


def log_one(x):
    x = Q(x)
    assert x > 0
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < Q(2)**k:
        k -= 1
    return add(scale(k, LOG2), log_unit(x*Q(2)**(-k)))


def log_values(*xs):
    return log_one(min(xs))[0], log_one(max(xs))[1]


def sqrt_bounds(n):
    d = 10**24
    k = isqrt(n*d*d)
    return Q(k, d), Q(k+1, d)


def stationary(poly, k, digits):
    lower, upper = Q(k, 10**digits), Q(k+1, 10**digits)
    assert poly(lower)*poly(upper) < 0
    return lower, upper


def display(name, x):
    """Outward 10-place truncation rather than floating-point rounding."""
    n = 10**10
    a = (x[0]*n)//1
    b = -((-x[1]*n)//1)
    assert b-a < 10
    print(f"{name:<16} [{a/n:.10f}, {b/n:.10f}]")


def fricke_bounds():
    def poly(x):
        a, b = 1-6*x, 1-6*x+x*x
        return 59*a*b-30*x*b+x*a*(2*x-6)

    def log_filter(pts):
        return scale(Q(1, 66), add(
            scale(59, log_values(*pts)),
            scale(5, log_values(*(abs(1-6*t) for t in pts))),
            log_values(*(abs(1-6*t+t*t) for t in pts))))

    roots = [stationary(poly, k, 15) for k in
             (151857335876225, 170915737303484, 5740358239951603)]
    a, b = sqrt_bounds(2)
    assert 0 < roots[0][0] < roots[0][1] < Q(1, 6) < roots[1][0]
    assert roots[1][1] < 3-2*b < 3-2*a < 4 < roots[2][0] < roots[2][1] < 3+2*a
    logs = [log_filter(r) for r in roots]
    assert logs[1][1] < logs[0][0] < logs[0][1] < 0 < logs[2][0]
    A, tau = logs[2], scale(-1, logs[0])
    mu, v = scale(Q(127, 66), LOG2), scale(Q(59, 33), LOG2)
    cross = 2*(Q(7, 66)*sum(Q(1, i) for i in range(1, 9))+Q(1, 9))
    for i, x in enumerate(logs):
        display(f"stationary {i+1}", x)
    gamma = compare("Fricke", A, tau, mu, v, cross)
    assert gamma[2][0] > Q(13834, 10**5)
    assert gamma[3][1] < Q(35805, 10**4)
    assert gamma[4][1] < Q(25881, 1000)
    assert gamma[5][0] > Q(582, 100000)
    assert gamma[6][0] > Q(44, 100)
    assert gamma[7][1] < Q(17171, 10000)

    unfiltered = log_values(3+2*a, 3+2*b)
    compare("adjacent", unfiltered, unfiltered, scale(2, LOG2), scale(2, LOG2), Q(0))
    three = scale(Q(1, 3), add(unfiltered, scale(4, LOG2), pair(Q(3, 2))))
    display("adjacent H3 min", three)
    assert three[0] > unfiltered[1]

    simple = scale(Q(11, 10), unfiltered)
    simple_tau = scale(Q(-1, 10), add(scale(9, log_one(Q(3, 20))), scale(-1, log_one(10))))
    assert simple_tau[1] < simple[0]
    simple_cross = 2*(sum(Q(1, i) for i in range(1, 10))+1)/10
    compare("binomial", simple, simple_tau, scale(Q(19, 10), LOG2),
            scale(Q(9, 5), LOG2), simple_cross)
    return tau, unfiltered


def compare(name, A, tau, mu, v, cross):
    H = scale(Q(1, 4), add(A, tau, mu, pair(Q(2))))
    delta = add(tau, scale(-1, H))
    height = add(A, H)
    first = scale(Q(1, 3), add(A, mu, pair(Q(2))))
    gaps = (add(pair(2-cross), delta, scale(-1, mu)), add(v, pair(-cross)))
    assert gaps[0][0] > 0 and gaps[1][0] > 0
    values = (A, tau, delta, height, ratio(height, delta), *gaps, first)
    print(name)
    for tag, x in zip(("A", "tau", "delta", "A+H", "(A+H)/delta", "d gap",
                       "Q gap", "zero bound", "H", "mu", "v", "kappa"),
                      (*values, H, mu, v, pair(cross))):
        display(tag, x)
    return values


def cubic_comparison():
    """Only substitute the numerical parameters of #142 in the volume formulas."""
    a, b = sqrt_bounds(3)
    roots = [stationary(lambda t: 2400*t*t-822*t+70, k, 14)
             for k in (15860500757875, 18389499242124)]
    pts = roots+[(3*a-5, 3*b-5)]
    assert 0 < roots[0][0] < roots[0][1] < Q(1, 6) < roots[1][0]
    assert roots[1][1] < pts[2][0] < pts[2][1] < Q(1, 5)

    def size(pts):
        return scale(Q(1, 80), add(scale(70, log_values(*(abs(t) for t in pts))),
              scale(8, log_values(*(abs(1+5*t) for t in pts))),
              scale(2, log_values(*(abs(1+6*t) for t in pts)))))

    logs = [size([-t for t in x]) for x in pts]
    assert logs[1][0] > max(logs[0][1], logs[2][1])
    compare("cubic benchmark", size((5+3*a, 5+3*b)), scale(-1, logs[1]),
            scale(Q(39, 80), LOG2), scale(Q(21, 16), LOG2),
            (1+sum(Q(1, i) for i in range(1, 8)))/4)


if __name__ == "__main__":
    fricke_bounds()
    cubic_comparison()

"""Rational rate comparisons. Decimal display is for orientation."""

from fractions import Fraction as Q
from math import isqrt, log


def log_bounds(u, v, terms=60):
    """Bounds for log x on [u,v] contained in [1,4]."""
    assert 1 <= u <= v <= 4

    def partial(x):
        t = (x - 1) / (x + 1)
        low = sum(2 * t**(2*j+1)/(2*j+1) for j in range(terms))
        return low, low + 2*t**(2*terms+1)/((2*terms+1)*(1-t*t))

    return partial(Q(u))[0], partial(Q(v))[1]


C = Q("5.268")
log2low, log2high = log_bounds(2, 2)
log3low, log3high = log_bounds(3, 3)
assert Q(".693147") < log2low < log2high < Q(".693148")
assert Q("1.098612") < log3low < log3high < Q("1.098613")
assert Q("1.7320508")**2 < 3 < Q("1.7320509")**2
assert 4*log_bounds(Q("3.7320508"), Q("3.7320509"))[1] < C
assert 5*log2low > Q(8, 3)+log2high
assert 4*log3high-2*(Q(8,3)+log2low)+Q(35,6)*log2high < Q("1.72")
assert 2*(Q(8,3)+log2low)-Q(5,3)*log2high-Q(5,3) > Q("3.89")


def rates(rho, other, cap, kappa):
    def real(r):
        t = r/C
        return 2*log3low*(2*t-t*t)

    cost = Q(8, 3)+log2high
    a = real(rho)-cost+(5-(10-cap)**2/24)*log2low
    coeff = Q(5, 6)-kappa/6-kappa**2/24
    b = real(other)-cost+min(coeff*log2low, coeff*log2high)
    return a, b


def rank_loss(n, d):
    # Case h=2, degree and shift at most d.
    w = 2*d
    t = 4*w+d
    return w+6*d+2+6*(1+t*n.bit_length())+11*d+2


def display(*values):
    return " ".join(f"{float(x):.9f}" for x in values)


def design(which, data):
    rho, kap, a, b, m, margin1, margin2 = map(Q, data)
    m = int(m)
    first, second = rates(rho, C, Q(10), kap)
    delta = a+b-Q(".01")
    s = rho+C+10*log2high-delta
    kernel = (first-a)/(rho+10*log2high-a)
    row = (second-b-s/m)/(C-b)
    assert kernel-Q(3,m) > margin1 and row-Q(3,4*m) > margin2
    if which == "II":
        assert kap*log2low-rho+delta > Q(".009")
        assert Q("1.013")*(rho-delta)-delta < kap*log2low
        assert Q("1.93")*(rho-delta)-delta < kap*log2low+Q(10,3)
        assert rho+10*log2high-a+Q(".005") < Q("8.6")
        assert Q("8.6")+4+(2+kap)*log2high < Q("17.7")
    print(which, "A B J K S", display(first, second, kernel-Q(3,m), row-Q(3,4*m), s))
    for n in (10**12, 10**14, 10**16):
        d = isqrt(n//(4*m))
        size = (2*d+1)**2
        remaining1 = kernel-Q(3*size+rank_loss(n, 2*d), n)
        remaining2 = (second-b-s*size/n)/(C-b)-Q(3*(d+1)**2+rank_loss(n, d), n)
        norm = .005-(log(16*n*size)+2*d*log(n))/n
        assert remaining1 > 0 and remaining2 > 0 and norm > .004
        print(n, d, display(remaining1, remaining2, norm))


def auxiliary(data):
    r, other, cap, kappa, a, b, g, beta, bound = map(Q, data)
    first, second = rates(r, other, cap, kappa)
    h = r+other+cap*log2high-a-b-g
    assert first > a and second > b and a+b > beta
    assert r-a-b+beta < 2*g+kappa*log2low
    assert h < bound*beta
    print("Auxiliary", int(bound), "margins and H/beta",
          display(first-a, second-b, a+b-beta, 2*g+kappa*log2low-r+a+b-beta, h/beta))


if __name__ == "__main__":
    design("I", ("5.268", "1/8", "1.88", "-.87", 80, ".00350", ".00110"))
    design("II", ("3.67", "21/4", "2.07", "-2.02", 1000, ".0006", ".0015"))
    auxiliary(("2.287", "5.17", "9.7", "3.3", "1.59694", "-1.28153", 0, ".31532", 44))
    auxiliary(("4.58", "4.67", "8.1", "1.8", "2.15", "-.92", "5/3", "1.22", 10))

"""Rational rate comparisons. Decimal display is for orientation."""

from fractions import Fraction as Q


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

h = Q(1, 128)
Lambda = Q(8, 3)+log2high


def check_support(t, gain, r, ell, a, required):
    t, gain, r, ell, a, required = map(Q, (t, gain, r, ell, a, required))
    x = (2+ell)/12
    assert 1-t <= x <= t
    local = 5*x*x+(1-x)**2+ell*(t-x)
    assert local > 0
    saving = 0
    if t < 1:
        assert t <= Q(2, 3) and ell == 12*t-2
        saving = 2*(1-t*t)-(1-t)*h+Q(3, 2)*(Q(2, 3)-t)**2
    rate = gain-Lambda+saving+local*log2low
    net = rate-(2*t-1)*a
    height = r+ell*log2high-a
    if r == Q("1.6"):
        first = Q(".9655")
        assert gain-Q(8, 3)+(local-1)*log2high-a < 0
        assert 4*first-h > height+a
        assert 4*Q(".959")-h > height
        net = rate-(2*first-1)*a
    elif t == 1:
        c, y, beta = Q("1.002"), Q(".945"), Q("2.19")
        assert 4*y-c*h > c*height-a
        assert 4*y-h > r-a
        assert beta-a < Q(5, 3)-h and 2*beta > height
    assert net > required
    print(str(t), *(f"{float(v):.9f}" for v in (local, saving, rate, net, height)))


def benchmark():
    r, kap, a, b, m = map(Q, ("3.67", "21/4", "2.11", "-2.02", 800))
    f = Q("2.039")-Lambda+5*log2low
    g = 2*log3low-Lambda+(Q(5, 6)-kap/6-kap*kap/24)*log2high
    delta = a+b-Q(".01")
    cost = r+C+10*log2high-delta
    j = (f-a)/(r+10*log2high-a)-3/m
    k = (g-b-cost/m)/(C-b)-3/(4*m)
    assert delta == Q(".08") and kap*log2low > r-delta
    assert j > Q(".00035") and k > Q(".0008")
    prev = 2*log3high*(2*r/C-(r/C)**2)-Q(8, 3)+4*log2high
    assert prev-a < 3*(r+10*log2low-a)/m
    print("benchmark A B J K", *(f"{float(v):.9f}" for v in (f, g, j, k)))


if __name__ == "__main__":
    print("support B saving A corrected_count H")
    check_support("4/7", ".750", "2.11", "34/7", ".035", ".0013")
    check_support("7/12", ".765", "2.11", "5", ".17", ".003")
    check_support("5/8", ".822", "2.11", "11/2", ".51", ".004")
    check_support("2/3", ".884", "2.11", "6", ".73", ".006")
    check_support("1", "1.233", "1.6", "13/4", ".0247", ".00001")
    check_support("1", "1.505", "2.11", "4", ".56", ".011")
    benchmark()

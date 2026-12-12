"""Exact rate and Taylor-row controls. Python 3.10+, no dependencies."""
from fractions import Fraction as Q
from functools import cache
from math import factorial, fsum, gcd, isqrt, lcm, log

import bare
import covering

REGIMES = (
    (Q(".70"), Q(".17"), Q("1.22")),
    (Q(0), Q(".36"), Q(1)),
    (Q(".70"), Q("-.05"), Q("1.32")),
)


COVERS = bare.REGIMES


def log_upper(q):
    assert 1 < q <= 4
    t = (q-1)/(q+1)
    return (covering.log_lower(q, 22)
            + 2*t**45/(45*(1-t**2)))


def cubic_control():
    weights = (1, -11, 111, 312, -312)
    assert sum((i+1)*c for i, c in enumerate(weights)) == 0
    assert sum(weights) == 101
    assert 11**3 - 12*11**2 + 10*11 - 1 < 0
    s, t = (a**3 - 3*12*10 + 3 for a in (12, 10))
    assert (s, t) == (1371, 643)
    norm = 2 + s*s - 2*t + t*t - 2*s
    assert norm == 2289064
    def below_exp(x, a):
        # Bound exp(a) from above with the first omitted term
        # and a geometric tail.
        return x > (sum(a**i/factorial(i) for i in range(80))
                    + a**80/factorial(80)/(1-a/81))
    assert below_exp(norm, 6*Q('2.44'))
    c = Q(10**7+1)
    assert below_exp(c*Q('1.4142'), Q('16.46'))
    assert below_exp(2*11**3*c/9/Q('1.19'), Q('21.63'))
    assert Q('1.19')**4 > 2
    assert below_exp(c*Q('1.4142')*2/9, Q('14.96'))
    print("Delay 3 weight sum and pole norm", sum(weights), norm)


def radii():
    root2 = Q("1.4142")
    assert root2**2 < 2
    r = 4/(1+root2)
    a = log_upper(Q(2))
    b = log_upper(r)
    c = log_upper(Q(4))
    lo = covering.log_lower(Q(2), 10)
    assert a < Q(".70") and b-lo/2 < Q(".17")
    assert c-3*lo/2 < Q(".36")
    assert c-covering.log_lower(Q(3), 10)-lo/2 < Q("-.05")
    for rad, (_, _, g) in zip((r, 1, 2), REGIMES):
        assert 2*sum(g**(2*j)/factorial(2*j) for j in range(1, 5)) > rad


def area(m, x):
    return sum((x**2-max(Q(0), x-j)**2)/j for j in range(1, m+1))


def test(m, x, y, rates):
    a, b, g = rates
    charge = 2*area(m, x)+area(m, y)+Q(m == 1, 2)*y**2
    gain = a*x**2 + b*y**2 + 2*g*x*y
    gap = Q(2, 25) if rates in REGIMES else Q(1, 100)
    return charge-gain-gap*(x*x+y*y)


def quadratic_checks():
    count = 0
    for rates in REGIMES+COVERS:
        margins = []
        for m in range(1, 5):
            for i in range(m+1):
                # Parameter u = x-i on this interval, 0 <= u <= 1.
                def f(u):
                    return test(m, i+u, m+1-i-u, rates)
                left, mid, right = (f(x) for x in (Q(0), Q(1, 2), Q(1)))
                a = 2*(left+right-2*mid)
                b = right-left-a
                margins += [left, right]
                if a > 0 and 0 < -b < 2*a:
                    u = -b/(2*a)
                    margins.append(left-b**2/(4*a))
                    assert f(u) == margins[-1]
                count += 1
        print("Direct regime", *(str(x) for x in rates), "minimum slack", min(margins))
        assert min(margins) > 0
    assert count == 84
    print("Unit intervals", count)


def add(a, b, sign=1):
    return [(a[i] if i < len(a) else 0) + sign*(b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def mul(a, b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def div(a, b, n):
    out = []
    for i in range(n):
        t = a[i] if i < len(a) else 0
        for k in range(1, min(i+1, len(b))):
            t -= b[k]*out[i-k]
        out.append(Q(t, b[0]))
    return out


def diff(a):
    return [j*x for j, x in enumerate(a) if j]


def integral(a):
    return [Q(0)]+[Q(x, j+1) for j, x in enumerate(a)]


def arctan(a, b, n):
    # Positive-degree coefficients of arctan(a/b).
    num = add(mul(diff(a), b), mul(a, diff(b)), -1)
    den = add(mul(a, a), mul(b, b))
    return integral(div(num, den, n))


@cache
def germs(H, c, n):
    x = [c, 1]
    d = [1+H*c, H]
    num = [c*(1+H), 1+H]
    l = arctan(x, [1], n)
    k = arctan(num, d, n)
    j = arctan(mul(x, num), d, n)
    xder = add(add(l, j, -1), div(add(k, j, -1), d, n+1))
    assert xder[0] == 0
    out = integral(xder[1:] if c == 0 else div(xder, x, n))
    if c == 1:
        assert out[1] == 0
    return out


def odd_poles():
    count = 0
    ramified = 0
    for H in (Q(0), Q(1), Q(2), Q(1, 2), Q(10**7)):
        a = germs(H, 0, 200)
        b = germs(H, 1, 200)
        if H == 0:
            def chi(j):
                return (j % 2)*(-1)**(j//2)
            for j in range(1, 201):
                assert a[j] == 2*Q(chi(j), j*j)-(Q(chi(j//2), (j//2)**2) if not j%2 else 0)
        for p in range(3, 101, 2):
            if any(p % d == 0 for d in range(2, isqrt(p)+1)):
                continue
            if not all(v % p for v in (H.denominator, (H+1).numerator, (H+2).numerator)):
                continue
            assert all(v.denominator % p for v in a[:p]+b[:p])
            assert a[p].denominator % p**2 == b[2*p].denominator % p**2 == 0
            assert a[p].denominator % p**3 and b[2*p].denominator % p**3
            assert b[p+1].denominator % p == 0
            assert all(v.denominator % p**2 for v in b[:2*p])
            # Compose at 0 with t^2 and at 1 with 1-(1-t)^3.
            # Both substitutions fix both marks. Use sparse powers
            # so the test also checks the integral intermediate orders.
            if p < 50:
                a2 = [a[j//2] if not j % 2 else Q(0) for j in range(2*p+1)]
                b3 = [b[j//3] if not j % 3 else Q(0) for j in range(6*p+1)]
                def first(values, d):
                    return next(i for i, v in enumerate(values) if v.denominator % d == 0)
                assert first(a2, p**2) == first(a2, p) == 2*p
                assert first(b3, p**2) == 6*p
                assert first(b3, p) in (3*p, 3*(p+1))
                ramified += 1
            count += 1
    print("Prime and parameter pairs at both centers", count)
    print("Ramified first-pole checks at both centers", ramified)


def primitive_log(row):
    # Rational logarithm argument, reduced by the gcd of the integral row.
    d = lcm(*(x.denominator for x in row))
    return Q(d, gcd(*(int(d*x) for x in row)))


def finite(H, c, N, k, m):
    # Shifts by 0 or 1 are unimodular in the full rectangular basis.
    # Use (x-c)^i, and subtract the shift before taking powers.
    f = germs(H, c, k)
    powers = [[Q(1)]+[Q(0)]*k]
    for _ in range(m):
        powers.append(mul(powers[-1], f)[:k+1])
    d = Q(1)
    for j in range(k):
        row = [p[j-i] for p in powers for i in range(min(j+1, N))]
        d *= primitive_log(row)
    return d


def controls():
    print("N m k0 k1 twice primitive row cost / N^2, relaxed gain / N^2")
    for N in (24, 48, 96, 384, 768, 1536):
        for m in ((1, 2) if N <= 96 else (1,)):
            k0 = N if m == 1 else (957*N+500)//1000
            k1 = (m+1)*N-k0
            if m == 1:
                # Each row has a unit polynomial entry and the prefix
                # of one germ, so individual primitive cost is its lcm.
                terms = []
                for c in (0, 1):
                    d = 1
                    for v in germs(Q(0), c, N)[:N]:
                        d = lcm(d, v.denominator)
                        terms.append(log(d))
                lc = fsum(terms)
            else:
                cost = finite(Q(0), 0, N, k0, m)*finite(Q(0), 1, N, k1, m)
                assert cost > 1
                lc = log(cost.numerator)-log(cost.denominator)
            a, b, g = REGIMES[0]
            gain = a*k0**2+Q(".51")*k1**2+2*g*k0*k1
            print(N, m, k0, k1, f"{2*lc/N**2:.7f}", f"{float(gain/N**2):.7f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    covering.verify()
    bare.verify()
    cubic_control()
    radii()
    quadratic_checks()
    odd_poles()
    controls()

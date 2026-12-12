"""Supplementary exact checks for the logarithmic reductions."""
from fractions import Fraction as Q
from math import gcd, isqrt, lcm
from replay import (prime_vector, poly, evaluate, combine, solve, forms,
                    row, differences, values, small, adjust, controls, enclosure,
                    exp_interval, rate, log_range)


POLES = (-80, -24, -15)
BASIS = [prime_vector(Q(c-1, c)) for c in POLES]


def adjust_logs(n, form, target):
    b = list(form)
    t = exp_interval(Q(799*n, 1000))[0]
    x = [u-Q(v)*t for u, v in zip(form[2:5], target)]
    coeff = list(solve(list(zip(*BASIS)), [x])[0])
    rho = Q(4708, 1000)
    bound = 0
    for _ in range(16):
        for j, c in enumerate(POLES):
            x = 1-2*c
            den = 1 << 64
            z = isqrt((x*x-1)*den**2)
            low = log_range(x+Q(z, den))[0]
            high = log_range(x+Q(z+1, den))[1]
            ln = (rho+Q(12, 25))*n/2
            m = 1+ln//low
            assert m == 1+ln//high
            d = lcm(*range(1, m+1))
            p, r = evaluate(poly(m), c)
            a = d*p
            k = round(coeff[j]/a)
            bound = max(bound, abs(k))
            coeff[j] -= k*a
            for i, v in enumerate(BASIS[j]):
                b[2+i] -= k*a*v
            b[-1] -= k*d*r
        rho = Q(311, 500)*(rho+Q(12, 25))
    assert rho < Q(792, 1000)
    return b, bound


def check(n):
    primes = [p for p in range(2, n+3)
              if all(p % i for i in range(2, isqrt(p)+1))]
    rs = [row(j) for j in range(n, n+3)]
    A = combine(small(rs), rs)
    V = differences(n)
    M, L, t = adjust(A, V, n, primes)
    vals = values(12*n+700)
    r, _ = controls(n, A, V, L, M, t, vals)
    g, h = forms(r)
    g1, kg = adjust_logs(n, g, [1, 2, 3])
    h1, kh = adjust_logs(n, h, [-3, -2, -1])
    bound = max(kg, kh)
    ez = exp_interval(Q(799*n, 1000))
    shape = Q(0)
    for b, target in ((g1, [1, 2, 3]), (h1, [-3, -2, -1])):
        assert all(x.denominator == 1 for x in b[2:])
        for x, z in zip(b[2:5], target):
            for y in ez:
                shape = max(shape, abs(x/y-z))
    assert shape < Q(1, 10)
    den = lcm(*(x.denominator for x in g1+h1))
    content = gcd(*(int(x*den) for x in g1+h1))
    scale = Q(den, content)
    assert all((x*scale).denominator == 1 for x in g1+h1)
    assert gcd(*(int(x*scale) for x in g1+h1)) == 1
    sizes = [r[0]*scale, max(map(abs, g1[2:5]))*scale, max(map(abs, h1[2:5]))*scale]
    errors = [enclosure([x*scale for x in form], vals) for form in (g1, h1)]
    print(n, den, content, *(rate(x, x, n) for x in sizes),
          *(rate(*v, n, True) for v in errors),
          rate(bound, bound, n), rate(shape, shape, n, True), flush=True)


if __name__ == "__main__":
    print("n den content q logs_g logs_h decay_g decay_h multiplier log_box")
    for index in (96, 192, 384):
        check(index)

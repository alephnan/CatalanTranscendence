"""Exact coefficient and denominator checks for the slit integral."""
import argparse
from fractions import Fraction as Q
from math import gcd, lcm, log, isqrt
from pathlib import Path


def add(a, b, c=1):
    return [(a[i] if i < len(a) else 0) + c*(b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))]


def product(a, b, n):
    v = [0]*(min(n, len(a)+len(b)-2)+1)
    for i, t in enumerate(a):
        if t:
            for j in range(min(len(b), len(v)-i)):
                v[i+j] += t*b[j]
    return v


def logarithm(a, n):
    # m [x^m] log a, from a(x) times its logarithmic derivative.
    assert a[0] == 1
    v = [0]
    for m in range(1, n+1):
        v.append((m*a[m] if m < len(a) else 0)
                 - sum(a[j]*v[m-j] for j in range(1, min(m+1, len(a)))))
    return v


def kernels(n):
    plus = logarithm([1, 1], n)
    minus = logarithm([1, -1], n)
    extra = logarithm([1, 6, 1], n)
    g = [24*a-6*b-5*c for a, b, c in zip(plus, minus, extra)]
    assert g[:3] == [0, 0, 152]
    # R=(u^2+u-1)^2/((u+2)u(u^2-1)), u=(1-x)^2/(2x).
    v, w = [1, -2, 1], [0, 2]
    z = add(product(v, v, n), product(w, w, n), -1)
    ln, ld = (logarithm(add(z, product(v, w, n)), n),
              logarithm(product(product(add(v, w, 2), v, n), z, n), n))
    b = [2*a-c for a, c in zip(ln, ld)]
    # Evaluate both primitives by solving QY'+(x-3)Y=F' sqrt(Q)
    # for Y=F/sqrt(Q), using zero constants.
    y, p = [Q(0)], [Q(0)]
    h = Q(0)
    for j in range(n):
        if j:
            h += Q(g[j], j)
        u = Q(b[j+1], j+1) - (Q(b[j], j) if j else Q(0))
        for seq, value in ((y, 3*h), (p, 360*u)):
            seq.append(((6*j+3)*seq[j] - j*seq[j-1] + value)/(j+1))
    assert y[:4] == [0, 0, 0, 76] and p[:5] == [0, 0, 0, 0, 1440]
    return y, p


def direct(n, y, p):
    # Independent expansions by integration and by dilogarithms.
    a = [1]
    for j in range(n):
        num = (6*j+3)*a[j]-j*a[j-1]
        assert num % (j+1) == 0
        a.append(num//(j+1))
    root = product(a, [1, -6, 1], n)
    assert product(a, root, n) == [1]+[0]*n
    r = product([1, 1], root, n)
    nt = add([1, -2, 1], r, -1)
    assert nt[0] == 0 and all(t % 4 == 0 for t in nt)
    t = [c//4 for c in nt[1:]] + [0]
    term, val = [1], [Q(0)]*(n+1)
    for m in range(1, n+1):
        term = product(term, t, n)
        scale = sum(Q(c, (m//j)**2) for j, c in ((4,90), (5,-144), (6,60))
                    if m % j == 0)
        if scale:
            for k in range(m, n+1):
                val[k] += scale*term[k]
    assert product(p[:n+1], root, n) == val
    # Roots 3 ± 2 sqrt(2) of the reflected denominator give log power sums.
    b = [2, 6]
    while len(b) <= n:
        b.append(6*b[-1]-b[-2])
    g = [Q(0)] + [Q((24-5*b[j])*(-1)**(j+1)+6, j) for j in range(1, n)]
    h = product(product(g, a, n-1), [1]*n, n-1)
    assert product(y[:n+1], root, n) == [0]+[3*v/(j+1) for j, v in enumerate(h)]


def other_rates(n, d):
    """Check the three rational normalizations of (8) in tame.md."""
    c, e = [1, 2, -Q(1, 3)], [1, 6, 1]

    def log_series(poly):
        return [Q(0)]+[Q(x, j) for j, x in enumerate(logarithm(poly, n)[1:], 1)]

    def times(a, b):
        return [a*x for x in b]

    def divide(numer, denom):
        seq = []
        for x in numer:
            seq.append(x-sum(a*b for a, b in zip(denom[1:], reversed(seq))))
        return seq

    la = times(-1, log_series([1, -1]))
    lb = add(log_series([1, 1]), la)
    lc, ld = (add(log_series(k), la, 2) for k in (c, e))
    sc, sd = add(add(times(-2, la), lc, 5), ld), add(add(times(-2, la), lc, -7), ld, -7)
    u = divide(add(times(3, lb), la, -1), [1, -1])
    v = divide(ld, [1, -1])
    j0 = add(times(Q(4, 3), divide(sc, c)), times(2, divide(product(sd, [1, -1], n), e)))
    rows = (u, v, j0)
    assert list(zip(*rows))[1:4] == [(5, 8, -Q(412, 3)),
                                      (Q(9, 2), -8, Q(12094, 9)),
                                      (Q(37, 6), Q(176, 3), -Q(28198, 3))]
    base = [1]
    for k in range(n):
        base.append(((6*k+3)*base[k]-k*base[k-1])//(k+1))
    prefixes = []
    for i, seq in enumerate(rows):
        primitive = [Q(0)] + [Q(val, j) for j, val in enumerate(product(seq, base, n-1), 1)]
        pre = [1]
        for j, val in enumerate(primitive[1:], 1):
            pre.append(lcm(pre[-1], val.denominator))
            factor = 3**(1+j//2) if i == 2 else 1
            assert (d[j]*d[j//2]*factor) % pre[-1] == 0
        prefixes.append(pre)
    out = ['Corollary 4. Prefix log-rates for U, V, J in the normalizations of (8).']
    for k in (60, 120, 240):
        out.append(f'{k:4d}  '+'  '.join(f'{log(pre[k])/k:.7f}' for pre in prefixes))
    return out


def main():
    n = 1800
    y, p = kernels(n)
    direct(72, y, p)
    d = [1]
    for j in range(1, n+1):
        d.append(lcm(j, d[-1]))
    out = ['Direct primitive comparisons through degree 72 passed.',
           'N     G rate   19G+13pi^2 rate   upper rate']
    t = [19*a+13*b for a, b in zip(y, p)]
    l1 = l2 = 1
    for j in range(1, n+1):
        l1 = lcm(l1, y[j].denominator)
        l2 = lcm(l2, t[j].denominator)
        bound = d[j//2]*d[j//3]
        assert bound % l1 == bound % l2 == bound % p[j].denominator == 0
        if j in (60, 120, 240, 480, 900, 1800):
            out.append(f'{j:4d}  {log(l1)/j:.7f}    {log(l2)/j:.7f}           {log(bound)/j:.7f}')
    out.append('Rates use both reduced prefixes with fixed integral normalization.')
    checks = 0
    for prime in range(5, n//3+1):
        if 76*19 % prime == 0 or any(prime % j == 0 for j in range(2, isqrt(prime)+1)):
            continue
        for v in (y, t):
            for power, expected in ((prime, 2*prime+1), (prime**2, 3*prime)):
                first = next(j for j, value in enumerate(v) if value.denominator % power == 0)
                assert first == expected
                checks += 1
    out.append(f'{checks} first and second pole comparisons passed.')
    # Cubing a zero-constant series checks the offsets r_j=3(3-j).
    end = 450
    c = d[end//2]*d[end//3]
    coeff = [int(c*x) for x in t[:end+1]]
    cube = product(product(coeff, coeff, end), coeff, end)
    den = [c**3//gcd(c**3, z) for z in cube]
    prefix = 1
    for j, value in enumerate(den):
        prefix = lcm(prefix, value)
        cap = 1
        for k in (1, 2, 3):
            cap *= d[j//(3*k-1)]*d[j//(3*k)]
        assert cap % prefix == 0
    tests = 0
    for prime in range(11, end//9+1):
        if prime == 19 or any(prime % j == 0 for j in range(2, isqrt(prime)+1)):
            continue
        for k in (1, 2, 3):
            for b0 in (0, 1):
                expected = (3*k-b0)*prime+b0+3*(3-k)
                modulus = prime**(2*k-b0)
                assert next(j for j, z in enumerate(den) if z % modulus == 0) == expected
                tests += 1
    out.append(f'Cube clearing through {end} and {tests} shifted prime thresholds passed.')
    out.extend(other_rates(240, d))
    # Finite orbit sanity check, separate from the general proof.
    good = []
    for m in range(1, 1001):
        q = gcd(4, m)
        for r in range(q):
            orbit = [j for j in range(m) if gcd(j, m)==1 and j%q == r]
            if orbit and min(orbit)*4 > m:
                good.append((m,r))
    assert good == [(2,1), (3,0), (4,3), (8,3), (12,3), (24,3)]
    out.append(f'Orders and residues through 1000 avoiding the arc: {good}')
    return '\n'.join(out)+'\n'


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--check', action='store_true')
    options = cli.parse_args()
    output = main()
    if options.check and output != Path(__file__).with_name('output.txt').read_text():
        raise SystemExit('Replay differs from output.txt')
    print(output, end='')

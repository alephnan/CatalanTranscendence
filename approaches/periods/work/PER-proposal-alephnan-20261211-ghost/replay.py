"""Exact arithmetic checks for the non-torsion logarithm and its companion."""

import argparse
from fractions import Fraction
from math import comb, factorial, gcd, isqrt, lcm, log
from pathlib import Path


def log_derivative(poly, n):
    """Coefficients of x P'/P through degree n for P(0)=1."""
    assert poly[0] == 1
    result = [0]
    for j in range(1, n+1):
        value = j * poly[j] if j < len(poly) else 0
        result.append(value - sum(poly[k]*result[j-k]
                                  for k in range(1, min(j+1, len(poly)))))
    return result


def log_sum(terms, n):
    result = [0]*(n+1)
    for weight, poly in terms:
        v = log_derivative(poly, n)
        for j, c in enumerate(v):
            result[j] += weight*c
    return result


def convolution(a, b):
    result = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def log_weights(j):
    """Log derivative weights of B_j using U=(1-x)^2 and V=2x."""
    u = [1, -2, 1]
    prev, cur = [2], u
    for _ in range(j):
        nxt = convolution(cur, u)
        for k, value in enumerate(prev):
            nxt[2+k] -= 4*value
        prev, cur = cur, nxt
    num, den = cur.copy(), cur.copy()
    num[j+1] -= 2**(j+2)
    for k, value in enumerate(u):
        den[j+k] -= 2**j * value
    scale = 3*j*(j+1)*(j+2)
    return [(scale, num), (-scale, den)]


def source_series(n):
    """Solve Q Y' + (x-3)Y = F'/T for the series T F."""
    h = log_sum(((6, [1, -1]), (-104, [1, 1]), (5, [1, -5]),
                 (15, [1, 9, 27, -5])), n)
    plus = log_sum(((-24, [1, 0, -1]), (-45, [1, -1]), (15, [1, -5]),
                    (15, [1, 2, 13])), n)
    for seq in (h, plus):
        assert all(v % 3 == 0 and v % 32 == (0 if j % 2 else 16)
                   for j, v in enumerate(seq) if j)

    def solve(values, is_log):
        y = [Fraction(0)]
        running = Fraction(0)
        for j in range(n):
            if is_log:
                if j:
                    running -= Fraction(values[j], 2*j)
            else:
                running = Fraction(values[j+1], j+1)
                if j:
                    running -= Fraction(values[j], j)
            y.append(((6*j+3)*y[j] - j*y[j-1] + running)/(j+1))
        return y

    g, e = solve(h, True), solve(plus, True)
    assert g[:4] == [0, 0, 0, 36] and e[:4] == [0, 0, 0, -4]
    b = solve(log_sum(log_weights(4), n), False)
    assert b[:5] == [0, 0, 0, 0, 1440]
    return g, e, b


def companion_terms(d, m, target):
    """Recover the q_j from the triangular expansion with finite jets."""
    n = m
    values = target[:m+1]
    coeffs = []
    for k in range(d, m+1):
        u = log_sum(log_weights(k), n)
        assert all(z == 0 for z in u[:k])
        first = Fraction(u[k], k*k)
        assert first == 3*(k+1)*(k+2)*2**k
        q = values[k] / first
        coeffs.append(q)
        y = [Fraction(0)]
        for j in range(n):
            value = Fraction(u[j+1], j+1)
            if j:
                value -= Fraction(u[j], j)
            y.append(((6*j+3)*y[j] - j*y[j-1] + value)/(j+1))
        values = [a - q*b for a, b in zip(values, y)]
    assert not any(values)
    return coeffs


def angle_check(g, e, b, n):
    """Recompute after x=y(1-y)/(1+y), where y=tan(u/2)."""
    # Use cos(3u), sin(3u) from (1+iy)^6 to obtain the last polynomial.
    cubic = [3*comb(3, k//2) if k % 2 == 0 else 0 for k in range(7)]
    for k in range(7):
        cubic[k] += (2 if k % 2 else -2)*(-1)**(k//2)*comb(6, k)
    h = log_sum(((48, [1, 1]), (-104, [1, 2, -1]), (6, [1, 0, 1]),
                 (5, [1, -4, 5]), (15, cubic)), n)
    # R_6=4w^2-6w+3, w=(1+2y-y^2)/(1+y^2).
    num, den = [1, 2, -1], [1, 0, 1]
    sixth = [4*x-6*y+3*z for x, y, z in zip(convolution(num, num),
              convolution(num, den), convolution(den, den))]
    hp = log_sum(((48, [1, 1]), (-24, num), (-69, den),
                  (15, [1, -4, 5]), (15, sixth)), n)

    def integrate_angle(values):
        # (1+y^2) dA/dy = -L/2.
        a = [Fraction(0)]
        for j in range(n):
            value = -Fraction(values[j], 2*j) if j else Fraction(0)
            if j >= 2:
                value -= (j-1)*a[j-1]
            a.append(value/(j+1))
        return a
    # Li_2(t^r), t=2y/(1-y^2), by the negative-binomial formula.
    companion = [Fraction(0)]*(n+1)
    for r, scale in ((4, 90), (5, -144), (6, 60)):
        for k in range(1, n//r+1):
            m = r*k
            for j in range((n-m)//2+1):
                companion[m+2*j] += Fraction(scale*2**m*comb(m+j-1, j), k*k)
    # Horner composition by x(y), dividing by 1+y at each step.
    for seq, primitive in ((g, integrate_angle(h)), (e, integrate_angle(hp)), (b, companion)):
        v = [Fraction(0)]
        for c in reversed(seq[:n+1]):
            w = [Fraction(0)]
            for j, x in enumerate(v):
                w.append(x - (v[j-1] if j else 0) - w[j])
            w[0] = c
            v = w
        for j in range(n+1):
            lhs = v[j] - (2*v[j-1] if j else 0) - (v[j-2] if j >= 2 else 0)
            rhs = primitive[j] + (primitive[j-1] if j else 0)
            assert lhs == rhs, (j, lhs, rhs)


def check_radii():
    def polynomial(t):
        return t**3 - 32

    low, high = Fraction(31748, 10000), Fraction(31749, 10000)
    assert polynomial(low) < 0 < polynomial(high)
    assert Fraction(1869, 10000)**2 * (9 + 3*high + high**2) < 1
    assert Fraction(1870, 10000)**2 * (9 + 3*low + low**2) > 1
    q = lambda x: 1 - 6*x + x*x
    assert q(Fraction(1715, 10000)) > 0 > q(Fraction(1716, 10000))


def prime_list(n):
    sieve = bytearray([1])*(n+1)
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            for j in range(p*p, n+1, p):
                sieve[j] = 0
    return [p for p in range(5, n+1) if sieve[p]]


def prefix(seq):
    values = [1]
    for x in seq[1:]:
        values.append(lcm(values[-1], x.denominator))
    return values


def thresholds(p, n, plus):
    """Generate (prime power, first index) from (2) in the checked range."""
    power = p
    if p == 2:
        while 8*power + 1 <= n:
            yield power, 8*power + 1
            power *= p
        return
    epsilon = int(p == 5 or pow(2, p-1, p*p) == 1)
    while 2*power <= n:
        odd = 2*power + (epsilon*(power//p) if p >= 5 else 0)
        even = (4 if p == 3 else 3)*power
        if p == 3 and plus:
            odd = even = 3*power
        if odd <= n:
            yield power**2//p, odd
        if even <= n:
            yield power**2, even
        power *= p


def threshold_check(g, pg, pm, n, plus):
    checks = residues = 0
    exceptional = []
    for p in [2, 3] + prime_list(n//2):
        for modulus, index in thresholds(p, n, plus):
            for a, values in ((1, pg), (19, pm)):
                if a % p:
                    assert values[index-1] % modulus != 0
                    assert values[index] % modulus == 0
                    checks += 1
        if p < 5:
            continue
        # Direct reduced residues at the first two large-prime indices.
        sign = (-1)**((p-1)//2)
        q = (pow(2, p-1, p*p)-1)//p
        tests = [(1, 2*p, (30 if plus else 20)*sign*q),
                 (2, 3*p, (-4 if plus else 36)*sign)]
        if 5*q % p == 0:
            exceptional.append(p)
            tests.append((1, 2*p+1, -12 if plus else 108))
        for k, j, expected in tests:
            if j <= n:
                value = p**k * g[j]
                assert value.denominator % p != 0
                assert (value.numerator - expected*value.denominator) % p == 0
                residues += 1
    return checks, residues, exceptional


def cube_check(seq, d, n):
    """Clear before convolution, then recover each reduced denominator."""
    clear = d[n//2]*d[n//3]
    assert all(clear % x.denominator == 0 for x in seq[:n+1])
    base = [int(clear*x) for x in seq[:n+1]]
    power = base
    for _ in range(2):
        power = [sum(power[k]*base[j-k] for k in range(j+1)) for j in range(n+1)]
    prefix_den = []
    denominator = clear**3
    for j, value in enumerate(power):
        this = denominator//gcd(denominator, value)
        prefix_den.append(lcm(prefix_den[-1] if j else 1, this))
        cap = 1
        for k in (1, 2, 3):
            cap *= d[j//(3*k-1)] * d[j//(3*k)]
        assert cap % prefix_den[-1] == 0
    checked = 0
    for p in prime_list(n//9):
        if p < 11 or p == 19:
            continue
        epsilon = int(pow(2, p-1, p*p) == 1)
        for j in (1, 2, 3):
            for odd in (0, 1):
                index = (3*j-odd)*p + epsilon*odd + 3*(3-j)
                modulus = p**(2*j-odd)
                assert prefix_den[index-1] % modulus != 0
                assert prefix_den[index] % modulus == 0
                checked += 1
    return checked, [log(prefix_den[k])/k for k in (180, 360, 540)]


def matched_prefix(target, d, m, n, sign=1):
    """Test matching, including the opposite sign when b cancels C_M."""
    q = companion_terms(d, m, target)
    total = sum(q)
    assert total == (Fraction(109, 864) if d == 3 else Fraction(1294213, 3041280))
    a = 1 if sign == 1 else total.denominator
    b = 0 if sign == 1 else -total.numerator
    weights = [-sign*a*c for c in q]
    weights[-1] += b + sign*a*total
    clear = lcm(*(c.denominator for c in weights))
    terms = [(scale*int(clear*c), poly)
             for j, c in enumerate(weights, d) for scale, poly in log_weights(j)]
    ell = log_sum(terms, n)
    y = [Fraction(0)]
    for j in range(n):
        value = Fraction(ell[j+1], j+1)
        if j:
            value -= Fraction(ell[j], j)
        y.append(((6*j+3)*y[j] - j*y[j-1] + value)/(j+1))
    aligned = [sign*a*u+v/clear for u, v in zip(target[:m+1], y)]
    assert not any(aligned[:m]) and aligned[m] != 0
    matched = [a*u+v/clear for u, v in zip(target, y)]
    values = prefix(matched)
    checks = 0
    for p in prime_list(n//2):
        if p <= 29 or (a*clear*total.numerator) % p == 0:
            continue
        extra = pow(2, p-1, p*p) == 1
        one = (d-1)*p+1 if extra else 2*p
        if one <= n:
            assert values[one-1] % p != 0 and values[one] % p == 0
            checks += 1
        power = p
        while d*power <= n:
            index = (m if power % 4 == sign % 4 else d)*power
            modulus = power*power
            if index <= n:
                assert values[index-1] % modulus != 0
                assert values[index] % modulus == 0
                checks += 1
            power *= p
    return total, checks, values


def pullback_leading(k, value):
    """Certify the chosen leading coefficient using rational intervals."""
    scale = 10**65
    h = isqrt(2*scale**2)
    low, high = (3-2*Fraction(t, scale) for t in (h+1, h))
    e = sum(Fraction((-1)**j, 8**j*factorial(j)) for j in range(51))
    el = e - Fraction(1, 8**51*factorial(51))
    r = Fraction(k-1, 4*k)*(1-Fraction(1, 10*k))**k
    lo = high**(1-k)/(1-25*low**2)*((1-e**2)/k + r*el)
    hi = low**(1-k)/(1-25*high**2)*((1-el**2)/k + r*e)
    assert value < lo < hi < value+Fraction(1, 2)


def signed_terms(k):
    """Log weights for 8^k times the direct angle construction."""
    def factor(j):
        return [(-1)**i * comb(j, i) for i in range(j+1)]

    # (1-x)^m sqrt(2) T_m(w/sqrt(2)) for m odd.
    terms = []
    poly = {1: [1, 1], 3: [-1, 9, 9, -1]}
    for m in range(5, 2*k+2, 2):
        z = [-x for x in convolution(poly[m-4], factor(4))]
        for j, v in enumerate(poly[m-2]):
            z[j+1] += 8*v
        poly[m] = z
    for j in range(k+1):
        n = 1 + 4*(j - (k+1)//2)
        m = abs(n)
        weight = 6*(2*k+1)*comb(2*k, k)*comb(k, j)*(-1)**(j+(k+1)//2)
        num = [(-1 if (n-1)//4 % 2 else 1)*v for v in poly[m]]
        den = factor(m)
        p = [4*a - 6*b + 3*c for a, b, c in zip(
            convolution(num, num), convolution(num, den), factor(2*m))]
        terms.extend(((weight, p), (-2*m*weight, [1, -1])))
    return terms


def signed_check(k, n):
    h = log_sum(signed_terms(k), n)
    y = [Fraction(0)]
    running = Fraction(0)
    for j in range(n):
        if j:
            running -= Fraction(h[j], 2*j*8**k)
        y.append(((6*j+3)*y[j] - j*y[j-1] + running)/(j+1))
    assert not any(y[:k+1]) and y[k+1]
    values = prefix(y)
    tests = 0
    for p in prime_list(n//k):
        if p <= 2*k+1 or y[k+1].numerator % p == 0:
            continue
        power = p
        while k*power < n:
            for modulus, first in ((power**2//p, k*power+power//p),
                                   (power**2, (k+1)*power)):
                if first <= n:
                    assert values[first-1] % modulus != 0
                    assert values[first] % modulus == 0
                    tests += 1
            power *= p
    return tests, [log(values[j])/j for j in (300, 600, n)]


def main():
    if not __debug__:
        raise SystemExit('Run without -O to enable exact checks.')
    n = 3600
    sizes = (900, 1800, 3600)
    g, e, b = source_series(n)
    angle_check(g, e, b, 84)
    check_radii()
    out = ['Angle and dilogarithm expansions agree through degree 84.',
           'Certified 0.1715 < alpha < 0.1716 and 0.1869 < r < 0.1870.']
    d = [1]
    for j in range(1, n+1):
        d.append(lcm(d[-1], j))
    pb = prefix(b)
    for plus, seq in ((False, g), (True, e)):
        name = 'E' if plus else 'A'
        mixed = [19*x+13*y for x, y in zip(seq, b)]
        pg, pm = map(prefix, (seq, mixed))
        out.append(f'{name}      G rate    19G+13pi^2 rate   multiplier rate')
        for j in range(n+1):
            bound = d[j//2]*d[j//3]
            assert bound % pg[j] == bound % pm[j] == 0
            assert d[j//4]**2 % pb[j] == 0
            if j in sizes:
                out.append(f'{j:4d}  {log(pg[j])/j:.8f}   {log(pm[j])/j:.8f}'
                           f'          {log(bound)/j:.8f}')
        out.append(f'All prefix bounds through degree {n} passed.')
        checks, residues, exceptional = threshold_check(seq, pg, pm, n, plus)
        out.append(f'{checks} prime-power thresholds and {residues} residues checked.')
        out.append(f'Primes with epsilon=1 for 5 <= p <= {n//2}: {exceptional}.')
        checked, rates = cube_check(mixed, d, 540)
        out.append(f'Cube multiplier through 540 and {checked} shifted prime thresholds passed.')
        out.append('Cube rates at 180, 360, 540: ' + ', '.join(f'{x:.8f}' for x in rates))
    combination = [(x+9*y)/10 for x, y in zip(g, e)]
    for target, order, m in ((e, 3, 7), (combination, 4, 10)):
        total, checked, values = matched_prefix(target, order, m, n)
        _, more, _ = matched_prefix(target, order, m, n, -1)
        out.append(f'Matching order {m}, C_M = {total}, {checked+more} thresholds, both signs.')
        out.append(f'Rates at {sizes}: ' + ', '.join(f'{log(values[j])/j:.8f}' for j in sizes))
        if m == 7:
            k, lead = 38, 16035595106462209646145757757
            pullback_leading(k, lead)
            assert gcd(lead, values[n]) == 1
            out.append(f'K={k}, certified coprime leading coefficient {lead}.')
            out.append(f'Pullback rates at {tuple(k*j for j in sizes)}: '
                       + ', '.join(f'{log(values[j])/(k*j):.8f}' for j in sizes))
    for k in (2, 3, 4):
        tests, rates = signed_check(k, 1200)
        out.append(f'Signed angles K={k}, {tests} prime-power thresholds passed.')
        out.append('Rates at 300, 600, 1200: ' + ', '.join(f'{x:.8f}' for x in rates))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('--check', action='store_true')
    options = cli.parse_args()
    output = main()
    if options.check and output != Path(__file__).with_name('output.txt').read_text():
        raise SystemExit('Replay differs from output.txt')
    print(output, end='')

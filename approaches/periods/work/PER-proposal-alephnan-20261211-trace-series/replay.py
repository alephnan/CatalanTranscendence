"""Exact Taylor replay for the trace construction. Python 3.10+, no packages."""

from fractions import Fraction as Q
from math import gcd, isqrt, lcm, log

H = 10_000_000


def trace_column(d, limit, inverse):
    """Power sums in Z[z]/(z**d - 1). Return normalized root-of-unity means."""
    def times_a(row):
        return [10*t + row[j-1] + row[(j+1) % d] for j, t in enumerate(row)]

    def times_b(row):
        return [10*t for t in row]

    if inverse:
        times_a, times_b = times_b, times_a
    e = [1] + [0]*(d-1)
    one = times_a(e)
    two = [a-2*b for a, b in zip(times_a(one), times_b(e))]
    rows = [[3*t for t in e], one, two]
    for _ in range(3, limit+1):
        rows.append([a-b+c for a, b, c in
                     zip(times_a(rows[-1]), times_b(rows[-2]), rows[-3])])
    return [row[0] for row in rows]


def moments(k, limit):
    """Choose integer exponents via the logarithmic derivative of the product."""
    columns = []
    for d in range(1, k+3):
        a = trace_column(d, limit, False)
        b = trace_column(d, limit, True)
        columns.append([d*(u-v) for u, v in zip(a, b)])
    weights = []
    m = [0]*(limit+1)
    for d in range(1, k+1):
        target = 1 if d < k else 1+2*k
        c, r = divmod(target-m[d], d)
        assert r == 0
        weights.append(c)
        for j in range(1, limit+1):
            u = columns[d-1][j] - d*(columns[-1][j]-columns[-2][j])
            assert u % 2 == 0
            m[j] += c*(u//2)
    total = sum(j*w for j, w in enumerate(weights, 1))
    weights.extend([total, -total])
    assert sum(j*w for j, w in enumerate(weights, 1)) == 0
    assert all(2*t == sum(c*row[j] for c, row in zip(weights, columns))
               for j, t in enumerate(m))
    assert m[:k+1] == [0] + [1]*(k-1) + [1+2*k]
    for n in range(2, limit+1):
        for p in range(2, n+1):
            if n % p == 0 and prime(p):
                assert (m[n] - m[n//p]) % p**val(n, p) == 0
    return weights, m


def coeff(n, t):
    return Q((t-1)**2 * (t+2), 2*n*n)


def clear(series):
    den = lcm(*(t.denominator for t in series))
    return [int(t*den) for t in series], den


def companion(a):
    """B = A + A(h) - A(xh) by negative binomial expansion."""
    b = list(a)
    for j, t in enumerate(a):
        if t:
            term = t*(1+H)**j
            for n in range(j, len(a)):
                b[n] += term
                if n+j < len(a):
                    b[n+j] -= term
                term, r = divmod(term*(-H)*n, n+1-j)
                assert r == 0
    return b


def multiply(a, b):
    c = [0]*len(a)
    for j, x in enumerate(a):
        if x:
            for k in range(len(a)-j):
                if b[k]:
                    c[j+k] += x*b[k]
    return c


def prefix(a, den):
    common = 1
    result = []
    for t in a:
        common = lcm(common, den//gcd(den, t))
        result.append(common)
    return result


def val(d, p):
    v = 0
    while d % p == 0:
        v += 1
        d //= p
    return v


def prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n)+1))


def verify(name, k, a, den, power, shifts, exceptional):
    limit = len(a)-1
    top = 2*limit+1 if name == "Z" else limit
    result = prefix(a, den)
    bad = 2*k*(2*k+3)*exceptional
    table = [1]
    for j in range(1, 2*limit+power+1):
        table.append(lcm(table[-1], j))
    for n, denominator in enumerate(result):
        budget = 1
        index = 2*n+power if name == "Z" else n
        for j in range(1, power+1):
            budget *= table[index//(k*j)]**2
        assert budget % denominator == 0, (name, k, power, n)
    if name == "B":
        bad *= 1 + (1+H)**k
    comparisons = 0
    hits = [0]*power
    for p in range(3, top+1, 2):
        if p*p <= top or bad % p == 0 or not prime(p):
            continue
        j = (k*p-1)//2 if name == "Z" else k*p
        cuts = [u*j+s for u, s in enumerate(shifts, 1)]
        if any(a >= b for a, b in zip(cuts, cuts[1:])):
            continue
        for i, t in enumerate(cuts):
            hits[i] += int(t <= limit)
        for n, d in enumerate(result):
            want = 2*sum(t <= n for t in cuts)
            assert val(d, p) == want, (name, k, power, n, p, val(d, p), want)
            comparisons += 1
    return comparisons, hits, result


def run(k):
    nmax = 300
    weights, m = moments(k, 2*nmax+1)
    z = [coeff(j, m[j]) for j in range(1, 2*nmax+2, 2)]
    az = [(-1)**(n//2)*z[n//2] if n % 2 else Q(0) for n in range(nmax+1)]
    assert z[(k-1)//2] == 2*(2*k+3)
    a, ad = clear(az)
    b = companion(a)
    zn, zd = clear(z)
    print(f"K={k} weights=" + ",".join(map(str, weights)))
    count = 0
    for name, base, d in (("Z", zn, zd), ("A", a, ad), ("B", b, ad)):
        s = (k-1)//2 if name == "Z" else k
        assert next(i for i, t in enumerate(base) if t) == s
        power = base
        total_hits = []
        for j in range(1, 4):
            if j > 1:
                power = multiply(power, base)
            c, hits, pre = verify(name, k, power, d**j, j,
                                  [(j-t)*s for t in range(1, j+1)], 6)
            count += c
            total_hits.append(hits[-1])
            if name == "Z" and j == 2:
                print("  log L_N(Z^2)/N at N=50,100,200: " +
                      " ".join(f"{log(pre[n])/n:.8f}" for n in (50, 100, 200))
                      + f"  limit={6/k:.8f}")
        print(f"  {name} primes reaching final threshold, powers 1,2,3: {total_hits}")

    # A mixed polynomial whose first derivative has a higher order than Z.
    u = list(zn)
    u[(k-1)//2] = 0
    r = next(i for i, t in enumerate(u) if t)
    assert r > (k-1)//2
    bad = abs(6*u[r]//gcd(zd, u[r]))
    c, hits, _ = verify("Z", k, multiply(u, u), zd**2, 2, [r, 0], bad)
    count += c
    assert hits[1] > 0
    print(f"  shifted square first derivative order={r}, hits={hits}")
    print(f"  checked {count} prime-prefix valuations")
    if k == 3:
        # Here h'(0) creates an exceptional first prime in the B series.
        assert (1 + (1+H)**k) % 37 == 0
        pre = prefix(b, ad)
        assert val(pre[k*37], 37) == 0 and val(pre[k*37+1], 37) == 1
        print("  exceptional p=37 in B: exponents at 111,112 are 0,1")
    return a, b, ad


def joint(data):
    limit = len(data[0][0])-1
    for which, name in enumerate(("A", "B")):
        common = [1]*(limit+1)
        product = [1]+[0]*limit
        den = 1
        for row, total in zip(data, (3, 8, 15)):
            product = multiply(product, row[which])
            den *= row[-1]
            assert next(i for i, t in enumerate(product) if t) == total
            pre = prefix(product, den)
            common = [lcm(u, v) for u, v in zip(common, pre)]
        for n, v in enumerate(common):
            bound = 1
            for step in (3, 8, 15):
                bound *= lcm(*range(1, n//step+1))**2
            assert bound % v == 0
        exponents = [val(common[n], 19) for n in (56, 57, 151, 152, 284, 285)]
        assert exponents == [0, 2, 2, 4, 4, 6]
        assert val(common[255], 17) < 6
        print(f"joint {name} at exceptional p=17, N=255: {val(common[255], 17)}")
        print(f"joint {name} cutoffs 3,5,7 at p=19: {exponents}")


def main():
    # Endpoint and disk bounds from monotonicity in s and in the slope.
    for a in (8, 12):
        x = Q(1, 5)
        assert x**3-a*x**2+10*x-1 > 0
        assert 8-4*a+20-1 < 0
        assert 12**3-a*12**2+120-1 > 0
        assert Q(1, 12)**3-a*Q(1, 12)**2+Q(10, 12)-1 < 0
    assert (1+Q(1, H))**2 < 1+Q(1, 12**6)
    data = [run(k) for k in (3, 5, 7, 9)]
    joint(data[:3])


if __name__ == "__main__":
    main()

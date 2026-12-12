"""Exact Legendre construction and simultaneous arithmetic checks.

Python 3.10+, standard library. Run in this directory without -O.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, gcd, isqrt, lcm
from intervals import constants, log_range, rank, rounded


WEIGHT = {-9: 14, -2: 5, -3: -35, -4: -10, 6: -7, 5: 10, -5: -10}
POINTS = [3, *WEIGHT]


def prime_vector(z):
    """Prime exponents of a signed rational at 2, 3, 5."""
    a, b = abs(z.numerator), z.denominator
    out = []
    assert a > 0
    for p in (2, 3, 5):
        i = 0
        while a % p == 0:
            a //= p
            i += 1
        while b % p == 0:
            b //= p
            i -= 1
        out.append(i)
    assert a == b == 1
    return out


LOGS = [prime_vector(Q(c-1, c)) for c in WEIGHT]


def combine(a, rows):
    assert len(a) == len(rows)
    return [sum(x*y for x, y in zip(a, t)) for t in zip(*rows)]


def rogers_check():
    """Check the two formal reductions in periods.md."""
    t = Q(3, 4)
    prod = [0]*9
    val = {}

    def product(v, x, y):
        a, b = prime_vector(x), prime_vector(y)
        for i in range(3):
            for j in range(3):
                prod[3*i+j] += v*a[i]*b[j]

    def rogers(z, v):
        if z < 0:
            z, v = z/(z-1), -v
        if z > 1:
            val[1] = val.get(1, 0) + 2*v
            z, v = 1/z, -v
        if z > Q(1, 2):
            val[1] = val.get(1, 0) + v
            z, v = 1-z, -v
        if z == Q(1, 2):
            z, v = 1, Q(v, 2)
        val[z] = val.get(z, 0) + v

    for c, m in WEIGHT.items():
        if c == -3:
            product(m, t, t)
            continue
        s = Q(4, 3+c)
        product(m, s, (1-s)/(1-s*t))
        product(m, t, 1-s*t)
        rogers(t*s, m)
        rogers(s, -m)
    assert all(prod[3*i+j]+prod[3*j+i] == 0 for i in range(3) for j in range(3))
    assert val == {1: -5, Q(1, 3): -16, Q(2, 5): 4, Q(1, 4): -5,
                   Q(1, 5): 10, Q(4, 9): 7, Q(3, 8): 10}
    for a, b, c, d, v in ((1, 5, 1, 2, -1), (1, 4, 2, 5, 1),
                          (1, 3, 1, 3, 1), (1, 3, 1, 2, 7),
                          (3, 8, 4, 9, -8), (2, 5, 1, 2, 2)):
        a, b = Q(a, b), Q(c, d)
        for x in (a, b):
            rogers(x, v)
        for x in (a*b, a*(1-b)/(1-a*b), b*(1-a)/(1-a*b)):
            rogers(x, -v)
    assert {i: x for i, x in val.items() if x} == {1: -1}


@lru_cache(None)
def poly(n):
    return [(-1)**i*comb(n, i)*comb(n+i, i) for i in range(n+1)]


def evaluate(P, c):
    """Return P(c) and Z_c(P) by synthetic division."""
    x = z = 0
    for k in range(len(P)-1, -1, -1):
        x = c*x+P[k]
        if k:
            z += Q(x, k)
    return x, z


@lru_cache(None)
def row(n):
    """Q, X, L coefficient, seven b_c coefficients, two rational slots."""
    P = poly(n)
    U, C = [0]*(n+1), [0]*n
    q = 0
    for j in range(n, -1, -1):
        q = -3*q+P[j]
        if j:
            U[j] = Q(q, j)
            C[j-1] = Q(q, 2*j-1)
    a, b = evaluate(C, 3)
    s = [q, sum(C), -3*a]
    t = sum(U)
    u = 0
    for c, m in WEIGHT.items():
        x, y = evaluate(U, c)
        s.append(m*(t-x))
        u -= m*y
    return s+[3*b, u]


def forms(r):
    q, x, a = r[:3]
    assert x == 0
    d = combine(r[3:10], LOGS)
    return ([Q(q, 3), 0, -a, a, 0, r[-2]],
            [0, Q(-q, 6), *d, r[-1]])


def differences(n):
    """Verify (6)-(7) by two methods."""
    def R(j):
        return combine([j, -7*(2*j+1), j+1], [row(i) for i in (j-1, j, j+1)])

    V = []
    for j in range(n-14, n+2):
        v = combine([1, -1], [R(j), R(j-1)])
        a, b = combine([1, 1], [evaluate(poly(i), 3) for i in (j-1, j)])
        r = [0, 0, 6*a]
        h = 0
        for c, m in WEIGHT.items():
            u, t = combine([1, -1, -1, 1],
                           [evaluate(poly(i), c) for i in range(j-2, j+2)])
            r.append(-m*u)
            h -= m*t
        assert r+[-6*b, h] == v
        V.append(v)
    return V


def mod(x, p):
    return x.numerator*pow(x.denominator, -1, p) % p


def prime_check(n, V, primes):
    """Test (A5) on the actual rows and (A6) on the differences."""
    count = full = 0
    for p in primes:
        k, r = divmod(n, p)
        if p <= 19 or not k or p*p <= 2*(n+2) or not 16 <= r <= p-3:
            continue
        count += 1
        for j in range(n-16, n+3):
            s = row(j-k*p)[0]
            for i, (x, y) in enumerate(zip(row(j), row(k))):
                a = 0 if i == 0 else 1 if i < 10 else 2
                b = -3 if i == 1 else -9 if i in (2, 10) else 1
                assert mod(x*p**a, p) == s*pow(b, (p-1)//2, p)*mod(y, p) % p
        factors = [evaluate(poly(k), c)[1] for c in POINTS]
        red = []
        for v in V:
            red.append([mod(z*p, p) for z in v[-2:]])
        for i in range(16):
            j = r-14+i
            x = [evaluate(poly(j), 3)[0]+evaluate(poly(j-1), 3)[0]]
            for c in WEIGHT:
                y = [evaluate(poly(b), c)[0] for b in range(j-2, j+2)]
                x.append(y[0]-y[1]-y[2]+y[3])
            g = -6*x[0]*factors[0]
            h = -sum(u*m*f for u, m, f in zip(x[1:], WEIGHT.values(), factors[1:]))
            assert red[i] == [mod(g, p), mod(h, p)]
        full += any((a*d-b*c) % p for a, b in red for c, d in red)
    return count, full


def egcd(x, y):
    a, b, c, d = 1, 0, 0, 1
    while y:
        k, x, y = x//y, y, x % y
        a, b, c, d = c, d, a-c*k, b-d*k
    u = 1 if x >= 0 else -1
    return x*u, a*u, b*u


def small(rows):
    """Gauss reduction in the integral kernel of the X row."""
    x = [u[1] for u in rows]
    den = lcm(*(z.denominator for z in x))
    x = [int(z*den) for z in x]
    f = gcd(*x)
    a, b, c = [u//f for u in x]
    g, s, t = egcd(a, b)
    u, v = [b//g, -a//g, 0], [-s*c, -t*c, g]

    def dot(x, y):
        return sum(a*b for a, b in zip(x, y))

    while True:
        if dot(u, u) > dot(v, v):
            u, v = v, u
        k = round(Q(dot(u, v), dot(u, u)))
        if not k:
            break
        v = [x-k*y for x, y in zip(v, u)]
    if combine(u, rows)[0] < 0:
        u = [-x for x in u]
    return u


def adjust(A, V, n, primes):
    """Clear residuals modulo full prime powers, allowing one common factor."""
    M = lcm(*range(1, n+3))
    L = lcm(*(x.denominator for x in A[:-2]+[M*y for y in A[-2:]]))
    W = [[M*z for z in r[-2:]] for r in V]
    assert all(z.denominator == 1 for w in W for z in w)
    t = [0]*len(V)
    base = 1
    for p in primes:
        m = p
        while M % (m*p) == 0:
            m *= p
        r = [int(M*L*x) for x in A[-2:]]
        pairs = []
        for i, (x, y) in enumerate(W):
            for j, (u, v) in enumerate(W[:i]):
                h = int(x*v-y*u)
                pairs.append((gcd(h, m), h, i, j, int(-r[0]*v+r[1]*u),
                              int(y*r[0]-x*r[1])))
        g, h, i, j, a, b = min(pairs)
        scale = g//gcd(g, a, b)
        if g == m:
            scale = m//gcd(m, *r)
        if scale != 1:
            t = [x*scale % base for x in t]
            L *= scale
        s = [0]*len(V)
        if g < m:
            inv = pow(h//g, -1, m)
            s[i], s[j] = inv*(a*scale//g) % m, inv*(b*scale//g) % m
        u = pow(base, -1, m)
        t = [x+((y-x)*u % m)*base for x, y in zip(t, s)]
        base *= m
        assert all((x*M) % base == 0 for x in combine([L]+t, [A]+V)[-2:])
    assert base == M
    t = [x-M if 2*x > M else x for x in t]
    assert all(x.denominator == 1 for x in combine([L]+t, [A]+V))
    return M, L, t


def solve(A, B):
    """Solve square system with a list of right hand sides."""
    n = len(A)
    a = [list(map(Q, r))+list(map(Q, x)) for r, x in zip(A, zip(*B))]
    for j in range(n):
        k = next(i for i in range(j, n) if a[i][j])
        a[k], a[j] = a[j], a[k]
        a[j] = [v/a[j][j] for v in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                a[i] = [x-y*a[i][j] for x, y in zip(a[i], a[j])]
    return list(zip(*(r[n:] for r in a)))


def values(bits):
    g, p2, _, l, one = constants(bits)
    unit = 1 << bits
    m = sum((unit >> (2*k))//(2*k+1) for k in range(bits//2))
    w = sum(((-1)**(k+1)*(unit >> (2*k)))//k for k in range(1, bits//2+1))

    def pad(x):
        return Q(x-4, unit), Q(x+bits+4, unit)

    j = tuple(2*x+y for x, y in zip(l, pad(w)))
    return g, p2, l, pad(m), j, one


def enclosure(r, vals):
    lo = sum(x*u[x < 0] for x, u in zip(r, vals))
    hi = sum(x*u[x >= 0] for x, u in zip(r, vals))
    return lo, hi


def exp_interval(z):
    """Enclose exp(z) by Taylor expansion and ten squarings."""
    x = z/1024
    assert 0 < x < 1
    d = 1 << 160
    a = int(d*sum(x**i/factorial(i) for i in range(64)))
    b = a+2
    for _ in range(10):
        a, b = a*a//d, -(-b*b//d)
    return Q(a, d), Q(b, d)


def controls(n, A, V, L, M, t, vals):
    mid = [sum(x)/2 for x in vals]

    def coords(r):
        g, h = forms(r)
        return r[2:10]+[sum(x*y for x, y in zip(z, mid)) for z in (g, h)]

    T = coords(combine([L]+t, [A]+V))
    U = [coords(r) for r in V[:10]]
    a, b = (abs(evaluate(poly(n), j)[0]) for j in (3, -4))
    exlo, exhi = exp_interval(Q(91*n, 50))
    scales = [a, b, b, b, Q(1, n*a), Q(1, n*a)]
    ix = [0, 4, 3]
    targets = [[int(i == j) for j in range(6)] for i in range(7)]
    targets.append([1, 1, 2, 3, 1, 1])
    rhs = []
    for z in targets:
        y = [u*x*exlo for u, x in zip(z, scales)]
        h = [0]*7
        pivot = list(zip(*(LOGS[j] for j in ix)))
        for i, u in zip(ix, solve(pivot, [y[1:4]])[0]):
            h[i] = u
        target = [y[0]]+h+y[4:]
        rhs.append([x-y for x, y in zip(target, T)])

    collected = []
    delta = Q(0)
    for z, W in zip(targets, solve(list(zip(*U)), rhs)):
        v = t[:]
        for j, x in enumerate(W):
            v[j] += round(x/M)*M
        r = combine([L]+v, [A]+V)
        assert all(x.denominator == 1 for x in r) and r[1] == 0
        g, h = forms(r)
        collected.append([r[0], r[2], r[-2], *h[2:5], r[-1]])
        data = [(x, x) for x in [r[2], *h[2:5]]]
        data.extend(enclosure(w, vals) for w in (g, h))
        for (x, y), u, s in zip(data, z, scales):
            for value in (x, y):
                for ex in (exlo, exhi):
                    delta = max(delta, abs(value/(s*ex)-u))
    assert rank(collected[:7]) == 7
    assert delta*exp_interval(Q(3*n, 50))[1] < 1
    return r, delta


def rate(lo, hi, n, decay=False):
    a = log_range(lo)[0]
    b = log_range(hi)[1]
    if decay:
        a, b = -b, -a
    return rounded(a/n, b/n)


def check(n):
    primes = [p for p in range(2, n+3)
              if all(p % i for i in range(2, isqrt(p)+1))]
    rows = [row(j) for j in range(n, n+3)]
    A = combine(small(rows), rows)
    assert A[0] > 0 and not A[1]
    V = differences(n)
    count, full = prime_check(n, V, primes)
    M, L, t = adjust(A, V, n, primes)
    vals = values(12*n+700)
    r, delta = controls(n, A, V, L, M, t, vals)
    g, h = forms(r)
    den = lcm(*(x.denominator for x in g+h))
    content = gcd(*(int(x*den) for x in g+h))
    scale = Q(den, content)
    assert all((x*scale).denominator == 1 for x in g+h)
    assert gcd(*(int(x*scale) for x in g+h)) == 1
    sizes = [r[0]*scale, max(map(abs, g))*scale, max(map(abs, h))*scale]
    errors = [enclosure([x*scale for x in form], vals) for form in (g, h)]
    print(n, count, full, den, content,
          *(rate(x, x, n) for x in sizes),
          *(rate(*v, n, True) for v in errors),
          rate(delta, delta, n, True), flush=True)


def rates():
    D = 1 << 64
    names = ["alpha", "gamma", "beta", "nu"]
    intervals = []
    for x in (7, 5, 9, 19):
        a = isqrt((x*x-1)*D*D)
        lo = log_range(x+Q(a, D))[0]
        hi = log_range(x+Q(a+1, D))[1]
        intervals.append((lo, hi))
    a, g, b, v = intervals
    assert (1+a[1])/2 < Q(1817, 1000)
    assert Q(91, 50)-1-v[1]+b[0] > Q(69, 1000)
    assert g[0]-Q(91, 50) > Q(472, 1000)
    print(*(s+"="+rounded(*z) for s, z in zip(names, intervals)))


if __name__ == "__main__":
    rogers_check()
    rates()
    print("n eligible full den content q height_g height_h decay_g decay_h box")
    for index in (96, 192, 384):
        check(index)

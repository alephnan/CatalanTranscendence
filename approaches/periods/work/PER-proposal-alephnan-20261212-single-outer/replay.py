"""Exact Jacobi controls for a common real outer pole. Python 3.10+.

Interval routines and the binomial expansion adapted from #155,
d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1. No runtime dependency.
"""
from fractions import Fraction as Q
from math import comb, factorial, gcd, lcm, prod, isqrt


def log_small(x):
    """Enclose log(x), 1 <= x <= 2, by the series for twice atanh."""
    assert 1 <= x <= 2
    t = (x-1) / (x+1)
    s = 2 * sum(t**k/k for k in range(1, 40, 2))
    return s, s + 2*t**41/(41*(1-t*t))


LOG2 = log_small(Q(2))


def log_range(x):
    """Enclose log(x) using power-of-two scaling and 48-bit rounding."""
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / Q(2)**e
    if y < 1:
        y *= 2
        e -= 1
    assert 1 <= y < 2
    scale = 1 << 48
    a = int(y * scale)
    return (log_small(Q(a, scale))[0] + e*LOG2[e < 0],
            log_small(Q(a+1, scale))[1] + e*LOG2[e >= 0])


def rounded(lo, hi):
    """Accept only if the interval forces the same rounded decimal."""
    def nearest(x):
        return (x*10**6 + Q(1, 2)) // 1
    assert lo <= hi and nearest(lo) == nearest(hi)
    v = nearest(lo)
    return ("-" if v < 0 else "") + f"{abs(v)//10**6}.{abs(v)%10**6:06d}"


def polynomial(n, b):
    return [0]*b + [(-1)**j * comb(n+b, j)*comb(n+b+j, n)
                    for j in range(n+b+1)]


def mult(z, w):
    a, b = z
    c, e = w
    return a*c-b*e, a*e+b*c


def add(*pairs):
    return tuple(map(sum, zip(*pairs)))


def scale(z, v):
    return tuple(v*a for a in z)


def deriv(t):
    return [j*u for j, u in enumerate(t) if j]


def constants(bits):
    """Outward enclosures of G, pi², pi, log 2 and 1."""
    unit = 1 << bits
    g0 = g1 = p0 = p1 = h0 = h1 = 0
    a0 = a1 = unit//2
    for k in range(bits):
        h0 += unit//(2*k+1)
        h1 -= (-unit)//(2*k+1)
        g0 += (a0*h0)//unit
        g1 -= (-a1*h1)//unit
        p0 += a0
        p1 += a1
        a0 = a0*(k+1)//(2*k+3)
        a1 = -((-a1*(k+1))//(2*k+3))
    g0, g1 = Q(g0, unit), Q(g1+bits+2, unit)
    p0, p1 = Q(4*p0, unit), Q(4*(p1+1), unit)
    l = sum((unit >> k)//k for k in range(1, bits+1))
    return ((g0, g1), (p0**2, p1**2), (p0, p1),
            (Q(l, unit), Q(l+bits+1, unit)), (Q(1), Q(1)))


def absolute(row, values):
    lo = sum(x*u[x < 0] for x, u in zip(row, values))
    hi = sum(x*u[x >= 0] for x, u in zip(row, values))
    assert lo <= hi and lo*hi > 0
    return min(abs(lo), abs(hi)), max(abs(lo), abs(hi))


def windows():
    for t in range(32):
        for j in range(1, 6):
            yield t+Q(j, 6), t+min(Q(j, 5), Q(j+1, 7))


def multiplier(N, J=12):
    m = 7*N+J
    primes = [p for p in range(2, m+1)
              if all(p % j for j in range(2, isqrt(p)+1))]
    div = prod(p for p in primes if any(x <= Q(N, p) < y for x, y in windows()))
    return Q(48*lcm(*range(1, m+1))*lcm(*range(1, m//2+1)), div), div


def evaluate(t, z):
    """Horner division, value and integrated divided difference."""
    x = y = u = v = 0
    r, s = z
    for k in range(len(t)-1, -1, -1):
        if k+1 < len(t):
            u += Q(x, k+1)
            v += Q(y, k+1)
        x, y = x*r-y*s+t[k], y*r+x*s
    return (x, y), (u, v)


def reduce_form(t):
    V = [Q(0)]*len(t)
    q = 0
    for k in range(len(t)-1, -1, -1):
        q = t[k]+2*q
        if k:
            V[k] = Q(q, k)
    v = sum(V)
    aa, ra = evaluate(V, (0, 2))
    bb, rb = evaluate(V, (2, 2))
    ee, re = evaluate(V, (4, 0))
    ff, rf = evaluate(V, (-2, 0))
    a, b, c, d = v-aa[0], -aa[1], v-bb[0], -bb[1]
    e, f = v-ee[0], v-ff[0]
    g = (q, 0, 3*(c-v)/4, 2*a-3*c, -2*b-9*d/2, 0,
         b+3*d/2, -2*ra[1]-3*rb[1])
    h = (0, Q(-q, 48), 3*d/4, -2*b-3*d, -2*a+9*c/2-4*e+f+v/2,
         2*e-f, a-3*c/2, 3*rb[0]-2*ra[0]-2*re[0]+rf[0])
    return g, h, (q, v, *aa, *bb, ee[0], ff[0])


def all_constants(bits):
    g, p2, p, l, one = constants(bits)
    unit = 1 << bits
    t = sum(((-1)**k*(unit >> (2*k+1)))//(2*k+1) for k in range(bits//2))
    m = sum((unit >> (2*k))//(2*k+1) for k in range(bits//2))
    w = sum(((-1)**(k+1)*(unit >> (2*k)))//k for k in range(1, bits//2+1))
    def pad(x):
        return Q(x-4, unit), Q(x+bits+4, unit)
    j = tuple(2*x+y for x, y in zip(l, pad(w)))
    return g, p2, p, pad(t), l, pad(m), j, one


def rank(rows):
    base = {}
    for row in rows:
        row = list(row)
        for k, u in enumerate(row):
            if u:
                if k not in base:
                    base[k] = [Q(x, u) for x in row]
                    break
                row[:] = [x-u*y for x, y in zip(row, base[k])]
    return len(base)


def verify_exponents():
    last = Q(0)
    total = Q(0)
    for lo, hi in windows():
        assert last <= lo < hi
        last = hi
        total += 1/lo-1/hi
    assert total > Q("2.109")
    cost = Q(3, 2)-total/7
    assert cost < Q("1.198676")
    x = Q(247, 100)
    bound = (6*log_range((4+x)*(3+x))[1]-5*log_range(x)[0])/7
    assert bound < Q("2.4111")
    gamma = tuple((6*u+5*v)/7 for u, v in zip(log_range(Q(49, 12)),
                                                log_range(Q(10, 7))))
    assert Q("1.4606") < gamma[0] < gamma[1] < Q("1.4607")
    root = Q("2.2360679")
    assert root**2 < 5 < Q("2.236068")**2
    a, b = Q("8.3524"), Q("3.94649")
    assert 0 < a-2-root and (a-2-root)**2 < 4*(2+root)
    assert 0 < b-2 and (b-2)**2 < 2+4/Q("2.236068")
    alpha = (5*log_range(a)[0]+log_range(b)[0])/7
    assert alpha > Q("1.712") > gamma[1]+Q(1, 4)
    assert gamma[0]-cost-Q(1, 4) > Q(".011")
    print("Log cost", rounded(cost, cost), "pole rate", rounded(*gamma))
    print("Residual rate > 1.712, cleared margin > .011")


def moments(m):
    """Separate monomial recurrence, using the two initial periods."""
    gs = [(1, 0, 0, 0, 0, 0, 0, 0)]
    hs = [(0, Q(-1, 48), 0, 0, 0, 0, 0, 0)]
    logs = {
        (0, 2): ((0, 0, 0, 0, -1, 0, Q(1, 2), 0),
                 (0, 0, 0, 1, 0, 0, 0, 0)),
        (2, 2): ((0, 0, 0, 0, Q(-3, 2), 0, Q(1, 2), 0),
                 (0, 0, Q(1, 4), -1, 0, 0, 0, 0)),
        (4, 0): ((0, 0, 0, 0, -2, 1, 0, 0), (0,)*8),
        (-2, 0): ((0, 0, 0, 0, -1, 1, 0, 0), (0,)*8)
    }
    state = {z: list(zip(*v)) for z, v in logs.items()}
    for k in range(1, m+1):
        g, h = [], []
        for i in range(8):
            integrals = []
            for z, data in logs.items():
                val = mult(z, state[z][i])
                val = (val[0]+Q(i == 7, k), val[1])
                state[z][i] = val
                integrals.append(tuple(Q(v[i]-u, k) for v, u in zip(data, val)))
            a, c, e, f = integrals
            g.append(2*gs[-1][i]+2*a[1]+3*c[1]-Q(3*(i == 2), 4*k))
            h.append(2*hs[-1][i]-3*c[0]+2*a[0]+2*e[0]-f[0]+Q(i == 4, 2*k))
        gs.append(tuple(g))
        hs.append(tuple(h))
    return list(zip(*gs)), list(zip(*hs))


def constrain(aux, tau):
    """Five rational equations equivalent to (3)."""
    _, v, a, b, c, e, w, f = aux
    u = Q(2*tau, 1+tau*tau)
    return (3*c-2*a-v, 3*e+2*b, a+v/2-u*tau*w, b-u*w, tau*(f-2*w+v))


def coefficient_C(aux):
    _, v, a, b, c, e, _, _ = aux
    return 3*c-2*a-v, 3*e+2*b


def low_columns(k, h):
    f = polynomial(k, h-k)
    g = [u+v for u, v in zip([0]+f, polynomial(k-1, h-k+1))]
    return tuple(coefficient_C(reduce_form(t)[2]) for t in (f, g))


WINDOWS = ((Q(2, 7), Q(1, 3), Q(2, 5)),
           (Q(3, 7), Q(1, 2), Q(4, 7)),
           (Q(3, 5), Q(2, 3), Q(5, 7)),
           (Q(4, 5), Q(5, 6), Q(6, 7)))


def check_prime_table():
    data = []
    gain = Q(0)
    for k, (left, mid, right) in enumerate(WINDOWS, 1):
        assert k <= 5*left < 5*right <= k+1
        assert k <= 6*left < 6*mid == k+1
        assert k+1 < 6*right <= k+2
        assert 7*left-k >= 1 and 7*right-k-2 <= 0
        a, b = low_columns(k, k)
        det = a[0]*b[1]-a[1]*b[0]
        assert det
        data.append(str(det))
        gain += (1/left-1/right)/7
    assert gain == Q(29, 105)
    print("A2 determinants", *data)
    print("Forced log rate", gain)


def mod(u, p):
    return (u.numerator*pow(u.denominator, -1, p)) % p


def at2(poly):
    return sum(x << k for k, x in enumerate(poly))


def cartier_data(N, p, k, second):
    """Low coefficient polynomials in (A3) and (A5), modulo p."""
    l, r = 5*N % p, 6*N % p
    if second:
        assert 2*r < l and N == p+r-l
        # Coefficients in S^r and 1/j for the two finite logarithms.
        s = [(-1)**j*comb(r, j) % p for j in range(r+1)]
        inv = [0]+[pow(j, -1, p) for j in range(1, p)]
        u = [0]*(p+2*r-l+1)
        for m in range(r, 2*r+1):
            # [X^l] (y+X)^m E(y,X) evaluated by the beta sum.
            coeff = (-1)**(l-m-1)*inv[l]*pow(comb(l-1, m), -1, p)
            u[p+m-l] = s[m-r]*coeff % p
        z = []
        for j in range(l, p):
            value = sum(v*inv[j-r-i] for i, v in enumerate(s))
            z.append(value*comb(j, l) % p)
        assert all(v == 0 for v in u[:N]) and u[N] and z[0]
        z += [0]*(len(u)-len(z))
        z = [-(k+1)*(2*x+y) % p for x, y in zip(u, z)]
        u = [(k+1)*x % p for x in u]
    else:
        assert 2*r-l >= p and N == r-l
        low = polynomial(l, r-l)
        assert all(v % p == 0 for v in low[p-l:p]+low[2*p-l:])
        u, z = low[:p-l], low[p:]
    assert (at2(u)*at2(deriv(z))-at2(deriv(u))*at2(z)) % p
    return u, z


def predicted_C(p, k, u, z):
    f, g = low_columns(k, k)
    target = tuple((at2(u)*mod(x, p)+at2(z)*mod(y, p)) % p
                   for x, y in zip(f, g))
    if mod(f[0]*g[1]-f[1]*g[0], p):
        assert any(target)
    return target[0], (-1)**(p//2)*target[1]


def verify_cartier(N, aux):
    """Compare C or p*C from all thirteen rows with the low blocks."""
    used = 0
    for p in range(17, 4*N+1):
        if p*p <= 7*N+12 or any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        k, l = divmod(5*N, p)
        if not 1 <= k <= 4:
            continue
        left, mid, right = WINDOWS[k-1]
        if not left*p < N < right*p or N == mid*p:
            continue
        second = N > mid*p
        if (l-2*(6*N % p) if second else l) <= 12:
            continue
        u, z = cartier_data(N, p, k, second)
        target = predicted_C(p, k, u, z)
        for j, row in enumerate(aux):
            raw = tuple(mod((1 if second else p)*v, p) for v in coefficient_C(row))
            assert raw == tuple((v << j) % p for v in target)
        used += 1
    return used


def all_windows_at_512():
    """Compare full polynomial factorizations over all eight windows."""
    N = 512
    primes = (1543, 1283, 1031, 907, 769, 727, 617, 601)
    terms = [0]*N+[comb(6*N, 5*N)]
    for j in range(6*N):
        num = -terms[-1]*(6*N-j)*(6*N+j+1)
        den = (j+1)*(N+j+1)
        assert num % den == 0
        terms.append(num//den)
    for idx, p in enumerate(primes):
        assert p*p > 7*N+12 and all(p % j for j in range(2, isqrt(p)+1))
        k = 1+idx//2
        left, mid, right = WINDOWS[k-1]
        second = idx % 2
        assert left*p < N < right*p and second == (N > mid*p)
        l, r = 5*N % p, 6*N % p
        assert (l-2*r if second else l) > 12
        u, z = cartier_data(N, p, k, second)
        f = polynomial(k, 0)
        g = [v+w for v, w in zip([0]+f, polynomial(k-1, 1))]
        divisor = p if second else 1
        assert all(x % divisor == 0 for x in terms)
        seq = [x//divisor % p for x in terms]
        rhs = [0]*((k+2)*p)
        for low, high in ((u, f), (z, g)):
            assert len(low)+12 <= p
            for i, x in enumerate(high):
                for j, v in enumerate(low):
                    rhs[i*p+j] += x*v
        assert seq == [x % p for x in rhs[:len(seq)]]
        assert not any(x % p for x in rhs[len(seq):])
        target = predicted_C(p, k, u, z)
        assert any(target)
        for j in (0, 12):
            row = [0]*j+seq
            s = 0
            val = (0, 0)
            for t in range(len(row)-1, 0, -1):
                s = (row[t]+2*s) % p
                if not t % p:
                    # (2+2i)^t = (8i)^floor(t/2) * (2+2i)^(t mod 2).
                    cyc = [(1, 0), (0, 1), (-1, 0), (0, -1)]
                    c = scale(cyc[t//2 % 4], pow(8, t//2, p))
                    if t % 2:
                        c = mult(c, (2, 2))
                    am = scale(cyc[(-t) % 4], pow(2, t, p))
                    step = add(scale(c, 3), scale(am, -2), (-1, 0))
                    val = add(val, scale(step, s*pow(t//p, -1, p)))
            assert tuple(v % p for v in val) == tuple((v << j) % p for v in target)
    print("A1, A3 and A5 at N=512, shifts 0 and 12, primes", *primes)


def w_at(poly, z):
    """Polynomial value, derivative and Wronskian from divided differences."""
    n = len(poly)-1
    p = dp = u = du = (0, 0)
    for j in range(n, -1, -1):
        if j < n:
            u = add(u, scale(p, Q(1, j+1)))
            du = add(du, scale(dp, Q(1, j+1)))
        dp = add(mult(dp, z), p)
        p = add(mult(p, z), (poly[j], 0))
    s, t = mult(z, (1-z[0], -z[1]))
    ld = scale((-s, t), Q(1, s*s+t*t))
    w = add(mult(mult(p, p), ld), mult(p, du), scale(mult(dp, u), -1))
    return w


def expected_w(N, z):
    s = mult(z, (1-z[0], -z[1]))
    a = (1, 0)
    for _ in range(N-1):
        a = mult(a, s)
    return scale(a, -Q(factorial(6*N)**2, factorial(5*N)*factorial(7*N)))


def denominator_test(N, aux):
    """Finite necessary divisor for t from the slope-independent C equation."""
    c = list(map(coefficient_C, aux))
    base = c[0]
    extra = lcm(*((x-y*2**j).denominator for j, col in enumerate(c)
                  for x, y in zip(col, base)))
    det = prod((5*N-j)*(7*N+1+j) for j in range(12))
    assert det % extra == 0
    common = gcd(*(int(extra*(x-y*2**j)) for j, col in enumerate(c)
                   for x, y in zip(col, base)))
    assert common
    divisor = lcm(*((Q(extra, common)*y).denominator for y in base))
    assert log_range(divisor)[0] > Q(7*N, 4)+log_range(8191)[1]
    return divisor



def check(N):
    n, d = 5*N, 7*N
    D, div = multiplier(N)
    p = polynomial(n, N)
    assert len(p) == d+1 and all(x % div == 0 for x in p)
    gs, hs, aux = zip(*(reduce_form([0]*j+p) for j in range(13)))
    monomials = moments(d+12)
    for rows, cols in zip((gs, hs), monomials):
        for j, row in enumerate(rows):
            assert row == tuple(sum(v*w for v, w in zip(p, col[j:]))
                               for col in cols)
    for z in ((0, 2), (2, 2), (4, 0), (-2, 0), (2, 0), (Q(1, 2), 0)):
        assert w_at(p, z) == expected_w(N, z)
    count = verify_cartier(N, aux)
    necessary = denominator_test(N, aux)
    allrows = gs+hs
    joint = [g+h for g, h in zip(gs, hs)]
    assert rank(joint) == 9
    for u in (0, Q(1), -1, Q(48, 7)):
        mix = [tuple(x+u*y for x, y in zip(g, h)) for g, h in zip(gs, hs)]
        assert rank(mix) == 6+bool(u)
        assert rank([r[2:-1] for r in mix]) == 4+bool(u)
        assert rank([r[2:-1]+constrain(a, u) for r, a in zip(mix, aux)]) == 4+bool(u)
    assert all((x*D).denominator == 1 for r in allrows for x in r)
    content = gcd(*(int(x*D) for r in allrows for x in r))
    primitive = D/content
    assert gcd(*(int(x*primitive) for r in allrows for x in r)) == 1
    height = max(abs(int(x*primitive)) for r in allrows for x in r)
    values = all_constants(8*d+300)
    def size(rows):
        lo, hi = map(max, zip(*(absolute(r, values) for r in rows)))
        return -log_range(hi)[1], -log_range(lo)[0]
    cost = log_range(primitive)
    raw = size(gs)
    secondary = size(hs)
    net = raw[0]-cost[1], raw[1]-cost[0]
    amounts = cost, raw, secondary, net, log_range(height), log_range(necessary)
    print(N, d, *(rounded(a/d, b/d) for a, b in amounts), count, flush=True)


def growth(N):
    n, d = 5*N, 7*N
    J = 12+isqrt(N)+d//5000
    p = polynomial(n, N)
    D, div = multiplier(N, J)
    assert J < n and all(v % div == 0 for v in p)
    gs, hs, aux = zip(*(reduce_form([0]*j+p) for j in range(J+1)))
    assert rank([g+h for g, h in zip(gs, hs)]) == 9
    for tau in (0, Q(1), -1, Q(48, 7)):
        mix = [tuple(x+tau*y for x, y in zip(g, h)) for g, h in zip(gs, hs)]
        assert rank(mix) == 6+bool(tau)
        assert rank([constrain(a, tau) for a in aux]) == 4+bool(tau)
    assert all((x*D).denominator == 1 for r in gs+hs for x in r)
    content = gcd(*(int(x*D) for r in gs+hs for x in r))
    primitive = D/content
    q = [1]
    for _ in range(2):
        for v in ([4, 0, 1], [8, -4, 1], [-4, 1], [2, 1]):
            t = [0]*(len(q)+len(v)-1)
            for j, x in enumerate(q):
                for k, y in enumerate(v):
                    t[k+j] += x*y
            q = t
    for j in range(J-12):
        r = [0]*J
        for k, v in enumerate(q, j):
            r[k] += v*(k-n)*(k+d+1)
            if k:
                r[k-1] -= v*k*(k+N)
        t = [u-2*v for u, v in zip([0]+r, r+[0])]
        assert t[13+j] and not any(t[14+j:]) and not at2(t)
        assert all(sum(x*y for x, y in zip(t, row)) == 0 for row in zip(*gs))
        assert all(sum(x*y for x, y in zip(t, row)) == 0 for row in zip(*hs))
    vals = all_constants(8*d+300)
    lo, hi = map(max, zip(*(absolute(r, vals) for r in gs+hs)))
    raw = -log_range(hi)[1], -log_range(lo)[0]
    cost = log_range(primitive)
    net = raw[0]-cost[1], raw[1]-cost[0]
    height = max(abs(int(x*primitive)) for r in gs+hs for x in r)
    rates = cost, raw, net, log_range(height)
    print(N, d, J, J-12, *(rounded(x/d, y/d) for x, y in rates))


def growth_rates():
    eta = Q(1, 5000)
    cost = Q("1.198676")+3*eta/2
    assert cost < Q("1.199")
    assert Q("2.4111")+cost+eta*log_range(4)[1] < Q("3.611")
    assert Q("1.712")-eta*log_range(4)[1] > Q("1.4607")+Q(".25")
    assert Q("1.4606")-Q("1.199")-Q(".25")-eta*LOG2[1] > Q(".011")
    loss = eta*sum(Q(1, k)+Q(1, k+2) for k in range(1, 5))
    assert Q(29, 105)-loss > Q(".2755") > Q(".25")+eta*LOG2[1]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for this verification.")
    verify_exponents()
    check_prime_table()
    all_windows_at_512()
    print("N d cost raw_G raw_H net height t_divisor Cartier_primes")
    for index in (8, 16, 32, 64):
        check(index)
    growth_rates()
    print("N d J kernel cost raw net height")
    for index in (8, 16, 32, 64):
        growth(index)

"""Exact arithmetic for the six arctangent forms. Python 3.10+, no dependencies."""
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


def windows():
    for t in range(16):
        for a in range(1, 11):
            yield t + Q(a, 11), t + min(Q(a, 10), Q(a+1, 12))


def verify_rates():
    last = Q(0)
    total = Q(0)
    for left, right in windows():
        assert last <= left < right
        total += 1/left - 1/right
        last = right
    assert total > Q("2.772")
    cost = Q(3, 2) - total/12
    assert cost < Q("1.269")
    assert cost + Q(11, 12)*log_range(6)[1] < Q("2.912")
    root2 = Q("1.41421356")
    rho, other = Q("4.61158"), Q("3.84775")
    assert root2**2 < 2
    assert 0 < rho-1-root2 and (rho-1-root2)**2 < 2+2*root2
    assert 0 < other-2 and (other-2)**2 < 2+root2
    assert log_range(rho)[0] > Q("1.528")
    decay = (10*log_range(rho)[0] + log_range(other)[0])/12
    assert decay > Q("1.386")
    assert decay-cost > Q(".117")
    threshold = Q(43, 24)*LOG2[0]-1 + log_range(Q(5, 4))[0]/2
    assert threshold > Q(".353") > 2*Q(".117")
    shift_cost = Q(1, 50)*(2 + log_range(101)[1])
    assert shift_cost < Q(".133")
    assert threshold-shift_cost > Q(".220") > 2*Q(".102")
    assert decay-cost-Q(".015") > Q(".102")
    print("Clearing upper bound", rounded(cost, cost))
    print("Decay lower bound exceeds 1.386, margin exceeds .117")


def multiplier(N, J=5):
    d = 12*N
    primes = [p for p in range(2, d+6)
              if all(p % j for j in range(2, isqrt(p)+1))]
    div = prod(p for p in primes if any(x <= Q(N, p) < y for x, y in windows()))
    a = 8*lcm(*range(1, d+J+1))*lcm(*range(1, (d+J)//2+1))
    return Q(a, div), div


def polynomial(n, b):
    return [0]*b + [(-1)**j * comb(n+b, j)*comb(n+b+j, n)
                    for j in range(n+b+1)]


def pair_at_i(t):
    return (sum(t[::4]) - sum(t[2::4]), sum(t[1::4]) - sum(t[3::4]))


def split(t):
    """Euclidean division by 1+y^2, in ascending powers."""
    a = list(t)
    for j in reversed(range(2, len(a))):
        a[j-2] -= a[j]
    assert tuple(a[:2]) == pair_at_i(t)
    return a[0], a[1], a[2:]


def coefficients(t):
    a, b, u = split(t)
    v = [0] + [Q(x, j) for j, x in enumerate(u, 1)]
    c, e, w = split(v)
    return (2*b, Q(3*a, 8), 2*sum(v)-c, -2*e,
            -4*sum(Q(x, j) for j, x in enumerate(w, 1)))


def via_recurrence(t):
    """Independent monomial recurrence. Entries are G, pi², pi, log 2, 1."""
    f = [(0, Q(3, 8), 0, 0, 0), (2, 0, 0, 0, 0)]
    u = [(0, 0, Q(1, 4), 0, 0), (0, 0, 0, Q(1, 2), 0)]
    for k in range(len(t)-2):
        f.append(tuple((Q(2*(j == 2)) - 4*y)/(k+1) - x
                       for j, (x, y) in enumerate(zip(f[k], u[k+1]))))
        u.append(tuple(Q(j == 4, k+1) - x for j, x in enumerate(u[k])))
    return tuple(sum(c*x for c, x in zip(t, col)) for col in zip(*f))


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


def wronskian(t, n, b):
    d = len(t)-1
    p, dp = pair_at_i(t), pair_at_i(deriv(t))
    u = [sum(Q(t[k], k-j) for k in range(j+1, d+1)) for j in range(d)]
    # The derivative of log(1-1/z) at i is (-1+i)/2.
    w = add(mult(mult(p, p), (Q(-1, 2), Q(1, 2))),
            mult(p, pair_at_i(deriv(u))),
            mult(scale(dp, -1), pair_at_i(u)))
    z = (1, 0)
    for _ in range(b-1):
        z = mult(z, (1, 1))
    assert w == scale(z, -Q(factorial(n+b)**2, factorial(n)*factorial(n+2*b)))
    assert w != (0, 0)
    assert all((lcm(*range(1, d+1))*x).denominator == 1 for x in u)


def det(rows):
    a = [list(row) for row in rows]
    n = len(a)
    s, den = 1, 1
    for i in range(n-1):
        if not a[i][i]:
            k = next((j for j in range(i+1, n) if a[j][i]), None)
            if k is None:
                return 0
            a[i], a[k] = a[k], a[i]
            s = -s
        for j in range(i+1, n):
            for k in range(i+1, n):
                v = a[j][k]*a[i][i] - a[j][i]*a[i][k]
                assert v % den == 0
                a[j][k] = v//den
        den = a[i][i]
    return s*a[-1][-1]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def seven(n, b, rows):
    # Q=(1+y^2)^2, R=−lambda Q−S Q″−(b+1) S′ Q′.
    r = [0]*5
    for k, c in enumerate([1, 0, 2, 0, 1]):
        r[k] += c*(k*(k+2*b+1) - n*(n+2*b+1))
        if k:
            r[k-1] -= c*k*(k+b)
    t = [x+y for x, y in zip(r+[0, 0], [0, 0]+r)]
    assert t[-1] and all(dot(t, col) == 0 for col in zip(*rows))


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


def check(N):
    n, b, d = 10*N, N, 12*N
    t = polynomial(n, b)
    assert len(t) == d+1
    wronskian(t, n, b)
    D, div = multiplier(N)
    assert all(x % div == 0 for x in t)
    forms = [coefficients([0]*j+t) for j in range(7)]
    assert forms == [via_recurrence([0]*j+t) for j in range(7)]
    seven(n, b, forms)
    forms = forms[:6]
    assert all((D*x).denominator == 1 for r in forms for x in r)
    z = [[int(D*x) for x in r] for r in forms]
    content = gcd(*(x for r in z for x in r))
    z = [[x//content for x in r] for r in z]
    primitive = D/content
    assert gcd(*(x for r in z for x in r)) == 1
    pair = pair_at_i(t)
    assert dot(pair, pair) >= comb(2*n+2*b, n)**2*Q(5, 4)**d
    assert det([v[:2] for v in z[:2]]) == -Q(3, 4)*primitive**2*dot(pair, pair)
    cof = [(-1)**i*det(z[:i]+z[i+1:]) for i in range(6)]
    assert any(cof) and all(dot(cof, col) == 0 for col in zip(*z))
    kernel = max(map(abs, cof))//gcd(*cof)
    direction = max(map(abs, pair))//gcd(*pair)

    vals = constants(7*d+150)
    lower, upper = map(max, zip(*(absolute(v, vals) for v in forms)))
    cost = log_range(primitive)
    decay = (-log_range(upper)[1], -log_range(lower)[0])
    net = (decay[0]-cost[1], decay[1]-cost[0])
    height = max(abs(x) for r in z for x in r)
    amounts = (cost, decay, net, log_range(height), log_range(kernel),
               log_range(direction))
    print(N, d, *(rounded(lo/d, hi/d) for lo, hi in amounts))


def many_shifts(N):
    n, b, d = 10*N, N, 12*N
    J = d//100
    m = J-2
    assert J >= 6
    t = polynomial(n, b)
    D, div = multiplier(N, J)
    assert all(x % div == 0 for x in t)
    rows = [coefficients([0]*j+t) for j in range(J+1)]
    assert rows[-1] == via_recurrence([0]*J+t)
    assert all((D*x).denominator == 1 for r in rows for x in r)
    content = gcd(*(int(D*x) for r in rows for x in r))
    for j in range(J-5):
        # Q = y^j (1+y²)^2.
        r = [0]*(m+1)
        for k, v in enumerate((1, 0, 2, 0, 1), j):
            r[k] += v*(k-n)*(k+d+1)
            if k:
                r[k-1] -= v*k*(k+b)
        c = [x+y for x, y in zip(r+[0, 0], [0, 0]+r)]
        assert c[j+6] and not any(c[j+7:])
        assert all(dot(c, col) == 0 for col in zip(*rows))
    L = lcm(*range(n-m, n+1))*lcm(*range(d+1, d+m+2))
    for k in range(m+1):
        q = [Q(0)]*(m+2)
        for j in range(k, -1, -1):
            a = prod(s*(s+b) for s in range(j+1, k+1))
            z = prod((s-n)*(s+d+1) for s in range(j, k+1))
            q[j] = Q(a, z)
            assert L % q[j].denominator == 0
            assert (j-n)*(j+d+1)*q[j]-(j+1)*(j+b+1)*q[j+1] == (j == k)
    vals = constants(7*d+150)
    lower, upper = map(max, zip(*(absolute(v, vals) for v in rows)))
    cost = log_range(D/content)
    decay = (-log_range(upper)[1], -log_range(lower)[0])
    net = (decay[0]-cost[1], decay[1]-cost[0])
    amounts = cost, decay, net, log_range(L)
    print(N, d, J, J-5, *(rounded(lo/d, hi/d) for lo, hi in amounts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions for the verification.")
    verify_rates()
    print("N d multiplier raw_decay net_decay height kernel direction")
    for index in (8, 16, 32):
        check(index)
    print("N d J explicit_kernel_dimension multiplier raw_decay net_decay lcm_cost")
    for index in (60, 80, 100):
        many_shifts(index)

"""Two-place quadratic comparison, Python 3.10+, standard library only."""
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial, gcd, lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
A = Q(1, 4)
POINTS = [(Q(2, 3), Q(7, 3)), (3*A, Q(17, 8)), (4*A, Q(5, 4)),
          (5*A, 2*A), (6*A, Q(0))]


def charge(x, t):
    """Count both lists in (14) at a rational scaled prime."""
    cuts = sorted({0, x/2, x, (-2*A) % x, (-A) % x, (3*A) % x})
    result = Q(t)
    for u, v in zip(cuts, cuts[1:]):
        y = (u+v)/2
        d = 1 if 2*y < x else 2
        free = 0 if d == 1 else -1
        left, right = [], []
        span = -(-1//x)+1
        for k in range(-span, span+1):
            z = k*x+y
            if -A <= z < 3*A:
                left.append(k)
            if -2*A <= z < -A or 0 <= z < 3*A:
                right.append(k)
        a, b = len(left), len(right)
        h = a - int(free in left)
        j = b - int(free in right)
        if t < d:
            extra = min(a-h, j) + min(h, b-j)
        elif t == d:
            extra = min(a, b, h+j)
        else:
            extra = 0
        result += (v-u) * ((h+j)*max(0, d-t) + extra)
    return result


def check_bands():
    vertices = {Q(m, 4*j) for m in range(1, 7) for j in range(1, 4)}
    area = Q(0)
    checks = 0
    for (a, b), (c, d) in zip(POINTS, POINTS[1:]):
        cuts = sorted({a, c} | {z for z in vertices if a < z < c})
        for x in cuts + [(u+v)/2 for u, v in zip(cuts, cuts[1:])]:
            assert charge(x, 0) == b + (x-a)*(d-b)/(c-a)
            checks += 1
        area += (c-a)*(b+d)/2
    assert area == Q(8, 9)
    print("Large-prime interpolation checks", checks, "area", area)

    def dist(y):
        return min(y % 1, -y % 1)

    for i in range(1, 161):
        x = Q(i, 240)
        tau = A/x
        bound = Q(5, 2)-x*(dist(tau)+dist(3*tau))/2
        assert charge(x, 2 if tau % 1 <= 2*A else 1) <= bound
    print("Small-prime samples", 160)
    constant = area+Q(5, 3)-(A**2*Q(8, 3)+(3*A)**2*Q(121, 81))/2
    coeff = A**2+(3*A)**2
    assert (constant, coeff) == (Q(197, 96), Q(5, 8))
    return linear([(1, (constant, constant)), (coeff, LOG2)])


def log_small(x):
    """For 1 <= x <= 2, enclose log(x) via twice the atanh series."""
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    s = 2 * sum(t**j / j for j in range(1, 54, 2))
    return s, s + 2 * t**55 / (55 * (1-t*t))


LOG2 = log_small(Q(2))


def log_bounds(x):
    """Scale to [1,2), round out to 72 bits, use rational arithmetic."""
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    x = Q(x) / Q(2)**k
    if x < 1:
        x *= 2
        k -= 1
    den = 1 << 72
    a, b = x*den // 1, -((-x*den)//1)
    return (log_small(Q(a, den))[0] + k*LOG2[k < 0],
            log_small(Q(b, den))[1] + k*LOG2[k >= 0])


def linear(terms):
    return tuple(sum(c*b[i ^ (c < 0)] for c, b in terms) for i in (0, 1))


def rounded(bounds, digits=6):
    a, b = [(x*10**digits + Q(1, 2))//1 for x in bounds]
    assert a == b
    return ("-" if a < 0 else "") + f"{abs(a)//10**digits}.{abs(a)%10**digits:0{digits}d}"


def rates(area):
    real = linear([(Q(1, 16), LOG2), (Q(27, 32), log_bounds(Q(9, 2))),
                   (Q(25, 32), log_bounds(Q(6, 5))),
                   (-Q(3, 16), log_bounds(Q(4, 3)))])
    height = linear([(-A, LOG2)])
    margin = linear([(1, real), (-1, height), (Q(119, 24), LOG2),
                     (-2, area)])
    width = linear([(5, LOG2), (-1, area), (-1, height)])
    assert margin[0] > Q(4042625, 100000000) > Q(4, 99)
    assert Q(190*4, 99) > Q(15, 2) > Q(36, 5)
    assert Q(189*4, 99) > 11*LOG2[1]
    assert width[0] > 0 and 11*LOG2[1]/width[0] < Q(6609, 1000)
    assert Q(4, 5)*log_bounds(Q(3))[1] < 1
    assert (1+log_bounds(Q(10))[1])/4+Q(5*121, 96) < Q(36, 5)
    print("D, U, Lambda, M, W", *(rounded(q, 11) for q in
                                  (real, height, area, margin, width)))
    print("Stability and separation checks passed.")


def v2(x):
    assert x != 0
    return (x & -x).bit_length()-1


def vand(nodes):
    return sum(v2(i-j) for i in nodes for j in nodes if j < i)


def det(matrix):
    """Integer Bareiss determinant with row pivoting."""
    n = len(matrix)
    sign = old = 1
    for k in range(n-1):
        j = next((j for j in range(k, n) if matrix[j][k]), None)
        if j is None:
            return 0
        if j != k:
            matrix[j], matrix[k] = matrix[k], matrix[j]
            sign = -sign
        row = matrix[k]
        for i in range(k+1, n):
            r = matrix[i]
            for j in range(k+1, n):
                y = row[k]*r[j] - r[k]*row[j]
                r[j], rem = divmod(y, old)
                assert not rem
        old = row[k]
    return sign*matrix[-1][-1]


def nodes(n):
    a = n//4
    return list(range(-a, 3*a)), list(range(-2*a, -a))+list(range(3*a))


def entries(n):
    """T and T' from (3) using pairs (constant, slope)."""
    zero = Q(0)
    T = {0: (zero, zero), -1: (Q(1), Q(-2))}
    D = {0: (zero, Q(4))}
    for i in range(3*n//4-1):
        z = 2*i+1
        mul = Q(z+1, z)
        v, w = D[i]
        t, _ = T[i]
        T[i+1] = (mul*t + mul/z, zero)
        D[i+1] = (mul*v - 2*t/z**2 + Q(2, z*z) - Q(4*(z+1), z**3),
                  mul*w)
    for i in range(-2, -n//2-1, -1):
        z = 2*i+1
        mul = Q(z, z+1)
        v, w = T[i+1]
        T[i] = (mul*v - Q(1, z), mul*w)
    I, J = nodes(n)
    return [[D[i] if i == j else tuple((x-y)/(j-i) for x, y in zip(T[j], T[i]))
             for j in J] for i in I]


def polynomial(n):
    rows = entries(n)
    d = lcm(*(z.denominator for r in rows for cell in r for z in cell))
    M = [[(int(d*x), int(d*y)) for x, y in r] for r in rows]

    def at(t):
        return det([[x+t*y for x, y in r] for r in M])

    values = [at(t) for t in range(n+1)]
    coeff = [0]*(n+1)
    basis = [1]
    for j in range(n+1):
        q, rem = divmod(values[0], factorial(j))
        assert rem == 0
        for i, b in enumerate(basis):
            coeff[i] += q*b
        basis = [x-j*y for x, y in zip([0]+basis, basis+[0])]
        values = [y-x for x, y in zip(values, values[1:])]
    for t in (-1, -7, n+3):
        assert at(t) == sum(c*t**i for i, c in enumerate(coeff))
    while not coeff[-1]:
        coeff.pop()
    content = gcd(*coeff) * (1 if coeff[-1] > 0 else -1)
    P = [c//content for c in coeff]
    assert gcd(*P) == 1 and P[-1] > 0
    return P, Q(d**n, content)


def eta_check(P, n, scale):
    """Check (6) by independently evaluating 2*eta via its series."""
    I, J = nodes(n)
    exact = (n+sum(2*k-k.bit_count() for k in range(n))
             + 2*n*(n-1)+vand(I)+vand(J)+2*vand(range(n)))
    v = exact+v2(scale.numerator)-v2(scale.denominator)
    m = len(P)-1
    mod = 1 << (v+m+1)
    y = 0
    b = 1
    k = 0
    while 2*k-k.bit_count() < v+m+1:
        t = k.bit_count()
        assert v2(b) == t
        y += (1 << (2*k-t))*pow((2*k+1)**2 * (b >> t), -1, mod)
        b = b * 2 * (2*k+1) // (k+1)
        k += 1
    z = 0
    for i in reversed(range(m+1)):
        z = (z*(y % mod)+(P[i] << (m-i))) % mod
    assert z == 1 << (v+m)
    return v


@cache
def catalan(bits):
    """Enclose 2^bits G by positive integral moments rounded out."""
    unit = 1 << bits
    b = [unit, unit]
    c = [unit, unit]
    lo = hi = 0
    for k in range(bits):
        lo += c[0] >> (k+1)
        hi += -((-c[1]) >> (k+1))
        t = 2*k+3
        for i in (0, 1):
            def quotient(x, y):
                return -((-x)//y) if i else x//y
            c[i] = quotient((t-1)*(t*c[i]+b[i]), t*t)
            b[i] = quotient((t-1)*b[i], t)
    return lo, hi+1


def real_check(P, n):
    bits = 512+5*n*n
    g = catalan(bits)
    a = b = 0
    for c in reversed(P):
        z = [w*y for w in (a, b) for y in g]
        a = (c << bits)+(min(z) >> bits)
        b = (c << bits)-((-max(z)) >> bits)
    assert a*b > 0
    # Store the dyadic interval with a compact mantissa.
    q = max(0, min(abs(a), abs(b)).bit_length()-90)
    a, b = a >> q, -((-b) >> q)
    assert a*b > 0
    lo, hi = sorted((abs(a), abs(b)))
    bounds = log_bounds(lo)[0], log_bounds(hi)[1]
    return [a, b, q-bits], linear([(1, bounds), (q-bits, LOG2)])


def certificate(n):
    P, scale = polynomial(n)
    v = eta_check(P, n, scale)
    interval, value = real_check(P, n)
    length = sum(map(abs, P))
    cost = log_bounds(abs(scale))
    sv = v2(scale.numerator)-v2(scale.denominator)
    odd = linear([(1, cost), (-sv, LOG2)])
    height = log_bounds(length)
    score = linear([(1, height), (1, value), (-v, LOG2)])
    divisor = Q(1, n*n)
    print(n, len(P)-1, v, *(rounded(linear([(divisor, t)])) for t in
                            (odd, cost, height, value, score)))
    return dict(n=n, degree=len(P)-1, coefficients=P,
                signed_multiplier=[scale.numerator, scale.denominator],
                height=max(map(abs, P)), length=length, real_interval=interval,
                dyadic_valuation=v)


def main():
    rates(check_bands())
    print("n degree v_2(P(eta)) odd multiplier length value score")
    data = [certificate(n) for n in (8, 16, 24)]
    assert data == json.loads((HERE/"witnesses.json").read_text(encoding="utf8"))
    print("Primitive polynomials, both local evaluations and certificates agree.")


if __name__ == "__main__":
    main()

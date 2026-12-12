"""Rate certificate and finite polynomial controls. See checks.md."""

import json
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial, gcd, isqrt, lcm, log, prod
from pathlib import Path

import odd
import real

BETA = Q(1995, 1000)
CASES = ((1, 0), (2, 0), (3, 0), (2, 1), (2, -1))
BITS = 12000


def dyadic_charge(v):
    # For -1 <= 1-6t(1-t) <= 1 and the slopes here, the coefficient
    # of log 2 stays between -14 and 21 for every t in [0,1].
    ell = Q(real.LOG2, real.A)
    assert abs(ell - Q(69314718056, 10**11)) < Q(1, 10**10)
    B = Q(58, 3)*ell
    A = -Q(34, 3)*ell
    return B+ell-(B-A+6*ell-v)**2/(24*ell)-Q(1, 10**10)


def rates():
    arch = real.check()
    poles = odd.check()
    tests = [(real.H, BETA, Q(0), Q(135878, 10000)),
             (Q(1073, 100), Q(1977, 1000), Q(52, 1000), None)]
    for t, beta, alpha, minimum in tests:
        assert t*(1+alpha) >= real.H
        gain = dyadic_charge(t*beta)
        if minimum is not None:
            assert gain > minimum
        margin = gain-t-arch-poles
        assert margin > Q(1, 1000)
        print(f"  alpha={float(alpha):.3f}, beta={float(beta):.3f}, "
              f"t={float(t):.3f}, D lower approx {float(gain):.8f} (rounded), "
              f"margin>{int(10**6*margin)/10**6:.6f}")


def valuation(n, q=2):
    assert n
    if q == 2:
        return (n & -n).bit_length()-1
    ans = 0
    while n % q == 0:
        n //= q
        ans += 1
    return ans


def order(x, q=2):
    return valuation(x.numerator, q)-valuation(x.denominator, q)


@cache
def fac(n):
    return factorial(n)


@cache
def poch(n):
    if n < 0:
        return (-1)**(-n)/poch(-n)
    return Q(fac(2*n), 4**n*fac(n))


def c(n):
    return Q(comb(2*n, n), 4**n)


def tables(bound):
    P, Z, H, O = [Q(0)], [Q(0)], [Q(0)], [Q(0)]
    for j in range(bound):
        g, t = c(j), Q(1, 2*j+1)
        P.append(P[j] + g*t)
        Z.append(Z[j] - P[j]*t/(j+1) - g*t*t/(j+1) - 2*g*t*t)
        H.append(H[j] + Q(1, j+1))
        O.append(O[j] + 2*t)
    return P, Z, H, O


DATA = tables(200)


@cache
def scalar(par):
    """Coefficients of L_X(1), in ascending order."""
    a, b, m, d, e = par
    D, E, A, B = d-m, e-m, a-m, b-m
    s = d+e-a-b-m
    assert 0 <= D <= E and s >= 0
    P, Z, H, O = DATA
    x = y = residues = Q(0)
    for j in range(E+1):
        u = ((-1)**m * fac(s)*poch(A-j)*poch(B-j)*poch(m+j)
             / (fac(j)*fac(E-j)))
        if j <= D:
            u /= fac(D-j)
            h = (O[abs(A-j)]+O[abs(B-j)]-O[m+j]-O[j]
                 + 2*H[j]-H[D-j]-H[E-j])
            x += 8*u
            y += 2*u*(Z[j]-P[j]*h)
            residues += u*c(j)*h
        else:
            u *= (-1)**(j+D+1)*fac(j-D-1)
            y -= 2*u*P[j]
            residues += u*c(j)
    assert not residues
    return y, x


def moments(par, r):
    """Shift all parameters by k to integrate binom(u,k)."""
    a, b, m, d, e = par
    s = d+e-a-b-m
    V = []
    for k in range(2*r+1):
        t = scalar(tuple(u+k for u in par))
        V.append(tuple(comb(s, k)*z for z in t))

    def entry(i, j):
        return tuple(sum(comb(i+j-k, i)*comb(i, k)*V[i+j-k][h]
                         for k in range(min(i, j)+1)) for h in range(2))

    return [[entry(i, j) for j in range(r+1)] for i in range(r+1)]


def determinant(A):
    prev = sign = 1
    n = len(A)
    for k in range(n-1):
        if not A[k][k]:
            row = next((j for j in range(k+1, n) if A[j][k]), None)
            if row is None:
                return 0
            A[k], A[row] = A[row], A[k]
            sign *= -1
        for i in range(k+1, n):
            for j in range(k+1, n):
                A[i][j], rem = divmod(A[i][j]*A[k][k]-A[i][k]*A[k][j], prev)
                assert not rem
        prev = A[k][k]
    return sign*A[-1][-1]


def primitive(par, r):
    """P = scale times Delta, gcd 1 with positive leading coefficient."""
    T = moments(par, r)
    n = r+1
    denom = lcm(*(u.denominator for row in T for pair in row for u in pair))
    V = [[(int(x*denom), int(y*denom)) for x, y in row] for row in T]
    g = gcd(*(u for row in V for pair in row for u in pair))
    V = [[(x//g, y//g) for x, y in row] for row in V]

    def sample(t):
        return determinant([[x+t*y for x, y in row] for row in V])

    data = [sample(i) for i in range(n+1)]
    result = [0]*(n+1)
    basis = [1]
    for j in range(n+1):
        w = data[0]*fac(n)//fac(j)
        for i, v in enumerate(basis):
            result[i] += w*v
        data = [b-a for a, b in zip(data, data[1:])]
        basis = [b-j*a for a, b in zip(basis+[0], [0]+basis)]
    assert sum(v*(-1)**j for j, v in enumerate(result)) == fac(n)*sample(-1)
    assert result[-1]
    content = gcd(*result) * (1 if result[-1] > 0 else -1)
    return ([v//content for v in result],
            Q(fac(n), content)*Q(denom, g)**n)


def gamma(par, r):
    a, b, m, d, e = par
    s = d+e-a-b-m
    return prod(Q(fac(s)*fac(b+i), fac(e-a+r)*fac(d-m-r+i))
                * poch(m+i)*poch(s-2*r+i)/(poch(d-b-r+i)*poch(e-a-r+i))
                for i in range(r+1))


def spot(N, charts, factors, scale):
    r = N*odd.WIDTH
    tested = improved = tight = 0
    for q in range(isqrt(80*N)+1, 68*N+5):
        if any(q % i == 0 for i in range(2, isqrt(q)+1)):
            continue
        costs = []
        for (p, path), factor in zip(charts, factors):
            profile = Counter()
            for j in range(q):
                profile.update(odd.levels(p, 2, 2*q, 4*j))
            cost = odd.collect(profile, r+1)+2*sum(i//q for i in range(r+1))
            costs.append(cost-order(factor, q))
        actual = order(scale, q)
        assert actual <= min(costs)
        tested += 1
        improved += min(costs) < costs[0]
        tight += actual == min(costs)
    return tested, improved, tight


@cache
def real_G():
    """An integer lower endpoint on scale 2^BITS and its error."""
    unit = 1 << BITS
    v, h, t = 0, 0, unit//2
    for j in range(BITS):
        h += unit//(2*j+1)
        v += (h*t) >> BITS
        t = t*(j+1)//(2*j+3)
    error = 4*(BITS+1)**2
    assert 0 < v < v+error < unit
    return v, error


@cache
def twice_eta():
    """Binary splitting of the dyadic series modulo 2^BITS."""
    mod = 1 << BITS

    def split(a, b):
        if a+1 == b:
            u = 2*(a+1)*(2*a+1)
            v = (2*a+3)**2
            return u, v, v
        m = (a+b)//2
        u, v, w = split(a, m)
        z, t, y = split(m, b)
        return (u*z) % mod, (v*t) % mod, (w*t+u*y) % mod

    _, d, n = split(0, BITS)
    return n*pow(d, -1, mod) % mod


def expanded(poly):
    """Intervals and dyadic valuations of both Taylor expansions."""
    n = len(poly)-1
    g, err = real_G()
    y = twice_eta()
    intervals = []
    orders = []
    for j in range(n+1):
        val = z = deriv = 0
        for i in range(n, j-1, -1):
            b = poly[i]*comb(i, j)
            val = val*g + (b << (BITS*(n-i)))
            deriv += (i-j)*abs(b)
            z = (z*y + (b << (n-i))) % (1 << BITS)
        exponent = BITS*(n-j)
        delta = 0 if not deriv else (deriv*err) << (exponent-BITS)
        l, u = val-delta, val+delta
        shift = max(0, max(abs(l), abs(u)).bit_length()-80)
        low, high = l >> shift, -((-u) >> shift)
        assert low*high > 0 and z
        intervals.append([low, high, shift-exponent])
        orders.append(valuation(z)+j-n)
    return intervals, orders


def control(N, offset):
    r = odd.WIDTH*N
    par = tuple(k*N+(offset if i == 2 else 0) for i, k in enumerate(odd.BASE))
    charts = odd.paths(par, r)
    factors = [prod(gamma(g, r) for g in path) for _, path in charts]
    poly, scale = primitive(par, r)
    for (t, _), factor in zip(charts[1:], factors[1:]):
        other, multiplier = primitive(t, r)
        assert other == poly and multiplier == factor*scale
    tested, improved, tight = spot(N, charts, factors, scale)
    intervals, orders = expanded(poly)
    A = max((log(max(abs(l), abs(u))) + e*log(2))/r**2-float(real.H)*j/r
            for j, (l, u, e) in enumerate(intervals))
    B = min(x*log(2)/r**2+float(BETA*real.H)*j/r for j, x in enumerate(orders))
    height = max(map(abs, poly))
    margin = B-A-float(real.H)*(r+1)/r
    print(f"N={N}, r={r:2d}, offset={offset:+d}, degree={r+1}, "
          f"A={A:.6f}, B={B:.6f}, margin={margin:.6f}")
    print(f"  six charts, {tested} prime costs, {tight} tight, {improved} improved")
    return dict(N=N, r=r, offset=offset, degree=r+1, coefficients=poly,
                height=height, length=sum(map(abs, poly)),
                scale=[scale.numerator, scale.denominator],
                real_coeff_intervals=intervals, dyadic_coeff_valuations=orders)


def records():
    return json.dumps([control(*case) for case in CASES], indent=2)+"\n"


if __name__ == "__main__":
    rates()
    expected = Path(__file__).with_name("certificates.json").read_text()
    assert records() == expected
    print("All primitive controls agree with certificates.json")

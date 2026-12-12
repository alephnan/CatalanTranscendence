"""Reproduce the rate certificate and exact primitive controls."""

import json
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, isqrt, log, prod
from pathlib import Path

import charts

SIZES = (2, 3, 4, 8, 16)


def valuation(n):
    assert n
    return (n & -n).bit_length()-1


@lru_cache(maxsize=None)
def fac(n):
    return factorial(n)


def c(n):
    return Q(comb(2*n, n), 4**n)


@lru_cache(maxsize=None)
def poch(n):
    if n < 0:
        return (-1)**(-n)/poch(-n)
    return Q(fac(2*n), 4**n*fac(n))


def data(bound):
    P, Z, H, O = [Q(0)], [Q(0)], [Q(0)], [Q(0)]
    for j in range(bound):
        g, t = c(j), Q(1, 2*j+1)
        P.append(P[j] + g*t)
        Z.append(Z[j] - P[j]*t/(j+1) - g*t*t/(j+1) - 2*g*t*t)
        H.append(H[j] + Q(1, j+1))
        O.append(O[j] + 2*t)
    return P, Z, H, O


def raw(par, tables):
    a, b, m, d, e = par
    D, E, A, B = d-m, e-m, a-m, b-m
    assert 0 <= D <= E
    s = d+e-a-b-m
    P, Z, H, O = tables
    x = y = residues = Q(0)
    for j in range(E+1):
        u = ((-1)**m * fac(s)*poch(A-j)*poch(B-j)*poch(m+j)
             / (fac(j)*fac(E-j)))
        if j <= D:
            u /= fac(D-j)
            h = (O[abs(A-j)]+O[abs(B-j)]-O[m+j]-O[j]
                 + 2*H[j]-H[D-j]-H[E-j])
            x += 8*u
            y += 2*u*(P[j]*h-Z[j])
            residues += u*c(j)*h
        else:
            u *= (-1)**(j+D+1)*fac(j-D-1)
            y += 2*u*P[j]
            residues += u*c(j)
    assert not residues
    return x, y


def gamma(step):
    a, b, m, d, e = step
    s = d+e-a-b-m
    return (Q(fac(s)*fac(b), fac(e-a)*fac(d-m))*poch(m)*poch(s)
            / (poch(d-b)*poch(e-a)))


def real_interval(N):
    """G via a finite geometric sum with ratio (1-t^2)/2."""
    v, h, term = Q(0), Q(0), Q(1, 2)
    for j in range(N):
        h += Q(1, 2*j+1)
        v += h*term
        term *= Q(j+1, 2*j+3)
    return v, v+Q(1, 2**N)


def dyadic(bits):
    """Compute 2 eta modulo 2^bits independently by Horner."""
    modulus = 2**bits
    v = 0
    for k in reversed(range(bits)):
        w = pow(2*k+1, -1, modulus)
        v = w*(w+2*(k+1)*v) % modulus
    return v


def oddvaluation(x, p):
    def count(n):
        assert n
        j = 0
        while n % p == 0:
            j += 1
            n //= p
        return j

    return count(x.numerator) - count(x.denominator)


def spot(r, x, y):
    """Compare predicted costs with direct exact sums."""
    tested = tight = saved = 0
    cap = charts.LIMIT*r
    for p in range(max(charts.LIMIT, isqrt(cap))+1, cap+1):
        if r % p == 0 or any(p % k == 0 for k in range(2, isqrt(p)+1)):
            continue
        u = Q(r, p)
        cost, lead = charts.profile(u % 1, u >= 1)
        v, w = oddvaluation(x, p), oddvaluation(y, p)
        assert v >= -lead and min(v, w) >= -cost
        assert cost+v >= (p <= 27*r)+(p <= 29*r)
        tested += 1
        tight += int(min(v, w) == -cost)
        raw_cost = charts.single(charts.BASE, u.numerator, u.denominator, False)[0]
        saved += int(cost < raw_cost)
    return tested, tight, saved


def control(r):
    def dilate(t):
        return tuple(r*k for k in t)

    tables = data(39*r)
    origin = dilate(charts.BASE)
    x, y = raw(origin, tables)
    for t, path in charts.PATHS.items():
        left, right = raw(dilate(t), tables)
        factor = prod(gamma(dilate(q)) for q in path)
        assert (x, y) == (factor*left, factor*right)
    tested, tight, saved = spot(r, x, y)
    a, b, m, d, e = origin
    eta_exp = sum(k+valuation(fac(k)) for k in (a, b, d-m, e-m))
    rational = y/x
    X, Y = rational.denominator, rational.numerator
    assert valuation(X) == 1
    modulus = 2**(eta_exp+1)
    assert (X//2*dyadic(eta_exp+1)-Y) % modulus == modulus//2
    low, high = real_interval(112*r+40)
    low, high = X*low-Y, X*high-Y
    assert low*high > 0 and low*x > 0
    # Store an outward integral enclosure with at least ten significant digits.
    scale = 10**max(0, len(str(abs(low.numerator)//low.denominator))-11)
    left = (low//scale)*scale
    right = -((-high)//scale)*scale
    assert left <= low < high <= right and left*right > 0
    logsmall = log(abs(low.numerator))-log(low.denominator)
    loglarge = log(X)
    gain = eta_exp*log(2)
    print(f"r={r:2d} log X/r={loglarge/r:.6f} log abs(real)/r={logsmall/r:.6f}"
          f" dyadic gain/r={gain/r:.6f} nu={eta_exp}")
    print(f"  Six equalities, {tested} odd primes, {tight} tight pair costs,"
          f" {saved} improved by a change of representation")
    return dict(r=r, coefficients=[-Y, X], degree=1,
                height=max(X, abs(Y)), length=X+abs(Y),
                real_interval=[left, right], dyadic_valuation=eta_exp)


def main():
    charts.check()
    records = [control(r) for r in SIZES]
    encoded = json.dumps(records, indent=2)+"\n"
    assert Path(__file__).with_name("certificates.json").read_text() == encoded
    print("Exact controls agree with certificates.json")


if __name__ == "__main__":
    main()

"""Exact bounds for the five-component design. Python 3.10+."""

from fractions import Fraction as Q

import arithmetic
import surface


def check():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    n, b, q, g, h, r, k, ell = 126, 16, 0, 19, -4, 19, -13, 25
    A, B, L = b+q+2*g-r, b+q+r, b+q+n
    H, hp, hd = L+g+h, h+k, h-k
    assert (A, B, L, H, hp, hd) == (35, 35, 142, 157, -17, 9)
    assert 0 <= r <= g < n and 0 <= g+k < n-ell
    assert min(hd, hp+ell, 2*g-r+hp+q, g+h, n-g+r+h+q-1) >= 0
    assert 2*ell < H and (H-hp-A, H-hd-B) == (139, 113)
    plus, minus = 2*h+ell+3*q, 4*ell
    assert 3*H-2*b+A+B+2*L+plus+minus == 5*(H+q+ell) == 910
    assert Q(plus*minus, 5)-ell*(hd+2*q) == 115
    assert min(n-r, n-g-k) == 107
    assert 2*H+2*b+5*q+ell == 371 and H+2*b+4*q+ell == 214
    assert 2*L+A+hp+ell+2*q == 327
    dyadic = [a*a+(b-H)*a+c*c+(A-L)*c
              for a in range(n-k+1) for c in [n-k-a]]
    assert min(dyadic) == dyadic[78] == -7720
    degree = Q(107, n)
    decay, rho = Q('2.02603420'), Q('4.38687')
    cost = Q('2.01034591')
    assert arithmetic.check() < cost
    spread, actual = surface.check()
    assert spread < rho and actual > decay
    eta = decay-cost
    mu = degree*rho/eta
    assert eta == Q('0.01568829') and mu == Q(2607750500, 10981803)
    assert mu-1 == Q(2596768697, 10981803) < Q('236.462')
    print('Gap, degree per n and radius rate', eta, degree, rho)
    print('Uniform linear form threshold', mu-1)
    print('Irrationality exponent bound for each fixed rational slope', mu)


if __name__ == '__main__':
    check()

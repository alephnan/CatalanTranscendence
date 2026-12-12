"""Exact all-slope rate check with the integer trial, Python 3.10+."""
from fractions import Fraction as Q

import arithmetic
import raw
import surface


def check():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    n, b, q, g, h, r, k, ell = 63, 9, 2, 7, 2, 7, -4, 8
    A, B, L = b+q+2*g-r, b+q+r, b+q+n
    H, hp, hd = L+g+h, h+k, h-k
    assert (A, B, L, H, hp, hd) == (18, 18, 74, 83, -2, 6)
    assert 0 <= r <= g < n and 0 <= g+k < n-ell
    assert min(hd, hp+ell, 2*g-r+hp+q) >= 0 and 2*ell < H
    assert (H-hp-A, H-hd-B) == (67, 59)
    plus, minus = 2*h+ell+3*q, 4*ell
    assert 3*H-2*b+A+B+2*L+plus+minus == 5*(H+q+ell) == 465
    assert Q(plus*minus, 5)-ell*(hd+2*q) == Q(176, 5)
    assert min(n-r, n-g-k) == 56
    d = Q(56, n)
    decay, rho = Q('2.17577333'), Q('4.58022')
    cost = Q('2.16742762')
    assert raw.check() < Q('2.17323776') < decay
    assert arithmetic.check() < cost
    vertices, cells, ends, spread = surface.upper()
    assert vertices == 23793 and spread < rho
    scalar = Q(176, 5*n*n) * surface.integrals()[2]
    assert cells+ends+scalar < -decay
    plain = surface.upper(correction=False)
    assert (plain[0], plain[2], plain[3]) == (vertices, ends, spread)
    assert (plain[1]+ends+scalar < -Q('2.17360120')
            and Q('2.17360120')-Q('2.17323776') == Q('0.00036344'))
    print('Without the cell correction, decay above 2.17360120, gap above 0.00036344')
    print('Vertices, cells, flags', vertices, 64*sum(surface.ENDS), len(surface.FLAGS))
    print('Energy, ends, total (including scalar), times 1e8, rounded up',
          *(-((-v*10**8)//1) for v in (cells, ends, cells+ends+scalar)))
    print('Seam spread per n', spread)
    eta = decay-cost
    mu = d*rho/eta
    assert eta == Q('0.00834571') and mu == Q(1221392000, 2503713)
    assert mu < Q('487.833')
    print('Gap, degree per n and radius rate', eta, d, rho)
    print('Irrationality exponent bound for each fixed nonzero rational slope', mu)


if __name__ == '__main__':
    check()

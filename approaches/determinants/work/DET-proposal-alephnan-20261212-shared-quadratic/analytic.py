"""Independent bounds for (R1), kernel signs and residue multiplicity.

Standard Python 3.10+. Run without -O. No determinant or arithmetic imports.
"""
from fractions import Fraction as Q
from math import comb
from itertools import product


def logq(x):
    """Positive rational x>1. Sum twice atanh((x-1)/(x+1))."""
    t = (x-1)/(x+1)
    assert 0 < t < 1
    s = 2*sum(t**k/k for k in range(1, 161, 2))
    return s, s + 2*t**161/(161*(1-t*t))


def interval(rows):
    lower = sum(c*z[c < 0] for c, z in rows)
    upper = sum(c*z[c >= 0] for c, z in rows)
    assert lower <= upper
    return lower, upper


def energy(roots):
    """Pairs (sqrt(y)*sqrt(denominator), weight), as in (R8)."""
    denominator, points = roots
    assert sum(u*w for u, w in points) == 0
    terms = []
    for j, (x, a) in enumerate(points):
        for y, b in points[:j]:
            coeff = -a*b*Q(x*x-y*y, denominator)**2
            terms.append((coeff, logq(Q(x+y, abs(x-y)))))
    return interval(terms)


def box(z, digits=11):
    a, b = z
    lo = a*10**digits//1
    hi = -(-b*10**digits//1)
    assert hi-lo == 1
    return f"[{lo},{hi}]*10^-{digits}"


def rates():
    base = tuple(x/16 for x in logq(Q(2)))
    real = energy((96, [(7, Q(3, 2)), (11, -1), (1, Q(1, 2))]))
    coeff = energy((16, [(1, Q(3, 2)), (3, Q(-1, 2))]))
    d = interval([(1, base), (1, real)])
    u = interval([(-1, base), (-1, coeff)])
    diff = interval([(1, d), (-1, u)])
    assert d[0] > Q(140088, 10**5) and u[1] < Q(-17328, 10**5)
    assert diff[0] > Q(157417, 10**5)
    print("D", box(d))
    print("U", box(u))
    print("D-U", box(diff))


def periods():
    """Integer endpoints, in units 1/UNIT."""
    lo = hi = h0 = h1 = 0
    a = b = UNIT//2
    for k in range(BITS):
        h0 += UNIT//(2*k+1)
        h1 -= -UNIT//(2*k+1)
        lo += a*h0//UNIT
        hi -= -b*h1//UNIT
        a = a*(k+1)//(2*k+3)
        b = -(-b*(k+1)//(2*k+3))
    ell = sum((UNIT >> j)//j for j in range(1, BITS+1))
    return (lo, hi+BITS+2), (ell, ell+BITS+1)


BITS = 128
UNIT = 1 << BITS
G, LOG2 = periods()
LIMIT = 4097


def weights():
    """Enclose c_k, 1/c_k and eta_k of the residue check."""
    c = d = r = s = UNIT
    u = (UNIT-LOG2[1])//2
    v = -((LOG2[0]-UNIT)//2)
    data = []
    for k in range(LIMIT):
        data.append((2*k+1, c, d, r, s, u, v))
        j = k+1
        c = c*(2*j-1)//(2*j)
        d = -(-d*(2*j-1)//(2*j))
        r = r*(2*j)//(2*j-1)
        s = -(-s*(2*j)//(2*j-1))
        u += -UNIT//(4*j*(2*j+1))
        v -= UNIT//(4*j*(2*j+1))
    return data


def real_series(data, i, j):
    """Direct series (R2), with its 00 value subtracted."""
    lo, hi = (4*z for z in G)
    for a, _, _, r, s, _, _ in data:
        b = (a+2*i)*(a+2*j)
        num, den = 2*(a*a-b), a*a*b
        if den < 0:
            num, den = -num, -den
        x, y = r*num, s*num
        lo += min(x, y)//den
        hi -= -max(x, y)//den
    # Tail <= 20 M/(3 (K-1)^(3/2)), K-1 = 64^2.
    error = Q(20*max(abs(i), abs(j)), 3*64**3)
    return Q(lo, UNIT)-error, Q(hi, UNIT)+error


def contour_series(data, i, j):
    """Double-pole expansion (R4) at X=G."""
    lo = hi = 0
    for a, c, d, _, _, u, v in data:
        l, r = 2*i-a, 2*j-a
        b = l*r
        # a*c_k * (-4*b*eta_k - 2*(l+r))/b^2.
        x = -4*b*u-2*(l+r)*UNIT
        y = -4*b*v-2*(l+r)*UNIT
        values = [c*x, c*y, d*x, d*y]
        den = UNIT*b*b
        lo += a*min(values)//den
        hi -= -a*max(values)//den
    error = Q(9, 64**3)
    return Q(lo, UNIT)-error, Q(hi, UNIT)+error


def defining_values(indices):
    """Affine entries are pairs (constant, slope)."""
    T = {0: (Q(0), Q(0)), -1: (Q(1), Q(-2))}
    D = {0: (Q(0), Q(4))}
    for i in range(max(indices)):
        a = Q(2*i+2, 2*i+1)
        b = a/(2*i+1)
        x, y = T[i]
        u, v = D[i]
        T[i+1] = (a*x+b, a*y)
        D[i+1] = (a*u+(-2*x+2-4*a)/(2*i+1)**2, a*v)
    for i in range(-2, min(indices)-1, -1):
        x, y = T[i+1]
        a = Q(2*i+1, 2*i+2)
        T[i] = (a*x-Q(1, 2*i+1), a*y)
    return T, D


def ck(j):
    return Q(comb(2*j, j), 4**j)


def slope(i, j):
    if i == j:
        return 4/ck(i)
    x = i*ck(-i) if i < 0 else 0
    y = j*ck(-j) if j < 0 else 0
    return Q(4*(x-y), i-j)


def check(n, data):
    a = n//4
    I = list(range(-a, 3*a))
    J = list(range(-2*a, -a))+list(range(3*a))
    T, D = defining_values(I+J)
    for i, j in product(I, J):
        if i == j:
            x, y = D[i]
        else:
            x, y = ((s-t)/(j-i) for s, t in zip(T[j], T[i]))
        assert y == slope(i, j)
        lo, hi = interval([(x, (1, 1)), (y, tuple(Q(t, UNIT) for t in G))])
        for left, right in (real_series(data, i, j), contour_series(data, i, j)):
            assert left <= lo <= hi <= right
            assert right-left < Q(1, 2000)
    print(n, n*n, "entries checked at G and in the X coefficient")


if __name__ == "__main__":
    rates()
    w = weights()
    for index in (4, 8, 12):
        check(index, w)

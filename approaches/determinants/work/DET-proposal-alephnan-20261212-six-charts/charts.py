"""Exact inequalities for the six hypergeometric representations."""

from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

BASE = (24, 26, 7, 34, 36)
LIMIT = 78


def euler(t):
    """Transform after choosing the order of a,b and d,e."""
    a, b, m, d, e = t
    return a, d-m, d-b, d, d+e-b-m


def canonical(t):
    a, b, m, d, e = t
    assert 0 <= m <= min(a, b) <= max(a, b) <= min(d, e)
    assert d+e >= a+b+m
    return min(a, b), max(a, b), m, min(d, e), max(d, e)


def charts():
    """Map each tuple to a path of ordered Euler inputs."""
    paths = {BASE: ()}
    todo = [BASE]
    while todo:
        t = todo.pop(0)
        a, b, m, d, e = t
        for i, j in ((a, b), (b, a)):
            for k, l in ((d, e), (e, d)):
                step = i, j, m, k, l
                dest = canonical(euler(step))
                if dest not in paths:
                    paths[dest] = paths[t] + (step,)
                    todo.append(dest)
    assert len(paths) == 6 and max(t[4] for t in paths)*2 == LIMIT
    return paths


PATHS = charts()


def correction(t, num, den):
    """Valuation of the Euler prefactor for z=num/den."""
    a, b, m, d, e = t
    s = d+e-a-b-m

    def f(k):
        return k*num//den

    def o(k):
        return (2*k*num+den)//(2*den)

    return f(s)+f(b)+o(m)+o(s)-f(e-a)-f(d-m)-o(d-b)-o(e-a)


def single(t, num, den, tail):
    """Upper poles for (x,y) and x alone at z=num/den.

    The unit interval in u is scaled by 4 den, so every cut is even.
    For the tail z is the fractional part, both overlaps exceed 2.
    """
    a, b, m, d, e = t
    s = d+e-a-b-m
    y = 4*m*num
    D, E = 4*(d-m)*num, 4*(e-m)*num
    A, B = 4*(a-m)*num, 4*(b-m)*num
    half, unit = 2*den, 4*den
    cuts = sorted({0, unit, half, (A+half) % unit, (B+half) % unit,
                   D % unit, E % unit, (half-y) % unit})
    pair, lead = [], []
    for u, v in zip(cuts, cuts[1:]):
        w = (u+v)//2
        assert u < w < v
        if not tail and w > E:
            continue
        K, T = (D-w)//unit, (E-w)//unit
        L, R = (A-w+half)//unit, (B-w+half)//unit
        M = (y+w+half)//unit
        value = s*num//den + L+R+M-K-T
        if tail or K >= 0:
            lead.append(-value)
        if tail or T >= 1:
            extra = 2
        elif K < 0:
            extra = 1 + int(w > half)
        elif w < half:
            extra = int(any((K, T, M, L, R)))
        else:
            extra = 2 - int(M == 1 and K == T == L == R == 0)
        pair.append(extra-value)
    return max(pair), max(lead)


def profile(z, tail=False):
    num, den = z.numerator, z.denominator
    costs = []
    for t, path in PATHS.items():
        gamma = sum(correction(q, num, den) for q in path)
        pair, lead = single(t, num, den, tail)
        costs.append((pair-gamma, lead-gamma))
    return min(c[0] for c in costs), min(c[1] for c in costs)


def partition():
    cuts = sorted({Q(k, q) for q in range(1, LIMIT+1)
                   for k in range(q+1)})
    blocks = []
    for a, b in zip(cuts, cuts[1:]):
        z = (a+b)/2
        p, u = profile(z)
        q, v = profile(z, True)
        assert 0 <= p <= 3 and 0 <= q <= 3
        assert p-u >= int(z > Q(1, 29)) + int(z > Q(1, 27))
        assert q-v >= 2
        if b <= Q(1, 29):
            assert p == 0
        if blocks and blocks[-1][2:] == (p, q):
            blocks[-1] = blocks[-1][0], b, p, q
        else:
            blocks.append((a, b, p, q))
    return len(cuts)-1, blocks


def mass(blocks):
    """Upper bound by termwise upward rounding and a tail integral."""
    scale = 10**12
    total = 0
    for a, b, p, q in blocks:
        for k in range(0 if p else 1, 500):
            left = a.numerator + k*a.denominator
            right = b.numerator + k*b.denominator
            num = (p if k == 0 else q) * scale * (
                a.denominator*right - b.denominator*left)
            den = left*right
            total += (num+den-1)//den
    return Q(total, scale)+Q(3, 500)


@lru_cache(maxsize=None)
def unit_log(x):
    """Enclose log x on [1,2] by the atanh series."""
    assert 1 <= x <= 2
    y = (x-1)/(x+1)
    value = sum((2*y**(2*j+1)/(2*j+1) for j in range(16)), Q(0))
    return value, value + 2*y**33/(33*(1-y*y))


def logs(x):
    x = Q(x)
    assert x >= 1
    k = 0
    while x > 2:
        x /= 2
        k += 1
    return tuple(u+k*v for u, v in zip(unit_log(x), unit_log(Q(2))))


def ell(x, sign):
    """Upper bound on sign*x*log(x) when x>=1."""
    return sign*x*logs(x)[int(sign == 1)]


def positive_root(q, c):
    """13 x^2 - q x - c=0. Bracket its positive root."""
    scale = 10**9
    v = isqrt((q*q+52*c)*scale**2)
    return Q(q*scale+v, 26*scale), Q(q*scale+v+1, 26*scale)


def real_bounds():
    a, b, m, d, e = BASE
    A, B, D, E = a-m, b-m, d-m, e-m
    s = d+e-a-b-m
    assert s == 13
    u, U = positive_root(a*b+(a+b)*m-d*e, a*b*m)
    v, V = positive_root(D*E-m*(D+E)-A*B, D*E*m)
    assert 11 < u < U < 12 and 23 < v < V < 24
    f = (ell(s, 1) + ell(a+U, 1) + ell(b+U, 1) + ell(m+U, 1)
         + ell(u, -1) + ell(d+u, -1) + ell(e+u, -1))
    g = (ell(s, 1) + ell(m+V, 1) + ell(v-A, -1) + ell(v-B, -1)
         + ell(v, -1) + ell(D-V, -1) + ell(E-V, -1))
    assert f < Q("-35.2213") and g < Q("30.7143")
    return f, g


def check():
    count, blocks = partition()
    c = mass(blocks)
    f, g = real_bounds()
    lo, hi = logs(2)
    sigma, lam, gain = Q("141.322"), Q("75.386"), Q("146.947")
    assert c < Q("50.99521")
    assert g+c+86*hi < sigma
    assert f+c+86*hi < lam
    assert 212*lo > gain
    print("Euler tuples", list(PATHS))
    print("Prime cells", count, "merged blocks", len(blocks))
    print("Odd mass <=", c, "< 50.99521")
    print("Real raw f < -35.2213 and g < 30.7143")
    print("Primitive sigma <= 141.322 lambda <= 75.386 gain >= 146.947")
    for T, delta, beta, gcd in [
        (".01398", ".075", "2.055", "0"),
        (".01361", ".10", "2", ".027"),
        (".00785", ".46", "1.155", ".4396"),
    ]:
        t = Q(T)
        margin = min(Q(beta), gain*t)+Q(gcd)-max(
            sigma*t+Q(delta), 1+lam*t)
        assert margin > 0
        print("T", T, "delta", delta, "beta", beta, "gcd", gcd,
              "margin", margin)
    assert Q(".00785")*56 == Q(".4396")
    assert Q(".00785")*27 < Q(".212")
    assert Q(".00785")*29 < Q(".228")


if __name__ == "__main__":
    check()

"""Exact prime charge for degree r+1, r = 6N. See odd.md."""

from collections import Counter
from fractions import Fraction as Q
from math import ceil

WIDTH = 6
BASE = (19, 22, 7, 31, 34)
TAIL = 36
UNIT = 10**14


def orientations(par):
    a, b, m, d, e = par
    return (par, (b, a, m, d, e), (a, b, m, e, d), (b, a, m, e, d))


def transform(oriented, r):
    a, b, m, d, e = oriented
    s = d+e-a-b-m
    assert s >= 2*r and 0 <= m <= min(a, b)
    assert min(d-b, e-a) >= r and d-b-r <= a
    B, M, E = d-m-r, d-b-r, d+e-b-m-r
    assert M <= min(a, B, d, E)
    return (min(a, B), max(a, B), M, min(d, E), max(d, E))


def paths(base=BASE, r=WIDTH):
    # Four one-step images and one two-step image.
    out = [(base, [])]
    for row in orientations(base):
        out.append((transform(row, r), [row]))
    second, previous = out[1]
    out.append((transform(second, r), previous+[second]))
    return out


def floor_integral(z, unit):
    """unit times the integral of floor(t) from 0 to z/unit."""
    k = z//unit
    return k*z-k*(k+1)*unit//2


def levels(params, x, unit, left_plus_right):
    """Marginal pole counts at a cell midpoint in the u coordinate."""
    a, b, m, d, e = params
    v = left_plus_right
    K = (2*(d-m)*x-v)//(2*unit)
    T = (2*(e-m)*x-v)//(2*unit)
    if T < 0:
        return
    L = (2*(a-m)*x+unit-v)//(2*unit)
    R = (2*(b-m)*x+unit-v)//(2*unit)
    M = (2*m*x+unit+v)//(2*unit)
    W = ((d+e-a-b-m)*x)//unit + L+R+M-K-T
    sigma = 1+int(T > 0 or v > unit)-W
    reduce_first = (T == K == L == R == 0 and M == int(v > unit))
    for j in range(max(0, K+1)+T+1):
        yield sigma-2*j+(2*j-1 if reduce_first and j < 2 else 0)


def collect(profile, needed):
    result = 0
    for cost, count in sorted(profile.items(), reverse=True):
        used = min(needed, count)
        result += used*cost
        needed -= used
        if not needed:
            return result
    raise AssertionError("insufficient rank capacity")


def charge(par, x, unit):
    """unit times the continuous chart charge Z at z=x/unit."""
    a, b, m, d, e = par
    cuts = {0, unit//2, unit, ((d-m)*x) % unit, ((e-m)*x) % unit,
            ((a-m)*x+unit//2) % unit, ((b-m)*x+unit//2) % unit,
            (unit//2-m*x) % unit}
    cuts = sorted(cuts)
    profile = Counter()
    for left, right in zip(cuts, cuts[1:]):
        for cost in levels(par, x, unit, left+right):
            profile[cost] += right-left
    rho = WIDTH*x
    return collect(profile, rho)+2*floor_integral(rho, unit)


def multiplier(par, x, unit):
    """unit times the integrated valuation of one Euler multiplier."""
    a, b, m, d, e = par
    s = d+e-a-b-m

    def block(y, shift=0):
        start = y*x+shift
        return (floor_integral(start+WIDTH*x, unit)
                - floor_integral(start, unit))

    def half(y):
        return block(y, unit//2)

    return (WIDTH*x*((s*x)//unit-((e-a+WIDTH)*x)//unit)
            + block(b)-block(d-m-WIDTH)
            + half(m)+half(s-2*WIDTH)-half(d-b-WIDTH)-half(e-a-WIDTH))


def partition(charts):
    # Include every possible change in order of u cuts and every
    # non-affine point of a floor integral or scalar floor.
    den = {WIDTH}
    for (a, b, m, d, e), path in charts:
        bars = (0, a-m, b-m, d-m, e-m, -m)
        den.add(d+e-a-b-m)
        den.update(2*abs(i-j) for i in bars for j in bars if i != j)
        for A, B, M, D, E in path:
            S = D+E-A-B-M
            den.update([S, E-A+WIDTH, B, B+WIDTH, D-M-WIDTH, D-M])
            for k in [M, S-2*WIDTH, D-B-WIDTH, E-A-WIDTH]:
                den.update([2*k, 2*(k+WIDTH)])
    cuts = {Q(TAIL, WIDTH)}
    for k in den:
        assert 0 <= k <= 68
        if k:
            cuts.update(Q(j, k) for j in range(1, ceil(Q(TAIL*k, WIDTH))))
    cuts = sorted(cuts)
    assert cuts[0] == Q(1, 68)
    return cuts


def check():
    charts = paths()
    cuts = partition(charts)
    total = first = changed = 0
    for l, r in zip(cuts, cuts[1:]):
        mid = 2*l*r/(l+r)
        x, unit = 2*mid.numerator, 2*mid.denominator
        charges = [charge(t, x, unit) -
                   sum(multiplier(g, x, unit) for g in path)
                   for t, path in charts]
        weight = UNIT * (1/l**2-1/r**2)/(2*unit*WIDTH**2)
        total += ceil(min(charges)*weight)
        first += ceil(charges[0]*weight)
        changed += min(charges) < charges[0]
    assert (17*TAIL) % WIDTH == 0
    tail = Q(1, TAIL)+Q(29, 32*TAIL**2)
    bound = Q(total, UNIT)+tail
    assert bound <= Q(6054, 1000)
    print(f"Odd certificate: {len(cuts)-1} cells, {changed} improved by Euler")
    print(f"  rounded charges times {UNIT}: base {first}, minimum {total}")
    print(f"  tail <= {tail}, total <= 6.054")
    return Q(6054, 1000)


if __name__ == "__main__":
    check()

"""Rational envelope in arithmetic.md, with finite residue-count controls."""

import argparse
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import ceil


def pieces(z):
    """Return each quadruple of ceilings with its width in [0,z)."""
    marks = (18, 83, 9, 74)
    bounds = sorted({0, z, *(a % z for a in marks)})
    return [(tuple(ceil((a-u)/z) for a in marks), v-u)
            for u, v in pairwise(bounds)]


def contains(big, small):
    i, j, b, last = big
    low, high, first, end = small
    return i <= low and j >= high and b >= first and last <= end


def dimension(slot):
    i, j, b, last = slot
    return 2*(j-i)+3-2*(last-b)


def coordinates(parts, orders):
    """Formula (A4) before the extra equation at t^A."""
    costs = sorted(orders, reverse=True)
    return [sum(max(0, dimension(s)-f)*w for s, w in parts)-sum(costs[f:])
            for f in range(6)]


def lines(parts, orders):
    """Formula (A5) before the extra equation at t^A."""
    values = []
    for f in (2, 3, 4):
        charge = max(orders[:f])+sum(orders[f:])
        for chosen, _ in parts:
            if dimension(chosen) > 0:
                free = sum(max(0, dimension(s)-f+1, int(contains(s, chosen)))*w
                           for s, w in parts)
                values.append(free-charge)
    return values


def pairs(z):
    """First and second savings from the pair and central counts."""
    if z <= Q(67, 2):
        a = 0
    elif z <= 37:
        a = 2*z-67
    elif z <= Q(83, 2):
        a = 7
    elif z <= 56:
        a = 2*z-76
    elif z <= 65:
        a = z-20
    elif z <= 74:
        a = 2*z-85
    else:
        a = 63
    return a, max(0, min(2*z-85, z-20))


def scores(z):
    parts = pieces(z)
    if z < 16:
        # At reduced pole order use the raw equations, enforcing both
        # positive-endpoint evaluations locally. See raw.md with k'=2.
        free = sum(max(0, dimension(slot)-4)*width for slot, width in parts)
        return [Q(0), free - max(0, 6-z/2)]
    orders = (z-2, z-2, z/2+6, 6, z/2-8)
    a, c = pairs(z)
    return [c+v for v in [a]+coordinates(parts, orders)+lines(parts, orders)]


def cuts():
    endpoints = {Q(j) for j in (10, 12, 16, 28, 37, 56, 65, 74, 83)}
    endpoints.update(Q(j, 2) for j in (67, 83, 85))
    for a, b in combinations((0, 9, 18, 74, 83), 2):
        for k in range(1, (b-a)//10+1):
            endpoints.add(Q(b-a, k))
    return sorted(endpoints)


def envelope():
    """Find the maximum on each interval by splitting at line crossings."""
    hull = []
    for left, right in pairwise(cuts()):
        x = scores((2*left+right)/3)
        y = scores((left+2*right)/3)
        assert len(x) == len(y)
        # A line is stored by its two limiting values at the endpoints.
        candidates = sorted({(2*v-w, 2*w-v) for v, w in zip(x, y)})
        assert {Q(a+b, 2) for a, b in candidates} == set(scores((left+right)/2))
        split = {Q(0), Q(1)}
        for (a, b), (c, d) in combinations(candidates, 2):
            if (a-c)*(b-d) < 0:
                split.add(Q(c-a, c-a+b-d))
        for t0, t1 in pairwise(sorted(split)):
            t = (t0+t1)/2
            a, b = max(candidates, key=lambda line: (1-t)*line[0]+t*line[1])
            slope = (b-a)/(right-left)
            offset = a-left*slope
            lo, hi = (left+(right-left)*f for f in (t0, t1))
            assert all(0 <= u*slope+offset <= 126 for u in (lo, hi))
            if hull and hull[-1][2:] == (slope, offset):
                lo = hull.pop()[0]
            hull.append((lo, hi, slope, offset))
    return hull


def finite_profile(N, p):
    """Exact (a,c,A4,A5) in powers of p at a prime in the active range."""
    assert N > 0 and 16*N < p <= 83*N and p % 2 == 1
    slots = Counter(tuple((m*N-u+p-1)//p for m in (18, 83, 9, 74))
                    for u in range(p))
    parts = list(slots.items())
    orders = (p-2*N, p-2*N, (p-1)//2+6*N, 6*N, (p-1)//2-8*N)
    coord = max(coordinates(parts, orders))-1
    common = max(lines(parts, orders))-1

    n, b, q, A, L, H = (k*N for k in (63, 9, 2, 18, 74, 83))
    if 2*p <= H:
        paired = len(range(max(b, H-2*p), min(p, L-p, A)))
        a, c = max(0, paired-q), 0
    else:
        low = set(range(b, H-p))
        high = set(range(L-p))
        paired = len((low & high) & set(range(A)))
        central = len(range(max(b, H-p), min(p, L)))
        missing = len(set(range(H-p))-low-high)
        a = n-len(low)-len(high)+paired
        c = max(0, central-missing-q)

    z = Q(p, N)
    assert dict(parts) == {s: w*N for s, w in pieces(z)}
    assert (a, c) == tuple(v*N for v in pairs(z))
    actual = max(a, coord, common)+c
    assert abs(actual-N*max(scores(z))) <= 2
    return a, c, coord, common


def check(show_pieces=False):
    hull = envelope()
    assert len(hull) == 32 and hull[0][0] == 10 and hull[-1][1] == 83
    assert all(a[1] == b[0] for a, b in pairwise(hull))
    area = sum((hi-lo)*((hi+lo)*s/2+d) for lo, hi, s, d in hull)
    assert area == Q(153133067, 45760)
    assert sum((hi-lo)*((hi+lo)*s/2+d) for lo, hi, s, d in hull
               if hi <= 16) == Q(233447, 15015)
    odd = 2*63*83-area
    assert odd == Q(325425013, 45760)
    if show_pieces:
        print("left right slope offset")
        for row in hull:
            print(*row)

    # theta = log(2) = 2 atanh(1/3). Bound the remainder geometrically.
    theta = sum(Q(2, j*3**j) for j in range(1, 24, 2))+Q(9, 100*3**25)
    upper = (odd+2151*theta)/3969
    assert upper < Q(216742762, 10**8)
    print("Affine pieces", len(hull), "saved area", area)
    print("Odd charge", odd, "dyadic charge 2151 log(2) per N^2")
    print("Total clearing below 2.16742762 per n^2")

    for N in (1, 2, 4):
        for p in range(16*N+1, 83*N+1, 2):
            if p*p > 4*83*N and all(p % k for k in range(3, p, 2) if k*k <= p):
                a, c, coord, common = finite_profile(N, p)
                if show_pieces and common > max(a, coord):
                    print("Line improvement", N, p, a, c, coord, common)
    return upper


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pieces", action="store_true", help="print affine and finite details")
    check(parser.parse_args().pieces)

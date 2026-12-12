"""Exact integration of the three unfiltered bounds in raw.md."""

from fractions import Fraction as Q
from itertools import combinations, pairwise


def arcs(z):
    """Width of the part in just the first of two arcs of length nine."""
    return min(9, z-9, *(abs(65-i*z) for i in range(8)))


def scores(z):
    """All four alternatives for (nu + c)/N, ignoring bounded errors."""
    m = arcs(z)
    if 2*z <= 83:
        first = max(0, min(z, 74-z, 18)-max(9, 83-2*z)-2)
        second = 0
    else:
        J, K = 83-z, 74-z
        T = max(0, min(18, K)-9)
        R = max(0, K)+max(0, J-9)-T
        E = max(0, min(9, J)-max(0, K))
        first = 63-R
        second = max(0, 63-R-T-E)

    minus, extra = max(0, z/2-8), max(0, 6-z/2)
    raw = (z+m-z/2-12-minus, 2*m-6-extra-minus, m-extra-minus)
    return tuple(second+v for v in (first, *raw))


def partition():
    """Make each alternative affine, before taking their maximum."""
    points = {Q(x) for x in (10, 12, 16, 37, 56, 65, 74, 83)}
    points.update(Q(x, 2) for x in (67, 83, 85))
    # All crossings among 9, z-9 and both signs of every 65-i*z.
    forms = [(0, 9), (1, -9)]
    for i in range(8):
        forms.extend([(i, -65), (-i, 65)])
    for (a, b), (c, d) in combinations(forms, 2):
        if a != c:
            x = Q(d-b, a-c)
            if 10 < x < 83:
                points.add(x)
    return sorted(points)


def integral():
    total = Q(0)
    pieces = []
    for a, b in pairwise(partition()):
        values = zip(scores(a), scores(b))
        lines = {((v-u)/(b-a), (b*u-a*v)/(b-a)) for u, v in values}
        assert {s*(a+b)/2+t for s, t in lines} == set(scores((a+b)/2))
        points = {a, b}
        for (s, t), (u, v) in combinations(lines, 2):
            if s != u:
                x = (v-t)/(s-u)
                if a < x < b:
                    points.add(x)
        for lo, hi in pairwise(sorted(points)):
            mid = (lo+hi)/2
            s, t = max(lines, key=lambda line: line[0]*mid+line[1])
            assert all(0 <= s*x+t <= 126 for x in (lo, hi))
            total += (hi-lo)*(s*mid+t)
            if pieces and pieces[-1][2:] == (s, t):
                lo = pieces.pop()[0]
            pieces.append((lo, hi, s, t))
    return total, pieces


def finite(N, p):
    """Count the raw coefficient and label slots by direct enumeration."""
    A, H, b, L = (x*N for x in (18, 83, 9, 74))
    diff = [len(range(A+(a-A) % p, H, p))-len(range(b+(a-b) % p, L, p))
            for a in range(p)]
    m = N*arcs(Q(p, N))
    assert diff.count(1) == diff.count(-1) == m
    counts = tuple(sum(max(0, 2*d+1-k) for d in diff) for k in range(3))
    assert counts == (p+m, 2*m, m)


def check():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    for N in (1, 2, 4):
        for p in range(10*N+1, 83*N+1, 2):
            finite(N, p)  # Includes composite odd moduli for the counts.
    area, pieces = integral()
    assert len(pieces) == 30 and area == Q(1197612833, 360360)
    # log 2 = 2 atanh(1/3), with a geometric bound on the omitted terms.
    log2_upper = sum(Q(2, i*3**i) for i in range(1, 24, 2))+Q(9, 100*3**25)
    upper = (2*63*83-area+2151*log2_upper)/3969
    assert upper < Q("2.17323776")
    print("Raw count, affine pieces and saved area", len(pieces), area)
    print("Raw clearing below 2.17323776 per n^2")
    return upper


if __name__ == "__main__":
    check()

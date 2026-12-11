"""Exact rational residue-class integrals for the signed shifts."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import ceil, floor


def nullspace(rows, n):
    """Right nullspace, including the case of zero rows."""
    a = [list(row) for row in rows]
    pivots = []
    for j in range(n):
        i = len(pivots)
        h = next((h for h in range(i, len(a)) if a[h][j]), None)
        if h is None:
            continue
        a[i], a[h] = a[h], a[i]
        a[i] = [v / a[i][j] for v in a[i]]
        for k, row in enumerate(a):
            if k != i and row[j]:
                a[k] = [u - row[j]*v for u, v in zip(row, a[i])]
        pivots.append(j)
    for j in range(n):
        if j not in pivots:
            v = [Q(0)] * n
            v[j] = Q(1)
            for i, k in enumerate(pivots):
                v[k] = -a[i][j]
            yield v


def projection(rows, values):
    """Dimension, minimum restricted dimension, optional maximizing lambda."""
    images = []
    for v in nullspace(rows, len(values)):
        assert all(sum(a*b for a, b in zip(row, v)) == 0 for row in rows)
        images.append((sum(v), sum(a*b for a, b in zip(v, values))))
    dim = len(images)
    nonzero = [(a, b) for a, b in images if a or b]
    if not nonzero:
        return dim, dim, None
    x, y = nonzero[0]
    if any(a*y != b*x for a, b in nonzero):
        return dim, dim-1, None
    return dim, dim-1, y/x if x else "infinity"


def signed_sum(t, n, power):
    """Sum (t+k)^(-power) over oriented 0 <= k < n."""
    sign = 1 if n >= 0 else -1
    return sign * sum(((t+k)**(-power) for k in range(min(0, n), max(0, n))), Q(0))


def block_matrix(weights, theta, counts, common, size):
    """One class, with the possible lone noncommon node placed on the row side."""
    assert size in (common, common+1)
    triples = list(zip(weights, theta, counts, strict=True))
    v, e = [[sum(c*signed_sum(t, n+j, power) for c, t, n in triples)
             for j in range(size)] for power in (1, 2)]
    matrix = [[-e[j] if j == k else (v[j]-v[k])/(j-k)
               for k in range(common)] for j in range(size)]
    return matrix, v


@lru_cache(None)
def block(weights, theta, counts, common, size):
    matrix, v = block_matrix(weights, theta, counts, common, size)
    right = projection(matrix, v[:common])
    left = projection(list(zip(*matrix)), v)
    return right, left


def breaks(cuts, lo, hi):
    """All changes of order of affine cuts modulo x in [lo,hi]."""
    pts = {lo, hi}
    for (s, t), (u, v) in combinations(cuts, 2):
        if t == v:
            continue
        # (s-u) + (t-v)/x is an integer at a change.
        ends = [s-u+(t-v)/x for x in (lo, hi)]
        for k in range(ceil(min(ends)), floor(max(ends))+1):
            x = (t-v)/(k-s+u)
            assert lo <= x <= hi
            pts.add(x)
    return sorted(pts)


def partition(cuts, x, coarse):
    """Block data and affine lengths of intervals of first representatives."""
    theta = tuple(t for t, _ in cuts[3:])
    b = cuts[2][1]
    parts = {(s-floor(s+t/x), t) for s, t in cuts} | {(Q(1), Q(0))}
    parts = sorted(parts, key=lambda pair: pair[0]*x+pair[1])
    for (s, t), (u, v) in zip(parts, parts[1:]):
        y = ((s+u)*x + t+v)/2
        assert 0 < y < x and s*x+t < u*x+v
        size = ceil((b-y)/x)
        if not size:
            continue
        common = ceil((1-y)/x)
        counts = () if coarse else tuple(ceil((y-z)/x-w) for w, z in cuts[3:])
        yield (theta, counts, common, size), (u-s, v-t)


def affine_savings(parts, weights, coarse=False):
    """Each pair (m,c) means a saving mx+c in this cell."""
    basic = [Q(0), Q(0)]
    generic = [Q(0), Q(0)]
    special = {}
    odd = set()
    for key, length in parts:
        if coarse:
            # An odd number of alternating extra nodes forces a kernel.
            # One projective slope saves that vector on this entire interval.
            if (key[3]-key[2]) % 2:
                odd.add(length)
                for j, width in enumerate(length):
                    basic[j] += width/2
            continue
        for dim, fixed, tag in block(weights, *key):
            for j, width in enumerate(length):
                basic[j] += dim*width/2
                generic[j] += fixed*width
                if tag is not None:
                    special.setdefault(tag, [Q(0), Q(0)])[j] += width
    if coarse:
        return {tuple(basic)} | odd
    return {tuple(basic), tuple(generic)} | {
        (generic[0]+m, generic[1]+c) for m, c in special.values()
    }


def upper_integral(lines, l, r, cap):
    """Integral of the maximum of affine savings, with every crossing split."""
    points = {l, r}
    for (s, t), (u, v) in combinations(lines, 2):
        if s != u:
            x = (v-t)/(s-u)
            if l < x < r:
                points.add(x)
    grid = sorted(points)
    assert all(0 <= max(s*x+t for s, t in lines) <= cap for x in grid)
    return sum((b-a)*max(s*(a+b)/2+t for s, t in lines)
               for a, b in zip(grid, grid[1:]))


def denominator(case):
    d, g, h, alpha = case.parameters
    b = 1+2*alpha
    lo, mid, hi = 2*alpha/17, 2*alpha, Q(5)
    assert max(4*d, 4*(b-d), 2*(b+g), b+h) < hi
    cap = 2*(1+alpha)
    savings, large = [], []
    for i in (1, 3):
        cuts = [(Q(0), t) for t in (Q(0), Q(1), b)]
        poles = [(Q(i, 4), d), (Q(1, 2), -g), (Q(1), -h)]
        active = [(c, pole) for c, pole in zip(case.weights, poles) if c]
        weights = tuple(c for c, _ in active)
        cuts.extend(pole for _, pole in active)
        grid = sorted(set(breaks(cuts, lo, hi)) | {mid})
        area = Q(0)
        for l, r in zip(grid, grid[1:]):
            parts = list(partition(cuts, (l+r)/2, r <= mid))
            lines = affine_savings(parts, weights, r <= mid)
            value = upper_integral(lines, l, r, cap)
            if l >= mid:
                large.append((l, r, parts, value))
            area += value
        savings.append((i, len(grid)-1, area))
    return cap*hi - sum(area for _, _, area in savings)/2, savings, large

"""Finite quotient-cell ranks in the vertical index proof."""

from fractions import Fraction
from itertools import combinations

F = Fraction


def local_directions(M, x):
    minimum = (M+x)/3
    maximum = (M+x)/2
    possible = set()
    certified = set()
    half = F(1, 2)
    for D in range(M+1):
        lower = max(F(0), minimum-D)
        upper = min(F(1), maximum-D)
        if lower >= upper:
            continue
        breaks = {lower, upper}
        breaks.update(t for t in (x, x-half, half, x+half) if lower < t < upper)
        ends = sorted(breaks)
        for left, right in zip(ends, ends[1:]):
            j = (left+right)/2
            guaranteed = True
            if j < x:
                A, i = M-D, x-j
                if max(i, j) > half:
                    vectors = [(M, A, D, 1)]
                else:
                    vectors = [(M, A, D, 0)]
                    if x > half:
                        vectors.append((M, A, D, 1))
            else:
                A, i = M-D-1, 1+x-j
                if x > half:
                    vectors = [(M, A, D, 1)]
                    # A part congruent to -1 isolates one nonzero low digit.
                    guaranteed = left == x or right == 1
                else:
                    vectors = [(M-1, A, D, 1)]
                    if min(i, j) < half:
                        vectors.append((M, A+int(i > half), D+int(j > half), 0))
            possible.update(vectors)
            if guaranteed:
                certified.update(vectors)
    return certified, possible


def third_rank(directions, high, det):
    return any(det([high(*entry) for entry in entries])
               for entries in combinations(sorted(directions), 3))


def check_cells(high, det):
    deficient = []
    for M in range(1, 30):
        for quartile in range(4):
            x = F(2*quartile+1, 8)
            inner, outer = local_directions(M, x)
            lower_rank3 = third_rank(inner, high, det)
            upper_rank3 = third_rank(outer, high, det)
            assert lower_rank3 == upper_rank3
            if not upper_rank3:
                deficient.append((M, quartile))
    expected = [(M, q) for M in range(1, 30) for q in range(4)
                if M == 1 or (M in (2, 3, 4, 6) and q <= 1)]
    assert deficient == expected
    exponent = F(3, 2) + sum(F(1, M)-F(2, 2*M+1) for M in (2, 3, 4, 6))
    return deficient, exponent

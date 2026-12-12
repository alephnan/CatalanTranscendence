"""Exact midpoint lower sums in arithmetic.md, in N^2 units before division by 1600."""

from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import ceil


def pole(z):
    """First and second savings and the number of paired residues."""
    if 2 * z <= 55:
        pairs = max(0, min(z, 46 - z, 12) - max(6, 55 - 2 * z))
        return pairs, 0, pairs
    J, K = 55 - z, 46 - z
    pairs = max(0, min(K, 12) - 6)
    missing = max(0, min(6, J) - max(0, K))
    others = max(K, 0) + max(J - 6, 0) - pairs
    return 40 - others, 40 - others - pairs - missing, pairs


def counts(z):
    """Try complete factors at the three prescribed endpoints."""
    cuts = sorted({Q(0), z, *(t % z for t in (6, 12, 46, 55))})
    orders = (4+z/2, z/2, Q(2))
    used = sum(a//z for a in orders)
    rem = sorted((a % z for a in orders), reverse=True)
    # j extra factors cover the j largest remainders.
    total = [-sum(rem[j:]) for j in range(4)]
    for left, right in pairwise(cuts):
        mid = (left + right) / 2
        b, A, L, H = (ceil((v - mid) / z) for v in (6, 12, 46, 55))
        available = 2*(H-A-L+b) + 1 - used
        for j in range(4):
            total[j] += (right - left)*max(0, available-j)
    return max(total)


def sums():
    cuts = {Q(1, 2), Q(55), Q(43, 2), Q(49, 2), Q(55, 2), Q(34), Q(40), Q(46), Q(49)}
    cuts.update((Q(86, 7), Q(16), Q(86, 5), Q(22), Q(28)))
    sizes = {2, 8} | {v - u for u, v in combinations((0, 6, 12, 46, 55), 2)}
    cuts.update(Q(u, k) for u in sizes for k in range(1, 2*u + 1))
    ordinary = plus = minus = Q(0)
    for left, right in pairwise(sorted(cuts)):
        z, width = (left + right) / 2, right - left
        first, second, pairs = pole(z)
        assert 0 <= first <= 40 and 0 <= second <= 40
        extra = max(0, counts(z) - first)
        ordinary += width * (first + second)
        plus += width * max(extra, pairs)
        minus += width * extra
    return len(cuts) - 1, ordinary, plus, minus


def bound():
    pieces, ordinary, plus, minus = sums()
    assert (pieces, ordinary) == (544, Q(2851, 2))
    assert plus-minus == 78
    odd = 4400 - ordinary - (plus + minus) / 2
    assert odd == Q(78584596102050151896833743751848358818232942474103105376001581,
                    27216862369913290636472702778267548603751391523454248140800)
    log2 = sum(Q(2, j * 3**j) for j in range(1, 25, 2)) + Q(9, 100 * 3**25)
    upper = (odd + Q(7089, 8) * log2) / 1600
    assert upper < Q(2188478, 10**6)
    return upper


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    print("Pieces, ordinary, plus, minus", *sums())
    print("Upper bound in n^2 units", bound(), "< 2.188478")


if __name__ == "__main__":
    run()

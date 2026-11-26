"""Exact full-band content bounds and the spare-weight congruence at finite totals."""

import argparse
import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from replay import ceil_div, closest_bounded_denominator, odd_lcm, primes, profile, real_boxes, v2


def lower_integral(l, u):
    points = {Q(k, 2) for k in range(2, 41)}
    for slope in (1-l, u):
        points.update(Q(k, 1)/slope for k in range(1, 21) if 1 < k/slope < 20)
    points = sorted(points)
    result = Q(0)
    for a, b in zip(points, points[1:]):
        x = (a+b)/2
        if x % 1 < Q(1, 2) and x//1 - ((1-l)*x)//1 - (u*x)//1 == 1:
            result += 1/a-1/b
    return result


def local_image(prime, pk, first, second):
    residual = [x % (pk*pk) for x in second]
    common = gcd(pk*pk, *residual)
    first_residues = [x % pk for x in first]
    if common == pk*pk:
        return gcd(pk, *first_residues)
    primitive = [x//common for x in residual]
    j = next(i for i, x in enumerate(primitive) if x % prime)
    image = gcd(pk, first_residues[j]*(pk*pk//common))
    for x, y in zip(first_residues, primitive):
        image = gcd(image, x*primitive[j]-first_residues[j]*y)
    return image


def least_denominator(m, first, second):
    """Compute the joint image at every prime, allowing arbitrary integer coefficients."""
    result = 1
    large = full = 0
    for prime in primes(2*m-1):
        if prime == 2:
            continue
        pk = prime
        while pk*prime < 2*m:
            pk *= prime
        image = local_image(prime, pk, first, second)
        factor = pk//image
        result *= factor
        if 3*prime > 2*m and pk == prime:
            assert factor == 1
        if prime*prime > 4*m+1 and 3*prime <= 2*m:
            large += 1
            full += int(factor == prime)
    return result, large, full


def spare_weight(m):
    L = odd_lcm(m)
    (lo, hi), _ = real_boxes(7*m+80)
    mid = (hi+lo)/2
    partial = [0]
    for k in range(m):
        partial.append(partial[-1]+(-1)**k*(L//(2*k+1)))
    first, second = [], []
    scale = 1 << (7*m+80)
    residual_grid = 0
    for b in range(ceil_div(m, 3), m//2+1):
        w, content, _, U, P = profile(m-b, b)
        W = sum(w)
        p1, rem = divmod(sum(t*y for t, y in zip(w, partial)), (W & -W)*content)
        assert rem == 0 and p1 > 0
        first.append(p1)
        second.append(P.numerator)
        error = max(abs(p1-Q(bound)*U*L) for bound in (lo, hi))/L
        grid = error*scale
        residual_grid += ceil_div(grid.numerator, grid.denominator)
    D, eligible, full = least_denominator(m, first, second)
    nu = min(map(v2, first))
    assert nu >= 0 and L % D == 0
    two_nu = 1 << nu
    slope = mid*D/two_nu
    error = Q(residual_grid << (m//8), scale)
    def excludes(bits):
        bound = 1 << bits
        floor, _ = closest_bounded_denominator(slope, bound)
        return two_nu*floor > D*(error+bound*(hi-lo)/2)
    left, right = -1, 10*m+100
    assert not excludes(right)
    while right-left > 1:
        middle = (left+right)//2
        if excludes(middle):
            left = middle
        else:
            right = middle
    cap = ceil_div(8*m, 7)
    return {"m":m, "profiles":len(first), "least_ordinary_weight_denominator":D,
            "denominator_bits":D.bit_length(), "common_ordinary_weight_valuation":nu,
            "large_primes_below_two_thirds":eligible, "retained_large_primes":full,
            "tested_cap_bits_in_u":cap, "tested_cap_excluded":left>=cap,
            "largest_excluded_power_in_u":left}


def certificate():
    edges = [Q(1,3), Q(2,5), Q(9,20), Q(19,40), Q(49,100)]
    bounds = [47063, 46231, 46867, 44979]
    cells = []
    for l, u, bound in zip(edges, edges[1:], bounds):
        value = lower_integral(l, u)
        assert value*100000 > bound
        cells.append([str(l), str(u), str(value)])
    # Independent brute force of the local image generator for two small columns.
    brute_checks = 0
    for first in ([2,7], [5,18], [9,45], [10,25]):
        for second in ([3,9], [15,27], [9,81], [20,75]):
            for prime, pk in ((3,3), (3,9), (5,5)):
                sq = pk*pk
                actual = gcd(pk, *(first[0]*z+first[1]*w for z in range(sq) for w in range(sq)
                                  if (second[0]*z+second[1]*w) % sq == 0))
                assert actual == local_image(prime, pk, first, second)
                brute_checks += 1
    rows = [spare_weight(m) for m in (*range(2, 257, 2), 384, 512, 1024)]
    return {"exact_content_lower_integrals":cells, "small_pivot_checks":brute_checks,
            "totals":len(rows), "excluded_real_caps":sum(r["tested_cap_excluded"] for r in rows),
            "all_even_2_to_256_plus_384_512_1024":rows}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = certificate()
    output = json.dumps(data, indent=2)+"\n"
    target = Path(__file__).with_name("full-band-certificate.json")
    if args.write:
        target.write_text(output, encoding="utf-8")
    elif target.read_text(encoding="utf-8") != output:
        raise SystemExit("full-band certificate mismatch")
    print(f"{data['totals']} total degrees, {data['excluded_real_caps']} real cap strips excluded.")
    print(data["all_even_2_to_256_plus_384_512_1024"][-1])

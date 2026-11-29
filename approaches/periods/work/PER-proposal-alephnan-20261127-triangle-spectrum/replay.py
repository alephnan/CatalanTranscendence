"""Replay the triangle spectrum certificate using exact integer and fraction arithmetic."""

import argparse
import json
import sys
from fractions import Fraction as Q
from itertools import permutations
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
WORK = HERE.parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure, polynomial_interval

PENCIL = run_path(str(WORK / "PER-proposal-alephnan-20261122-triangle-hankel" / "pencil.py"))
LOG = run_path(str(WORK / "PER-proposal-heavy-diagonal-crossed-pencil" / "replay.py"))["log_interval"]
SCALE = 1 << 44


def outward(low, high, scale=SCALE):
    return Q(floor(low * scale), scale), Q(ceil(high * scale), scale)


def sqrt_bounds(value):
    base = isqrt((value.numerator * SCALE**2) // value.denominator)
    lower = Q(base, SCALE)
    return lower, lower if lower * lower == value else Q(base + 1, SCALE)


def density_moment_check(g_bounds):
    """Enclose the first three integrals from the density with u=sqrt(t)."""
    cells = 512
    step = Q(1, 2 * cells)
    # The integrand is u^(2j) times atanh(v(u)) / sqrt(1-u^2).
    # atanh(v) decreases, and the remaining factor increases.
    nodes = []
    for i in range(1, cells + 1):
        u = i * step
        v_lo, v_hi = sqrt_bounds(1 - 2 * u * u / (1 - u))
        factor = (1 - u) / (2 * u * u)
        low = LOG((1 + v_lo)**2 * factor)[0] / 2
        high = LOG((1 + v_hi)**2 * factor)[1] / 2
        root_low, root_high = sqrt_bounds(1 - u * u)
        nodes.append((u, outward(low, high), (1 / root_high, 1 / root_low)))
    forms = [(Q(0), Q(1)), (Q(-5, 12), Q(1, 2)), (Q(-569, 1680), Q(3, 8))]
    rows = []
    for j, (constant, slope) in enumerate(forms):
        lower = Q(0)
        # On [0,step], atanh(v) <= log(2/u) and 1/sqrt(1-u^2) <= 2.
        upper = 2 * step**(2*j + 1) * (1 + LOG(2 / step)[1])
        for left, right in zip(nodes, nodes[1:]):
            low = left[0]**(2*j) * left[2][0] * right[1][0]
            high = right[0]**(2*j) * right[2][1] * left[1][1]
            lo, hi = outward(low, high)
            lower += step * lo
            upper += step * hi
        lower, upper = outward(lower, upper, 10**8)
        target_low, target_high = (constant + slope * g for g in g_bounds)
        assert lower < target_low <= target_high < upper
        assert upper - lower < (Q(1, 30), Q(1, 800), Q(1, 7000))[j]
        rows.append([int(lower * 10**8), int(upper * 10**8)])
    return {"cells": cells, "scale": "10^-8", "moments_0_to_2": rows}


def prime_strip_check():
    """Check the scaled entries and the determinant of the slope without the digit law."""
    last = 90
    differences = [PENCIL["moment_pairs"](last)]
    for _ in range(40):
        row = differences[-1]
        differences.append([(a - c, b - d) for (a, b), (c, d) in zip(row, row[1:])])
    primes = [p for p in range(12, 81) if all(p % q for q in range(2, isqrt(p) + 1))]
    counts = {"h>k": [0, 0], "k>h": [0, 0]}
    for n in range(1, 6):
        for h in range(41):
            for k in range(41):
                lower = max(max(h, k) + n, 2 * (min(h, k) + n))
                eligible = [p for p in primes if lower < p < h + k]
                if not eligible:
                    continue
                entries = differences[k][h:h + 2*n - 1]
                slopes = [b for _, b in entries]
                det_v = PENCIL["determinant"](PENCIL["hankel"](slopes, n))
                for p in eligible:
                    assert det_v.numerator % p and det_v.denominator % p
                    epsilon = 1 if p % 4 == 1 else -1
                    root = Q((1 if h > k else -1) * epsilon * 5, 6)
                    for a, b in entries:
                        value = p**2 * a + root * b
                        assert value.denominator % p and value.numerator % p == 0
                    counts["h>k" if h > k else "k>h"][epsilon == 1] += 1
    assert counts["h>k"] == counts["k>h"] and min(counts["h>k"]) > 0
    return {"range": "1<=n<=5, 0<=h,k<=40, 11<p<h+k", "order": ["chi=-1", "chi=+1"],
            "counts": counts, "total": sum(map(sum, counts.values()))}


def endpoint_check():
    rows = []
    for x in map(Q, ("1/4", "1/3", "2/5", "1/2", "3/5", "2/3", "1")):
        u = min(x, 1 - x)
        height_rate = 2 * (min(u, 1 - 2*u) + max(0, 5*u - 2)/Q(3)
                           + max(0, 2*x - Q(4, 3)))
        lo, hi = (x * t for t in LOG(4*x))
        if x < 1:
            lpart, hpart = LOG(4*(1-x)/3)
            lo += (1-x) * lpart
            hi += (1-x) * hpart
        lower, upper = outward(2*height_rate - hi, 2*height_rate - lo, 10**9)
        assert lower > Q(1, 2)
        rows.append([str(x), str(height_rate), int(lower*10**9), int(upper*10**9)])
    return {"columns": ["h/m", "B", "floor(10^9 margin)", "ceil(10^9 margin)"], "rows": rows}


def localization_check():
    """Test the bound E_f[t] < 4/R on the entire polynomial space."""
    count = restrictive = 0
    for n in range(1, 7):
        for h in range(9):
            for k in (*range(9), 16, 32, 64, 128, 256):
                # Beta moments normalized to mass 1. Positive leading minors
                # test the quadratic form (4/R - t) simultaneously for all f.
                moments = [Q(1)]
                for i in range(1, 2*n):
                    moments.append(moments[-1] * Q(2*h + 2*i - 1, 2*(h+k+i)))
                bound = Q(4*(h+n), h+n+k)
                values = [bound*left - right for left, right in zip(moments, moments[1:])]
                for size in range(1, n+1):
                    assert PENCIL["determinant"](PENCIL["hankel"](values, size)) > 0
                count += 1
                restrictive += bound < 1
    return {"cases": count, "bound_strictly_below_one": restrictive}


def permutation_det(rows):
    size = len(rows)
    total = Q(0)
    for order in permutations(range(size)):
        inversions = sum(order[i] > order[j] for i in range(size) for j in range(i+1, size))
        total += (-1)**inversions * prod(rows[i][j] for i, j in enumerate(order))
    return total


def eigen_extreme(entries, n, smallest):
    """Bracket an extreme eigenvalue of the constant matrix relative to V."""
    def below_extreme(q):
        sign = 1 if smallest else -1
        values = [sign*(a - q*b) for a, b in entries]
        positive = all(PENCIL["determinant"](PENCIL["hankel"](values, r)) > 0
                       for r in range(1, n+1))
        # For the maximum, a singular test point may serve as the lower endpoint.
        return positive if smallest else not positive

    lo, hi = Q(-1), Q(1)
    while not below_extreme(lo):
        lo *= 2
    while below_extreme(hi):
        hi *= 2
    for _ in range(144):
        mid = (lo + hi) / 2
        if below_extreme(mid):
            lo = mid
        else:
            hi = mid
    return lo, hi


def dyadic(bounds):
    """Two signed integer mantissas times a common power of two."""
    largest = max(map(abs, bounds))
    if not largest:
        return [0, 0, 0]
    exponent = largest.numerator.bit_length() - largest.denominator.bit_length() - 53
    unit = Q(2)**exponent
    return [floor(bounds[0]/unit), ceil(bounds[1]/unit), exponent]


def polynomial_record(n, h, k, g_bounds):
    entries = PENCIL["weighted_pairs"](n, h, k)
    coeffs = PENCIL["primitive_polynomial"](entries, n)
    A = coeffs[-1]
    assert len(coeffs) == n + 1 and A > 0 and gcd(*coeffs) == 1
    betas = [b for _, b in entries]
    for i in range(1, len(betas)):
        assert betas[i] == betas[i-1] * Q(2*h + 2*i - 1, 2*(h+k+i))
    det_v = permutation_det(PENCIL["hankel"](betas, n))
    for x in (Q(-3, 2), Q(1, 3), Q(7, 5)):
        matrix = PENCIL["hankel"]([a+b*x for a, b in entries], n)
        assert sum(c*x**j for j, c in enumerate(coeffs))*det_v == A * permutation_det(matrix)
    value = polynomial_interval(coeffs, g_bounds)
    assert value[0] > 0
    distances = []
    for smallest in (True, False):
        lower, upper = eigen_extreme(entries, n, smallest)
        bracket = (lower + g_bounds[0], upper + g_bounds[1])
        assert bracket[0] > 0
        distances.append(dyadic(bracket))

    # Directly check (9) on the complete primitive polynomial when the strip occurs.
    checked = []
    for p in range(13, h+k):
        if p <= max(max(h, k)+n, 2*(min(h, k)+n)) or any(p % q == 0 for q in range(2, isqrt(p)+1)):
            continue
        assert A % p**(2*n) == 0 and A % p**(2*n+1) != 0
        root = Q((1 if h > k else -1) * (1 if p % 4 == 1 else -1) * 5, 6)
        for y in range(n+1):
            scaled = sum(Q(c, A)*p**(2*(n-i))*y**i for i, c in enumerate(coeffs))
            diff = scaled - (y-root)**n
            assert diff.denominator % p and diff.numerator % p == 0
        checked.append(p)
    return {"n_h_k": [n, h, k], "degree": n, "ascending_primitive_coefficients": coeffs,
            "height": max(map(abs, coeffs)), "l1": sum(map(abs, coeffs)), "P_at_G": dyadic(value),
            "lambda_min": distances[0], "lambda_max": distances[1], "primitive_strip_primes": checked}


def certificate():
    bounds = outward(*enclosure(640), scale=1 << 576)
    examples = [(1, 0, 0), (2, 0, 128), (2, 5, 16), (2, 16, 5), (3, 4, 28),
                (3, 8, 24), (3, 12, 20), (3, 20, 12), (2, 30, 0), (1, 9, 10)]
    records = [polynomial_record(*case, bounds) for case in examples]
    # At R=65 the lower bound already puts every root below zero.
    low, _, power = records[1]["lambda_min"]
    assert low * Q(2)**power > bounds[1]
    assert records[0]["ascending_primitive_coefficients"] == [0, 1]
    # At (1,9,10), 10+1 < 13 < 19 but 2*(9+1) > 13.
    # Omitting the smaller-shift constraint would incorrectly predict valuation 2.
    assert records[-1]["ascending_primitive_coefficients"][-1] % 13 != 0
    return {"dyadic_format": "[lower integer, upper integer, common power of two]",
            "density_integrals": density_moment_check(bounds), "prime_strip": prime_strip_check(),
            "localization": localization_check(), "margin": endpoint_check(), "polynomials": records}


def main():
    if not __debug__:
        raise SystemExit("The certificate requires assertions. Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the regenerated certificate")
    args = parser.parse_args()
    data = certificate()
    encoded = json.dumps(data, indent=2) + "\n"
    if args.emit:
        sys.stdout.write(encoded)
        return
    if (HERE / "certificate.json").read_text(encoding="utf-8") != encoded:
        raise SystemExit("Frozen certificate differs from the exact replay.")
    print(f"Matched {len(data['polynomials'])} primitive pencils, 3 density moments, "
          f"{data['prime_strip']['total']} prime cases, {data['localization']['cases']} "
          "localization checks and 7 rate endpoints.")


if __name__ == "__main__":
    main()

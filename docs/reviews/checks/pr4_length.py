"""Cross-check the submitted bounded-length certificate using direct moments and grouped coefficients."""
import argparse
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import json
import sys


def independent_powers(scale, last):
    # Direct binomial moments for a fresh ENC-0001 enclosure, without the shared recurrence.
    n_terms = 192
    moments = [sum(Fraction((-1)**j * comb(n, j), (2*j + 1)**2)
                   for j in range(n + 1)) for n in range(n_terms + 1)]
    partial = sum(moment / 2**(n + 1) for n, moment in enumerate(moments[:-1]))
    lower = partial + moments[-1] / 2**(n_terms + 1)
    upper = partial + moments[-1] / 2**n_terms
    bits = 216
    left = (lower * 2**bits) // 1
    right = -((-upper * 2**bits) // 1)
    power_lo = [(scale * left**e) >> (bits*e) for e in range(last + 1)]
    power_hi = [-((-scale * right**e) >> (bits*e)) for e in range(last + 1)]
    return power_lo, power_hi


def absolute(lo, hi):
    return max(0, lo, -hi), max(hi, -lo)


def group_search(length, degree, threshold, lower, upper):
    # Assign a full nonzero coefficient once per exponent. The final unit is
    # found by binary searches on descending power endpoints, without pair sums.
    neg_lo, neg_hi = [-v for v in lower], [-v for v in upper]
    found = set()
    prefix = []

    def retain():
        orientation = 1 if prefix[-1][1] > 0 else -1
        found.add(tuple((e, a * orientation) for e, a in prefix))

    def visit(lo, hi, start, remaining):
        distance = max(0, lo, -hi)
        if remaining == 0:
            if distance <= threshold:
                retain()
            return
        if remaining == 1:
            for sign in (-1, 1):
                # Intersect [lower[e],upper[e]] with the magnitude allowed by the prefix.
                left, right = ((lo - threshold, hi + threshold) if sign < 0
                               else (-hi - threshold, -lo + threshold))
                first = bisect_left(neg_lo, -right, start, degree + 1)
                stop = bisect_right(neg_hi, -left, start, degree + 1)
                for e in range(first, stop):
                    prefix.append((e, sign))
                    retain()
                    prefix.pop()
            return
        for e in range(start, degree + 1):
            if distance > threshold + remaining * upper[e]:
                break
            for magnitude in range(1, remaining + 1):
                a, b = magnitude * lower[e], magnitude * upper[e]
                for c, u, v in ((magnitude, a, b), (-magnitude, -b, -a)):
                    prefix.append((e, c))
                    visit(lo + u, hi + v, e + 1, remaining - magnitude)
                    prefix.pop()

    for c in range(1, length + 1):
        prefix.append((0, c))
        visit(c * lower[0], c * upper[0], 1, length - c)
        prefix.pop()
    return found


def check_coarse_intervals(package):
    # For this differential test only, compare the submitted search's interval
    # candidates with a dense scan at deliberately low precision.
    sys.path.insert(0, str(package))
    from search import PowerBounds, near_zero

    cases = evaluated = 0
    intervals = ((Fraction(2, 5), Fraction(3, 5)), (Fraction(3, 7), Fraction(5, 7)),
                 (Fraction(8, 9), Fraction(9, 10)))
    degree = 4
    for interval in intervals:
        for scale in (11, 32, 101):
            powers = PowerBounds(interval, scale, degree)
            for length in range(1, 6):
                for threshold in (0, 1, scale // 3):
                    expected = set()
                    for tail in product(range(1-length, length), repeat=degree):
                        constant = length - sum(map(abs, tail))
                        if constant <= 0:
                            continue
                        coeff = (constant,) + tail
                        lo = sum(min(c*powers.low[e], c*powers.high[e]) for e, c in enumerate(coeff))
                        hi = sum(max(c*powers.low[e], c*powers.high[e]) for e, c in enumerate(coeff))
                        if lo <= threshold and hi >= -threshold:
                            units = tuple((e, 1 if c > 0 else -1)
                                          for e, c in enumerate(coeff) for _ in range(abs(c)))
                            expected.add(units)
                        evaluated += 1
                    found = near_zero(powers, length, degree, threshold).candidates
                    assert len(found) == len(expected)
                    assert {units for units, _ in found} == expected
                    cases += 1
    print(f"{cases} coarse-interval comparisons matched ({evaluated} polynomial evaluations).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path, help="certificate.json next to the reviewed PR 4 search.py")
    certificate = parser.parse_args().certificate.resolve()
    data = json.loads(certificate.read_text(encoding="utf-8"))
    max_group_length = 7
    assert [row["length"] for row in data["rows"]] == list(range(1, 10))
    assert data["next_relation"]["length"] == 10 and data["next_relation"]["degree_cap"] == 441
    scale = int(data["scale"])
    caps = [r.get("degree_cap_for_trial", 0) for r in data["rows"]]
    last = max(caps + [data["next_relation"]["degree_cap"]]) + 1
    low, high = independent_powers(scale, last)
    previous = scale
    for row in data["rows"]:
        length = row["length"]
        band = int(row.get("trial_tolerance_numerator", scale))
        cap = row.get("degree_cap_for_trial", 0)
        if length > 1:
            assert high[cap + 1] < previous - band <= low[cap]
        records = row.get("candidates", [row["winner"]])
        assert row["winner"] in records
        lower_min, upper_min = map(int, row["minimum_numerators"])
        expected = set()
        for candidate in records:
            coeff = tuple(map(tuple, candidate["coefficients"]))
            expected.add(coeff)
            lo = sum(min(a*low[e], a*high[e]) for e, a in coeff)
            hi = sum(max(a*low[e], a*high[e]) for e, a in coeff)
            old_lo, old_hi = map(int, candidate["value_numerators"])
            assert old_lo <= lo <= hi <= old_hi
            distance, upper = absolute(lo, hi)
            assert 0 < distance <= band
            if candidate == row["winner"]:
                assert upper <= band
                assert lower_min <= distance <= upper <= upper_min
            else:
                assert upper_min < distance
        assert len(expected) == len(records)
        if length <= max_group_length:
            assert group_search(length, cap, band, low, high) == expected
        print(f"L={length}, degree cap={cap}, recorded candidates={len(expected)}, grouped enumeration={length <= max_group_length}", flush=True)
        previous = int(row["minimum_numerators"][0])
    d = data["next_relation"]["degree_cap"]
    assert high[d+1] < previous <= low[d]
    print(f"Degree boundary checked on both sides: D={d}.", flush=True)
    check_coarse_intervals(certificate.parent)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that every assertion executes.")
    main()

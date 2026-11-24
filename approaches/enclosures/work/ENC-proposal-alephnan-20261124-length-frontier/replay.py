"""Reproduce the bounded-length search with certified power intervals."""
import argparse
from collections import Counter
import itertools
import json
from math import gcd
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure
import phase
import phase_jobs

SEARCH_SCALE = 1 << 112
CHECK_SCALE = 1 << 240
THRESHOLD_BITS = {3: 9, 4: 16, 5: 23, 6: 33, 7: 43, 8: 51, 9: 55, 10: 60, 11: 73, 12: 80, 13: 88}


def power_table():
    lo, hi = enclosure(300)
    base_lo = int(lo * CHECK_SCALE)
    base_hi = -((-hi * CHECK_SCALE) // 1)
    lower = upper = CHECK_SCALE
    intervals = []
    rounded = []
    for _ in range(1025):
        value = lower * SEARCH_SCALE // CHECK_SCALE
        if upper * SEARCH_SCALE > (value + 1) * CHECK_SCALE:
            raise ArithmeticError("power approximation wider than one unit")
        rounded.append(value)
        intervals.append((lower, upper))
        lower = lower * base_lo // CHECK_SCALE
        upper = -((-upper * base_hi) // CHECK_SCALE)
    return intervals, rounded


def signed_bounds(units, powers):
    lower = upper = 0
    for code in units:
        lo, hi = powers[abs(code) - 1]
        if code < 0:
            lo, hi = -hi, -lo
        lower += lo
        upper += hi
    return lower, upper


def magnitude(interval):
    lo, hi = interval
    return max(0, lo, -hi), max(-lo, hi)


def cap_for(powers, preceding_lower, tolerance):
    return next(e - 1 for e, (_, upper) in enumerate(powers)
                if upper < preceding_lower - tolerance)


def describe(units, interval):
    coeff = Counter()
    for code in units:
        coeff[abs(code)-1] += 1 if code > 0 else -1
    degree = max(coeff)
    sign = 1 if coeff[degree] > 0 else -1
    lo, hi = interval if sign == 1 else (-interval[1], -interval[0])
    return {
        "ascending_sparse": [[e, sign*a] for e, a in sorted(coeff.items())],
        "degree": degree, "height": max(map(abs, coeff.values())),
        "length": sum(map(abs, coeff.values())), "content": gcd(*coeff.values()),
        "signed_interval_numerators": [str(lo), str(hi)],
    }


def search(exe, length, cap, bound, rounded):
    bits = (2*bound).bit_length()
    data = f"{length} {cap} {bits} {bound}\n" + "\n".join(map(str, rounded[:cap+1]))
    run = subprocess.run([exe], input=data, capture_output=True, text=True, check=True)
    lines = run.stdout.splitlines()
    visits, probes, count = map(int, lines[-1].split()[1::2])
    units = [tuple(map(int, line.split()[1:])) for line in lines[:-1]]
    if len(set(units)) != len(units) or len(units) != count:
        raise ArithmeticError("duplicate or missing output")
    return units, {"prefixes_visited": visits, "pair_probes": probes, "candidates": count}


def control(exe):
    # Compare dense coefficients with signed-unit enumeration, including a root.
    scale, cap = 256, 4
    powers = [scale >> e for e in range(cap+1)]
    for length in (3, 4, 5):
        for bound in (0, 16):
            found, _ = search(exe, length, cap, bound, powers)
            expected = set()
            for tail in itertools.product(range(-length, length+1), repeat=cap):
                constant = length - sum(map(abs, tail))
                coeff = (constant, *tail)
                if constant <= 0 or abs(sum(a*b for a,b in zip(coeff,powers))) > bound:
                    continue
                expected.add(tuple((e+1)*(1 if a>0 else -1)
                                   for e,a in enumerate(coeff) for _ in range(abs(a))))
            if set(found) != expected:
                raise ArithmeticError("rational control disagrees with dense enumeration")


def calculate(exe, engine, through, threads, journal=None):
    powers, rounded = power_table()
    phase_powers = phase.rounded_powers() if engine == "phase" else None
    # For normalized length at most two the exact minimum is 1-G.
    previous_lower = CHECK_SCALE - powers[1][1]
    rows = []
    for length, bits in THRESHOLD_BITS.items():
        if length > through:
            break
        tolerance = CHECK_SCALE >> bits
        cap = cap_for(powers, previous_lower, tolerance)
        if cap < 0:
            raise ArithmeticError("threshold did not decrease")
        if engine == "phase" and journal is not None and length == through:
            units = phase_jobs.run(exe, length, cap, threads, (phase.SCALE >> bits)+length,
                                   phase_powers, journal)
        elif engine == "phase":
            units = phase.candidates(exe, phase_powers, length, cap, bits, threads)
        else:
            units, _ = search(exe, length, cap, (SEARCH_SCALE >> bits)+length, rounded)
        ranked = sorted((magnitude(signed_bounds(u,powers)), u, signed_bounds(u,powers))
                        for u in units)
        # The two searches use independent coarse rounding. Preserve only the
        # candidates whose fine enclosure intersects the requested interval.
        ranked = [entry for entry in ranked if entry[0][0] <= tolerance]
        (lower, upper), winner, signed = ranked[0]
        if not 0 < lower <= upper <= tolerance or any(v[0][0] <= upper for v in ranked[1:]):
            raise ArithmeticError("a minimum was not separated")
        row = {
            "length": length, "threshold_exponent": -bits, "core_degree": cap,
            "tail_check_upper": str(powers[cap+1][1]), "previous_lower": str(previous_lower),
            "minimum_interval_numerators": [str(lower), str(upper)],
            "winner": describe(winner, signed), "in_band_candidates": len(ranked),
        }
        if length >= 10:
            row["all_candidates"] = [describe(u,i) for _,u,i in ranked]
        rows.append(row)
        previous_lower = lower
        print(f"length {length}: core {cap}, winner degree {row['winner']['degree']}, "
              f"{len(ranked)} candidates", file=sys.stderr, flush=True)
    return {"interval_denominator": str(CHECK_SCALE), "rows": rows,
            "next_zero_degree_cap": cap_for(powers, previous_lower, 0)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true")
    parser.add_argument("--through", type=int, choices=THRESHOLD_BITS,
                        default=max(THRESHOLD_BITS))
    parser.add_argument("--engine", choices=("phase","direct"), default="phase")
    parser.add_argument("--threads", type=int, choices=range(1, 33), default=4)
    parser.add_argument("--journal", type=Path,
                        help="save and resume disjoint phase-search prefixes for the last length")
    args = parser.parse_args()
    if args.journal is not None and args.engine != "phase":
        parser.error("--journal requires the phase engine")
    with tempfile.TemporaryDirectory() as temp:
        exe = str(Path(temp) / "search")
        if args.engine == "phase":
            phase.compile_search(exe)
            phase.control(exe)
            if args.through >= 13:
                phase.control_five(exe)
        else:
            subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++20",
                            str(HERE / "search.cpp"), "-o", exe], check=True)
            control(exe)
        result = calculate(exe, args.engine, args.through, args.threads, args.journal)
    if args.emit:
        print(json.dumps(result, indent=2))
    else:
        expected = json.loads((HERE / "certificate.json").read_text())
        if args.through < max(THRESHOLD_BITS):
            expected["rows"] = [row for row in expected["rows"] if row["length"] <= args.through]
            next_lower = int(expected["rows"][-1]["minimum_interval_numerators"][0])
            expected["next_zero_degree_cap"] = cap_for(power_table()[0], next_lower, 0)
        if result != expected:
            raise SystemExit("computed certificate differs")
        print("All controls, minima, tail bounds, and saved candidates passed.")


if __name__ == "__main__":
    main()

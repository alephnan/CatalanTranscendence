"""Replay from the repository root. Use --emit to print the complete certificate."""
import argparse
from collections import Counter
import json
from math import gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure
from search import PowerBounds, degree_cap, magnitude, minimum

SCALE = 10**48
LENGTH = 9
TERMS = 180
POWER_TABLE_LIMIT = 1024


def witness(units, interval):
    coeff = Counter()
    for exponent, sign in units:
        coeff[exponent] += sign
    orientation = 1 if coeff[max(coeff)] > 0 else -1
    sparse = [[i, orientation * a] for i, a in sorted(coeff.items())]
    lo, hi = interval
    if orientation < 0:
        lo, hi = -hi, -lo
    return {
        "coefficients": sparse,
        "degree": sparse[-1][0],
        "height": max(abs(a) for _, a in sparse),
        "length": sum(abs(a) for _, a in sparse),
        "content": gcd(*(a for _, a in sparse)),
        "value_numerators": [str(lo), str(hi)],
    }


def calculate():
    bounds = enclosure(TERMS)
    powers = PowerBounds(bounds, SCALE, POWER_TABLE_LIMIT)
    prev = ((0, 1),)
    lower = SCALE
    rows = [{"length": 1, "minimum_numerators": [str(SCALE), str(SCALE)],
             "winner": witness(prev, (SCALE, SCALE))}]
    for length in range(2, LENGTH + 1):
        prev, value, cap, tolerance, result = minimum(powers, length, prev, lower)
        candidates = [witness(p, v) for p, v in sorted(result.candidates)]
        lower, upper = magnitude(value)
        rows.append({
            "length": length, "degree_cap_for_trial": cap,
            "upper_power_at_cap_plus_one": str(powers.high[cap + 1]),
            "trial_tolerance_numerator": str(tolerance),
            "prefixes_visited": result.prefixes,
            "minimum_numerators": [str(lower), str(upper)],
            "winner": witness(prev, value), "candidates": candidates,
        })
    next_cap = degree_cap(powers, lower, 0)
    return {
        "next_relation": {"length": LENGTH + 1, "degree_cap": next_cap,
                          "upper_power_at_cap_plus_one": str(powers.high[next_cap + 1])},
        "scale": str(SCALE), "enclosure_terms": TERMS,
        "G_interval": [str(q) for q in bounds],
        "table_limit": POWER_TABLE_LIMIT,
        "polynomial_format": "ascending [exponent, coefficient], all omitted coefficients zero, positive leading coefficient",
        "interval_format": "both endpoints inclusive, integer numerators divided by scale unless explicitly rational",
        "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print JSON without accessing the saved certificate")
    args = parser.parse_args()
    result = calculate()
    if args.emit:
        print(json.dumps(result, indent=2))
        return
    if result != json.loads((HERE / "certificate.json").read_text(encoding="utf-8")):
        raise SystemExit("computed certificate differs from the saved data")
    for row in result["rows"]:
        a, b = row["minimum_numerators"]
        cap = row.get("degree_cap_for_trial", 0)
        print(f"length={row['length']} cap={cap} winner_degree={row['winner']['degree']} "
              f"minimum=[{a},{b}]/{SCALE}")
    next_row = result["next_relation"]
    print(f"Any length-{next_row['length']} relation has normalized degree <= {next_row['degree_cap']}.")
    print("PASS: all length minima separated; complete certificate matches.")


if __name__ == "__main__":
    main()

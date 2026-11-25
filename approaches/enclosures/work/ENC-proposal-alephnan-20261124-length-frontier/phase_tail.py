"""Refine the possible degree of a length-14 zero using the length-13 value band."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import tempfile

import phase
import phase_jobs

HERE = Path(__file__).resolve().parent
SCALE = 1 << 384
WIDE_BITS = 78


def power_bounds():
    lo, hi = phase.defining_interval(420)
    a, b = (lo*SCALE)//1, -((-hi*SCALE)//1)
    powers = [(SCALE, SCALE)]
    for _ in range(1024):
        l, u = powers[-1]
        powers.append((l*a//SCALE, -((-u*b)//SCALE)))
    return powers


def word_from_record(polynomial):
    coefficients = polynomial["ascending_sparse"]
    orientation = 1 if coefficients[0][1] > 0 else -1
    return tuple(orientation*(e+1)*(1 if c > 0 else -1)
                 for e, c in coefficients for _ in range(abs(c)))


def signed(word, powers):
    lower = upper = 0
    for code in word:
        a, b = powers[abs(code)-1]
        lower += a if code > 0 else -b
        upper += b if code > 0 else -a
    return lower, upper


def magnitude(interval):
    a, b = interval
    return max(0, a, -b), max(-a, b)


def in_band(value, tolerance):
    a, b = magnitude(value)
    if a <= tolerance < b:
        raise ArithmeticError("cannot separate evaluation from band endpoint")
    return b <= tolerance


def refine(source, wider, wide_raw, threads, journal):
    rows = {r["length"]: r for r in source["rows"]}
    original_scale = int(source["interval_denominator"])
    minimum12 = int(rows[12]["minimum_interval_numerators"][0])
    minimum13 = int(rows[13]["minimum_interval_numerators"][0])
    powers = power_bounds()
    # Removing the two highest units from a zero gives m12 <= 2 G^e,
    # where e is the second largest exponent counted with multiplicity.
    prefix_cap = next(e-1 for e, (_, u) in enumerate(powers)
                      if 2*u*original_scale < minimum12*SCALE)
    coarse_cap = next(d-1 for d, (_, u) in enumerate(powers)
                      if u*original_scale < minimum13*SCALE)
    canonical = [word_from_record(p) for p in rows[13]["all_candidates"]]
    narrow_bits = -rows[13]["threshold_exponent"]
    if wider:
        bits, cap = WIDE_BITS, prefix_cap
        if wide_raw is None:
            with tempfile.TemporaryDirectory() as temp:
                exe = Path(temp)/"phase"
                phase.compile_search(exe)
                phase.control(exe)
                phase.control_five(exe)
                words = phase_jobs.run(exe, 13, cap, threads, (phase.SCALE >> bits)+13,
                                       phase.rounded_powers(), journal or Path(temp)/"journal")
        else:
            words = []
            for line in wide_raw.read_text().splitlines():
                tag, *terms = line.split()
                if tag != "candidate":
                    raise ValueError("malformed worker output")
                words.append(tuple(map(int, terms)))
    else:
        bits, cap, words = narrow_bits, rows[13]["core_degree"], canonical
    if len(set(words)) != len(words):
        raise ArithmeticError("duplicate search word")
    retained = {}
    for word in words:
        if len(word) != 13 or word[0] != 1 or abs(word[-1])-1 > cap or any(
                abs(a)>abs(b) or a==-b for a, b in zip(word, word[1:])):
            raise ArithmeticError("invalid normalized word")
        value = signed(word, powers)
        if in_band(value, SCALE >> bits):
            retained[word] = value
    if {w for w,v in retained.items() if in_band(v, SCALE >> narrow_bits)} != set(canonical):
        raise ArithmeticError("the nested bands disagree on the primary candidates")
    start = next(d for d, (_, u) in enumerate(powers) if u <= SCALE >> bits)
    if powers[start-1][0] <= SCALE >> bits:
        raise ArithmeticError("preceding power does not separate the band endpoint")
    checked = 0
    min_lower = None
    closest = []
    for word, (a,b) in retained.items():
        degree = abs(word[-1])-1
        for d in range(max(start,degree), coarse_cap+1):
            lo, hi = powers[d]
            # At equal exponents the new unit must have the existing sign.
            signs = (-1,1) if d > degree else (1 if word[-1]>0 else -1,)
            for sign in signs:
                value = (a+lo,b+hi) if sign>0 else (a-hi,b-lo)
                lower, upper = magnitude(value)
                if lower == 0:
                    raise ArithmeticError(f"possible length-14 zero at degree {d}: {word}")
                checked += 1
                min_lower = lower if min_lower is None else min(min_lower,lower)
                if wider and (len(closest)<3 or lower<=closest[-1][0]):
                    closest.append((lower, upper, word + (sign*(d+1),)))
                    closest.sort()
                    del closest[3:]
    digest = sha256("".join(" ".join(map(str,w))+"\n" for w in sorted(retained)).encode()).hexdigest()
    record = {"length13_threshold_exponent": -bits, "length13_search_degree_cap": cap,
            "length13_candidates": len(retained), "word_list_sha256": digest,
            "second_highest_exponent_cap_for_zero": prefix_cap,
            "highest_exponent_cap_from_minimum": coarse_cap, "first_degree_in_band": start,
            "length14_extensions_checked": checked, "residual_denominator": str(SCALE),
            "first_in_band_power_upper_numerator": str(powers[start][1]),
            "preceding_power_lower_numerator": str(powers[start-1][0]),
            "twice_first_excluded_prefix_power_upper_numerator": str(2*powers[prefix_cap+1][1]),
            "least_extension_lower_numerator": str(min_lower) if min_lower is not None else None,
            "highest_exponent_cap_for_zero": min(start-1, coarse_cap)}
    if wider:
        (lower, tau, first), (next_lower, next_upper, second), (third_lower, _, _) = closest
        if tau >= next_lower or next_upper >= third_lower:
            raise ArithmeticError("the two best scanned extensions do not separate")
        # Any competitor at least as good as the first tested extension
        # obeys these three bounds even with a nonzero residual <= tau.
        past_top = powers[coarse_cap+1][1] + tau
        band_top = powers[start][1] + tau
        past_prefix = 2*powers[prefix_cap+1][1] + tau
        if (past_top*original_scale >= minimum13*SCALE or band_top >= SCALE >> bits
                or past_prefix*original_scale >= minimum12*SCALE):
            raise ArithmeticError("the tail-minimum degree or band margin is unresolved")
        record["high_degree_minimum"] = {
            "minimum_degree": start, "signed_exponent_plus_one": list(first),
            "absolute_interval_numerators": [str(lower), str(tau)],
            "next_scanned_signed_exponent_plus_one": list(second),
            "next_scanned_absolute_interval_numerators": [str(next_lower), str(next_upper)],
            "all_other_scanned_lower_numerator": str(third_lower),
            "first_excluded_degree_power_plus_tolerance_upper": str(past_top),
            "first_covered_degree_power_plus_tolerance_upper": str(band_top),
            "twice_first_excluded_prefix_power_plus_tolerance_upper": str(past_prefix),
        }
    return record


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=HERE/"certificate.json")
    parser.add_argument("--wide", action="store_true", help="run the wider fixed-cap search")
    parser.add_argument("--raw", type=Path, help="use a complete wider native search output")
    parser.add_argument("--journal", type=Path, help="resume the wider search at this path")
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--emit", action="store_true")
    opts = parser.parse_args()
    if not opts.wide and (opts.raw or opts.journal):
        parser.error("--raw and --journal require --wide")
    record = refine(json.loads(opts.certificate.read_text()), opts.wide, opts.raw,
                    opts.threads, opts.journal)
    path = HERE/("phase_tail_wide.json" if opts.wide else "phase_tail.json")
    if opts.emit or (opts.wide and not path.exists()):
        print(json.dumps(record, indent=2))
    else:
        if record != json.loads(path.read_text()):
            raise SystemExit("degree refinement differs")
        print(f"Verified the length-14 zero degree cap {record['highest_exponent_cap_for_zero']}.")

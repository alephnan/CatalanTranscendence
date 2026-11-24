"""Length-ten zero certificate. Python 3.10+ stdlib and a C++17 compiler."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure

F, S = 10**48, 1 << 59
PREV = HERE.parent / "ENC-proposal-alephnan-20261122-length" / "certificate.json"


def ceil_div(a, b):
    return -((-a) // b)


def power_tables(bounds, degree):
    """Every pair bounds F*x**e (fine) or S*x**e (coarse), inclusively."""
    a, b = map(Fraction, bounds)
    if not 0 < a <= b < 1:
        raise ValueError("base must be in (0,1)")
    lower, upper = (F*a).__floor__(), (F*b).__ceil__()
    fine = [(F, F)]
    for _ in range(degree):
        l, h = fine[-1]
        fine.append((l*lower // F, ceil_div(h*upper, F)))
    coarse = [(l*S//F, ceil_div(h*S, F)) for l, h in fine]
    return fine, coarse


def shard_list(length, degree):
    """Bounds are inclusive. The final long interval is NOT an omitted tail."""
    shards = []
    for c in range(1, length):
        first = 1
        step, stop = (1, 25) if c == 1 else (4, 16) if c == 2 else (1, 0)
        while first <= min(stop, degree):
            last = min(first + step - 1, stop, degree)
            shards.append((c, first, last))
            first = last + 1
        if first <= degree:
            shards.append((c, first, degree))
    validate_partition(length, degree, shards)
    return shards


def validate_partition(length, degree, shards):
    """A cover, not just an expected number of returned jobs."""
    if any(not (1 <= c < length and 1 <= a <= b <= degree) for c, a, b in shards):
        raise ValueError("out-of-domain shard")
    if not 2 <= length <= 10 or not 1 <= degree <= 442:
        raise ValueError("out-of-range L or D")
    for c in range(1, length):
        exp = 1
        for a, b in sorted((a, b) for cc, a, b in shards if cc == c):
            if a != exp:
                raise ValueError("missing or overlapping interval")
            exp = b + 1
        if exp != degree + 1:
            raise ValueError("missing final interval")


def compile_engine(out, compiler=None):
    compiler = compiler or os.environ.get("CXX", "c++")
    flags = (["-O2", "-fsanitize=undefined", "-fno-sanitize-recover=all"]
             if os.environ.get("CORE_UBSAN")=="1" else ["-O3"])
    subprocess.run([compiler, "-std=c++17", *flags, "-Wall", "-Wextra",
                    "-Wpedantic", str(HERE/"core.cpp"), "-o", str(out)], check=True)


def fine_value(c, tags, fine):
    lo = hi = c*F
    for t in tags:
        a, b = fine[abs(t)]
        if t < 0:
            a, b = -b, -a
        lo += a
        hi += b
    return lo, hi


def witness(c, tags, val):
    coeff = {0: c}
    for t in tags:
        e = abs(t)
        coeff[e] = coeff.get(e, 0) + (1 if t > 0 else -1)
    return dict(coefficients=sorted([e, a] for e, a in coeff.items()),
                degree=max(coeff), height=max(map(abs, coeff.values())),
                length=sum(map(abs, coeff.values())), content=gcd(*coeff.values()),
                value_numerators=list(map(str, val)))


def hash_json(value):
    return sha256(json.dumps(value, separators=(",", ":")).encode("ascii")).hexdigest()


def run_shard(binary, length, D, spec, fine, coarse, target):
    c, a, b = spec
    coarse_target = ceil_div(target*S, F)
    table = "\n".join(f"{l} {h}" for l,h in coarse[:D+1])
    raw = subprocess.run([str(binary)], input=f"{length} {D} {c} {a} {b} {coarse_target}\n{table}\n",
                         text=True, capture_output=True, check=True).stdout.splitlines()
    if not raw or not raw[-1].startswith("END "):
        raise RuntimeError("missing completion record")
    v = list(map(int, raw.pop()[4:].split()))
    width = max(h-l for l,h in coarse[:D+1])
    if len(v) != 9+length or v[:7] != [length,D,c,a,b,coarse_target,width] or v[8]!=len(raw):
        raise RuntimeError("shard header or hit-count mismatch")
    survivors = []
    for line in raw:
        h = line.split()
        tags = tuple(map(int, h[1:]))
        if (h[0] != "H" or len(tags) != length-c or not a <= abs(tags[0]) <= b or
                any(not 1 <= abs(t) <= D for t in tags) or
                any(abs(t)>abs(u) or (abs(t)==abs(u) and t!=u) for t,u in zip(tags,tags[1:]))):
            raise RuntimeError("noncanonical candidate or wrong owner")
        anchor = c*S + sum(coarse[abs(t)][0]*(1 if t>0 else -1) for t in tags)
        if abs(anchor) > coarse_target + length*width:
            raise RuntimeError("out-of-band anchor")
        survivors.append(tags)
    if len(set(survivors)) != len(survivors):
        raise RuntimeError("duplicate candidate")
    survivors.sort()
    in_band, ledger = [], []
    for tags in survivors:
        lo, hi = fine_value(c, tags, fine)
        lower = max(0, lo, -hi)
        w = witness(c, tags, (lo,hi))
        ledger.append(w)
        if lower <= target:
            in_band.append(w)
    record = dict(constant=c, first_exponents=[a,b], visits_by_remaining=v[9:],
                  pair_queries=v[7], coarse_hits=v[8], fine_hits=len(in_band),
                  coarse_sha256=hash_json(survivors))
    return record, in_band, ledger


def scan(binary, L, D, fine, coarse, target, jobs):
    if not 0 <= target < F:
        raise ValueError("supported target is strictly less than one")
    specs = shard_list(L, D)
    def one(spec):
        return run_shard(binary, L, D, spec, fine, coarse, target)
    with ThreadPoolExecutor(max_workers=jobs) as workers:
        pieces = list(workers.map(one, specs))
    rows, kept, ledger = [], [], []
    for record, hits, witnesses in pieces:
        rows.append(record)
        kept.extend(hits)
        ledger.extend(witnesses)
    validate_partition(L, D, [(r["constant"], *r["first_exponents"]) for r in rows])
    # The sole remaining case is Q == L; it is outside every supported target.
    ledger.sort(key=lambda w:w["coefficients"])
    return dict(length=L, degree_cap=D, fine_target_numerator=str(target),
                monomial_constant=L, shards=rows,
                prefix_visits=sum(sum(r["visits_by_remaining"]) for r in rows),
                pair_queries=sum(r["pair_queries"] for r in rows),
                coarse_hits=sum(r["coarse_hits"] for r in rows), fine_hits=kept), ledger


def calculate(binary, jobs):
    pred = json.loads(PREV.read_text(encoding="utf-8"))
    bounds = enclosure(180)
    if list(map(str, bounds)) != pred["G_interval"] or int(pred["scale"]) != F:
        raise ValueError("pinned predecessor's base or scale differs")
    fine, coarse = power_tables(bounds, 546)
    row = pred["rows"][-1]
    lower = int(row["minimum_numerators"][0])
    if not (row["length"]==9 and pred["next_relation"]["degree_cap"]==441
            and int(pred["next_relation"]["upper_power_at_cap_plus_one"])==fine[442][1]
            and fine[442][1]<lower<=fine[441][1]):
        raise ValueError("predecessor tail cutoff mismatch")
    # Positive control on the PREDECESSOR'S trial band, NOT a length-ten optimizer.
    prev, prior_ledger = scan(binary, 9, row["degree_cap_for_trial"], fine, coarse,
                int(row["trial_tolerance_numerator"]), jobs)
    expected = []
    for w in row["candidates"]:
        sign = 1 if w["coefficients"][0][1]>0 else -1
        cs = [[e, sign*a] for e,a in w["coefficients"]]
        lo, hi = map(int,w["value_numerators"])
        expected.append(dict(w, coefficients=cs, value_numerators=list(map(str,
                             ((lo,hi) if sign==1 else (-hi,-lo))))))
    if sorted(prev["fine_hits"], key=lambda w:w["coefficients"]) != sorted(expected, key=lambda w:w["coefficients"]):
        raise ValueError("failed to recover predecessor candidate set and endpoints")
    main, ledger = scan(binary, 10, 441, fine, coarse, 0, jobs)
    if main["fine_hits"]:
        raise ArithmeticError(f"unresolved interval(s): {main['fine_hits']}")
    # Independent positive-target step: the zero-band computation also
    # captures every value of magnitude < 1/S (integer anchor margin).
    def abs_bounds(w):
        lo, hi = map(int,w["value_numerators"])
        return max(0,lo,-hi), max(-lo,hi)
    ordered = sorted(ledger, key=lambda w:abs_bounds(w)[1])
    if len(ordered) < 2:
        raise ArithmeticError("missing witnesses for isolation check")
    winner, *others = ordered
    mlow, mhigh = abs_bounds(winner)
    other_low = min(abs_bounds(w)[0] for w in others)
    tail_gap = lower-fine[442][1]
    if not (0 < mlow <= mhigh < min(lower,tail_gap,other_low) and mhigh*S < F):
        raise ArithmeticError("the separate positive-target isolation check failed")
    # First (strictly) excluded power; equality would remain in the core.
    next_first = next(e for e, (_,h) in enumerate(fine) if h < mlow)
    if not fine[next_first][1] < mlow <= fine[next_first-1][1]:
        raise ArithmeticError("length-eleven cutoff endpoints")
    all_rows = prior_ledger + ledger
    return dict(schema=1, terms=180, fine_scale=str(F), coarse_scale=str(S),
                max_coarse_width=max(h-l for l,h in coarse),
                power_table_through=len(fine)-1, power_table_sha256=hash_json(fine),
                m9_lower_numerator=str(lower), high_442_numerator=str(fine[442][1]),
                predecessor=prev, length_ten=main,
                isolation=dict(minimum_interval_numerators=list(map(str,(mlow,mhigh))),
                               winner=winner, other_survivors_lower_numerator=str(other_low),
                               degree_above_441_lower_numerator=str(tail_gap),
                               outside_coarse_lower="1/" + str(S)),
                next_zero=dict(length=11, normalized_degree_at_most=next_first-1,
                    last_included_power_upper_numerator=str(fine[next_first-1][1]),
                    first_excluded_power_upper_numerator=str(fine[next_first][1])),
                survivor_rows=len(all_rows), survivor_ledger_sha256=hash_json(all_rows)), all_rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--emit-directory", type=Path, help="write both rebuilt outputs here instead of comparing them")
    ap.add_argument("--jobs", type=int, default=1, help="parallel local shard processes (default 1)")
    args = ap.parse_args()
    if args.jobs < 1:
        ap.error("--jobs must be positive")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / ("core.exe" if os.name=="nt" else "core")
        compile_engine(exe)
        actual, ledger = calculate(exe, args.jobs)
    if args.emit_directory is not None:
        args.emit_directory.mkdir(parents=True, exist_ok=True)
        (args.emit_directory/"certificate.json").write_text(json.dumps(actual,indent=2)+"\n", encoding="utf-8")
        (args.emit_directory/"survivors.jsonl").write_text(
            "".join(json.dumps(w,separators=(",",":"))+"\n" for w in ledger), encoding="utf-8")
    else:
        if actual != json.loads((HERE/"certificate.json").read_text(encoding="utf-8")):
            raise SystemExit("computed certificate differs")
        saved = [json.loads(line) for line in (HERE/"survivors.jsonl").read_text(encoding="utf-8").splitlines()]
        if ledger != saved:
            raise SystemExit("computed survivor ledger differs")
        for key in ("predecessor","length_ten"):
            x = actual[key]
            print(f"{key}: L={x['length']}, D={x['degree_cap']}, {len(x['shards'])} shards,"
                  f" {x['pair_queries']} final-pair queries, {x['coarse_hits']} coarse hits,"
                  f" {len(x['fine_hits'])} fine hits")
        print("PASS: zero core excluded; predecessor control and all survivor intervals match.")
        print("Separate isolation check passed; any length-11 zero has normalized degree <=",
              actual["next_zero"]["normalized_degree_at_most"])


if __name__ == "__main__":
    main()

"""Run the independent 100-bit length-13 search and check the wider-band record."""
import argparse
from fractions import Fraction
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import ceil, floor
from pathlib import Path
import sys
import tempfile

import phase_jobs
from phase_tail import in_band, magnitude, refine, signed, word_from_record

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure


def module_at(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"expected exactly one source occurrence of {old!r}")
    return source.replace(old, new)


def audit_powers():
    bbp = module_at("catalan_bbp_audit", HERE.parent/
                    "ENC-proposal-alephnan-20261123-ridout-bbp"/"replay.py")
    blocks = 38
    _, partial = list(bbp.truncations(blocks))[-1]
    tail = Fraction(sum(map(abs, bbp.COEFFICIENTS.values())),
                    bbp.BASE**blocks*(bbp.BASE-1)*(24*blocks+2)**2)
    grid, scale = 1 << 384, 1 << 100
    a, b = floor((partial-tail)*grid), ceil((partial+tail)*grid)
    lo, hi = enclosure(440)
    if b != a+1 or (a,b) != (floor(lo*grid), ceil(hi*grid)):
        raise ArithmeticError("BBP and Euler recurrence disagree on the 384-bit cell")
    powers = []
    for j in range(32, 0, -1):
        numerator = scale*grid**j
        value = numerator//b**j
        if numerator > (value+1)*a**j:
            raise ArithmeticError("uncertified reciprocal power")
        powers.append(value)
    lower = upper = 1
    checking_powers = []
    for j in range(1025):
        value = (scale*lower) >> (384*j)
        if scale*upper > (value+1) << (384*j):
            raise ArithmeticError("uncertified power")
        powers.append(value)
        checking_powers.append(((grid*lower) >> (384*j), -((-grid*upper) >> (384*j))))
        lower *= a
        upper *= b
    return powers, checking_powers


def check_minimum(words, powers, certificate):
    scale = 1 << 384
    row = next(r for r in certificate["rows"] if r["length"] == 13)
    ranked = []
    for word in words:
        value = signed(word, powers)
        if in_band(value, scale >> 88):
            ranked.append((magnitude(value), word))
    ranked.sort()
    (lower, upper), winner = ranked[0]
    if winner != word_from_record(row["winner"]) or any(v[0] <= upper for v,_ in ranked[1:]):
        raise ArithmeticError("BBP evaluation did not recover the unique canonical winner")
    a, b = map(int, row["minimum_interval_numerators"])
    denominator = int(certificate["interval_denominator"])
    if not a*scale <= lower*denominator <= upper*denominator <= b*scale:
        raise ArithmeticError("direct BBP minimum is outside its canonical interval")


def prepare(directory):
    cpp = (HERE/"phase.cpp").read_text()
    for old, new in (("Wide{1} << 104", "Wide{1} << 100"),
                     ("r==5 ? 290 : 300", "r==5 ? 307 : 298"),
                     ("phases.emplace_back(p,5,limit,35)", "phases.emplace_back(p,5,limit,36)")):
        cpp = replace_once(cpp, old, new)
    cpp_path = directory/"phase.cpp"
    cpp_path.write_bytes(cpp.encode())
    py = replace_once((HERE/"phase.py").read_text(), "SCALE = 1 << 104", "SCALE = 1 << 100")
    py_path = directory/"phase.py"
    py_path.write_text(py)
    variant = module_at("catalan_phase_100", py_path)
    exe = directory/"phase-worker"
    variant.compile_search(exe)
    variant.control(exe)
    variant.control_five(exe)
    powers, checking_powers = audit_powers()
    print("native source SHA256", sha256(cpp_path.read_bytes()).hexdigest(), file=sys.stderr)
    data = "\n".join(map(str,powers)) + "\n"
    print("power input SHA256", sha256(data.encode()).hexdigest(), file=sys.stderr)
    return exe, cpp_path, powers, checking_powers


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--journal", type=Path)
    parser.add_argument("--prepare", action="store_true", help="check the inputs and small controls only")
    opts = parser.parse_args()
    with tempfile.TemporaryDirectory() as temp:
        directory = Path(temp)
        exe, source, powers, checking_powers = prepare(directory)
        if opts.prepare:
            raise SystemExit(0)
        words = phase_jobs.run(exe, 13, 659, opts.threads, (1 << 22)+13, powers,
                               opts.journal or directory/"journal", source_path=source)
        raw = directory/"candidates"
        raw.write_text("".join("candidate " + " ".join(map(str,w)) + "\n" for w in words))
        certificate = json.loads((HERE/"certificate.json").read_text())
        check_minimum(words, checking_powers, certificate)
        result = refine(certificate, True, raw, opts.threads, None)
        if result["length13_search_degree_cap"] != 659 or result["length13_threshold_exponent"] != -78:
            raise ArithmeticError("audit range differs from the required wider band")
        if result != json.loads((HERE/"phase_tail_wide.json").read_text()):
            raise SystemExit("independent 100-bit replay differs from the wider-band record")
        print(f"Verified {len(words)} raw words and the length-14 zero degree cap "
              f"{result['highest_exponent_cap_for_zero']}.")

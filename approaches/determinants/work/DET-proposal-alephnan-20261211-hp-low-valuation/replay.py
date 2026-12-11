"""Replay the offset determinant, actual gcd digits and finite interval weights."""
import argparse
import io
import json
from contextlib import redirect_stdout
from fractions import Fraction
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd, lcm, log, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent / "DET-proposal-alephnan-20261208-primitive-height-audit"
BANDS = HERE.parent / "DET-proposal-alephnan-20261211-proportional-prime-bands"


def load_module(name, path):
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


audit = load_module("archived_height_audit", AUDIT / "replay.py")
bands = load_module("archived_endpoint_controls", BANDS / "witnesses.py")


@cache
def offset_determinant(k):
    """Return the signed rational determinant using exactly cleared rows."""
    size = 2 * k - 1
    rows, scales = [], []
    for node in range(4 * k - 1, 6 * k - 3):
        differences = [node - 2 * j for j in range(size)]
        scale = lcm(*differences) ** 2
        rows.append([scale // (a * a) for a in differences])
        scales.append(scale)
    rows.append([(-1) ** j for j in range(size)])
    return Fraction(audit.determinant(rows), prod(scales))


def prime_list(limit):
    return audit.height.border.primes_upto(limit)


def regular_gcd_digit(k, p):
    """Compute min(2, v_p(d_n)), or None if the rectangular rank drops."""
    size, mod = 2 * k - 1, p * p
    assert p > 47 and p >= 6 * k + 1
    rows = []
    for i, node in enumerate(range(4 * k - 1, 6 * k - 3)):
        row = []
        for j in range(size):
            d = node - 2 * j
            if i % 2:
                gamma = 8
                raw = 3 * pow(d + p, -2, mod) - 9 * pow(d + 3 * p, -2, mod)
                scale = -6
            else:
                gamma = 504 * pow(47, -1, mod)
                raw = (-9 * pow(d + 4 * p, -2, mod) + 4 * pow(d + 2 * p, -2, mod)
                       - 2 * pow(9 * d * d, -1, mod))
                scale = -47 * pow(9, -1, mod)
            entry = (pow(d, -2, mod) - p * gamma * pow(d, -3, mod)) % mod
            assert (scale * entry - raw) % mod == 0
            row.append(entry)
        rows.append(row)
    pivots = []
    for col in range(size):
        at = len(pivots)
        pivot = next((r for r in range(at, len(rows)) if rows[r][col] % p), None)
        if pivot is None:
            continue
        rows[at], rows[pivot] = rows[pivot], rows[at]
        inv = pow(rows[at][col], -1, mod)
        rows[at] = [a * inv % mod for a in rows[at]]
        for r, row in enumerate(rows):
            if r != at:
                scale = row[col]
                rows[r] = [(a - scale * b) % mod for a, b in zip(row, rows[at])]
        pivots.append(col)
    if len(pivots) != size - 1:
        return None
    free, = set(range(size)) - set(pivots)
    endpoint = (-1) ** free - sum((-1) ** col * row[free] for col, row in zip(pivots, rows))
    return min(2, bands.valuation(endpoint % mod, p))


def check_local_systems():
    assert [offset_determinant(k) for k in (1, 2, 3)] == [
        1, Fraction(-3509, 3175200), Fraction(35611874548681, 3867592867432319025000000)
    ]
    checks = 0
    for p in prime_list(211):
        if p <= 47:
            continue
        for k in range(1, min(10, (p - 1) // 6) + 1):
            rows, endpoint, poles = audit.lower_projection(p - k, p)
            size = 2 * k - 1
            new_rows = [[pow((x - 2 * j) ** 2, -1, p) for j in range(size)]
                        for x in range(4 * k - 1, 6 * k - 3)]
            assert sorted(new_rows) == sorted(rows)
            assert endpoint == [(-1) ** (poles[0] // 2 + j) for j in range(size)]
            rank = audit.height.rank_mod(rows + [endpoint], p)
            assert (rank == size) == (offset_determinant(k).numerator % p != 0)
            checks += 1
    print(f"{checks} offset matrices agree with the unshifted projection and modular rank.")
    # The dense calculation solves the original jets in scaled coordinates,
    # independently of the offset matrix. Its free unit fixes a local generator.
    for n, p in ((51, 53), (67, 73), (97, 101), (70, 73), (70, 79)):
        modulus, _, _, _, values = bands.local_line(n, p, 7)
        assert modulus >= p ** 2
        assert all(value % (p * p) for value in values)
        raw = tuple(bands.valuation(value, p) + 2 * j for j, value in enumerate(values))
        expected = (1, 3, 5) if (n, p) in ((67, 73), (97, 101)) else (0, 2, 4)
        assert raw == expected
        assert regular_gcd_digit(p - n, p) == min(raw)
        assert (offset_determinant(p - n).numerator % p != 0) == (min(raw) == 0)
        print(f"n={n} p={p} k={p-n} raw valuations={raw} actual gcd valuation={min(raw)}")


def band_bonus(tau, lower):
    if lower:
        return 2 if tau <= 2 else int(tau == 3)
    return max(0, 2 - tau)


def mass_products(n, d):
    """Return exp(M5), exp(M6), exp(B), and the product of covered primes."""
    fifth = sixth = bonus = support = 1
    for p in prime_list(2 * n + 1):
        if p == 2:
            continue
        m, residue = divmod(n, p)
        if m > 32 and residue <= (p - 1) // 2:
            continue
        tau = bands.valuation(d, p)
        lower = p > 5 and n < p and 3 * p <= 4 * n + 1
        support *= p
        if tau >= 5:
            fifth *= p
        if tau >= 6:
            sixth *= p
        bonus *= p ** band_bonus(tau, lower)
    return fifth, sixth, bonus, support


def check_accounting():
    for tau in range(13):
        common = 2 - int(tau >= 5) - int(tau >= 6)
        plane = max(0, 4 - tau + min(2, max(0, tau - 2)))
        lower_law = max(0, 4 - max(0, tau - 2))
        assert common + band_bonus(tau, False) == plane
        assert common + band_bonus(tau, True) == max(plane, lower_law)
        linear = max(0, 2 + min(2, tau) - tau)
        assert linear == 2 - int(tau >= 3) - int(tau >= 4)
    # Artificial layer control with distinct fifth and sixth products.
    assert mass_products(70, 11 ** 5 * 13 ** 6)[:2] == (143, 13)
    print("Local tables agree through saturation. Artificial (exp M5, exp M6) = (143, 13).")

    small = json.loads((AUDIT / "certificate.json").read_text(encoding="utf-8"))
    records = [(r["n"], r["specialization_gcd"], r["ascending"])
               for r in small["full_specializations"]]
    witnesses = json.loads((BANDS / "witnesses.json").read_text(encoding="utf-8"))
    records.extend((r["n"], r["raw_gcd"], [int(x, 16) for x in r["primitive_ascending_hex"]])
                   for r in witnesses)
    large = json.loads((AUDIT / "n70.json").read_text(encoding="utf-8"))
    records.append((large["n"], large["specialization_gcd"],
                    [int(x, 16) for x in large["ascending_hex"]]))
    for n, d, coeffs in sorted(records):
        assert coeffs[2] > 0 and gcd(*coeffs) == 1
        fifth, sixth, bonus, support = mass_products(n, d)
        for p in prime_list((4 * n + 1) // 3):
            if p <= max(5, n):
                continue
            tau = bands.valuation(d, p)
            assert bands.valuation(coeffs[2], p) >= max(0, 4 - max(0, tau - 2))
        if n in (21, 44, 70):
            loss, rem = divmod(support ** 2, bonus)
            assert rem == 0
            primitive_rate = log(sum(map(abs, coeffs))) / n
            print(f"n={n} exp(M5)={fifth} exp(M6)={sixth} exp(B)=support^2/{loss} "
                  f"B/n={log(bonus)/n:.6f} log(H_n)/n={primitive_rate:.6f}")
    print(f"{len(records)} archived primitive quadratic records checked against the lower-band law.")


def check_blocks():
    for width in (10, 20, 30):
        x = width ** 3
        primes = [p for p in prime_list(2 * x + width) if p > x]
        nonresidues = set(range(1, 13)) - {a * a % 13 for a in range(1, 13)}
        total_pairs = unit_pairs = inert_pairs = 0
        exceptions = []
        weight_by_index = [0.0] * x
        for k in range(1, width + 1):
            divisor = abs(offset_determinant(k).numerator)
            assert divisor and x >= max(47, 6 * k + 1)
            for p in primes:
                n = p - k
                if n < x or n >= 2 * x:
                    continue
                total_pairs += 1
                if divisor % p == 0:
                    exceptions.append((k, p))
                    continue
                unit_pairs += 1
                inert_pairs += int(p % 13 in nonresidues)
                weight_by_index[n - x] += log(p)
        rate = sum(4 * weight / (x + i) for i, weight in enumerate(weight_by_index)) / x
        assert total_pairs == unit_pairs + len(exceptions)
        print(f"X={x} H={width} certified/all={unit_pairs}/{total_pairs} inert={inert_pairs} "
              f"mean(4U_n/n)={rate:.6f}")
        resolved = [(k, p, regular_gcd_digit(k, p)) for k, p in exceptions]
        print(f"Omitted pairs (k, p, capped gcd digit or None)={resolved}")
        assert all(digit == 1 for _, _, digit in resolved)
        print("Window products exp(M5)=1 and exp(M6)=1. Each pair has bonus weight 2.")


def run():
    if not __debug__:
        raise RuntimeError("Run the replay with Python assertions enabled.")
    check_local_systems()
    check_accounting()
    check_blocks()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="also compare with output.txt")
    args = parser.parse_args()
    output = io.StringIO()
    with redirect_stdout(output):
        run()
    report = output.getvalue()
    print(report, end="")
    if args.check and report != (HERE / "output.txt").read_text(encoding="utf-8"):
        raise SystemExit("Output differs from the saved transcript.")

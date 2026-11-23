"""Check the BBP truncations with rational arithmetic and elementary modular arithmetic."""

import argparse
from fractions import Fraction
from functools import cache
from itertools import product
import json
from math import ceil, floor, gcd, isqrt, lcm
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure


# Nonzero coefficients from Bailey, Borwein, Mattingly and Wightwick, (18).
COEFFICIENTS = {
    2: 36864, 3: -30720, 4: -30720, 6: -6144, 7: -1536, 9: 2304,
    10: 2304, 11: 384, 12: 1536, 14: 768, 15: 480, 19: 24,
    20: -120, 21: -36, 22: 48, 23: -6,
}
BASE = 4096
ACTIVE = (7, 11, 19, 23)
INACTIVE = (1, 5, 13, 17)
CERTIFICATE = Path(__file__).with_name("certificate.json")
ERROR_BITS = 224
# Adegoke (78) and (80), in increasing order of j from 1 to 24.
ZERO_78 = (
    2048, -10240, -4096, 12288, -512, 5120, 256, 4608, 512, -640, -64, 0,
    -32, -160, 64, 288, 8, 80, -4, 48, -8, -10, 1, 0,
)
ZERO_80 = (
    2048, -8192, -10240, 13312, -512, 7168, 256, 6912, 1280, -512, -64, 256,
    -32, -128, 160, 432, 8, 112, -4, 52, -20, -8, 1, 0,
)


def block(index, coefficients=COEFFICIENTS):
    return sum(Fraction(c, (24 * index + j) ** 2) for j, c in coefficients.items())


def truncations(last, coefficients=COEFFICIENTS):
    partial = Fraction(0)
    weight = 1
    for n in range(1, last + 1):
        weight *= BASE
        partial += block(n - 1, coefficients) / weight
        yield n, partial


def outward_dyadic(low, high, bits):
    scale = 1 << bits
    lower = floor(scale * low)
    upper = ceil(scale * high)
    return [lower, upper]


def truncation_record(n, value, bounds, coefficients=COEFFICIENTS):
    a, q = value.as_integer_ratio()
    two_part = q & -q
    assert q > 0 and gcd(a, q) == 1
    low, high = (endpoint - value for endpoint in bounds)
    tail_bound = Fraction(sum(map(abs, coefficients.values())),
                          BASE**n * (BASE - 1) * (24 * n + 2)**2)
    assert -tail_bound < low < high < 0
    error = outward_dyadic(low, high, ERROR_BITS)
    assert error[1] < 0
    return {
        "N": n, "a": a, "q": q, "v2_q": two_part.bit_length() - 1,
        "odd_denominator": q // two_part, "error_dyadic_numerators": error,
    }


def check_cleared_fractions(rows, coefficients):
    """Rebuild each finite fraction over one integer denominator before reducing."""
    coefficient_denominator = lcm(*(Fraction(c).denominator for c in coefficients.values()))
    integral = {j: int(c * coefficient_denominator) for j, c in coefficients.items()}
    for row in rows:
        n = row["N"]
        common = lcm(*range(1, 24*n + 1))
        denominator = coefficient_denominator * BASE**n * common**2
        numerator = 0
        for m in range(1, 24*n + 1):
            k, residue = divmod(m - 1, 24)
            numerator += integral.get(residue + 1, 0) * BASE**(n - 1 - k) * (common // m)**2
        divisor = gcd(numerator, denominator)
        assert (numerator // divisor, denominator // divisor) == (row["a"], row["q"])


@cache
def prefix(residue, count):
    """Fixed rational residue representative for the first count multiples."""
    if count == 0:
        return Fraction(0)
    h = count
    j = (residue * h - 1) % 24 + 1
    chi = 1 if residue % 8 in (1, 7) else -1
    shift = (24 + h - j) // 2
    term = Fraction(COEFFICIENTS.get(j, 0) * chi**h, h**2 * 2**shift)
    return prefix(residue, count - 1) + term


def prefix_table():
    rows = []
    for classes, first in (
        (INACTIVE, [0, Fraction(9, 4), Fraction(17, 12), Fraction(91, 96)]),
        (ACTIVE, [-3, 0, Fraction(-1, 2), Fraction(-31, 32)]),
    ):
        for r in classes:
            assert [prefix(r, h) for h in range(1, 5)] == first
        rows.append({"residues_mod_24": classes, "prefixes_1_to_4": list(map(str, first))})
    # Square the coefficient bound to check it using integers alone.
    for j, c in COEFFICIENTS.items():
        assert c * c <= 30**2 * 2**(24 - j)
    for r in ACTIVE:
        # The second multiple divided by the first is -chi * 2^(-(p-1)/2).
        j = (2 * r - 1) % 24 + 1
        skipped_blocks = (2 * r - 1) // 24
        ratio = Fraction(COEFFICIENTS[j], 4 * COEFFICIENTS[r] * BASE**skipped_blocks)
        chi = 1 if r % 8 in (1, 7) else -1
        assert ratio * 2**((r - 1)//2) == -chi
    return rows


def primes_through(limit):
    prime = [True] * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            for multiple in range(p*p, limit + 1, p):
                prime[multiple] = False
    return [p for p in range(2, limit + 1) if prime[p]]


def verify_prime(value, n, p):
    """Read the actual valuation and p^2 R_N modulo p from the reduced fraction."""
    a, q = value.as_integer_ratio()
    count = 24 * n // p
    assert p > 3 and p**2 > 24*n and 1 <= count < p
    exponent = 0
    while q % p == 0:
        exponent += 1
        q //= p
    assert exponent <= 2
    observed = (a % p) * pow(q, -1, p) % p if exponent == 2 else 0
    fixed = prefix(p % 24, count)
    predicted = fixed.numerator * pow(fixed.denominator, -1, p) % p
    assert observed == predicted, (n, p, observed, predicted)
    if count == 2 and p % 24 in ACTIVE:
        assert exponent == int(pow(2, p - 1, p**2) != 1)
    return exponent, fixed


def scaled_tail(n, coefficients=COEFFICIENTS, power=2, scale=96, terms=8):
    """Enclose the scaled error from the first tail blocks and a geometric majorant."""
    multiplier = scale * n**power
    head = multiplier * sum(block(n + i, coefficients) / BASE**(i + 1) for i in range(terms))
    remainder = Fraction(multiplier * sum(map(abs, coefficients.values())),
                         (24*(n + terms) + 2)**2 * BASE**terms * (BASE - 1))
    return outward_dyadic(head - remainder, head + remainder, 32)


def coefficient_variants(bounds):
    # An independent transcription of Bailey's Compendium (123) and (124).
    z123 = (0, 1024, -3072, 512, 0, 1024, 0, 1152, 384, 64, 0, 128,
            0, 16, 48, 72, 0, 16, 0, 2, -6, 1, 0, 0)
    z124 = (-2048, 0, 34816, -17408, 512, -15360, -256, -16128, -4352, 0, 64, -1280,
            32, 0, -544, -1008, -8, -240, 4, -68, 68, 0, -1, 0)
    assert tuple(-10*a-b for a, b in zip(z123, z124)) == ZERO_78
    assert tuple(-8*a-b for a, b in zip(z123, z124)) == ZERO_80
    for j in ACTIVE + INACTIVE:
        unit = ZERO_78[j - 1]
        assert unit and unit == ZERO_80[j - 1]
        assert COEFFICIENTS.get(j, 0) == (-6 * unit if j in ACTIVE else 0)

    original = tuple(COEFFICIENTS.get(j, 0) for j in range(1, 25))
    moments = [
        [sum(c * j**k for j, c in enumerate(v, 1)) for v in (original, ZERO_78, ZERO_80)]
        for k in range(3)
    ]
    c0, u0, v0 = moments[0]
    c1, u1, v1 = moments[1]
    determinant = u0 * v1 - u1 * v0
    s = Fraction(v0*c1 - c0*v1, determinant)
    t = Fraction(c0*u1 - u0*c1, determinant)
    assert (s, t) == (Fraction(468, 29), Fraction(-306, 29))
    modified = {j: c + s*u + t*v for j, (c, u, v) in enumerate(zip(original, ZERO_78, ZERO_80), 1)}
    assert sum(modified.values()) == sum(j*c for j, c in modified.items()) == 0
    moment_two = sum(j*j*c for j, c in modified.items())
    tail_constant = 3 * moment_two / (24**4 * (BASE - 1))
    assert tail_constant == Fraction(-83, 133632)
    errors = {str(n): scaled_tail(n, modified, 4, -1/tail_constant) for n in (100, 1000, 10000)}
    for low, high in errors.values():
        assert -11 * 2**32 < 10 * low <= 10 * high < -9 * 2**32
    assert all((29*c).denominator == 1 for c in modified.values())
    modified_rows = [truncation_record(n, r, bounds, modified) for n, r in truncations(12, modified)]
    check_cleared_fractions(modified_rows, modified)
    return {
        "moment_rows_j_to_0_1_2_columns_c_U_V": moments, "determinant": determinant,
        "weights_U_V": [str(s), str(t)], "coefficient_denominator": 29,
        "coefficient_numerators_j_1_to_24": [int(29*c) for c in modified.values()],
        "signed_tail_constant": str(tail_constant),
        "scaled_tail_convention": "(133632/83) N^4 4096^N (G - R_N); endpoints divided by 2^32",
        "scaled_tail_intervals": errors,
        "complete_blocks": modified_rows,
    }


def one_unit_supports():
    """Exhaust the support information visible in the first three prime bands."""
    units = ACTIVE + INACTIVE
    positions = sorted({(h*r) % 24 for r in units for h in (2, 3)})
    minimum = None
    cases = 0
    for unit in units:
        for flags in product((False, True), repeat=len(positions)):
            support = {unit} | {j for j, enabled in zip(positions, flags) if enabled}
            singletons = []
            for cutoff in (1, 2, 3):
                hits = [sum((h*r) % 24 in support for h in range(1, cutoff + 1)) for r in units]
                singletons.append(hits.count(1))
            a1, a2, a3 = singletons
            rate = 3*a1 + a2 + Fraction(a3, 2)
            minimum = rate if minimum is None else min(rate, minimum)
            cases += 1
    assert (cases, minimum) == (2048, Fraction(9, 2))
    return {"supports": cases, "minimum_three_band_log_rate": str(minimum)}


def build_certificate():
    assert Fraction(sum(COEFFICIENTS.values()), 24**2 * (BASE - 1)) == Fraction(-1, 96)
    table = prefix_table()
    bounds = enclosure(256)
    primes = primes_through(24 * 80)
    controls = {(2, 19): 1, (6, 31): 1, (100, 1093): 2, (300, 3511): 0}
    finite, examples = [], []
    checked = exceptional = 0
    for n, value in truncations(300):
        if n <= 12:
            finite.append(truncation_record(n, value, bounds))
        if n <= 80:
            for p in primes:
                if p > 24*n:
                    break
                if p <= 3 or p*p <= 24*n:
                    continue
                exponent, rational = verify_prime(value, n, p)
                checked += 1
                if rational and exponent < 2:
                    exceptional += 1
        for (sample_n, p), expected in controls.items():
            if n == sample_n:
                exponent, rational = verify_prime(value, n, p)
                assert exponent == expected, (n, p, exponent, expected)
                examples.append({
                    "N": n, "prime": p, "multiples": 24*n // p,
                    "fixed_prefix": str(rational), "v_p_q": exponent,
                    "two_to_p_minus_one_mod_p_squared": pow(2, p - 1, p**2),
                })
    tails = {str(n): scaled_tail(n) for n in (100, 1000, 10000)}
    check_cleared_fractions(finite, COEFFICIENTS)
    for low, high in tails.values():
        assert -11 * 2**32 < 10 * low <= 10 * high < -9 * 2**32
    return {
        "complete_blocks": finite,
        "error_convention": "strict bounds on G - a/q; divide both numerators by 2^224",
        "residue_table": table,
        "prime_check": {"first_N": 1, "last_N": 80, "pairs": checked,
                        "nonzero_rational_prefix_divisible_by_p": exceptional},
        "controls": examples,
        "scaled_tail_convention": "96 N^2 4096^N (G - R_N); endpoints divided by 2^32",
        "scaled_tail_intervals": tails,
        "optimized_identity": coefficient_variants(bounds),
        "single_unit_check": one_unit_supports(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the computed certificate as JSON")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so the arithmetic checks are active.")
    certificate = build_certificate()
    rendered = json.dumps(certificate, indent=2) + "\n"
    if args.emit:
        sys.stdout.write(rendered)
        return
    if CERTIFICATE.read_text(encoding="utf-8") != rendered:
        raise SystemExit("Saved certificate differs from the exact recomputation.")
    counts = certificate["prime_check"]
    print(f"12 signed error intervals. {counts['pairs']} modular comparisons for N=1..80.")
    print(f"{counts['nonzero_rational_prefix_divisible_by_p']} pairs have a nonzero rational prefix divisible by p.")
    print("4 valuation controls. Both formulas: 24 integer-cleared fractions and 6 scaled tails.")
    print("Optimized identity: 12 signed error intervals. 2048 support cases. Exact certificate matched.")


if __name__ == "__main__":
    main()

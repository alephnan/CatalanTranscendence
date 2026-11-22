"""Exact finite checks for the fixed-shift determinant obstruction."""

import argparse
from fractions import Fraction
from importlib import import_module
import json
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))

from shared.catalan import enclosure, polynomial_interval

jshift = import_module(
    "approaches.determinants.work.DET-proposal-alephnan-20261122-jshift.family"
)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def partial_sums(count):
    sums = [Fraction(0)]
    for j in range(count):
        sums.append(sums[-1] + Fraction((-1) ** j, (2 * j + 1) ** 2))
    return sums


def translate(coefficients, sign, center):
    """Coefficients of F(sign * (X - center)), in ascending powers of X."""
    return tuple(
        sum(Fraction(c) * sign ** i * comb(i, j) * (-center) ** (i - j)
            for i, c in enumerate(coefficients) if i >= j)
        for j in range(len(coefficients))
    )


def check_denominators(sums):
    last = len(sums) - 1
    primes = [p for p in range(3, 2 * last, 2)
              if all(p % divisor for divisor in range(3, isqrt(p) + 1, 2))]
    odd_lcm = 1
    panels = units = exceptions = 0
    for k in range(1, last + 1):
        cutoff = 2 * k - 1
        odd_lcm = lcm(odd_lcm, cutoff)
        check(odd_lcm ** 2 % sums[k].denominator == 0, ("LCM", k))
        for p in primes:
            if p > cutoff:
                break
            if p * p <= cutoff:
                continue
            length = (cutoff // p + 1) // 2
            short_sum = sums[length]
            character = 1 if p % 4 == 1 else -1
            remainder = p * p * sums[k] - character * short_sum
            check(remainder.numerator % (p * p) == 0, ("residue", k, p))
            check(remainder.denominator % p != 0, ("integrality", k, p))
            if short_sum.numerator % p:
                check(jshift.prime_valuation(sums[k], p) == -2, ("unit", k, p))
                units += 1
            else:
                check(jshift.prime_valuation(sums[k], p) > -2, ("cancellation", k, p))
                exceptions += 1
            panels += 1
    for k, p in ((28, 11), (48, 19)):
        check(jshift.prime_valuation(sums[k], p) == -1, ("boundary control", k, p))
    return {"max_k": last, "prime_index_pairs": panels, "unit_pairs": units,
            "pairs_with_cancellation": exceptions, "exceptional_valuation": [[28, 11, -1], [48, 19, -1]]}


def check_content():
    tests = 0
    for q in range(1, 13):
        for a in range(q + 1):
            if gcd(a, q) != 1:
                continue
            center = Fraction(a, q)
            for sign in (-1, 1):
                for coefficients in ((-1, 25), (3, -4, 6), (-2, 0, 3, -12), (6, -6, 12)):
                    degree = len(coefficients) - 1
                    raw = translate(coefficients, sign, center)
                    cleared = [c * q ** degree for c in raw]
                    check(all(c.denominator == 1 for c in cleared), "clearing")
                    content = gcd(*(c.numerator for c in cleared))
                    lead = abs(coefficients[-1])
                    check(lead ** (degree + 1) % content == 0, ("content", a, q, coefficients))
                    primitive, _, _ = jshift.normalize(raw)
                    check(primitive[-1] * content == lead * q ** degree, "primitive leading coefficient")
                    for x in (Fraction(-1, 2), Fraction(2, 3)):
                        check(jshift.evaluate(raw, x) == jshift.evaluate(coefficients, sign * (x - center)),
                              "translation at a rational point")
                    tests += 1
    return tests


def check_formal_series(order):
    # Invert cosh(t) in exponential-generating-function coordinates.
    euler = [1]
    for n in range(1, order // 2):
        euler.append(-sum(comb(2 * n, 2 * i) * euler[i] for i in range(n)))
    coeff = [Fraction(0) for _ in range(order + 1)]
    for i, e in enumerate(euler):
        j = 2 * i + 2
        coeff[j] = Fraction((j - 1) * e, 2 ** (j + 1))
    for n in range(2, order + 1):
        # Coefficient of x^(-n) in f(x) + f(x+1).
        shifted = sum((-1) ** (n - j) * comb(n - 1, j - 1) * coeff[j]
                      for j in range(2, n + 1))
        expected = Fraction((-1) ** (n - 2) * (n - 1), 2 ** n)
        check(coeff[n] + shifted == expected, ("formal shift", n))
    check(coeff[2:9:2] == [Fraction(1, 8), Fraction(-3, 32),
                            Fraction(25, 128), Fraction(-427, 512)], "first four terms")
    return {"through_inverse_power": order, "first_four_nonzero_coefficients": [
        str(c) for c in coeff[2:9:2]]}


def sample_families(k):
    a, b, c, d = [Fraction(1, (2 * k + 2 * j + 1) ** 2) for j in range(4)]
    delta, eta = b - a, d - c
    return {
        "previous_tail": (-1, (2 * k - 1) ** 2),
        "three_term_correction": (-16 * k ** 4 + 12 * k ** 2 - 25, 128 * k ** 6),
        "j_shift_determinant": (delta * (2 * delta + eta) - (b - c) ** 2,
                                2 * (3 * delta + eta), 4),
        "cubic": (0, 1, -16 * k ** 2, 64 * k ** 4),
    }


def outward(interval, bits=32):
    """Round outward to a simple rational grid for the saved display."""
    low, high = interval
    scale = 2 ** bits
    return Fraction((low * scale) // 1, scale), Fraction(-((-high * scale) // 1), scale)


def sample_rows(sums):
    rows = []
    global_interval = enclosure(100)
    for k in (3, 8, 17, 32):
        sign = (-1) ** k
        tail_interval = enclosure(100, offset=k)
        for name, coefficients in sample_families(k).items():
            raw = translate(coefficients, sign, sums[k])
            primitive, denominator, signed_content = jshift.normalize(raw)
            if name == "j_shift_determinant":
                check(raw == jshift.rational_coefficients(k), ("quadratic coefficients", k))
                for x in (Fraction(-1, 2), Fraction(0), Fraction(1)):
                    check(jshift.evaluate(raw, x) == jshift.matrix_value(k, x), ("matrix", k, x))
            if name == "previous_tail" and k == 3:
                check(primitive == (-8, 9), "exceptional leading-prime cancellation")
            check(gcd(*primitive) == 1 and primitive[-1] > 0, ("primitive sign", name, k))
            direct = polynomial_interval(primitive, global_interval)
            factor = Fraction(denominator, signed_content)
            via_tail = sorted(factor * x for x in polynomial_interval(coefficients, tail_interval))
            low, high = max(direct[0], via_tail[0]), min(direct[1], via_tail[1])
            check(low <= high, ("disjoint evaluations", name, k))
            low, high = outward((low, high))
            check(high < 0 or low > 0, ("unresolved evaluation", name, k))
            norm = sum(map(abs, primitive))
            score = sorted((norm * abs(low), norm * abs(high)))
            rows.append({"k": k, "family": name, "degree": len(primitive) - 1,
                         "primitive_coefficients_ascending": primitive, "height": max(map(abs, primitive)),
                         "l1_norm": norm, "value_interval": [str(low), str(high)],
                         "quadratic_score_interval": [str(endpoint) for endpoint in score]})
    return rows


def evidence():
    sums = partial_sums(160)
    return {"target": "G = beta(2)", "normalization": "primitive, positive leading coefficient",
            "denominator_checks": check_denominators(sums), "content_checks": check_content(),
            "formal_expansion": check_formal_series(24), "enclosure_terms": 100,
            "display_grid_denominator": 2 ** 32, "polynomial_samples": sample_rows(sums)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare all fields with certificate.json")
    args = parser.parse_args()
    record = evidence()
    formatted = json.dumps(record, indent=2, ensure_ascii=True)
    if args.check:
        if json.loads(formatted) != json.loads((HERE / "certificate.json").read_text(encoding="utf-8")):
            raise SystemExit("FAIL: the saved certificate differs from the recomputed one")
        counts = record["denominator_checks"]
        print(f"PASS: {counts['prime_index_pairs']} prime/index pairs, {record['content_checks']} content checks, "
              f"formal recurrence through order 24, {len(record['polynomial_samples'])} signed polynomial intervals")
    else:
        print(formatted)


if __name__ == "__main__":
    main()

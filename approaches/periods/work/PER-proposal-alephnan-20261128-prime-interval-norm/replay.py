"""Exact finite split-prime checks in the Kummer construction of Theorem 1."""

import argparse
import json
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path


LIMIT = 6_000
CERTIFICATE = Path(__file__).with_name("certificate.json")


def primes_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            for composite in range(p * p, limit + 1, p):
                sieve[composite] = 0
    return [p for p, flag in enumerate(sieve) if flag]


PRIMES = primes_to(LIMIT)


@cache
def split_roots(p, degree):
    return tuple(t for t in range(p) if pow(t, degree, p) == 2 % p)


@cache
def power_residues(p, ell):
    residues = {pow(t, ell, p) for t in range(1, p)}
    assert len(residues) * ell == p - 1
    return residues


def local_values(p, roots, degree, exponent, unit_power, shift):
    if degree == 2:
        # The ratio of shift +/- sqrt(2) has opposite valuations at its prime norm.
        # 3 + 2 sqrt(2) has norm one.
        values = [
            pow((shift + t) * pow(shift - t, -1, p), exponent, p)
            * pow(3 + 2 * t, unit_power, p) % p for t in roots
        ]
        assert prod(values) % p == 1
    else:
        # The cube root of 2 generates the prime of norm 2, and 1-t has norm -1.
        values = [pow(t, exponent, p) * pow(1 - t, unit_power, p) % p for t in roots]
        sign = -1 if unit_power % 2 else 1
        assert prod(values) % p == sign * pow(2, exponent, p) % p
    return values


def check_kummer_class(degree, exponent, unit_power, shift):
    ell = next(p for p in PRIMES if p >= 5 and exponent % p)
    support = shift**2 - 2 if degree == 2 else 2
    assert support in PRIMES
    counts = {"all_radicals_split": 0, "some_radicals_split": 0, "none_split": 0}
    first = {}
    reductions_to_one = 0
    for p in PRIMES:
        if p in (2, 3, support) or p % ell != 1:
            continue
        roots = split_roots(p, degree)
        if len(roots) != degree:
            continue
        residues = power_residues(p, ell)
        values = local_values(p, roots, degree, exponent, unit_power, shift)
        split = [pow(v, (p - 1) // ell, p) == 1 for v in values]
        assert split == [v in residues for v in values]
        if all(v == 1 for v in values):
            reductions_to_one += 1
            assert all(split)
        key = "all_radicals_split" if all(split) else (
            "some_radicals_split" if any(split) else "none_split")
        counts[key] += 1
        first.setdefault(key, {"p": p, "roots": roots, "values": values, "split": split})
    assert counts["none_split"]
    if degree == 2:
        assert not counts["some_radicals_split"]
    return {"degree": degree, "g": exponent, "unit_power": unit_power, "ell": ell,
            "quadratic_shift": shift if degree == 2 else None, "rational_support": [support],
            "counts": counts, "first": first, "all_conjugates_one": reductions_to_one}


def construct_interval(lo, hi):
    # w=(1+A sqrt(2))/(1-A sqrt(2)), A the product of all interval primes.
    # The two numerator ideals are coprime: any common prime divides 2 and
    # their rational norm 1-2 A^2 is odd. The absolute norm exceeds one.
    interval_primes = [p for p in PRIMES if lo < p < hi]
    product = prod(interval_primes)
    norm = abs(1 - 2 * product**2)
    assert norm > 1 and norm % 2 == 1
    split = []
    inert = []
    fifth_power_witnesses = []
    for p in interval_primes:
        # The basis 1,t of F_p[t]/(t^2-2) works also at inert primes.
        assert (1, product % p) == (1, -product % p) == (1, 0)
        assert norm % p == p - 1
        roots = split_roots(p, 2)
        (split if roots else inert).append(p)
        if len(roots) == 2 and p % 5 == 1:
            for t in roots:
                w = (1 + product * t) * pow(1 - product * t, -1, p) % p
                assert w == 1 and w in power_residues(p, 5)
            fifth_power_witnesses.append(p)
    assert split and inert and fifth_power_witnesses
    return {"open_interval": [lo, hi], "primes": interval_primes, "A": product,
            "absolute_norm_of_denominator": norm, "split": split, "inert": inert,
            "fifth_power_witnesses": fifth_power_witnesses}


def check_triangular_weight(lo, hi):
    """Compare both forms of the integrated prime count as formal sums of log(p)."""
    assert (hi - lo) % 2 == 0
    mid = (lo + hi) // 2
    half = (hi - lo) // 2
    assert hi**2 - 2 * mid**2 + lo**2 == 2 * half**2
    terms = []
    for p in PRIMES:
        if p > hi:
            break
        split = p != 2 and len(split_roots(p, 2)) == 2
        # In Q(sqrt(2)), 2 is ramified, an odd split prime has two degree-one
        # factors, and an inert prime has a single degree-two factor.
        degree = 1 if split or p == 2 else 2
        factors = 2 if split else 1
        prime_norm = p**degree
        power = prime_norm
        integrated = [0, 0, 0]
        direct = 0
        split_first_power = 0
        while power <= hi:
            coefficient = factors * degree
            for index, endpoint in enumerate((lo, mid, hi)):
                integrated[index] += coefficient * max(0, endpoint - power)
            weight = max(0, min(power - lo, hi - power))
            direct += coefficient * weight
            if power == p and split:
                split_first_power += coefficient * weight
            power *= prime_norm
        assert direct == integrated[0] - 2 * integrated[1] + integrated[2]
        higher_powers = direct - split_first_power
        number_of_powers = 0
        power = p**2
        while power <= hi:
            number_of_powers += 1
            power *= p
        assert 0 <= higher_powers <= 2 * half * number_of_powers
        if direct:
            terms.append({"p": p, "weighted": direct, "split_first_power": split_first_power,
                          "higher_powers": higher_powers})
    return {"endpoints": [lo, mid, hi], "main_term_area": half**2, "formal_log_terms": terms}


def exact_integer_root(value, exponent):
    if exponent == 1:
        return value
    lower = 1
    upper = 1 << ((value.bit_length() + exponent - 1) // exponent)
    while lower + 1 < upper:
        middle = (lower + upper) // 2
        if middle**exponent <= value:
            lower = middle
        else:
            upper = middle
    return lower if lower**exponent == value else None


def check_exact_powers():
    rows = []
    for p, q, valuation, sign in ((2, 3, 6, 1), (3, 5, 30, -1),
                                  (5, 7, 210, 1), (2, 7, 210, -1)):
        value = sign * Fraction(p, q)**valuation
        roots = {}
        # The fixed q-valuation rules out all exponents larger than valuation.
        for exponent in range(1, valuation + 2):
            if sign < 0 and exponent % 2 == 0:
                continue
            numerator = exact_integer_root(abs(value.numerator), exponent)
            denominator = exact_integer_root(value.denominator, exponent)
            if numerator is not None and denominator is not None:
                roots[exponent] = sign * Fraction(numerator, denominator)
                assert roots[exponent]**exponent == value
        maximum = max(roots)
        assert all(maximum % exponent == 0 for exponent in roots)
        joins = 0
        for u, v in combinations(sorted(roots), 2):
            if u == 1 or gcd(u, v) != 1:
                continue
            k = pow(u, -1, v)
            ell = (1 - k * u) // v
            combined = roots[u]**ell * roots[v]**k
            assert combined**(u * v) == value and u * v in roots
            joins += 1
        rows.append({"signed_base_description": [sign, p, q], "valuation": valuation,
                     "exact_exponents": sorted(roots), "maximum": maximum, "coprime_joins": joins})
    return rows


def certificate():
    choices = ((1, 1, 3), (6, -5, 5), (30, 11, 7), (210, -13, 9), (2310, 17, 13))
    rows = [check_kummer_class(degree, exponent, j, shift)
            for degree in (2, 3) for exponent, j, shift in choices]
    assert any(row["counts"]["some_radicals_split"] for row in rows)
    for degree in (2, 3):
        assert any(row["counts"]["all_radicals_split"] for row in rows if row["degree"] == degree)
    return {"prime_limit": LIMIT, "cutoff": 5, "fields": ["Q(sqrt(2))", "Q(cuberoot(2))"],
            "moving_classes": rows, "interval_example": construct_interval(29, 89),
            "triangular_weight": check_triangular_weight(29, 89), "exact_powers": check_exact_powers()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace the saved exact certificate")
    args = parser.parse_args()
    result = certificate()
    expected = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.write:
        CERTIFICATE.write_text(expected, encoding="utf-8")
    elif CERTIFICATE.read_text(encoding="utf-8") != expected:
        raise SystemExit("Saved certificate differs from the exact arithmetic replay")
    rows = result["moving_classes"]
    counts = {key: sum(row["counts"][key] for row in rows) for key in rows[0]["counts"]}
    interval = result["interval_example"]
    print(f"{len(rows)} valuation and unit choices in two number fields, rational primes <= {LIMIT}")
    print(f"Moving quadratic support primes: {[r['rational_support'][0] for r in rows if r['degree'] == 2]}")
    print(f"{sum(counts.values())} completely split base-prime cases: {counts}")
    lo, hi = interval["open_interval"]
    print(f"{len(interval['primes'])} exact reductions to one in the open interval ({lo}, {hi})")
    print(f"Split fifth-power control primes: {interval['fifth_power_witnesses']}")
    terms = result["triangular_weight"]["formal_log_terms"]
    print(f"{len(terms)} nonzero formal prime-log coefficients in the triangular-weight identity")
    powers = result["exact_powers"]
    print(f"{len(powers)} signed rational exact-power cases, {sum(r['coprime_joins'] for r in powers)} coprime joins")
    print("Saved certificate written." if args.write else "Saved certificate matches exactly.")


if __name__ == "__main__":
    main()

"""Check mixed Catalan product denominators and the two dyadic limits exactly."""

import argparse
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, product
from math import ceil, floor, lcm, prod
from pathlib import Path
from typing import NamedTuple


class Term(NamedTuple):
    weight: Fraction | int
    shift: int
    # (Taylor step, denominator exponent) for each factor
    factors: tuple[tuple[int, int], ...]


F1, F3, F5 = (1, 2), (3, 2), (5, 2)
A1, A3, A5, A7 = (1, 1), (3, 1), (5, 1), (7, 1)
D1, D2, D4 = (2, 4), (4, 4), (8, 4)
GAP = (Term(1, 0, (F1, F5)), Term(-1, 0, (F3, F3)))
RESTORED = GAP + (Term(1, 0, (F5, F5)),)

# The expected entries are (slope K, offset r, rational residue c).
CASES = (
    ("mixed 1,3", (Term(1, 0, (F1, F3)),), (2, -2, 1)),
    ("cancelled mixed pairs, endpoint 0", GAP, (4, -3, Fraction(1, 9))),
    ("cancelled mixed pairs, endpoint G^2", RESTORED, (4, -3, Fraction(1, 9))),
    ("mixed 1,3 with diagonals", (
        Term(1, 0, (F1, F3)), Term(-1, 0, (D2,)), Term(1, 0, (D4,)),
    ), (3, -2, Fraction(1, 9))),
    ("mixed 3,5 with two arctangent products", (
        Term(1, 0, (F3, F5)), Term(-1, 0, (A1, A1, A3, A3)),
        Term(1, 0, (A1, A3, A5, A7)),
    ), (5, -4, Fraction(-2, 3))),
    ("two offsets at the same slope", (
        Term(-2, 0, (F3, F5)), Term(1, 5, (F3, F5)),
    ), (4, -4, -2)),
    ("quadratic invisible to the loop at 1", (
        Term(9, 0, (F1, F1)), Term(-6, 1, (F1, F3)), Term(1, 2, (F3, F3)),
        Term(-9, 0, (D1,)), Term(4, 1, (A1,) * 4),
        Term(Fraction(1, 2), 0, (F5,)), Term(Fraction(1, 2), 1, (F5,)),
        Term(1, 0, ()),
    ), (3, -1, Fraction(479, 75))),
)


def direct_coefficients(terms, last):
    """Multiply the original Taylor series over the integers, then reduce."""
    scale = lcm(*range(1, 2 * last + 2, 2))
    weight_denominator = lcm(*(term.weight.denominator for term in terms))

    @cache
    def scaled_product(factors):
        if not factors:
            return [1] + [0] * last
        step, exponent = factors[-1]
        previous = scaled_product(factors[:-1])
        nonzero = [(i, value) for i, value in enumerate(previous) if value]
        values = [0] * (last + 1)
        for j in range(last // step + 1):
            degree = j * step
            coefficient = (scale // (2 * j + 1)) ** exponent
            for i, value in nonzero:
                if degree + i > last:
                    break
                values[degree + i] += coefficient * value
        return values

    numerators = [0] * (last + 1)
    for weight, shift, factors in terms:
        exponent = sum(power for _, power in factors)
        multiplier = weight.numerator * (weight_denominator // weight.denominator)
        multiplier *= scale ** (4 - exponent)
        values = scaled_product(factors)
        for n in range(shift, last + 1):
            numerators[n] += multiplier * values[n - shift]
    denominator = weight_denominator * scale**4
    return [Fraction(value, denominator) for value in numerators]


def first_group(terms, max_slope):
    """Enumerate the odd multipliers in the small series J_r, before choosing p."""
    groups = {}
    for weight, shift, factors in terms:
        if sum(power for _, power in factors) != 4:
            continue
        offset = shift - sum(step for step, _ in factors) // 2
        choices = [range(1, 2 * max_slope // step + 1, 2) for step, _ in factors]
        for odds in product(*choices):
            degree = sum(step * odd for (step, _), odd in zip(factors, odds))
            if degree > 2 * max_slope:
                continue
            denominator = prod(odd**power for (_, power), odd in zip(factors, odds))
            key = (degree // 2, offset)
            groups[key] = groups.get(key, 0) + Fraction(weight) / denominator
    for (slope, offset), value in sorted(groups.items()):
        if value:
            return slope, offset, value
    raise ValueError("Every fourth-power group in the checked range vanished")


def first_denominator(values, prime, exponent):
    divisor = prime**exponent
    return next((n for n, value in enumerate(values) if value.denominator % divisor == 0), None)


def local_residue(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def check_denominators(lines):
    primes = (11, 13, 17, 19, 23, 29, 31)
    for name, terms, expected in CASES:
        slope, offset, residue = first_group(terms, max_slope=8)
        if (slope, offset, residue) != expected:
            raise ValueError(f"{name}: unexpected group {(slope, offset, residue)}")
        powers = [(p, 1) for p in primes]
        if terms == RESTORED:
            powers.extend(((11, 2), (13, 2)))
        last = max(slope * p**j + offset for p, j in powers)
        values = direct_coefficients(terms, last)
        lines.append(f"{name}: K={slope} r={offset} c={residue}")
        hits = []
        for p, j in powers:
            n = first_denominator(values, p, 4 * j)
            if n != slope * p**j + offset:
                raise ValueError(f"{name}: wrong first index at p={p}, j={j}: {n}")
            scaled = p**(4 * j) * values[n]
            actual = local_residue(scaled, p)
            predicted = local_residue(residue, p)
            if actual == 0 or actual != predicted:
                raise ValueError(f"{name}: wrong scaled residue at p={p}, j={j}")
            hits.append(f"{p}^{j}/{n}/{actual}")
        lines.append("  prime^j/index/residue_mod_p " + " ".join(hits))
        if terms == RESTORED:
            lines.append(f"  t_41={values[41]}")
            small_hit = first_denominator(values, 7, 4)
            if small_hit != 24 or local_residue(7**4 * values[24], 7) != 1:
                raise ValueError("Small-prime control failed")
            lines.append(f"  p=7 first index={small_hit}, 4p-3=25, t_24={values[24]}")

    terms = (Term(1, 0, (F1, F5)), Term(10, 0, (F3, F3)))
    if first_group(terms, 4) != (3, -3, 11):
        raise ValueError("The first group in the exceptional-prime example changed")
    values = direct_coefficients(terms, 41)
    if local_residue(11**3 * values[30], 11) != 1 or first_denominator(values, 11, 4) != 41:
        raise ValueError("Prime dividing the first group's numerator did not delay the fourth power")
    if first_denominator(values, 13, 4) != 36 or local_residue(13**4 * values[36], 13) != 11:
        raise ValueError("Expected ordinary first group at p=13")
    lines.append("F_1 F_5 + 10 F_3^2: K=3 r=-3 c=11")
    lines.append("  p=11 v_11(t_30)=-3, first fourth power at 41. At p=13 the first is at 36.")


def determinant_mod_prime(rows, prime):
    """Gaussian elimination on a square matrix, tracking the signs of row swaps."""
    determinant = 1
    for j in range(len(rows)):
        pivot = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            determinant = -determinant
        diagonal = rows[j][j]
        determinant = determinant * diagonal % prime
        inverse = pow(diagonal, -1, prime)
        for i in range(j + 1, len(rows)):
            factor = rows[i][j] * inverse % prime
            rows[i] = [(a - factor * b) % prime for a, b in zip(rows[i], rows[j])]
    return determinant


def check_mixed_columns(lines):
    """Check the separation lemma directly on a matrix of rational Taylor coefficients."""
    prime = 1009
    pairs = combinations_with_replacement((1, 3, 5, 9, 15), 2)
    quartets = combinations_with_replacement((1, 3, 5), 4)
    forms = [tuple((d, 2) for d in pair) for pair in pairs]
    forms.extend(tuple((d, 1) for d in quartet) for quartet in quartets)
    forms.extend(((2 * h, 4),) for h in (1, 2, 3, 5, 9, 15))

    columns = []
    for factors in forms:
        # [u^(2k)] of the B product is [x^k] of the shifted Taylor product.
        shift = sum(d for d, _ in factors) // 2
        values = direct_coefficients((Term(1, shift, factors),), len(forms))
        columns.append([local_residue(value, prime) for value in values[1:]])
    rows = [list(row) for row in zip(*columns)]
    determinant = determinant_mod_prime(rows, prime)
    if determinant != 472:
        raise ValueError(f"Unexpected 36-column determinant modulo {prime}: {determinant}")
    lines.append(f"15 beta pairs, 15 arctangent quartets, 6 diagonals: k=1..36 det mod {prime}={determinant}")


def dyadic_coefficient(d, n):
    return sum(Fraction(1, (b * (n - d * b))**2) for b in range(1, (n - 1) // d + 1, 2))


def check_dyadic_limits(lines):
    lines.append("Dyadic ratio H_3(2k)/H_1(2k), outward rational bounds")
    for e in range(2, 9):
        k = 2**e
        ratio = dyadic_coefficient(3, 2 * k) / dyadic_coefficient(1, 2 * k)
        lines.append(f"  k={k} [{floor(1000 * ratio)}/1000, {ceil(1000 * ratio)}/1000]")

    # Sum odd reciprocals squared up to M. The remaining sum is less than 1/M.
    limit = 240
    terms = {a: Fraction(1, a*a) for a in range(1, limit + 1, 2)}
    prefix = sum(terms.values())
    tail = Fraction(1, limit)
    bounds = {}
    for r in (1, 2):
        part = sum(value for a, value in terms.items() if a % 3 == r)
        low = Fraction(1, 2) + 9 * part / (2 * (prefix + tail))
        high = Fraction(1, 2) + 9 * (part + tail) / (2 * prefix)
        bounds[r] = floor(1000 * low), ceil(1000 * high)
        lines.append(f"  limit 2k mod 3={r}, M={limit}: [{bounds[r][0]}/1000, {bounds[r][1]}/1000]")
    if bounds[2][1] >= bounds[1][0]:
        raise ValueError("Dyadic limit intervals overlap")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the recomputed certificate")
    args = parser.parse_args()
    lines = []
    check_denominators(lines)
    check_mixed_columns(lines)
    check_dyadic_limits(lines)
    result = "\n".join(lines) + "\n"
    if args.emit:
        print(result, end="")
    elif result == Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8"):
        print("PASS: mixed denominators, prime powers, exceptional primes, 36-column determinant and dyadic limits")
    else:
        raise SystemExit("Certificate mismatch. Use --emit to inspect the recomputed values.")


if __name__ == "__main__":
    main()

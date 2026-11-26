"""Rebuild the exact, paired certificate for the reserved shifted-determinant task."""

import argparse
import json
import sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
PREDECESSOR = PACKAGE.parent / "DET-proposal-alephnan-20261122-jshift"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(PREDECESSOR))

from approaches.determinants.lift import primitive_lift
from family import evaluate, normalize, prime_valuation
from shared.catalan import enclosure, polynomial_interval

ARGUMENTS = (Fraction(-2, 3), Fraction(1, 4), Fraction(5, 3))
CAP = 512


def partial_sums(last):
    sums = [Fraction(0)]
    for j in range(last):
        sums.append(sums[-1] + Fraction((-1) ** j, (2 * j + 1) ** 2))
    return sums


def shifted_coefficients(sums, k):
    h = sums[k] + sums[k + 2]
    ell = sums[k + 2] + sums[k + 4]
    off = sums[k + 1] - sums[k + 3]
    return h * ell - off ** 2, -2 * (h + ell), Fraction(4)


def matrix_determinants(k, x):
    """Evaluate both defining matrices at x using only the original recurrence."""
    tails = [x]
    for j in range(k + 4):
        tails.append(Fraction(1, (2 * j + 1) ** 2) - tails[-1])
    u, v, w, y, z = tails[k:]
    shifted = (u + w) * (w + z) - (v - y) ** 2
    diagonal = (2 * u) * (u + w) - v ** 2
    return shifted, diagonal


def paired_enclosures(k, polynomials):
    """Find the first joint sign certificate, then report at least 64 terms."""
    terms = 8
    first_positive = None
    while terms <= CAP:
        bounds = enclosure(terms)
        values = [polynomial_interval(poly, bounds) for poly in polynomials]
        if all(low > 0 for low, high in values):
            if first_positive is None:
                first_positive = terms
            if terms >= 64:
                return first_positive, terms, values
            terms = 64
        else:
            if any(high < 0 for low, high in values):
                raise ArithmeticError(f"k={k}: a negative interval contradicts positivity")
            terms *= 2
    raise ArithmeticError(f"k={k}: unresolved at {CAP} terms, intervals {values}")


def prime_checks(k, raw, leading):
    """Test all primes in the requested interval, including its early exceptions."""
    exceptions = {(2, 3): (-4, -8, 8), (4, 5): (-1, -4, 4)}
    checked = 0
    for p in range(k + 1, 2 * k):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        valuations = tuple(prime_valuation(x, p) for x in (raw[1], raw[0], leading))
        expected = exceptions.get((k, p), (-2, -4, 4))
        if valuations != expected:
            raise ArithmeticError(f"k={k}, p={p}: valuations {valuations}, expected {expected}")
        if (k, p) not in exceptions:
            sign = (-1) ** ((p - 1) // 2)
            for unit, residue in ((p ** 2 * raw[1], -8 * sign), (p ** 4 * raw[0], 4)):
                if (unit.numerator - residue * unit.denominator) % p:
                    raise ArithmeticError(f"k={k}, p={p}: leading residue mismatch")
        checked += 1
    return checked


def build_certificate():
    prior = json.loads((PREDECESSOR / "certificate.json").read_text(encoding="utf-8"))
    if [row["k"] for row in prior["rows"]] != list(range(9)):
        raise ValueError("the predecessor certificate must cover k=0 through 8 in order")
    sums = partial_sums(12)
    lines = ["\t".join((
        "k", "family", "raw_c0", "raw_c1", "raw_c2", "denominator_lcm", "content",
        "p0", "p1", "p2", "degree", "height", "l1_norm", "first_joint_positive_terms",
        "reported_terms", "value_lo", "value_hi", "score_lo", "score_hi",
        *(f"raw_matrix_at_{x}" for x in ARGUMENTS),
    ))]
    checked_primes = 0
    for k, previous in enumerate(prior["rows"]):
        shifted = shifted_coefficients(sums, k)
        old_poly = primitive_lift(k)
        # DET-0002's raw determinant has leading coefficient 3.
        diagonal = tuple(Fraction(3 * c, old_poly[-1]) for c in old_poly)
        raw_pair = (shifted, diagonal)
        normalizations = [normalize(raw) for raw in raw_pair]
        polynomials = [item[0] for item in normalizations]
        first, terms, values = paired_enclosures(k, polynomials)
        matrix_samples = [matrix_determinants(k, x) for x in ARGUMENTS]
        if [str(a) for a in shifted] != previous["raw_coefficients_ascending"]:
            raise ArithmeticError(f"k={k}: partial-sum expansion differs from PR #3")
        checked_primes += prime_checks(k, shifted, polynomials[0][-1])
        scores = []
        for index, name in enumerate(("J-shift", "DET-0002")):
            raw = raw_pair[index]
            poly, denominator, content = normalizations[index]
            scale = Fraction(denominator, content)
            if len(poly) != 3 or gcd(*poly) != 1 or poly[-1] <= 0:
                raise ArithmeticError(f"k={k}, {name}: normalization or degree mismatch")
            raw_values = [sample[index] for sample in matrix_samples]
            for x, direct in zip(ARGUMENTS, raw_values):
                if evaluate(raw, x) != direct or evaluate(poly, x) != scale * direct:
                    raise ArithmeticError(f"k={k}, {name}, x={x}: matrix mismatch")
            height = max(map(abs, poly))
            norm = sum(map(abs, poly))
            lo, hi = values[index]
            score = (norm * lo, norm * hi)
            scores.append(score)
            key = ("second_family", "DET-0002_same_index")[index]
            old = previous[key]
            if list(poly) != old["primitive_coefficients_ascending"]:
                raise ArithmeticError(f"k={k}, {name}: primitive coefficients differ from PR #3")
            if terms == prior["terms"] and (
                [str(lo), str(hi)] != old["value_interval"]
                or list(map(str, score)) != old["absolute_score_interval"]
            ):
                raise ArithmeticError(f"k={k}, {name}: interval differs from PR #3 at equal precision")
            row = (k, name, *raw, denominator, content, *poly, len(poly) - 1, height, norm,
                   first, terms, lo, hi, *score, *raw_values)
            lines.append("\t".join(map(str, row)))
        if scores[0][0] <= scores[1][1]:
            raise ArithmeticError(f"k={k}: the recorded same-index ordering is uncertified")
        required = Fraction(k ** 4, 576) if k >= 5 else Fraction(1)
        if scores[0][0] <= required:
            raise ArithmeticError(f"k={k}: the certified score misses the stated bound")
    return "\n".join(lines) + "\n", checked_primes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="write the regenerated TSV to stdout")
    args = parser.parse_args()
    table, prime_count = build_certificate()
    if args.emit:
        sys.stdout.write(table)
    else:
        if table != (PACKAGE / "certificate.tsv").read_text(encoding="ascii"):
            raise SystemExit("FAIL: certificate.tsv differs from the exact replay")
        print("PASS: 18 primitive quadratics, 54 matrix checks, 18 positive intervals, "
              f"9 strict score comparisons, {prime_count} prime/index checks")


if __name__ == "__main__":
    main()

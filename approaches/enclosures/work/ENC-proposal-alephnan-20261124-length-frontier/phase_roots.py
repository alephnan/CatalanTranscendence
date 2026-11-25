"""Certify real algebraic units, isolating intervals and sharp distances to complex roots near G."""
import argparse
from fractions import Fraction
import json
from math import gcd
import os
from pathlib import Path
import subprocess
import tempfile

from phase import defining_interval

HERE = Path(__file__).resolve().parent
ROOT_BITS = 160
ROOT_DEN = 1 << ROOT_BITS
# |(x^j)'| <= 12 (11/12)^11 < 14/3 for 0 <= x <= 11/12.
DERIVATIVE_BOUND = Fraction(14, 3)
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
          59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127)


def factor_degrees(exe, coefficients, prime):
    request = f"{prime} {len(coefficients)-1} " + " ".join(map(str, coefficients)) + "\n"
    result = subprocess.run([exe], input=request, text=True, capture_output=True, check=True)
    echoed, *degrees = map(int, result.stdout.split())
    if echoed != prime or (degrees and sum(degrees) != len(coefficients)-1):
        raise ArithmeticError("malformed degree output")
    return degrees


def irreducibility(exe, coefficients):
    degree = len(coefficients)-1
    if coefficients[-1] != 1 or abs(coefficients[0]) != 1 or gcd(*coefficients) != 1:
        raise ArithmeticError("expected a monic primitive unit polynomial")
    possible = (1 << (degree+1)) - 1
    certificates = []
    for prime in PRIMES:
        degrees = factor_degrees(exe, coefficients, prime)
        if not degrees:  # This certificate only uses squarefree reductions.
            continue
        mask = 1
        for d in degrees:
            mask |= mask << d
        narrowed = possible & mask
        if narrowed != possible:
            certificates.append({"prime": prime, "factor_degrees": degrees})
        possible = narrowed
        if possible == (1 | (1 << degree)):
            return certificates
    raise ArithmeticError("modular degree patterns leave a proper factor degree")


def scaled_horner(coefficients, numerator):
    """Return P(numerator/2^k) times 2^(k*degree) exactly."""
    value = coefficients[-1]
    for j, coefficient in enumerate(reversed(coefficients[:-1]), start=1):
        value *= numerator
        if coefficient:
            value += coefficient << (ROOT_BITS*j)
    return value


def distance_bounds(isolation, g_interval):
    a, b = (Fraction(int(t), ROOT_DEN) for t in isolation["root_numerators"])
    lo_g, hi_g = g_interval
    if b < lo_g:
        return lo_g-b, hi_g-a
    if a > hi_g:
        return a-hi_g, b-lo_g
    raise ArithmeticError("root and G intervals overlap")


def isolate(coefficients, g_interval):
    lo_g, hi_g = g_interval
    center = (lo_g*ROOT_DEN)//1
    if center != (hi_g*ROOT_DEN)//1:
        raise ArithmeticError("reference cell straddles a dyadic boundary")
    radius = 1 << (ROOT_BITS-50)
    a, b = center-radius, center+radius
    if not 0 < a < b < Fraction(11, 12)*ROOT_DEN:
        raise ArithmeticError("root region is outside the derivative-bound interval")
    degree = len(coefficients)-1
    derivative = [e*c for e, c in enumerate(coefficients) if e]
    deriv_at_center = abs(scaled_horner(derivative, center))
    second_bound = sum(e*(e-1)*abs(c) for e, c in enumerate(coefficients))
    if deriv_at_center*(1 << 50) <= second_bound << (ROOT_BITS*(degree-1)):
        raise ArithmeticError("strict derivative sign unresolved")
    left = scaled_horner(coefficients, a)
    right = scaled_horner(coefficients, b)
    if not left or not right or (left > 0) == (right > 0):
        raise ArithmeticError("root sign change unresolved")
    while b-a > 1:
        midpoint = (a+b)//2
        middle = scaled_horner(coefficients, midpoint)
        if not middle:
            raise ArithmeticError("unexpected exact rational root")
        if (middle > 0) == (left > 0):
            a, left = midpoint, middle
        else:
            b, right = midpoint, middle
    record = {"root_numerators": [str(a), str(b)],
              "root_side": "below" if Fraction(b, ROOT_DEN) < lo_g else "above"}
    lower, upper = distance_bounds(record, g_interval)
    k = 0
    while (1 << k)*lower <= 1:
        k += 1
    if (1 << k)*upper >= 2:
        raise ArithmeticError("distance crosses a dyadic power")
    record["distance_exponents"] = [-k, 1-k]
    return record


def dense(polynomial, length):
    degree = polynomial["degree"]
    coefficients = [0]*(degree+1)
    for e, c in polynomial["ascending_sparse"]:
        if not 0 <= e <= degree or not c or coefficients[e]:
            raise ArithmeticError("malformed sparse polynomial")
        coefficients[e] = c
    if not coefficients[0] or coefficients[-1] <= 0 or sum(map(abs, coefficients)) != length:
        raise ArithmeticError("malformed normalized candidate")
    return coefficients


def monic_quotient(dividend, divisor):
    """Return the exact integer quotient, or None when the remainder is nonzero."""
    if divisor[-1] != 1 or len(divisor) > len(dividend):
        return None
    remainder = dividend.copy()
    quotient = [0]*(len(dividend)-len(divisor)+1)
    for i in range(len(quotient)-1, -1, -1):
        quotient[i] = remainder[i+len(divisor)-1]
        for j, c in enumerate(divisor):
            remainder[i+j] -= quotient[i]*c
    return None if any(remainder) else quotient


def unit_certificate(exe, entry, length, previous):
    distance, rank, coefficients, isolation = entry
    minimal = coefficients
    orders = []
    # This candidate cofactor is Phi_6. Its roots lie on the unit circle.
    phi_six = [1, -1, 1]
    while (quotient := monic_quotient(minimal, phi_six)) is not None:
        minimal = quotient
        orders.append(6)
    record = {"length": length, "evaluation_rank": rank, "degree": len(minimal)-1,
              "square_norm": sum(c*c for c in coefficients),
              "minimal_polynomial_length": sum(map(abs, minimal)),
              "irreducibility": irreducibility(exe, minimal), **isolation}
    if orders:
        a, b = map(int, isolation["root_numerators"])
        if scaled_horner(minimal, a)*scaled_horner(minimal, b) >= 0:
            raise ArithmeticError("irreducible unit factor misses the isolating interval")
        record.update({"defining_degree": len(coefficients)-1,
                       "minimal_polynomial_height": max(map(abs, minimal)),
                       "minimal_polynomial_square_norm": sum(c*c for c in minimal),
                       "cyclotomic_cofactor_orders": orders})
    if DERIVATIVE_BOUND*(length-2)*distance[1] < previous:
        record["minimum_defining_length"] = length
    return record


def check_row(exe, item, denominator, g_interval):
    length = item["length"]
    polynomials = item["all_candidates"]
    if len(polynomials) != item["in_band_candidates"] or polynomials[0] != item["winner"]:
        raise ArithmeticError("candidate count or evaluation winner disagrees")
    previous = Fraction(int(item["previous_lower"]), denominator)
    ranked = []
    for rank, polynomial in enumerate(polynomials, start=1):
        coefficients = dense(polynomial, length)
        isolation = isolate(coefficients, g_interval)
        distance = distance_bounds(isolation, g_interval)
        ranked.append((distance, rank, coefficients, isolation))
    evaluation_winner = unit_certificate(exe, ranked[0], length, previous)
    certificates = {1: evaluation_winner}
    ranked.sort()
    if any(first[0][1] >= second[0][0] for first, second in zip(ranked, ranked[1:])):
        raise ArithmeticError("candidate root distances are not separated")
    # Every in-band polynomial has just one zero in the common complex disk.
    # A candidate radius d with (L-1)(14/3)d smaller than both bounds covers
    # all competing zeros of all normalized polynomials of length at most L.
    threshold = Fraction(2)**item["threshold_exponent"]
    nearest = None
    for entry in ranked:
        (_, upper), rank, _, _ = entry
        if upper + Fraction(1, ROOT_DEN) >= Fraction(1, 1 << 50):
            break
        if DERIVATIVE_BOUND*(length-1)*upper >= min(threshold, previous):
            break
        if rank not in certificates:
            certificates[rank] = unit_certificate(exe, entry, length, previous)
        unit = certificates[rank]
        if nearest is None:
            nearest = {"length_bound": length, "evaluation_rank": rank,
                       "number_of_candidates": len(polynomials)}
            if rank != 1:
                nearest["unit"] = unit
        elif rank != 1:
            nearest.setdefault("other_unit_certificates", []).append(unit)
        if unit["minimal_polynomial_length"] <= length:
            nearest["nearest_under_minimal_polynomial_length_rank"] = rank
            break
    return evaluation_winner, nearest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=HERE/"certificate.json")
    parser.add_argument("--emit", action="store_true")
    opts = parser.parse_args()
    source = json.loads(opts.certificate.read_text())
    denominator = int(source["interval_denominator"])
    g_interval = defining_interval()
    rows, closest = [], []
    with tempfile.TemporaryDirectory() as temp:
        exe = Path(temp)/"factor-degrees"
        subprocess.run([os.environ.get("CXX", "c++"), "-std=c++20", "-O3",
                        str(HERE/"phase_factors.cpp"), "-o", str(exe)], check=True)
        # (X²+X+1)(X³+X+1) = X⁵+X⁴+1 mod 2.
        if factor_degrees(exe, [1, 0, 0, 0, 1, 1], 2) != [2, 3]:
            raise ArithmeticError("distinct-degree positive control")
        if factor_degrees(exe, [1, -2, 1], 3):
            raise ArithmeticError("repeated-factor control")
        for item in source["rows"]:
            if item["length"] >= 10:
                winner, nearest = check_row(exe, item, denominator, g_interval)
                rows.append(winner)
                if nearest:
                    closest.append(nearest)
    record = {"root_denominator": str(ROOT_DEN), "rows": rows, "nearest_roots": closest}
    if opts.emit:
        print(json.dumps(record, indent=2))
    elif record != json.loads((HERE/"phase_roots.json").read_text()):
        raise SystemExit("algebraic-unit certificates differ")
    else:
        restricted = sum("nearest_under_minimal_polynomial_length_rank" in r for r in closest)
        print(f"Verified {len(rows)} evaluation winners, {len(closest)} closest complex roots, "
              f"and {restricted} minima under the minimal-polynomial length bound.")


if __name__ == "__main__":
    main()

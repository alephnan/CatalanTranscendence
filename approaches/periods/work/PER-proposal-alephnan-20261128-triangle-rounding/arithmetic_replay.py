"""Check the reduced triangle roots and the two quadratic-unit arguments."""

import argparse
import json
import sys
from fractions import Fraction
from math import factorial, gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "PER-proposal-alephnan-20261122-triangle-hankel"))
from pencil import primitive_polynomial, weighted_pairs

sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def primes_through(limit):
    return [p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def dyadic_interval(lower, upper):
    """Round outwards to a common power of two, retaining 24 significant bits."""
    check(0 < lower <= upper, "unresolved sign at G")
    exponent = lower.numerator.bit_length() - lower.denominator.bit_length()
    scale = Fraction(2) ** (exponent - 24)
    left = lower // scale
    right = -((-upper) // scale)
    check(0 < left and left * scale <= lower <= upper <= right * scale, "dyadic enclosure")
    return [left, right, exponent - 24]


def triangle_records():
    weights = [(0, 0), (0, 7), (7, 0), (2, 15), (4, 20), (7, 33), (11, 49),
               (19, 65), (23, 77), (29, 95), (33, 7), (49, 11)]
    bounds = enclosure(512)
    primes = primes_through(max(h + k for h, k in weights))
    records = []
    for h, k in weights:
        m = h + k
        pairs = weighted_pairs(1, h, k)
        constant, mass = pairs[0]
        expected_mass = Fraction(factorial(2*h) * factorial(2*k),
                                 4**m * factorial(h) * factorial(k) * factorial(m))
        check(mass == expected_mass and 0 < mass <= 1, "beta mass")
        root = -constant / mass
        B, A = root.as_integer_ratio()
        coefficients = primitive_polynomial(pairs, 1)
        check(coefficients == [-B, A] and A > 0 and gcd(A, B) == 1, "primitive normalization")
        common = 1
        for j in range(1, m + 1):
            common *= (2*j) * factorial(4*j - 3) * (4*j) * (4*j - 1)
        for value in (constant, mass):
            check((common * value).denominator == 1, "common denominator")
        check(int(common * mass) % A == 0 and A <= common, "height bound")
        for x in (Fraction(-3, 2), Fraction(0), Fraction(2, 5)):
            check(mass * (A*x-B) == A * (constant + mass*x), "pencil evaluation")
        norm_checks = []
        for a, b, c in ((1, 0, -2), (3, -2, -2)):
            disc = b*b - 4*a*c
            level = a*B*B + b*B*A + c*A*A
            check(level == A*A*(a*root**2 + b*root + c) and level != 0, "resultant")
            check((2*a*B+b*A)**2-disc*A*A == 4*a*level, "signed norm")
            norm_checks.append(str(level))
        strip = []
        for p in primes:
            if not (max(11, max(h, k)+1, 2*(min(h, k)+1)) < p < m):
                continue
            check(A % (p*p) == 0 and A % (p**3) != 0, "full primitive valuation")
            scaled = p*p*root
            residue = scaled.numerator * pow(scaled.denominator, -1, p) % p
            digit = (k+(p-1)//2) // p
            chi = (-1)**((p-1)//2)
            check(residue == (1-2*digit)*5*chi*pow(6, -1, p) % p, "signed residue")
            strip.append([p, residue])
        records.append({
            "h": h, "k": k, "degree": 1, "ascending_primitive_coefficients": [-B, A],
            "height": max(abs(B), A), "l1_norm": abs(B)+A,
            "P_at_G_dyadic": dyadic_interval(*polynomial_interval(coefficients, bounds)),
            "strip_prime_and_scaled_root_mod_p": strip,
            "signed_resultants_for_X2_minus_2_and_3X2_minus_2X_minus_2": norm_checks,
        })
    return records


def unit_checks():
    """Split reductions of (1+sqrt(2))**j, including units of negative norm."""
    powers = [(1, 0)]
    for _ in range(256):
        x, y = powers[-1]
        powers.append((x+2*y, x+y))
    total = hits = 0
    for p in primes_through(251):
        roots = [r for r in range(1, p) if r*r % p == 2]
        for r in roots:
            unit = (1+r) % p
            order = next(d for d in range(1, p) if pow(unit, d, p) == 1)
            a, b = powers[order]
            check(((a-1)**2 - 2*b*b) % p == 0, "norm bound source for small orders")
            for j, (x, y) in enumerate(powers[1:], 1):
                check(x*x-2*y*y == (-1)**j, "unit norm")
                check((y % p == 0) == (pow(unit, 2*j, p) == (-1)**j % p),
                      "unit ratio and rational reduction")
                if y % p == 0:
                    check((4*j) % order == 0 and (p-1) % order == 0, "order restrictions")
                    hits += 1
                total += 1
    check(hits > 0, "nonempty unit controls")
    return {"split_embedding_and_exponent_checks": total, "forced_divisor_hits": hits}


def nonunit_witnesses():
    """z=(3+sqrt(2))*(3+2*sqrt(2))**j. The ratio has valuation 1 above 7."""
    witnesses = []
    for residue_class in range(3):
        for p in primes_through(500):
            if p in (2, 3, 7) or p % 3 != 1:
                continue
            roots = [r for r in range(p) if r*r % p == 2]
            if not roots:
                continue
            powers = []
            for r in roots:
                rho = (3+r) * pow(3-r, -1, p) % p
                unit = (3+2*r) % p
                u = rho * pow(unit, 2*residue_class, p) % p
                powers.append(pow(u, (p-1)//3, p))
            if 1 in powers:
                continue
            for r in roots:
                rho = (3+r) * pow(3-r, -1, p) % p
                unit = (3+2*r) % p
                for j in range(-24+residue_class, 25, 3):
                    check(rho * pow(unit, 2*j, p) % p != 1, "nonunit congruence")
            witnesses.append({"j_mod_3": residue_class, "p": p, "roots_of_2": roots,
                              "cubic_characters_at_roots": powers})
            break
        else:
            raise ArithmeticError("missing split noncube witness")
    return witnesses


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print complete certificate as JSON")
    args = parser.parse_args()
    triangles = triangle_records()
    units = unit_checks()
    witnesses = nonunit_witnesses()
    data = {"dyadic_format": "[lower, upper, exponent] means [lower, upper] * 2**exponent",
            "G_enclosure_terms": 512, "triangle_polynomials": triangles,
            "unit_orbit": units, "nonunit_orbit": witnesses}
    encoded = json.dumps(data, indent=2) + "\n"
    if args.emit:
        sys.stdout.write(encoded)
        return
    check((HERE / "arithmetic_certificate.json").read_text(encoding="utf-8") == encoded,
          "stored arithmetic certificate")
    primes = sum(len(row["strip_prime_and_scaled_root_mod_p"]) for row in triangles)
    print(f"{len(triangles)} primitive polynomials and enclosures, {3*len(triangles)} off-grid checks, "
          f"{primes} exact prime valuations and scaled residues.")
    print(f"{2*len(triangles)} signed quadratic resultants and norms.")
    print(f"{units['split_embedding_and_exponent_checks']} unit reductions, "
          f"{units['forced_divisor_hits']} order-divisibility hits.")
    print("Nonunit witnesses (j mod 3, p):", [(w["j_mod_3"], w["p"]) for w in witnesses])
    print("Arithmetic certificate matches exactly.")


if __name__ == "__main__":
    main()

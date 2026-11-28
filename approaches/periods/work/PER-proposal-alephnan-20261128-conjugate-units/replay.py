"""Verify integral norms and squared prime congruences of bounded-order triangle pencils."""

import argparse
import itertools
import json
import sys
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
sys.path.insert(0, str(HERE.parent / "PER-proposal-alephnan-20261122-triangle-hankel"))
from pencil import determinant, hankel, pencil_value, primitive_polynomial, weighted_pairs
from shared.catalan import enclosure, polynomial_interval


def check(value, message):
    if not value:
        raise ArithmeticError(message)


def primes(lower, upper):
    return [p for p in range(max(2, lower + 1), upper)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def evaluate(coefficients, x):
    value = 0
    for a in reversed(coefficients):
        value = value * x + a
    return value


def multiply(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def remainder(coefficients, modulus):
    degree = len(modulus) - 1
    out = [Fraction(v) for v in coefficients]
    for j in range(len(out) - 1, degree - 1, -1):
        scale = out[j] / modulus[-1]
        for i, a in enumerate(modulus):
            out[j - degree + i] -= scale * a
    return (out[:degree] + [Fraction(0)] * degree)[:degree]


def norm_resultant(poly, field_poly):
    """determinant of multiplication by P on the rational quotient, with lc(T)^n."""
    degree = len(field_poly) - 1
    matrix = [remainder([0] * i + poly, field_poly) for i in range(degree)]
    return determinant(matrix) * field_poly[-1] ** (len(poly) - 1)


def sylvester_resultant(poly, field_poly):
    d, n = len(field_poly) - 1, len(poly) - 1
    rows = [[0] * i + field_poly[::-1] + [0] * (n - 1 - i) for i in range(n)]
    rows += [[0] * i + poly[::-1] + [0] * (d - 1 - i) for i in range(d)]
    return determinant(rows)


def lift_roots(field_poly, p, roots):
    """Take two exact Newton digits from each prescribed distinct simple residue."""
    derivative = [i * a for i, a in enumerate(field_poly) if i]
    lifted = []
    for root in roots:
        x = root
        check(evaluate(field_poly, x) % p == 0, "initial root")
        inv = pow(evaluate(derivative, x), -1, p)
        for modulus in [p, p**2]:
            error = evaluate(field_poly, x)
            check(error % modulus == 0, "Hensel precision")
            x += (-error // modulus * inv % p) * modulus
        check(evaluate(field_poly, x) % p**3 == 0, "lift to p^3")
        lifted.append(x)
    return lifted


def make_field_poly(degree, p):
    leading = 1 if degree % 2 else 3
    result = [leading]
    for j in range(degree):
        result = multiply(result, [-2 * j, 1])
    result[0] += 2 * p
    check(all(a % 2 == 0 for a in result[:-1]) and result[0] % 4 == 2, "Eisenstein")
    check(gcd(*result) == 1, "primitive test polynomial")
    return result


def check_triangle(order, h, k, bounds):
    pairs = weighted_pairs(order, h, k)
    poly = primitive_polynomial(pairs, order)
    check(poly[-1] > 0 and len(poly) == order + 1 and gcd(*poly) == 1, "primitive pencil")
    raw_leading = determinant(hankel([slope for _, slope in pairs], order))
    for point in [Fraction(-2, 3), Fraction(1, 3), Fraction(7, 4)]:
        check(raw_leading * evaluate(poly, point) == poly[-1] * pencil_value(pairs, order, point),
              "raw determinant at a separate rational point")
    lo, hi = polynomial_interval(poly, bounds)
    check(lo > 0 and hi >= lo, "positive evaluation at G")
    dyadic = Fraction(2) ** (lo.numerator.bit_length() - lo.denominator.bit_length() - 40)
    lower, upper = lo // dyadic, -((-hi) // dyadic)
    check(0 < lower * dyadic <= lo <= hi <= upper * dyadic, "outward enclosure")
    edge = max(11, max(h, k) + order, 2 * (min(h, k) + order))
    prime_checks = []
    for p in primes(edge, h + k):
        check(poly[0] % p and poly[1] % p**2 == 0 and poly[1] % p**3,
              "constant and linear terms")
        check(all(c % p**(2 * j) == 0 for j, c in enumerate(poly)), "all scaled terms")
        for degree in range(2, 7):
            field_poly = make_field_poly(degree, p)
            actual = norm_resultant(poly, field_poly)
            check(actual.denominator == 1 and actual == sylvester_resultant(poly, field_poly),
                  "actual nonmonic resultant")
            check(int(actual) % p, "unit resultant")
            roots = lift_roots(field_poly, p, [2 * i for i in range(degree)])
            values = [evaluate(poly, x) % p**3 for x in roots]
            for a, b in itertools.permutations(values, 2):
                scaled = (a * pow(b, -1, p**3) - 1) % p**3
                check(scaled and scaled % p**2 == 0, "quotient has exact valuation two")
            prime_checks.append({"p": p, "field_polynomial_ascending": field_poly,
                                 "signed_resultant": str(int(actual)),
                                 "lifted_values_mod_p_cubed": values})
    check(prime_checks, "nonempty prime interval")
    return {"order": order, "h": h, "k": k, "ascending_coefficients": list(map(str, poly)),
            "height": str(max(map(abs, poly))), "l1": str(sum(map(abs, poly))),
            "positive_G_interval": [lower, upper, str(dyadic)], "prime_checks": prime_checks}


def cubic_unit_orders():
    # In the real cyclic cubic with theta^3-3 theta+1=0, theta and theta-1 are units.
    field = [1, -3, 0, 1]
    check(abs(norm_resultant([0, 1], field)) == abs(norm_resultant([-1, 1], field)) == 1,
          "cubic units")
    unit = remainder(multiply([0, 1], [-1, 1]), field)
    checks = []
    for p in primes(10, 160):
        roots = [r for r in range(p) if evaluate(field, r) % p == 0]
        if len(roots) != 3:
            continue
        residues = [int(evaluate(unit, r)) % p for r in roots]
        for z, sign in [(30, -1), (60, 1), (84, -1), (120, 1), (210, -1)]:
            for residue in residues:
                if sign * pow(residue, z, p) % p != 1:
                    continue
                order = next(d for d in range(1, p) if pow(residue, d, p) == 1)
                check((p - 1) % order == (2 * z) % order == 0, "two order divisibilities")
                power = [1]
                for _ in range(order):
                    power = remainder(multiply(power, unit), field)
                power[0] -= 1
                norm = norm_resultant(power, field)
                check(norm != 0 and norm.denominator == 1 and int(norm) % p == 0,
                      "nonzero numerator norm")
                checks.append([p, int(residue), sign, z, order])
    check(len(checks) >= 10, "too few finite order checks")
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the certificate")
    args = parser.parse_args()
    lo, hi = enclosure(420)
    s = 2**400
    bounds = (Fraction((lo * s) // 1, s), Fraction(-((-hi * s) // 1), s))
    cases = [(1, 6, 25), (2, 30, 8), (3, 10, 32), (4, 39, 12)]
    records = [check_triangle(*case, bounds) for case in cases]
    controls = cubic_unit_orders()
    certificate = {"order_controls_in_real_cubic": controls, "primitive_pencils": records}
    path = HERE / "certificate.json"
    generated = json.dumps(certificate, indent=2) + "\n"
    if args.write:
        path.write_text(generated, encoding="utf-8")
    else:
        check(generated == path.read_text(encoding="utf-8"), "saved certificate")
    checks = [a for r in records for a in r["prime_checks"]]
    valuations = sum((len(a["field_polynomial_ascending"]) - 1)
                     * (len(a["field_polynomial_ascending"]) - 2) for a in checks)
    print(f"{len(records)} primitive pencils, {len(checks)} signed field norms, "
          f"{valuations} lifted conjugate quotients, {len(controls)} cubic unit orders")


if __name__ == "__main__":
    main()

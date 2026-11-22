"""Replay the source matrices and one exact quadratic control. Python 3.10+."""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import comb, gcd
from pathlib import Path

from base_matrices import base_certificate


def check(condition, message):
    if not condition:
        raise ValueError(message)


def control_linear_form(p, scale):
    # The convergents of sqrt(2)-1 begin 0/1, 1/2 and have partial quotient 2.
    a1, b1, a2, b2 = 0, 1, 1, 2
    while b1 < 2**(16 * p):
        a1, b1, a2, b2 = a2, b2, a1 + 2*a2, b1 + 2*b2
    det = a1*b2 - a2*b1
    check(abs(det) == 1, "Convergent pair is not unimodular")
    # (a,b) = (1,0) modulo scale and (0,1) modulo 3, so the shift z is zero.
    inverse = pow(scale, -1, 3)
    residue_a = 1 + scale * (-inverse % 3)
    residue_b = scale * inverse
    u = det * (residue_a*b2 - residue_b*a2) % (3*scale)
    v = det * (a1*residue_b - b1*residue_a) % (3*scale)
    a, b = u*a1 + v*a2, u*b1 + v*b2
    check((a % scale, b % scale, a % 3, b % 3) == (1, 0, 0, 1), "CRT failed")
    return a, b


def control_polynomial(p, scale, a, b):
    degree = 53 * p
    coeff = [comb(degree, j) * b**j * (-a)**(degree - j) for j in range(degree + 1)]
    quadratic = [1]
    for _ in range(p):
        product = [0] * (len(quadratic) + 2)
        for j, value in enumerate(quadratic):
            product[j] -= value
            product[j + 1] += 2 * value
            product[j + 2] += value
        quadratic = product
    for j, value in enumerate(quadratic):
        coeff[j] += 3 * scale**(2*p) * value
    content = gcd(*coeff)
    return [v // content for v in coeff], content


def evaluate(coeff, x):
    total = 0
    for v in reversed(coeff):
        total = total*x + v
    return total


def normalization_certificate():
    # h(Y) = Y-49, with index prime 5 and the other prime 7 in [5,10].
    scale = (5*7)**2
    raw = [-49, scale]
    content = gcd(*raw)
    factor = [v // content for v in raw]
    root = Fraction(1, 25)
    check(evaluate(factor, root) == 0 and factor == [-1, 25], "Boundary root mismatch")
    check(factor[1] % 25 == 0 and factor[1] % 49 != 0, "Lost the normalization control")
    return {
        "raw_ascending": raw, "content": content, "primitive_ascending": factor,
        "degree": 1, "height": max(map(abs, factor)), "length": sum(map(abs, factor)),
        "root": str(root), "interval_at_G": [str(evaluate(factor, Fraction(1, 2))),
                                            str(evaluate(factor, 1))],
    }


def quadratic_certificate(expanded=False):
    p = 5
    scale = (5*7)**2
    m = 53*p
    a, b = control_linear_form(p, scale)
    coeff, content = control_polynomial(p, scale, a, b)
    check(gcd(*coeff) == 1 and coeff[-1] > 0, "Primitive normalization failed")
    check(gcd(coeff[0], scale) == 1, "Constant coefficient is not a unit")
    check(all(v % scale**j == 0 for j, v in enumerate(coeff)), "Grading failed")
    check(coeff[-1] % 3 and coeff[0] % 9 and all(v % 3 == 0 for v in coeff[:-1]),
          "Eisenstein check failed")

    # A nonzero exact norm gives both nonvanishing and an upper error bound.
    norm = (a + b)**2 - 2*b*b
    check(a > 0 and b > 0 and norm != 0, "Invalid norm witness")
    # Horner in Z[X]/(X^2+2X-1), written in the basis (1,X).
    u, v = 0, 0
    for value in reversed(coeff):
        u, v = value + v, u - 2*v
    check(content**2 * (u*u - 2*u*v - v*v) == norm**m,
          "Resultant disagrees with direct reduction modulo the quadratic")
    radius = Fraction(1, 2**(278*p))
    linear_bound = Fraction(abs(norm), a + 2*b) + b*radius
    check(linear_bound < Fraction(1, 2**(4*p)), "Linear error bound failed")
    check(5*scale**2*radius < Fraction(1, 2**(112*p)), "Quadratic error bound failed")

    for x in (Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(1)):
        value = (b*x - a)**m + 3*(scale**2 * (x*x + 2*x - 1))**p
        check(evaluate(coeff, x) == value / content, "Expanded value mismatch")
    height_index = max(range(m + 1), key=lambda j: abs(coeff[j]))
    length = sum(map(abs, coeff))
    check(length == -evaluate(coeff, -1), "Compact length formula failed")
    low, high = evaluate(coeff, Fraction(1, 2)), evaluate(coeff, Fraction(1))
    check(0 < low < high, "Catalan control interval is not sign-separated")
    digest = sha256("\n".join(format(v, "x") for v in coeff).encode("ascii")).hexdigest()
    record = {
        "target_minimal_polynomial_ascending": [-1, 2, 1],
        "p": p, "B": scale, "m": m, "a": a, "b": b, "content": content,
        "coefficients_ascending": (
            "For 0 <= j <= m, c_j = (binom(m,j)*b^j*(-a)^(m-j) "
            "+ 3*B^(2p)*[X^j](X^2+2X-1)^p)/content"
        ),
        "coefficients_sha256_signed_hex_newline_joined": digest,
        "height": f"abs(c_{height_index})",
        "length": "((a+b)^m + 3*(2*B^2)^p)/content",
        "interval_at_G": ["((b/2-a)^m + 3*(B^2/4)^p)/content",
                          "((b-a)^m + 3*(2*B^2)^p)/content"],
        "norm_of_linear_form_at_target": norm,
        "signed_resultant_with_target_minimal_polynomial": "norm_of_linear_form_at_target^m/content^2",
        "control_radius": "2^(-278p)",
        "control_absolute_value_upper_bound": "2^(-110p^2)",
    }
    if expanded:
        record.update({
            "coefficients_hex": [hex(v) for v in coeff],
            "height_hex": hex(abs(coeff[height_index])),
            "length_hex": hex(length),
            "interval_at_G_hex_numerator_denominator": [
                [hex(x.numerator), hex(x.denominator)] for x in (low, high)
            ],
        })
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the compact exact certificate")
    parser.add_argument("--expand", action="store_true", help="print the expanded control in hexadecimal")
    args = parser.parse_args()
    if args.expand:
        print(json.dumps(quadratic_certificate(expanded=True), indent=2))
        return
    result = {"source_base": base_certificate(), "normalization_control": normalization_certificate(),
              "quadratic_control": quadratic_certificate()}
    if args.emit:
        print(json.dumps(result, indent=2))
        return
    saved = json.loads(Path(__file__).with_name("certificate.json").read_text(encoding="utf-8"))
    check(result == saved, "Replay differs from certificate.json")
    print("PASS: three base blocks at each of 997, 1009 and 1013")
    print("PASS: boundary root and prime divisibility after removing content")
    print("PASS: degree-265 primitive Eisenstein control, local grading and exact error bounds")
    print("PASS: compact fields and coefficient digest match certificate.json")


if __name__ == "__main__":
    main()

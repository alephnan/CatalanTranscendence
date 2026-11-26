"""Checks independent of the modular characteristic-polynomial reconstruction."""

from fractions import Fraction

from pencil import integer_pencil


def residue(x, p):
    return (x.numerator % p) * pow(x.denominator, -1, p) % p


def determinant_mod(matrix, p):
    rows = [[v % p for v in row] for row in matrix]
    det = 1
    for j in range(len(rows)):
        i = next((k for k in range(j, len(rows)) if rows[k][j]), None)
        if i is None:
            return 0
        if i != j:
            rows[i], rows[j] = rows[j], rows[i]
            det = -det
        pivot = rows[j]
        det = det * pivot[j] % p
        inverse = pow(pivot[j], -1, p)
        for row in rows[j + 1 :]:
            factor = row[j] * inverse % p
            row[j + 1 :] = [
                (x - factor * y) % p for x, y in zip(row[j + 1 :], pivot[j + 1 :])
            ]
    return det


def source_table():
    a, _, den = integer_pencil(1, auxiliary=True)
    outputs = []
    for epsilon in (0, 1, -1):
        matrix = [
            [(x + epsilon * y) * pow(den, -1, 101) % 101 for x, y in zip(u, v)]
            for u, v in zip(a, a[1:])
        ]
        outputs.append(determinant_mod(matrix, 101))
    # Products of the paper's Table 1 pivots. Its swap counts are 0, 2, 0.
    if outputs != [27, 50, 74]:
        raise ValueError("published mod-101 certificate mismatch")
    return outputs


def horner(coefficients, x, p):
    result = 0
    for c in reversed(coefficients):
        result = (x * result + c) % p
    return result


def direct_checks(index, coeffs, multiplier):
    # The auxiliary form has one scalar entry denominator for the whole pencil.
    a, b, den = integer_pencil(index, auxiliary=True)
    out = []
    for p in (65537, 1000003):
        scale = residue(multiplier, p) * pow(den, -48 * index, p) % p
        for x in (Fraction(-3), Fraction(1, 2), Fraction(2)):
            y = residue(x, p)
            matrix = [
                [u + y * v for u, v in zip(left, right)]
                for left, right in zip(a[:-1], b[:-1])
            ]
            independently = scale * determinant_mod(matrix, p) % p
            if independently != horner(coeffs, y, p):
                raise ValueError("held-out determinant mismatch")
            out.append([p, str(x), independently])
    return out


def polynomial_gcd(a, b, p):
    def trimmed(v):
        while v and v[-1] == 0:
            v.pop()
        return v

    a, b = trimmed([x % p for x in a]), trimmed([x % p for x in b])
    while b:
        inverse = pow(b[-1], -1, p)
        while len(a) >= len(b):
            offset = len(a) - len(b)
            factor = a[-1] * inverse % p
            for i, x in enumerate(b):
                a[i + offset] = (a[i + offset] - factor * x) % p
            trimmed(a)
        a, b = b, a
    return [v * pow(a[-1], -1, p) % p for v in a] if a else []

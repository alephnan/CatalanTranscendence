"""Reconstruct Litsey v7's 59-by-58 rational base matrix at N=1."""

from fractions import Fraction
from math import comb, gcd, lcm


def rational_moments(height):
    """Return the rational parts of the two mixed-moment arrays in §2.2."""
    moment = [Fraction(0)] * height
    moment[0] = 2
    minus = [Fraction(0)] * height
    plus = [Fraction(0)] * height
    minus[1] = 2
    for i in range(2, height):
        moment[i] = Fraction(i, i + 1) * moment[i - 2]
        minus[i] = ((i - 1) * minus[i - 2] + moment[i - 2] + moment[i - 1]) / Fraction(i)
        plus[i] = ((i - 2) * plus[i - 2] + Fraction(2, i - 1)) / (i - 1)

    first = [plus]
    for i in range(1, height):
        first.append([minus[i]] + [first[i - 1][j - 1] - Fraction(moment[i - 1], j)
                                   for j in range(1, height)])
    harmonic = [Fraction(0)]
    harmonic_two = [Fraction(0)]
    for i in range(1, height):
        harmonic.append(harmonic[-1] + Fraction(1, i))
        harmonic_two.append(harmonic_two[-1] + Fraction(1, i * i))
    second = [[-harmonic_two[i] if i == j else (harmonic[i] - harmonic[j]) / (i - j)
               for j in range(height)] for i in range(height)]
    return first, second


def chebyshev_rows(degree, first_linear):
    """Chebyshev coefficients in ascending powers, starting at degree zero."""
    rows = [[1], [0, first_linear]]
    for _ in range(2, degree + 1):
        row = [0] + [2 * value for value in rows[-1]]
        for i, value in enumerate(rows[-2]):
            row[i] -= value
        rows.append(row)
    return rows


def check_moment_boundaries(first):
    """Check both starts of every diagonal against the explicit finite sums in §2."""
    star = []
    for d in range(len(first)):
        central = Fraction(comb(2*(d//2), d//2), 4**(d//2))
        star.append(central if d % 2 == 0 else 1 / (d * central))
    for d, weight in enumerate(star):
        indices = range(2 - d % 2, d + 1, 2)
        if d % 2:
            minus = sum(Fraction(2, j) for j in indices)
        else:
            minus = sum(2 / (j * star[j])**2 for j in indices)
        if first[d][0] != weight * minus:
            raise ValueError(f"Closed minus boundary disagrees at {d}")
        if d + 1 < len(first):
            plus = sum(2 / (j*j * star[j]) for j in indices)
            if first[0][d + 1] != weight * plus:
                raise ValueError(f"Closed plus boundary disagrees at {d + 1}")


def row_form(chebyshev, shift, h):
    """Coefficients of (1-t)^h t^shift times the polynomial at 1/t."""
    coeff = {}
    for i, value in enumerate(chebyshev):
        for j in range(h + 1):
            power = shift - i + j
            coeff[power] = coeff.get(power, 0) + value * (-1)**j * comb(h, j)
    return [(i, value) for i, value in coeff.items() if value]


def base_matrix():
    n, b, q, g, h = 58, 9, 3, 5, 3
    columns = n + b + q
    shift = columns + g - 1
    first, second = rational_moments(shift + h + 1)
    check_moment_boundaries(first)
    cheb_t = chebyshev_rows(n - g, 1)
    cheb_u = chebyshev_rows(n - g - 1, 2)
    result = []
    # Row n is the auxiliary successor in Proposition 3.6.
    for r in range(n + 1):
        d = abs(r - g)
        row_p = row_form(cheb_t[d], shift, h)
        row_d = row_form(cheb_u[d - 1], shift, h) if d else []
        sign = 1 if r >= g else -1
        raw = [sum(value * first[i][j] for i, value in row_p)
               - Fraction(3 * sign, 2) * sum(value * second[i][j] for i, value in row_d)
               for j in range(b, columns)]
        result.append([sum((-1)**v * comb(q, v) * raw[k + v] for v in range(q + 1))
                       for k in range(n)])
    return result


def determinant_mod(matrix, prime):
    rows = [[value % prime for value in row] for row in matrix]
    det = 1
    for i in range(len(rows)):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            rows[pivot], rows[i] = rows[i], rows[pivot]
            det = -det
        top = rows[i]
        det = det * top[i] % prime
        inverse = pow(top[i], -1, prime)
        for row in rows[i + 1:]:
            factor = row[i] * inverse % prime
            if factor:
                for k in range(i + 1, len(row)):
                    row[k] = (row[k] - factor * top[k]) % prime
    return det


def rational_determinant(block, denominator):
    """Fraction-free elimination on the numerator rows of block/denominator."""
    rows = []
    scale = Fraction(1)
    for row in block:
        divisor = gcd(*row)
        if not divisor:
            return Fraction(0)
        rows.append([v // divisor for v in row])
        scale *= Fraction(divisor, denominator)
    previous = 1
    for i in range(len(rows) - 1):
        pivot = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != i:
            rows[pivot], rows[i] = rows[i], rows[pivot]
            scale = -scale
        top = rows[i]
        for row in rows[i + 1:]:
            for j in range(i + 1, len(row)):
                value = top[i] * row[j] - row[i] * top[j]
                row[j], remainder = divmod(value, previous)
                if remainder:
                    raise ArithmeticError("Inexact fraction-free elimination")
        previous = top[i]
    return scale * rows[-1][-1]


def base_certificate():
    matrix = base_matrix()
    denominator = lcm(*(v.denominator for row in matrix for v in row))
    integral = [[int(v * denominator) for v in row] for row in matrix]
    maximum = max(abs(v) for row in integral for v in row)
    primes = (997, 1009, 1013)
    residues = {str(prime): [] for prime in primes}
    determinants = []
    for sign in (0, 1, -1):
        block = [[a + sign * b for a, b in zip(row, successor)]
                 for row, successor in zip(integral, integral[1:])]
        exact = rational_determinant(block, denominator)
        determinants.append(exact)
        for prime in primes:
            value = (determinant_mod(block, prime)
                     * pow(denominator, -len(block), prime)) % prime
            if not value or (exact.denominator * value - exact.numerator) % prime:
                raise ValueError(f"Failed rational/modular comparison at {prime}")
            residues[str(prime)].append(value)
    if any(v and v % 997 == 0 for row in integral for v in row):
        raise ValueError("A nonzero base entry is a nonunit at the sample index 997")
    return {
        "base_shape": [len(matrix), len(matrix[0])],
        "common_denominator": denominator,
        "largest_absolute_cleared_entry": maximum,
        "rational_block_determinants_0_plus_minus_hex_num_den": [
            [hex(v.numerator), hex(v.denominator)] for v in determinants
        ],
        "block_determinants_in_order_0_plus_minus": residues,
        "all_nonzero_base_entries_are_units_at_997": True,
        "sufficient_index_prime_exceeds_two_to_power": max(
            9, denominator.bit_length(), maximum.bit_length(),
            *(v.numerator.bit_length() for v in determinants)
        ),
    }

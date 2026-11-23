"""Exact rational coefficients for the weighted Catalan triangle Hankel pencil."""

from fractions import Fraction
from math import comb, factorial, gcd, lcm, prod


def moment_pairs(last: int) -> list[tuple[Fraction, Fraction]]:
    """Return (a_m, b_m) for I_m = a_m + b_m G, for m from 0 through last."""
    rational = Fraction(0)
    pairs = [(rational, Fraction(1))]
    for m in range(1, last + 1):
        correction = Fraction(
            2 ** (2 * m - 2) * factorial(2 * m - 2) ** 2 * (6 * m - 1),
            factorial(4 * m - 3) * 4 * m * (4 * m - 1),
        )
        rational = Fraction(2 * m - 1, 2 * m) * rational - correction
        pairs.append((rational, Fraction(comb(2 * m, m), 4**m)))
    return pairs


def weighted_pairs(n: int, h: int, k: int) -> list[tuple[Fraction, Fraction]]:
    """Moments for the nonnegative weight t^h (1-t)^k."""
    if n < 1 or min(h, k) < 0:
        raise ValueError("n must be positive and both exponents nonnegative")
    raw = moment_pairs(2 * n - 2 + h + k)
    weights = [(-1)**j * comb(k, j) for j in range(k + 1)]
    return [
        tuple(sum(w * raw[m + h + j][i] for j, w in enumerate(weights)) for i in (0, 1))
        for m in range(2 * n - 1)
    ]


def hankel(values: list[Fraction], n: int) -> list[list[Fraction]]:
    return [values[i:i + n] for i in range(n)]


def determinant(rows: list[list[Fraction]]) -> Fraction:
    """Clear one denominator per row, then apply pivoted Bareiss elimination."""
    scales = [lcm(*(x.denominator for x in row)) for row in rows]
    matrix = [[int(x * d) for x in row] for row, d in zip(rows, scales)]
    n = len(rows)
    previous, sign = 1, 1
    for i in range(n - 1):
        if not matrix[i][i]:
            swap = next((j for j in range(i + 1, n) if matrix[j][i]), None)
            if swap is None:
                return Fraction(0)
            matrix[i], matrix[swap] = matrix[swap], matrix[i]
            sign = -sign
        pivot = matrix[i][i]
        for j in range(i + 1, n):
            for col in range(i + 1, n):
                numerator = pivot * matrix[j][col] - matrix[j][i] * matrix[i][col]
                quotient, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError("Bareiss division was not exact")
                matrix[j][col] = quotient
        previous = pivot
    return Fraction(sign * matrix[-1][-1], prod(scales))


def pencil_value(pairs: list[tuple[Fraction, Fraction]], n: int, x: Fraction) -> Fraction:
    return determinant(hankel([a + b * x for a, b in pairs], n))


def primitive_polynomial(pairs: list[tuple[Fraction, Fraction]], n: int) -> list[int]:
    """Interpolate the degree-n pencil in ascending powers and remove its content."""
    differences = [pencil_value(pairs, n, Fraction(x)) for x in range(n + 1)]
    coefficients = [Fraction(0) for _ in range(n + 1)]
    falling = [1]
    for j in range(n + 1):
        weight = differences[0] / factorial(j)
        for i, term in enumerate(falling):
            coefficients[i] += weight * term
        differences = [right - left for left, right in zip(differences, differences[1:])]
        falling = [a - j * b for a, b in zip([0] + falling, falling + [0])]
    denominator = lcm(*(value.denominator for value in coefficients))
    integers = [int(value * denominator) for value in coefficients]
    content = gcd(*integers)
    if integers[-1] <= 0:
        raise ArithmeticError("leading Gram determinant must be positive")
    return [value // content for value in integers]

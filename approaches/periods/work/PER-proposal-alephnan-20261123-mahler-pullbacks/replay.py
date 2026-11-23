"""Replay exact Taylor, monodromy and paperfolding checks for the Catalan germ."""

from fractions import Fraction
from math import ceil, comb, floor, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import Interval, enclosure


def taylor_check(reference: Interval) -> list[str]:
    terms = 160
    real, imag = 1, 0
    log_sum = Fraction(0)
    partial = Fraction(0)
    for n in range(1, terms + 1):
        real, imag = real - imag, real + imag  # (1+i)^n
        log_sum += Fraction(imag, n)
        coefficient = log_sum / n
        composed = sum(
            Fraction((-1)**r * comb(n - 1, 2 * r), (2 * r + 1)**2)
            for r in range((n - 1) // 2 + 1)
        )
        if coefficient != composed:
            raise ArithmeticError(f"Taylor coefficient mismatch at n={n}")
        partial += coefficient / 2**n

    error = Fraction(3, 2**(terms // 2))
    low, high = partial - error, partial + error
    reference_low, reference_high = reference
    if not low < reference_low < reference_high < high:
        raise ArithmeticError("Taylor interval does not contain the ENC-0001 interval")
    grid = 10**22
    return [
        f"Taylor coefficients compared by two formulas: n=1..{terms}",
        f"Partial sum at 1/2: {partial}",
        f"Strict absolute tail bound: {error}",
        f"Outward interval: {floor(low * grid)}/{grid} < G < {ceil(high * grid)}/{grid}",
        "ENC-0001 (offset=0, terms=96) lies strictly inside the unrounded interval.",
    ]


def divide_monic(poly: list[int], factor: list[int]) -> tuple[list[int], list[int]]:
    """Integer quotient and remainder, with coefficients in ascending order."""
    remainder = poly.copy()
    quotient = [0] * max(0, len(poly) - len(factor) + 1)
    for shift in reversed(range(len(quotient))):
        coefficient = remainder[shift + len(factor) - 1]
        quotient[shift] = coefficient
        for index, value in enumerate(factor):
            remainder[shift + index] -= coefficient * value
    return quotient, remainder[:len(factor) - 1]


def cyclotomics(limit: int) -> dict[int, list[int]]:
    factors = {}
    for n in range(1, limit + 1):
        poly = [-1] + [0] * (n - 1) + [1]  # z^n - 1
        for divisor, factor in factors.items():
            if n % divisor == 0:
                poly, remainder = divide_monic(poly, factor)
                if any(remainder):
                    raise ArithmeticError(f"inexact cyclotomic division at {n}, {divisor}")
        factors[n] = poly
    return factors


def multiplicity(poly: list[int], factor: list[int]) -> int:
    order = 0
    while len(poly) >= len(factor):
        quotient, remainder = divide_monic(poly, factor)
        if any(remainder):
            break
        poly = quotient
        order += 1
    return order


def translations_check() -> list[str]:
    powers = (1, 2, 3, 4, 6, 12)
    factors = cyclotomics(4 * max(powers))
    matrix = []
    for h in powers:
        row = []
        for m in powers:
            # 1 +/- i R(z^m) after clearing their common denominator.
            numerator = [0] * (6 * m + 1)
            numerator[::2 * m] = [1, -3, 3, -1]
            denominator = numerator.copy()
            denominator[2 * m], denominator[6 * m] = 3, 1
            factor = factors[4 * h]
            order = multiplicity(numerator, factor) - multiplicity(denominator, factor)
            ratio, remainder = divmod(m, h)
            expected = 0 if remainder else 3 * (-1)**ratio
            if order != expected:
                raise ArithmeticError(f"divisor order mismatch at h={h}, m={m}")
            row.append(2 * m * order)
        matrix.append(row)

    # The checked formula gives zero below the diagonal, in increasing powers.
    determinant = prod(row[j] for j, row in enumerate(matrix))
    if determinant != prod(-6 * m for m in powers):
        raise ArithmeticError("translation minor has the wrong diagonal")
    return [
        f"Translation matrix divided by 2*pi^2*i, rows h and columns m: {powers}",
        *(" ".join(map(str, row)) for row in matrix),
        f"Determinant: {determinant}",
    ]


def paperfolding_check(reference: Interval) -> list[str]:
    limit = 256
    signs = [0]
    weighted = [Fraction(0)]
    for n in range(1, limit + 1):
        odd = n
        while odd % 2 == 0:
            odd //= 2
        sign = 1 if odd % 4 == 1 else -1
        signs.append(sign)
        weighted.append(Fraction(sign, n**2))
        chi = (0, 1, 0, -1)[n % 4]
        even_sign = signs[n // 2] if n % 2 == 0 else 0
        even_weight = weighted[n // 2] / 4 if n % 2 == 0 else 0
        if signs[n] - even_sign != chi or weighted[n] - even_weight != Fraction(chi, n**2):
            raise ArithmeticError(f"paperfolding coefficient mismatch at n={n}")

    partial = sum(weighted)
    tail = Fraction(1, limit)  # sum_{n>N} 1/n^2 < integral_N^infty dx/x^2
    low, high = reference
    if not partial - tail < 4 * low / 3 < 4 * high / 3 < partial + tail:
        raise ArithmeticError("weighted paperfolding sum disagrees with 4G/3")
    return [
        f"Paperfolding equations for U and V: all coefficients n=1..{limit} agree.",
        f"Weighted sum through {limit} with error < 1/{limit} contains 4/3 times ENC-0001.",
    ]


def report() -> str:
    reference = enclosure(96)
    sections = [taylor_check(reference), translations_check(), paperfolding_check(reference)]
    return "\n\n".join("\n".join(lines) for lines in sections) + "\n"


if __name__ == "__main__":
    actual = report()
    if actual != (HERE / "certificate.txt").read_text(encoding="utf-8"):
        raise SystemExit("Replay differs from certificate.txt")
    print(actual, end="")

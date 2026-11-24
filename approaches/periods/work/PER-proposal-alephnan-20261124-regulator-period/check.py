"""Exact arithmetic checks for the comparison matrix, without numerical periods."""

from fractions import Fraction
from itertools import product


def multiply(left, right):
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*right)]
            for row in left]


def matrix_formula():
    # Clearing a single delta in P^(-1) * B * P and in its claimed
    # entry formula leaves degree at most 2 in each variable.
    checks = 0
    for row, col in product(range(2), repeat=2):
        betti = [[int((r, c) == (row, col)) for c in range(2)] for r in range(2)]
        (a, b), (c, d) = betti
        for x, delta in product(map(Fraction, (-2, 0, 3)), map(Fraction, (-3, 1, 5))):
            period = [[1, x], [0, delta]]
            inverse = [[1, -x / delta], [0, 1 / delta]]
            actual = multiply(multiply(inverse, betti), period)
            formula = [[a - c * x / delta, (a - d) * x + b * delta - c * x**2 / delta],
                       [c / delta, d + c * x / delta]]
            assert formula == actual
            checks += 1
    return checks


def rational_rank(columns):
    matrix = [list(map(Fraction, row)) for row in zip(*columns)]
    rank = 0
    for col in range(len(columns)):
        pivot = next((r for r in range(rank, len(matrix)) if matrix[r][col]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for r in range(rank + 1, len(matrix)):
            factor = matrix[r][col] / matrix[rank][col]
            matrix[r] = [a - factor * b for a, b in zip(matrix[r], matrix[rank])]
        rank += 1
    return rank


def hom_dimension(power, algebraic_betti):
    # The variables u and v are Betti entries. Test when u*T^power - 2i*v*T^2
    # has no positive powers in Q(i)[T]. Each column corresponds to a
    # Q-basis direction for u or v. T is formal throughout.
    degrees = range(1, max(power, 2) + 1)
    columns = []
    for coordinate in ("u", "v"):
        for real, imag in ((1, 0), (0, 1)) if algebraic_betti else ((1, 0),):
            column = []
            for degree in degrees:
                if coordinate == "u" and degree == power:
                    column.extend((real, imag))
                elif coordinate == "v" and degree == 2:
                    column.extend((2 * imag, -2 * real))
                else:
                    column.extend((0, 0))
            columns.append(column)
    return len(columns) - rational_rank(columns)


if __name__ == "__main__":
    print(f"matrix units and interpolation grid: {matrix_formula()} exact evaluations")
    for power, expected in [(0, (1, 2)), (2, (0, 2)), (4, (0, 0))]:
        dimensions = tuple(hom_dimension(power, mode) for mode in (False, True))
        assert dimensions == expected
        print(f"x=T^{power}, delta=-2i*T^2: Q-dim Hom for Betti Q, Q(i) = {dimensions}")

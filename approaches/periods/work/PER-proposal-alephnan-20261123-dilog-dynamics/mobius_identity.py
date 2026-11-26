"""Exact Möbius divisor columns and the mixed Bloch–Wigner identity."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd

from rational_rank import rank


# Coefficients of the integral relation and h(u)=(a*u+b)/(c*u+d).
IDENTITY = (
    (1, (1, 0, 0, 1)),
    (-1, (1, -1, 0, 1)),
    (1, (1, 0, 0, 2)),
    (-1, (1, 1, 0, 1)),
    (-1, (3, 0, 0, 1)),
    (1, (3, -1, 0, 1)),
    (-1, (3, 0, 0, 2)),
    (1, (3, 1, 0, 1)),
    (-1, (3, -2, 0, 1)),
    (-1, (3, 2, 0, 1)),
    (1, (1, 0, -2, 2)),
    (1, (1, 0, 2, 2)),
)

# The right side of the claimed identity for G, written as D(z).
GAUSSIAN_VALUES = (
    (1, (0, Fraction(1, 3))),
    (1, (3, 6)),
    (1, (2, 2)),
    (-1, (3, 1)),
    (-1, (2, 1)),
)


def primitive(vector):
    sign = 1 if next(x for x in vector if x) > 0 else -1
    divisor = gcd(*vector)
    return tuple(sign * x // divisor for x in vector)


def mobius_symbol(matrix):
    """Orders of h and (1-h)/(1+h), including infinity in homogeneous coordinates."""
    a, b, c, d = matrix
    zero, pole, plus, minus = map(primitive, ((-b, a), (-d, c), (d-b, a-c), (-b-d, a+c)))
    column = {}
    for p, q, value in ((zero, plus, 1), (zero, minus, -1), (pole, plus, -1), (pole, minus, 1)):
        if p < q:
            column[p, q] = value
        else:
            column[q, p] = -value
    return column


def sparse_rank(columns):
    basis = {}
    for original in columns:
        column = original.copy()
        while column:
            pivot = min(column)
            coefficient = column[pivot]
            if pivot not in basis:
                basis[pivot] = {k: Fraction(v, coefficient) for k, v in column.items()}
                break
            for k, v in basis[pivot].items():
                column[k] = column.get(k, 0) - coefficient * v
                if not column[k]:
                    del column[k]
    return len(basis)


def box_counts(height):
    maps = set()
    for a, b, c, d in product(range(-height, height + 1), repeat=4):
        if a * d != b * c:
            maps.add(primitive((a, b, c, d)))
    classes = {}
    for matrix in sorted(maps):
        column = mobius_symbol(matrix)
        sign = column[min(column)]
        key = tuple(sorted((pair, value * sign) for pair, value in column.items()))
        classes.setdefault(key, column)
    return len(maps), len(classes), sparse_rank(classes.values())


def reciprocal(w):
    x, y = w
    squared = x * x + y * y
    return Fraction(x, squared), Fraction(-y, squared)


def folded(w):
    """Canonical representative and D-sign under reflection, inversion and conjugation."""
    if not w[1]:
        raise ValueError("This specialization uses only nonreal arguments.")
    signs = {w: 1}
    pending = [w]
    while pending:
        z = pending.pop()
        x, y = z
        for transformed in ((1 - x, -y), reciprocal(z), (x, -y)):
            sign = -signs[z]
            if transformed not in signs:
                signs[transformed] = sign
                pending.append(transformed)
            elif signs[transformed] != sign:
                raise ArithmeticError("Inconsistent Bloch–Wigner symmetry sign.")
    representative = min(signs)
    return representative, signs[representative]


def folded_sum(terms):
    result = defaultdict(Fraction)
    for weight, value in terms:
        representative, sign = folded(value)
        result[representative] += sign * weight
    return {point: coefficient for point, coefficient in result.items() if coefficient}


def signed_minor(symbols):
    """Determinant on the eleven oriented finite rows displayed in gaussian-identity.md."""
    third = Fraction(1, 3)
    pairs = [
        (-2, -1), (-2, 0), (-1, -2*third), (-1, 0), (-2*third, -third),
        (-2*third, 0), (-third, 0), (0, third), (0, 2*third), (0, 1), (third, 2*third),
    ]
    matrix = []
    for x, y in pairs:
        p = primitive((x.numerator, x.denominator))
        q = primitive((y.numerator, y.denominator))
        matrix.append([Fraction(col.get((p, q), -col.get((q, p), 0))) for col in symbols[:11]])
    determinant = Fraction(1)
    for j in range(len(matrix)):
        pivot = next((i for i in range(j, len(matrix)) if matrix[i][j]), None)
        if pivot is None:
            return 0
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            determinant = -determinant
        diagonal = matrix[j][j]
        determinant *= diagonal
        for i in range(j + 1, len(matrix)):
            factor = matrix[i][j] / diagonal
            for k in range(j, len(matrix)):
                matrix[i][k] -= factor * matrix[j][k]
    return determinant



def verify_identity():
    symbols = [mobius_symbol(m) for _, m in IDENTITY]
    if signed_minor(symbols) != -1:
        raise AssertionError("The first eleven columns must have oriented minor -1.")
    pairs = sorted(set().union(*symbols))
    columns = [[column.get(pair, 0) for pair in pairs] for column in symbols]
    weights = [weight for weight, _ in IDENTITY]
    if rank(columns) != 11 or any(sum(w * x for w, x in zip(weights, row)) for row in zip(*columns)):
        raise AssertionError("Expected a unique dependence with all twelve weights nonzero.")

    terms = []
    for weight, (a, b, c, d) in IDENTITY:
        # At u=2i, use V(i*h)=D(-h)-D(h).
        denominator = d * d + 4 * c * c
        x = Fraction(b * d + 4 * a * c, denominator)
        y = Fraction(2 * (a * d - b * c), denominator)
        terms.extend(((weight, (-x, -y)), (-weight, (x, y))))
    # The raw specialization is twice (right side minus G).
    expected = [(2 * w, z) for w, z in GAUSSIAN_VALUES] + [(-2, (0, 1))]
    if folded_sum(terms) != folded_sum(expected):
        raise AssertionError("Gaussian specialization differs after exact dilogarithm symmetries.")

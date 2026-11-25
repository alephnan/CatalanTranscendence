"""Exact jet-image indices for two centered projections of the delayed system."""

import argparse
from fractions import Fraction
from math import comb


def product(left, right, size):
    return [
        sum(left[j] * right[r - j] for j in range(r + 1))
        for r in range(size)
    ]


def translate_monomial(degree, size):
    return [
        (-1) ** (degree - r) * comb(degree, r) if r <= degree else 0
        for r in range(size)
    ]


def shift(series, amount):
    return [0] * amount + series[:len(series) - amount]


def jet_columns(n, order):
    catalan = [Fraction(1)]
    for r in range(1, order):
        catalan.append(sum(
            Fraction((-1) ** j * comb(r - 1, j - 1), 2 ** r * (2 * j + 1) ** 2)
            for j in range(1, r + 1)
        ))
    auxiliary = [Fraction(0)] * order
    for j in range(1, (order - 1) // 6 + 1):
        for i in range(min(j, order - 1 - 6 * j) + 1):
            auxiliary[6 * j + i] += Fraction((-1) ** i * comb(j, i), j ** 3)
    constant = [1] + [0] * (order - 1)
    functions = [constant, auxiliary, catalan, product(catalan, auxiliary, order)]
    columns = [
        product(translate_monomial(i, order), function, order)
        for function in functions for i in range(n + 1)
    ]
    return columns, catalan


def independent_columns(columns):
    """Select actual coordinate columns by elimination over the rationals."""
    basis = {}
    indices = []
    for index, column in enumerate(columns):
        vector = [Fraction(x) for x in column]
        for pivot, row in sorted(basis.items()):
            factor = vector[pivot]
            if factor:
                vector = [x - factor * y for x, y in zip(vector, row)]
        pivot = next((i for i, x in enumerate(vector) if x), None)
        if pivot is not None:
            factor = vector[pivot]
            basis[pivot] = [x / factor for x in vector]
            indices.append(index)
    return indices


def local_residue(value, p, modulus):
    value = Fraction(value)
    assert value.denominator % p
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def index_valuation(columns, p):
    """Valuation of the integral image after applying the common factor p²."""
    modulus = p ** 32
    rows = [
        [local_residue(p * p * value, p, modulus) for value in row]
        for row in zip(*columns)
    ]
    valuation = 0
    while rows:
        position = next(
            ((i, j) for i, row in enumerate(rows)
             for j, value in enumerate(row) if value % p),
            None,
        )
        if position is None:
            assert modulus > p, "increase the common p-adic precision"
            valuation += len(rows)
            modulus //= p
            rows = [[x // p for x in row] for row in rows]
            continue
        i, j = position
        rows[0], rows[i] = rows[i], rows[0]
        pivot = rows[0]
        inverse = pow(pivot[j], -1, modulus)
        smaller = []
        for row in rows[1:]:
            factor = row[j] * inverse % modulus
            smaller.append([
                (x - factor * y) % modulus
                for h, (x, y) in enumerate(zip(row, pivot)) if h != j
            ])
        rows = smaller
    return valuation


def verify_congruences(p, size, count, restricted, catalan):
    ell = (p - 1) // 2
    end = ell + count
    assert end <= size
    modulus = p * p
    for column in restricted:
        assert all(local_residue(modulus * x, p, modulus) == 0 for x in column[ell:end])
    for j in range(count):
        column = shift(catalan, j)
        assert local_residue(modulus * column[ell + j], p, modulus) % p
        assert all(local_residue(modulus * x, p, modulus) == 0 for x in column[ell:ell + j])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Use Python without optimization to run the exact checks.")
    n, order = 12, 19
    t = order - n - 1
    k = n + 1 - t
    columns, catalan = jet_columns(n, order)
    all_u = columns[:2 * (n + 1)]
    axes = [all_u[i] for i in independent_columns(all_u)]
    mixed = columns[:n + 1] + [
        shift(product(translate_monomial(j, order), catalan, order), k)
        for j in range(t)
    ]
    assert len(axes) == len(mixed) == len(independent_columns(mixed)) == order
    primes = (7, 11, 13, 17, 19, 23, 29, 31, 37)
    actual = []
    for p in primes:
        image = index_valuation(columns, p)
        values = []
        for restricted, width in ((mixed, k), (axes, n + 1)):
            count = min(width, order - (p - 1) // 2)
            verify_congruences(p, order, count, restricted, catalan)
            # The projected index equals [A(Z^D):A(S)] by the quotient map.
            index = index_valuation(restricted, p) - image
            assert index >= 2 * count
            values.append(index)
        actual.append(tuple(values))
    expected = [(22, 32), (18, 28), (14, 26), (14, 22), (14, 20),
                (14, 16), (10, 10), (8, 8), (2, 2)]
    if args.check:
        assert actual == expected
    print("n=12, M=19, N=6, A=1, w=3. Both rational pivot ranks are 19.")
    print("p: mixed projected-index valuation, all-U projected-index valuation")
    for p, pair in zip(primes, actual):
        print(f"{p}: {pair[0]}, {pair[1]}")


if __name__ == "__main__":
    main()

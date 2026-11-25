"""Exact finite checks for the ordered monodromy and five-term calculations."""

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path


def rank(rows):
    matrix = [list(map(Q, row)) for row in rows]
    used = 0
    for column in range(len(matrix[0])):
        pivot = next((i for i in range(used, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[used], matrix[pivot] = matrix[pivot], matrix[used]
        scalar = matrix[used][column]
        matrix[used] = [value / scalar for value in matrix[used]]
        for i in range(used + 1, len(matrix)):
            scalar = matrix[i][column]
            if scalar:
                matrix[i] = [u - scalar * v for u, v in zip(matrix[i], matrix[used])]
        used += 1
        if used == len(matrix):
            break
    return used


def tensor_rank(residues, length):
    words = list(product(range(len(residues[0])), repeat=length))
    rows = []
    for loops in product(residues, repeat=length):
        rows.append([prod(loop[index] for loop, index in zip(loops, reversed(word)))
                     for word in words])
    return rank(rows)


def conjugate(letter):
    return {"t": "t", "u": "U", "U": "u", "v": "V", "V": "v"}[letter]


def bloch_words(input_logs, complement_logs, leading_log):
    """Return coefficients of 2i D(z). Length-one entries are in units of log 2."""
    reflected_input = {conjugate(k): n for k, n in input_logs.items()}
    reflected_complement = {conjugate(k): n for k, n in complement_logs.items()}
    words = defaultdict(Q)
    # Li2(z) minus its reflected conjugate. Outer integration is dlog(z).
    for sign, u, v in ((-1, input_logs, complement_logs),
                       (1, reflected_input, reflected_complement)):
        for a, na in u.items():
            for b, nb in v.items():
                words[a, b] += sign * na * nb
    # log|z| times (log(1-z) minus its reflected conjugate).
    for sign, values in ((1, complement_logs), (-1, reflected_complement)):
        for b, nb in values.items():
            words[b,] += leading_log * sign * nb
            for logs in (input_logs, reflected_input):
                for a, na in logs.items():
                    weight = Q(sign * na * nb, 2)
                    words[a, b] += weight
                    words[b, a] += weight
    return {word: value for word, value in words.items() if value}


def report():
    # On y²=x(x-1)(x-2), divisors of x, x-1 and x-2 have order 2
    # at the corresponding branch point and order -2 at infinity.
    # The independent multiplicative letters here are x(x-1), (x-1)(x-2),
    # and (x-2)x. Select the loops above 0, 1 and infinity.
    elliptic_residues = [(2, 0, 2), (2, 2, 0), (-4, -4, -4)]
    ranks = [tensor_rank(elliptic_residues, k) for k in (1, 2, 3)]
    assert ranks == [3, 9, 27]
    # A fourth letter y gives a dependent set for x, x-1, x-2, y.
    unsaturated = [(2, 0, 0, 1), (0, 2, 0, 1), (0, 0, 2, 1), (-2, -2, -2, -3)]
    assert rank(unsaturated) == 3
    assert all(sum(row[:3]) == 2 * row[3] for row in unsaturated)
    # Take z=(1+i)t. The letters u=1-z and v=1+z have leading term 1.
    # For z/(1+z), the complementary letter is 1/(1+z).
    original = bloch_words({"t": 1}, {"u": 1}, Q(1, 2))
    first = bloch_words({"t": 1, "v": -1}, {"v": -1}, Q(1, 2))
    second = bloch_words({"t": 2}, {"u": 1, "v": 1}, Q(1))
    assert all(data and () not in data for data in (original, first, second))
    for word in original.keys() | first.keys() | second.keys():
        assert original.get(word, 0) == first.get(word, 0) + Q(second.get(word, 0), 2)
    assert any(len(word) == 1 for word in original) and any(len(word) == 2 for word in original)
    return ("Ordered monodromy tensor ranks on the elliptic example, lengths 1, 2, 3: "
            + ", ".join(map(str, ranks)) + "\n"
            "Four original elliptic letters: divisor rank 3; twice div(y) equals the other three summed.\n"
            "Gaussian five-term specialization z=(1+i)t: three nonzero word expansions, "
            "each with zero empty term.\n"
            "D(z)-D(z/(1+z))-D(z^2)/2: every length-one and length-two coefficient cancels.\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = report()
    if args.check and output != Path(__file__).with_name("output.txt").read_text(encoding="utf-8"):
        raise SystemExit("the exact replay differs from output.txt")
    print(output, end="")

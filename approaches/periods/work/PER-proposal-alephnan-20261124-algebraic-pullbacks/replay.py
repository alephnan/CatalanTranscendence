"""Exact small controls for the Catalan pullback classification."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path


# Put t=i*z. The points above t=0,infinity,i,-i become 0,infinity,1,-1.
INF = None
MARKS = (Fraction(0), INF, Fraction(1), Fraction(-1))


def canonical(matrix):
    divisor = gcd(*matrix)
    if next(entry for entry in matrix if entry) < 0:
        divisor = -divisor
    return tuple(entry // divisor for entry in matrix)


def compose(first, second):
    a, b, c, d = first
    e, f, g, h = second
    return canonical((a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h))


def evaluate(matrix, point):
    a, b, c, d = matrix
    if point is INF:
        return Fraction(a, c) if c else INF
    denominator = c*point + d
    return (a*point + b)/denominator if denominator else INF


def wedge(matrix):
    """Return coefficients relative to ordered pairs on a common point set."""
    a, b, c, d = matrix
    inverse = (d, -b, -c, a)
    zero, pole, plus, minus = [evaluate(inverse, point) for point in MARKS]
    div_z = {zero: 1, pole: -1}
    div_u = {plus: 1, minus: -1}
    support = sorted(set(div_z) | set(div_u), key=lambda v: (v is INF, v or 0))
    output = {}
    for x, y in combinations(support, 2):
        coefficient = div_u.get(x, 0)*div_z.get(y, 0) - div_u.get(y, 0)*div_z.get(x, 0)
        if coefficient:
            output[x, y] = coefficient
    return output


def mobius_check():
    identity = (1, 0, 0, 1)
    diagonal = [identity, (1, 0, 0, -1), (0, 1, 1, 0), (0, 1, -1, 0)]
    swap = (-1, 1, 1, 1)
    exceptional = {canonical(g) for g in diagonal} | {compose(swap, g) for g in diagonal}
    base = wedge(identity)
    negated = {pair: -value for pair, value in base.items()}
    matrices = {
        canonical((a,b,c,d))
        for a,b,c,d in product(range(-3,4), repeat=4) if a*d != b*c
    }
    actual = {g for g in matrices if wedge(g) in (base, negated)}
    assert actual == exceptional and len(actual) == 8
    return len(matrices), sum(wedge(g) == base for g in exceptional)


def distribution_check(m):
    """Coordinates of div U(zeta*t) on the 4m-th roots of unity."""
    columns = []
    for j in range(m):
        column = [0]*(4*m)
        column[(m-4*j) % (4*m)] = 1
        column[(3*m-4*j) % (4*m)] = -1
        columns.append(column)
    # Each column has a row that vanishes on all the other columns.
    assert all(sum(abs(col[row]) for col in columns) == 1
               for row in range(4*m) if row % 2)
    sign = (-1)**((m-1)//2)
    for row in range(4*m):
        direct = 1 if row % 4 == 1 else (-1 if row % 4 == 3 else 0)
        assert direct == sign * sum(col[row] for col in columns)
    for exponent in range(1, 151, 2):
        filtered = 0
        if exponent % m == 0:
            filtered = m*m*sign * Fraction((-1)**((exponent-1)//2), exponent**2)
        quotient, remainder = divmod(exponent, m)
        coefficient = 0 if remainder else Fraction((-1)**((quotient-1)//2), quotient**2)
        assert filtered == coefficient


def centered_check(m):
    """Check the coordinate polynomials and their primitive normalization."""
    numerator = [comb(m, j) if j % 2 else 0 for j in range(m+1)]
    denominator = [comb(m, j) if not j % 2 else 0 for j in range(m+1)]
    assert sum(numerator) == sum(denominator) == 2**(m-1)
    assert numerator[0] == 0 and denominator[0] == 1
    for y in (Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 3)):
        num = sum(c*y**j for j, c in enumerate(numerator))
        den = sum(c*y**j for j, c in enumerate(denominator))
        u = 1+y
        assert 1+num/den == 2*u**m / (u**m+(2-u)**m)


def certificate():
    count, positive = mobius_check()
    odd_indices = range(3, 26, 2)
    for m in odd_indices:
        distribution_check(m)
        centered_check(m)
    # Equality in (5) for three identical arithmetic progressions.
    roots = range(60)
    sums = {a+b+c for a in roots for b in roots for c in roots}
    assert len(sums) == 1 + 3*(60-1)
    # Cuts with genuinely distinct, unequal sets test the direction of the bound.
    mixed = ({-1, 0, 4}, {2, 7}, {-3, 0, 5, 9})
    assert len({sum(p) for p in product(*mixed)}) >= 1+sum(len(s)-1 for s in mixed)
    return (
        f"primitive rational Mobius matrices tested (entry height <=3): {count}\n"
        f"proportional wedges: 8; positive: {positive}; negative: {8-positive}\n"
        "odd distribution: m=3,5,...,25, exact wedge ranks m; "
        "900 filtered coefficients and 48 centered coordinate evaluations\n"
        "all-root test: 3 copies of 60 equally spaced roots give exactly 178 sums\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = certificate()
    if args.check and result != Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8"):
        raise SystemExit("certificate differs")
    print(result, end="")

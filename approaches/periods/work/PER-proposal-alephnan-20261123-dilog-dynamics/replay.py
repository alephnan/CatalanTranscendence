"""Replay the functional-equation checks using only exact integers and fractions."""

import argparse
from fractions import Fraction
from itertools import combinations, permutations, product, zip_longest
from pathlib import Path

from mobius_identity import box_counts, verify_identity
from rational_rank import rank, symbol_columns
from regulator_check import verify_gaussian_value


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def bracket(p, q):
    return p[0] * q[1] - p[1] * q[0]


def marked_symmetries():
    # Coordinate u=z/i. The marked points 0,infinity,1,-1 are now rational.
    marks = ((0, 1), (1, 0), (1, 1), (-1, 1))
    identity = ((0, 1), (1,))
    maps = []
    signs = []
    for zero, infinity, one, minus_one in permutations(marks):
        # Fix the images of 0, infinity and 1. The fourth is a genuine test.
        first = bracket(one, zero)
        second = bracket(infinity, one)
        a, c = (first * value for value in infinity)
        b, d = (second * value for value in zero)
        candidate = ((b, a), (d, c))
        columns = symbol_columns([identity, candidate])
        preserves_marks = bracket((b - a, d - c), minus_one) == 0
        require(rank(columns) == (1 if preserves_marks else 2), "Möbius rank")
        if preserves_marks:
            # i*h(-i) has real part det/(c*c+d*d), imaginary part (a*c+b*d)/(...).
            sign = Fraction(a * d - b * c, c * c + d * d)
            require(a * c + b * d == 0 and sign in (-1, 1), "endpoint image")
            require(all(y == sign * x for x, y in zip(*columns)), "symbol orientation")
            maps.append(candidate)
            signs.append(sign)
    require(len(maps) == 8 and signs.count(1) == 4, "expected eight symmetries")
    columns = symbol_columns(maps)
    require(rank(columns) == 1, "combined symmetry rank")
    # At the four marked u-values all images give imaginary arguments or infinity.
    # At u=-i,+i the signs are opposite, since all h have real coefficients.
    endpoint_rows = [[0] * len(maps) for _ in marks] + [signs, [-x for x in signs]]
    pairs = 0
    for start, stop in combinations(endpoint_rows, 2):
        augmented = [col + [y - x] for col, x, y in zip(columns, start, stop)]
        require(rank(augmented) == 1, "signed endpoint row")
        pairs += 1
    return maps, signs, pairs


def loop_product(left, right):
    # Composition on germs, with the logarithm increments measured in 2*pi*i.
    a, b, h = left
    d, e, k = right
    return a + d, b + e, h + k + a * e


def loop_inverse(loop):
    a, b, h = loop
    return -a, -b, a * b - h


def translated_loops():
    checked = 0
    for a, b, d, e in product(range(-2, 3), repeat=4):
        p = (a, b, a * a - 3 * b + 5)
        q = (d, e, d + 2 * e + 7)
        commutator = loop_product(loop_product(p, q), loop_product(loop_inverse(p), loop_inverse(q)))
        require(commutator == (0, 0, a * e - b * d), "commutator sign or constant")
        checked += 1
    return checked


def signed_i_fiber(phase):
    phase %= 1
    if phase == Fraction(1, 4):
        return 1
    if phase == Fraction(3, 4):
        return -1
    return 0


def compose_mobius(matrix, rational_map):
    (b, a), (d, c) = matrix
    numerator, denominator = rational_map
    terms = list(zip_longest(numerator, denominator, fillvalue=0))
    return ([a * n + b * q for n, q in terms], [c * n + d * q for n, q in terms])


def pair_controls(symmetries, signs):
    # h is a degree-two, non-injective common argument. Both numerator and
    # denominator are nonconstant, and h(infinity)=1 is one of the four fibers.
    h = ([1, 0, 1], [3, -2, 1])
    for symmetry, sign in zip(symmetries, signs):
        x, y = symbol_columns([h, compose_mobius(symmetry, h)])
        require(rank([x, y]) == 1 and all(b == sign * a for a, b in zip(x, y)), "common factor")
    twice = ((0, 2), (1, 0))
    plus_one = ((1, 1), (1, 0))
    controls = [
        (h, compose_mobius(twice, h)),              # same zeros and poles
        (h, compose_mobius(plus_one, h)),           # same degree and poles
        (h, ([1, 0, 1], [4, -2, 1])),              # same numerator
        (([0, 0, 1], [1]), ([0, 1], [1])),         # a rational square root of h
    ]
    for left, right in controls:
        require(rank(symbol_columns([left, right])) == 2, "spurious binary dependence")
    # Repeating a common factor in a rational presentation must preserve the symbol.
    inflated = ([0, 1, 0, 1], [0, 3, -2, 1])
    x, y = symbol_columns([h, inflated])
    require(x == y, "unreduced numerator and denominator")
    return len(controls)


def common_marked_point():
    # In the coordinate u, h=(u-k)/step has marked centers k, k+step, k-step.
    centers = [(k, step) for step in (1, 2) for k in range(4)]
    edges = sorted({(a, a + s) for k, s in centers for a in (k - s, k)})
    incidence = [[int(edge in ((k - s, k), (k, k + s))) for edge in edges] for k, s in centers]
    affine = [([-k, 1], [s]) for k, s in centers]
    size = len(centers)
    require(rank(incidence) == rank(symbol_columns(affine)) == size, "affine edge rank")

    # Move the common source point to -1, then send alternate pole values to
    # a different mark. Two extra target symmetries should add no rank.
    swapped = ((-1, 1), (1, 1))
    maps = []
    for index, (k, s) in enumerate(centers):
        h = ([1 - k, -k], [s, s])  # (1/(u+1)-k)/s
        maps.append(compose_mobius(swapped, h) if index % 2 else h)
    maps.append(compose_mobius(((0, -1), (1, 0)), maps[0]))
    maps.append(compose_mobius(((1, 0), (0, 1)), maps[1]))
    require(rank(symbol_columns(maps)) == size, "common-marked-point rank")
    return size, len(maps)


def elliptic_minor():
    # For h=N/D, the second order is ord(D-N)-ord(D+N), since R=i*h.
    # Expansions at the four rational points suffice through the first nonzero term.
    def order(series):
        return next(index for index, coefficient in enumerate(series) if coefficient)

    def orders(numerator, denominator):
        difference = [d - n for n, d in zip(numerator, denominator)]
        total = [d + n for n, d in zip(numerator, denominator)]
        return order(numerator) - order(denominator), order(difference) - order(total)

    point_orders = []
    for x0, y0 in ((0, 0), (1, 0), (2, 1), (3, 2)):
        require(6 * y0 * y0 == x0 ** 3 - x0, "point on elliptic curve")
        slope = 3 * x0 * x0 - 1
        if y0 == 0:
            x, y = [x0, 0, Fraction(6, slope)], [0, 1, 0]
        else:
            x, y = [x0, 1], [y0, Fraction(slope, 12 * y0)]
        unit = [1] + [0] * (len(x) - 1)
        point_orders.append([
            orders(x, unit), orders(y, unit),
            orders([3 * value for value in y], [2 * value for value in x]),
        ])
    base, *others = point_orders
    rows = [[bracket(v, w) for v, w in zip(base, at_point)] for at_point in others]
    require(rows == [[4, 0, 0], [0, 1, 0], [0, 0, -1]], "elliptic order minor")
    return rows[0][0] * rows[1][1] * rows[2][2]



def cubic_distribution(bound):
    phases = [Fraction(n, 12) for n in range(1, 12, 2)]
    columns = [[signed_i_fiber(p + Fraction(j, 3)) for p in phases] for j in range(3)]
    columns.append([3 * signed_i_fiber(3 * p) for p in phases])
    require(rank(columns) == 3, "cubic rank")
    for a, b, c, d in zip(*columns):
        require(3 * (a + b + c) + d == 0, "cubic symbol kernel")

    def coefficient(n):
        if n % 2 == 0:
            return Fraction(0)
        return Fraction((-1) ** ((n - 1) // 2), n * n)

    # Arithmetic in Q[omega]/(1+omega+omega^2), represented by pairs.
    unity = [(1, 0), (0, 1), (-1, -1)]
    for n in range(bound + 1):
        twisted = [unity[(j * n) % 3] for j in range(3)]
        real, omega = map(sum, zip(*twisted))
        cubic = coefficient(n // 3) if n % 3 == 0 else 0
        require(3 * real * coefficient(n) + cubic == 0, "cubic coefficient")
        require(3 * omega * coefficient(n) == 0, "nonreal cubic coefficient")
    return bound + 1


def certificate():
    symmetries, signs, endpoint_pairs = marked_symmetries()
    commutators = translated_loops()
    controls = pair_controls(symmetries, signs)
    affine_rank, total_maps = common_marked_point()
    elliptic_determinant = elliptic_minor()
    coefficients = cubic_distribution(360)
    boxes = [box_counts(h) for h in (1, 2, 3)]
    require(boxes == [(24, 5, 5), (224, 49, 49), (1008, 199, 193)], "Mobius box ranks")
    verify_identity()
    cell, scale = verify_gaussian_value()
    return "\n".join([
        f"Integral loop commutators with orders in [-2,2]: {commutators}/625",
        f"Mobius assignments: 24; dependent: {len(symmetries)}; independent: {24-len(symmetries)}",
        "Endpoint signs among the 8 dependent maps: 4 positive, 4 negative",
        f"Endpoint row tests on the six projective inputs: {endpoint_pairs}/15",
        "Degree-two common argument: all 8 symmetries retain the predicted sign",
        f"Independent pair controls: {controls}/4; unreduced common factor preserves the symbol",
        f"Affine lattice: {affine_rank} independent columns by incidence and interpolation",
        f"Mobius arguments with one common marked point: {total_maps} columns; rank {affine_rank}",
        f"Elliptic curve 6*y^2=x^3-x, three arguments: diagonal (4,1,-1); determinant {elliptic_determinant}",
        "Cubic distribution, columns (z, omega*z, omega^2*z, z^3): rank 3; kernel (3,3,3,1)",
        f"Cubic distribution Taylor coefficients of degrees 0..360: {coefficients}/{coefficients}",
        f"Heights 1,2,3 (maps, pair classes, rank): {boxes}",
        "Mixed Mobius identity: 12 indispensable terms; rank 11; Gaussian specialization exact",
        f"Five regulator values and ENC-0001 overlap inside ({cell}/{scale}, {cell+1}/{scale})",
    ]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--print", action="store_true", help="print computed certificate only")
    args = parser.parse_args()
    result = certificate()
    if not args.print:
        expected = Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8")
        require(result == expected, "saved certificate differs from replay")
    print(result, end="")


if __name__ == "__main__":
    main()

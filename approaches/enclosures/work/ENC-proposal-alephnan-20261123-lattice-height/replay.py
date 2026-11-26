"""Verify the quadratic height certificate and the minimum at height one million."""

from fractions import Fraction
from itertools import product
from math import ceil, floor, gcd, isqrt, prod
from pathlib import Path
import sys

from crosscheck import binomial_enclosure, congruence_sweep

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from approaches.enclosures.scan import primitive_quadratics
from shared.catalan import enclosure, polynomial_interval


# Integer row operations on the basis (I | rounded powers). Replay accepts
# these matrices only after verifying they give the entire original lattice.
HEIGHT_BASIS = (
    (4_062_712_133, 1_273_122_375, -6_232_291_109),
    (-2_483_293_397, 6_452_578_307, -4_084_713_996),
    (-12_453_955_750, 9_592_864_671, 4_370_980_323),
)
MINIMUM_BASIS = (
    (256_860, 387_472, -729_173),
    (558_837, -603_327, -7_402),
    (-521_998, 889_617, -349_062),
)


def dot(left, right):
    return sum(x*y for x, y in zip(left, right, strict=True))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return b*z - c*y, c*x - a*z, a*y - b*x


def determinant(rows):
    return dot(rows[0], cross(rows[1], rows[2]))


def rounded_powers(bounds, scale):
    low, high = bounds
    if not (scale > 0 and 0 <= low <= high):
        raise ValueError("Expected a positive scale and ordered nonnegative endpoints")
    half = Fraction(1, 2)
    values = [scale]
    for power in (1, 2):
        left, right = scale * low**power, scale * high**power
        integer = floor(left + half)
        if not integer - half < left <= right < integer + half:
            raise ValueError("The interval touches or crosses a rounding boundary")
        values.append(integer)
    return tuple(values)


def lattice_rows(change, rounded):
    if len(change) != 3 or any(len(row) != 3 for row in change):
        raise ValueError("Expected three rows of three coefficients")
    if any(type(entry) is not int for row in change for entry in row):
        raise ValueError("The change of basis must use integers")
    if abs(determinant(change)) != 1:
        raise ValueError("The change of basis must be unimodular")
    return [(*row, dot(row, rounded)) for row in change]


def squared_lengths(rows):
    gram = [[dot(left, right) for right in rows] for left in rows]
    first = gram[0][0]
    second = first * gram[1][1] - gram[0][1]**2
    return Fraction(first), Fraction(second, first), Fraction(determinant(gram), second)


def positive_leading(coefficients):
    return next((x for x in reversed(coefficients) if x), 0) > 0


def nearby_vectors(rows, scale, height, cutoff):
    """Enumerate all sign-normalized box vectors with |last| <= H + S*cutoff."""
    last_limit = floor(height + scale*cutoff)
    minor = [row[1:] for row in rows]  # Columns b, c, and the rounded value.
    volume = abs(determinant(minor))
    if volume != scale:
        raise ValueError("The b,c,last minor must have absolute determinant S")
    limits = (height, height, last_limit)
    radii = []
    for j in range(3):
        cofactor = cross(minor[(j + 1) % 3], minor[(j + 2) % 3])
        radii.append(dot(tuple(map(abs, cofactor)), limits) // volume)
    columns = list(zip(*rows))
    survivors = []
    for coordinates in product(*(range(-r, r + 1) for r in radii)):
        vector = tuple(dot(coordinates, column) for column in columns)
        coefficients, last = vector[:3], vector[3]
        if max(map(abs, coefficients)) <= height and abs(last) <= last_limit:
            if positive_leading(coefficients):
                survivors.append(vector)
    return radii, survivors


def check_controls(rounded):
    # Doubling one row loses vectors. A half-integer prevents strict rounding.
    doubled = (tuple(2*x for x in HEIGHT_BASIS[0]), *HEIGHT_BASIS[1:])
    try:
        lattice_rows(doubled, rounded)
    except ValueError:
        pass
    else:
        raise RuntimeError("A non-unimodular basis was accepted")
    for left, right in ((49, 51), (49, 50)):
        try:
            rounded_powers((Fraction(left, 100), Fraction(right, 100)), 1)
        except ValueError:
            continue
        raise RuntimeError("Ambiguous rounding was accepted")

    # For x = (sqrt(5)-1)/2 a genuine quadratic relation has a short vector.
    unit = 10**50
    root = isqrt(5*unit**2)
    bounds = (Fraction(root - unit, 2*unit), Fraction(root + 1 - unit, 2*unit))
    quadratic = (-1, 1, 1)
    root_rows = lattice_rows((quadratic, (0, 1, 0), (0, 0, 1)),
                             rounded_powers(bounds, 10**30))
    _, vectors = nearby_vectors(root_rows, 10**30, 1, Fraction(0))
    low, high = polynomial_interval(quadratic, bounds)
    if not (low <= 0 <= high and (*quadratic, 0) in vectors
            and min(squared_lengths(root_rows)) <= 3):
        raise RuntimeError("The golden-ratio control lost its known relation")

    # Compare Cramer's bounds to dense enumeration, including box boundaries,
    # both determinant orientations across the replay, and lower-degree inputs.
    toy = (4, 2, 1)
    rows = lattice_rows(((0, 1, -1), (1, -1, 0), (0, 0, 1)), toy)
    _, vectors = nearby_vectors(rows, 4, 2, Fraction(1, 4))
    dense = {(*v, dot(v, toy)) for v in product(range(-2, 3), repeat=3)
             if positive_leading(v) and abs(dot(v, toy)) <= 3}
    if set(vectors) != dense:
        raise RuntimeError("The lattice enumeration disagrees with the dense toy box")

    baseline_bounds = enclosure(64)
    positive = negative = 0
    for coefficients in primitive_quadratics(10):
        last = dot(coefficients, rounded)
        low, high = polynomial_interval(coefficients, baseline_bounds)
        if last > 10 and low > 0:
            positive += 1
        elif last < -10 and high < 0:
            negative += 1
        else:
            raise RuntimeError(f"ENC-0002 sign disagreement at {coefficients}")
    if positive + negative != 3617:
        raise RuntimeError("ENC-0002 overlap count disagrees")
    return positive, negative, len(dense)


def report():
    low, high = enclosure(192)
    unit = 10**50
    left, right = floor(low*unit), ceil(high*unit)
    bounds = (Fraction(left, unit), Fraction(right, unit))
    rounded = rounded_powers(bounds, 10**30)
    rows = lattice_rows(HEIGHT_BASIS, rounded)
    lengths = squared_lengths(rows)
    if prod(lengths) != 1 + dot(rounded, rounded):
        raise RuntimeError("Gram determinant disagrees with det(I + t*t^T)")
    g = min(lengths)
    height_bound = isqrt((g.numerator - 1) // (4*g.denominator))
    lines = [
        "ENC-proposal-alephnan-20261123-lattice-height",
        f"G interval in units of 10^-50 (192 moments) = [{left}, {right}]",
        f"Height certificate rounded powers = {rounded}",
        f"Change of basis determinant = {determinant(HEIGHT_BASIS)}",
        "Rows (a,b,c,last)",
        *(str(row) for row in rows),
        "Squared Gram-Schmidt lengths",
        *(str(length) for length in lengths),
        f"Maximum height from the Gram inequality = {height_bound}",
    ]

    height, scale, cutoff = 10**6, 10**18, Fraction(1, 10**12)
    small_rounded = rounded_powers(bounds, scale)
    rows = lattice_rows(MINIMUM_BASIS, small_rounded)
    radii, vectors = nearby_vectors(rows, scale, height, cutoff)
    lines.extend([
        f"Minimum search at H={height}, cutoff={cutoff}, rounded powers={small_rounded}",
        f"Change of basis determinant = {determinant(MINIMUM_BASIS)}",
        "Rows (a,b,c,last)",
        *(str(row) for row in rows),
        f"Coordinate radii = {radii} ({prod(2*r + 1 for r in radii)} triples)",
        f"Positive-leading nonzero vectors in rounded window = {len(vectors)}",
        "a b c | degree content height L1 | last | signed P(G) interval in units of 10^-30",
    ])
    records = []
    ticks = 10**30
    for a, b, c, last in vectors:
        coefficients = (a, b, c)
        low, high = polynomial_interval(coefficients, bounds)
        lo_tick, hi_tick = floor(low*ticks), ceil(high*ticks)
        if lo_tick <= 0 <= hi_tick:
            raise RuntimeError(f"Unresolved sign at {coefficients}")
        abs_lo, abs_hi = sorted((abs(lo_tick), abs(hi_tick)))
        records.append((abs_lo, abs_hi, coefficients, last, lo_tick, hi_tick))
    records.sort()
    hits = {}
    for abs_lo, abs_hi, coefficients, last, lo_tick, hi_tick in records:
        if abs_hi <= ticks*cutoff:
            hits[coefficients] = (lo_tick, hi_tick)
        elif abs_lo <= ticks*cutoff:
            raise RuntimeError(f"Unresolved cutoff at {coefficients}")
        degree = max(i for i, x in enumerate(coefficients) if x)
        size = max(map(abs, coefficients))
        norm = sum(map(abs, coefficients))
        a, b, c = coefficients
        lines.append(f"{a} {b} {c} | {degree} {gcd(a,b,c)} {size} {norm} | "
                     f"{last} | [{lo_tick}, {hi_tick}]")
    if len(hits) < 2 or any(left[1] >= right[0] for left, right in zip(records, records[1:])):
        raise RuntimeError("The absolute-value intervals do not certify the stated ordering")

    direct_bounds = binomial_enclosure(160)
    if (rounded_powers(direct_bounds, 10**30) != rounded
            or rounded_powers(direct_bounds, scale) != small_rounded):
        raise RuntimeError("Direct binomial rounding disagrees with the shared enclosure")
    modular, in_box, other_hits = congruence_sweep(height, cutoff, direct_bounds)
    if hits.keys() != other_hits.keys():
        raise RuntimeError("The congruence sweep and lattice give different cutoff sets")
    for coefficients, (left, right) in other_hits.items():
        lo_tick, hi_tick = hits[coefficients]
        if not lo_tick <= left*ticks <= right*ticks <= hi_tick:
            raise RuntimeError(f"Quadratic extrema disagree with the interval for {coefficients}")
    positive, negative, dense = check_controls(rounded)
    lines.extend([
        f"Unique minimizer up to sign = {records[0][2]}",
        f"Congruence sweep over {height + 1} leading coefficients, {modular} near integers, "
        f"{in_box} normalized box candidates, {len(other_hits)} within cutoff",
        "Direct binomial sums confirm both rounding scales and every signed interval within cutoff.",
        f"ENC-0002 signs matched ({positive} positive, {negative} negative).",
        f"Known quadratic relation retained. Dense toy check matched {dense} vectors.",
        "Rejected the non-unimodular basis and both half-integer controls.",
    ])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    actual = report()
    saved = Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8")
    if actual != saved:
        raise SystemExit("Recomputed evidence differs from certificate.txt")
    print(actual, end="")

"""Exact spectral enclosures and Farey certificates for the critical ratio one."""

from fractions import Fraction
from math import factorial, isqrt, lcm
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure


DEGREE = 34
EXP_ORDER = 27
GRID = 10**32
DENOMINATOR_LIMIT = 10**14
# These approximate centers only propose intervals. Exact inertia verifies them.
CENTERS = [
    "0.99364680844750228334270518452816137484",
    "-0.01433441282366952681697514301806544037",
    "0.000019944423521992951433669278943218602636",
    "-0.000000010734344466326100930603744559692979795",
    "3.0487053729017603373471400023153858921e-12",
    "-5.3518371994562593531525822250592705419e-16",
    "6.3831122676256347042378785427876440255e-20",
    "-5.5101581027950237236847731412295497285e-24",
    "3.6023057970519976525507302235320988695e-28",
    "-1.845429005533615585035105077891356451e-32",
]


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def arctan_inverse(q):
    lower = sum(Fraction((-1)**j, (2*j + 1) * q**(2*j + 1)) for j in range(36))
    return lower, lower + Fraction(1, 73 * q**73)


def sqrt_pi_half():
    lower5, upper5 = arctan_inverse(5)
    lower239, upper239 = arctan_inverse(239)
    pi_lower = 16*lower5 - 4*upper239
    pi_upper = 16*upper5 - 4*lower239
    scale = 10**42
    lower = isqrt(pi_lower * scale**2 // 4)
    upper = 1 + isqrt(pi_upper * scale**2 // 4)
    require(upper - lower <= 2, "Machin and square root error")
    return Fraction(lower, scale), Fraction(upper - lower, scale)


def integer_scale(rows):
    denominator = lcm(*(v.denominator for row in rows for v in row))
    return [[int(v * denominator) for v in row] for row in rows], denominator


def multiply_by_symmetric(left, right):
    # The rows of the symmetric right factor are also its columns.
    return [
        [sum(a*b for a, b in zip(row, column)) for column in right]
        for row in left
    ]


def finite_form():
    c, constant_error = sqrt_pi_half()
    exp_error = Fraction(1, 2**(EXP_ORDER+1) * factorial(EXP_ORDER+1))
    tail = Fraction(3*(DEGREE+1), factorial(DEGREE))
    error = tail + 18*exp_error + 6*constant_error
    require(error < Fraction(1, 100*GRID), "uniform rational kernel approximation")

    coefficients = [
        Fraction((-1)**m, 2**m * factorial(m)) for m in range(EXP_ORDER+1)
    ]
    square = [
        sum(coefficients[i] * coefficients[k-i]
            for i in range(max(0, k-EXP_ORDER), min(EXP_ORDER, k)+1))
        for k in range(2*EXP_ORDER+1)
    ]
    moments = [
        sum(a / (2*(i+k)+1) for k, a in enumerate(square))
        for i in range(2*DEGREE-1)
    ]
    gram, gram_den = integer_scale([
        [moments[i+j] for j in range(DEGREE)] for i in range(DEGREE)
    ])

    hankel = [c]
    for j in range(2*DEGREE-2):
        hankel.append(2*hankel[-1] / (2*j+3))
    core, core_den = integer_scale([
        [hankel[i+j] for j in range(DEGREE)] for i in range(DEGREE)
    ])
    # Congruence to the shifted compression gives the pencil G C G - z G.
    compressed = multiply_by_symmetric(multiply_by_symmetric(gram, core), gram)
    return compressed, gram, gram_den * core_den


def positives(matrix, gram, scale, z):
    rows = [
        [z.denominator*a - z.numerator*scale*b for a, b in zip(row, grow)]
        for row, grow in zip(matrix, gram)
    ]
    previous = 1
    count = 0
    for i in range(len(rows)):
        pivot = rows[i][i]
        require(pivot != 0, "zero leading principal minor at an inertia endpoint")
        count += int((pivot > 0) == (previous > 0))
        for r in range(i+1, len(rows)):
            for s in range(r, len(rows)):
                numerator = pivot*rows[r][s] - rows[i][r]*rows[i][s]
                entry, remainder = divmod(numerator, previous)
                require(remainder == 0, "inexact fraction-free elimination")
                rows[r][s] = entry
        previous = pivot
    return count


def farey_gap(lower, upper):
    center = (lower + upper)/2
    require(center.denominator > DENOMINATOR_LIMIT, "center has low denominator")
    numerator, denominator = center.as_integer_ratio()
    p0, q0, p1, q1 = 0, 1, 1, 0
    while True:
        term = numerator // denominator
        if q0 + term*q1 > DENOMINATOR_LIMIT:
            break
        p0, q0, p1, q1 = p1, q1, p0+term*p1, q0+term*q1
        numerator, denominator = denominator, numerator-term*denominator
    k = (DENOMINATOR_LIMIT-q0) // q1
    left, right = sorted([Fraction(p0+k*p1, q0+k*q1), Fraction(p1, q1)])
    require(left < lower <= upper < right, "trace interval meets a Farey endpoint")
    require(right.numerator*left.denominator - left.numerator*right.denominator == 1,
            "Farey determinant")
    require(max(left.denominator, right.denominator) <= DENOMINATOR_LIMIT
            < left.denominator + right.denominator, "Farey denominator certificate")
    return left, right


def main():
    matrix, gram, scale = finite_form()
    g_lower, g_upper = enclosure(172)
    intervals = []
    for index, center in enumerate(CENTERS, 1):
        # The last branch needs a narrower bracket to separate it from zero.
        unit = Fraction(1, GRID * (10 if index == len(CENTERS) else 1))
        tick = Fraction(center) // unit
        lower, upper = tick*unit, (tick+1)*unit
        n_lower = positives(matrix, gram, scale, lower)
        n_upper = positives(matrix, gram, scale, upper)
        require(n_lower == n_upper+1, "one finite eigenvalue per bracket")
        intervals.append((lower, upper))
        print(f"branch={index} rational_bracket=({lower},{upper}) "
              f"inertia=({n_lower},{n_upper})", flush=True)

    central = (Fraction(-1, 10*GRID), Fraction(1, 10*GRID))
    n_left = positives(matrix, gram, scale, central[0])
    n_right = positives(matrix, gram, scale, central[1])
    require(n_left - n_right == DEGREE-len(intervals), "remaining finite eigenvalues")
    intervals.append(central)
    ordered = sorted(intervals)
    require(all(b < c for (_, b), (c, _) in zip(ordered, ordered[1:])),
            "overlapping finite spectral clusters")
    epsilon = Fraction(1, 100*GRID)
    for index, (lower, upper) in enumerate(intervals, 1):
        left, right = farey_gap(2*g_lower-upper-epsilon, 2*g_upper-lower+epsilon)
        print(f"cluster={index} Farey_neighbors={left},{right}")
    print(f"degree={DEGREE} exponential_order={EXP_ORDER} "
          f"denominator_limit={DENOMINATOR_LIMIT} all_trace_intervals_excluded")


if __name__ == "__main__":
    main()

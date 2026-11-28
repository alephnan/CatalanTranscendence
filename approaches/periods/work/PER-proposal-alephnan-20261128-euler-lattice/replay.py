"""Exact arithmetic for the Euler phase, positive realization and centroid."""

import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure, polynomial_interval


def polynomial(coefficients, x):
    value = 0
    for coefficient in coefficients:
        value = value * x + coefficient
    return value


def scale_polynomial(x):
    return 2 * x * (x + 1) * polynomial((3, -10, -199, -584, -488), x)


def pure_coefficients(x):
    factor = (2 * x + 3) * (2 * x + 5)
    horizontal = [
        -x**2 * (x + 1)**2 * polynomial((3, 7, -40, -96), x),
        2 * (x + 1)**2 * polynomial((9, 51, -52, -812, -1648, -968), x),
        -polynomial((36, 396, 1039, -3996, -30081, -71842, -77536, -32000), x),
        2 * (x + 4)**2 * (2 * x + 7)**2 * polynomial((3, -2, -45, -52), x),
    ]
    vertical = [
        -x**2 * (x + 1),
        2 * (x + 1) * (3 * x**2 + 9 * x + 5),
        -(2 * x + 5) * (6 * x**2 + 27 * x + 26),
        2 * (x + 4) * (2 * x + 5) * (2 * x + 7),
    ]
    factor_y = 2 * (x + 1) * (x + 2) * (x + 3) * (x + 4) * factor * (2 * x + 7)
    return [factor * v for v in horizontal], [factor_y * v for v in vertical]


def rows(j):
    alpha = beta = Q(1)
    eta = tau = Q(0)
    output = []
    for x in range(j, j + 5):
        s = Q(1, 2 * x) + Q(1, x + 1)
        output.append((alpha, alpha * s, alpha * beta, alpha * (tau + s * eta)))
        alpha *= Q(x, 2 * x + 3)
        tau = Q(2 * x + 3, 2 * x + 4) * tau + Q(1, (x + 2)**2)
        beta *= Q(2 * x + 3, 2 * x + 4)
        eta += Q(1, 2 * x + 3)
    return output


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(
        (-1)**k * value * determinant([row[:k] + row[k + 1:] for row in matrix[1:]])
        for k, value in enumerate(matrix[0])
    )


def check_operators():
    assert scale_polynomial(Q(-1, 2)) == Q(3909, 32)
    for j in range(1, 101):
        matrix = rows(j)[:4]
        for axis, coefficients in zip((0, 3), pure_coefficients(j)):
            for column in range(4):
                got = sum(n * row[column] for n, row in zip(coefficients, matrix))
                assert got == (scale_polynomial(j) if column == axis else 0)
    value = determinant(rows(1)[:4])
    assert value != 0
    return str(value)


def euler_arrays(n):
    increments = [(Q(1), Q(1))]
    cutoffs = increments.copy()
    a, harmonic, t = Q(-1, 6), Q(1, 3), Q(1)
    for j in range(1, n + 1):
        s = Q(1, 2 * j) + Q(1, j + 1)
        c = a * (s * harmonic + t)
        increments.append((a, c))
        cutoffs.append((cutoffs[-1][0] + a, cutoffs[-1][1] + c))
        a *= Q(j, 2 * j + 3)
        harmonic += Q(1, 2 * j + 3)
        t = Q(2 * j + 3, 2 * j + 4) * t + Q(1, (j + 2)**2)
    return increments, cutoffs


def check_original_series(increments, n):
    series = []
    for weight in (1, 2):
        coefficients = [Q(1)]
        for j in range(1, n + 1):
            coefficients.append(sum(
                Q((-1)**k * comb(j - 1, k - 1), 2**j * (2*k + 1)**weight)
                for k in range(1, j + 1)
            ))
        series.append(coefficients)
    for j in range(n + 1):
        product = sum(series[0][i] * series[1][j - i] for i in range(j + 1))
        assert increments[j] == (series[0][j], product)


def bezout(a, b):
    old, new = abs(a), abs(b)
    x, y, nx, ny = 1, 0, 0, 1
    while new:
        quotient, remainder = divmod(old, new)
        old, new = new, remainder
        x, nx = nx, x - quotient * nx
        y, ny = ny, y - quotient * ny
    return old, x if a >= 0 else -x, y if b >= 0 else -y


def rational_gcd(a, b):
    denominator = lcm(a.denominator, b.denominator)
    value, x, y = bezout(int(a * denominator), int(b * denominator))
    return Q(value, denominator), x, y


def relative(basis, vector):
    a, b, c = basis
    first = vector[0] / a
    return first, (vector[1] - first * b) / c


def extend(basis, vector):
    """Update the basis (a,b),(0,c) after adjoining one rational vector."""
    a, b, c = basis
    x, y = vector
    coordinates = relative(basis, vector)
    order = lcm(*(entry.denominator for entry in coordinates))
    if order == 1:
        return basis, order
    first, left, right = rational_gcd(a, x)
    second = left * b + right * y
    vertical, _, _ = rational_gcd(c, b - a / first * second)
    vertical, _, _ = rational_gcd(vertical, y - x / first * second)
    enlarged = first, second % vertical, vertical
    assert a * c == order * first * vertical
    assert all(x.denominator == 1 for x in relative(enlarged, vector))
    return enlarged, order


def reduction_coefficient(basis, vector, current, order):
    r, s = (x * order for x in relative(basis, vector))
    u, v = (x * order for x in relative(basis, current))
    assert all(x.denominator == 1 for x in (r, s, u, v))
    divisor, left, right = bezout(int(r), int(s))
    common, multiply, _ = bezout(divisor, order)
    assert common == 1
    return int(-multiply * (left * u + right * v)) % order


def weighted(weights, cutoffs):
    return tuple(sum(w * val[i] for w, val in zip(weights, cutoffs)) for i in (0, 1))


def reserves(m, n, increments, cutoffs):
    j0 = m + 1
    scale = abs(scale_polynomial(j0) * increments[j0][0])
    basis = (scale, Q(0), scale)
    moves = []
    scalar_gcd = scale
    for j in range(j0 + 1, n - 2):
        scalar = scale_polynomial(j) * increments[j][0]
        scalar_gcd, _, _ = rational_gcd(scalar_gcd, scalar)
        for axis, coefficients in enumerate(pure_coefficients(j)):
            vector = (scalar, Q(0)) if axis == 0 else (Q(0), scalar)
            for coordinate in (0, 1):
                assert vector[coordinate] == sum(
                    coeff * increments[j + i][coordinate] for i, coeff in enumerate(coefficients)
                )
            moves.append((j, coefficients, vector))
    early = [cutoffs[m]] + increments[j0:j0 + 4]
    anchor_divisor = lcm(*((x / scalar_gcd).denominator for v in early for x in v))
    for j in range(j0, n + 1):
        moves.append((j, (1,), increments[j]))
    steps, preload = [], [0] * (n + 1)
    for j, coefficients, vector in moves:
        updated, order = extend(basis, vector)
        if order > 1:
            for i, coefficient in enumerate(coefficients):
                source = j + i - 1 if coefficient >= 0 else j + i
                preload[source] += abs(coefficient) * (order - 1)
            steps.append((basis, order, j, coefficients, vector))
        basis = updated
    return steps, preload, anchor_divisor, scale


def positive_anchor(cutoff, m, steps, preload, divisor, scale, cutoffs):
    weights = preload.copy()
    mass = sum(weights)
    fixed = (mass + 1) * m**8
    fixed += -(fixed + mass) % divisor
    weights[cutoff] += fixed
    current = weighted(weights, cutoffs)
    for basis, order, j, coefficients, vector in reversed(steps):
        t = reduction_coefficient(basis, vector, current, order)
        for i, coefficient in enumerate(coefficients):
            weights[j + i - 1] -= coefficient * t
            weights[j + i] += coefficient * t
        current = tuple(x + t * y for x, y in zip(current, vector))
        assert all(x.denominator == 1 for x in relative(basis, current))
    assert min(weights) >= 0 and sum(weights) == mass + fixed
    assert current == weighted(weights, cutoffs)
    assert all((x / scale).denominator == 1 for x in current)
    return weights


def nearest(x):
    return (2 * x.numerator + x.denominator) // (2 * x.denominator)


def cross(v, w):
    return v[0] * w[1] - v[1] * w[0]


def subtract(v, w):
    return v[0] - w[0], v[1] - w[1]


def barycentric(point, triangle):
    a, b, c = triangle
    d, e = subtract(b, a), subtract(c, a)
    det = cross(d, e)
    p = subtract(point, a)
    w1, w2 = cross(p, e) / det, cross(d, p) / det
    return 1 - w1 - w2, w1, w2


def centroid(m, increments, cutoffs):
    scale = -increments[m + 1][0]
    u, v = [
        nearest(m**2 * sum(cutoffs[j][axis] for j in range(m, m + 3)) / (3 * scale))
        for axis in (0, 1)
    ]
    return u, v


def tangent_pair(m, increments, cutoffs):
    scale = -increments[m + 1][0]
    s = 100 * m
    center = [s * sum(cutoffs[j][axis] for j in range(m, m + 3)) / (3 * scale)
              for axis in (0, 1)]
    slope = increments[m + 1][1] / increments[m + 1][0]
    v = nearest(center[1])
    return nearest(center[0] + (v - center[1]) / slope), v


def interval_text(interval):
    resolution = 2**24
    a, b = interval
    low = Q((a.numerator * resolution) // a.denominator, resolution)
    high = Q(-((-b.numerator * resolution) // b.denominator), resolution)
    assert low <= a <= b <= high
    return [str(low), str(high)]


def centroid_report(m, increments, cutoffs, *, tangent=False):
    u, v = (tangent_pair if tangent else centroid)(m, increments, cutoffs)
    grid = 100 * m if tangent else m**2
    common = gcd(u, v)
    p, q = v // common, u // common
    bounds = polynomial_interval((-p, q), enclosure(2 * m + 36))
    assert bounds[0] > 0 and gcd(p, q) == 1
    scale = -increments[m + 1][0]
    triangle = [tuple(x / scale for x in cutoffs[j]) for j in range(m, m + 3)]
    bary = barycentric((Q(u, grid), Q(v, grid)), triangle)
    return {
        "m": m, "u": u, "v": v, "gcd": common, "primitive_polynomial": [-p, q],
        "degree": 1, "height": max(p, q), "l1_norm": p + q,
        "qG_minus_p_interval": interval_text(bounds),
        "strictly_inside_raw_triangle": min(bary) > 0,
    }


def positive_report(m, n, increments, cutoffs, *, tangent=False):
    steps, preload, divisor, step_scale = reserves(m, n, increments, cutoffs)
    cutoffs = cutoffs[:n + 1]
    arrays = [positive_anchor(k, m, steps, preload, divisor, step_scale, cutoffs)
              for k in range(m, m + 3)]
    scale = -increments[m + 1][0]
    anchors = [tuple(x / (sum(w) * scale) for x in weighted(w, cutoffs)) for w in arrays]
    u, v = (tangent_pair if tangent else centroid)(m, increments, cutoffs)
    grid = 100 * m if tangent else m**2
    target = (Q(u, grid), Q(v, grid))
    bary = barycentric(target, anchors)
    assert min(bary) > 0
    factors = [weight / sum(weights) for weight, weights in zip(bary, arrays)]
    total = lcm(*(x.denominator for x in factors))
    weights = [sum(int(total * x) * w[j] for x, w in zip(factors, arrays)) for j in range(n + 1)]
    common = gcd(*weights)
    weights = [x // common for x in weights]
    mass = sum(weights)
    actual = weighted(weights, cutoffs)
    assert mass > 0 and min(weights) >= 0 and all(w == 0 for w in weights[:m])
    assert actual == tuple(x * mass * scale for x in target)
    assert actual[1] * u == actual[0] * v
    encoded = ",".join(str(w) for w in weights).encode("ascii")
    return {
        "m": m, "N": n, "rounding_profile": "tangent" if tangent else "centroid",
        "nontrivial_cyclic_steps": len(steps),
        "positive_support_size": sum(w > 0 for w in weights),
        "mass_bit_length": mass.bit_length(),
        "weight_sha256": hashlib.sha256(encoded).hexdigest(),
        "exact_coordinates_verified": True,
    }



def integer_valuation(value, prime):
    assert value != 0
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def factorial_valuation(n, prime):
    total = 0
    while n:
        n //= prime
        total += n
    return total


def check_scalar_poles():
    counts = []
    for m in (16, 32, 67, 128, 647):
        limit = 2 * m + 9
        largest_index = 0
        primes_checked = 0
        for p in range(3, limit + 1, 2):
            if any(p % q == 0 for q in range(3, isqrt(p) + 1, 2)):
                continue
            k, power = 1, p
            while power * p <= limit:
                power *= p
                k += 1
            b = integer_valuation(3909, p)
            j = (p**(3*k + b) - 1) // 2
            assert m + 1 <= j <= 3909 * limit**3 + 2
            binomial_valuation = factorial_valuation(2*j, p) - 2 * factorial_valuation(j, p)
            increment_valuation = -(
                integer_valuation(j, p) + integer_valuation(2*j + 1, p) + binomial_valuation
            )
            assert integer_valuation(scale_polynomial(j), p) == b
            assert increment_valuation + b <= -3*k
            largest_index = max(largest_index, j)
            primes_checked += 1
        counts.append({"m": m, "odd_primes": primes_checked, "largest_witness_index": largest_index})
    return counts


def check_drift(increments, cutoffs):
    examples = 0
    for m in range(8, 81):
        for d in range(1, 8):
            n = m + d
            ratio = Q(n*n * comb(2*n + 3, 2*d) * comb(2*d, d),
                      m*m * 2**d * comb(n + 1, d) * comb(n, d))
            assert ratio == Q(n*n, m*m) * increments[m + 1][0] / increments[n + 1][0]
            a, b = ratio.numerator, ratio.denominator
            u, _ = centroid(m, increments, cutoffs)
            other, _ = centroid(n, increments, cutoffs)
            drift = a*u - b*other
            assert Q(a*m*m, 3) - (a+b) <= drift <= 2*a*m*m + (a+b)
            assert drift > 0 and drift % gcd(u, other) == 0
            examples += 1
    return examples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the frozen JSON")
    args = parser.parse_args()
    increments, cutoffs = euler_arrays(256)
    check_original_series(increments, 36)
    result = {
        "operator_identity_points": 100,
        "determinant_at_1": check_operators(),
        "original_series_checked_through": 36,
        "pole_witnesses": check_scalar_poles(),
        "centroid_drift_pairs": check_drift(increments, cutoffs),
        "rounding": "floor(x+1/2)",
        "polynomial_order": "ascending, positive leading coefficient",
        "G_enclosure_terms": "2*m+36",
        "centroids": [centroid_report(m, increments, cutoffs) for m in (8, 16, 32, 64, 128, 192)],
        "tangent_pairs": [centroid_report(m, increments, cutoffs, tangent=True) for m in (16, 32, 64)],
        "positive_realizations": [positive_report(m, 4*m, increments, cutoffs, tangent=tangent)
                                  for m in (16, 32) for tangent in (False, True)],
    }
    frozen = Path(__file__).with_name("certificate.json")
    if args.check:
        assert json.loads(frozen.read_text(encoding="utf-8")) == result
        print("PASS: four-shift identities, independent series, primitive enclosures, positive arrays, prime witnesses, scale drift")
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

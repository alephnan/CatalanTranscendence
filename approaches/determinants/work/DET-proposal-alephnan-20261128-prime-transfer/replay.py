"""Certify the rate inequalities and the two finite Litsey polynomial records."""

import argparse
from fractions import Fraction as F
import gzip
import json
from math import gcd, prod
import sys

from rebuild import ARCHIVE, HERE, litsey_rows, record_file

sys.path.insert(0, str(ARCHIVE))
from intervals import catalan_ball, compact, dyadic_center, evaluate, translate
from checks import polynomial_gcd


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def log_small(x):
    """Rational bounds for log(x) with 1 <= x <= 2."""
    y = (x - 1) / (x + 1)
    partial = 2 * sum(y**(2*j + 1) / (2*j + 1) for j in range(25))
    remainder = 2 * y**51 / (51 * (1 - y*y))
    return partial, partial + remainder


def log_interval(value):
    value = F(value)
    require(value > 0, "positive log argument")
    exponent = value.numerator.bit_length() - value.denominator.bit_length()
    two = F(2)
    if value < two**exponent:
        exponent -= 1
    mantissa = value / two**exponent
    lower_integer = (mantissa.numerator << 48) // mantissa.denominator
    lower = F(lower_integer, 1 << 48)
    upper = min(F(2), lower + F(1, 1 << 48))
    log2 = log_small(F(2))
    scale = sorted(exponent * bound for bound in log2)
    return scale[0] + log_small(lower)[0], scale[1] + log_small(upper)[1]


def millionths(bounds):
    lo, hi = bounds
    return [int(lo * 10**6 // 1), int(-(-hi * 10**6 // 1))]


def rates():
    D = F("6447.47")
    rho = F("278.376313578")
    U = F("911.786")
    B = tuple(569 * v - 710 for v in log_small(F(2)))

    def f(z):
        return (D+z) * ((D+z)/rho - F(1, 2)) / 106

    def single(x):
        return millionths((x, x))

    q_floor = [v + f(U) - U for v in B]
    require(B[0] + D > rho/4 and B[1] < U, "increasing f range")
    require((2*(D+U)/rho - F(1,2))/106 < 1, "f(z) - z decreases")
    require(f(B[0]) > F("1245.30") and q_floor[0] > F("573.29"),
            "unconditional constants")
    thresholds = {}
    for t, advertised in [(2, "2452.24"), (3, "1225.70"), (4, "612.42"), (5, "244.46")]:
        bounds = [v + (D-(t-1)*U)/t for v in B]
        require(bounds[0] > F(advertised), "conditional threshold")
        thresholds[t] = millionths(bounds)
    require(B[1] + (D-4*U)/5 < q_floor[0], "uniform thresholds from degree five")
    counts = {}
    for s, advertised in [(F("0.1"), "22"), (F(50), "15"), (F(100), "4.66")]:
        bounds = [(D+v-53*s)/(rho-s) for v in B]
        require(bounds[0] > F(advertised), "root count")
        counts[str(s)] = millionths(bounds)
    return {
        "scale": "pairs of millionths, lower and upper outward",
        "rational_leading_lower_B": millionths(B),
        "primitive_Mahler_floor": millionths([f(v) for v in B]),
        "clearing_over_content_floor": single(f(U)-U),
        "primitive_leading_floor": millionths(q_floor),
        "degree_thresholds": thresholds,
        "root_count_lower_per_p": counts,
        "one_root_endpoint": millionths([(D+v)/53 for v in B]),
    }


def verify_weighted_product():
    """Check (5) exactly with rational roots, unequal weights and nonmonic factors."""
    cases = 0
    for e in ((1,1,1,1), (1,2,4,1), (3,2,1,4)):
        factors = [(3,2), (5,-1), (2,3), (7,1)]  # F = a*X - b
        m = sum(e)
        lhs = prod(abs(factors[i][0]*factors[j][1] - factors[i][1]*factors[j][0])
                   ** (2*e[i]*e[j]) for i in range(4) for j in range(i+1,4))
        rhs = prod(a**(2*w*(m-w)) for (a,b), w in zip(factors,e))
        points = [F(b,a) for a,b in factors]
        rhs *= prod(abs(points[i]-points[j])**(e[i]*e[j])
                    for i in range(4) for j in range(4) if i != j)
        require(rhs == lhs, "ordered distinct-root product")
        depths = [F(1,2), F(3), F(1,2), F(0)]
        ordered = sum(e[i]*e[j]*min(depths[i],depths[j])
                      for i in range(4) for j in range(4) if i != j)
        layer = 0
        before = F(0)
        for upper in sorted(set(depths)):
            selected = [w for w,v in zip(e,depths) if v >= upper]
            layer += (upper-before)*(sum(selected)**2 - sum(w*w for w in selected))
            before = upper
        require(layer == ordered, "weighted diagonal removed at every layer")
        cases += 1
    return cases


def determinant_mod(rows, field):
    """Modular elimination on a fresh specialization of the original rational rows."""
    a = [row.copy() for row in rows]
    det = 1
    for k in range(len(a)):
        pivot = next((j for j in range(k,len(a)) if a[j][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            det = -det
        row = a[k]
        det = det * row[k] % field
        inverse = pow(row[k], -1, field)
        for j in range(k+1,len(a)):
            ratio = a[j][k] * inverse % field
            if ratio:
                a[j][k+1:] = [(v-ratio*w) % field
                              for v,w in zip(a[j][k+1:],row[k+1:])]
    return det % field


def mod_fraction(value, field):
    return value.numerator * pow(value.denominator, -1, field) % field


def direct_checks(index, coefficients, multiplier):
    left, slope = litsey_rows(index)
    output = {}
    for field in (1009, 65537):
        a = [[mod_fraction(v,field) for v in row] for row in left]
        b = [[mod_fraction(v,field) for v in row] for row in slope]
        observations = []
        for argument in (F(-2,3), F(1,2), F(3)):
            x = mod_fraction(argument,field)
            raw = determinant_mod([[(y+z*x) % field for y,z in zip(r,s)]
                                   for r,s in zip(a,b)],field)
            horner = 0
            for c in reversed(coefficients):
                horner = (horner*x+c) % field
            require(horner == raw * mod_fraction(multiplier,field) % field,
                    "original determinant versus primitive coefficients")
            observations.append(raw)
        output[field] = observations
    return output


def dominant_order(shifted, radius):
    terms = [abs(v) * radius**i for i,v in enumerate(shifted)]
    largest = max(terms)
    require(2*largest > sum(terms), "chosen shell has no strict Pellet witness")
    return terms.index(largest)


def measurements(index, center, center_bits):
    with gzip.open(record_file(index), "rt", encoding="ascii") as source:
        record = json.load(source)
    coefficients = [int(x,16) for x in record["ascending_primitive_hex"]]
    multiplier = F(*(int(x,16) for x in record["Delta_to_positive_primitive_hex"]))
    degree = 53*index
    height = max(map(abs,coefficients))
    length = sum(map(abs,coefficients))
    require(record["index"] == index and record["degree"] == len(coefficients)-1 == degree,
            "index and degree")
    require(int(record["height_hex"],16) == height and int(record["length_hex"],16) == length,
            "stored coefficients and norms")
    require(coefficients[-1] > 0 and gcd(*coefficients) == 1, "primitive and positive leading")
    out = direct_checks(index, coefficients, multiplier)
    field = 1000003
    require(coefficients[-1] % field and polynomial_gcd(
        coefficients, [j*x for j,x in enumerate(coefficients) if j], field
    ) == [1], "squarefree in the comparison field")

    shifted = translate(coefficients, center, center_bits)
    shells = ([10, 24, 30, 40, 60, 100, 200, 300, 350, 400] if index == 1 else
              [40, 50, 100, 200, 400, 600, 700, 800])
    counts = {}
    for k in shells:
        radius = 1 << (center_bits-k)
        inner = dominant_order(shifted, radius-1)
        outer = dominant_order(shifted, radius+1)
        require(inner == outer, "enclosure of the true G-centered disk")
        counts[k] = inner
    upper_modulus = F(center+1, 1 << center_bits) + F(1, 1 << shells[0])
    require(counts[shells[0]] == degree and upper_modulus < 1, "all roots in the unit disk")
    bits = height.bit_length() + 3500
    g_ball = catalan_ball(bits)
    pg = evaluate(coefficients, g_ball, bits)
    require(pg[0]*pg[1] > 0, "P(G) sign unresolved")
    log_leading = [v/index**2 for v in log_interval(coefficients[-1])]
    log_raw = [v/index**2 for v in log_interval(abs(coefficients[-1]/multiplier))]
    return {
        "index": index,
        "degree": degree,
        "positive_primitive_height_bits": height.bit_length(),
        "positive_primitive_length_bits": length.bit_length(),
        "P_at_G_dyadic_interval": compact(pg,bits),
        "log_q_per_index_squared_millionths": millionths(log_leading),
        "log_M_Delta_equals_log_abs_raw_leading_per_index_squared_millionths":
            millionths(log_raw),
        "complete_G_disk_counts_radius_2_to_minus_k": counts,
        "comparison_prime_squarefree": field,
        "raw_determinant_residues_at_minus_two_thirds_one_half_three": out,
    }


def certificate():
    precision = 1024
    center = dyadic_center(precision)
    return {
        "rates": rates(),
        "ordered_weighted_product_and_layer_checks": verify_weighted_product(),
        "root_disk_center": f"floor(2^{precision} G) / 2^{precision}, restored with both radii",
        "root_disk_center_numerator_hex": hex(center),
        "P_at_G_interval_format": "[l,u,e] denotes [l*2^e,u*2^e]",
        "pencils": [measurements(index,center,precision) for index in (1,2)],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    actual = json.dumps(certificate(), indent=2) + "\n"
    if args.emit:
        print(actual, end="")
    else:
        saved = (HERE / "certificate.json").read_text(encoding="utf-8")
        require(actual == saved, "changed exact certificate")
        print("PASS: constants, 3 weighted-product controls, 2 primitive polynomials, "
              "12 direct modular determinants, 18 G-centered disk counts")

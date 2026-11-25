"""Check the actual-clearing profile, cubic exponents and finite conditional fibers."""

import argparse
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

from replay import in_box, require


HERE = Path(__file__).resolve().parent


def pole_count(theta):
    """Direct truncated-difference formulas of Litsey v7 section 3.4, in units of N."""
    remainder_l = max(0, 70 - theta)
    remainder_h = max(0, 78 - theta)
    if 2 * theta <= 78:
        missing = min(theta, remainder_l, 22) - max(9, 78 - 2 * theta) - 3
        return 116 - max(0, missing)
    p_term = max(0, min(22, remainder_l) - 9)
    e_term = max(0, min(9, remainder_h) - remainder_l)
    r_term = 61 - p_term - max(0, min(theta, 70) - max(9, remainder_h))
    return min(116, 58 + r_term, 2 * r_term + p_term + e_term)


def clearing_profile():
    points = [(0, 116), (Q(59, 2), 116), (Q(69, 2), 106), (39, 106),
              (Q(81, 2), 103), (48, 73), (69, 10), (70, 8), (78, 0)]
    area = Q(0)
    samples = set()
    for (left, start), (right, end) in zip(points, points[1:]):
        area += Q(right - left) * (start + end) / 2
        for offset in range(17):
            weight = Q(offset, 16)
            x = left + weight * (right - left)
            require(pole_count(x) == start + weight * (end - start),
                    "eight-piece profile disagrees with the pole count")
            samples.add(x)
    lower = area - 58 * (Q(53, 2) - Q(16, 7))
    require(area == Q(24733, 4) and lower == Q(133807, 28), "clearing exponent")
    return lower, {"sample_points": len(samples), "pole_profile_area": str(area),
                   "odd_prime_lower_bound": str(lower)}


def rates(lower):
    certificate = json.loads((HERE / "certificate.json").read_text())
    c_lower, c_upper = map(Q, certificate["constants"]["rational_height_interval"])
    rho, eta, w = Q("278.376313578"), Q("54.68745"), 106
    at_clearing = []
    for degree in range(2, 7):
        b_lower = lower + eta - (degree - 1) * c_upper
        b_upper = lower + eta - (degree - 1) * c_lower
        require(0 < b_lower <= b_upper < 53 * rho / degree, "Taylor depth budget")
        require(116 * degree < (degree - 1) * (lower + c_lower) - eta,
                "window lies in the growing term of the counting bound")
        at_clearing.append([degree, int(100 * b_lower / rho),
                            int(b_lower**2 / (2 * rho))])
    require(c_upper + 6393 < 7305 < 53 * rho / 2 - eta, "disk cutoff")
    b_lower = lower + eta + (c_lower + w) / 2
    deepening = []
    for degree in (2, 3, 4, 5, 6, 7, 8, 53, 1000):
        depth = min(Q(53, degree), b_lower / (2 * rho))
        gain = min((degree - Q(1, 2)) * (c_lower - w), b_lower / 2)
        require(depth > 0 and gain > 0, "conditional exponent must be positive")
        deepening.append([degree, int(100 * depth), int(depth * gain)])
    return {"columns": ["degree", "depth_lower_hundredths", "cubic_exponent_lower"],
            "at_actual_clearing": at_clearing, "after_full_clearing_and_window": deepening}


def jet(coefficients, modulus):
    """Value and first Hasse derivative of a cubic in (1,sqrt(2)) coordinates."""
    a, b, c, d = coefficients
    return ((a + 2 * c) % modulus, (b + 2 * d) % modulus,
            (b + 6 * d) % modulus, 2 * c % modulus)


def box_values(first_width, second_width):
    # Both integer coordinates have absolute value at most half the sum of widths.
    width = int((first_width + second_width) / 2)
    return [(u, v) for u, v in product(range(-width, width + 1), repeat=2)
            if in_box(u, v, first_width, second_width)]


def conditional_fibers(coarse, multiplier):
    modulus = coarse * multiplier
    widths = [(Q(1, 4), 42), (Q(1), 60)]
    boxes = [box_values(s, h) for s, h in widths]
    allowed = {tuple(v % modulus for v in left + right)
               for left, right in product(*boxes)}
    for values, (s, h) in zip(boxes, widths):
        require(4 * s * h < modulus**2, "fine modulus gives norm uniqueness")
        require(len({(u % modulus, v % modulus) for u, v in values}) == len(values),
                "distinct values in a box alias at the fine modulus")
        cosets = Counter((u % coarse, v % coarse) for u, v in values)
        require(max(cosets.values()) <= 1 + 4 * s * h / coarse**2,
                "coarse norm spacing")

    # Exhaust all fine coefficient vectors and separately count via field cosets.
    observed = Counter()
    for coeff in product(range(modulus), repeat=4):
        if jet(coeff, modulus) in allowed:
            observed[tuple(x % coarse for x in coeff)] += 1
    increments = Counter(jet(coeff, multiplier)
                         for coeff in product(range(multiplier), repeat=4))
    require(len(set(increments.values())) == 1, "unequal field-image fibers")
    require(len(increments) * 8 >= multiplier**4, "quadratic confluent index bound")
    fiber_size = multiplier**4 // len(increments)
    for coeff in product(range(coarse), repeat=4):
        initial = jet(coeff, modulus)
        compatible = sum(tuple((x + coarse * y) % modulus for x, y in zip(initial, step))
                         in allowed for step in increments)
        require(observed[coeff] == fiber_size * compatible,
                "conditional field-image count disagrees with exhaustive coefficients")
    return {"coarse": coarse, "fine": modulus, "coefficient_classes_tested": coarse**4,
            "fine_vectors_tested": modulus**4, "conditional_field_image_size": len(increments),
            "equal_fiber_size": fiber_size, "nonempty_coarse_classes": len(observed),
            "box_compatible_fine_vectors": sum(observed.values()),
            "largest_number_in_one_coarse_class": max(observed.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    lower, profile = clearing_profile()
    evidence = {"clearing": profile, "rates": rates(lower),
                "conditional_quadratic_boxes": [conditional_fibers(6, p) for p in (3, 4)]}
    result = json.dumps(evidence, indent=2) + "\n"
    if args.emit:
        print(result, end="")
    else:
        require(result == (HERE / "deeper-residues.json").read_text(), "certificate disagrees")
        print("Verified the clearing profile, cubic exponents, and all 436752 cubic coefficient")
        print("vectors above the 1296 coarse classes at each of moduli 18 and 24.")


if __name__ == "__main__":
    main()

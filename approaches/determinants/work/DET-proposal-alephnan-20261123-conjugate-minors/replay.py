"""Regenerate the exact leading-coefficient evidence and compare it with the saved file."""

import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from math import ceil, comb, factorial, floor, gcd, isqrt, lcm
from pathlib import Path
import sys

from blocks import (DESIGN, HERE, arcsine, base_specializations, differences,
                    exact_det, mod_det, residue, row_multiplier, top_blocks)
from base_matrices import base_matrix, chebyshev_rows, determinant_mod, row_form

sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def prime_numbers(lower, upper):
    return [p for p in range(lower, upper+1)
            if p >= 2 and all(p % k for k in range(2, isqrt(p)+1))]


def nullity_mod(matrix, p):
    rows = [[residue(x, p) for x in row] for row in matrix]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        top = rows[rank]
        inverse = pow(top[col], -1, p)
        for row in rows[rank+1:]:
            multiplier = row[col] * inverse % p
            if multiplier:
                for j in range(col, len(top)):
                    row[j] = (row[j] - multiplier*top[j]) % p
        rank += 1
    return len(rows[0]) - rank


def interpolate_full_top(left, slope, degree, p):
    constant = [[residue(x, p) for x in row] for row in left]
    linear = [[residue(x, p) for x in row] for row in slope]
    values = [
        determinant_mod([[a + k*b for a, b in zip(a_row, b_row)]
                         for a_row, b_row in zip(constant, linear)], p)
        for k in range(degree+2)
    ]
    for _ in range(degree):
        values = [(b-a) % p for a, b in zip(values, values[1:])]
    check(values[0] == values[1], "the next forward difference vanishes")
    return values[0]*pow(factorial(degree), -1, p) % p


def original_slopes():
    """Use (2.3) directly in the original row and column order at N=1."""
    n, b, q, g, h = DESIGN
    shift = n + b + q + g - 1
    chebyshev = chebyshev_rows(n-g-1, 1)
    # Cache each filtered monomial before inserting the Chebyshev row.
    filtered = [
        [4 * sum(w * arcsine(i-b-k-v) for v, w in enumerate(differences(q)))
         for k in range(n)]
        for i in range(shift+h+1)
    ]
    rows = []
    for r in range(n):
        weights = row_form(chebyshev[abs(r-g)], shift, h)
        rows.append([sum(w * filtered[i][k] for i, w in weights)
                     for k in range(n)])
    return rows


def cubic_pilot(left, slope):
    """Compare interpolation at 0,1,2,3 and column expansion about 2/3."""
    center = F(2, 3)

    def matrix_at(x):
        return [[left[i][k] + x*slope[i][k] for k in range(3)] for i in range(3)]

    v0, v1, v2, v3 = [exact_det(matrix_at(x)) for x in range(4)]
    cubic = (v3 - 3*v2 + 3*v1 - v0) / 6
    square = (v2 - 2*v1 + v0) / 2 - 3*cubic
    coefficients = [v0, v1 - v0 - square - cubic, square, cubic]
    centered = matrix_at(center)
    column_sums = []
    for j in range(4):
        mixed = []
        for chosen in combinations(range(3), j):
            matrix = [[slope[i][k] if k in chosen else centered[i][k]
                       for k in range(3)] for i in range(3)]
            mixed.append(exact_det(matrix))
        total = sum(mixed)
        shifted = sum(comb(k, j) * coefficients[k] * center**(k-j)
                      for k in range(j, 4))
        check(total == shifted, f"centered cubic coefficient {j}")
        column_sums.append(str(total))
    check(cubic != 0, "pilot degree")
    denominator = lcm(*(x.denominator for x in coefficients))
    integral = [int(x * denominator) for x in coefficients]
    content = gcd(*integral) * (1 if cubic > 0 else -1)
    primitive = [a // content for a in integral]
    for x in (F(-2), center, F(5, 3)):
        result = sum(a*x**i for i, a in enumerate(primitive))
        check(result * F(content, denominator) == exact_det(matrix_at(x)),
              f"primitive pilot at {x}")
    for terms in (128, 256, 512, 1024):
        low, high = polynomial_interval(primitive, enclosure(terms))
        if low > 0 or high < 0:
            break
    else:
        raise ArithmeticError("pilot sign unresolved within the declared precision budget")
    # Outward rounding with at least 24 bits of absolute or relative precision.
    nearest = min(abs(low), abs(high))
    scale = 2**max(24, 25 + nearest.denominator.bit_length()-nearest.numerator.bit_length())
    bounds = [F(floor(scale*low), scale), F(ceil(scale*high), scale)]
    check(bounds[0] > 0 or bounds[1] < 0, "outward-rounded pilot sign")
    return {
        "original_rows_and_columns": [0, 1, 2],
        "interpolation_nodes": [0, 1, 2, 3],
        "center": str(center),
        "rational_centered_coefficients_ascending": column_sums,
        "det_equals_primitive_times": str(F(content, denominator)),
        "primitive_coefficients_ascending": primitive,
        "degree": 3,
        "height": max(map(abs, primitive)),
        "l1_norm": sum(map(abs, primitive)),
        "ENC_0001_terms": terms,
        "outward_bounds_for_primitive_at_G": [str(x) for x in bounds],
    }


def small_frobenius_check(design, p):
    """Build all entries over Q at N=p, reduce them, then test the predicted blocks."""
    n, _, _, g, _ = design
    d = n-g
    ordinary, _, bottom = top_blocks(design, p)
    base, shifted, paired = top_blocks(design)
    digit = [(-1)**(j//2) * comb((p-1)//2, j//2) % p if j % 2 == 0 else 0
             for j in range(p)]
    direct = []
    for u in range(p):
        for i in range(n):
            row = []
            for v in range(p):
                for k in range(n):
                    column = k*p + v
                    if i < d:
                        actual = residue(ordinary[i*p+u][column], p)
                        entry = base[i][k] if u >= v else shifted[i][k]
                        predicted = digit[(u-v) % p] * residue(entry, p)
                    else:
                        actual = residue(p*p*bottom[(i-d)*p+u][column], p)
                        predicted = residue(paired[i-d][k], p) if u == v else 0
                    check(actual == predicted % p, f"digit block at {(p,i,k,u,v)}")
                    row.append(actual)
            direct.append(row)
    specializations = base_specializations(design)
    values = [mod_det(rows, p) for rows in specializations]
    expected = values[0] * pow(values[1]*values[2], (p-1)//2, p) % p
    value = determinant_mod(direct, p)
    check(value == expected, f"full digit determinant at {p}")
    defects = [nullity_mod(rows, p) for rows in specializations]
    defect = nullity_mod(direct, p)
    check(defect == defects[0] + (p-1)//2 * (defects[1]+defects[2]),
          f"full digit nullity at {p}")
    return {"prime": p, "matrix_size": n*p, "entries_checked": (n*p)**2,
            "base_residues_0_plus_minus": values, "reordered_determinant_mod_p": value,
            "base_nullities": defects, "direct_nullity": defect}


def actual_design_entries():
    """Check a full-scale index without constructing its 4582-by-4582 matrix."""
    p = 79
    p2 = p*p
    n, b, q, g, h = (a*p for a in DESIGN)
    length = n+b+q
    base, shifted, paired = top_blocks()
    slope_weights = differences(h+q)
    slopes = []
    for i, k, u, v in ((0, 16, 5, 3), (0, 16, 3, 5), (4, 5, 78, 0),
                       (52, 57, 1, 2), (30, 10, 7, 2), (0, 57, 3, 4)):
        exponent = 2*g+h+q + p*(i-k)+u-v
        rational = sum(w*arcsine(exponent-j) for j, w in enumerate(slope_weights))
        digit = (u-v) % p
        weight = (-1)**(digit//2)*comb((p-1)//2, digit//2) if digit % 2 == 0 else 0
        predicted = weight*residue(base[i][k] if u >= v else shifted[i][k], p)
        check(residue(rational, p) == predicted % p, "actual-design slope entry at 79")
        slopes.append([i, k, u, v, residue(rational, p2)])

    # Compute p*H_j mod p^2 directly. Keep every shift in both original filters.
    harmonic = [0]
    scaled_reciprocals = [0]
    for j in range(1, length+g+h):
        summand = p*pow(j, -1, p2) if j % p else pow(j//p, -1, p2)
        scaled_reciprocals.append(summand)
        harmonic.append((harmonic[-1]+summand) % p2)
    row_weights = [w % p2 for w in differences(h)]
    col_weights = [w % p2 for w in differences(q)]
    lower = []
    for i, k, u, v in ((0, 0, 1, 1), (4, 57, 78, 78), (0, 9, 1, 2), (2, 37, 78, 1)):
        value = 0
        for a, row_weight in enumerate(row_weights, length+p*i+u):
            for j, col_weight in enumerate(col_weights, b+p*k+v):
                value += row_weight*col_weight*(harmonic[a]-harmonic[j])*scaled_reciprocals[a-j]
        expected = residue(paired[i][k], p) if u == v else 0
        check(value % p == expected, "actual-design paired entry at 79")
        lower.append([i, k, u, v, value % p2])
    return {"p": p, "entry_order": ["coarse_row", "coarse_column", "row_digit", "column_digit",
                                   "direct_value_mod_p_squared"],
            "slope": slopes, "p_squared_times_paired": lower}


def certificate():
    matrices = base_specializations()
    base_dets = [exact_det(rows) for rows in matrices]
    check(all(base_dets), "three rational base determinants")
    local = {}
    for p in (79, 101, 997, 1009, 1013):
        values = [mod_det(rows, p) for rows in matrices]
        check(values == [residue(x, p) for x in base_dets], f"exact and modular at {p}")
        check(all(values), f"unit base determinants at {p}")
        local[str(p)] = {
            "base_0_plus_minus": values,
            "reordered_scaled_top_determinant": values[0]*pow(values[1]*values[2], (p-1)//2, p) % p,
        }
    exceptional = {}
    for p in prime_numbers(79, 5000):
        if any(det.numerator % p == 0 for det in base_dets):
            defects = [nullity_mod(rows, p) for rows in matrices]
            exceptional[str(p)] = {
                "base_nullities_0_plus_minus": defects,
                "scaled_top_nullity_by_formula": defects[0] + (p-1)//2 * sum(defects[1:]),
            }

    n, _, _, g, _ = DESIGN
    d = n-g
    left = base_matrix()[:n]
    slopes = original_slopes()
    paired = [[a-b for a, b in zip(left[g-s], left[g+s])] for s in range(1, g+1)]
    perm_sign = (-1)**(g*d + comb(g, 2))
    original = perm_sign * exact_det(slopes[g:] + paired)
    check(original == row_multiplier(DESIGN) * base_dets[0], "signed raw top coefficient at N=1")
    interpolated = interpolate_full_top(left, slopes, d, 1009)
    check(interpolated == residue(original, 1009) != 0, "full 58-by-58 interpolation")

    eta = F("54.68745")
    content_threshold = (2*d-eta)/2
    trace_radius_rate = (2*d-eta)/d
    check(2*F("0.48") < trace_radius_rate, "rational trace spacing margin")
    toy_design = (3, 1, 1, 1, 1)
    return {
        "design_n_b_q_g_h": DESIGN,
        "base_determinants_0_plus_minus": [str(x) for x in base_dets],
        "index_prime_checks": local,
        "base_numerator_exceptions_primes_79_to_5000": exceptional,
        "N1_signed_raw_leading_coefficient": str(original),
        "N1_full_leading_coefficient_mod_1009_from_55_evaluations": interpolated,
        "N1_principal_block": cubic_pilot(left, slopes),
        "actual_design_spot_checks": actual_design_entries(),
        "content_threshold": str(content_threshold),
        "raw_trace_radius_rate": str(trace_radius_rate),
        "small_design": toy_design,
        "small_design_direct_lifts": [small_frobenius_check(toy_design, p) for p in (11, 13, 17, 47)],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the complete regenerated JSON")
    args = parser.parse_args()
    data = json.dumps(certificate(), indent=2) + "\n"
    if args.emit:
        print(data, end="")
        return
    expected = (Path(__file__).with_name("certificate.json")).read_text(encoding="utf-8")
    if data != expected:
        raise SystemExit("Recomputed data differ from certificate.json")
    print("Exact 58-by-58 determinants, full and cubic interpolation, exceptional primes, "
          "and four complete small-design Frobenius lifts match certificate.json.")


if __name__ == "__main__":
    main()

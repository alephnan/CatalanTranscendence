"""Reproduce the signed top-two block, exact pencil checks and rate bounds."""

import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from math import ceil, comb, factorial, floor, gcd, lcm
import sys

from pencil import (HERE, interpolated_coefficients, paired, pencil,
                    projected_diagonal, shifted, specialize)
from blocks import DESIGN, arcsine, exact_det, residue, row_multiplier, top_blocks
from base_matrices import determinant_mod

sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

CENTER = F(2, 3)
TRACE = F(2)
AUX_PRIME = 1009


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def signs(values):
    return "".join("+" if x > 0 else "-" if x < 0 else "0" for x in values)


def rational_interval(low, high, precision=25):
    """Outward dyadic rounding, absolute or relative when close to zero."""
    nearest = min(abs(low), abs(high))
    bits = precision
    if nearest:
        bits += max(0, nearest.denominator.bit_length()-nearest.numerator.bit_length())
    scale = 2**bits
    return [str(F(floor(scale*low), scale)), str(F(ceil(scale*high), scale))]


def sign_resolved(coeff, trace=None):
    for terms in (96, 192, 384, 768, 1536):
        lo, hi = enclosure(terms)
        if trace is not None:
            lo, hi = trace-hi, trace-lo
        left, right = polynomial_interval(coeff, (lo, hi))
        if left*right > 0:
            bounds = rational_interval(left, right)
            check(F(bounds[0])*F(bounds[1]) > 0, "Outward rounding lost the sign")
            return {"enclosure_terms": terms, "bounds": bounds}
    raise ArithmeticError("Sign unresolved at maximum Catalan enclosure precision")


def cancellation_ratio(trace_offset, m):
    """At t=2/3, enclose the signed pair divided by its two absolute terms."""
    glo, ghi = enclosure(128)
    yl, yh = TRACE-ghi-CENTER, TRACE-glo-CENTER
    offset = m*CENTER + trace_offset
    check(0 < yl <= yh and (yl+offset)*(yh+offset) > 0, "Ratio crosses a sign change")
    endpoint_values = [abs(y+offset)/(abs(y)+abs(offset)) for y in (yl, yh)]
    # The signs of y and y+offset are fixed, so this linear fraction is monotone.
    return rational_interval(min(endpoint_values), max(endpoint_values))


def norm_control(coeff, content, leading_sign):
    """Use the separate nonmonic test polynomial 2X^2-4X+1."""
    # Reduce by X^2=2X-1/2, then multiply the values at the two roots.
    c0 = c1 = F(0)
    for a in reversed(coeff):
        c0, c1 = a - c1/2, c0+2*c1
    primitive_norm = c0*c0 + 2*c0*c1 + F(1, 2)*c1*c1
    m = len(coeff)-1
    raw_coeff = [leading_sign*content*x for x in coeff]
    sylvester = []
    for i in range(m):
        sylvester.append([0]*i + [2, -4, 1] + [0]*(m-1-i))
    for i in range(2):
        sylvester.append([0]*i + list(reversed(raw_coeff)) + [0]*(1-i))
    raw_resultant = exact_det(sylvester)
    normalized = 2**m * primitive_norm
    check(normalized.denominator == 1 and normalized != 0, "Nonzero integer resultant")
    check(raw_resultant == content**2 * normalized, "The same primitive scale appears twice")
    k, w = coeff[-1], coeff[-2]
    # With X^2-2X+1/2=0, these are the two coordinates of b_*(k z+w).
    # The rational center costs b_*=6, and the root itself costs b_*=2.
    form_norms = {}
    for label, b_star, const, linear in (
        ("rational_center", 6, k*(2+(m-1)*CENTER)+w, -k),
        ("root_center", 2, 2*k+w, (m-2)*k),
    ):
        val = b_star**2*(const*const+2*const*linear+F(1, 2)*linear*linear)
        check(val.denominator == 1 and val != 0, "Top-pair quadratic integer norm")
        form_norms[label] = int(val)
    return {"quadratic_ascending": [1, -4, 2],
            "primitive_resultant": int(normalized), "raw_resultant": int(raw_resultant),
            "top_pair_integer_norms": form_norms}


def finite_pencil(index):
    g = 5*index
    rows = [g-2, g-1, g, g+1, g+2, 2*g+1]
    columns = list(range(6))
    left, slope = pencil(index, rows, columns)
    stack, upper, orientation = paired(index, rows, left, slope)
    m = len(upper)
    raw_top = orientation * exact_det(stack)
    check(raw_top != 0, "Six-row top stack is singular")
    diagonal = projected_diagonal(stack, upper)
    center_diag = [x+CENTER for x in diagonal]
    expected = shifted(interpolated_coefficients(
        [exact_det(specialize(left, slope, j)) for j in range(m+1)]), CENTER)
    top_and_lower = [orientation*exact_det(stack[:i] + [row] + stack[i+1:])
                     for i, row in enumerate(specialize(upper, stack[:m], CENTER))]
    check(expected[-1] == raw_top and expected[-2] == sum(top_and_lower),
          "One-row expansion versus original-matrix interpolation")
    check(top_and_lower == [raw_top*x for x in center_diag], "Projected diagonal signs")
    # A column expansion uses the unpaired six-by-six matrix in its original order.
    centered = specialize(left, slope, CENTER)
    for j in (m-1, m):
        total = F(0)
        for chosen in combinations(columns, j):
            matrix = [[slope[u][k] if k in chosen else centered[u][k] for k in columns]
                      for u in range(len(rows))]
            total += exact_det(matrix)
        check(total == expected[j], "Original-column multilinearity")
    coeff = shifted(expected, -CENTER)
    for x in (F(-2), CENTER, F(7, 5)):
        check(sum(a*x**j for j, a in enumerate(coeff)) == exact_det(specialize(left, slope, x)),
              "Off-grid full determinant")
    clearing = 3*lcm(*(v.denominator for v in coeff))
    raw = [int(v*clearing) for v in coeff]
    content = gcd(*raw)
    leading_sign = 1 if raw[-1] > 0 else -1
    primitive = [leading_sign*v//content for v in raw]
    # Symbolically compare the two-term sum at G' = r - X for both centers.
    for x in (F(-7, 3), F(2, 5), F(1), F(11, 10), F(4)):
        for t in (CENTER, x):
            y = TRACE-x-t
            block = sum(shifted(coeff, t)[j]*y**j for j in (m-1, m))
            check(block == raw_top*y**(m-1)*(TRACE-x+(m-1)*t+sum(diagonal)),
                  "Signed block under conjugate substitution")
    # For the next order, reduce the polynomial in the center X modulo X^2-rX+s.
    for rational_trace, norm in ((F(2), F(1, 2)), (F(-3, 2), F(-1, 7))):
        k, w, v = reversed(coeff[-3:])
        powers = [F(0)]*3
        for j in range(m-2, m+1):
            for i in range(j, m+1):
                for h in range(j-m+3):
                    power = i-j+h
                    powers[power] += (coeff[i]*comb(i, j)*comb(j-m+2, h)
                                      *rational_trace**(j-m+2-h)*(-2)**h)
        constant = v + rational_trace*w + k*(rational_trace**2-F(m*m-5*m+8, 2)*norm)
        linear = (m-3)*(w+F(m, 2)*rational_trace*k)
        check((powers[0]-norm*powers[2], powers[1]+rational_trace*powers[2])
              == (constant, linear), "Two coordinates of the three-order test")
    return {
        "index": index, "rows": rows, "columns": columns, "degree": m,
        "ranks_slope_antisymmetric_stack": [m, len(rows)-m, len(rows)],
        "orientation": orientation, "row_replacement_signs_at_2_over_3": signs(top_and_lower),
        "normalized_diagonal_at_2_over_3": list(map(str, center_diag)),
        "shifted_top_two_ascending": list(map(str, expected[-2:])),
        "signed_to_absolute_ratio_at_trace_2_and_center_2_over_3":
            cancellation_ratio(sum(diagonal), m),
        "pilot_clearing": clearing, "pilot_content": content, "leading_sign": leading_sign,
        "positive_leading_primitive_coefficients_ascending": primitive,
        "height": max(map(abs, primitive)), "l1": sum(map(abs, primitive)),
        "primitive_at_G": sign_resolved(primitive),
        "primitive_at_2_minus_G": sign_resolved(primitive, TRACE),
        "quadratic_normalization_control": norm_control(primitive, content, leading_sign),
    }


def slope_signs(index):
    order = 6*index

    def c(j):
        return sum(comb(order, a)*arcsine(j-a) for a in range(min(order, j)+1))

    j = order+1
    negative = c(j)**2-c(j-1)*c(j+1)
    check(negative < 0, "Strict arcsine Hankel inequality")
    # The positive minor at central coefficient index 0 is triangular with c(0)=1.
    check(c(0) == 1, "Slope edge coefficient")
    return {"index": index, "negative_minor_start_column": 10*index-1,
            "negative_minor_numerator_denominator_hex":
                [hex(negative.numerator), hex(negative.denominator)],
            "positive_minor_start_column": 16*index, "positive_minor": 1}


def full_profile(index):
    rows = list(range(58*index))
    left, slope = pencil(index, rows, rows)
    stack, upper, orientation = paired(index, rows, left, slope)
    diagonal = projected_diagonal(stack, upper)
    trace = sum(diagonal)
    m = len(diagonal)
    shifted_diagonal = [d + CENTER for d in diagonal]
    glo, ghi = enclosure(192)
    centered_trace = rational_interval(trace + m*glo, trace + m*ghi, precision=35)
    prime = AUX_PRIME
    reduced_stack = [[residue(x, prime) for x in row] for row in stack]
    leading = orientation*determinant_mod(reduced_stack, prime) % prime
    check(leading != 0, "Full top coefficient mod auxiliary prime")
    # Forward differences at independent integer arguments in the original row order.
    # Order m-1 of X^m at zero contributes (m-1)! times C(m,2).
    left_mod = [[residue(x, prime) for x in row] for row in left]
    slope_mod = [[residue(x, prime) for x in row] for row in slope]
    mod_stack, mod_upper, mod_orientation = paired(index, rows, left_mod, slope_mod, prime)
    check(mod_orientation == orientation and mod_stack == reduced_stack, "Modular pairing")
    check(projected_diagonal(mod_stack, mod_upper, prime) == [residue(x, prime) for x in diagonal],
          "Every projected diagonal over the auxiliary field")
    values = [determinant_mod(specialize(left_mod, slope_mod, j), prime)
              for j in range(m+2)]
    for _ in range(m-1):
        values = [(b-a) % prime for a, b in zip(values, values[1:])]
    penultimate = (values[0]*pow(factorial(m-1), -1, prime)-comb(m, 2)*leading) % prime
    check((values[1]-values[0]) % prime == (values[2]-values[1]) % prime
          == factorial(m)*leading % prime, "Full leading finite differences")
    check(penultimate == leading*residue(trace, prime) % prime, "Full penultimate coefficient")
    exact_slope, _, lower = top_blocks(index=index)
    mono_top_mod = determinant_mod([[residue(x, prime) for x in row]
                                    for row in exact_slope+lower], prime)
    check(leading == row_multiplier(DESIGN, index)*mono_top_mod % prime,
          "Monomial transform orientation and multiplier")
    if index == 1:
        kn = exact_det(exact_slope+lower)
        check(row_multiplier(DESIGN)*kn == orientation*exact_det(stack),
              "Full rational leading coefficient in both row bases")
        common = 2**(m*16+2*m+4) * lcm(*range(1, 79))**10 * factorial(79)**2
        check((common*kn).denominator == (common*kn*trace).denominator == 1,
              "Common rational denominator for the two base orders")
    return {"index": index, "dimension": len(rows), "degree": m, "orientation": orientation,
            "ranks_slope_antisymmetric_stack": [m, 5*index, 58*index],
            "normalized_row_replacement_signs_at_2_over_3": signs(shifted_diagonal),
            "penultimate_over_leading_at_0_hex": [hex(trace.numerator), hex(trace.denominator)],
            "penultimate_over_leading_at_G": centered_trace,
            "signed_to_absolute_ratio_at_trace_2_and_center_2_over_3":
                cancellation_ratio(trace, m),
            "original_grid_mod_1009": [0, m+1],
            "unshifted_top_two_mod_1009_ascending": [penultimate, leading]}


def clearing_envelope():
    """Check the common affine minorant on both sides of every breakpoint."""
    envelope = [(F(59, 2), 116, 0), (44, 84, 0), (70, 148, -2), (78, 78, -1)]
    pdf = [(F(75, 2), 116, 0), (39, 133, -1), (F(89, 2), 128, -1),
           (70, 148, -2), (78, 78, -1)]
    source = [(F(59, 2), 116, 0), (F(69, 2), 175, -2), (39, 106, 0),
              (F(81, 2), 184, -2), (48, 265, -4), (69, 217, -3),
              (70, 148, -2), (78, 78, -1)]
    breaks = sorted({F(0)} | {F(end) for pieces in (envelope, pdf, source)
                               for end, _, _ in pieces})
    area = F(0)
    for left, right in zip(breaks, breaks[1:]):
        mid = (left+right)/2
        def values(pieces):
            _, intercept, slope = next(piece for piece in pieces if mid < piece[0])
            return [intercept+slope*x for x in (left, right)]
        lower = values(envelope)
        for pieces in (pdf, source):
            check(all(x <= y for x, y in zip(lower, values(pieces))), "Pole-count envelope")
        area += (right-left)*sum(lower)/2
    check(area == 5556, "Clearing envelope area")
    return area


def rates():
    # log(2) = 2 atanh(1/3). Bound the positive tail by a geometric series.
    q, terms = F(1, 3), 30
    lo = 2*sum(q**(2*j+1)/(2*j+1) for j in range(terms))
    hi = lo + 2*q**(2*terms+1)/((2*terms+1)*(1-q*q))
    area = clearing_envelope()
    denom_floor = area-58*(F(53, 2)-F(16, 7))
    binary_loss = 2*(53*16) + 6*53 - F(53**2+5**2, 2)
    odd_loss = 2*(2*5*78)
    check(binary_loss == 597 and odd_loss == 1560, "Coefficient accounting")
    lower = denom_floor-odd_loss-binary_loss*hi
    upper = denom_floor-odd_loss-binary_loss*lo
    eta = F("54.68745")
    check(lower > F("2177.76256") and (lower-eta)/2 > F("1061.53755"), "Displayed rates")
    return {"pole_envelope_area": str(area), "denominator_floor": str(denom_floor), "bare_loss": "1560 + 597 log(2)",
            "signed_raw_rate": rational_interval(lower, upper, precision=42),
            "necessary_content_rate_at_zero_margin":
                rational_interval((lower-eta)/2, (upper-eta)/2, precision=42)}


def check_lower_minors():
    _, _, block = top_blocks()
    cols = (0, 7, 18, 40, 57)
    counts = []
    for size in range(1, 6):
        count = 0
        for rr in combinations(range(5), size):
            for cc in combinations(cols, size):
                check(exact_det([[block[i][j] for j in cc] for i in rr]) > 0,
                      "Strict total positivity of the lower block")
                count += 1
        counts.append(count)
    return {"index": 1, "rows": list(range(5)), "columns": cols, "counts_by_size": counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-prime", action="store_true",
                        help="also replay the exact 116-row profile at prime index two")
    parser.add_argument("--emit", action="store_true", help="emit regenerated JSON")
    args = parser.parse_args()
    if args.full_prime:
        name, result = "full-prime.json", full_profile(2)
    else:
        name = "certificate.json"
        result = {"design_n_b_q_g_h": DESIGN, "rational_center": str(CENTER),
                  "sample_trace": str(TRACE), "rate_bounds": rates(),
                  "six_row_original_pencils": [finite_pencil(i) for i in (1, 2, 3)],
                  "slope_minor_checks": [slope_signs(i) for i in (1, 2, 3, 79)],
                  "paired_minor_checks": check_lower_minors(), "full_base": full_profile(1)}
    actual = json.dumps(result, indent=2)+"\n"
    if args.emit:
        print(actual, end="")
        return
    check(actual == (HERE/name).read_text(encoding="utf-8"), "Certificate mismatch: "+name)
    print("Matched "+name)


if __name__ == "__main__":
    main()

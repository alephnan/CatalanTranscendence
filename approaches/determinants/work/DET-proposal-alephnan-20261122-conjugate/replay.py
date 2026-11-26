"""Replay the three original determinant certificates and the conjugate tests."""

import argparse
import gzip
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from checks import direct_checks, polynomial_gcd, source_table
from intervals import (
    absolute,
    catalan_ball,
    compact,
    dyadic_center,
    evaluate,
    multiply,
    root_radius,
    translate,
)
from pencil import primitive_pencil
from reconstruct import modular_reconstruction
from traces import bounded_traces


HERE = Path(__file__).resolve().parent
CENTER_BITS = 256
FIELD = 1000003


def load_polynomials():
    with gzip.open(HERE / "polynomials.json.gz", "rt", encoding="utf-8") as source:
        records = json.load(source)
    if [r["index"] for r in records] != [1, 2, 3]:
        raise ValueError("unexpected construction indices")
    for record in records:
        coefficients = [int(v, 16) for v in record["coefficients_ascending_hex"]]
        scale = Fraction(
            *(int(v, 16) for v in record["raw_to_primitive_multiplier_hex"])
        )
        if int(record["height_hex"], 16) != max(map(abs, coefficients)):
            raise ValueError("height mismatch")
        if int(record["length_hex"], 16) != sum(map(abs, coefficients)):
            raise ValueError("length mismatch")
        yield record["index"], coefficients, scale


def floor_log2(ball, bits):
    lo, hi = ball
    if lo <= 0 or lo.bit_length() != hi.bit_length():
        raise ValueError("power-of-two bin unresolved")
    return lo.bit_length() - 1 - bits


def measurements(index, coeffs, scale, center):
    degree = len(coeffs) - 1
    lead = coeffs[-1]
    height = max(map(abs, coeffs))
    length = sum(map(abs, coeffs))
    if lead <= 0 or gcd(*coeffs) != 1 or degree != 44 * index:
        raise ValueError("normalization or observed degree mismatch")
    bits = ((height.bit_length() * 5 // 4 + 511) // 256) * 256
    g = catalan_ball(bits)
    signed = evaluate(coeffs, g, bits)
    val = absolute(signed)
    if not val[0]:
        raise ValueError("evaluation at G unresolved")
    lead_score = tuple(lead * x for x in val)
    length_score = tuple(length * x for x in val)
    s_log = floor_log2(lead_score, bits)
    proximity = s_log // degree
    if lead_score[0] <= 1 << (bits + degree * proximity):
        raise ValueError("strict root-proximity threshold unresolved")
    shifted = translate(coeffs, center, CENTER_BITS)
    radius = root_radius(shifted, CENTER_BITS)
    squarefree = coeffs[-1] % FIELD != 0 and polynomial_gcd(
        coeffs, [i * x for i, x in enumerate(coeffs) if i], FIELD
    ) == [1]
    alternating = all(v * (-1) ** (degree - k) > 0 for k, v in enumerate(coeffs))
    if not squarefree or not alternating:
        raise ValueError("shape check failed")
    traces = {}
    for trace in (0, 1, 2):
        conjugate_ball = ((trace << bits) - g[1], (trace << bits) - g[0])
        other = absolute(evaluate(coeffs, conjugate_ball, bits))
        product = multiply(val, other, bits)
        traces[str(trace)] = {
            "abs_product": compact(product, bits),
            "floor_log2": floor_log2(product, bits),
        }
    endpoints = gcd(coeffs[0], lead)
    packed_value = compact(val, bits)
    raw_limit = 64 * index
    raw_traces = bounded_traces(coeffs, packed_value, radius, proximity, raw_limit)
    weighted_traces = bounded_traces(
        coeffs, packed_value, radius, proximity, 512, raw_limit
    )
    result = {
        "index": index,
        "degree": degree,
        "height_bits": height.bit_length(),
        "length_bits": length.bit_length(),
        "evaluation_bits": bits,
        "P_at_G": compact(signed, bits),
        "floor_log2_abs_value": floor_log2(val, bits),
        "leading_score": compact(lead_score, bits),
        "floor_log2_leading_score": s_log,
        "length_score": compact(length_score, bits),
        "floor_log2_length_score": floor_log2(length_score, bits),
        "all_roots_radius_exponent": radius,
        "necessary_root_proximity_exponent": proximity,
        "squarefree_modulo": FIELD,
        "strictly_alternating": alternating,
        "gcd_constant_and_leading": endpoints,
        "gcd_with_P_at_1": gcd(endpoints, sum(coeffs)),
        "trace_probes": traces,
        "direct_modular_determinants": direct_checks(index, coeffs, scale),
        "unweighted_trace_cover": raw_traces,
        "weighted_trace_cover": weighted_traces,
    }
    if index == 1:
        # An odd numerator makes the denominator exactly 2^384. At this trace
        # the unweighted product passes the <1 test while the resultant does not.
        denom_bits = 384
        numerator = dyadic_center(denom_bits + 1) | 1
        scaled_trace = numerator << (bits - denom_bits)
        other = absolute(
            evaluate(coeffs, (scaled_trace - g[1], scaled_trace - g[0]), bits)
        )
        product = multiply(val, other, bits)
        raw_log = floor_log2(product, bits)
        if raw_log >= 0 or raw_log + degree * denom_bits < 1:
            raise ValueError("dyadic trace discrimination failed")
        result["dyadic_trace_example"] = {
            "numerator_hex": hex(numerator),
            "denominator_exponent": denom_bits,
            "unweighted_product": compact(product, bits),
            "floor_log2_unweighted": raw_log,
            "floor_log2_weighted": raw_log + degree * denom_bits,
        }
    return result


def certificate(records):
    center = dyadic_center(CENTER_BITS)
    output = {
        "design": [48, 7, 4, 4, 2],
        "interval_format": "[lower,upper,exponent] means [lower,upper] times 2^exponent",
        "center_bits": CENTER_BITS,
        "floor_G_times_center_denominator_hex": hex(center),
        "source_table_determinants_mod_101": source_table(),
        "pairwise_coprime_modulo": FIELD,
        "indices": [],
    }
    seen = []
    for n, coeffs, scale in records:
        for old in seen:
            if polynomial_gcd(old, coeffs, FIELD) != [1]:
                raise ValueError("common factor in the comparison field")
        seen.append(coeffs)
        output["indices"].append(measurements(n, coeffs, scale, center))
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rebuild",
        type=int,
        choices=(1, 2, 3),
        nargs="+",
        help="also reconstruct every coefficient at these indices",
    )
    parser.add_argument(
        "--engine",
        type=Path,
        help="compiled modular_pencil executable (otherwise exact Python interpolation)",
    )
    args = parser.parse_args()
    if args.engine and not args.rebuild:
        parser.error("--engine requires --rebuild")
    records = list(load_polynomials())
    actual = certificate(records)
    expected = json.loads((HERE / "certificate.json").read_text(encoding="utf-8"))
    if actual != expected:
        raise SystemExit("FAIL: changed certificate")
    for row in actual["indices"]:
        print(
            f"N={row['index']} degree={row['degree']} floor_log2|P(G)|={row['floor_log2_abs_value']} "
            f"floor_log2(length*|P(G)|)={row['floor_log2_length_score']} "
            f"root_radius<2^-{row['all_roots_radius_exponent']} trace_denominator<=2^512"
        )
    for n, coeffs, scale in records:
        if args.rebuild and n in args.rebuild:
            outcome = (
                modular_reconstruction(n, str(args.engine.resolve()))
                if args.engine
                else primitive_pencil(n)
            )
            if outcome != (coeffs, scale):
                raise SystemExit(f"FAIL: reconstruction at N={n}")
            print(f"N={n} all coefficients and signed rational multiplier matched")
    print("PASS")


if __name__ == "__main__":
    main()

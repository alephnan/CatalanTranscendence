"""Certified nearest q^j G^e residues, using termwise integer BBP enclosures."""

import argparse
import hashlib
import json
from pathlib import Path

# Bailey--Borwein--Mattingly--Wightwick, formula (18), with weight 4096^(-k-1).
COEFFICIENTS = {
    2: 36864, 3: -30720, 4: -30720, 6: -6144, 7: -1536, 9: 2304,
    10: 2304, 11: 384, 12: 1536, 14: 768, 15: 480, 19: 24,
    20: -120, 21: -36, 22: 48, 23: -6,
}


def split_residue(first, after, residue):
    """Return (A,D) with A/D = sum 4096^(after-1-k)/(24k+residue)^2."""
    if after-first == 1:
        return 1, (24*first+residue)**2
    middle = (first+after)//2
    left, left_den = split_residue(first, middle, residue)
    right, right_den = split_residue(middle, after, residue)
    return ((left*right_den << (12*(after-middle))) + right*left_den,
            left_den*right_den)


def catalan_interval(bits, binary_split=False):
    blocks = bits // 12
    lo = 0
    if binary_split and blocks:
        for j, c in COEFFICIENTS.items():
            numerator, denominator = split_residue(0, blocks, j)
            lo += ((c*numerator) << (bits-12*blocks)) // denominator
        floor_count = len(COEFFICIENTS)
    else:
        for k in range(blocks):
            shift = bits - 12*(k+1)
            for j, c in COEFFICIENTS.items():
                lo += (c << shift) // (24*k+j)**2
        floor_count = len(COEFFICIENTS)*blocks
    # The omitted blocks after multiplying by 2^bits have total absolute value
    # <= sum|c| 2^(bits-12*blocks) / (4095 (24*blocks+2)^2).
    top = sum(map(abs, COEFFICIENTS.values())) << (bits-12*blocks)
    bottom = 4095*(24*blocks+2)**2
    tail = (top+bottom-1)//bottom
    return lo-tail, lo+floor_count+tail


def powers_interval(degree, bits, binary_split=False):
    lo, hi = catalan_interval(bits, binary_split)
    scale = 1 << bits
    assert 0 < lo < hi < scale
    a = b = scale
    yield a, b
    for _ in range(degree):
        # All endpoints are nonnegative.
        a = (a*lo) >> bits
        b = -((-b*hi) >> bits)
        yield a, b


def generate(degree, width, count, output, binary_split=False):
    bits = width*count + 80
    q = 1 << width
    rows = [[] for _ in range(count)]
    min_gap_bits = 0
    min_location = None
    maximum_interval_width = 0
    for e, (a,b) in enumerate(powers_interval(degree, bits, binary_split)):
        maximum_interval_width = max(maximum_interval_width, b-a)
        for j in range(1, count+1):
            shift = bits-width*j
            half = 1 << (shift-1)
            r = (a+half) >> shift
            assert r == (b+half) >> shift
            center = r << shift
            gap = min(a-center+half, center+half-b)
            assert gap > 0
            # gap/2^shift >= 2^(-lost); no ambiguity at a rounding boundary.
            lost = shift-(gap.bit_length()-1)
            if lost > min_gap_bits:
                min_gap_bits, min_location = lost, (j,e)
            rows[j-1].append(r & (q-1))
    result = {
        "degree": degree, "block_bits": width, "blocks": count,
        "rounding": "nearest; unique on each certified interval",
        "work_bits": bits, "max_power_interval_width_ulp": maximum_interval_width,
        "min_rounding_gap_ge_2_pow_minus": min_gap_bits, "example_location": min_location,
        "block_digits": rows,
    }
    path = Path(output) / f"gpow-r{degree}-b{width}-m{count}.json"
    tmp = path.with_suffix(".tmp")
    with tmp.open("w") as handle:
        json.dump(result, handle, separators=(",",":"))
        handle.write("\n")
    tmp.rename(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    print(path.name, digest, "minimum gap >=", f"2^-{min_gap_bits}", "near", min_location, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degree", type=int)
    parser.add_argument("bits", type=int)
    parser.add_argument("blocks", type=int)
    parser.add_argument("--output", default=Path(__file__).parent)
    parser.add_argument("--binary-split", action="store_true")
    options = parser.parse_args()
    generate(options.degree, options.bits, options.blocks, options.output, options.binary_split)

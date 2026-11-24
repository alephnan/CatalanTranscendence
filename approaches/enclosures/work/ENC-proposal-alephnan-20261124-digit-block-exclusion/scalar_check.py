"""Verify a rational separator for the constant coefficient using certified intervals."""
import argparse
import json
from pathlib import Path

from generate_blocks import catalan_interval, powers_interval


def power_interval(exponent, lower, upper, bits):
    """Outward-rounded bounds for 2**bits times G**exponent."""
    scale = 1 << bits
    result_lower = result_upper = scale
    while exponent:
        if exponent & 1:
            result_lower = (result_lower * lower) >> bits
            result_upper = (result_upper * upper + scale - 1) >> bits
        exponent >>= 1
        if exponent:
            lower = (lower * lower) >> bits
            upper = (upper * upper + scale - 1) >> bits
    return result_lower, result_upper


def interval_distance_lower(lower, upper, modulus):
    """Lower bound for the distance from [lower, upper] to a multiple of modulus."""
    if (lower + modulus - 1) // modulus <= upper // modulus:
        return 0
    return min(lower % modulus, (-upper) % modulus)


def bridge_distance(record, numerator, lower_g, upper_g, bits):
    start = record.get('bridge_start', record['tail_start'])
    stop = record['tail_start']
    scale = 1 << bits
    modulus = record['denominator'] * scale
    lower, upper = power_interval(start, lower_g, upper_g, bits)
    smallest = modulus
    for _ in range(start, stop):
        scaled_lower, scaled_upper = sorted((numerator * lower, numerator * upper))
        for constant in range(1, record['length']):
            # Negating the polynomial makes its constant positive. The high
            # coefficient may have either sign, and has absolute value one.
            origin = constant * scale
            for left, right in ((scaled_lower, scaled_upper), (-scaled_upper, -scaled_lower)):
                distance = interval_distance_lower(origin + left, origin + right, modulus)
                smallest = min(smallest, distance)
        lower = (lower * lower_g) >> bits
        upper = (upper * upper_g + scale - 1) >> bits
    return smallest


def check(record, quiet=False):
    numerator = int(record['numerator_hex'], 16)
    denominator = record['denominator']
    degree = record['degree']
    length = record['length']
    separation_bits = record['separation_bits']
    tail_start = record['tail_start']
    bridge_start = record.get('bridge_start', tail_start)
    if not (denominator > length > 1 and numerator % denominator == 1):
        raise ValueError('invalid offset for the claimed coefficient length')
    if not (separation_bits > 0 and 1 <= degree < bridge_start <= tail_start):
        raise ValueError('invalid separation exponent or range')

    bits = max(separation_bits, abs(numerator).bit_length()) + 128
    scale = 1 << bits
    modulus = denominator * scale
    scaled_separation = scale >> separation_bits
    powers = iter(powers_interval(degree, bits, binary_split=True))
    next(powers)  # The constant coordinate uses numerator ≡ 1 (mod denominator).
    worst_distance = 0
    worst_exponent = 0
    for exponent, (lower, upper) in enumerate(powers, 1):
        lower, upper = sorted((numerator * lower, numerator * upper))
        nearby = (lower + upper + modulus) // (2 * modulus)
        distance = max(abs(lower - nearby * modulus), abs(upper - nearby * modulus))
        if distance > worst_distance:
            worst_distance, worst_exponent = distance, exponent

    lower_g, upper_g = catalan_interval(bits, binary_split=True)
    _, upper_tail = power_interval(tail_start, lower_g, upper_g, bits)
    tail_cost = abs(numerator) * (scaled_separation + upper_tail) + (length - 1) * worst_distance
    if not quiet:
        print(f'degree {degree}, length {length}, maximum distance at power {worst_exponent} '
              f'≤ {worst_distance / modulus:.12g}, scaled tail cost {tail_cost / scale:.12g}')
    if tail_cost >= scale:
        return False

    if bridge_start < tail_start:
        minimum = bridge_distance(record, numerator, lower_g, upper_g, bits)
        required = abs(numerator) * scaled_separation + (length - 2) * worst_distance
        if not quiet:
            print(f'finite bridge [{bridge_start}, {tail_start}), minimum scaled distance '
                  f'{minimum / scale:.12g}, required greater than {required / scale:.12g}')
        if minimum <= required:
            return False
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    options = parser.parse_args()
    if not check(json.loads(options.certificate.read_text())):
        raise SystemExit('the scalar fails the claimed separation')

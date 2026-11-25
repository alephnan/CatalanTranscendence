"""Check rational separators indexed by the 2-adic valuation of the constant coefficient."""
import argparse
import json
from pathlib import Path

from generate_blocks import powers_interval


def verify(record):
    degree = record['degree']
    separation_bits = record['separation_bits']
    length = record['length']
    numerators = [int(value, 16) for value in record['numerators_hex']]
    if min(degree, separation_bits, length) < 1 or length >= 1 << len(numerators):
        raise ValueError('the dyadic denominators must cover every allowed nonzero constant')

    bits = max(separation_bits, *(abs(value).bit_length() for value in numerators)) + 128
    scale = 1 << bits
    scaled_gap = scale >> separation_bits
    powers = list(powers_interval(degree, bits, binary_split=True))[1:]
    maximum = (1 << len(numerators)) - 1
    for k, numerator in enumerate(numerators, 1):
        denominator = 1 << k
        if numerator % denominator != 1:
            raise ValueError(f'invalid dyadic offset at k={k}')
        modulus_bits = bits + k
        modulus = 1 << modulus_bits
        worst = 0
        for lower, upper in powers:
            lower, upper = sorted((numerator * lower, numerator * upper))
            nearest = (lower + upper + modulus) >> (modulus_bits + 1)
            center = nearest << modulus_bits
            worst = max(worst, abs(lower - center), abs(upper - center))
        # For v2(a0) = k - 1, numerator*a0/2**k is a half-integer.
        # The nonconstant coefficients have total magnitude at most L - 2**(k-1).
        constant_minimum = denominator // 2
        available = modulus // 2 - abs(numerator) * scaled_gap
        if available <= 0:
            raise ValueError(f'the separator is too large at k={k}')
        if worst:
            maximum = min(maximum, constant_minimum + (available - 1) // worst)
    if length > maximum:
        raise ValueError(f'scalar intervals certify length {maximum}, below claimed {length}')

    # Multiplication by any removable X**j costs at most this many bits.
    lower_last = powers[-1][0]
    if lower_last <= 0:
        raise ValueError('positive lower bound for the last power is required')
    loss = bits - (lower_last.bit_length() - 1)
    print(f'degree {degree}, declared length {length}, verified length up to {maximum}')
    print(f'coefficient height {length // (degree + 1)}, normalized gap 2^-{separation_bits}, '
          f'gap allowing zero constant 2^-{separation_bits + loss}')
    return maximum


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate', type=Path)
    options = parser.parse_args()
    verify(json.loads(options.certificate.read_text()))

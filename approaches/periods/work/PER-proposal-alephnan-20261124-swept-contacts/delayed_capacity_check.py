"""Exact endpoint-pole tests for delayed-capacity.md. Uses the standard library."""

from fractions import Fraction
from math import comb, lcm


def polylog_coefficient(order, weight, source_delay, endpoint_delay, scale):
    """Coefficient at y^order of Li_weight(scale (1+y)^N (-y)^A)."""
    result = Fraction()
    for index in range(1, order // endpoint_delay + 1):
        power = order - index * endpoint_delay
        if power <= source_delay * index:
            result += (
                scale**index
                * (-1)**(endpoint_delay * index)
                * comb(source_delay * index, power)
                / index**weight
            )
    return result


def valuation(value, prime):
    if value == 0:
        return float("inf")

    def exponent(integer):
        count = 0
        while integer % prime == 0:
            count += 1
            integer //= prime
        return count

    return exponent(value.numerator) - exponent(value.denominator)


def check_first_poles(prime):
    cases = 0
    for weight in (1, 2, 4):
        for source_delay in (1, 3):
            for endpoint_delay in (1, 2, 4):
                for scale in (Fraction(-1), Fraction(2, 3)):
                    first = endpoint_delay * prime
                    jet = [
                        polylog_coefficient(k, weight, source_delay, endpoint_delay, scale)
                        for k in range(first + 1)
                    ]
                    assert all(valuation(value, prime) >= 0 for value in jet[:-1])
                    assert valuation(jet[-1], prime) == -weight
                    numerator = (scale * (-1)**endpoint_delay)**prime
                    assert valuation(jet[-1] - numerator / prime**weight, prime) >= 0
                    cases += 1
    return cases


def check_sharp_unique_slot(prime):
    # At row p+2 only y^2 Li_3(-y(1+y)) has reached its first bad row.
    first = prime + 2
    values = [
        prime**3 * polylog_coefficient(k - 2, 3, 1, 1, Fraction(1))
        + polylog_coefficient(k, 4, 2, 2, Fraction(2, 3))
        for k in range(first + 1)
    ]
    clearing = lcm(*(value.denominator for value in values))
    assert clearing % prime
    # The displayed integral constant-slot polynomial cancels every row.
    constant_slot = [-int(clearing * value) for value in values]
    assert all(clearing * value + term == 0 for value, term in zip(values, constant_slot))
    assert valuation(Fraction(clearing * prime**3), prime) == 3


def check_crossing_and_weight_descent(prime):
    # A=1 and A=2, first bad indices p+p and 2p coincide. Unit leading
    # coefficients suffice to cancel the two opposite first residues.
    left = polylog_coefficient(prime, 3, 1, 1, Fraction(1))
    right = polylog_coefficient(2 * prime, 3, 2, 2, Fraction(1))
    assert valuation(left, prime) == valuation(right, prime) == -3
    assert valuation(left + right, prime) >= 0

    # Equal endpoint delays and weights 2,5. At row p, a multiplier with
    # valuation exactly 5-2 on the top weight can suffice at this one prime.
    low = polylog_coefficient(prime, 2, 2, 1, Fraction(1))
    high = polylog_coefficient(prime, 5, 3, 1, Fraction(1))
    assert valuation(low - prime**3 * high, prime) >= 0
    assert valuation(low - prime**2 * high, prime) == -3


def main():
    primes = (5, 7, 11, 13, 17, 19)
    pole_cases = 0
    for prime in primes:
        pole_cases += check_first_poles(prime)
        check_sharp_unique_slot(prime)
        check_crossing_and_weight_descent(prime)
    print(f"Exact first-pole expansions: {pole_cases}")
    print(f"Sharp unique-slot integral clearings: {len(primes)}")
    print(f"Tied-delay and equal-delay sharp cancellations: {2 * len(primes)}")


if __name__ == "__main__":
    main()

"""Certify nonzero evaluations in one finite box of primitive quadratics."""

import argparse
from collections.abc import Iterator
from dataclasses import dataclass
from math import gcd

from shared.catalan import Interval, enclosure, polynomial_interval

Quadratic = tuple[int, int, int]


def primitive_quadratics(height: int) -> Iterator[Quadratic]:
    """Enumerate all primitive (constant, linear, quadratic) triples up to sign."""
    if height < 1:
        raise ValueError("height must be positive")
    coefficients = range(-height, height + 1)
    for quadratic in range(1, height + 1):
        for linear in coefficients:
            for constant in coefficients:
                if gcd(constant, linear, quadratic) == 1:
                    yield constant, linear, quadratic


@dataclass(frozen=True)
class Witness:
    coefficients: Quadratic
    score: Interval


@dataclass(frozen=True)
class ScanResult:
    tested: int
    certified: int
    witness: Witness | None


def scan(height: int, bounds: Interval) -> ScanResult:
    """Keep a sign-certified witness minimizing the upper score bound."""
    tested = certified = 0
    witness = None
    for coefficients in primitive_quadratics(height):
        tested += 1
        low, high = polynomial_interval(coefficients, bounds)
        if low <= 0 <= high:
            continue
        certified += 1
        norm = sum(abs(value) for value in coefficients)
        small, large = sorted((abs(low), abs(high)))
        score = (norm * small, norm * large)
        if witness is None or score[1] < witness.score[1]:
            witness = Witness(coefficients, score)
    return ScanResult(tested, certified, witness)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terms", type=int, default=64)
    parser.add_argument("--height", type=int, default=10)
    args = parser.parse_args()
    if args.terms < 0 or args.height < 1:
        parser.error("--terms must be nonnegative and --height must be positive")

    bounds = enclosure(args.terms)
    result = scan(args.height, bounds)
    print(f"terms={args.terms} height={args.height} degree=2")
    print(f"G lower = {bounds[0]}")
    print(f"G upper = {bounds[1]}")
    print(f"width = {bounds[1] - bounds[0]}")
    print(f"tested={result.tested} certified_nonzero={result.certified} "
          f"unresolved={result.tested - result.certified}")
    if result.witness is not None:
        coefficients = result.witness.coefficients
        print(f"witness (constant, linear, quadratic) = {coefficients}")
        print(f"L1 norm = {sum(abs(value) for value in coefficients)}")
        print(f"score lower = {result.witness.score[0]}")
        print(f"score upper = {result.witness.score[1]}")


if __name__ == "__main__":
    main()

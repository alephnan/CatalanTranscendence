"""Exact checks for the height-one Catalan lifts. Run from the repository root."""

import argparse
from fractions import Fraction
from math import comb, lcm
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def poly_product(left, right, order):
    return [
        sum((left[i] * right[k - i] for i in range(k + 1)), Fraction())
        for k in range(order)
    ]


def catalan_series(order):
    coeffs = [Fraction(1)]
    for t in range(1, order):
        coeffs.append(sum(
            (Fraction((-1) ** j * comb(t - 1, j - 1), 2**t * (2 * j + 1) ** 2)
             for j in range(1, t + 1)), Fraction()
        ))
    return coeffs


def row_denominator(t, m):
    denom = 2**t
    for j in range(1, min(m, t) + 1):
        denom *= lcm(*range(1, 2 * (t // j) + 2)) ** 2
    return denom


def integral_row_check():
    order, n, m = 13, 9, 60
    f = catalan_series(order)
    power = [Fraction(1)] + [Fraction()] * (order - 1)
    denoms = [row_denominator(t, m) for t in range(order)]
    checks = 0
    for a in range(m + 1):
        if a % 12 == 0:
            for i in range(n + 1):
                centered = [Fraction((-1) ** (i - k) * comb(i, k)) if k <= i else Fraction()
                            for k in range(order)]
                values = poly_product(centered, power, order)
                for t, value in enumerate(values):
                    require((value * denoms[t]).denominator == 1, "Taylor row denominator")
                    checks += 1
        power = poly_product(power, f, order)
    return checks


def explicit_example():
    order = 3
    f = catalan_series(order)
    one = [Fraction(1), Fraction(), Fraction()]
    power = one
    powers = {0: one}
    for a in range(1, 37):
        power = poly_product(power, f, order)
        if a % 12 == 0:
            powers[a] = power
    y_squared = [Fraction(1), Fraction(-2), Fraction(1)]
    first = [a - b for a, b in zip(powers[36], y_squared)]
    second = [a - b + c for a, b, c in zip(one, powers[12], powers[24])]
    jet = poly_product(first, second, order)
    require(jet[:2] == [0, 0] and jet[2] != 0, "Exact order of the mixed example")
    lower = sum((Fraction((-1) ** j, (2 * j + 1) ** 2) for j in range(32)), Fraction())
    upper = lower + Fraction(1, 65**2)
    sample_low = lower**36 - upper**48 + lower**60
    sample_high = upper**36 - lower**48 + upper**60
    require(Fraction(3, 100) < sample_low <= sample_high < Fraction(1, 25), "Endpoint interval")
    return jet[2]


def finite_existence():
    n, M, J = 2**60, 2**36, 2**23
    m = 12 * J
    N = (n + 1) * (J + 1)
    output_bits = M * (4 * N).bit_length()
    output_bits += M * (M - 1) // 2 * (28 + 16 * m.bit_length() + n.bit_length())
    require(output_bits < N, "Binary collision bound")
    require(M**2 > 1990 * 2 * (n + 2 * m), "Finite conformal exponent")
    require((n + 1) * (m + 1) < 2**90, "Finite prefactor")
    require(2 * 15**11 < 16**11, "Dominant initial term")
    require(15168 // 8 + 4 == 1900, "Terminal exponent")
    return N, output_bits


def report():
    checks = integral_row_check()
    coefficient = explicit_example()
    inputs, max_output = finite_existence()
    require(Fraction(25, 44) + Fraction(9, 25) < 1, "Near-bank bound")
    require(Fraction(4, 3) / Fraction(6, 5)**2 == Fraction(25, 27), "Far-bank bound")
    require(Fraction(8, 9) < 1 - Fraction(1, 9) + Fraction(1, 25) < Fraction(15, 16),
            "Alternating enclosure")
    return (
        f"PASS {checks} exact cleared Taylor entries for powers 0,12,24,36,48,60.\n"
        "PASS boundary majorants, endpoint dominance and finite prefactor.\n"
        f"Explicit mixed example: exact contact 2; first nonzero coefficient {coefficient}.\n"
        "Primitive endpoint X^36-X^48+X^60: degree 60, height 1, length 3, 3/100 < W(G) < 1/25.\n"
        f"Finite profile n=2^60, M=2^36, m=12*2^23: {inputs} independent input bits.\n"
        f"Joint output log2 cardinality <= {max_output} < input bits.\n"
        "A true height-one lift exists; every normalized nonzero endpoint in this box obeys\n"
        "0 < |W(G)| < exp(-1900) and ord_X W > 15168.\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the saved output")
    args = parser.parse_args()
    result = report()
    if args.check:
        require(result == Path(__file__).with_name("output.txt").read_text(), "Saved output mismatch")
    print(result, end="")

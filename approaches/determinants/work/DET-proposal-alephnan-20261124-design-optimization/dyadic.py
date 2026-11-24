"""Check the dyadic reduction by exact determinant interpolation."""
from fractions import Fraction
from math import comb

from replay import blocks, combine, interpolate, rational_det, rational_moments


def main():
    moments, _ = rational_moments(80)
    tests = 0
    for n in range(1, 8):
        for shift in sorted({0, 1, 2, n, 2*n, 3*n}):
            raw, slope = blocks(moments, n, shift)
            leading = rational_det(slope)
            values = [
                (2**n)*rational_det(combine(raw, slope, Fraction(y, 2)))/leading
                for y in range(n+1)
            ]
            coeff = interpolate(values)
            assert all(c.denominator % 2 for c in coeff)
            expected = ([0, 1] if (n, shift) == (1, 0)
                        else [comb(n, j) % 2 for j in range(n+1)])
            assert [c.numerator % 2 for c in coeff] == expected
            tests += 1
    print(f"PASS: {tests} dyadic characteristic-polynomial checks, including (1,0).")


if __name__ == "__main__":
    main()

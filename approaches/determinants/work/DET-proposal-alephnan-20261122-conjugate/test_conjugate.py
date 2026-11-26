import sys
import unittest
from fractions import Fraction as F
from math import comb
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from shared.catalan import enclosure

from checks import determinant_mod, polynomial_gcd, source_table
from intervals import (
    catalan_ball,
    compact,
    dyadic_center,
    evaluate,
    multiply,
    translate,
)
from pencil import (
    bareiss,
    chebyshev,
    integer_pencil,
    interpolate_consecutive,
    moment_tables,
)
from reconstruct import coefficient_bound
from traces import farey_gap, scaled_horner


class Construction(unittest.TestCase):
    def test_moment_edges(self):
        m, z, b = moment_tables(7, 5)
        self.assertEqual(m[0][:3], [0, 0, 2])
        self.assertEqual(m[1][0], 2)
        self.assertEqual(m[1][1], -2)
        self.assertEqual(z[2][2], F(-5, 4))
        self.assertEqual(z[1][3], F(5, 12))
        self.assertEqual(b[4], [F(3, 2), 0, 2, 0, 4])

    def test_published_modular_determinants(self):
        self.assertEqual(source_table(), [27, 50, 74])

    def test_reversed_chebyshev_slopes(self):
        # Multiplying the reversed row by (1-x)^q implements the entire filter
        # in one coefficient extraction with the expansion of 1/sqrt(1-x^2).
        _, slopes, den = integer_pencil(1, auxiliary=True)
        rows = chebyshev(44)
        for r in (0, 4, 8, 15, 47, 48):
            for k in (0, 7, 28, 47):
                degree = 65 - 1 - 7 - k
                expected = F(0)
                for j, x in enumerate(rows[abs(r - 4)]):
                    for t in range(7):
                        diff = degree - j - t
                        if diff >= 0 and diff % 2 == 0:
                            expected += (
                                4
                                * x
                                * (-1) ** t
                                * comb(6, t)
                                * F(comb(diff, diff // 2), 4 ** (diff // 2))
                            )
                self.assertEqual(F(slopes[r][k], den), expected)

    def test_interpolation_and_pivoting(self):
        coefficients = [-7, 0, 5, -3]
        values = [sum(v * x**j for j, v in enumerate(coefficients)) for x in range(5)]
        self.assertEqual(interpolate_consecutive(values), coefficients)
        matrix = [[0, 2, 0], [1, 0, 3], [7, 0, 5]]
        self.assertEqual(bareiss(matrix), 32)
        self.assertEqual(determinant_mod(matrix, 101), 32)
        self.assertEqual(bareiss([[1, 1], [2, 2]]), 0)
        self.assertGreaterEqual(
            coefficient_bound([[0, 2], [4, -1]], [[1, 0], [1, 2]]), 8
        )

    def test_coprime_and_repeated(self):
        self.assertEqual(polynomial_gcd([1, -2, 1], [-2, 2], 101), [100, 1])
        self.assertEqual(polynomial_gcd([-1, 0, 1], [0, 2], 101), [1])


class Enclosures(unittest.TestCase):
    def test_against_exact_project_moments(self):
        for bits in (8, 32, 96, 256):
            lo, hi = catalan_ball(bits)
            a, b = enclosure(bits + 32)
            self.assertLessEqual(F(lo, 1 << bits), a)
            self.assertLessEqual(b, F(hi, 1 << bits))
        self.assertEqual(dyadic_center(64), int(enclosure(150)[0] * (1 << 64)))

    def test_shift_and_signed_interval(self):
        c = [3, -7, 2, 5]
        center, bits = 17, 6
        shifted = translate(c, center, bits)
        for z in (-34, -1, 0, 19):
            x = F(center + z, 1 << bits)
            self.assertEqual(
                sum(v * z**j for j, v in enumerate(shifted)),
                (1 << bits) ** 3 * sum(v * x**j for j, v in enumerate(c)),
            )
        lo, hi = evaluate(c, (-17, 19), bits)
        for z in range(-17, 20):
            value = sum(v * F(z, 1 << bits) ** j for j, v in enumerate(c))
            self.assertLessEqual(F(lo, 1 << bits), value)
            self.assertLessEqual(value, F(hi, 1 << bits))
        self.assertEqual(multiply((-3, 11), (-20, -2), 4), (-14, 4))
        self.assertEqual(compact((-1001, -999), 10, 4), [-16, -15, -4])

    def test_closed_farey_gaps(self):
        for den in (7, 16):
            for limit in (1, 2, 5, 12):
                for a in range(-den, 2 * den):
                    for width in range(4):
                        b = a + width
                        exists = any(
                            -((-a * q) // den) <= b * q // den
                            for q in range(1, limit + 1)
                        )
                        self.assertEqual(farey_gap(a, b, den, limit), not exists)

    def test_scaled_polynomial_boxes(self):
        c = [(-8, -7), (3, 5), (-2, 0), (9, 12)]
        lower, upper = scaled_horner(c, 5, 17, 4)
        for bits in range(1 << len(c)):
            for arg in range(5, 18):
                v = sum(
                    pair[(bits >> k) & 1] * F(arg, 16) ** k for k, pair in enumerate(c)
                )
                self.assertLessEqual(lower, v)
                self.assertLessEqual(v, upper)

    def test_nonmonic_resultant_regression(self):
        # Roots of 2 X^2 - 1 have product -1/2. P=X has degree one.
        self.assertEqual(abs(bareiss([[2, 0, -1], [1, 0, 0], [0, 1, 0]])), 1)
        self.assertLess(abs(F(-1, 2)), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)

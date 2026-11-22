import unittest
from fractions import Fraction
from math import comb

from shared.catalan import enclosure, polynomial_interval


class EnclosureTests(unittest.TestCase):
    def test_initial_endpoints(self):
        self.assertEqual(enclosure(0), (Fraction(1, 2), Fraction(1)))
        self.assertEqual(enclosure(1), (Fraction(13, 18), Fraction(17, 18)))
        self.assertEqual(enclosure(2), (Fraction(371, 450), Fraction(139, 150)))

    def test_independent_binomial_moments(self):
        for offset in (0, 1, 4):
            a = 2 * offset + 1
            partial = Fraction(0)
            for n in range(9):
                moment = sum(Fraction((-1)**j * comb(n, j), (a + 2*j)**2)
                             for j in range(n + 1))
                half = moment / 2**(n + 1)
                with self.subTest(offset=offset, n=n):
                    self.assertEqual(enclosure(n, offset=offset),
                                     (partial + half, partial + 2*half))
                partial += half

    def test_nesting_and_width_bound(self):
        for offset in (0, 2, 27):
            old_low, old_high = enclosure(0, offset=offset)
            for n in range(1, 28):
                low, high = enclosure(n, offset=offset)
                self.assertLess(old_low, low)
                self.assertLess(low, high)
                self.assertLess(high, old_high)
                self.assertLessEqual(high - low,
                                     Fraction(1, (2*offset + 1)**2 * 2**(n+1)))
                old_low, old_high = low, high

    def test_original_alternating_series_brackets(self):
        for offset in (0, 1, 7, 55):
            low, high = enclosure(64, offset=offset)
            for count in (2, 12, 80):
                lower_sum = sum(Fraction((-1)**j, (2*(j+offset) + 1)**2)
                                for j in range(count))
                upper_sum = lower_sum + Fraction(1, (2*(count+offset) + 1)**2)
                self.assertLess(lower_sum, low)
                self.assertLess(high, upper_sum)

    def test_shifted_tail_identity_at_55_offsets(self):
        low, high = enclosure(64)
        for offset in range(55):
            term = Fraction(1, (2*offset + 1)**2)
            next_low, next_high = enclosure(64, offset=offset+1)
            self.assertLess(max(next_low, term - high), min(next_high, term - low))
            low, high = next_low, next_high

    def test_decimal_certificate(self):
        low, high = enclosure(64)
        self.assertLess(Fraction("0.9159655941772190150"), low)
        self.assertLess(high, Fraction("0.9159655941772190151"))

    def test_invalid_indices(self):
        with self.assertRaises(ValueError):
            enclosure(-1)
        with self.assertRaises(ValueError):
            enclosure(4, offset=-1)


class PolynomialTests(unittest.TestCase):
    def test_signed_intervals_and_point_values(self):
        interval = (Fraction(-3, 2), Fraction(1))
        for coefficients in ((0,), (-7,), (3, 0, -2, 1), (0, -1, 2), (1, -2, 1)):
            low, high = polynomial_interval(coefficients, interval)
            for i in range(-6, 5):
                x = Fraction(i, 4)
                exact = sum(c * x**j for j, c in enumerate(coefficients))
                self.assertLessEqual(low, exact)
                self.assertLessEqual(exact, high)
                self.assertEqual(polynomial_interval(coefficients, (x, x)),
                                 (exact, exact))

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            polynomial_interval((), (Fraction(0), Fraction(1)))
        with self.assertRaises(ValueError):
            polynomial_interval((1,), (Fraction(1), Fraction(0)))

import unittest
from fractions import Fraction
from math import gcd

from approaches.determinants.lift import primitive_lift
from shared.catalan import enclosure, polynomial_interval


class DeterminantTests(unittest.TestCase):
    def test_base_polynomial(self):
        self.assertEqual(primitive_lift(0), (-9, 2, 27))
        with self.assertRaises(ValueError):
            primitive_lift(-1)

    def test_polynomials_against_matrix_entries(self):
        for k in range(12):
            a, b, c = primitive_lift(k)
            self.assertEqual(gcd(a, b, c), 1)
            self.assertGreater(c, 0)
            for x in (Fraction(-1, 2), Fraction(0), Fraction(3, 4), Fraction(1)):
                u = x
                for j in range(k):
                    u = Fraction(1, (2*j + 1)**2) - u
                v = Fraction(1, (2*k + 1)**2) - u
                w = Fraction(1, (2*k + 3)**2) - v
                determinant = (u + u) * (w + u) - v*v
                self.assertEqual(a + b*x + c*x*x, Fraction(c, 3) * determinant)
                ordinary = u*w - v*v
                self.assertEqual(ordinary, (Fraction(1, (2*k + 1)**2) +
                                            Fraction(1, (2*k + 3)**2))*u -
                                 Fraction(1, (2*k + 1)**4))

    def test_primitive_height_and_score_obstruction(self):
        bounds = enclosure(64)
        for k in range(4, 25):
            coefficients = primitive_lift(k)
            self.assertGreater(coefficients[2], k*k)
            low, high = polynomial_interval(coefficients, bounds)
            self.assertLessEqual(low, high)
            norm = sum(abs(c) for c in coefficients)
            self.assertGreater(low * norm, Fraction(1, 972))

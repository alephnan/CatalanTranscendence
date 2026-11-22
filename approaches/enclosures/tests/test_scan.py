import unittest
from fractions import Fraction
from math import gcd

from approaches.enclosures.scan import primitive_quadratics, scan
from shared.catalan import enclosure


class ScanTests(unittest.TestCase):
    def test_primitive_triples_in_box(self):
        triples = list(primitive_quadratics(2))
        # 2*5^2 choices minus 3^2 triples with all coordinates even.
        self.assertEqual(len(triples), 41)
        self.assertEqual(len(set(triples)), 41)
        for constant, linear, quadratic in triples:
            self.assertIn(quadratic, (1, 2))
            self.assertLessEqual(max(abs(constant), abs(linear)), 2)
            self.assertEqual(gcd(constant, linear, quadratic), 1)
        with self.assertRaises(ValueError):
            list(primitive_quadratics(0))

    def test_including_zero_is_unresolved(self):
        result = scan(1, (Fraction(1), Fraction(1)))
        # Exactly x^2 - 1 and x^2 - x vanish at this test point.
        self.assertEqual((result.tested, result.certified), (9, 7))
        wide = scan(1, (Fraction(-2), Fraction(2)))
        self.assertEqual(wide.certified, 0)
        self.assertIsNone(wide.witness)

    def test_score_and_selection_at_exact_point(self):
        x = Fraction(1, 2)
        scores = []
        for a, b, c in primitive_quadratics(2):
            value = a + b*x + c*x*x
            if value:
                scores.append((abs(a) + abs(b) + abs(c)) * abs(value))
        result = scan(2, (x, x))
        self.assertEqual(result.certified, len(scores))
        self.assertIsNotNone(result.witness)
        self.assertEqual(result.witness.score, (min(scores), min(scores)))

    def test_finite_catalan_box(self):
        result = scan(4, enclosure(32))
        self.assertEqual((result.tested, result.certified), (265, 265))
        self.assertGreater(result.witness.score[0], 0)

"""Finite adversarial checks; these do not prove the all-index theorem."""

from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import sys
import unittest

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))

from family import evaluate, matrix_value, normalize, prime_valuation, rational_coefficients
from replay import generate, polynomial_record
from shared.catalan import enclosure, polynomial_interval


def primes_between(k: int) -> list[int]:
    return [
        p for p in range(k + 1, 2 * k)
        if all(p % divisor for divisor in range(2, isqrt(p) + 1))
    ]


class SecondFamilyTests(unittest.TestCase):
    def test_matrix_recurrence_and_normalization(self):
        for k in range(25):
            with self.subTest(k=k):
                raw = rational_coefficients(k)
                primitive, denominator, content = normalize(raw)
                self.assertEqual(raw[-1], 4)
                self.assertGreater(primitive[-1], 0)
                self.assertEqual(gcd(*primitive), 1)
                self.assertEqual(Fraction(primitive[-1], 4), Fraction(denominator, content))
                for x in (Fraction(-1, 2), Fraction(0), Fraction(3, 4)):
                    self.assertEqual(evaluate(raw, x), matrix_value(k, x))
                    self.assertEqual(
                        evaluate(primitive, x),
                        Fraction(denominator, content) * matrix_value(k, x),
                    )

    def test_prime_denominators_in_claimed_range(self):
        for k in range(5, 101):
            primes = primes_between(k)
            self.assertTrue(primes)
            raw = rational_coefficients(k)
            primitive, _, _ = normalize(raw)
            for prime in primes:
                with self.subTest(k=k, prime=prime):
                    self.assertEqual(prime_valuation(raw[1], prime), -2)
                    self.assertEqual(primitive[-1] % (prime * prime), 0)
            self.assertGreater(primitive[-1], k * k)

    def test_k4_is_exception_to_uncorrected_valuation_argument(self):
        # The base 2k+7=15 is divisible by p=5; cancellation raises v_5.
        self.assertEqual(prime_valuation(rational_coefficients(4)[1], 5), -1)

    def test_exact_enclosures_against_quadratic_extrema(self):
        bounds = enclosure(64)
        for k in range(25):
            primitive, _, _ = normalize(rational_coefficients(k))
            lo, hi = polynomial_interval(primitive, bounds)
            candidates = [evaluate(primitive, x) for x in bounds]
            vertex = Fraction(-primitive[1], 2 * primitive[2])
            if bounds[0] <= vertex <= bounds[1]:
                candidates.append(evaluate(primitive, vertex))
            self.assertLessEqual(lo, min(candidates))
            self.assertGreaterEqual(hi, max(candidates))
            self.assertGreater(lo, 0)
            determinant_lower = Fraction(1, (2 * k + 5) ** 2 * (2 * k + 9) ** 2)
            self.assertGreater(lo * Fraction(4, primitive[-1]), determinant_lower)
            if k >= 5:
                self.assertGreater(lo * sum(abs(value) for value in primitive), Fraction(1, 576))

    def test_zero_in_interval_is_unresolved(self):
        record = polynomial_record((0, 1), (Fraction(-1), Fraction(1)))
        self.assertEqual(record["status"], "unresolved")
        self.assertEqual(record["absolute_score_interval"], ["0", "1"])

    def test_negative_interval_uses_absolute_score(self):
        record = polynomial_record((-2, 1), (Fraction(0), Fraction(1)))
        self.assertEqual(record["status"], "negative")
        self.assertEqual(record["absolute_score_interval"], ["3", "6"])

    def test_replay_contains_all_indices_and_comparisons(self):
        result = generate()
        self.assertEqual([row["k"] for row in result["rows"]], list(range(9)))
        self.assertEqual(result["summary"]["sign_certified"], 18)
        self.assertEqual(result["summary"]["unresolved"], 0)
        self.assertEqual(result["summary"]["matrix_cross_checks"], 27)
        self.assertEqual(result["summary"]["comparison_unresolved"], 0)

    def test_invalid_input_and_leading_sign(self):
        with self.assertRaises(ValueError):
            rational_coefficients(-1)
        with self.assertRaises(ValueError):
            matrix_value(-1, Fraction(0))
        with self.assertRaises(ValueError):
            normalize((Fraction(0),))
        with self.assertRaises(ValueError):
            prime_valuation(Fraction(0), 5)
        normalized, denominator, content = normalize((Fraction(1, 2), Fraction(-1, 3)))
        self.assertEqual(normalized, (-3, 2))
        self.assertEqual((denominator, content), (6, -1))


if __name__ == "__main__":
    unittest.main(verbosity=2)

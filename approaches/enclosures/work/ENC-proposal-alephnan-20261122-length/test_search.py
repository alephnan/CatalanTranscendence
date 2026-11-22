"""Adversarial checks for interval coverage, canonical enumeration and the saved evidence."""
from fractions import Fraction as F
from itertools import product
import json
from math import comb, gcd
import unittest

from replay import HERE, TERMS, enclosure
from search import PowerBounds, degree_cap, minimum, near_zero


def units_from_coefficients(coefficients):
    return tuple((e, 1 if a > 0 else -1)
                 for e, a in enumerate(coefficients) for _ in range(abs(a)))


class TestLengthSearch(unittest.TestCase):
    def test_direct_dense_enumeration(self):
        cap = 3
        # This scale makes all powers through cap exact for all three test points.
        scale = 12**cap
        for x in (F(1, 2), F(2, 3), F(3, 4)):
            powers = PowerBounds((x, x), scale, cap)
            for length in range(1, 6):
                for tolerance in (0, scale // 12):
                    expected = set()
                    for rest in product(range(-length, length + 1), repeat=cap):
                        constant = length - sum(map(abs, rest))
                        if constant <= 0:
                            continue
                        coefficients = (constant,) + rest
                        value = sum(a * x**e for e, a in enumerate(coefficients))
                        if abs(value) * scale <= tolerance:
                            expected.add(units_from_coefficients(coefficients))
                    found = near_zero(powers, length, cap, tolerance).candidates
                    self.assertEqual({terms for terms, _ in found}, expected)
                    self.assertEqual(len(found), len(expected))

    def test_known_roots_and_interval_uncertainty(self):
        for x, coeff in ((F(1, 2), (1, -2)), (F(2, 3), (2, -3))):
            powers = PowerBounds((x, x), 10**16, 12)
            found = near_zero(powers, sum(map(abs, coeff)), 4, 0).candidates
            self.assertIn(units_from_coefficients(coeff), [p for p, _ in found])
        powers = PowerBounds((F(618033, 10**6), F(618034, 10**6)), 10**7, 16)
        found = near_zero(powers, 3, 4, 0).candidates
        self.assertIn(units_from_coefficients((1, -1, -1)), [p for p, _ in found])
        half = PowerBounds((F(1, 2), F(1, 2)), 10**12, 20)
        with self.assertRaisesRegex(ArithmeticError, "unresolved"):
            minimum(half, 3, ((0, 1), (1, -1)), half.scale // 2)

    def test_tail_cutoff_includes_equality_and_rejects_short_tables(self):
        powers = PowerBounds((F(1, 2), F(1, 2)), 256, 5)
        self.assertEqual(degree_cap(powers, 96, 32), 2)
        with self.assertRaisesRegex(ValueError, "table"):
            degree_cap(powers, 9, 1)
        with self.assertRaisesRegex(ValueError, "preceding minimum"):
            degree_cap(powers, 64, 64)

    def test_input_enclosure_by_direct_binomial_sums(self):
        moments = [sum(F((-1)**j * comb(n, j), (2*j + 1)**2)
                       for j in range(n + 1)) for n in range(TERMS + 1)]
        partial = sum(value / 2**(n + 1) for n, value in enumerate(moments[:-1]))
        self.assertEqual(enclosure(TERMS), (
            partial + moments[-1] / 2**(TERMS + 1), partial + moments[-1] / 2**TERMS))

    def test_grouped_coefficients_through_length_six(self):
        # A second enumeration assigns a whole coefficient at each exponent.
        # Its tail bound independently covers every larger exponent in one step.
        data = json.loads((HERE / "certificate.json").read_text(encoding="utf-8"))
        scale = int(data["scale"])
        lo, hi = map(F, data["G_interval"])
        dyadic = 2**190
        left, right = (lo * dyadic) // 1, -((-hi * dyadic) // 1)
        low = [(scale * left**e) // dyadic**e for e in range(257)]
        high = [-((-scale * right**e) // dyadic**e) for e in range(257)]

        for row in data["rows"][1:6]:
            length = row["length"]
            tolerance = int(row["trial_tolerance_numerator"])
            found = set()
            terms = []

            def visit(a, b, first, remaining):
                gap = max(a, -b, 0)
                if remaining == 0:
                    if gap <= tolerance:
                        leading_sign = 1 if terms[-1][1] > 0 else -1
                        found.add(tuple((e, c * leading_sign) for e, c in terms))
                    return
                e = first
                while gap <= tolerance + remaining * high[e]:
                    for mag in range(1, remaining + 1):
                        for c in (-mag, mag):
                            u, v = c * low[e], c * high[e]
                            terms.append((e, c))
                            visit(a + min(u, v), b + max(u, v), e + 1, remaining - mag)
                            terms.pop()
                    e += 1

            for constant in range(1, length + 1):
                terms.append((0, constant))
                visit(constant * scale, constant * scale, 1, length - constant)
                terms.pop()
            expected = {tuple(map(tuple, c["coefficients"])) for c in row["candidates"]}
            self.assertEqual(found, expected)

    def test_saved_witness_intervals_by_direct_rational_powers(self):
        data = json.loads((HERE / "certificate.json").read_text(encoding="utf-8"))
        scale = int(data["scale"])
        real_lo, real_hi = map(F, data["G_interval"])
        self.assertEqual((real_lo, real_hi), enclosure(TERMS))
        # Tighter dyadic outer bounds than a scale unit. Direct powering uses
        # integer exponentiation, independent of the search's recurrent rounding.
        finer = 2**190
        left = (real_lo * finer) // 1
        right = -((-real_hi * finer) // 1)
        for row in data["rows"]:
            for candidate in row.get("candidates", [row["winner"]]):
                coeff = candidate["coefficients"]
                self.assertEqual(coeff, sorted(coeff))
                self.assertGreater(coeff[-1][1], 0)
                self.assertEqual(coeff[0][0], 0)
                self.assertEqual(candidate["degree"], coeff[-1][0])
                self.assertEqual(candidate["length"], sum(abs(c) for _, c in coeff))
                self.assertEqual(candidate["height"], max(abs(c) for _, c in coeff))
                self.assertEqual(gcd(*(c for _, c in coeff)), candidate["content"])
                self.assertEqual(candidate["content"], 1)
                lo = hi = 0
                for e, c in coeff:
                    den = finer**e
                    a = (scale * left**e) // den
                    b = -((-scale * right**e) // den)
                    lo += min(c * a, c * b)
                    hi += max(c * a, c * b)
                saved_lo, saved_hi = map(int, candidate["value_numerators"])
                self.assertLessEqual(saved_lo, lo)
                self.assertLessEqual(hi, saved_hi)
                self.assertTrue(lo > 0 or hi < 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

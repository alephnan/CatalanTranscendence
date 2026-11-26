"""A rational interval check of the five-value Bloch–Wigner representation."""

from fractions import Fraction
from pathlib import Path
import sys

from mobius_identity import GAUSSIAN_VALUES

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from shared.catalan import enclosure


def symmetric(value, error):
    return value - error, value + error


def bounds_log_unit(x, terms):
    """For 1 <= x <= 2, use twice the atanh series with a geometric remainder."""
    if not 1 <= x <= 2:
        raise ValueError("logarithm input outside [1,2]")
    t = Fraction(x - 1, x + 1)
    partial = 2 * sum(t ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    tail = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return partial, partial + tail


def bounds_log_abs(squared, terms):
    exponent = 0
    while squared < 1:
        exponent += 1
        squared *= 2
    l, u = bounds_log_unit(squared, terms)
    l2, u2 = bounds_log_unit(Fraction(2), terms)
    return (l - exponent * u2) / 2, (u - exponent * l2) / 2


def bounds_atan(x, terms):
    if abs(x) >= 1:
        raise ValueError("arctangent series requires |x| < 1")
    value = sum((-1) ** j * x ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    return symmetric(value, abs(x) ** (2 * terms + 1) / (2 * terms + 1))


def regulator_interval(value, series_terms=80, log_terms=40):
    x, y = map(Fraction, value)
    squared = x * x + y * y
    sign = 1
    if squared > 1:
        x, y = x / squared, -y / squared
        squared = 1 / squared
        sign = -1  # D(z)=-D(1/z)
    if not 0 < squared <= Fraction(1, 4):
        raise ValueError("The dilogarithm remainder uses |z| <= 1/2.")
    real, imag = Fraction(1), Fraction(0)
    partial = Fraction(0)
    for n in range(1, series_terms + 1):
        real, imag = real * x - imag * y, real * y + imag * x
        partial += imag / (n * n)
    tail = Fraction(1, 2 ** series_terms * (series_terms + 1) ** 2)
    low, high = symmetric(partial, tail)
    log_bounds = bounds_log_abs(squared, log_terms)
    arg_bounds = bounds_atan(-y / (1 - x), log_terms)
    products = [a * b for a in log_bounds for b in arg_bounds]
    low += min(products)
    high += max(products)
    return (low, high) if sign == 1 else (-high, -low)


def verify_log_weights():
    coefficients = {}
    for initial_sign, argument in GAUSSIAN_VALUES:
        x, y = map(Fraction, argument)
        norm = x*x + y*y
        sign = initial_sign
        if norm > 1:
            x, y, norm = x/norm, -y/norm, 1/norm
            sign = -sign
        slope = -y / (1 - x)
        weights = coefficients.setdefault(abs(slope), [Fraction(0)] * 3)
        inverse_norm = 1 / norm
        if inverse_norm.denominator != 1:
            raise AssertionError("The five squared moduli must be reciprocal integers.")
        number = inverse_norm.numerator
        for index, prime in enumerate((2, 3, 5)):
            while number % prime == 0:
                number //= prime
                weights[index] -= Fraction(sign if slope > 0 else -sign, 2)
        if number != 1:
            raise AssertionError("Unexpected prime in a squared modulus.")
    expected = {
        Fraction(1, 3): [Fraction(3, 2), 1, Fraction(-1, 2)],
        Fraction(1, 7): [Fraction(-1, 2), 1, 0],
    }
    if coefficients != expected:
        raise AssertionError("Regrouped logarithmic correction terms differ.")



def verify_gaussian_value():
    verify_log_weights()
    low = high = Fraction(0)
    for weight, value in GAUSSIAN_VALUES:
        l, u = regulator_interval(value)
        low += min(weight * l, weight * u)
        high += max(weight * l, weight * u)
    baseline_low, baseline_high = enclosure(96)
    if max(low, baseline_low) >= min(high, baseline_high):
        raise AssertionError("Independent real intervals are disjoint.")
    scale = 10 ** 24
    cell = 915965594177219015054603
    if not (Fraction(cell, scale) < min(low, baseline_low)
            and max(high, baseline_high) < Fraction(cell + 1, scale)):
        raise AssertionError("A real interval escaped the declared rational cell.")
    return cell, scale

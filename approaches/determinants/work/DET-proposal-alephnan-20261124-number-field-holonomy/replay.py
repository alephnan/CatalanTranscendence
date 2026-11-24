"""Exact checks for the elliptic Catalan approximants. Standard library only."""

import argparse
import math
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure  # noqa: E402


def coefficients(limit, inhomogeneous):
    """Use the pulled-back ODE in s."""
    values = [Fraction(0 if inhomogeneous else 1)]
    for m in range(limit):
        total = (5 * m * m - m - 1) * values[m]
        if m >= 1:
            total -= (m - 1) * (4 * m - 5) * values[m - 1]
        if m >= 2:
            total += (m - 2) ** 2 * values[m - 2]
        if inhomogeneous and m <= 2:
            total -= Fraction((1, -2, 1)[m], 4)
        values.append(total / (2 * (m + 1) ** 2))
    return values


def original_coefficients(limit, inhomogeneous):
    """Solve the original two-step recurrence in x, without the pullback."""
    values = [Fraction(0 if inhomogeneous else 1)]
    for n in range(1, limit + 1):
        total = (4 - 32 * (n - 1) ** 2) * values[n - 1]
        if n >= 2:
            total -= 256 * (n - 2) ** 2 * values[n - 2]
        if inhomogeneous and n <= 2:
            total += (1, 16)[n - 1]
        values.append(total / n**2)
    return values


def compose(coefficients_x, n):
    """Return [s^n] f((s²−2s)/16) by binomial expansion."""
    return sum(
        coefficients_x[j] * math.comb(j, n - j) * (-2) ** (2 * j - n) / 16**j
        for j in range((n + 1) // 2, n + 1)
    )


def v2(value):
    if not value:
        raise ValueError("valuation at zero is infinite")
    num, den = value.as_integer_ratio()
    return (num & -num).bit_length() - (den & -den).bit_length()


def predicted_e(n):
    k, parity = divmod(n, 2)
    if parity:
        return 4 * k - 2 * k.bit_count() - 1 + v2(k + 1)
    return 4 * k - 6 - 2 * (k - 1).bit_count()


def dyadic_residue(value, precision):
    """Reduce a 2-integral fraction modulo 2**precision."""
    assert value.denominator % 2
    modulus = 2**precision
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def eta_twice_residue(precision):
    """Compute 2 eta modulo 2**precision by its convergent series."""
    total = 0
    j = 0
    while 4 * j - 2 * j.bit_count() < precision:
        term = Fraction(4**j, (2 * j + 1) * math.comb(2 * j, j)) ** 2
        total -= dyadic_residue(term, precision)
        j += 1
    return total % (2**precision)


def odd_primes(bound):
    return [p for p in range(3, bound + 1, 2)
            if all(p % k for k in range(3, math.isqrt(p) + 1, 2))]


def mod_p(value, prime):
    return value.numerator * pow(value.denominator, -1, prime) % prime


def certificate():
    limit = 256
    a = coefficients(limit, False)
    b = coefficients(limit, True)
    for homogeneous, values in ((True, a), (False, b)):
        original = original_coefficients(64, not homogeneous)
        assert all(compose(original, n) == values[n] for n in range(65))
    approximants = [Fraction(0)] + [-2 * b[n] / a[n] for n in range(1, limit + 1)]
    precision = 5 * limit + 30
    eta2 = eta_twice_residue(precision)
    lower, upper = enclosure(2 * limit)
    for n in range(1, limit + 1):
        va = -3 * n + 2 * n.bit_count()
        assert v2(a[n]) == va
        expected = 2 + predicted_e(n) - va
        difference = dyadic_residue(2 * approximants[n], precision) - eta2
        assert v2(difference) == expected < precision
        assert approximants[n] < lower
    residue_checks = 0
    for p in odd_primes(limit):
        expected = -(-1) ** ((p - 1) // 2) * pow(8, -1, p)
        for j in range(min(p, limit - p + 1)):
            assert mod_p(p * p * b[p + j], p) == expected * mod_p(a[j], p) % p
            residue_checks += 1
    print(f"exact x-composition agrees at 2 x 65 coefficients; {limit} real sign certificates")
    print(f"{limit} exact dyadic valuations; 2 eta mod 2^64 = {eta2 % 2**64}")
    print(f"odd-band residue comparisons = {residue_checks}; primes <= {limit}")
    print("n | asc (-U,V), degree=1 | height | length | outward dyadic interval for V*G-U")
    for n in (1, 2, 8, 16, 32, 64):
        u, v = approximants[n].as_integer_ratio()
        bits = n + 12
        scale = 2**bits
        left = math.floor((v * lower - u) * scale)
        right = math.ceil((v * upper - u) * scale)
        assert left > 0
        print(f"{n} | ({-u},{v}) | {max(abs(u),v)} | {abs(u)+v} | ({left},{right})/2^{bits}")
    print("n | denominator bits | certified floor(1024*(G-r_n)*2^n/n)")
    for n in (32, 64, 128, 256):
        scale = Fraction(1024 * 2**n, n)
        lo = math.floor((lower - approximants[n]) * scale)
        hi = math.floor((upper - approximants[n]) * scale)
        assert lo == hi
        print(f"{n} | {approximants[n].denominator.bit_length()} | {lo}")


if __name__ == "__main__":
    import contextlib
    import io

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the saved certificate")
    args = parser.parse_args()
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        certificate()
    result = output.getvalue()
    if args.check:
        expected = Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8")
        if result != expected:
            raise SystemExit("certificate differs")
    print(result, end="")

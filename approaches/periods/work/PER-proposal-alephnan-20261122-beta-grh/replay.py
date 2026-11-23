"""Exact checks for the beta Euler product and a bounded quadratic Padé pilot."""

from argparse import ArgumentParser
from fractions import Fraction
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def odd_primes(first, last):
    first_odd = first if first % 2 else first + 1
    for candidate in range(max(3, first_odd), last + 1, 2):
        if all(candidate % d for d in range(3, isqrt(candidate) + 1, 2)):
            yield candidate


def euler_product_rows():
    product = Fraction(1)
    prime_count = two_exponent = 0
    rows = ["Euler product: cutoff odd_primes v2(reduced_denominator) denominator_bits"]
    for p in odd_primes(3, 499):
        chi = 1 if p % 4 == 1 else -1
        factor_denominator = p * p - chi
        previous = product
        product *= Fraction(p * p, factor_denominator)
        prime_count += 1
        if chi == -1:
            two_exponent += 1
        else:
            # p + 1 has exactly one factor of 2 in this residue class.
            one_less = p - 1
            twos_in_one_less = (one_less & -one_less).bit_length() - 1
            two_exponent += 1 + twos_in_one_less
        q = product.denominator
        assert (q & -q) == 2**two_exponent and two_exponent >= prime_count
        assert abs(product - previous) == previous / factor_denominator
        if p in (3, 5, 31, 97, 499):
            rows.append(f"{p} {prime_count} {two_exponent} {q.bit_length()}")
    return rows


def beta_series(last):
    moments = [
        sum(Fraction((-1)**j * comb(n, j), (2*j + 1)**2) for j in range(n + 1))
        for n in range(last + 1)
    ]
    f = [moments[0]] + [moments[n] - moments[n - 1] for n in range(1, last + 1)]
    # A different expansion comes from substituting z = w/(1-w) into F(z).
    for n in range(1, last + 1):
        direct = sum(
            Fraction((-1)**j * comb(n - 1, j - 1), (2*j + 1)**2)
            for j in range(1, n + 1)
        )
        assert f[n] == direct
    return f


def square_series(series):
    return [sum(series[j] * series[n - j] for j in range(n + 1)) for n in range(len(series))]


def prime_window(n, f, square):
    last = 3*n + 1
    primes = list(odd_primes(last + 2, 2*last + 1))
    for p in primes:
        first_pole = (p - 1) // 2
        pole = [0] * first_pole + [
            (-1)**first_pole * comb(r - 1, first_pole - 1)
            for r in range(first_pole, last + 1)
        ]
        regular = [f[r] - Fraction(pole[r], p*p) for r in range(last + 1)]
        assert all(value.denominator % p for value in regular)
        for r in range(last + 1):
            mixed = sum(pole[j] * regular[r - j] for j in range(r + 1))
            residue = square[r] - Fraction(2, p*p) * mixed
            assert residue.denominator % p
    return primes


def kernel_generator(matrix):
    """Return the unique rational null vector up to scale for the tested rows."""
    rows = [row.copy() for row in matrix]
    ncols = len(rows[0])
    pivots = []
    for col in range(ncols):
        rank = len(pivots)
        pivot = next((r for r in range(rank, len(rows)) if rows[r][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][col]
        rows[rank] = [entry / scale for entry in rows[rank]]
        for r, row in enumerate(rows):
            if r != rank and row[col]:
                rows[r] = [a - row[col] * b for a, b in zip(row, rows[rank])]
        pivots.append(col)
    free = [col for col in range(ncols) if col not in pivots]
    if len(free) != 1:
        raise ValueError(f"Expected nullity one for these finite inputs, found {len(free)}")
    free_col = free[0]
    vector = [Fraction(0)] * ncols
    vector[free_col] = Fraction(1)
    for r, col in enumerate(pivots):
        vector[col] = -rows[r][free_col]
    assert all(sum(a*b for a, b in zip(row, vector)) == 0 for row in matrix)
    return vector


def primitive(values):
    denominator = lcm(*(v.denominator for v in values))
    coefficients = [int(v * denominator) for v in values]
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    if not coefficients:
        raise ValueError("Specialization gave the zero polynomial")
    content = gcd(*coefficients)
    if coefficients[-1] < 0:
        content = -content
    return tuple(c // content for c in coefficients)


def pade_polynomial(n, f, square, point):
    # Above order n the A polynomial contributes zero. Solve for B and C first.
    matrix = [
        [series[r - j] for series in (f, square) for j in range(n + 1)]
        for r in range(n + 1, 3*n + 2)
    ]
    vector = kernel_generator(matrix)
    b, c = vector[:n + 1], vector[n + 1:]

    def series_term(r):
        return sum(b[j] * f[r - j] + c[j] * square[r - j] for j in range(min(n, r) + 1))

    a = [-series_term(r) for r in range(n + 1)]
    remainder = [series_term(r) + (a[r] if r <= n else 0) for r in range(len(f))]
    order = next(r for r, coeff in enumerate(remainder) if coeff)
    assert order >= 3*n + 2
    values = [sum(v * point**j for j, v in enumerate(poly)) for poly in (a, b, c)]
    return order, primitive(values)


def dyadic_band(low, high):
    """A closed signed power-of-two interval, or None if precision is insufficient."""
    if low <= 0 <= high:
        return None
    if high < 0:
        band = dyadic_band(-high, -low)
        return None if band is None else (-band[1], -band[0])
    exponent = low.numerator.bit_length() - low.denominator.bit_length()
    lower = Fraction(2)**exponent
    if low < lower:
        lower /= 2
    return (lower, 2*lower) if high <= 2*lower else None


def value_and_score(coefficients):
    norm = sum(map(abs, coefficients))
    for terms in (32, 64, 128, 256, 512, 1024):
        low, high = polynomial_interval(coefficients, enclosure(terms))
        value = dyadic_band(low, high)
        if value is None:
            continue
        score = dyadic_band(norm * min(abs(low), abs(high)), norm * max(abs(low), abs(high)))
        if score is not None:
            return terms, value, score
    raise ValueError("Unresolved value or score at the declared precision cap")


def bracket(interval):
    def power_of_two(value):
        magnitude = abs(value)
        exponent = magnitude.numerator.bit_length() - magnitude.denominator.bit_length()
        assert magnitude == Fraction(2)**exponent
        return ("-" if value < 0 else "") + f"2^{exponent}"

    return f"[{power_of_two(interval[0])},{power_of_two(interval[1])}]"


def replay():
    rows = euler_product_rows() + ["", "Type-I Hermite-Pade at w=1/2; order at w=0"]
    last = 3*6 + 6
    f = beta_series(last)
    untransformed = [Fraction((-1)**j, (2*j + 1)**2) for j in range(last + 1)]
    square = square_series(f)
    untransformed_square = square_series(untransformed)
    check_low, check_high = enclosure(96)
    for n in range(1, 7):
        order, coefficients = pade_polynomial(n, f, square, Fraction(1, 2))
        assert (order, coefficients) == pade_polynomial(n, untransformed, untransformed_square, Fraction(1))
        terms, value, score = value_and_score(coefficients)
        a, b, c = coefficients
        points = [check_low, check_high]
        vertex = Fraction(-b, 2*c)
        if check_low < vertex < check_high:
            points.append(vertex)
        endpoints = [a + b*x + c*x*x for x in points]
        assert all(value[0] <= v <= value[1] for v in endpoints)
        norm = sum(map(abs, coefficients))
        assert all(score[0] <= norm * abs(v) <= score[1] for v in endpoints)
        primes = prime_window(n, f, square)
        rows.extend([
            f"n={n} nullity=1 order={order} degree={len(coefficients) - 1} enclosure_terms={terms}",
            f"coefficients={list(coefficients)}",
            f"height={max(map(abs, coefficients))} l1={sum(map(abs, coefficients))}",
            f"P(G) in {bracket(value)}; l1*abs(P(G)) in {bracket(score)}",
            f"large primes checked={primes}",
        ])
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare output with certificate.txt")
    args = parser.parse_args()
    output = replay()
    if args.check:
        if output != (PACKAGE / "certificate.txt").read_text(encoding="utf-8"):
            raise SystemExit("Certificate mismatch")
        print("PASS: exact Euler-product and six quadratic records match certificate.txt")
    else:
        sys.stdout.write(output)

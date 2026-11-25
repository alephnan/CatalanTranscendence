"""Exact checks for the two coefficient lifts at the real Catalan center."""

from fractions import Fraction as F
from math import comb, gcd, isqrt
from functools import reduce


def require(condition, claim):
    if not condition:
        raise ArithmeticError(claim)


def v2(value):
    value = F(value)
    if value == 0:
        return float("inf")

    def exponent(integer):
        integer = abs(integer)
        return (integer & -integer).bit_length() - 1

    return exponent(value.numerator) - exponent(value.denominator)


def truncated_product(left, right, size):
    product = [F(0)] * size
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right[:size - i]):
                product[i + j] += a * b
    return product


def euler(coefficients):
    return [(2 * n + 1) * a - (n - 1) * coefficients[n - 1]
            if n else a for n, a in enumerate(coefficients)]


def transform(series):
    coefficients = [series[0]]
    differences = list(series[1:])
    for n in range(1, len(series)):
        coefficients.append(F((-1) ** n, 2 ** n) * differences[0])
        differences = [b - a for a, b in zip(differences, differences[1:])]
    return coefficients


def character4(n):
    return 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)


def character_minus8(n):
    return 0 if n % 2 == 0 else (1 if n % 8 in (1, 3) else -1)


def check_characters_and_coordinates():
    orbit_count = 0
    for k in range(3, 13):
        modulus = 2 ** k
        for multiplier, residue, small_modulus in [(3, (1, 3), 8), (5, (1,), 4)]:
            orbit = {pow(multiplier, j, modulus) for j in range(modulus)}
            require(orbit == {a for a in range(modulus) if a % small_modulus in residue},
                    "unit classes")
            orbit_count += 1
    size = 64
    for weight, numerator, denominator in [
        (lambda n: 1, [2, -1], [2]),
        (character_minus8, [2, -3, 1], [2, -2, 1]),
    ]:
        values = [F(weight(2 * k + 1), (2 * k + 1) ** 2) for k in range(size)]
        result = truncated_product(euler(euler(transform(values))), denominator, size)
        require(result == numerator + [0] * (size - len(numerator)), "Euler square")
    print(f"Unit-group orbits verified: {orbit_count}. Rational Euler identities: 2 x {size} coefficients.")


def check_sharp_comparisons():
    count = 0
    for q in (3, 5, 7, 11):
        for power in (1, 2, 3):
            m = q ** power
            n = q * m
            for r in (F(0), F(-2), F(3, 2)):
                a = (r - 1) * F(n, n - m) * character4(m)
                b = (1 - r) * F(m, n - m) * character4(n)
                require(1 + a * character4(m) + b * character4(n) == r, "center")
                require(a * m * character4(m) + b * n * character4(n) == 0, "slope")

                def normalized(j):
                    if j % 2 == 0:
                        return 0
                    return 1 + a * m * m * (j % m == 0) + b * n * n * (j % n == 0)

                for ell in (3, 5, 7, 11, 13):
                    if ell != q:
                        for j in (1, m, n, 3 * n, 5 * m + 2):
                            require(normalized(ell * j) == normalized(j), "distribution")
                require(normalized(q * (m // q)) != normalized(m // q), "exception")
                count += 1
    print(f"Boundary comparisons with simultaneous slope, center and distribution checks: {count}.")


def check_ordinary_powers():
    size = 180
    seed = [F(1, (2 * k + 1) ** 2) for k in range(size)]
    power = [F(1)] + [F(0)] * (size - 1)
    tested = 0
    zero_counts = []
    for degree in range(1, 9):
        power = truncated_product(power, seed, size)

        def normalized(n):
            return n * n * power[(n - 1) // 2]

        if degree < 2:
            continue
        require(normalized(3) - normalized(1) == degree - 1, "Strassmann constant")
        differences = [normalized(3 * n) - normalized(n) for n in range(1, 120, 2)]
        zero_count = differences.count(0)
        require(zero_count <= 3 * (degree - 1) + 2 * v2(degree - 1),
                "zero count against all-index bound")
        zero_counts.append(zero_count)
        if degree == 2:
            for m in (3, 7, 11, 15):
                for n in range(3, (2 * size - 1) // m + 1, 2):
                    require(v2(normalized(n * m) - normalized(n)) == 0, "unit cubic defect")
                    tested += 1
    print(f"Ordinary monomials X^2 through X^8: cubic zeros among 60 odd indices each: {zero_counts}.")
    print(f"Exact quadratic unit defects at multipliers 3, 7, 11, 15: {tested}.")


def divisor_counts(limit, degrees):
    tables = [[0] * (limit + 1) for _ in range(degrees + 1)]
    tables[0][1] = 1
    for degree in range(degrees):
        for a, weight in enumerate(tables[degree]):
            if weight:
                for b in range(a, limit + 1, a):
                    tables[degree + 1][b] += weight
    for n in range(1, limit + 1):
        rem = n
        exponents = []
        for prime in range(2, isqrt(n) + 1):
            if rem % prime == 0:
                exponent = 0
                while rem % prime == 0:
                    rem //= prime
                    exponent += 1
                exponents.append(exponent)
        if rem != 1:
            exponents.append(1)
        for degree in range(1, degrees + 1):
            value = 1
            for e in exponents:
                value *= comb(e + degree - 1, degree - 1)
            require(value == tables[degree][n], "Dirichlet local factors")
    return tables


def polynomial_catalogue():
    # Each row gives ascending coefficients with primitive positive leading sign.
    polynomials = [[0] * d + [1] for d in range(2, 9)]
    for r in range(2, 7):
        coefficients = [(-1) ** (r - j) * comb(r, j) for j in range(r + 1)]
        coefficients[1] += 1
        polynomials.append(coefficients)
    return polynomials


def interval(coefficients, bounds):
    lower = upper = F(0)
    for c in reversed(coefficients):
        corners = [a * b + c for a in (lower, upper) for b in bounds]
        lower, upper = min(corners), max(corners)
    return lower, upper


def check_dirichlet_lifts():
    size = 192
    limit = 401
    tables = divisor_counts(limit, 8)
    bracket = (F(9, 10), F(23, 25))
    sums = [sum(F((-1) ** j, (2 * j + 1) ** 2) for j in range(m)) for m in (6, 7)]
    require(bracket[0] < sums[0] < sums[1] < bracket[1], "alternating enclosure")
    print(f"Dirichlet coefficient factorizations: {limit * 8}.")
    print("ascending P; degree; height; l1; rational Horner bounds for P(G); e; valuation bound t; "
          "number of differences at most t through order 191")
    for coefficients in polynomial_catalogue():
        degree = len(coefficients) - 1
        require(reduce(gcd, coefficients) == 1 and coefficients[-1] > 0, "primitive")
        b_prime = sum(j * a for j, a in enumerate(coefficients))
        for exponent in range(2, degree + 1):
            value = sum(a * comb(exponent + j - 1, j - 1)
                        for j, a in enumerate(coefficients) if j)
            if value != b_prime:
                break
        else:
            raise ArithmeticError("missing prime-power witness")
        t = v2(value - b_prime)
        A = []
        for k in range(size):
            n = 2 * k + 1
            weight = sum(a * tables[j][n] for j, a in enumerate(coefficients))
            A.append(F(weight, n * n))
        coefficients_u = transform(A)
        hits = sum(n + v2(c) <= t for n, c in enumerate(coefficients_u) if n and c)
        require(hits > 0, "valuation test window")
        lo, hi = interval(coefficients, bracket)
        print(f"{coefficients}; {degree}; {max(map(abs, coefficients))}; {sum(map(abs, coefficients))}; "
              f"[{lo}, {hi}]; {exponent}; {t}; {hits}")


if __name__ == "__main__":
    check_characters_and_coordinates()
    check_sharp_comparisons()
    check_ordinary_powers()
    check_dirichlet_lifts()

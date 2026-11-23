"""Replay the triangle-period certificate from the project root, using only stdlib."""

import argparse
import json
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path
import sys

from pencil import determinant, hankel, moment_pairs, primitive_polynomial, weighted_pairs

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

CERTIFICATE = PACKAGE / "certificate.json"


def verify(condition, message):
    if not condition:
        raise ArithmeticError(message)


def rising(start, count):
    return prod(start + j for j in range(count))


def beta_gram(n, h, k):
    """Closed product for the weight t^h (1-t)^k times the arcsine law."""
    u, v = F(2 * h + 1, 2), F(2 * k + 1, 2)
    mass = rising(F(1, 2), h) * rising(F(1, 2), k) / F(factorial(h + k))
    return mass**n * prod(
        F(factorial(j)) * rising(u, j) * rising(v, j) / rising(u + v, n + j - 1)
        for j in range(n)
    )


def gaussian_det(rows):
    """Rational Gaussian elimination for comparisons off the interpolation grid."""
    work = [row[:] for row in rows]
    product = F(1)
    for i in range(len(work)):
        pivot_row = next((j for j in range(i, len(work)) if work[j][i]), None)
        if pivot_row is None:
            return F(0)
        if pivot_row != i:
            work[i], work[pivot_row] = work[pivot_row], work[i]
            product *= -1
        pivot = work[i][i]
        product *= pivot
        for j in range(i + 1, len(work)):
            factor = work[j][i] / pivot
            for col in range(i + 1, len(work)):
                work[j][col] -= factor * work[i][col]
    return product


def triangle_monomial(power_s, power_r):
    """Integral of (2xy)^power_s (x²+y²)^power_r against ordinary area."""
    denominator = factorial(2 * power_s + 2 * power_r + 2)
    numerator = sum(
        comb(power_r, j) * factorial(power_s + 2 * j)
        * factorial(power_s + 2 * (power_r - j))
        for j in range(power_r + 1)
    )
    return F(2**power_s * numerator, denominator)


def geometric_controls(g_bounds):
    records = []
    moments = moment_pairs(10)
    verify(moments[1] == (F(-5, 12), F(1, 2)), "published first moment")
    verify(moments[2] == (F(-569, 1680), F(3, 8)), "published second moment")
    for m, (a, b) in enumerate(moments[1:], 1):
        terms = 32
        lo = sum(triangle_monomial(2 * m, j) for j in range(terms))
        hi = lo + triangle_monomial(2 * m - 1, terms)
        verify(lo < a + b * g_bounds[0] < a + b * g_bounds[1] < hi, f"integral m={m}")
        records.append({"m": m, "a": str(a), "b": str(b),
                        "geometric_lower": str(lo), "geometric_upper": str(hi)})
    return records


def power_two(exponent):
    return F(2**exponent) if exponent >= 0 else F(1, 2**(-exponent))


def dyadic_enclosure(lo, hi):
    """Outward-rounded endpoints (integer mantissas times a common power of two)."""
    verify(0 < lo <= hi, "unresolved sign at G")
    exponent = lo.numerator.bit_length() - lo.denominator.bit_length()
    if power_two(exponent) > lo:
        exponent -= 1
    exponent -= 20
    unit = power_two(exponent)
    left, right = lo // unit, -((-hi) // unit)
    verify(0 < left and left * unit <= lo <= hi <= right * unit, "outward rounding")
    return {"lower": left, "upper": right, "exponent2": exponent}


def primes_up_to(limit):
    return [p for p in range(2, limit + 1) if all(p % d for d in range(2, isqrt(p) + 1))]


def valuation(positive, p):
    exponent = 0
    while positive % p == 0:
        positive //= p
        exponent += 1
    return exponent


def residue_determinant(entries, n, p):
    """Direct elimination in F_p of the Hankel matrix of scaled rational parts."""
    rows = [entries[i:i + n] for i in range(n)]
    result = 1
    for i in range(n):
        pivot_row = next((j for j in range(i, n) if rows[j][i]), None)
        if pivot_row is None:
            return 0
        if pivot_row != i:
            rows[i], rows[pivot_row] = rows[pivot_row], rows[i]
            result = -result
        pivot = rows[i][i]
        result = result * pivot % p
        inverse = pow(pivot, -1, p)
        for j in range(i + 1, n):
            if rows[j][i]:
                factor = rows[j][i] * inverse % p
                for col in range(i + 1, n):
                    rows[j][col] = (rows[j][col] - factor * rows[i][col]) % p
    return result


def second_band(polynomials, last_size):
    """Check the proposed next interval at h=2n, including its singular cases."""
    moments = moment_pairs(4 * last_size - 2)
    primes = primes_up_to(12 * last_size)
    leads = {r["n"]: int(r["leading_coefficient"]) for r in polynomials
             if r["h"] == 2 * r["n"] and r["k"] == 0}
    records = []
    for n in range(1, last_size + 1):
        checks = []
        for p in primes:
            if 8 * n < p <= 12 * n:
                entries = []
                for a, _ in moments[2*n:4*n-1]:
                    scaled = p * a
                    entries.append(scaled.numerator * pow(scaled.denominator, -1, p) % p)
                residue = residue_determinant(entries, n, p)
                if (residue == 0 and p != 12 * n - 1) or (n == last_size and p == primes[-1]):
                    exact = determinant(hankel(entries, n))
                    verify(exact.denominator == 1 and exact.numerator % p == residue,
                           f"integer determinant n={n}, p={p}")
                if n in leads:
                    measured = valuation(leads[n], p)
                    verify((measured == n) == (residue != 0), f"second band n={n}, p={p}")
                    if p == 12 * n - 1:
                        verify(measured == n - 1, f"endpoint n={n}, p={p}")
                if p == 12 * n - 1:
                    verify(residue == 0, f"singular endpoint n={n}, p={p}")
                checks.append([p, residue])
        records.append({"n": n, "prime_and_reduced_determinant": checks})
    return records


def polynomial_record(n, h, k, g_bounds):
    tag = f"n={n}, h={h}, k={k}"
    pairs = weighted_pairs(n, h, k)
    coefficients = primitive_polynomial(pairs, n)
    lead = coefficients[-1]
    verify(len(coefficients) == n + 1 and lead > 0 and gcd(*coefficients) == 1, tag)
    gram = beta_gram(n, h, k)
    verify(determinant(hankel([b for _, b in pairs], n)) == gram, tag + " beta Gram")
    for x in (F(-2, 3), F(1, 2)):
        direct = gaussian_det(hankel([a + b * x for a, b in pairs], n))
        expanded = sum(c * x**j for j, c in enumerate(coefficients))
        verify(expanded * gram == direct * lead, tag + " off-grid determinant")

    lo, hi = polynomial_interval(coefficients, g_bounds)
    scale = F(1, 4 ** (n * (n - 1 + h)))
    lower_gram = scale * F(1, 2**n) * beta_gram(n, h, k + 1) / gram
    upper_gram = scale * (2 * (2 * n - 2 + h) + 1)**n * beta_gram(n, h, 0) / gram
    verify(lower_gram * lead <= lo <= hi <= upper_gram * lead, tag + " analytic bounds")

    prime_checks = []
    for p in primes_up_to(8 * n + 4 * (h + k) + 9):
        if p <= max(7, 4 * (n + h + k)):
            continue
        predicted = max(0, 2 * n - 1 + h + k - (p + 3) // 4)
        measured = valuation(lead, p)
        verify(predicted == measured, tag + f" p={p}")
        prime_checks.append([p, measured])
    return {"n": n, "h": h, "k": k, "degree": n,
            "coefficients_ascending": [str(c) for c in coefficients],
            "height": str(max(map(abs, coefficients))), "length": str(sum(map(abs, coefficients))),
            "leading_coefficient": str(lead),
            "value_at_G_dyadic": dyadic_enclosure(lo, hi),
            "monic_value_at_G_dyadic": dyadic_enclosure(lo / lead, hi / lead),
            "prime_exponents": prime_checks}


def run():
    bounds = enclosure(1056)
    unit = F(1, 2**1024)
    g_bounds = ((bounds[0] // unit) * unit, -((-bounds[1]) // unit) * unit)
    controls = geometric_controls(g_bounds)
    for n in range(1, 8):
        for h in range(4):
            for k in range(4):
                ratio = rising(F(2 * k + 1, 2), n) / rising(n + h + k, n)
                verify(beta_gram(n, h, k + 1) == beta_gram(n, h, k) * ratio,
                       "Jacobi endpoint factor")
    cases = [(n, 0, 0) for n in range(1, 13)]
    for n in range(1, 9):
        cases.extend([(n, 1, 2), (n, 0, n), (n, 2 * n, 0)])
    polynomials = [polynomial_record(n, h, k, g_bounds) for n, h, k in cases]
    return {"g_enclosure_terms": 1056, "G_dyadic_denominator_exponent": 1024,
            "G_lower_numerator": str(int(g_bounds[0] / unit)),
            "G_upper_numerator": str(int(g_bounds[1] / unit)),
            "geometric_terms": 32, "geometric_controls": controls,
            "endpoint_ratio_checks": 7 * 4 * 4, "polynomials": polynomials,
            "quadratic_followup_band": second_band(polynomials, 48)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the saved certificate")
    args = parser.parse_args()
    data = run()
    if args.write:
        CERTIFICATE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    else:
        verify(json.loads(CERTIFICATE.read_text(encoding="utf-8")) == data, "saved certificate")
    polynomials = data["polynomials"]
    primes = [exponent for row in polynomials for _, exponent in row["prime_exponents"]]
    print(f"{len(polynomials)} primitive polynomials, {2 * len(polynomials)} off-grid determinants, "
          f"{len(primes)} prime exponents ({sum(x > 0 for x in primes)} positive)")
    print(f"{len(data['geometric_controls'])} triangle-integral enclosures, "
          f"{data['endpoint_ratio_checks']} Jacobi ratios, 0 unresolved signs")
    band = [det for r in data["quadratic_followup_band"]
            for _, det in r["prime_and_reduced_determinant"]]
    print(f"{len(band)} reduced determinants at h=2n through n=48, "
          f"{sum(det != 0 for det in band)} nonsingular")
    print("Certificate written." if args.write else "Saved certificate matches exactly.")


if __name__ == "__main__":
    main()

"""Replay prefix denominator valuations from the defining rational Cauchy products."""

import argparse
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path


FOUR = (1, 1, 1, 1)
MIXED = (1, 1, 1, 3)
REMOVE_DIAGONAL = [(0, Fraction(-1), 1)]
OPTIMAL = [(1, Fraction(-2, 9), FOUR), (2, Fraction(22, 9), MIXED)]
GAP = Fraction(1504, 675)


def check(condition, *context):
    if not condition:
        raise AssertionError(context)


def convolve(left, right):
    """Ordinary Cauchy product, truncated to the length of the two inputs."""
    result = [0] * len(left)
    for j, value in enumerate(right):
        if value:
            for i in range(len(left) - j):
                result[i+j] += left[i] * value
    return result


class TaylorCoefficients:
    """Use integer arithmetic for the products, then reduce each Taylor coefficient."""

    def __init__(self, last):
        self.last = last
        scale = lcm(*range(1, 2*last + 2, 2))
        self.a = [scale // (2*j + 1) for j in range(last + 1)]
        f = [value**2 for value in self.a]
        self.square = convolve(f, f)
        self.scale4 = scale**4
        self.products = {}

    def arctangent_product(self, dilations):
        if dilations not in self.products:
            if len(dilations) == 1:
                (d,) = dilations
                values = [self.a[n // d] if n % d == 0 else 0 for n in range(self.last + 1)]
            else:
                values = convolve(
                    self.arctangent_product(dilations[:-1]),
                    self.arctangent_product(dilations[-1:]),
                )
            self.products[dilations] = values
        return self.products[dilations]

    def series(self, diagonals=(), quartets=()):
        """Terms give the shift, rational coefficient and dilation(s) added to F^2."""
        scale = lcm(*(w.denominator for _, w, _ in (*diagonals, *quartets)))
        values = [scale * a for a in self.square]
        for shift, weight, t in diagonals:
            multiplier = weight.numerator * (scale // weight.denominator)
            for j, n in enumerate(range(shift, self.last + 1, 2*t)):
                values[n] += multiplier * self.a[j]**4
        for shift, weight, dilations in quartets:
            multiplier = weight.numerator * (scale // weight.denominator)
            product = self.arctangent_product(dilations)
            for n in range(shift, self.last + 1):
                values[n] += multiplier * product[n-shift]
        return [Fraction(value, scale * self.scale4) for value in values]


def endpoint_weight(terms):
    return sum((-1)**shift * weight for shift, weight, _ in terms)


def primitive_pair_weight(h):
    return sum(Fraction(1, (a*(2*h-a))**2)
               for a in range(1, 2*h, 2) if gcd(a, 2*h-a) == 1)


def diagonal_construction(k):
    terms = [(h-1, -primitive_pair_weight(h), h) for h in range(1, k)]
    terms.append((k, -(-1)**k * endpoint_weight(terms), k+1))
    check(endpoint_weight(terms) == 0, "diagonal endpoint", k)
    return terms


def arctangent_construction(order):
    small = TaylorCoefficients(order)
    terms = []
    for j in range(1, order + 1):
        current = small.series(REMOVE_DIAGONAL, terms)[j]
        terms.append((j, int(j == order) - current, (1, 1, 1, 2*j-1)))
    j = order + 1
    terms.append((j, (-1)**j * (Fraction(8, 3) - endpoint_weight(terms)), (1, 1, 1, 2*j-1)))
    check(endpoint_weight(terms) == Fraction(8, 3), "arctangent endpoint", order)
    return terms


def residue(value, p):
    return value.numerator * pow(value.denominator, -1, p) % p


def first_hit(values, p, order):
    modulus = p**order
    return next((n for n, a in enumerate(values) if a.denominator % modulus == 0), None)


def check_prefixes(name, values, primes, thresholds, lines):
    """Compare the actual lcm, at each prefix, against four predicted first indices."""
    denominator = 1
    comparisons = 0
    for n, value in enumerate(values):
        denominator = lcm(denominator, value.denominator)
        if n == 64:
            lines.append(f"{name} L_64={denominator}")
        for p in primes:
            if p*p <= 2*n + 1:
                continue
            order = sum(index <= n for index in thresholds(p, (p-1)//2))
            check(denominator % p**order == 0 and denominator % p**(order+1) != 0,
                  name, n, p, order)
            comparisons += 1
    lines.append(f"{name} comparisons={comparisons} last={len(values)-1} final_lcm_bits={denominator.bit_length()}")
    return comparisons


def polynomial_combination(optimal):
    # 1 - 2xF + x(1+x)V. At m+1 the first double pole cancels exactly.
    result = [Fraction(1)]
    for n in range(1, len(optimal)):
        value = optimal[n-1] - Fraction(2, (2*n-1)**2)
        if n >= 2:
            value += optimal[n-2]
        result.append(value)
    return result


def check_exceptions(table, optimal, lines):
    n = first_hit(optimal, 47, 4)
    check(n == 187 and residue(47**4 * optimal[140], 47) == 0, "optimal p=47", n)
    check(residue(47**4 * optimal[n], 47) == residue(optimal[3], 47) != 0, "next group", n)
    lines.append(f"optimal p=47 residue at 140 is 0, first fourth power n={n} residue={residue(47**4*optimal[n], 47)}")
    combined = polynomial_combination(optimal)
    for p in (7, 11):
        q = p**2
        n = 3*q - 1
        check(first_hit(optimal, p, 8) == n and residue(q**4*optimal[n], p) == residue(GAP, p), "p^2", p)
        check(first_hit(combined, p, 8) == n+1, "polynomial multiplier", p)
        lines.append(f"p={p} first denominator multiple of p^8 at n={n}, polynomial combination n={n+1}")

    for k, p in ((4, 137), (5, 29)):
        n = k*p - 1
        # Evaluate just this coefficient directly when n exceeds the stored table.
        value = sum(Fraction(1, ((2*j+1)*(2*(n-j)+1))**2) for j in range(n+1))
        for shift, weight, t in diagonal_construction(k):
            if n >= shift and (n-shift) % (2*t) == 0:
                j = (n-shift) // (2*t)
                value += weight / (2*j+1)**4
        check(value.denominator % p**3 == 0 and value.denominator % p**4 != 0, "diagonal exception", k, p)
        lines.append(f"diagonal K={k} p={p} n={n} reduced valuation=-3 residue after p^3={residue(p**3*value, p)}")

    # A genuine cancellation at the first third-power row, with one exceptional prime.
    weights = [OPTIMAL[0], (1, Fraction(8, 9), MIXED), (2, Fraction(10, 3), MIXED)]
    values = table.series(REMOVE_DIAGONAL, weights)
    check(first_hit(values, 41, 3) == 63 and residue(41**3*values[62], 41) == 0, "third power at p=41")
    lines.append(f"three-factor control p=41 residue at 62 is 0, first third power n=63 residue={residue(41**3*values[63], 41)}")


def report():
    last = 3*11**2 + 2
    table = TaylorCoefficients(last)
    lines = ["Reduced rational Taylor coefficients, prefixes 0 through N inclusive."]
    # Each retained prime is a unit on the leading residues of the tested families.
    leading = [GAP] + [primitive_pair_weight(k) for k in range(1, 7)]
    candidates = [p for p in range(17, 2*last + 2) if all(p % d for d in range(2, isqrt(p)+1))]
    primes = [p for p in candidates if all(a.numerator % p and a.denominator % p for a in leading)]
    excluded = sorted(set(candidates) - set(primes))
    lines.append(f"generic primes 17..{2*last+1} included={len(primes)} excluded by leading residues={excluded}")
    total = 0
    for k in range(1, 7):
        values = table.series(diagonal_construction(k))
        weight = primitive_pair_weight(k)
        check(values[:k] == [0]*(k-1) + [weight], "diagonal leading coefficient", k)
        lines.append(f"diagonal K={k} c_K={weight} rate={4+Fraction(2,k)}")
        total += check_prefixes(f"diagonal K={k}", values, primes,
                                lambda p, m: (m, m, k*p-1, k*p-1), lines)

    optimal = table.series(REMOVE_DIAGONAL, OPTIMAL)
    check(8*endpoint_weight(REMOVE_DIAGONAL) + 3*endpoint_weight(OPTIMAL) == 0, "optimal endpoint")
    check(optimal[:3] == [0, 0, GAP], "optimal Taylor expansion")
    total += check_prefixes("optimal arctangent", optimal, primes, lambda p, m: (m, m, 3*m+1, 3*p-1), lines)
    total += check_prefixes("1-2xF+x(1+x)V", polynomial_combination(optimal), primes,
                            lambda p, m: (m+2, m+2, 3*m+2, 3*p), lines)

    for j in (2, 3, 4, 6):
        terms = arctangent_construction(j)
        values = table.series(REMOVE_DIAGONAL, terms)
        check(values[:j+1] == [0]*j + [1], "arctangent leading coefficient", j)
        weights = ",".join(str(weight) for _, weight, _ in terms)
        lines.append(f"arctangent J={j} weights=[{weights}] rate={Fraction(14,3)+Fraction(1,j+1)}")
        total += check_prefixes(f"arctangent J={j}", values, primes,
                                lambda p, m: (m, m, 3*m+1, (j+1)*p-1), lines)

    no_early_triple = table.series(REMOVE_DIAGONAL, [(0, Fraction(8,3), (3,3,3,3))])
    total += check_prefixes("S+(8/3)A(x^3)^4", no_early_triple, primes,
                            lambda p, m: (m, m, 2*p-1, 2*p-1), lines)
    mixed_cases = (
        (3, 5, [(0, 1, (1,1,3,3)), (1, 1, (1,1,3,3))]),
        (5, 9, [(0, 1, (1,1,5,7)), (0, -1, (1,3,3,7))]),
    )
    for k, u, terms in mixed_cases:
        check(endpoint_weight(terms) == 0, "mixed endpoint", k)
        values = table.series(diagonal_construction(k), terms)
        total += check_prefixes(f"mixed K={k} u={u}", values, primes,
                                lambda p, m: (m, m, u*m, k*p-1), lines)
        lines.append(f"mixed K={k} u={u} rate={4+Fraction(2,u)+Fraction(1,k)}")
    lines.append(f"total exact prime/prefix comparisons={total}")
    check_exceptions(table, optimal, lines)
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the exact recomputation")
    args = parser.parse_args()
    output = report()
    if args.emit:
        print(output, end="")
    elif output != Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8"):
        raise SystemExit("Certificate mismatch. Run with --emit to inspect the recomputation.")
    else:
        print("PASS: all prefix valuations, controls and the saved certificate match.")


if __name__ == "__main__":
    main()

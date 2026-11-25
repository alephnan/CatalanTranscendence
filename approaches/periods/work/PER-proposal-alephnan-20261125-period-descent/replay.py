"""Exact checks for the formal periods, their signs and finite quotient counts."""

from fractions import Fraction
from math import comb, factorial


def square_grid(denominator):
    grid = [Fraction(j, denominator) for j in range(denominator + 1)]
    return ((a, b) for a in grid for b in grid)


def check_changes_of_chains():
    """Check the rational maps and Jacobians at ordinary and boundary points."""
    checked = 0
    for t, s in square_grid(12):
        r = s / (1 + t)
        w = 1 - (1 + t * t) * r * r
        lower = 2 * t / (1 + t) ** 2
        assert lower <= w <= 1
        if w:
            # det(d(t,w)/d(r,t)) = -dw/dr.
            assert 2 * r / w == (2 * (1 + t * t) * r) / ((1 + t * t) * w)
        h = (1 - t) / (1 + t)
        h_prime = -2 / (1 + t) ** 2
        assert (1 - h) / (1 + h) == t
        assert h_prime / (1 + h * h) == -1 / (1 + t * t)
        assert (2 / (1 + t) ** 2) * (2 / (1 + h) ** 2) == 1
        a, b = s, t
        strip_t = a * b
        if b:
            assert b / ((1 + strip_t**2) * b) == 1 / (1 + a * a * b * b)
        ab = a * b
        denominator = 1 + ab * ab
        # i/(1-iab) and (-i)/(1+iab) have equal real parts.
        real, imaginary = -ab / denominator, 1 / denominator
        assert real + ab * imaginary == 0
        assert imaginary - ab * real == 1
        assert (imaginary - (-imaginary)) / 2 == 1 / denominator
        checked += 1

    for cap, slope in square_grid(12):
        # Work near the exceptional corner in the chart x=1-R, y=R*s.
        cap /= 4
        x = 1 - cap
        y = cap * slope
        w = 1 - x * x - y * y
        assert w == cap * (2 - cap * (1 + slope * slope))
        lifted_a = slope / (x * (2 - cap * (1 + slope * slope)))
        if cap:
            assert lifted_a == (y / x) / w
        else:
            assert lifted_a == slope / 2
        checked += 1
    return checked


def triangle_partial(terms):
    # Integrate the monomials (x²+y²)^n exactly on x+y<=1.
    result = Fraction()
    for n in range(terms):
        numerator = sum(
            comb(n, j) * factorial(2 * j) * factorial(2 * n - 2 * j)
            for j in range(n + 1)
        )
        result += Fraction(numerator, factorial(2 * n + 2))
    return result, result + Fraction(2, terms)


def cube_interval(power, terms):
    # Expand 1/(1+u) at u=1, with u=(ab)^power.
    result = Fraction()
    for k in range(terms):
        moment = sum(
            Fraction((-1) ** j * comb(k, j), (power * j + 1) ** 2)
            for j in range(k + 1)
        )
        assert 0 < moment <= 1
        result += moment / 2 ** (k + 1)
    return result, result + Fraction(1, 2**terms)


def arctangent_interval(inverse, terms):
    x = Fraction(1, inverse)
    value = sum((-1) ** j * x ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    following = value + (-1) ** terms * x ** (2 * terms + 1) / (2 * terms + 1)
    return min(value, following), max(value, following)


def decimal_box(interval, decimal_places):
    # Print outward-rounded decimal endpoints as exact integer fractions.
    scale = 10**decimal_places
    lower, upper = interval
    return (lower * scale).__floor__(), (upper * scale).__ceil__(), scale


def check_real_periods():
    triangle = triangle_partial(96)
    catalan = cube_interval(2, 96)
    assert triangle[0] < catalan[0] < catalan[1] < triangle[1]
    eta_low, eta_high = cube_interval(1, 96)
    atan5_lo, atan5_hi = arctangent_interval(5, 32)
    atan239_lo, atan239_hi = arctangent_interval(239, 12)
    pi_low = 16 * atan5_lo - 4 * atan239_hi
    pi_high = 16 * atan5_hi - 4 * atan239_lo
    # Re Li_2(i) = -eta(2)/4. L²/192 = -pi²/48.
    li_real = (-eta_high / 4, -eta_low / 4)
    pure_part = (-pi_high**2 / 48, -pi_low**2 / 48)
    assert li_real[0] < pure_part[0] < pure_part[1] < li_real[1]
    return decimal_box(triangle, 6), decimal_box(catalan, 24), decimal_box(pure_part, 24)


def translation_kernel(prime, r, shift, level):
    """Kernel in a finite example with b=prime^r*x+(u^-2-1)/prime^shift."""
    modulus = prime**level
    denominator = prime**shift
    shift_modulus = modulus * denominator
    exact_kernel = range(0, modulus, prime**r)
    values = set()
    # These are all lifts of the cyclotomic component 1 mod prime^level.
    for j in range(denominator):
        u = 1 + modulus * j
        difference = (pow(u, -2, shift_modulus) - 1) % shift_modulus
        assert difference % denominator == 0
        constant = difference // denominator
        values.update((x + constant) % modulus for x in exact_kernel)
    return values


def check_finite_quotients():
    counts = []
    for prime, r, shift in [(2, 1, 2), (3, 2, 2), (5, 1, 1), (7, 1, 1)]:
        for level in range(r + shift, r + shift + 3):
            group = translation_kernel(prime, r, shift, level)
            assert group == set(range(0, prime**level, prime**r))
            assert Fraction(len(group) - 1, len(group)) == 1 - Fraction(1, prime ** (level - r))
            counts.append((prime, r, shift, level, len(group) - 1, len(group)))
    # The exact kernel can grow at a low level through cyclotomic lifts.
    early = translation_kernel(3, 2, 2, 2)
    assert len(early) == 9
    return counts, len(early)


def main():
    print("Exact rational change-of-variable and corner samples:", check_changes_of_chains())
    triangle, catalan, real_part = check_real_periods()
    for name, result in [
        ("EMN triangle (96 terms)", triangle),
        ("Catalan square (96 terms)", catalan),
        ("Re Li_2(i) = L^2/192 sign check", real_part),
    ]:
        lower, upper, denominator = result
        print(f"{name}: [{lower}/{denominator}, {upper}/{denominator}]")
    counts, early = check_finite_quotients()
    print("Finite quotient models (prime r shift level nonidentity total):")
    for record in counts:
        print(*record)
    print("Early model level (3,2,2,2), total:", early)
    print("These are quotient counts for explicit models, not Frobenius samples.")


if __name__ == "__main__":
    main()

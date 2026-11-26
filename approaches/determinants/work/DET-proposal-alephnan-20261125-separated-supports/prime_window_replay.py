"""Check the prime-window identities against exact moments and primitive pencils."""

import argparse
from fractions import Fraction
from math import comb, isqrt

from irreducible_replay import pencil, symmetric_lift, valuation


MAX_N = 100
PROFILES = (
    (1,), (7,), (27,), (4, 4), (5, 6), (1, 38), (8, 9, 10),
    (2, 27, 35), (1, 1, 20), (4, 5, 6, 7), (17, 17, 17, 17),
)


def primes_up_to(limit):
    return [p for p in range(2, limit + 1)
            if all(p % j for j in range(2, isqrt(p) + 1))]


def pell_lucas(limit):
    values = [1, 1]
    while len(values) <= limit:
        values.append(2 * values[-1] + values[-2])
    return values


def exact_moment(n):
    """Expand shifted T_(2n) directly, independently of the pencil recurrence."""
    degree = 2 * n
    coeff = []
    for j in range(degree + 1):
        numerator = (-1)**(degree - j) * 4**j * degree * comb(degree + j, 2 * j)
        entry, rem = divmod(numerator, degree + j)
        assert not rem
        coeff.append(entry)
    # H_n^2=(1+T_(2n))/2. Subtract at -1, then divide by 2(1+t).
    coeff[0] -= sum(x * (-1)**j for j, x in enumerate(coeff))
    assert all(x % 2 == 0 for x in coeff)
    half = [x // 2 for x in coeff]
    quotient = [half[0]]
    for x in half[1:-1]:
        quotient.append(x - quotient[-1])
    assert half[-1] == quotient[-1]
    moment = sum(Fraction(x, (2*j + 1)**2) for j, x in enumerate(quotient))
    return quotient, moment


def check_rows(primes, pell):
    moments = {}
    windows = exceptions = upper_edges = lower_edges = below_window = 0
    for n in range(1, MAX_N + 1):
        coeff, moment = exact_moment(n)
        moments[n] = moment
        # Check the nearest prime on either side of the upper endpoint as well.
        next_prime = next(p for p in primes if p > 4*n)
        assert moment.denominator % next_prime
        below = [p for p in primes if p > 2 and 3*p <= 4*n]
        if below and below[-1]**2 > 4*n:
            p = below[-1]
            modulus = p*p
            poles = [j for j in range(2*n) if not (2*j+1) % p]
            assert len(poles) >= 2
            residue = sum(coeff[j] * pow(((2*j+1)//p)**2, -1, modulus)
                          for j in poles) % modulus
            expected = 0 if residue == 0 else (1 if residue % p == 0 else 2)
            assert valuation(moment.denominator, p) == expected
            below_window += 1
        for p in primes:
            if p == 2 or not (4*n < 3*p and p < 4*n):
                continue
            poles = [j for j in range(2*n) if not (2*j + 1) % p]
            ell = (p - 1) // 2
            assert poles == [ell]
            s = 2*n - ell - 1
            assert 0 <= s < p
            residue = coeff[ell] * (-1)**s % p
            assert residue == pell[4*n-p] % p
            split = pow(2, (p-1)//2, p) == 1
            expected = pell[4*n-1] if split else -pell[4*n+1]
            assert residue == expected % p
            local = coeff[ell] % (p*p)
            expected_v = 0 if local == 0 else (1 if local % p == 0 else 2)
            assert valuation(moment.denominator, p) == expected_v
            windows += 1
            exceptions += residue == 0
            upper_edges += p == 4*n-1
            lower_edges += 3*p-4*n in (1, 3, 5)
    assert min(exceptions, lower_edges, upper_edges, below_window) > 0
    return moments, (windows, exceptions, lower_edges, upper_edges, below_window)


def check_order(primes, pell):
    checks = 0
    for p in primes:
        if p == 2 or p > 4*MAX_N:
            continue
        # Powers of g=3+2 sqrt(2) in F_p[t]/(t^2-2), including split p.
        x, y = 1, 0
        period_bound = p - 1 if pow(2, (p-1)//2, p) == 1 else p + 1
        for h in range(1, period_bound + 1):
            x, y = (3*x + 4*y) % p, (2*x + 3*y) % p
            if (x, y) == (1, 0):
                break
        else:
            raise AssertionError(f"unit period missing for prime {p}")
        assert period_bound % h == 0
        # Norm(g^h-1) = 2-(u^(2h)+u'^(2h)).
        assert (2 - 2*pell[2*h]) % p == 0
        for j in range(1, 4*MAX_N + 2):
            if pell[j] % p == 0:
                assert (2*j) % h == 0
                checks += 1
    assert checks
    return checks


def check_pencils(primes, pell, moments):
    checks = full_overlaps = partial_overlaps = nontrivial_content = 0
    for ns in PROFILES:
        _, _, matrix = symmetric_lift(len(ns))
        polynomial, content, entries = pencil(ns, matrix)
        if ns == (7,):
            assert content == 113
        for n, (a, moment) in zip(ns, entries):
            assert abs(a) == pell[2*n] and moment == moments[n]
        for p in primes:
            if p == 2:
                continue
            overlap = sum(4*n < 3*p and p < 4*n for n in ns)
            if not overlap:
                continue
            if any(pell[j] % p == 0 for n in ns for j in (4*n-1, 4*n+1, 2*n)):
                continue
            expected = sum(valuation(moments[n].denominator, p) for n in ns)
            assert content % p and valuation(polynomial[-1], p) == expected
            assert expected >= 2*overlap
            checks += 1
            full_overlaps += len(ns) >= 2 and overlap == len(ns)
            partial_overlaps += 1 < overlap < len(ns)
            nontrivial_content += content != 1
    assert min(full_overlaps, partial_overlaps, nontrivial_content) > 0
    return checks, full_overlaps, partial_overlaps, nontrivial_content


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="run the exact checks (default)")
    parser.parse_args()
    primes = primes_up_to(4*MAX_N + 30)
    pell = pell_lucas(8*MAX_N + 2)
    moments, (windows, exceptions, lower, upper, below) = check_rows(primes, pell)
    orders = check_order(primes, pell)
    checks, full, partial, contents = check_pencils(primes, pell, moments)
    print(f"Verified {windows} single-pole windows through n={MAX_N}, including "
          f"{exceptions} zero residues, {lower} lower-edge and {upper} upper-edge cases. "
          f"Also verified {below} neighboring multiple-pole cases below the window.")
    print(f"Verified {orders} Pell index/order pairs and {checks} primitive pencil "
          f"valuations in {len(PROFILES)} profiles, with {full} full and {partial} partial "
          f"multiple-row overlaps. {contents} valuations have nontrivial global content.")


if __name__ == "__main__":
    main()

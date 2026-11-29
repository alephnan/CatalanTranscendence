"""Exact checks for prime-weighted moments of the primitive Catalan denominators."""

import argparse
import json
from fractions import Fraction
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
BITS = 72
SCALE = 1 << BITS


def primes_through(limit):
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, limit + 1):
        if not sieve[p]:
            continue
        yield p
        if p * p <= limit:
            sieve[p * p :: p] = bytes((limit - p * p) // p + 1)


def log_interval_unit(x, terms=32):
    """Bound log(x) for a rational 1 <= x <= 2 by the atanh expansion."""
    z = (x - 1) / (x + 1)
    square = z * z
    power = z
    total = Fraction(0)
    for j in range(terms):
        total += 2 * power / (2 * j + 1)
        power *= square
    error = 2 * power / ((2 * terms + 1) * (1 - square))
    return total, total + error


def prime_log_bounds(primes):
    lo_two, hi_two = log_interval_unit(Fraction(2))
    logs = {}
    for p in primes:
        k = p.bit_length() - 1
        lo, hi = log_interval_unit(Fraction(p, 1 << k))
        lower = (lo + k * lo_two) * SCALE
        upper = (hi + k * hi_two) * SCALE
        logs[p] = (
            lower.numerator // lower.denominator,
            -(-upper.numerator // upper.denominator),
        )
        assert 0 < logs[p][1] - logs[p][0] <= 2
    return logs


def valuation(value, p):
    if value <= 0:
        raise ValueError("a positive integer is required")
    count = 0
    while value % p == 0:
        value //= p
        count += 1
    return count


def vertical_data(last):
    """Compute R(n,0) using successive signed vertical WZ steps."""
    endpoint, step, clearing_lcm = Fraction(0), Fraction(1), 1
    rows = {}
    for n in range(last + 1):
        for arg in range(max(1, 4 * n - 2), 4 * n + 2):
            clearing_lcm = lcm(clearing_lcm, arg)
        central = comb(2 * n, n)
        den = endpoint.denominator
        clearing = central * clearing_lcm**2
        assert clearing % den == 0
        if n:
            assert valuation(den, 2) == 1
        rows[n] = (endpoint, central, clearing // den)
        last_factor = 4 * n + 3
        endpoint += step * Fraction(40 * n * n + 56 * n + 19, 2 * last_factor**2)
        step *= -Fraction(
            16 * (n + 1) ** 2 * (2 * n + 2) * (2 * n + 1),
            last_factor**2 * (last_factor + 2) ** 2,
        )
    return rows


def partial_fraction_endpoint(n):
    """Independent evaluation using the partial fractions of the real kernel."""
    harmonic = [Fraction()]
    tail_one, tail_two = [Fraction()], [Fraction()]
    for j in range(1, 2 * n + 1):
        harmonic.append(harmonic[-1] + Fraction(1, j))
        tail_one.append(tail_one[-1] + Fraction((-1) ** (j - 1), 2 * j - 1))
        tail_two.append(tail_two[-1] + Fraction((-1) ** (j - 1), (2 * j - 1) ** 2))
    return sum(
        (
            Fraction((-1) ** (n + j) * comb(2 * n, j) ** 2, comb(2 * n, n))
            * (tail_two[j] + (harmonic[j] - harmonic[2 * n - j]) * tail_one[j])
            for j in range(2 * n + 1)
        ),
        Fraction(),
    )


def signature(value, primes):
    """Factor an integer whose prime support is known to lie in the supplied list."""
    answer = {}
    for p in primes:
        if value == 1:
            break
        if value % p:
            continue
        k = valuation(value, p)
        answer[p] = k
        value //= p**k
    assert value == 1
    return answer


def weighted_sum(first, second, s, logs):
    lo = hi = 0
    for p in first.keys() | second.keys():
        exponent = ((1 << s) - 1) * first.get(p, 0) + 2 * second.get(p, 0)
        coefficient = exponent * p ** (s - 1)
        lo += coefficient * logs[p][0]
        hi += coefficient * logs[p][1]
    return lo, hi


def millionth_interval(lo, hi, den):
    return [lo * 10**6 // den, -(-hi * 10**6 // den)]


def integral_checks(last=64):
    records = []
    for s in range(2, 9):
        first = second = beta = Fraction()
        for j in range(last):
            left = Fraction(2, 2 * j + 1) ** s
            first += left - Fraction(1, j + 1) ** s
            second += left - Fraction(4, 4 * j + 3) ** s
            beta += Fraction(1, (4 * j + 1) ** s) - Fraction(1, (4 * j + 3) ** s)
        # The cell tails telescope after enlarging the right endpoint.
        remainder = Fraction(2, 2 * last + 1) ** s
        combo = ((2**s - 1) * first + 2 * second) / 4**s
        combo_upper = combo + (2**s + 1) * remainder / 4**s
        beta_upper = beta + Fraction(1, (4 * last + 1) ** s)
        assert max(combo, beta) < min(combo_upper, beta_upper)
        assert (2**s - 1) * (2**s - 2) == 2 * (2**s - 1) * (2 ** (s - 1) - 1)
        records.append(
            {
                "s": s,
                "interval_millionths": [
                    combo.numerator * 10**6 // combo.denominator,
                    -(-combo_upper.numerator * 10**6 // combo_upper.denominator),
                ],
            }
        )
    return records


def make_certificate():
    selected = (1, 2, 4, 8, 16, 32, 64, 96, 128, 192, 256, 384, 512)
    data = vertical_data(max(selected) + 1)
    primes = list(primes_through(4 * max(selected) + 5))
    logs = prime_log_bounds(primes)
    for n in range(1, 11):
        assert data[n][0] == partial_fraction_endpoint(n)
    assert data[1][0] == Fraction(19, 18)
    direct_cells = total_cells = 0
    records = []
    for n in selected:
        endpoint, central, surplus = data[n]
        common = gcd(surplus, data[n + 1][2])
        p_bin = signature(central, primes)
        p_gcd = signature(common, primes)
        p_surplus = signature(surplus, primes)
        exceptions = 2 * (n + 1) * (2 * n + 1) * (40 * n * n + 56 * n + 19)
        for j in range(1, 6):
            exceptions *= 4 * n + j
        for p in primes:
            if p > 4 * n:
                break
            if p == 2 or p * p <= 4 * n + 5 or exceptions % p == 0:
                continue
            a = n // p
            if p <= 2 + 8 * (a + 2):
                continue
            rem = n % p
            d = int(2 * rem >= p)
            carry = 2 * (2 * n % p) >= p
            total_cells += 1
            if not carry:
                coarse = data[a][0]
                if d:
                    term = Fraction((-1) ** a * 2 ** (4 * a), 1)
                    term *= Fraction(
                        factorial(a) ** 2 * factorial(2 * a),
                        prod((2 * i + 1) ** 2 for i in range(2 * a + 1)),
                    )
                    coarse += term / 2
                if coarse.numerator % p == 0 or coarse.denominator % p == 0:
                    continue
            assert p_bin.get(p, 0) == d
            assert p_gcd.get(p, 0) == int(d and not carry)
            direct_cells += 1
        samples = {}
        for s in range(1, 6):
            lo, hi = weighted_sum(p_bin, p_gcd, s, logs)
            dlo, dhi = weighted_sum(p_bin, p_surplus, s, logs)
            denom = SCALE * 4**s * n**s
            samples[str(s)] = {
                "adjacent": millionth_interval(s * lo, s * hi, denom),
                "single": millionth_interval(s * dlo, s * dhi, denom),
            }
        records.append(
            {
                "n": n,
                "denominator_bits": endpoint.denominator.bit_length(),
                "binomial_bits": central.bit_length(),
                "surplus_bits": surplus.bit_length(),
                "adjacent_gcd_bits": common.bit_length(),
                "normalized_beta_millionths": samples,
            }
        )
    assert direct_cells and direct_cells <= total_cells
    return {
        "log_bound_binary_precision": BITS,
        "partial_fraction_rows": 10,
        "cell_checks": direct_cells,
        "cells_before_coarse_unit_check": total_cells,
        "moment_identity_truncations": integral_checks(),
        "rows": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write", action="store_true", help="save the exact finite certificate"
    )
    args = parser.parse_args()
    computed = make_certificate()
    path = HERE / "certificate.json"
    if args.write:
        path.write_text(json.dumps(computed, indent=2) + "\n", encoding="utf-8")
    elif computed != json.loads(path.read_text(encoding="utf-8")):
        raise SystemExit("saved certificate differs")
    print("Adjacent prime cells:", computed["cell_checks"])
    print("Independent partial fractions:", computed["partial_fraction_rows"])
    print("Integral checks:", len(computed["moment_identity_truncations"]))
    print(
        "Final s=2 interval in millionths:",
        computed["rows"][-1]["normalized_beta_millionths"]["2"],
    )


if __name__ == "__main__":
    main()

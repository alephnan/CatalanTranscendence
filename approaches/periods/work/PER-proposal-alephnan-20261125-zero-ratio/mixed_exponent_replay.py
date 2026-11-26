"""Exact mixed-approximation minima and denominator bounds for the actual cutoffs."""

import argparse
from fractions import Fraction
from math import gcd, isqrt

from interpolate import count_pairs, least_odd_pair
from replay import PACKAGE, enclosure, explicit_jets


def shift_denominators(numerator, scale, k, limit):
    """Common CF denominators of the two dyadic endpoints, through limit."""
    left_n, right_n = numerator, numerator + 1
    left_d = right_d = scale >> k
    older, previous = 1, 0
    while left_d and right_d:
        left_digit, left_rem = divmod(left_n, left_d)
        right_digit, right_rem = divmod(right_n, right_d)
        if min(left_digit, right_digit) * previous + older > limit:
            return
        if left_digit != right_digit:
            raise ArithmeticError("increase precision to certify the common prefix")
        current = left_digit * previous + older
        if current != previous:
            yield current
        older, previous = previous, current
        left_n, left_d = left_d, left_rem
        right_n, right_d = right_d, right_rem
    raise ArithmeticError("a dyadic endpoint terminated before the denominator cutoff")


def score_at_proxy(d, numerator, scale):
    odd = d // (d & -d)
    remainder = d * numerator % scale
    return odd * min(remainder, scale - remainder)


def catalog(caps, numerator, scale):
    """Keep the two lowest proxy values at distinct candidate integers per cap."""
    records = {bits: [] for bits in caps}
    total = 0
    high = max(caps)
    for k in range(high + 1):
        for odd in shift_denominators(numerator, scale, k, 1 << (high - k)):
            if odd % 2 == 0:
                continue
            d = odd << k
            score = score_at_proxy(d, numerator, scale)
            total += 1
            for bits in caps:
                if d > 1 << bits:
                    continue
                best = records[bits]
                if len(best) < 2 or (score, d) < best[-1]:
                    best.append((score, d))
                    best.sort()
                    del best[2:]
    return records, total


def score_bounds(d, numerator, scale):
    """Outward 80-bit bounds for W(D), including the error in theta."""
    score = score_at_proxy(d, numerator, scale)
    error = d * (d // (d & -d))
    unit = 1 << 80
    return max(0, (score-error)*unit // scale), -(-(score+error)*unit // scale)


def passes_sixteenth(d, lower, upper, multiplier=1):
    # If D=g*d comes from the same primitive pair, D W(D)^16 = g^33 d W(d)^16.
    factor = d * multiplier**33
    unit_power = 1 << (80*16)
    if factor * upper**16 < unit_power:
        return True
    if factor * lower**16 > unit_power:
        return False
    raise ArithmeticError("fixed-power threshold needs a tighter score enclosure")


def sixteenth_exceptions(numerator, scale, cap):
    small_limit = 1 << 16
    hits = {d for d in range(1, small_limit+1)
            if passes_sixteenth(d, *score_bounds(d, numerator, scale))}
    small_count = len(hits)
    for k in range(cap+1):
        for odd in shift_denominators(numerator, scale, k, 1 << (cap-k)):
            if odd % 2 == 0:
                continue
            d = odd << k
            lower, upper = score_bounds(d, numerator, scale)
            if not passes_sixteenth(d, lower, upper):
                continue
            nearest = (2*d*numerator+scale) // (2*scale)
            assert nearest == (2*d*(numerator+1)+scale) // (2*scale)
            if gcd(nearest, odd) != 1:
                continue
            multiplier = 1
            while passes_sixteenth(d, lower, upper, multiplier):
                candidate = multiplier*d
                if small_limit < candidate <= 1 << cap:
                    assert candidate not in hits
                    assert passes_sixteenth(candidate, *score_bounds(candidate, numerator, scale))
                    hits.add(candidate)
                multiplier += 2
    direct_band = {d for d in range(small_limit+1, (1 << 18)+1)
                   if passes_sixteenth(d, *score_bounds(d, numerator, scale))}
    assert direct_band == {d for d in hits if small_limit < d <= 1 << 18}
    return small_count, len(hits), max(hits)


def cutoff_ratios(indices):
    """Use the three coefficient recurrences of real.md without a quadratic convolution."""
    ratios = {}
    ordinary = product = Fraction(1)
    coefficient = Fraction(-1, 6)
    harmonic = Fraction(0)
    t = Fraction(1)
    for j in range(1, max(indices) + 1):
        harmonic += Fraction(1, 2*j + 1)
        if j > 1:
            coefficient *= Fraction(j - 1, 2*j + 1)
            t = Fraction(2*j + 1, 2*j + 2) * t + Fraction(1, (j + 1)**2)
        ordinary += coefficient
        s = Fraction(1, 2*j) + Fraction(1, j + 1)
        product += coefficient * (s * harmonic + t)
        if j in indices:
            ratios[j] = product / ordinary
    return ratios


def barrier(lo, hi, d, q, k):
    """Lower bound on b^2/Q^2 from a rational direction outside the interval."""
    p = q - d
    if lo <= Fraction(p, q) <= hi:
        return Fraction(0)
    power = 1 << k
    assert d % power == 0
    gap = power * (2 if (d // power) % 2 and q % 2 else 1)
    worst = max(abs(q * lo - p), abs(q * hi - p))
    return gap**2 * (hi - lo) / (power * worst**2)


def first_neighbor(lo, hi, d, q, power):
    """Use the first allowed determinant for a primitive pair (d/power, q)."""
    odd = d // power
    assert odd % 2 and gcd(odd, q) == 1
    anchor = Fraction(q-d, q)
    assert hi < anchor or anchor < lo
    near, far = sorted((abs(q*lo - (q-d)), abs(q*hi - (q-d))))
    first = 2 if q % 2 else 1
    signed = first if anchor < lo else -first
    residue = (signed + q) * pow(odd, -1, 2*q) % (2*q)
    lower = (first*power/far).__ceil__()
    candidate = lower + (residue-lower) % (2*q)
    if candidate*near > first*power or candidate*far >= (first+2)*power:
        return None
    return candidate


def certify_minimum(lo, hi, k, q):
    power = 1 << k
    left, right = (1-hi)/power, (1-lo)/power
    assert count_pairs(q-1, left, right) == 0
    assert count_pairs(q, left, right) > 0
    odd = (q*left).__ceil__()
    odd += int(odd % 2 == 0)
    fraction = 1 - Fraction(power * odd, q)
    assert fraction.denominator == q and lo <= fraction <= hi
    return fraction


def polynomial_certificate(fraction, g_lo, g_hi):
    p, q = fraction.numerator, fraction.denominator
    err_lo, err_hi = q*g_lo-p, q*g_hi-p
    assert err_lo * err_hi > 0
    min_error = min(abs(err_lo), abs(err_hi))
    exponent = max(0, min_error.denominator.bit_length() - min_error.numerator.bit_length() + 12)
    unit = 1 << exponent
    lower, upper = (err_lo*unit).__floor__(), (err_hi*unit).__ceil__()
    return (f"Ascending primitive coefficients [{-p}, {q}], degree=1, H={q}, l1={p+q}; "
            f"{lower} < 2^{exponent} (qG-p) < {upper}.")


def compare_small(numerator, scale, records):
    # A direct scan includes imprimitive nearest pairs and both parity classes.
    for bits in (8, 12, 16):
        direct = min((score_at_proxy(d, numerator, scale), d)
                     for d in range(1, (1 << bits) + 1))
        assert direct == records[bits][0]

    indices = set(range(1, 37))
    ratios = cutoff_ratios(indices)
    a, _, c = explicit_jets(max(indices))
    for n in indices:
        assert ratios[n] == sum(c[:n+1]) / sum(a[:n+1])
    checked = 0
    for n in range(8, 33):
        for k in (1, n // 2):
            power = 1 << k
            lo, hi = ratios[n], ratios[n+1]
            odd, q = least_odd_pair((1-hi)/power, (1-lo)/power)
            other_lo, other_hi = ratios[n+2], ratios[n+3]
            _, other_q = least_odd_pair((1-other_hi)/power, (1-other_lo)/power)
            assert q * other_q * (other_hi-lo) >= 2 * power
            bound = barrier(other_lo, other_hi, power*odd, q, k)
            assert 0 < bound <= other_q**2 * (other_hi-other_lo) / power
            checked += 1
    return checked


def actual_interval(d, numerator, scale, g_lo, g_hi, include_small):
    q = (2*d*numerator + scale) // (2*scale)
    assert q == (2*d*(numerator+1) + scale) // (2*scale)
    if d % 2:
        d, q = 2*d, 2*q
    k = (d & -d).bit_length() - 1
    p = q - d
    anchor = Fraction(p, q)
    distance = max(abs(anchor - g_lo), abs(anchor - g_hi))
    bits = distance.denominator.bit_length() - distance.numerator.bit_length()
    start = max(8, bits - 3 * bits.bit_length() - 25)
    stop = bits + 20
    ratios = cutoff_ratios(set(range(start, stop + 2)))
    barriers = {j: barrier(ratios[j], ratios[j+1], d, q, k) for j in range(start, stop+1)}
    n = max(barriers, key=barriers.get)
    power = 1 << k
    high = first_neighbor(ratios[n], ratios[n+1], d, q, power)
    assert high is not None
    high_fraction = certify_minimum(ratios[n], ratios[n+1], k, high)
    high_squared = high**2 * (ratios[n+1] - ratios[n]) / power
    gap = isqrt(high_squared.numerator // high_squared.denominator)
    high_lines = [
        f"Actual cutoff n={n}, k={k}: b={high}; {gap} <= b/Q < {gap+1}.",
        f"n={n}. " + polynomial_certificate(high_fraction, g_lo, g_hi),
    ]
    assert 0 < power*(ratios[n+1]-ratios[n]) < 1
    if not include_small:
        return high_lines
    low_indices = [j for j in barriers if ratios[j] <= anchor <= ratios[j+1]]
    assert len(low_indices) == 1
    small, = low_indices
    assert certify_minimum(ratios[small], ratios[small+1], k, q) == anchor
    low_reciprocal_squared = power / (q**2 * (ratios[small+1] - ratios[small]))
    inverse = isqrt(low_reciprocal_squared.numerator // low_reciprocal_squared.denominator)
    left, right = small, small
    while barriers.get(left-1, 0) > 100:
        left -= 1
    while barriers.get(right+1, 0) > 100:
        right += 1
    assert left < small < right
    assert all(0 < power*(ratios[j+1]-ratios[j]) < 1 for j in range(left, right+1))
    return [
        f"Actual cutoff n={small}, k={k}: b={q}; {inverse} <= Q/b < {inverse+1}.",
        f"For every n in [{left},{right}] except {small}, k={k}, the separation bound gives b > 10 Q.",
        f"n={small}. " + polynomial_certificate(anchor, g_lo, g_hi),
    ] + high_lines


def report():
    caps = (8, 12, 16, 64, 128, 256, 512, 1024)
    bits = max(caps)
    scale = 1 << (2*bits + 80)
    g_lo, g_hi = enclosure(2*bits + 112)
    theta_lo, theta_hi = 1/(1-g_lo), 1/(1-g_hi)
    numerator = (theta_lo*scale).__floor__()
    assert (theta_hi*scale).__floor__() == numerator
    records, total = catalog(caps, numerator, scale)
    checked = compare_small(numerator, scale, records)
    lines = [f"Upper bound 2^{bits} inclusive; {total} distinct candidate integers from certified CF prefixes.",
             f"Direct enumeration through 2^8, 2^12, 2^16; 36 direct cutoff convolutions; {checked} neighboring minimum checks."]
    digits = 10**12
    for cap in caps:
        (score, d), (next_score, _) = records[cap]
        # Distance to the nearest integer is 1-Lipschitz.
        error = 1 << (2*cap)
        assert 0 < score - error and 2*(score + error) < scale
        assert score + error < next_score - error
        low = (score - error) * digits // scale
        high = -(-(score + error) * digits // scale)
        k = (d & -d).bit_length() - 1
        lines.append(f"H={cap}: unique D=2^{k} * {d >> k}; {low} < 10^12 min W(D) < {high}.")

    score, d = records[bits][0]
    error = 1 << (2*bits)
    saved_bits = 0
    while (score-error) << saved_bits <= scale:
        saved_bits += 1
    lines.append(f"Every integer 2^{16*saved_bits} <= D <= 2^{bits} satisfies W(D) > D^(-1/16).")
    small_count, count, last = sixteenth_exceptions(numerator, scale, min(bits, 16*saved_bits))
    lines.append(f"Exactly {count} integers through 2^{bits} satisfy W(D) < D^(-1/16), "
                 f"including {small_count} through 2^16; largest D={last}.")
    lines.append("The continued-fraction and odd-multiple classification agrees with direct enumeration on (2^16,2^18].")
    lines.append("Intervals for the largest exceptional D at exponent 1/16:")
    lines.extend(actual_interval(last, numerator, scale, g_lo, g_hi, include_small=False))
    lines.append("Intervals for the global minimizer of W:")
    lines.extend(actual_interval(d, numerator, scale, g_lo, g_hi, include_small=True))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = report()
    if args.check and output != (PACKAGE / "mixed-exponent-output.txt").read_text(encoding="utf-8"):
        raise SystemExit("mixed exponent output differs from the frozen certificate")
    print(output, end="")

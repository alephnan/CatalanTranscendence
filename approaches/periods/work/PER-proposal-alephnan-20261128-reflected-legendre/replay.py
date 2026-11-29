"""Rational checks for the reflected Legendre germ and its prime residues."""

import argparse
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import ceil, comb, floor, gcd, isqrt, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from shared.catalan import enclosure  # noqa: E402


def seeds(n):
    c, e, r, central = [Q(1)], [Q(1)], [Q(0)], [Q(1)]
    for k in range(n):
        index = k + 1
        c.append(c[-1] * Q(2*k + 1, 2*index)**2)
        e.append(e[-1] * Q(2*index, 2*k + 3)**2)
        r.append((Q((2*k + 1)**2, 4)*r[-1] - central[-1]/16) / index**2)
        central.append(central[-1] * Q(2*k + 1, 2*index))
    return c, e, r, central


def check_b_source():
    n = 40
    _, _, r, central = seeds(n)
    b = [Q(0), Q(1), Q(-3)]
    for k in range(3, n + 1):
        b.append(((4 - 32*(k - 1)**2)*b[-1] - 256*(k - 2)**2*b[-2]) / k**2)
    scaled = [entry * Q(-1, 16)**k for k, entry in enumerate(b)]
    assert multiply(scaled, central) == r


def conic(series):
    """Substitute w=4z/(1+4z^2) by binomial coefficients."""
    n = len(series) - 1
    result = [Q(0)] * (n + 1)
    result[0] = series[0]
    for k in range(1, n + 1):
        if not series[k]:
            continue
        coefficient = series[k] * 4**k
        for j in range((n-k)//2 + 1):
            result[k + 2*j] += coefficient * (-4)**j * comb(k + j - 1, j)
    return result


def input_series(a, b, q, n):
    c, e, r, _ = seeds(n // 2)
    f = [Q(0)] * (n + 1)
    homogeneous = [Q(0)] * (n + 1)
    for j in range(n + 1):
        k = j // 2
        if j % 2:
            f[j] = -Q(a, 4)*e[k]
        else:
            f[j] = q*c[k] + b*r[k]
            homogeneous[j] = c[k]
    return conic(f), conic(homogeneous)


def multiply(a, b):
    size = min(len(a), len(b))
    return [sum(a[k]*b[n-k] for k in range(n + 1)) for n in range(size)]


def derivative(series):
    return [k * series[k] for k in range(1, len(series))]


def add(left, right, sign=1):
    return [a + sign*b for a, b in zip(left, right)]


def shift(series, power):
    return ([Q(0)] * power + series)[:len(series)]


def inverse(series):
    result = [1 / series[0]]
    for n in range(1, len(series)):
        result.append(-sum(series[j]*result[n-j] for j in range(1, n + 1)) / series[0])
    return result


def square_root_one(series):
    assert series[0] == 1
    result = [Q(1)]
    for n in range(1, len(series)):
        result.append((series[n] - sum(result[k]*result[n-k] for k in range(1, n))) / 2)
    return result


def prime_list(n):
    return [p for p in range(2, n + 1) if all(p % k for k in range(2, isqrt(p) + 1))]


def strip(value, bad):
    for p in bad:
        while value % p == 0:
            value //= p
    return value


def prefix_check(f, bad):
    actual = target = 1
    for n, entry in enumerate(f):
        actual = lcm(actual, entry.denominator)
        target = lcm(target, max(n, 1))
        assert strip(actual, bad) == strip(target, bad)**2


def residue(value, prime):
    assert value.denominator % prime
    return (value.numerator * pow(value.denominator, -1, prime)) % prime


def block_check(f, homogeneous, a, q, limit):
    # Test polynomials, a rational expression with a vanishing denominator
    # at zero, and an implicit algebraic branch with zero initial derivative
    # of its defining polynomial. The Wronskian direction vanishes.
    fp = derivative(f)
    ep = derivative(homogeneous)
    square = multiply(f, f)
    square_direction = [2*v for v in multiply(f, homogeneous)]
    product = multiply(f, fp)
    product_direction = add(multiply(homogeneous, fp), multiply(f, ep))
    denominator = f[1:]  # (f-f(0))/z, with a unit over Q
    assert denominator[0] == -a and f[0] == q
    ratio = inverse(denominator)
    ratio_numerator = multiply(multiply(ratio, ratio), homogeneous)
    # Direction of z/(f-q) has one Laurent pole.
    ratio_direction = [-v for v in ratio_numerator[1:]]
    radicand = shift(f, 1)
    radicand[0] = Q(1)
    root = square_root_one(radicand)
    branch = shift(root, 2)
    branch_direction = [v/2 for v in shift(multiply(inverse(root), homogeneous), 3)]
    wronskian = add(multiply(homogeneous, fp), multiply(ep, f), -1)
    forms = [
        (f, homogeneous), (fp, ep), (square, square_direction),
        (product, product_direction), (ratio, ratio_direction),
        (branch, branch_direction), (wronskian, [Q(0)] * len(wronskian)),
    ]
    primes = [p for p in prime_list(limit) if p >= 17 and a % p]
    comparisons = hits = 0
    for values, direction in forms:
        for p in primes:
            for j in range(8):
                lhs = residue(p*p*values[p+j], p)
                rhs = residue(-a*direction[j], p)
                assert lhs == rhs, (p, j, lhs, rhs)
                comparisons += 1
                if lhs:
                    assert values[p+j].denominator % (p*p) == 0
                    hits += 1
    return comparisons, hits


def atan(q):
    terms = 30
    value = sum((-1)**k * q**(2*k+1)/(2*k+1) for k in range(terms))
    return value, value + q**(2*terms+1)/(2*terms+1)


def pi_bounds():
    left = atan(Q(1, 5))
    right = atan(Q(1, 239))
    return 16*left[0]-4*right[1], 16*left[1]-4*right[0]


def sum_interval(series, t, lower_tail, upper_tail):
    value = Q(0)
    for entry in reversed(series):
        value = value*t + entry
    factor = t**len(series)/(1-t)
    return value + lower_tail*factor, value + upper_tail*factor


def arch_checks():
    c, e, r, _ = seeds(220)
    pi_lo, pi_hi = pi_bounds()
    y_lo, y_hi = sum_interval(c, Q(1, 2), 0, 1)
    bound = (pi_lo*y_lo*y_lo/2, pi_hi*y_hi*y_hi/2)
    assert bound[1] < Q(9, 4) < 1 + Q(7, 8) + Q(7, 8)**2/2

    # a=b=1 on the real distinguished branch, so swapping w and v
    # preserves f. Bounded tails use -1/8 <= r_j <= 0.
    g_lo, g_hi = enclosure(160)
    q_lo, q_hi = pi_lo*pi_lo/16 + g_lo/2, pi_hi*pi_hi/16 + g_hi/2
    def value_at(w):
        cf = sum_interval(c, w*w, 0, 1)
        ce = sum_interval(e, w*w, 0, 1)
        cr = sum_interval(r, w*w, -Q(1, 8), 0)
        return q_lo*cf[0]-w*ce[1]/4+cr[0], q_hi*cf[1]-w*ce[0]/4+cr[1]

    at_third = value_at(Q(3, 5))
    at_quarter = value_at(Q(4, 5))
    residual = at_third[0]-at_quarter[1], at_third[1]-at_quarter[0]
    assert residual[0] < 0 < residual[1] and residual[1] - residual[0] < Q(1, 10**29)
    return [
        f"pi*F(1/2)^2/2, scaled by 10^12: [{floor(bound[0]*10**12)}, {ceil(bound[1]*10**12)}]",
        f"reflected a=b=1 residual f(1/6)-f(1/4), scaled by 10^25: [{floor(residual[0]*10**25)}, {ceil(residual[1]*10**25)}]",
    ]


def transport_check():
    # Row vectors of primitive homogeneous solutions after words in
    # the two orientated cusp generators and their inverses.
    vectors = {(1, 1), (1, -1)}
    for _ in range(7):
        next_round = set(vectors)
        for x, y in vectors:
            for sign in (-2, 2):
                next_round.add((x + sign*y, y))
                next_round.add((x, y + sign*x))
        vectors = next_round
    assert all(x % 2 and y % 2 and gcd(x, y) == 1 for x, y in vectors)
    return len(vectors)


def deletion_check():
    """Check the row deletion inequality with intermixed retained costs."""
    levels = [Q(0), Q(1, 2), Q(3, 2), Q(2), Q(3), Q(5)]
    count = equal = 0

    def weighted(costs):
        if not costs:
            return Q(0)
        return sum((2*i + 1)*value for i, value in enumerate(costs)) / len(costs)

    for length in range(1, 7):
        for costs in combinations_with_replacement(levels, length):
            full = weighted(costs)
            eligible = [i for i, cost in enumerate(costs) if cost >= 2]
            for removed_count in range(1, len(eligible) + 1):
                for removed in combinations(eligible, removed_count):
                    retained = [value for i, value in enumerate(costs) if i not in removed]
                    excess = full - weighted(retained) - 2*removed_count
                    assert excess >= 0
                    count += 1
                    equal += excess == 0
    return count, equal


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check frozen output")
    check = parser.parse_args().check
    check_b_source()
    lines = ["41 Taylor coefficients match the original inhomogeneous recurrence"]
    for a, b, q in [(2, 3, -1), (-3, 5, 0)]:
        f, homogeneous = input_series(a, b, q, 168)
        assert all(entry.denominator == 1 for entry in homogeneous)
        bad = [p for p in prime_list(10) if (2*a*b) % p == 0]
        prefix_check(f, bad)
        count, hits = block_check(f, homogeneous, a, q, 151)
        lines.append(f"a={a}, b={b}, q={q}: 169 reduced prefix checks, {count} prime residues, {hits} nonzero")
    lines.extend(arch_checks())
    lines.append(f"{transport_check()} primitive continued infinity directions checked modulo 2")
    count, equal = deletion_check()
    lines.append(f"{count} weighted deletion comparisons, {equal} equalities")
    output = "\n".join(lines) + "\n"
    if check and Path(__file__).with_name("output.txt").read_text(encoding="utf-8") != output:
        raise SystemExit("output differs from the frozen certificate")
    sys.stdout.write(output)


if __name__ == "__main__":
    main()

"""Exact arithmetic checks for the order-three, pure-dilogarithm formula."""

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from math import lcm
from pathlib import Path
import sys


PACKAGE = Path(__file__).resolve().parent
PREDECESSOR = PACKAGE.parent / "PER-proposal-alephnan-20261125-gaussian-dilog" / "replay.py"
spec = spec_from_file_location("gaussian_subdivision", PREDECESSOR)
subdivision = module_from_spec(spec)
spec.loader.exec_module(subdivision)
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure


def landen(z):
    """The involution z/(z-1) on a pair of rational components."""
    x, y = z
    denominator = (x - 1)**2 + y**2
    return (x * (x - 1) + y**2) / denominator, -y / denominator


def upper(z):
    x, y = z
    return ((x, y), 1) if y > 0 else ((x, -y), -1)


def add_letter(letters, z, weight):
    if z[1]:
        key, sign = upper(z)
        letters[key] += sign * weight


def orbit_sum(letters):
    """Collect using Im conjugation and the D(z/(z-1)) sign."""
    result = defaultdict(Q)
    for z, weight in letters.items():
        z, sign = upper(z)
        other, other_sign = upper(landen(z))
        if other < z:
            result[other] -= sign * other_sign * weight
        else:
            result[z] += sign * weight
    return {z: c for z, c in result.items() if c}


def mixed(z, y):
    return y + (1 - y) * z[0], (1 - y) * z[1]


def formula(b):
    radius = 2*b + 2
    leaves = subdivision.descend(radius)
    letters = defaultdict(Q)
    original = {}
    for (a, c), weight in leaves.items():
        norm = a*a + c*c
        z = Q(a, norm), Q(-c, norm)
        original[z] = weight
        add_letter(letters, z, weight)
        e, cutoff, v = subdivision.log_norm_parts(norm, radius)
        real_logs = {Q(1, k): e + int(k <= cutoff) for k in range(radius+1, 2*radius+1)}
        if v:
            real_logs[v] = real_logs.get(v, 0) + 1
        total = sum(real_logs.values())
        add_letter(letters, z, weight*total/2)
        add_letter(letters, landen(z), weight*total/2)
        for y, multiplicity in real_logs.items():
            u = mixed(z, y)
            part = -weight*multiplicity/2
            add_letter(letters, u, part)
            add_letter(letters, landen(u), part)
    letters = {z: c for z, c in letters.items() if c}
    assert orbit_sum(letters) == orbit_sum(original)
    assert len(orbit_sum(original)) == len(leaves)
    assert all(b*b*(x*x+y*y) <= 1 for x, y in letters)
    return letters, leaves


def enclose_pure(letters, b, terms=128, bits=150):
    """Outward rounding per imaginary Taylor term, then a uniform geometric tail."""
    scale = 1 << bits
    lower = upper_bound = Q(0)
    tail = Q(1, b**terms*(b-1))
    for (x, y), weight in letters.items():
        denominator = lcm(x.denominator, y.denominator)
        real = int(x * denominator)
        imag = int(y * denominator)
        real_power, imag_power, den_power = 1, 0, 1
        total = 0
        for n in range(1, terms+1):
            real_power, imag_power = (real_power*real-imag_power*imag,
                                      real_power*imag+imag_power*real)
            den_power *= denominator
            total += (scale * imag_power) // (den_power*n*n)
        lo = Q(total, scale) - tail
        hi = Q(total+terms, scale) + tail
        lower += weight * (lo if weight > 0 else hi)
        upper_bound += weight * (hi if weight > 0 else lo)
    return lower, upper_bound


def prime_divisors(n):
    primes = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            primes.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        primes.append(n)
    return primes


def check_poles(b, radius, letters, leaves):
    """Independent finite witnesses for pole survival and denominator growth."""
    first = (radius+1)//2
    witnesses = set()
    prime_witnesses = set()
    for s in range(first, radius):
        p = (s*s-1, -2*s)
        assert p in leaves
        norm = (s*s+1)**2
        z = Q(p[0], norm), Q(-p[1], norm)
        for k in range(radius+1, 2*radius+1):
            u = mixed(z, Q(1, k))
            assert letters[u] < 0 and u not in witnesses
            assert 0 < u[1]/(u[0]**2+u[1]**2) < 1
            witnesses.add(u)
        for prime in prime_divisors(s*s+1):
            if prime > 2*radius:
                assert prime not in prime_witnesses
                prime_witnesses.add(prime)
                assert (b*mixed(z, Q(1, radius+1))[1]).denominator % prime**2 == 0
    assert len(witnesses) == radius*(radius//2)
    assert prime_witnesses
    for prime in range(radius+1, 2*radius+1):
        if prime_divisors(prime) == [prime]:
            assert (b*mixed(z, Q(1, prime))[1]).denominator % prime == 0
    return len(witnesses), len(prime_witnesses)


def report():
    rows = []
    target = enclosure(130)
    for b in (2, 4, 8, 16, 32):
        radius = 2*b+2
        letters, leaves = formula(b)
        denominator = lcm(*(q.denominator for q in letters.values()))
        assert 2**denominator < radius**8
        own = lcm(*(d for z in letters for d in ((b*z[0]).denominator, (b*z[1]).denominator)))
        row = (f"b={b}, R={radius}, leaves={len(leaves)}, conjugate pairs={len(letters)}, "
               f"dyadic denominator={denominator}, slope denominator bits={own.bit_length()}")
        if b <= 8:
            lo, hi = enclose_pure(letters, b)
            assert lo < target[1] and target[0] < hi and hi-lo < Q(1, 2**85)
            row += ", pure Li2 interval width < 2^-85, intersects ENC-0001"
        if radius >= 65:
            count, prime_count = check_poles(b, radius, letters, leaves)
            row += f", {count} certified uncancelled upper poles, {prime_count} large split primes"
        rows.append(row)
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="compare the exact archived output")
    args = parser.parse_args()
    output = report()
    if args.check and output != (PACKAGE/"output.txt").read_text(encoding="utf-8"):
        raise SystemExit("the exact replay disagrees with output.txt")
    print(output, end="")

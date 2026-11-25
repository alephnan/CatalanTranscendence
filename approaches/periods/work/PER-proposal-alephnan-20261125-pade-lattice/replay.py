"""Exact checks for the fixed-total determinant and prime-window lattice."""

import argparse
from fractions import Fraction as Q
from functools import cache
from itertools import permutations
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def determinant(rows):
    a, b, c = rows
    return (a[0] * (b[1]*c[2] - b[2]*c[1])
            + a[1] * (b[2]*c[0] - b[0]*c[2])
            + a[2] * (b[0]*c[1] - b[1]*c[0]))


@cache
def coefficients(a, b):
    m = a + b
    return tuple(Q((-1)**k * comb(m, k), factorial(a)*factorial(b))
                 * prod(k + Q(1, 2) + i for i in range(a))
                 * prod(k + Q(1, 2) + i for i in range(b))
                 for k in range(m + 1))


@cache
def row(a, b, z):
    # Divide Q(z)-Q(x) by z-x by synthetic division, with coefficients in x.
    coeff = coefficients(a, b)
    accumulated = coeff[-1]
    second = [Q(0), Q(0)]
    for j in reversed(range(len(coeff) - 1)):
        for s in (1, 2):
            second[s-1] += accumulated / (2*j+1)**s
        accumulated = z * accumulated + coeff[j]
    return (accumulated, *second)


def closed(a, b):
    m = a+b
    return Q(-2 * 4**m * comb(2*a, a) * comb(2*b-4, b-2)
             * (a-b+1)*(a-b+2)*(a-b+3),
             comb(2*m, m)**2 * (a+1)**2 * (a+2) * b * (b-1)**2)


@cache
def moment(a, b, s, j):
    return sum(value / (2*(k+j)+1)**s
               for k, value in enumerate(coefficients(a, b)))


def minor_at_minus_one(a, b, offsets):
    # Build only degree-zero/degree-one terms in the Laurent determinant.
    m = a+b
    total = Q(0)
    for pi in permutations(range(3)):
        inv = sum(pi[i] > pi[j] for i in range(3) for j in range(i+1, 3))
        i, j, k = [offsets[t] for t in pi]
        q = coefficients(a+i, b-i)
        for loss in (0, 1):
            for t in range(a+j, a+j+2):
                for v in range(b-k, b-k+2):
                    power = m-loss-(t+1)-(v+1)
                    if power >= 0:
                        total += ((-1)**(inv+power) * q[m-loss]
                                  * moment(a+j, b-j, 1, t)
                                  * moment(a+k, b-k, 2, v))
    return total


def valuation(x, p):
    def order(k):
        v = 0
        while k % p == 0:
            k //= p
            v += 1
        return v
    if not x:
        raise ValueError("valuation used only on nonzero inputs")
    return order(x.numerator)-order(x.denominator)


def primes(lo, hi):
    return [p for p in range(max(2, lo+1), hi)
            if all(p % k for k in range(2, isqrt(p)+1))]


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def actual(a, b):
    B, minus_a1, minus_a2 = row(a, b, -1)
    return B, -minus_a1, -minus_a2


def transformed(rows, p):
    return [(B, p*A1, p*A2-A1) for B, A1, A2 in rows]


def coefficients_for_target(rows, target, modulus):
    den = determinant(rows)
    answer = []
    for i in range(3):
        replaced = list(rows)
        replaced[i] = target
        answer.append(residue(determinant(replaced)/den, modulus))
    assert all(sum(h * residue(rows[i][j], modulus) for i, h in enumerate(answer))
               % modulus == target[j] % modulus for j in range(3))
    return answer


def crt_fixture(n):
    rows = [actual(n+i, n-i) for i in range(3)]
    coeff = [0, 0, 0]
    modulus = 1
    prime_window = primes(2*n, 4*n)
    for p in prime_window:
        mod = p*p
        local = coefficients_for_target(transformed(rows, p), (1, 0, 0), mod)
        for i in range(3):
            coeff[i] += modulus * ((local[i]-coeff[i])*pow(modulus, -1, mod) % mod)
        modulus *= mod
    coeff = [v if 2*v <= modulus else v-modulus for v in coeff]
    B, A1, A2 = [sum(x*row[j] for x, row in zip(coeff, rows)) for j in range(3)]
    assert B and all(residue(B, p*p) == 1 and A2.denominator % p for p in prime_window)
    value = A2/B
    pair = (-value.numerator, value.denominator)
    low, high = polynomial_interval(pair, enclosure(256))
    scale = 2**32
    left, right = (low*scale).__floor__(), (high*scale).__ceil__()
    assert left*right > 0 and all(value.denominator % p for p in prime_window)
    return (f"n={n}, primes={prime_window}, coefficients={coeff}, modulus={modulus}\n"
            f"primitive qX-p ascending={list(pair)}, degree=1, H={max(map(abs,pair))}, "
            f"length={sum(map(abs,pair))}\n"
            f"signed interval for qG-p: ({left}, {right}) * 2^-32")


def shifted_odd_content(n, i):
    integers = [c * 4**(2*n) for c in coefficients(n+i, n-i)]
    assert all(c.denominator == 1 for c in integers)
    content = gcd(*(c.numerator for c in integers))
    return content // (content & -content)


def content_fixture():
    n = 18
    contents = tuple(shifted_odd_content(n, i) for i in range(3))
    assert contents == (5191725, 46725525, 158866785)
    moment_lcm = lcm(*range(1, 4*n, 2))
    determinant_value = moment_lcm**3 * abs(closed(n, n))
    raw_odd_index = determinant_value / 2**valuation(determinant_value, 2)
    normalized_index = raw_odd_index / prod(contents)
    assert normalized_index == 626866880513385530575229489234042625
    for n, expected in ((53, (0, 1, 1)), (54, (0, 0, 1))):
        assert tuple(valuation(shifted_odd_content(n, i), 53) for i in range(3)) == expected
    return (f"n=18, shifted odd contents={contents}, "
            f"coefficient-normalized odd lattice index={normalized_index}; "
            "shifted wraparound checked at n=53,54.")


def report():
    shapes = identities = recurrences = units = index_p = deep = 0
    for m in range(4, 31):
        for b in range(2, m//2 + 1):
            a = m-b
            shapes += 1
            value = closed(a, b)
            assert value < 0
            if a == b:
                exact_v2 = 4*a - valuation(a-1, 2) - 2*valuation(a+1, 2) - valuation(a+2, 2)
                assert valuation(value, 2) == exact_v2
            for z in (Q(-3, 2), -1, 0, 1, Q(7, 4)):
                matrix = [row(a+j, b-j, z) for j in range(3)]
                assert determinant(matrix) == value
                identities += 1
            raw = [actual(a+j, b-j) for j in range(3)]
            if b >= 3:
                offsets = list(range(4))
                rows = [actual(a+j, b-j) for j in offsets]
                signs = []
                for skip in offsets:
                    kept = [j for j in offsets if j != skip]
                    minor = minor_at_minus_one(a, b, tuple(kept))
                    assert minor == determinant([rows[j] for j in kept])
                    signs.append((-1)**skip * minor)
                assert signs[0] and signs[3]
                assert all(sum(h*r[k] for h, r in zip(signs, rows)) == 0 for k in range(3))
                recurrences += 1
            for p in primes(m, 2*m):
                matrix = transformed(raw, p)
                assert all(x.denominator % p for r in matrix for x in r)
                assert valuation(determinant(matrix), p) == int(p <= 2*a)
                if p <= 2*a:
                    sign = (-1)**((p-1)//2)
                    assert all(residue(y - sign*x, p) == 0 for x, y, z in matrix)
                    for B, A1, A2 in raw:
                        if residue(B, p):
                            assert valuation(A2/B, p) == -2
                    index_p += 1
                else:
                    units += 1
                    for target in ((0, 0, 1), (1, 2, 3)):
                        coefficients_for_target(matrix, target, p**3)
                        deep += 1
    return "\n".join((
        f"{identities} exact determinant evaluations in {shapes} shapes at five points.",
        f"{recurrences} common order-three shape recurrences, all four polynomial minors checked.",
        f"Transformed local lattices: {units} of index one and {index_p} of index p.",
        f"{deep} independent target checks at p^3 in unit lattices.",
        "All index-p lattices satisfy the single predicted congruence; "
        "unit normalizers have weight-two valuation -2.",
        content_fixture(), crt_fixture(4), crt_fixture(8),
    )) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = report()
    if args.check and output != (PACKAGE / "output.txt").read_text(encoding="utf-8"):
        raise SystemExit("the exact replay differs from output.txt")
    print(output, end="")

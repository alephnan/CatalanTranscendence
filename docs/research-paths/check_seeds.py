"""Exact starting checks for the five research assignments, using the standard library."""

from fractions import Fraction
from itertools import permutations
from math import isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from shared.catalan import enclosure


def check_taylor_margin():
    rho = Fraction("278.376313578")
    eta = Fraction("54.68745")
    assert rho / 3 - eta < eta
    print(f"Taylor orders j <= p/3: positive margin {2 * eta - rho / 3}")


def check_apery():
    def h(n):
        return 20 * n**2 - 8 * n + 1

    def solution(first, second):
        values = [Fraction(first), second]
        for n in range(1, 9):
            middle = 3520*n**6 + 5632*n**5 + 2064*n**4 - 384*n**3 - 156*n**2 + 16*n + 7
            back = (2*n - 1)**2 * (2*n)**2 * h(n + 1)
            front = (2*n + 1)**2 * (2*n + 2)**2 * h(n)
            values.append((middle * values[-1] + back * values[-2]) / front)
        return values

    u = solution(1, Fraction(7, 4))
    v = solution(0, Fraction(13, 8))
    assert (u[2], v[2]) == (Fraction(649, 64), Fraction(10699, 1152))
    for n in range(len(u) - 1):
        wronskian = u[n] * v[n + 1] - u[n + 1] * v[n]
        assert wronskian == Fraction((-1)**n * h(n + 1), 8 * (2*n + 1)**2 * (n + 1)**2)
    print("Apery recurrence: terms at n=2 and adjacent determinants through n=8 match")


def check_series(prime):
    last = 3 * prime + 2
    a = [Fraction(1, 2*j + 1) for j in range(last + 1)]
    f = [value**2 for value in a]

    def product(left, right):
        return [sum(left[k] * right[n-k] for k in range(n+1)) for n in range(last+1)]

    f_squared = product(f, f)
    a_squared = product(a, a)
    fourth = product(a_squared, a_squared)
    dilated = [a[n//3] if n % 3 == 0 else 0 for n in range(last+1)]
    mixed = product(product(a_squared, a), dilated)
    assert Fraction(2, 9) + Fraction(22, 9) == Fraction(8, 3)
    first_failure = None
    for n in range(last+1):
        diagonal = f[n//2]**2 if n % 2 == 0 else 0
        shifted = fourth[n-1] if n else 0
        value = f_squared[n] - diagonal - Fraction(2, 9) * shifted + Fraction(22, 9) * mixed[n]
        if value.denominator % prime**4 == 0:
            first_failure = n
            break
    assert first_failure == 3*prime - 3
    return first_failure


def check_bbp():
    coefficients = {
        2: 36864, 3: -30720, 4: -30720, 6: -6144, 7: -1536, 9: 2304,
        10: 2304, 11: 384, 12: 1536, 14: 768, 15: 480, 19: 24,
        20: -120, 21: -36, 22: 48, 23: -6,
    }
    assert sum(coefficients.values()) == -24570
    low, high = enclosure(240)
    partial = Fraction(0)
    checked = 0
    for count in range(1, 13):
        k = count - 1
        block = sum(Fraction(value, (24*k + j)**2) for j, value in coefficients.items())
        partial += block / 4096**count
        tail_bound = Fraction(sum(map(abs, coefficients.values())),
                              (24*count + 2)**2 * 4096**count * 4095)
        assert partial - tail_bound < low < high < partial
        for p in range(12*count + 1, 24*count):
            if p % 24 not in (19, 23) or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
                continue
            assert partial.denominator % p**2 == 0 and partial.denominator % p**3 != 0
            checked += 1
    assert checked > 0
    print(f"BBP: 12 exact partial sums, tail intervals, {checked} prime valuations")


def dot(left, right):
    return sum(a*b for a, b in zip(left, right))


def check_lattice():
    scale = 10**6
    rounded = (scale, 915966, 838993)
    low, high = enclosure(128)
    for power in (1, 2):
        assert rounded[power] - Fraction(1, 2) < scale * low**power
        assert scale * high**power < rounded[power] + Fraction(1, 2)

    basis = [(12, -36, 25, 49), (85, -47, -50, -52), (0, -109, 119, -127)]
    determinant = 0
    for i, j, k in permutations(range(3)):
        sign = (-1)**((i > j) + (i > k) + (j > k))
        determinant += sign * basis[0][i] * basis[1][j] * basis[2][k]
    assert abs(determinant) == 1
    orthogonal = []
    for row in basis:
        assert dot(row[:3], rounded) == row[3]
        residual = list(row)
        for previous in orthogonal:
            weight = Fraction(dot(row, previous), dot(previous, previous))
            residual = [x - weight*y for x, y in zip(residual, previous)]
        orthogonal.append(residual)
    minimum = min(dot(row, row) for row in orthogonal)
    assert minimum == 4466 and minimum > 4 * 33**2
    print(f"Lattice: unimodular basis, minimum squared Gram-Schmidt length {minimum}, height 33")


if __name__ == "__main__":
    check_taylor_margin()
    check_apery()
    for prime in (7, 13, 17):
        print(f"Square series: p={prime}, first fourth-order denominator at n={check_series(prime)}")
    check_lattice()
    check_bbp()

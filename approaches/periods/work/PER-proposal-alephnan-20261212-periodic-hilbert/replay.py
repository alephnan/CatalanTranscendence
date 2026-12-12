"""Standard-library self-checks for the periodic Hilbert pencil."""

import argparse
import json
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd, lcm, log


def det(matrix):
    """Exact elimination over fractions, also used for small block checks."""
    rows = [list(map(Q, row)) for row in matrix]
    d = Q(1)
    n = len(rows)
    for i in range(n):
        k = next((k for k in range(i, n) if rows[k][i]), None)
        if k is None:
            return Q(0)
        if k != i:
            rows[i], rows[k] = rows[k], rows[i]
            d = -d
        pivot = rows[i][i]
        d *= pivot
        for row in rows[i + 1:]:
            if row[i]:
                factor = row[i] / pivot
                for j in range(i + 1, n):
                    row[j] -= rows[i][j] * factor
    return d


def check_blocks():
    for theta in (Q(1, 4), Q(3, 4)):
        for e in range(2):
            def h(j, a):
                return sum(((theta + k) ** (-a) for k in range(j + e)), Q(0))

            def entry(j, k):
                if j == k:
                    return -h(j, 2)
                return (h(j, 1) - h(k, 1)) / (j - k)

            values = []
            for n in range(1, 4):
                d = det([[entry(j, k) for k in range(n)] for j in range(n)])
                assert bool(d) == bool(n > 1 or e)
                values.append(str(d))
            print(theta, e, *values)


def affine(q, h):
    mean = (1 + q) / 2
    a = (-1)**h * (1 - q) / 2
    b = mean / (8 * a)
    r = -sum(((mean + (-1)**k * a) / (2 * k + 1)**2 for k in range(h)), Q(0))
    return a, b, r


def pencil(q, h, indices):
    def d(k):
        return 2 * (k + h) + 1

    def w(k):
        return q if k % 2 else Q(1)

    def entry(i, j):
        if i == j:
            return -sum((w(k) / d(k)**2 for k in range(i)), Q(0))
        start, end = sorted((i, j))
        if (i - j) % 2 == 0:
            s = sum(w(k) / d(k) for k in range(start, end))
        elif q:
            s = w(j) * sum(Q(1, d(k)) for k in range(start, end))
        else:
            s = Q(0)
        return s / (2 * (end - start))

    return [[entry(i, j) for j in indices] for i in indices]


def det_at(matrix, x):
    return det([[a + (x if i == j else 0) for j, a in enumerate(row)]
                for i, row in enumerate(matrix)])


def evaluate(p, x):
    y = Q(0)
    for a in reversed(p):
        y = y * x + a
    return y


def coefficients(matrix):
    n = len(matrix)
    values = [det_at(matrix, x) for x in range(n + 1)]
    p = [Q(0)] * (n + 1)
    basis = [Q(1)]
    for j in range(n + 1):
        for k, v in enumerate(basis):
            p[k] += v * values[0]
        values = [v - u for u, v in zip(values, values[1:])]
        basis = [(u - j * v) / (j + 1)
                 for u, v in zip([0] + basis, basis + [0])]
    assert p[n] == 1 and evaluate(p, -1) == det_at(matrix, -1)
    return p


def primitive(p):
    d = lcm(*(x.denominator for x in p))
    z = [int(d * x) for x in p]
    g = gcd(*z)
    if z[-1] < 0:
        g = -g
    z = [v // g for v in z]
    assert z[-1] > 0 and gcd(*z) == 1
    return z, Q(d, g)


def ceil_div(x, d):
    return -((-x) // d)


def multiply(u, v, d):
    products = [a * b for a in u for b in v]
    return min(products) // d, ceil_div(max(products), d)


@lru_cache(maxsize=None)
def constants(bits):
    """Return integer endpoint pairs scaled by 2**bits."""
    d = 1 << bits
    c_lo = c_hi = v_lo = v_hi = d
    g_lo, g_hi = 0, 1
    for j in range(bits):
        g_lo += v_lo // (1 << (j + 1))
        g_hi += ceil_div(v_hi, 1 << (j + 1))
        j2 = 2 * j + 2
        c_lo = j2 * c_lo // (j2 + 1)
        c_hi = ceil_div(j2 * c_hi, j2 + 1)
        v_lo = (j2 * v_lo + c_lo) // (j2 + 1)
        v_hi = ceil_div(j2 * v_hi + c_hi, j2 + 1)

    def atan(k):
        j, power, lo, hi = 0, k, 0, 0
        while True:
            den = (2 * j + 1) * power
            if den > d:
                return lo - 1, hi + 1
            term = (-1)**j * d
            lo += term // den
            hi += ceil_div(term, den)
            j += 1
            power *= k * k

    u, v = atan(5), atan(239)
    pi = (16 * u[0] - 4 * v[1], 16 * u[1] - 4 * v[0])
    return d, (g_lo, g_hi), multiply(pi, pi, d)


def enclosure(z, b):
    n = len(z) - 1
    d, g, pi_sq = constants(6 * n * n + 256)
    c = [u * b.numerator for u in pi_sq]
    target = (g[0] + min(c) // b.denominator,
              g[1] + ceil_div(max(c), b.denominator))
    lo, hi = 0, 0
    for a in reversed(z):
        lo, hi = multiply((lo, hi), target, d)
        lo += a * d
        hi += a * d
    return Q(lo, d), Q(hi, d)


def check(q, h, n, gap, records):
    q = Q(q)
    indices = [i + (2 if gap and i >= n // 2 else 0) for i in range(n)]
    a, b, r = affine(q, h)
    matrix = pencil(q, h, indices)
    p = coefficients(matrix)
    raw, c = primitive(p)
    assert c.denominator == 1 and raw[-1] == c
    transformed = [sum(p[j] * comb(j, k) * a**k * r**(j - k)
                       for j in range(k, n + 1)) for k in range(n + 1)]
    z, factor = primitive(transformed)
    assert factor * a**n == z[n]
    assert evaluate(z, -2) == factor * det_at(matrix, r - 2 * a)
    lo, hi = enclosure(z, b)
    assert min(lo / factor, hi / factor) > 0
    assert (hi - lo) * 2**80 < abs(lo)

    def scaled_log(x):
        return (log(abs(x.numerator)) - log(x.denominator)) / n**2

    norm = sum(map(abs, z))
    height = max(map(abs, z))
    if records:
        print(json.dumps(dict(q=str(q), h=h, indices=indices, slope=str(b),
                              degree=n, asc=z, height=height, length=norm,
                              interval=[str(lo), str(hi)], c=str(c),
                              C=str(abs(factor))), separators=(",", ":")))
    else:
        rates = (-scaled_log(lo / factor), scaled_log(c), scaled_log(factor),
                 scaled_log(height), scaled_log(norm), scaled_log(lo))
        print(q, h, n, gap, b, *(f"{x:.6f}" for x in rates))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--records", action="store_true")
    args = parser.parse_args()
    if not args.records:
        print("A5 determinants")
        print("theta e size1 size2 size3")
        check_blocks()
        print("Complete primitive polynomials, natural logs divided by n^2")
        print("q h n gap b -log(P) log(c) log(C) log(H) log(length) log(abs(Q))")
    for q, h in [(-1, 0), (0, 0), (0, 1), (Q(1, 2), 0), (Q(-1, 2), 1), (2, 1)]:
        for n in (8, 16, 24):
            check(q, h, n, 0, args.records)
    for q in (-1, 0, Q(1, 2)):
        check(q, 3, 11, 1, args.records)


if __name__ == "__main__":
    main()

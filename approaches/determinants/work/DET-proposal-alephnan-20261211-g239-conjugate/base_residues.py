"""Finite field calculations for the G239 base matrix, indexed at N = 4."""

from itertools import accumulate
from math import comb
from pathlib import Path
import sys

# Reuse the archived Chebyshev row and field elimination routines.
BASE = Path(__file__).resolve().parents[1] / "DET-proposal-alephnan-20261122-prime-factors"
sys.path.insert(0, str(BASE))
from base_matrices import chebyshev_rows, determinant_mod, row_form


def base_matrices(prime):
    """Reconstruct B and its slope from the rational moments in the prime field."""
    n, b, q, g, h = 232, 35, 12, 21, 15
    shift = n + b + q + g - 1
    height = shift + h + 1
    assert prime > height
    inv = [0] + [pow(j, -1, prime) for j in range(1, height + 1)]
    moment, minus, plus = ([0] * height for _ in range(3))
    moment[0] = minus[1] = 2
    for i in range(2, height):
        moment[i] = i * inv[i + 1] * moment[i - 2] % prime
        minus[i] = ((i - 1) * minus[i - 2] + moment[i - 2] + moment[i - 1]) * inv[i] % prime
        plus[i] = ((i - 2) * plus[i - 2] + 2 * inv[i - 1]) * inv[i - 1] % prime
    first = [plus]
    for i in range(1, height):
        prev = first[-1]
        first.append([minus[i]] + [(prev[j - 1] - moment[i - 1] * inv[j]) % prime
                                   for j in range(1, height)])
    harmonic = list(accumulate(inv, lambda x, y: (x + y) % prime))
    square = list(accumulate((v * v % prime for v in inv), lambda x, y: (x + y) % prime))
    second = []
    for i in range(height):
        row = []
        for j in range(height):
            if i == j:
                value = -square[i]
            else:
                value = (harmonic[i] - harmonic[j]) * inv[abs(i - j)] * (1 if i > j else -1)
            row.append(value % prime)
        second.append(row)

    weights = [(-1)**v * comb(q, v) for v in range(q + 1)]
    def filter_columns(array):
        return [[sum(w * x for w, x in zip(weights, row[j:j + q + 1])) % prime
                 for j in range(b, b + n)] for row in array]
    central = [4*comb(i, i//2)*pow(2, -i, prime) % prime if i % 2 == 0 else 0
               for i in range(height)]
    slope = filter_columns([[central[i-j] if i >= j else 0 for j in range(height)]
                            for i in range(height)])
    first, second = filter_columns(first), filter_columns(second)
    cheb_t, cheb_u = chebyshev_rows(n - g, 1), chebyshev_rows(n - g - 1, 2)
    rows, slopes = [], []
    for r in range(n + 1):
        k = abs(r - g)
        upper = row_form(cheb_t[k], shift, h)
        terms = [(v % prime, first[i]) for i, v in upper]
        weights_t, moments_t = zip(*[(v % prime, slope[i]) for i, v in upper])
        slopes.append([sum(a * v for a, v in zip(weights_t, col)) % prime
                       for col in zip(*moments_t)])
        if k:
            companion = (3 if r < g else -3) * inv[2]
            terms.extend(((companion * v) % prime, second[i])
                         for i, v in row_form(cheb_u[k - 1], shift, h))
        coeff, values = zip(*terms)
        rows.append([sum(a * v for a, v in zip(coeff, col)) % prime for col in zip(*values)])
    return rows, slopes


def seed_edges(prime):
    raw, slopes = base_matrices(prime)
    constant, leading = [], []
    for sign in (0, 1, -1):
        def shifted(rows):
            return [[(a + sign*b) % prime for a, b in zip(row, nxt)]
                    for row, nxt in zip(rows, rows[1:])]
        base, linear = shifted(raw), shifted(slopes)
        constant.append(determinant_mod(base, prime))
        top = linear.copy()
        for r in range(21):
            partner = 42 - r if sign == 0 else 41 - r
            factor = -1 if sign == -1 else 1
            assert all((a - factor*b) % prime == 0 for a, b in zip(linear[r], linear[partner]))
            top[r] = [(a - factor*b) % prime for a, b in zip(base[r], base[partner])]
        leading.append(determinant_mod(top, prime))
    return constant, leading


def mixed_minor_leading(prime):
    """Check the absolute scalar and the offsets in (4) at stride size N=4."""
    n, b, q, g, h = 232, 35, 12, 21, 15
    degree, ell = n - g, n + b + q
    offset = 2*g + h + q
    last = offset + degree - 1
    central = [comb(i, i//2)*pow(2, -i, prime) % prime if i % 2 == 0 else 0
               for i in range(last + 1)]
    coefficients = [sum((-1)**j * comb(h+q, j) * central[k-j]
                        for j in range(min(h+q, k) + 1)) % prime
                    for k in range(last + 1)]
    matrix = [[coefficients[offset+i-j] if offset+i >= j else 0 for j in range(n)]
              for i in range(degree)]
    inv = [0] + [pow(j, -1, prime) for j in range(1, ell + g + h)]
    harmonic = list(accumulate(inv, lambda a, v: (a + v) % prime))
    weights = [((-1)**(u+v)*comb(h, u)*comb(q, v), u, v)
               for u in range(h+1) for v in range(q+1)]
    for i in range(g):
        row = []
        for j in range(n):
            value = 0
            for weight, u, v in weights:
                first, second = ell+i+u, b+j+v
                value += weight*(harmonic[first]-harmonic[second])*inv[first-second]
            row.append(value % prime)
        matrix.append(row)
    sign = (-1)**(g*degree + comb(degree, 2) + h*degree)
    power = 2*degree + comb(degree-1, 2) + comb(g, 2)
    return sign*pow(3, g, prime)*pow(2, power, prime)*determinant_mod(matrix, prime) % prime


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def multiply(a, b, prime):
    product = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            product[i + j] += ai * bj
    return trim([v % prime for v in product])


def gcd_poly(a, b, prime):
    a, b = a[:], b[:]
    while b:
        lead_inv = pow(b[-1], -1, prime)
        while len(a) >= len(b):
            scale = a[-1] * lead_inv % prime
            gap = len(a) - len(b)
            for j, v in enumerate(b):
                a[gap + j] = (a[gap + j] - scale * v) % prime
            trim(a)
        a, b = b, a
    return [v * pow(a[-1], -1, prime) % prime for v in a]

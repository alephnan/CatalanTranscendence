"""A rational two-center example, its geometric pencil and its actual endpoint."""

from fractions import Fraction as Q
from functools import reduce
from math import comb, gcd, lcm
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure, polynomial_interval


def add(left, right):
    return [x + y for x, y in zip(left, right)]


def scale(poly, factor):
    return [factor * x for x in poly]


def mul(left, right):
    length = len(left)
    return [sum(left[i] * right[j - i] for i in range(j + 1)) for j in range(length)]


def deriv(poly):
    return [i * x for i, x in enumerate(poly) if i] + [Q(0)]


def const(term, length):
    return [Q(term)] + [Q(0)] * (length - 1)


def shift(poly, center, length):
    return [sum(poly[i] * comb(i, j) * center ** (i - j)
                for i in range(j, len(poly))) for j in range(length)]


def divide_series(numerator, denominator):
    out = []
    for j, value in enumerate(numerator):
        tail = sum(denominator[j - i] * out[i] for i in range(j))
        out.append((value - tail) / denominator[0])
    return out


def source_series(weight, length):
    # Expand the original defining series after z = u/(2-u).
    return [Q(1)] + [sum(Q((-1) ** i * comb(j - 1, i - 1), 2**j * (2*i + 1)**weight)
                          for i in range(1, j + 1)) for j in range(1, length)]


def inverse_initial_jet(order):
    # C=aX+bZ+c is the formal horizontal first integral with C(0)=X.
    a, b, c = [Q(1)], [Q(0)], [Q(0)]
    for i in range(order):
        c.append(-sum((-1) ** (i-j) * b[j] for j in range(i+1)) / (2 * (i+1)))
        b.append(sum(b[j] - a[j] for j in range(i % 2, i+1, 2)) / (i+1))
        a.append(sum(a[j] for j in range(i % 2, i+1, 2)) / (i+1))
    return a, b, c


A = source_series(2, 5)
C = inverse_initial_jet(6)


def trajectories(center, x, z, length):
    """Ordinary Taylor coefficients from the horizontal equations at a regular center."""
    b = shift([Q(1), Q(0), Q(-1)], center, length)
    a = shift([Q(64), Q(-1), Q(-1)], center, length)
    gamma = shift([Q(1, 2), Q(-1, 2)], center, length)
    xrows, zrows = [Q(x)], [Q(z)]
    for i in range(length - 1):
        # b(t) X'(t) = Z-X and b(t) Z'(t) = (1-y)/2-Z.
        for vals, rhs in ((xrows, zrows[i] - xrows[i]), (zrows, gamma[i] - zrows[i])):
            tail = sum(b[j] * (i+1-j) * vals[i+1-j] for j in range(1, i+1))
            vals.append((rhs-tail) / ((i+1) * b[0]))
    kprime = divide_series(shift([Q(-1), Q(-2)], center, length), a)
    k = [Q(0)] + [kprime[i] / (i+1) for i in range(length-1)]
    return xrows, zrows, k


def pencil_rows(center, x, z, k):
    length = len(x)
    r0 = add(x, scale(shift(A, 1+center, length), -1))
    a, b, c = (shift(coeffs, center, length) for coeffs in C)
    coordinate = add(add(mul(a, x), mul(b, z)), c)
    r1 = add(mul(coordinate, coordinate), const(-2, length))
    product = mul(mul(r0, r0), mul(r1, r1))
    clock = scale(mul(shift([Q(1), Q(0), Q(-1)], center, length),
                      shift([Q(64), Q(-1), Q(-1)], center, length)), 2)
    q = mul(clock, deriv(mul(clock, deriv(product))))
    return product, q, add(product, mul(k, q))


def trimmed(poly):
    result = list(poly)
    while result and not result[-1]:
        result.pop()
    return result


def remainder(left, right):
    left = trimmed(left)
    right = trimmed(right)
    while len(left) >= len(right):
        coeff, offset = left[-1] / right[-1], len(left) - len(right)
        for i, term in enumerate(right):
            left[i + offset] -= term * coeff
        left = trimmed(left)
    return left


def poly_gcd(left, right):
    left, right = trimmed(left), trimmed(right)
    while right:
        left, right = right, remainder(left, right)
    return scale(left, 1 / left[-1])


def interpolate(values):
    # Newton forward basis on 0,...,degree.
    size = len(values)
    poly, basis = const(0, size), const(1, size)
    diff = list(values)
    for i in range(size):
        poly = add(poly, scale(basis, diff[0]))
        diff = [v-u for u, v in zip(diff, diff[1:])]
        linear = const(-i, size)
        linear[1] = 1
        basis = scale(mul(basis, linear), Q(1, i+1))
    return trimmed(poly)


def primitive(poly):
    mult = lcm(*(x.denominator for x in poly))
    ints = [int(x * mult) for x in poly]
    content = reduce(gcd, ints)
    divisor = content if ints[-1] > 0 else -content
    return [v // divisor for v in ints]


def order(poly):
    return next(i for i, value in enumerate(poly) if value)


def main():
    length = 18
    x, z = source_series(2, length), source_series(1, length)
    a = shift([Q(64), Q(-1), Q(-1)], -1, length)
    kprime = divide_series(shift([Q(-1), Q(-2)], -1, length), a)
    k = [Q(0)] + [kprime[i] / (i+1) for i in range(length-1)]
    p_source, q_source, e_source = pencil_rows(-1, x, z, k)
    assert [order(rows) for rows in (p_source, q_source, e_source)] == [10, 10, 10]
    print('Source Taylor orders of P, D^2 P, E at u=0: 10, 10, 10')

    generic = [pencil_rows(Q(1, 2), *trajectories(Q(1, 2), x0, 0, 4)) for x0 in range(7)]
    p_special = interpolate([r[0][0] for r in generic])
    q_special = interpolate([r[1][0] for r in generic])
    assert len(p_special) == 7 and poly_gcd(p_special, q_special) == [1]
    print('Generic-fiber control at y=1/2, Z=0: degree_X(P)=6, gcd_X(P,D^2P)=1')

    endpoint_data = {}
    for z0 in range(7):
        # At every row the degree in each of the two initial coordinates is <=6.
        endpoint_data[z0] = [pencil_rows(0, *trajectories(0, x0, z0, length)) for x0 in range(7)]
    p_end = interpolate([r[0][0] for r in endpoint_data[0]])
    q_end = interpolate([r[1][0] for r in endpoint_data[0]])
    endpoint_gcd = poly_gcd(p_end, q_end)
    assert endpoint_gcd == [4, 0, -4, 0, 1]
    print('Endpoint control at y=Z=0: gcd_X(P,D^2P)=(X^2-2)^2')

    minimal = [Q(-2), Q(0), Q(1)]
    for z0, grid in endpoint_data.items():
        for row in range(13):
            value = interpolate([r[2][row] for r in grid])
            assert not remainder(value, minimal)
    next_row = interpolate([r[2][13] for r in endpoint_data[0]])
    assert remainder(next_row, minimal)
    print('Swept order of E at X^2=2, arbitrary initial Z, K=0: exactly 13')
    print('Terminal zero rows checked on 7 x 7 integer interpolation grid: 13')

    endpoint = primitive(p_end)
    low, high = polynomial_interval(endpoint, enclosure(160))
    scale10 = 10**8
    lower = low.numerator * scale10 // low.denominator
    upper = -((-high.numerator * scale10) // high.denominator)
    assert 0 < Q(lower, scale10) < low <= high < Q(upper, scale10)
    print('Primitive actual endpoint at K=0, positive leading sign, ascending:', endpoint)
    print(f'degree={len(endpoint)-1} height={max(map(abs, endpoint))} l1={sum(map(abs, endpoint))}')
    print(f'Exact exterior interval at real G: ({lower}/{scale10}, {upper}/{scale10})')


if __name__ == '__main__':
    main()

"""Integral row reduction and a three-coordinate coefficient-box certificate."""

from fractions import Fraction
from math import gcd, isqrt


def bezout(a, b):
    x, next_x, y, next_y = 1, 0, 0, 1
    while b:
        q, remainder = divmod(a, b)
        a, b = b, remainder
        x, next_x = next_x, x-q*next_x
        y, next_y = next_y, y-q*next_y
    if a < 0:
        return -a, -x, -y
    return a, x, y


def difference(row, pivot, multiple):
    return [x-multiple*y for x, y in zip(row, pivot)]


def triangular(rows):
    basis = [list(row) for row in rows]
    pivot = 0
    for col in range(3):
        first = next((i for i in range(pivot, len(basis)) if basis[i][col]), None)
        if first is None:
            continue
        basis[pivot], basis[first] = basis[first], basis[pivot]
        for i in range(pivot+1, len(basis)):
            a, b = basis[pivot], basis[i]
            if not b[col]:
                continue
            g, x, y = bezout(a[col], b[col])
            s, t = b[col]//g, a[col]//g
            basis[pivot] = [x*c+y*d for c, d in zip(a, b)]
            basis[i] = [t*d-s*c for c, d in zip(a, b)]
        if basis[pivot][col] < 0:
            basis[pivot] = [-v for v in basis[pivot]]
        for i in range(pivot):
            basis[i] = difference(basis[i], basis[pivot], basis[i][col]//basis[pivot][col])
        pivot += 1
    return [row for row in basis if any(row)]


def dot(left, right):
    return sum(x*y for x, y in zip(left, right))


def det3(rows):
    a, b, c = rows
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def nearest(n, d):
    return (2*n+d)//(2*d)


def reduce_basis(rows):
    basis = [list(row) for row in rows]
    k = 1
    steps = 0
    while k < 3:
        steps += 1
        if k == 2:
            a, b, c = basis
            aa, ab = dot(a, a), dot(a, b)
            q = nearest(dot(b, c)*aa-dot(a, c)*ab, dot(b, b)*aa-ab*ab)
            basis[2] = difference(c, b, q)
        a = basis[0]
        basis[k] = difference(basis[k], a, nearest(dot(basis[k], a), dot(a, a)))
        if k == 1:
            ordered = 4*dot(basis[1], basis[1]) >= 3*dot(a, a)
        else:
            a, b, c = basis
            aa = dot(a, a)
            ordered = 4*(dot(c, c)*aa-dot(c, a)**2) >= 3*(dot(b, b)*aa-dot(b, a)**2)
        if ordered:
            k += 1
        else:
            basis[k], basis[k-1] = basis[k-1], basis[k]
            k = max(1, k-1)
    assert abs(det3(rows)) == abs(det3(basis))
    return basis, steps


def coefficient_certificate(data, L):
    basis = []
    for u, v, p in data:
        basis = triangular([*basis, (p, u, v)])
    assert len(basis) == 3
    # The other two rows have first coordinate zero.
    N = L*L
    multiplier = N//gcd(N, basis[0][0])
    basis[0] = [multiplier*x for x in basis[0]]
    assert all(p % N == 0 for p, _, _ in basis)
    u0, v0, p0 = data[-1]
    maxima = (sum(u for u, v, p in data), sum(abs(u0*v-v0*u) for u, v, p in data),
              sum(abs(u0*p-p0*u) for u, v, p in data))
    assert min(maxima) > 0
    bits = [(bound-1).bit_length() for bound in maxima]
    M = max(bits)
    scale = [1 << (M-b) for b in bits]
    transformed = [[u*scale[0], (u0*v-v0*u)*scale[1], (u0*p-p0*u)*scale[2]]
                   for p, u, v in basis]
    short, steps = reduce_basis(transformed)
    a, b, c = short
    first = dot(a, a)
    second = first*dot(b, b)-dot(a, b)**2
    minimum = min(Fraction(first), Fraction(second, first),
                  Fraction(det3(short)**2, second))
    denominator = 3*(1 << (2*M))
    largest = isqrt((minimum.numerator-1)//(minimum.denominator*denominator))
    result = largest.bit_length()-1
    assert 3*(1 << (2*(M+result))) < minimum <= 3*(1 << (2*(M+result+1)))
    return result, steps

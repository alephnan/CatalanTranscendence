"""Expand the finite matched forms and verify both jets over the integers."""
from fractions import Fraction
from math import ceil, comb, floor, gcd, lcm
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure


def product(left, right, limit=None):
    size = len(left) + len(right) - 1
    out = [0] * (size if limit is None else min(size, limit))
    for i, x in enumerate(left[:len(out)]):
        if x:
            for j, y in enumerate(right[:len(out) - i]):
                out[i + j] += x * y
    return out


def trim(coefficients):
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def expand(factors, spec):
    a, e, indices, b, w, counts, scalar = spec
    rows = [[comb(a, i)] for i in range(a + 1)]
    for index in indices:
        A, B = factors[index]
        width = len(rows[0]) + max(len(A), len(B)) - 1
        result = [[0] * width for _ in range(len(rows) + 1)]
        for i, row in enumerate(rows):
            for j, factor in enumerate((A, B)):
                for k, value in enumerate(product(row, factor)):
                    result[i + j][k] += value
        rows = result
    for _ in range(e):
        rows = [product(row, [-1, 1]) for row in rows]

    y_coefficients = product([comb(b, i) for i in range(b + 1)],
                             [(-1)**i * comb(w, i) for i in range(w + 1)])
    x_coefficients = [scalar]
    for j, count in enumerate(counts):
        multiplier = [0] * ((count << j) + 1)
        for i in range(count + 1):
            multiplier[i << j] = (-1)**i * comb(count, i)
        x_coefficients = product(x_coefficients, multiplier)
    width = max(len(x_coefficients), len(rows[0]))
    out = [[0] * width for _ in range(max(len(y_coefficients), len(rows)))]
    for i, row in enumerate(rows):
        out[i][:len(row)] = row
    for i, value in enumerate(y_coefficients):
        for j, coefficient in enumerate(x_coefficients):
            out[i][j] += value * coefficient
    while out and not any(out[-1]):
        out.pop()
    return out


def jet_orders(rows, degree, size):
    # f_j = [u^j] F(u/(2-u)). Store all powers of f with denominator L^degree.
    f = [Fraction(1)]
    for j in range(1, size):
        numerator = sum(Fraction((-1)**i * comb(j - 1, i - 1), (2*i + 1)**2)
                        for i in range(1, j + 1))
        f.append(numerator / 2**j)
    den = lcm(*(x.denominator for x in f))
    scaled = [int(x * den) for x in f]
    powers = []
    current = [1] + [0] * (size - 1)
    for j in range(degree + 1):
        factor = den**(degree - j)
        powers.append([c * factor for c in current])
        current = product(current, scaled, size)
    orders = []
    for differentiation in (0, 1):
        jet = [0] * size
        for row in reversed(rows):
            # Horner in y=u-1, then add the current row at X=f(u).
            jet = [-jet[0]] + [jet[i-1] - jet[i] for i in range(1, size)]
            for j, coefficient in enumerate(row):
                if coefficient == 0 or j < differentiation:
                    continue
                scalar = coefficient * (j if differentiation else 1)
                for r, c in enumerate(powers[j - differentiation]):
                    jet[r] += scalar * c
        orders.append(next(i for i, c in enumerate(jet) if c))
    return orders


def squarefree_mod(poly, prime):
    if prime < 2 or any(prime % i == 0 for i in range(2, prime)):
        return False
    if poly[-1] % prime == 0:
        return False
    a = [c % prime for c in poly]
    b = trim([i * a[i] % prime for i in range(1, len(a))])
    while b:
        while len(a) >= len(b):
            shift = len(a) - len(b)
            scale = a[-1] * pow(b[-1], -1, prime) % prime
            for i, c in enumerate(b):
                a[shift+i] = (a[shift+i] - scale*c) % prime
            trim(a)
        a, b = b, a
    return len(a) == 1


def exponential_floor(x):
    # Bound the remaining positive exponential series by a geometric series.
    partial = term = Fraction(1)
    for i in range(1, 150):
        term *= x / i
        partial += term
        if i + 2 > x:
            upper = partial + term * x / (i + 1) / (1 - x / (i + 2))
            if int(partial) == int(upper):
                return int(partial)
    raise ValueError("exponential floor is unresolved")


def grid_interval(coefficients, bounds, scale):
    # Integer interval Horner, rounding outward onto grid 1/scale at each step.
    low = high = coefficients[-1] * scale
    for c in reversed(coefficients[:-1]):
        products = [a*b for a in (low, high) for b in bounds]
        low = c * scale + min(products) // scale
        high = c * scale - (-max(products) // scale)
    output_scale = 10**30
    return [low * output_scale // scale, -((-high * output_scale) // scale)]


def measure(factors, witness, bounds, scale):
    n = witness['n']
    rows = expand(factors, witness['spec'])
    x_degree = max(len(trim(row[:])) - 1 for row in rows)
    y_degree = len(rows) - 1
    height = max(max(map(abs, row)) for row in rows)
    orders = jet_orders(rows, x_degree, 2*n+8)
    endpoint = trim(rows[0][:])
    content = gcd(*endpoint)
    orientation = 1 if endpoint[-1] > 0 else -1
    primitive = [orientation * c // content for c in endpoint]
    derivative = [i * primitive[i] for i in range(1, len(primitive))]
    assert len(primitive) > 1 and squarefree_mod(primitive, witness['prime'])
    fits = []
    for s, order, h in [(65, 19*n//12, Fraction(7,10)), (76, 3*n//2, Fraction(627,1000))]:
        if y_degree <= n and x_degree <= s and min(orders) >= order and height <= exponential_floor(n*h):
            fits.append(s)
    intervals = [grid_interval(coefficients, bounds, scale) for coefficients in (primitive, derivative)]
    assert all(low * high > 0 for low, high in intervals)
    return dict(fits=fits, bidegree=[y_degree, x_degree], height=height, orders=orders,
                endpoint_content=content, endpoint_sign=orientation, primitive_W=primitive,
                endpoint_height=max(map(abs, primitive)), endpoint_length=sum(map(abs, primitive)),
                endpoint_intervals=intervals)


def main():
    certificate = json.loads((HERE / 'matched_examples.json').read_text())
    scale = 2**256
    left, right = enclosure(270)
    bounds = (floor(left * scale), ceil(right * scale))
    verified = {65: set(), 76: set()}
    for witness in certificate['witnesses']:
        result = measure(certificate['factors'], witness, bounds, scale)
        assert result == witness['expected'] and result['fits'], witness['n']
        for s in result['fits']:
            verified[s].add(witness['n'])
        print(witness['n'], result['fits'], result['bidegree'], result['height'],
              result['orders'], witness['prime'])
    assert {s: sorted(ns) for s, ns in verified.items()} == {
        int(s): ns for s, ns in certificate['indices'].items()}
    assert not squarefree_mod([1, -2, 1], 5)
    assert not squarefree_mod([1, 0, 5], 5)
    assert squarefree_mod([-1, 0, 1], 5)
    assert jet_orders([[0, 0, 1], [0]], 2, 6) == [0, 0]
    # (X-1)^2 has a double zero along f and a single one after differentiation.
    assert jet_orders([[1, -2, 1]], 2, 6) == [2, 1]
    print("Certified indices by degree limit:", {s: sorted(ns) for s, ns in verified.items()})


if __name__ == '__main__':
    main()

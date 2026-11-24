"""Check the first surviving coefficient after the fifth power and X-section."""

import json
from fractions import Fraction
from itertools import zip_longest
from math import comb
from pathlib import Path

from replay import catalan_coeff
from replay_witness_62 import expand_certificate
from replay_witnesses_12 import multiply_forms

HERE = Path(__file__).resolve().parent


def fold(coefficients):
    return [sum(coefficients[i::5]) for i in range(5)]


def multiply(left, right):
    return [sum(left[j] * right[(i-j) % 5] for j in range(5)) for i in range(5)]


def fifth_constant(vector):
    square = multiply(vector, vector)
    return multiply(multiply(square, square), vector)[0]


def check_all_indices_formula():
    def middle(b):
        return b**5 + 20*b**3 + 30*b

    for b in (-3, 2, 252):
        coefficients = [1]
        for _ in range(5):
            out = [0] * (len(coefficients) + 2)
            for i, c in enumerate(coefficients):
                out[i] += c
                out[i+1] -= b*c
                out[i+2] += c
            coefficients = out
        assert coefficients[::5] == [1, -middle(b), 1]

    b = 2
    for j in range(1, 6):
        m = 5**j
        b = middle(b) % 625
        assert b == comb(2*m, m) % 625 == 252
        assert m < 19*((5*m-1)//2)//12


def at_origin(rows):
    folded = [fold(row) for row in rows]
    return [sum((-1)**i * row[j] for i, row in enumerate(folded)) for j in range(5)]


def fiber_multiplicity(rows):
    width = len(rows[0])
    fiber = [sum((-1)**i * row[a] for i, row in enumerate(rows)) for a in range(width)]
    for h in range(width):
        if sum(comb(a, h)*fiber[a] for a in range(h, width)) % 5:
            return h
    return None


def second_index():
    data = json.loads((HERE / "witnesses-12.json").read_text())
    cubic = data["cubic"]
    first = multiply(at_origin(cubic["A"]), at_origin(cubic["B"]))
    pair = data["binomial"]

    def weighted_square(factor, weight):
        v = at_origin(pair[factor])
        return multiply(fold(pair[weight]), multiply(v, v))

    second = [a+b for a, b in zip(weighted_square("U", "J"), weighted_square("V", "I"))]
    return fifth_constant(first), fifth_constant(second)


def third_index(p):
    # In Q[[u]][X]/(X^5-f), X^a = X^(a mod 5) f^(a div 5).
    order = 8
    f = [catalan_coeff(i) for i in range(order+1)]
    powers = [[Fraction(1)] + [Fraction(0)]*order]
    for _ in range(13):
        powers.append([sum(f[j]*powers[-1][k-j] for j in range(k+1))
                       for k in range(order+1)])
    leading = []
    for r in range(5):
        section = [Fraction(0)]*(order+1)
        for a in range(r, 66, 5):
            shifted = [sum(row[a]*comb(i,j)*(-1)**(i-j)
                           for i,row in enumerate(p) if i >= j) for j in range(order+1)]
            for k in range(order+1):
                section[k] += sum(shifted[j]*powers[a//5][k-j] for j in range(k+1))
        assert not any(section[:order]) and section[order].denominator == 1
        leading.append(int(section[order]))
    residues = [x % 101 for x in leading]
    assert residues == [67, 65, 90, 17, 64]
    assert fifth_constant(residues) % 101 == 90
    return 5*order


def product_mod(left, right, prime, length=None):
    size = len(left) + len(right) - 1 if length is None else length
    out = [0]*size
    for i, a in enumerate(left[:size]):
        for j, b in enumerate(right[:size-i]):
            out[i+j] += a*b
    return [x % prime for x in out]


def determinant_mod(rows, prime):
    rows = [row[:] for row in rows]
    value = 1
    for i in range(len(rows)):
        j = next((j for j in range(i, len(rows)) if rows[j][i]), None)
        if j is None:
            return 0
        if i != j:
            rows[i], rows[j] = rows[j], rows[i]
            value = -value
        pivot = rows[i][i]
        value = value*pivot % prime
        for j in range(i+1, len(rows)):
            ratio = rows[j][i]*pow(pivot, -1, prime) % prime
            rows[j] = [(a-ratio*b) % prime for a,b in zip(rows[j], rows[i])]
    return value % prime


def check_recombination(p, limit, first_row, count):
    prime, length = 1009, first_row+count
    def fifth_poly(v):
        w = product_mod(v, v, prime)
        return product_mod(product_mod(w, w, prime), v, prime)

    # Specializing y to 37 gives lower degree bounds in X, while the
    # top y-row certifies the y degree in each of the five sections.
    top_y = fifth_poly(p[-1])
    assert all(any(top_y[r::5]) for r in range(5))
    actual = max(j for row in p for j,x in enumerate(row) if x)
    at_37 = [sum(row[j]*pow(37,i,prime) for i,row in enumerate(p)) % prime
             for j in range(len(p[0]))]
    top_x = fifth_poly(at_37)
    degrees = [max(j//5 for j in range(r, len(top_x), 5) if top_x[j]) for r in range(5)]
    assert degrees == [(5*actual-r)//5 for r in range(5)]

    f = [catalan_coeff(i) for i in range(length)]
    f = [x.numerator*pow(x.denominator, -1, prime) % prime for x in f]
    def conv(a,b):
        return product_mod(a, b, prime, length)

    powers = [[1]+[0]*(length-1)]
    for _ in range(max(actual//5, limit-min(degrees))):
        powers.append(conv(powers[-1], f))
    value = [[0]*length for _ in range(5)]
    for a in range(actual+1):
        shifted = [sum(row[a]*comb(i, j)*(-1)**(i-j)
                       for i,row in enumerate(p) if i >= j) % prime for j in range(length)]
        term = conv(shifted, powers[a//5])
        value[a%5] = [(x+y) % prime for x,y in zip(value[a%5], term)]

    def ring_product(a,b):
        terms = [[0]*length for _ in range(9)]
        for i, left in enumerate(a):
            for j, right in enumerate(b):
                v = conv(left, right)
                terms[i+j] = [(x+y) % prime for x,y in zip(terms[i+j], v)]
        for i in range(4):
            carry = conv(terms[i+5], f)
            terms[i] = [(x+y) % prime for x,y in zip(terms[i], carry)]
        return terms[:5]

    square = ring_product(value, value)
    sections = ring_product(ring_product(square, square), value)
    columns = []
    for section, degree in zip(sections, degrees):
        for a in range(limit-degree+1):
            v = conv(section, powers[a])
            for b in range(3):
                columns.append([0]*b+v[:length-b])
    assert len(columns) == count
    rows = [list(row) for row in zip(*columns)][first_row:]
    det = determinant_mod(rows, prime)
    assert det
    return det


def main():
    # Reconstruct the signed y rows tabulated in finite.md.
    rows = [
        ([5, 15, 20], [0, 10, 30], [], []),
        ([0, 1, 2, 5, 6, 7, 8, 9, 10], [12], [11], []),
        ([2, 3, 4, 5], [7, 10, 11, 12], [29], [31]),
    ]
    polynomial = [0]*32
    for i, groups in enumerate(rows):
        for c, exponents in zip((2, 1, -1, -2), groups):
            for a in exponents:
                polynomial[a] += (-1)**i*c
    assert fold(polynomial) == [6, -4, -1, 0, -1]
    assert fifth_constant(fold(polynomial)) == 28750
    h4_fiber = [0]*38
    h4_fiber[1], h4_fiber[19], h4_fiber[37] = 1, -2, 1
    assert [fiber_multiplicity([row]) for row in (polynomial, h4_fiber)] == [2, 2]
    assert 2-comb(10,5) == -250
    check_all_indices_formula()
    assert second_index() == (61295346679687500, -310178574243164062500)
    data = json.loads((HERE / "witness-62.json").read_text())
    p62 = expand_certificate(data)
    assert third_index(p62) == 40
    data = json.loads((HERE / "witnesses-12.json").read_text())
    pair = data["cubic"]
    p31 = multiply_forms(pair["A"], pair["B"])
    pair = data["binomial"]
    left = multiply_forms([pair["J"]], multiply_forms(pair["U"], pair["U"]))
    right = multiply_forms([pair["I"]], multiply_forms(pair["V"], pair["V"]))
    p65 = [[a+b for a,b in zip_longest(x, y, fillvalue=0)] for x,y in zip(left,right)]
    assert [fiber_multiplicity(rows) for rows in (p31, p65, p62)] == [10, 12, None]
    minors = [check_recombination(p31,31,0,42),
              check_recombination(p65,65,0,42),
              check_recombination(p62,65,40,27)]
    assert minors == [710, 862, 214]
    print("Three full-rank section determinants modulo 1009:", *minors)
    print("Fifth-power X-section contacts at the two n=2 and n=12 seeds: 0, 0, 0, 0.")
    print("At the n=62 binomial seed: order 40, leading coefficient 90 modulo 101.")
    print("Direct and iterated height-4 seed transfers: values congruent to -250 modulo 625 at j=1..5.")
    print("Multiplicities at X=1 in the y=-1 fibers modulo 5: 2, 2, 10, 12, zero polynomial.")


if __name__ == "__main__":
    main()

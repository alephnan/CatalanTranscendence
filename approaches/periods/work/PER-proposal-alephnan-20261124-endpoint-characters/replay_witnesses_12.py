"""Exact centered-height and Taylor checks for the second selected index for the two quadratic targets."""
from fractions import Fraction as Q
from functools import reduce
from math import gcd
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def multiply_series(left, right):
    length = len(left)
    return [sum(left[j] * right[k - j] for j in range(k + 1)) for k in range(length)]


def branch(length):
    # Compose the defining series for F with z = u/(2-u).
    z = [Q(0)] + [Q(1, 2**k) for k in range(1, length)]
    power = [Q(1)] + [Q(0)] * (length - 1)
    coefficients = [Q(0)] * length
    for j in range(length):
        factor = Q((-1)**j, (2 * j + 1)**2)
        coefficients = [a + factor * b for a, b in zip(coefficients, power)]
        power = multiply_series(power, z)
    return coefficients


def evaluate(matrix, f):
    # Horner evaluation in X=f and then in y=u-1.
    result = [Q(0)] * len(f)
    for row in reversed(matrix):
        polynomial = [Q(0)] * len(f)
        for coefficient in reversed(row):
            polynomial = multiply_series(polynomial, f)
            polynomial[0] += coefficient
        result = [x + previous - current for x, previous, current in
                  zip(polynomial, [0] + result[:-1], result)]
    return result


def multiply_forms(left, right):
    rows = len(left) + len(right) - 1
    cols = len(left[0]) + len(right[0]) - 1
    product = [[0] * cols for _ in range(rows)]
    for i, row in enumerate(left):
        for a, first in enumerate(row):
            for j, other in enumerate(right):
                for b, second in enumerate(other):
                    product[i + j][a + b] += first * second
    return product


def check_cubic(factors, f):
    first, second = factors["A"], factors["B"]
    product = multiply_forms(first, second)
    values = [evaluate(matrix, f) for matrix in (first, second, product)]
    if multiply_series(values[0], values[1]) != values[2]:
        raise ArithmeticError("Centered product and separate factors disagree.")
    expected = [(6, 15, 16, 10), (6, 15, 20, 10), (12, 30, 649, 20)]
    for matrix, series, target in zip((first, second, product), values, expected):
        order = next(i for i, coefficient in enumerate(series) if coefficient)
        actual = (len(matrix) - 1, len(matrix[0]) - 1,
                  max(abs(x) for row in matrix for x in row), order)
        if actual != target:
            raise ArithmeticError(f"Wrong bidegree, height or contact {actual}.")
    half = [int(a in (0, 5, 15)) for a in range(16)]
    if any([x % 5 for x in matrix[0]] != half for matrix in (first, second)):
        raise ArithmeticError("Wrong endpoint residue in a factor.")
    endpoint = product[0]
    expected_residue = {0: 1, 5: 2, 10: 1, 15: 2, 20: 2, 30: 1}
    if {i: x % 5 for i, x in enumerate(endpoint) if x % 5} != expected_residue:
        raise ArithmeticError("Wrong prescribed residue in the product.")
    if (endpoint[-1], max(map(abs, endpoint)), sum(map(abs, endpoint)),
            reduce(gcd, endpoint, 0)) != (96, 515, 3914, 1):
        raise ArithmeticError("Wrong primitive endpoint data.")
    lower, upper = polynomial_interval(endpoint, enclosure(64))
    if not Q(-3, 10**6) < lower <= upper < Q(-2, 10**6):
        raise ArithmeticError("The signed interval is unresolved.")
    if not 649 < Q(5, 2)**8:
        raise ArithmeticError("True coefficient height exceeds the budget.")
    print("n=12, s=31: factor orders 10 and 10, product order 20; required 19.")
    print("Centered height 649; endpoint degree 30, leading 96, height 515, length 3914, content 1.")
    print("Prescribed cubic-power residue verified; -3/10^6 < W(G) < -2/10^6.")


def check_binomial(data, f):
    u, v = data["U"], data["V"]
    i_poly, j_poly = data["I"], data["J"]
    u_squared = multiply_forms([j_poly], multiply_forms(u, u))
    v_squared = multiply_forms([i_poly], multiply_forms(v, v))
    width = max(len(u_squared[0]), len(v_squared[0]))
    product = [[0] * width for _ in range(13)]
    for term in (u_squared, v_squared):
        for i, row in enumerate(term):
            for j, value in enumerate(row):
                product[i][j] += value
    for form, expected_height in ((u, 11), (v, 12), (product, 3148)):
        expected_order = 20 if form is product else 10
        series = evaluate(form, f)
        order = next(k for k, value in enumerate(series) if value)
        if order != expected_order or max(abs(c) for row in form for c in row) != expected_height:
            raise ArithmeticError("Wrong contact or centered height for the binomial lift.")
    endpoint = product[0]
    if (len(product), width, endpoint[-1], max(map(abs, endpoint)),
            sum(map(abs, endpoint)), reduce(gcd, endpoint, 0)) != (13, 65, 1, 1050, 20209, 1):
        raise ArithmeticError("Wrong binomial endpoint profile.")
    if {i: x % 5 for i, x in enumerate(endpoint) if x % 5} != {0: 3, 64: 1}:
        raise ArithmeticError("Wrong binomial endpoint residue.")
    lower, upper = polynomial_interval(endpoint, enclosure(64))
    if not Q(1, 10**6) < lower <= upper < Q(2, 10**6):
        raise ArithmeticError("Unresolved signed binomial endpoint value.")
    if not 3148**5 < Q(8, 3)**42:
        raise ArithmeticError("The binomial lift exceeds the height budget.")
    print("n=12, s=65: factor orders 10 and 10, final order 20; required 19.")
    print("Centered height 3148; endpoint degree 64, leading 1, height 1050, length 20209, content 1.")
    print("Prescribed binomial residue verified; 1/10^6 < W(G) < 2/10^6.")


if __name__ == "__main__":
    witnesses = json.loads((HERE / "witnesses-12.json").read_text())
    coefficients = branch(21)
    check_cubic(witnesses["cubic"], coefficients)
    check_binomial(witnesses["binomial"], coefficients)

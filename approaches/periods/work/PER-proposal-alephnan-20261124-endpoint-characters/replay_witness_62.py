"""Reconstruct the n=62 raw form and verify its value jet over the integers."""
import json
from fractions import Fraction as Q
from functools import reduce
from math import comb, factorial, gcd, lcm, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def scaled_branch(length):
    # [u^k](u/(2-u))^j = 2^-k binom(k-1,j-1) for k>=j>=1.
    scale = 2**(length - 1) * lcm(*(2 * j + 1 for j in range(length)))**2
    coeffs = [scale]
    for k in range(1, length):
        coeffs.append(sum((-1)**j * comb(k - 1, j - 1)
                          * (scale // (2**k * (2 * j + 1)**2)) for j in range(1, k + 1)))
    return scale, coeffs


def value_jet(form, scale, germ):
    # Horner in X with g=scale*f; the returned jet is multiplied by scale^s.
    length = len(germ)
    degree = len(form[0]) - 1
    result = [0] * length
    power = 1
    for a in range(degree, -1, -1):
        column = [sum(form[i][a] * comb(i, k) * (-1)**(i - k)
                      for i in range(k, len(form))) for k in range(length)]
        result = [sum(result[j] * germ[k-j] for j in range(k + 1)) + power * column[k]
                  for k in range(length)]
        power *= scale
    return result


def pack_univariate(coefficients, bit_count):
    value = 0
    for coefficient in reversed(coefficients):
        value = (value << bit_count) + coefficient
    return value


def pack_bivariate(form, bit_count, stride):
    value = 0
    for row in reversed(form):
        value = (value << (stride * bit_count)) + pack_univariate(row, bit_count)
    return value


def expand_certificate(data, n_bound=62, s_bound=65, minimum_order=98):
    stride = s_bound + 1
    factors = []
    orders = []
    norms = []
    branches = {m: scaled_branch(m) for _, _, m in data["families"]}
    for family, *coefficients in data["factors"]:
        n, s, order = data["families"][family]
        if len(coefficients) != (n + 1) * (s + 1):
            raise ArithmeticError("Wrong factor dimensions.")
        form = [coefficients[i:i+s+1] for i in range(0, len(coefficients), s + 1)]
        if any(value_jet(form, *branches[order])):
            raise ArithmeticError("A factor misses its required contact.")
        factors.append(form)
        orders.append(order)
        norms.append(sum(map(abs, coefficients)))

    total_norm = 0
    for u_power, indices, multiplier in data["terms"]:
        y_degree = u_power + sum(len(factors[i]) - 1 for i in indices)
        x_degree = len(multiplier) - 1 + sum(len(factors[i][0]) - 1 for i in indices)
        if y_degree > n_bound or x_degree >= stride or u_power + sum(orders[i] for i in indices) < minimum_order:
            raise ArithmeticError("Wrong bidegree or insufficient contact in a summand.")
        total_norm += 2**u_power * sum(map(abs, multiplier)) * prod(norms[i] for i in indices)

    # The integer evaluation uses X=base, y=base^66. The proved absolute
    # coefficient bound makes balanced base digits equal to the raw coefficients.
    bits = total_norm.bit_length() + 1
    base = 1 << bits
    packed_factors = [pack_bivariate(form, bits, stride) for form in factors]
    u = 1 + (1 << (bits * stride))
    value = sum(pack_univariate(multiplier, bits) * u**u_power
                * prod(packed_factors[i] for i in indices)
                for u_power, indices, multiplier in data["terms"])
    coefficients = []
    for _ in range((n_bound + 1) * stride):
        coefficient = (value + base // 2) % base - base // 2
        value = (value - coefficient) >> bits
        coefficients.append(coefficient)
    if value:
        raise ArithmeticError("Reconstructed form exceeds its degree bounds.")
    return [coefficients[i:i+stride] for i in range(0, len(coefficients), stride)]


def main():
    data = json.loads((HERE / "witness-62.json").read_text())
    if (len(data["families"]), len(data["factors"]), len(data["terms"])) != (4, 462, 89):
        raise ArithmeticError("Unexpected certificate dimensions.")
    form = expand_certificate(data)
    if not any(form[-1]) or not any(row[-1] for row in form):
        raise ArithmeticError("Unexpected actual bidegree.")
    height = max(abs(c) for row in form for c in row)
    lower_height_budget = sum(Q(217, 5)**j / factorial(j) for j in range(150))
    if height != 3476333298899475585 or height >= lower_height_budget:
        raise ArithmeticError("True centered height misses the claimed bound.")
    # Independent of the factor contact checks, directly substitute the branch
    # into the expanded form, including the first nonzero Taylor coefficient.
    jet = value_jet(form, *scaled_branch(99))
    if any(jet[:98]) or not jet[98]:
        raise ArithmeticError("The expanded form does not have exact order 98.")
    endpoint = form[0]
    if {i: c % 5 for i, c in enumerate(endpoint) if c % 5} != {0: 3, 64: 1}:
        raise ArithmeticError("Wrong prescribed endpoint.")
    profile = (endpoint[65], endpoint[64], max(map(abs, endpoint)),
               sum(map(abs, endpoint)), reduce(gcd, endpoint, 0))
    if profile != (0, -9278304, 4284911152541335, 67546181584822586, 1):
        raise ArithmeticError("Wrong raw endpoint profile.")
    lower, upper = polynomial_interval(endpoint, enclosure(180))
    if not Q(-25, 10**33) < lower <= upper < Q(-24, 10**33):
        raise ArithmeticError("Unresolved signed endpoint.")
    print("n=62, s=65: 462 factors and 89 products checked; expanded bidegree (62,65).")
    print(f"Exact contact 98, true centered height {height}, endpoint residue X^64-2 modulo 5.")
    print("Endpoint degree 64, content 1, -25/10^33 < W(G) < -24/10^33.")


if __name__ == "__main__":
    main()

"""Verify the growing-degree construction and finite cyclotomic certificates."""
import json
from fractions import Fraction as Q
from itertools import chain
from math import comb, factorial, gcd

from replay import log_interval
from replay_witness_62 import (
    HERE, enclosure, expand_certificate, polynomial_interval, scaled_branch, value_jet,
)


def check_widths():
    for n, expected_index in [(2, 7), (12, 18), (62, 67), (312, 317)]:
        r = (19*n//12 + 1)//2
        forward = backward = 0
        for _ in range(r):
            d = forward + 19
            for width, terms in [(forward, [0, d, 2*d, 3*d+18]),
                                 (backward, [0, d, 2*d, 3*d-18])]:
                if any(b-a <= width for a, b in zip(terms, terms[1:])):
                    raise ArithmeticError("The supports overlap.")
            forward += 3*d+18
            backward += 3*d-18
        if (forward, backward) != (25*(4**r-1), 25*(4**r-1)-36*r):
            raise ArithmeticError("Incorrect widths.")
        if not 3**(expected_index-2) <= forward+backward < 3**(expected_index-1):
            raise ArithmeticError("Incorrect profile threshold.")

    # Expand both signs at r=3 as Laurent polynomials with sparse monomials.
    products = []
    for sign in (1, -1):
        terms = {(0, 0): 1}
        width = 0
        for _ in range(3):
            d = width + 19
            exponents = [sign*d, sign*2*d, sign*3*d+18]
            if exponents[0]+exponents[1]-exponents[2] != -18:
                raise ArithmeticError("A factor misses the derivative constraint.")
            expanded = dict(terms)
            for (i, a), coefficient in terms.items():
                for offset, c in zip(exponents, (1, 1, -1)):
                    key = (i+1, a+offset)
                    if key in expanded:
                        raise ArithmeticError("A factor representation repeats.")
                    expanded[key] = coefficient*c
            terms = expanded
            width += 3*d+18
        products.append(terms)
    t = 3**8
    combined = {}
    for shift, terms in [(0, products[0]), (t, products[0]), (2*t, products[1])]:
        for (i, a), c in terms.items():
            key = i, shift+a
            if key in combined or not 0 <= key[1] <= 2*t:
                raise ArithmeticError("Incorrect translated support.")
            combined[key] = c
    if {a: c for (i, a), c in combined.items() if i == 0} != {0: 1, t: 1, 2*t: 1}:
        raise ArithmeticError("Incorrect endpoint for the sample expansion.")
    if max(map(abs, combined.values())) != 1:
        raise ArithmeticError("Incorrect height for the sample expansion.")
    for i in range(4):
        if sum(c for (h, _), c in combined.items() if h == i) != 3*comb(3, i):
            raise ArithmeticError("Incorrect middle-row identity.")

    print("Growing-degree width bounds and height-one sample checked.")


def check_uniform_cutoff():
    twice_d_at_one = 2*sum(Q(1, (2*k+1)**2) for k in range(20)) + Q(1, 39)
    if twice_d_at_one >= Q(247, 100):
        raise ArithmeticError("Incorrect dilogarithm tail bound.")
    if Q(197, 200)**2+Q(3, 5)**2 >= Q(16, 9):
        raise ArithmeticError("Incorrect bound above radius two.")
    for i in range(100):
        a, b = Q(100+i, 100), Q(101+i, 100)
        real = Q(247, 100)/a - sum(1/(b**(2*k+2)*(2*k+1)**2) for k in range(16))
        imag = Q(11, 7)*(b-1)*(1+1/b)/(2*a)
        if real**2+imag**2 >= Q(16, 9):
            raise ArithmeticError("Dilogarithm boundary bound failed.")
    if (3-Q(11, 64))**2 >= 8:
        raise ArithmeticError("Incorrect conformal-radius rounding.")
    lam = Q(19, 12)
    cost_upper = Q(1, 3)+(lam-Q(1, 2))*log_interval(Q(3))[1]
    cost_upper -= lam**2*log_interval(Q(2))[0]/2
    for s, rate, ceiling, floor in [(55, Q(884, 1000), 7*10**23, 159*10**25),
                                    (163, Q(3603, 10000), 6*10**9, 174*10**11)]:
        harmonic = sum(Q(1, i) for i in range(1, s))
        if 2*(2*lam**2*harmonic+cost_upper)/(s-lam) >= rate:
            raise ArithmeticError("Incorrect upper rate.")
        power = 62*rate
        partial = sum(power**i/factorial(i) for i in range(151))
        tail = power**151/factorial(151)/(1-power/152)
        necessary = Q(64, 11)**98/(63*(s+1)*Q(4, 3)**s*4**62)
        if not partial+tail < ceiling or not necessary > floor > 2000*ceiling:
            raise ArithmeticError("Incorrect fixed-profile magnitude bound.")
        if s == 163:
            p = 12*rate
            exp_ceiling = sum(p**i/factorial(i) for i in range(51)) + p**51/factorial(51)/(1-p/52)
            if exp_ceiling >= 76:
                raise ArithmeticError("Incorrect second-index height ceiling.")
    print("All 100 rational boundary bounds and both n=62 endpoint cutoffs checked.")


def check_budget(n, s, height):
    lam = Q(19, 12)
    cost_lower = Q(1, 3)+(lam-Q(1, 2))*log_interval(Q(3))[0]
    cost_lower -= lam**2*log_interval(Q(2))[1]/2
    harmonic = sum(Q(1, i) for i in range(1, s))
    rate_lower = 2*(2*lam**2*harmonic+cost_lower)/(s-lam)
    simple_rate = {19: Q(2), 55: Q(22, 25), 163: Q(9, 25)}[s]
    if rate_lower <= simple_rate:
        raise ArithmeticError("The rational rate comparison failed.")
    exp_lower = sum((n*simple_rate)**k/factorial(k) for k in range(150))
    if s == 163 and n == 12 and exp_lower <= 75:
        raise ArithmeticError("Incorrect second-index height floor.")
    if height >= exp_lower:
        raise ArithmeticError("The centered height exceeds the certified budget.")


def check_finite():
    short_inputs = json.loads((HERE / "cyclotomic-12.json").read_text())
    records = [
        (12, 3, 353025, 4926, 147140, 1035461, Q(7, 10**5), Q(8, 10**5)),
        (12, 4, 10850, 776, 4365, 66296, Q(2, 10**6), Q(3, 10**6)),
        (12, 5, 70, -9, 55, 2386, Q(-7, 10**6), Q(-6, 10**6)),
        (62, 4, 92186052082664850690761, -489984, 27284089615255104340,
         248361516674952590184, Q(6, 10**34), Q(7, 10**34)),
    ]
    for n, j, height, lead, endpoint_height, length, low, high in records:
        t = 3**(j-1)
        order = 19*n//12
        if (n, j) == (12, 5):
            form = json.loads((HERE / "cyclotomic-12-163.json").read_text())
        elif n == 12:
            inputs = short_inputs[str(j)]
            matrices = inputs["factors"]
            degree = len(matrices[0][0])-1
            data = {
                "families": [[n, degree, order]],
                "factors": [[0, *chain.from_iterable(rows)] for rows in matrices],
                "terms": [[0, [i], cs] for i, cs in enumerate(inputs["multipliers"])],
            }
            form = expand_certificate(data, n, 2*t, order)
        else:
            data = json.loads((HERE / "cyclotomic-62.json").read_text())
            if (len(data["factors"]), len(data["terms"])) != (67, 13):
                raise ArithmeticError("Unexpected certificate dimensions.")
            form = expand_certificate(data, n, 2*t, order)
        if len(form) != n+1 or any(len(row) != 2*t+1 for row in form):
            raise ArithmeticError("Incorrect raw coefficient dimensions.")
        if not any(form[-1]) or max(abs(c) for row in form for c in row) != height:
            raise ArithmeticError("Incorrect expanded degree or true height.")
        check_budget(n, 2*t+1, height)
        jet = value_jet(form, *scaled_branch(order+1))
        if any(jet[:order]) or not jet[-1]:
            raise ArithmeticError("Incorrect exact contact after full substitution.")
        w = form[0]
        if {a: c%5 for a, c in enumerate(w) if c%5} != {0: 1, t: 1, 2*t: 1}:
            raise ArithmeticError("Incorrect raw trinomial residue.")
        if (w[-1], max(map(abs, w)), sum(map(abs, w)), gcd(*w)) != (lead, endpoint_height, length, 1):
            raise ArithmeticError("Incorrect primitive endpoint profile.")
        lower, upper = polynomial_interval(w, enclosure(212))
        if not low < lower <= upper < high:
            raise ArithmeticError("Signed endpoint interval failed.")
        print(f"n={n}, j={j}, s={2*t+1}, exact contact={order}, H={height}, primitive endpoint degree={2*t}.")


if __name__ == "__main__":
    check_widths()
    check_uniform_cutoff()
    check_finite()

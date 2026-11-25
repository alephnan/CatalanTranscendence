"""Exact examples for the shift, contact and arithmetic estimates."""

import argparse
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path

from replay import compose, euler_series, powers, shifted


def derivative(series, length):
    return [Q(0)] + [-k * series[k] for k in range(length - 1)]


def translated_powers(index):
    return [(0, 1)] if index == 0 else [(j, comb(index, j)) for j in range(index + 1)]


def rational_pole(order, offset, length):
    return [Q(0)] * order + [
        Q((-offset) ** k * comb(order + k - 1, k))
        for k in range(length - order)
    ]


def check_casoratian():
    length = 38
    A = euler_series(length)
    W = [A[k // 2] if k % 2 == 0 else Q(0) for k in range(length)]
    first = derivative(W, length)
    second = derivative(first, length)
    # g = W + z W' + (z^2+1) W''.  Third differences kill
    # each polynomial coefficient of these three independent tails.
    g = [W[k] + first[k + 1] + second[k + 2] + second[k] for k in range(length - 2)]
    lhs = [Q(0)] * 32
    rhs = [Q(0)] * 32
    for i in range(4):
        cofactor = (-1) ** (3 - i) * comb(3, i)
        moved = shifted(g, 4 * i, 32)
        lhs = [a + cofactor * b for a, b in zip(lhs, moved)]
        for j in range(3):
            terms = [(k, c * (4 * i) ** (j - k)) for k, c in translated_powers(j)]
            if j == 2:
                terms.append((0, 1))
            for block in range(i):
                for sign, offset in [(-1, 4 * block + 1), (1, 4 * block + 3)]:
                    coeff = sign * (-1) ** j * factorial(j + 1) * cofactor
                    pole = rational_pole(j + 2, offset, length)
                    for power, value in terms:
                        for k in range(32):
                            rhs[k] += coeff * value * pole[k + power]
    assert lhs == rhs
    order = next(i for i, a in enumerate(rhs) if a)
    assert (order, rhs[order]) == (5, -3840)
    return f"third-difference Casoratian: 32 exact coefficients; rational remainder starts {-3840} z^-5"


def binomial_unit(series, exponent, length):
    assert series[0] == 1
    # From f g' = exponent f' g for g=f^exponent.
    result = [Q(1)]
    for n in range(1, length):
        total = sum(
            ((exponent + 1) * j - n) * series[j] * result[n - j]
            for j in range(1, min(n + 1, len(series)))
        )
        result.append(total / n)
    return result


def exponential(series, length):
    assert series[0] == 0
    result = [Q(1)]
    for n in range(1, length):
        result.append(sum(j * series[j] * result[n - j] for j in range(1, min(n + 1, len(series)))) / n)
    return result


def tail_argument(power, length):
    # H(t) = (log(1+t))^power / 2; c=1 and w=u^(1/power).
    A = euler_series(length)
    S = [Q(0)] * length
    for j in range(length):
        if 2 * power * j < length:
            S[2 * power * j] = 2 * A[j + 1]
    root = binomial_unit(S, Q(1, power), length)
    root = ([Q(0), Q(0)] + root)[:length]
    t = exponential(root, length)
    t[0] -= 1

    # Recover twice W(1/u) independently via the original H(t).
    log = [Q(0)] + [Q((-1) ** (k - 1), k) for k in range(1, length)]
    recovered = powers(compose(log, t, length), power, length)[power]
    expected = ([Q(0)] * (2 * power) + S)[:length]
    assert recovered == expected
    return t


def monomial_contact(t, ramification, t_degree, u_degree, length):
    t_powers = powers(t, t_degree, length)
    monomials = [(i, j) for i in range(t_degree + 1) for j in range(u_degree + 1)]
    pivots = {}
    for order in range(length):
        row = [
            t_powers[i][order - ramification * j] if order >= ramification * j else Q(0)
            for i, j in monomials
        ]
        for col in range(len(row)):
            value = row[col]
            if not value:
                continue
            if col not in pivots:
                pivots[col] = [a / value for a in row]
                break
            row = [a - value * b for a, b in zip(row, pivots[col])]
        if len(pivots) == len(monomials):
            return order
    raise AssertionError("insufficient coefficient precision")


def check_contact():
    length = 61
    for r in (1, 3):
        argument = tail_argument(r, length)
        outcomes = [monomial_contact(argument, r, 2, L, length) for L in (2, 3, 4, 5, 6)]
        yield f"H(t)=(log(1+t))^{r}/2, t-degree 2; maximal w-orders at u-degrees 2..6: {outcomes}"


def resultant_examples():
    # For monic P=Y^2+pY+q and Q=P+dY+e, the resultant is
    # e^2-pde+qd^2.  Independent check in the quotient by P.
    counts = 0
    for z in (Q(1), Q(2), Q(5), Q(9, 2), Q(31)):
        a = -1 / (z + 1) ** 2 + 1 / (z + 3) ** 2
        p, q = -z, Q(1)
        d, e = 2 * a - (z + 4) - p, a * a - (z + 4) * a
        resultant = e * e - p * d * e + q * d * d
        matrix = [[e, -q * d], [d, e - p * d]]
        assert resultant == matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
        assert resultant != 0
        counts += 1
    return f"shifted quadratic resultant at {counts} rational arguments checked by the multiplication determinant"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    lines = [resultant_examples(), check_casoratian(), *check_contact()]
    output = "\n".join(lines) + "\n"
    if args.check and Path(__file__).with_name("quantitative-output.txt").read_text() != output:
        raise SystemExit("quantitative certificate mismatch")
    print(output, end="")


if __name__ == "__main__":
    main()

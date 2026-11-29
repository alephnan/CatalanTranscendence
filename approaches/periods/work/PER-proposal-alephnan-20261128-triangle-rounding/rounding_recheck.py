"""Re-derive centered beta coefficients from raw moments and check the sign certificate."""

from fractions import Fraction as F
from math import comb

SLOPES = (F(1, 100), F(1, 16), F(1, 9), F(4, 25), F(6, 25))
NUMERATOR = (64, -500, 1392, -1126, -1346, 3221, -2681, 1481, -434, -513, 761, -373, 60)
POSITIVE = (262144, 2121728, 7462912, 15029248, 19411456, 17648256, 13108032,
            9472032, 6502464, 3477816, 1229580, 249318, 21870)


def check(condition, message):
    if not condition:
        raise ArithmeticError(message)


def center(raw, j, x):
    return sum(comb(j, i) * (-x)**(j-i) * raw[i] for i in range(j+1))


def finite_moments():
    count = 0
    for m in (0, 1, 7, 16, 31, 64, 127):
        for h in sorted({F(0), F(m, 3), F(m)}):
            raw = [F(1)]
            for j in range(8):
                raw.append(raw[-1] * (h+F(1, 2)+j) / (m+1+j))
            for x in SLOPES:
                u, b, q = h+F(1, 2)-(m+1)*x, 1-2*x, x*(1-x)
                previous, current = F(0), F(1)
                for j in range(9):
                    check(current == center(raw, j, x), f"central moment m={m}, h={h}, j={j}")
                    previous, current = current, ((u+j*b)*current + j*q*previous) / (m+1+j)
                    count += 1
    return count


def raw_series(x, delta, order, degree):
    """Coefficients in z=1/m from E[T**j] via its rising-factorial quotient."""
    rows = [[F(1)] + [F(0)]*order]
    for j in range(degree):
        last = rows[-1]
        row = [x*last[0]]
        for i in range(1, order+1):
            row.append(x*last[i] + (delta+F(1, 2)+j)*last[i-1] - (1+j)*row[i-1])
        rows.append(row)
    return rows


def coefficient_checks():
    count = 0
    for x in SLOPES:
        q, b = x*(1-x), 1-2*x
        for delta in (F(-1), F(-1, 3), F(0), F(2, 5), F(1)):
            u = delta+F(1, 2)-x
            coefficients = [
                [u, q, 0, 0, 0, 0],
                [-u, u*u+b*u-2*q, q*(3*u+2*b), 3*q*q, 0, 0],
                [u, -3*b*u+4*q-3*u*u, 2*b*b*u-10*b*q+3*b*u*u-13*q*u+u**3,
                 2*q*(3*b*b+7*b*u-9*q+3*u*u), 5*q*q*(4*b+3*u), 15*q**3],
            ]
            rows = raw_series(x, delta, 3, 6)
            for order, expected in enumerate(coefficients, 1):
                raw = [row[order] for row in rows]
                actual = [center(raw, j, x) for j in range(1, 7)]
                check(actual == expected, f"order {order}, x={x}, delta={delta}")
                count += len(expected)
    return count


def positivity_check():
    degree = len(NUMERATOR)-1
    transformed = tuple(
        sum(a * 2**(degree-j) * comb(degree-j, i-j)
            for j, a in enumerate(NUMERATOR[:i+1]))
        for i in range(degree+1)
    )
    check(transformed == POSITIVE and min(transformed) > 0, "positivity transform")
    return len(transformed)


if __name__ == "__main__":
    print(f"{finite_moments()} exact centered moments (orders 0 through 8).")
    print(f"{coefficient_checks()} Taylor coefficient comparisons through order 3.")
    print(f"{positivity_check()} positive integer coefficients recovered exactly.")

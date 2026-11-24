"""Verify inequalities and algebra for low-contact.md and quadratic-centers.md."""

from fractions import Fraction as F
from math import comb, factorial, isqrt


PARAMETERS = [(41, 7, 8, True), (5, 4, 5, False), (5, 19, 24, True)]


def sqrt_interval(value):
    value = F(value)
    scale = 10**14
    floor = isqrt(value.numerator * scale**2 // value.denominator)
    return F(floor, scale), F(floor + 1, scale)


def check_rates():
    root_lo, root_hi = sqrt_interval(8)
    x_lo, x_hi = 1 / (3 + root_hi), 1 / (3 + root_lo)
    assert x_hi < F(7, 40)
    assert 1 / (11 + sqrt_interval(120)[0]) < F(1, 20)  # v at u=1/3
    assert (8 * F(7, 40)) ** 8 / 20 < (1 - F(7, 40 * 20)) ** 16

    for p, r, d, whole_line in PARAMETERS:
        assert (3 + root_lo) ** r > 4**d
        support_base = 2 * p - 1 if whole_line else 2 * p + 1
        assert support_base ** (2 * (d - r)) * d**d > 4**d * r**r * (d-r)**(d-r)
        # h(r/d) < (r/d)log(2), improving the elementary (1+y)^M ceiling.
        assert 4**d * r**r * (d-r)**(d-r) < 4**r * d**d

        y_lo, y_hi = sqrt_interval(F(p, p - 1))
        radical_lo = sqrt_interval((1 + y_lo) / 2)[0]
        # |v|=(Y-1)/[2(1+sqrt((1+Y)/2))^2] at u=1-Y.
        w_hi = (y_hi - 1) / (2 * (1 + radical_lo) ** 2)
        assert 0 < w_hi < 1
        disk_lo = x_lo * (1 - w_hi) ** 2 / (1 + x_hi * w_hi) ** 2
        margin_power_lo = disk_lo ** d / (w_hi**r * (y_hi * (p - 1)) ** d)
        # exp(d/20)<(11/4)^(d/20), by the elementary Taylor bound for e.
        assert margin_power_lo ** 20 > F(11, 4) ** d
        print(f"p={p}, lambda={r}/{d}: endpoint and rational-support rates positive,"
              " quadratic-center gap > 1/20")


def determinant(matrix):
    rows = [[F(x) for x in row] for row in matrix]
    result = F(1)
    for i in range(len(rows)):
        # All matrices used here are positive definite Gram matrices.
        pivot = rows[i][i]
        assert pivot
        result *= pivot
        for j in range(i + 1, len(rows)):
            multiplier = rows[j][i] / pivot
            for k in range(i + 1, len(rows)):
                rows[j][k] -= multiplier * rows[i][k]
    return result


def check_gram():
    for n in range(1, 13):
        for order in range(1, n + 1):
            k = n - order + 1

            def entry(i, j):
                z = order + i - j
                return comb(2 * order, z) if 0 <= z <= 2 * order else 0

            gram = [[entry(i, j) for j in range(k)] for i in range(k)]
            ratio = determinant(gram) / determinant([row[1:] for row in gram[1:]])
            assert ratio == F(factorial(n-order) * factorial(n+order), factorial(n)**2)
    print("78 Gram minima agree with independent exact elimination")


def multiply(left, right):
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            product[i + j] += a * b
    return product


def check_filter():
    n, order = 20, 14
    root = -F(5, 6)
    other = F(1, 3)
    seq = [
        6**n * root**i * (1+i) + 5 * 3**n * other**i * (2-i)
        for i in range(n + 1)
    ]
    assert all(x.denominator == 1 for x in seq)
    assert seq[0] % 5 and all(x % 5 == 0 for x in seq[1:])

    # Kill the second double mode and take one difference in the first.
    filt = multiply([5, 6], multiply([-1, 3], [-1, 3]))
    N = n - (len(filt) - 1)
    K = [sum(c * seq[i+j] for j, c in enumerate(filt)) for i in range(N+1)]
    assert K[0] and K[0] % (6**N) == 0
    assert all(k == K[0] * root**i for i, k in enumerate(K))
    plus = [comb(order, j) for j in range(order+1)]
    minus = [(-1)**j * comb(N-order, j) for j in range(N-order+1)]
    test = multiply(filt, multiply(plus, minus))
    pairing = sum(c * j for c, j in zip(test, seq, strict=True))
    assert pairing == K[0] * (1+root)**order * (1-root)**(N-order)
    print("a repeated mixed rational support gives the exact filtered test pairing")


def check_quadratic_models():
    for p in (5, 41):
        y_sq = F(p, p - 1)
        radicand = p * (p - 1)
        c = F(158, 9) - 16 * p
        assert F(16*p-18+c, 8) == -F(1, 18)
        assert (2*p-1)**2 - 4 * radicand == 1
        # u=1-Y gives (p-1)(u-1)^2-p=0 at both conjugates.
        assert (p-1) * y_sq == p

        def prod(left, right):
            a, b = left
            c, d = right
            return a*c + b*d*radicand, a*d + b*c

        n, unit_exponent = 19, 7
        value = (1, 0)
        for _ in range(unit_exponent):
            value = prod(value, (2*p-1, 2))
        clear = (p-1)**((n+1)//2)
        traces = []
        for _ in range(n+1):
            traces.append(2 * clear * value[0])
            value = prod(value, (0, -F(1, p-1)))
        assert all(F(x).denominator == 1 for x in traces)
        assert traces[0] % p and all(x % p == 0 for x in traces[1:])
        assert all((p-1)*traces[i+2] == p*traces[i] for i in range(n-1))
    print("both comparison germs and their integral trace-unit recurrences checked")


if __name__ == "__main__":
    check_rates()
    check_gram()
    check_filter()
    check_quadratic_models()

"""Exact interpolation certificates for (23) in endpoint.md."""

from fractions import Fraction as F
from math import prod


def recurrence(r):
    def h(s):
        return 20 * s**2 - 8 * s + 1

    d = (2 * r + 1) ** 2 * (2 * r + 2) ** 2 * h(r)
    q = 3520 * r**6 + 5632 * r**5 + 2064 * r**4 - 384 * r**3
    q += -156 * r**2 + 16 * r + 7
    n = (2 * r - 1) ** 2 * (2 * r) ** 2 * h(r + 1)
    return d, q, n


def coefficients(r, k, case):
    d, q, n = recurrence(r)
    c = F(1, 2)
    if case == "A":
        t = (k - r - 1) * (k - r - c)
        v = k + r - c
        e = d * (k + r + c) * v * r * (r + 1) - q * t * v * r
        e -= n * t * (k - r) * (k - r + c)
        return t * v, k**3, e
    assert case == "B"
    a = (k + r) ** 2 * (k + r - c)
    b = (k + r + 1) ** 2 * (k + r + c)
    w = [(k + 2 * r - c + j) ** 2 for j in range(4)]
    e = d * (r - c) * (r + c) * a * b + q * (r - c) * a * w[2] * w[3]
    e -= n * prod(w)
    return a, k * w[3], e


def interpolate(nodes, values, x):
    return sum(
        y * prod(F(x - j, i - j) for j in nodes if j != i)
        for i, y in zip(nodes, values)
    )


def certificate(case, a, b):
    rows, cols = range(4, a + 5), range(1, b + 2)
    samples = []
    for r in rows:
        values = []
        for k in range(b + 1):
            left, right, e = coefficients(r, k, case)
            if not k:
                assert right == 0
            assert left
            values.append((e + right * (values[-1] if k else 0)) / left)
        samples.append(values)
    tests = 0
    for r in range(a + 4):
        row = [interpolate(rows, col, r) for col in zip(*samples)]
        for k in range(b + 4):
            curr, nxt = (interpolate(cols, row, i) for i in (k, k + 1))
            left, right, e = coefficients(r, k, case)
            assert left * nxt - right * curr == e
            tests += 1
    print(f"(23) {case}  bidegree ({a},{b})  zero residuals {tests}")


def check():
    certificate("A", 7, 2)
    certificate("B", 11, 6)


if __name__ == "__main__":
    check()

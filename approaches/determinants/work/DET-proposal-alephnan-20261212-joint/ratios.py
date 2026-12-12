"""Exact finite checks of the algebra in compact.md §3 and rh.md §§3–5."""

from fractions import Fraction as F
from itertools import accumulate

from arithmetic import LARGE, data


# Increments of (m, B, Q, G_0, H_0, C_0) in table order.
STEPS = (
    (1, 0, 0, 0, 0, 0),
    (1, 0, 0, 1, 0, 0),
    (0, 1, 0, 0, 0, 1),
    (0, -1, 0, 0, 0, 0),
    (0, 0, 1, 0, 0, 0),
    (0, 0, -1, 0, 1, -1),
)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def word():
    n, b, q, g, h, stride, _, ell, cap = data(LARGE)
    nominal = n, b, q, g, h, ell + g
    counts = n - g, g, cap, cap - b, q + h, h
    assert stride == 128 and n == 58 * stride
    assert counts == (6748, 676, 10113, 8995, 895, 490)
    steps = (step for step, count in zip(STEPS, counts, strict=True) for _ in range(count))
    worst = 0
    for total, offset in enumerate(accumulate(steps, add, initial=(0,) * 6)):
        dm, db, dq, dg, dh, dc = offset
        assert min(db, dq, dh, dm - 2 * dg) >= 0
        worst = min(worst, dc - dm - dg)
        # Left-band sign (-1)^(n + C_0 + G_0), for both parities of k.
        for k in (6, 7):
            sign = (-1) ** ((n + nominal[-1] + g) * k + dc + dg)
            assert sign == (-1) ** (k + dc + dg)
    assert offset == nominal and total == 27917
    assert n - 2 * g == 6072 and ell - n == 1523 and worst == -8100
    assert 5 * (ell - n) + worst <= 1 < 6 * (ell - n) + worst
    print("Prefixes including the empty one", total + 1)


def band():
    """Test the normalized shear on both basis rows with exact binary values."""
    count = 0
    # ui, uj stand for the upper unit phases of exp(n E_i), exp(n E_j).
    # Products +/-i distinguish a phase from its conjugate off the row bands.
    for ui, uj in ((1j, -1j), (1j, 1), (1, -1j)):
        for alpha in (1, 1j, -1, -1j):
            a = 2j * alpha
            for x, y in ((1, 0), (0, 1)):
                # X_- = (x,y), X_+ = (x,y+x), then the two chart shears.
                lower = ((x + y) * ui / a, y * uj)
                upper = ((x - (y + x)) / (ui * a), (y + x) / uj)
                phase = (ui * uj).conjugate()
                assert upper == (-phase * lower[1] / a, phase * lower[0] * a)
                count += 1
    print("Band basis checks", count)


def eliminate(matrix):
    """Determinant and inverse by exact row operations."""
    size = len(matrix)
    a = [list(row) + [F(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    det = F(1)
    for j in range(size):
        i = next(i for i in range(j, size) if a[i][j])
        if i != j:
            a[i], a[j] = a[j], a[i]
            det = -det
        pivot = a[j][j]
        det *= pivot
        a[j] = [x / pivot for x in a[j]]
        for i in range(size):
            if i != j:
                a[i] = [x - a[i][j] * y for x, y in zip(a[i], a[j])]
    return det, [row[size:] for row in a]


def J(x):
    return (x + 1 / x) / 2


def system(params, alpha, beta):
    """Replace both integrals by sums. Conjugate Y by diag(1,1,1,2*pi*i)
    on the right and its inverse on the left so all values are rational.
    """
    m, b, q, g, h, c = params
    outer = [F(x) for x in (-5, -4, -3, -2, 2, 3, 4, 5)]
    inner = [F(j, 9) for j in range(1, 9)]

    def row(poly, constant=F(0)):
        def p(x):
            return sum(v * x**i for i, v in poly.items())

        mass = {}
        for x in outer:
            t, d = J(x), (x - 1 / x) / 2
            wo, wi = (F(-1, 2),) * 2 if x < 0 else (-alpha / 4, -alpha * beta / 4)
            weight = (1 - 1 / t)**h * t**(-c) / d
            mass[t] = weight * (wo * x**(-g) * p(x) + wi * x**g * p(1 / x))

        def u(z):
            return constant + sum(r / (t - z) for t, r in mass.items())

        cols = {s: s**b * (1 - s)**q * u(s) for s in inner}

        def v(z):
            return sum(r / (s - z) for s, r in cols.items())

        def at(x):
            z = J(x)
            # At 1 take the column difference divided by d before inversion.
            second = -2 * sum(i * a for i, a in poly.items()) if x == 1 else p(1 / x)
            return [p(x), second, u(z), v(z)]

        moments = [sum(s**j * r for s, r in cols.items()) for j in range(m + 1)]
        return moments, (u(0), v(0)), at

    return [row({i: F(1)})[0][:m] for i in range(m)], row


def check(params, alpha, beta):
    m, _, _, g, _, _ = params
    matrix, row = system(params, alpha, beta)
    det, inv = eliminate(matrix)
    rows = []
    # Extreme coefficients and c_0 fix the three nonmoment coordinates.
    for i, p in enumerate(({m: F(1, 2**m)}, {-1: F(1, 2)}, {}, {})):
        constant = F(i == 2)
        rhs = [-x for x in row(p, constant)[0][:m]]
        if i == 3:
            rhs[-1] -= 1  # fourth row, last moment after scaling by 1/(2*pi*i)
        p.update({j: sum(x * r[j] for x, r in zip(rhs, inv)) for j in range(m)})
        solved = row(p, constant)
        assert solved[0][:m] == [0] * (m - 1) + [-1 if i == 3 else 0]
        rows.append(solved)

    det_one, inverse_one = eliminate([at(F(1)) for _, _, at in rows])
    assert det_one == 1
    sign = (-1)**m
    moments, zero, charts = zip(*rows)
    predicted = (
        2**m * moments[0][m], sign * 2 * moments[1][m],
        zero[2][0], sign * zero[3][1],
        inverse_one[3][3], sign * inverse_one[2][2],
    )
    for step, ratio in zip(STEPS, predicted, strict=True):
        changed, _ = system(add(params, step), alpha, beta)
        assert eliminate(changed)[0] == det * ratio

    x, y = F(6), F(-6)
    det_x, inverse_x = eliminate([at(x) for at in charts])
    assert det_x == (x - 1 / x) / 2
    kernel = sum(
        J(x)**j * inv[j][i] * (y**(i - g) + y**(g - i)) / 2
        for i in range(m) for j in range(m)
    )
    columns = [at(y)[:2] for at in charts]
    numerator = sum(
        r * (y**(-g) * a + y**g * b) / 2
        for r, (a, b) in zip(inverse_x[3], columns)
    )
    assert numerator == (J(y) - J(x)) * kernel != 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    word()
    band()
    cases = [(3, 2, 3, 0, 3, 7), (4, 3, 2, 0, 2, 9),
             (5, 3, 4, 1, 2, 10), (6, 2, 2, 1, 4, 11)]
    for params in cases:
        check(params, F(1), F(0))
        check(params, F(-1), F(1, 17))
    print("Signed ratios", 12 * len(cases), "kernel identities", 2 * len(cases))

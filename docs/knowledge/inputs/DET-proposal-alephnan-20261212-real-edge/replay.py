"""Independent determinant construction and small real root certificates."""

from fractions import Fraction as Q
from math import gcd, lcm, prod
from pathlib import Path
import json

from constants import constants, ln, show


def determinant(a):
    """Bareiss with row pivoting. The input is consumed."""
    n, last, sign = len(a), 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            r = next((i for i in range(k + 1, n) if a[i][k]), None)
            if r is None:
                return 0
            a[k], a[r] = a[r], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j], rem = divmod(p * a[i][j] - a[i][k] * a[k][j], last)
                assert not rem
        last = p
    return sign * a[-1][-1]


def matrix(n, x):
    assert n % 4 == 0
    a = n // 4
    v, d = {0: Q(0), -1: Q(1 - 2 * x)}, {0: Q(4 * x)}
    for j in range(-2, -2 * a - 1, -1):
        k = 2 * j + 1
        v[j] = (k * v[j + 1]) / (k + 1) - Q(1, k)
    for j in range(3 * a - 1):
        k = 2 * j + 1
        v[j + 1] = Q(k + 1, k) * v[j] + Q(k + 1, k**2)
        d[j + 1] = (Q(k + 1, k) * d[j] - 2 * v[j] / (k**2)
                    + Q(2, k**2) - Q(4 * (k + 1), k**3))
    cols = list(range(-2 * a, -a)) + list(range(3 * a))
    return [[(v[i] - v[j]) / (i - j) if i != j else d[i] for j in cols]
            for i in range(-a, 3 * a)]


def pencil(n):
    base = matrix(n, 0)
    plus = matrix(n, 1)
    t = []
    rows = []
    for r, s in zip(base, plus):
        h = lcm(*(v.denominator for v in r + s))
        t.append(h)
        rows.append([(int(x * h), int((y - x) * h)) for x, y in zip(r, s)])

    values = [determinant([[x + k * y for x, y in r] for r in rows])
              for k in range(n + 1)]
    # Integer polynomial, using the binomial basis then ascending monomials.
    p = [0] * (n + 1)
    arm = [1]
    f = 1
    for k in range(n + 1):
        z, rem = divmod(values[0], f)
        assert not rem
        for j, w in enumerate(arm):
            p[j] += z * w
        arm = [x - k * y for x, y in zip([0] + arm, arm + [0])]
        f *= k + 1
        values = [v - u for u, v in zip(values, values[1:])]

    assert any(p)
    while not p[-1]:
        p.pop()
    content = gcd(*p) * (1 if p[-1] > 0 else -1)
    p = [v // content for v in p]
    scale = Q(prod(t), content)
    assert gcd(*p) == 1 and p[-1] > 0
    for z in (-3, n + 2):
        a = matrix(n, z)
        e = lcm(*(x.denominator for row in a for x in row))
        w = determinant([[int(x * e) for x in row] for row in a])
        assert sum(q * z**j for j, q in enumerate(p)) == scale * Q(w, e**n)
    return p, scale


def catalan(bits):
    """Outward Euler enclosures, scaled by 2**bits."""
    unit = 1 << bits
    low, high = 0, 1
    c = d = u = v = unit
    for k in range(bits):
        low += d >> (k + 1)
        high -= (-v) >> (k + 1)
        t = 2 * k + 3
        c, d = ((t - 1) * c // t,
                (t - 1) * (t * d + c) // (t * t))
        u, v = (-(-(t - 1) * u // t),
                (-(-(t - 1) * (t * v + u) // (t * t))))
    assert 0 < low < high < unit
    return low, high


def taylor(p, g, bits):
    """Enclose all coefficients of P(G+t), in units 2**(-bits)."""
    w = []
    for a in reversed(p):
        w.append((0, 0))
        for j in range(len(w) - 1, -1, -1):
            u, v = w[j]
            r, s = w[j - 1] if j else (a << bits, a << bits)
            w[j] = (r + (u * g[u < 0] >> bits),
                    s - ((-v * g[v >= 0]) >> bits))
    return w


def sign(x):
    a, b = x
    assert a <= b
    if a > 0:
        return 1
    if b < 0:
        return -1
    return 0


def absolute(x):
    a, b = x
    if b < 0:
        return -b, -a
    return max(0, a), max(-a, b)


def circles(w, n):
    """Three dominating Taylor monomials give two simple real zeros."""
    coeff = [absolute(u) for u in w]
    out = {}
    m = len(w) - 1
    for bits in range(10 * n, 0, -1):
        upper = sum(b << (bits * (m - j)) for j, (_, b) in enumerate(coeff))
        j = len(out)
        a, b = coeff[j]
        if (a + b) << (bits * (m - j)) > upper:
            assert sign(w[j]) == sign(w[0])
            out[j] = bits
            if j == 2:
                return list(out.values())
    raise AssertionError(out)


def at_negative(w, x, h):
    """Evaluate at t=−x/2**h where x is nonnegative."""
    a = b = 0
    for u, v in reversed(w):
        a, b = u + ((-x * b) >> h), v - ((x * a) >> h)
    return a, b


def roots(w, n, bands):
    h = 10 * n + 80
    for j in [0, 1]:
        a, b = (1 << (h - w0) for w0 in bands[j:j+2])
        s = (-1)**j * sign(w[0])
        assert sign(at_negative(w, a, h)) == s
        assert sign(at_negative(w, b, h)) == -s
        while b - a > 1:
            m = (a + b) // 2
            side = sign(at_negative(w, m, h))
            assert side
            if side == s:
                a = m
            else:
                b = m
        yield [a, b, h]


def score(x, y, k):
    """log(|x/y|)/k with x,y interval pairs."""
    a, b = absolute(x)
    c, d = absolute(y)
    return show((ln(Q(a, d))[0] / k, ln(Q(b, c))[1] / k), 6)


def run(n):
    p, factor = pencil(n)
    bits = 6 * n * n + 384
    unit = 1 << bits
    g = catalan(bits)
    w = taylor(p, g, bits)
    bands = circles(w, n)
    r = list(roots(w, n, bands))
    s = 1 if factor > 0 else -1
    assert sign(w[0]) * s == (-1)**(n // 4)
    f = abs(factor)
    height, length = max(map(abs, p)), sum(map(abs, p))
    decay = score((unit * f,) * 2, w[0], n*n)
    slope = score(w[1], w[0], n)
    gap = [score((1 << h,) * 2, (x, y), n) for x, y, h in r]
    real = sum((-1)**(j // 2) * p[j] for j in range(0, len(p), 2))
    imag = sum((-1)**(j // 2) * p[j] for j in range(1, len(p), 2))
    value_at_i = score((real**2 + imag**2,) * 2, (f*f,) * 2, 2*n*n)
    print(n, len(p) - 1, sign(w[0]) * s,
          score((f,) * 2, (1, 1), n*n),
          score((length,) * 2, (1, 1), n*n),
          score(w[0], (unit, unit), n*n), decay, slope, *gap, value_at_i)
    return {
        "n": n, "degree": len(p) - 1, "P_ascending": p,
        "P_over_Delta": [factor.numerator, factor.denominator],
        "height": height, "l1": length,
        "G": [*g, bits], "P_G": [*w[0], bits], "dP_G": [*w[1], bits],
        "circle_exponents": bands, "two_distances_below_G": r,
    }


def main():
    assert __debug__, "Assertions must be enabled"
    constants()
    print("n degree sign log_scale log_l1 log_primitive_value "
          "raw_decay derivative_rate first_distance second_distance raw_at_i")
    records = [run(n) for n in (8, 12, 16, 20, 24, 32)]
    path = Path(__file__).with_name('records.json')
    assert records == json.loads(path.read_text(encoding='utf-8'))
    print("All signed primitive, derivative and root certificates agree.")


if __name__ == "__main__":
    main()

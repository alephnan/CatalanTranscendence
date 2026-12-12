"""Exact checks of the signed-grid Taylor valuations and sample primitive polynomials."""

from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from json import dumps
from math import comb, factorial, gcd, lcm, log, prod
from pathlib import Path


def val(k):
    assert k
    return (k & -k).bit_length() - 1


def facval(k):
    assert k >= 0
    return k - k.bit_count()


def w(k):
    return k + facval(k)


def vandval(nodes):
    return sum(val(j - i) for i, j in combinations(nodes, 2))


def vand(nodes):
    return prod(j - i for i, j in combinations(nodes, 2))


def leading(b, c, rows, cols):
    a = b // 2
    neg = vand(rows[:a]) * vand(cols[:a])

    def v(m):
        return prod(factorial(i) for i in range(m))

    def chi(m):
        return prod((Fraction(comb(2*i, i), 4**i) for i in range(m)), start=Fraction(1))

    return (Fraction(4**(a+c) * neg * v(a)**2 * v(a+1)**2 * v(c+a)**2,
                     v(b) * v(c) * v(c+b))
            * chi(a+1)**2 * chi(c+a) / chi(c)**2)


def slopes(b, c):
    n = b // 2 + c
    return [
        b - 1 - w(r) + 2 * facval(b + c - r - 1) + 5 * u + 3 * facval(u)
        for r, u in zip(range(n), reversed(range(n)))
    ]


def costs(b, c, rows, cols):
    n = b // 2 + c
    fixed = vandval(rows) + vandval(cols)
    return [
        fixed + (n - r) * (2 * (n - r) - 1)
        + sum(w(i) + 2 * facval(i) for i in range(n - r))
        + sum(2 - b + y + facval(y) - 2 * facval(b + c - 1 - y)
              for y in range(r))
        for r in range(n + 1)
    ]


@lru_cache(maxsize=None)
def row(j):
    """T constant/linear, then T' constant/linear if j is nonnegative."""
    if j == 0:
        return 0, 0, 0, 4
    if j == -1:
        return 1, -2, None, None
    if j < 0:
        a, b, _, _ = row(j + 1)
        scale = Fraction(2 * j + 1, 2 * j + 2)
        return scale * a - Fraction(1, 2 * j + 1), scale * b, None, None
    a, b, h, k = row(j - 1)
    t = 2 * j - 1
    scale = Fraction(2 * j, t)
    return (scale * a + Fraction(2 * j, t * t), scale * b,
            scale * h - Fraction(2 * a, t * t) + Fraction(2, t * t)
            - Fraction(8 * j, t**3), scale * k - Fraction(2 * b, t * t))


def entry(i, j):
    if i == j:
        assert i >= 0
        return row(i)[2:]
    return tuple(Fraction(y - x, j - i) for x, y in zip(row(i)[:2], row(j)[:2]))


def det(a):
    """Fraction-free elimination with row pivots."""
    last = sign = 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            i = next((i for i in range(k + 1, len(a)) if a[i][k]), None)
            if i is None:
                return 0
            a[k], a[i] = a[i], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j] = (pivot * a[i][j] - a[k][j] * a[i][k]) // last
        last = pivot
    return sign * a[-1][-1] if a else 1


def interpolate(rows, cols):
    n = len(rows)
    data = [[entry(i, j) for j in cols] for i in rows]
    den = lcm(*(x.denominator for line in data for pair in line for x in pair))
    grid = [[(int(x * den), int(y * den)) for x, y in line] for line in data]

    def at(t):
        return det([[a + t * b for a, b in line] for line in grid])

    vals = [at(t) for t in range(n + 1)]
    coeffs = [0] * (n + 1)
    block = [1]
    for k in range(n + 1):
        q, r = divmod(vals[0], factorial(k))
        assert r == 0
        for i, v in enumerate(block):
            coeffs[i] += q * v
        vals = [v - u for u, v in zip(vals, vals[1:])]
        block = [v - k * u for v, u in zip([0] + block, block + [0])]
    assert sum(v * (-1)**i for i, v in enumerate(coeffs)) == at(-1)
    assert coeffs[-1] == det([[v for u, v in line] for line in grid])
    return den, coeffs


def twice_eta(modulus):
    """Return 2 eta modulo a power of two."""
    term = total = 1
    for j in range(modulus.bit_length() + 1):
        term = term * (2 * j + 1) * (2 * j + 2) * pow((2 * j + 3)**2, -1, modulus)
        term %= modulus
        if term == 0:
            return total % modulus
        total += term
    raise AssertionError("dyadic tail")


def verify(b, c, rows, cols):
    n = b // 2 + c
    assert n == len(rows) == len(cols)
    den, coeffs = interpolate(rows, cols)
    assert Fraction(coeffs[-1], den**n) == leading(b, c, rows, cols) > 0
    levels = costs(b, c, rows, cols)
    lam = slopes(b, c)
    assert lam == [x - y for x, y in zip(levels, levels[1:])]
    assert all(x > y for x, y in zip(lam, lam[1:]))
    if c:
        short = slopes(b, c-1)
        assert all(lam[i] > y > lam[i+1] for i, y in enumerate(short))
    shift = n * val(den)
    digits = 20
    mod = 1 << (n + shift + max(levels) + digits)
    eta2 = twice_eta(mod)
    units = []
    for r in range(n + 1):
        # Coefficient of Y^r in 2^n den^n Delta(eta+Y/2).
        k = sum((coeffs[j] * comb(j, r) * pow(eta2, j-r, mod)) << (n-j)
                for j in range(r, n + 1)) % mod
        assert val(k) == n - r + shift + levels[r]
        units.append((k >> val(k)) % (1 << digits))
    for j, x in enumerate(lam):
        g = [u << (levels[i] - levels[j] + (i-j)*x) for i, u in enumerate(units)]
        assert [i for i, t in enumerate(g) if t % 2] == [j, j+1]
        z = 1
        for k in range(1, digits + 1):
            mask = (1 << k) - 1
            t = 0
            for u in reversed(g):
                t = (t*z + u) & mask
            if t:
                assert t == 1 << (k-1) and k >= 2
                z += t
        assert sum(u * z**i for i, u in enumerate(g)) % (1 << digits) == 0
    content = gcd(*coeffs)
    primitive = [(1 if coeffs[-1] > 0 else -1) * (v // content) for v in coeffs]
    d = Fraction(den**n, content)
    assert gcd(*primitive) == 1 and primitive[-1] > 0
    h2 = sum(1 if x > -1 else 0 if x == -1 else -x for x in lam)
    assert val(primitive[-1]) == h2
    assert val(content) - shift == levels[-1] - h2
    return d, primitive, levels, lam


def ceil_div(num, den):
    return -((-num) // den)


def catalan(bits):
    unit = 1 << bits
    zl = zh = gl = gh = unit // 2
    lo = hi = 0
    for j in range(bits):
        lo += gl
        hi += gh
        den = 2 * j + 3
        zl = (j + 1) * zl // den
        zh = ceil_div((j + 1) * zh, den)
        gl = ((j + 1) * gl + zl) // den
        gh = ceil_div((j + 1) * gh + zh, den)
    return lo, hi + 1


def evaluate(coeffs, bits):
    unit = 1 << bits
    x, y = catalan(bits)
    a = b = 0
    for k in reversed(coeffs):
        v = a * x, a * y, b * x, b * y
        a = min(v) // unit + k * unit
        b = ceil_div(max(v), unit) + k * unit
    assert a * b > 0
    scale = min(abs(a), abs(b)).bit_length() - 65
    assert scale > 0
    return a >> scale, ceil_div(b, 1 << scale), scale - bits


def modular_valuation(rows, bits):
    """Dyadic elimination. All trailing entries are known modulo 2**bits."""
    mask = (1 << bits) - 1
    a = [[t & mask for t in row] for row in rows]
    n = len(a)
    total = 0
    for k in range(n):
        pivot = min(((val(a[i][j]), i, j) for i in range(k, n)
                     for j in range(k, n) if a[i][j]), default=None)
        if pivot is None:
            return None
        v, i, j = pivot
        total += v
        a[k], a[i] = a[i], a[k]
        for row in a:
            row[k], row[j] = row[j], row[k]
        inv = pow(a[k][k] >> v, -1, 1 << (bits-v))
        for row in a[k+1:]:
            r = ((row[k] >> v) * inv) & mask
            for j in range(k+1, n):
                row[j] = (row[j] - r*a[k][j]) & mask
    return total


def discvaluation(coeffs):
    n = len(coeffs) - 1
    derivative = [i * x for i, x in enumerate(coeffs) if i]
    rows = [[0] * i + p + [0] * (2 * n - 1 - len(p) - i)
            for p, count in [(coeffs, n-1), (derivative, n)] for i in range(count)]
    bits = 4 * n**2
    result = modular_valuation(rows, bits)
    while result is None:
        bits *= 2
        assert bits <= 128 * n**3
        result = modular_valuation(rows, bits)
    if n <= 12:
        assert val(det(rows)) == result
    return result - val(coeffs[-1])


def record(a):
    n = 4 * a
    rows = tuple(range(-a, 3 * a))
    cols = tuple(range(-2 * a, -a)) + tuple(range(3 * a))
    d, p, levels, lam = verify(2 * a, 3 * a, rows, cols)
    eta_val = levels[0] + val(d.numerator) - val(d.denominator)
    disc = (2 * n - 2) * val(p[-1]) + 2 * sum(i * x for i, x in enumerate(lam))
    assert discvaluation(p) == disc
    assert p[-1] > 0
    lo, hi, e = evaluate(p, 8 * n * n + 512)
    height = max(map(abs, p))
    length = sum(map(abs, p))
    real = log(max(abs(lo), abs(hi))) + e * log(2)
    scale = log(d.numerator) - log(d.denominator)
    dyadic_cost = val(d.numerator) - val(d.denominator)
    print(n, eta_val, disc, *("%.6f" % t for t in (
        disc / n**3, dyadic_cost / n**2, (scale - dyadic_cost*log(2)) / n**2,
        log(length) / n**2, real / n**2, (real + log(length)) / n**2,
        (real + log(length) - eta_val*log(2)) / n**2)), flush=True)
    return dict(n=n, d=[hex(d.numerator), hex(d.denominator)],
                coefficients=list(map(hex, p)), height=hex(height), length=hex(length),
                interval=[lo, hi, e], raw_costs=levels, slopes=lam, disc=disc, eta=eta_val)


def checks():
    trials = 0
    for b in range(0, 9, 2):
        neg = tuple(range(-b, 0))
        for c in range(0, 6):
            if b + c == 0:
                continue
            p = tuple(range(c))
            for q in combinations(neg, b // 2):
                verify(b, c, q + p, tuple(i for i in neg if i not in q) + p)
                trials += 1
    print("Complete small-grid checks", trials)
    for j in range(20):
        t = 1 << j
        u = 11 * t
        for r, expected in [(u - 1, j - 2), (u, -12 - 5 * j)]:
            m = 12 * t - 1 - r
            assert 6 * t - 1 - w(r) + 2 * facval(15*t-r-1) + 5*m + 3*facval(m) == expected
    print("Two boundary slopes checked for 0 <= j < 20")


def main():
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    checks()
    print("n eta disc disc/n^3 cost2/n^2 odd log_length log_real real_score joint_score")
    result = dumps([record(a) for a in (1, 2, 3, 4, 6)], indent=2) + "\n"
    path = Path(__file__).with_name("witnesses.json")
    if args.check:
        assert path.read_text(encoding="utf-8") == result
    else:
        path.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()

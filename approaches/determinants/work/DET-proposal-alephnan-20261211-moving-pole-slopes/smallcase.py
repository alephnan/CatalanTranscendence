"""Exact small determinants of Litsey's moving-pole construction and their p-adic content.

For an actual matrix size this module builds L(X) of Section 2.2 of hexagon:2612.00901v1,
computes P(X) = det L(X) in Q[X] exactly, and compares the Gauss valuation v_p(P) with the
lower bound of Theorem 4.1(i)-(ii) evaluated on the actual residue classes modulo p.
It tests the source's divisibility law at small sizes; it proves nothing about large r.
Standard library only.
"""
from fractions import Fraction as F
from math import gcd

from content import class_kernels, best_bounds


def det_exact(rows):
    """Determinant of a square matrix of Fractions (row scaling + Bareiss elimination)."""
    n = len(rows)
    scale = 1
    m = []
    for row in rows:
        den = 1
        for v in row:
            den = den * v.denominator // gcd(den, v.denominator)
        scale *= den
        m.append([int(v * den) for v in row])
    sign, prev = 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if m[i][k] != 0), None)
            if swap is None:
                return F(0)
            m[k], m[swap] = m[swap], m[k]
            sign = -sign
        pivot = m[k][k]
        for i in range(k + 1, n):
            mik = m[i][k]
            row_i, row_k = m[i], m[k]
            for j in range(k + 1, n):
                row_i[j] = (row_i[j] * pivot - mik * row_k[j]) // prev
        prev = pivot
    return F(sign * m[n - 1][n - 1], scale)


def nodes(r, m):
    rows = list(range(r)) + [r + 2 * i for i in range(m)]
    cols = list(range(r)) + [r + 2 * i + 1 for i in range(m)]
    return rows, cols


def f_and_e(poles, r, m):
    """f(t) and e(t) of (2.3) for simple poles (a, c, G) with integer shifts G."""
    top = r + 2 * m
    f = [F(0)] * (top + 1)
    for t in range(1, top + 1):
        f[t] = f[t - 1] + sum(F(c) / (t - 1 + a + G) for a, c, G in poles)
    e = [sum(F(c) * sum(1 / (a + k) ** 2 for k in range(G + t)) for a, c, G in poles)
         for t in range(top + 1)]
    return f, e


def determinant_polynomial(poles, r, m):
    """Coefficients (ascending) of P(X) = det L(X); deg P <= r."""
    rows, cols = nodes(r, m)
    f, e = f_and_e(poles, r, m)
    xs = list(range(r + 1))
    ys = []
    for x in xs:
        ys.append(det_exact([[(F(x) - e[t]) if t == u else (f[u] - f[t]) / (u - t)
                              for u in cols] for t in rows]))
    coef = ys[:]                                   # Newton divided differences
    for j in range(1, len(xs)):
        for i in range(len(xs) - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - j])
    poly = [F(0)]
    for i in range(len(xs) - 1, -1, -1):
        new = [F(0)] * (len(poly) + 1)
        for k, c in enumerate(poly):
            new[k + 1] += c
            new[k] -= c * xs[i]
        new[0] += coef[i]
        poly = new
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def valuation(q, p):
    v, n, d = 0, q.numerator, q.denominator
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def gauss_valuation(poly, p):
    return min(valuation(c, p) for c in poly if c != 0)


def theta(a, p):
    return next(F(B, a.denominator) for B in range(1, a.denominator + 1)
                if (p * B - a.numerator) % a.denominator == 0)


def kernel_bound(poles, r, m, p):
    """(bound of Theorem 4.1, maximizing candidate, bound (i) alone) for I empty."""
    rows, cols = nodes(r, m)
    top = r + 2 * m
    V, E = {}, {}
    for t in range(top):
        v = e = F(0)
        for a, c, G in poles:
            th = theta(a, p)
            while p * th < a + G + t:
                e += F(c) / th ** 2
                if p * th >= a + G:
                    v += F(c) / th
                th += 1
        V[t], E[t] = v, e
    per_class = []
    for w in range(p):
        members = [t for t in range(top) if t % p == w]
        if not members:
            continue
        index = {t: k for k, t in enumerate(members)}
        cls_rows = [index[t] for t in rows if t % p == w]
        cls_cols = [index[t] for t in cols if t % p == w]
        if cls_rows or cls_cols:
            per_class.append((1,) + class_kernels(cls_rows, cls_cols,
                                                  [V[t] for t in members], [E[t] for t in members]))
    sums = best_bounds(per_class)
    key = max(sums, key=lambda k: sums[k])
    n_size = r + m
    return int(-2 * n_size + sums[key]), key, int(-2 * n_size + sums[("i", "right")])


def primes_between(lo, hi):
    return [n for n in range(max(lo, 2), hi + 1)
            if all(n % d for d in range(2, int(n ** 0.5) + 1))]


def largest_numerator(poles, r, m):
    top = r + 2 * m
    return max(a.numerator + a.denominator * (G + top - 1) for a, c, G in poles)


def primitive_scaling(poly):
    """(den, g): den is the least common denominator of the coefficients and g the content of
    den * poly, so (den / g) * poly is the primitive integer polynomial."""
    den = 1
    for c in poly:
        den = den * c.denominator // gcd(den, c.denominator)
    g = 0
    for c in poly:
        g = gcd(g, int(c * den))
    return den, g


def evaluate(poly, x):
    value = F(0)
    for c in reversed(poly):
        value = value * x + c
    return value


def _atan_inverse(n, scale):
    """scale * arctan(1/n) by the alternating series in integer arithmetic."""
    total, term, k, n2 = 0, scale // n, 0, n * n
    while term:
        total += term // (2 * k + 1) if k % 2 == 0 else -(term // (2 * k + 1))
        term //= n2
        k += 1
    return total


def pi_and_catalan(digits):
    """(pi, G) as Fractions with absolute error far below 10**-digits.

    pi by Machin's formula; G = (pi/8) log(2 + sqrt 3) + (3/8) sum_{n>=0} 1/((2n+1)^2 binom(2n,n)).
    """
    from decimal import Decimal, getcontext
    guard = digits + 40
    scale = 10 ** guard
    pi = F(16 * _atan_inverse(5, scale) - 4 * _atan_inverse(239, scale), scale)
    getcontext().prec = guard + 10
    log_term = F((Decimal(2) + Decimal(3).sqrt()).ln())
    series, term, n = 0, scale, 0                    # term = scale / binom(2n, n)
    while term:
        series += term // (2 * n + 1) ** 2
        term = term * (n + 1) // (2 * (2 * n + 1))
        n += 1
    return pi, pi / 8 * log_term + F(3, 8) * F(series, scale)

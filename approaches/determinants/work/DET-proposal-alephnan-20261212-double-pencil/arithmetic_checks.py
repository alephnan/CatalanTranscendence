"""Finite tests of (A1) and (A2) on full matrices and deleted minors."""

from fractions import Fraction as Q
from math import comb

from arithmetic import pole


def arrays(H):
    # The two rational arrays from (R1) at x=0. The x term vanishes mod p^2
    # after scaling the moments by p^2.
    m = [Q(2 << i, (i + 1) * comb(i, i // 2)) if i % 2 == 0 else Q(0) for i in range(H)]
    a, b = [Q(0), Q(2)], [Q(0), Q(0)]
    for j in range(2, H):
        a.append(((j - 1) * a[j - 2] + m[j - 2] + m[j - 1]) / j)
        b.append(((j - 2) * b[j - 2] + Q(2, j - 1)) / (j - 1))
    M = [b]
    Z = [[Q(0)] + [sum(Q(1, k) for k in range(1, j + 1)) / j for j in range(1, H)]]
    for i in range(1, H):
        M.append([a[i]] + [M[i - 1][j - 1] - m[i - 1] / j for j in range(1, H)])
        Z.append([Z[0][i]] + [Z[i - 1][j - 1] - Q(1, i * j) for j in range(1, H)])
    return M, Z


def scaled(N, p, sign, M, Z):
    b, A, L, H = 6 * N, 12 * N, 46 * N, 55 * N
    assert 4 * H < p * p and p <= H
    mod = p * p

    def rem(x):
        return x.numerator * pow(x.denominator, -1, mod) % mod

    c = [rem(Q(comb(i, i // 2), 2**i)) if i % 2 == 0 else 0 for i in range(H)]
    kappa = rem(Q(4 * sign, 3))
    P, D = [], []
    for i in range(A, H):
        W = [kappa * c[i - j] if j <= i else c[j - i - 1] for j in range(b, L)]
        P.append([rem(mod * v) for v in M[i][b:L]] + W)
        D.append([rem(Q(-3 * mod, 2) * v) for v in Z[i][b:L]]
                 + [-int(j == i) for j in range(b, L)])

    def difference(rows, order):
        for _ in range(order):
            rows = [[(x - y) % mod for x, y in zip(r, s)] for r, s in zip(rows, rows[1:])]
        return rows

    return difference(P, 4 * N) + difference(D, 2 * N)


def defects(rows, p):
    # Clear unit pivots modulo p^2, then divide the remaining rows by p.
    # Record the numbers of invariant factors divisible by p and by p^2.
    assert all(len(row) == len(rows) for row in rows)
    counts = []
    for mod in (p * p, p):
        for j in range(len(rows[0]) if rows else 0):
            i = next((i for i, r in enumerate(rows) if r[j] % p), None)
            if i is None:
                continue
            pivot = rows.pop(i)
            inv = pow(pivot[j], -1, mod)
            pivot = [x * inv % mod for x in pivot]
            for k, r in enumerate(rows):
                if r[j]:
                    rows[k] = [(x - r[j] * y) % mod for x, y in zip(r, pivot)]
        assert all(x % p == 0 for r in rows for x in r)
        counts.append(len(rows))
        rows = [[x // p for x in r] for r in rows]
    return counts


def expected(N, p, sign):
    first, second, pairs = (N * u for u in pole(Q(p, N)))
    assert all(v.denominator == 1 for v in (first, second, pairs))
    s = (p - 1) // 2
    if (-1)**s == sign:
        first += pairs
    d = [0] * p
    for i in range(12 * N, 55 * N):
        d[i % p] += 1
    for j in range(6 * N, 46 * N):
        d[j % p] -= 1
    residual = (4*N+s, s, 2*N)
    used = sum(v//p for v in residual)
    remains = sorted((v % p for v in residual), reverse=True)
    for t in range(4):
        lower = sum(max(0, 2*v + 1 - used - t) for v in d)
        lower -= 1 + sum(remains[t:])
        first = max(first, lower)
    return first, second


def deletions(N, e):
    """Dispersed indices and the opposite pair of boundaries in (R1)."""
    dispersed = {6 * N * i for i in range(e)}
    yield dispersed, {40 * N - 1 - i for i in dispersed}
    if e:
        yield set(range(39 * N - e, 39 * N)), set(range(e))


def valuation(value, p):
    assert value
    power = 0
    while value % p == 0:
        power += 1
        value //= p
    return power


def exact_specializations(primes):
    # finite.py uses arrays() above. Import its exact determinant routines
    # here so both scripts can still be run directly.
    from finite import matrix, scale

    full = deleted = comparisons = 0
    for sign in (-1, 1):
        raw, _ = matrix(40, 6, 6, 3, 1, sign)
        width = len(raw)
        for e in (0, 1, 6):
            for pattern, (omit_rows, omit_cols) in enumerate(deletions(1, e)):
                keep = [j for j in range(width) if j not in omit_cols]
                # The rational intercept and slope use the same column set.
                paired = keep + [width + j for j in keep]
                minor = [[row[j] for j in paired] for i, row in enumerate(raw)
                         if i not in omit_rows]
                denominator, evaluate = scale(minor)
                points = (-2, 3) if e == 0 else ((-2, 3)[pattern],)
                for x in points:
                    value = Q(evaluate(x), denominator)
                    assert value, (sign, e, pattern, x)
                    for p in primes:
                        first, second = expected(1, p, sign)
                        order = valuation(value.numerator, p) - valuation(value.denominator, p)
                        # Scaling the 40-e surviving moment columns adds two
                        # powers of p per column. This uses the full valuation.
                        assert order + 2 * (40 - e) >= max(0, first - e) + max(0, second - e), (
                            sign, e, pattern, x, p, order)
                        comparisons += 1
                    full += e == 0
                    deleted += e != 0
    print("Exact tests at x=-2,3:", full, "full determinants and", deleted,
          "deleted minors,", comparisons, "prime valuation checks")


def run():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    first_primes = (17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
    cases = ((1, first_primes), (2, (23, 31, 43, 53, 67, 79, 97)),
             (3, (29, 73, 79, 83, 137, 163)))
    full = deleted = 0
    for N, primes in cases:
        arrays_N = arrays(55 * N)
        for p in primes:
            for sign in (-1, 1):
                rows = scaled(N, p, sign, *arrays_N)
                first, second = expected(N, p, sign)
                for e in range(7):
                    for omit_rows, omit_cols in deletions(N, e):
                        minor = [[entry for j, entry in enumerate(row) if j not in omit_cols]
                                 for i, row in enumerate(rows) if i not in omit_rows]
                        assert len(minor) == 80 * N - e
                        a, b = defects(minor, p)
                        assert a >= first - e, (N, p, sign, omit_rows, omit_cols)
                        assert a + b >= max(0, first - e) + max(0, second - e), (
                            N, p, sign, omit_rows, omit_cols)
                        full += e == 0
                        deleted += e != 0
    print("Arithmetic tests at x=0:", full, "full matrices and", deleted, "deleted minors")
    exact_specializations(first_primes)


if __name__ == "__main__":
    run()

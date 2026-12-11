"""Exact finite checks of proof.md and transfer.md. Python 3.10+."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, lgamma, log, prod


def rates():
    d = F(211, 4)
    gap = F("6519.75127") - F("6461.151039")
    threshold = d * F("265.483") / gap
    assert 0 < threshold < F("238.9791")
    print(f"Control D - Lambda = {gap}, threshold = {threshold} < 238.9791")
    print("N       dyadic change    coefficient clearing")
    for size in [4000, 16000, 64000]:
        n, b, cap = 58 * size, 35 * size // 4, 315 * size // 4

        def dyadic(m):
            return F((m + cap - b) ** 2, 8) - F(m**2, 2)

        delta = dyadic(n - 2) - dyadic(n)
        assert delta == F(2 * (3 * n - cap + b), 4) - F(12, 8)
        cost = lgamma(int(d * size) + 1) / size**2
        print(f"{size:5}   {delta * log(2) / size**2:.5f}          {cost:.5f}")


def reduce_rows(matrix):
    """Exact elimination. The product is the determinant on full-rank squares."""
    rows = [[F(c) for c in row] for row in matrix]
    rank, scale = 0, F(1)
    for j in range(len(rows[0]) if rows else 0):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        if pivot != rank:
            rows[pivot], rows[rank] = rows[rank], rows[pivot]
            scale *= -1
        a = rows[rank][j]
        scale *= a
        rows[rank] = [x / a for x in rows[rank]]
        for i, row in enumerate(rows):
            if i != rank and row[j]:
                rows[i] = [x - row[j] * y for x, y in zip(row, rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank, scale, rows


def det(square):
    rank, scale, _ = reduce_rows(square)
    return scale if rank == len(square) else F(0)


def convolve(left, right):
    out = [F(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                out[i + j] += a * b
    return out


def chebyshev(degree, first=True):
    """Ascending monomial coefficients of T or U."""
    x, y = [1], [0, 1 if first else 2]
    for _ in range(degree):
        out = [0] + [2 * c for c in y]
        for i, c in enumerate(x):
            out[i] -= c
        x, y = y, out
    return x


def binomial(k):
    return [(-1)**i * comb(k, i) for i in range(k + 1)]


def dot(a, b):
    assert len(a) == len(b)
    return sum((x * y for x, y in zip(a, b) if x and y), F(0))


def pencil(n, b, q, g, h, x):
    """Build (3) for the square matrix. Independently test (2) and (4)."""
    length = n + b + q
    center, cap, start = length + g, length + g + h, b + q + 2 * g
    size = max(2, cap, length)
    m, a, c = [F(2), F(0)], [4 * x, F(2)], [4 * x, F(0)]
    harms, squares = [F(0)], [F(0)]
    for i in range(1, size):
        harms.append(harms[-1] + F(1, i))
        squares.append(squares[-1] + F(1, i**2))
        if i >= 2:
            m.append(F(i, i + 1) * m[i - 2])
            a.append(((i - 1) * a[i - 2] + m[i - 2] + m[i - 1]) / i)
            c.append(((i - 2) * c[i - 2] + F(2, i - 1)) / (i - 1))
    moments = [c]
    for i in range(1, cap):
        moments.append([a[i]] + [moments[i - 1][j - 1] - m[i - 1] / j
                                  for j in range(1, size)])
    zeta = [[-squares[i] if i == j else (harms[i] - harms[j]) / (i - j)
             for j in range(size)] for i in range(cap)]
    z_series = [F(0)] + [harms[i] / i for i in range(1, size)]
    logarithm = [F(0)] + [F(-1, i) for i in range(1, size)]
    y_series = [F(comb(i - 1, i // 2), 2**(i - 1)) if i % 2 else 0
                for i in range(length)]
    rows = []
    for r in range(n):
        d = abs(r - g)
        p = convolve([0] * (center - 1 - d) + chebyshev(d)[::-1], binomial(h))
        if d:
            u = [0] * (center - d) + chebyshev(d - 1, first=False)[::-1]
            sign = F(3, 2) if r < g else F(-3, 2)
            companion = [sign * v for v in convolve(u, binomial(h))]
        else:
            companion = [0] * cap
        assert len(p) == len(companion) == cap
        assert not any(p[:start]) and not any(companion[:start + 1])
        assert all(3 * v + 2 * companion[j] == 0
                   for j, v in enumerate(convolve(p, y_series)[:length]))
        raw = [dot(p, col) + dot(companion, zcol)
               for col, zcol in zip(zip(*moments), zip(*zeta))]
        poly_r, poly_s = [F(0)] * size, [F(0)] * size
        for i in range(1, cap):
            for j in range(i):
                t = i - j
                poly_r[j] += p[i] * m[t - 1] + companion[i] * F(1, t)
                poly_s[j] += p[i] * a[t] + companion[i] * z_series[t]
        assert raw == [sum(parts) for parts in zip(
            poly_s, convolve(poly_r, logarithm), convolve(companion, z_series),
            convolve(p, c))]
        eqs = [dot(binomial(q), raw[j:j + q + 1]) for j in range(b, length - q)]
        assert eqs == [(-1)**q * v for v in convolve(binomial(q), raw)[b + q:length]]
        rows.append(eqs)
    return rows


def transform(rows, g):
    out = [r[:] for r in rows]
    for i in range(g):
        out[i] = [a - b for a, b in zip(rows[i], rows[2 * g - i])]
    return out


def check_pencils():
    count = 0
    for n in (1, 2, 3, 5, 8, 11):
        for b, q, g, h in product((0, 2), (0, 1, 3), sorted({0, (n - 1)//2}), (0, 2)):
            pure = None
            for x in (F(0), F(-3, 7), F(8, 5)):
                rows = transform(pencil(n, b, q, g, h, x), g)
                if pure is None:
                    pure = rows[:g]
                assert rows[:g] == pure
                assert det([r[:g] for r in rows[:g]])
                assert reduce_rows(rows)[0] >= n - 2
                count += 1
    assert pencil(1, 0, 0, 0, 0, F(0))[0][0] == 0 and det([]) == 1
    print(f"Exact pencils checked = {count}, including the singular one-row pencil")


def check_wronskians():
    """Two singular inputs at n=2 with explicit left kernel and nonzero W."""
    for x, u, v in [(F(0), 3, 4), (F(7, 8), -1, 1)]:
        rows = pencil(2, 0, 0, 0, 0, x)
        assert all(dot([u, v], col) == 0 for col in zip(*rows))
        # P = v + u*z, B = -3*v*z/2, R = S = 2*u - 3*v/2, T = 0.
        value = 2 * u - F(3 * v, 2)
        chain = [[[value, 0], [value, 0], [0, F(-3 * v, 2)], [v, u]]]
        for _ in range(3):
            row = chain[-1]
            new = []
            for poly in row:
                derivative = [i * c for i, c in enumerate(poly)][1:]
                new.append(convolve([0, 1, 0, -1], derivative))
            for j, (_, b, c, d) in enumerate(zip(*row)):
                new[0][j] -= 4 * x * d
                new[0][j+1] -= b
                new[0][j+2] -= b
                new[1][j+1] -= 2 * d
                new[1][j] -= c
                new[1][j+1] -= c
                new[3][j] += d
            chain.append(new)
        w = [F(0)] * 17
        for perm in permutations(range(4)):
            inversions = sum(y > z for i, y in enumerate(perm) for z in perm[i+1:])
            term = [(-1)**inversions]
            for row, j in zip(chain, perm):
                term = convolve(term, row[j])
            w = [a + b for a, b in zip(w, term)]
        assert any(w) and not any(w[:5]) and not any(w[12:])
        for k in range(3):
            assert sum(c * comb(i, k) * (-1)**(i-k)
                       for i, c in enumerate(w) if i >= k) == 0
        print(f"Singular n=2, x={x}, W coefficients = {','.join(map(str, w[:12]))}")


def check_extraction():
    """All row and column choices of (9), with a three-atom displacement."""
    n, g = 8, 2
    matrix = [r[:n] for r in pencil(n, 1, 2, g, 1, F(3, 7))]
    indices = range(n)
    unit = [[F(i == j) for j in indices] for i in indices]
    full = det(matrix)
    assert full
    _, _, augmented = reduce_rows([r + eye for r, eye in zip(matrix, unit)])
    inverse = [r[n:] for r in augmented]
    assert [r[:n] for r in augmented] == unit
    atoms, weights = [F(-1, 3), F(1, 5), F(2, 3)], [F(3), F(-2), F(1, 2)]
    powers = [[z**j for j in indices] for z in atoms]
    chebs = [[dot(chebyshev(abs(i-g)), row[:abs(i-g)+1]) for i in indices]
             for row in powers]
    updated = transform([[matrix[i][j] + sum(w * t[i] * v[j]
                          for w, t, v in zip(weights, chebs, powers))
                          for j in indices] for i in indices], g)
    # The coefficient at Chebyshev degree i-g in t is supported at i and 2g-i.
    frequencies = {i: [F(abs(r-g) == i-g) for r in indices] for i in range(g, n)}
    count = 0
    for k in range(3):
        for deleted in combinations(range(g, n), k):
            for omitted in combinations(indices, k):
                direct = det([[updated[i][j] for j in indices if j not in omitted]
                              for i in indices if i not in deleted])
                total = F(0)
                for p in range(min(len(atoms), n-k) + 1):
                    for chosen in combinations(range(len(atoms)), p):
                        left = [powers[a] for a in chosen] + [unit[j] for j in omitted]
                        right = [chebs[a] for a in chosen] + [frequencies[i] for i in deleted]
                        solved = [[dot(row, col) for row in inverse] for col in right]
                        paired = [[dot(row, col) for col in solved] for row in left]
                        total += det(paired) * prod(weights[a] for a in chosen)
                assert full * total == (-1)**(sum(deleted) + sum(omitted)) * direct
                count += 1
    print(f"Signed minor identities for three atoms = {count} (all k = 0 through 2)")


if __name__ == "__main__":
    rates()
    check_pencils()
    check_wronskians()
    check_extraction()

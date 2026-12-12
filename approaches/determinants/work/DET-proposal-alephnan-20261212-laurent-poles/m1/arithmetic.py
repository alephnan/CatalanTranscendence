"""Integrate the filtered first-digit bounds with a pole at the negative endpoint."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, product


@cache
def atoms(dim, order, plus):
    """Integer weights for the five gaps and four degree bounds, in that order."""
    rows = [7]
    for j in order:
        rows.append(rows[-1] ^ (8, 1, 6, 48)[j])
    cov = [(1 << (6 + i)) for i in range(4)]
    prefix = [0]
    for j in plus:
        prefix.append(prefix[-1] | cov[j])
    Y = [p | m for p in prefix for m in [0, cov[3]]]
    pool = {(0,) * 9}

    def rank(a):
        return min(a.bit_count(), dim)

    def meet(a, b):
        return rank(a) + rank(b) - rank(a | b)

    def row(r, ca, cl, cm):
        w = [
            -4 - r + cl[3] + cm + max(dim - a.bit_count(), 0) + c
            for a, c in zip(rows, ca)
        ]
        e = [1, 1, 1, 1 - cm]
        for j, k in enumerate(plus):
            e[k] -= cl[j + 1] - cl[j]
        pool.add(tuple(w + e))

    row(0, [0] * 5, [0] * 4, 0)
    if dim >= 4:
        for x, y in product(range(64), Y):
            u = x | y
            row(
                rank(u),
                [meet(u, a) for a in rows],
                [meet(u, p) for p in prefix],
                meet(u, cov[3]),
            )
            s = meet(x, y)
            if s:
                ca = [max(0, min(s, meet(x, a) + rank(y) - dim)) for a in rows]
                cl = [meet(x, p & y) for p in prefix]
                cm = meet(x, cov[3] & y)
                for r in range(1, s + 1):
                    row(
                        r,
                        [max(0, r + t - s) for t in ca],
                        [max(0, r + t - s) for t in cl],
                        max(0, r + cm - s),
                    )

    def comb(e, u, caps, weights):
        vec = []
        for a, cap in zip(rows, caps):
            t = dim - a.bit_count() - 4
            vec.append(max(0, t) + cap + e * (t >= 0) - u - e)
        pool.add(tuple(vec + weights + [e]))

    comb(1, 0, [0] * 5, [0] * 3)
    for e in [0, 1]:
        size = dim - 1 + e
        free = [63 ^ a for a in rows]
        gap = 9 - size

        def g(k, gap=gap):
            return max(k - gap, 0)

        caps = [g(3 + a.bit_count()) - g(a.bit_count()) for a in free]
        comb(e, 3, caps, [1] * 3)
        for count in range(1, 4):
            # Among subsets of this size the best minimum lies in the last
            # count entries. The best maximum lies in the first count entries.
            lo, hi = plus[-count], plus[count - 1]
            for x in range(64):
                if x.bit_count() + count > gap:
                    c = [int(x & a == 0 or z == 3) for a, z in zip(rows, caps)]
                    comb(e, 1, c, [int(j == lo) for j in range(3)])
                if x.bit_count() + count > size:
                    c = [z - int(z > 0 and x & a != x) for a, z in zip(rows, caps)]
                    comb(e, 2, c, [int(j != hi) for j in range(3)])
    return sorted(pool)


def data(design):
    n, b, q, g, h, stride = design
    return n, b, q, g, h, stride, b + q + 2 * g, n + b + q, n + b + q + g + h


def pieces(design, low, high, k, w):
    _, b, q, _, h, _, a, length, cap = data(design)
    cuts = (b, a, length, cap)
    rates = {
        q,
        2 * w,
        h - k,
        2 * (h + k + w),
        2 * (q + h + k + w),
        q + h - k,
        abs(4 * k + 2 * w),
        *cuts,
        *(abs(u - v) for u, v in combinations(cuts, 2)),
    }
    cells = {low, high}
    for t in rates:
        for j in range(t // high + 1, t // low + 1):
            cells.add(F(t, j))
    pts = sorted(cells)
    return pairwise(pts)


def lines(design, center, kappa, w):
    _, b, q, _, h, _, a, length, cap = data(design)
    nums = (b, a, length, cap, q, h - kappa, h + kappa + w)
    shifts = [2 * (v // center) for v in nums]
    shifts[-1] = 2 * ((2 * (h + kappa + w) + center) // (2 * center)) - 1
    i, j, k, m, r, s, t = shifts
    # Q = t P E (1+t^p)^sigma.  Away from breakpoints sigma = ceil(w/z - 1/2).
    sigma = -((center - 2 * w) // (2 * center))
    assert sigma >= 0
    dim = 5 + sigma + (2 * m - j - 2 * k + i + r - s - t - 1) // 2
    assert 1 <= dim <= 9
    c, d = center.numerator, center.denominator
    z = [2 * v * d - shift * c for v, shift in zip(nums, shifts)]
    order = tuple(sorted(range(4), key=z.__getitem__))
    bounds = [z[4], 2 * c - z[6], 2 * c - z[5]]
    assert len(set(bounds)) == 3 and len(set(z[:4])) == 4
    plus = tuple(sorted(range(3), key=bounds.__getitem__))
    indices = [0] + [2 * nums[i] for i in order] + [0]
    coeffs = [0] + [-shifts[i] for i in order] + [2]
    constant = [v - u for u, v in pairwise(indices)] + [
        2 * q,
        -2 * (h + kappa + w),
        -2 * (h - kappa),
        2 * w,
    ]
    linear = [v - u for u, v in pairwise(coeffs)] + [-r, 2 + t, 2 + s, 1 - 2 * sigma]
    for atom in atoms(dim, order, plus):
        yield (
            sum(x * y for x, y in zip(atom, constant)),
            sum(x * y for x, y in zip(atom, linear)),
        )


def integrate(design, stop=1, kappa=0, w=0):
    """Integrate the upper envelope of the valid lower bounds, omit the tail."""
    n, _, q, g, h, stride, _, _, _ = data(design)
    total = F(0)
    top = min(F(n), F(n + q - g + h, 2))
    low = F(stride, stop)
    assert 0 < low < top and w >= 0 and abs(kappa) <= g
    assert h - kappa >= 0 and h + kappa + w >= 0
    count = 0
    for left, right in pieces(design, low, top, kappa, w):
        by_slope = {}
        for c, d in lines(design, (left + right) / 2, kappa, w):
            by_slope[d] = max(c, by_slope.get(d, c))
        hull = []
        for d, c in sorted(by_slope.items()):
            while hull:
                x, u, v = hull[-1]
                at = F(u - c, d - v)
                if at > x:
                    break
                hull.pop()
            hull.append((at if hull else left, c, d))
        for (x, u, v), (y, _, _) in zip(hull, hull[1:] + [(right, 0, 0)]):
            if x < right:
                y = min(y, right)
                # Lines are twice the valuation improvement in integer units.
                total += (y - x) * (2 * u + v * (x + y)) / 4
                count += 1
    return total / stride**2, count


def pole_cost(design):
    """Track each branch of the pole-count formula exactly."""
    n, b, q, _, _, stride, a, length, cap = data(design)

    def quad(left, right):
        center = (left + right) / 2
        splits = set()

        def choose(first, second, sign):
            x, y = first
            u, v = second
            if y != v:
                t = F(u - x, y - v)
                if left < t < right:
                    splits.add(t)
            return first if sign * ((x - u) + (y - v) * center) >= 0 else second

        def pos(x):
            return choose(x, (0, 0), 1)

        def sub(x, y):
            return (x[0] - y[0], x[1] - y[1])

        def plus(x, y):
            return (x[0] + y[0], x[1] + y[1])

        k, j = (length, -1), (cap, -1)
        if 2 * center < cap:
            U = choose(choose((0, 1), k, -1), (a, 0), -1)
            V = choose((b, 0), (cap, -2), 1)
            loss = sub((2 * n, 0), pos(sub(sub(U, V), (q, 0))))
        else:
            t = pos(sub(choose((a, 0), k, -1), (b, 0)))
            e = pos(sub(choose((b, 0), j, -1), pos(k)))
            r = sub(plus(pos(k), pos(sub(j, (b, 0)))), t)
            loss = choose(
                choose((2 * n, 0), plus((n, 0), r), -1),
                plus(plus(r, r), plus(t, e)),
                -1,
            )
        if splits:
            x = min(splits)
            return quad(left, x) + quad(x, right)
        return (right - left) * (loss[0] + center * loss[1])

    half = F(cap, 2)
    return (quad(F(0), half) + quad(half, F(cap))) / stride**2


def dyadic(design, kappa=None):
    n, b, _, g, _, stride, _, _, cap = data(design)
    if kappa is None:
        # Chebyshev normalization, used only in the controls.
        return F((n + cap - b) ** 2 - 4 * n * n, 8 * stride**2)
    d = n - g - kappa
    return F((n + cap - b - 2 * kappa) ** 2 - 8 * d * (g - kappa), 8 * stride**2)


BASE = (232, 35, 12, 21, 15, 4)
SHAPE = (56, 7, 2, 6, -1, 1)
KAPPA = -4
POLE_ORDER = 9

"""Exact content constant of a simple-pole configuration in Litsey's moving-pole construction.

Source: S. Litsey, "Loewner determinants with moving poles and irrationality measures",
hexagon:2612.00901v1 (9 December 2026).  This module evaluates formula (4.5) of Theorem 4.6,

    Lambda = h (1 + alpha) x_* - (1/phi(Q)) * sum_iota  integral_{x_*}^{x_max} kappa_iota(x) dx,

with h = 2, following the recipe of Appendix B.1: kappa_iota(x) is the largest of the bounds of
Theorem 4.1(i) and 4.1(ii), divided by r, capped at zero, and x_* = max(alpha, max_a q_a g_a).

Conventions (Sections 2.1, 4.1, 4.4 of the source).  A configuration has simple poles
(a, c_a, g_a): a in Q cap (0,1], weight c_a, speed g_a, and a ratio alpha.  For a prime p = x r in
the class iota modulo Q = lcm(2, denominators of the a), theta_a is the fraction B/q in (0,1] with
p B = A (mod q) for a = A/q.  In the scaled node variable y = t/r:

  * nodes of a residue class modulo p are y0, y0 + x, y0 + 2x, ... below b = 1 + 2 alpha;
    a node below 1 is common (a row and a column); the later ones alternate row / column;
  * the pole (a, n) sits at  x (theta_a + n) - g_a;
  * V(y) adds c_a / theta over the poles at positions in [0, y);
  * E(y) adds c_a / theta^2 over all poles at positions below y (negative positions included);
  * the block of a class has entries (V(u) - V(t)) / (k_u - k_t) off the diagonal and -E(t) on
    the diagonal of a common node, where k is the index of the node inside the class.

Everything is exact (fractions.Fraction).  Standard library only.
"""
from fractions import Fraction as F
from math import gcd, floor

ALL = "ALL"      # every lambda in P^1 keeps the whole kernel
INF = "INF"      # lambda = infinity keeps the whole kernel


def lcm(a, b):
    return a * b // gcd(a, b)


def kernel_basis(mat, nrows, ncols):
    """Basis of the right kernel over Q of a matrix given as a list of rows."""
    m = [row[:] for row in mat]
    pivots = []
    r = 0
    for c in range(ncols):
        if r >= nrows:
            break
        pr = None
        for i in range(r, nrows):
            if m[i][c] != 0:
                pr = i
                break
        if pr is None:
            continue
        m[r], m[pr] = m[pr], m[r]
        inv = 1 / m[r][c]
        m[r] = [v * inv for v in m[r]]
        for i in range(nrows):
            if i != r and m[i][c] != 0:
                fct = m[i][c]
                m[i] = [a - fct * b for a, b in zip(m[i], m[r])]
        pivots.append(c)
        r += 1
    basis = []
    for fc in range(ncols):
        if fc in pivots:
            continue
        v = [F(0)] * ncols
        v[fc] = F(1)
        for i, pc in enumerate(pivots):
            v[pc] = -m[i][fc]
        basis.append(v)
    return basis


def special_lambda(basis, values):
    """(dim K, tag).  K(lambda) = {x in K : sum (V - lambda) x = 0} equals K exactly when
    lambda matches the tag: ALL (every lambda), INF, one rational number, or None (no lambda).
    Otherwise dim K(lambda) = dim K - 1."""
    n = len(basis)
    if n == 0:
        return 0, ALL
    a = [sum(v * x for v, x in zip(values, k)) for k in basis]
    b = [sum(k) for k in basis]
    if all(x == 0 for x in b):
        return n, (ALL if all(x == 0 for x in a) else INF)
    lam = next(ai / bi for ai, bi in zip(a, b) if bi != 0)
    if all(ai == lam * bi for ai, bi in zip(a, b)):
        return n, lam
    return n, None


def class_kernels(rows, cols, V, E):
    """Kernel data (dim K, tag K, dim K', tag K') of one block; rows/cols are node indices."""
    mat = [[(-E[t] if t == u else (V[u] - V[t]) / (u - t)) for u in cols] for t in rows]
    if rows and cols:
        right = kernel_basis(mat, len(rows), len(cols))
        transposed = [[mat[i][j] for i in range(len(rows))] for j in range(len(cols))]
        left = kernel_basis(transposed, len(cols), len(rows))
    else:
        unit = lambda n: [[F(1) if i == j else F(0) for i in range(n)] for j in range(n)]
        right = unit(len(cols)) if cols else []
        left = unit(len(rows)) if rows else []
    dk, tk = special_lambda(right, [V[u] for u in cols])
    dkp, tkp = special_lambda(left, [V[t] for t in rows])
    return dk, tk, dkp, tkp


def best_bounds(per_class):
    """per_class: list of (weight, dimK, tagK, dimK', tagK').  Returns the dictionary of the
    candidate kernel sums: Theorem 4.1(i) and, for each candidate lambda, Theorem 4.1(ii)."""
    cands = {F(0), INF, "GENERIC"}
    for _, dk, tk, dkp, tkp in per_class:
        for tag in (tk, tkp):
            if tag not in (ALL, None):
                cands.add(tag)
    out = {}
    for lam in cands:
        tot = F(0)
        for w, dk, tk, dkp, tkp in per_class:
            for dim, tag in ((dk, tk), (dkp, tkp)):
                if dim:
                    full = tag == ALL or (lam != "GENERIC" and tag == lam)
                    tot += w * (dim if full else dim - 1)
        out[("ii", lam)] = tot
    out[("i", "right")] = sum((w * dk for w, dk, _, _, _ in per_class), F(0))
    return out


class Configuration:
    """Simple-pole configuration: poles = [(a, weight, speed), ...], ratio alpha."""

    def __init__(self, poles, alpha):
        self.poles = [(F(a), F(c), F(g)) for a, c, g in poles]
        self.alpha = F(alpha)
        self.b = 1 + 2 * self.alpha
        q = 2
        for a, _, _ in self.poles:
            q = lcm(q, a.denominator)
        self.Q = q
        self.units = [i for i in range(1, q) if gcd(i, q) == 1]
        self.x_star = max([self.alpha] + [a.denominator * g for a, _, g in self.poles])

    def thetas(self, iota):
        out = []
        for a, _, _ in self.poles:
            q, num = a.denominator, a.numerator
            out.append(next(F(B, q) for B in range(1, q + 1) if (iota * B - num) % q == 0))
        return out

    def x_max(self):
        return max((self.b + g) / t
                   for iota in self.units
                   for (_, _, g), t in zip(self.poles, self.thetas(iota)))

    def breakpoints(self, iota, lo, hi):
        """All x in (lo, hi) at which two of 0, 1, b, x theta_a - g_a are congruent modulo x."""
        funcs = [(F(0), F(0)), (F(0), F(1)), (F(0), self.b)]
        funcs += [(t, -g) for (_, _, g), t in zip(self.poles, self.thetas(iota))]
        pts = set()
        for i in range(len(funcs)):
            for j in range(i + 1, len(funcs)):
                slope = funcs[i][0] - funcs[j][0]
                shift = funcs[j][1] - funcs[i][1]
                if shift == 0:
                    continue
                v1, v2 = shift / hi, shift / lo
                lo_v, hi_v = min(v1, v2), max(v1, v2)
                for k in range(floor(slope - hi_v), floor(slope - lo_v) + 2):
                    den = slope - k
                    if den != 0 and lo < shift / den < hi:
                        pts.add(shift / den)
        return sorted(pts)

    def poles_at(self, iota, x):
        """[(position, weight, theta)] for every pole below b."""
        out = []
        for (_, c, g), t in zip(self.poles, self.thetas(iota)):
            n = 0
            while x * (t + n) - g < self.b:
                out.append((x * (t + n) - g, c, t + n))
                n += 1
        return out

    def classes_at(self, iota, x):
        """[(length, nodes, V, E)] for each interval of first nodes y0 in (0, x)."""
        polepos = self.poles_at(iota, x)
        cuts = sorted({F(0), F(1) % x, self.b % x} | {pos % x for pos, _, _ in polepos})
        out = []
        for i, cut in enumerate(cuts):
            nxt = cuts[i + 1] if i + 1 < len(cuts) else x
            if nxt == cut:
                continue
            y = (cut + nxt) / 2
            nodes = []
            while y < self.b:
                nodes.append(y)
                y += x
            V, E = [], []
            for y in nodes:
                v = e = F(0)
                for pos, c, t in polepos:
                    if pos < y:
                        e += c / (t * t)
                        if pos >= 0:
                            v += c / t
                V.append(v)
                E.append(e)
            out.append((nxt - cut, nodes, V, E))
        return out

    def kernel_sums(self, iota, x):
        """Candidate kernel sums per unit r at a generic x (not a breakpoint)."""
        per_class = []
        for length, nodes, V, E in self.classes_at(iota, x):
            common = [k for k, y in enumerate(nodes) if y < 1]
            later = [k for k, y in enumerate(nodes) if y >= 1]
            for parity in (0, 1):
                rows = sorted(common + [k for i, k in enumerate(later) if i % 2 == parity])
                cols = sorted(common + [k for i, k in enumerate(later) if i % 2 != parity])
                if rows or cols:
                    per_class.append((length / 2,) + class_kernels(rows, cols, V, E))
        return best_bounds(per_class)

    def kappa_integral(self, iota, lo, hi):
        """Exact integral over (lo, hi) of kappa_iota(x) = min(0, -2(1+alpha) + best kernel sum)."""
        grid = [lo] + self.breakpoints(iota, lo, hi) + [hi]
        base = -2 * (1 + self.alpha)
        total = F(0)
        for s, e in zip(grid[:-1], grid[1:]):
            xa, xb = s + (e - s) / 3, s + 2 * (e - s) / 3
            ta, tb = self.kernel_sums(iota, xa), self.kernel_sums(iota, xb)
            if set(ta) != set(tb):
                raise RuntimeError("candidate sets differ inside an interval")
            lines = []
            for key in ta:
                slope = (tb[key] - ta[key]) / (xb - xa)
                lines.append((base + ta[key] - slope * xa, slope))
            lines.append((F(0), F(0)))                       # the cap kappa <= 0
            pts = {s, e}
            for i in range(len(lines)):
                for j in range(i + 1, len(lines)):
                    ds = lines[i][1] - lines[j][1]
                    if ds != 0:
                        xx = (lines[j][0] - lines[i][0]) / ds
                        if s < xx < e:
                            pts.add(xx)
            pts = sorted(pts)
            for u, v in zip(pts[:-1], pts[1:]):
                mid = (u + v) / 2
                icpt, slope = max(lines[:-1], key=lambda ln: ln[0] + ln[1] * mid)
                if icpt + slope * mid < 0:
                    total += icpt * (v - u) + slope * (v * v - u * u) / 2
        return total

    def content_constant(self):
        """Lambda of formula (4.5), an exact rational number."""
        x_max = self.x_max()
        acc = sum((self.kappa_integral(i, self.x_star, x_max) for i in self.units), F(0))
        return 2 * (1 + self.alpha) * self.x_star - acc / len(self.units)


def three_pole(first, weights, alpha, g_half, g_one):
    """Configuration with poles first, 1/2, 1; speeds 0, g_half, g_one; weights (u, x, y)."""
    u, x, y = weights
    assert F(u) + F(x) + F(y) == 0, "condition (2.1): simple-pole weights sum to zero"
    return Configuration([(first, u, 0), (F(1, 2), x, g_half), (F(1), y, g_one)], alpha)

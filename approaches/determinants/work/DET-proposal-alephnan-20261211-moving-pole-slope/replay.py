"""Exact denominator constants for moving-pole Loewner determinants at conductor four.

Source: S. Litsey, "Loewner determinants with moving poles and irrationality
measures", Hexagon 2612.00901v1 (9 December 2026).  For a configuration with
simple poles this script evaluates the denominator constant Lambda of the
paper's formula (4.5), with kappa the better of the bounds (i) and (ii) of
Theorem 4.1, in exact rational arithmetic.  It then

  A. reproduces 15 exact values of the paper's Table 4,
  B. evaluates the weight (1, -4, 3) on the poles 1/4, 1/2, 1 against the
     decay certificates of the paper's Table 9,
  C. scans further weights,
  D. tries the other speed assignments,
  E. evaluates two-pole sets,
  F. tests the finite divisibility bound on actual determinants for small r.

Standard library only.  Run from the repository root:

    d=approaches/determinants/work/DET-proposal-alephnan-20261211-moving-pole-slope
    python -B "$d/replay.py" --check     # compare with the saved output.txt
    python -B "$d/replay.py" --grid      # exploratory 500-point weight grid (slow)
"""
from fractions import Fraction as Fr
from functools import lru_cache
from math import gcd
from pathlib import Path
import sys

# ---------------------------------------------------------------- linear algebra

def nullspace(M, ncols):
    """Basis of the right kernel of the Fraction matrix M (a list of rows)."""
    M = [row[:] for row in M]
    piv = []
    r = 0
    for c in range(ncols):
        pr = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = 1 / M[r][c]
        M[r] = [v * inv for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [vi - f * vr for vi, vr in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == len(M):
            break
    basis = []
    for fc in [c for c in range(ncols) if c not in piv]:
        v = [Fr(0)] * ncols
        v[fc] = Fr(1)
        for i, pc in enumerate(piv):
            v[pc] = -M[i][fc]
        basis.append(v)
    return basis


def identity(n):
    return [[Fr(int(i == j)) for i in range(n)] for j in range(n)]


def kernel_functionals(B, nrows, ncols, Vrow, Vcol):
    """Kernels of a block and their two linear functionals.

    Returns (fK, fK') where each entry lists, for a basis vector x of the right
    kernel K (resp. left kernel K'), the pair (sum x_u, sum V(u) x_u).
    """
    BT = [[B[i][j] for i in range(nrows)] for j in range(ncols)]
    K = nullspace(B, ncols) if nrows else identity(ncols)
    Kp = nullspace(BT, nrows) if ncols else identity(nrows)
    fK = tuple((sum(x), sum(Vcol[i] * x[i] for i in range(ncols))) for x in K)
    fKp = tuple((sum(y), sum(Vrow[i] * y[i] for i in range(nrows))) for y in Kp)
    return fK, fKp


def full_lambda(f):
    """The lambdas for which the constrained kernel K(lambda) is all of K.

    Returns 'all', or a set with at most one element (a Fraction or 'inf').
    """
    if all(s == 0 and v == 0 for s, v in f):
        return 'all'
    if all(s == 0 for s, v in f):
        return {'inf'}
    lam = next(v / s for s, v in f if s != 0)
    return {lam} if all(v == lam * s for s, v in f) else set()


def dim_at(f, lam):
    """dim K(lambda), from the functional pairs of a basis of K."""
    if not f:
        return 0
    if lam == 'inf':
        cut = any(s != 0 for s, v in f)
    else:
        cut = any(v - lam * s != 0 for s, v in f)
    return len(f) - (1 if cut else 0)

# ------------------------------------------------------- asymptotic constant Lambda

def theta0(a, iota):
    """Least theta in (0, 1] with theta = B/q and iota * B = A (mod q), a = A/q."""
    A, q = a.numerator, a.denominator
    return next(Fr(B, q) for B in range(1, q + 1) if (iota * B - A) % q == 0)


@lru_cache(maxsize=None)
def block_data(types, V, E):
    """Scaled class block: 'c' common node, 'r' row-only node, 'q' column-only node."""
    n = len(types)
    rows = [i for i in range(n) if types[i] in 'cr']
    cols = [i for i in range(n) if types[i] in 'cq']
    B = [[(-E[t] if t == u else (V[u] - V[t]) / (u - t)) for u in cols] for t in rows]
    return kernel_functionals(B, len(rows), len(cols), [V[t] for t in rows], [V[u] for u in cols])


class Config:
    """Simple poles (a, c, g): position a in (0, 1], weight c, speed g; ratio alpha."""

    def __init__(self, poles, alpha):
        self.poles = [(Fr(a), Fr(c), Fr(g)) for a, c, g in poles]
        assert sum(c for a, c, g in self.poles) == 0, 'weights of simple poles must sum to 0'
        self.alpha = Fr(alpha)
        self.b = 1 + 2 * self.alpha
        Q = 2
        for a, c, g in self.poles:
            Q = Q * a.denominator // gcd(Q, a.denominator)
        self.units = [i for i in range(1, Q) if gcd(i, Q) == 1]
        self.xstar = max([self.alpha] + [a.denominator * g for a, c, g in self.poles])

    def thetas(self, iota):
        return [theta0(a, iota) for a, c, g in self.poles]

    def xmax(self, iota):
        return max((self.b + g) / t for (a, c, g), t in zip(self.poles, self.thetas(iota)))

    def bounds_at(self, iota, x):
        """Per unit r^2 log-weight, all bounds on v_p(P_I)/r for primes p ~ x r, p = iota mod Q.

        Residue classes are parametrized by y in [0, x); the nodes of a class sit at
        y, y + x, y + 2x, ... below b = 1 + 2 alpha.  Nodes below 1 are common; above 1
        they alternate between row-only and column-only, both parities being equally frequent.
        """
        b = self.b
        vjump = []   # (position, c / theta): jumps of the cut value V
        ejump = []   # (position, c / theta^2): jumps of the diagonal value E
        for (a, c, g), t0 in zip(self.poles, self.thetas(iota)):
            th = t0
            while x * th - g < b:
                pos = x * th - g
                ejump.append((pos, c / th ** 2))
                if pos >= 0:
                    vjump.append((pos, c / th))
                th += 1
        nmax = int(b / x) + 1
        ys = {Fr(0), x}
        for i in range(nmax + 1):
            for lvl in [Fr(1), b] + [p for p, _ in vjump] + [p for p, _ in ejump]:
                yy = lvl - i * x
                if 0 < yy < x:
                    ys.add(yy)
        ys = sorted(ys)
        pieces = []
        lams = {Fr(0), 'inf'}
        for y0, y1 in zip(ys, ys[1:]):
            pos = []
            yy = (y0 + y1) / 2
            while yy < b:
                pos.append(yy)
                yy += x
            V = tuple(sum((w for p, w in vjump if p < t), Fr(0)) for t in pos)
            E = tuple(sum((w for p, w in ejump if p < t), Fr(0)) for t in pos)
            phases = []
            for s in (0, 1):
                types = tuple('c' if t < 1 else ('r' if (i + s) % 2 == 0 else 'q') for i, t in enumerate(pos))
                fK, fKp = block_data(types, V, E)
                phases.append((fK, fKp))
                for f in (fK, fKp):
                    fl = full_lambda(f)
                    if fl != 'all':
                        lams |= fl
            pieces.append((y1 - y0, phases))
        base = -2 * (1 + self.alpha)
        half = Fr(1, 2)
        out = {'i': base + sum(L * half * sum(len(fK) for fK, fKp in ph) for L, ph in pieces)}
        for lam in lams:
            out[('ii', lam)] = base + sum(
                L * half * sum(dim_at(fK, lam) + dim_at(fKp, lam) for fK, fKp in ph) for L, ph in pieces)
        return out

    def xbreaks(self, iota, lo, hi):
        """Superset of the points where the class structure changes."""
        b = self.b
        cand = {lo, hi}
        kmax = int((b + max(g for a, c, g in self.poles)) / lo) + 3
        for cst in (Fr(1), b, b - 1):
            for k in range(1, kmax + 1):
                cand.add(cst / k)
        allth = []
        for (a, c, g), t0 in zip(self.poles, self.thetas(iota)):
            th = t0
            while lo * th - g < b + 1:
                allth.append((th, g))
                th += 1
        for th, g in allth:
            for L in (Fr(0), Fr(1), b):
                for k in range(-kmax, kmax + 1):
                    if th - k > 0:
                        cand.add((L + g) / (th - k))
        for i, (t1, g1) in enumerate(allth):
            for t2, g2 in allth[i + 1:]:
                if g1 != g2:
                    for k in range(-kmax, kmax + 1):
                        if t1 - t2 - k != 0:
                            cand.add((g1 - g2) / (t1 - t2 - k))
        return sorted(v for v in cand if lo <= v <= hi)

    def integral_kappa(self, iota):
        """Exact integral of kappa_iota = min(0, max of all bounds) over (x_*, x_max)."""
        xs = self.xbreaks(iota, self.xstar, self.xmax(iota))
        total = Fr(0)
        for x0, x1 in zip(xs, xs[1:]):
            xa, xm, xb = x0 + (x1 - x0) / 3, (x0 + x1) / 2, x0 + 2 * (x1 - x0) / 3
            fa, fm, fb = (self.bounds_at(iota, x) for x in (xa, xm, xb))
            lines = set()
            for k in set(fa) & set(fm) & set(fb):
                m = (fb[k] - fa[k]) / (xb - xa)
                c0 = fa[k] - m * xa
                if m * xm + c0 != fm[k]:   # each bound is affine between breakpoints
                    raise RuntimeError('missed breakpoint in (%s, %s)' % (x0, x1))
                lines.add((m, c0))
            total += integrate_min0_max(sorted(lines), x0, x1)
        return total

    def Lambda(self):
        mean = sum(self.integral_kappa(i) for i in self.units) / len(self.units)
        return 2 * (1 + self.alpha) * self.xstar - mean


def integrate_min0_max(lines, x0, x1):
    """Exact integral over [x0, x1] of min(0, max_k (m_k x + c_k))."""
    pts = {x0, x1}
    for i, (m1, c1) in enumerate(lines):
        if m1 != 0 and x0 < -c1 / m1 < x1:
            pts.add(-c1 / m1)
        for m2, c2 in lines[i + 1:]:
            if m1 != m2 and x0 < (c2 - c1) / (m1 - m2) < x1:
                pts.add((c2 - c1) / (m1 - m2))
    pts = sorted(pts)
    f = lambda x: min(Fr(0), max(m * x + c for m, c in lines))
    return sum(((f(u) + f(v)) / 2 * (v - u) for u, v in zip(pts, pts[1:])), Fr(0))

# --------------------------------------------------- finite test on actual determinants

def det(M):
    M = [r[:] for r in M]
    n = len(M)
    d = Fr(1)
    for c in range(n):
        pr = next((i for i in range(c, n) if M[i][c] != 0), None)
        if pr is None:
            return Fr(0)
        if pr != c:
            M[c], M[pr] = M[pr], M[c]
            d = -d
        d *= M[c][c]
        inv = 1 / M[c][c]
        for i in range(c + 1, n):
            if M[i][c] != 0:
                f = M[i][c] * inv
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d


def vp(x, p):
    if x == 0:
        return 10 ** 9
    n, d, v = x.numerator, x.denominator, 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def finite_test(poles, alpha, r):
    """Compare v_p(content of det L(X)) with the finite bounds, for the full matrix (I empty).

    L has rows C + {r + 2k}, columns C + {r + 2k + 1}, C = {0..r-1}, k < m = alpha r;
    L[t][u] = (f(u) - f(t)) / (u - t) off the diagonal and X - e(t) on it.
    Returns a list of (p, actual valuation, bound (i), bound (ii)).
    """
    m = int(alpha * r)
    assert m == alpha * r
    G = [int(g * r) for a, c, g in poles]
    assert all(Ga == g * r for Ga, (a, c, g) in zip(G, poles))
    s = [a + Ga for (a, c, g), Ga in zip(poles, G)]
    nodes = r + 2 * m
    f = [Fr(0)]
    for t in range(nodes):
        f.append(f[-1] + sum(c / (t + sj) for (a, c, g), sj in zip(poles, s)))
    e = [sum(c * sum(Fr(1) / (a + k) ** 2 for k in range(Ga + t)) for (a, c, g), Ga in zip(poles, G))
         for t in range(r)]
    rows = list(range(r)) + [r + 2 * k for k in range(m)]
    cols = list(range(r)) + [r + 2 * k + 1 for k in range(m)]
    # det L(X) has degree <= r; for p > r its content valuation is the least valuation at X = 0..r
    vals = [det([[(X - e[t]) if t == u else (f[u] - f[t]) / (u - t) for u in cols] for t in rows])
            for X in range(r + 1)]
    Q = 2
    for a, c, g in poles:
        Q = Q * a.denominator // gcd(Q, a.denominator)
    size = r + m
    pmax = max(int((a + Ga + nodes) * a.denominator) for (a, c, g), Ga in zip(poles, G)) + 1
    out = []
    for p in range(r + 1, pmax + 1):
        if any(p % q == 0 for q in range(2, int(p ** .5) + 1)) or Q % p == 0 or p * p <= pmax:
            continue
        actual = min(vp(v, p) for v in vals)
        V = []
        for t in range(nodes):
            V.append(sum((c * p / (k + sj) for (a, c, g), sj in zip(poles, s) for k in range(t)
                          if (k + sj).numerator % p == 0), Fr(0)))
        E = [sum((c * p * p / (a + k) ** 2 for (a, c, g), Ga in zip(poles, G) for k in range(Ga + t)
                  if (a + k).numerator % p == 0), Fr(0)) for t in range(r)]
        funcs = []
        sum_k = 0
        lams = {Fr(0), 'inf'}
        for w in range(p):
            rw = [t for t in rows if t % p == w]
            cw = [u for u in cols if u % p == w]
            if not rw and not cw:
                continue
            B = [[-E[t] if t == u else (V[u] - V[t]) / ((u - t) // p) for u in cw] for t in rw]
            fK, fKp = kernel_functionals(B, len(rw), len(cw), [V[t] for t in rw], [V[u] for u in cw])
            sum_k += len(fK)
            for fl in (fK, fKp):
                funcs.append(fl)
                fu = full_lambda(fl)
                if fu != 'all':
                    lams |= fu
        b1 = -2 * size + sum_k
        b2 = max(-2 * size + sum(dim_at(fl, lam) for fl in funcs) for lam in lams)
        out.append((p, actual, b1, b2))
    return out

# ------------------------------------------------------------------------- data

F = Fr
# Table 2 of the paper: poles with weights, alpha, speeds.  Table 4: exact Lambda.
T = Fr(7, 11)   # a generic weight for the two one-parameter lines 6 and 10
TABLE4 = {
    '1': ([(F(2, 3), F(-2, 9), 0), (F(1, 2), F(1, 3), F(13, 180)), (1, F(-1, 9), F(12, 91))], F(27, 160),
          F(874042258636152223, 235743699218227200)),
    '2': ([(F(1, 3), 1, 0), (1, -1, F(59, 232))], F(26, 255), F(99832007843881, 32339127744000)),
    '3': ([(F(1, 3), 4, 0), (F(1, 2), -3, F(15, 236)), (1, -1, F(15, 118))], F(7, 87),
          F(206139532017591, 63045218642560)),
    '4': ([(F(1, 3), 1, 0), (F(1, 2), -2, F(2, 63)), (1, 1, F(15, 118))], F(7, 87),
          F(317531338191420461, 101282143749272640)),
    '5': ([(F(1, 3), 2, 0), (F(1, 2), -1, F(2, 63)), (1, -1, F(15, 118))], F(7, 87),
          F(2826865389239469439, 911539293743453760)),
    '6': ([(F(1, 3), 1, 0), (F(1, 2), T, F(13, 238)), (1, -1 - T, F(13, 96))], F(7, 64),
          F(50759742035930269, 14626237641523200)),
    '7': ([(F(1, 3), 10, 0), (F(1, 2), -3, F(6, 119)), (1, -7, F(36, 251))], F(5, 54),
          F(100333587264587293, 29877129988151040)),
    '9': ([(F(1, 5), 1, 0), (F(1, 2), -1, F(12, 253))], F(5, 78),
          F(589551607359312408885311131, 164271032436699238344053760)),
    '10': ([(F(1, 5), 1, 0), (F(1, 2), T, F(5, 98)), (1, -1 - T, F(16, 113))], F(1, 16),
           F(26766480892075663890374393, 7454973230755896521195520)),
    '11': ([(F(1, 7), 1, 0), (1, -1, F(45, 211))], F(1, 14),
           F(3909033380869262926849, 1080070417167162220800)),
    '12': ([(F(1, 5), 4, 0), (F(1, 2), -1, F(1, 25)), (1, -3, F(1, 7))], F(1, 14),
           F(120191704628462852369, 33781115018851200000)),
    '13': ([(F(1, 5), 3, 0), (F(1, 2), -2, F(5, 116)), (1, -1, F(1, 7))], F(1, 14),
           F(1117452395660269169, 313488747374939136)),
    '14': ([(F(1, 4), 3, 0), (F(1, 2), -1, F(7, 211)), (1, -2, F(4, 27))], F(14, 213),
           F(346959116550734401697, 97333773153617080080)),
    '15': ([(F(1, 4), 1, 0), (1, -1, F(1, 5))], F(13, 147), F(126168178273507, 36156103708725)),
    '16': ([(F(1, 2), 1, 0), (1, -1, F(23653, 158710))], F(159, 1345), F(26046263697533957, 9077059067076000)),
}
# Table 9 of the paper: decay certificate D0 and rho = 2 U(x1), as decimal strings.
# Three-pole lines: alpha, (speed at 1/2, speed at 1); the third pole has speed 0.
ENERGY3 = {
    '1': (F(27, 160), F(13, 180), F(12, 91), '4.336775765', '8.07773270'),
    '3': (F(7, 87), F(15, 236), F(15, 118), '3.713219277', '6.87734359'),
    '4': (F(7, 87), F(2, 63), F(15, 118), '3.659806009', '6.73195544'),
    '6': (F(7, 64), F(13, 238), F(13, 96), '3.894529234', '7.09034677'),
    '7': (F(5, 54), F(6, 119), F(36, 251), '3.778526123', '6.98289240'),
    '10': (F(1, 16), F(5, 98), F(16, 113), '3.60144389303', '7.37833519'),
    '12': (F(1, 14), F(1, 25), F(1, 7), '3.641672684', '7.32043469'),
    '13': (F(1, 14), F(5, 116), F(1, 7), '3.646599128', '7.32862145'),
    '14': (F(14, 213), F(7, 211), F(4, 27), '3.59439433272', '7.37622754'),
}
# Two-pole lines: alpha, speed of the moving pole.
ENERGY2 = {
    '2': (F(26, 255), F(59, 232), '4.013557596', '8.01268710'),
    '9': (F(5, 78), F(12, 253), '3.606688442', '7.37760359'),
    '11': (F(1, 14), F(45, 211), '3.795751883', '7.75541341'),
    '15': (F(13, 147), F(1, 5), '3.905651600', '7.84578740'),
    '16': (F(159, 1345), F(23653, 158710), '3.952897529', '6.38581470'),
}


def dec(x, digits=9):
    """Decimal string of a Fraction, rounded toward minus infinity."""
    scaled = (x.numerator * 10 ** digits) // x.denominator
    sign = '-' if scaled < 0 else ''
    scaled = abs(scaled)
    return '%s%d.%0*d' % (sign, scaled // 10 ** digits, digits, scaled % 10 ** digits)


def margin_text(L, D0, rho):
    margin = Fr(D0) - L
    text = 'Lambda=%s D0=%s margin=%s' % (dec(L), D0, dec(margin))
    if margin > 0:
        mu = Fr(rho) / margin
        text += ' mu<=%s' % dec(mu + Fr(1, 1000), 3)   # rounded up
    return text


def three_pole(line, t, order=(0, 1, 2), first=F(1, 4)):
    """Poles first, 1/2, 1 with weights 1, t, -1-t; order permutes the speeds (0, g_1/2, g_1)."""
    al, g2, g3, D0, rho = ENERGY3[line]
    sp = [Fr(0), g2, g3]
    poles = [(first, Fr(1), sp[order[0]]), (F(1, 2), Fr(t), sp[order[1]]), (Fr(1), -1 - Fr(t), sp[order[2]])]
    return Config(poles, al).Lambda(), D0, rho


def slope(t):
    """psi'(1/4) + t psi'(1/2) - (1+t) psi'(1) = 8 (G + s pi^2) with s = 5/48 + t/24."""
    return Fr(5, 48) + Fr(t) / 24


def report(out=print):
    out('A. Table 4 of the paper, exact comparison (lines 6 and 10 at the generic weight t = 7/11)')
    ok = 0
    for name, (poles, al, target) in TABLE4.items():
        L = Config(poles, al).Lambda()
        ok += L == target
        out('  line %-2s Lambda = %s  %s' % (name, dec(L), 'equal to the published rational' if L == target else 'DIFFERENT'))
    out('  %d of %d equal' % (ok, len(TABLE4)))

    out('B. Weights (1, -4, 3) on the poles 1/4, 1/2, 1: xi = 8G - pi^2/2 = 8 (G - pi^2/16)')
    for line in ENERGY3:
        L, D0, rho = three_pole(line, -4)
        out('  energy line %-2s %s' % (line, margin_text(L, D0, rho)))
        if line in ('10', '14'):
            out('     exact Lambda = %s' % L)
    L34, D0, rho = three_pole('10', -4, first=F(3, 4))
    out('  pole 3/4 in place of 1/4 (xi = -8 (G + pi^2/16)), energy line 10: Lambda = %s' % L34)

    out('C. Other weights (1, t, -1-t) on 1/4, 1/2, 1: 8 (G + s pi^2), s = 5/48 + t/24')
    for line in ('10', '14'):
        for t in ('0', '-1/3', '-4', '-3', '-2', '-5', '-2/3', '-4/9', '-7/27', '1/3', '7/9', '1', '3', '15',
                  '7/11', '1000003/1000'):
            L, D0, rho = three_pole(line, Fr(t))
            out('  energy line %-2s t=%-12s s=%-8s %s' % (line, t, slope(Fr(t)), margin_text(L, D0, rho)))

    out('D. Weights (1, -4, 3), energy line 14, speeds (0, 7/211, 4/27) assigned to (1/4, 1/2, 1) in each order')
    al, g2, g3, D0, rho = ENERGY3['14']
    sp = [Fr(0), g2, g3]
    for order in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
        L, D0, rho = three_pole('14', -4, order)
        out('  speeds (%s, %s, %s) %s' % (sp[order[0]], sp[order[1]], sp[order[2]], margin_text(L, D0, rho)))

    out('E. Two poles with weights (1, -1); the second pole moves')
    for pa, pb, label in ((F(1, 4), F(1, 2), '8 (G + pi^2/16)'), (F(1, 4), F(1), '8 (G + 5 pi^2/48)')):
        for line, (al, g, D0, rho) in ENERGY2.items():
            L = Config([(pa, 1, 0), (pb, -1, g)], al).Lambda()
            out('  poles %s, %s  xi = %s  energy line %-2s %s' % (pa, pb, label, line, margin_text(L, D0, rho)))

    out('F. Finite test: alpha = 1/2, speeds (0, 1/4, 1/2) at (1/4, 1/2, 1), primes p > r with p^2 beyond the numerators')
    for r in (8, 12, 16):
        for w in ((1, -4, 3), (3, -1, -2), (1, 7, -8), (1, 0, -1)):
            poles = [(F(1, 4), Fr(w[0]), Fr(0)), (F(1, 2), Fr(w[1]), F(1, 4)), (Fr(1), Fr(w[2]), F(1, 2))]
            res = finite_test([q for q in poles if q[1] != 0], F(1, 2), r)
            bad = [x for x in res if x[1] < max(x[2], x[3])]
            out('  r=%-2d weights %-12s primes=%d violations=%d  sum of valuations=%d  sum of bounds=%d' % (
                r, w, len(res), len(bad), sum(x[1] for x in res), sum(max(x[2], x[3]) for x in res)))


def grid(out=print):
    """Exploratory: every t = p/q with q <= 8, |t| <= 10, and every integer |t| <= 40, t != -1."""
    ts = {Fr(p, q) for q in range(1, 9) for p in range(-10 * q, 10 * q + 1)} | {Fr(p) for p in range(-40, 41)}
    ts.discard(Fr(-1))
    for t in sorted(ts):
        L, D0, rho = three_pole('10', t)
        out('t=%-6s s=%-8s %s' % (t, slope(t), margin_text(L, D0, rho)))


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    if '--grid' in sys.argv:
        grid()
    elif '--check' in sys.argv:
        lines = []
        report(lines.append)
        saved = (here / 'output.txt').read_text(encoding='utf-8').strip().splitlines()
        if [line.rstrip() for line in saved] != [line.rstrip() for line in lines]:
            print('\n'.join(lines))
            raise SystemExit('FAIL: output differs from the saved output.txt')
        print('PASS: %d lines equal to the saved output.txt' % len(lines))
    else:
        report()

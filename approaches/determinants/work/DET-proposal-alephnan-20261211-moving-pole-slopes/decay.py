"""Numerical replication of the decay rate D_0 of Litsey's moving-pole curves (floats).

Source: hexagon:2612.00901v1, Sections 7.1-7.6 and Proposition 7.4, for d = 2 or 3 pole classes
of multiplicity one.  The curve depends only on alpha and the speeds:

    P(z) = z * prod_a (z + g_a),   Pi(z) = P(z) sqrt(z-1) sqrt(z-b),   b = 1 + 2 alpha,

and M is the real polynomial of degree d+2 with M + Pi = O(z^(d-2)) at infinity (K1) whose
d-1 free coefficients are fixed by M = -|Pi| at two points x1 <= x2 of (0,1) (7.6) and, for
d = 3, by U = 0 on the band [l, l'] around the real zero of M (F4).

Real-line formulation used here (derived in proof.md, Section 5).  On the first copy of R,
Re(theta) = +-arcsinh(sqrt(M^2 - Pi^2)/|Pi|) outside the bands (arcsinh(|M|/|Pi|) on (1,b)),
positive to the left of x1 and negative to the right of x2, and zero on the bands.  Then

    lambda = (1/2) int_R Re(theta),      rho_min = 2 U(x1) = int_R |Re(theta)|,
    U(c)   = -lambda + int_{-inf}^{c} Re(theta),
    V(0)   = (1/2) int_0^inf x [Re(theta)(x) + Re(theta)(-x)] dx,
    V(c)   = V(0) + c U(c) - int_0^c x Re(theta) dx,

and D_0 is formula (7.5).  The output reproduces the source's Tables 7-9 to their printed
digits (see replay.py).  It is a numerical replication, not a rigorous enclosure.
Standard library only.
"""
from fractions import Fraction as F
from math import sqrt, asinh, acos, pi, sinh, cosh, exp


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, c in enumerate(q):
            r[i + j] += a * c
    return r


def peval(p, x):
    s = 0.0
    for c in reversed(p):
        s = s * x + c
    return s


def pderiv(p):
    return [k * c for k, c in enumerate(p)][1:]


def sqrt_series(b, n):
    """First n Taylor coefficients of sqrt((1-u)(1-bu)) at u = 0 (exact)."""
    a = [F(1), -(1 + b), b]
    e = [F(1)]
    for k in range(1, n):
        ak = a[k] if k < len(a) else F(0)
        e.append((ak - sum(e[i] * e[k - i] for i in range(1, k))) / 2)
    return e


def bisect(f, lo, hi, steps=200):
    flo = f(lo)
    for _ in range(steps):
        mid = (lo + hi) / 2
        fm = f(mid)
        if flo * fm <= 0:
            hi = mid
        else:
            lo, flo = mid, fm
        if hi - lo <= 2e-16 * max(1.0, abs(lo)):
            break
    return (lo + hi) / 2


class Curve:
    def __init__(self, alpha, speeds):
        self.alpha = F(alpha)
        self.b = 1 + 2 * self.alpha
        self.speeds = [F(g) for g in speeds]
        self.d = len(self.speeds)
        if self.d not in (2, 3):
            raise ValueError("Proposition 7.4 covers d = 2 and d = 3 only")
        P = [F(0), F(1)]
        for g in self.speeds:
            P = pmul(P, [g, F(1)])
        zP = [F(0)] + P
        e = sqrt_series(self.b, 4)
        deg = self.d + 2
        mtop = [F(0)] * (deg + 1)
        for n in range(deg, deg - 4, -1):                      # (K1): top four coefficients
            mtop[n] = -sum(zP[n + j] * e[j] for j in range(4) if n + j <= deg)
        pi2 = pmul(pmul(P, P), [self.b, -(1 + self.b), F(1)])
        mt2 = pmul(mtop, mtop)
        ntop = [mt2[i] - pi2[i] for i in range(len(pi2))]
        assert all(c == 0 for c in ntop[2 * self.d + 1:])      # exact cancellation above 2d
        self.ntop = [float(c) for c in ntop[:2 * self.d + 1]]
        self.P = [float(c) for c in P]
        self.mtop = [float(c) for c in mtop]
        self.bf = float(self.b)
        self.g = sorted(float(g) for g in self.speeds)

    def abs_pi(self, x):
        return abs(peval(self.P, x)) * sqrt(abs((x - 1.0) * (x - self.bf)))

    def d_abs_pi(self, x):
        """Derivative of |Pi| = P sqrt((1-x)(b-x)) on (0,1)."""
        s = sqrt((1 - x) * (self.bf - x))
        return peval(pderiv(self.P), x) * s + peval(self.P, x) * (2 * x - 1 - self.bf) / (2 * s)

    def set_points(self, x1, x2):
        """Fix M from (7.6).  For d = 2 only x1 is used (x2 is then found by other_point)."""
        mt = self.mtop
        if self.d == 3:
            if x1 == x2:
                m1 = -self.d_abs_pi(x1) - peval(pderiv(mt), x1)
                m0 = -self.abs_pi(x1) - peval(mt, x1) - m1 * x1
            else:
                r1 = -self.abs_pi(x1) - peval(mt, x1)
                r2 = -self.abs_pi(x2) - peval(mt, x2)
                m1 = (r2 - r1) / (x2 - x1)
                m0 = r1 - m1 * x1
            low = [m0, m1]
        else:
            low = [-self.abs_pi(x1) - peval(mt, x1)]
        self.M = low + mt[len(low):]
        n = self.ntop[:]
        cross, sq = pmul(mt, low), pmul(low, low)
        for i in range(len(n)):
            if i < len(cross):
                n[i] += 2 * cross[i]
            if i < len(sq):
                n[i] += sq[i]
        self.N = n                                            # M^2 - Pi^2, degree 2d
        self.x1, self.x2 = x1, x2

    def equal_point_d2(self):
        """d = 2, x1 = x2: the zero of (M + |Pi|)' in (0,1), which does not involve M(0)."""
        f = lambda x: peval(pderiv(self.mtop), x) + self.d_abs_pi(x)
        return bisect(f, 0.3, 0.97)

    def real_zeros_of_M(self, lo=-60.0, hi=60.0, n=240000):
        """Sign changes of M on [lo, hi] (a numerical check of (F2), not a proof)."""
        M = self.M
        zeros = []
        prev, px = peval(M, lo), lo
        for k in range(1, n + 1):
            x = lo + (hi - lo) * k / n
            v = peval(M, x)
            if prev * v < 0:
                zeros.append(bisect(lambda t: peval(M, t), px, x))
            prev, px = v, x
        return zeros

    def band(self):
        """d = 3: (negative zero of M, l, l').  None unless M changes sign exactly once on
        (-5, 0) and M = +Pi, M = -Pi each have a solution within three band widths of it."""
        M = self.M
        zeros = self.real_zeros_of_M(-5.0, 0.0, 20000)
        if len(zeros) != 1:
            return None
        zm = zeros[0]
        pi_neg = lambda x: -peval(self.P, x) * sqrt((1 - x) * (self.bf - x))
        step = abs(pi_neg(zm) / peval(pderiv(M), zm))
        ends = []
        for sgn in (1, -1):
            f = lambda x: peval(M, x) - sgn * pi_neg(x)
            a, c = zm - 3 * step - 1e-12, zm + 3 * step + 1e-12
            if f(a) * f(c) > 0:
                return None
            ends.append(bisect(f, a, c))
        return zm, min(ends), max(ends)

    def re_theta_abs(self, x):
        ap = self.abs_pi(x)
        if ap == 0.0:
            return None
        if 1.0 < x < self.bf:
            return asinh(abs(peval(self.M, x)) / ap)
        n = peval(self.N, x)
        return asinh(sqrt(n) / ap) if n > 0 else 0.0

    @staticmethod
    def tanh_sinh(a, c, fun, h=1.0 / 32, tmax=3.2):
        half = (c - a) / 2
        acc = None
        kmax = int(tmax / h)
        for k in range(-kmax, kmax + 1):
            t = k * h
            u = (pi / 2) * sinh(t)
            q = 2.0 / (1.0 + exp(2 * abs(u)))
            x = c - half * q if t >= 0 else a + half * q
            w = half * (pi / 2) * cosh(t) / cosh(u) ** 2
            if a < x < c and w > 0:
                v = fun(x)
                if v is not None:
                    if acc is None:
                        acc = [0.0] * len(v)
                    for i, vi in enumerate(v):
                        acc[i] += w * vi
        return [h * s for s in acc]

    def evaluate(self):
        """lambda, rho_min = 2U(x1), U on the band, D_0 and the (F1)-(F4) data."""
        d, x1, x2, b, g = self.d, self.x1, self.x2, self.bf, self.g
        res = {}
        pts = {0.0, 1.0, b, x1, x2} | {-gg for gg in g}
        if d == 3:
            bd = self.band()
            if bd is None:
                return None
            res["zero_of_M"], res["l"], res["l_prime"] = bd
            pts |= {bd[1], bd[2]}
        pts = sorted(pts)
        X = max(-pts[0], pts[-1]) + 3.0
        grid = [-X] + pts + [X]

        def f(x):
            r = self.re_theta_abs(x)
            if r is None:
                return None
            s = r if x < x1 else -r
            return (s, x * s, r)

        def tail(u):
            xp = 1.0 / u
            rp, rm = self.re_theta_abs(xp), self.re_theta_abs(-xp)
            return (-rp / u ** 2, rm / u ** 2, (rm - rp) / u ** 3, (rp + rm) / u ** 2)

        right_tail, left_tail, sym_tail, abs_tail = self.tanh_sinh(0.0, 1.0 / X, tail)
        seg = []
        for a, c in zip(grid[:-1], grid[1:]):
            in_band = (d == 3 and a >= res["l"] and c <= res["l_prime"]) or (a >= x1 and c <= x2)
            seg.append((a, c, [0.0, 0.0, 0.0] if (c <= a or in_band) else self.tanh_sinh(a, c, f)))
        lam = (left_tail + right_tail + sum(s[2][0] for s in seg)) / 2
        res["lambda"] = lam
        res["rho_min"] = abs_tail + sum(s[2][2] for s in seg)
        U = lambda cx: -lam + left_tail + sum(v[0] for a, c, v in seg if c <= cx + 1e-15)

        def moment(cx):                                       # int_0^cx x Re(theta) dx
            if cx >= 0:
                return sum(v[1] for a, c, v in seg if a >= -1e-15 and c <= cx + 1e-15)
            return -sum(v[1] for a, c, v in seg if a >= cx - 1e-15 and c <= 1e-15)

        v0 = 0.5 * (sum(v[1] for a, c, v in seg if a >= -1e-15)
                    - sum(v[1] for a, c, v in seg if c <= 1e-15)) + 0.5 * sym_tail
        W = lambda cx: cx * U(cx) - moment(cx)                # V(cx) - V(0)
        # (7.5): the constants add up to -2 V(0) for d = 2 and d = 3.
        d0 = -2 * v0 + 0.5 * (W(1.0) + W(b)) - sum(W(-gg) for gg in g if gg > 0)
        if d == 3:
            d0 += W(res["l"])
            res["U_band"] = U(res["l"])
        else:
            res["U_at_0"] = U(0.0)
        if x2 > x1:
            band_term = lambda x: (acos(max(-1.0, min(1.0, -peval(self.M, x) / self.abs_pi(x)))),)
            d0 += U(x1) / pi * self.tanh_sinh(x1, x2, band_term)[0]
        res["D0"] = d0
        # (F1): the remaining quadratic factor of M^2 - Pi^2 has no real zero.
        quad = self.N[:]
        roots = [x1, x2] + ([res["l"], res["l_prime"]] if d == 3 else [])
        for root in roots:                                   # synthetic division, ascending order
            out = [0.0] * (len(quad) - 1)
            carry = 0.0
            for i in range(len(quad) - 1, 0, -1):
                carry = quad[i] + carry * root
                out[i - 1] = carry
            quad = out
        c0, c1, c2 = quad
        res["leading_A"] = c2
        res["omega"] = (-c1 / (2 * c2), sqrt(max(0.0, 4 * c2 * c0 - c1 * c1)) / (2 * c2))
        res["F1_complex_pair"] = 4 * c2 * c0 - c1 * c1 > 0 and c2 > 0
        res["F1_band_clear"] = d == 2 or all(not (res["l"] <= -gg <= res["l_prime"]) for gg in g)
        return res

    def solve(self, x1=None):
        """d = 3: solve U(band) = 0.  x1 = None gives the curve with x1 = x2 (largest D_0);
        otherwise x1 is fixed and x2 > x1 is solved for, as in the source's Table 7."""
        def fun(x):
            self.set_points(x, x) if x1 is None else self.set_points(x1, x)
            r = self.evaluate()
            return None if r is None else r["U_band"]
        lo = 0.3 if x1 is None else x1 + 1e-6
        hi, n = 0.995, 40
        prev = px = None
        for k in range(n + 1):
            x = lo + (hi - lo) * k / n
            v = fun(x)
            if v is not None and prev is not None and prev * v < 0:
                a, c, fa = px, x, prev
                for _ in range(60):
                    mid = (a + c) / 2
                    fm = fun(mid)
                    if fm is None:
                        return None
                    if fa * fm <= 0:
                        c = mid
                    else:
                        a, fa = mid, fm
                    if c - a < 1e-14:
                        break
                fun((a + c) / 2)
                return self.evaluate()
            prev, px = v, x
        return None

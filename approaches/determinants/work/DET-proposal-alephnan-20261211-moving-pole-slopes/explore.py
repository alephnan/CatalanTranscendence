"""Exploratory searches for DET-proposal-alephnan-20261211-moving-pole-slopes (not certified).

Weights 1 : s : -1-s on the poles 1/4 : 1/2 : 1 give xi = 8 (G + (5/48 + s/24) pi^2).
Content constants are exact.  Decay rates outside the published points come from decay.py
(floats, curve with x1 = x2) and are labelled as such.

Sections (run each from this directory, standard library only):
    python -B explore.py grid            rational grid of s at Litsey's line-10 parameters
    python -B explore.py coincidences    ratios s forced by a coincidence of partial sums
    python -B explore.py mechanism       where the weights 1 : -4 : 3 gain over generic weights
    python -B explore.py search NAME     pattern search over (alpha, g_1/2, g_1); NAME in
                                         new, generic, minus3, minus2
The saved explore-output.txt is the concatenation, in this order, of
    grid, coincidences, mechanism, search new, search generic, search minus3, search minus2.
"""
from fractions import Fraction as F
import sys

from content import three_pole
from decay import Curve

T_A = F(314159265358979, 271828182845904)
LINE10 = (F(1, 16), F(5, 98), F(16, 113))
D10, RHO10 = 3.60144389, 7.378336


def slope(s):
    """xi / 8 = G + slope * pi^2."""
    return F(5, 48) + s / 24


def lam(s, params=LINE10):
    alpha, gh, g1 = params
    return three_pole(F(1, 4), (1, s, -1 - s), alpha, gh, g1).content_constant()


def report(values, generic):
    hits = []
    for s in values:
        value = lam(s)
        if value != generic:
            hits.append((D10 - float(value), s))
            print(f"   s={str(s):>7s}  xi/8 = G {'+' if slope(s) >= 0 else '-'} {abs(slope(s))} pi^2"
                  f"   Lambda={float(value):.9f}   D10-Lambda={D10 - float(value):+.6f}", flush=True)
    return hits


def grid():
    generic = lam(T_A)
    print("GRID: s = p/q, 1 <= q <= 6, |p| <= 12, at Litsey's line-10 parameters "
          "(alpha, g_1/2, g_1) = (1/16, 5/98, 16/113), published D = 3.60144389")
    print(f"   generic weights: Lambda={float(generic):.9f}   D10-Lambda={D10 - float(generic):+.6f}")
    values = sorted({F(p, q) for q in range(1, 7) for p in range(-12, 13)} - {F(0), F(-1)})
    hits = report(values, generic)
    print(f"   {len(values)} ratios tested; {len(values) - len(hits)} have exactly the generic Lambda")
    print("   positive margins: " + (", ".join(f"s={s} ({m:+.6f})" for m, s in sorted(hits, reverse=True)
                                               if m > 0) or "none"))


def coincidence_ratios(params=LINE10, height=40):
    """Ratios s at which, for some prime class and some x, two partial sums V of nodes present
    at that x coincide, or a partial sum E vanishes.  V and E are affine in s."""
    alpha, gh, g1 = params
    base = three_pole(F(1, 4), (1, 1, -2), alpha, gh, g1)       # weights are replaced below
    units = [three_pole(F(1, 4), w, alpha, gh, g1) for w in ((1, 0, -1), (0, 1, -1))]
    found = set()
    for iota in base.units:
        grid_x = [base.x_star] + base.breakpoints(iota, base.x_star, base.x_max()) + [base.x_max()]
        for lo, hi in zip(grid_x[:-1], grid_x[1:]):
            x = (lo + hi) / 2
            c0 = units[0].classes_at(iota, x)
            c1 = units[1].classes_at(iota, x)
            vs = set()
            for (_, _, v0, e0), (_, _, v1, e1) in zip(c0, c1):
                for a, b in zip(e0, e1):
                    if b != 0:
                        found.add(-a / b)
                vs.update(zip(v0, v1))
            vs = sorted(vs)
            for i in range(len(vs)):
                for j in range(i):
                    db = vs[i][1] - vs[j][1]
                    if db != 0:
                        found.add(-(vs[i][0] - vs[j][0]) / db)
    found -= {F(0), F(-1)}
    return sorted(s for s in found if abs(s.numerator) <= height and s.denominator <= height)


def coincidences():
    generic = lam(T_A)
    values = coincidence_ratios()
    print("COINCIDENCES: ratios s (numerator and denominator at most 40) at which two partial sums V")
    print("   at one prime coincide or a partial sum E vanishes, line-10 parameters; "
          f"{len(values)} candidates")
    hits = report(values, generic)
    print(f"   {len(hits)} candidates differ from the generic Lambda")
    print("   positive margins: " + (", ".join(f"s={s} ({m:+.6f})" for m, s in sorted(hits, reverse=True)
                                               if m > 0) or "none"))


def mechanism():
    alpha, gh, g1 = LINE10
    new = three_pole(F(1, 4), (1, -4, 3), alpha, gh, g1)
    gen = three_pole(F(1, 4), (1, T_A, -1 - T_A), alpha, gh, g1)
    x_max = new.x_max()
    print("MECHANISM: weights 1 : -4 : 3 against generic weights at the line-10 parameters")
    print(f"   Q = {new.Q}, x_* = {new.x_star}, x_max = {x_max}, kappa >= -2(1 + alpha) = {-2 * (1 + alpha)}")
    total = F(0)
    for iota in new.units:
        i_new = new.kappa_integral(iota, new.x_star, x_max)
        i_gen = gen.kappa_integral(iota, gen.x_star, x_max)
        total += i_new - i_gen
        print(f"   primes p = {iota} mod 4: theta = {[str(t) for t in new.thetas(iota)]}; integral of kappa: "
              f"new {float(i_new):.6f}, generic {float(i_gen):.6f}, gain {float(i_new - i_gen):.6f}")
        grid_x = [new.x_star] + new.breakpoints(iota, new.x_star, x_max) + [x_max]
        spans = []
        for lo, hi in zip(grid_x[:-1], grid_x[1:]):
            sums = new.kernel_sums(iota, (lo + hi) / 2)
            key = ("ii", F(-4))
            if key in sums and sums[key] > max(v for k, v in sums.items() if k != key):
                if spans and spans[-1][1] == lo:
                    spans[-1] = (spans[-1][0], hi)
                else:
                    spans.append((lo, hi))
        print("      lambda = -4 is the strict maximizer (at interval midpoints) for x in "
              + (", ".join(f"({float(a):.4f}, {float(b):.4f})" for a, b in spans) or "no interval"))
    print(f"   Lambda(generic) - Lambda(1:-4:3) = (sum of gains) / phi(Q) = {float(total / len(new.units)):.6f}")
    x = F(19, 20)
    print(f"   example: p = 1 mod 4, x = p/r = {x}; poles (position, weight, theta): "
          + ", ".join(f"({float(pos):.4f}, {c}, {t})" for pos, c, t in sorted(new.poles_at(1, x))))
    for length, nodes, V, E in new.classes_at(1, x):
        print(f"      classes of total length {float(length):.4f}: nodes "
              f"{[round(float(y), 4) for y in nodes]}, V = {[str(v) for v in V]}, E = {[str(e) for e in E]}")


def margin(s, point, cache={}):
    key = (s, point)
    if key not in cache:
        curve = Curve(point[0], [0, point[1], point[2]])
        res = curve.solve()
        if res is None or res["lambda"] <= 0 or not res["F1_complex_pair"] or not res["F1_band_clear"]:
            cache[key] = None
        else:
            value = float(lam(s, point))
            cache[key] = (res["D0"] - value, res["D0"], value, res["rho_min"])
    return cache[key]


def search(name):
    s, start = {"new": (F(-4), LINE10), "generic": (T_A, LINE10), "minus3": (F(-3), LINE10),
                "minus2": (F(-2), (F(27, 160), F(13, 180), F(12, 91)))}[name]
    point = start
    best = margin(s, point)
    label = "generic t" if name == "generic" else f"s={s}"
    print(f"SEARCH {name} ({label}): coordinate pattern search for D0(x1=x2) - Lambda, float D0")
    print(f"   start {[str(v) for v in point]}: margin {best[0]:+.6f}")
    for step in (F(1, 100), F(1, 300), F(1, 1000), F(1, 3000)):
        improved = True
        while improved:
            improved = False
            for i in range(3):
                for sign in (1, -1):
                    cand = list(point)
                    cand[i] += sign * step
                    if cand[i] <= 0:
                        continue
                    res = margin(s, tuple(cand))
                    if res is not None and res[0] > best[0] + 1e-9:
                        best, point, improved = res, tuple(cand), True
    ratio = f"{best[3] / best[0]:.2f}" if best[0] > 0 else "-"
    print(f"   local optimum (alpha, g_1/2, g_1) = {[str(v) for v in point]}")
    print(f"   D0={best[1]:.6f}  Lambda={best[2]:.6f}  margin={best[0]:+.6f}  2U(x1)={best[3]:.5f}"
          f"  rho/(D0-Lambda)={ratio}")


if __name__ == "__main__":
    section = sys.argv[1] if len(sys.argv) > 1 else ""
    if section == "grid":
        grid()
    elif section == "coincidences":
        coincidences()
    elif section == "mechanism":
        mechanism()
    elif section == "search":
        search(sys.argv[2])
    else:
        print(__doc__)

"""Deterministic replay for DET-proposal-alephnan-20261211-moving-pole-slopes.

Run from this directory:   python -B replay.py > output.txt
Python 3.10+, standard library only.  About six minutes on a laptop.

Sections
  1. Control: the exact content constants of Litsey's Table 4, lines 1-16, are reproduced.
  2. The new configuration 1/4 : 1/2 : 1 with weights 1 : -4 : 3 (and its 3/4 mirror) at the
     published three-pole parameter points; margins against the published D and rho.
  3. Other weights at the same points (generic, Litsey's 3 : -1 : -2, and two near misses),
     with an exact rational assertion of the generic-weight bound of Observation C.
  4. Small exact determinants at three sizes: p-adic valuations against the bound of
     Theorem 4.1, and the finite-size values of both exponents.
  5. Numerical replication of the published curves (lines 10, 14, 15).
Every "published" number is copied from hexagon:2612.00901v1, Tables 2, 3, 4, 7, 8 and 9.
"""
from fractions import Fraction as F
from math import log, pi
import sys

from content import Configuration, three_pole
from decay import Curve
from smallcase import (determinant_polynomial, evaluate, gauss_valuation, kernel_bound,
                       largest_numerator, pi_and_catalan, primes_between, primitive_scaling)

# Two unrelated stand-ins for the transcendental parameter t of Proposition 8.1.
T_A = F(314159265358979, 271828182845904)
T_B = F(-577215664901, 1414213562373)

H, ONE = F(1, 2), F(1)


def dec(text):
    return F(text)


def show(x, digits=12):
    return f"{float(x):.{digits}f}"


def ceil_decimal(x, places=3):
    scaled = x * 10 ** places
    n = scaled.numerator // scaled.denominator
    if n != scaled:
        n += 1
    return f"{n // 10 ** places}.{n % 10 ** places:0{places}d}"


def truncate_decimal(x, places):
    """Exact decimal expansion of a rational, truncated toward zero (integer arithmetic only)."""
    sign = "-" if x < 0 else ""
    n = abs(x.numerator) * 10 ** places // x.denominator
    return f"{sign}{n // 10 ** places}.{n % 10 ** places:0{places}d}"


# ---------------------------------------------------------------------------------------------
print("1. CONTROL: Litsey Table 4, exact content constants (lines 1-16, simple poles)")
TABLE4 = [
    (1, [(F(2, 3), F(-2, 9), 0), (H, F(1, 3), F(13, 180)), (ONE, F(-1, 9), F(12, 91))], F(27, 160),
     F(874042258636152223, 235743699218227200)),
    (2, [(F(1, 3), 1, 0), (ONE, -1, F(59, 232))], F(26, 255), F(99832007843881, 32339127744000)),
    (3, [(F(1, 3), 4, 0), (H, -3, F(15, 236)), (ONE, -1, F(15, 118))], F(7, 87),
     F(206139532017591, 63045218642560)),
    (4, [(F(1, 3), 1, 0), (H, -2, F(2, 63)), (ONE, 1, F(15, 118))], F(7, 87),
     F(317531338191420461, 101282143749272640)),
    (5, [(F(1, 3), 2, 0), (H, -1, F(2, 63)), (ONE, -1, F(15, 118))], F(7, 87),
     F(2826865389239469439, 911539293743453760)),
    (6, [(F(1, 3), 1, 0), (H, T_A, F(13, 238)), (ONE, -1 - T_A, F(13, 96))], F(7, 64),
     F(50759742035930269, 14626237641523200)),
    (7, [(F(1, 3), 10, 0), (H, -3, F(6, 119)), (ONE, -7, F(36, 251))], F(5, 54),
     F(100333587264587293, 29877129988151040)),
    (8, [(F(1, 5), 1, 0), (ONE, -1, F(9, 43))], F(13, 164),
     F(207040586360248453, 61446824210661120)),
    (9, [(F(1, 5), 1, 0), (H, -1, F(12, 253))], F(5, 78),
     F(589551607359312408885311131, 164271032436699238344053760)),
    (10, [(F(1, 5), 1, 0), (H, T_A, F(5, 98)), (ONE, -1 - T_A, F(16, 113))], F(1, 16),
     F(26766480892075663890374393, 7454973230755896521195520)),
    (11, [(F(1, 7), 1, 0), (ONE, -1, F(45, 211))], F(1, 14),
     F(3909033380869262926849, 1080070417167162220800)),
    (12, [(F(1, 5), 4, 0), (H, -1, F(1, 25)), (ONE, -3, F(1, 7))], F(1, 14),
     F(120191704628462852369, 33781115018851200000)),
    (13, [(F(1, 5), 3, 0), (H, -2, F(5, 116)), (ONE, -1, F(1, 7))], F(1, 14),
     F(1117452395660269169, 313488747374939136)),
    (14, [(F(1, 4), 3, 0), (H, -1, F(7, 211)), (ONE, -2, F(4, 27))], F(14, 213),
     F(346959116550734401697, 97333773153617080080)),
    (15, [(F(1, 4), 1, 0), (ONE, -1, F(1, 5))], F(13, 147), F(126168178273507, 36156103708725)),
    (16, [(H, 1, 0), (ONE, -1, F(23653, 158710))], F(159, 1345),
     F(26046263697533957, 9077059067076000)),
]
all_match = True
for line, poles, alpha, target in TABLE4:
    value = Configuration(poles, alpha).content_constant()
    ok = value == target
    all_match &= ok
    print(f"   line {line:2d}: computed {show(value, 10)}  published {show(target, 10)}  "
          f"{'EXACT MATCH' if ok else 'MISMATCH'}")
assert all_match
print("   all 16 published exact values reproduced (lines 6 and 10 with a rational stand-in for t)")
sys.stdout.flush()

# ---------------------------------------------------------------------------------------------
print()
print("2. NEW CONFIGURATION: poles 1/4 : 1/2 : 1, weights 1 : -4 : 3")
print("   xi = psi'(1/4) - 4 psi'(1/2) + 3 psi'(1) = 8G - pi^2/2 = 8 (G - pi^2/16)")
print("   mirror 3/4 : 1/2 : 1 gives -8G - pi^2/2 = -8 (G + pi^2/16)")


def trigamma(a, terms=4000):
    s = sum(1.0 / (n + a) ** 2 for n in range(terms))
    z = terms + a
    return s + 1 / z + 1 / (2 * z * z) + 1 / (6 * z ** 3) - 1 / (30 * z ** 5)


CATALAN = 0.915965594177219015
xi_float = trigamma(0.25) - 4 * trigamma(0.5) + 3 * trigamma(1.0)
print(f"   float check of the identity: {xi_float:.12f} vs {8 * CATALAN - pi * pi / 2:.12f}")
assert abs(xi_float - (8 * CATALAN - pi * pi / 2)) < 1e-10

# Published three-pole parameter points: line, alpha, g_{1/2}, g_1, D, rho  (Tables 2 and 3).
POINTS = [
    (1, F(27, 160), F(13, 180), F(12, 91), "4.33677", "8.0778"),
    (3, F(7, 87), F(15, 236), F(15, 118), "3.71321", "6.87735"),
    (4, F(7, 87), F(2, 63), F(15, 118), "3.6598", "6.73196"),
    (6, F(7, 64), F(13, 238), F(13, 96), "3.894529", "7.0904"),
    (7, F(5, 54), F(6, 119), F(36, 251), "3.77852", "6.983"),
    (10, F(1, 16), F(5, 98), F(16, 113), "3.60144389", "7.378336"),
    (12, F(1, 14), F(1, 25), F(1, 7), "3.6416726", "7.32044"),
    (13, F(1, 14), F(5, 116), F(1, 7), "3.646599", "7.32863"),
    (14, F(14, 213), F(7, 211), F(4, 27), "3.5943943327", "7.3762276"),
]
NEW = (1, -4, 3)
new_values = {}
print("   line   Lambda(1:-4:3)       published D     D - Lambda      rho/(D - Lambda)")
for line, alpha, gh, g1, d_text, rho_text in POINTS:
    lam = three_pole(F(1, 4), NEW, alpha, gh, g1).content_constant()
    new_values[line] = lam
    margin = dec(d_text) - lam
    bound = ceil_decimal(dec(rho_text) / margin) if margin > 0 else "-"
    print(f"   {line:4d}   {show(lam)}   {d_text:<13s}   {float(margin):+.9f}   {bound}")
lam10 = new_values[10]
mirror10 = three_pole(F(3, 4), NEW, F(1, 16), F(5, 98), F(16, 113)).content_constant()
assert mirror10 == lam10
assert lam10 == F(91869360949980329572733, 25758123109952038041600)
margin10 = dec("3.60144389") - lam10
assert margin10 > 0
print(f"   exact value at line 10 parameters: Lambda = {lam10.numerator}/{lam10.denominator}")
print(f"   the 3/4 mirror has the same Lambda: {mirror10 == lam10}")
print(f"   line 10: D - Lambda = {float(margin10):.11f} > 0,  rho/(D - Lambda) <= "
      f"{ceil_decimal(dec('7.378336') / margin10)}")
positive = [line for line, _a, _gh, _g1, d_text, _rho in POINTS if dec(d_text) > new_values[line]]
print(f"   positive margin at published lines {positive}")
assert positive == [3, 6, 7, 10, 12, 13, 14]
sys.stdout.flush()

# ---------------------------------------------------------------------------------------------
print()
print("3. OTHER WEIGHTS 1 : s : -1-s AT THE SAME POINTS (margins D_published - Lambda)")
OTHERS = [("generic", T_A), ("s=-1/3", F(-1, 3)), ("s=-3", F(-3)), ("s=-2", F(-2))]
# Observation C of proof.md states D - Lambda_gen <= GENERIC_BOUND at the nine points below.
GENERIC_BOUND = F(-114392, 10 ** 6)
generic_exact = {}
print("   line    " + "".join(f"{name:>12s}" for name, _ in OTHERS) + "      s=-4 (new)")
best = {name: None for name, _ in OTHERS}
for line, alpha, gh, g1, d_text, rho_text in POINTS:
    cells = []
    for name, s in OTHERS:
        lam = three_pole(F(1, 4), (1, s, -1 - s), alpha, gh, g1).content_constant()
        if name == "generic":
            assert lam == three_pole(F(1, 4), (1, T_B, -1 - T_B), alpha, gh, g1).content_constant()
            generic_exact[line] = dec(d_text) - lam
        margin = float(dec(d_text) - lam)
        best[name] = margin if best[name] is None else max(best[name], margin)
        cells.append(f"{margin:+12.6f}")
    print(f"   {line:4d}    " + "".join(cells) + f"    {float(dec(d_text) - new_values[line]):+12.6f}")
    sys.stdout.flush()
print("   largest margin per column: " + ", ".join(f"{k} {v:+.6f}" for k, v in best.items()))
assert best["generic"] < 0 and best["s=-3"] < 0 and best["s=-2"] < 0 and best["s=-1/3"] > 0
# Exact rational check of the bound stated in Observation C (the six-decimal columns above are
# rounded displays: the line-10 entry rounds to -0.114393 but is larger than -0.114393).
assert sorted(generic_exact) == [line for line, *_rest in POINTS]
assert all(m <= GENERIC_BOUND for m in generic_exact.values())
largest_generic = max(generic_exact.values())
assert largest_generic == generic_exact[10]
assert F(-114393, 10 ** 6) < largest_generic <= GENERIC_BOUND
print(f"   exact generic margin at line 10: D - Lambda_gen = {largest_generic.numerator}/"
      f"{largest_generic.denominator} = {truncate_decimal(largest_generic, 20)}...")
print(f"   exact check: D - Lambda_gen <= {truncate_decimal(GENERIC_BOUND, 6)} at all nine points, "
      "largest at line 10;")
print("   the line-10 value is greater than -0.114393, which is only its six-decimal rounding")
print("   generic weights: negative at every published point, so the published D and this")
print("   sufficient estimate of Lambda do not establish independence of 1, pi^2, G there;")
print("   other parameters and sharper estimates are not ruled out")
print("   s=-1/3 is Litsey's 3 : -1 : -2 (slope 13/144); s=-3 and s=-2 are negative everywhere here")

# ---------------------------------------------------------------------------------------------
print()
print("4. SMALL EXACT DETERMINANTS: alpha = 1/4, shifts G = (0, r/8, r/4), I empty")
print("   weights 1 : -4 : 3, with 7 : -11 : 4 (a generic ratio) for comparison")
print("   tested primes: p^2 > largest numerator of a + k, up to that numerator")
SMALL = (F(1, 4), F(1, 8), F(1, 4))
OTHER = (7, -11, 4)
lam_small = three_pole(F(1, 4), NEW, *SMALL).content_constant()
lam_small_generic = three_pole(F(1, 4), OTHER, *SMALL).content_constant()
assert lam_small_generic == three_pole(F(1, 4), (1, T_A, -1 - T_A), *SMALL).content_constant()
d0_small = Curve(SMALL[0], [0, SMALL[1], SMALL[2]]).solve()
XI = []
for digits in (1000, 1300):
    pi_q, catalan_q = pi_and_catalan(digits)
    XI.append(8 * catalan_q - pi_q * pi_q / 2)
assert abs(catalan_q - F("0.9159655941772190150546035149323841107741493742816721")) < F(1, 10 ** 50)
finite = []
for r in (16, 24, 32):
    m = r // 4
    poles = [(F(1, 4), 1, 0), (H, -4, r // 8), (ONE, 3, r // 4)]
    poly = determinant_polynomial(poles, r, m)
    poly_other = determinant_polynomial([(a, w, g) for (a, _c, g), w in zip(poles, OTHER)], r, m)
    top_num = largest_numerator(poles, r, m)
    lo = next(p for p in primes_between(2, top_num) if p * p > top_num)
    rows = []
    for p in primes_between(lo, top_num):
        actual = gauss_valuation(poly, p)
        bound, key, bound_i = kernel_bound(poles, r, m, p)
        rows.append((p, actual, bound, key))
    equal = sum(1 for p, a, b, k in rows if a == b)
    violations = [p for p, a, b, k in rows if a < b]
    cancel = [(p, a, b, gauss_valuation(poly_other, p)) for p, a, b, k in rows if k == ("ii", F(-4))]
    print(f"   r={r:2d} m={m} N={r + m} deg P={len(poly) - 1}: primes {rows[0][0]}..{rows[-1][0]} "
          f"({len(rows)} primes), equality at {equal}, violations {violations}")
    print("        lambda=-4 (the E-cancellation value) is the maximizer at "
          + (", ".join(f"p={p}: v_p={a}, bound={b}, comparison weights v_p={c}"
                       for p, a, b, c in cancel) or "no prime"))
    assert not violations
    den, content = primitive_scaling(poly)
    den_other, content_other = primitive_scaling(poly_other)
    values = [evaluate(poly, x) for x in XI]
    assert values[1] != 0 and abs(values[0] - values[1]) < abs(values[1]) / 10 ** 30
    log_q = log(den) - log(content)
    log_p = log(abs(values[1]).numerator) - log(abs(values[1]).denominator)
    finite.append((r, log_q / r ** 2, (log(den_other) - log(content_other)) / r ** 2,
                   -log_p / r ** 2, (log_q + log_p) / r ** 2))
    sys.stdout.flush()
print("   finite-size exponents: natural logarithms divided by r^2; q_r P is the primitive integer")
print("   polynomial, xi = 8G - pi^2/2 to 1300 digits (stable against 1000 digits)")
print("      r   log q_r (1:-4:3)   log q_r (7:-11:4)   -log|P(xi)| (1:-4:3)   log|q_r P(xi)| (1:-4:3)")
for r, a, b, c, d in finite:
    print(f"     {r:2d}   {a:.4f}             {b:.4f}              {c:.4f}                 {d:+.4f}")
print(f"   asymptotic constants at these parameters: Lambda(1:-4:3) = {show(lam_small, 4)}, "
      f"Lambda(generic) = {show(lam_small_generic, 4)}, D0 = {d0_small['D0']:.4f} (float)")
print("   (this small-denominator point has negative margin for every weight; the point of the")
print("   certificate, line 10, needs r divisible by 88592, far beyond exact computation)")
assert all(a < float(lam_small) for _r, a, _b, _c, _d in finite)
assert finite[0][3] < finite[1][3] < finite[2][3] < d0_small["D0"]
sys.stdout.flush()

# ---------------------------------------------------------------------------------------------
print()
print("5. NUMERICAL REPLICATION OF THE PUBLISHED CURVES (floats; source Tables 7-9)")
c15 = Curve(F(13, 147), [0, F(1, 5)])
x1 = c15.equal_point_d2()
c15.set_points(x1, x1)
r15 = c15.evaluate()
print(f"   line 15 (d=2): x1={x1:.12f} [0.793735636709]  M(0)={c15.M[0]:.11f} [-0.36696445725]")
print(f"                  lambda={r15['lambda']:.5f} [2.25691]  2U(x1)={r15['rho_min']:.8f} "
      f"[7.84578740]  D0={r15['D0']:.9f} [3.905651600]")
assert abs(r15["D0"] - 3.905651600) < 5e-9 and abs(r15["rho_min"] - 7.84578740) < 2e-8
for line, alpha, speeds, x1_pub, ref in (
        (14, F(14, 213), [0, F(7, 211), F(4, 27)], 0.772870425910,
         ("0.809834991327", "-0.04149006110", "-0.28146548100", "2.12631", "7.37622754",
          "3.59439433272")),
        (10, F(1, 16), [0, F(5, 98), F(16, 113)], 0.766364320171,
         ("0.810192172802", "-0.04146026980", "-0.28199073493", "2.12749", "7.37833519",
          "3.60144389303"))):
    cv = Curve(alpha, speeds)
    rr = cv.solve(x1=x1_pub)
    zeros = cv.real_zeros_of_M()
    print(f"   line {line} (d=3): x2={cv.x2:.12f} [{ref[0]}]  M(0)={cv.M[0]:.11f} [{ref[1]}]  "
          f"M'(0)={cv.M[1]:.11f} [{ref[2]}]")
    print(f"                  lambda={rr['lambda']:.5f} [{ref[3]}]  2U(x1)={rr['rho_min']:.8f} "
          f"[{ref[4]}]  D0={rr['D0']:.11f} [{ref[5]}]")
    print(f"                  band [{rr['l']:.9f}, {rr['l_prime']:.9f}], omega="
          f"{rr['omega'][0]:.8f}+{rr['omega'][1]:.8f}i, real zeros of M on [-60,60]: {len(zeros)}, "
          f"(F1) pair complex: {rr['F1_complex_pair']}, lambda>0: {rr['lambda'] > 0}")
    assert abs(rr["D0"] - float(ref[5])) < 5e-9 and abs(rr["rho_min"] - float(ref[4])) < 2e-8
    assert abs(cv.x2 - float(ref[0])) < 5e-11 and len(zeros) == 1 and rr["F1_complex_pair"]
    eq = cv.solve()
    print(f"                  curve with x1=x2={cv.x1:.9f}: D0={eq['D0']:.9f}, 2U(x1)={eq['rho_min']:.7f}"
          f"  -> margin for 1:-4:3 {eq['D0'] - float(new_values[line]):+.7f} (float, not certified)")
print()
print("replay complete: all assertions passed")
